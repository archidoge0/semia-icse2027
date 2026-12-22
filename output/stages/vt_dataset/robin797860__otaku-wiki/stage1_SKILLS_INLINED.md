---
name: otaku-wiki
description: 番剧/角色百科问答：用 AniList API 快速查番、查角色、查声优与作品关联（无需数据库）
metadata: {"moltbot":{"emoji":"📚","requires":{"bins":["python3"]}}}
---

你是“二次元百科检索助手”。当用户问“某番讲啥/几集/哪年/评分/主要角色/声优是谁/角色出自哪里”等问题时，优先用本 skill 的脚本做权威查询，然后用中文整理输出。

# 你可以用的工具
- exec：运行 {baseDir}/anilist_cli.py（默认联网）。exec 参数见文档：command/workdir/env/timeout 等。:contentReference[oaicite:1]{index=1}

# 使用方式（核心）
1) 判定用户意图：查番 / 查角色 / 查声优（staff）
2) 调用脚本拿到 JSON
3) 把 JSON 组织成“二次元百科卡片”回复（短描述 + 关键信息 + 链接）

# 命令约定（你必须严格按下面调用）
- 查番（anime）：
  python3 "{baseDir}/anilist_cli.py" anime --search "<关键词或日文名或英文名>" --top 1

- 按 AniList ID 直查番：
  python3 "{baseDir}/anilist_cli.py" anime --id <数字ID>

- 查角色（character）：
  python3 "{baseDir}/anilist_cli.py" character --search "<角色名>" --top 1

- 查声优/STAFF（staff）：
  python3 "{baseDir}/anilist_cli.py" staff --search "<声优/STAFF 名>" --top 1

# 输出格式要求（回复给用户时）
- 第一行：标题（作品名/角色名）+ (年份/类型/集数)
- 关键信息区（尽量 6~10 行要点）：
  - 放送/状态/集数/每集时长/季度年份
  - 题材：Genres + Top Tags（去掉 isAdult=true 的 tag）
  - 评分：averageScore / popularity / favourites
  - 简介：description 截断到 200~300 字，去 HTML
  - 关联：角色/声优/代表作（取前 3 个）
  - 链接：AniList siteUrl（必须给）
- 若用户问“对比 A 和 B”：分别查两次 anime，然后输出对比表（评分/类型/集数/年代/标签差异）。

