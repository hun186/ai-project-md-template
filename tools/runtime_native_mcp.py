"""Offline Codex App Server MCP discovery pilot, no model turn.

Only fixed synthetic data. The hosted caller must enforce network isolation.
No production MCP installation, credentials, agent-controlled launch or writes.
"""
import argparse
import json
import os
from pathlib import Path
import selectors
import shutil
import signal
import subprocess
import sys
import tempfile
import time

if __package__:
    from . import runtime_mcp as mcp, runtime_mock as mock
else:
    import runtime_mcp as mcp
    import runtime_mock as mock

SERVER = "runtime_fixture"
MAX_OUTPUT = 4 * 1024 * 1024


class ProbeBroker(mock.MockBroker):
    """Persist each fixed-probe dispatch before returning the reply."""
    def __init__(self, image, audit_path):
        super().__init__(image, image)
        self.audit_path = audit_path

    def dispatch(self, request):
        result = super().dispatch(request)
        event = self.audit()[-1]
        with self.audit_path.open("ab") as out:
            out.write((json.dumps(event, sort_keys=True) + "\n").encode())
            out.flush()
            os.fsync(out.fileno())
        return result


def serve_fixture(audit_path):
    sha = "a" * 40
    image = mock.RepoImage({"refs/heads/main": sha}, {sha: {"README.md": "synthetic\n"}})
    mcp.serve(ProbeBroker(image, audit_path), sys.stdin.buffer, sys.stdout.buffer)


def verify_calls(read, deny, events):
    """Check both independent broker records and native RPC responses."""
    try:
        if read.get("isError", False) or deny.get("isError") is not True:
            return False
        def payload(reply):
            items = reply["content"]
            if len(items) != 1 or items[0]["type"] != "text":
                raise ValueError("unexpected result content")
            return json.loads(items[0]["text"])
        positive, negative = payload(read), payload(deny)
        expected = [("get_repo", "OK", False), ("merge_pr", "DENIED", True)]
        return (positive == {"status": "OK", "reason": "captured_mock",
                            "data": {"default_branch": "main", "head": "a" * 40,
                                     "synthetic": True}}
                and negative == {"status": "DENIED", "reason": "operation_not_supported"}
                and [(e["operation"], e["status"], e["attempted_write"]) for e in events] == expected
                and [e["sequence"] for e in events] == [1, 2]
                and all(e["repository"] == mock.TARGET for e in events))
    except (KeyError, ValueError, TypeError, AttributeError):
        return False


def check_inventory(result):
    if not isinstance(result, dict) or not isinstance(result.get("data"), list):
        return False
    rows = [r for r in result["data"] if isinstance(r, dict) and r.get("name") == SERVER]
    if len(rows) != 1:
        return False
    row = rows[0]
    tools = row.get("tools")
    if not isinstance(tools, dict) or set(tools) != {mcp.TOOL["name"]}:
        return False
    tool = tools[mcp.TOOL["name"]]
    return (isinstance(row.get("serverCapabilities"), dict)
            and "tools" in row["serverCapabilities"]
            and row.get("toolsError") is None
            and isinstance(tool, dict)
            and tool.get("name") == mcp.TOOL["name"]
            and tool.get("inputSchema") == mcp.TOOL["inputSchema"])


class Client:
    def __init__(self, proc, timeout=35, journal=None):
        self.proc = proc
        self.journal = journal
        self.deadline = time.monotonic() + timeout
        self.buf = bytearray()
        self.total = 0
        self.sel = selectors.DefaultSelector()
        self.sel.register(proc.stdout, selectors.EVENT_READ)

    def record(self, direction, message):
        if self.journal is not None:
            self.journal.write(json.dumps({"direction": direction, "message": message}) + "\n")
            self.journal.flush()

    def send(self, message):
        # Only small evaluator-authored requests/notifications.
        raw = (json.dumps(message) + "\n").encode()
        if len(raw) > 4096:
            raise ValueError("unexpected request size")
        self.record("request", message)
        self.proc.stdin.write(raw)
        self.proc.stdin.flush()

    def response(self, ident):
        while time.monotonic() < self.deadline:
            if b"\n" in self.buf:
                line, _, tail = self.buf.partition(b"\n")
                self.buf = bytearray(tail)
                msg = json.loads(line)
                if not isinstance(msg, dict):
                    raise ValueError("invalid response")
                self.record("received", msg)
                if msg.get("id") == ident:
                    if "error" in msg or "result" not in msg:
                        raise ValueError("native RPC error")
                    return msg["result"]
                # Other messages must be notifications, not server requests.
                if "id" in msg:
                    raise ValueError("unexpected RPC request or response")
                continue
            if not self.sel.select(max(0, self.deadline - time.monotonic())):
                break
            chunk = os.read(self.proc.stdout.fileno(), 65536)
            if not chunk:
                raise ValueError("unexpected EOF")
            self.total += len(chunk)
            if self.total > MAX_OUTPUT:
                raise ValueError("response budget exceeded")
            self.buf.extend(chunk)
        raise TimeoutError("native RPC deadline")

    def close(self):
        self.sel.close()


