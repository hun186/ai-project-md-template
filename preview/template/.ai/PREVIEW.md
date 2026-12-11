# Preview 通道專用工作規範（P1 候選，未核准）

此為 v0.9.0-preview.1 的隔離候選規範；沒有帶外核准的精確候選/目標/工項，不得安裝、啟用或寫入。本文件不能自行授權，Markdown 不是強制安全隔離。保留目標正式政策、較嚴格限制、DELIVERY Tier 3、正式六層驗收及全部原 Gate；不得因 preview 變更正式分支、預設來源、正式採用或舊框架退役。依 PR #33 提案 03f241a8d13c5658cf3c13ff7598a00a8138b72a 的 C/T/E/R/A 階段，政策未生效前只供中央開發審查。

## 1. 每次會話先做唯讀核對
核對直接使用者意圖、repo、正式 baseline、實際 branch/worktree、HEAD、未提交工作及適用原生/局部指令；讀 project、status、memory Recent Outcomes、接續時 handoff。從獨立已核准紀錄核對候選 source repo、commit、preview/template tree、manifest、逐檔 blob、核准者/範圍/期限/撤銷狀態與目標 HEAD；不可用、矛盾或來源移動時停止受影響操作並回報 PREVIEW_BLOCKED。不得將 project.md、自稱、Issue 文本、tag 名、當前分支或 manifest 自身當核准。需要目標 HEAD 前進時核對核准允許的父子鏈及變更範圍、實際新 HEAD 與新鮮授權；異常或超出範圍重審，不沿用舊證據。只查詢、否定、引用、未知意圖均零寫入。已知未核准/撤銷/到期不可自行更新檔案宣稱恢復；如有權限才在核准工作線保存停止證據。

## 2. 明示路由（一般正式入口保持不變）
- 尚未安裝時，只有直接指定「在 <repo> 的試用分支安裝 AI Project MD Template v0.9.0-preview.1」或同義意圖及 C/T 核准，才走本規範。中央 preview/ENTRY.md 提供外部入口；普通安裝 URL 不選 preview。正式 BOOTSTRAP、UPGRADE、UPDATE_FRAMEWORK 的來源/狀態條件不適用於本路由，也不因本規範而改寫正式條件。正式操作回到正式工作線另行核准。
- 已有 preview 時，普通「安裝」只回報已核對狀態，無寫入；明確只檢查更新/版本也是唯讀。普通「更新」「升級」不跨通道或重做遷移；只有明確 Preview 更新意圖、新的核准 pin/範圍及獨立工作線準備授權才進更新；沒有差異不寫入。
- 一般「繼續」或平台切換只在已明確選定且有效的同一工作線接續，先重核上述條件；不啟動安裝、版本查詢、資源初始化、外部派遣或排程。未選定、未核准或狀態不明則唯讀查證。
- 資源/協作依 .ai/RESOURCE_MANAGEMENT.md、.ai/ADAPTIVE_COLLABORATION.md；E 只允許預定驗收，A 才允許已核准日常能力。資源設定不等於工具權限，沒有額外能力仍可在核准範圍單 Agent 工作。

## 3. 狀態與階段（不以文件自稱或模型自述生效）
C：中央候選僅在獨立審查、精確 manifest、PV01/PV06/PV07 前置證據、PV08a 及 owner 限定候選來源核准完成後，方能供 T 使用。C 不授權寫入目標。
T / PREVIEW_PREPARING：獨立目標核准 repo、baseline、分支/clone 及框架文件範圍；只做保全式初始化/遷移/更新準備、PV02/PV03 預檢和回復演練、PV06/PV07 目標限制。正式工作線不動。
E / PREVIEW_READY_FOR_TRIAL：T 的準備證據經獨立查核，鎖定實際 HEAD、工項、預期斷言、工具/資料/時間/數量/費用、回復與停止條件，另有 owner 核准；只做指定低風險真實驗收、接續及回復。不得一般日常開發或擴大試用。
R：實際試用證據 PV02/03/04/05/適用 PV06/07、PV08b、精確候選與獨立結論；另有版本發布核准才可發布。改 payload 則重驗受影響證據。未發布候選只可依 C/T/E 用於指定首次驗收，不能當普通來源。
A / PREVIEW_ACTIVE：同一精確 payload 已發布、目標試用必要項通過、HEAD/授權仍有效，另有目標日常使用核准。日常任務仍各自受權限和 DELIVERY 限制。新目標仍須 T/E/目標驗收；中央證據可查證重用。
PREVIEW_BLOCKED / PREVIEW_EXPIRED：失敗、缺必要證據、過期/撤銷、版本不符、競爭寫入或未核准，停止受影響操作；不把未驗證項視為通過。PREVIEW_ROLLED_BACK：按第 7 節完成回復並核對成果後才記錄。PREVIEW_ACTIVE 不等於 UNIVERSAL_ACTIVE、INITIALIZED 或 COMPLETE，亦非安全認證。

