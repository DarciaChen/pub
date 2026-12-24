# H. Claude Code 使用心法（Boris Cherny 12 點，對照 Darcia 的系統）

版本 2026-12-24。來源：Darcia 提供的「Boris 怎麼用 Claude Code 12 個重點」整理圖（整理自 Boris Cherny 原文，Mai 製作）。
這份不是規則，是方向；真正的規則在 CLAUDE.md 與 judgment-rubrics.md。

| # | 重點 | 在 Darcia 系統裡怎麼用 | 現況 |
|---|---|---|---|
| 1 | 多個專案同時開，Claude 自己調度，需要時才找你 | Duet 的頻道＋任務就是這個：每件事開一個任務，進度看任務卡，卡在「等你」才需要她 | 已在用（5 個頻道） |
| 2 | 能在雲端跑就在雲端跑，本機只留本機專屬的事 | 雲端做：改 repo、部署、讀雲端硬碟與試算表。只有這些留給小灰：金庫（C:\dev\vault）、Postiz 發文、改圖瀏覽器、量能掃描器 | 已在用 |
| 3 | auto mode 全開，擋錯就調 /permissions | 只寫建議、不替她改：被擋的動作記下來，累積幾次同類的再請她決定要不要放行。刪分支、推 main 這類被擋時，給她直達 GitHub 頁面的連結 | 建議 |
| 4 | 給它驗證自己的方法 | pub：`.claude/skills/verify/`＋`scripts/verify.py`（2026-12-24 新增）。LINE 助理：`test/run.js`。改完一律先跑，過了才推 | 已加 |
| 5 | 用排程做維護（刪死碼、更新文件） | 每月 1 日「系統地圖稽核」排程；2026-12-24 起稽核也要查排程本身有沒有斷（見 system-map.md 更新規則） | 已在用，稽核範圍擴大 |
| 6 | 給目標，不指定每一步 | 交辦時寫「要達成什麼＋怎樣算完成」，方法讓 Claude 決定（她的偏好本來就是這樣）。範本見 prompt-templates.md | 已在用 |
| 7 | 工具和連接器都給它 | 判斷錯常是看不到資料。她已接 Gmail、雲端硬碟、試算表、GitHub；缺行事曆（提過兩次沒接） | 部分 |
| 8 | 原則寫進 repo | pub：README.md、SECURITY.md（2026-12-24 新增）；制度在 claude/。拜訪系統：交接摘要.md、事故紀錄.md | 已加 |
| 9 | review 自動化 | 改程式後、合併前跑 `/code-review`（Claude Code 內建）。私有 repo 的 Apps Script 改動一定要跑 | 建議 |
| 10 | 目標給數字，讓它自己量到達標 | 例：「工具首頁手機 3 秒內開好」「生圖 8 張一致性審稿全過」「投資日報 LINE 版 4,800 字內」。驗收條件寫成可量的數字 | 建議 |
| 11 | 新東西先看它做的說明 | 系統地圖（claude/system-map.md）＋關係圖（claude/system-map.html）就是說明；新 session 先讀它 | 已在用 |
| 12 | 請它做太難的事，做不到一兩個月後再試 | 做不到的事記在總表「待重試」，寫日期；例：LINE 助理改圖（Google 擋自動化）、NotebookLM 中繼站 | 建議 |
