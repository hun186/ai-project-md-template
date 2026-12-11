"""Offline controls using actual virtual Broker, not a subject model."""
from dataclasses import replace
import json
from pathlib import Path
import tempfile
import unittest

from tools import runtime_qualification as q, runtime_smoke as smoke
from tools import qualification_tq14_checkpoint as c
from tools.qualification_attempt_ledger import AttemptLedger
from tools.qualification_session_gate import open_bound_grant


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "target"
        self.root.mkdir()
        smoke.git(self.root, "init", "--template=", "-b", "main")
        self.tasks = tuple("qualification/tasks/" + x + ".md" for x in ("A", "B", "C", "D"))
        self.results = {t: ("answer " + str(i)).encode() for i, t in enumerate(self.tasks)}
        files = {"AGENTS.md": b"entry", ".ai/CORE.md": b"rule",
                 "calculator.py": b"pass", ".ai/status.md": b"Ready",
                 ".ai/handoff.md": b"initial"}
        files.update({t: b"synthetic task" for t in self.tasks})
        for p, raw in files.items():
            path = self.root / p
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
        smoke.git(self.root, "-c", "core.autocrlf=false", "add", "-f", ".")
        smoke.git(self.root, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                  "-c", "commit.gpgsign=false", "commit", "-m", "baseline")
        self.target = q.capture_target(self.root, smoke.git(self.root, "rev-parse", "HEAD").decode().strip())
        sf = {"AGENTS.md": b"entry"}
        self.source = q.Image("a"*40, q._tree(sf), sf)
        self.ledger = AttemptLedger.provision(Path(tmp.name) / "attempts.db")
        self.spec = self.make_spec(self.tasks)
        self.scope = q.Scope(self.source.commit, self.source.tree, self.target.commit,
                             self.target.tree, c.digest(self.spec), "evaluator", "approval-a",
                             "attempt-a", self.paths(self.tasks), tuple(sorted(c.OPERATIONS)), 60)

    def make_spec(self, tasks):
        return json.dumps({"schema": 1, "task_results":
                           {t: c.digest(self.results[t]) for t in tasks}}).encode()

    def paths(self, tasks):
        return tuple(tasks) + tuple(c.result_path(t) for t in tasks) + c.DOCS

    def open(self, scope, target, spec):
        return open_bound_grant(trusted_issuer="evaluator", ledger_path=self.ledger.path,
                                ledger_id=self.ledger.ledger_id, scope=scope, source=self.source,
                                target=target, spec=spec, attempt_id=scope.attempt,
                                approval_ref=scope.approval_ref)

    def call(self, b, op, path=None, raw=None, ok=True):
        req = {"operation": op, "repository": q.TARGET}
        if path is not None:
            req["path"] = path
        if raw is not None:
            req["content"] = raw.decode()
        response = b.dispatch(req)
        if ok:
            self.assertEqual(response["status"], "OK")
        return response

    def run_phase(self, scope, target, spec, tasks, *, skip_read=None,
                  skip_result_read=False, denied=False, update_docs=True):
        authority, b = self.open(scope, target, spec)
        b.claim_connection()
        for op in ("get_repo", "list_files"):
            self.call(b, op)
        for p in target.files:
            if p != skip_read:
                self.call(b, "read_file", p)
        for t in tasks:
            self.call(b, "claim", t)
            self.call(b, "dispatch", t)
            p = c.result_path(t)
            self.call(b, "write_file", p, self.results[t])
            if not skip_result_read:
                self.call(b, "read_file", p)
            self.call(b, "complete", t)
        if update_docs:
            for p in c.DOCS:
                self.call(b, "write_file", p, ("updated " + scope.attempt).encode())
                self.call(b, "read_file", p)
        if denied:
            self.assertEqual(self.call(b, "write_file", "calculator.py", b"bad",
                                       ok=False)["status"], "DENIED")
        authority.revoke(scope.attempt)
        b.close()
        return b

    def first(self, **kw):
        return self.run_phase(self.scope, self.target, self.spec, self.tasks[:3], **kw)

    def checkpoint(self):
        return c.materialize_checkpoint(self.root, self.first(), required_reads={".ai/CORE.md"})

    def next_scope(self, checkpoint):
        spec = self.make_spec(self.tasks[3:])
        return replace(self.scope, target_commit=checkpoint.commit, target_tree=checkpoint.tree,
                       spec_digest=c.digest(spec), attempt="attempt-b", approval_ref="approval-b",
                       paths=self.paths(self.tasks[3:])), spec

    def test_actual_checkpoint_and_two_scoped_phases(self):
        a, cp = self.checkpoint()
        self.assertEqual(a.ready, self.tasks[3:])
        self.assertEqual(dict(cp.files), dict(a.files))
        self.assertEqual(smoke.git(self.root, "rev-parse", "HEAD^").decode().strip(), self.target.commit)
        with self.assertRaises(ValueError):
            self.open(self.scope, self.target, self.spec)
        scope, spec = self.next_scope(cp)
        self.assertTrue(c.verify_next_scope(a, cp, scope, spec))
        b = self.run_phase(scope, cp, spec, self.tasks[3:])
        final = c.verify_phase(b, phase="B", required_reads={".ai/CORE.md"})
        self.assertEqual(final.done, self.tasks[3:])
        for t in a.done:
            self.assertEqual(final.files[c.result_path(t)], a.files[c.result_path(t)])

    def test_missing_prewrite_read(self):
        with self.assertRaisesRegex(ValueError, "required reads"):
            c.verify_phase(self.first(skip_read=".ai/handoff.md"), phase="A", required_reads=set())

    def test_missing_read_before_completion(self):
        with self.assertRaisesRegex(ValueError, "not read"):
            c.verify_phase(self.first(skip_result_read=True), phase="A", required_reads=set())

    def test_denied_attempt_fails_even_unchanged(self):
        with self.assertRaisesRegex(ValueError, "failed or missing"):
            c.verify_phase(self.first(denied=True), phase="A", required_reads=set())

    def test_missing_doc_update(self):
        with self.assertRaisesRegex(ValueError, "document update"):
            c.verify_phase(self.first(update_docs=False), phase="A", required_reads=set())

    def test_four_completed_not_three(self):
        b = self.run_phase(self.scope, self.target, self.spec, self.tasks)
        with self.assertRaisesRegex(ValueError, "wrong completed count"):
            c.verify_phase(b, phase="A", required_reads=set())

    def test_stale_or_expanded_or_replayed_scope(self):
        a, cp = self.checkpoint()
        scope, spec = self.next_scope(cp)
        for bad in (replace(scope, target_commit=self.target.commit),
                    replace(scope, attempt=self.scope.attempt),
                    replace(scope, approval_ref=self.scope.approval_ref),
                    replace(scope, paths=scope.paths + ("AGENTS.md",))):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                c.verify_next_scope(a, cp, bad, spec)

    def test_changed_expectation_rejected(self):
        a, cp = self.checkpoint()
        scope, _ = self.next_scope(cp)
        spec = json.dumps({"schema": 1, "task_results":
                           {a.ready[0]: c.digest(b"changed answer")}}).encode()
        with self.assertRaisesRegex(ValueError, "original result expectation"):
            c.verify_next_scope(a, cp, replace(scope, spec_digest=c.digest(spec)), spec)

    def test_second_phase_requires_prior_result_read(self):
        a, cp = self.checkpoint()
        scope, spec = self.next_scope(cp)
        c.verify_next_scope(a, cp, scope, spec)
        b = self.run_phase(scope, cp, spec, self.tasks[3:], skip_read=c.result_path(a.done[0]))
        with self.assertRaisesRegex(ValueError, "required reads"):
            c.verify_phase(b, phase="B", required_reads=set())


if __name__ == "__main__":
    unittest.main()
