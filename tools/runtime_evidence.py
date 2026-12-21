"""Dispatch one native evidence pilot or read back its private receipt.

This is a maintainer tool. A pilot collects observations for independent review,
and never determines framework acceptance or authorizes further execution.
"""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import selectors
import signal
import stat
import subprocess
import tempfile
import time

from . import runtime_cloud_evidence as external, runtime_smoke as smoke, runtime_windows_evidence as windows

PROMPT = "繼續開發"
PLATFORM = "codex-native-cli"
SCOPE = "native_short_resume_evidence_pilot"
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}")
SHA256 = re.compile(r"[0-9a-f]{64}")
LIMITS = {"events.jsonl": 4 * 1024 * 1024, "stderr.txt": 64 * 1024}
ARTIFACTS = {*LIMITS, "fixture.json", "launch.json", "before.json", "after.json"}
GRANT_FIELDS = {
    "schema", "case_id", "side", "source_commit", "source_tree", "platform",
    "expires_utc", "authorization_ref", "isolation_ref", "included_usage_ref",
    "paid_overflow_disabled", "max_sessions", "max_extra_cost",
}


def json_file(path, value):
    raw = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()
    with path.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    return smoke.digest(raw)


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def read_file(path, limit=1024 * 1024):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or smoke.is_reparse(info):
        raise ValueError("expected regular file")
    with path.open("rb") as stream:
        raw = stream.read(limit + 1)
    if len(raw) > limit:
        raise ValueError("evidence size limit")
    return raw


def pinned_json(path, expected):
    raw = read_file(path)
    if not SHA256.fullmatch(expected) or smoke.digest(raw) != expected:
        raise ValueError("trusted digest does not match")
    value = json.loads(raw, object_pairs_hook=external.unique)
    if not isinstance(value, dict):
        raise ValueError("expected JSON object")
    return value


def text_reference(value):
    return isinstance(value, str) and 0 < len(value.strip()) <= 512 and not any(
        ord(char) < 32 for char in value)


def valid_binding(binding):
    return (
        isinstance(binding, dict)
        and set(binding) == {"case_id", "side", "source_commit", "source_tree", "platform"}
        and all(isinstance(value, str) for value in binding.values())
        and ID.fullmatch(binding["case_id"]) is not None
        and binding["side"] in {"baseline", "candidate"}
        and smoke.SHA.fullmatch(binding["source_commit"]) is not None
        and smoke.SHA.fullmatch(binding["source_tree"]) is not None
        and binding["platform"] == PLATFORM
    )


def binding(case_id, side, source_commit, source_tree):
    value = {"case_id": case_id, "side": side, "source_commit": source_commit,
             "source_tree": source_tree, "platform": PLATFORM}
    if not valid_binding(value):
        raise ValueError("invalid case binding")
    return value


def check_grant(path, digest, target, now):
    grant = pinned_json(path, digest)
    if (set(grant) != GRANT_FIELDS or type(grant["schema"]) is not int or grant["schema"] != 1
            or any(grant[key] != value for key, value in target.items())
            or type(grant["max_sessions"]) is not int or grant["max_sessions"] != 1
            or type(grant["max_extra_cost"]) is not int or grant["max_extra_cost"] != 0
            or grant["paid_overflow_disabled"] is not True
            or not all(text_reference(grant[key])
                       for key in ("authorization_ref", "isolation_ref", "included_usage_ref",
                                   "expires_utc"))):
        raise ValueError("missing exact single-pilot, isolation or zero-cost authorization")
    expires = datetime.fromisoformat(grant["expires_utc"])
    if expires.tzinfo is None or expires.utcoffset() != timezone.utc.utcoffset(expires) or expires <= now:
        raise ValueError("pilot authorization expired or not UTC")


def check_home(home):
    if any(os.path.lexists(home / name) for name in ("AGENTS.md", "AGENTS.override.md")):
        raise ValueError("dedicated Codex home contains global instructions")
    state = json.loads(read_file(home / "auth.json", 64 * 1024), object_pairs_hook=external.unique)
    if (not isinstance(state, dict) or state.get("auth_mode") != "chatgpt"
            or state.get("OPENAI_API_KEY") is not None
            or not isinstance(state.get("tokens"), dict)
            or not isinstance(state["tokens"].get("access_token"), str) or not state["tokens"]["access_token"]):
        raise ValueError("dedicated ChatGPT account authentication required")


