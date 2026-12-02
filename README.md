# AI Project Markdown Template
跨平台 AI 代理人共用工作規範、專案知識與交接範本。Markdown-first、Agent-driven、Platform-independent。開發中，平台實機驗收待完成。
## 使用方式
1. 將已核准版本的 template/ 內容（含隱藏目錄）複製至新專案根目錄；既有專案先逐檔比較，不覆寫原有內容。也可直接要求具備 GitHub 讀寫能力的代理人完成。
2. 向代理人說：「請參考 hun186/ai-project-md-template，導入目前專案並依 .ai/BOOTSTRAP.md 完成初始化。」
3. 已使用舊框架或已有平台指令的專案，改用 .ai/UPGRADE.md；保留記憶及原指令。
4. 日常只需說「接續專案工作」，明確指定 repository（若尚未綁定）。核對 status 與 handoff，按需載入其他文件。
不需要 Python、Shell、安裝器或額外套件。網頁版代理人須明確提供 repo 與入口，不能假設自動載入。
## 平台入口
Codex: AGENTS.md；Claude Code: CLAUDE.md；Gemini CLI: GEMINI.md；Copilot: .github/copilot-instructions.md；ChatGPT、Claude、Gemini 網頁版與其他代理人：.ai/platforms/ 下各入口。所有入口指向 .ai/CORE.md。
## 共用操作規範
初始化：.ai/BOOTSTRAP.md；遷移：.ai/UPGRADE.md；接續：.ai/RESUME.md；自主開發及 Merge Gate：.ai/DELIVERY.md；提詞：.ai/PROMPTS.md。所有平台共用同一套規範。

## 維護
僅 template/ 是下游範本，docs/、tests/、根 CI 為本框架開發維護所用，不導入下游。維護者可選用 Python 標準函式庫執行靜態驗證：python -m unittest discover -s tests -v。
參閱 [來源對照](docs/MIGRATION.md)、[架構](docs/ARCHITECTURE.md)、[升級說明](docs/UPGRADE.md)、[Backlog](docs/BACKLOG.md)、[驗收矩陣](docs/ACCEPTANCE.md)。不自行推定授權。
