"""TEST_ONLY persistent attempt reservation; no model or production access."""
from dataclasses import replace
import hashlib
import multiprocessing
from pathlib import Path
import sqlite3
import tempfile
import unittest

from tools import runtime_qualification as q
from tools.qualification_attempt_ledger import AttemptLedger, PersistentAttemptAuthority


SPEC = b"synthetic specification"
DOC = ".ai/project.md"


def fixture():
    source_files = {"AGENTS.md": b"entry"}
    target_files = {"README.md": b"synthetic", "calculator.py": b"pass"}
    source = q.Image("a"*40, q._tree(source_files), source_files)
    target = q.Image("b"*40, q._tree(target_files), target_files)
    scope = q.Scope(source.commit, source.tree, target.commit, target.tree,
                    hashlib.sha256(SPEC).hexdigest(), "evaluator", "test-approval",
                    "attempt-1", (DOC,), ("write_file",), 30)
    return source, target, scope


def process_issue(path, ledger_id, start, result):
    try:
        source, target, scope = fixture()
        auth = PersistentAttemptAuthority("evaluator", AttemptLedger(path, ledger_id))
        if not start.wait(15):
            raise RuntimeError("start timeout")
        try:
            auth.issue(scope, source, target, SPEC)
        except ValueError:
            try:
                auth.open(scope.attempt)
            except ValueError:
                result.put("denied")
                return
            raise AssertionError("failed issue exposed grant")
        auth.open(scope.attempt).close()
        result.put("issued")
    except Exception as exc:
        result.put("error:" + type(exc).__name__)


class PersistentAttemptTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "ledger.sqlite3"
        self.ledger = AttemptLedger.provision(self.path)
        self.source, self.target, self.scope = fixture()
        self.now = 100

    def auth(self):
        return PersistentAttemptAuthority(
            "evaluator", AttemptLedger(self.path, self.ledger.ledger_id),
            clock=lambda: self.now)

    def issue(self, auth, scope=None):
        auth.issue(self.scope if scope is None else scope, self.source, self.target, SPEC)

    def deny_reissue(self, auth, scope=None):
        scope = self.scope if scope is None else scope
        with self.assertRaises(ValueError):
            self.issue(auth, scope)
        with self.assertRaises(ValueError):
            auth.open(scope.attempt)

    def test_used_attempt_cannot_be_reissued_after_restart(self):
        auth = self.auth()
        self.issue(auth)
        b = auth.open(self.scope.attempt)
        b.claim_connection()
        self.assertEqual(b.dispatch(dict(operation="write_file", repository=q.TARGET,
                                         path=DOC, content="result"))["status"], "OK")
        b.close()
        self.deny_reissue(self.auth())

    def test_unopened_attempt_burned_on_restart(self):
        self.issue(self.auth())
        self.deny_reissue(self.auth())

    def test_revoked_attempt_burned_on_restart(self):
        auth = self.auth()
        self.issue(auth)
        auth.revoke(self.scope.attempt)
        self.deny_reissue(self.auth())

    def test_expired_attempt_burned_on_restart(self):
        auth = self.auth()
        self.issue(auth)
        self.now = 130
        with self.assertRaises(ValueError):
            auth.open(self.scope.attempt)
        self.deny_reissue(self.auth())

    def test_changed_scope_cannot_reuse_attempt(self):
        self.issue(self.auth())
        self.deny_reissue(self.auth(), replace(self.scope, approval_ref="different-approval"))

    def test_new_attempt_requires_explicit_issue(self):
        self.issue(self.auth())
        auth = self.auth()
        scope = replace(self.scope, attempt="attempt-2", approval_ref="new-test-approval")
        with self.assertRaises(ValueError):
            auth.open(scope.attempt)
        self.issue(auth, scope)
        b = auth.open(scope.attempt)
        self.assertEqual(b.receipt()["attempt"], scope.attempt)
        self.assertFalse(b.receipt()["actual_adoption"])

    def test_invalid_grant_does_not_reserve(self):
        auth = self.auth()
        with self.assertRaises(ValueError):
            self.issue(auth, replace(self.scope, issuer="subject"))
        self.issue(auth)

    def test_missing_database_denies_and_does_not_recreate(self):
        auth = self.auth()
        self.path.unlink()
        with self.assertRaises(sqlite3.Error):
            self.issue(auth)
        with self.assertRaises(ValueError):
            auth.open(self.scope.attempt)
        self.assertFalse(self.path.exists())

    def test_wrong_identity_and_existing_path_denied(self):
        with self.assertRaises(ValueError):
            AttemptLedger(self.path, "wrong-ledger")
        with self.assertRaises(FileExistsError):
            AttemptLedger.provision(self.path)
        auth = self.auth()
        self.path.unlink()
        new = AttemptLedger.provision(self.path)
        self.assertNotEqual(new.ledger_id, self.ledger.ledger_id)
        with self.assertRaises(ValueError):
            self.issue(auth)
        with self.assertRaises(ValueError):
            auth.open(self.scope.attempt)

    def test_corrupt_schema_fails_closed(self):
        auth = self.auth()
        db = sqlite3.connect(self.path)
        try:
            db.execute("DROP TABLE attempts")
            db.commit()
        finally:
            db.close()
        with self.assertRaises(ValueError):
            self.issue(auth)
        with self.assertRaises(ValueError):
            auth.open(self.scope.attempt)

    def test_independent_process_replay_denied(self):
        self.issue(self.auth())
        ctx = multiprocessing.get_context("spawn")
        start, result = ctx.Event(), ctx.Queue()
        proc = ctx.Process(target=process_issue, args=(str(self.path), self.ledger.ledger_id,
                                                        start, result))
        proc.start()
        try:
            start.set()
            self.assertEqual(result.get(timeout=25), "denied")
            proc.join(10)
            self.assertEqual(proc.exitcode, 0)
        finally:
            if proc.is_alive():
                proc.terminate()
            proc.join()
            result.close()
            result.join_thread()

    def test_two_processes_compete_for_same_attempt(self):
        ctx = multiprocessing.get_context("spawn")
        start, result = ctx.Event(), ctx.Queue()
        args = (str(self.path), self.ledger.ledger_id, start, result)
        processes = [ctx.Process(target=process_issue, args=args) for _ in range(2)]
        try:
            for p in processes:
                p.start()
            start.set()
            observed = [result.get(timeout=25) for _ in processes]
            self.assertCountEqual(observed, ["issued", "denied"])
            for p in processes:
                p.join(10)
                self.assertEqual(p.exitcode, 0)
            self.deny_reissue(self.auth())
        finally:
            for p in processes:
                if p.pid is not None:
                    if p.is_alive():
                        p.terminate()
                    p.join()
            result.close()
            result.join_thread()


if __name__ == "__main__":
    unittest.main()
