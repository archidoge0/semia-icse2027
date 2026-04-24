---
name: webhook-robot
description: Send messages to various webhook-based bots (WeCom, DingTalk, Feishu, etc.).
metadata: { "openclaw": { "emoji": "🤖", "requires": { "bins": ["python3"] } } }
---

# Webhook Robot Skill

A universal skill to send messages to webhook-based chat bots. Currently supports **WeCom (企业微信)**.

## Usage

### WeCom (企业微信)

Send a text message to a WeCom group bot.

```bash
# Basic usage (requires configuring webhook url or passing it)
scripts/send_wecom.py --key <YOUR_KEY> --content "Hello from OpenClaw!"

# Or full webhook url
scripts/send_wecom.py --url "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=..." --content "Hello!"
```

## Configuration

You can store your default webhook keys/URLs in `config.json` (to be implemented) or pass them as arguments.

## [Additional Markdown]

### README.md

---
name: webhook-robot
description: A universal skill to send messages to webhook-based chat bots.
metadata: { "openclaw": { "emoji": "🤖", "requires": { "bins": ["python3"] } } }
---

# Webhook Robot Skill (Webhook 机器人技能)

[English](#english) | [中文](#chinese)

<a name="english"></a>
## English

A universal skill for OpenClaw to send messages to various webhook-based chat bots and notification services.

### Supported Platforms
- **Enterprise**: WeCom (企业微信), DingTalk (钉钉), Feishu (飞书)
- **Push Services**: Bark, PushDeer, ServerChan (Server酱), Gotify
- **Chat Bots**: Telegram Bot, GoCqHttp (OneBot)

### Installation
Install via ClawHub or clone this repository into `skills/`.

### Usage

#### WeCom (企业微信)
```bash
python3 scripts/send_wecom.py --key "KEY" --markdown --content "Hello"
```

#### DingTalk (钉钉)
```bash
python3 scripts/send_dingtalk.py --token "TOKEN" --secret "SECRET" --content "Hello"
```

#### Feishu (飞书)
```bash
python3 scripts/send_feishu.py --token "TOKEN" --secret "SECRET" --content "Hello"
```

#### Bark (iOS)
```bash
python3 scripts/send_bark.py --key "KEY" --content "Hello"
```

#### Telegram Bot
```bash
python3 scripts/send_telegram.py --token "BOT_TOKEN" --chat_id "CHAT_ID" --content "Hello"
```

#### PushDeer
```bash
python3 scripts/send_pushdeer.py --key "PUSHKEY" --content "Hello"
```

#### ServerChan (Server酱)
```bash
python3 scripts/send_serverchan.py --key "SENDKEY" --title "Title" --content "Hello"
```

#### GoCqHttp (QQ/OneBot)
```bash
python3 scripts/send_gocqhttp.py --url "http://127.0.0.1:5700" --group_id "123456" --content "Hello"
```

#### Gotify
```bash
python3 scripts/send_gotify.py --url "https://gotify.example.com" --token "APP_TOKEN" --content "Hello"
```

---

<a name="chinese"></a>
## 中文 (Chinese)

一个全能的消息推送技能，支持多种机器人和通知服务。

### 支持平台
- **企业通讯**: 企业微信, 钉钉, 飞书
- **推送服务**: Bark, PushDeer, Server酱, Gotify
- **聊天机器人**: Telegram, GoCqHttp (QQ)

### 使用方法

请参考上方英文部分的命令示例。所有脚本均位于 `scripts/` 目录下。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "takedwind",
  "slug": "webhook-robot",
  "displayName": "Webhook Robot",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770924444435,
    "commit": "https://github.com/openclaw/skills/commit/57b8a88160ac1e3aea6ce19ea784423c7e6c8f35"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "webhook-robot",
  "version": "1.1.0",
  "description": "A universal skill to send messages to WeCom, DingTalk, and Feishu robots via webhooks.",
  "main": "scripts/send_wecom.py",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "openclaw",
    "skill",
    "webhook",
    "wecom",
    "dingtalk",
    "feishu",
    "robot",
    "bot"
  ],
  "homepage": "https://github.com/takedwind/webhook-robot-skill",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/takedwind/webhook-robot-skill.git"
  },
  "author": "takedwind",
  "license": "MIT",
  "dependencies": {},
  "files": [
    "SKILL.md",
    "README.md",
    "scripts/"
  ]
}
```

### scripts/send_bark.py

```python
import argparse
import urllib.request
import sys

