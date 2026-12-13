# Platform-neutral prompts

所有 Preview 意圖先依 .ai/PREVIEW.md 核對 C/T/E/R/A 與授權；僅 E 指定驗收、A 核准日常範圍可工作。

Always specify repository if not already bound. Use platform entry then CORE.md. Prompts grant only their stated scope; no implicit merge or deployment.
- Preview 安裝／遷移：明確指定目標 repo、試用工作線及已核准精確 Preview 版本，依 .ai/PREVIEW.md；未核准固定候選不得寫入。
- Preview 更新／回復：明確要求、重新核對來源、工作線、範圍及核准；依 .ai/PREVIEW.md，不跨通道或覆蓋知識。
- 安裝／更新／升級（普通正式入口）：本工作線不執行正式採用。只查詢零寫入；正式作業回正式工作線依 .ai/BOOTSTRAP.md、.ai/UPGRADE.md、.ai/UPDATE_FRAMEWORK.md 及 .ai/UPGRADE_VERIFICATION.md。
- 檢查 AI 資源／匯出 AI 資源設定：依 .ai/RESOURCE_MANAGEMENT.md 唯讀查核或產出安全可攜提詞；不寫入、不啟用服務。
- 初始化／更新／匯入 AI 資源設定：依 .ai/RESOURCE_MANAGEMENT.md，僅在明確授權時保存指定層級的安全差異；設定不等於框架升級、購買或操作授權，保留專案硬性限制。
- 檢查 AI 協作環境：依 .ai/RESOURCE_MANAGEMENT.md 的 ACO 診斷，唯讀回報阻擋與最小設定指引。
- 執行協作任務／執行所有專案的協作任務：依 .ai/ADAPTIVE_COLLABORATION.md 僅限已核准範圍、不可變任務版本與執行界線；只查詢則唯讀；不自動排程、擴權或合併。
- 繼續／接續專案工作（含切換 AI 平台）：依 .ai/RESUME.md 核對 HEAD、狀態及交接，接續最近有效檢查點。
- 自主開發：依 .ai/DELIVERY.md 認領已授權工項，實作、測試、Review、修正；符合授權與 Gate 才合併。
- Code Review：依當前 PR HEAD 檢查缺陷及安全，提供證據。
- 測試與驗收：執行可用檢查並區分證據類型。
- 版本發布：先驗證版本及授權，不默認部署。
- 工作交接：持久化檢查點並回報 SHA。
- 記憶持久化：分流有效知識，核對最新版本後更新。
- 跨平台代理人接管：不依賴舊聊天，讀取共用狀態及必要證據。

## 條件式 Auto-Merge（選用，須由使用者明確下達）
本次授權範圍：指定 Repository 與一般低風險工項；單輪上限：由使用者指定。符合 .ai/DELIVERY.md 所有適用 Gate 才允許自動合併；不得跳過獨立審查、CI、安全或分支保護。未授權、高風險或證據不足即停止合併並回報。未指定上限時以單一工項為限。
