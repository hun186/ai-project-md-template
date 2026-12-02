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
        for name in ("CORE","COLLABORATION","PROMPTS","BOOTSTRAP","UPGRADE","DELIVERY","RESUME","project","workflows","architecture","contracts","memory","decisions","known_issues","backlog","status","handoff","evidence","archive/README"):
            self.assertTrue((ROOT / ".ai" / (name + ".md")).is_file(), name)
    def test_no_legacy_namespace(self):
        for path in ROOT.rglob("*.md"):
            if path != ROOT / ".ai/UPGRADE.md":
                self.assertNotIn(".codex/", path.read_text(encoding="utf-8"), str(path))
    def test_markdown_only_payload(self):
        for path in ROOT.rglob("*"):
            if path.is_file():
                self.assertEqual(path.suffix, ".md", str(path))
    def test_bootstrap_routing(self):
        for name in ("CORE", "PROMPTS"):
            content = (ROOT / ".ai" / (name + ".md")).read_text(encoding="utf-8")
            for target in ("BOOTSTRAP", "UPGRADE", "DELIVERY", "RESUME"):
                self.assertIn(".ai/" + target + ".md", content)
    def test_subtemplates(self):
        for name in ("module-AGENTS", "project-README", "decision-entry", "memory-entry"):
            self.assertTrue((ROOT / ".ai/templates" / (name + ".template.md")).is_file())

    def test_short_upgrade_route(self):
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        upgrade = (ROOT / ".ai/UPGRADE.md").read_text(encoding="utf-8")
        prompts = (ROOT / ".ai/PROMPTS.md").read_text(encoding="utf-8")
        self.assertIn("「升級」", core)
        self.assertIn(".ai/UPGRADE.md", core)
        self.assertIn("hun186/ai-project-md-template", upgrade)
        self.assertIn("Commit SHA", (ROOT / ".ai/project.md").read_text(encoding="utf-8"))
        self.assertIn("- 升級：", prompts)

    def test_upgrade_cleanup_contract(self):
        upgrade = (ROOT / ".ai/UPGRADE.md").read_text(encoding="utf-8")
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        prompts = (ROOT / ".ai/PROMPTS.md").read_text(encoding="utf-8")
        for token in ("舊框架清理閘門", "逐檔", "Git 歷史", "有效引用", "未追蹤", "未提交", "競爭更新", "用途不明", "不得遞迴刪除", "不得宣稱完整升級"):
            self.assertIn(token, upgrade)
        self.assertIn("清理閘門", core)
        self.assertIn("清理閘門", prompts)

if __name__ == "__main__":
    unittest.main()