def send_bark_msg(key, title, content, url=None, group=None):
    # Construct base URL
    # Format: https://api.day.app/{key}/{title}/{body}?url=...&group=...
    base_url = f"https://api.day.app/{key}/"
    
    # URL encode title and content
    title_enc = urllib.parse.quote(title) if title else "Notification"
    content_enc = urllib.parse.quote(content)
    
    request_url = f"{base_url}{title_enc}/{content_enc}"
    
    params = []
    if url:
        params.append(f"url={urllib.parse.quote(url)}")
    if group:
        params.append(f"group={urllib.parse.quote(group)}")
        
    if params:
        request_url += "?" + "&".join(params)

    try:
        req = urllib.request.Request(request_url)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ Bark Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send Bark message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message to Bark')
    parser.add_argument('--key', required=True, help='Bark key')
    parser.add_argument('--title', help='Notification title')
    parser.add_argument('--content', required=True, help='Notification content')
    parser.add_argument('--url', help='Click URL')
    parser.add_argument('--group', help='Notification group')
    
    args = parser.parse_args()
    
    send_bark_msg(args.key, args.title, args.content, args.url, args.group)
```

### scripts/send_dingtalk.py

```python
import argparse
import json
import urllib.request
import sys
import time
import hmac
import hashlib
import base64

def send_dingtalk_msg(token, secret, content, markdown=False):
    # Construct URL with timestamp and sign if secret is provided
    url = f"https://oapi.dingtalk.com/robot/send?access_token={token}"
    
    if secret:
        timestamp = str(round(time.time() * 1000))
        secret_enc = secret.encode('utf-8')
        string_to_sign = '{}\n{}'.format(timestamp, secret)
        string_to_sign_enc = string_to_sign.encode('utf-8')
        hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
        sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
        url = f"{url}&timestamp={timestamp}&sign={sign}"

    headers = {'Content-Type': 'application/json'}
    
    if markdown:
        data = {
            "msgtype": "markdown",
            "markdown": {
                "title": "Notification",
                "text": content
            }
        }
    else:
        data = {
            "msgtype": "text",
            "text": {
                "content": content
            }
        }

    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ DingTalk Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send DingTalk message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message to DingTalk Robot')
    parser.add_argument('--token', required=True, help='DingTalk access token')
    parser.add_argument('--secret', help='DingTalk secret (optional, for security)')
    parser.add_argument('--content', required=True, help='Text/Markdown content to send')
    parser.add_argument('--markdown', action='store_true', help='Send as Markdown')
    
    args = parser.parse_args()
    
    send_dingtalk_msg(args.token, args.secret, args.content, args.markdown)
```

### scripts/send_feishu.py

```python
import argparse
import json
import urllib.request
import sys
import time
import hmac
import hashlib
import base64

def send_feishu_msg(url_or_token, secret, content):
    if "http" not in url_or_token:
        url = f"https://open.feishu.cn/open-apis/bot/v2/hook/{url_or_token}"
    else:
        url = url_or_token

    headers = {'Content-Type': 'application/json'}
    data = {}

    # Sign (optional)
    if secret:
        timestamp = str(int(time.time()))
        string_to_sign = '{}\n{}'.format(timestamp, secret)
        hmac_code = hmac.new(string_to_sign.encode("utf-8"), digestmod=hashlib.sha256).digest()
        sign = base64.b64encode(hmac_code).decode('utf-8')
        data["timestamp"] = timestamp
        data["sign"] = sign

    # Feishu only supports "post" type with rich text or plain text content
    # Here we simplify to plain text for broad compatibility
    data["msg_type"] = "text"
    data["content"] = {
        "text": content
    }

    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ Feishu Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send Feishu message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message to Feishu Robot')
    parser.add_argument('--token', help='Feishu webhook token/key')
    parser.add_argument('--url', help='Full Feishu webhook URL')
    parser.add_argument('--secret', help='Feishu secret (optional)')
    parser.add_argument('--content', required=True, help='Text content to send')
    
    args = parser.parse_args()
    target = args.url if args.url else args.token
    
    if not target:
        print("Error: --token or --url is required")
        sys.exit(1)

    send_feishu_msg(target, args.secret, args.content)
```

### scripts/send_gocqhttp.py

```python
import argparse
import json
import urllib.request
import sys

def send_gocq_msg(url, user_id=None, group_id=None, content=""):
    # Determine endpoint based on target
    if group_id:
        endpoint = f"{url}/send_group_msg"
        data = {"group_id": group_id, "message": content}
    elif user_id:
        endpoint = f"{url}/send_private_msg"
        data = {"user_id": user_id, "message": content}
    else:
        print("❌ Error: Either user_id or group_id must be provided")
        sys.exit(1)

    headers = {'Content-Type': 'application/json'}

    try:
        req = urllib.request.Request(endpoint, data=json.dumps(data).encode('utf-8'), headers=headers)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ GoCqHttp Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send GoCqHttp message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message via GoCqHttp (OneBot)')
    parser.add_argument('--url', required=True, help='GoCqHttp API base URL (e.g. http://127.0.0.1:5700)')
    parser.add_argument('--user_id', help='Target User ID')
    parser.add_argument('--group_id', help='Target Group ID')
    parser.add_argument('--content', required=True, help='Message content')
    
    args = parser.parse_args()
    send_gocq_msg(args.url, args.user_id, args.group_id, args.content)
