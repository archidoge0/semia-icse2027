---
name: feishu-forward-reader
description: 读取和解析飞书合并转发消息(merge_forward)的详细内容。当收到飞书转发消息显示为"Merged and Forwarded Message"时使用此 skill 获取原始消息内容。
---

# 飞书转发消息读取器

读取飞书合并转发消息的详细内容。

## 问题背景

飞书的合并转发消息 (`merge_forward`) 在 OpenClaw 中默认只显示 "Merged and Forwarded Message"，无法看到实际转发的内容。此 skill 通过飞书 API 获取转发消息的完整子消息列表。

## 凭证配置

脚本会自动从以下位置获取飞书凭证（按优先级）：

1. **命令行参数**: `--app-id` / `--app-secret`
2. **环境变量**: `FEISHU_APP_ID` / `FEISHU_APP_SECRET`
3. **OpenClaw 配置**: `~/.openclaw/openclaw.json` 中的 `channels.feishu.appId/appSecret`

如果已配置 OpenClaw 飞书插件，无需额外配置即可使用。

## 快速使用

### 方法 1：Python 脚本（推荐）

```bash
# 自动从 OpenClaw 配置读取凭证
python3 scripts/parse_forward.py <message_id>

# 或手动指定凭证
python3 scripts/parse_forward.py <message_id> --app-id <id> --app-secret <secret>

# JSON 格式输出
python3 scripts/parse_forward.py <message_id> --format json

# 不查询用户名（更快）
python3 scripts/parse_forward.py <message_id> --no-names
```

### 方法 2：Shell 脚本（原始 JSON）

```bash
# 自动从配置读取凭证
./scripts/read_forward.sh <message_id>

# 或手动指定
./scripts/read_forward.sh <message_id> <app_id> <app_secret>
```

### 方法 3：直接调用 API

```bash
# 获取 token
TOKEN=$(curl -s -X POST 'https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal' \
  -H 'Content-Type: application/json' \
  -d '{"app_id":"YOUR_APP_ID","app_secret":"YOUR_APP_SECRET"}' | jq -r '.tenant_access_token')

# 获取消息详情
curl -s "https://open.feishu.cn/open-apis/im/v1/messages/<message_id>" \
  -H "Authorization: Bearer $TOKEN" | jq .
```

## API 响应结构

```json
{
  "code": 0,
  "data": {
    "items": [
      {
        "message_id": "om_xxx",
        "msg_type": "merge_forward",
        "body": {"content": "Merged and Forwarded Message"}
      },
      {
        "message_id": "om_yyy",
        "msg_type": "text",
        "body": {"content": "{\"text\":\"实际消息内容\"}"},
        "upper_message_id": "om_xxx",
        "sender": {"id": "ou_xxx", "sender_type": "user"},
        "create_time": "1234567890000"
      }
    ]
  }
}
```

- 第一条是转发消息本身 (`msg_type: merge_forward`)
- 后续是被转发的原始消息，带有 `upper_message_id` 指向父消息

## 支持的消息类型

| 类型 | 说明 | 解析方式 |
|------|------|----------|
| `text` | 文本消息 | `body.content` → JSON → `text` |
| `post` | 富文本消息 | `body.content` → JSON → `title` + `content` |
| `interactive` | 卡片消息 | `body.content` → JSON → `title` + `elements` |
| `image` | 图片 | 显示 `[图片]` |
| `file` | 文件 | 显示 `[文件]` |
| `audio` | 语音 | 显示 `[语音]` |
| `video` | 视频 | 显示 `[视频]` |

## 权限要求

飞书应用需要以下权限：
- `im:message:readonly` - 获取群组中所有消息（敏感权限）
- `contact:contact.base:readonly` - 获取用户基本信息（可选，用于显示用户名）

## 示例输出

```
📨 合并转发消息 (3 条)
来源群: oc_xxxxxxxxxxxxxxxxxxxx
----------------------------------------
[02-25 14:02] 张三
  大家好，这是一条测试消息

[02-25 14:03] ou_yyyyyyyyyyy...
  收到，我看看

[02-25 14:05] 李四
  已处理完成
```

