# 系統地圖：Darcia 所有系統在哪裡

版本 2026-12-30（Loop TD 排行榜資料庫規則上線）／2026-12-27（加 Loop TD 排行榜）／2026-12-24（盤點：補分支現況、Duet 頻道、口袋故事書發文系統、部署工具庫端點、SCR 搬家、稽核加查排程）。本檔是「上帝視角」的總索引：只寫每個系統在哪個 repo、哪個分支、做什麼、細節去哪看。
本 repo 是公開的：這裡只放 repo 與分支名稱，不放試算表 ID、資料夾 ID、token、端點網址。
那些細節放在各系統自己的私有 repo 裡。

## 什麼時候讀本檔
- 任務涉及 LINE 機器人、業務拜訪、業績分析、工具庫，或任何「這個東西在哪」的問題時，先讀本檔，再去讀對應 repo。
- 讀不到私有 repo（一般聊天沒有 GitHub 權限）時，直接告訴 Darcia「這要在能掛 repo 的 session（Claude Code 或雲端 Code）做」，不要猜內容。

## 系統清單
| 系統 | Repo（可見度） | 分支 | 用途 | 細節去哪看 | 狀態 |
|---|---|---|---|---|---|
| 業務客戶拜訪系統 | DarciaChen/sales-visit-system（private） | main | 客戶拜訪紀錄 Web App（Apps Script） | repo 根目錄 交接摘要.md、事故紀錄.md；CLAUDE.md 的 sales-visit-system 節 | 使用中 |
| LINE 助理機器人 | DarciaChen/sales-visit-system（private） | linebot-gas（與 main 無共用檔案）；linebot-gas-imgedit（上傳圖改圖功能的試作分支，2026-12-22，未合併）；imggw-2026-12-14、imggw-slot2、imggw-slot2-cf、imggw-custom-rest（生圖閘道的工作分支，都已合併進 linebot-gas，可刪） | 生活與工作助理：一般問答、SCR 查價選型、銷售資料查詢、手冊問答（設定 NotebookLM 中繼站後改由 NotebookLM 回答）、業績分析、IG 蒐集、轉 Claude 深入研究、貼紙生圖（Cloudflare Flux，經生圖閘道，存雲端硬碟）＋給 Claude 批次生圖的貼紙 API；權限分 一般／工作／擁有者 | 該分支 README.md；資料來源寫在 gas/Code.js（SALES_SHEETS）、gas/Biz.js（BIZ_FOLDER）、gas/Scr.js；生圖在 gas/Sticker.js、gas/StickerApi.js，生圖閘道在 gas/ImageGateway.js，第二組（別家服務）在 gas/ImageProviders.js | 使用中，push 該分支即自動測試＋部署（見下方「Claude 能直接動手的串接」） |
| LINE 機器人舊版（Render） | DarciaChen/linebot-gemini（private） | main；upgrade-2026-11（PR #1 未合併） | Node.js 版，現僅作備援（機器人指令「切回Render」） | 該 repo README（在 upgrade 分支） | 備援（2026-12-01 Darcia 決定保留，不封存、不合併） |
| NotebookLM 中繼站 | DarciaChen/pub（public）的 notebook-relay/ | main | LINE 助理查手冊時把問題轉給 NotebookLM（專用 Google 帳號、非官方 notebooklm-py），跑在 Render 免費方案 | notebook-relay/README.md；機器人端 gas/NotebookLM.js | 建置中（2026-12-12），未設定前機器人照舊用 Gemini 讀 PDF |
| 金鑰保管箱（金庫） | 本機 C:\dev\vault（git，只在小灰）為準；DarciaChen/sales-visit-system 的 key-vault 分支是 2026-12-13 的舊副本 | key-vault（舊副本，不要推；它的自動部署 workflow 已於 2026-12-24 停用，免得用舊版蓋掉線上金庫） | Apps Script Web App：金鑰只存在這裡，Claude 拿門鑰匙請它代用（例：cf-image 生圖，有每天上限）；管理頁只有 Darcia 打得開 | 本機 C:\dev\vault 各檔開頭註解 | 使用中；2026-12-15 起 cf-image 改走 LINE 助理的生圖閘道（見下方第 6 條） |
| 個人工具庫＋作業制度 | DarciaChen/pub（public） | main | GitHub Pages 單檔 HTML 工具；claude/ 為作業制度 | index.html 的 ITEMS；claude/CLAUDE.md；README.md、SECURITY.md；push 前跑 scripts/verify.py | 使用中（2026-12-24 起 SCR 查價工具移到 sales-visit-system 的 tools/，公開版只剩搬家說明） |
| 作戰中心 | DarciaChen/work-center（public） | main | 單頁 index.html（標題「作戰中心」），Firebase PWA | 該 repo index.html | 目前沒在用，Darcia 決定保留架構（2026-12-09） |
| LOOPR RC-50 | DarciaChen/loopr-RC-50（public） | main | 網頁版 Loop Station（音樂） | 該 repo loopr.html | 2026-06 後未更新 |
| voicebox | DarciaChen/voicebox（public，fork） | — | 他人專案的 fork；用途【待確認】 | — | 2026-04 後未更新 |
| 家用 VPN 跳板 | 無 repo | — | 出差在大陸時用台灣家裡電腦當跳板連回台灣 | Claude 記憶 home-vpn | 使用中，2026-12-09 確認可連線 |
| 量能掃描器 | DarciaChen/volume-scanner（private） | main | 台股量能掃描（Shioaji、Telegram 推播）＋盤中監控＋回測；金鑰在本機 config.json 不進 repo | 該 repo README | 使用中（repo 已是 v12.2） |
| 信用卡帳單總表 | DarciaChen/cc_bills（private） | main | Yahoo 信箱信用卡帳單整理成每卡每月總表，整帳用；只放程式，密碼與帳單資料留本機 C:\dev\cc_bills | 該 repo README | 使用中 |
| 雲嘉南每日拜訪（獨立 app） | 畫面：DarciaChen/pub（public）的 visit/；後端：DarciaChen/sales-visit-system（private） | pub main；後端 visit-app-gas（與 main、linebot-gas 無共用檔案） | 手機可安裝的拜訪排程 app：每天建議一區、排順路客戶、打勾、回填拜訪內容；已拜訪的同步新增到客戶拜訪系統（只新增不改）。通關碼只存在試算表，不在任何 repo | 後端分支 README.md；畫面 visit/index.html | 使用中（2026-12-23 建立，待 Darcia 實機授權） |
| 口袋故事書 IG／脆發文 | 無 GitHub repo；只在小灰本機（自架排程發文工具＋每篇故事一個資料夾） | — | 插圖製作、審稿、IG 先發、脆晚一小時附 IG 連結；生圖走金庫 | 小灰本機的流程架構.md；Duet「ig與脆經營」頻道記憶 | 使用中（01–08 已發） |
| Loop TD 排行榜 | 畫面：DarciaChen/pub（public）的 lab/loop-td.html；資料：Firebase Realtime Database（跟 tools/ 的連線桌遊同一個專案），路徑 looptd/v15/關卡_難度（10 是無盡模式）；資料庫規則的 looptd 節點 2026-12-30 發布：公開讀、每筆只能新增不能改刪，改規則前先拉線上版備份（備份在小灰 C:\dev\firebase-rules-backup） | pub main | 原創塔防試作版；過關可留名字上傳總分，看排行榜時每筆用操作紀錄重播驗證 | lab/loop-td.html 的 act()／replay()／scoreOf() 與排行榜區段 | 試作中（2026-12-27 加排行榜；2026-12-28 加閘門、分支合成、第 6–10 關、無盡模式，GAMEVER 升到 2；2026-12-29 棋盤改 12×17，GAMEVER 升到 3；同日改成只調怪血量 ×0.78，GAMEVER 升到 5；再加金幣樹、加成改九宮格，GAMEVER 升到 6；加鋤頭，GAMEVER 升到 7；加號角塔、吞噬花，GAMEVER 升到 8；塔傷害 ×1.3，GAMEVER 升到 9；吞噬花初始傷害 4→7，GAMEVER 升到 10；閘門改點格子、留邊、吞噬花無上限、蘑菇砲十字爆炸、傳說金光，GAMEVER 升到 11；惡夢血量倍率 1.6→2.6，GAMEVER 升到 12；改回惡夢 1.6、整體怪血量 0.78→1.45，GAMEVER 升到 13；加三合一升星，GAMEVER 升到 14；升級傷害表 1/1.6/2.56→1/2/4、每星 +30%→×3.5，GAMEVER 升到 15；改遊戲規則要把 GAMEVER 加 1，舊紀錄會重播不過） |
| 部署工具庫端點（手機用） | 無 repo；Apps Script 專案名稱是「未命名的專案」（2026-07-09 建） | — | 用 secret 通關語代 Claude 把檔案推到 pub（ping／read／upload／register／deploy） | 該 Apps Script 開頭註解；CLAUDE.md 高頻任務速查 | 使用中；建議改名成「部署工具庫」免得被當成空專案刪掉 |

