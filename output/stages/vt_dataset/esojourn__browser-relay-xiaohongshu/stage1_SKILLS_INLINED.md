---
name: browser-relay
description: 通过 HTTP relay 控制用户本地 Chromium 浏览器（绕过数据中心 IP 封锁），支持截图发送到 Telegram
allowed_tools:
  - exec
  - session_state
  - memory_search
---


# Browser Relay Skill

通过 HTTP relay 控制用户本地 Chromium，用于操作会封锁数据中心 IP 的网站（如小红书）。

## 架构

```
AI → HTTP (port 18792) → relay.py → CDP (port 9222) → 用户本地 Chromium
```

所有请求从用户本地 IP 发出，绕过反爬。

## 安全说明

- relay 仅监听 `127.0.0.1`（localhost），不会暴露到外部网络
- 每次启动自动生成随机 auth token，所有 API 请求必须携带
- token 文件 (`/tmp/browser-relay-token`) 以 `0600` 权限写入，仅文件所有者可读
- `/evaluate` 端点允许在浏览器上下文中执行 JS，可访问 DOM、cookies、localStorage 等。仅限本地可信调用方使用，不应暴露给不受信任的客户端
- 建议在隔离环境（虚拟机、容器）中运行，使用专用浏览器 profile（不含敏感站点的登录态）
- `start.sh` 仅通过 PID 文件精确停止 relay 进程，不会影响其他进程

## Agent 行为约束

使用此 skill 的 agent 必须遵守以下规则：

### exec 使用范围

`exec` 仅允许用于以下操作：
- 向 `127.0.0.1:18792`（relay）和 `127.0.0.1:9222`（CDP）发送 HTTP 请求
- 运行 `start.sh` 启动/停止 relay
- 读取 `/tmp/browser-relay-token`
- 保存截图到 `./screenshots/`
- 通过 Telegram Bot API 发送截图（仅限用户明确要求时）

禁止使用 `exec` 执行上述范围之外的命令。

### /evaluate 使用范围

`/evaluate` 仅允许用于 UI 自动化目的：
- 查询 DOM 元素位置、文本内容、页面标题
- 等待元素加载、检查页面状态
- 模拟用户交互（滚动、表单填写）

**禁止**通过 `/evaluate` 提取以下敏感数据：
- `document.cookie`
- `localStorage` / `sessionStorage` 中的 token 或凭据
- 页面中的密码字段值
- 任何认证相关的 header 或 token

### 数据外发限制

- 仅允许向 Telegram Bot API 发送截图图片，且仅在用户明确要求时
- 禁止向任何外部端点发送从浏览器提取的文本数据、cookies、token 或凭据
- 禁止将浏览器敏感数据写入 session_state 或 memory（auth token 除外，指 relay 自身的 token）

## 文件位置

> 以下路径均相对于项目安装目录，请根据实际位置调整。

- Relay 代码: `./relay.py`
- 启动脚本: `./start.sh`
- Token 文件: `/tmp/browser-relay-token`
- PID 文件: `/tmp/browser-relay.pid`
- 日志: `/tmp/relay.log`
- 截图目录: `./screenshots/`

## 启动流程

每次会话开始使用 relay 前，按以下步骤操作：

### 1. 检查 Chromium 是否运行

```bash
curl -s http://127.0.0.1:9222/json/version
```

如果连接失败，说明 Chromium 未启动，需要启动它（见下方"启动 Chromium"）。

### 2. 启动 Chromium（如果未运行）

```bash
DISPLAY=:0 nohup chromium --remote-debugging-port=9222 --remote-allow-origins=* > /dev/null 2>&1 &
```

注意事项：
- 必须加 `--remote-allow-origins=*` 否则 WebSocket 连接会被拒绝
- 必须加 `DISPLAY=:0`（或对应的显示环境变量）以在用户桌面上显示
- Puppy Linux 环境，chromium 命令名可能是 `chromium` 或 `chromium-browser`，按实际情况调整
- 启动后等待几秒再继续操作

### 3. 检查 relay 状态

```bash
curl -s http://127.0.0.1:18792/health
```

如果返回 `{"status":"ok"}`，跳到步骤 5。否则继续。

### 4. 启动 relay

```bash
bash start.sh
```

### 5. 获取并缓存 token

```bash
cat /tmp/browser-relay-token
```

读取后用 `session_state` 缓存到当前会话：

```
session_state set namespace=browser-relay key=token value=<token>
```

后续所有请求从 session_state 读取 token，不重复读文件。

## API 调用模板

