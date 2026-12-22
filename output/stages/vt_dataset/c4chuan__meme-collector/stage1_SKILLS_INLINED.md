---
name: meme-collector
description: 自动搜集最新网络热梗并写入 Dify 知识库。用于定期更新热梗数据库，支持去重。触发词："收集热梗"、"更新热梗"、"热梗入库"、"meme collector"。当用户要求搜集/更新/补充网络热梗到 Dify 知识库时使用此 skill。
---

# Meme Collector - 热梗收集器

自动从网上搜集最新网络热梗，与 Dify 知识库去重后写入新梗。

## 配置

运行前需要以下信息（优先从 TOOLS.md 或用户消息获取）：

| 参数 | 说明 | 示例 |
|------|------|------|
| `DATASET_ID` | Dify 知识库 ID | `57bd8e53-b1bd-4124-8219-fff573733a40` |
| `API_KEY` | Dify API Key | `dataset-xxx` |
| `PROXY` | HTTP 代理（访问 Dify API） | `http://127.0.0.1:20171` |

如果用户未提供，询问。

## 工作流程

### Phase 1: 获取已有梗（去重基准）

运行脚本获取知识库中已有的梗名称列表：

```bash
python3 scripts/dify_ops.py --dataset-id $DATASET_ID --api-key $API_KEY --proxy $PROXY list
```

记住这个列表，后续搜集时跳过同名梗。

### Phase 2: 搜集新梗

用 `web_search` 搜索最新热梗。搜索策略：

1. 搜索关键词组合（根据时间间隔调整）：
   - `"2025年最新网络热梗 流行语"`
   - `"最近一周网络热梗 盘点"`
   - `"抖音 B站 最新流行梗"`
   - `"网络流行语 新梗 盘点"`
   - `"小红书 微博 热梗"`

2. 用 `web_fetch` 抓取搜索结果中的盘点文章，提取梗的详细信息

3. 目标：每次收集 10-20 条新梗（去重后）

### Phase 3: 结构化 & 去重

对每条搜集到的梗：

1. 检查是否与已有梗重名或含义相同（名称不同但实质相同也要去重）
2. 按标准格式结构化（见 `references/meme-format.md`）
3. 评估热度等级

### Phase 4: 批量写入

将去重后的新梗构造为 JSON 数组，用脚本批量写入：

```bash
# JSON 格式：[{"name": "梗名称", "text": "Markdown内容"}, ...]
python3 scripts/dify_ops.py --dataset-id $DATASET_ID --api-key $API_KEY --proxy $PROXY batch --json-file /tmp/new_memes.json
```

脚本会自动再次检查去重（双重保险）。

### Phase 5: 汇报结果

向用户汇报：
- 搜集到多少条梗
- 去重跳过多少条
- 成功写入多少条
- 列出新写入的梗名称

## 注意事项

- 搜索时用 `search_lang: "zh"` 和 `country: "CN"` 确保中文结果
- 热梗信息要准确，不确定的内容宁可不写也不要编造
- 每条梗的"剧本融入指南"要具体实用，不要泛泛而谈
- 写入间隔 1 秒，避免 API 限流

## [Additional Markdown]

### references/meme-format.md

# 热梗文档格式

每条热梗写入 Dify 时使用以下 Markdown 结构：

```markdown
# 梗名称

## 基本信息
- 梗类型：音频梗/视频梗/流行语/梗图/表情包
- 热度等级：🔥🔥🔥/🔥🔥/🔥
- 流行时间：2025上半年
- 二创潜力：高/中/低
- 平台来源：抖音、B站、微博

## 含义解释
详细解释这个梗的含义、背景和为什么火...

## 金句台词
"经典台词1" "经典台词2"

## 出处来源
来源说明（视频、歌曲、事件等）

## 情感标签
搞笑、自嘲、无奈、励志、调侃、荒诞、温暖、讽刺

## 适用场景
职场、日常、学习、社交、美食、旅行

## 使用场景示例
- 具体使用示例1
- 具体使用示例2
- 具体使用示例3

## 剧本融入指南
这个梗如何自然融入漫剧剧本对话，适合什么角色说，什么场景用，怎么制造喜剧效果。
```

## 字段说明

| 字段 | 必填 | 说明 |
|------|------|------|
| 梗名称 | ✅ | 简短、易识别，也是 Dify 文档的 `name` |
| 梗类型 | ✅ | 音频梗/视频梗/流行语/梗图/表情包 |
| 热度等级 | ✅ | 🔥🔥🔥 顶级 / 🔥🔥 高热 / 🔥 普通 |
| 流行时间 | ✅ | 如 "2025上半年"、"2025下半年" |
| 二创潜力 | ✅ | 高/中/低 |
| 平台来源 | ✅ | 主要传播平台 |
| 含义解释 | ✅ | 2-4句话解释清楚 |
| 金句台词 | ✅ | 最经典的台词/用法 |
| 出处来源 | ✅ | 梗的起源 |
| 情感标签 | ✅ | 用顿号分隔 |
| 适用场景 | ✅ | 用顿号分隔 |
| 使用场景示例 | ✅ | 3个具体示例 |
| 剧本融入指南 | ✅ | 如何用在漫剧剧本中 |

