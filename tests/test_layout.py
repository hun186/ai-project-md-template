import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "template"

class LayoutTests(unittest.TestCase):
    def test_platform_routes(self):
        entries = ["AGENTS.md", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"] + [".ai/platforms/" + n + ".md" for n in ("chatgpt-web", "claude-web", "gemini-web", "generic")]
        for name in entries:
            with self.subTest(name=name):
                self.assertIn(".ai/CORE.md", (ROOT / name).read_text(encoding="utf-8"))
    def test_shared_files(self):
        for name in ("CORE","COLLABORATION","PROMPTS","project","workflows","architecture","contracts","memory","decisions","known_issues","backlog","status","handoff","evidence","archive/README"):
            self.assertTrue((ROOT / ".ai" / (name + ".md")).is_file(), name)
    def test_no_legacy_namespace(self):
        for path in ROOT.rglob("*.md"):
            self.assertNotIn(".codex/", path.read_text(encoding="utf-8"), str(path))

if __name__ == "__main__":
    unittest.main()
