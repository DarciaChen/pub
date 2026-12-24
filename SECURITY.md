# SECURITY.md — pub 的威脅模型

pub 是**公開 repo**，也是公開網站。任何人都能看到每個檔案和整個 git 歷史。

## 會被看到的東西
- 所有 HTML 原始碼（含前端「密碼」：前端密碼只能擋路人，原始碼一看就知道，不算保護）
- 所有 commit 歷史：刪掉檔案不會讓舊版本消失

## 永遠不放進這個 repo
- 權杖、金鑰、通關語（GitHub、Gemini、NVIDIA、Cloudflare、LINE、Claude）
- Apps Script 部署網址（已知例外：開發系統呼叫拜訪系統 API 的網址，記在 scripts/verify.py 的例外清單）
- 公司內部資料：價格表、客戶名單、業績、試算表 ID
- 個人資料：住址、電話、帳號、家庭與財務資訊

## 放哪裡
- 金鑰：Apps Script 指令碼屬性、金鑰保管箱、GitHub Secrets、本機私檔
- 公司資料：私有 repo（DarciaChen/sales-visit-system）或 Google 試算表

## 已知風險（2026-12-24）
- 曾經放過、後來移除的內容仍留在 git 歷史；清除要改寫歷史，屬不可逆操作，要 Darcia 決定。
- Firebase 網頁金鑰出現在連線遊戲裡，這是 Firebase 的公開設計，安全靠 Firebase 規則；規則要另外確認有限制寫入。

## 檢查方式
push 前跑 `python3 scripts/verify.py`，它會擋下常見的權杖與部署網址。
