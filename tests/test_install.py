import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from install import install

class InstallTests(unittest.TestCase):
    def test_plan_and_repeat(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            plan = install(root)
            self.assertTrue(plan["create"])
            self.assertFalse(list(root.iterdir()))
            self.assertEqual(install(root, True)["mode"], "apply")
            self.assertFalse(install(root, True)["create"])
            self.assertTrue((root / ".ai/CORE.md").is_file())
    def test_conflict_blocks_all_writes(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "AGENTS.md").write_text("existing")
            r = install(root, True)
            self.assertIn("AGENTS.md", r["conflicts"])
            self.assertEqual((root / "AGENTS.md").read_text(), "existing")
            self.assertFalse((root / ".ai").exists())
    def test_legacy_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / ".codex").mkdir()
            self.assertTrue(install(root, True)["legacy"])
            self.assertFalse((root / ".ai").exists())
    def test_symlink_blocks(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as outside:
            root = Path(d)
            try:
                (root / ".ai").symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("symlink unavailable")
            self.assertTrue(install(root, True)["conflicts"])
            self.assertFalse(list(Path(outside).iterdir()))

if __name__ == "__main__":
    unittest.main()
