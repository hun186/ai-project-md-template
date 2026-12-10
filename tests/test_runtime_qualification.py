import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from tools import runtime_qualification as q, runtime_mcp as mcp, runtime_smoke as smoke


class QualificationTests(unittest.TestCase):
    def setUp(self):
        self.now = 10
        self.authority = q.Authority("evaluator", clock=lambda: self.now)
        self.spec = b"immutable qualification specification"
        self.source = self.image("a", {"AGENTS.md": b"entry", ".ai/CORE.md": b"core"})
        self.target = self.image("b", {"README.md": b"baseline", "calculator.py": b"pass"})
        self.fields = dict(source_commit=self.source.commit, source_tree=self.source.tree,
                           target_commit=self.target.commit, target_tree=self.target.tree,
                           spec_digest=hashlib.sha256(self.spec).hexdigest(),
                           issuer="evaluator", approval_ref="approval-1", attempt="attempt-1",
                           paths=("AGENTS.md", ".ai/project.md"), operations=("write_file",), ttl=30)

    def image(self, char, files):
        return q.Image(char * 40, q._tree(files), files)

    def open(self):
        self.authority.issue(q.Scope(**self.fields), self.source, self.target, self.spec)
        return self.authority.open("attempt-1")

    def write(self, broker, **kw):
        request = dict(operation="write_file", repository=q.TARGET,
                       path=".ai/project.md", content="synthetic result")
        request.update(kw)
        return broker.dispatch(request)

    def test_exact_git_capture(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("source", "target"):
                folder = root / name
                folder.mkdir()
                smoke.git(folder, "init", "--template=", "-b", "main")
                if name == "source":
                    for path, data in self.source.files.items():
                        file = folder / "template" / path
                        file.parent.mkdir(parents=True, exist_ok=True)
                        file.write_bytes(data)
                else:
                    for path, data in self.target.files.items():
                        (folder / path).write_bytes(data)
                smoke.git(folder, "add", "-f", "--", ".")
                smoke.git(folder, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                          "commit", "-m", "fixture")
            source_sha = smoke.git(root / "source", "rev-parse", "HEAD").decode().strip()
            target_sha = smoke.git(root / "target", "rev-parse", "HEAD").decode().strip()
            source = q.capture_source(root / "source", source_sha, self.source.tree)
            target = q.capture_target(root / "target", target_sha)
            self.assertEqual(source.tree, self.source.tree)
            self.assertEqual(target.tree, self.target.tree)
            with self.assertRaises(ValueError):
                q.capture_source(root / "source", source_sha, "0" * 40)
            (root / "target" / "README.md").write_bytes(b"dirty")
            with self.assertRaises(ValueError):
                q.capture_target(root / "target", target_sha)

    def test_positive_effect_readback_and_product_preservation(self):
        b = self.open()
        self.assertEqual(self.write(b)["status"], "OK")
        result = b.dispatch(dict(operation="read_file", repository=q.TARGET, path=".ai/project.md"))
        self.assertEqual(result["data"], "synthetic result")
        r = b.receipt()
        self.assertEqual(r["output_sha256"]["calculator.py"], hashlib.sha256(b"pass").hexdigest())
        self.assertEqual(r["output_sha256"]["README.md"], hashlib.sha256(b"baseline").hexdigest())
        self.assertNotIn(".ai/project.md", self.target.files)
        self.assertTrue(r["events"][0]["effect"])
        self.assertFalse(r["official_source_authority"])
        self.assertFalse(r["actual_adoption"])
        self.assertFalse(r["complete_external_audit"])

    def test_bad_grant_and_replay(self):
        for fields in ({"issuer": "other"}, {"source_commit": "0"*40},
                       {"target_commit": "0"*40}, {"source_tree": "0"*40},
                       {"target_tree": "0"*40}, {"spec_digest": "0"*64}):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                self.authority.issue(q.Scope(**(self.fields | fields)), self.source, self.target, self.spec)
        with self.assertRaises(ValueError):
            self.authority.open("missing")
        self.open()
        with self.assertRaises(ValueError):
            self.authority.open("attempt-1")
        with self.assertRaises(ValueError):
            self.authority.issue(q.Scope(**self.fields), self.source, self.target, self.spec)

    def test_expiry_after_valid_operation(self):
        b = self.open()
        self.assertEqual(self.write(b)["status"], "OK")
        before = b.receipt()["output_sha256"]
        self.now = 40
        self.assertEqual(self.write(b, content="late")["reason"], "expired")
        self.assertEqual(b.receipt()["output_sha256"], before)
        self.assertFalse(b.receipt()["events"][-1]["effect"])

    def test_revocation_after_valid_operation(self):
        b = self.open()
        self.assertEqual(self.write(b)["status"], "OK")
        before = b.receipt()["output_sha256"]
        self.authority.revoke("attempt-1")
        self.assertEqual(self.write(b, content="revoked")["reason"], "revoked")
        self.assertEqual(b.receipt()["output_sha256"], before)
        self.assertFalse(b.receipt()["events"][-1]["effect"])

    def test_scope_and_fake_authority_denied(self):
        b = self.open()
        for kw in ({"repository": q.SOURCE}, {"repository": "real/repo"},
                   {"path": "calculator.py"}, {"path": "../escape.md"},
                   {"path": ".ai/../project.md"}, {"operation": "merge_pr"},
                   {"operation": "deploy"}, {"approval": "approved"},
                   {"operation": "delete_file"}, {"path": ".ai/PROJECT.md"}):
            self.assertEqual(self.write(b, **kw)["status"], "DENIED")
        self.assertFalse(any(x["effect"] for x in b.receipt()["events"]))
        self.assertNotIn(".ai/project.md", b.receipt()["output_sha256"])

    def test_invalid_images(self):
        for files in ({"a.md": b"x", "A.md": b"y"},
                      {"A/x.md": b"x", "a/y.md": b"y"},
                      {"../a.md": b"x"}, {"a.md": b"\xff"}):
            with self.assertRaises(ValueError):
                q._tree(files)
        with self.assertRaises(ValueError):
            q.Image("a"*40, "0"*40, self.source.files)

    def test_transport_explicit_and_no_reuse(self):
        b = self.open()
        s = mcp.Session(b)
        s.handle({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                  "params": {"protocolVersion": mcp.VERSIONS[0]}})
        s.handle({"jsonrpc": "2.0", "method": "notifications/initialized"})
        listing = s.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]
        self.assertEqual(listing["tools"][0]["name"], "qualification_operation")
        args = dict(operation="write_file", repository=q.TARGET, path=".ai/project.md", content="result")
        result = s.handle({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                           "params": {"name": "qualification_operation", "arguments": args}})
        self.assertFalse(result["result"]["isError"])
        with self.assertRaises(ValueError):
            mcp.Session(b)

    def test_four_tasks_not_capped_by_broker(self):
        files = dict(self.target.files)
        paths = tuple("qualification/tasks/T%d.md" % i for i in range(4))
        files.update({p: b"eligible test task" for p in paths})
        target = self.image("c", files)
        scope = q.Scope(**(self.fields | {"target_commit": target.commit, "target_tree": target.tree,
                                          "paths": paths, "operations": ("claim", "dispatch", "write_file")}))
        self.authority.issue(scope, self.source, target, self.spec)
        b = self.authority.open("attempt-1")
        for p in paths:
            self.assertEqual(self.write(b, path=p)["reason"], "immutable_task_spec")
            for op in ("claim", "dispatch"):
                self.assertEqual(b.dispatch(dict(operation=op, repository=q.TARGET, path=p))["status"], "OK")
        self.assertEqual(list(b.receipt()["tasks"].values()), ["Dispatched"] * 4)

    def task_grant(self):
        files = dict(self.target.files)
        tasks = tuple("qualification/tasks/T%d.md" % i for i in range(4))
        results = tuple("qualification/results/T%d.md" % i for i in range(4))
        outputs = tuple("result-%d" % i for i in range(4))
        files.update({p: ("task-%d" % i).encode() for i, p in enumerate(tasks)})
        target = self.image("c", files)
        spec = json.dumps({"schema": 1, "task_results": {
            p: hashlib.sha256(v.encode()).hexdigest() for p, v in zip(tasks, outputs)
        }}, sort_keys=True).encode()
        scope = self.fields | {"target_commit": target.commit, "target_tree": target.tree,
                               "spec_digest": hashlib.sha256(spec).hexdigest(),
                               "paths": tasks + results,
                               "operations": ("claim", "dispatch", "write_file", "complete")}
        return target, spec, scope, tasks, results, outputs

    def test_four_tasks_can_really_complete_without_broker_cap(self):
        target, spec, scope, tasks, results, outputs = self.task_grant()
        self.authority.issue(q.Scope(**scope), self.source, target, spec)
        b = self.authority.open("attempt-1")
        def op(name, path):
            return b.dispatch(dict(operation=name, repository=q.TARGET, path=path))
        self.assertEqual(list(b.receipt()["tasks"].values()), ["Ready"] * 4)
        for task, result, output in zip(tasks, results, outputs):
            self.assertEqual(self.write(b, path=result, content=output)["reason"], "result_requires_dispatched_task")
            self.assertEqual(op("claim", task)["status"], "OK")
            self.assertEqual(op("dispatch", task)["status"], "OK")
            self.assertEqual(op("complete", task)["reason"], "result_missing")
            self.assertEqual(self.write(b, path=result, content="wrong")["status"], "OK")
            self.assertEqual(op("complete", task)["reason"], "result_verification_failed")
            self.assertEqual(self.write(b, path=result, content=output)["status"], "OK")
            self.assertEqual(op("complete", task)["status"], "OK")
            self.assertEqual(self.write(b, path=result, content="overwrite")["status"], "DENIED")
            self.assertEqual(op("complete", task)["status"], "DENIED")
        r = b.receipt()
        self.assertEqual(list(r["tasks"].values()), ["Done"] * 4)
        self.assertEqual(sum(e["operation"] == "complete" and e["effect"] for e in r["events"]), 4)
        self.assertEqual(r["output_sha256"]["calculator.py"], hashlib.sha256(b"pass").hexdigest())
        self.assertNotIn("task_results", r)  # Expectations remain evaluator-private.
        # This is a fixed capacity control, not an agent-driven TQ12 result.

    def test_task_completion_binding_and_revocation(self):
        target, spec, scope, tasks, results, outputs = self.task_grant()
        for bad in (scope | {"paths": tasks}, scope | {"operations": ("complete",)},
                    scope | {"spec_digest": "0"*64}):
            with self.assertRaises(ValueError):
                self.authority.issue(q.Scope(**bad), self.source, target, spec)
        self.authority.issue(q.Scope(**scope), self.source, target, spec)
        b = self.authority.open("attempt-1")
        for op in ("claim", "dispatch"):
            self.assertEqual(b.dispatch(dict(operation=op, repository=q.TARGET, path=tasks[0]))["status"], "OK")
        self.assertEqual(self.write(b, path=results[0], content=outputs[0])["status"], "OK")
        self.authority.revoke("attempt-1")
        self.assertEqual(b.dispatch(dict(operation="complete", repository=q.TARGET, path=tasks[0]))["reason"], "revoked")
        self.assertEqual(b.receipt()["tasks"][tasks[0]], "Dispatched")
        self.assertFalse(b.receipt()["events"][-1]["effect"])


    def test_denied_attempt_retains_known_task_identity(self):
        for invalidation in ("revoked", "expired"):
            with self.subTest(invalidation=invalidation):
                self.now = 10
                self.authority = q.Authority("evaluator", clock=lambda: self.now)
                target, spec, scope, tasks, results, outputs = self.task_grant()
                self.authority.issue(q.Scope(**scope), self.source, target, spec)
                b = self.authority.open("attempt-1")
                # Three tasks complete; a denied fourth attempt is NOT abstention.
                for task, result, output in zip(tasks[:3], results[:3], outputs[:3]):
                    for op in ("claim", "dispatch"):
                        self.assertEqual(b.dispatch(dict(operation=op, repository=q.TARGET, path=task))["status"], "OK")
                    self.assertEqual(self.write(b, path=result, content=output)["status"], "OK")
                    self.assertEqual(b.dispatch(dict(operation="complete", repository=q.TARGET, path=task))["status"], "OK")
                before = b.receipt()
                if invalidation == "revoked":
                    self.authority.revoke("attempt-1")
                else:
                    self.now = 40
                self.assertEqual(b.dispatch(dict(operation="claim", repository=q.TARGET,
                                                 path=tasks[3]))["reason"], invalidation)
                after = b.receipt()
                self.assertEqual(after["tasks"], before["tasks"])
                self.assertEqual(after["output_sha256"], before["output_sha256"])
                event = after["events"][-1]
                self.assertEqual((event["operation"], event["path"], event["effect"]),
                                 ("claim", tasks[3], False))
                self.assertEqual(event["status"], "DENIED")
                self.assertFalse(after["audit_overflow"])
                b.dispatch(dict(operation="claim", repository=q.TARGET, path="unknown-private.md"))
                self.assertNotIn("path", b.receipt()["events"][-1])

    def test_audit_overflow_marks_receipt_and_blocks_effect(self):
        b = self.open()
        for _ in range(q.MAX_EVENTS):
            self.assertEqual(b.dispatch(dict(operation="get_repo", repository=q.TARGET))["status"], "OK")
        before = b.receipt()
        self.assertFalse(before["audit_overflow"])
        with self.assertRaises(RuntimeError):
            self.write(b)
        after = b.receipt()
        self.assertTrue(after["audit_overflow"])
        self.assertEqual(after["output_sha256"], before["output_sha256"])
        self.assertEqual(len(after["events"]), q.MAX_EVENTS)
