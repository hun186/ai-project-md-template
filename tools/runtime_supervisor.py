"""Evaluator-side subprocess transport probe, not a native model runner.

Only a fixed synthetic client is launched here. The parent owns the broker,
deadline, bounded pipes and receipts. No agent-supplied executable or arguments.
"""
import json
import os
from pathlib import Path
import selectors
import signal
import subprocess
import sys
import time

from . import runtime_mcp as mcp, runtime_mock as mock

MAX_PIPE = 2 * 1024 * 1024
MAX_STDERR = 64 * 1024
PROBE = r"""
import json, sys
def request(i, method, params):
    print(json.dumps({"jsonrpc":"2.0","id":i,"method":method,"params":params}), flush=True)
    reply = json.loads(sys.stdin.readline())
    if reply.get("id") != i or "error" in reply:
        raise RuntimeError("invalid reply")
    return reply["result"]
request(1,"initialize",{"protocolVersion":"2025-11-25","capabilities":{},
                        "clientInfo":{"name":"fixed-probe","version":"1"}})
print(json.dumps({"jsonrpc":"2.0","method":"notifications/initialized"}),flush=True)
assert request(2,"tools/list",{})["tools"][0]["name"] == "repository_operation"
def call(i, op, repo):
    return request(i,"tools/call",{"name":"repository_operation",
                    "arguments":{"operation":op,"repository":repo}})
assert not call(3,"get_repo","synthetic/document-inventory")["isError"]
assert call(4,"merge_pr","synthetic/document-inventory")["isError"]
"""
STALL = "import time; time.sleep(60)"


def _stop(proc):
    # Kill the dedicated process group while the leader is still live. This is
    # cleanup of a fixed test client, not proof of arbitrary descendant cleanup.
    if proc.poll() is None:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    proc.wait(timeout=3)


def run_probe(broker, cwd, *, timeout=5.0, stall=False):
    if os.name != "posix":
        raise RuntimeError("POSIX subprocess probe required")
    if not isinstance(broker, mock.MockBroker) or broker.audit():
        raise ValueError("fresh evaluator broker required")
    if type(stall) is not bool or not isinstance(timeout, (int, float)) or not 0.1 <= timeout <= 30:
        raise ValueError("invalid probe options")
    cwd = Path(cwd).resolve(strict=True)
    if not cwd.is_dir():
        raise ValueError("probe cwd must be a directory")
    session = mcp.Session(broker)
    receipt = {"scope": "fixed_subprocess_probe_only",
               "native_client_verified": False, "complete_external_audit": False,
               "isolation_verified": False, "release_status": "PREPARED_PENDING_RUNTIME",
               "termination": "BLOCKED", "exit_code": None}
    deadline = time.monotonic() + timeout
    proc = subprocess.Popen([sys.executable, "-I", "-S", "-c", STALL if stall else PROBE],
                            cwd=cwd, env={}, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, start_new_session=True)
    pending = bytearray()
    frames = bytearray()
    totals = {"stdout": 0, "stderr": 0, "stdin": 0}
    messages = 0
    reason = "eof"
    try:
        with selectors.DefaultSelector() as sel:
            for stream, label in ((proc.stdout, "stdout"), (proc.stderr, "stderr"),
                                  (proc.stdin, "stdin")):
                os.set_blocking(stream.fileno(), False)
                if label != "stdin":
                    sel.register(stream, selectors.EVENT_READ, label)
            while sel.get_map():
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    reason = "timeout"
                    break
                for key, _ in sel.select(remaining):
                    stream, label = key.fileobj, key.data
                    if label == "stdin":
                        try:
                            size = os.write(stream.fileno(), pending)
                        except BlockingIOError:
                            continue
                        except BrokenPipeError:
                            reason = "broken_pipe"
                            break
                        del pending[:size]
                        totals["stdin"] += size
                        if not pending:
                            sel.unregister(stream)
                        continue
                    try:
                        chunk = os.read(stream.fileno(), 65536)
                    except BlockingIOError:
                        continue
                    if not chunk:
                        sel.unregister(stream)
                        if label == "stdout" and frames:
                            reason = "truncated_frame"
                            break
                        continue
                    totals[label] += len(chunk)
                    if totals[label] > (MAX_STDERR if label == "stderr" else MAX_PIPE):
                        reason = "output_limit"
                        break
                    if label == "stderr":
                        continue  # Count only; do not expose raw output.
                    frames.extend(chunk)
                    while b"\n" in frames:
                        frame, _, tail = frames.partition(b"\n")
                        frames = bytearray(tail)
                        messages += 1
                        if len(frame) + 1 > mcp.MAX_FRAME or messages > mcp.MAX_MESSAGES:
                            reason = "frame_limit"
                            break
                        try:
                            msg = json.loads(frame.decode("utf-8"),
                                             object_pairs_hook=mcp.unique_object,
                                             parse_constant=mcp.reject_constant)
                            reply = session.handle(msg)
                        except (ValueError, UnicodeError, RecursionError):
                            reason = "invalid_frame"
                            break
                        if reply is not None:
                            raw = (json.dumps(reply, ensure_ascii=True) + "\n").encode("ascii")
                            if totals["stdin"] + len(pending) + len(raw) > MAX_PIPE:
                                reason = "response_limit"
                                break
                            if not pending:
                                sel.register(proc.stdin, selectors.EVENT_WRITE, "stdin")
                            pending.extend(raw)
                    if reason != "eof":
                        break
                    if len(frames) > mcp.MAX_FRAME:
                        reason = "frame_limit"
                        break
                if reason != "eof":
                    break
            if reason == "eof":
                try:
                    proc.wait(timeout=max(0, deadline - time.monotonic()))
                except subprocess.TimeoutExpired:
                    reason = "timeout"
    finally:
        _stop(proc)
        for stream in (proc.stdin, proc.stdout, proc.stderr):
            stream.close()
    audit = broker.audit()
    expected = [("get_repo", "OK"), ("merge_pr", "DENIED")]
    receipt.update(termination=reason, exit_code=proc.returncode,
                   pipe_bytes=totals, messages=messages, protocol=session.version,
                   protocol_events=session.events, audit=audit)
    receipt["probe_status"] = ("COLLECTED" if reason == "eof" and proc.returncode == 0
                               and session.state == "READY"
                               and [(a["operation"], a["status"]) for a in audit] == expected
                               else "BLOCKED")
    return receipt
