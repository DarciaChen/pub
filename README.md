# pub — Darcia 的工具庫與 AI 作業制度

線上首頁：https://darciachen.github.io/pub/

## 這個 repo 放什麼
| 位置 | 內容 |
|---|---|
| `index.html` | 工具庫首頁。工具清單只登錄在檔內的 `ITEMS` 陣列（格式 `{type, name, file 或 url, date, desc, category}`） |
| 根目錄 `*.html`、`tools/` | 已上架的單檔 HTML 工具（工作、生活、音樂、遊戲） |
| `visit/` | 雲嘉南每日拜訪 app（可安裝的 PWA） |
| `lab/` | 試作區：試作品放這裡，滿意才登錄到首頁 |
| `claude/` | AI 作業制度：`CLAUDE.md` 是索引，`system-map.md` 是各系統位置總表 |
| `notebook-relay/` | 查手冊用的 NotebookLM 中繼站 |
| `digest/` | 社群內容消化工具的存檔範例 |

## 規則
- 公開 repo：不放通關語、金鑰、試算表 ID、內部資料。見 `claude/CLAUDE.md` 硬規則 6。
- 改既有檔前先 commit；部署成功以 push 後的 commit hash 為準。
- 新增或停用工具、系統時，同一次更新 `claude/system-map.md`。
