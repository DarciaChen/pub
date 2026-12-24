#!/usr/bin/env python3
"""pub 工具庫自我檢查（push 前跑）：python3 scripts/verify.py
檢查四件事，任何一項失敗就以非 0 結束：
1. index.html 的 ITEMS 是合法 JSON，file 指到的檔案都存在
2. 每個 HTML 的內嵌 <script> 都過得了 node --check（語法）
3. 公開 repo 不該出現的字串（權杖、Apps Script 部署網址、Claude 金鑰等）
4. claude/CLAUDE.md 不超過 150 行（制度規定）
需要：Python 3、Node.js。
"""
import glob, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors, warns = [], []

# 1. ITEMS
s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
m = re.search(r'ITEMS\s*=\s*(\[.*?\n\s*\]);', s, re.S)
if not m:
    errors.append('index.html 找不到 ITEMS 陣列')
else:
    try:
        items = json.loads(m.group(1))
        for it in items:
            for k in ('type', 'name', 'date', 'desc'):
                if k not in it: errors.append(f'ITEMS「{it.get("name","?")}」缺欄位 {k}')
            f = it.get('file')
            if f and not os.path.exists(os.path.join(ROOT, f)):
                errors.append(f'ITEMS「{it["name"]}」的檔案不存在：{f}')
        print(f'ITEMS：{len(items)} 筆')
    except json.JSONDecodeError as e:
        errors.append(f'ITEMS 不是合法 JSON：{e}')

# 2. 內嵌 script 語法
tmp = tempfile.mkdtemp()
html_files = [f for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True) if '/.git/' not in f]
for f in sorted(html_files):
    t = open(f, encoding='utf-8', errors='replace').read()
    for i, (attrs, body) in enumerate(re.findall(r'<script(?![^>]*\bsrc=)([^>]*)>(.*?)</script>', t, re.S)):
        if re.search(r'json|text/babel|x-', attrs): continue
        p = os.path.join(tmp, f'b{i}.' + ('mjs' if 'module' in attrs else 'js'))
        open(p, 'w', encoding='utf-8').write(body)
        r = subprocess.run(['node', '--check', p], capture_output=True, text=True)
        if r.returncode:
            lines = r.stderr.strip().splitlines() or ['?']
            last = next((l for l in lines if 'Error' in l), lines[-1])
            errors.append(f'{os.path.relpath(f, ROOT)} 第 {i+1} 段 script 語法錯：{last[:120]}')
print(f'HTML：{len(html_files)} 個已檢查語法')

# 3. 機密字串
SECRET = [
    (r'ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}', 'GitHub 權杖'),
    (r'sk-ant-[A-Za-z0-9_-]{10,}', 'Claude 金鑰'),
    (r'AQ\.Ab[A-Za-z0-9_-]{10,}', 'Gemini 新制金鑰'),
    (r'nvapi-[A-Za-z0-9_-]{10,}', 'NVIDIA 金鑰'),
    (r'script\.google\.com/macros/s/[A-Za-z0-9_-]{20,}', 'Apps Script 部署網址'),
]
ALLOW_ENDPOINT = {'tools/prospect-leadgen-v3.html'}  # 功能上必須呼叫拜訪系統 API，已知例外
for f in glob.glob(os.path.join(ROOT, '**', '*'), recursive=True):
    if '/.git/' in f or not os.path.isfile(f) or f.endswith(('.png', '.jpg', '.jpeg', '.ico')): continue
    rel = os.path.relpath(f, ROOT)
    try: t = open(f, encoding='utf-8', errors='ignore').read()
    except Exception: continue
    for pat, name in SECRET:
        if re.search(pat, t):
            if name == 'Apps Script 部署網址' and rel in ALLOW_ENDPOINT:
                warns.append(f'{rel}：含 {name}（已知例外）')
            else:
                errors.append(f'{rel}：疑似含 {name}，公開 repo 不能放')
    if re.search(r'AIza[0-9A-Za-z_-]{30,}', t):
        warns.append(f'{rel}：含 AIza 開頭金鑰（Firebase 網頁金鑰是公開設計；若是 Gemini 金鑰要移除）')

# 4. CLAUDE.md 行數
n = sum(1 for _ in open(os.path.join(ROOT, 'claude', 'CLAUDE.md'), encoding='utf-8'))
if n > 150: errors.append(f'claude/CLAUDE.md {n} 行，超過 150 行上限')

for w in warns: print('注意：' + w)
for e in errors: print('錯誤：' + e)
print('結果：' + ('全部通過' if not errors else f'{len(errors)} 個錯誤'))
sys.exit(1 if errors else 0)
