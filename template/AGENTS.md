# Platform entry
## 啟動前置規範
在任何 Git 工作區探查前先以唯讀檔案方式讀取本入口（含顯式啟動或委派）；尚未確認當前意圖及授權時，只允許唯讀查核。從第一條唯讀 Git 呼叫開始，使用 `git --no-optional-locks` 或程序範圍 `GIT_OPTIONAL_LOCKS=0`，包括 CORE 載入前的探查、前後狀態觀測及受委派代理人。正式唯讀查核不得修改持久化 Git 設定、停用必要鎖或執行未授權寫入。
顯式啟動或委派時先指定讀取適用入口，再做 Git 探查；若局部入口隱藏根入口，先補讀根入口。若平台在入口可讀前已自行執行 Git，Markdown 不能阻止該副作用；可在獲准的啟動程序預設上述環境變數，或採顯式先讀入口方式。分別記錄自主遵循與環境保護的證據，不宣稱強制隔離或事後還原冒充零寫入。其餘依 .ai/CORE.md。

### 共用啟動順序（所有平台）
適用平台入口若先被讀取，立即以非 Git 的唯讀檔案方式補讀 repo root 的 `AGENTS.md`，再讀 `.ai/CORE.md`，然後才執行正式工作區探查；根入口已載入且可核對時不重讀，局部入口/override 不取代根規範。尚無框架的首次安裝依 `.ai/BOOTSTRAP.md`。
將環境準備與正式唯讀查核分開記錄：從第一條 Git 呼叫保護 optional locks，不以準備名義先做 status、rev-parse、refs、remote；正式唯讀查核不得修改持久化 Git 設定，自主遵循須有實際入口讀取證據，證據輸出在受測工作樹外。

Codex 原生入口：在 repo root 或相關子模組啟動。先讀 repo root 的 `.ai/CORE.md`，再依任務按需載入。核對目前作用範圍的 `AGENTS.md` / `AGENTS.override.md`；若 override 隱藏根入口，明確補讀 CORE。不得以局部指令降低安全或授權要求。
確認 repo、branch、HEAD、工具及授權，不得因平台差異繞過共用規範。
