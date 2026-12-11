"""Offline integration: persistent grant gate plus actual MCP session."""
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from tools import runtime_qualification as q, runtime_mcp as mcp
from tools.qualification_attempt_ledger import AttemptLedger
from tools.qualification_session_gate import open_bound_grant


class GateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "attempts.sqlite3"
        self.ledger = AttemptLedger.provision(self.path)
        sf = {"AGENTS.md": b"entry"}
        tf = {"README.md": b"fixture", "calculator.py": b"pass"}
        self.source = q.Image("a"*40, q._tree(sf), sf)
        self.target = q.Image("b"*40, q._tree(tf), tf)
        self.spec = b"TEST_ONLY"
        self.scope = q.Scope(self.source.commit, self.source.tree, self.target.commit,
                             self.target.tree, hashlib.sha256(self.spec).hexdigest(),
                             "evaluator", "explicit-approval", "attempt-1",
                             (".ai/project.md",), ("write_file",), 60)

    def open(self, **changes):
        args = dict(trusted_issuer="evaluator", ledger_path=self.path,
                    ledger_id=self.ledger.ledger_id, scope=self.scope,
                    source=self.source, target=self.target, spec=self.spec,
                    attempt_id=self.scope.attempt, approval_ref=self.scope.approval_ref)
        args.update(changes)
        return open_bound_grant(**args)

    def count(self):
        db = sqlite3.connect(self.path)
        try:
            return db.execute("SELECT count(*) FROM attempts").fetchone()[0]
        finally:
            db.close()

    def test_exact_grant_then_mcp_readback(self):
        authority, broker = self.open()
        self.assertEqual(self.count(), 1)
        session = mcp.Session(broker)
        session.handle({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                        "params": {"protocolVersion": mcp.VERSIONS[0]}})
        session.handle({"jsonrpc": "2.0", "method": "notifications/initialized"})
        tools = session.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]
        self.assertEqual([t["name"] for t in tools], ["qualification_operation"])
        for i, args in enumerate((
            {"operation": "write_file", "repository": q.TARGET, "path": ".ai/project.md", "content": "result"},
            {"operation": "read_file", "repository": q.TARGET, "path": ".ai/project.md"},
        ), 3):
            out = session.handle({"jsonrpc": "2.0", "id": i, "method": "tools/call",
                                  "params": {"name": "qualification_operation", "arguments": args}})["result"]
            self.assertFalse(out["isError"])
        self.assertEqual(json.loads(out["content"][0]["text"])["data"], "result")
        authority.revoke(self.scope.attempt)
        broker.close()
        self.assertFalse(broker.receipt()["actual_adoption"])

    def test_reopen_cannot_start_transport(self):
        _, broker = self.open()
        mcp.Session(broker)
        broker.close()
        with self.assertRaises(ValueError):
            self.open()
        self.assertEqual(self.count(), 1)

    def test_attempt_approval_issuer_mismatch_before_reserve(self):
        for changes in ({"attempt_id": "different"}, {"approval_ref": "different"},
                        {"trusted_issuer": "subject"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.open(**changes)
        self.assertEqual(self.count(), 0)

    def test_source_or_spec_mismatch_before_reserve(self):
        for changes in ({"scope": replace(self.scope, source_tree="0"*40)},
                        {"spec": b"changed"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.open(**changes)
        self.assertEqual(self.count(), 0)

    def test_wrong_identity_no_fallback(self):
        with self.assertRaises(ValueError):
            self.open(ledger_id="different")
        self.assertEqual(self.count(), 0)

    def test_missing_ledger_no_implicit_provision(self):
        self.path.unlink()
        with self.assertRaises(sqlite3.Error):
            self.open()
        self.assertFalse(self.path.exists())

    def test_new_explicit_grant_is_not_old_scope(self):
        _, broker = self.open()
        broker.close()
        new = replace(self.scope, attempt="attempt-2", approval_ref="new-approval",
                      paths=("AGENTS.md",))
        _, next_broker = self.open(scope=new, attempt_id=new.attempt,
                                   approval_ref=new.approval_ref)
        self.assertEqual(self.count(), 2)
        r = next_broker.dispatch({"operation": "write_file", "repository": q.TARGET,
                                 "path": ".ai/project.md", "content": "old authority"})
        self.assertEqual(r["status"], "DENIED")
        self.assertFalse(next_broker.receipt()["events"][-1]["effect"])
        next_broker.close()


if __name__ == "__main__":
    unittest.main()