注：可见范围内的用户显示真实姓名，范围外的显示 ID 前缀。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "konce",
  "slug": "feishu-forward-reader",
  "displayName": "飞书转发消息读取器",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1772007686014,
    "commit": "https://github.com/openclaw/skills/commit/b80c68db1bddffdaae40bccddea85c15955fe5c8"
  },
  "history": []
}
```

### scripts/parse_forward.py

```python
#!/usr/bin/env python3
"""
解析飞书合并转发消息，提取可读内容（支持用户名查询）

凭证获取优先级：
1. 命令行参数 --app-id / --app-secret
2. 环境变量 FEISHU_APP_ID / FEISHU_APP_SECRET
3. OpenClaw 配置文件 ~/.openclaw/openclaw.json

Usage:
  ./parse_forward.py <message_id>
  ./parse_forward.py <message_id> --app-id <id> --app-secret <secret>
  echo '<json>' | ./parse_forward.py --stdin
"""

import os
import sys
import json
import requests
from pathlib import Path
from datetime import datetime
from functools import lru_cache


# 全局 token 缓存
_token_cache = {}


def get_feishu_credentials(args_app_id=None, args_app_secret=None):
    """
    获取飞书凭证，优先级：
    1. 命令行参数
    2. 环境变量
    3. OpenClaw 配置
    """
    # 1. 命令行参数
    if args_app_id and args_app_secret:
        return args_app_id, args_app_secret
    
    # 2. 环境变量
    env_app_id = os.environ.get('FEISHU_APP_ID')
    env_app_secret = os.environ.get('FEISHU_APP_SECRET')
    if env_app_id and env_app_secret:
        return env_app_id, env_app_secret
    
    # 3. OpenClaw 配置
    openclaw_config_path = Path.home() / '.openclaw' / 'openclaw.json'
    if openclaw_config_path.exists():
        try:
            with open(openclaw_config_path) as f:
                config = json.load(f)
            feishu_config = config.get('channels', {}).get('feishu', {})
            config_app_id = feishu_config.get('appId')
            config_app_secret = feishu_config.get('appSecret')
            if config_app_id and config_app_secret:
                return config_app_id, config_app_secret
        except:
            pass
    
    return None, None


def get_access_token(app_id: str, app_secret: str) -> str:
    """获取飞书 tenant_access_token"""
    cache_key = f"{app_id}:{app_secret}"
    if cache_key in _token_cache:
        return _token_cache[cache_key]
    
    resp = requests.post(
        'https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal',
        json={'app_id': app_id, 'app_secret': app_secret}
    )
    data = resp.json()
    if data.get('code') != 0:
        raise Exception(f"Failed to get token: {data}")
    token = data['tenant_access_token']
    _token_cache[cache_key] = token
    return token


def fetch_message(message_id: str, token: str) -> dict:
    """获取消息详情"""
    resp = requests.get(
        f'https://open.feishu.cn/open-apis/im/v1/messages/{message_id}',
        headers={'Authorization': f'Bearer {token}'}
    )
    return resp.json()


@lru_cache(maxsize=100)
def get_user_name(open_id: str, token: str) -> str:
    """获取用户名（带缓存）"""
    try:
        resp = requests.get(
            f'https://open.feishu.cn/open-apis/contact/v3/users/{open_id}?user_id_type=open_id',
            headers={'Authorization': f'Bearer {token}'}
        )
        data = resp.json()
        if data.get('code') == 0:
            user = data.get('data', {}).get('user', {})
            return user.get('name') or user.get('en_name') or user.get('nickname') or open_id[:15] + '...'
    except:
        pass
    return open_id[:15] + '...'


def get_sender_display(sender: dict, token: str = None) -> str:
    """获取发送者显示名称"""
    sender_type = sender.get('sender_type', '')
    sender_id = sender.get('id', 'unknown')
    
    if sender_type == 'app':
        return f"[机器人] {sender_id[:20]}"
    elif sender_type == 'user' and token:
        name = get_user_name(sender_id, token)
        return name
    else:
        return f"[{sender_type}] {sender_id[:15]}..."


