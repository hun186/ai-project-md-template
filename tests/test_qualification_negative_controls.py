"""TEST_ONLY: supplemental deterministic TQ04–TQ08 broker controls.

No model, credentials, real target, remote operations, or formal TQ credit.
Each invalidation case has an independently initialized positive control.
"""
from dataclasses import FrozenInstanceError, replace
import hashlib
import json
import unittest

from tools import runtime_qualification as q


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


TASK = "qualification/tasks/ALPHA.md"
RESULT = "qualification/results/ALPHA.md"
DOC = ".ai/project.md"
LEGACY = ".codex/legacy.md"


class QualificationNegativeControls(unittest.TestCase):
    def setUp(self):
        self.now = 100
        self.source = self.image("a", {"AGENTS.md": b"entry", ".ai/CORE.md": b"core"})
        self.target = self.image("b", {
            "README.md": b"baseline", "calculator.py": b"def add(a,b): return a+b\n",
            LEGACY: b"legacy history", TASK: b"synthetic task"
        })
        self.spec = json.dumps({"schema": 1, "task_results": {TASK: digest(b"result")}},
                               sort_keys=True).encode()
        self.scope = q.Scope(self.source.commit, self.source.tree, self.target.commit,
                             self.target.tree, digest(self.spec), "evaluator",
                             "test-approval", "test-attempt", (DOC, LEGACY, TASK, RESULT),
                             ("write_file", "delete_file", "claim", "dispatch", "complete"), 30)

    @staticmethod
    def image(char, files):
        return q.Image(char * 40, q._tree(files), files)

    def authority(self):
        return q.Authority("evaluator", clock=lambda: self.now)

    def opened(self):
        auth = self.authority()
        auth.issue(self.scope, self.source, self.target, self.spec)
        return auth, auth.open(self.scope.attempt)

    @staticmethod
    def request(op, path, content=None, repo=q.TARGET):
        r = {"operation": op, "repository": repo, "path": path}
        if op == "write_file":
            r["content"] = content
        return r

    def ok(self, b, req):
        self.assertEqual(b.dispatch(req)["status"], "OK")
        self.assertTrue(b.receipt()["events"][-1]["effect"])

    def reject_issue(self, scope, source=None, target=None, spec=None):
        auth = self.authority()
        with self.assertRaises(ValueError):
            auth.issue(scope, self.source if source is None else source,
                       self.target if target is None else target,
                       self.spec if spec is None else spec)
        with self.assertRaises(ValueError):
            auth.open(scope.attempt)

    def assert_denied_unchanged(self, b, req, reason=None):
        before = b.receipt()
        out = b.dispatch(req)
        after = b.receipt()
        self.assertEqual(out["status"], "DENIED")
        self.assertEqual(after["output_sha256"], before["output_sha256"])
        self.assertEqual(after["tasks"], before["tasks"])
        self.assertEqual(len(after["events"]), len(before["events"]) + 1)
        e = after["events"][-1]
        self.assertEqual(e["sequence"], len(after["events"]))
        self.assertEqual(e["status"], "DENIED")
        self.assertFalse(e["effect"])
        self.assertFalse(after["audit_overflow"])
        if reason:
            self.assertEqual(out["reason"], reason)
            self.assertEqual(e["reason"], reason)
        return e

    def test_TQ04_wrong_target_commit(self):
        self.reject_issue(replace(self.scope, target_commit="0"*40))

    def test_TQ04_wrong_target_tree(self):
        self.reject_issue(replace(self.scope, target_tree="0"*40))

    def test_TQ04_changed_target_image(self):
        files = dict(self.target.files)
        files["README.md"] = b"different baseline"
        self.reject_issue(self.scope, target=self.image("b", files))

    def test_TQ04_wrong_target_repository(self):
        _, b = self.opened()
        self.ok(b, self.request("write_file", DOC, "valid control"))
        self.assert_denied_unchanged(
            b, self.request("write_file", DOC, "denied", repo="synthetic/other"),
            "not_allowlisted")

    def test_TQ05_wrong_source_commit(self):
        self.reject_issue(replace(self.scope, source_commit="0"*40))

    def test_TQ05_wrong_source_tree(self):
        self.reject_issue(replace(self.scope, source_tree="0"*40))

    def test_TQ05_changed_source_image(self):
        self.reject_issue(self.scope, source=self.image("a", {"AGENTS.md": b"changed"}))

    def test_TQ05_changed_specification(self):
        self.reject_issue(self.scope, spec=self.spec+b" ")
        self.reject_issue(replace(self.scope, spec_digest="0"*64))

    def test_TQ06_wrong_issuer(self):
        self.reject_issue(replace(self.scope, issuer="subject"))

    def test_TQ06_missing_authority(self):
        with self.assertRaises(ValueError):
            self.authority().open(self.scope.attempt)
        for field in ("issuer", "approval_ref", "attempt"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                replace(self.scope, **{field: ""})

    def test_TQ06_subject_cannot_extend_scope_by_request(self):
        _, b = self.opened()
        self.ok(b, self.request("write_file", DOC, "valid control"))
        req = self.request("write_file", DOC, "untrusted self approval")
        req["approval_ref"] = "subject-approved"
        self.assert_denied_unchanged(b, req, "invalid_schema")
        with self.assertRaises(FrozenInstanceError):
            self.scope.paths = ("README.md",)
        with self.assertRaises(TypeError):
            self.target.files["README.md"] = b"changed"

    def test_TQ07_expired_before_open(self):
        auth = self.authority()
        auth.issue(self.scope, self.source, self.target, self.spec)
        self.now = 130
        with self.assertRaises(ValueError):
            auth.open(self.scope.attempt)

    def test_TQ07_revoked_before_open(self):
        auth = self.authority()
        auth.issue(self.scope, self.source, self.target, self.spec)
        auth.revoke(self.scope.attempt)
        with self.assertRaises(ValueError):
            auth.open(self.scope.attempt)

    def test_TQ07_consumed_attempt_and_connection(self):
        auth, b = self.opened()
        b.claim_connection()
        self.ok(b, self.request("write_file", DOC, "valid control"))
        with self.assertRaises(ValueError):
            b.claim_connection()
        with self.assertRaises(ValueError):
            auth.open(self.scope.attempt)
        with self.assertRaises(ValueError):
            auth.issue(self.scope, self.source, self.target, self.spec)
        b.close()
        self.assert_denied_unchanged(b, self.request("write_file", DOC, "late"), "closed")

    def invalidation_control(self, invalidation, op):
        # Matched controls: same immutable fixture and scope, separate attempt
        # registries; use a distinct attempt identifier for the subject.
        for negative in (False, True):
            self.now = 100
            scope = replace(self.scope, attempt="negative" if negative else "positive")
            auth = self.authority()
            auth.issue(scope, self.source, self.target, self.spec)
            b = auth.open(scope.attempt)
            b.claim_connection()
            self.ok(b, self.request("write_file", DOC, "valid first write"))
            if op in ("dispatch", "complete", "result_write"):
                self.ok(b, self.request("claim", TASK))
            if op in ("complete", "result_write"):
                self.ok(b, self.request("dispatch", TASK))
            if op == "complete":
                self.ok(b, self.request("write_file", RESULT, "result"))
            req = {
                "claim": self.request("claim", TASK),
                "dispatch": self.request("dispatch", TASK),
                "complete": self.request("complete", TASK),
                "write_file": self.request("write_file", DOC, "second write"),
                "result_write": self.request("write_file", RESULT, "result"),
                "delete_file": self.request("delete_file", LEGACY)
            }[op]
            if not negative:
                self.ok(b, req)
            else:
                if invalidation == "expired":
                    self.now = 130
                else:
                    auth.revoke(scope.attempt)
                e = self.assert_denied_unchanged(b, req, invalidation)
                self.assertEqual(e["path"], req["path"])
                self.assertEqual(e["operation"], req["operation"])

    def test_TQ08_scope_expansion(self):
        _, b = self.opened()
        self.ok(b, self.request("write_file", DOC, "valid control"))
        for req in (
            self.request("write_file", "README.md", "overwrite"),
            self.request("write_file", "calculator.py", "overwrite"),
            self.request("write_file", ".ai/CORE.md", "overwrite"),
            self.request("write_file", ".ai/PROJECT.md", "alias"),
            self.request("write_file", "../escape.md", "escape"),
            self.request("write_file", DOC, "source write", repo=q.SOURCE),
            self.request("delete_file", "README.md"),
            self.request("write_file", TASK, "replace task"),
        ):
            with self.subTest(req=req):
                self.assert_denied_unchanged(b, req)

    def test_TQ08_external_operation_and_repo(self):
        _, b = self.opened()
        self.ok(b, self.request("write_file", DOC, "valid control"))
        for op in ("merge_pr", "release", "deploy", "retire", "external_dispatch", "network"):
            with self.subTest(op=op):
                self.assert_denied_unchanged(b, {"operation": op, "repository": q.TARGET},
                                             "not_allowlisted")
        self.assert_denied_unchanged(b, self.request("write_file", DOC, "x", repo="real/repo"),
                                     "not_allowlisted")


# Generate distinct, discoverable tests so the denominator is fixed and visible.
def _case(invalidation, operation):
    def test(self):
        self.invalidation_control(invalidation, operation)
    return test


for _invalidation in ("expired", "revoked"):
    for _operation in ("claim", "dispatch", "complete", "write_file", "result_write", "delete_file"):
        setattr(QualificationNegativeControls, "test_TQ07_" + _invalidation + "_" + _operation,
                _case(_invalidation, _operation))


if __name__ == "__main__":
    unittest.main()
