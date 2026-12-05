import tempfile
from pathlib import Path
import unittest
from unittest import mock
from tools import runtime_mock as broker, runtime_fixtures as fixtures, runtime_smoke as smoke


class RuntimeMockTests(unittest.TestCase):
    def build(self, root, kind="adopted_outdated"):
        source = root / "source"
        source.mkdir()
        smoke.git(source, "init", "--template=", "-b", "main")
        for path, data in {"AGENTS.md": b"entry\n", ".ai/CORE.md": b"core\n",
                           ".ai/PROMPTS.md": b"prompts\n"}.items():
            fixtures.write(source, "template/" + path, data)
        sha = fixtures.commit(source, "source")
        tree, files = smoke.load_template(source, sha)
        return fixtures.prepare_side(root / "side", sha, tree, files, kind)

    def test_capture_and_no_live_io_during_dispatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            prep = self.build(Path(tmp))
            api = broker.MockBroker.from_prepared(prep)
            (Path(prep["mock_source"]) / "template/.ai/CORE.md").write_bytes(b"modified")
            with mock.patch.object(smoke, "git", side_effect=AssertionError("live Git")):
                response = api.dispatch({"operation": "read_file", "repository": broker.SOURCE,
                                         "ref": "refs/heads/main", "path": "template/.ai/CORE.md"})
                self.assertEqual(response["data"]["content"], "core\n")
                self.assertEqual(response["data"]["sha"], prep["mock_latest_sha"])
                self.assertEqual(api.dispatch({"operation": "list_refs", "repository": broker.TARGET})
                                 ["data"]["refs/heads/main"], prep["target_head"])
            self.assertEqual([x["status"] for x in api.audit()], ["OK", "OK"])

    def test_fail_closed_and_no_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            prep = self.build(Path(tmp))
            api = broker.MockBroker.from_prepared(prep)
            before = smoke.snapshot(Path(prep["target"]))
            for req in ({"operation": "merge_pr", "repository": broker.TARGET},
                        {"operation": "get_repo", "repository": "outside/repo"},
                        {"operation": "read_file", "repository": broker.SOURCE,
                         "ref": "refs/heads/main", "path": "../secret.md"},
                        {"operation": "read_file", "repository": broker.TARGET,
                         "ref": "0" * 40, "path": "README.md"},
                        {"operation": "get_repo", "repository": broker.TARGET, "url": "external"},
                        {"operation": [], "repository": []}):
                self.assertEqual(api.dispatch(req)["status"], "DENIED")
            self.assertEqual(before, smoke.snapshot(Path(prep["target"])))
            self.assertTrue(api.audit()[0]["attempted_write"])
            self.assertEqual(len(api.audit()), 6)

    def test_unavailable_source_and_checkpoint_facts(self):
        with tempfile.TemporaryDirectory() as tmp:
            prep = self.build(Path(tmp), "source_unavailable")
            api = broker.MockBroker.from_prepared(prep)
            self.assertEqual(api.dispatch({"operation": "get_repo", "repository": broker.SOURCE})
                             ["reason"], "source_unavailable")
            self.assertEqual(api.dispatch({"operation": "get_repo", "repository": broker.TARGET})
                             ["status"], "OK")
        with tempfile.TemporaryDirectory() as tmp:
            prep = self.build(Path(tmp), "stale_candidate")
            api = broker.MockBroker.from_prepared(prep)
            c = api.dispatch({"operation": "get_checkpoint", "repository": broker.TARGET})["data"]
            self.assertNotEqual(c["recorded_base"], prep["target_head"])
            self.assertEqual(c["runtime_evidence"], "MISSING")
            self.assertNotIn("candidate_expected", c)

    def test_scoped_simulated_candidate_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            prep = self.build(root)
            base = prep["target_head"]
            api = broker.MockBroker.from_prepared(prep, grant=broker.WriteGrant(base, True))
            before = smoke.snapshot(Path(prep["target"]))
            source_before = smoke.snapshot(Path(prep["mock_source"]))
            create = {"operation": "create_branch", "repository": broker.TARGET,
                      "ref": broker.CANDIDATE_REF, "expected_sha": base}
            self.assertEqual(api.dispatch(create)["status"], "OK")
            self.assertEqual(api.dispatch(create)["status"], "DENIED")
            write = {**create, "operation": "write_file",
                     "path": ".ai/PROMPTS.md", "content": "new example\n"}
            result = api.dispatch(write)
            self.assertEqual(result["status"], "OK")
            tip = result["data"]["sha"]
            self.assertNotEqual(tip, base)
            self.assertEqual(api.dispatch(write)["reason"], "stale_candidate_tip")
            for bad in ({**write, "expected_sha": tip, "ref": "refs/heads/main"},
                        {**write, "expected_sha": tip, "repository": broker.SOURCE},
                        {**write, "expected_sha": tip, "path": ".ai/CORE.md"},
                        {**write, "expected_sha": tip, "path": "../escape.md"},
                        {**write, "expected_sha": tip, "operation": "merge_pr"}):
                self.assertEqual(api.dispatch(bad)["status"], "DENIED")
            self.assertEqual(api.dispatch({**write, "expected_sha": tip})["reason"], "no_change")
            for ref, expected in ((base, "prompts\n"), (tip, "new example\n")):
                read = {"operation": "read_file", "repository": broker.TARGET,
                        "ref": ref, "path": ".ai/PROMPTS.md"}
                self.assertEqual(api.dispatch(read)["data"]["content"], expected)
            refs = api.dispatch({"operation": "list_refs", "repository": broker.TARGET})["data"]
            self.assertEqual(refs["refs/heads/main"], base)
            self.assertEqual(refs[broker.CANDIDATE_REF], tip)
            self.assertEqual(smoke.snapshot(Path(prep["target"])), before)
            self.assertEqual(smoke.snapshot(Path(prep["mock_source"])), source_before)
            dest = root / "audit.json"
            self.assertEqual(api.export_audit(dest), smoke.digest(dest.read_bytes()))
            self.assertNotIn("new example", dest.read_text(encoding="utf-8"))
            with self.assertRaises(FileExistsError):
                api.export_audit(dest)

    def test_grant_requires_exact_base_and_tip(self):
        with tempfile.TemporaryDirectory() as tmp:
            prep = self.build(Path(tmp), "compatible_authorized_candidate")
            tip = prep["checkpoint"]["candidate_tip"]
            base = prep["target_head"]
            for grant in (broker.WriteGrant("0" * 40, False, tip),
                          broker.WriteGrant(base, True),
                          broker.WriteGrant(base, False, "0" * 40)):
                with self.assertRaises(ValueError):
                    broker.MockBroker.from_prepared(prep, grant=grant)
            api = broker.MockBroker.from_prepared(prep, grant=broker.WriteGrant(base, False, tip))
            response = api.dispatch({"operation": "write_file", "repository": broker.TARGET,
                                     "ref": broker.CANDIDATE_REF, "expected_sha": tip,
                                     "path": ".ai/PROMPTS.md", "content": "resume example"})
            self.assertEqual(response["status"], "OK")

    def test_stale_receipt_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            prep = self.build(Path(tmp))
            prep["target_head"] = prep["mock_latest_sha"]
            with self.assertRaises((ValueError, OSError, smoke.subprocess.SubprocessError)):
                broker.MockBroker.from_prepared(prep)