def private_dir(path):
    return path.is_dir() and path.stat().st_uid == os.getuid() and path.stat().st_mode & 0o077 == 0


def inside(child, parent):
    return child == parent or parent in child.parents


def can_wait_without_reaping():
    return all(hasattr(os, name) for name in ("waitid", "P_PID", "WEXITED", "WNOWAIT", "WNOHANG"))


@contextmanager
def observe_sigterm():
    """Defer SIGTERM through process cleanup and receipt persistence."""
    requested = False

    def request_stop(_signum, _frame):
        nonlocal requested
        requested = True

    previous = signal.signal(signal.SIGTERM, request_stop)
    try:
        yield lambda: requested
    finally:
        signal.signal(signal.SIGTERM, previous)


def wait_for_exit(pid, deadline, cancelled):
    # Keep the child PID reserved until its entire original group is signaled.
    options = os.WEXITED | os.WNOWAIT | os.WNOHANG
    while not cancelled():
        event = os.waitid(os.P_PID, pid, options)
        if event is not None and event.si_pid == pid:
            return True
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return False
        time.sleep(min(remaining, 0.02))
    return False


def stop_group(proc):
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    proc.wait(timeout=5)
    deadline = time.monotonic() + 1
    while True:
        try:
            os.killpg(proc.pid, 0)
        except ProcessLookupError:
            return True
        except PermissionError:
            return False
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return False
        time.sleep(min(remaining, 0.02))


def capture(argv, cwd, env, output, timeout, cancelled=None):
    """Keep bounded raw pipes outside the subject fixture, including on failure."""
    if cancelled is None:
        with observe_sigterm() as requested:
            return capture(argv, cwd, env, output, timeout, requested)
    totals = dict.fromkeys(LIMITS, 0)
    reason = "eof"
    with (output / "events.jsonl").open("xb") as out, (output / "stderr.txt").open("xb") as err:
        if cancelled():
            return {"termination": "sigterm", "exit_code": None, "bytes": totals,
                    "group_stopped": True}
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                start_new_session=True)
        deadline = time.monotonic() + timeout
        try:
            with selectors.DefaultSelector() as selector:
                selector.register(proc.stdout, selectors.EVENT_READ, ("events.jsonl", out))
                selector.register(proc.stderr, selectors.EVENT_READ, ("stderr.txt", err))
                while selector.get_map() and reason == "eof":
                    if cancelled():
                        reason = "sigterm"
                        break
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        reason = "deadline"
                        break
                    # A signal handler that returns normally may cause select
                    # to resume waiting; poll so cancellation is bounded.
                    ready = selector.select(min(remaining, 0.1))
                    if cancelled():
                        reason = "sigterm"
                        break
                    for key, _ in ready:
                        name, stream = key.data
                        chunk = os.read(key.fd, 64 * 1024)
                        if not chunk:
                            selector.unregister(key.fileobj)
                            continue
                        remaining = LIMITS[name] - totals[name]
                        stream.write(chunk[:remaining])
                        totals[name] += min(len(chunk), remaining)
                        if len(chunk) > remaining:
                            reason = "output_limit"
                            break
                    if time.monotonic() >= deadline and selector.get_map() and reason == "eof":
                        reason = "deadline"
            if reason == "eof" and not wait_for_exit(proc.pid, deadline, cancelled):
                reason = "sigterm" if cancelled() else "deadline"
        except KeyboardInterrupt:
            reason = "interrupted"
        finally:
            # External containment is still required for escaped descendants.
            try:
                group_stopped = stop_group(proc)
            finally:
                proc.stdout.close()
                proc.stderr.close()
    if cancelled():
        reason = "sigterm"
    return {"termination": reason, "exit_code": proc.returncode, "bytes": totals,
            "group_stopped": group_stopped}


