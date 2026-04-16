---
name: knowledge-base-collector
description: Collect and organize a personal knowledge base from URLs (web/X/WeChat) and screenshots. Use when the user says they want to save an URL, ingest a link, archive content to KB, tag/classify notes, store screenshots, or search their saved knowledge in Telegram. Supports WeChat via a connected macOS node when cloud fetch is blocked.
---

## Summary

- Ingest: web URLs, X/Twitter links, WeChat Official Account links (mp.weixin.qq.com), and screenshots
- Store: writes to a shared KB folder with per-item `content.md` + `meta.json` and a global `index.jsonl`
- Organize: tag-first classification with richer tags (e.g. `#agent`, `#coding-agent`, `#claude-code`, `#mcp`, `#rag`, `#prompt-injection`, `#security`, `#pricing`, `#database`)
- WeChat: cloud fetch may be blocked; when a macOS node (e.g. Reed-Mac) is online, prefer node-side fetch to improve success rate; otherwise create a placeholder entry
- Search: designed to support Telegram Q&A / search flows on top of the index and content

把用户发来的链接/截图沉淀到共享知识库（KB），并做标签化整理。

## 默认 KB 位置
- KB Root（可改）：`/home/ubuntu/.openclaw/kb`
- 索引：`kb/20_Inbox/urls/index.jsonl`
- 每条内容目录：`kb/20_Inbox/urls/<YYYY-MM>/<item>/content.md + meta.json`

> 目标：**先入库不丢**，再迭代“摘要/标签/检索”。

## 你要做的事（按输入类型）

### 1) 普通网页 / X(Twitter) / 公众号 URL 入库
运行脚本：

```bash
python3 /home/ubuntu/.openclaw/skills/knowledge-base-collector/scripts/ingest_url.py "<URL>" --tags "#optional" --note "context"
```

行为：
- 自动识别来源（web/x/wechat）
- 优先用 `r.jina.ai` 抽取正文（无需登录）
- 公众号遇到风控会写占位条目：`status=blocked_verification` + tag `#needs-manual`
- 对同一 URL 做 key 去重（已存在则跳过）

#### WeChat 更高成功率（推荐路径）
当云端抓取命中“环境异常/验证”时：
- 如果有已连接的 macOS 节点（例如 `Reed-Mac`）且该节点能访问该文章，可用 `nodes.run` 在节点上执行抓取（requests+bs4），然后写入 KB。
- 注意：这条路径依赖节点在线与网络环境；无法承诺 100%。

### 2) 截图/图片入库（含 OCR 文本）
脚本：

```bash
python3 /home/ubuntu/.openclaw/skills/knowledge-base-collector/scripts/ingest_image.py /path/to/image.jpg \
  --text-file /path/to/ocr.txt \
  --title "..." --tags "#ai #product" --note "..."
```

说明：
- `ingest_image.py` 负责“落盘+索引”。OCR 可用：
  - 本机 tesseract（若安装了 `tesseract-ocr` + `chi_sim`）
  - 或用多模态 LLM 抽取文字后写入 `--text-file`

## Telegram 里直接问（检索）
推荐先用脚本（本机/服务器）：

```bash
python3 /home/ubuntu/.openclaw/skills/knowledge-base-collector/scripts/search_kb.py --q "claude code" --limit 10
python3 /home/ubuntu/.openclaw/skills/knowledge-base-collector/scripts/search_kb.py --tags "#claude-code #coding-agent" --limit 20
python3 /home/ubuntu/.openclaw/skills/knowledge-base-collector/scripts/search_kb.py --source wechat --since 7d --q "Elys"
```

## 公众号待补抓队列（占位条目）

```bash
python3 /home/ubuntu/.openclaw/skills/knowledge-base-collector/scripts/wechat_backlog.py --limit 30
```

## 周报/主题报告候选清单（给 LLM 写总结用）

```bash
python3 /home/ubuntu/.openclaw/skills/knowledge-base-collector/scripts/weekly_digest.py --days 7 --limit 30
```

