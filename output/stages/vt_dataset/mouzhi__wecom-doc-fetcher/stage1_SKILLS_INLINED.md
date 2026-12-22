# wecom-doc-fetcher

Use this skill when the user wants to save any page from the WeChat Work (企业微信) developer documentation site (`developer.work.weixin.qq.com/document/path/*`) as a clean Markdown file in their Obsidian vault.

## Files in this skill

```
wecom-doc-fetcher/
├── SKILL.md          # this file
└── wx_doc_fetch.py   # the fetch & convert script
```

---

## Setup (one-time)

Run these once before using the skill:

```bash
pip install requests playwright
playwright install chromium
```

> `playwright install chromium` downloads a ~150 MB headless Chromium binary. This is required for automatic `doc_id` detection.

Python 3.8+ is required.

---

## Usage

Place `wx_doc_fetch.py` anywhere convenient (e.g. your vault's scripts folder), then run:

```bash
# Basic: auto-detect doc_id, print to stdout
python wx_doc_fetch.py <URL>

# Save to file
python wx_doc_fetch.py <URL> output.md

# Skip Playwright, supply doc_id manually
python wx_doc_fetch.py <URL> output.md --doc-id <integer>

# Override cookies at runtime
python wx_doc_fetch.py <URL> output.md --cookies "wwapidoc.sid=xxx; ..."
```

### Example

```bash
python wx_doc_fetch.py https://developer.work.weixin.qq.com/document/path/94677 发送消息.md
# [info] path_id=94677  doc_id=31152
# [done] 已写入：发送消息.md
```

---

## How It Works

The WeChat Work docs site is a Vue SPA — the visible content is **not in the initial HTML**. It is loaded at runtime via a private POST API:

```
POST https://developer.work.weixin.qq.com/docFetch/fetchCnt?lang=zh_CN&ajax=1&f=json
Body: doc_id=<integer>   (application/x-www-form-urlencoded)
```

The response includes `data.content_md` — the page content as a Markdown string. The script fetches this field, cleans it, and writes the result.

### Why not WebFetch / defuddle?

The page renders client-side. `WebFetch` and `defuddle` only see the pre-JS HTML skeleton — no content. Scraping `innerText` via browser tools works but produces a very large accessibility tree with poor formatting. The `content_md` API field is the cleanest, most token-efficient source.

### URL path ID ≠ doc_id

The number in the browser URL (e.g. `94677`) is a routing slug — **not** the `doc_id` the API needs. The actual `doc_id` (e.g. `31152`) is determined at runtime by loading the page with Playwright and intercepting the `fetchCnt` XHR request.

---

## Manual doc_id Fallback

If Playwright is unavailable or times out:

1. Open the target URL in Chrome
2. DevTools → **Network** tab → filter by `fetchCnt`
3. Click the request → **Payload** tab
4. Read the `doc_id` value
5. Pass it with `--doc-id`:

```bash
python wx_doc_fetch.py https://developer.work.weixin.qq.com/document/path/94677 发送消息.md --doc-id 31152
```

---

## Cookie Configuration

The `fetchCnt` API requires an authenticated session. Playwright's headless browser obtains session cookies automatically when loading the page — **no manual cookie setup needed for normal use**.

If you see `errCode: -30001` in the output, the session is rejected. Fix:

1. Open the site in Chrome while logged in
2. DevTools → Network → any `fetchCnt` request → **Copy as cURL**
3. Find the `-b '...'` cookie string in the copied command
4. Either paste it into `COOKIES_RAW` at the top of `wx_doc_fetch.py`, or pass it via `--cookies "..."`

Key cookies and their lifetimes:

| Cookie | Purpose | Lifetime |
|--------|---------|---------|
| `wwapidoc.sid` | Session identifier | ~24 hours |
| `wwapidoc.token_wt` | JWT auth token | ~30 minutes |

---

## API Reference

| Item | Detail |
|------|--------|
| Endpoint | `POST /docFetch/fetchCnt?lang=zh_CN&ajax=1&f=json&random=<rand>` |
| Body | `doc_id=<integer>` (form-urlencoded) |
| Auth | Session cookies |
| Key response field | `data.content_md` |
| Other response fields | `data.content_html`, `data.content_html_v2`, `data.content_txt`, `data.title`, `data.time` |

---

## content_md Cleaning Rules

The `content_md` field is mostly valid CommonMark but has site-specific issues. The `clean_md()` function in `wx_doc_fetch.py` handles all of them:

| # | Problem | Raw example | After cleaning |
|---|---------|-------------|----------------|
| 1 | `[TOC]` marker at top | `[TOC]\n# 概述` | `# 概述` |
| 2 | Heading missing space after `#` | `##接口定义` | `## 接口定义` |
| 3 | Internal numeric anchor links | `[接收事件](#12977)` | `接收事件` |
| 3 | Anchors with sub-path | `[开启API](#31106/如何开启API)` | `开启API` |
| 4 | HTML line breaks inside table cells | `说明</br>补充` | `说明 补充` |
| 5 | `<b>` bold tags | `<b>注意</b>` | `**注意**` |
| 6 | `<code>` inline tags | `<code>open_kfid</code>` | `` `open_kfid` `` |
| 7 | `<font>` color tags | `<font color="red">警告</font>` | `警告` |
| 8 | `!!#rrggbb text!!` site-specific highlight | `!!#ff0000 重要!!` | `重要` |
| 9 | Leading spaces before table rows | `··\| 参数 \|` | `\| 参数 \|` |
| 10 | No blank line before table (Obsidian won't render) | `文字\n\| col \|` | `文字\n\n\| col \|` |
| 11 | Excess blank lines | 3+ `\n` in a row | 2 `\n` max |

### Rule 10 — critical regex note

The blank-line-before-table rule must match on **lines that don't start with `|`**, not just on the trailing character of the previous line:

```python
# CORRECT — matches on start of line, avoids breaking table rows apart
re.sub(r"^([^|\n][^\n]*)\n(\|)", r"\1\n\n\2", content, flags=re.MULTILINE)

# WRONG — table rows end with "| " (trailing space), so last char is space,
#          causing blank lines to be inserted between every table row
re.sub(r"([^\n])\n(\|)", r"\1\n\n\2", content)
```

## [Additional Markdown]

### README.md

# wecom-doc-to-md
一个可以把企业微信API文档URL一键转换成本地markdown的skills


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mouzhi",
  "slug": "wecom-doc-fetcher",
  "displayName": "WeChat Work Doc Fetcher",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771757404828,
    "commit": "https://github.com/openclaw/skills/commit/dbbd6fe7a3903376e9d125a2710eb592d10785a7"
  },
  "history": []
}
```

### wx_doc_fetch.py

```python
#!/usr/bin/env python3
"""
企业微信开发者文档 → Markdown 转换工具

用法:
    python wx_doc_fetch.py <URL> [输出文件]
    python wx_doc_fetch.py https://developer.work.weixin.qq.com/document/path/94670 output.md

依赖:
    pip install requests playwright
    playwright install chromium  # 首次使用

Cookie 配置:
    在浏览器 DevTools → Network → 任意请求 → Copy as cURL
    把 -b '...' 里的 cookie 字符串粘贴到下方 COOKIES_RAW
    （仅在 playwright 自动提取 doc_id 失败时作为备用）
"""