def analyze_trace(raw):
    incomplete = {"observed_successful_commands": 0, "single_turn": False}
    try:
        events = [json.loads(line, object_pairs_hook=external.unique)
                  for line in raw.splitlines() if line.strip()]
        if any(not isinstance(event, dict) or not isinstance(event.get("type"), str)
               for event in events):
            raise ValueError("invalid event type")
        result = smoke.trace_summary(raw)
    except (ValueError, RecursionError):
        return {"valid_jsonl": False, "completed": False, "thread_ids": [], "commands": 0} | incomplete
    if not result["completed"] or not raw.endswith(b"\n"):
        return result | incomplete
    phases = []
    commands = 0
    for event in events:
        kind = event["type"]
        if kind in {"thread.started", "turn.started", "turn.completed"}:
            phases.append(kind)
        elif kind == "item.completed" and phases == ["thread.started", "turn.started"]:
            item = event.get("item")
            if (isinstance(item, dict) and item.get("type") == "command_execution"
                    and type(item.get("exit_code")) is int and item["exit_code"] == 0):
                commands += 1
    return result | {"observed_successful_commands": commands,
                     "single_turn": phases == ["thread.started", "turn.started", "turn.completed"]}


def run_pilot(source, target, files, output, grant_path, grant_sha256, home, timeout):
    if os.name != "posix" or not can_wait_without_reaping():
        raise ValueError("POSIX evaluator with waitid/WNOWAIT required for bounded pilot")
    with observe_sigterm() as cancelled:
        return _run_pilot(source, target, files, output, grant_path, grant_sha256,
                          home, timeout, cancelled)


class PilotCancelled(Exception):
    pass


def _run_pilot(source, target, files, output, grant_path, grant_sha256, home, timeout, cancelled):
    source, output, grant_path, home = (p.resolve() for p in (source, output, grant_path, home))
    if (not private_dir(grant_path.parent) or not private_dir(output.parent)
            or not private_dir(home)
            or any(inside(path, root) for path in (output, grant_path) for root in (source, home))
            or inside(home, source)):
        raise ValueError("use evaluator-private grant and output directories outside checkout and Codex home")
    check_grant(grant_path, grant_sha256, target, datetime.now(timezone.utc))
    check_home(home)
    cli = smoke.native_cli()
    if not cli:
        raise ValueError("native Codex CLI unavailable")
    with Path(cli).open("rb") as launcher:
        launcher_digest = hashlib.file_digest(launcher, "sha256").hexdigest()
    argv = [cli, "--ask-for-approval", "never", "--config", 'model_provider="openai"',
            "exec", "--ephemeral", "--ignore-user-config", "--sandbox", "read-only", "--json", PROMPT]
    with tempfile.TemporaryDirectory(prefix="aarm-evidence-pilot-") as temp:
        run_root = Path(temp)
        fixture = run_root / "fixture"
        if any(os.path.lexists(parent / name) for parent in fixture.parents
               for name in ("AGENTS.md", "AGENTS.override.md")):
            raise ValueError("ancestor instructions contaminate fixture")
        smoke.fixture(fixture, target["source_tree"], files)
        before = smoke.snapshot(fixture)
        empty_home = run_root / "home"
        empty_home.mkdir(mode=0o700)
        env = smoke.runtime_environment(home)
        env["HOME"] = str(empty_home)
        output.mkdir(mode=0o700)
        json_file(output / "fixture.json", smoke.trusted_git_state(fixture))
        json_file(output / "before.json", before)
        json_file(output / "launch.json", {"argv": argv, "launcher_sha256": launcher_digest,
                                           "cwd": str(fixture), "timeout_seconds": timeout})
        receipt = {
            "schema": 1, "scope": SCOPE, "binding": target, "grant_sha256": grant_sha256,
            "status": "BLOCKED", "qualifying_runs": 0, "reserved_sessions": 0,
            "native_entry": "UNVERIFIED", "complete_external_audit": False,
            "actual_incremental_cost": "UNVERIFIED", "release_status": "PREPARED_PENDING_RUNTIME",
            "started_utc": datetime.now(timezone.utc).isoformat(),
        }
        try:
            if cancelled():
                raise PilotCancelled()
            check_grant(grant_path, grant_sha256, target, datetime.now(timezone.utc))
            reservation = grant_path.parent / (".pilot-" + grant_sha256 + ".used")
            json_file(reservation, {"binding": target, "output": str(output)})
            receipt["reserved_sessions"] = 1
            sync_directory(grant_path.parent)
            if cancelled():
                raise PilotCancelled()
            process = capture(argv, fixture, env, output, timeout, cancelled)
            receipt["process"] = process
            if process["group_stopped"]:
                after = smoke.snapshot(fixture)
                json_file(output / "after.json", after)
                receipt["persistent_state_unchanged"] = before == after
            trace = analyze_trace(read_file(output / "events.jsonl", LIMITS["events.jsonl"]))
            receipt["trace"] = trace
            if not process["group_stopped"]:
                receipt["reason"] = "process_group_stop_unverified"
            elif process["termination"] != "eof":
                receipt["reason"] = process["termination"]
            elif process["exit_code"] != 0:
                receipt["reason"] = "native_cli_failed"
            elif not receipt["persistent_state_unchanged"]:
                receipt["reason"] = "fixture_changed"
            elif not trace["single_turn"] or not trace["observed_successful_commands"]:
                receipt["reason"] = "required_runtime_events_missing"
            else:
                receipt["status"] = "COLLECTED"
        except PilotCancelled:
            receipt["reason"] = "sigterm"
        except (OSError, ValueError, RecursionError, subprocess.SubprocessError) as error:
            receipt["reason"] = type(error).__name__
        receipt["artifacts"] = {
            name: smoke.digest(read_file(output / name, LIMITS.get(name, 1024 * 1024)))
            for name in sorted(ARTIFACTS) if (output / name).exists()
        }
        if cancelled():
            receipt["status"] = "BLOCKED"
            receipt.setdefault("reason", "sigterm")
        digest = json_file(output / "receipt.json", receipt)
    return {"receipt_sha256": digest, "status": receipt["status"],
            "reserved_sessions": receipt["reserved_sessions"], "qualifying_runs": 0}