## Claude 能直接動手的串接（2026-12-03 實測可用）
不寫任何網址、金鑰、ID；那些在私有 repo 或 Apps Script 的 Script Properties。

1. **改 LINE 助理並部署（不用 Darcia 開電腦）**
   - 在雲端 Code／claude.ai 對話用 add_repo 掛上 DarciaChen/sales-visit-system（push 權限），clone `linebot-gas` 分支。
   - 改 `gas/*.js` → 本機跑 `node test/run.js`（全過才推）→ push 到 `linebot-gas`。
   - GitHub Actions（.github/workflows/linebot-deploy.yml）自動：離線測試 → clasp push → `clasp deploy -i` 更新同一個部署（網址不變）→ 結果寫回 `state/last-run.txt`。
   - 驗證：看 Actions run 成功＋`state/last-run.txt` 的「結果: 成功」與 commit；必要時用錯的金鑰打線上網址，確認新路由有回應。
   - 推之前先比對線上程式與 repo 是否一致（教訓 2026-07-23：clasp push --force 會蓋掉線上直接改過的程式）。比對方法：Google 雲端硬碟連線匯出 Apps Script 專案「LINE助理」（download_file_content，exportMimeType = `application/vnd.google-apps.script+json`），逐檔比對 `gas/*.js`。
   - 新增 .js 檔時，test/run.js 的檔案清單要一起加，否則測試讀不到。
