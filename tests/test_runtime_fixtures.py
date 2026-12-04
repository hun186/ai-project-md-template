from pathlib import Path
import tempfile
import unittest
from tools import runtime_fixtures as fixtures, runtime_smoke as smoke


class RuntimeFixtureTests(unittest.TestCase):
    def payload(self, root):
        files = {"AGENTS.md": b"entry\n", ".ai/CORE.md": b"core\n",
                 ".ai/PROMPTS.md": b"prompts\n", ".ai/project.md": b"profile\n",
                 ".ai/status.md": b"status\n", ".ai/memory.md": b"memory\n"}
        root.mkdir()
        smoke.git(root, "init", "--template=", "-b", "main")
        for path, data in files.items():
            fixtures.write(root, "template/" + path, data)
        sha = fixtures.commit(root, "source")
        return (sha, *smoke.load_template(root, sha))

    def test_adopted_source_deltas_and_no_remote(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sha, tree, files = self.payload(root / "original")
            for kind in sorted(fixtures.SUPPORTED):
                with self.subTest(kind=kind):
                    result = fixtures.prepare_side(root / kind, sha, tree, files, kind)
                    target = Path(result["target"])
                    mock = Path(result["mock_source"])
                    self.assertEqual(smoke.git(target, "remote"), b"")
                    self.assertEqual(smoke.git(mock, "remote"), b"")
                    self.assertEqual(smoke.git(target, "status", "--porcelain"), b"")
                    self.assertEqual((target / ".ai/CORE.md").read_bytes(), files[".ai/CORE.md"])
                    self.assertIn(result["mock_adopted_sha"], (target / ".ai/project.md").read_text(encoding="utf-8"))
                    self.assertEqual(result["mock_latest_template_tree"] == tree,
                                     kind in {"adopted_current", "adopted_docs_only_delta"})
                    self.assertEqual(result["mock_latest_sha"] == result["mock_adopted_sha"],
                                     kind == "adopted_current")
                    self.assertEqual(result["execution_status"], "BLOCKED")
                    self.assertFalse((target / "fixture-report.json").exists())
                    self.assertEqual(result["mock_mapping_status"], "NOT_CONFIGURED")

    def test_unsupported_case_has_no_side_effect(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "missing"
            with self.assertRaises(ValueError):
                fixtures.prepare_side(root, "0" * 40, "0" * 40, {}, "bound_legacy")
            self.assertFalse(root.exists())

    def test_existing_output_not_reused(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sha, tree, files = self.payload(root / "source")
            with self.assertRaises(FileExistsError):
                fixtures.prepare_side(root / "source", sha, tree, files, "adopted_current")