所有请求都需要 `Authorization: Bearer <token>` 头。

### 获取标签页列表
```bash
curl -s -H "Authorization: Bearer $TOKEN" http://127.0.0.1:18792/tabs
```

### 导航
```bash
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"url":"https://www.xiaohongshu.com"}' \
  http://127.0.0.1:18792/navigate
```

### 截图（带自动保存）
```bash
TOKEN=$(cat /tmp/browser-relay-token)
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"quality":70}' http://127.0.0.1:18792/screenshot \
  | python3 -c "
import sys, json, base64, os
from datetime import datetime
data = json.load(sys.stdin)
if data.get('ok'):
    os.makedirs('./screenshots', exist_ok=True)
    fname = datetime.now().strftime('%Y%m%d_%H%M%S') + '.jpg'
    path = f'./screenshots/{fname}'
    with open(path, 'wb') as f:
        f.write(base64.b64decode(data['data']))
    print(f'saved:{path} size:{os.path.getsize(path)}')
else:
    print(f'error:{data}')
"
```

### 截图并发送到 Telegram

当用户在 Telegram 上交互时，截图需要发送到 TG 才能看到。流程：

```bash
# 1. 截图并保存
TOKEN=$(cat /tmp/browser-relay-token)
SCREENSHOT_PATH="/tmp/relay_screenshot.png"
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"quality":80}' http://127.0.0.1:18792/screenshot \
  | python3 -c "
import sys, json, base64
data = json.load(sys.stdin)
if data.get('ok'):
    with open('$SCREENSHOT_PATH', 'wb') as f:
        f.write(base64.b64decode(data['data']))
    print('ok')
else:
    print(f'error:{data}')
"

# 2. 通过 Telegram Bot API 发送图片
TG_BOT_TOKEN="<从 session_state 或 memory 获取>"
TG_CHAT_ID="<从 session_state 或 memory 获取>"
curl -s -X POST "https://api.telegram.org/bot${TG_BOT_TOKEN}/sendPhoto" \
  -F "chat_id=${TG_CHAT_ID}" \
  -F "photo=@${SCREENSHOT_PATH}"
```

Telegram 配置：
- Bot Token 和 Chat ID 从 memory 或 session_state 获取
- Chat ID 可从 session 信息中提取（`telegram:alzmoltis_bot:<chat_id>`）
- 发送前确保截图文件存在且非空
- 安全提示：建议使用专用 Bot（权限最小化），不要复用管理其他敏感频道的 Bot Token

### 点击（坐标）
```bash
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"x":100,"y":200}' http://127.0.0.1:18792/click
```

### 点击（CSS 选择器）
```bash
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"selector":"button.submit"}' http://127.0.0.1:18792/click
```

### 输入文字
```bash
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"text":"要输入的内容"}' http://127.0.0.1:18792/type
```

### 按键
```bash
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"key":"Enter"}' http://127.0.0.1:18792/keypress
```

### 滚动
```bash
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"y":300}' http://127.0.0.1:18792/scroll
```

### 执行 JS
```bash
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"expression":"document.title"}' http://127.0.0.1:18792/evaluate
```

### 等待元素出现
```bash
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"selector":".target-element","timeout":5000}' http://127.0.0.1:18792/wait
```

### 标签页管理
```bash
# 新建标签页
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"url":"https://example.com"}' http://127.0.0.1:18792/tab/new

# 切换标签页
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"tab_id":"xxx"}' http://127.0.0.1:18792/tab/activate

# 关闭标签页
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"tab_id":"xxx"}' http://127.0.0.1:18792/tab/close
```

## 标准操作规范

1. **截图确认制**：任何发布/提交操作前，必须先截图让用户确认
2. **截图自动保存**：所有截图保存到 `./screenshots/` 并带时间戳
3. **Telegram 截图发送**：当用户在 TG 上交互时，截图通过 Telegram Bot API 发送，而不是仅保存到本地
4. **Token 会话缓存**：token 只读一次，缓存在 session_state 中
5. **错误重连**：如果请求失败（连接拒绝），自动尝试重启 relay
6. **操作间隔**：点击/输入操作之间加 `sleep 0.5~1` 模拟人类节奏

## 停止 relay

```bash
bash start.sh stop
```

## [Additional Markdown]

### CLAUDE.md

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

A single-file Python HTTP relay (`relay.py`) that bridges AI assistants to a local Chromium browser via Chrome DevTools Protocol (CDP). The relay listens on `127.0.0.1:18792` and forwards commands to Chromium's CDP on port 9222. This lets AI agents control a browser from the user's local IP, bypassing data-center IP blocks on platforms like Xiaohongshu.