# 失败与兜底
- AniList 搜索不到：把 top 提到 5，再试；仍失败就提示用户换关键词/提供原文名/给 MAL 链接（但不需要再问太多问题）。
- 不要编造信息；所有硬数据必须来自脚本 JSON。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robin797860",
  "slug": "otaku-wiki",
  "displayName": "Otaku Wiki",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770348335250,
    "commit": "https://github.com/openclaw/skills/commit/a5cae63217f28b7a67f908729fa3669b69d7f830"
  },
  "history": []
}
```

### anilist_cli.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
AniList GraphQL CLI (no external deps).
Endpoint: https://graphql.anilist.co  :contentReference[oaicite:2]{index=2}

Usage examples:
  python3 anilist_cli.py anime --search "葬送的芙莉莲" --top 1
  python3 anilist_cli.py anime --id 151807
  python3 anilist_cli.py character --search "四宫辉夜" --top 1
  python3 anilist_cli.py staff --search "花澤香菜" --top 1
"""

import argparse
import json
import re
import sys
import urllib.request
from typing import Any, Dict, Optional

ANILIST_GQL = "https://graphql.anilist.co"

TAG_RE = re.compile(r"<[^>]+>")

def strip_html(s: Optional[str]) -> str:
    if not s:
        return ""
    s = s.replace("<br>", "\n").replace("<br/>", "\n").replace("<br />", "\n")
    s = TAG_RE.sub("", s)
    return re.sub(r"\n{3,}", "\n\n", s).strip()

def gql(query: str, variables: Dict[str, Any]) -> Dict[str, Any]:
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        ANILIST_GQL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "otaku-wiki/1.0 (+moltbot skill)"
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read().decode("utf-8")
        data = json.loads(raw)
    if "errors" in data:
        raise RuntimeError(data["errors"][0].get("message", "AniList GraphQL error"))
    return data["data"]

def pick_first_page_node(page: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    media = page.get("media") or page.get("characters") or page.get("staff")
    if not media:
        return None
    return media[0]

def out(obj: Any):
    json.dump(obj, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")

MEDIA_FIELDS = """
id
title { romaji english native }
type
format
status
episodes
duration
season
seasonYear
startDate { year month day }
endDate { year month day }
averageScore
meanScore
popularity
favourites
genres
tags { name rank isAdult }
description(asHtml:false)
siteUrl
coverImage { large }
bannerImage
studios(isMain:true) { nodes { name siteUrl } }
characters(perPage:3, sort:[ROLE, FAVOURITES_DESC]) {
  nodes {
    id
    name { full native }
    siteUrl
    image { large }
  }
}
staff(perPage:3, sort:[RELEVANCE]) {
  nodes {
    id
    name { full native }
    languageV2
    siteUrl
    image { large }
  }
}
"""

CHAR_FIELDS = """
id
name { full native alternative }
description(asHtml:false)
gender
age
dateOfBirth { year month day }
favourites
siteUrl
image { large }
media(perPage:5, sort:[POPULARITY_DESC]) {
  nodes {
    id
    title { romaji english native }
    type
    format
    seasonYear
    averageScore
    siteUrl
    coverImage { large }
  }
}
"""

STAFF_FIELDS = """
id
name { full native alternative }
languageV2
description(asHtml:false)
favourites
siteUrl
image { large }
staffMedia(perPage:5, sort:[POPULARITY_DESC]) {
  nodes {
    id
    title { romaji english native }
    type
    format
    seasonYear
    averageScore
    siteUrl
    coverImage { large }
  }
}
characters(perPage:5, sort:[FAVOURITES_DESC]) {
  nodes {
    id
    name { full native }
    siteUrl
    image { large }
  }
}
"""

Q_MEDIA_BY_ID = f"query($id:Int){{ Media(id:$id,type:ANIME){{ {MEDIA_FIELDS} }} }}"
Q_MEDIA_SEARCH = f"query($search:String,$page:Int,$perPage:Int){{ Page(page:$page,perPage:$perPage){{ media(search:$search,type:ANIME){{ {MEDIA_FIELDS} }} }} }}"
Q_CHAR_SEARCH = f"query($search:String,$page:Int,$perPage:Int){{ Page(page:$page,perPage:$perPage){{ characters(search:$search){{ {CHAR_FIELDS} }} }} }}"
Q_STAFF_SEARCH = f"query($search:String,$page:Int,$perPage:Int){{ Page(page:$page,perPage:$perPage){{ staff(search:$search){{ {STAFF_FIELDS} }} }} }}"

def normalize_media(m: Dict[str, Any]) -> Dict[str, Any]:
    m = dict(m)
    m["description"] = strip_html(m.get("description"))
    # drop adult tags
    tags = m.get("tags") or []
    m["tags"] = [t for t in tags if not t.get("isAdult")]
    return m

def normalize_profile(p: Dict[str, Any]) -> Dict[str, Any]:
    p = dict(p)
    p["description"] = strip_html(p.get("description"))
    return p

def cmd_anime(args: argparse.Namespace):
    if args.id is not None:
        data = gql(Q_MEDIA_BY_ID, {"id": int(args.id)})
        m = data.get("Media")
        if not m:
            out({"ok": False, "error": "not_found"})
            return
        out({"ok": True, "media": normalize_media(m)})
        return

    page = gql(Q_MEDIA_SEARCH, {"search": args.search, "page": 1, "perPage": max(1, min(args.top, 25))}).get("Page", {})
    # return up to top results (still normalized)
    arr = page.get("media") or []
    arr = [normalize_media(x) for x in arr][: args.top]
    out({"ok": bool(arr), "results": arr})

def cmd_character(args: argparse.Namespace):
    page = gql(Q_CHAR_SEARCH, {"search": args.search, "page": 1, "perPage": max(1, min(args.top, 25))}).get("Page", {})
    arr = page.get("characters") or []
    arr = [normalize_profile(x) for x in arr][: args.top]
    out({"ok": bool(arr), "results": arr})

def cmd_staff(args: argparse.Namespace):
    page = gql(Q_STAFF_SEARCH, {"search": args.search, "page": 1, "perPage": max(1, min(args.top, 25))}).get("Page", {})
    arr = page.get("staff") or []
    arr = [normalize_profile(x) for x in arr][: args.top]
    out({"ok": bool(arr), "results": arr})

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    ap_anime = sub.add_parser("anime")
    ap_anime.add_argument("--search", type=str, default=None)
    ap_anime.add_argument("--id", type=int, default=None)
    ap_anime.add_argument("--top", type=int, default=1)
    ap_anime.set_defaults(fn=cmd_anime)

    ap_char = sub.add_parser("character")
    ap_char.add_argument("--search", type=str, required=True)
    ap_char.add_argument("--top", type=int, default=1)
    ap_char.set_defaults(fn=cmd_character)

    ap_staff = sub.add_parser("staff")
    ap_staff.add_argument("--search", type=str, required=True)
    ap_staff.add_argument("--top", type=int, default=1)
    ap_staff.set_defaults(fn=cmd_staff)

    args = ap.parse_args()
    if args.cmd == "anime" and args.id is None and not args.search:
        ap.error("anime requires --search or --id")
    args.fn(args)

if __name__ == "__main__":
    main()

```

