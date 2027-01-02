# Platform entry
任何 Git 工作區探查前，先以唯讀檔案方式讀 repo root 的 AGENTS.md，再讀 .ai/CORE.md。依根入口的共用啟動順序，未安裝時按 BOOTSTRAP 處理。
Gemini CLI 原生入口：確認 context file 設定及作用範圍；必要時使用 /memory show 或 /memory reload 檢查。禁止將全部記憶與 archive 匯入常駐上下文。