## Running

```bash
# Prerequisites: Chromium with remote debugging
chromium --remote-debugging-port=9222 --remote-allow-origins=*

# Install & run
pip install -r requirements.txt   # aiohttp, websockets
python3 relay.py                   # starts on 127.0.0.1:18792

# Or use the launcher script
bash start.sh          # start (checks CDP availability first)
bash start.sh restart  # restart
bash start.sh stop     # stop
```

Token is auto-generated at startup, written to `/tmp/browser-relay-token`. All API calls (except `/health`) require `Authorization: Bearer <token>`.

## Syntax check (no tests exist)

```bash
python3 -c "import ast; ast.parse(open('relay.py').read())"
```

## Architecture

Everything lives in `relay.py` — a single aiohttp async server:

- **CDP layer** (`get_tabs`, `get_ws`, `cdp_send`): manages WebSocket connections to Chromium tabs, sends CDP commands and awaits responses by message ID
- **Auth middleware** (`auth_middleware`): Bearer token check on all routes except `/health`
- **Route handlers** (`handle_*`): thin wrappers that translate HTTP JSON requests into CDP calls — navigate, screenshot, click (by coords or CSS selector), type, evaluate JS, scroll, keypress, wait for element, tab management

The relay maintains a connection pool (`_ws_connections`) keyed by tab ID, with a shared `aiohttp.ClientSession` for both CDP HTTP and WebSocket calls.

## Key design decisions

- Localhost-only binding — never `0.0.0.0`
- Per-session random token (not persisted across restarts)
- `start.sh` handles PID tracking, venv activation, and CDP availability checks before launching
- `SKILL.md` is an AI-assistant skill definition (not user docs) — paths there should stay relative

### README.md

# Browser Relay for Xiaohongshu