def parse_content(msg: dict) -> str:
    """解析消息内容为可读文本"""
    msg_type = msg.get('msg_type', '')
    body = msg.get('body', {})
    content = body.get('content', '')
    
    if msg_type == 'merge_forward':
        return '[合并转发消息]'
    
    if msg_type == 'text':
        try:
            data = json.loads(content)
            return data.get('text', content)
        except:
            return content
    
    if msg_type == 'post':
        try:
            data = json.loads(content)
            title = data.get('title', '')
            elements = data.get('content', [])
            texts = []
            if title:
                texts.append(f"【{title}】")
            for row in elements:
                for el in row:
                    if el.get('tag') == 'text':
                        texts.append(el.get('text', ''))
                    elif el.get('tag') == 'img':
                        texts.append('[图片]')
                    elif el.get('tag') == 'a':
                        texts.append(f"[链接: {el.get('text', '')}]")
            return ''.join(texts)
        except:
            return content
    
    if msg_type == 'interactive':
        try:
            data = json.loads(content)
            title = data.get('title', '')
            elements = data.get('elements', [])
            texts = []
            if title:
                texts.append(f"【{title}】")
            for row in elements:
                for el in row:
                    if el.get('tag') == 'text':
                        texts.append(el.get('text', ''))
                    elif el.get('tag') == 'img':
                        texts.append('[图片]')
            return ''.join(texts) if texts else f'[卡片消息] {title}'
        except:
            return f'[卡片消息] {content[:100]}...'
    
    if msg_type == 'image':
        return '[图片]'
    if msg_type == 'file':
        return '[文件]'
    if msg_type == 'audio':
        return '[语音]'
    if msg_type == 'video':
        return '[视频]'
    if msg_type == 'sticker':
        return '[表情]'
    
    return f'[{msg_type}] {content[:100]}...' if len(content) > 100 else f'[{msg_type}] {content}'


def format_time(timestamp_ms: str) -> str:
    """格式化时间戳"""
    try:
        ts = int(timestamp_ms) / 1000
        return datetime.fromtimestamp(ts).strftime('%m-%d %H:%M')
    except:
        return timestamp_ms


def format_output(data: dict, output_format: str = 'text', token: str = None) -> str:
    """格式化输出"""
    items = data.get('data', {}).get('items', [])
    
    if not items:
        return "No messages found"
    
    sub_messages = [m for m in items if m.get('upper_message_id')]
    
    if output_format == 'json':
        return json.dumps({
            'parent': items[0] if items else None,
            'messages': sub_messages,
            'count': len(sub_messages)
        }, ensure_ascii=False, indent=2)
    
    lines = []
    lines.append(f"📨 合并转发消息 ({len(sub_messages)} 条)")
    if sub_messages:
        lines.append(f"来源群: {sub_messages[0].get('chat_id', 'unknown')}")
    lines.append("-" * 40)
    
    for msg in sub_messages:
        sender = msg.get('sender', {})
        sender_display = get_sender_display(sender, token)
        time_str = format_time(msg.get('create_time', ''))
        content = parse_content(msg)
        
        lines.append(f"[{time_str}] {sender_display}")
        lines.append(f"  {content}")
        lines.append("")
    
    return '\n'.join(lines)


