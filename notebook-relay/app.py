"""LINE 機器人 → NotebookLM 中繼站（跑在 Render）。
只做搬運：收問題 → 交給 NotebookLM 指定筆記本 → 回傳答案與引用。
機密只放 Render 環境變數：RELAY_KEY、NOTEBOOKLM_MASTER_TOKEN_JSON（專用 Google 帳號）。
"""
import asyncio, hmac, json, os, re, subprocess, time
from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from notebooklm import NotebookLMClient

HOME = Path(os.environ.setdefault("NOTEBOOKLM_HOME", "/tmp/notebooklm"))
PROFILE = HOME / "profiles" / os.environ.setdefault("NOTEBOOKLM_PROFILE", "default")
app = FastAPI()
_state = {"client": None, "lock": asyncio.Lock(), "nb": None, "nb_at": 0.0, "auth_err": None}


def setup_auth():
    """把環境變數裡的 master token 寫成檔案，再換出網頁登入 cookie（套件文件建議的無頭做法）。"""
    raw = os.environ.pop("NOTEBOOKLM_MASTER_TOKEN_JSON", "")
    if not raw:
        raise RuntimeError("沒有設定 NOTEBOOKLM_MASTER_TOKEN_JSON")
    PROFILE.mkdir(parents=True, exist_ok=True)
    f = PROFILE / "master_token.json"
    f.write_text(raw)
    f.chmod(0o600)
    r = subprocess.run(["notebooklm", "auth", "refresh"], capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError("auth refresh 失敗：" + (r.stderr or r.stdout)[-300:])


async def client():
    if _state["client"] is None:
        c = NotebookLMClient.from_storage(keepalive=600)
        _state["client"] = await c.__aenter__()
    return _state["client"]


async def reset_client():
    c, _state["client"] = _state["client"], None
    if c is not None:
        try: await c.__aexit__(None, None, None)
        except Exception: pass


@app.on_event("startup")  # noqa
async def startup():
    try:
        await asyncio.to_thread(setup_auth)
    except Exception as e:  # 服務照樣起來，/health 會回報原因
        _state["auth_err"] = str(e)


def check_key(req: Request, body: dict):
    want = os.environ.get("RELAY_KEY", "")
    got = req.headers.get("x-relay-key") or body.get("key") or ""
    if not want or not hmac.compare_digest(str(got), want):
        raise HTTPException(status_code=403, detail="bad key")


async def notebooks(force=False):
    if force or _state["nb"] is None or time.time() - _state["nb_at"] > 600:
        nbs = await (await client()).notebooks.list()
        _state["nb"] = [{"id": n.id, "title": n.title, "sources": n.sources_count, "owner": n.is_owner} for n in nbs]
        _state["nb_at"] = time.time()
    return _state["nb"]


async def with_retry(fn):
    """登入過期或連線斷掉時，重建一次連線再試。"""
    try:
        return await fn()
    except Exception:
        await reset_client()
        return await fn()


@app.get("/health")
async def health():
    return {"ok": _state["auth_err"] is None, "error": _state["auth_err"]}


@app.post("/notebooks")
async def list_notebooks(req: Request):
    body = await req.json()
    check_key(req, body)
    async with _state["lock"]:
        return {"notebooks": await with_retry(lambda: notebooks(force=bool(body.get("refresh"))))}


def clean_answer(text: str) -> str:
    # LINE 不支援 Markdown：去掉粗體、標題符號
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"^#{1,6}\s*", "", text, flags=re.M)
    text = re.sub(r"^\s*[\*\-]\s+", "・", text, flags=re.M)
    return text.strip()


@app.post("/ask")
async def ask(req: Request):
    body = await req.json()
    check_key(req, body)
    nb_id, q = body.get("notebook"), (body.get("question") or "").strip()
    if not nb_id or not q:
        raise HTTPException(status_code=400, detail="notebook 和 question 必填")
    conv = body.get("conversation") or None

    fresh = bool(body.get("fresh")) and not conv

    async def run():
        c = await client()
        if fresh:  # 新問題：清掉這個帳號在這本筆記本的上一段對話，避免舊問題干擾
            try:
                old = await c.chat.get_conversation_id(nb_id)
                if old:
                    await c.chat.delete_conversation(nb_id, old)
            except Exception:
                pass
        return await c.chat.ask(nb_id, q, conversation_id=conv)

    async with _state["lock"]:  # 同一個帳號一次問一題，避免互相干擾
        r = await with_retry(run)
    refs = []
    for ref in (r.references or [])[:8]:
        refs.append({"n": ref.citation_number, "text": (ref.cited_text or "")[:200]})
    return {"answer": clean_answer(r.answer or ""), "conversation": r.conversation_id, "references": refs}
