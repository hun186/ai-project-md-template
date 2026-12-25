# Active handoff
No active handoff.

Record task ID, repo, UTC, base/head SHA, branch, PR, completed work, next step, evidence, blockers, authorization boundary and uncommitted work. Verify remote refs before resuming.

repo、base/head、branch、PR 指當前目標專案；若涉及中央框架或外部依賴，另述來源 repo／SHA／PR，不混作目標任務。區分已核對與轉交回報；未執行寫入不代表已核對工作樹乾淨。接續前依現行授權核對操作與範圍，交接紀錄不授予新權限；未查證項目保留 UNKNOWN。
> 僅在確實中斷且有未完工作、阻擋或跨會話批次時更新；一般可獨立合併的功能 PR 免改本檔（AG-038）。
