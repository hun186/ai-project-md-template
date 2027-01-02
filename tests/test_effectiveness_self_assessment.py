"""Static contract checks for the AG-005 extension, not model-behavior proof."""
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
AI = REPO / "template" / ".ai"


class EffectivenessSelfAssessmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.log = (AI / "FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        cls.section = cls.log.split("## 專案自主自檢與效益分析", 1)[1]

    def test_six_dimensions_and_comparable_observation(self):
        for term in (
            "開發效益", "資源效率", "知識健康", "使用者體驗", "治理成本", "自我改善",
            "必要授權與可避免重問分列", "正常產品開發期", "框架採用／升級／驗測期",
            "混合期", "完整涵蓋才稱全量", "實際工具讀取量", "不能由未發現事故推論已避免事故",
            "不以關鍵詞出現次數判定語意重複", "不以 PR 數推算成本",
        ):
            with self.subTest(term=term):
                self.assertIn(term, self.section)

    def test_report_layers_and_privacy_boundaries(self):
        for term in (
            "使用者摘要", "約 500 字", "詳細分析", "非敏感中央問題回報提詞",
            "優先評估簡化、合併或移除", "UNKNOWN", "零寫入",
            "仍可獨立使用 PR 資料，不要求本地 Log",
            "不開 Issue/PR", "非寫入或修正授權", "原始 Log 仍不提交 Git 或自動傳輸",
        ):
            with self.subTest(term=term):
                self.assertIn(term, self.section)
        self.assertIn("一般工作不固定載入歷史 Log", self.section)

    def test_discoverable_natural_language_and_document_alignment(self):
        for path in (REPO / "README.md", REPO / "docs/FRAMEWORK_USAGE.md", AI / "PROMPTS.md"):
            with self.subTest(path=path):
                body = path.read_text(encoding="utf-8")
                self.assertIn("分析 AARM 最近的運作效益", body)
                self.assertIn("FRAMEWORK_LOG.md", body)
        core = (AI / "CORE.md").read_text(encoding="utf-8")
        self.assertIn("**框架運作自檢／效益分析**", core)
        self.assertNotIn("約 500 字", core)
        self.assertNotIn("正常產品開發期", core)


if __name__ == "__main__":
    unittest.main()