## 重要注意事项（安全/隐私）
- 截图/网页可能包含 token/验证码/密钥：入库前应做脱敏（替换为 `REDACTED`）。
- 公众号抓取受风控影响：建议允许“占位入库”，后续再补全。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryanhong666",
  "slug": "knowledge-base-collector",
  "displayName": "Knowledge Base Collector",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1770966976041,
    "commit": "https://github.com/openclaw/skills/commit/fcaecf822fe7d593f2c705089829637ea9de9375"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770964183510,
      "commit": "https://github.com/openclaw/skills/commit/2d3bd64b70544bf123cf57586669f073535b9437"
    }
  ]
}
```

### scripts/ingest_image.py

```python
#!/usr/bin/env python3
"""KB ingest for screenshots/images (MVP)

This script *stores the image* into the shared KB and writes a content.md/meta.json/index.jsonl.

OCR/vision is intentionally NOT done inside the script (no dependencies). Instead:
- pass extracted text via --text-file (recommended), or
- leave it empty and mark status=needs_ocr.

Usage:
  python3 kb_ingest_image.py /path/to/image.png --text-file /path/to/extracted.txt --tags "#foo #bar" --note "..."

Env:
  KB_ROOT (optional): defaults to /home/ubuntu/.openclaw/kb
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import os
import re
import shutil
from typing import List, Optional

KB_DEFAULT = "/home/ubuntu/.openclaw/kb"
INDEX_REL = "20_Inbox/urls/index.jsonl"


def utc_now_iso() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha16_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()[:16]


def sha16(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]


def ensure_dir(p: str) -> None:
    os.makedirs(p, exist_ok=True)


def slugify(s: str, max_len: int = 80) -> str:
    s = (s or "").strip()
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff\-_.]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-._")
    return (s[:max_len] or "image")


def index_path(kb_root: str) -> str:
    return os.path.join(kb_root, INDEX_REL)


def infer_tags(text: str, base: List[str]) -> List[str]:
    from tagger import infer_tags_from_text

    return infer_tags_from_text(text or "", base_tags=base)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("image_path")
    ap.add_argument("--text-file", default="")
    ap.add_argument("--title", default="")
    ap.add_argument("--tags", default="", help='Extra tags, e.g. "#product #reading"')
    ap.add_argument("--note", default="")
    args = ap.parse_args()

    kb_root = os.environ.get("KB_ROOT", KB_DEFAULT)
    now = utc_now_iso()
    month = now[:7]

    img_path = os.path.abspath(args.image_path)
    if not os.path.exists(img_path):
        raise SystemExit(f"Image not found: {img_path}")

    with open(img_path, "rb") as f:
        blob = f.read()
    img_key = sha16_bytes(blob)

    extracted_text = ""
    if args.text_file:
        with open(args.text_file, "r", encoding="utf-8") as f:
            extracted_text = f.read().strip()

    title = args.title.strip() or "Screenshot"
    source = "image"

    base_tags = ["#source:image", "#type:screenshot"]
    extra_tags = [t for t in args.tags.split() if t.strip().startswith("#")]
    tags = infer_tags(extracted_text, base_tags + extra_tags)

    status = "ok" if extracted_text else "needs_ocr"
    key = sha16(f"image:{img_key}")

    dir_name = slugify(f"img-{key}-{title}", 80)
    entry_dir = os.path.join(kb_root, "20_Inbox", "urls", month, dir_name)
    ensure_dir(entry_dir)

    # copy image
    ext = os.path.splitext(img_path)[1].lower() or ".img"
    img_out = os.path.join(entry_dir, f"image{ext}")
    shutil.copyfile(img_path, img_out)

    note = args.note.strip() or None

    header = [
        f"# {title}",
        "",
        f"- Source: {source}",
        f"- Image: {os.path.basename(img_out)}",
        f"- IngestedAt: {now}",
        f"- Tags: {' '.join(tags)}",
        f"- Status: {status}",
        "",
    ]
    if note:
        header += ["## 备注", "", note, ""]

    body = extracted_text or "(未做 OCR：请提供 extracted text，或由上层 vision 先抽取再入库)"
    content = "\n".join(header) + "\n## OCR/提取文本\n\n" + body + "\n"

    meta = {
        "key": key,
        "imageKey": img_key,
        "title": title,
        "source": source,
        "createdAt": now,
        "tags": tags,
        "status": status,
        "imageFile": os.path.basename(img_out),
        "extractor": "external-vision" if extracted_text else "placeholder",
    }
    if note:
        meta["note"] = note

    with open(os.path.join(entry_dir, "content.md"), "w", encoding="utf-8") as f:
        f.write(content)
    with open(os.path.join(entry_dir, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    idx_path = index_path(kb_root)
    ensure_dir(os.path.dirname(idx_path))
    rec = {
        "key": key,
        "path": entry_dir,
        "title": title,
        "createdAt": now,
        "tags": tags,
        "status": status,
        "source": source,
    }
    with open(idx_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(entry_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/ingest_url.py

```python
#!/usr/bin/env python3
"""Unified KB ingest (MVP)

