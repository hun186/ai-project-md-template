import re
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

    def test_immutable_task_scope_and_retry_contract(self):
        collaboration = (AI / "ADAPTIVE_COLLABORATION.md").read_text(encoding="utf-8")
        for token in ("不可變版本綁定", "同一可修改文本自帶 digest", "未授權 fork",
                      "ARPM1:<repo>", "部分輸出", "最多 2 次 attempt",
                      "共享 Issue/PR 留言時間軸", "HTTP 429", "最多 10 個工項",
                      "缺少上限", "READY 收據", "PREEXISTING"):
            self.assertIn(token, collaboration)

    def test_policy_and_profile_boundary(self):
        management = (AI / "RESOURCE_MANAGEMENT.md").read_text(encoding="utf-8")
        profile = (AI / "templates/resource-profile.template.md").read_text(encoding="utf-8")
        for token in ("不得透過任務層暫時放寬", "Tier 3", "不得 Tier 2 降級",
                      "未知敏感性", "原始環境變數", "新會話", "唯一測試 ID",
                      "ACO 自主診斷限安全唯讀檢查"):
            self.assertIn(token, management)
        for token in ("可信任維護者／來源白名單", "核准 repo／ref／PR", "有效期限／失效條件"):
            self.assertIn(token, profile)
        for path in ("RESOURCE_MANAGEMENT.md", "ADAPTIVE_COLLABORATION.md",
                     "COLLABORATION.md", "DELIVERY.md", "templates/resource-profile.template.md"):
            self.assertTrue((AI / path).is_file(), path)

    def test_candidate_not_routed_before_integration(self):
        # This assertion is intentionally temporary: replace with positive
        # route tests when the lifecycle integration is implemented.
        for path in ("CORE.md", "PROMPTS.md", "BOOTSTRAP.md", "UPGRADE.md"):
            content = (AI / path).read_text(encoding="utf-8")
            for name in ("RESOURCE_MANAGEMENT.md", "ADAPTIVE_COLLABORATION.md", "resource-profile.template.md"):
                self.assertNotIn(name, content, path)

    def test_acceptance_matrix_and_deferred_integration(self):
        text = (ROOT / "docs" / "ADAPTIVE_RESOURCE_ACCEPTANCE.md").read_text(encoding="utf-8")
        lines = text.splitlines()
        start = lines.index("| ID | Scenario | Required observation |")
        self.assertEqual(lines[start + 1], "| --- | --- | --- |")
        rows = lines[start + 2:start + 2 + 46]
        self.assertEqual(len(rows), 46)
        for i, row in enumerate(rows, 1):
            self.assertTrue(row.startswith(f"| AR{i:02d} |"), row)
            self.assertEqual(len(row.split("|")), 5, row)
            self.assertTrue(row.endswith("|"), row)
        self.assertEqual(len(re.findall(r"^\| AR\d{2} \|", text, re.MULTILINE)), 46)
        self.assertIn("intentionally deferred", text)
        self.assertIn("Runtime acceptance requires separate clean sessions", text)


if __name__ == "__main__":
    unittest.main()