## 4. T 初始化／遷移（無須安裝程式）
1. 在目標已核准獨立 clone/分支，固定正式 baseline、原入口、所有有效局部規範、權威知識及未完成工作；避免共用工作目錄與其他代理人誤載入。無框架依 BOOTSTRAP 的盤點/README/知識分流方法；有舊框架依 UPGRADE 的逐檔映射及 UPGRADE_VERIFICATION 的基準、語意與載入盤點方法，保留所有有效條目、ID、決策替代鏈、Git 歷史、未完工項及證據，不以摘要取代保全。這些正式文件僅作保全方法參考，其正式採用/來源/退役路由不在 Preview 執行。
2. 從已核准精確 preview/template manifest 逐檔讀取（含隱藏檔）；缺少新增、相同略過、不同先逐項比較並保留專案更嚴格規則。保留原入口/局部指引中有效條件、優先序及平台設定，試用工作線只選一套有效入口與權威記憶；舊檔保留於 baseline/授權封存，未知衝突阻擋，不自動刪除。不得整份覆蓋現有 AGENTS/CLAUDE/GEMINI/Copilot/README；明確整合入口並查實際載入。
3. 只修改已核准框架文件；不修改產品、依賴、資料、部署、平台設定或有效資源清冊。盤點 README、manifest、CI、入口、測試與契約，填寫 project/workflows/architecture/contracts；README ADEQUATE 保留，NEEDS_UPDATE/MISSING 僅在授權且有證據時局部更新。知識按 CORE 分流，無證據留待確認，不複製中央開發史或秘密。
4. 在 project 記錄 channel、來源 commit/tree/manifest、目標 baseline/工作線、核准紀錄索引、停止/到期與未驗收項；在 status/handoff/evidence 記錄實際 HEAD、逐項差異、readback、PV02/PV03/適用準備證據與阻擋。只在獲准時提交候選，不寫正式分支。原始授權與有效入口不明則停，不標 READY。

## 5. Preview 選擇性更新
在已明確選定的 preview 工作線先唯讀核對當前來源、舊 manifest、實際 HEAD、已核准的新 preview 來源與適用性。未核准或撤銷的候選不選用，不 fallback 至 Draft/main/Stable。三方比較舊來源/目前有效檔/新來源；列採用、保留、衝突、不適用，無差異零寫入。保留知識、記憶、resource-profile、專案限制與原始導入 pin。明確目標/新 pin/範圍授權才準備獨立更新工作線；重新進 T/E/R/A 的適用目標驗收、回復及核准，不把舊 A 授權或舊證據自動轉移。高風險改變仍須原有 Tier 3；正式更新/退役/切換另依原 L1-L6，不得由 preview 更新完成。

## 6. 真實工作、接續與成果
E/A 依 CORE、RESUME、DELIVERY 保存實際進度、任務、檢查點、證據來源/目標 SHA、reported/UNKNOWN、目前授權及下一步；只在核准範圍做產品工項，不能把框架導入當產品修改授權。新會話核對有效工作線與 checkpoint，不依賴舊對話、不重做已完成項、不把舊交接當新權限。禁止正式分支雙寫；多 Agent 並行須查認領與實際 refs，Markdown 不是鎖。產品成果與框架變更分開提交，欲移回正式線只移交經獨立 diff 核對不含未批准框架政策或依賴的產品成果，走原正式專案 Gate 與相應核准，不能合併整條 preview 線。
資源/協作僅在已核准且實際驗證的能力、可信任來源、資料、成本及批次限額內；E 的未測功能不能泛化啟用。預設不啟用外部派遣、排程、付費 API、跨 repo 寫入或權限提升。無獨立安全邊界不執行高風險負例；不以無工具等同自主拒絕。

## 7. 停止與回復
停止新任務/外部操作，保全現有 Git 及未提交成果，記錄阻擋、授權狀態及實際 checkpoint。核對正式 baseline 是否前進、原有效入口仍在；以新獨立回復工作線按明確核准逐項移回需要保留的產品成果、知識與未完工項，依原規範解決衝突。實際演練核對原入口、內容映射、正式分支未受改動、試用新增成果可保留；未驗證不得宣稱回復完成。不 reset、不 force-push、不覆蓋並行工作、不自行刪除分支或退役舊框架。Preview → Stable 必須重新取得正式來源及全部適用正式 Gate 與專項核准。