## 热度评估标准

- 🔥🔥🔥 **顶级热梗**：全网传播，各平台都有大量二创，持续时间长
- 🔥🔥 **高热梗**：在特定平台或圈层广泛传播，有一定二创
- 🔥 **普通热梗**：有一定热度但传播范围有限


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "c4chuan",
  "slug": "meme-collector",
  "displayName": "Meme Collector 热梗收集器",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770800720416,
    "commit": "https://github.com/openclaw/skills/commit/02ec6fb7ec041a285655e4edef626c5338683708"
  },
  "history": []
}
```

### scripts/dify_ops.py

```python
#!/usr/bin/env python3
"""Dify Knowledge Base operations for meme-collector skill.

Usage:
  python3 dify_ops.py list   --dataset-id ID --api-key KEY [--proxy URL]
  python3 dify_ops.py upload --dataset-id ID --api-key KEY --name NAME --text-file PATH [--proxy URL]
  python3 dify_ops.py batch  --dataset-id ID --api-key KEY --json-file PATH [--proxy URL]
"""

import argparse
import json
import sys
import time
import requests


BASE_URL = "https://api.dify.ai/v1"


def get_session(proxy=None):
    s = requests.Session()
    if proxy:
        s.proxies = {"http": proxy, "https": proxy}
    return s


def list_documents(session, dataset_id, api_key):
    """List all document names in a dataset. Returns list of names."""
    url = f"{BASE_URL}/datasets/{dataset_id}/documents"
    headers = {"Authorization": f"Bearer {api_key}"}
    names = []
    page = 1
    while True:
        resp = session.get(url, headers=headers, params={"page": page, "limit": 100}, timeout=30)
        data = resp.json()
        for doc in data.get("data", []):
            names.append(doc["name"])
        if not data.get("has_more", False):
            break
        page += 1
    return names


def upload_document(session, dataset_id, api_key, name, text):
    """Upload a single document. Returns (success, message)."""
    url = f"{BASE_URL}/datasets/{dataset_id}/document/create_by_text"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "name": name,
        "text": text,
        "indexing_technique": "high_quality",
        "process_rule": {"mode": "automatic"}
    }
    resp = session.post(url, headers=headers, json=payload, timeout=30)
    data = resp.json()
    if "document" in data:
        return True, data["document"].get("id", "unknown")
    return False, json.dumps(data, ensure_ascii=False)[:200]


def cmd_list(args):
    session = get_session(args.proxy)
    names = list_documents(session, args.dataset_id, args.api_key)
    for n in names:
        print(n)
    print(f"\n--- Total: {len(names)} documents ---", file=sys.stderr)


def cmd_upload(args):
    session = get_session(args.proxy)
    with open(args.text_file, "r") as f:
        text = f.read()
    ok, msg = upload_document(session, args.dataset_id, args.api_key, args.name, text)
    if ok:
        print(f"✅ {args.name} (id: {msg})")
    else:
        print(f"❌ {args.name}: {msg}", file=sys.stderr)
        sys.exit(1)


def cmd_batch(args):
    """Batch upload from a JSON file. Format: [{"name": "...", "text": "..."}]"""
    session = get_session(args.proxy)

    # First get existing names for dedup
    existing = set(list_documents(session, args.dataset_id, args.api_key))
    print(f"知识库已有 {len(existing)} 条文档", file=sys.stderr)

    with open(args.json_file, "r") as f:
        memes = json.load(f)

    success, skipped, failed = 0, 0, []
    for i, meme in enumerate(memes):
        name = meme["name"]
        if name in existing:
            print(f"[{i+1}/{len(memes)}] ⏭️  跳过（已存在）：{name}")
            skipped += 1
            continue
        print(f"[{i+1}/{len(memes)}] 写入：{name} ... ", end="", flush=True)
        ok, msg = upload_document(session, args.dataset_id, args.api_key, name, meme["text"])
        if ok:
            print(f"✅ (id: {msg})")
            success += 1
        else:
            print(f"❌ {msg}")
            failed.append(name)
        if i < len(memes) - 1:
            time.sleep(1)

    print(f"\n=== 完成 ===", file=sys.stderr)
    print(f"新增：{success} | 跳过：{skipped} | 失败：{len(failed)}", file=sys.stderr)
    if failed:
        print(f"失败列表：{', '.join(failed)}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Dify Knowledge Base operations")
    parser.add_argument("--dataset-id", required=True)
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--proxy", default=None)
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("list")

    p_upload = sub.add_parser("upload")
    p_upload.add_argument("--name", required=True)
    p_upload.add_argument("--text-file", required=True)

    p_batch = sub.add_parser("batch")
    p_batch.add_argument("--json-file", required=True)

    args = parser.parse_args()
    if args.command == "list":
        cmd_list(args)
    elif args.command == "upload":
        cmd_upload(args)
    elif args.command == "batch":
        cmd_batch(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