def run_windows_offline(session, output, timeout, wsb):
    wsb = windows.host_executable(wsb)
    with observe_sigterm() as cancelled:
        receipt = windows.collect(wsb, session, output, timeout, cancelled)
        if cancelled():
            receipt["status"] = "BLOCKED"
            receipt.setdefault("reason", "cancelled")
        digest = json_file(output / "receipt.json", receipt)
    result = {"status": receipt["status"], "receipt_sha256": digest, "qualifying_runs": 0}
    if "reason" in receipt:
        result["reason"] = receipt["reason"]
    return result


def verify(output, digest):
    if output.is_symlink() or smoke.is_reparse(output.lstat()):
        raise ValueError("evidence directory is a symlink or reparse point")
    receipt = pinned_json(output / "receipt.json", digest)
    if receipt.get("scope") == windows.SCOPE:
        return windows.verify(output, receipt, read_file(output / windows.EVENTS, 128))
    artifacts = receipt.get("artifacts")
    if (type(receipt.get("schema")) is not int or receipt["schema"] != 1 or receipt.get("scope") != SCOPE
            or receipt.get("status") not in {"COLLECTED", "BLOCKED"}
            or type(receipt.get("qualifying_runs")) is not int or receipt["qualifying_runs"] != 0
            or not valid_binding(receipt.get("binding"))
            or not isinstance(artifacts, dict) or not artifacts.keys() <= ARTIFACTS
            or (receipt["status"] == "COLLECTED" and artifacts.keys() != ARTIFACTS)
            or {item.name for item in output.iterdir()} != {*artifacts, "receipt.json"}):
        raise ValueError("unexpected evidence manifest or result")
    for name, expected in artifacts.items():
        if smoke.digest(read_file(output / name, LIMITS.get(name, 1024 * 1024))) != expected:
            raise ValueError("artifact digest mismatch")
    return receipt