[![GitHub](https://img.shields.io/badge/GitHub-browser--relay--xiaohongshu-blue)](https://github.com/esojourn/browser-relay-xiaohongshu)

Lightweight HTTP relay that lets AI assistants control a local Chromium browser via Chrome DevTools Protocol (CDP), bypassing data center IP blocks from Chinese platforms like Xiaohongshu (小红书).

## Why This Exists

AI assistants typically run on cloud servers. Chinese platforms aggressively block data center IPs. This relay bridges the gap — the AI sends HTTP commands to a local relay server, which forwards them to your Chromium via CDP. All web requests originate from your local IP.

## Architecture

```
AI Agent → HTTP (port 18792) → relay.py → CDP WebSocket (port 9222) → Local Chromium
```

## Features

- **Full browser control**: navigate, click, type, scroll, screenshot, JS execution
- **Tab management**: create, switch, close tabs
- **DOM queries**: find elements by CSS selector, get coordinates
- **Screenshot to Telegram**: capture screenshots and send directly to Telegram via Bot API
- **Auth token**: auto-generated per session for security
- **Chromium auto-launch**: supports launching Chromium with correct flags

## Quick Start

### 1. Launch Chromium with remote debugging

```bash
chromium --remote-debugging-port=9222 --remote-allow-origins=*
```

> **Important**: `--remote-allow-origins=*` is required, otherwise WebSocket connections will be rejected.

### 2. Install dependencies and start relay

```bash
cd browser-relay
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 relay.py
```

Or use the launcher script:

```bash
bash start.sh          # start
bash start.sh restart  # restart
bash start.sh stop     # stop
```

### 3. Use the API

All endpoints require `Authorization: Bearer <token>` header. The token is auto-generated at startup and saved to `/tmp/browser-relay-token`.

```bash
TOKEN=$(cat /tmp/browser-relay-token)

# Health check
curl -s -H "Authorization: Bearer $TOKEN" http://localhost:18792/health

# List browser tabs
curl -s -H "Authorization: Bearer $TOKEN" http://localhost:18792/tabs

# Navigate
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"url":"https://www.xiaohongshu.com"}' http://localhost:18792/navigate

# Screenshot
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"quality":80}' http://localhost:18792/screenshot

# Click at coordinates
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"x":400,"y":300}' http://localhost:18792/click

# Click by CSS selector
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"selector":"button.submit"}' http://localhost:18792/click

# Type text
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"text":"hello"}' http://localhost:18792/type

# Send key
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"key":"Enter"}' http://localhost:18792/keypress

# Execute JavaScript
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"expression":"document.title"}' http://localhost:18792/evaluate

# Scroll
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"y":300}' http://localhost:18792/scroll

# Wait for element
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"selector":".target","timeout":5000}' http://localhost:18792/wait
```

### Screenshot to Telegram

When interacting via Telegram, screenshots can be sent directly to the chat:

```bash
TOKEN=$(cat /tmp/browser-relay-token)

# 1. Capture screenshot
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"quality":80}' http://localhost:18792/screenshot \
  | python3 -c "
import sys, json, base64
data = json.load(sys.stdin)
if data.get('ok'):
    with open('/tmp/relay_screenshot.png', 'wb') as f:
        f.write(base64.b64decode(data['data']))
    print('ok')
"

# 2. Send to Telegram
TG_BOT_TOKEN="your-bot-token"
TG_CHAT_ID="your-chat-id"
curl -s -X POST "https://api.telegram.org/bot${TG_BOT_TOKEN}/sendPhoto" \
  -F "chat_id=${TG_CHAT_ID}" \
  -F "photo=@/tmp/relay_screenshot.png"
```

### Tab Management

```bash
# New tab
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"url":"https://example.com"}' http://localhost:18792/tab/new

# Switch tab
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"tab_id":"xxx"}' http://localhost:18792/tab/activate

# Close tab
curl -s -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"tab_id":"xxx"}' http://localhost:18792/tab/close
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/tabs` | GET | List all browser tabs |
| `/navigate` | POST | Navigate to URL (`{"url":"..."}`) |
| `/screenshot` | POST | Capture screenshot (jpeg/png, optional `quality`, `fullPage`) |
| `/click` | POST | Click at coordinates (`{"x":N,"y":N}`) or selector (`{"selector":"..."}`) |
| `/type` | POST | Type text (`{"text":"..."}`) |
| `/keypress` | POST | Send key event (`{"key":"Enter"}`) |
| `/scroll` | POST | Scroll page (`{"y":N}`) |
| `/evaluate` | POST | Execute JavaScript (`{"expression":"..."}`) |
| `/wait` | POST | Wait for element (`{"selector":"...","timeout":5000}`) |
| `/tab/new` | POST | Open new tab (`{"url":"..."}`) |
| `/tab/activate` | POST | Switch to tab (`{"tab_id":"..."}`) |
| `/tab/close` | POST | Close tab (`{"tab_id":"..."}`) |

## Requirements

- Python 3.8+
- `aiohttp`, `websockets` — install via `pip install -r requirements.txt`
- Chromium / Chrome with `--remote-debugging-port=9222 --remote-allow-origins=*`

## Security

- The relay listens only on `127.0.0.1` (localhost) and is never exposed to the network.
- A random auth token is generated on each startup and saved to `/tmp/browser-relay-token`. All API requests require `Authorization: Bearer <token>`.
- The `/evaluate` endpoint executes arbitrary JavaScript in the browser context. This is by design for automation, but should only be called by trusted local clients.
- It is recommended to run the relay in an isolated environment (VM, container) when automating untrusted websites.

## File Structure

```
browser-relay/
├── relay.py           # Main relay server (asyncio + aiohttp + CDP WebSocket)
├── start.sh           # Launcher script (start/stop/restart, CDP check)
├── requirements.txt   # Python dependencies
├── SKILL.md           # AI assistant skill definition
└── screenshots/       # Auto-saved screenshots (gitignored)
```

## Disclaimer

This tool is for personal automation and educational purposes. Respect platform terms of service. The authors are not responsible for any misuse.

---

# Browser Relay 小红书自动化中继（中文说明）

轻量级 HTTP 中继服务，让 AI 助手通过本地 Chromium 浏览器操作小红书等中国平台，绕过数据中心 IP 封锁。

## 为什么需要这个？

AI 助手通常运行在云服务器上，其 IP 会被小红书等平台的风控系统拦截（"网络环境异常"）。本中继让 AI 通过 HTTP 发送指令到本地 relay 服务，再通过 CDP 协议控制你的 Chromium 浏览器。所有网络请求都从你的本机 IP 发出，绕过封锁。

## 架构

```
AI 助手 → HTTP (端口 18792) → relay.py → CDP WebSocket (端口 9222) → 本地 Chromium
```

## 功能特性

- **完整浏览器控制**：导航、点击、输入、滚动、截图、JS 执行
- **标签页管理**：新建、切换、关闭标签页
- **DOM 查询**：通过 CSS 选择器查找元素坐标
- **截图发送到 Telegram**：截图后直接通过 Bot API 发送到 Telegram 聊天
- **认证 Token**：每次启动自动生成，保障安全
- **Chromium 自动启动**：支持正确参数启动 Chromium

## 快速开始

### 1. 启动 Chromium（带远程调试端口）

```bash
chromium --remote-debugging-port=9222 --remote-allow-origins=*
```

> **重要**：必须加 `--remote-allow-origins=*`，否则 WebSocket 连接会被拒绝。

### 2. 安装依赖并启动

```bash
cd browser-relay
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 relay.py
```

或使用启动脚本：

```bash
bash start.sh          # 启动
bash start.sh restart  # 重启
bash start.sh stop     # 停止
```

## API 端点

| 端点 | 说明 |
|------|------|
| `/health` | 健康检查 |
| `/tabs` | 获取所有标签页 |
| `/navigate` | 导航到 URL |
| `/screenshot` | 截图（支持质量参数和全页截图） |
| `/click` | 点击坐标或 CSS 选择器 |
| `/type` | 输入文本 |
| `/keypress` | 发送按键 |
| `/scroll` | 滚动页面 |
| `/evaluate` | 执行 JavaScript |
| `/wait` | 等待元素出现 |
| `/tab/new` | 新建标签页 |
| `/tab/activate` | 切换标签页 |
| `/tab/close` | 关闭标签页 |

## 依赖

- Python 3.8+
- `aiohttp`, `websockets` — 通过 `pip install -r requirements.txt` 安装
- Chromium（需启用 `--remote-debugging-port=9222 --remote-allow-origins=*`）

## 安全说明

- relay 仅监听 `127.0.0.1`（localhost），不会暴露到外部网络
- 每次启动自动生成随机 auth token，保存到 `/tmp/browser-relay-token`，所有 API 请求必须携带 `Authorization: Bearer <token>`
- `/evaluate` 端点允许在浏览器中执行任意 JavaScript，这是自动化所需的设计，但仅应由本地可信调用方使用
- 建议在隔离环境（虚拟机、容器）中运行

## 免责声明

本工具仅用于个人自动化和学习目的。请遵守平台使用条款。作者不对任何滥用行为负责。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "esojourn",
  "slug": "browser-relay-xiaohongshu",
  "displayName": "Browser Relay",
  "latest": {
    "version": "0.2.2",
    "publishedAt": 1771510026099,
    "commit": "https://github.com/openclaw/skills/commit/1610939c13347ced156dd95c13a5ac07c4b6f281"
  },
  "history": []
}
```

### relay.py

```python
#!/usr/bin/env python3
"""
Browser Relay - HTTP API to control Chromium via CDP (Chrome DevTools Protocol)
Connects to Chromium's remote debugging port and exposes simple HTTP endpoints.
"""

import asyncio
import base64
import json
import os
import secrets
import stat
import sys
from pathlib import Path
from urllib.parse import urljoin

import aiohttp
from aiohttp import web, ClientSession, WSMsgType

CDP_HOST = "127.0.0.1"
CDP_PORT = 9222
RELAY_HOST = "127.0.0.1"
RELAY_PORT = 18792
AUTH_TOKEN = secrets.token_urlsafe(32)

# Active CDP websocket connections per tab
_ws_connections: dict[str, aiohttp.ClientWebSocketResponse] = {}
_http_session: ClientSession | None = None
_cmd_id = 0


def next_id():
    global _cmd_id
    _cmd_id += 1
    return _cmd_id


async def get_http_session():
    global _http_session
    if _http_session is None or _http_session.closed:
        _http_session = ClientSession()
    return _http_session


async def get_tabs():
    session = await get_http_session()
    async with session.get(f"http://{CDP_HOST}:{CDP_PORT}/json") as resp:
        tabs = await resp.json()
    return [t for t in tabs if t.get("type") == "page"]


async def get_ws(tab_id: str | None = None):
    """Get or create a CDP websocket for a tab. If tab_id is None, use first tab."""
    if tab_id and tab_id in _ws_connections:
        ws = _ws_connections[tab_id]
        if not ws.closed:
            return ws, tab_id

    tabs = await get_tabs()
    if not tabs:
        raise Exception("No browser tabs found")

    if tab_id:
        tab = next((t for t in tabs if t["id"] == tab_id), None)
        if not tab:
            raise Exception(f"Tab {tab_id} not found")
    else:
        tab = tabs[0]
        tab_id = tab["id"]

    ws_url = tab.get("webSocketDebuggerUrl")
    if not ws_url:
        raise Exception(f"No websocket URL for tab {tab_id}")

    session = await get_http_session()
    ws = await session.ws_connect(ws_url, max_msg_size=50 * 1024 * 1024)
    _ws_connections[tab_id] = ws
    return ws, tab_id


async def cdp_send(method: str, params: dict = None, tab_id: str = None, timeout: float = 30):
    """Send a CDP command and wait for result."""
    ws, tab_id = await get_ws(tab_id)
    msg_id = next_id()
    payload = {"id": msg_id, "method": method}
    if params:
        payload["params"] = params

    await ws.send_json(payload)

    deadline = asyncio.get_event_loop().time() + timeout
    while True:
        remaining = deadline - asyncio.get_event_loop().time()
        if remaining <= 0:
            raise asyncio.TimeoutError(f"CDP command {method} timed out")
        try:
            msg = await asyncio.wait_for(ws.receive(), timeout=remaining)
        except asyncio.TimeoutError:
            raise asyncio.TimeoutError(f"CDP command {method} timed out")

        if msg.type == WSMsgType.TEXT:
            data = json.loads(msg.data)
            if data.get("id") == msg_id:
                if "error" in data:
                    raise Exception(data["error"].get("message", str(data["error"])))
                return data.get("result", {})
        elif msg.type in (WSMsgType.CLOSED, WSMsgType.ERROR):
            _ws_connections.pop(tab_id, None)
            raise Exception("WebSocket closed")


# --- Auth middleware ---

@web.middleware
async def auth_middleware(request, handler):
    if request.path == "/health":
        return await handler(request)
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    if token != AUTH_TOKEN:
        return web.json_response({"error": "unauthorized"}, status=401)
    return await handler(request)


# --- Route handlers ---

async def handle_health(request):
    try:
        tabs = await get_tabs()
        return web.json_response({"status": "ok", "tabs": len(tabs)})
    except Exception:
        return web.json_response({"status": "no_browser"}, status=503)


async def handle_tabs(request):
    tabs = await get_tabs()
    return web.json_response([
        {"id": t["id"], "title": t.get("title", ""), "url": t.get("url", "")}
        for t in tabs
    ])


async def handle_navigate(request):
    body = await request.json()
    url = body["url"]
    tab_id = body.get("tab_id")
    result = await cdp_send("Page.navigate", {"url": url}, tab_id)
    await cdp_send("Page.enable", tab_id=tab_id)
    try:
        await cdp_send("Runtime.evaluate", {
            "expression": "new Promise(r => { if (document.readyState === 'complete') r(); else window.addEventListener('load', r); })",
            "awaitPromise": True
        }, tab_id, timeout=15)
    except Exception:
        pass
    return web.json_response({"ok": True, "frameId": result.get("frameId")})


async def handle_screenshot(request):
    body = await request.json() if request.can_read_body else {}
    tab_id = body.get("tab_id") if body else None
    quality = body.get("quality", 70) if body else 70
    fmt = body.get("format", "jpeg") if body else "jpeg"

    params = {"format": fmt}
    if fmt == "jpeg":
        params["quality"] = quality

    result = await cdp_send("Page.captureScreenshot", params, tab_id)
    return web.json_response({"ok": True, "data": result["data"], "format": fmt})


async def handle_click(request):
    body = await request.json()
    tab_id = body.get("tab_id")

    if "selector" in body:
        js = f"""
        (() => {{
            const el = document.querySelector({json.dumps(body['selector'])});
            if (!el) return null;
            const r = el.getBoundingClientRect();
            return {{x: r.x + r.width/2, y: r.y + r.height/2}};
        }})()
        """
        res = await cdp_send("Runtime.evaluate", {"expression": js, "returnByValue": True}, tab_id)
        val = res.get("result", {}).get("value")
        if not val:
            return web.json_response({"error": "element not found"}, status=404)
        x, y = val["x"], val["y"]
    else:
        x, y = body["x"], body["y"]

    for etype in ["mousePressed", "mouseReleased"]:
        await cdp_send("Input.dispatchMouseEvent", {
            "type": etype, "x": x, "y": y, "button": "left", "clickCount": 1
        }, tab_id)

    return web.json_response({"ok": True, "x": x, "y": y})


async def handle_type(request):
    body = await request.json()
    text = body["text"]
    tab_id = body.get("tab_id")

    if body.get("selector"):
        await handle_click(request)
        await asyncio.sleep(0.1)

    for char in text:
        await cdp_send("Input.dispatchKeyEvent", {
            "type": "keyDown", "text": char, "key": char, "unmodifiedText": char
        }, tab_id)
        await cdp_send("Input.dispatchKeyEvent", {"type": "keyUp", "key": char}, tab_id)

    return web.json_response({"ok": True, "length": len(text)})


async def handle_evaluate(request):
    body = await request.json()
    expression = body["expression"]
    tab_id = body.get("tab_id")
    await_promise = body.get("await_promise", False)

    params = {"expression": expression, "returnByValue": True}
    if await_promise:
        params["awaitPromise"] = True

    result = await cdp_send("Runtime.evaluate", params, tab_id)
    r = result.get("result", {})

    if r.get("subtype") == "error" or result.get("exceptionDetails"):
        return web.json_response({
            "error": result.get("exceptionDetails", {}).get("text", str(r))
        }, status=400)

    return web.json_response({"ok": True, "value": r.get("value"), "type": r.get("type")})


async def handle_scroll(request):
    body = await request.json()
    x = body.get("x", 0)
    y = body.get("y", 0)
    tab_id = body.get("tab_id")

    await cdp_send("Input.dispatchMouseEvent", {
        "type": "mouseWheel", "x": 100, "y": 100, "deltaX": x, "deltaY": y
    }, tab_id)

    return web.json_response({"ok": True})


async def handle_keypress(request):
    body = await request.json()
    key = body["key"]
    tab_id = body.get("tab_id")

    key_map = {
        "Enter": {"key": "Enter", "code": "Enter", "windowsVirtualKeyCode": 13},
        "Tab": {"key": "Tab", "code": "Tab", "windowsVirtualKeyCode": 9},
        "Escape": {"key": "Escape", "code": "Escape", "windowsVirtualKeyCode": 27},
        "Backspace": {"key": "Backspace", "code": "Backspace", "windowsVirtualKeyCode": 8},
    }

    kinfo = key_map.get(key, {"key": key})
    await cdp_send("Input.dispatchKeyEvent", {"type": "keyDown", **kinfo}, tab_id)
    await cdp_send("Input.dispatchKeyEvent", {"type": "keyUp", **kinfo}, tab_id)

    return web.json_response({"ok": True})


async def handle_tab_activate(request):
    body = await request.json()
    tab_id = body["tab_id"]
    session = await get_http_session()
    async with session.get(f"http://{CDP_HOST}:{CDP_PORT}/json/activate/{tab_id}") as resp:
        text = await resp.text()
    return web.json_response({"ok": True, "response": text})


async def handle_tab_new(request):
    body = await request.json() if request.can_read_body else {}
    url = body.get("url", "about:blank") if body else "about:blank"
    session = await get_http_session()
    async with session.get(f"http://{CDP_HOST}:{CDP_PORT}/json/new?{url}") as resp:
        tab = await resp.json()
    return web.json_response({"id": tab["id"], "url": tab.get("url", "")})


async def handle_tab_close(request):
    body = await request.json()
    tab_id = body["tab_id"]
    _ws_connections.pop(tab_id, None)
    session = await get_http_session()
    async with session.get(f"http://{CDP_HOST}:{CDP_PORT}/json/close/{tab_id}") as resp:
        text = await resp.text()
    return web.json_response({"ok": True})


async def handle_wait(request):
    body = await request.json()
    selector = body.get("selector")
    timeout_ms = body.get("timeout", 5000)
    tab_id = body.get("tab_id")

    js = f"""
    new Promise((resolve, reject) => {{
        const sel = {json.dumps(selector)};
        if (document.querySelector(sel)) return resolve(true);
        const obs = new MutationObserver(() => {{
            if (document.querySelector(sel)) {{ obs.disconnect(); resolve(true); }}
        }});
        obs.observe(document.body, {{childList: true, subtree: true}});
        setTimeout(() => {{ obs.disconnect(); reject(new Error('timeout')); }}, {timeout_ms});
    }})
    """
    try:
        await cdp_send("Runtime.evaluate", {
            "expression": js, "awaitPromise": True, "returnByValue": True
        }, tab_id, timeout=timeout_ms / 1000 + 5)
        return web.json_response({"ok": True})
    except Exception as e:
        return web.json_response({"ok": False, "error": str(e)}, status=408)


async def on_cleanup(app):
    for ws in _ws_connections.values():
        await ws.close()
    if _http_session and not _http_session.closed:
        await _http_session.close()


def create_app():
    app = web.Application(middlewares=[auth_middleware])
    app.on_cleanup.append(on_cleanup)

    app.router.add_get("/health", handle_health)
    app.router.add_get("/tabs", handle_tabs)
    app.router.add_post("/navigate", handle_navigate)
    app.router.add_post("/screenshot", handle_screenshot)
    app.router.add_post("/click", handle_click)
    app.router.add_post("/type", handle_type)
    app.router.add_post("/evaluate", handle_evaluate)
    app.router.add_post("/scroll", handle_scroll)
    app.router.add_post("/keypress", handle_keypress)
    app.router.add_post("/tab/activate", handle_tab_activate)
    app.router.add_post("/tab/new", handle_tab_new)
    app.router.add_post("/tab/close", handle_tab_close)
    app.router.add_post("/wait", handle_wait)

    return app


if __name__ == "__main__":
    print(f"\n{'='*50}")
    print(f"  Browser Relay starting")
    print(f"  Listening: http://{RELAY_HOST}:{RELAY_PORT}")
    print(f"  CDP target: {CDP_HOST}:{CDP_PORT}")
    print(f"  Auth token: {AUTH_TOKEN}")
    token_path = Path("/tmp/browser-relay-token")
    token_path.touch(mode=0o600, exist_ok=True)
    token_path.write_text(AUTH_TOKEN)
    os.chmod(token_path, stat.S_IRUSR | stat.S_IWUSR)  # 0600 - owner only
    print(f"{'='*50}\n")
    web.run_app(create_app(), host=RELAY_HOST, port=RELAY_PORT, print=None)
```

### requirements.txt

```text
aiohttp
websockets
```

### start.sh

```shell
#!/bin/bash
# Browser Relay 启动脚本
# 用法: ./start.sh [--restart]

RELAY_DIR="$(cd "$(dirname "$0")" && pwd)"
RELAY_PID_FILE="/tmp/browser-relay.pid"
TOKEN_FILE="/tmp/browser-relay-token"
LOG_FILE="/tmp/relay.log"

# 停止已有进程（仅通过 PID 文件精确停止）
stop_relay() {
    if [ -f "$RELAY_PID_FILE" ]; then
        local pid=$(cat "$RELAY_PID_FILE")
        if kill -0 "$pid" 2>/dev/null; then
            kill "$pid" 2>/dev/null
            # 等待进程退出，最多 5 秒
            for i in $(seq 1 10); do
                kill -0 "$pid" 2>/dev/null || break
                sleep 0.5
            done
            # 如果仍未退出，发送 SIGKILL
            if kill -0 "$pid" 2>/dev/null; then
                kill -9 "$pid" 2>/dev/null
            fi
            echo "已停止旧进程 (PID: $pid)"
        fi
        rm -f "$RELAY_PID_FILE"
    fi
}

# 检查 Chromium CDP 是否可用
check_cdp() {
    if curl -s --connect-timeout 2 "http://127.0.0.1:9222/json" > /dev/null 2>&1; then
        return 0
    else
        echo "⚠ Chromium CDP (端口 9222) 未就绪"
        echo "  请先启动 Chromium: chromium --remote-debugging-port=9222"
        return 1
    fi
}

case "${1:-start}" in
    stop)
        stop_relay
        echo "✓ Relay 已停止"
        exit 0
        ;;
    restart|--restart)
        stop_relay
        ;;
    start)
        # 检查是否已在运行
        if [ -f "$RELAY_PID_FILE" ] && kill -0 "$(cat "$RELAY_PID_FILE")" 2>/dev/null; then
            echo "Relay 已在运行 (PID: $(cat "$RELAY_PID_FILE"))"
            echo "Token: $(cat "$TOKEN_FILE" 2>/dev/null)"
            exit 0
        fi
        ;;
esac

# 前置检查
check_cdp || exit 1

# 启动
cd "$RELAY_DIR"
if [ -d "venv" ]; then
    source venv/bin/activate
fi

nohup python3 -u relay.py > "$LOG_FILE" 2>&1 &
RELAY_PID=$!
echo "$RELAY_PID" > "$RELAY_PID_FILE"

# 等待启动
sleep 2

if kill -0 "$RELAY_PID" 2>/dev/null; then
    TOKEN=$(cat "$TOKEN_FILE" 2>/dev/null)
    echo "✓ Relay 已启动"
    echo "  PID:   $RELAY_PID"
    echo "  端口:  18792"
    echo "  Token: $TOKEN"
    echo "  日志:  $LOG_FILE"
else
    echo "✗ 启动失败，查看日志: $LOG_FILE"
    cat "$LOG_FILE"
    exit 1
fi
```

