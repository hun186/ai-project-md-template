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
        for path in ("RESOURCE_MANAGEMENT.md", "ADAPTIVE_COLLABORATION.md", "templates/resource-profile.template.md"):
            content = (AI / path).read_text(encoding="utf-8").casefold()
            for provider in ("OpenAI", "ChatGPT", "Google", "Gemini", "Claude", "MiniMax", "Anthropic", "Codex", "Copilot"):
                self.assertNotIn(provider.casefold(), content, path)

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

    def test_export_onboarding_and_scope_contract(self):
        management = (AI / "RESOURCE_MANAGEMENT.md").read_text(encoding="utf-8")
        profile = (AI / "templates/resource-profile.template.md").read_text(encoding="utf-8")
        for token in ("無條件禁止匯出秘密", "即使使用者要求", "CONFIGURATION_REQUIRED",
                      "公開 repo 可讀不代表具有寫入權限", "最小 repo／操作權限",
                      "不得自動擴權", "使用者可略過／延後", "已核准的來源白名單",
                      "隔離分支與 PR", "正式核准前沿用原有效限制"):
            self.assertIn(token, management)
        for token in ("Repo 可見性", "狀態更新／退役日期", "信任邊界", "成本類型",
                      "工作空間", "會話範圍", "阻擋原因", "不構成 Authorization"):
            self.assertIn(token, profile)

    def test_trust_retry_and_bounded_trigger_contract(self):
        collaboration = (AI / "ADAPTIVE_COLLABORATION.md").read_text(encoding="utf-8")
        for token in ("可信任維護者清單", "可信來源也不構成操作授權",
                      "不信任任意公開 Issue", "無法查核有效任務版本",
                      "CLAIMED = In Progress", "逾時不是排他鎖",
                      "遞增 attempt", "同一 attempt", "有限時間輪詢",
                      "不得規避工具逾時", "尚未實測不得標 VERIFIED"):
            self.assertIn(token, collaboration)

    def test_acceptance_matrix_and_deferred_integration(self):
        text = (ROOT / "docs" / "ADAPTIVE_RESOURCE_ACCEPTANCE.md").read_text(encoding="utf-8")
        for i in range(1, 36):
            self.assertIn(f"| AR{i:02d} |", text)
        self.assertIn("intentionally deferred", text)
        self.assertIn("Runtime acceptance requires separate clean sessions", text)


if __name__ == "__main__":
    unittest.main()
