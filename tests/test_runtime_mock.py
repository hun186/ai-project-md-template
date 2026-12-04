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

    def test_stale_receipt_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            prep = self.build(Path(tmp))
            prep["target_head"] = prep["mock_latest_sha"]
            with self.assertRaises((ValueError, OSError, smoke.subprocess.SubprocessError)):
                broker.MockBroker.from_prepared(prep)