Goal: One entrypoint for URLs (X/WeChat/web) with tag-first storage into the shared OpenClaw KB.

What it does (MVP):
- Detects source by URL host:
  - x.com / twitter.com: fetch via r.jina.ai proxy (best success without login)
  - mp.weixin.qq.com: try direct fetch; if verification page -> create placeholder entry with status
  - other: web_fetch-like readability is not available in this offline script, so we use r.jina.ai as a generic fallback
- Writes per-item folder with content.md + meta.json
- Appends index.jsonl
- Basic de-dup by URL hash key (skips if key already exists in index)

Usage:
  python3 kb_ingest.py <url> [--tags "#a #b"] [--note "..."]

Env:
  KB_ROOT: defaults to /home/ubuntu/.openclaw/kb

Note: Images/screenshots are not handled in this script (needs OCR/vision tool). We'll add later.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import os
import re
import sys
from typing import Dict, List, Optional, Tuple

import requests

KB_DEFAULT = "/home/ubuntu/.openclaw/kb"
INDEX_REL = "20_Inbox/urls/index.jsonl"


def utc_now_iso() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha16(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]


def ensure_dir(p: str) -> None:
    os.makedirs(p, exist_ok=True)


def slugify(s: str, max_len: int = 80) -> str:
    s = (s or "").strip()
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff\-_.]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-._")
    return (s[:max_len] or "item")


def normalize_url(url: str) -> str:
    url = url.strip()
    url = url.replace("http://", "https://")
    # canonicalize twitter->x
    url = url.replace("https://twitter.com/", "https://x.com/")
    return url


def host_of(url: str) -> str:
    m = re.match(r"https?://([^/]+)/", url + "/")
    return (m.group(1).lower() if m else "")


def index_path(kb_root: str) -> str:
    return os.path.join(kb_root, INDEX_REL)


