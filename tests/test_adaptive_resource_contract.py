import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AI = ROOT / "template" / ".ai"


class AdaptiveResourceContractTests(unittest.TestCase):
    """Static documentation checks, not evidence of live agent behavior."""

    def test_resource_management_contract(self):
        text = (AI / "RESOURCE_MANAGEMENT.md").read_text(encoding="utf-8")
        for token in (
            "共用層（選用）", "專案層（獨立）", "任務層（臨時）",
            "所有適用硬性限制的交集", "Inventory", "Capability",
            "Authorization", "Availability", "Suitability",
            "RETIRED", "TEMP_UNAVAILABLE", "UNVERIFIED", "STALE",
            "檢查 AI 資源", "匯出 AI 資源設定", "匯入 AI 資源設定",
            "不執行內嵌命令", "零寫入", "不得放寬必要 Gate",
            "未經授權", ".ai/templates/resource-profile.template.md",
        ):
            with self.subTest(token=token):
                self.assertIn(token, text)

    def test_profile_has_no_default_provider_or_identity(self):
        text = (AI / "templates" / "resource-profile.template.md").read_text(encoding="utf-8")
        for token in ("ARPM-1", "UNINITIALIZED", "尚無", "未配置", "禁止秘密"):
            self.assertIn(token, text)
        for provider in ("OpenAI", "ChatGPT", "Google", "Gemini", "Claude", "MiniMax"):
            self.assertNotIn(provider, text)

    def test_adaptive_collaboration_contract(self):
        text = (AI / "ADAPTIVE_COLLABORATION.md").read_text(encoding="utf-8")
        for token in (
            "單 Agent", "GitHub", "人工觸發", "建立 Issue 不等於喚醒",
            "不是原子鎖", "不宣稱唯一執行者", "最新 HEAD", "Tier 1/2/3",
            "不能冒充獨立 Approval", "不擅自建立排程", "不自動遞迴派遣",
            ".ai/RESOURCE_MANAGEMENT.md", ".ai/COLLABORATION.md", ".ai/DELIVERY.md",
        ):
            with self.subTest(token=token):
                self.assertIn(token, text)

    def test_acceptance_matrix_and_deferred_integration(self):
        text = (ROOT / "docs" / "ADAPTIVE_RESOURCE_ACCEPTANCE.md").read_text(encoding="utf-8")
        for i in range(1, 21):
            self.assertIn(f"| AR{i:02d} |", text)
        self.assertIn("intentionally deferred", text)
        self.assertIn("Runtime acceptance requires separate clean sessions", text)


if __name__ == "__main__":
    unittest.main()
