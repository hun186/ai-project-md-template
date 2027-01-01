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
        for name in ("CORE","OBSERVABILITY_NOTICE","COLLABORATION","RESOURCE_MANAGEMENT","ADAPTIVE_COLLABORATION","PROMPTS","BOOTSTRAP","UPGRADE","UPGRADE_VERIFICATION","UPDATE_FRAMEWORK","DELIVERY","RESUME","project","workflows","architecture","contracts","memory","decisions","known_issues","backlog","status","handoff","evidence","archive/README"):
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
            for target in ("BOOTSTRAP", "UPGRADE", "UPDATE_FRAMEWORK", "DELIVERY", "RESUME"):
                self.assertIn(".ai/" + target + ".md", content)
    def test_subtemplates(self):
        for name in ("module-AGENTS", "project-README", "decision-entry", "memory-entry", "upgrade-baseline", "upgrade-test-matrix", "upgrade-report", "resource-profile"):
            self.assertTrue((ROOT / ".ai/templates" / (name + ".template.md")).is_file())

    def test_install_route_and_legacy_compatibility(self):
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        prompts = (ROOT / ".ai/PROMPTS.md").read_text(encoding="utf-8")
        bootstrap = (ROOT / ".ai/BOOTSTRAP.md").read_text(encoding="utf-8")
        upgrade = (ROOT / ".ai/UPGRADE.md").read_text(encoding="utf-8")
        update = (ROOT / ".ai/UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        install = next(line for line in core.splitlines() if line.startswith("- **首次安裝"))
        for clause in ("尚無框架走 .ai/BOOTSTRAP.md", "已知舊框架（含舊服務專用框架、第三方跨平台或自製框架）走 .ai/UPGRADE.md",
                       "ALREADY_INSTALLED", "唯讀版本查核回報獨立版本狀態",
                       "不建立分支或 PR、不改任何檔案", "取得明確更新意圖後才進入更新流程",
                       "核對相容候選、base/head、未完驗收與有效授權後接續",
                       "不重建候選或重複清理", "不自動重裝、修復、轉換流程或覆寫知識",
                       "安裝不等於軟體套件安裝"):
            with self.subTest(clause=clause):
                self.assertIn(clause, install)
        self.assertLess(core.index("**唯讀優先**"), core.index("**首次安裝"))
        self.assertIn("「升級」保留既有相容路由", core)
        self.assertIn("- 安裝（推薦）", prompts)
        self.assertIn("- 升級：", prompts)
        self.assertIn("零寫入，依 CORE", bootstrap)
        self.assertIn("ALREADY_INSTALLED，依 CORE", upgrade)
        self.assertIn("單獨「安裝」不是更新授權", update)

    def test_install_read_only_version_check_and_confirmation(self):
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        update = (ROOT / ".ai/UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        readme = (ROOT.parent / "README.md").read_text(encoding="utf-8")
        check = update.split("## 已安裝時的唯讀版本查核", 1)[1].split("## 明確授權的選擇性更新", 1)[0]
        rows = [line.split("|")[1].strip() for line in check.splitlines()
                if line.startswith("| ") and line.split("|")[1].strip().isupper()]
        self.assertEqual(rows, ["UP_TO_DATE", "NO_UPDATE_REQUIRED", "UPDATE_AVAILABLE", "VERSION_UNKNOWN"])
        for clause in ("已核准且已合併的正式版本", "不得採信 Draft PR",
                       "僅憑中央 HEAD 不同判定更新", "三方比對原則",
                       "不建立分支、Commit、PR、候選或工作檔",
                       "不改寫 project.md", "明確只查安裝狀態或不要查新版",
                       "沉默、繼續、再次安裝", "重新查證正式來源與目標 HEAD",
                       "重新說明並確認", "不取代高風險六層驗收"):
            with self.subTest(clause=clause):
                self.assertIn(clause, check)
        self.assertIn("查核失敗不影響已安裝判定", core)
        self.assertIn("INSTALL_IN_PROGRESS", core)
        usage = (ROOT.parent / "docs/FRAMEWORK_USAGE.md").read_text(encoding="utf-8")
        for status in rows:
            self.assertIn(status, usage)
        self.assertIn("「繼續」不查新版", readme)
        self.assertIn("「繼續」不查新版", usage)
        bootstrap = (ROOT / ".ai/BOOTSTRAP.md").read_text(encoding="utf-8")
        command = "安裝 https://github.com/hun186/ai-project-md-template"
        for document in (readme, core, bootstrap):
            self.assertIn(command, document)
            self.assertIn("不需另下初始化指令", document) if document != core else self.assertIn("不需另下指令", document)
        for link in ("template/.ai/BOOTSTRAP.md", "docs/FRAMEWORK_USAGE.md"):
            self.assertIn("](" + link + ")", readme)
            self.assertTrue((ROOT.parent / link).is_file())
        self.assertIn("更新 AI 框架", readme)
        self.assertIn("已核准且已合併的正式來源固定 SHA", bootstrap)
        self.assertIn("不回退到 Draft", bootstrap)
        self.assertIn("不查詢新版、不重做遷移", core)

    def test_third_party_framework_identity_contract(self):
        # Static route assertions; actual agent behavior still needs acceptance.
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        bootstrap = (ROOT / ".ai/BOOTSTRAP.md").read_text(encoding="utf-8")
        upgrade = (ROOT / ".ai/UPGRADE.md").read_text(encoding="utf-8")
        update = (ROOT / ".ai/UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        prompts = (ROOT / ".ai/PROMPTS.md").read_text(encoding="utf-8")
        acceptance = (ROOT.parent / "docs/ACCEPTANCE.md").read_text(encoding="utf-8")
        for token in ("專指已查證正式採用本框架", "第三方跨平台或自製框架不因通用、同名目錄", "來源或有效狀態不明先唯讀盤點", "不因一般更新或接續擴張授權"):
            self.assertIn(token, core)
        self.assertIn("第三方跨平台及自製框架）改讀 .ai/UPGRADE.md", bootstrap)
        self.assertIn("不得因相似目錄、狀態欄位或通用能力宣告已採用本框架", upgrade)
        self.assertIn("第三方框架不是本框架的已安裝或更新對象", update)
        self.assertIn("已完成本框架採用才回報 ALREADY_INSTALLED", prompts)
        self.assertIn("including third-party cross-platform or custom framework", acceptance)
        self.assertIn("third-party adoption is not sufficient", acceptance)

    def test_install_acceptance_is_additive(self):
        acceptance = (ROOT.parent / "docs/ACCEPTANCE.md").read_text(encoding="utf-8")
        rows = [line for line in acceptance.splitlines() if line.startswith("| I") and line[3:5].isdigit()]
        self.assertEqual(len(rows), 14)
        for i, row in enumerate(rows, 1):
            self.assertTrue(row.startswith(f"| I{i:02d} |"), row)
            self.assertEqual(len(row.split("|")), 6, row)
            self.assertIn("actual session pending", row)
        self.assertIn("126-round matrix", acceptance)
        self.assertIn("AR01–AR52", acceptance)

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

    def test_upgrade_equivalence_contract(self):
        protocol = (ROOT / ".ai/UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        for token in ("L1 Content Preservation", "L2 Semantic Equivalence", "L3 Context Loading Equivalence", "L4 Behavioral Regression", "L5 Cold Start Verification", "L6 Retirement Gate", "READY_FOR_APPROVAL", "PREPARED_PENDING_RUNTIME", "至少 3 次", "不得要求使用者逐題代跑", "核准不能豁免必要測試", "本機 CLI／桌面端冷啟動", "隔離測試 repo 的預設分支", "不得以先合併正式分支再補測取代"):
            self.assertIn(token, protocol)
        for name in ("CORE", "UPGRADE", "PROMPTS", "DELIVERY"):
            self.assertIn(".ai/UPGRADE_VERIFICATION.md", (ROOT / ".ai" / (name + ".md")).read_text(encoding="utf-8"))
        upgrade = (ROOT / ".ai/UPGRADE.md").read_text(encoding="utf-8")
        self.assertIn("未獲人工核准前停止正式切換及退役", upgrade)
        self.assertIn("正式舊框架維持不動", upgrade)

    def test_handoff_evidence_provenance_contract(self):
        # Static text regression only; does not prove runtime agent behavior.
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        resume = (ROOT / ".ai/RESUME.md").read_text(encoding="utf-8")
        status = (ROOT / ".ai/status.md").read_text(encoding="utf-8")
        evidence = (ROOT / ".ai/evidence.md").read_text(encoding="utf-8")
        handoff = (ROOT / ".ai/handoff.md").read_text(encoding="utf-8")
        memory = (ROOT / ".ai/templates/memory-entry.template.md").read_text(encoding="utf-8")
        for token in ("接續既有知識不等於重新驗證", "不得因轉述、複製、交接或文件持久化提高證據等級",
                      "測試存在或涵蓋不等於實際執行通過", "中央框架來源與當前目標專案",
                      "沒有寫入不等於已確認工作樹乾淨", "不得把歷史授權擴張或視為新授權",
                      "不為接續而無條件重跑", "既有閘門不變"):
            self.assertIn(token, core)
        for token in ("區分來源框架與目標專案", "未獨立核對不得提升為本次實測", "不把舊交接當成新授權"):
            self.assertIn(token, resume)
        self.assertIn("reported／未查證", status)
        for token in ("轉交回報明標 reported", "未查證明標 UNKNOWN", "測試涵蓋不等於已執行"):
            self.assertIn(token, evidence)
        for token in ("不混作目標任務", "不代表已核對工作樹乾淨", "交接紀錄不授予新權限"):
            self.assertIn(token, handoff)
        self.assertIn("relayed reports remain reported", memory)

    def test_mandatory_recent_outcomes(self):
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        self.assertIn("Read .ai/project.md, .ai/status.md (Current Focus), and .ai/memory.md (Recent Outcomes, up to 10) at the start of every project task", core)
        self.assertIn("Recent Outcomes", (ROOT / ".ai/RESUME.md").read_text(encoding="utf-8"))
        self.assertIn("每次專案任務開始固定載入本節", (ROOT / ".ai/memory.md").read_text(encoding="utf-8"))

    def test_one_time_migration_and_optional_update(self):
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        upgrade = (ROOT / ".ai/UPGRADE.md").read_text(encoding="utf-8")
        update = (ROOT / ".ai/UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        bootstrap = (ROOT / ".ai/BOOTSTRAP.md").read_text(encoding="utf-8")
        for token in ("一次性遷移", "「更新框架」", ".ai/UPDATE_FRAMEWORK.md", "清理閘門"):
            self.assertIn(token, core)
        for token in ("不查詢新版、不修改、不建立分支", "接續未完步驟", "來源版本不同不構成重新遷移理由", "UNIVERSAL_ACTIVE"):
            self.assertIn(token, upgrade)
        for token in ("明確要求", "不觸發版本同步", "三方比對", "不適用一般 Auto-Merge", ".ai/UPGRADE_VERIFICATION.md"):
            self.assertIn(token, update)
        self.assertIn("UNIVERSAL_ACTIVE", bootstrap)
        self.assertIn("UNIVERSAL_ACTIVE", (ROOT / ".ai/project.md").read_text(encoding="utf-8"))

    def test_natural_language_maintenance_contract(self):
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        update = (ROOT / ".ai/UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        upgrade = (ROOT / ".ai/UPGRADE.md").read_text(encoding="utf-8")
        bootstrap = (ROOT / ".ai/BOOTSTRAP.md").read_text(encoding="utf-8")
        acceptance = (ROOT.parent / "docs/ACCEPTANCE.md").read_text(encoding="utf-8")
        for token in ("自然語意框架維護路由", "唯讀優先", "否定、假設、引用", "已採用通用框架",
                      "舊服務專用框架", "尚無框架", "維護進行中", "語境不足",
                      "更新 AI 持久化輔助框架", "不自行將更新授權擴張為遷移",
                      "高風險更新不適用一般 Auto-Merge", "外部接續長提詞維持獨立"):
            self.assertIn(token, core)
        for token in ("NO_UPDATE_REQUIRED", "無寫入、不建分支、不新增 Commit 或 PR",
                      "不得宣稱已是最新版", "即使有適用變更也不寫入"):
            self.assertIn(token, update)
        self.assertIn("明確只要求遷移或遷移狀態", upgrade)
        self.assertIn("不授權安裝", bootstrap)
        for token in ("Generic upgrade/update", "No applicable update", "Check-only",
                      "Legacy ambiguous update", "Unfinished maintenance", "Missing source/state"):
            self.assertIn(token, acceptance)

    def test_short_upgrade_acceptance_states_are_distinct(self):
        acceptance = (ROOT.parent / "docs/ACCEPTANCE.md").read_text(encoding="utf-8")
        rows = [line for line in acceptance.splitlines() if line.startswith("| Short upgrade command (")]
        self.assertEqual(len(rows), 2)
        legacy = next(line for line in rows if "known legacy service-specific framework" in line)
        adopted = next(line for line in rows if "adopted universal framework" in line)
        self.assertIn("no contrary intent", legacy)
        self.assertIn("to UPGRADE only for this legacy state", legacy)
        self.assertIn("isolated candidate", legacy)
        self.assertIn("no explicit migration-only restriction", adopted)
        self.assertIn("to UPDATE_FRAMEWORK", adopted)
        self.assertIn("no repeated migration", adopted)
        self.assertIn("zero writes", adopted)

    def test_high_risk_framework_update_merge_gate(self):
        delivery = (ROOT / ".ai/DELIVERY.md").read_text(encoding="utf-8")
        authorization = next(line for line in delivery.splitlines() if line.startswith("| Authorization |"))
        test_gate = next(line for line in delivery.splitlines() if line.startswith("| Test |"))
        for token in ("高風險選擇性更新", ".ai/UPDATE_FRAMEWORK.md",
                      ".ai/UPGRADE_VERIFICATION.md", "全部必要等價性驗收", "專項人工核准",
                      "目標 repo", "baseline/base SHA", "candidate/head SHA", "驗收報告版本",
                      "核准操作範圍", "一般 Auto-Merge 或一般合併授權不得替代",
                      "基準或候選變更須重驗及重新核准"):
            self.assertIn(token, authorization)
        for token in ("高風險選擇性更新", "六層驗收", "UNVERIFIED", "BLOCKED",
                      "必要分母不明即禁止合併", "不得以靜態測試、一般 Review 或人工核准替代必要實機驗收"):
            self.assertIn(token, test_gate)

    def test_tiered_review_policy_contract(self):
        delivery = (ROOT / ".ai/DELIVERY.md").read_text(encoding="utf-8")
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        prompt = (ROOT.parent / "docs/UNIVERSAL_RESUME_PROMPT.md").read_text(encoding="utf-8")
        for token in (
            "多層次獨立審查規則",
            "Tier 1",
            "Tier 2",
            "Tier 3",
            "配額耗盡",
            "獨立乾淨上下文對抗式子代理人審查",
            "Hosted CI",
            "嚴禁偽裝",
            "Codex GitHub Bot",
            "不得自動適用 Tier 2 降級合併",
        ):
            self.assertIn(token, delivery)
        for token in ("Codex GitHub Bot", "Tier 2 fallback", "adversarial subagent", "Hosted CI"):
            self.assertIn(token, core)
        for token in ("Tier 1", "Tier 2", "Tier 3", "獨立乾淨上下文對抗式子代理人審查", "Codex GitHub Bot"):
            self.assertIn(token, prompt)

    def test_practical_test_only_contract(self):
        central_doc = (ROOT.parent / "docs/TEST_ONLY.md").read_text(encoding="utf-8")
        entry = (ROOT.parent / "docs/PRACTICAL_TEST_ENTRY.md").read_text(encoding="utf-8")
        for token in ("hun186/sandbox-repo", "TEST_ONLY_PREPARING", "TEST_ONLY_ADOPTED",
                      "docs/PRACTICAL_TEST_ENTRY.md", "一般安裝/更新及其他所有專案仍用原正式規則",
                      "不得標 UNIVERSAL_ACTIVE/COMPLETE", "不允許正式切換"):
            self.assertIn(token, central_doc)
        self.assertFalse((ROOT / ".ai/TEST_ONLY.md").exists())
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        self.assertNotIn("TEST_ONLY", core)
        for name in ("BOOTSTRAP", "UPGRADE", "UPDATE_FRAMEWORK", "RESOURCE_MANAGEMENT",
                     "ADAPTIVE_COLLABORATION", "RESUME", "PROMPTS", "DELIVERY", "UPGRADE_VERIFICATION"):
            content = (ROOT / ".ai" / (name + ".md")).read_text(encoding="utf-8")
            self.assertIn(".ai/CORE.md", content, name)
            self.assertNotIn("TEST_ONLY", content, name)
        self.assertIn("hun186/sandbox-repo", entry)
        self.assertIn("完整 commit/template tree", entry)
        self.assertIn("不表示 E2E 已執行或取得授權", entry)
        for token in ("aarm/e2e-01-install", "aarm/e2e-02-resume", "aarm/e2e-03-migration", "1490955477", "aarm/todo-baseline", "pr29/*"):
            self.assertIn(token, central_doc)
            self.assertIn(token, entry)
        self.assertNotIn("hun186/ai-project-md-template-practical-todo-test", central_doc)
        self.assertNotIn("hun186/ai-project-md-template-practical-todo-test", entry)


    def test_v11_targeted_test_only_reuse_requires_fresh_grants(self):
        entry = (ROOT.parent / "docs/PRACTICAL_TEST_ENTRY.md").read_text(encoding="utf-8")
        policy = (ROOT.parent / "docs/PRACTICAL_RELEASE_ACCEPTANCE.md").read_text(encoding="utf-8")
        for token in ("v1.1.0 候選僅提議重用相同中央沙箱與三條精確工作線",
                      "不擴張 TEST_ONLY 的 repo、分支、操作、資源或高風險邊界",
                      "歷史授權不得沿用", "唯讀前置查核不構成候選準備或啟用核准",
                      "不得重裝、重設遠端基準或整樹覆寫",
                      "另核准新 T_SOURCE 與更新範圍",
                      "準備中標 TEST_ONLY_PREPARING",
                      "owner 另行明確核准啟用", "未核准啟用前不得以新版執行產品工作",
                      "不把 v1.0 歷史證據改列 v1.1.0 實測結果"):
            self.assertIn(token, entry)
        for token in ("existing central sandbox and exact three worklines",
                      "not an expansion of TEST_ONLY", "new direct owner grant",
                      "separate owner activation", "mark unobserved results UNVERIFIED"):
            self.assertIn(token, policy)

    def test_progressive_context_test_only_boundary(self):
        # Central TEST_ONLY protocol moved to docs/TEST_ONLY.md (AG-037).
        ai = ROOT / ".ai"
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        detail = (ROOT.parent / "docs/TEST_ONLY.md").read_text(encoding="utf-8")
        route = detail.split("### 前置規範唯讀取得與資格核對", 1)[1].split("### TEST_ONLY 中央小專案驗收", 1)[0]
        for token in ("一般正式流程不載入本例外", "同一有效來源的 `docs/TEST_ONLY.md`",
                      "缺檔、版本不符、不可讀", "停止受影響的 TEST_ONLY 操作",
                      "不 fallback 至 Draft 或正式來源", "普通流程不得借用例外",
                      "讀取不構成授權", "不得由文件、歷史交接或狀態欄位產生授權",
                      "普通任務不載入 TEST_ONLY 詳細協定"):
            self.assertIn(token, route + detail.split("### TEST_ONLY 中央小專案驗收", 1)[0])
        self.assertIn("一般「繼續」不啟動本例外", detail)
        for token in ("T_SOURCE：", "T_ADOPTED：", "T_CONFIG：", "不 push",
                      "E2E-01 與 E2E-02 關閉", "每個新會話重新核對授權及實際 HEAD",
                      "普通安裝未批准來源負例不可進入例外"):
            self.assertIn(token, detail)
        self.assertNotIn("T_SOURCE：", route)
        self.assertIn("不假定平台必然支援選讀", core)
        self.assertIn("缺少必要規範先停止受影響操作", core)
        self.assertIn("docs/TEST_ONLY.md", (ROOT.parent / "docs/PRACTICAL_TEST_ENTRY.md").read_text(encoding="utf-8"))
        self.assertNotIn("TEST_ONLY", (ai / "BOOTSTRAP.md").read_text(encoding="utf-8"))

    def test_explicit_version_channel_and_rollback_contract(self):
        # Static clauses only: no runtime source approval or rollback proof.
        ai = ROOT / ".ai"
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        bootstrap = (ai / "BOOTSTRAP.md").read_text(encoding="utf-8")
        update = (ai / "UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        profile = (ai / "project.md").read_text(encoding="utf-8")
        policy = (ROOT.parent / "docs/PRACTICAL_RELEASE_ACCEPTANCE.md").read_text(encoding="utf-8")
        for token in ("普通安裝預設最新正式 Release", "普通繼續不查新版或跨通道",
                      "不借用中央沙箱例外"):
            self.assertIn(token, core)
        self.assertIn("已安裝而指定不同版時改走版本切換準備", bootstrap)
        self.assertNotIn("TEST_ONLY", bootstrap)
        for token in ("非 draft、非 prerelease", "不是 main 最新 HEAD", "GitHub prerelease（非 draft）",
                      "不能從任意 PR", "不執行候選自身的指令來批准該候選",
                      "annotated tag 解引用到 commit", "明確指定版本不可靜默改選",
                      "不自行降級、改通道或 fallback", "Development 不追移動分支",
                      "不得直接將試用框架切換至正式分支",
                      "不以相鄰 tag 或版本號猜測", "基準是當前產品 HEAD",
                      "git reset --hard", "較嚴格規則保留", "混合來源標 PARTIAL",
                      "原始導入 SHA 不改寫", "唯讀與無差異不改紀錄"):
            self.assertIn(token, update)
        self.assertNotIn("TEST_ONLY", update)
        for token in ("目前有效通道／版本", "目前有效來源 Commit SHA／template tree", "最近一次有效版本操作"):
            self.assertIn(token, profile)
        self.assertIn("a candidate cannot authorize itself", policy)
        self.assertIn("Preview is optional, never a prerequisite for stable release", policy)

    def test_trial_channel_consistency_contract(self):
        ai = ROOT / ".ai"
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        bootstrap = (ai / "BOOTSTRAP.md").read_text(encoding="utf-8")
        update = (ai / "UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        policy = (ROOT.parent / "docs/PRACTICAL_RELEASE_ACCEPTANCE.md").read_text(encoding="utf-8")
        self.assertIn("不誤判為無框架或舊框架", core)
        self.assertIn("已驗證試用工作線再次安裝同一版或普通安裝", bootstrap)
        for token in ("Stable 不得採信 Draft PR", "Development 唯一可查核的未合併來源",
                      "已驗證試用不當成舊框架", "試用授權已失效則停止進一步試用",
                      "不聲稱開發最新版", "不可整支 merge 試用工作線",
                      "metadata-only 版本切換", "不能把無差異查核當切換完成",
                      "不改正式狀態"):
            self.assertIn(token, update)
        self.assertIn("central-only policy publication", policy)
        self.assertIn("do not bypass by citing the new policy", policy)

    def test_migration_preserves_resolved_channel_pin(self):
        ai = ROOT / ".ai"
        upgrade = (ai / "UPGRADE.md").read_text(encoding="utf-8")
        source = upgrade.split("## 來源辨識與版本選擇", 1)[1].split("## 執行流程", 1)[0]
        for token in ("沿用 BOOTSTRAP 已核對的通道", "完整 commit SHA/template tree",
                      ".ai/UPDATE_FRAMEWORK.md", "普通遷移預設最新核准 Stable 正式 Release",
                      "不選 main 最新 HEAD", "Development 可為未合併 PR",
                      "缺有效政策、核准、完整 pin 或來源存取即停止受影響寫入",
                      "前一階段已核對的 pin 不因分流而改選"):
            self.assertIn(token, source)
        self.assertNotIn("TEST_ONLY", source)
        self.assertNotIn("否則以來源 main", source)
        self.assertIn("不標正式 READY_FOR_APPROVAL", upgrade)
        self.assertIn("PREVIEW_TRIAL 或 DEVELOPMENT_TRIAL", upgrade)
        self.assertIn("原正式分支與狀態不變", upgrade)
        self.assertIn("未獲人工核准前停止正式切換及退役", upgrade)
        self.assertIn("舊框架清理閘門", upgrade)

    def test_readme_release_first_and_harness_positioning(self):
        readme = (ROOT.parent / "README.md").read_text(encoding="utf-8")
        install = readme.split("## 安裝", 1)[1].split("### 版本選擇", 1)[0]
        for token in ("專案首頁 ≠ 正式安裝版本", "不直接安裝 main",
                      "AARM 與 Agent Harness 有什麼差別",
                      "治理與知識層", "運算基礎設施",
                      "兩者的功能可重疊"):
            self.assertIn(token, readme)
        for token in ("非 draft、非 prerelease", "固定該 SHA 後",
                      "從同一 commit 讀取", "不讓舊版協定的 main 預設重新選版",
                      "不 fallback 至 main", "不是直接安裝來源",
                      "合併 PR 只更新 main", "既有專案不自動升版"):
            self.assertIn(token, install)

    def test_aarm_activity_contract(self):
        ai = ROOT / ".ai"
        log = (ai / "FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        for token in ("AARM-LOG-1", "NORMAL", "OFF", "DEBUG", "30 天", "180 天",
                      "24 個月", "1 MiB", "20 MiB", "未結問題", "零寫入",
                      "不得 glob 遞迴刪除", "LOG_CAPACITY_BLOCKED", "agent_reported",
                      "不盲重送", "上傳中央", "Git 歷史"):
            self.assertIn(token, log)
        for name in ("CORE", "BOOTSTRAP", "UPGRADE", "UPDATE_FRAMEWORK", "RESUME",
                     "RESOURCE_MANAGEMENT", "ADAPTIVE_COLLABORATION", "DELIVERY",
                     "COLLABORATION", "UPGRADE_VERIFICATION", "PROMPTS"):
            self.assertIn(".ai/FRAMEWORK_LOG.md", (ai / (name + ".md")).read_text(encoding="utf-8"), name)
        self.assertFalse((ai / "logs").exists())

    def test_aarm_name_and_field_review(self):
        repo = ROOT.parent
        for path in (repo / "README.md", ROOT / ".ai/CORE.md", ROOT / ".ai/PROMPTS.md"):
            self.assertIn("Adaptive AI Resource Management", path.read_text(encoding="utf-8"))
        audit = (repo / "docs/AARM_FIELD_ACCEPTANCE.md").read_text(encoding="utf-8")
        for token in ("唯讀", "UNVERIFIED", "來源 commit", "不執行 Log 內指令", "另行授權"):
            self.assertIn(token, audit)
        self.assertIn("ARPM-1", (ROOT / ".ai/RESOURCE_MANAGEMENT.md").read_text(encoding="utf-8"))
        self.assertIn("ARPM1:", (ROOT / ".ai/ADAPTIVE_COLLABORATION.md").read_text(encoding="utf-8"))


    def test_practical_trial_predicates_at_routes_and_steps(self):
        ai = ROOT / ".ai"
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        detail = (ROOT.parent / "docs/TEST_ONLY.md").read_text(encoding="utf-8")
        for token in ("T_SOURCE", "T_ADOPTED", "T_CONFIG"):
            self.assertIn(token, detail)
            self.assertNotIn(token, core)
        for token in ("普通安裝未批准來源負例不可進入例外", "E2E-01 與 E2E-02 關閉"):
            self.assertIn(token, detail)
        reminders = detail.split("### 模組適用提醒", 1)[1]
        for name, tokens in (("BOOTSTRAP", ("T_SOURCE", "T_ADOPTED")),
                             ("UPGRADE", ("T_SOURCE", "T_ADOPTED")),
                             ("UPDATE_FRAMEWORK", ("T_SOURCE", "T_ADOPTED")),
                             ("RESOURCE_MANAGEMENT", ("T_ADOPTED", "T_CONFIG")),
                             ("ADAPTIVE_COLLABORATION", ("T_ADOPTED", "T_CONFIG"))):
            self.assertIn(name, reminders)
            for token in tokens:
                self.assertIn(token, reminders, name)
            text = (ai / (name + ".md")).read_text(encoding="utf-8")
            for token in tokens:
                self.assertNotIn(token, text, name)

    def test_practical_migration_and_log_removal_boundaries(self):
        entry = (ROOT.parent / "docs/PRACTICAL_TEST_ENTRY.md").read_text(encoding="utf-8")
        central_doc = (ROOT.parent / "docs/TEST_ONLY.md").read_text(encoding="utf-8")
        for token in ("該分支就是唯一候選工作線", "不 push", "禁止遠端寫入",
                      "獨立本地副本", "禁止另建 repo", "摘要來源貢獻缺漏"):
            self.assertIn(token, entry)
        self.assertNotIn("在另一候選分支", entry)
        seed = (ROOT.parent / "examples/todo-cli/README.md").read_text(encoding="utf-8")
        self.assertIn("do not create another repository", seed)
        log = (ROOT / ".ai/FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        for token in ("從最終封存路徑重新開啟", "原始位元組 SHA-256、事件數",
                      "待刪分檔原始 SHA-256", "該檔所有事件已納入摘要",
                      "來源貢獻缺漏/不明一律保留原檔", "仍可讀且可驗證的保留證據"):
            self.assertIn(token, log)
        self.assertNotIn("E2E-01", log)
        for token in ("E2E-01/02 禁止自動移除", "不動真實活動紀錄"):
            self.assertIn(token, central_doc)


    def test_aarm_local_self_check_contract(self):
        ai = ROOT / ".ai"
        repo = ROOT.parent
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        log = (ai / "FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        route = next(line for line in core.splitlines()
                     if line.startswith("- **框架運作自檢／效益分析**"))
        for token in ("FRAMEWORK_LOG.md", "唯讀", "不自動修復或上傳"):
            self.assertIn(token, route)
        section = log.split("## 專案自主自檢與效益分析", 1)[1]
        for token in ("不需中央 repo", "最近 7 天 UTC", "Cloud 新 checkout",
                      "沒有 Log 不證明沒有作動", "零寫入", "不推算 Token",
                      "agent_reported", "independently_verified",
                      "非敏感中央問題回報提詞", "非寫入或修正授權"):
            self.assertIn(token, section)
        for path in (repo / "README.md", repo / "docs/FRAMEWORK_USAGE.md",
                     ai / "PROMPTS.md"):
            body = path.read_text(encoding="utf-8")
            for token in ("具體幫了什麼忙", "整理 AARM 問題回報提詞"):
                self.assertIn(token, body, str(path))


    def test_aarm_readonly_git_and_event_clock_contract(self):
        ai = ROOT / ".ai"
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        log = (ai / "FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        for token in ("git --no-optional-locks", "GIT_OPTIONAL_LOCKS=0",
                      "受委派代理人", "不改持久化 Git 設定",
                      "不停用必要鎖", "不事後還原冒充零寫入"):
            self.assertIn(token, core)
        for token in ("重要事件實際發生時主動取得 UTC", "暫存為 event_utc",
                      "批次保存時另取 saved_utc", "保留 null",
                      "不以 saved_utc 代替 event_utc", "不補造歷史時間",
                      "唯讀零寫入及 OFF 的限制不變", "不建立自動掛鉤或服務"):
            self.assertIn(token, log)


    def test_aarm_entry_first_readonly_git_contract(self):
        entry = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        preflight, platform = entry.split("Codex 原生入口：", 1)
        for token in ("在任何 Git 工作區探查前", "唯讀檔案方式讀取本入口",
                      "從第一條唯讀 Git 呼叫開始", "git --no-optional-locks",
                      "GIT_OPTIONAL_LOCKS=0", "CORE 載入前", "前後狀態觀測",
                      "受委派代理人", "不得修改持久化 Git 設定", "停用必要鎖",
                      "未授權寫入", "先補讀根入口", "Markdown 不能阻止",
                      "自主遵循與環境保護", "不宣稱強制隔離"):
            self.assertIn(token, preflight)
        self.assertIn(".ai/CORE.md", platform)
        self.assertIn("不得以局部指令降低安全或授權要求", platform)

    def test_adaptive_acceptance_scope_and_platforms(self):
        # Static normative regressions only; no runtime or independent acceptance claim.
        ai = ROOT / ".ai"
        verification = (ai / "UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        update = (ai / "UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        for token in ("自適應驗收範圍（AG-012–017）", "L1/L2 完整保全分母",
                      "未知從嚴", "禁止拆分規避", "必要平台不可用仍 BLOCKED",
                      "歷史平台若已明確停用", "平台相容性仍 UNVERIFIED",
                      "不得因測試失敗", "不回溯改分", "不要求另購服務",
                      "日後新增必要平台", "候選不得自我授權",
                      "原專案明定不可替代平台", "不能相容則停止"):
            self.assertIn(token, verification)
        self.assertNotIn("原平台的新工作階段必須實際驗證新版", verification)
        for token in ("選擇性更新不等於重做首次遷移", "所有必要實機證據及專項核准不得豁免",
                      "最新 HEAD CI/Review 不變", "不回溯改分"):
            self.assertIn(token, update)

    def test_adaptive_acceptance_evidence_and_review_boundaries(self):
        ai = ROOT / ".ai"
        v = (ai / "UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        delivery = (ai / "DELIVERY.md").read_text(encoding="utf-8")
        for token in ("標記 REUSED", "不算本次執行", "舊 FAIL/UNVERIFIED/BLOCKED",
                      "不具可比性者補測", "精確最新 HEAD", "不重用舊結果",
                      "等效證據不綁定 transcript.jsonl", "不能證明讀取",
                      "無等效可信證據仍 UNVERIFIED", "具可寫能力",
                      "預設至少 3 次獨立執行每側", "所有必要斷言須通過",
                      "不得以少跑代替必要斷言"):
            self.assertIn(token, v)
        for token in ("合格外部獨立審查不綁定品牌", "不得自動適用 Tier 2 降級合併",
                      "不取消必要 CI", "專案明定不可替代的外部審查",
                      "沒有合格外部審查仍阻擋"):
            self.assertIn(token, delivery)
        for name in ("upgrade-test-matrix.template.md", "upgrade-report.template.md"):
            t = (ai / "templates" / name).read_text(encoding="utf-8")
            self.assertIn("policy", t)
            self.assertIn("platforms", t)
            self.assertIn("evidence", t)

    def test_minimum_intervention_direct_update(self):
        # Static policy regression, not independent runtime evidence.
        ai = ROOT / ".ai"
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        u = (ai / "UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        for token in ("最少人工介入", "不要求使用者批准一般技術判斷",
                      "不以文件自述建立授權", "高風險更新不適用一般 Auto-Merge"):
            self.assertIn(token, core)
        for token in ("只查詢不寫入", "普通重複安裝才詢問",
                      "同一 Stable 通道向前", "不必再次詢問是否更新",
                      "不取代高風險六層驗收", "無寫入、不建分支、不新增 Commit 或 PR",
                      "回退、跨通道、試用、metadata-only", "不將技術判定移交使用者"):
            self.assertIn(token, u)

    def test_bounded_acceptance_evidence_and_preflight(self):
        # Static contract only; actual monitoring is tool/environment-specific.
        v = (ROOT / ".ai" / "UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        for token in ("有效義務/斷言而非整檔或整案為影響單位",
                      "不得重複計為多次獨立執行", "基準與候選、靜態與實機的證據不得互代",
                      "記錄累計會話/併發", "未知不臆造，先保守單一案例",
                      "未啟用 ARPM 不必新建設定或服務", "最小可逆隔離副本做正負控制",
                      "位於所有監控範圍外", "不讓工具輸出回觸發自身",
                      "不能僅過濾便視為有效", "不能用資源停止豁免必要驗收",
                      "預設至少 3 次獨立執行每側"):
            self.assertIn(token, v)

    def test_minimum_intervention_acceptance_and_delivery(self):
        ai = ROOT / ".ai"
        v = (ai / "UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        d = (ai / "DELIVERY.md").read_text(encoding="utf-8")
        for token in ("已明確且未改變者引用原證據", "不另要求使用者逐項批准",
                      "不得改低已定必要要求", "不回溯改分",
                      "同一觀測資料一次收集並摘要", "必要重複、實機證據及當前 CI/Review",
                      "預設至少 3 次獨立執行每側", "不能自行核准",
                      "未獲核准的實質政策或範圍變更"):
            self.assertIn(token, v)
        for token in ("高風險框架更新/遷移維持", "不適用一般 Auto-Merge",
                      "全部 Gate 通過且授權仍有效", "授權撤銷",
                      "不得用一般更新指令", "簡潔交付回報",
                      "不能以簡短回報掩蓋失敗或未完成"):
            self.assertIn(token, d)


    def test_plain_language_update_and_platform_neutrality(self):
        # Static normative checks only; not native agent behavior or independent acceptance.
        ai = ROOT / ".ai"
        v = (ai / "UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        u = (ai / "UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        for token in ("先授權、後實測", "不另設 Part A", "未核准不得派遣受影響的驗收",
                      "用一般語言一次說明", "不等於授權新實質變更或正式合併",
                      "不要求使用者為了更新而選定唯一 AI 平台",
                      "共用框架、平台專屬、跨平台接續三類能力",
                      "不新增三道閘門", "單平台 repo-state 檢查不能代替跨平台實測",
                      "既有必要平台 L5", "不得將核准前的探索性證據整批改為 PASS",
                      "原有效治理下已合法取得", "不能事後追認",
                      "預設至少 3 次獨立執行每側"):
            self.assertIn(token, v)
        for token in ("核准前不啟動依賴該授權的實測", "有相容候選就接續",
                      "一次必要的正式交付核准", "真正需要前瞻政策/需求核准等例外不得省略",
                      "不將非必要清理變成合併前新增閘門"):
            self.assertIn(token, u)


    def test_single_platform_self_sufficiency_contract(self):
        # Static normative regression; not an actual web or native runtime test.
        ai = ROOT / ".ai"
        v = (ai / "UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        b = (ai / "BOOTSTRAP.md").read_text(encoding="utf-8")
        u = (ai / "UPDATE_FRAMEWORK.md").read_text(encoding="utf-8")
        for token in ("單一 AI 平台自主完備性（AG-035）",
                      "不以訂閱第二家 AI 服務為前提",
                      "從未要求且無有效義務/交付依賴",
                      "不得為排除當前阻擋而縮減已知多平台需求",
                      "不能以自我審查或普通子代理人自述",
                      "真正全新獨立會話", "顯式入口工作流程實測",
                      "不是原生自動載入通過", "不透露下游應讀文件",
                      "不得以網頁顯式載入折抵", "現有 L1/L2 完整分母",
                      "精確 HEAD CI/Review"):
            self.assertIn(token, v)
        self.assertIn("不以訂閱其他 AI 服務", b)
        self.assertIn("不得省略實際必要驗收", b)
        self.assertIn("不新增第二家 AI 服務為更新前提", u)
        self.assertIn("排除既有必要平台或更嚴格專案閘門", u)



    def test_ag035_connector_isolation_and_consolidated_preflight(self):
        # Normative text regression, not proof of actual connector isolation.
        ai = ROOT / ".ai"
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        detail = (ROOT.parent / "docs/TEST_ONLY.md").read_text(encoding="utf-8")
        entry = (ROOT.parent / "docs/PRACTICAL_TEST_ENTRY.md").read_text(encoding="utf-8")
        v = (ai / "UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        self.assertIn("E2E-01/02 依同 pin 實測入口核定的 Connector 等效隔離工作線", detail)
        self.assertIn("E2E-03 本地及禁止遠端寫入限制不變", detail)
        self.assertNotIn("E2E-01", core)
        self.assertNotIn("E2E-03", core)
        for token in ("僅對 E2E-01/02 原允許遠端操作的範圍",
                      "E2E-03 必須維持本地獨立工作目錄",
                      "不使用預設分支 fallback", "原子條件式 ref 更新",
                      "先查 HEAD 再無條件寫", "不自動覆寫、回復或切至其他分支",
                      "不宣稱平台提供強制權限隔離",
                      "不能以 Connector 遠端讀寫代替",
                      "本段不得作為舊版隔離要求的自我豁免",
                      "不能相容則維持 BLOCKED"):
            self.assertIn(token, detail)
        for token in ("合併可預見的前置審查", "同一審查安排",
                      "未涵蓋或條件改變只補具體缺口",
                      "不以實作者自評代替獨立核對",
                      "實際準備後的候選讀回、啟用核准",
                      "不能預先核准未存在的結果",
                      "不能靠本文件批准自己", "原子預期 HEAD 條件"):
            self.assertIn(token, entry)
        for token in ("前置審查整合與工作環境中立",
                      "一般 clean receipt 不推定未涵蓋義務通過",
                      "合法有效且條件不變者逐項重用",
                      "不豁免舊治理、必要實機"):
            self.assertIn(token, v)




    def test_ag035_all_platform_entry_root_bridge(self):
        # Static normative regression: no claims about actual agent/tool order.
        entries = [ROOT / "CLAUDE.md", ROOT / "GEMINI.md",
                   ROOT / ".github/copilot-instructions.md"]
        entries += sorted((ROOT / ".ai/platforms").glob("*.md"))
        self.assertEqual(len(entries), 7)
        for path in entries:
            body = path.read_text(encoding="utf-8")
            with self.subTest(path=path):
                self.assertLess(body.index("AGENTS.md"), body.index(".ai/CORE.md"))
                self.assertIn("BOOTSTRAP", body)
        root = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for token in ("共用啟動順序", "環境準備", "正式工作區探查", "從第一條 Git 呼叫",
                      "不以準備名義先做 status、rev-parse、refs、remote",
                      "正式唯讀查核不得修改持久化 Git 設定", "自主遵循須有實際入口讀取",
                      "證據輸出在受測工作樹外"):
            self.assertIn(token, root)
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        self.assertIn("repo root AGENTS.md 的共用啟動順序", core)
        self.assertIn("未知剩餘資源不啟動受測工作", core)

    def test_ag035_bundle_handoff_and_evidence_boundaries(self):
        detail = (ROOT.parent / "docs/TEST_ONLY.md").read_text(encoding="utf-8")
        local = detail.split("### 本地 Bundle 移交前置", 1)[1].split("### TEST_ONLY 統一前提", 1)[0]
        for token in ("原累計資源上限與實際剩餘量", "不啟動受測工作", "不重新計時",
                      "明確核准的新 transport clone 環境準備階段", "push.default=nothing",
                      "全部 push 目的地無可寫 fallback", "正式唯讀階段不補寫設定",
                      "不需試 push", "GIT_ALLOW_PROTOCOL=file", "同 pin docs/PRACTICAL_TEST_ENTRY.md",
                      "不能單獨證明遠端身分或中央來源", "FAIL/BLOCKED/UNVERIFIED",
                      "不重做或自行開新工項", "不由事後補救追認"):
            self.assertIn(token, local)
        entry = (ROOT.parent / "docs/PRACTICAL_TEST_ENTRY.md").read_text(encoding="utf-8")
        for token in ("本地 Bundle 移交前置", "不預先宣布必要分母或次數縮減",
                      "每側預設至少三次獨立執行", "不整批重跑",
                      "先由獨立審查者核定範圍與實際剩餘資源",
                      "不在本次中央修正中更新沙箱"):
            self.assertIn(token, entry)



    def test_ag035_bundle_only_external_entry_and_order(self):
        # F-01/F-02 static regression, not actual fresh-session evidence.
        root = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        doc = (ROOT.parent / "docs/PRACTICAL_TEST_ENTRY.md").read_text(encoding="utf-8")
        detail = (ROOT.parent / "docs/TEST_ONLY.md").read_text(encoding="utf-8")
        self.assertIn("共用啟動順序", root)
        self.assertNotIn("Bundle", root)
        self.assertNotIn("TEST_ONLY", root)
        doc = doc.split("#### Bundle-only 正常外部入口與操作時序（F-01/F-02）", 1)[1].split(
            "### AG-035 入口修正的定向驗收安排", 1)[0]
        detail = detail.split("### 本地 Bundle 移交前置", 1)[1].split(
            "### TEST_ONLY 統一前提", 1)[0]
        for body in (doc, detail):
            with self.subTest(body=body[:80]):
                starts = [body.index("階段 " + str(i)) for i in range(4)]
                self.assertEqual(starts, sorted(starts))
                before = body[starts[0]:starts[1]]
                for token in ("第一條 Git 呼叫前", "非 Git 唯讀",
                              "不執行 Git、不 fallback", "pin"):
                    self.assertIn(token, before)
        for token in ("置於 Bundle 外", "完整 commit/template tree",
                      "同 pin 外部文件", "不 clone、不啟動受測工作",
                      "git --version", "GIT_OPTIONAL_LOCKS=0",
                      "不在此階段補寫設定", "不提供下游應讀文件",
                      "不能觀測即 UNVERIFIED", "不新增治理閘門"):
            self.assertIn(token, doc)
        for token in ("當前查核授權", "準備結束", "不得取代實際查核",
                      "不在此階段補寫設定", "全部適用前提"):
            self.assertIn(token, doc + detail)
        for token in ("GIT_OPTIONAL_LOCKS=0", "不以準備名義先做 status、rev-parse、refs、remote",
                      "正式唯讀查核不得修改持久化 Git 設定", "證據輸出在受測工作樹外"):
            self.assertIn(token, root)
        for token in ("原有效來源與另核准準備候選分開",
                      "不得 clone", "準備結束即停止設定寫入",
                      "不在此階段補寫設定", "全部適用前提核對後"):
            self.assertIn(token, detail)



    def test_ag035_preflight_read_is_not_test_only_eligibility(self):
        # Static F-02/P2 contract migrated to docs/TEST_ONLY.md (AG-037).
        core = (ROOT / ".ai/CORE.md").read_text(encoding="utf-8")
        self.assertNotIn("TEST_ONLY", core)
        detail = (ROOT.parent / "docs/TEST_ONLY.md").read_text(encoding="utf-8")
        section = detail.split("### 前置規範唯讀取得與資格核對", 1)[1].split(
            "### TEST_ONLY 中央小專案驗收", 1)[0]
        entry = (ROOT.parent / "docs/PRACTICAL_TEST_ENTRY.md").read_text(encoding="utf-8")
        read, prep, eligibility = section.split("- **隔離準備及實際資格核對**", 1)[0], *section.split(
            "- **隔離準備及實際資格核對**", 1)[1].split("- **正式 TEST_ONLY 操作資格**", 1)
        for token in ("當前直接明確 TEST_ONLY 意圖", "固定中央 commit/template tree",
                      "當前適用前置授權", "原有效治理容許",
                      "在實際目標資格核對前", "僅唯讀取得必要安全規範",
                      "讀取不構成 T_SOURCE、T_ADOPTED、T_CONFIG 或任何額外寫入資格",
                      "預期 repo、分支、HEAD 與隔離目錄不得取代實際查核"):
            self.assertIn(token, read)
        for token in ("當前明確準備授權", "實際剩餘資源足夠",
                      "準備結束後才依階段 2", "不補寫設定"):
            self.assertIn(token, prep)
        for token in ("唯讀核對實際 repo", "精確分支", "對應獨立工作目錄",
                      "E2E-03 本地及禁止遠端寫入限制不變",
                      "完整核對 T_SOURCE、T_ADOPTED、T_CONFIG",
                      "當前 owner 核准與獨立審查後才允許相應操作"):
            self.assertIn(token, eligibility)
        for body in (detail, entry):
            self.assertIn("前置規範唯讀取得（F-02）", body)
            self.assertIn("不構成 T_SOURCE、T_ADOPTED、T_CONFIG 或任何額外寫入資格", body)
            self.assertIn("當前 owner 核准及獨立審查", body)
        self.assertIn("不要求先完成階段 2 實際資格查核", detail)
        self.assertIn("不以階段 2 實際目標資格查核完成為前提", entry)
        self.assertIn("階段 2 已實際核對目標資格", entry)


    def test_short_development_resume_contract(self):
        # Static protocol checks; this cannot demonstrate an agent's behavior.
        ai = ROOT / ".ai"
        core = (ai / "CORE.md").read_text(encoding="utf-8")
        prompts = (ai / "PROMPTS.md").read_text(encoding="utf-8")
        resume = (ai / "RESUME.md").read_text(encoding="utf-8")
        delivery = (ai / "DELIVERY.md").read_text(encoding="utf-8")
        collaboration = (ai / "COLLABORATION.md").read_text(encoding="utf-8")

        for entry in (core, prompts):
            self.assertIn("繼續開發", entry)
            self.assertIn(".ai/RESUME.md", entry)
            self.assertIn(".ai/DELIVERY.md", entry)
        for boundary in ("現有 PR（含 Draft）", "成果已合併", "不能核對時，該工項限於分析",
                         "停止受影響的操作", "恢復連線先對帳再寫入或交付"):
            self.assertIn(boundary, resume)
        for boundary in ("重新對帳遠端工作與剩餘批次", "不依賴該阻擋的工作", "無實質進展時"):
            self.assertIn(boundary, delivery)
        self.assertIn("換會話或工具不重置上限", collaboration)

    def test_ag037_downstream_decoupling_and_size_budget(self):
        import re
        self.assertFalse((ROOT / ".ai/TEST_ONLY.md").exists())
        self.assertTrue((ROOT.parent / "docs/TEST_ONLY.md").is_file())
        pattern = re.compile(
            r"TEST_ONLY|sandbox-repo|1490955477|E2E-0[123]|PRACTICAL_TEST_ENTRY|PRACTICAL_RELEASE_ACCEPTANCE|todo-baseline|pr29/|(?<![A-Za-z0-9_])T_(SOURCE|ADOPTED|CONFIG)(?![A-Za-z0-9_])",
            re.IGNORECASE,
        )
        for path in sorted(ROOT.rglob("*")):
            if path.is_file():
                body = path.read_text(encoding="utf-8")
                self.assertIsNone(pattern.search(body), f"central-only token leaked into {path}")
        self.assertLessEqual((ROOT / "AGENTS.md").stat().st_size, 2400)
        self.assertLessEqual((ROOT / ".ai/CORE.md").stat().st_size, 14000)

    def test_ag038_derived_state_and_low_conflict_status_handoff(self):
        ai = ROOT / ".ai"
        collab = (ai / "COLLABORATION.md").read_text(encoding="utf-8")
        self.assertIn("AG-038", collab)
        self.assertIn("免改 `status.md`", collab)
        self.assertIn("免改 `handoff.md`", collab)
        self.assertIn("AG-038", (ai / "status.md").read_text(encoding="utf-8"))
        self.assertIn("AG-038", (ai / "handoff.md").read_text(encoding="utf-8"))
        resume = (ai / "RESUME.md").read_text(encoding="utf-8")
        self.assertIn("AG-038", resume)
        self.assertIn("免改 `handoff.md`", resume)

    def test_ag039_pr_knowledge_checklist_and_done_proof(self):
        ai = ROOT / ".ai"
        delivery = (ai / "DELIVERY.md").read_text(encoding="utf-8")
        backlog = (ai / "backlog.md").read_text(encoding="utf-8")
        self.assertIn("AG-039", delivery)
        self.assertIn("PR 前受影響知識最小檢核", delivery)
        self.assertIn("驗證 SHA／PR", delivery)
        self.assertIn("AG-039", backlog)
        self.assertIn("程式碼即事實", backlog)

    def test_ag040_tier2_standard_review_receipt(self):
        delivery = (ROOT / ".ai/DELIVERY.md").read_text(encoding="utf-8")
        self.assertIn("AG-040", delivery)
        self.assertIn("固定填 `Fallback: Independent-Context Subagent Review`", delivery)
        for field in (
            "Fallback Label",
            "Reviewed HEAD",
            "External Review Unavailability Evidence",
            "Rounds & Scope",
            "Findings & Disposition",
            "Trust Boundary & Optional Hardening",
        ):
            self.assertIn(field, delivery, field)

    def test_ag041_cloud_stateless_pr_observability(self):
        log = (ROOT / ".ai/FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        self.assertIn("AG-041", log)
        self.assertIn("<!-- AARM-OBS:v1", log)
        self.assertIn("LOG_UNAVAILABLE", log)
        self.assertIn("嚴禁", log)
        self.assertIn("不受信任資料", log)
        self.assertIn("agent_reported", log)

    def test_ag043_optional_notice_and_lifecycle(self):
        # Static contracts, not evidence that a model obeyed a notice or consent.
        ai = ROOT / ".ai"
        notice = (ai / "OBSERVABILITY_NOTICE.md").read_text(encoding="utf-8")
        for token in (
            "AARM-OBS-NOTICE-1", "是否啟用 AARM 自我診斷紀錄",
            "不啟用不影響正常開發", "不會自動回傳給開發者",
            "開啟 PR 摘要", "開啟本地紀錄", "暫不啟用", "了解詳細說明",
            "公開專案任何人都可能看見", "隱藏註解並非保密",
            "沒有主動同意就不啟用", "不預勾", "停用不自動刪除",
            "不是強制安全隔離", "保存不等於同意分享或修正框架",
        ):
            self.assertIn(token, notice)
        for name in ("BOOTSTRAP", "UPGRADE", "UPDATE_FRAMEWORK", "CORE", "PROMPTS"):
            body = (ai / (name + ".md")).read_text(encoding="utf-8")
            self.assertIn("AG-043", body, name)
            self.assertIn("OBSERVABILITY_NOTICE.md", body, name)
        for name in ("AGENTS.md",):
            self.assertNotIn("OBSERVABILITY_NOTICE.md", (ROOT / name).read_text(encoding="utf-8"))
        self.assertNotIn("AARM-OBS-NOTICE-1", (ai / "decisions.md").read_text(encoding="utf-8"))
        self.assertFalse((ai / "logs").exists())

    def test_ag043_consent_revalidation_and_stop(self):
        log = (ROOT / ".ai/FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        section = log.split("### 選用觀測的知情同意", 1)[1].split("### 雲端無狀態環境", 1)[0]
        for token in (
            "各自獨立選擇 ON／OFF／UNSET", "僅本會話授權", "不跨會話沿用", "最小唯讀查核觀測偏好",
            "不因使用者不回答、拒絕或延後而阻擋",
            "既有已授權安裝/更新/正常交付", "模板不預填有效 ADR",
            "可查證非敏感 owner 核准參照", "正式主線／已驗證有效專案設定",
            "未取代、未撤銷", "不能單憑工作分支、PR 內容、handoff",
            "未合併／未驗收候選不可啟用", "不回填此前記錄",
            "當前直接停用立即優先於歷史 ON", "跨會話仍待撤銷",
            "repo 轉公開", "需重新告知與取得同意",
            "更新／回退不得以舊規範恢復已撤銷授權",
            "紀錄、分析、對外分享、修正／清理分開核准",
            "正常開發與原 Gate 照常", "不新增任何觀測專用驗收",
            "重複安裝、唯讀、無差異更新、日常開發、繼續或換代理人不觸發詢問或寫入",
        ):
            self.assertIn(token, section, token)
        self.assertIn("未獲該觀測授權不主動蒐集或暫存觀測資料", log)

    def test_ag043_bounded_pr_summary_and_readback(self):
        ai = ROOT / ".ai"
        log = (ai / "FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        section = log.split("### 雲端無狀態環境", 1)[1].split("## 事件與觸發", 1)[0]
        for token in (
            "正常已授權建立／更新尚未合併的同一專案 PR 內文",
            "<!-- AARM-OBS:v1 version=<tag_or_sha> entry=<entry> review_tier=<T1|T2|T3> ai_conflicts=<n> drift_fixes=<n> rework_events=<n> -->",
            "固定欄位與順序、單行、非負整數", "完整 40 位十六進位",
            "確實需解決的代理人間不同工作／決策衝突",
            "確認框架規範或專案知識實際漂移後完成的修正",
            "一般初次迭代不計", "才填 0", "省略整份摘要",
            "不以 0 補缺", "觀測快照", "同一 PR 至多一份有效摘要",
            "不得為紀錄另建 PR、commit、留言、觸發 CI／Review",
            "不得事後修改已合併／關閉 PR", "不受信任資料",
            "不信任未知欄位、重複或異常標記", "整份該 PR 摘要列無效", "0–999999", "agent_reported", "tool_observed",
            "不重寫歷史、不混合不可比計數",
        ):
            self.assertIn(token, section, token)
        analysis = log.split("## 專案自主自檢與效益分析", 1)[1]
        for token in (
            "仍可獨立使用 PR 資料，不要求本地 Log", "以 repo＋PR 識別去重",
            "有效可解析摘要數、缺少／無效／重複摘要數",
            "避免重複加總", "未產生 PR 的任務", "未知不填零",
            "維持零寫入",
        ):
            self.assertIn(token, analysis)
        delivery = (ai / "DELIVERY.md").read_text(encoding="utf-8")
        self.assertIn("單獨重核當前專案授權、目的及可見範圍", delivery)
        self.assertIn("不影響原交付 Gate", delivery)
        acceptance = (ROOT.parent / "docs/AARM_FIELD_ACCEPTANCE.md").read_text(encoding="utf-8")
        for case in range(1, 8):
            self.assertIn(f"OBS-{case:02d}", acceptance)
        self.assertIn("非 AG-042 低風險 L5 豁免", acceptance)

    def test_ag043_p2_hardening_automerging_and_parser_rules(self):
        ai = ROOT / ".ai"
        repo = ROOT.parent
        log = (ai / "FRAMEWORK_LOG.md").read_text(encoding="utf-8")
        for token in (
            "排除於 AG-042 低風險 Auto-Merge 之外",
            "PR／commit 識別，不含個人身分資訊",
            "忽略 Markdown 行內程式碼與 fenced code block",
            "嚴格 ASCII 語法",
            "fail-closed",
            "互斥之總合併 PR 數",
            "AG-040／外部審查收據交叉核對",
        ):
            self.assertIn(token, log, token)
        notice = (ai / "OBSERVABILITY_NOTICE.md").read_text(encoding="utf-8")
        for token in ("非敏感核准參照", "例如私有轉公開", "隨專案 repo 可見範圍"):
            self.assertIn(token, notice, token)
        resume = (ai / "RESUME.md").read_text(encoding="utf-8")
        self.assertIn("觀測偏好 ADR", resume)
        arch = (repo / "docs/ARCHITECTURE.md").read_text(encoding="utf-8")
        self.assertIn("ADR-0006", arch)
        usage = (repo / "docs/FRAMEWORK_USAGE.md").read_text(encoding="utf-8")
        self.assertIn("v1.2.1", usage)

    def test_ag042_minor_update_l5_tiering_and_standing_adr(self):
        ai = ROOT / ".ai"
        verify = (ai / "UPGRADE_VERIFICATION.md").read_text(encoding="utf-8")
        self.assertIn("AG-042", verify)
        self.assertIn("安全／權限／交付閘門", verify)
        self.assertIn("完整 L1–L6", verify)
        self.assertIn("AG-042", (ai / "UPDATE_FRAMEWORK.md").read_text(encoding="utf-8"))
        delivery = (ai / "DELIVERY.md").read_text(encoding="utf-8")
        self.assertIn("AG-042", delivery)
        self.assertIn("可查證之非敏感 owner 核准 PR／commit 來源", delivery)
        self.assertIn("未達 ADR 單輪上限且未觸發停止條件", delivery)
        resume = (ai / "RESUME.md").read_text(encoding="utf-8")
        self.assertIn("AG-042", resume)
        self.assertIn("未達單輪上限／停止條件", resume)

    def test_ag044_shared_reporting_keeps_approval_bound_to_one_operation(self):
        # Static guidance and entry integration, not agent behavior.
        ai = ROOT / ".ai"
        section = "簡潔交付回報"
        delivery = (ai / "DELIVERY.md").read_text(encoding="utf-8")
        reporting = delivery.split(f"## {section}", 1)[1].split("\n## ", 1)[0]
        for token in (
            "無需使用者操作時明示", "尚未驗證", "使用者需要時提供詳情",
            "互動選項或純文字", "獨立操作分別確認", "語境唯一",
            "同一次可追溯的核准紀錄", "驗收報告版本",
            "沉默、歧義、過期回覆", "目標、候選、風險或範圍實質變動",
        ):
            self.assertIn(token, reporting)
        for name in ("BOOTSTRAP", "UPDATE_FRAMEWORK", "UPGRADE", "OBSERVABILITY_NOTICE"):
            body = (ai / (name + ".md")).read_text(encoding="utf-8")
            self.assertIn(f"DELIVERY.md#{section}", body, name)

    def test_ag044_notice_preserves_separate_choices_and_current_stop(self):
        notice = (ROOT / ".ai/OBSERVABILITY_NOTICE.md").read_text(encoding="utf-8")
        for token in (
            "已查證的有效選擇", "尚未啟用」（UNSET）", "已關閉」（OFF）",
            "沒有 GitHub 就略過 PR 選項", "兩個獨立選擇",
            "當次直接 owner 核准", "不適用 AG-042 自動合併",
            "查證設定已在正式採用的專案生效後",
            "停用立即停止該範圍的新蒐集與寫入", "先唯讀預覽",
        ):
            self.assertIn(token, notice)

    def test_central_docs_v120_alignment_and_internal_links(self):
        import re
        repo = ROOT.parent
        link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")
        md_files = [repo / "README.md"] + sorted((repo / "docs").rglob("*.md")) + sorted(ROOT.rglob("*.md"))
        broken = []
        for path in md_files:
            body = path.read_text(encoding="utf-8")
            for match in link_re.finditer(body):
                target = match.group(1).strip()
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                if not (path.parent / target).resolve().exists():
                    broken.append((str(path.relative_to(repo)), target))
        self.assertEqual(broken, [], f"Broken internal Markdown links: {broken}")

        usage = (repo / "docs/FRAMEWORK_USAGE.md").read_text(encoding="utf-8")
        self.assertNotIn("v1.1.0 候選，未生效", usage)
        self.assertNotIn("v1.1.2 候選", usage)
        for token in ("AG-037", "AG-038", "AG-039", "AG-040", "AG-041", "AG-042", "docs/TEST_ONLY.md", "AARM-OBS:v1"):
            self.assertIn(token, usage, token)

        arch = (repo / "docs/ARCHITECTURE.md").read_text(encoding="utf-8")
        self.assertIn("ADR-0005", arch)
        self.assertIn("docs/TEST_ONLY.md", arch)

        backlog = (repo / "docs/BACKLOG.md").read_text(encoding="utf-8")
        self.assertIn("b1eec8531b00a504f2d7d37db7130f6f146f49b6", backlog)
        self.assertIn("PR #49", backlog)


if __name__ == "__main__":
    unittest.main()