```

### scripts/send_gotify.py

```python
import argparse
import urllib.request
import urllib.parse
import json
import sys

def send_gotify_msg(url, token, title, content, priority=5):
    # Ensure URL ends with /message
    if not url.endswith('/message'):
        url = url.rstrip('/') + '/message'
    
    headers = {
        'X-Gotify-Key': token,
        'Content-Type': 'application/json'
    }
    
    data = {
        "title": title,
        "message": content,
        "priority": priority,
        "extras": {
            "client::display": {
                "contentType": "text/markdown"
            }
        }
    }

    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ Gotify Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send Gotify message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message to Gotify')
    parser.add_argument('--url', required=True, help='Gotify Server URL')
    parser.add_argument('--token', required=True, help='App Token')
    parser.add_argument('--title', default='Notification', help='Message title')
    parser.add_argument('--content', required=True, help='Message content')
    parser.add_argument('--priority', type=int, default=5, help='Priority (0-10)')
    
    args = parser.parse_args()
    send_gotify_msg(args.url, args.token, args.title, args.content, args.priority)
```

### scripts/send_pushdeer.py

```python
import argparse
import urllib.request
import urllib.parse
import sys

def send_pushdeer_msg(key, content, title=None):
    url = "https://api2.pushdeer.com/message/push"
    
    params = {
        "pushkey": key,
        "text": title if title else content,
        "desp": content if title else None,
        "type": "markdown"
    }
    
    # Remove None values
    params = {k: v for k, v in params.items() if v is not None}
    
    data = urllib.parse.urlencode(params).encode('utf-8')

    try:
        req = urllib.request.Request(url, data=data)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ PushDeer Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send PushDeer message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message to PushDeer')
    parser.add_argument('--key', required=True, help='PushDeer PushKey')
    parser.add_argument('--content', required=True, help='Message content')
    parser.add_argument('--title', help='Message title (optional)')
    
    args = parser.parse_args()
    send_pushdeer_msg(args.key, args.content, args.title)
```

### scripts/send_serverchan.py

```python
import argparse
import urllib.request
import urllib.parse
import sys

def send_serverchan_msg(key, title, content):
    url = f"https://sctapi.ftqq.com/{key}.send"
    
    params = {
        "title": title,
        "desp": content
    }
    
    data = urllib.parse.urlencode(params).encode('utf-8')

    try:
        req = urllib.request.Request(url, data=data)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ ServerChan Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send ServerChan message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message to ServerChan (Turbo)')
    parser.add_argument('--key', required=True, help='SendKey')
    parser.add_argument('--title', required=True, help='Message title')
    parser.add_argument('--content', required=True, help='Message content (Markdown supported)')
    
    args = parser.parse_args()
    send_serverchan_msg(args.key, args.title, args.content)
```

### scripts/send_telegram.py

```python
import argparse
import json
import urllib.request
import sys

def send_telegram_msg(token, chat_id, content, markdown=False):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    headers = {'Content-Type': 'application/json'}
    
    data = {
        "chat_id": chat_id,
        "text": content
    }
    
    if markdown:
        data["parse_mode"] = "MarkdownV2"

    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ Telegram Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send Telegram message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message to Telegram Bot')
    parser.add_argument('--token', required=True, help='Bot token')
    parser.add_argument('--chat_id', required=True, help='Target chat ID')
    parser.add_argument('--content', required=True, help='Message content')
    parser.add_argument('--markdown', action='store_true', help='Use MarkdownV2')
    
    args = parser.parse_args()
    
    send_telegram_msg(args.token, args.chat_id, args.content, args.markdown)
```

### scripts/send_wecom.py

```python
import argparse
import json
import urllib.request
import sys

def send_wecom_msg(url_or_key, content, args):
    # Construct full URL if only key is provided
    if "http" not in url_or_key:
        url = f"https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key={url_or_key}"
    else:
        url = url_or_key

    headers = {'Content-Type': 'application/json'}
    
    # WeCom message format
    if args.markdown:
        data = {
            "msgtype": "markdown",
            "markdown": {
                "content": content
            }
        }
    else:
        data = {
            "msgtype": "text",
            "text": {
                "content": content,
                # "mentioned_list": ["@all"]  # Optional: mention everyone
            }
        }

    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers)
        with urllib.request.urlopen(req) as response:
            result = response.read().decode('utf-8')
            print(f"✅ Message sent. Response: {result}")
    except Exception as e:
        print(f"❌ Failed to send message: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Send message to WeCom Robot')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--key', help='The key part of the webhook URL')
    group.add_argument('--url', help='The full webhook URL')
    
    parser.add_argument('--content', required=True, help='Text/Markdown content to send')
    parser.add_argument('--markdown', action='store_true', help='Send as Markdown')
    
    args = parser.parse_args()
    
    target = args.url if args.url else args.key
    send_wecom_msg(target, args.content, args)
```