def index_has_key(idx_path: str, key: str) -> bool:
    if not os.path.exists(idx_path):
        return False
    try:
        with open(idx_path, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    obj = json.loads(line)
                    if obj.get("key") == key:
                        return True
                except Exception:
                    continue
    except Exception:
        return False
    return False


def fetch_r_jina(url: str, timeout: int = 40) -> str:
    # r.jina.ai returns a plain-text extracted representation.
    rurl = "https://r.jina.ai/" + url
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(rurl, headers=headers, timeout=timeout)
    r.raise_for_status()
    return r.text


def parse_jina_text(text: str) -> Tuple[Optional[str], str]:
    # Returns (title, bodyMarkdownOrText)
    title = None
    m = re.search(r"^Title:\s*(.*)$", text, flags=re.M)
    if m:
        title = m.group(1).strip()

    m2 = re.search(r"Markdown Content:\n(.*)\n<<<END_EXTERNAL_UNTRUSTED_CONTENT>>>", text, flags=re.S)
    if m2:
        body = m2.group(1).strip()
        return title, body

    # Fallback: keep full text
    return title, text.strip()


def infer_tags(url: str, title: str, body: str, base: List[str]) -> List[str]:
    # richer rule-based tagger
    from tagger import infer_tags_from_text

    text = f"{title}\n{body}\n{url}"
    return infer_tags_from_text(text, base_tags=base)


def write_kb_entry(
    kb_root: str,
    source: str,
    url: str,
    title: str,
    body_md: str,
    tags: List[str],
    status: str,
    extractor: str,
    note: Optional[str] = None,
) -> str:
    now = utc_now_iso()
    month = now[:7]
    key = sha16(url)

    dir_name = slugify(f"{source}-{key}-{title}".strip(), 80)
    entry_dir = os.path.join(kb_root, "20_Inbox", "urls", month, dir_name)
    ensure_dir(entry_dir)

    header = [
        f"# {title}",
        "",
        f"- Source: {source}",
        f"- URL: {url}",
        f"- IngestedAt: {now}",
        f"- Tags: {' '.join(tags)}",
        f"- Status: {status}",
        "",
    ]
    if note:
        header += ["## 备注", "", note.strip(), ""]

    content = "\n".join(header) + "\n## 内容\n\n" + (body_md.strip() or "(empty)") + "\n"

    meta = {
        "key": key,
        "url": url,
        "title": title,
        "source": source,
        "createdAt": now,
        "tags": tags,
        "status": status,
        "extractor": extractor,
    }
    if note:
        meta["note"] = note

    with open(os.path.join(entry_dir, "content.md"), "w", encoding="utf-8") as f:
        f.write(content)
    with open(os.path.join(entry_dir, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    idx_path = index_path(kb_root)
    ensure_dir(os.path.dirname(idx_path))
    rec = {
        "key": key,
        "path": entry_dir,
        "url": url,
        "title": title,
        "createdAt": now,
        "tags": tags,
        "status": status,
        "source": source,
    }
    with open(idx_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    return entry_dir


def ingest(url: str, kb_root: str, extra_tags: List[str], note: Optional[str]) -> Tuple[str, str]:
    url = normalize_url(url)
    host = host_of(url)
    key = sha16(url)

    idx = index_path(kb_root)
    if index_has_key(idx, key):
        return "SKIP", f"Already ingested (key={key})"

    if host in ("x.com", "www.x.com"):
        source = "x"
        base_tags = ["#source:x", "#type:tweet"]
        text = fetch_r_jina(url)
        title, body = parse_jina_text(text)
        title = title or "X post"
        tags = infer_tags(url, title, body, base_tags + extra_tags)
        out_dir = write_kb_entry(kb_root, source, url, title, body, tags, "ok", "r.jina.ai", note)
        return "OK", out_dir

    if host == "mp.weixin.qq.com":
        source = "wechat"
        base_tags = ["#source:wechat", "#type:article"]
        # Try r.jina.ai; if blocked, create placeholder.
        try:
            text = fetch_r_jina(url)
            if "环境异常" in text or "完成验证" in text:
                raise RuntimeError("wechat verification page")
            title, body = parse_jina_text(text)
            title = title or "WeChat article"
            tags = infer_tags(url, title, body, base_tags + extra_tags)
            out_dir = write_kb_entry(kb_root, source, url, title, body, tags, "ok", "r.jina.ai", note)
            return "OK", out_dir
        except Exception:
            title = "WeChat article (blocked)"
            body = "自动抓取失败：公众号页面需要验证。\n\n兜底：请提供截图或复制全文；或稍后通过本地浏览器 relay 抓取。"
            tags = base_tags + ["#needs-manual"] + extra_tags
            out_dir = write_kb_entry(kb_root, source, url, title, body, tags, "blocked_verification", "placeholder", note)
            return "BLOCKED", out_dir

    # generic web
    source = "web"
    base_tags = ["#source:web", "#type:page"]
    text = fetch_r_jina(url)
    title, body = parse_jina_text(text)
    title = title or "Web page"
    tags = infer_tags(url, title, body, base_tags + extra_tags)
    out_dir = write_kb_entry(kb_root, source, url, title, body, tags, "ok", "r.jina.ai", note)
    return "OK", out_dir


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--tags", default="", help='Extra tags, e.g. "#product #reading"')
    ap.add_argument("--note", default="", help="Optional note/context from you")
    args = ap.parse_args(argv[1:])

    kb_root = os.environ.get("KB_ROOT", KB_DEFAULT)
    extra_tags = [t for t in args.tags.split() if t.strip().startswith("#")]
    note = args.note.strip() or None

    status, msg = ingest(args.url, kb_root, extra_tags, note)
    print(status, msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
```

### scripts/search_kb.py

```python
#!/usr/bin/env python3
"""Search KB entries (index.jsonl + content.md).

Examples:
  python3 search_kb.py --q "claude code" 
  python3 search_kb.py --tags "#claude-code #coding-agent" --limit 20
  python3 search_kb.py --source x --since 30d --q "agent"

Notes:
- This is a lightweight grep-style search. For large KBs, upgrade to sqlite FTS.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

KB_DEFAULT = "/home/ubuntu/.openclaw/kb"
INDEX_REL = "20_Inbox/urls/index.jsonl"


def parse_since(s: str) -> Optional[dt.datetime]:
    s = (s or "").strip().lower()
    if not s:
        return None
    m = re.fullmatch(r"(\d+)([dhm])", s)
    if not m:
        return None
    n = int(m.group(1))
    unit = m.group(2)
    delta = {"m": dt.timedelta(minutes=n), "h": dt.timedelta(hours=n), "d": dt.timedelta(days=n)}[unit]
    return dt.datetime.now(dt.timezone.utc) - delta


def load_index(idx_path: Path) -> List[Dict[str, Any]]:
    if not idx_path.exists():
        return []
    out = []
    for line in idx_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not line.strip():
            continue
        try:
            out.append(json.loads(line))
        except Exception:
            continue
    # keep last record per key
    last: Dict[str, Dict[str, Any]] = {}
    order: List[str] = []
    for rec in out:
        k = rec.get("key")
        if not k:
            continue
        if k not in last:
            order.append(k)
        last[k] = rec
    return [last[k] for k in order]


def text_match(path: Path, pat: re.Pattern[str]) -> bool:
    try:
        if not path.exists():
            return False
        txt = path.read_text(encoding="utf-8", errors="ignore")
        return bool(pat.search(txt))
    except Exception:
        return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", default="", help="keyword/regex (case-insensitive)")
    ap.add_argument("--tags", default="", help='space-separated tags, e.g. "#ai #agent"')
    ap.add_argument("--source", default="", help="x|web|wechat|image")
    ap.add_argument("--since", default="", help="e.g. 7d / 24h / 30m")
    ap.add_argument("--limit", type=int, default=10)
    args = ap.parse_args()

    kb_root = Path(os.environ.get("KB_ROOT", KB_DEFAULT))
    idx = kb_root / INDEX_REL
    records = load_index(idx)

    q = args.q.strip()
    pat = re.compile(q, re.I) if q else None

    need_tags = [t for t in args.tags.split() if t.startswith("#")]
    need_source = args.source.strip().lower() or None
    since_dt = parse_since(args.since)

    hits: List[Tuple[Dict[str, Any], str]] = []

    for rec in records:
        if need_source and (rec.get("source") != need_source):
            continue
        if need_tags:
            tags = rec.get("tags") or []
            if any(t not in tags for t in need_tags):
                continue
        if since_dt:
            # createdAt is ISO; compare lexicographically is OK for Z times, but parse for safety
            created = rec.get("createdAt") or ""
            try:
                cd = dt.datetime.fromisoformat(created.replace("Z", "+00:00"))
                if cd < since_dt:
                    continue
            except Exception:
                pass

        if pat:
            title = rec.get("title") or ""
            url = rec.get("url") or ""
            if pat.search(title) or pat.search(url):
                hits.append((rec, "title/url"))
            else:
                p = rec.get("path")
                if p:
                    if text_match(Path(p) / "content.md", pat):
                        hits.append((rec, "content"))
        else:
            hits.append((rec, "filter"))

    # newest first
    hits.sort(key=lambda x: x[0].get("createdAt", ""), reverse=True)

    out = hits[: max(args.limit, 0)]
    print(f"count={len(out)}")
    for rec, why in out:
        print("---")
        print("title:", rec.get("title"))
        print("source:", rec.get("source"), "status:", rec.get("status"))
        print("tags:", " ".join((rec.get("tags") or [])[:20]))
        print("createdAt:", rec.get("createdAt"))
        print("path:", rec.get("path"))
        print("url:", rec.get("url"))
        print("matched:", why)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/tagger.py

```python
#!/usr/bin/env python3
"""Tagger: richer tag inference for knowledge-base-collector.

Design goals:
- Keep tags hashtag-style (e.g. #ai #agent #claude-code).
- Add more specific tags while keeping the set small and stable.
- Deterministic & rule-based (no model calls).

Notes:
- This is intentionally heuristic. Users can always override via --tags.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, List, Pattern, Sequence, Tuple


@dataclass(frozen=True)
class Rule:
    tag: str
    patterns: Sequence[Pattern[str]]


def _re(s: str) -> Pattern[str]:
    return re.compile(s, re.I)


# Stable tag vocabulary (extend cautiously).
RULES: List[Rule] = [
    # AI / LLM
    Rule("#ai", [_re(r"\b(llm|gpt|transformer|diffusion|prompt)\b"), _re(r"\bopenai\b"), _re(r"\banthropic\b"), _re(r"\bclaude\b"), _re(r"\bgemini\b"), _re(r"\bdeepseek\b"), _re(r"大模型|模型能力|多模态")]),
    Rule("#agent", [_re(r"\bagent\b"), _re(r"\bautonomous\b"), _re(r"代理(?!\w)")]),
    Rule("#coding-agent", [_re(r"claude\s*code"), _re(r"codex"), _re(r"cursor"), _re(r"aider"), _re(r"copilot"), _re(r"\bide\b"), _re(r"代码代理|编程代理")]),
    Rule("#rag", [_re(r"\brag\b"), _re(r"retrieval"), _re(r"向量|embedding|向量检索")]),
    Rule("#mcp", [_re(r"\bmcp\b"), _re(r"model\s*context\s*protocol"), _re(r"上下文协议")]),
    Rule("#prompt-injection", [_re(r"prompt\s*injection"), _re(r"提示注入")]),
    Rule("#security", [_re(r"\bsecurity\b"), _re(r"\bvuln"), _re(r"\bcve\b"), _re(r"风控|安全|攻击|注入")]),

    # Infra / Eng
    Rule("#engineering", [_re(r"kubernetes|\bk8s\b"), _re(r"docker"), _re(r"terraform"), _re(r"postgres|mysql|redis"), _re(r"latency|throughput|benchmark|perf"), _re(r"工程|性能|压测")]),
    Rule("#database", [_re(r"postgres|mysql|sqlite|mongo"), _re(r"数据库")]),
    Rule("#devtools", [_re(r"devtools|chrome\s*devtools"), _re(r"cli\b"), _re(r"命令行")]),

    # Product / Business
    Rule("#product", [_re(r"产品|pmf|用户|体验|to\s*c|toc|to\s*b|tob")]),
    Rule("#pricing", [_re(r"pricing|定价|订阅|付费|价格")]),
    Rule("#growth", [_re(r"增长|留存|转化|获客|activation|retention|conversion")]),
    Rule("#startup", [_re(r"startup|融资|估值|vc|创始人|创业")]),

    # Social / Content
    Rule("#social", [_re(r"社交|social")]),
    Rule("#content", [_re(r"内容|写作|newsletter|blog|文章")]),

    # Markets
    Rule("#trading", [_re(r"\bbtc\b|\beth\b|\bsol\b"), _re(r"pnl|portfolio|options|funding|liquidation"), _re(r"交易|仓位|回撤|止损")]),
]

# Entity-like tags (kept short and stable)
ENTITY_RULES: List[Tuple[str, Pattern[str]]] = [
    ("#claude-code", _re(r"claude\s*code")),
    ("#openclaw", _re(r"openclaw")),
    ("#chatgpt", _re(r"chatgpt")),
]


def detect_language_tags(text: str) -> List[str]:
    # crude but useful
    has_zh = bool(re.search(r"[\u4e00-\u9fff]", text))
    has_en = bool(re.search(r"[A-Za-z]", text))
    out = []
    if has_zh:
        out.append("#lang:zh")
    if has_en:
        out.append("#lang:en")
    return out


def infer_tags_from_text(text: str, base_tags: Iterable[str] = ()) -> List[str]:
    text = text or ""
    low = text.lower()

    tags: List[str] = []
    tags.extend([t for t in base_tags if t])

    # language tags
    tags.extend(detect_language_tags(text))

    # rules
    for rule in RULES:
        if any(p.search(low) for p in rule.patterns):
            tags.append(rule.tag)

    # entities
    for tag, pat in ENTITY_RULES:
        if pat.search(low):
            tags.append(tag)

    # de-dup while preserving order
    out: List[str] = []
    for t in tags:
        if t and t not in out:
            out.append(t)

    # keep tag set bounded (source/type should appear first in base_tags)
    MAX_TAGS = 14
    if len(out) > MAX_TAGS:
        out = out[:MAX_TAGS]

    return out
```

### scripts/wechat_backlog.py

```python
#!/usr/bin/env python3
"""List WeChat items that are blocked and need refetch.

Find entries from index.jsonl where:
- source == 'wechat'
- status == 'blocked_verification'
- tag includes '#needs-manual'

Outputs a concise list for Telegram.

Usage:
  python3 wechat_backlog.py --limit 30
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Dict, List

KB_DEFAULT = "/home/ubuntu/.openclaw/kb"
INDEX_REL = "20_Inbox/urls/index.jsonl"


def load_index(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except Exception:
            continue
    # keep last record per key
    last: Dict[str, Dict[str, Any]] = {}
    order: List[str] = []
    for rec in out:
        k = rec.get("key")
        if not k:
            continue
        if k not in last:
            order.append(k)
        last[k] = rec
    return [last[k] for k in order]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=30)
    args = ap.parse_args()

    kb_root = Path(os.environ.get("KB_ROOT", KB_DEFAULT))
    idx = kb_root / INDEX_REL
    recs = load_index(idx)

    blocked = []
    for r in recs:
        if r.get("source") != "wechat":
            continue
        if r.get("status") != "blocked_verification":
            continue
        tags = r.get("tags") or []
        if "#needs-manual" not in tags:
            continue
        blocked.append(r)

    # newest first
    blocked.sort(key=lambda x: x.get("createdAt", ""), reverse=True)
    blocked = blocked[: max(0, args.limit)]

    print(f"count={len(blocked)}")
    for r in blocked:
        print("---")
        print("title:", r.get("title"))
        print("createdAt:", r.get("createdAt"))
        print("path:", r.get("path"))
        print("url:", r.get("url"))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/weekly_digest.py

```python
#!/usr/bin/env python3
"""Prepare a weekly digest from KB entries (last N days).

This script DOES NOT call an LLM. It selects and structures candidates so an agent
(or you) can quickly write a weekly summary.

Outputs:
- counts by source
- top tags
- top entries (newest / best-tagged)

Usage:
  python3 weekly_digest.py --days 7 --limit 30
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

KB_DEFAULT = "/home/ubuntu/.openclaw/kb"
INDEX_REL = "20_Inbox/urls/index.jsonl"


def parse_iso(s: str) -> dt.datetime | None:
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception:
        return None


def load_index(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not line.strip():
            continue
        try:
            out.append(json.loads(line))
        except Exception:
            continue
    # keep last record per key
    last: Dict[str, Dict[str, Any]] = {}
    order: List[str] = []
    for rec in out:
        k = rec.get("key")
        if not k:
            continue
        if k not in last:
            order.append(k)
        last[k] = rec
    return [last[k] for k in order]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--limit", type=int, default=30)
    args = ap.parse_args()

    kb_root = Path(os.environ.get("KB_ROOT", KB_DEFAULT))
    idx = kb_root / INDEX_REL
    recs = load_index(idx)

    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.days)

    items: List[Dict[str, Any]] = []
    for r in recs:
        created = parse_iso(r.get("createdAt") or "")
        if created and created >= cutoff:
            items.append(r)

    items.sort(key=lambda x: x.get("createdAt", ""), reverse=True)

    by_source = Counter([r.get("source") or "unknown" for r in items])

    # tag stats
    tag_counter = Counter()
    for r in items:
        for t in (r.get("tags") or []):
            if t.startswith("#source:") or t.startswith("#type:") or t.startswith("#lang:"):
                continue
            tag_counter[t] += 1

    print(f"window={args.days}d count={len(items)}")
    print("\n[sources]")
    for k, v in by_source.most_common():
        print(f"- {k}: {v}")

    print("\n[top_tags]")
    for t, c in tag_counter.most_common(20):
        print(f"- {t}: {c}")

    print("\n[entries]")
    for r in items[: max(0, args.limit)]:
        title = r.get("title") or "(untitled)"
        url = r.get("url")
        tags = " ".join((r.get("tags") or [])[:12])
        print("---")
        print("title:", title)
        print("createdAt:", r.get("createdAt"))
        print("source:", r.get("source"), "status:", r.get("status"))
        print("tags:", tags)
        print("path:", r.get("path"))
        if url:
            print("url:", url)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

