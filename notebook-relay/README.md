# notebook-relay

LINE 助理「查手冊」→ NotebookLM 的中繼站。只做搬運：收問題、交給 NotebookLM 指定筆記本、回傳答案。

- 跑在 Render 免費 Web Service（Root Directory 設 `notebook-relay`）
  - Build：`pip install -r requirements.txt`
  - Start：`uvicorn app:app --host 0.0.0.0 --port $PORT`
  - Health check path：`/health`
- 環境變數（只放 Render，不進 repo）：`RELAY_KEY`（隨機字串，LINE 助理呼叫時帶 `x-relay-key`）、`NOTEBOOKLM_MASTER_TOKEN_JSON`（**專用** Google 帳號的 master token）
- 用的是非官方套件 notebooklm-py；Google 官方 Gemini Notebook API 目前不能提問，等它支援就換掉這個中繼站
- LINE 助理端：sales-visit-system `linebot-gas` 分支 `gas/NotebookLM.js`；機器人每 10 分鐘打 `/health` 讓 Render 不休眠
- 端點：`GET /health`、`POST /notebooks`、`POST /ask {notebook, question, conversation?, fresh?}`