import re
import sys
import json
import random
import argparse
import requests
from pathlib import Path

# ── 配置：粘贴浏览器 Cookie（从 DevTools → Copy as cURL 获取）─────────────────
COOKIES_RAW = """
wwrtx.i18n_lan=zh; ww_lang=cn,zh; wwapidoc.sid=YOUR_SID_HERE
"""
# ─────────────────────────────────────────────────────────────────────────────

BASE = "https://developer.work.weixin.qq.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Origin": BASE,
    "Referer": BASE + "/",
}


def parse_cookies(raw: str) -> dict:
    cookies = {}
    for part in raw.strip().split(";"):
        part = part.strip()
        if "=" in part:
            k, v = part.split("=", 1)
            cookies[k.strip()] = v.strip()
    return cookies


def get_doc_id_via_playwright(path_id: str) -> str:
    """用 Playwright 加载页面，拦截 fetchCnt 请求，从 POST body 提取 doc_id"""
    from playwright.sync_api import sync_playwright

    url = f"{BASE}/document/path/{path_id}"
    doc_id = None

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        def on_request(request):
            nonlocal doc_id
            if "fetchCnt" in request.url and request.method == "POST":
                body = request.post_data or ""
                m = re.search(r"doc_id=(\d+)", body)
                if m:
                    doc_id = m.group(1)

        page.on("request", on_request)
        page.goto(url, wait_until="networkidle", timeout=20000)
        browser.close()

    if doc_id:
        return doc_id
    raise ValueError(
        f"Playwright 未能从页面请求中提取 doc_id，请用 --doc-id 手动指定\n"
        f"方法：浏览器 DevTools → Network → fetchCnt 请求 → Payload → doc_id 的值"
    )


def get_doc_id(path_id: str, session: requests.Session) -> str:
    """提取 doc_id：优先用 Playwright 拦截请求，失败则回退到静态 HTML 解析"""
    # 方法1：Playwright 拦截（最可靠）
    try:
        return get_doc_id_via_playwright(path_id)
    except Exception as e:
        print(f"[warn] Playwright 提取失败（{e}），尝试静态解析…", file=sys.stderr)

    # 方法2：静态 HTML 正则（备用）
    url = f"{BASE}/document/path/{path_id}"
    r = session.get(url, timeout=15)
    r.raise_for_status()
    for pattern in [
        r'"doc_id"\s*:\s*(\d+)',
        r"doc_id[\"'\s:=]+(\d+)",
        r"docId[\"'\s:=]+(\d+)",
    ]:
        m = re.search(pattern, r.text)
        if m:
            return m.group(1)

    raise ValueError(
        f"无法自动提取 doc_id，请用 --doc-id 手动指定\n"
        f"方法：浏览器 DevTools → Network → fetchCnt 请求 → Payload → doc_id 的值"
    )


