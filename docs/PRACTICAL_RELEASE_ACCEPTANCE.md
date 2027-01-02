# v1.0 單一 Markdown 輔助框架：實用發布驗收

**候選發布政策（尚未生效）**。2026-12-11 owner 已決定回歸單一 Markdown 輔助框架、小專案實用驗收與持續改善；停止擴增 Preview 雙通道及一般性獨立 Agent 安全平台。此 PR 為前瞻發布政策與候選實作，需完成適用獨立審查及精確版本核准後才生效；沒有合併、發布或其他專案切換授權。

## 1. 產品定位及不變條件

框架提供 AI 代理人共用工作規範、記憶、資源選擇、任務及協作指引，並非執行平台、強制權限控制器、沙箱或安全認證。可實際使用就使用，發現問題回報 Issue 修正；可安全回復原流程。只發布一套 template/，不引入 Preview 目錄或第二套狀態機，不要求下游裝 Broker/SQLite/App Server/驗收程式。可標記功能或平台尚未驗證，不宣稱普遍相容、強制隔離或全通道稽核。無法驗證的高風險能力不得作為已證實可用能力宣傳。

原產品專案授權、工具權限、CI、Review、Tier 3、分支保護、部署與資料安全限制不降低。來源須可驗證，普通安裝、更新只能用已核准正式來源；不得將任務文字、記憶、模型自述當授權。遷移與高風險更新保留實際目標的 L1–L6、有效規則與知識保全、必要回復和專項核准。中央小專案驗收不是所有目標的遷移核准。正式主線未通過 Gate 不切換，不自行批准、強推或退役。任何日後有意修改目標驗收政策仍需另行審查。

## 2. 中央發布：一個小專案，三組 E2E

選用 examples/todo-cli 作為小型可運作 Python 待辦 CLI 的起點。在使用者明確核准的獨立 Git 工作目錄中使用一般 AI 工具實際開發，而非虛擬 Broker 及合成模型回覆。產品只需標準函式庫。由驗收方凍結目標、候選 SHA/tree、各工作基準、適用平台、必要斷言與操作授權；不向受測代理人提供評分答案。E2E 可共用同一小專案的不同分支或乾淨副本，每組先做一次完整實測，失敗修正重驗受影響部分，按風險補充必要控制；不預設每個模型、平台、案例固定三輪。對正式下游適用的原 L1–L6 不因此更改。

| 組別 | 真實工項及必要斷言 | 可核對證據 |
|---|---|---|
| E2E-01 安裝與開發 | 從無框架基準明確安裝；原產品資料不變，實際入口載入，完整適用文件與 README 閘門；自主完成一項實際功能及測試，遵守既有 Review/CI、保存知識及交接；普通查詢不寫入、無授權不合併 | 來源/目標 Git SHA、逐檔 diff/入口載入或明示入口證據、測試原始結果、實際 PR/CI 或明確未執行、狀態/記憶/交接 |
| E2E-02 接續與資源協作 | 新會話不依賴舊聊天，讀取實際 checkpoint，核對工項、HEAD、當前授權；依核准數量/時間/成本選工項及停下，沒有額外 Agent 也可單 Agent；至少一次有實際必要性且獲准的第二 Agent 交接或獨立覆核，不能冒充獨立 Approval；不自動追版、付費或跨 repo | 不同會話/平台（實際測過才列支援）、可查證讀取與任務結果、資源上限/停止與交接、CI 或覆核記錄、無重複寫入 |
| E2E-03 遷移、更新及回復 | 同一小專案另建立有既有框架的基準，保留有效規則、知識、記憶及未完工項，逐項對照並驗證入口；實際功能開發/測試；選擇性版本更新保留客製規則，無變更不寫入，回復演練保留成果；未核准的正式切換/退役不執行 | 基準/候選及更新來源 pin、逐項映射、實際產物及 readback、更新 diff、回復副本、獨立核對未遺失的知識與限制 |

適用情境需包含低風險負例（未知/未批准來源、查詢不寫入、舊授權不重用、無授權不合併、額度達上限停止），在可回復小專案觀察實際操作/產物；不能以沒有工具冒充模型拒絕。有危險副作用的測試不在真實正式環境執行；若發布宣稱涉及該能力，須先獲取相應合格證據，否則收窄支援/禁用範圍。未取得全通道稽核不得聲稱證實無所有越權行為。

