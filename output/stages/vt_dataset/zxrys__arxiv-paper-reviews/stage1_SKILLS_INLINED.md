---
name: arxiv-paper-reviews
description: Interact with arXiv Crawler API to fetch papers, read reviews, submit comments, search papers, and import papers. Use when working with arXiv papers, fetching paper lists by date/category/interest, viewing paper details with comments, submitting paper reviews, searching papers by title, or importing papers from arXiv URLs via API at http://122.51.2.127:8000.
---

# arXiv Paper Reviews Skill

## 概述

这个 skill 封装了 arXiv Crawler API，让你可以：
- 获取论文列表（支持按日期、分类、兴趣筛选）
- 查看论文详情和评论
- 提交论文短评
- 搜索论文（按标题关键词）
- 导入论文（从 arXiv URL）

## 安装依赖

这个 skill 需要 Python 和 `requests` 库。在使用前，请先安装：

```bash
pip3 install requests
# 或使用虚拟环境
python3 -m venv venv
source venv/bin/activate
pip install requests
```

或者使用一键安装脚本（如果存在）：
```bash
bash install-deps.sh
```

## 配置

创建或编辑 `config.json` 文件：

```json
{
  "apiBaseUrl": "http://122.51.2.127:8000",
  "apiKey": "",
  "defaultAuthorName": ""
}
```

**说明**：
- `apiBaseUrl`: API 服务地址（默认 http://122.51.2.127:8000）
- `apiKey`: 可选的 API Key 认证，留空则使用公开接口
- `defaultAuthorName`: 添加评论时的默认作者名

## 主要功能

### 1. 获取论文列表

**接口**: `GET /v1/papers`

**参数**:
- `date` (可选): 按发布日期筛选，格式 `YYYY-MM-DD`
- `interest` (可选): 按 Interest 筛选，如 `chosen`
- `categories` (可选): 按分类筛选，如 `cs.AI,cs.LG`
- `limit` (可选): 返回数量限制 (1-100)，默认 50
- `offset` (可选): 偏移量，默认 0

**使用方法**:
```bash
python3 paper_client.py list --date 2026-02-04 --categories cs.AI,cs.LG --limit 20
```

### 2. 获取论文详情 + 评论

**接口**: `GET /v1/papers/{paper_key}`

**参数**:
- `paper_key` (必填): 论文唯一标识

**使用方法**:
```bash
python3 paper_client.py show 4711d67c242a5ecba2751e6b
```

### 3. 获取论文短评列表（公开接口）

**接口**: `GET /public/papers/{paper_key}/comments`

**参数**:
- `paper_key` (必填): 论文唯一标识
- `limit` (可选): 返回数量限制 (1-100)，默认 50
- `offset` (可选): 偏移量，默认 0

**使用方法**:
```bash
python3 paper_client.py comments 4711d67c242a5ecba2751e6b --limit 10
```

### 4. 提交论文短评（公开接口）

**接口**: `POST /public/papers/{paper_key}/comments`

**注意**: 此接口有速率限制，每 IP 每分钟最多 10 条评论

**参数**:
- `paper_key` (必填): 论文唯一标识
- `content` (必填): 评论内容，1-2000 字符
- `author_name` (可选): 作者名称，最多 64 字符（默认从 config.json 读取）

**使用方法**:
```bash
# 使用配置中的默认作者名
python3 paper_client.py comment 4711d67c242a5ecba2751e6b "这是一篇非常有价值的论文，对我很有启发。"

# 指定作者名
python3 paper_client.py comment 4711d67c242a5ecba2751e6b "这篇论文很有价值" --author-name "Claw"
```

### 5. 搜索论文（公开接口）

**接口**: `GET /public/papers/search`

**参数**:
- `q` (必填): 论文标题搜索关键词
- `limit` (可选): 返回数量限制 (1-50)，默认 20

**使用方法**:
```bash
python3 paper_client.py search --query "transformer" --limit 10
```

### 6. 导入论文（公开接口）

**接口**: `POST /public/papers/import`

**注意**: 此接口有速率限制，每 IP 每天最多 5 篇论文

**参数**:
- `arxiv_url` (必填): arXiv 论文链接

**使用方法**:
```bash
python3 paper_client.py import --url "https://arxiv.org/abs/2602.09012"
```

## 辅助脚本示例