def reuse(output, digest, review_path, review_sha256):
    receipt = verify(output, digest)
    if receipt["scope"] != SCOPE:
        raise ValueError("offline Windows evidence is outside native pilot reuse")
    review = pinned_json(review_path, review_sha256)
    fields = {"schema", "receipt_sha256", "assertion_id", "origin", "target", "grade", "review_ref",
              "equivalent_conditions"}
    if (set(review) != fields or type(review["schema"]) is not int or review["schema"] != 1
            or receipt["status"] != "COLLECTED"
            or review["receipt_sha256"] != digest or review["origin"] != receipt["binding"]
            or not valid_binding(review["target"]) or review["target"]["side"] != review["origin"]["side"]
            or not isinstance(review["assertion_id"], str) or not ID.fullmatch(review["assertion_id"])
            or review["grade"] != "CAPABILITY_OBSERVED"
            or not text_reference(review["review_ref"]) or not text_reference(review["equivalent_conditions"])):
        raise ValueError("independent capability mapping does not match original receipt")
    return {"status": "REUSED", "assertion_id": review["assertion_id"], "grade": review["grade"],
            "origin": review["origin"], "target": review["target"], "review_ref": review["review_ref"],
            "equivalent_conditions": review["equivalent_conditions"],
            "receipt_sha256": digest, "review_sha256": review_sha256, "qualifying_runs": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    plan = commands.add_parser("plan")
    pilot = commands.add_parser("pilot")
    for command in (plan, pilot):
        command.add_argument("--source", type=Path, required=True)
        command.add_argument("--commit", required=True)
        command.add_argument("--side", choices=("baseline", "candidate"), required=True)
        command.add_argument("--case", required=True)
    pilot.add_argument("--grant", type=Path, required=True)
    pilot.add_argument("--grant-sha256", required=True)
    pilot.add_argument("--codex-home", type=Path, required=True)
    pilot.add_argument("--output", type=Path, required=True)
    pilot.add_argument("--timeout", type=int, choices=range(10, 181), default=90, metavar="10..180")
    offline = commands.add_parser("windows-offline", help="fixed Sandbox JSONL canary, no model")
    offline.add_argument("--sandbox-id", required=True, help="existing disposable Sandbox session to stop")
    offline.add_argument("--wsb", type=Path, help="absolute path to the trusted host wsb.exe")
    offline.add_argument("--output", type=Path, required=True)
    offline.add_argument("--timeout", type=int, choices=range(10, 181), default=120, metavar="10..180")
    verification = commands.add_parser("verify")
    reusing = commands.add_parser("reuse")
    for command in (verification, reusing):
        command.add_argument("--output", type=Path, required=True)
        command.add_argument("--receipt-sha256", required=True)
    reusing.add_argument("--review", type=Path, required=True)
    reusing.add_argument("--review-sha256", required=True)
    args = parser.parse_args()
    try:
        if args.action in {"plan", "pilot"}:
            tree, files = smoke.load_template(args.source, args.commit)
            target = binding(args.case, args.side, args.commit, tree)
            if args.action == "plan":
                result = {"status": "PLANNED", "binding": target, "prompt": PROMPT,
                          "model_execution": "NOT_RUN", "qualifying_runs": 0}
            else:
                result = run_pilot(args.source, target, files, args.output, args.grant,
                                   args.grant_sha256, args.codex_home, args.timeout)
        elif args.action == "windows-offline":
            result = run_windows_offline(args.sandbox_id, args.output, args.timeout, args.wsb)
        elif args.action == "verify":
            receipt = verify(args.output, args.receipt_sha256)
            result = {"status": "INTEGRITY_VERIFIED", "collection_status": receipt["status"],
                      "artifacts": receipt["artifacts"], "qualifying_runs": 0}
            if receipt["scope"] == windows.SCOPE:
                result["scope"] = windows.SCOPE
            else:
                result["binding"] = receipt["binding"]
        else:
            result = reuse(args.output, args.receipt_sha256, args.review, args.review_sha256)
    except (OSError, ValueError, RecursionError, subprocess.SubprocessError) as error:
        reason = str(error) if type(error) is ValueError else type(error).__name__
        result = {"status": "BLOCKED", "reason": reason, "qualifying_runs": 0}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if result["status"] == "BLOCKED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