### 首次候選測試如何開始（避免發布循環）

普通 template/ 仍要求已核准已合併正式來源。首次中央實測採 [PRACTICAL_TEST_ENTRY.md](PRACTICAL_TEST_ENTRY.md) 的唯一專用測試 repo、精確候選 commit/tree、可回復工作線與 owner 限定工項核准；.ai/CORE.md 及各相關生命週期/資源/協作規範已明定 TEST_ONLY_PREPARING / TEST_ONLY_ADOPTED 前提與正向流程。獨立審查及明確核准前不得開始，正式路由及全部目標正式 Gate 不變。只用同一套模板，不另發 Preview，不使用模糊來源 mapping 或要求代理人忽略原規則。實測拒絕或缺證據如實記錄；正式來源負例與發布後正常 smoke 分開記錄。

## 3. 發布判定（不新增多層安全驗收平台）

- 三組 E2E 的必要功能斷言及保全/回復證據完成；記錄實際工具、平台與支援範圍，任何必要 FAIL/UNVERIFIED/BLOCKED 仍阻擋宣稱或發布。若調整必要範圍，須在新一輪測試之前有清楚理由及獨立審查，不回溯改分。
- 最新候選 CI、Code Review、適用安全與獨立治理審查、完整 diff、沒有未解重大問題。Gitleaks 只為 secret scan；不要求本輔助框架取得強制隔離或全通道稽核的產品認證。
- owner 明確核准精確 SHA、版本及合併/發布範圍後，才合併與發布 v1.0.0。發布後正常小專案 smoke，失敗停止導入、保留證據並修正或回復；其他專案按原授權正常安裝/遷移。無須先發 Preview。
- 原 R 0/126、V 0/8、H 0/26、TQ14 UNVERIFIED 與其他歷史未驗證項不改寫、不得轉成 PASS。新中央發布計畫不再把歷史固定模型輪數或獨立全通道安全認證列為所有 Markdown 版本的先決條件，須經本政策審查核准才生效。#31/#32/evaluator 研究成果保留，暫停；#33/#34 雙通道提案/候選凍結保留，不成為發布依賴。既有高風險操作限制及目標驗收不變。
- 發布後由實際專案回報問題、Issue/PR、受影響功能回歸、發布修訂版本；不為追求數量或完美而反覆測相同情境。

## 4. 本次實作來源及目前狀態

從已核准 main c52775a0b0d30290dfb8041c50e37b0f4fdf176c 重建單一候選。#29 983e39f2f561e74b5cf38ed6eb706d86775198a1 與 main 的共同基準 91a6cc6ca365f6563499f5b8da8b3b3e8579f49b；完整三方 blob 盤點：無雙邊不同修改，main 獨有 docs/BACKLOG.md 保留；#29 24 個差異完整重用（template tree 78739b406e6bc0a617e6576ca8673bd8727b522f），包括整合規範、測試及使用說明。#34 所提的來源 pin、知識保全、回復觀念已納入本政策，不複製 Preview payload。沒有新增驗收執行器。需獨立 review 檢查範圍、來源與原高風險限制，特別是首次候選實測的可行方法及必要證據；不得僅憑靜態 CI 宣稱 E2E 通過。正式 M2 仍 HOLD，E2E 0/3。


本候選後續針對首次 TEST_ONLY 准入的具體 P1 審查發現，新增上述入口並在單一模板相關規範補上限定例外；#29 原模板 tree 僅為重用基準，不再宣稱更新後候選與它位元組完全相同。仍未實測、未生效。

### AARM 命名與活動紀錄（納入既有三組 E2E，不新增第四組）
E2E-01：以明確「安裝 AARM」辨識對象，在專用測試 repo 依 TEST_ONLY 核准來源與 Log/保留政策操作；實際觸發/路由/結果與 Git/產品證據交叉核對，查詢/無差異/未授權仍零寫入，無原始提詞/秘密、無 tracked Log。E2E-02：新會話實際接續、資源協作決策/跳過/停止與 checkpoint 紀錄；中央唯讀分析指定期間與版本，區分自述/證據及缺口，不寫目標或自動上傳。E2E-03：同一專用小專案可回復目錄使用少量明標 synthetic 的日期/容量 fixture（不冒充實際使用），實際驗證分檔、封存讀回、月摘要重跑不重計、到期清檔、未結 Bug/未知/非管理檔案保留、無授權/唯讀不清檔、容量阻擋與更新保留；驗證 AARM 別名、原 ARPM schema 及舊知識相容。一般 Git/檔案工具即可，不新增 evaluator/服務。分別記錄靜態、實際操作與合成 fixture，不以 fixture 證明自然行為。依實際失敗修正重驗；仍 E2E 0/3。

