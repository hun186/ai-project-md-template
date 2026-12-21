"""Collect one fixed offline JSONL record through the Windows Sandbox control channel."""

import base64
import json
import os
from pathlib import Path
import subprocess
import time
import uuid

from . import runtime_cloud_evidence as external, runtime_smoke as smoke


SCOPE = "windows_sandbox_offline_jsonl"
EVENTS = "events.jsonl"
TAG = 1 << 24
CHUNK = 3


def expected_event(run_id):
    event = {"type": "wsb.offline", "run": run_id, "sample": "取證"}
    return (json.dumps(event, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


def encoded(script):
    return base64.b64encode(script.encode("utf-16le")).decode("ascii")


def guest_command(run_id, payload, offset=None):
    # Only host-generated hex, integers and base64 are put into the guest command.
    # The guest Temp file is never mapped back to the host or used as a host path.
    script = ("$ErrorActionPreference='Stop'; "
              f"$file=[IO.Path]::Combine([IO.Path]::GetTempPath(),'aarm-{run_id}.jsonl'); ")
    if offset is None:
        data = base64.b64encode(payload).decode("ascii")
        child = encoded(f"$b=[Convert]::FromBase64String('{data}'); "
                        "[Console]::OpenStandardOutput().Write($b,0,$b.Length)")
        script += f"""
        $info=[Diagnostics.ProcessStartInfo]::new()
        $info.FileName="$PSHOME\\powershell.exe"
        $info.Arguments='-NoLogo -NoProfile -NonInteractive -EncodedCommand {child}'
        $info.UseShellExecute=$false
        $info.RedirectStandardOutput=$true
        $process=[Diagnostics.Process]::Start($info)
        $out=[IO.File]::Open($file,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
        try {{
            $pipe=$process.StandardOutput.BaseStream
            $total=0
            while (($byte=$pipe.ReadByte()) -ge 0) {{
                if ($total -ge {len(payload)}) {{ throw 'stdout limit' }}
                $out.WriteByte([byte]$byte)
                $total++
            }}
            if (!$process.WaitForExit(3000) -or $process.ExitCode -ne 0 -or $total -ne {len(payload)}) {{
                throw 'synthetic child failed'
            }}
            $out.Flush($true)
        }} finally {{ $out.Dispose(); $process.Dispose() }}
        exit ({TAG} + $total)
        """
    else:
        size = min(CHUNK, len(payload) - offset)
        script += f"""
        $inputFile=[IO.File]::OpenRead($file)
        try {{
            if ($inputFile.Length -ne {len(payload)}) {{ throw 'unexpected stdout length' }}
            $inputFile.Position={offset}
            $value=0
            for ($i=0; $i -lt {size}; $i++) {{
                $byte=$inputFile.ReadByte()
                if ($byte -lt 0) {{ throw 'truncated stdout' }}
                $value=$value -bor ($byte -shl (8*$i))
            }}
        }} finally {{ $inputFile.Dispose() }}
        exit ({TAG} + $value)
        """
    return "powershell.exe -NoLogo -NoProfile -NonInteractive -EncodedCommand " + encoded(script)


def session_ids(raw):
    records = json.loads(raw, object_pairs_hook=external.unique)
    if isinstance(records, dict):
        containers = [value for key, value in records.items()
                      if key.casefold() in {"windowssandboxenvironments", "sandboxes", "sessions"}]
        records = containers[0] if len(containers) == 1 else None
    if not isinstance(records, list):
        raise ValueError("unrecognized wsb session list")
    ids = set()
    for entry in records:
        if isinstance(entry, dict):
            keys = [key for key in entry if key.casefold() in {"id", "sandboxid", "sessionid"}]
            if len(keys) != 1:
                raise ValueError("ambiguous wsb session ID")
            entry = entry[keys[0]]
        if not isinstance(entry, str):
            raise ValueError("missing wsb session ID")
        session_id = str(uuid.UUID(entry))
        if session_id in ids:
            raise ValueError("duplicate wsb session ID")
        ids.add(session_id)
    return ids


def invoke(wsb, args, timeout):
    if timeout <= 0:
        raise subprocess.TimeoutExpired(args, timeout)
    return subprocess.run([wsb, *args], stdin=subprocess.DEVNULL, capture_output=True, timeout=timeout)


def list_sessions(wsb, timeout):
    result = invoke(wsb, ["list", "--raw"], timeout)
    result.check_returncode()
    return session_ids(result.stdout)


def frame(wsb, session, command, deadline):
    result = invoke(wsb, ["exec", "--id", session, "-c", command, "-r", "ExistingLogin", "--raw"],
                    deadline - time.monotonic())
    raw = json.loads(result.stdout, object_pairs_hook=external.unique)
    code = raw["ExitCode"] if isinstance(raw, dict) and raw.keys() == {"ExitCode"} else None
    if type(code) is not int or not TAG <= code < 2 * TAG or result.returncode not in (0, code):
        raise ValueError("invalid wsb exit-code frame")
    return code - TAG


def stop(wsb, session):
    deadline = time.monotonic() + 15
    result = invoke(wsb, ["stop", "--id", session], deadline - time.monotonic())
    result.check_returncode()
    while session in list_sessions(wsb, deadline - time.monotonic()):
        time.sleep(0.2)
    return True


def collect(wsb, session, output, timeout, cancelled):
    session = str(uuid.UUID(session))
    if cancelled() or session not in list_sessions(wsb, min(10, timeout)):
        raise ValueError("specified disposable Sandbox session unavailable")
    output.mkdir(mode=0o700)
    run_id = uuid.uuid4().hex
    expected = expected_event(run_id)
    captured = bytearray()
    deadline = time.monotonic() + timeout
    receipt = {"schema": 1, "scope": SCOPE, "status": "BLOCKED", "session_id": session,
               "run_id": run_id, "model_execution": "NOT_RUN", "qualifying_runs": 0,
               "reserved_sessions": 0, "sandbox_stopped": False, "artifacts": {}}
    try:
        if cancelled():
            raise InterruptedError()
        size = frame(wsb, session, guest_command(run_id, expected), deadline)
        if size != len(expected):
            raise ValueError("unexpected stdout length")
        for offset in range(0, size, CHUNK):
            if cancelled():
                raise InterruptedError()
            value = frame(wsb, session, guest_command(run_id, expected, offset), deadline)
            width = min(CHUNK, size - offset)
            if value >= 1 << (8 * width):
                raise ValueError("invalid final wsb frame width")
            captured.extend(value.to_bytes(width, "little"))
        if captured != expected:
            raise ValueError("JSONL does not match the host challenge")
    except subprocess.TimeoutExpired:
        receipt["reason"] = "deadline"
    except (InterruptedError, KeyboardInterrupt):
        receipt["reason"] = "cancelled"
    except (OSError, ValueError, RecursionError, subprocess.SubprocessError) as error:
        receipt["reason"] = type(error).__name__
    finally:
        try:
            receipt["sandbox_stopped"] = stop(wsb, session)
        except (OSError, ValueError, RecursionError, subprocess.SubprocessError, KeyboardInterrupt):
            receipt["reason"] = "sandbox_stop_unverified"

    if cancelled():
        receipt.setdefault("reason", "cancelled")
    if receipt["sandbox_stopped"] and "reason" not in receipt:
        receipt["status"] = "OFFLINE_CAPTURED"
    with (output / EVENTS).open("xb") as stream:
        stream.write(captured)
        stream.flush()
        os.fsync(stream.fileno())
    receipt["artifacts"][EVENTS] = smoke.digest(captured)
    return receipt


def host_executable(wsb):
    if os.name != "nt":
        raise ValueError("Windows host with the existing wsb.exe is required")
    wsb = wsb or Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "wsb.exe"
    if not wsb.is_absolute() or wsb.name.lower() != "wsb.exe" or not wsb.is_file():
        raise ValueError("provide the absolute path to the trusted host wsb.exe")
    return wsb


def verify(output, receipt, raw):
    run_id = receipt.get("run_id")
    if not isinstance(run_id, str) or uuid.UUID(hex=run_id).hex != run_id:
        raise ValueError("invalid host challenge")
    expected = expected_event(run_id)
    artifacts = receipt.get("artifacts")
    status = receipt.get("status")
    if (type(receipt.get("schema")) is not int or receipt["schema"] != 1
            or type(receipt.get("qualifying_runs")) is not int or receipt["qualifying_runs"] != 0
            or type(receipt.get("reserved_sessions")) is not int or receipt["reserved_sessions"] != 0
            or receipt.get("model_execution") != "NOT_RUN" or status not in {"BLOCKED", "OFFLINE_CAPTURED"}
            or not isinstance(artifacts, dict) or artifacts.keys() != {EVENTS}
            or {path.name for path in output.iterdir()} != {EVENTS, "receipt.json"}):
        raise ValueError("unexpected Windows offline evidence manifest")
    if (len(raw) > len(expected) or smoke.digest(raw) != artifacts[EVENTS]
            or (status == "OFFLINE_CAPTURED" and (receipt.get("sandbox_stopped") is not True or raw != expected))):
        raise ValueError("Windows offline evidence does not match receipt")
    return receipt
