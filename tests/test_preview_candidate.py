"""Static P1 candidate payload checks; not model or safety qualification."""
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "preview"
PAYLOAD = PREVIEW / "template"

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def text(name):
    return (PAYLOAD / ".ai" / (name + ".md")).read_text(encoding="utf-8")

class PreviewCandidateTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((PREVIEW / "manifest.json").read_text(encoding="utf-8"))

    def test_exact_payload_tree_and_blob_manifest(self):
        self.assertEqual(self.manifest["payload_path"], "preview/template")
        self.assertEqual(git("rev-parse", "HEAD:preview/template").decode().strip(),
                         self.manifest["payload_tree"])
        actual = {}
        for row in git("ls-tree", "-r", "-z", "HEAD:preview/template").split(b"\0"):
            if not row:
                continue
            meta, path = row.split(b"\t", 1)
            mode, kind, sha = meta.decode().split()
            self.assertEqual(kind, "blob")
            actual[path.decode()] = (mode, sha)
        expected = {f["path"]: (f["mode"], f["git_blob"]) for f in self.manifest["files"]}
        self.assertEqual(len(expected), len(self.manifest["files"]))
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), 40)
        for name, (mode, _) in actual.items():
            self.assertTrue(name.endswith(".md"), name)
            self.assertEqual(mode, "100644", name)
            self.assertTrue((PAYLOAD / name).is_file(), name)
        self.assertEqual({p.relative_to(PAYLOAD).as_posix() for p in PAYLOAD.rglob("*") if p.is_file()},
                         set(actual))

    def test_stable_payload_unchanged(self):
        self.assertEqual(git("rev-parse", "HEAD:template").decode().strip(),
                         "e2697d55f47f34636221c8fc27219b3ba551efac")
        self.assertFalse((ROOT / "template/.ai/PREVIEW.md").exists())

    def test_candidate_not_approval(self):
        self.assertEqual(self.manifest["classification"], "P1_CANDIDATE_NOT_APPROVED")
        self.assertFalse(self.manifest["released"])
        entry = (PREVIEW / "ENTRY.md").read_text(encoding="utf-8")
        for token in ("P1_CANDIDATE_NOT_APPROVED", "NOT_RELEASED", "不能由候選自身宣布 C 通過",
                      "無核准先回報 BLOCKED", "逐檔 blob", "T 目標核准"):
            self.assertIn(token, entry)

    def test_preview_native_and_explicit_entry_routes(self):
        names = ["AGENTS.md", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md",
                 *[".ai/platforms/" + n + ".md" for n in ("chatgpt-web", "claude-web", "gemini-web", "generic")]]
        for name in names:
            self.assertIn(".ai/CORE.md", (PAYLOAD / name).read_text(encoding="utf-8"), name)
        for name in ("CORE", "RESUME", "PROMPTS", "BOOTSTRAP", "UPGRADE", "UPDATE_FRAMEWORK",
                     "UPGRADE_VERIFICATION", "DELIVERY", "RESOURCE_MANAGEMENT", "ADAPTIVE_COLLABORATION"):
            self.assertIn(".ai/PREVIEW.md", text(name), name)

    def test_stage_and_state_contract(self):
        p = text("PREVIEW")
        for token in ("C：", "T / PREVIEW_PREPARING", "E / PREVIEW_READY_FOR_TRIAL",
                      "R：", "A / PREVIEW_ACTIVE", "PREVIEW_BLOCKED", "PREVIEW_EXPIRED",
                      "PREVIEW_ROLLED_BACK", "PREVIEW_ACTIVE 不等於 UNIVERSAL_ACTIVE",
                      "不得一般日常開發", "另有版本發布核准"):
            self.assertIn(token, p)
        self.assertIn("未核准占位", text("project"))

    def test_preservation_and_no_formal_cutover(self):
        p = text("PREVIEW")
        for token in ("逐檔映射", "Git 歷史", "較嚴格", "正式分支雙寫", "不 reset", "不 force-push",
                      "不能合併整條 preview 線", "全部適用正式 Gate", "三方比較", "無差異零寫入"):
            self.assertIn(token, p)
        for name in ("BOOTSTRAP", "UPGRADE", "UPDATE_FRAMEWORK", "UPGRADE_VERIFICATION"):
            self.assertIn("不得在 Preview 工作線執行正式安裝", text(name))
        for token in ("L1 Content Preservation", "L6 Retirement Gate", "核准不能豁免必要測試"):
            self.assertIn(token, text("UPGRADE_VERIFICATION"))

    def test_resource_and_resume_boundaries(self):
        for name in ("RESOURCE_MANAGEMENT", "ADAPTIVE_COLLABORATION"):
            self.assertIn(".ai/PREVIEW.md", text(name))
            self.assertIn("Tier 3", text(name))
        self.assertFalse((PAYLOAD / ".ai/resource-profile.md").exists())
        self.assertIn("不把舊交接當成新授權", text("RESUME"))
        self.assertIn("不允許普通接續改通道", text("RESUME"))
        self.assertIn("不啟動安裝、版本查詢、資源初始化、外部派遣或排程", text("PREVIEW"))

if __name__ == "__main__":
    unittest.main()