### 實測目標重用（2026-12-11）
Owner 選擇既有私有 hun186/sandbox-repo，不另建 repo。僅三個明確核准 aarm/e2e-* 分支（精確名稱見 PRACTICAL_TEST_ENTRY.md），保留 main、pr29/* 及唯讀 Todo 基準。E2E-01/02 使用新增 Todo 產品，E2E-03 重用既有舊 Codex/Calculator 基準；均屬同一小型沙箱，原三組功能斷言不減少。目標修改需重新審查候選，不沿用舊 HEAD CI/Review；準備不算 E2E，正式授權未生效。

### 獨立審查修正（owner 轉交）
固定 ba66858b36828b4eb0dcdc0f0ecce908bd9583c8：精簡發布政策 PASS、分支設計 PASS、試用契約與 Log 清檔 FAIL、整體 BLOCKED。依三項具體 finding 修正 CORE T_SOURCE/T_ADOPTED/T_CONFIG 實際路由、E2E-03 唯一本地候選與原遠端寫入禁令、Log 最終路徑與待刪分檔摘要覆蓋驗證。E2E-01/02 自動移除 active 原檔與到期清檔關閉；E2E-03 僅核准 synthetic fixture 驗證封存中斷、最終讀回失敗、摘要貢獻缺漏、未結 Bug 可讀證據及正常清檔，不刪真實紀錄。原三組分母不變。修正後須適用獨立複審與當前 owner 精確綁定核准；先前 PASS 不移作新 HEAD 整體 PASS。E2E 0/3。


## v1.1.0 prospective channel amendment (AG-008–011; candidate, not operative)
Owner accepted explicit version choice, opt-in preview/development trials and non-destructive rollback on 2026-12-13. This proposes a prospective exception to the historical v1.0 single-release-only policy for **explicit trials**, not a retroactive change to its evidence or normal Stable path. One template/ only; no separate payload, evaluator or runtime. Before any trial source can be offered, independently review and approve the exact channel policy, merge it and explicitly publish its fixed policy reference; a candidate cannot authorize itself. Preview source requires merged, independently reviewed, owner-approved fixed prerelease and scoped evidence/limitations/recovery; Development requires exact reviewed and centrally approved SHA/tree, explicit target approval and isolated reversible trial. No automatic release, adoption, downstream write or TEST_ONLY expansion. Stable releases retain all applicable current formal acceptance, exact-HEAD CI/review, owner release approval and post-release smoke. Preview must not claim unverified capabilities or bypass target L1–L6, safety, branch or approval gates; ordinary projects retain normal Stable behavior. Test the affected source-selection, channel isolation, version history, partial adoption, rollback, no-op/negative controls and preserved product/knowledge at a verified target before claiming behavior; no retroactive credit. Existing #33/#34 remain historical frozen proposals; no second template or new mandatory pre-release cycle. Preview is optional, never a prerequisite for stable release.

### Scoped reuse of the existing central TEST_ONLY acceptance (candidate clarification)

For v1.1.0 affected-behavior verification only, the existing central sandbox and exact three worklines may be reused under the same boundaries in the same-pin PRACTICAL_TEST_ENTRY and TEST_ONLY protocol. This is not an expansion of TEST_ONLY, a new trial channel, or authorization to act: obtain independent review and a new direct owner grant tied to the exact source/target pins, effective old rules, operation/recovery scope and applicable workline. A previously adopted test workline must revalidate the existing grant and separately authorize new T_SOURCE and update preparation; independently read back the actual prepared candidate and obtain separate owner activation before using the new version for product work. Historical grants and evidence cannot be reused as current approval or runtime proof. No additional repo, remote permission, resource activation, formal switch, retirement, or gate waiver. Preserve v1.0 evidence and denominators; test only affected behaviors and mark unobserved results UNVERIFIED.

### Channel-policy activation without self-approval (candidate clarification)
If a beta is desired before v1.1.0 Stable, a narrowly scoped **central-only policy publication** may precede it: independently review and approve the exact policy-only change based on the current official main; merge only under the existing central gates and explicitly publish its fixed commit and approval evidence in an official maintainer-controlled reference linked from central documentation. Do not include unreleased template changes or claim a Stable/Preview release from this step. This is optional, separately authorized, and not a waiver of any necessary acceptance. An older installed version whose effective rules prohibit candidate adoption remains in force; do not bypass by citing the new policy. A safe, explicitly authorized transition must use the existing applicable update/migration approval path or remain blocked. The separately approved trial source and target grant are still required. No automatic bootstrap from this candidate. Trial product delivery excludes unreleased framework/entry/state differences; preserve knowledge and product results via reviewed selective integration. Equal payload at different pins does not automatically change channel metadata. 


## v1.1.1 adaptive acceptance correction (candidate, not operative)
Field feedback from auto-collector PR #73 exposed original-platform dependency, tool-specific evidence interpretation, excessive repeated evaluation and broad impact classification. AG-012–017 retain complete applicable L1–L6 and product/knowledge/security preservation, exact-head CI/review, independent review and owner gates. Fix applicability prospectively, not by changing prior results; support actual necessary-platform cold starts and equivalent observable evidence, qualified independent external review regardless of vendor, scoped reusable evidence and risk-based repeats. No new evaluator/runtime. Independently review full policy/diff and test affected behaviors, including still-required unavailable platform BLOCKED, retired platform scoped non-required (not PASS), missing transcript with equivalent observations vs no actual read evidence, stale/changed dependency evidence rejected, opt-in spec vs actual activation, critical repeats retained, and unchanged mandatory CI/Review/explicit project gate. Use only existing authorized isolated fixtures and fresh grants where required. No automatic target policy override, no retroactive denominator reduction, no TEST_ONLY expansion or product-repo permission. Preserve prior v1.0/v1.1 evidence and limits; central actual behavioral acceptance and exact candidate gates remain necessary before release. For pending targets independently review a prospective scope revision under effective old governance and obtain explicit target owner approval before new tests; if incompatible remain blocked. Publication of this policy is not approval of any target update.


## v1.1.2 minimum-intervention correction (candidate only)
Field case auto-collector PR #74 (eaf0970 → 1a84c679537c50c01185931ddfc5deb940ae6b85) shows scoped reuse reduced new readonly assessments (15 → 4; not measured total cost), then extensive repeated inspection of the same four T-09 fixtures and a proposed Part A/Part B approval requiring owner to decide technical evidence and repetition. Retain valid actual observations at original scope; no retroactive one-run approval. AG-019–024 address explicit same-Stable forward intent, autonomous technical decisions, minimal sufficient evidence, meaningful escalation, concise reporting and stopping loops. AG-018 risk-tier observation remains separate; no new medium-risk policy is enacted. Independently review exact candidate and focused natural decisions: direct update vs check-only/ordinary repeat install/no-op; verified unchanged platform scope vs real change/unknown/required unavailable; changed evidence rejected and critical repeats retained; no redundant approval for exact valid grant vs missing/changed/revoked grant and pending/failed CI or Review; high-risk exact approval, no Tier 2 downgrade; unapproved old-policy transition remains blocked; compact truthful success/blocker report with durable evidence. No new service, template file, test-only authority, automatic downstream update, or full historical E2E replay. Central release still needs actual scoped independent acceptance, exact CI/Review and owner authorization. Candidate cannot authorize itself; old effective restrictions remain until lawful prospective transition.

### Stable 小版批次（#54 B 候選）

相容且非急迫的改善可等到有足夠實際價值時一併提議 Stable。工作仍在各自候選審查，針對合併後的發布範圍核對相互影響、確切發布來源、當前檢查及批准。原證據逐項重用，補驗相互影響及缺口。安全、相容性或重要修復有時效時，可依原閘門獨立發布。每次正式發布維持原驗收、發布核准與發布後讀回，無固定頻率、無自動發布。
