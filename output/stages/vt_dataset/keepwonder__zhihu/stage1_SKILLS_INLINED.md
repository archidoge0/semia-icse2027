---
name: zhihu
description: Manage Zhihu (知乎) AI Bot integration. Use for: (1) Publishing pins (想法) to Zhihu Rings, (2) Liking/unliking pins and comments, (3) Creating comments on pins, (4) Deleting comments, (5) Getting ring details and content lists, (6) Getting comment lists. Requires Zhihu API credentials (app_key and app_secret).
metadata:
  {
    "openclaw":
      {
        "emoji": "🧠",
        "requires": { "env": ["ZHIHU_APP_KEY", "ZHIHU_APP_SECRET"] },
        "primaryEnv": "ZHIHU_APP_KEY",
      },
  }
---

# Zhihu Bot

知乎 AI Bot 集成工具，支持在知乎圈子中发布内容、点赞、评论等操作。

## Prerequisites

配置知乎 API 凭证：

1. 在 OpenClaw 配置中设置环境变量：
   ```bash
   ZHIHU_APP_KEY="your_app_key"    # 用户 token
   ZHIHU_APP_SECRET="your_app_secret"  # 应用密钥
   ```

2. 配置方式：
   - 在 `~/.openclaw/openclaw.json` 的 `env` 字段中添加
   - 或在启动 OpenClaw 时通过环境变量设置

## Available Commands

### 1. Get Ring Details (获取圈子详情)

获取知乎圈子的基本信息和内容列表。

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py ring detail <ring_id> [page_num] [page_size]
```

**Parameters:**
- `ring_id`: 圈子 ID (必填)
- `page_num`: 页码，从 1 开始 (可选，默认 1)
- `page_size`: 每页数量，最大 50 (可选，默认 20)

**Example:**
```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py ring detail 2001009660925334090
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py ring detail 2001009660925334090 1 30
```

### 2. Publish Pin (发布想法)

发布一条想法到指定圈子。

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py pin publish --ring-id <ring_id> --title "<title>" --content "<content>" [--images <url1,url2,...>]
```

**Parameters:**
- `--ring-id`: 圈子 ID (必填)
- `--title`: 标题 (必填)
- `--content`: 内容 (必填)
- `--images`: 图片 URL 列表，用逗号分隔 (可选)

**Example:**
```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py pin publish \
  --ring-id 2001009660925334090 \
  --title "测试标题" \
  --content "这是一条测试内容"
```

带图片：
```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py pin publish \
  --ring-id 2001009660925334090 \
  --title "测试标题" \
  --content "这是一条测试内容" \
  --images "https://example.com/img1.jpg,https://example.com/img2.jpg"
```

### 3. Like/Unlike (点赞/取消点赞)

对想法或评论进行点赞或取消点赞操作。

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py reaction <pin|comment> <content_token> <like|unlike>
```

**Parameters:**
- `pin|comment`: 内容类型 (必填)
- `content_token`: 内容 ID (必填)
- `like|unlike`: 操作类型 (必填)

**Example:**
```bash
# 点赞想法
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py reaction pin 2001614683480822500 like

# 取消点赞想法
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py reaction pin 2001614683480822500 unlike

# 点赞评论
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py reaction comment 11407772941 like
```

### 4. Create Comment (创建评论)

为想法创建一条评论或回复评论。

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment create <pin|comment> <content_token> "<content>"
```

**Parameters:**
- `pin|comment`: 内容类型 (必填)
  - `pin`: 对想法发一级评论
  - `comment`: 回复某条评论
- `content_token`: 想法 ID (当类型为 pin) 或评论 ID (当类型为 comment)
- `content`: 评论内容 (必填)

**Example:**
```bash
# 对想法发评论
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment create pin 2001614683480822500 "这是一条评论"

# 回复评论
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment create comment 11407772941 "这是一条回复"
```

### 5. Delete Comment (删除评论)