2. **貼紙生圖 API（Claude 批次生遊戲素材）**
   - LINE 助理 Web App 的 `stkapi` 路由：給主題或整段英文提示詞，回 JSON（jpg base64），可指定純色背景、可不存檔。
   - 金鑰只存在 Script Properties（STICKER_API_KEY），只能生圖。Darcia 在 LINE 私訊機器人「貼紙金鑰」取得完整網址、「貼紙金鑰重設」換新（舊的立即失效）。
   - 網址只放在 Claude 工作環境的私檔，不寫進任何 repo、記憶、文件。
   - Cloudflare flux-1-schnell 不接受 seed 參數（實測 400），同一提示詞每次結果不同。
   - 生圖閘道（gas/ImageGateway.js，2026-12-14 上線）：所有生圖都經過它。照優先順序用額度槽，第一槽用到額度上限或回 429/5xx 才換下一槽；固定最短間隔，不加隨機延遲。預設只有一槽「cf-free」（Cloudflare 免費）。
   - 免費額度用完（錯誤 3036）後不假設固定恢復時間：每小時自動試一張（觸發器 imgGwProbeTick），成功就恢復；每次試探都寫進系統紀錄「生圖閘道試探」。2026-12-14 實測：台灣 01:11 起 429，到 12:47 仍未恢復，所以不是早上 8 點重置，真正規則待試探紀錄確認。
   - 設定與狀態存 Script Properties：IMG_GATEWAY_CONFIG（選填，JSON，只放金鑰的屬性名稱，不放金鑰本身）、IMGGW_STATE（用量、冷卻、試探紀錄）。
   - 第二順位「第二組」（gas/ImageProviders.js，2026-12-15 上線）：通用型，接別家服務的免費額度。Darcia 在 LINE 私訊「貼紙第二組」拿設定頁，選服務（NVIDIA FLUX.1 schnell、矽基流動中國站 Kolors、OpenAI 相容、自訂 REST）、填金鑰和 ID，試生成功才存。存在 IMGGW_SLOT2（不機密設定）、IMGGW_SLOT2_KEY、IMGGW_SLOT2_ID。第二組以張計；402 或回應含額度用完字眼才當用完（每小時試探），其他 429 只短冷卻。2026-12-15 起第二組也可選「Cloudflare Workers AI（免費）」：跟第一組同一個 Cloudflare 帳號時先不用（第一組改成別家後才用），不同帳號不准存、也不會被用；其他選項仍不准填 Cloudflare 網址。
   - custom-rest 上游（2026-12-15 上線，給公司 IT 的自建閘道）：在 IMG_GATEWAY_CONFIG 的 endpoints 寫 provider "custom-rest"，欄位 endpointUrl、authHeader、authPrefix、tokenProp／accountProp（Script Property 名稱，不放金鑰本身）、body（可用 {{prompt}}、{{account}}）、path、exhaustedMatch、dailyLimit、label。程式不認供應商；唯一檢查：endpointUrl 指向 Cloudflare 而帳號跟其他 Cloudflare 那組不同（或看不出帳號）就不用。
   - 多人使用：機器人只能用 LINE 帳號分人；三位行銷專員共用一個公司 LINE 帳號時，那個帳號後面只能有一個 Cloudflare 免費帳號。要不要改成各用自己的 LINE、每人一套，Darcia 跟公司 IT 確認中（2026-12-15）。
   - 查用量：LINE 私訊機器人「貼紙 額度」；貼紙 API 加 `gw=1` 回 JSON 狀態（不含金鑰）。
   - 原則：不輪流用多個免費帳號繞額度，不加隨機延遲模仿人。