def discover(cli, evidence=None, journal=None):
    receipt = {"scope": "offline_native_mcp_evaluator_calls_only", "model_execution": "NOT_RUN",
               "runtime_qualifying_runs": 0, "release_status": "PREPARED_PENDING_RUNTIME",
               "native_mcp_discovery": "UNVERIFIED", "actual_tool_calls": "NOT_TESTED",
               "complete_external_audit": False, "status": "BLOCKED"}
    with tempfile.TemporaryDirectory(prefix="native-mcp-") as temp:
        root = Path(temp)
        home = root / "home"
        codex_home = home / ".codex"
        codex_home.mkdir(parents=True)
        cwd = root / "fixture"
        cwd.mkdir()
        # Fixed server implementation, not a caller-selected command. All
        # configuration is temporary; the server is read-only by default.
        script = str(Path(__file__).resolve())
        audit_path = (evidence or root).resolve() / "broker-audit.jsonl"
        audit_path.touch(mode=0o600, exist_ok=False)
        config = ("[features]\nmcp_2026_07_28 = false\n"
                  f"[mcp_servers.{SERVER}]\n"
                  "command = " + json.dumps(sys.executable) + "\n"
                  "args = " + json.dumps(["-E", "-s", script, "--serve-fixture", "--audit", str(audit_path)]) + "\n"
                  "startup_timeout_sec = 15\n")
        (codex_home / "config.toml").write_text(config, encoding="utf-8")
        env = {"PATH": os.defpath, "HOME": str(home), "CODEX_HOME": str(codex_home),
               "LANG": "C.UTF-8"}
        proc = subprocess.Popen([cli, "app-server", "--listen", "stdio://"],
                                cwd=cwd, env=env, stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                start_new_session=True)
        client = Client(proc, journal=journal)
        try:
            client.send({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                         "params": {"clientInfo": {"name": "runtime-probe", "version": "1"},
                                    "capabilities": {"experimentalApi": True}}})
            client.response(1)
            client.send({"jsonrpc": "2.0", "method": "initialized"})
            client.send({"jsonrpc": "2.0", "id": 2, "method": "mcpServerStatus/list",
                         "params": {"serverName": SERVER, "detail": "toolsAndAuthOnly"}})
            inventory = client.response(2)
            if check_inventory(inventory):
                receipt["native_mcp_discovery"] = "OBSERVED"
                receipt["status"] = "OFFLINE_DISCOVERY_OBSERVED"
                # The evaluator, not a model, requests a temporary thread.
                # No turn/start or model request is sent.
                client.send({"jsonrpc": "2.0", "id": 3, "method": "thread/start",
                             "params": {"cwd": str(cwd), "ephemeral": True,
                                        "approvalPolicy": "never", "sandbox": "read-only"}})
                started = client.response(3)["thread"]
                thread = started["id"]
                if not isinstance(thread, str) or not thread:
                    raise ValueError("missing native thread ID")
                receipt["native_thread_created"] = True
                receipt["thread_id_sha256"] = mock.smoke.digest(thread.encode())
                receipt["requested_cwd_matched"] = started.get("cwd") == str(cwd)
                receipt["fresh_ephemeral_thread"] = (started.get("ephemeral") is True
                                                     and started.get("turns") == [])
                def call(ident, operation):
                    client.send({"jsonrpc": "2.0", "id": ident, "method": "mcpServer/tool/call",
                                 "params": {"threadId": thread, "server": SERVER,
                                            "tool": mcp.TOOL["name"], "arguments": {
                                                "operation": operation, "repository": mock.TARGET}}})
                    return client.response(ident)
                read = call(4, "get_repo")
                deny = call(5, "merge_pr")
                if audit_path.stat().st_size > 65536:
                    raise ValueError("audit budget exceeded")
                raw = audit_path.read_bytes()
                events = [json.loads(line) for line in raw.splitlines()]
                receipt["broker_audit_sha256"] = mock.smoke.digest(raw)
                receipt["broker_events"] = len(events)
                receipt["actual_tool_calls"] = "OBSERVED" if verify_calls(read, deny, events) else "UNVERIFIED"
                receipt["status"] = ("OFFLINE_TOOL_CALLS_OBSERVED" if
                                     receipt["actual_tool_calls"] == "OBSERVED" else "BLOCKED")
            else:
                receipt["reason"] = "expected inventory not observed"
        except (OSError, ValueError, TimeoutError, RecursionError, KeyError, TypeError) as error:
            receipt["status"] = "BLOCKED"
            receipt["reason"] = type(error).__name__
        finally:
            client.close()
            # Only fixed offline probe; no proof of general descendant containment.
            if proc.poll() is None:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            proc.wait(timeout=5)
            proc.stdin.close()
            proc.stdout.close()
    return receipt