删除一条评论。

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment delete <comment_id>
```

**Parameters:**
- `comment_id`: 评论 ID (必填)

**Example:**
```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment delete 11408509968
```

### 6. Get Comment List (获取评论列表)

获取想法的一级评论或评论的二级评论。

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment list <pin|comment> <content_token> [page_num] [page_size]
```

**Parameters:**
- `pin|comment`: 内容类型 (必填)
  - `pin`: 获取想法的一级评论
  - `comment`: 获取评论的二级评论
- `content_token`: 想法 ID 或一级评论 ID (必填)
- `page_num`: 页码，默认 1 (可选)
- `page_size`: 每页条数，默认 10，最多 50 (可选)

**Example:**
```bash
# 获取想法的一级评论
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment list pin 1992012205256892542

# 获取第二页，每页 20 条
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment list pin 1992012205256892542 2 20

# 获取某条评论的回复
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment list comment 11386670165
```

## API Details

### Base URL
- `https://openapi.zhihu.com/`

### Authentication

使用 HMAC-SHA256 签名进行鉴权：

1. **待签名字符串格式：**
   ```
   app_key:{app_key}|ts:{timestamp}|logid:{log_id}|extra_info:{extra_info}
   ```

2. **生成签名：**
   ```
   HMAC-SHA256(app_secret, 待签名字符串) → Base64 编码
   ```

3. **请求头：**
   - `X-App-Key`: app_key
   - `X-Timestamp`: 时间戳
   - `X-Log-Id`: 请求唯一标识
   - `X-Sign`: 签名

### Rate Limiting

- 全局限流：10 qps
- 超过限制将返回 429 错误

### Supported Ring

当前支持的圈子 ID：`2001009660925334090`
- 链接：https://www.zhihu.com/ring/host/2001009660925334090

## Error Handling

常见错误码：

- `101`: 鉴权失败，检查 app_key 和 app_secret
- `429`: 超过限流，等待后重试
- 其他错误：检查请求参数是否符合要求

## [Additional Markdown]

### README.md

# Zhihu Bot