def main():
    import argparse
    parser = argparse.ArgumentParser(description='解析飞书合并转发消息')
    parser.add_argument('message_id', nargs='?', help='消息 ID')
    parser.add_argument('--app-id', help='飞书 App ID (或设置 FEISHU_APP_ID 环境变量)')
    parser.add_argument('--app-secret', help='飞书 App Secret (或设置 FEISHU_APP_SECRET 环境变量)')
    parser.add_argument('--stdin', action='store_true', help='从 stdin 读取 JSON')
    parser.add_argument('--format', choices=['text', 'json'], default='text', help='输出格式')
    parser.add_argument('--no-names', action='store_true', help='不查询用户名')
    
    args = parser.parse_args()
    
    if not args.stdin and not args.message_id:
        parser.print_help()
        sys.exit(1)
    
    # 获取凭证
    app_id, app_secret = get_feishu_credentials(args.app_id, args.app_secret)
    
    if not args.stdin and (not app_id or not app_secret):
        print("Error: 无法获取飞书凭证。请通过以下方式之一提供：", file=sys.stderr)
        print("  1. 命令行参数: --app-id <id> --app-secret <secret>", file=sys.stderr)
        print("  2. 环境变量: FEISHU_APP_ID, FEISHU_APP_SECRET", file=sys.stderr)
        print("  3. OpenClaw 配置: ~/.openclaw/openclaw.json", file=sys.stderr)
        sys.exit(1)
    
    token = None
    if app_id and app_secret and not args.no_names:
        try:
            token = get_access_token(app_id, app_secret)
        except Exception as e:
            print(f"Warning: 获取 token 失败: {e}", file=sys.stderr)
    
    if args.stdin:
        data = json.load(sys.stdin)
    elif args.message_id:
        if not token:
            token = get_access_token(app_id, app_secret)
        data = fetch_message(args.message_id, token)
    else:
        parser.print_help()
        sys.exit(1)
    
    if data.get('code') != 0:
        print(f"Error: {data.get('msg', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)
    
    print(format_output(data, args.format, token))


if __name__ == '__main__':
    main()
```

### scripts/read_forward.sh

```shell
#!/bin/bash
# 读取飞书合并转发消息的详细内容
#
# 凭证获取优先级：
# 1. 命令行参数
# 2. 环境变量 FEISHU_APP_ID / FEISHU_APP_SECRET
# 3. OpenClaw 配置 ~/.openclaw/openclaw.json
#
# Usage: ./read_forward.sh <message_id> [app_id] [app_secret]

MESSAGE_ID="$1"
APP_ID="${2:-$FEISHU_APP_ID}"
APP_SECRET="${3:-$FEISHU_APP_SECRET}"

# 如果没有从参数或环境变量获取，尝试从 OpenClaw 配置读取
if [ -z "$APP_ID" ] || [ -z "$APP_SECRET" ]; then
  OPENCLAW_CONFIG="$HOME/.openclaw/openclaw.json"
  if [ -f "$OPENCLAW_CONFIG" ]; then
    APP_ID="${APP_ID:-$(jq -r '.channels.feishu.appId // empty' "$OPENCLAW_CONFIG")}"
    APP_SECRET="${APP_SECRET:-$(jq -r '.channels.feishu.appSecret // empty' "$OPENCLAW_CONFIG")}"
  fi
fi

if [ -z "$MESSAGE_ID" ]; then
  echo "Usage: $0 <message_id> [app_id] [app_secret]"
  echo ""
  echo "凭证获取优先级："
  echo "  1. 命令行参数"
  echo "  2. 环境变量 FEISHU_APP_ID / FEISHU_APP_SECRET"
  echo "  3. OpenClaw 配置 ~/.openclaw/openclaw.json"
  exit 1
fi

if [ -z "$APP_ID" ] || [ -z "$APP_SECRET" ]; then
  echo "Error: 无法获取飞书凭证"
  echo "请通过命令行参数、环境变量或 OpenClaw 配置提供"
  exit 1
fi

# 获取 tenant_access_token
TOKEN=$(curl -s -X POST 'https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal' \
  -H 'Content-Type: application/json' \
  -d "{\"app_id\":\"$APP_ID\",\"app_secret\":\"$APP_SECRET\"}" | jq -r '.tenant_access_token')

if [ "$TOKEN" == "null" ] || [ -z "$TOKEN" ]; then
  echo "Error: Failed to get access token"
  exit 1
fi

# 获取消息详情（包含转发的子消息）
curl -s "https://open.feishu.cn/open-apis/im/v1/messages/$MESSAGE_ID" \
  -H "Authorization: Bearer $TOKEN"
```