def fetch_doc(doc_id: str, session: requests.Session) -> dict:
    """调用 fetchCnt API"""
    url = f"{BASE}/docFetch/fetchCnt?lang=zh_CN&ajax=1&f=json&random={random.randint(100000, 999999)}"
    r = session.post(
        url,
        data={"doc_id": doc_id},
        headers={**HEADERS, "Content-Type": "application/x-www-form-urlencoded"},
        timeout=15,
    )
    r.raise_for_status()
    body = r.json()

    # 响应结构可能是 {"data": {...}} 或 {"result": {...}}
    return body.get("data") or body.get("result") or body


def clean_md(content: str, source_url: str = "") -> str:
    """清理 content_md，使其符合标准 Obsidian Markdown"""

    # 1. 移除 [TOC]
    content = re.sub(r"^\[TOC\]\s*\n?", "", content)

    # 2. 修复 ##标题 缺空格 → ## 标题
    content = re.sub(r"^(#{1,6})([^\s#\n])", r"\1 \2", content, flags=re.MULTILINE)

    # 3. 移除页内锚点链接 [text](#12977) 或 [text](#12977/子标题) → text
    content = re.sub(r"\[([^\]]+)\]\(#\d+[^)]*\)", r"\1", content)

    # 4. HTML 换行 → 空格（表格内常见）
    content = re.sub(r"</?br\s*/?>", " ", content, flags=re.IGNORECASE)

    # 5. <b>text</b> → **text**
    content = re.sub(r"<b>(.*?)</b>", r"**\1**", content, flags=re.DOTALL)

    # 6. <code>text</code> → `text`
    content = re.sub(r"<code>(.*?)</code>", r"`\1`", content)

    # 7. <font color="...">text</font> → text（去掉颜色标签，保留内容）
    content = re.sub(r"<font[^>]*>(.*?)</font>", r"\1", content, flags=re.DOTALL)

    # 8. !!#rrggbb text!! → text（企业微信自定义颜色语法，去掉标记保留内容）
    content = re.sub(r"!!#[0-9a-fA-F]{6}\s+(.*?)!!", r"\1", content)

    # 9. 去掉表格行的前导空格（Obsidian 不渲染缩进的表格）
    content = re.sub(r"^[ \t]+([\|])", r"\1", content, flags=re.MULTILINE)

    # 9b. 表格前确保有空行（紧跟在文字后的表格 Obsidian 不渲染）
    # 匹配"不以 | 开头的行"后面紧跟"以 | 开头的行"，在两者之间插入空行
    content = re.sub(r"^([^|\n][^\n]*)\n(\|)", r"\1\n\n\2", content, flags=re.MULTILINE)

    # 10. 多余空行压缩（超过 2 个连续空行 → 1 个）
    content = re.sub(r"\n{3,}", "\n\n", content)

    # 10. 添加来源注释
    header = f"> 来源：{source_url}\n\n" if source_url else ""

    return header + content.strip() + "\n"


def main():
    parser = argparse.ArgumentParser(description="企业微信文档转 Markdown")
    parser.add_argument("url", help="文档 URL，如 .../document/path/94670")
    parser.add_argument("output", nargs="?", help="输出 .md 文件路径（不填则打印到 stdout）")
    parser.add_argument("--doc-id", help="手动指定 doc_id（跳过页面解析）")
    parser.add_argument("--cookies", help="Cookie 字符串（覆盖脚本内 COOKIES_RAW）")
    args = parser.parse_args()

    # 从 URL 提取 path_id
    m = re.search(r"/path/(\d+)", args.url)
    if not m:
        print("错误：URL 格式不正确，应包含 /path/<数字>", file=sys.stderr)
        sys.exit(1)
    path_id = m.group(1)

    # 构建 session
    session = requests.Session()
    session.headers.update(HEADERS)
    session.cookies.update(parse_cookies(args.cookies or COOKIES_RAW))

    # 获取 doc_id
    try:
        doc_id = args.doc_id or get_doc_id(path_id, session)
    except ValueError as e:
        print(f"错误：{e}", file=sys.stderr)
        sys.exit(1)
    print(f"[info] path_id={path_id}  doc_id={doc_id}", file=sys.stderr)

    # 拉取文档
    data = fetch_doc(doc_id, session)
    content_md = data.get("content_md", "")
    if not content_md:
        print(f"错误：未获取到 content_md\n响应片段：{json.dumps(data)[:300]}", file=sys.stderr)
        sys.exit(1)

    # 清理
    result = clean_md(content_md, source_url=args.url)

    # 输出
    if args.output:
        Path(args.output).write_text(result, encoding="utf-8")
        print(f"[done] 已写入：{args.output}", file=sys.stderr)
    else:
        print(result)


if __name__ == "__main__":
    main()
```