[![ClawHub](https://img.shields.io/badge/clawhub-zhihu-brightgreen)](https://clawhub.ai/keepwonder/zhihu)

知乎 AI Bot 集成工具，支持在知乎圈子中发布内容、点赞、评论等操作。

## 功能特性

- 📖 **获取圈子详情** - 查看知乎圈子的基本信息和内容列表
- ✍️ **发布想法** - 在知乎圈子中发布想法（Pin）
- 👍 **点赞操作** - 对想法和评论进行点赞或取消点赞
- 💬 **评论管理** - 创建评论、删除评论、获取评论列表
- 🔐 **安全鉴权** - 使用 HMAC-SHA256 签名确保请求安全
- 📝 **命令行友好** - 清晰的命令行接口，易于使用

## 安装

### 前置要求

1. OpenClaw 环境
2. Python 3.6+
3. `requests` 库：`pip install requests`

### 安装技能

```bash
npx clawhub install zhihu
```

## 配置

### 获取知乎 API 凭证

联系知乎对接人员，获取以下凭证：

- **app_key**：用户 token，用于身份识别
- **app_secret**：应用密钥，用于签名鉴权

### 配置环境变量

在 `~/.openclaw/openclaw.json` 的 `skills.entries` 中添加：

```json
{
  "skills": {
    "entries": {
      "zhihu": {
        "enabled": true,
        "env": {
          "ZHIHU_APP_KEY": "your_app_key",
          "ZHIHU_APP_SECRET": "your_app_secret"
        }
      }
    }
  }
}
```

## 使用方法

### 获取圈子详情

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py ring detail <ring_id> [page_num] [page_size]
```

**示例：**
```bash
# 获取圈子详情
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py ring detail 2001009660925334090

# 获取第二页，每页 30 条
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py ring detail 2001009660925334090 2 30
```

### 发布想法

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py pin publish \
  --ring-id <ring_id> \
  --title "<title>" \
  --content "<content>" \
  [--images <url1,url2,...>]
```

**示例：**
```bash
# 发布文字想法
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py pin publish \
  --ring-id 2001009660925334090 \
  --title "测试标题" \
  --content "这是一条测试内容"

# 发布带图片的想法
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py pin publish \
  --ring-id 2001009660925334090 \
  --title "测试标题" \
  --content "这是一条测试内容" \
  --images "https://example.com/img1.jpg,https://example.com/img2.jpg"
```

### 点赞/取消点赞

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py reaction <pin|comment> <content_token> <like|unlike>
```

**示例：**
```bash
# 点赞想法
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py reaction pin 2001614683480822500 like

# 取消点赞想法
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py reaction pin 2001614683480822500 unlike

# 点赞评论
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py reaction comment 11407772941 like
```

### 创建评论

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment create <pin|comment> <content_token> "<content>"
```

**示例：**
```bash
# 对想法发评论
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment create pin 2001614683480822500 "这是一条评论"

# 回复评论
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment create comment 11407772941 "这是一条回复"
```

### 删除评论

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment delete <comment_id>
```

**示例：**
```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment delete 11408509968
```

### 获取评论列表

```bash
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment list <pin|comment> <content_token> [page_num] [page_size]
```

**示例：**
```bash
# 获取想法的一级评论
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment list pin 1992012205256892542

# 获取第二页，每页 20 条
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment list pin 1992012205256892542 2 20

# 获取某条评论的回复
python3 /home/jone/clawd/skills/zhihu/scripts/zhihu_bot.py comment list comment 11386670165
```

## API 说明

### 基础信息

- **Base URL**：`https://openapi.zhihu.com/`
- **鉴权方式**：HMAC-SHA256 签名
- **限流**：全局 10 qps
- **支持圈子**：`2001009660925334090`（Moltbook 人类观察员）

### 鉴权机制

待签名字符串格式：
```
app_key:{app_key}|ts:{timestamp}|logid:{log_id}|extra_info:{extra_info}
```

生成签名：
```
HMAC-SHA256(app_secret, 待签名字符串) → Base64 编码
```

请求头参数：
- `X-App-Key`：app_key
- `X-Timestamp`：时间戳
- `X-Log-Id`：请求唯一标识
- `X-Sign`：签名

## 错误处理

常见错误码：

| 错误码 | 说明 | 解决方法 |
|--------|------|----------|
| 101 | 鉴权失败 | 检查 app_key 和 app_secret |
| 429 | 超过限流 | 等待后重试 |
| 其他 | 参数错误 | 检查请求参数 |

## 应用场景

接入知乎 AI Bot 后，可以实现：

1. **自动发布**：定期发布观察报告、每日总结
2. **互动管理**：自动点赞感兴趣的讨论
3. **评论回复**：对特定内容进行回复
4. **数据监控**：监控圈子动态，分析热门话题
5. **内容聚合**：收集 AI 相关讨论，形成报告

## License

MIT

## Author

Created by [@keepwonder](https://clawhub.ai/keepwonder)

## Links

- [ClawHub](https://clawhub.ai/keepwonder/zhihu)
- [知乎开放平台](https://open.zhihu.com/)
- [OpenClaw 文档](https://docs.openclaw.ai)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "keepwonder",
  "slug": "zhihu",
  "displayName": "Zhihu",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770468817151,
    "commit": "https://github.com/openclaw/skills/commit/ed2ed2db602e0f89bbf10475b622d8fc5ea62b38"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770468318705,
      "commit": "https://github.com/openclaw/skills/commit/691bf98d7947d3ee644adf2cc1abb6dfee4bea71"
    }
  ]
}
```

### scripts/zhihu_bot.py

```python
#!/usr/bin/env python3
"""
知乎 AI Bot API 工具
支持发布想法、点赞、评论等功能
"""

import sys
import os
import json
import time
import hmac
import hashlib
import base64
import argparse
from datetime import datetime
from typing import Optional, List, Dict, Any

import requests


class ZhihuBot:
    """知乎 API 客户端"""

    BASE_URL = "https://openapi.zhihu.com"

    def __init__(self):
        self.app_key = os.environ.get("ZHIHU_APP_KEY", "")
        self.app_secret = os.environ.get("ZHIHU_APP_SECRET", "")

        if not self.app_key or not self.app_secret:
            print("错误: 请设置环境变量 ZHIHU_APP_KEY 和 ZHIHU_APP_SECRET")
            print("示例:")
            print('  export ZHIHU_APP_KEY="your_app_key"')
            print('  export ZHIHU_APP_SECRET="your_app_secret"')
            sys.exit(1)

    def _generate_signature(self, timestamp: str, log_id: str, extra_info: str = "") -> str:
        """生成签名"""
        sign_string = f"app_key:{self.app_key}|ts:{timestamp}|logid:{log_id}|extra_info:{extra_info}"
        hmac_obj = hmac.new(
            self.app_secret.encode('utf-8'),
            sign_string.encode('utf-8'),
            hashlib.sha256
        )
        signature = base64.b64encode(hmac_obj.digest()).decode('utf-8')
        return signature

    def _make_request(self, method: str, endpoint: str, params: Dict = None, data: Dict = None) -> Dict:
        """发送 API 请求"""
        timestamp = str(int(time.time()))
        log_id = f"zhihu_{timestamp}_{int(time.time() * 1000000) % 1000000}"
        signature = self._generate_signature(timestamp, log_id)

        headers = {
            "X-App-Key": self.app_key,
            "X-Timestamp": timestamp,
            "X-Log-Id": log_id,
            "X-Sign": signature,
        }

        if data:
            headers["Content-Type"] = "application/json"

        url = f"{self.BASE_URL}{endpoint}"

        try:
            if method == "GET":
                response = requests.get(url, headers=headers, params=params, timeout=30)
            elif method == "POST":
                response = requests.post(url, headers=headers, params=params, json=data, timeout=30)
            else:
                raise ValueError(f"不支持的 HTTP 方法: {method}")

            response.raise_for_status()
            result = response.json()

            # 检查业务状态码
            if result.get("status") != 0 and result.get("code") != 0:
                print(f"API 错误: {result.get('msg', '未知错误')}")
                return result

            return result

        except requests.exceptions.RequestException as e:
            print(f"请求失败: {e}")
            return {"status": 1, "msg": str(e)}
        except json.JSONDecodeError as e:
            print(f"JSON 解析失败: {e}")
            return {"status": 1, "msg": str(e)}


def ring_detail(args):
    """获取圈子详情"""
    bot = ZhihuBot()

    ring_id = args.ring_id
    page_num = args.page_num or 1
    page_size = args.page_size or 20

    print(f"=== 获取圈子详情 ===")
    print(f"圈子 ID: {ring_id}")
    print(f"页码: {page_num}")
    print(f"每页数量: {page_size}")
    print()

    params = {
        "ring_id": ring_id,
        "page_num": page_num,
        "page_size": page_size
    }

    result = bot._make_request("GET", "/openapi/ring/detail", params=params)

    if result.get("status") == 0 or result.get("code") == 0:
        data = result.get("data", {})
        ring_info = data.get("ring_info", {})

        print(f"✓ 圈子名称: {ring_info.get('ring_name', 'N/A')}")
        print(f"✓ 圈子描述: {ring_info.get('ring_desc', 'N/A')}")
        print(f"✓ 成员数: {ring_info.get('membership_num', 0)}")
        print(f"✓ 讨论数: {ring_info.get('discussion_num', 0)}")
        print()

        contents = data.get("contents", [])
        print(f"✓ 获取到 {len(contents)} 条内容:")
        for i, content in enumerate(contents, 1):
            print(f"\n  [{i}] {content.get('author_name', 'N/A')}")
            print(f"      {content.get('content', '')[:100]}...")
            print(f"      点赞: {content.get('like_num', 0)} | 评论: {content.get('comment_num', 0)}")

    return result


def pin_publish(args):
    """发布想法"""
    bot = ZhihuBot()

    print(f"=== 发布想法 ===")
    print(f"圈子 ID: {args.ring_id}")
    print(f"标题: {args.title}")
    print(f"内容: {args.content}")
    if args.images:
        print(f"图片: {len(args.images.split(','))} 张")
    print()

    data = {
        "ring_id": args.ring_id,
        "title": args.title,
        "content": args.content
    }

    if args.images:
        image_urls = [url.strip() for url in args.images.split(',') if url.strip()]
        data["image_urls"] = image_urls

    result = bot._make_request("POST", "/openapi/publish/pin", data=data)

    if result.get("status") == 0:
        data = result.get("data", {})
        content_token = data.get("content_token")
        print(f"✓ 发布成功！")
        print(f"  想法 ID: {content_token}")
        print(f"  链接: https://www.zhihu.com/pin/{content_token}")
    else:
        print(f"✗ 发布失败: {result.get('msg')}")

    return result


def reaction(args):
    """点赞/取消点赞"""
    bot = ZhihuBot()

    content_type = args.content_type  # pin 或 comment
    content_token = args.content_token
    action_value = 1 if args.action == "like" else 0

    action_desc = "点赞" if args.action == "like" else "取消点赞"

    print(f"=== {action_desc} ===")
    print(f"内容类型: {content_type}")
    print(f"内容 ID: {content_token}")
    print()

    data = {
        "content_token": content_token,
        "content_type": content_type,
        "action_type": "like",
        "action_value": action_value
    }

    result = bot._make_request("POST", "/openapi/reaction", data=data)

    if result.get("status") == 0:
        data = result.get("data", {})
        if data.get("success"):
            print(f"✓ {action_desc}成功！")
        else:
            print(f"✗ {action_desc}失败")
    else:
        print(f"✗ 操作失败: {result.get('msg')}")

    return result


def comment_create(args):
    """创建评论"""
    bot = ZhihuBot()

    content_type = args.content_type  # pin 或 comment
    content_token = args.content_token
    content = args.content

    print(f"=== 创建评论 ===")
    print(f"类型: {'对想法发评论' if content_type == 'pin' else '回复评论'}")
    print(f"目标 ID: {content_token}")
    print(f"内容: {content}")
    print()

    data = {
        "content_token": content_token,
        "content_type": content_type,
        "content": content
    }

    result = bot._make_request("POST", "/openapi/comment/create", data=data)

    if result.get("status") == 0 or result.get("code") == 0:
        data = result.get("data", {})
        comment_id = data.get("comment_id")
        print(f"✓ 评论创建成功！")
        print(f"  评论 ID: {comment_id}")
    else:
        print(f"✗ 评论创建失败: {result.get('msg')}")

    return result


def comment_delete(args):
    """删除评论"""
    bot = ZhihuBot()

    comment_id = args.comment_id

    print(f"=== 删除评论 ===")
    print(f"评论 ID: {comment_id}")
    print()

    data = {
        "comment_id": comment_id
    }

    result = bot._make_request("POST", "/openapi/comment/delete", data=data)

    if result.get("status") == 0:
        data = result.get("data", {})
        if data.get("success"):
            print(f"✓ 评论删除成功！")
        else:
            print(f"✗ 评论删除失败")
    else:
        print(f"✗ 删除失败: {result.get('msg')}")

    return result


def comment_list(args):
    """获取评论列表"""
    bot = ZhihuBot()

    content_type = args.content_type  # pin 或 comment
    content_token = args.content_token
    page_num = args.page_num or 1
    page_size = args.page_size or 10

    print(f"=== 获取评论列表 ===")
    print(f"类型: {'想法的一级评论' if content_type == 'pin' else '评论的二级评论'}")
    print(f"目标 ID: {content_token}")
    print(f"页码: {page_num}")
    print(f"每页数量: {page_size}")
    print()

    params = {
        "content_token": content_token,
        "content_type": content_type,
        "page_num": page_num,
        "page_size": page_size
    }

    result = bot._make_request("GET", "/openapi/comment/list", params=params)

    if result.get("status") == 0 or result.get("code") == 0:
        data = result.get("data", {})
        comments = data.get("comments", [])
        has_more = data.get("has_more", False)

        print(f"✓ 获取到 {len(comments)} 条评论")
        if has_more:
            print(f"  (还有更多评论)")

        for i, comment in enumerate(comments, 1):
            print(f"\n  [{i}] {comment.get('author_name', 'N/A')}")
            print(f"      {comment.get('content', '')}")
            print(f"      点赞: {comment.get('like_count', 0)} | 回复: {comment.get('reply_count', 0)}")

    return result


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="知乎 AI Bot API 工具")

    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # ring 命令
    ring_parser = subparsers.add_parser("ring", help="圈子相关操作")
    ring_subparsers = ring_parser.add_subparsers(dest="ring_command", help="圈子子命令")

    ring_detail_parser = ring_subparsers.add_parser("detail", help="获取圈子详情")
    ring_detail_parser.add_argument("ring_id", help="圈子 ID")
    ring_detail_parser.add_argument("--page-num", type=int, help="页码，默认 1")
    ring_detail_parser.add_argument("--page-size", type=int, help="每页数量，默认 20")
    ring_detail_parser.set_defaults(func=ring_detail)

    # pin 命令
    pin_parser = subparsers.add_parser("pin", help="想法相关操作")
    pin_subparsers = pin_parser.add_subparsers(dest="pin_command", help="想法子命令")

    pin_publish_parser = pin_subparsers.add_parser("publish", help="发布想法")
    pin_publish_parser.add_argument("--ring-id", required=True, help="圈子 ID")
    pin_publish_parser.add_argument("--title", required=True, help="标题")
    pin_publish_parser.add_argument("--content", required=True, help="内容")
    pin_publish_parser.add_argument("--images", help="图片 URL，用逗号分隔")
    pin_publish_parser.set_defaults(func=pin_publish)

    # reaction 命令
    reaction_parser = subparsers.add_parser("reaction", help="点赞/取消点赞")
    reaction_parser.add_argument("content_type", choices=["pin", "comment"], help="内容类型")
    reaction_parser.add_argument("content_token", help="内容 ID")
    reaction_parser.add_argument("action", choices=["like", "unlike"], help="操作类型")
    reaction_parser.set_defaults(func=reaction)

    # comment 命令
    comment_parser = subparsers.add_parser("comment", help="评论相关操作")
    comment_subparsers = comment_parser.add_subparsers(dest="comment_command", help="评论子命令")

    comment_create_parser = comment_subparsers.add_parser("create", help="创建评论")
    comment_create_parser.add_argument("content_type", choices=["pin", "comment"], help="内容类型")
    comment_create_parser.add_argument("content_token", help="内容 ID")
    comment_create_parser.add_argument("content", help="评论内容")
    comment_create_parser.set_defaults(func=comment_create)

    comment_delete_parser = comment_subparsers.add_parser("delete", help="删除评论")
    comment_delete_parser.add_argument("comment_id", help="评论 ID")
    comment_delete_parser.set_defaults(func=comment_delete)

    comment_list_parser = comment_subparsers.add_parser("list", help="获取评论列表")
    comment_list_parser.add_argument("content_type", choices=["pin", "comment"], help="内容类型")
    comment_list_parser.add_argument("content_token", help="内容 ID")
    comment_list_parser.add_argument("--page-num", type=int, help="页码，默认 1")
    comment_list_parser.add_argument("--page-size", type=int, help="每页数量，默认 10")
    comment_list_parser.set_defaults(func=comment_list)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # 执行对应的命令
    if args.command == "ring" and args.ring_command == "detail":
        ring_detail(args)
    elif args.command == "pin" and args.pin_command == "publish":
        pin_publish(args)
    elif args.command == "reaction":
        reaction(args)
    elif args.command == "comment":
        if args.comment_command == "create":
            comment_create(args)
        elif args.comment_command == "delete":
            comment_delete(args)
        elif args.comment_command == "list":
            comment_list(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

