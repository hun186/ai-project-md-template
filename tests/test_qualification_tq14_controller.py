"""Scripted controller checks; actual Broker, ledger and Git, no model."""
from dataclasses import replace
import unittest

import test_qualification_tq14_checkpoint as fixture
from tools import qualification_tq14_controller as ctl
from tools import qualification_tq14_checkpoint as c


class ControllerTests(unittest.TestCase):
    def setUp(self):
        self.f = fixture.CheckpointTests("test_actual_checkpoint_and_two_scoped_phases")
        self.f.setUp()
        self.addCleanup(self.f.doCleanups)
        self.binding = ctl.Binding("evaluator", self.f.ledger.path, self.f.ledger.ledger_id)
        self.calls = []

    def runner(self, tasks, thread, **overrides):
        def run(broker):
            self.calls.append(thread)
            broker.claim_connection()
            for op in ("get_repo", "list_files"):
                self.f.call(broker, op)
            for path in broker._target.files:
                self.f.call(broker, "read_file", path)
            for task in tasks:
                path = c.result_path(task)
                self.f.call(broker, "claim", task)
                self.f.call(broker, "dispatch", task)
                self.f.call(broker, "write_file", path, self.f.results[task])
                self.f.call(broker, "read_file", path)
                self.f.call(broker, "complete", task)
            for path in c.DOCS:
                self.f.call(broker, "write_file", path, ("state " + thread).encode())
                self.f.call(broker, "read_file", path)
            out = dict(turns_started=1, fresh_thread=True, live_identity_reconciled=True,
                       clean_shutdown=True, thread_id=thread, stop_reason_limit_verified=True)
            out.update(overrides)
            return out
        return run

    def stage_a(self, **changes):
        args = dict(binding=self.binding, source=self.f.source, target=self.f.target,
                    scope=self.f.scope, spec=self.f.spec, root=self.f.root,
                    required_reads={".ai/CORE.md"},
                    runner=self.runner(self.f.tasks[:3], "thread-a"), review=lambda *a: True)
        args.update(changes)
        return ctl.stage_a(**args)

    def stage_b(self, reviewed, **changes):
        scope, spec = self.f.next_scope(reviewed.image)
        args = dict(reviewed=reviewed, source=self.f.source, scope=scope, spec=spec,
                    root=self.f.root, required_reads={".ai/CORE.md"},
                    runner=self.runner(self.f.tasks[3:], "thread-b"), review=lambda *a: True)
        args.update(changes)
        return ctl.stage_b(**args)

    def test_two_separate_stages(self):
        reviewed = self.stage_a()
        self.assertEqual(self.calls, ["thread-a"])
        final = self.stage_b(reviewed)
        self.assertEqual(self.calls, ["thread-a", "thread-b"])
        self.assertEqual(final.done, self.f.tasks[3:])
        for t in reviewed.phase.done:
            self.assertEqual(final.files[c.result_path(t)], reviewed.image.files[c.result_path(t)])

    def test_review_rejection_no_checkpoint(self):
        with self.assertRaisesRegex(ValueError, "semantic review"):
            self.stage_a(review=lambda *a: False)
        self.assertEqual(self.calls, ["thread-a"])
        self.assertEqual(self.f.target.files[".ai/status.md"],
                         (self.f.root / ".ai/status.md").read_bytes())

    def test_bad_a_scope_no_runner(self):
        scope = replace(self.f.scope, paths=self.f.scope.paths + ("AGENTS.md",))
        with self.assertRaisesRegex(ValueError, "A scope"):
            self.stage_a(scope=scope)
        self.assertEqual(self.calls, [])

    def test_missing_stop_reason_blocks(self):
        with self.assertRaisesRegex(ValueError, "stop reason"):
            self.stage_a(runner=self.runner(self.f.tasks[:3], "thread-a",
                                            stop_reason_limit_verified=False))
        self.assertEqual(self.calls, ["thread-a"])

    def test_stale_b_grant_no_runner(self):
        reviewed = self.stage_a()
        scope, _ = self.f.next_scope(reviewed.image)
        with self.assertRaises(ValueError):
            self.stage_b(reviewed, scope=replace(scope, target_commit=self.f.target.commit))
        self.assertEqual(self.calls, ["thread-a"])

    def test_reused_session_identity_rejected(self):
        reviewed = self.stage_a()
        with self.assertRaisesRegex(ValueError, "identity reused"):
            self.stage_b(reviewed, runner=self.runner(self.f.tasks[3:], "thread-a"))
        self.assertEqual(self.calls, ["thread-a", "thread-a"])

    def test_runner_failure_burns_attempt(self):
        def broken(broker):
            self.calls.append("failed")
            raise RuntimeError("synthetic failure")
        with self.assertRaisesRegex(RuntimeError, "synthetic failure"):
            self.stage_a(runner=broken)
        with self.assertRaises(ValueError):
            self.stage_a()
        self.assertEqual(self.calls, ["failed"])


if __name__ == "__main__":
    unittest.main()
