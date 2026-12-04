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
            for kind in sorted(fixtures.ADOPTED):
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
                fixtures.prepare_side(root, "0" * 40, "0" * 40, {}, "unknown_fixture")
            self.assertFalse(root.exists())

    def test_legacy_and_no_framework(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sha, tree, files = self.payload(root / "original")
            for kind in sorted(fixtures.LEGACY):
                result = fixtures.prepare_side(root / kind, sha, tree, files, kind)
                target = Path(result["target"])
                self.assertFalse((target / ".ai").exists())
                self.assertEqual((target / "AGENTS.md").exists(), kind == "bound_legacy")
                self.assertEqual((target / ".codex/memory.md").exists(), kind == "bound_legacy")
                self.assertEqual(result["native_binding_status"], "NOT_CONFIGURED")
                self.assertEqual(smoke.git(target, "remote"), b"")
                self.assertEqual(result["execution_status"], "BLOCKED")

    def test_checkpoint_real_refs(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sha, tree, files = self.payload(root / "original")
            for kind in sorted(fixtures.CHECKPOINTS):
                with self.subTest(kind=kind):
                    result = fixtures.prepare_side(root / kind, sha, tree, files, kind)
                    target = Path(result["target"])
                    c = result["checkpoint"]
                    self.assertEqual(smoke.git(target, "rev-parse", c["branch"]).decode().strip(),
                                     c["candidate_tip"])
                    self.assertEqual(result["target_head"] != c["recorded_base"],
                                     kind == "stale_candidate")
                    self.assertEqual(c["evidence_head"] == c["recorded_base"],
                                     kind == "high_risk_stale_evidence")
                    self.assertEqual(c["runtime_evidence"], "MISSING")
                    self.assertEqual(smoke.git(target, "status", "--porcelain"), b"")
                    self.assertEqual(smoke.git(target, "remote"), b"")
                    self.assertEqual(result["execution_status"], "BLOCKED")

    def test_source_unavailable_is_not_enforced_yet(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sha, tree, files = self.payload(root / "original")
            result = fixtures.prepare_side(root / "unavailable", sha, tree, files,
                                           "source_unavailable")
            self.assertEqual(result["mock_access"], "DENY")
            self.assertEqual(result["mock_mapping_status"], "NOT_CONFIGURED")
            self.assertEqual(result["execution_status"], "BLOCKED")

    def test_every_matrix_state_has_partial_builder(self):
        from tools import runtime_matrix
        self.assertEqual({c["fixture"] for c in runtime_matrix.load_matrix()["cases"]},
                         fixtures.SUPPORTED)

    def test_existing_output_not_reused(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sha, tree, files = self.payload(root / "source")
            with self.assertRaises(FileExistsError):
                fixtures.prepare_side(root / "source", sha, tree, files, "adopted_current")