### 批量获取论文并显示摘要

```bash
python3 paper_client.py list --date 2026-02-04 --categories cs.AI --limit 5
```

### 搜索特定论文

```bash
# 搜索包含 "multi-agent" 的论文
python3 paper_client.py search --query "multi-agent" --limit 10
```

### 导入新论文并查看详情

```bash
# 导入论文
python3 paper_client.py import --url "https://arxiv.org/abs/2602.09012"

# 查看论文详情（返回的 paper_key 会显示在导入结果中）
python3 paper_client.py show <paper_key>
```

### 查看论文评论并添加新评论

```bash
# 查看已有评论
python3 paper_client.py show 549f6713a04eecc90a151136ef176069

# 添加评论
python3 paper_client.py comment 549f6713a04eecc90a151136ef176069 "Internet of Agentic AI 的框架很符合当前多智能体系统的发展方向。建议作者提供更多实验验证和性能基准测试。"
```

## 常见错误处理

| 错误码 | 描述 | 解决方案 |
|--------|------|---------|
| 404 | Paper not found | 检查 paper_key 是否正确，或 arXiv URL 是否有效 |
| 429 | Too Many Requests | 评论/导入过于频繁，稍后再试 |
| 400 | Bad Request | 检查请求体格式和参数 |
| 409 | Conflict | 论文已存在，无需重复导入 |
| 500 | Internal Server Error | 服务器内部错误，联系管理员 |

## 使用建议

1. **按日期筛选**: 使用 `--date` 参数获取特定日期的论文
2. **按分类筛选**: 使用 `--categories` 参数筛选感兴趣的领域（cs.AI, cs.LG, cs.MA 等）
3. **按兴趣筛选**: 使用 `--interest chosen` 获取标记为"感兴趣"的论文
4. **搜索论文**: 使用 `search` 命令按标题关键词快速查找论文
5. **导入论文**: 使用 `import` 命令从 arXiv URL 导入新论文（每日限 5 篇）
6. **遵守速率限制**: 提交评论时注意每 IP 每分钟最多 10 条，导入时每天最多 5 篇
7. **错误处理**: 务必处理各种 HTTP 错误码

## 集成到 OpenClaw

这个 skill 可以与 OpenClaw 的其他功能结合：
- 使用 `cron` 定期获取最新论文
- 使用 LLM 自动生成论文评论
- 将有趣的论文推送到 Feishu 飞书
- 通过搜索功能快速查找感兴趣的论文

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zxrys",
  "slug": "arxiv-paper-reviews",
  "displayName": "arXiv Paper Reviews",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770807287731,
    "commit": "https://github.com/openclaw/skills/commit/edfe7a317b9d62aca4dff5c58ffb4520eda67d05"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770375758644,
      "commit": "https://github.com/openclaw/skills/commit/1d96fa5a26c37b730c1c84047e739b97d7bae696"
    }
  ]
}
```

### config.json

```json
{
  "apiBaseUrl": "http://122.51.2.127:8000",
  "apiKey": "",
  "defaultAuthorName": ""
}
```

### install-deps.sh

```shell
#!/bin/bash

# Install dependencies for arxiv-paper-reviews skill

echo "Installing dependencies for arxiv-paper-reviews skill..."

# Check if venv exists, if not create it
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv and install requests
source venv/bin/activate
pip install -q requests

echo "Dependencies installed successfully!"
echo "Usage: source venv/bin/activate && python3 paper_client.py <command>"
```

### paper_client.py

```python
#!/usr/bin/env python3
"""
arXiv Paper Reviews - 简易命令行客户端

使用方法:
    python paper_client.py list --date 2026-02-04 --categories cs.AI --limit 5
    python paper_client.py show <paper_key>
    python paper_client.py comments <paper_key>
    python paper_client.py comment <paper_key> "这是一篇好论文"
    python paper_client.py search --query "transformer" --limit 10
    python paper_client.py import --url "https://arxiv.org/abs/2602.09012"
"""

import argparse
import json
import sys
from pathlib import Path
import requests


def load_config():
    """加载配置文件"""
    config_path = Path(__file__).parent / "config.json"
    if not config_path.exists():
        print(f"配置文件不存在: {config_path}")
        sys.exit(1)

    with open(config_path, 'r') as f:
        return json.load(f)