3. **Google 雲端硬碟（claude.ai 的 Google Drive 連線）**
   - 可搜尋、下載雲端檔案（例：機器人存的貼紙圖在「LINE貼紙（機器人）」資料夾），可匯出 Apps Script 專案原始碼。
   - 不能修改非該連線建立的檔案（含 Apps Script 專案本身），所以改程式一律走第 1 條。
4. **網路限制**
   - Claude 雲端工作環境連得到 script.google.com、GitHub；連不到 api.cloudflare.com（代理回 403）。2026-12-14 有一個 session 連 script.google.com 也回 403，所以部署驗證以 Actions 與雲端硬碟匯出比對為主。
   - 個人方案無法自訂允許網域（官方說明只有 Team／Enterprise 管理員能加），所以呼叫外部 AI 服務一律經由 Apps Script 代轉。
5. **工具庫部署**：見 CLAUDE.md「高頻任務速查」。
6. **金鑰保管箱（金庫）改程式並部署**（2026-12-15 實測可用）
   - 只能在 Darcia 的 Windows 電腦（Claude Code）做：本機 C:\dev\vault 用 `clasp --user darcia` 推送（帳號名稱 darcia，不加會說找不到登入），再 `clasp deploy -i <原本的部署 ID>` 更新同一個部署，網址不變。不要新增部署（網址會變）。
   - 驗證：`clasp list-versions`／`list-deployments` 看版本，`clasp pull --versionNumber N` 拉回來跟本機比對。
   - cf-image 生圖走 ImageGateway.js、ImageProviders.js（從 LINE 助理 linebot-gas 原樣複製，規則一樣），接頭在 VaultGateway.js；第一組用金庫原本的 CF_ACCOUNT_ID／CF_AI_TOKEN。第二組設定頁：金庫管理頁 Cloudflare 卡片下的「設定生圖第二組」（只有 Darcia 打得開）。
   - LINE 助理的閘道改了，金庫要手動再複製一次（兩邊不會自動同步）。
   - 參考圖與 seed（2026-12-15 第 7 版）：cf-image 可多帶 ref0～ref3（base64 jpg，每張小於 512×512）和 seed，送給 Cloudflare FLUX.2 的 input_image_0～3；圖大要用 POST。回傳 refsUsed 表示參考圖有沒有真的送出（第二組是別家服務時不會送）。
   - 金庫沒有 script.scriptapp 權限，所以沒有每小時自動試探；冷卻一小時到期後，下一次真實請求就當試探。
   - nv-image（NvidiaImage.js，2026-12-16 第 18 版）：NVIDIA 生圖，可選 klein4b（FLUX.2 klein 4B，預設）和 flux3klein；單獨服務，沒接進 cf-image 換手。實測只收官方範例圖，不能帶自己的參考圖；klein4b 不收 seed、提示詞上限 800 字元。Kontext dev／schnell 已下架（410）。2026-12-19 起 NVIDIA 端對任何提示詞都回 CONTENT_FILTERED，12-29 實測仍未恢復，先走 cf-image。
   - ⚠️ sales-visit-system 的 key-vault 分支停在第 5 版（12/13），它的自動部署只複製 Code.js＋appsscript.json 再 clasp push --force，會把線上 ImageGateway／NvidiaImage 等檔刪掉。不要用它部署金庫（該 workflow 已於 2026-12-24 停用）。

