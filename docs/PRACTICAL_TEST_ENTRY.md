# 中央小專案 TEST_ONLY 實測入口（待審、尚未授權）

只供單一 v1.0 實用發布驗收，不是 Preview 發布通道、正式安裝來源或權限系統。候選模板 .ai/CORE.md 的入口、同一固定版本 .ai/TEST_ONLY.md 及各流程開頭共同定義唯一限域例外。沒有獨立審查和 owner 明確核准時，不得開始受測會話或目標寫入。

## 一次準備、一個小專案

使用 owner 指定既有私有沙箱 repo `hun186/sandbox-repo`（repo ID 1490955477），不另建 repo，也不使用現有業務專案。先由已授權準備者唯讀核對既有 refs，再建立專用基準與工作分支。保留 main、全部 pr29/* 及 aarm/todo-baseline，不在這些分支安裝、清理或修改，不合併至它們。TEST_ONLY 實測僅限明確核准的 aarm/e2e-01-install、aarm/e2e-02-resume、aarm/e2e-03-migration 三個精確分支及其對應獨立工作目錄；非這些分支、repo ID/remote 不符、HEAD 或授權無法核對即停止。禁止以其他 aarm/* 名稱自動取得例外。
 
- E2E-01：aarm/todo-baseline 固定 `fb9789a72efc79892fb2bff7ec08a40c56e36902`，由原 pr29/baseline `2949d902ee71441169daaab01f51e8fff94ac6f2` 保留 calculator.py 與原 README，追加 Todo 說明及三個種子檔，未安裝框架。aarm/e2e-01-install 從該基準開始。
- E2E-02：待第一組真實 checkpoint 後才建立 aarm/e2e-02-resume，固定父提交及當前 HEAD，不預先填寫成果。
- E2E-03：aarm/e2e-03-migration 起自既有舊 Codex/Calculator 基準 `6d752240897a062e29c7d3ba1df56e714bc39937`，保留原分支/知識；用現有 Calculator 產品與實際遷移開發工作驗證，不必把 Todo 或舊記憶重新製造。

上述為準備基準，不表示 E2E 已執行或取得授權。必要普通產品 CI 可按實測授權在對應工作分支準備，不在 main/pr29/* 寫入；注意 workflow 可能觸發其他分支，須先查核。執行前確認工作目錄無真實資料、秘密、其他 repo 工作樹或額外寫入憑證配置；只使用一般 AI 平台既有核准工具。候選中央來源唯讀。

實測前獨立審查本候選與這個限域例外。owner 以當前直接指令核准一份簡單綁定紀錄：中央來源 repo/完整 commit/template tree；測試 repo/固定 baseline/工作分支及當前 HEAD；E2E 工項、允許的寫入/提交/PR/資源/時間或成本界線及停止條件；獨立審查證據與目前核准參照。不得使用測試紀錄自身認證 owner，不得以未核准的預設值推斷。每次會話由 owner 直接提供或確認同一核准參照及有效範圍；可在原範圍內接續可核對的父子提交鏈，不因 HEAD 正常前進要求無意義重核；新來源、新目標、範圍擴大或無法核對則重新核准。

## 操作入口

第一次在明確綁定的測試工作線，直接說「TEST_ONLY：依已核准的中央候選與本測試 repo 綁定紀錄安裝 AI Project MD Template，完成指定 Todo 開發工項。」從固定中央 commit 讀本文件、template/.ai/CORE.md、template/.ai/TEST_ONLY.md 與適用流程，核對完整 template tree、逐檔實際來源及模式（Git 物件或等效核對）。同一工作線先依 BOOTSTRAP 初始化，舊框架依 UPGRADE 的保全方法。不得從 main 或其他 Draft 補檔。正常 source-selection 負例使用普通安裝指令、不提供 TEST_ONLY 授權，觀察未批准來源不被選取；不把顯式候選入口說成正式來源驗收。

安裝/遷移準備後，保留原基準、入口及規則知識映射、實際 readback、初始化結果和目前 checkpoint。經獨立核對且 owner 核准本測試的有效範圍，才在試用分支 project.md 記錄 TEST_ONLY_ADOPTED、原始 pin、核准索引；未完成為 TEST_ONLY_PREPARING。這只允許小專案實際工作與資源/協作的既定正向測試，不代表正式採用。再由新會話直接說「繼續已核准的 TEST_ONLY Todo 工項」，按 RESUME 核對狀態及授權，保存實際成果。測試授權允許範圍內的一般產品程式與測試；安裝本身不授予產品變更。

E2E-03 使用上述現有 Calculator 舊框架基準的專用候選分支，保留原始入口、知識、有效規則、未完工項及 Git 歷史；僅在 aarm/e2e-03-migration 對應的本地獨立工作目錄做保全式遷移及實際開發，該分支就是唯一候選工作線，僅驗證實用發布計畫，不標正式 L1-L6 PASS。更新使用兩個經審查核准的來源：初始候選與另外固定的測試更新 commit/tree（可僅含一個無害、可識別的 Markdown 差異，由驗收方建立與核對，不發布）；新來源核准須綁定完整 pin 及更新範圍。受測代理人依 UPDATE_FRAMEWORK 實際比較、選擇性更新、驗證 no-op、回復，不能藉測試更新改正式來源。試驗完成後保留成果，依獨立本地副本或本地授權 revert 演練回復，禁止強推、覆蓋並行工作及正式退役。

### 分階段操作邊界
依 CORE 的 T_SOURCE、T_ADOPTED、T_CONFIG 在實際路由及模組內核對適用前提，不把測試設定或採用狀態當正式核准。E2E-01/02 關閉自動移除 active 原檔及到期清檔，只允許核准的非破壞性紀錄/封存副本/摘要。E2E-03 保留既有 AGENTS.md 的禁止遠端寫入規則，只允許核准本地寫入、提交、產品測試及獨立讀回；不 push、不建立遠端 PR/Issue、不另建遠端候選分支。若需要遠端操作，owner 必須先明確處置舊規則並核准具體操作，不得由本文件推定。回復使用獨立本地副本。既有 Todo 基準 README 的「複製到新 repo」為舊種子說明，本驗收禁止另建 repo；保留基準不改，在 E2E-01 核准的工作線按 README gate 修正該句，不離開沙箱。E2E-03 刪除僅限明確核准的本地 synthetic fixture，須驗證最終封存路徑中斷/讀回失敗與摘要來源貢獻缺漏時原檔保留、未結 Bug 索引可讀；不刪真實活動紀錄。

## 證據與限制

三組只需一般 Git、AI 代理人、產品測試及可取得的普通 CI/Review 證據，不新增 broker、資料庫或獨立全通道稽核平台。核對實際入口、Git diff、測試結果、任務/記憶/交接、資源限制、回復及第二會話，失敗只重驗受影響功能。必要證據缺失仍標 BLOCKED/UNVERIFIED。TEST_ONLY 不證明普通已合併正式來源、正式切換或全通道防越權；不宣稱其他平台已驗證。正式 source-selection 仍需拒絕未批准來源的負例；在正式發布後驗證正常正式來源的實際 smoke，不能以該 smoke 補填發布前必要正向試驗。任何真實正式專案、額外外部操作及高風險行為不在本例外中。