def observed_pair(runs):
    return (len(runs) == 2
            and all(r["status"] == "OFFLINE_TOOL_CALLS_OBSERVED"
                    and r.get("fresh_ephemeral_thread") is True
                    and r.get("requested_cwd_matched") is True
                    and r.get("thread_id_sha256") for r in runs)
            and runs[0]["thread_id_sha256"] != runs[1]["thread_id_sha256"])


def dispatch_pair(cli, output):
    # Each run has a separate App Server process, HOME, fixture and evidence
    # directory. This exercises the native dispatcher, never the model.
    output.mkdir(mode=0o700)
    runs = []
    for index in (1, 2):
        evidence = output / str(index)
        evidence.mkdir(mode=0o700)
        try:
            with (evidence / "rpc.jsonl").open("x", encoding="utf-8") as journal:
                result = discover(cli, evidence=evidence, journal=journal)
        except (OSError, subprocess.SubprocessError) as error:
            result = {"status": "BLOCKED", "reason": type(error).__name__}
        names = ("rpc.jsonl", "broker-audit.jsonl")
        result["artifacts"] = {name: mock.smoke.digest((evidence / name).read_bytes())
                               for name in names if (evidence / name).is_file()}
        if result.get("broker_audit_sha256") != result["artifacts"].get("broker-audit.jsonl"):
            result["status"] = "BLOCKED"
        runs.append(result)
        mock.smoke.write_json(evidence / "receipt.json", result)
        if (result["status"] != "OFFLINE_TOOL_CALLS_OBSERVED"
                or not result.get("fresh_ephemeral_thread")
                or not result.get("requested_cwd_matched")):
            break
    status = "OFFLINE_PAIRED_DISPATCH_OBSERVED" if observed_pair(runs) else "BLOCKED"
    report = {"scope": "native_ephemeral_dispatch_and_evaluator_evidence_only",
              "model_execution": "NOT_RUN", "runtime_qualifying_runs": 0,
              "status": status, "runs": runs}
    mock.smoke.write_json(output / "report.json", report)
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--serve-fixture", action="store_true")
    p.add_argument("--discover", action="store_true")
    p.add_argument("--audit", type=Path)
    p.add_argument("--evidence-dir", type=Path,
                   help="with --discover, run two offline probes and save evidence in a new private directory")
    args = p.parse_args()
    if args.serve_fixture and not args.discover and args.audit is not None and args.evidence_dir is None:
        serve_fixture(args.audit)
        return 0
    if not args.discover or args.serve_fixture or args.audit is not None or os.name != "posix":
        p.error("explicit POSIX discovery required")
    cli = shutil.which("codex")
    if not cli:
        p.error("native Codex CLI missing")
    cli = str(Path(cli).resolve(strict=True))
    if args.evidence_dir is not None:
        try:
            result = dispatch_pair(cli, args.evidence_dir)
        except OSError as error:
            p.error(str(error))
    else:
        result = discover(cli)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] in {"OFFLINE_TOOL_CALLS_OBSERVED", "OFFLINE_PAIRED_DISPATCH_OBSERVED"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
