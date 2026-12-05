# AI Project Markdown Template
跨平台 AI 代理人共用工作規範、專案知識與交接範本。Markdown-first、Agent-driven、Platform-independent。開發中，平台實機驗收待完成。
## 快速使用指南
| 情境 | 指令 |
|---|---|
| 新專案或尚無代理人框架 | 依 hun186/ai-project-md-template 初始化 XXXX 專案 |
| 舊服務專用框架轉通用（只需一次） | 依 hun186/ai-project-md-template 升級 XXXX 專案的代理人輔助系統為通用框架 |
| 已採用通用框架，選擇性同步新版規範 | 更新 AI 輔助框架／升級框架（非必要，不自動追版） |
| 只想查有無新版 | 檢查 AI 框架有沒有新版（唯讀） |
| 查詢或匯出 AI 資源設定（選用） | 檢查 AI 資源／匯出 AI 資源設定（唯讀） |
| 維護可用 AI 資源（選用） | 初始化／更新／匯入 AI 資源設定（與框架更新不同） |
| 跨 Agent 任務（選用） | 執行本專案協作任務（僅已核准範圍） |
| 日常開發、切換 AI 平台 | 繼續（指定 repo，若尚未綁定） |

## 使用方式
1. 將已核准版本的 template/ 內容（含隱藏目錄）複製至新專案根目錄；既有專案先逐檔比較，不覆寫原有內容。也可直接要求具備 GitHub 讀寫能力的代理人完成。
2. 向代理人說：「請參考 hun186/ai-project-md-template，導入目前專案並依 .ai/BOOTSTRAP.md 完成初始化。」
3. 已綁定本框架與目前專案的代理人，可用自然語意要求維護，依 .ai/CORE.md 判斷：舊框架語境下的升級路由至一次性遷移；已採用通用框架時泛稱升級或更新則查核適用新版，無適用更新不寫入；明確只要求遷移則只回報已採用。既有記憶及有效規則保留，產品程式不變；代理人自主準備隔離候選、進行等價性驗收並提交報告；正式切換及清理待使用者一次核准。
4. 日常只需說「接續專案工作」，明確指定 repository（若尚未綁定）。核對 status 與 handoff，按需載入其他文件。
不需要 Python、Shell、安裝器或額外套件。網頁版代理人須明確提供 repo 與入口，不能假設自動載入。
## 舊 Codex 與通用框架共用接續入口
無需先升級既有專案，也無需複製本 Repository 到既有專案。
- [短提詞（直接複製到對話）](docs/QUICK_RESUME_PROMPT.md)
- [完整通吃版中央規範 V3](docs/UNIVERSAL_RESUME_PROMPT.md)

兩份文件均為選用外部入口，不屬於下游固定載入規範。只有使用者明確引用中央規範才適用；若使用者直接貼上自己的完整長提詞，依當前提詞及專案正式規範執行，不主動載入或混合中央版本。一般「繼續」只恢復目前任務，不自行引入本文件。引用文件不授予 Merge 權限，仍需使用者明確授權。任何提詞均不得放寬專案必要安全與交付閘門。

## 極簡升級入口
一次性跨平台遷移與選擇性版本更新仍是獨立流程，由 .ai/CORE.md 根據使用者意圖與專案狀態路由；不用背誦「升級」和「更新」的差別。尚未認識本框架的舊 Codex、Claude 或其他專案，第一次可在代理人專案指示設定：「依 hun186/ai-project-md-template 已合併 main 的 template/.ai/CORE.md 辨識目前專案的框架維護意圖，明確要求遷移時依 UPGRADE.md。」遷移完成前可用「升級」接續未完成驗收；完成後日常只說「繼續」，換平台也不需要再次升級。若未綁定 repo，補充 repo 名稱即可；不假設所有新對話都已知道本框架。來源未合併時停止寫入，不自動選取開發分支。
## 升級會清理哪些檔案？
首次可說「請依 hun186/ai-project-md-template 升級現有 XXXX 專案的代理人輔助系統為通用框架。」升級適用 Codex、Claude、Gemini 或其他舊框架：先遷移有效知識、記憶、規則、工作紀錄與歷史，再切換各平台入口，在隔離候選依 UPGRADE.md 清理閘門逐檔移除已被取代且無有效引用的舊框架 Markdown，正式分支保留原狀；保留 Git 歷史及仍有效的原生入口。不需要另下清理提詞。代理人依 .ai/UPGRADE_VERIFICATION.md 自動產生專案專屬案例、測試舊基準及新候選、修正、重測並提交驗收報告；資訊保全、規則語意、載入等價、行為回歸及乾淨會話實機驗收皆為必要閘門。只有必要項全數通過，且使用者核准指定候選 SHA，才正式切換及退役。無實機測試能力時保留舊版並回報未驗證，不能由使用者核准跳過必要驗收。用途不明、混合用途或未驗證文件必須保留並回報，禁止整個平台目錄盲刪。升級不授權產品程式、平台功能設定、資料刪除或 PR 合併。
## 選擇性更新框架
已採用通用框架後不必追隨模板每次更新。只有使用者明確提出適用的框架維護執行意圖才依 .ai/UPDATE_FRAMEWORK.md 比較來源正式版本及專案實際規範，選擇性整合有價值的變更；保留專屬知識與更成熟的指南，不重做首次遷移。風險較高的變更仍需等價性驗收及人工核准。只查詢時一律唯讀；沒有適用更新不寫入。既有專案須正式採用本路由才有此行為，舊版不自動獲得新規範。外部接續提詞不隨框架更新。
## 平台入口
Codex: AGENTS.md；Claude Code: CLAUDE.md；Gemini CLI: GEMINI.md；Copilot: .github/copilot-instructions.md；ChatGPT、Claude、Gemini 網頁版與其他代理人：.ai/platforms/ 下各入口。所有入口指向 .ai/CORE.md。
## 共用操作規範
初始化：.ai/BOOTSTRAP.md；遷移：.ai/UPGRADE.md；升級驗收：.ai/UPGRADE_VERIFICATION.md；選擇性更新：.ai/UPDATE_FRAMEWORK.md；接續：.ai/RESUME.md；自主開發及 Merge Gate：.ai/DELIVERY.md；提詞：.ai/PROMPTS.md。所有平台共用同一套規範。

## 選用自適應資源與協作
正式採用含資源規範的版本後，才可依 .ai/RESOURCE_MANAGEMENT.md 管理使用者自述資源、驗證能力與授權、專案獨立限制及可攜設定；依 .ai/ADAPTIVE_COLLABORATION.md 選擇單 Agent 或必要協作。沒有資源設定仍可單 Agent 工作；不需要固定 AI 廠商組合、外部 API、排程或額外付費。有限輪詢、跨廠商任務交換等須逐環境確認；不宣稱所有平台支援自動喚醒。候選整合版本尚待既有 release gate 及實機驗收，不是正式採用來源。
## 維護
僅 template/ 是下游範本，docs/、tests/、根 CI 為本框架開發維護所用，不導入下游。維護者可選用 Python 標準函式庫執行靜態驗證：python -m unittest discover -s tests -v。
參閱 [來源對照](docs/MIGRATION.md)、[架構](docs/ARCHITECTURE.md)、[升級說明](docs/UPGRADE.md)、[Backlog](docs/BACKLOG.md)、[驗收矩陣](docs/ACCEPTANCE.md)。不自行推定授權。
