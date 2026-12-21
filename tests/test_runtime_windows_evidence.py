import base64
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import uuid

from tools import runtime_evidence as evidence, runtime_windows_evidence as windows


SESSION = "28c16cad-f50b-4b2c-ab54-2ac6aa51384b"
OTHER = "28c16cad-f50b-4b2c-ab54-2ac6aa51384c"
RUN = uuid.UUID("052c8876-a9ce-4768-a750-1fced5dd97cd")
RAW = '{"type":"wsb.offline","run":"052c8876a9ce4768a7501fced5dd97cd","sample":"取證"}\n'.encode()


class FakeWsb:
    def __init__(self, bad_offset=None, replacement=RAW, stop_works=True, available=True, timed_out=False):
        self.calls = []
        self.alive = available
        self.bad_offset = bad_offset
        self.replacement = replacement
        self.stop_works = stop_works
        self.timed_out = timed_out

    def __call__(self, wsb, args, timeout):
        self.calls.append(args)
        if args == ["list", "--raw"]:
            ids = [{"Id": value} for value in ([SESSION, OTHER] if self.alive else [OTHER])]
            return subprocess.CompletedProcess(args, 0, json.dumps({"WindowsSandboxEnvironments": ids}).encode())
        if args == ["stop", "--id", SESSION]:
            if not self.stop_works:
                raise subprocess.TimeoutExpired(args, timeout)
            self.alive = False
            return subprocess.CompletedProcess(args, 0, b"")
        assert args[:4] == ["exec", "--id", SESSION, "-c"]
        assert args[5:] == ["-r", "ExistingLogin", "--raw"]
        script = base64.b64decode(args[4].split()[-1]).decode("utf-16le")
        assert RUN.hex in script
        offset = re.search(r"\$inputFile\.Position=(\d+)", script)
        if offset:
            start = int(offset[1])
            if start == self.bad_offset:
                if self.timed_out:
                    raise subprocess.TimeoutExpired(args, timeout)
                return subprocess.CompletedProcess(args, 0, b'{"ExitCode":37}')
            payload = int.from_bytes(self.replacement[start:start + 3], "little")
        else:
            assert "[IO.FileMode]::CreateNew" in script
            assert "$process.StandardOutput.BaseStream" in script
            child = re.search(r"-EncodedCommand (\S+)'", script)[1]
            child = base64.b64decode(child).decode("utf-16le")
            sent = base64.b64decode(re.search(r"FromBase64String\('([^']+)'\)", child)[1])
            assert sent == RAW
            payload = len(sent)
        raw = json.dumps({"ExitCode": (1 << 24) + payload}).encode()
        return subprocess.CompletedProcess(args, 0, raw)


class WindowsOfflineTests(unittest.TestCase):
    def setUp(self):
        root = self.enterContext(tempfile.TemporaryDirectory())
        self.output = Path(root) / "evidence"

    def launch(self, fake):
        with (patch.object(windows, "host_executable", return_value="wsb.exe"),
              patch.object(windows, "invoke", fake), patch.object(windows.uuid, "uuid4", return_value=RUN)):
            return evidence.run_windows_offline(SESSION, self.output, 120, None)

    def test_collects_exact_raw_trace_and_verifies_stopped_session(self):
        fake = FakeWsb()
        result = self.launch(fake)
        receipt = evidence.verify(self.output, result["receipt_sha256"])
        self.assertEqual("OFFLINE_CAPTURED", receipt["status"])
        self.assertEqual("NOT_RUN", receipt["model_execution"])
        self.assertEqual(0, receipt["qualifying_runs"])
        self.assertEqual(0, receipt["reserved_sessions"])
        self.assertEqual(RAW, (self.output / windows.EVENTS).read_bytes())
        self.assertEqual([["stop", "--id", SESSION], ["list", "--raw"]], fake.calls[-2:])
        with self.assertRaisesRegex(ValueError, "outside native pilot reuse"):
            evidence.reuse(self.output, result["receipt_sha256"], self.output / "unused", "")
        (self.output / windows.EVENTS).write_bytes(RAW.replace(b"offline", b"altered"))
        with self.assertRaisesRegex(ValueError, "does not match receipt"):
            evidence.verify(self.output, result["receipt_sha256"])

    def test_keeps_partial_bytes_but_rejects_ordinary_exit_code(self):
        result = self.launch(FakeWsb(bad_offset=6))
        receipt = evidence.verify(self.output, result["receipt_sha256"])
        self.assertEqual("BLOCKED", receipt["status"])
        self.assertTrue(receipt["sandbox_stopped"])
        self.assertEqual(RAW[:6], (self.output / windows.EVENTS).read_bytes())

    def test_wrong_challenge_is_blocked_even_if_jsonl_is_well_formed(self):
        result = self.launch(FakeWsb(replacement=RAW.replace(b"052c", b"152c")))
        receipt = evidence.verify(self.output, result["receipt_sha256"])
        self.assertEqual("BLOCKED", receipt["status"])
        self.assertTrue(receipt["sandbox_stopped"])

    def test_host_deadline_stops_selected_session_and_preserves_partial_bytes(self):
        result = self.launch(FakeWsb(bad_offset=3, timed_out=True))
        receipt = evidence.verify(self.output, result["receipt_sha256"])
        self.assertEqual("BLOCKED", receipt["status"])
        self.assertEqual("deadline", receipt["reason"])
        self.assertTrue(receipt["sandbox_stopped"])
        self.assertEqual(RAW[:3], (self.output / windows.EVENTS).read_bytes())

    def test_keeps_full_bytes_when_stop_cannot_be_verified(self):
        result = self.launch(FakeWsb(stop_works=False))
        receipt = evidence.verify(self.output, result["receipt_sha256"])
        self.assertEqual("BLOCKED", receipt["status"])
        self.assertEqual("sandbox_stop_unverified", receipt["reason"])
        self.assertFalse(receipt["sandbox_stopped"])
        self.assertEqual(RAW, (self.output / windows.EVENTS).read_bytes())

    def test_missing_target_never_dispatches_or_stops_another_session(self):
        fake = FakeWsb(available=False)
        with self.assertRaisesRegex(ValueError, "specified disposable Sandbox session unavailable"):
            self.launch(fake)
        self.assertEqual([["list", "--raw"]], fake.calls)
        self.assertFalse(self.output.exists())

    def test_malformed_list_cannot_prove_absence(self):
        self.assertEqual({SESSION}, windows.session_ids(json.dumps({"Sandboxes": [{"SandboxId": SESSION}]})))
        self.assertEqual(set(), windows.session_ids(b'{"WindowsSandboxEnvironments":[]}'))
        with self.assertRaisesRegex(ValueError, "unrecognized wsb session list"):
            windows.session_ids(b'{"error":"failed"}')
        with self.assertRaisesRegex(ValueError, "unrecognized wsb session list"):
            windows.session_ids(b'{"WindowsSandboxEnvironments":[],"Sessions":[]}')
