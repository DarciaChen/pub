# 系統地圖：Darcia 所有系統在哪裡

版本 2026-12-01。本檔是「上帝視角」的總索引：只寫每個系統在哪個 repo、哪個分支、做什麼、細節去哪看。
本 repo 是公開的：這裡只放 repo 與分支名稱，不放試算表 ID、資料夾 ID、token、端點網址。
那些細節放在各系統自己的私有 repo 裡。

## 什麼時候讀本檔
- 任務涉及 LINE 機器人、業務拜訪、業績分析、工具庫，或任何「這個東西在哪」的問題時，先讀本檔，再去讀對應 repo。
- 讀不到私有 repo（一般聊天沒有 GitHub 權限）時，直接告訴 Darcia「這要在能掛 repo 的 session（Claude Code 或雲端 Code）做」，不要猜內容。

## 系統清單
| 系統 | Repo（可見度） | 分支 | 用途 | 細節去哪看 | 狀態 |
|---|---|---|---|---|---|
| 業務客戶拜訪系統 | DarciaChen/sales-visit-system（private） | main | 客戶拜訪紀錄 Web App（Apps Script） | repo 根目錄 交接摘要.md、事故紀錄.md；CLAUDE.md 的 sales-visit-system 節 | 使用中 |
| LINE 助理機器人 | DarciaChen/sales-visit-system（private） | linebot-gas（與 main 無共用檔案） | 生活與工作助理：一般問答、SCR 查價選型、銷售資料查詢、手冊問答、業績分析、IG 蒐集、轉 Claude 深入研究；權限分 一般／工作／擁有者 | 該分支 README.md；資料來源寫在 gas/Code.js（SALES_SHEETS）、gas/Biz.js（BIZ_FOLDER）、gas/Scr.js | 使用中，push 該分支即自動測試＋部署 |
| LINE 機器人舊版（Render） | DarciaChen/linebot-gemini（private） | main；upgrade-2026-11（PR #1 未合併） | Node.js 版，現僅作備援（機器人指令「切回Render」） | 該 repo README（在 upgrade 分支） | 備援（2026-12-01 Darcia 決定保留，不封存、不合併） |
| 個人工具庫＋作業制度 | DarciaChen/pub（public） | main | GitHub Pages 單檔 HTML 工具；claude/ 為作業制度 | index.html 的 ITEMS；claude/CLAUDE.md | 使用中 |
| 作戰中心 | DarciaChen/work-center（public） | main | 單頁 index.html（標題「作戰中心」）；用途【待確認】 | 該 repo index.html | 2026-08 後未更新【待確認是否仍使用】 |
| LOOPR RC-50 | DarciaChen/loopr-RC-50（public） | main | 網頁版 Loop Station（音樂） | 該 repo loopr.html | 2026-06 後未更新 |
| voicebox | DarciaChen/voicebox（public，fork） | — | 他人專案的 fork；用途【待確認】 | — | 2026-04 後未更新 |

## 共用資料來源（只列名稱，ID 在私有 repo）
- 銷售與客戶資料：台南銷貨明細、上海銷貨、客戶拜訪紀錄、台南客戶資料、嘉義名單2025、琦勝查找工具（含 SCR工具 分頁）
- 業績原始檔：Drive 上的業績 .xls 資料夾
- 機器人紀錄表：對話紀錄、系統日誌、Claude對話、業績分析 分頁
- 權威 ID 清單：sales-visit-system 的 linebot-gas 分支程式碼。其他系統要用同一份資料時，引用那裡，不要另抄一份。

## Claude 專案（claude.ai）與系統的對應【待 Darcia 補】
claude.ai 專案只是討論區，結論一律寫回 repo。專案名稱與負責系統：
- 系統層級 優化：作業制度、系統架構
- （待補）生活助理專案 →
- （待補，Darcia 整併工作專案中）客戶拜訪系統專案 →
- （待補，Darcia 整併工作專案中）業績分析專案 →

## 更新規則
- 新建 repo、新分支、新資料表、新機器人功能、或系統停用時：同一次任務內更新本檔，交付訊息寫「已更新系統地圖」。（CLAUDE.md 硬規則 5）
- 每月稽核（排程自動跑，或 Darcia 說「系統地圖稽核」時手動跑）：
  1. 列出 Darcia 在 GitHub 上所有 repo 與分支。
  2. 跟本檔比對：有但沒登記的、登記了但已不存在的、超過 90 天沒更新的。
  3. 只回報差異；沒有差異就回「本月系統地圖無異動」。
  4. 不自行修改本檔，差異清單交 Darcia 決定後再改。