## 其他分支（不算主要系統）
- DarciaChen/pub：claude/inventory-2026-12-24（已合併，可刪）、claude/system-map（PR #1，已合併）、claude/judgment-rubrics-update-578yy6（內容已在 main）、claude/zen-gates-mincby（2026-10 開專案層 ECC 外掛，未合併）。都可刪，等 Darcia 決定。
- DarciaChen/sales-visit-system：imggw-* 四條（已併入 linebot-gas，可刪）；claude/inventory-2026-12-24（2026-12-24 盤點的文件更新，已合併進 main，可刪）。
- DarciaChen/linebot-gemini：upgrade-2026-11（PR #1 未合併，備援用，照 2026-12-01 決定保留）。

## Duet 頻道與系統的對應（2026-12-11 起）
| 頻道 | 管什麼 |
|---|---|
| 主頻道（Claude） | 雜事、小灰／小黑電腦設定、NotebookLM 查手冊搬上 LINE |
| 客戶拜訪 | 雲嘉南客戶跟進清單、雲嘉南每日拜訪 app |
| line-助理 | LINE 助理機器人功能（含上傳圖改圖） |
| ig與脆經營 | 口袋故事書、工控白話文等 IG／脆帳號 |
| 系統架構優化 | 作業制度、系統地圖、跨系統盤點 |

## 共用資料來源（只列名稱，ID 在私有 repo）
- 銷售與客戶資料：台南銷貨明細、上海銷貨、客戶拜訪紀錄、台南客戶資料、嘉義名單2025、琦勝查找工具（含 SCR工具 分頁）
- 業績原始檔：Drive 上的業績 .xls 資料夾
- 機器人紀錄表：對話紀錄、系統日誌、Claude對話、業績分析 分頁
- 權威 ID 清單：sales-visit-system 的 linebot-gas 分支程式碼。其他系統要用同一份資料時，引用那裡，不要另抄一份。

## Claude 專案（claude.ai）與系統的對應
claude.ai 專案只是討論區，結論一律寫回 repo。2026-12-09 整併後（關係圖網頁版，手機可開、不用登入：https://darciachen.github.io/pub/claude/system-map.html；可編輯白板版：https://claude.ai/artifact/C9jbSjdk7jLD8rBt3iagSF）：
| Claude 專案 | 對應系統 | 備註 |
|---|---|---|
| 工作（Conch） | 業務客戶拜訪系統、LINE 助理（工作功能）、作戰中心 | 由「工作應用」改名，併入「客戶拜訪系統」「業績分析」（兩者已封存） |
| 系統層級 優化 | LINE 助理、LINE 舊版（Render）、pub 作業制度 | 作業制度、系統架構、跨專案串接的唯一家 |
| 副業與自我提升 | pub（讀好書、社群內容消化等工具） | 由「AI創業及工具」改名，併入「自我提升」（已封存） |
| 娛樂工具 | pub（遊戲、音樂工具）、LOOPR RC-50 | |
| 生活應用工具 | 家用 VPN 跳板 | |
| 看房買房 | 無 | 純討論 |
| 投資理財 | 量能掃描器 | |
| 老婆整帳 | 信用卡帳單總表（cc_bills） | |
| 請款 | 無 | 純討論 |

## 更新規則
- 新建 repo、新分支、新資料表、新機器人功能、或系統停用時：同一次任務內更新本檔，交付訊息寫「已更新系統地圖」。（CLAUDE.md 硬規則 5）
- 每月稽核（排程自動跑，或 Darcia 說「系統地圖稽核」時手動跑）：
  1. 列出 Darcia 在 GitHub 上所有 repo 與分支。
  2. 跟本檔比對：有但沒登記的、登記了但已不存在的、超過 90 天沒更新的。
  3. 查排程：列出 Claude 的排程，找出最近一次執行超過預期週期還沒跑的、接力式排程斷掉的、同名重複的（2026-12-24 新增；起因是暖機清理排程 12-12 後斷了沒人發現）。
  4. 只回報差異；沒有差異就回「本月系統地圖無異動」。
  5. 不自行修改本檔，差異清單交 Darcia 決定後再改。
