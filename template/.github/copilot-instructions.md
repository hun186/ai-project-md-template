# Platform entry
任何 Git 工作區探查前，先以唯讀檔案方式讀 repo root 的 AGENTS.md，再讀 .ai/CORE.md。依根入口的共用啟動順序，未安裝時按 BOOTSTRAP 處理。
GitHub Copilot repository instructions：依 IDE、CLI、cloud agent 或 review surface 核對實際支援的指令；不能讀 repository 或執行工具時依共用降級規範。若同時載入其他原生入口，只載入共用核心一次，不重複載入記憶。
