# Preview 明示入口（候選／不可安裝）

v0.9.0-preview.1 的 P1 隔離候選。**P1_CANDIDATE_NOT_APPROVED / NOT_RELEASED**。此入口及 manifest.json 均非授權，不能由候選自身宣布 C 通過。正式入口 README、template/、正式發布/更新規則不變。

核對直接意圖：「在〈repo〉的試用分支安裝 AI Project MD Template v0.9.0-preview.1」。只查詢或普通安裝不選此通道。從獨立 owner 核准與獨立審查紀錄確認精確來源 commit、preview/template tree、preview/manifest.json Git blob、候選分類、指定目標及允許階段；不能使用 tag、未核准 Draft、分支最新版或自帶 manifest 當核准。中央來源唯讀。無核准先回報 BLOCKED，不做目標寫入。

經 C 核准後，從同一精確 commit 讀 manifest、核對完整 preview/template tree 和逐檔 blob（含隱藏目錄）；檔案集合、模式、內容或來源不符即停止。用原始 Git 物件或等效逐檔位元組驗證，注意 checkout 換行轉換。禁止從普通 template/、其他 ref 或 evaluator 工具補檔。先讀同版 preview/template/.ai/PREVIEW.md 和 CORE.md；另有 T 目標核准才準備指定分支，逐項保全、回復與證據。只有 E 專項准入才可執行限定工項；R 發布與 A 日常使用另行核准。普通正式工作線不讀本入口。

框架 payload 為 preview/template/ 內的 Markdown，依原相對路徑整合至目標試用工作線，不包含 manifest、中央測試、審查文件或任何執行器。空白狀態不代表已核准。正式遷移、退役、合併及部署不在此入口授權。無合格工具或證據時停止受影響操作。
