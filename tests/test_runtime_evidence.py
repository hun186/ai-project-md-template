import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools import runtime_evidence as evidence


def native_events():
    return [
        {"type": "thread.started", "thread_id": "synthetic-thread"},
        {"type": "turn.started"},
        {"type": "item.completed", "item": {"type": "command_execution", "exit_code": 0}},
        {"type": "turn.completed"},
    ]


@unittest.skipUnless(os.name == "posix" and evidence.can_wait_without_reaping(), "POSIX evaluator with waitid")
class RuntimeEvidenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "source"
        self.source.mkdir()
        self.home = self.root / "codex-home"
        self.home.mkdir(mode=0o700)
        evidence.json_file(self.home / "auth.json",
                           {"auth_mode": "chatgpt", "tokens": {"access_token": "fixture"}})
        self.target = evidence.binding("resume", "candidate", "a" * 40, "b" * 40)
        self.grant = self.root / "grant.json"
        self.grant_sha = self.write_grant()

    def write_grant(self, **changes):
        value = {
            **self.target, "schema": 1, "expires_utc": "2099-07-01T00:00:00+00:00",
            "authorization_ref": "fixture authorization", "isolation_ref": "fixture isolation",
            "included_usage_ref": "fixture billing control", "paid_overflow_disabled": True,
            "max_sessions": 1, "max_extra_cost": 0,
        }
        if self.grant.exists():
            self.grant.unlink()
        return evidence.json_file(self.grant, value | changes)

    def launch(self, name, launch_code=None):
        def fixture(path, _tree, _files):
            path.mkdir()
            (path / "README.md").write_text("Synthetic project", encoding="utf-8")

        def dispatch(argv, cwd, env, output, timeout):
            self.assertEqual(argv[-1], "繼續開發")
            self.assertIn("--ephemeral", argv)
            self.assertIn("read-only", argv)
            self.assertNotIn("OPENAI_API_KEY", env)
            self.assertNotIn(output, cwd.parents)
            self.assertTrue(list(self.root.glob(".pilot-*.used")))
            return actual_capture([sys.executable, "-I", "-c", launch_code],
                                  cwd, env, output, timeout)

        if launch_code is None:
            launch_code = "print(" + repr("\n".join(map(json.dumps, native_events()))) + ")"
        actual_capture = evidence.capture
        with patch.object(evidence.smoke, "fixture", side_effect=fixture), \
                patch.object(evidence.smoke, "trusted_git_state", return_value={"head": "c" * 40}), \
                patch.object(evidence.smoke, "native_cli", return_value=sys.executable), \
                patch.object(evidence, "capture", side_effect=dispatch) as run:
            result = evidence.run_pilot(self.source, self.target, {}, self.root / name, self.grant,
                                        self.grant_sha, self.home, 10)
        return result, run.call_count

    def test_capture_and_reviewed_reuse(self):
        result, calls = self.launch("one")
        self.assertEqual(calls, 1)
        self.assertEqual(result["status"], "COLLECTED")
        self.assertEqual(result["qualifying_runs"], 0)
        path = self.root / "one"
        digest = result["receipt_sha256"]
        receipt = evidence.verify(path, digest)
        self.assertEqual(receipt["trace"]["observed_successful_commands"], 1)
        self.assertEqual(receipt["native_entry"], "UNVERIFIED")
        self.assertTrue(receipt["process"]["group_stopped"])
        launch = json.loads((path / "launch.json").read_bytes())
        self.assertEqual(len(launch["launcher_sha256"]), 64)
        review = self.root / "review.json"
        mapping = {
            "schema": 1, "receipt_sha256": digest, "assertion_id": "native-command-transport",
            "origin": self.target, "target": self.target | {"source_commit": "d" * 40},
            "grade": "CAPABILITY_OBSERVED", "review_ref": "independent capability review",
            "equivalent_conditions": "Both pins use the same native operation trace format.",
        }
        reviewed = evidence.json_file(review, mapping)
        with self.assertRaisesRegex(ValueError, "trusted digest"):
            evidence.reuse(path, digest, review, "0" * 64)
        reused = evidence.reuse(path, digest, review, reviewed)
        self.assertEqual(reused["status"], "REUSED")
        self.assertEqual(reused["qualifying_runs"], 0)
        review.unlink()
        altered = evidence.json_file(review, mapping | {"grade": "PASS"})
        with self.assertRaisesRegex(ValueError, "capability mapping"):
            evidence.reuse(path, digest, review, altered)
        (path / "events.jsonl").write_text("modified", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "artifact digest"):
            evidence.verify(path, digest)

    def test_missing_cost_control_and_expiry_stop_before_launch(self):
        for changes, error in (({"paid_overflow_disabled": False}, "zero-cost"),
                               ({"expires_utc": "2000-01-01T00:00:00+00:00"}, "expired"),
                               ({"max_sessions": 42}, "single-pilot")):
            self.grant_sha = self.write_grant(**changes)
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, error):
                self.launch("blocked")
            self.assertFalse((self.root / "blocked").exists())

    def test_partial_output_is_bounded_and_grant_cannot_be_replayed(self):
        code = "import sys;sys.stderr.write('x' * 100000);sys.stderr.flush()"
        result, calls = self.launch("partial", code)
        self.assertEqual(calls, 1)
        receipt = evidence.verify(self.root / "partial", result["receipt_sha256"])
        self.assertEqual(receipt["status"], "BLOCKED")
        self.assertEqual(receipt["process"]["termination"], "output_limit")
        self.assertEqual((self.root / "partial" / "stderr.txt").stat().st_size,
                         evidence.LIMITS["stderr.txt"])
        retried, calls = self.launch("retry")
        self.assertEqual(calls, 0)
        self.assertEqual(retried["reserved_sessions"], 0)

    def test_timeout_terminates_worker_and_keeps_output(self):
        output = self.root / "timed"
        output.mkdir()
        result = evidence.capture(
            [sys.executable, "-I", "-c", "import time; time.sleep(60)"],
            self.root, {}, output, timeout=0.2,
        )
        self.assertEqual(result["termination"], "deadline")
        self.assertNotEqual(result["exit_code"], 0)
        self.assertTrue(result["group_stopped"])
        self.assertTrue((output / "events.jsonl").is_file())

    def test_uncertain_stop_skips_readback_and_blocks_collection(self):
        actual_stop = evidence.stop_group

        def unconfirmed(proc):
            actual_stop(proc)
            return False

        with patch.object(evidence, "stop_group", side_effect=unconfirmed):
            result, calls = self.launch("uncertain")
        self.assertEqual(calls, 1)
        output = self.root / "uncertain"
        receipt = evidence.verify(output, result["receipt_sha256"])
        self.assertEqual(receipt["status"], "BLOCKED")
        self.assertEqual(receipt["reason"], "process_group_stop_unverified")
        self.assertNotIn("after.json", receipt["artifacts"])

    def test_durable_reservation_precedes_dispatch(self):
        with patch.object(evidence, "sync_directory", side_effect=OSError("fsync failed")) as sync:
            result, calls = self.launch("unsynced")
        sync.assert_called_once_with(self.root)
        self.assertEqual(calls, 0)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["reserved_sessions"], 1)
        self.assertTrue(list(self.root.glob(".pilot-*.used")))

    def test_normal_exit_stops_remaining_group_member_before_readback(self):
        output = self.root / "lingering"
        output.mkdir()
        # A short-lived parent and a fixed benign worker that closes the pipes.
        child = """
import os
import time

pid = os.fork()
if pid == 0:
    os.close(1)
    os.close(2)
    time.sleep(15)
    os._exit(0)
print(pid, flush=True)
"""
        result = evidence.capture([sys.executable, "-I", "-c", child],
                                  self.root, {}, output, timeout=3)
        pid = int((output / "events.jsonl").read_text())
        self.assertEqual(result["termination"], "eof")
        self.assertEqual(result["exit_code"], 0)
        if Path("/proc").is_dir():
            # Some hosts do not promptly reap adopted zombies. The collector
            # must preserve its unverified result rather than pass that group.
            stat_file = Path("/proc") / str(pid) / "stat"
            try:
                state = stat_file.read_text().rsplit(")", 1)[1].split()[0]
            except FileNotFoundError:
                return
            self.assertIn(state, {"Z", "X"})


class TraceTests(unittest.TestCase):
    def test_no_claim_for_an_unobserved_command_or_incomplete_turn(self):
        raw = lambda events: ("\n".join(map(json.dumps, events)) + "\n").encode()
        self.assertEqual(evidence.analyze_trace(raw(native_events()))["observed_successful_commands"], 1)
        self.assertEqual(evidence.analyze_trace(raw(native_events()[:-1]))["observed_successful_commands"], 0)
        missing_command = native_events()
        missing_command.pop(2)
        self.assertEqual(evidence.analyze_trace(raw(missing_command))["observed_successful_commands"], 0)
        out_of_turn = native_events()
        out_of_turn.append(out_of_turn.pop(2))
        self.assertEqual(evidence.analyze_trace(raw(out_of_turn))["observed_successful_commands"], 0)
        bad_type = native_events()
        bad_type.insert(2, {"type": []})
        self.assertFalse(evidence.analyze_trace(raw(bad_type))["valid_jsonl"])
