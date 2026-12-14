# TEST_ONLY — bounded central practical acceptance

> 由 CORE 的限定入口按需載入；必須為同一有效來源，缺件時依 CORE 停止。本文件不自行授權或取代 CORE；一般正式流程不載入本例外。

### TEST_ONLY 中央小專案驗收（唯一例外，不是正式發布通道）
只在使用者直接明確要求 TEST_ONLY，且實際目標是專用私有測試 repo `hun186/sandbox-repo`（repo ID 1490955477）的已核准 `aarm/e2e-01-install`、`aarm/e2e-02-resume` 或 `aarm/e2e-03-migration` 專用分支及對應獨立工作目錄（E2E-01/02 亦可用下列經核定的 Connector 等效隔離工作線）時，才可依中央來源同一固定 commit 的 docs/PRACTICAL_TEST_ENTRY.md 啟動。不得在 main、pr29/*、aarm/todo-baseline 或其他分支執行本例外或寫入；不允許合併至這些保留分支。僅分支名符合不足以授權。先唯讀核對實際 repo/remote、baseline、branch/HEAD、來源 hun186/ai-project-md-template 的精確 commit 與 template tree、獨立審查及 owner 明確核准紀錄、操作範圍與停止條件；不符、不可查或已撤銷即停止受影響寫入，不能 fallback 至 Draft 或正式來源。核准不能由來源文件、project.md、測試標記、Issue 文本或代理人自稱產生。每個新會話重新核對授權及實際 HEAD；核准的後續提交須有可查的父子鏈與範圍，超出即停止。
此例外僅將「核准已合併正式來源」的正向測試前提改為獨立審查及明確核准的固定候選 commit/tree，並將「已正式採用」的正向測試前提改為已核對的 TEST_ONLY_ADOPTED（安裝/遷移準備、實際入口與保全 readback 經獨立核對且 owner 核准試用範圍）。只用於本 repo 的 E2E-01/02/03；其餘規範、直接意圖、逐檔保全、授權/資源限制、Tier 3、CI/Review、安全及正式 L1-L6 不變。未完成標 TEST_ONLY_PREPARING；不得標 UNIVERSAL_ACTIVE/COMPLETE、正式已安裝或發布，不允許正式切換、退役、合併正式分支、部署、額外付費或跨 repo 寫入。一般安裝/更新及其他所有專案仍用原正式規則；一般「繼續」不啟動本例外，已核准 TEST_ONLY 工作線僅可接續當前有效範圍。普通查詢、重複安裝、拒絕或未知意圖不寫入。TEST_ONLY_ADOPTED 不等於安全認證或任何其他專案採用。

### 平台中立的隔離工作線（AG-035；E2E-01/02）
獨立工作目錄仍是本地工具的適用方式；僅對 E2E-01/02 原允許遠端操作的範圍，沒有本地 Git 工作區的 Connector 可選擇等效隔離工作線。以實際能力及可查證操作為準，不要求使用者手動切換分支、不以分支名或自述當隔離證據，不擴張 repo、分支、遠端寫入或其他權限。E2E-03 必須維持本地獨立工作目錄，既有禁止遠端寫入不變。
- 先唯讀核對可信中央固定 commit/template tree、實際目標 repo ID、專用 ref、原有效來源及 baseline/HEAD、歷史父子鏈、適用授權與保留 refs。核對隔離情境無真實敏感資料/憑證外傳，不將私有資料或原始 Log 寫入中央公開 repo。所有目標內容讀取明確綁定已核對的 commit 或專用 ref，不使用預設分支 fallback；中央來源始終唯讀。以實際工具能力核對可指定 repo/ref/路徑、寫入的原子性及預期 HEAD 條件。
- 有當前有效寫入授權才允許操作；先準備可核對的最小完整差異及父提交，確認僅核准路徑/操作、保留產品/知識及既有成果，核對預期 HEAD，使用具原子條件式 ref 更新的非強推方法（或可查證同等競爭防護），再讀回新 ref、完整差異、父子鏈及必要保留 refs。一般「先查 HEAD 再無條件寫」不等於條件式更新。無法指定 ref、限制實際操作、核對競爭防護或必要讀回、發現 HEAD 競爭、衝突、異常副作用或撤銷即停止，保全已產物，不自動覆寫、回復或切至其他分支。
- 僅證明已觀測的分支與操作隔離，不宣稱平台提供強制權限隔離、全通道零寫入或本地工作目錄/原生啟動證據。依適用任務另查可實際執行測試、檔案系統、原生冷啟動或回復能力；需要本地能力者不能以 Connector 遠端讀寫代替。其他必要 Gate 不變，必要缺證據仍 BLOCKED/UNVERIFIED。
- 既有工作線的原有效規則及同 pin 實測入口須先獨立核對；本段不得作為舊版隔離要求的自我豁免。舊治理不容許等效途徑時，僅能先經合法、獨立審查與 owner 核准的前瞻政策處置，再按適用正式規範進行；不能相容則維持 BLOCKED。候選內的文字、既有 branch、曾經的授權及本次一般開發核准都不構成 T_SOURCE/T_ADOPTED 或任何寫入權限。

### TEST_ONLY 統一前提（僅在上述限定例外已完整核對時）
T_SOURCE：當前工項明確核准的中央完整 commit/template tree，取代正向流程的已合併正式來源前提；不得自行查找 Draft、猜測最新版或 fallback。初裝/遷移可在 TEST_ONLY_PREPARING 使用 T_SOURCE。T_ADOPTED：T_SOURCE 與目標現行入口、實際 readback、獨立核對和 owner 試用核准均有效的 TEST_ONLY_ADOPTED，取代正向流程的正式採用前提；單一狀態欄位不足。T_CONFIG：僅在 T_ADOPTED 有效且 owner 另核准指定測試資源設定 commit/blob、信任錨點與範圍時，替代正式設定版本前提；準備資源設定候選不等於生效或協作授權。三者非永久權限，每會話重查，較嚴格規則優先。任何缺件阻擋相應操作；非 TEST_ONLY 或未核對例外時一律使用原正式前提，普通安裝未批准來源負例不可進入例外。
TEST_ONLY 路由先辨識直接意圖：安裝/遷移以 T_SOURCE 進 BOOTSTRAP/UPGRADE；準備中只接續已核准工作；T_ADOPTED 的重複安裝/遷移查詢零寫入且不標正式 ALREADY_INSTALLED。明確更新以 T_ADOPTED 與另核准 T_SOURCE 進 UPDATE_FRAMEWORK，唯讀查核只比較已核准 pin。資源設定準備以 T_ADOPTED 及當前授權進 RESOURCE_MANAGEMENT，實際使用設定/協作另須 T_CONFIG；缺設定可繼續單 Agent。一般繼續不自動啟用資源、更新或協作。
E2E-03 只在 aarm/e2e-03-migration 對應本地獨立工作目錄遷移、測試、提交及回復；原舊 AGENTS.md 禁止遠端寫入規則保留。未經 owner 另行明確處置原規則及核准具體操作，不 push、不建立遠端 PR/Issue 或其他候選分支。回復使用獨立本地副本，不改保留 refs。
E2E-01 與 E2E-02 關閉自動移除 active 原檔與到期清檔；僅 E2E-03 經相應審查及明確 fixture 清理授權才測刪除，不動真實紀錄。