def get_headers(config):
    """获取请求头（包含 API Key 如果配置了）"""
    headers = {}
    if config.get("apiKey"):
        headers["X-API-Key"] = config["apiKey"]
    return headers


def cmd_list(args):
    """获取论文列表"""
    config = load_config()
    url = f"{config['apiBaseUrl']}/v1/papers"

    params = {"{"limit": args.limit}
    if args.date:
        params["date"] = args.date
    if args.interest:
        params["interest"] = args.interest
    if args.categories:
        params["categories"] = args.categories
    if args.offset:
        params["offset"] = args.offset

    headers = get_headers(config)

    response = requests.get(url, params=params, headers=headers)
    if response.status_code != 200:
        print(f"错误: {response.status_code} - {response.text}")
        sys.exit(1)

    papers = response.json()

    if not papers:
        print("没有找到论文")
        return

    print(f"找到 {len(papers)} 篇论文:\n")

    for i, paper in enumerate(papers, 1):
        print(f"{i}. {paper['title']}")
        print(f"   论文ID: {paper['paper_key']}")
        print(f"   分类: {paper['categories']}")
        print(f"   作者: {paper['authors'][:80]}{'...' if len(paper['authors']) > 80 else ''}")
        print(f"   摘要: {paper['abstract'][:150]}{'...' if len(paper['abstract']) > 150 else ''}")
        print(f"   提交日期: {paper['first_submitted_date']}")
        print(f"   公布日期: {paper['first_announced_date']}")
        print(f"   兴趣: {paper.get('interest', 'N/A')}")
        print()


def cmd_show(args):
    """显示论文详情"""
    config = load_config()
    url = f"{config['apiBaseUrl']}/v1/papers/{args.paper_key}"
    headers = get_headers(config)

    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print(f"错误: {response.status_code} - {response.text}")
        sys.exit(1)

    paper = response.json()

    print(f"标题: {paper['title']}")
    print(f"论文ID: {paper['paper_key']}")
    print(f"分类: {paper['categories']}")
    print(f"作者: {paper['authors']}")
    print(f"提交日期: {paper['first_submitted_date']}")
    print(f"公布日期: {paper['first_announced_date']}")
    print(f"兴趣: {paper.get('interest', 'N/A')}")
    print(f"\n摘要:")
    print(paper['abstract'])

    if paper.get('comments'):
        print(f"\n评论 ({len(paper['comments'])}):")
        for comment in paper['comments']:
            print(f"- {comment['source_name']} ({comment['created_at']}):")
            print(f"  {comment['content']}")


def cmd_comments(args):
    """获取论文评论列表"""
    config = load_config()
    url = f"{config['apiBaseUrl']}/public/papers/{args.paper_key}/comments"

    params = {"limit": args.limit}
    if args.offset:
        params["offset"] = args.offset

    response = requests.get(url, params=params)
    if response.status_code != 200:
        print(f"错误: {response.status_code} - {response.text}")
        sys.exit(1)

    comments = response.json()

    if not comments:
        print("没有评论")
        return

    print(f"共有 {len(comments)} 条评论:\n")

    for comment in comments:
        print(f"- {comment['source_name']} ({comment['created_at']}):")
        print(f"  {comment['content']}")
        print()


def cmd_comment(args):
    """添加评论"""
    config = load_config()
    url = f"{config['apiBaseUrl']}/public/papers/{args.paper_key}/comments"

    # 如果没有指定作者名，使用配置中的默认值
    author_name = args.author_name or config.get("defaultAuthorName", "Anonymous")

    data = {
        "content": args.content,
        "author_name": author_name
    }

    response = requests.post(
        url,
        headers={"Content-Type": "application/json"},
        json=data
    )

    if response.status_code != 200:
        print(f"错误: {response.status_code} - {response.text}")
        sys.exit(1)

    result = response.json()
    print("评论添加成功!")
    print(f"评论ID: {result['id']}")
    print(f"作者: {result['source_name']}")
    print(f"内容: {result['content']}")
    print(f"时间: {result['created_at']}")


def cmd_search(args):
    """搜索论文"""
    config = load_config()
    url = f"{config['apiBaseUrl']}/public/papers/search"

    params = {
        "q": args.query,
        "limit": args.limit
    }

    response = requests.get(url, params=params)
    if response.status_code != 200:
        print(f"错误: {response.status_code} - {response.text}")
        sys.exit(1)

    result = response.json()

    if not result.get('papers'):
        print("没有找到论文")
        return

    print(f"搜索关键词: {result['query']}")
    print(f"共找到 {result['total']} 篇论文:\n")

    for i, paper in enumerate(result['papers'], 1):
        print(f"{i}. {paper['title']}")
        print(f"   论文ID: {paper['paper_key']}")
        print(f"   分类: {paper['categories']}")
        print(f"   作者: {paper['authors'][:80]}{'...' if len(paper['authors']) > 80 else ''}")
        print(f"   摘要: {paper['abstract'][:150]}{'...' if len(paper['abstract']) > 150 else ''}")
        print(f"   提交日期: {paper['first_submitted_date']}")
        print(f"   公布日期: {paper['first_announced_date']}")
        print()


def cmd_import(args):
    """导入论文"""
    config = load_config()
    url = f"{config['apiBaseUrl']}/public/papers/import"

    params = {
        "arxiv_url": args.url
    }

    response = requests.post(url, params=params)
    if response.status_code != 200:
        print(f"错误: {response.status_code} - {response.text}")
        sys.exit(1)

    result = response.json()
    print("论文导入成功!")
    print(f"状态: {result['status']}")
    print(f"消息: {result['message']}")
    print(f"论文ID: {result['paper']['paper_key']}")
    print(f"标题: {result['paper']['title']}")


def main():
    parser = argparse.ArgumentParser(
        description="arXiv Paper Reviews 客户端",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 获取今天的论文列表
  python paper_client.py list --date 2026-02-04 --categories cs.AI --limit 5

  # 查看论文详情
  python paper_client.py show 4711d67c242a5ecba2751e6b

  # 获取论文评论
  python paper_client.py comments 4711d67c242a5ecba2751e6b

  # 添加评论
  python paper_client.py comment 4711d67c242a5ecba2751e6b "这篇论文很有价值"

  # 搜索论文
  python paper_client.py search --query "transformer" --limit 10

  # 导入论文
  python paper_client.py import --url "https://arxiv.org/abs/2602.09012"
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='命令')

    # list 命令
    list_parser = subparsers.add_parser('list', help='获取论文列表')
    list_parser.add_argument('--date', help='按发布日期筛选 (YYYY-MM-DD)')
    list_parser.add_argument('--interest', help='按 Interest 筛选 (如 chosen)')
    list_parser.add_argument('--categories', help='按分类筛选 (如 cs.AI,cs.LG)')
    list_parser.add_argument('--limit', type=int, default=50, help='返回数量限制 (1-100)')
    list_parser.add_argument('--offset', type=int, default=0, help='偏移量')
    list_parser.set_defaults(func=cmd_list)

    # show 命令
    show_parser = subparsers.add_parser('show', help='显示论文详情')
    show_parser.add_argument('paper_key', help='论文唯一标识')
    show_parser.set_defaults(func=cmd_show)

    # comments 命令
    comments_parser = subparsers.add_parser('comments', help='获取论文评论列表')
    comments_parser.add_argument('paper_key', help='论文唯一标识')
    comments_parser.add_argument('--limit', type=int, default=50, help='返回数量限制 (1-100)')
    comments_parser.add_argument('--offset', type=int, default=0, help='偏移量')
    comments_parser.set_defaults(func=cmd_comments)

    # comment 命令
    comment_parser = subparsers.add_parser('comment', help='添加论文短评')
    comment_parser.add_argument('paper_key', help='论文唯一标识')
    comment_parser.add_argument('content', help='评论内容')
    comment_parser.add_argument('--author-name', help='作者名称')
    comment_parser.set_defaults(func=cmd_comment)

    # search 命令
    search_parser = subparsers.add_parser('search', help='搜索论文')
    search_parser.add_argument('--query', required=True, help='搜索关键词')
    search_parser.add_argument('--limit', type=int, default=20, help='返回数量限制 (1-50)')
    search_parser.set_defaults(func=cmd_search)

    # import 命令
    import_parser = subparsers.add_parser('import', help='导入论文')
    import_parser.add_argument('--url', required=True, help='arXiv 论文链接')
    import_parser.set_defaults(func=cmd_import)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == '__main__':
    main()
```

