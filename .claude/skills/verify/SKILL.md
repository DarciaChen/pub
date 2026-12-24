---
name: verify
description: 改完 pub 工具庫（任何 HTML、index.html 的 ITEMS、claude/ 制度檔）準備 commit 或 push 前使用。跑自我檢查、看部署結果，失敗就自己修到通過再交付。
---

# pub 工具庫驗證流程

1. 在 repo 根目錄跑 `python3 scripts/verify.py`。
   - 結果是「全部通過」才繼續；有「錯誤」就先修，修完再跑一次。
   - 「注意」不擋 push，但要看一眼：AIza 開頭若不是 Firebase 網頁金鑰就要移除。
2. 改到的工具，用一組真實輸入在瀏覽器實際操作一次（judgment-rubrics A 節第 1 點）。
3. commit 訊息寫清楚「為什麼改」。push 後記下 commit hash。
4. 確認 GitHub Pages 部署成功：`gh api 'repos/DarciaChen/pub/actions/runs?per_page=1' --jq '.workflow_runs[0]|[.head_sha,.status,.conclusion]'`，head_sha 是剛剛的 commit、conclusion 是 success 才算完成。不要用打開網頁判斷（有快取）。
5. 交付訊息照硬規則 5：做了什麼、怎麼驗證（附 commit hash 與部署結果）、剩什麼沒做。
