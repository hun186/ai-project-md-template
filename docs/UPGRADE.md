# 既有專案安裝（舊框架一次性遷移）
唯一通用執行規範為 [template/.ai/UPGRADE.md](../template/.ai/UPGRADE.md)，由代理人依自身工具能力操作，不需安裝器或 Shell。初始化參見 [template/.ai/BOOTSTRAP.md](../template/.ai/BOOTSTRAP.md)。本文件只作入口，不重複規則。
已明確綁定本框架與舊框架專案時，「安裝」為推薦入口，「升級」維持相容。遷移指令包含隔離候選的已遷移舊檔清理及自主回歸驗收；正式退役及切換須在 [六層驗收](../template/.ai/UPGRADE_VERIFICATION.md) 完成並取得一次人工核准後執行。具體範圍及阻擋條件以共用規範為準。

一次性跨平台遷移與選擇性更新仍獨立，由 [CORE.md](../template/.ai/CORE.md) 按自然語意和專案狀態路由；已採用通用框架後泛稱升級或更新，參見 [UPDATE_FRAMEWORK.md](../template/.ai/UPDATE_FRAMEWORK.md)，日常接續或換平台不必升級。

已正式採用且完成驗證時，重複安裝回報 ALREADY_INSTALLED 並依 [UPDATE_FRAMEWORK.md](../template/.ai/UPDATE_FRAMEWORK.md) 唯讀查核獨立版本狀態（明確不要查則略過），有適用更新才詢問，不寫入、不自動更新；未完成安裝按有效候選接續，不重建。更新與安裝互不替代。