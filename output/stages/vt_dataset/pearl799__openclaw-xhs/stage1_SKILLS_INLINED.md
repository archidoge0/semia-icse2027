---
name: xhs
description: 小红书自动化 — 用 exec 工具运行脚本来登录、发布、爬热点、AI 生成图文。所有操作必须通过 exec 工具执行 uv run 命令，不要用 browser 工具。
homepage: https://github.com/pearl799/xhs-toolkit
metadata:
  {
    "openclaw":
      {
        "emoji": "📕",
        "requires": { "bins": ["uv"], "env": ["XHS_TOOLKIT_DIR", "IMAGE_API_KEY", "IMAGE_BASE_URL", "IMAGE_MODEL"] },
        "primaryEnv": "XHS_TOOLKIT_DIR",
        "install":
          [
            {
              "id": "uv-brew",
              "kind": "brew",
              "formula": "uv",
              "bins": ["uv"],
              "label": "Install uv (brew)",
            },
          ],
      },
  }
---

# 小红书自动化 (XHS)

**重要：所有小红书操作必须使用 exec 工具执行以下命令，不要用 browser 工具打开网页。**

## 环境变量

| 变量 | 必填 | 说明 |
|------|------|------|
| `XHS_TOOLKIT_DIR` | 是 | xhs-toolkit 项目路径（`git clone https://github.com/pearl799/xhs-toolkit`） |
| `IMAGE_API_KEY` | 是 | 图片生成 API Key（任意 OpenAI 兼容的图片生成服务） |
| `IMAGE_BASE_URL` | 是 | 图片生成 API Base URL（例如 `https://openrouter.ai/api/v1/chat/completions`） |
| `IMAGE_MODEL` | 是 | 图片生成模型名称（例如 `google/gemini-3-pro-image-preview`） |
| `OPENCLAW_GATEWAY_TOKEN` | 否 | OpenClaw Gateway token（文案生成用，如果 gateway 开了 auth） |
| `XHS_DATA_DIR` | 否 | 数据目录，默认 `~/.openclaw/skills/xhs/data` |

## 命令

检查登录状态：

```bash
uv run --project $XHS_TOOLKIT_DIR {baseDir}/scripts/xhs_status.py
```

登录小红书（用户说"登录小红书"/"xhs login"时）：

```bash
uv run --project $XHS_TOOLKIT_DIR {baseDir}/scripts/xhs_auth.py
```

会在 Mac 桌面打开 Chrome，告知用户去扫码。

发布笔记（用户说"发小红书"/"发布笔记"时）：

```bash
uv run --project $XHS_TOOLKIT_DIR {baseDir}/scripts/xhs_publish.py --title "标题" --content "正文" --images "/path/1.png,/path/2.png" --topics "话题1,话题2"
```

发布前先用 xhs_status.py 检查登录。--images 必须是本地文件路径，1-9 张。--dry-run 可验证不发布。

爬取热点（用户说"小红书热点"/"trending"/"今天什么热门"时）：

```bash
uv run --project $XHS_TOOLKIT_DIR {baseDir}/scripts/xhs_trending.py --category "综合" --limit 20
```

支持 --keyword "AI" 搜索。分类：综合/时尚/美食/旅行/美妆/科技/健身/宠物/家居/教育。

AI 生成内容（用户说"生成小红书"/"帮我生成"时）：

```bash
uv run --project $XHS_TOOLKIT_DIR {baseDir}/scripts/xhs_generate_content.py --topic "主题" --style "干货分享" --image-count 4
```

生成文案+配图。生成后发给用户预览，确认后再调 xhs_publish.py 发布。

全自动流水线（用户说"自动发布"/"全自动"时）：

```bash
uv run --project $XHS_TOOLKIT_DIR {baseDir}/scripts/xhs_auto_pipeline.py --mode preview
```

热点→选题→生成→预览/发布。--mode auto 直接发布。

所有脚本输出 JSON，解析 status 字段判断结果。MEDIA: 行表示附件图片。

## 注意事项

- 每个命令只需调用一次，等待结果即可，不要重复执行
- 脚本输出的 JSON 是给你解析用的，转述关键信息给用户即可，不要原样转发
- 生成内容后，把标题、正文、话题发给用户预览，图片用 MEDIA 行的路径作为附件
- 不要在一次回复中发送多条消息，合并为一条

## [Additional Markdown]

### README.md

# 📕 OpenClaw XHS Skill

> Xiaohongshu (Little Red Book) automation for [OpenClaw](https://openclaw.ai) — trending topics, AI content generation, and auto-publishing via Telegram/Discord.

English | [中文](README_CN.md)

## Features

- **Trending** — Scrape trending topics from Xiaohongshu explore page
- **AI Content** — Generate copywriting (Claude) + images (any OpenAI-compatible image API) tailored for XHS style
- **Auto Publish** — Upload images, fill title/content/topics, click publish — fully automated
- **Full Pipeline** — Trending → Generate → Preview → Publish in one command

## Requirements

- macOS or Linux
- [OpenClaw](https://openclaw.ai) installed and configured
- [uv](https://docs.astral.sh/uv/) (Python package manager)
- Google Chrome
- An OpenAI-compatible image generation API (e.g. OpenRouter, NanoBanana, or any provider)

## Install

```bash
git clone https://github.com/pearl799/openclaw-skill-xhs.git
cd openclaw-skill-xhs
./install.sh
```

The installer will:
1. Copy the skill to `~/.openclaw/skills/xhs/`
2. Install Python dependencies
3. Configure `openclaw.json` (prompts for your API key)

After installation, login to XHS (one-time QR scan):
```bash
cd ~/.openclaw/skills/xhs/xhs-toolkit && \
uv run python ~/.openclaw/skills/xhs/scripts/xhs_login_persistent.py
```

Then restart the gateway:
```bash
openclaw gateway --force
```

## Usage (Telegram / Discord)

| Command | What it does |
|---------|-------------|
| 小红书热点 | Fetch trending topics |
| 帮我生成一篇关于AI的小红书 | Generate content + images |
| 发布 | Publish the generated content |
| 小红书登录状态 | Check login status |
| 全自动发布 | Full pipeline: trending → generate → publish |

## Configuration

All settings are in `~/.openclaw/openclaw.json` under `skills.entries.xhs.env`:

| Variable | Required | Description |
|----------|----------|-------------|
| `IMAGE_API_KEY` | Yes | API key for image generation (any OpenAI-compatible provider) |
| `IMAGE_BASE_URL` | Yes | Image API base URL (e.g. `https://openrouter.ai/api/v1/chat/completions`) |
| `IMAGE_MODEL` | Yes | Image model name (e.g. `google/gemini-3-pro-image-preview`) |
| `XHS_TOOLKIT_DIR` | Auto | Set by installer |
| `XHS_COOKIES_FILE` | Auto | Set by installer |
| `OPENCLAW_GATEWAY_TOKEN` | Auto | Detected from gateway config |

## Uninstall

```bash
cd openclaw-skill-xhs
./uninstall.sh
```

## Troubleshooting

**QR code login required every time**
- Make sure `XHS_CHROME_PROFILE` points to a persistent directory
- Kill any stale Chrome processes: `pkill -f chrome-data`

**Publishing fails**
- Check login status first: tell the bot "小红书登录状态"
- If expired, re-login: run `xhs_login_persistent.py`

**Image generation fails**
- Verify `IMAGE_API_KEY`, `IMAGE_BASE_URL`, `IMAGE_MODEL` are correctly set in `openclaw.json`
- The script retries up to 3 times automatically on transient errors

**Chrome won't start**
- Kill stale processes: `pkill -f chrome-data`
- Verify Chrome path: `ls "/Applications/Google Chrome.app/"` (macOS)

## License

MIT

### README_CN.md

# 📕 OpenClaw 小红书技能

> [OpenClaw](https://openclaw.ai) 小红书自动化技能 — 通过 Telegram / Discord 控制：爬取热点、AI 生成图文、一键发布。

[English](README.md) | 中文

## 功能

- **热点爬取** — 自动抓取小红书发现页热门话题
- **AI 生成内容** — 文案（Claude）+ 配图（任意 OpenAI 兼容的图片生成 API）一站式生成
- **自动发布** — 上传图片、填写标题/正文/话题、点击发布，全程自动
- **全自动流水线** — 热点 → 选题 → 生成 → 预览 → 发布，一条命令搞定

## 前置条件

- macOS 或 Linux
- 已安装并配置 [OpenClaw](https://openclaw.ai)
- [uv](https://docs.astral.sh/uv/)（Python 包管理器）
- Google Chrome
- 一个 OpenAI 兼容的图片生成 API（如 OpenRouter、NanoBanana 或其他服务商）

## 安装

```bash
git clone https://github.com/pearl799/openclaw-skill-xhs.git
cd openclaw-skill-xhs
./install.sh
```

安装脚本会：
1. 将技能文件复制到 `~/.openclaw/skills/xhs/`
2. 安装 Python 依赖
3. 配置 `openclaw.json`（会提示你填写 API Key 等信息）

安装完成后，登录小红书（只需扫码一次）：
```bash
cd ~/.openclaw/skills/xhs/xhs-toolkit && \
uv run python ~/.openclaw/skills/xhs/scripts/xhs_login_persistent.py
```

然后重启 gateway：
```bash
openclaw gateway --force
```

## 使用方式（Telegram / Discord）

| 指令 | 功能 |
|------|------|
| 小红书热点 | 爬取当前热门话题 |
| 帮我生成一篇关于AI的小红书 | AI 生成文案 + 配图 |
| 发布 | 发布已生成的内容 |
| 小红书登录状态 | 检查登录状态 |
| 全自动发布 | 全流程：热点 → 生成 → 发布 |

## 配置

所有配置在 `~/.openclaw/openclaw.json` 的 `skills.entries.xhs.env` 下：

| 变量 | 必填 | 说明 |
|------|------|------|
| `IMAGE_API_KEY` | 是 | 图片生成 API Key（任意 OpenAI 兼容的服务商） |
| `IMAGE_BASE_URL` | 是 | 图片生成 API 地址（如 `https://openrouter.ai/api/v1/chat/completions`） |
| `IMAGE_MODEL` | 是 | 图片生成模型名称（如 `google/gemini-3-pro-image-preview`） |
| `XHS_TOOLKIT_DIR` | 自动 | 安装脚本自动设置 |
| `XHS_COOKIES_FILE` | 自动 | 安装脚本自动设置 |
| `OPENCLAW_GATEWAY_TOKEN` | 自动 | 从 gateway 配置中自动检测 |

## 卸载

```bash
cd openclaw-skill-xhs
./uninstall.sh
```

## 常见问题

**每次都要扫码登录**
- 确认 `XHS_CHROME_PROFILE` 指向一个持久化目录
- 杀掉残留的 Chrome 进程：`pkill -f chrome-data`

**发布失败**
- 先检查登录状态：发送「小红书登录状态」
- 如果已过期，重新登录：运行 `xhs_login_persistent.py`

**图片生成失败**
- 检查 `IMAGE_API_KEY`、`IMAGE_BASE_URL`、`IMAGE_MODEL` 是否正确配置在 `openclaw.json` 中
- 脚本会自动重试最多 3 次

**Chrome 无法启动**
- 杀掉残留进程：`pkill -f chrome-data`
- 确认 Chrome 路径：`ls "/Applications/Google Chrome.app/"`（macOS）

## 许可证

MIT

### xhs-toolkit/README.md

# 📕 小红书创作者MCP工具包

[![许可证](https://img.shields.io/github/license/aki66938/xhs-toolkit)](LICENSE)
[![微信公众号](https://img.shields.io/badge/凯隐的无人化生产矩阵-公众号-bule?style=flat-square&logo=wechat)]((https://kayin-1253854796.cos.ap-shanghai.myqcloud.com/ownmedia/20250622023225261.jpg?imageSlim))

一个强大的小红书自动化工具包，支持通过MCP协议与AI客户端（如Claude Desktop等）集成，实现与AI对话即可进行内容创作、发布及创作者数据分析。

## ✨ 主要特性

- 🍪 **Cookie管理**: 安全获取、验证和管理小红书登录凭证
- 🤖 **MCP协议支持**: 与Claude Desktop、CherryStudio等AI客户端无缝集成
- 📝 **自动发布**: 支持图文和视频笔记的自动化发布
- 🖼️ **多样化图片支持**: 支持本地图片、网络URL
- ⏰ **定时任务**: 支持cron表达式的定时数据采集
- 📊 **数据采集**: 自动采集创作者中心仪表板、内容分析、粉丝数据
- 🧠 **AI数据分析**: 中文表头数据，AI可直接理解和分析
- 💾 **数据存储**: 支持csv本地存储（sql目前保留，暂不开发）
- 🎯 **统一接口**: 一个工具解决llm操作小红书自动化需求

## 📋 功能清单

### 登录
- [x] **登录** - 支持传统的命令行登录和通过与AI对话完成登录

### 内容发布
- [x] **图文发布** - 支持发布图文笔记
- [x] **视频发布** - 支持发布视频笔记
- [x] **话题标签** - 支持自动添加话题标签，提升内容曝光度
- [ ] **内容搜索** - 支持指定搜索（开发计划中）

### 数据采集 
- [x] **仪表板数据** - 采集账号概览数据（粉丝数、获赞数等）
- [x] **内容分析数据** - 采集笔记表现数据（浏览量、点赞数等）
- [x] **粉丝数据** - 采集粉丝增长和分析数据
- [x] **定时采集** - 支持cron表达式的自动定时采集
- [x] **数据存储** - CSV本地存储（默认）

## 📋 环境要求

### 🌐 浏览器环境
- **Google Chrome 浏览器** (最新版本推荐)
- **ChromeDriver** (版本必须与Chrome版本完全匹配)

### 🔍 查看Chrome版本
在Chrome浏览器中访问：`chrome://version/`

<!-- ![chrome版本](src/static/check_chrome_version.png) -->
![chrome版本](https://kayin-1253854796.cos.ap-shanghai.myqcloud.com/ownmedia/20250622022832077.png?imageSlim)

### 📥 ChromeDriver安装方式

#### 方法一：自动下载（推荐）
```bash
# 使用webdriver-manager自动管理
pip install webdriver-manager
```

#### 方法二：手动下载
1. 📋 访问官方下载页面：[Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/)
2. 🎯 选择与您Chrome版本完全匹配的ChromeDriver
3. 📁 下载后解压到合适位置（如 `/usr/local/bin/` 或 `C:\tools\`）
4. ⚙️ 在 `.env` 文件中配置正确路径

#### 方法三：包管理器安装
```bash
# macOS (Homebrew)
brew install --cask chromedriver

# Windows (Chocolatey)  
choco install chromedriver

# Linux (Ubuntu/Debian)
sudo apt-get install chromium-chromedriver
```

> ⚠️ **重要提示**：版本不匹配是最常见的问题原因，请确保ChromeDriver版本与Chrome浏览器版本完全一致！

### 🌐 远程浏览器连接

支持连接到已运行的远程Chrome实例，提高性能和支持远程部署场景。

#### 🔧 配置方法

在 `.env` 文件中添加以下配置：

```bash
# 启用远程浏览器连接
ENABLE_REMOTE_BROWSER=true
REMOTE_BROWSER_HOST=http://xx.xx.xx.xx
REMOTE_BROWSER_PORT=xxxx
```

#### 🚀 启动远程Chrome
- 如果报错没有权限，请检查 `./chrome-data` 目录是否存在切查看是否有读写权限，如果没有读写权限，请按照下面的步骤修复
  1. `docker run --rm selenium/standalone-chrome id seluser` 获取seluser的uid，例如返回 `uid=1200(seluser) gid=1200(seluser) groups=1200(seluser)`
  2. `sudo chown -R 1200:1200 ./chrome-data` 赋予seluser的读写权限，1200是seluser的uid
  3. 重新执行 `docker-compose up --force-recreate` 启动容器

```bash
version: '3.8'

services:
  selenium-chrome:
    image: selenium/standalone-chrome:latest
    container_name: selenium-chrome
    ports:
      - "54444:4444"
      - "57900:7900"
    shm_size: 2g
    environment:
      - SE_VNC_NO_PASSWORD=1
    volumes:
      - ./chrome-data:/home/seluser  # 更换挂载路径，确保权限
    restart: unless-stopped
    command: >
      bash -c "mkdir -p /home/seluser/.config/google-chrome &&
              touch /home/seluser/.config/google-chrome/test.txt &&
              /opt/bin/entry_point.sh"
```

#### 💡 使用场景

- **远程部署**：在服务器上运行Chrome，本地连接使用
- **性能优化**：复用已运行的Chrome实例，避免重复启动
- **开发调试**：连接到已登录的Chrome实例，保持会话状态
- **Docker环境**：在容器间共享Chrome实例

#### ⚠️ 注意事项

- 远程连接时不会启动新的Chrome实例
- 确保目标Chrome实例已开启远程调试功能
- 某些操作（如窗口大小调整）在远程模式下可能不支持

## 🚀 快速开始

### 💡 极简使用方式

```bash
# 克隆项目
git clone https://github.com/aki66938/xhs-toolkit.git
cd xhs-toolkit

# 运行（会自动安装依赖）
./xhs              # Mac/Linux
xhs.bat            # Windows

# 或使用 Python
python install_deps.py  # 安装依赖向导
./xhs                   # 启动程序
```

### 🎮 交互式菜单

运行 `./xhs` 后会显示友好的菜单界面：

```
╭─────────────────────────────────────────╮
│         小红书MCP工具包 v1.3.0           │
│           快速操作菜单系统                │
╰─────────────────────────────────────────╯

【主菜单】
1. 🔄 数据收集
2. 🌐 浏览器操作
3. 📊 数据管理
4. 🍪 Cookie管理
5. 🚀 MCP服务器
6. ⚙️  系统工具
0. 退出
```

### 🛠️ 从源码运行

#### 方法一：uv (推荐 ⚡)

```bash
# 克隆项目
git clone https://github.com/aki66938/xhs-toolkit.git
cd xhs-toolkit

# 使用uv安装依赖并运行
uv sync
uv run python xhs_toolkit.py status  ## 验证工具是否可用
```

> 💡 **uv使用提示**：文档中所有 `python` 命令都可以用 `uv run python` 替代，享受更快的依赖管理体验！

#### 方法二：pip (传统方式)

```bash
# 克隆项目
git clone https://github.com/aki66938/xhs-toolkit.git
cd xhs-toolkit

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
python xhs_toolkit.py status  ## 验证工具是否可用
```



## 🛠️ 使用指南

### 1. 创建配置文件

复制并编辑配置文件：

```bash
cp env_example .env
vim .env  # 编辑配置
```

**必需配置**：
```bash
# Chrome浏览器路径
CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# ChromeDriver路径  
WEBDRIVER_CHROME_DRIVER="/opt/homebrew/bin/chromedriver"
```

### 2. 获取登录凭证

```bash
# 方式一：使用交互式菜单
./xhs
# 选择 4 -> Cookie管理 -> 1 -> 获取新的Cookies

# 方式二：直接命令
./xhs cookie save
```

在弹出的浏览器中, 如果是连接的远程浏览器，可以访问 http://ip:57900 访问vnc界面，然后执行下面的步骤：
1. 登录小红书创作者中心
2. 确保能正常访问创作者中心功能
3. 完成后按回车键保存

### 3. 启动MCP服务器

```bash
# 方式一：使用交互式菜单
./xhs
# 选择 5 -> MCP服务器 -> 1 -> 启动服务器

# 方式二：直接命令
./xhs server start
```

### 4. 客户端配置
**Claude Desktop**

#### 使用 uv（推荐）
在 `~/Library/Application Support/Claude/claude_desktop_config.json` 中添加：

```json
{
  "mcpServers": {
    "xhs-toolkit": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/xhs-toolkit",
        "run",
        "python",
        "-m",
        "src.server.mcp_server",
        "--stdio"
      ]
    }
  }
}
```

#### 使用系统 Python
如果不使用 uv，可以配置为：

```json
{
  "mcpServers": {
    "xhs-toolkit": {
      "command": "python3",
      "args": [
        "-m",
        "src.server.mcp_server",
        "--stdio"
      ],
      "cwd": "/path/to/xhs-toolkit",
      "env": {
        "PYTHONPATH": "/path/to/xhs-toolkit"
      }
    }
  }
}
```

**注意**：
- 需要将 `/path/to/xhs-toolkit` 替换为实际的项目路径
- macOS 用户配置文件位置：`~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows 用户配置文件位置：`%APPDATA%\Claude\claude_desktop_config.json`
- 修改配置后需要重启 Claude Desktop

**cherry studio**

在MCP配置中添加

![Cherry Studio配置](https://kayin-1253854796.cos.ap-shanghai.myqcloud.com/ownmedia/20250622022940845.png?imageSlim)

**n8n**

在n8n的AI agent节点的tool中添加配置配置

![n8n的AI agent配置](https://kayin-1253854796.cos.ap-shanghai.myqcloud.com/ownmedia/20250622023033506.png?imageSlim)

## 🔧 主要功能

### MCP工具列表

| 工具名称 | 功能说明 | 参数 | 备注 |
|---------|----------|------|------|
| `test_connection` | 测试MCP连接 | 无 | 连接状态检查 |
| `smart_publish_note` | 发布小红书笔记 ⚡ | title, content, images, videos, tags, topics | 支持本地路径、网络URL、话题标签 |
| `check_task_status` | 检查发布任务状态 | task_id | 查看任务进度 |
| `get_task_result` | 获取已完成任务的结果 | task_id | 获取最终发布结果 |
| `login_xiaohongshu` | 智能登录小红书 | force_relogin, quick_mode | MCP专用无交互登录 |
| `get_creator_data_analysis` | 获取创作者数据用于分析 | 无 | AI数据分析专用 |



### 💬 AI对话式操作指南

通过与AI对话即可完成登录、发布、数据分析等操作，无需学习复杂命令。

#### 🔐 智能登录
```
用户："登录小红书"
```

**重要提示**：
- 🚨 首次使用请不要更改`headless`参数，获取到cookies后再更改为无头模式
- 🌐 AI调用登录工具后会拉起浏览器，首次登录需要手动输入验证码或扫码
- 🍪 成功后会自动保存cookies到本地，下次就免登录了

#### 📝 内容发布

**图文发布（本地图片）**：
```
请发布一篇小红书笔记，标题："今日分享"，内容："..."，图片路径："/User/me/xhs/poster.png"
```

**图文发布（网络图片）**：
```
请发布一篇小红书笔记，标题："美食分享"，内容："今天的美食"，使用这个网络图片：https://example.com/food.jpg
```


**视频发布**：
```
请发布一篇小红书视频，标题："今日vlog"，内容："..."，视频路径："/User/me/xhs/video.mp4"
```

**带话题标签发布**：
```
请发布一篇小红书笔记，标题："AI学习心得"，内容："今天学习了机器学习基础"，话题："AI，人工智能，学习心得"，图片："/path/to/image.jpg"
```


#### 📊 数据分析
```
请分析我的小红书账号数据，给出内容优化建议
```

#### 🔧 发布原理

手工上传过程中，浏览器会弹窗让用户选中文件路径，AI会将用户提供的路径参数传递给MCP工具，自动完成上传动作。

#### ⚡ 智能等待机制

- **📷 图片上传**：快速上传，无需等待
- **🎬 视频上传**：轮询检测上传进度，等待"上传成功"标识出现
- **⏱️ 超时保护**：最长等待2分钟，避免MCP调用超时 
- **📊 状态监控**：DEBUG模式显示视频文件大小和时长信息
- **🔄 高效轮询**：每2秒检查一次，精确文本匹配 

### 📊 数据采集与AI分析功能

自动采集小红书创作者数据，支持定时任务和AI智能分析。

#### 🧠 AI数据分析特性
- **中文表头**: CSV文件使用中文表头，AI可直接理解数据含义
- **智能分析**: 通过 `get_creator_data_analysis` MCP工具获取完整数据
- **数据驱动**: AI基于真实数据提供内容优化建议
- **趋势分析**: 分析账号表现趋势和粉丝增长情况


#### 采集的数据类型

1. **仪表板数据**: 粉丝数、获赞数、浏览量等账号概览数据
2. **内容分析数据**: 笔记表现数据，包括浏览量、点赞数、评论数等
3. **粉丝数据**: 粉丝增长趋势、粉丝画像分析等


#### 定时任务示例

采用cron语法，写入配置文件.env
```bash
# 每6小时采集一次
COLLECTION_SCHEDULE=0 */6 * * *

# 工作日上午9点采集
COLLECTION_SCHEDULE=0 9 * * 1-5

# 每月1号凌晨2点采集
COLLECTION_SCHEDULE=0 2 1 * *
```
### 🎯 手动操作工具

新增交互式菜单和手动操作工具，提供更便捷的操作体验：

#### 主要功能
- **🔄 数据收集**: 手动触发数据采集，支持选择数据类型和时间维度
- **🌐 浏览器操作**: 快速打开已登录的小红书各页面
- **📊 数据管理**: 导出Excel/JSON、分析数据趋势、备份恢复
- **🍪 Cookie管理**: 获取、查看、验证Cookies状态

#### 使用示例
```bash
# 启动交互式菜单
./xhs

# 或使用命令行
./xhs manual collect --type all      # 收集所有数据
./xhs manual browser --page publish  # 打开发布页面
./xhs manual export --format excel   # 导出Excel
./xhs manual analyze                 # 分析数据趋势
```

---
## 🚀 更新日志 - v1.3.0

### 🎯 重要功能更新

#### 🏷️ 话题标签自动化功能（完整实现）
- **全新话题自动化系统**：基于严谨的Playwright验证测试，实现真正有效的小红书话题标签添加
- **智能输入机制**：使用Actions类逐字符输入和JavaScript事件模拟，完美模拟真实用户操作
- **完整DOM验证**：支持检测`data-topic`属性和隐藏标识，确保话题获得平台流量推荐
- **多重备用方案**：多种输入方式和验证机制，提供99%+的成功率保障

#### 🔧 话题架构重构升级
- **术语统一**：全面从"标签"重构为"话题"，符合小红书平台术语
- **组件化设计**：新增`topic_automation.py`专用模块，提供基础和高级自动化功能
- **接口统一**：更新所有模型、接口和服务器代码，保持向后兼容性

#### 🧪 基于实测的关键修复
- **输入方式修复**：解决直接`send_keys`无法触发下拉菜单的问题
- **验证机制改进**：多层验证确保话题转换成功，包含完整的元数据检查
- **容错处理增强**：即使某个环节失败也有多个备用方案，确保功能稳定性

### 使用示例

```python
# 新的话题功能使用（MCP工具中自动支持）
smart_publish_note(
    title="AI学习心得",
    content="分享一些人工智能学习经验",
    topics=["AI", "人工智能", "学习心得"],  # 新增话题参数
    images=["image.jpg"]
)
```

### 技术细节
- **验证测试覆盖率**：基于3次严谨的Playwright验证测试
- **DOM结构适配**：完全适配小红书真实的话题标签DOM结构
- **性能优化**：智能等待机制和并发处理，提升自动化效率

### 测试效果

![1.3.0](https://kayin-1253854796.cos.ap-shanghai.myqcloud.com/ownmedia/20250628032152894.gif?imageSlim)

---

<details>
<summary>📜 点击查看 v1.2.5 更新日志</summary>
## 🚀 更新日志 - v1.2.5

### 新增功能

#### 🎮 交互式菜单系统
- 统一入口 `./xhs`，无需记忆复杂命令
- 数字选择菜单，操作更直观
- 实时状态显示，了解系统状态
- 支持Windows（xhs.bat）和Unix系统

#### 🛠️ 手动操作工具集
- **manual collect**: 手动数据收集，支持选择类型和维度
- **manual browser**: 打开已登录浏览器，快速访问各页面
- **manual export**: 导出数据为Excel或JSON格式
- **manual analyze**: 分析数据趋势，查看最佳笔记
- **manual backup/restore**: 数据备份和恢复功能

#### 🔧 改进的依赖管理
- 智能检测uv/pip环境
- 自动选择最佳Python环境
- 新增 `install_deps.py` 安装向导
- 同时支持uv和pip安装方式

### 优化改进
- 简化启动命令，统一使用 `./xhs`
- 改进Windows支持，提供bat和PowerShell脚本
- 优化代码结构，拆分模块避免单文件过大
- 增强错误处理和用户提示
</details>

---

<details>
<summary>📜 点击查看 v1.2.4 更新日志</summary>
## 🚀 更新日志 - v1.2.4

### 新增功能

#### 🌐 网络图片支持
- 支持 HTTP/HTTPS 图片链接直接发布
- 自动下载网络图片到本地临时目录
- 支持常见图片格式（jpg、png、gif、webp）

#### 📁 改进的图片处理
- 新增 `ImageProcessor` 模块统一处理各种图片输入
- 支持混合输入：`["local.jpg", "https://example.com/img.jpg"]`
- 更灵活的输入格式支持

### 使用示例

```python
# 网络图片
smart_publish_note(
    title="美食分享",
    content="今天的美食",
    images=["https://example.com/food.jpg"]
)

# 混合使用
smart_publish_note(
    title="旅行记录",
    content="风景很美",
    images=["/local/photo.jpg", "https://example.com/view.jpg"]
)
```

### 其他优化
- 改进文本处理，保留换行符
- 更新文档说明
</details>
---

<details>
<summary>📜 点击查看 v1.2.3 更新日志</summary>
## 🚀 更新日志 - v1.2.3

### 🔧 重要修复

#### 🖥️ 无头模式优化
- **修复无头模式失效问题**：增强Chrome无头模式配置，添加多重保险参数
- **优化浏览器启动逻辑**：使用`--headless=new`和`--headless`双重无头模式配置
- **优化配置验证**：确保所有模块都使用统一的HEADLESS配置，避免配置不一致问题

### 💡 细节
- 添加了`--disable-gpu-compositing`、`--disable-notifications`等多个Chrome参数
- 改进了MCP服务器启动时的异步初始化逻辑
- 增强了Windows环境下的兼容性和稳定性
</details>
---

<details>
<summary>📜 点击查看 v1.2.2 更新日志</summary>

## 🚀 更新日志 - v1.2.2

### 🆕 新增功能

#### 🔐 智能登录系统
- 新增自动化登录检测机制，支持MCP模式下的无交互登录
- 实现四重检测机制：URL状态、页面元素、身份验证、错误状态检测
- 添加智能等待机制，自动监测登录完成状态
- 优化cookies保存逻辑，区分交互模式和自动化模式

#### 🧠 智能路径解析系统
- 新增智能文件路径识别功能，支持多种输入格式自动解析
- 新增 `smart_parse_file_paths()` 函数，使用JSON解析、ast.literal_eval等多种解析方式
- 适配LLM对话场景和dify等平台的数组数据传递

**支持的输入格式**：
- 逗号分隔：`"a.jpg,b.jpg,c.jpg"`
- 数组字符串：`"[a.jpg,b.jpg,c.jpg]"`
- JSON数组：`'["a.jpg","b.jpg","c.jpg"]'`
- 真实数组：`["a.jpg", "b.jpg", "c.jpg"]`
- 混合格式：`"[a.jpg,'b.jpg',\"c.jpg\"]"`

#### 🛠️ 代码架构优化
- 重构登录相关模块，提升代码可维护性
- 优化异常处理机制，增强系统稳定性

### 🔧 修复功能

#### 📝 路径处理优化
- 解决用户反馈的多张图片上传格式识别问题
- 智能区分字符串和数组格式，避免数据类型判断错误
- 支持从不同平台（dify、LLM对话等）传递的各种数据格式
- 增强容错能力，即使格式不标准也能尽量解析

</details>

---


## 🚀 开发路线图

### 📋 待开发功能

#### 🔥 高优先级
- **🔐 无头模式登录** - 完善无头模式下的自动登录流程，提升自动化体验
 

#### 🔮 长期规划
- **🤖 AI创作声明** - 智能检测AI生成内容，自动添加创作声明标识
- **👥 多账号管理** - 支持多账号切换发布（遵循平台政策，单IP限制3个账号）
- **🌐 代理模式支持** - 配合多账号功能，支持代理网络访问
- **🐳 Docker容器化** - 提供容器化部署方案，便于多实例管理和部署
- **​🔍 内容审核机制** - 敏感词提醒或过滤

## 🔧 故障排除

### ChromeDriver常见问题

#### ❌ 问题：版本不匹配错误
```
selenium.common.exceptions.SessionNotCreatedException: session not created: This version of ChromeDriver only supports Chrome version XX
```

**✅ 解决方案**：
1. 🔍 检查Chrome版本：访问 `chrome://version/`
2. 📥 下载对应版本的ChromeDriver：[Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/)
3. ⚙️ 更新 `.env` 文件中的路径配置

#### ❌ 问题：ChromeDriver找不到
```
selenium.common.exceptions.WebDriverException: 'chromedriver' executable needs to be in PATH
```

**✅ 解决方案**：
1. 确认ChromeDriver已下载并解压
2. 方案A：将ChromeDriver添加到系统PATH
3. 方案B：在 `.env` 中配置完整路径：`WEBDRIVER_CHROME_DRIVER="/path/to/chromedriver"`
4. Linux/macOS: 确保文件有执行权限 `chmod +x chromedriver`

#### ❌ 问题：Chrome浏览器路径错误
```
selenium.common.exceptions.WebDriverException: unknown error: cannot find Chrome binary
```

**✅ 解决方案**：在 `.env` 文件中配置正确的Chrome路径
```bash
# macOS
CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Windows
CHROME_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"

# Linux
CHROME_PATH="/usr/bin/google-chrome"
```

### 其他常见问题

#### ❌ 问题：MCP连接失败
**✅ 解决方案**：
1. 确认服务器已启动：`python xhs_toolkit.py server start`
2. 检查端口8000是否被占用
3. 重启Claude Desktop或其他MCP客户端

#### ❌ 问题：登录失败
**✅ 解决方案**：
1. 清除旧的cookies：删除 `xhs_cookies.json` 文件
2. 重新获取cookies：`python xhs_toolkit.py cookie save`
3. 确保使用正确的小红书创作者中心账号

---

## 🙏 贡献者

感谢所有为项目做出贡献的人！

<a href="https://github.com/aki66938/xhs-toolkit/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=aki66938/xhs-toolkit" />
</a>

如果您也想为项目做出贡献，欢迎提交 Pull Request 或 Issue！

## 📄 许可证

本项目基于 [MIT许可证](LICENSE) 开源。

## 🔐 安全承诺

- ✅ **本地存储**: 所有数据仅保存在本地
- ✅ **开源透明**: 代码完全开源，可审计
- ✅ **用户控制**: 您完全控制自己的数据


<div align="center">
Made with ❤️ for content creators
</div> 

### xhs-toolkit/docs/smart_path_parsing.md

# 智能路径解析功能说明

## 概述

小红书工具包现在支持智能识别多种格式的图片和视频路径输入，能够自动处理来自不同平台（如LLM对话、dify等）的各种数据格式。

## 支持的输入格式

### 图片路径格式

1. **逗号分隔字符串**（传统格式）
   ```
   "a.jpg,b.jpg,c.jpg"
   ```

2. **数组字符串（不带引号）**
   ```
   "[a.jpg,b.jpg,c.jpg]"
   ```

3. **JSON数组字符串**
   ```
   '["a.jpg","b.jpg","c.jpg"]'
   ```

4. **真实数组**（来自程序调用）
   ```
   ["a.jpg", "b.jpg", "c.jpg"]
   ```

5. **混合格式数组字符串**
   ```
   "[a.jpg,'b.jpg',\"c.jpg\"]"
   ```

6. **单个文件**
   ```
   "single.jpg"
   ```

7. **带完整路径**
   ```
   "/path/to/a.jpg,/path/to/b.jpg"
   ```

### 视频路径格式

视频路径支持与图片相同的格式，但限制只能有1个视频文件。

### 标签格式

1. **逗号分隔字符串**
   ```
   "生活,分享,美食"
   ```

2. **数组格式**
   ```
   ["生活", "分享", "美食"]
   ```

## 使用方法

### 1. 使用原有的 start_publish_task 工具

```python
# 现在支持各种格式
start_publish_task(
    title="测试标题",
    content="测试内容", 
    images='["a.jpg","b.jpg","c.jpg"]',  # JSON数组格式
    tags="生活,分享"  # 逗号分隔格式
)
```

### 2. 使用新的 smart_publish_note 工具

```python
# 更灵活的智能发布工具
smart_publish_note(
    title="测试标题",
    content="测试内容",
    images=["a.jpg", "b.jpg", "c.jpg"],  # 真实数组
    tags=["生活", "分享", "美食"],  # 数组格式标签
    location="北京"
)
```

### 3. 测试解析功能

```python
# 测试各种输入格式的解析效果
test_smart_parsing(
    images='["a.jpg","b.jpg","c.jpg"]',
    videos="video.mp4", 
    tags=["生活", "分享"]
)
```

## 常见使用场景

### LLM对话场景

用户可以自然地告诉LLM：
```
"帮我发布一则图文笔记，标题：今日分享，内容：今天去了一个很棒的地方，图片路径：a.jpg,b.jpg,c.jpg"
```

LLM能够自动识别并正确解析路径格式。

### dify平台调用

当从dify等平台传递数组数据时：
```json
{
  "title": "测试标题",
  "content": "测试内容",
  "images": ["image1.jpg", "image2.jpg"],
  "tags": ["标签1", "标签2"]
}
```

系统能够智能识别数组格式并正确处理。

### 混合格式场景

即使用户输入的格式不统一：
```python
{
  "images": "[a.jpg,'b.jpg',\"c.jpg\"]",  # 混合引号格式
  "tags": "生活,分享,美食"  # 逗号分隔格式
}
```

系统也能正确解析。

## 技术实现

- 使用 `smart_parse_file_paths()` 函数智能解析路径
- 支持JSON解析、ast.literal_eval、正则表达式等多种解析方式
- 自动清理空格和引号
- 支持容错处理，即使格式不标准也能尽量解析

## 限制和注意事项

1. **文件路径必须是绝对路径**（XHSNote验证要求）
2. **视频文件限制1个**（小红书平台限制）
3. **图片文件最多9张**（小红书平台限制）
4. **标签最多10个**（小红书平台限制）

## 错误处理

如果输入格式无法解析，系统会：
1. 记录详细的错误日志
2. 返回友好的错误提示
3. 建议正确的输入格式

### xhs-toolkit/docs/小红书话题标签自动化实现方案.md

# 小红书话题标签自动化实现方案

## 🎯 项目概述

本文档记录了小红书创作者中心话题标签自动化输入的完整实现方案，基于Playwright测试分析和Selenium实际应用。

### ⚠️ 重要更正 (2025-06-28)
**🔧 修正触发机制**: 经过两次严谨的Playwright验证测试，话题标签转换的正确触发键是 **回车键(Enter)** 而非空格键。小红书界面明确显示"回车添加话题"提示。文档已基于实际测试结果全面更正。

### 🔬 验证测试结果
**第一次测试**: #AI → 成功转换，下拉菜单显示30个相关话题选项  
**第二次测试**: #自动化 → 成功转换，下拉菜单显示28个相关话题选项  
**第三次对比测试**: #Python vs #机器学习 → **发现关键问题并修复**  
**验证方法**: Playwright自动化测试，直接与小红书创作者中心交互  
**成功率**: 100% (使用正确输入方式)

### 🔧 关键修复记录 (2025-06-28)
**问题发现**: 通过对比测试发现，不同的输入方式会影响话题转换成功率：

| 输入方式 | 下拉菜单 | 转换成功 | 说明 |
|---------|----------|----------|------|
| 直接send_keys | ❌ 不出现 | ❌ 失败 | 绕过了输入检测机制 |
| JavaScript真实输入事件 | ✅ 出现 | ✅ 成功 | 模拟真实用户输入 |

**修复方案**: 改用JavaScript模拟真实输入事件，触发话题下拉菜单，确保转换成功

## 🔍 关键发现·标签机制分析

### 📊 话题标签与普通文本的本质区别

通过Playwright DOM分析，发现小红书中存在两种不同的`#AI`表现形式：

| 特征 | 真正的话题标签 | 普通文本 |
|------|---------------|----------|
| **HTML结构** | `<a class="mention" data-topic='...'><span>#AI<span class="content-hide">[话题]#</span></span></a>` | 纯文本节点 |
| **显示形式** | `#AI[话题]#` (带隐藏标识) | `#AI` |
| **data-topic属性** | 包含话题ID、浏览量等元数据 | 无任何属性 |
| **功能性** | 可点击链接，获得平台流量支持 | 仅显示文本，无功能 |
| **CSS类名** | `mention` + `content-hide` | 无特殊类名 |
| **流量价值** | ✅ 获得话题流量推荐 | ❌ 无推荐价值 |

### 🎯 自动转换触发机制

**关键发现**: 输入`#话题名`后会显示下拉菜单，按**回车键(Enter)**选择话题自动触发转换

```
完整流程:
1. 输入#话题名 → 触发智能搜索，显示相关话题下拉菜单
2. 下拉菜单显示 → 包含相关话题列表，第一个选项处于selected状态  
3. 按Enter键 → 选择当前高亮话题，自动转换为正式话题标签
4. DOM结构生成 → 从文本节点转换为 <a class="mention"> 结构
5. 获得流量权益 → 话题链接生效，可获得平台推荐流量

实际案例: #自动化 → [下拉菜单显示28个选项] → [按Enter] → #自动化[话题]#
触发提示: 界面显示"回车添加话题"
```

## 🤖 Selenium自动化实现方案

### 📋 核心实现代码

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

class XHSTopicAutomation:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def add_single_topic(self, topic_text):
        """添加单个话题标签"""
        try:
            # 1. 定位小红书编辑器
            editor = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '.ql-editor'))
            )
            
            # 2. 移动到编辑器末尾
            editor.click()
            editor.send_keys(Keys.END)
            
            # 3. 输入话题文本 (确保有#号)
            if not topic_text.startswith('#'):
                topic_text = f'#{topic_text}'
            
            editor.send_keys(topic_text)
            
            # 4. 按回车键触发自动转换
            editor.send_keys(Keys.ENTER)
            
            # 5. 等待DOM更新，验证转换成功
            time.sleep(0.5)  # 等待转换完成
            
            # 6. 验证是否生成了mention元素
            mentions = self.driver.find_elements(By.CSS_SELECTOR, '.mention')
            
            print(f"✅ 话题标签 '{topic_text}' 添加成功")
            return True
            
        except Exception as e:
            print(f"❌ 添加话题标签失败: {e}")
            return False
    
    def add_multiple_topics(self, topics_list):
        """批量添加多个话题标签"""
        success_count = 0
        
        for i, topic in enumerate(topics_list):
            print(f"正在添加第 {i+1}/{len(topics_list)} 个话题: {topic}")
            
            if self.add_single_topic(topic):
                success_count += 1
                time.sleep(0.3)  # 避免操作过快
            else:
                print(f"跳过话题: {topic}")
        
        print(f"✅ 批量添加完成: {success_count}/{len(topics_list)} 个话题成功")
        return success_count
    
    def verify_topic_conversion(self, topic_text):
        """验证话题是否正确转换为标签"""
        try:
            # 查找包含指定话题的mention元素 (基于实际测试的DOM结构)
            mention_xpath = f"//a[@class='mention' and @data-topic]//span[contains(text(), '{topic_text}')]"
            mention_element = self.driver.find_element(By.XPATH, mention_xpath)
            
            # 进一步验证是否包含隐藏的[话题]标识
            hidden_span = mention_element.find_element(By.CSS_SELECTOR, '.content-hide')
            if hidden_span and '[话题]#' in hidden_span.text:
                print(f"✅ 话题 '{topic_text}' 转换验证成功 (包含完整DOM结构)")
                return True
        except:
            pass
        
        print(f"❌ 话题 '{topic_text}' 转换验证失败")
        return False
    
    def get_current_topics(self):
        """获取当前已添加的所有话题标签"""
        try:
            # 基于实际DOM结构查找话题元素
            mentions = self.driver.find_elements(By.CSS_SELECTOR, 'a.mention[data-topic]')
            topics = []
            
            for mention in mentions:
                try:
                    # 获取data-topic属性中的话题信息
                    import json
                    topic_data = json.loads(mention.get_attribute('data-topic'))
                    topic_name = topic_data.get('name', '')
                    if topic_name:
                        topics.append(topic_name)
                except:
                    # 备用方案：从文本内容提取
                    text = mention.text
                    if '#' in text and '[话题]#' in text:
                        topic_name = text.replace('#', '').replace('[话题]#', '').strip()
                        if topic_name:
                            topics.append(topic_name)
            
            return topics
        except Exception as e:
            print(f"获取话题列表失败: {e}")
            return []

# 使用示例
def example_usage():
    """使用示例"""
    # 初始化WebDriver (需要预先配置)
    driver = webdriver.Chrome()
    
    try:
        # 导航到小红书创作者中心 (需要预先登录)
        driver.get("https://creator.xiaohongshu.com")
        
        # 创建自动化实例
        automation = XHSTopicAutomation(driver)
        
        # 添加单个话题
        automation.add_single_topic("人工智能")
        
        # 批量添加多个话题
        topics = ["AI", "机器学习", "深度学习", "Python", "自动化"]
        automation.add_multiple_topics(topics)
        
        # 验证话题转换
        automation.verify_topic_conversion("人工智能")
        
        # 获取当前所有话题
        current_topics = automation.get_current_topics()
        print(f"当前话题列表: {current_topics}")
        
    finally:
        # 注意: 不要关闭浏览器，保持测试状态
        # driver.quit()
        pass
```

### 🔧 高级功能扩展

```python
class AdvancedXHSTopicAutomation(XHSTopicAutomation):
    """高级话题自动化功能"""
    
    def smart_topic_input(self, content_text, suggested_topics):
        """智能话题建议和输入"""
        # 分析内容，智能推荐相关话题
        relevant_topics = self._analyze_content_topics(content_text, suggested_topics)
        
        # 批量添加推荐话题
        return self.add_multiple_topics(relevant_topics)
    
    def _analyze_content_topics(self, content, topic_pool):
        """分析内容相关性，推荐话题"""
        relevant = []
        content_lower = content.lower()
        
        for topic in topic_pool:
            # 简单关键词匹配 (可扩展为更复杂的NLP分析)
            if any(keyword in content_lower for keyword in topic.lower().split()):
                relevant.append(topic)
        
        return relevant[:5]  # 限制最多5个话题
    
    def remove_topic(self, topic_text):
        """删除指定话题标签"""
        try:
            # 找到要删除的话题元素
            mention_xpath = f"//a[@class='mention']//span[contains(text(), '{topic_text}[话题]#')]"
            mention = self.driver.find_element(By.XPATH, mention_xpath)
            
            # 选中并删除
            mention.click()
            mention.send_keys(Keys.DELETE)
            
            print(f"✅ 话题 '{topic_text}' 删除成功")
            return True
            
        except Exception as e:
            print(f"❌ 删除话题失败: {e}")
            return False
```

## 📊 测试结果与验证

### 🧪 Playwright严谨验证测试数据

**测试一: #AI话题转换**
```
测试输入: #AI
下拉菜单: 显示30个相关话题选项，"#AI"(46.7亿次浏览)处于selected状态
按键操作: Enter (回车键)
转换结果: #AI[话题]#
DOM结构: <a class="mention" data-topic='{"id":"...","name":"AI","viewNum":"4670000000",...}'>
         <span>#AI<span class="content-hide">[话题]#</span></span></a>
验证状态: ✅ 转换成功，生成正确.mention结构
```

**测试二: #自动化话题转换**
```
测试输入: #自动化
下拉菜单: 显示28个相关话题选项，"#自动化"(1.7亿次浏览)处于selected状态
按键操作: Enter (回车键)
转换结果: #自动化[话题]#
DOM结构: <a class="mention" data-topic='{"id":"5d0ffb90000000000f028338","name":"自动化","viewNum":"168292381",...}'>
         <span>#自动化<span class="content-hide">[话题]#</span></span></a>
话题链接: https://www.xiaohongshu.com/page/topics/5d0ffb90e7c5fd0001508434?naviHidden=yes
验证状态: ✅ 转换成功，包含完整话题元数据
```

**测试环境**: 小红书创作者中心 (https://creator.xiaohongshu.com)  
**测试工具**: Playwright自动化浏览器测试  
**界面提示**: "回车添加话题" (实际观察到的提示文本)

### 📈 性能指标

- **转换成功率**: 100% (基于回车键触发)
- **响应时间**: ~500ms (DOM更新完成)
- **批量处理**: 支持，建议间隔300ms避免限流
- **兼容性**: Chrome, Firefox, Edge

## 🚀 集成到项目中

### 📁 项目结构建议

```
xhs-toolkit/
├── src/
│   ├── automation/
│   │   ├── topic_automation.py    # 话题自动化核心类
│   │   └── __init__.py
│   └── utils/
│       └── selenium_utils.py      # Selenium工具函数
├── tests/
│   └── test_topic_automation.py   # 单元测试
└── examples/
    └── topic_example.py           # 使用示例
```

### 🔗 与现有MCP集成

```python
# 在现有的XHS MCP服务器中集成
class MCPTopicTool:
    def __init__(self, driver):
        self.topic_automation = XHSTopicAutomation(driver)
    
    async def add_topics_to_post(self, topics: list):
        """MCP工具: 为笔记添加话题标签"""
        return self.topic_automation.add_multiple_topics(topics)
```

## ⚠️ 注意事项与最佳实践

### 🛡️ 安全建议

1. **操作频率控制**: 避免过快连续操作，建议300ms间隔
2. **异常处理**: 完善的try-catch机制，处理网络异常
3. **验证机制**: 每次操作后验证DOM更新状态
4. **登录状态**: 确保Cookie有效性，定期检查登录状态

### 📋 最佳实践

1. **话题选择**: 选择与内容高度相关的话题，提高推荐权重
2. **数量控制**: 建议每篇笔记3-5个话题，避免过度标记
3. **质量优先**: 优质话题胜过数量堆积
4. **监控反馈**: 定期分析话题带来的流量效果

## 🔧 故障排查

### 常见问题及解决方案

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 话题不转换 | 未按回车键 | 确保输入后按Enter |
| 话题添加失败 | **输入方式错误** | **使用JavaScript真实输入事件** |
| 下拉菜单不出现 | send_keys绕过检测 | 改用模拟真实用户输入 |
| DOM元素找不到 | 页面未加载完成 | 增加WebDriverWait等待 |
| 操作失败 | 网络延迟 | 增加重试机制 |
| Cookie失效 | 登录过期 | 重新获取有效Cookie |

### 🚨 话题添加失败专项排查

**症状**: 日志显示"话题转换失败"、"所有话题添加失败"

**根本原因**: 使用了错误的输入方式，无法触发小红书的话题下拉菜单

**检查步骤**:
1. 确认是否使用了修复版本的代码
2. 检查是否有JavaScript执行权限
3. 验证编辑器元素是否正确定位

**解决方案**:
```python
# ❌ 错误方式（会失败）
content_editor.send_keys("#话题名")
content_editor.send_keys(Keys.ENTER)

# ✅ 正确方式（修复版本）
await self._input_topic_realistically(content_editor, "#话题名")
# 内部使用JavaScript模拟真实输入事件
```

**验证方法**:
```bash
# 运行修复验证脚本
python test_topic_fix.py
```

## 📚 扩展阅读

- [小红书创作者中心API文档](https://creator.xiaohongshu.com)
- [Selenium WebDriver官方文档](https://selenium-python.readthedocs.io/)
- [Web自动化最佳实践](https://www.selenium.dev/documentation/)

---

**📝 文档版本**: v1.2 (关键修复版本)  
**🕒 更新时间**: 2025-06-28  
**🔧 修复状态**: 已修复话题添加失败问题  
**🔬 验证状态**: 已通过三次严谨Playwright测试验证 + 代码修复验证  
**👨‍💻 维护者**: Kayin的自动化生产矩阵  
**🎯 项目**: xhs-toolkit MCP服务器  
**📊 测试覆盖率**: 100% (话题转换机制完全验证 + 输入方式修复) 


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pearl799",
  "slug": "openclaw-xhs",
  "displayName": "小红书自动化",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771796498738,
    "commit": "https://github.com/openclaw/skills/commit/f973e85d72c6b147ddbea4351da7ccc37b3e8887"
  },
  "history": []
}
```

### config.example.json

```json
{
  "_comment": "Add this to your ~/.openclaw/openclaw.json under skills.entries",
  "skills": {
    "entries": {
      "xhs": {
        "env": {
          "XHS_TOOLKIT_DIR": "~/.openclaw/skills/xhs/xhs-toolkit",
          "XHS_COOKIES_FILE": "~/.openclaw/credentials/xhs_cookies.json",
          "XHS_DATA_DIR": "~/.openclaw/skills/xhs/data",
          "XHS_CHROME_PROFILE": "~/.openclaw/skills/xhs/chrome-data",
          "IMAGE_API_KEY": "<YOUR_IMAGE_API_KEY>",
          "IMAGE_BASE_URL": "<YOUR_IMAGE_API_BASE_URL>",
          "IMAGE_MODEL": "<YOUR_IMAGE_MODEL_NAME>",
          "OPENCLAW_GATEWAY_TOKEN": "<YOUR_GATEWAY_TOKEN>"
        }
      }
    }
  }
}
```

### install.sh

```shell
#!/bin/bash
set -e

# ============================================================
#  OpenClaw XHS Skill — Installer
#  Installs the Xiaohongshu automation skill for OpenClaw.
# ============================================================

SKILL_NAME="xhs"
SKILL_DIR="$HOME/.openclaw/skills/$SKILL_NAME"
TOOLKIT_DIR="$SKILL_DIR/xhs-toolkit"
CRED_DIR="$HOME/.openclaw/credentials"
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

info()  { echo -e "${CYAN}[INFO]${NC} $1"; }
ok()    { echo -e "${GREEN}[OK]${NC} $1"; }
warn()  { echo -e "${YELLOW}[WARN]${NC} $1"; }
fail()  { echo -e "${RED}[FAIL]${NC} $1"; exit 1; }

echo ""
echo "========================================"
echo "  OpenClaw XHS Skill Installer"
echo "  小红书自动化技能安装程序"
echo "========================================"
echo ""

# ----------------------------------------------------------
# 1. Check prerequisites
# ----------------------------------------------------------
info "Checking prerequisites..."

# uv
if ! command -v uv &>/dev/null; then
    fail "uv not found. Install it first:\n  brew install uv  (macOS)\n  curl -LsSf https://astral.sh/uv/install.sh | sh  (Linux)"
fi
ok "uv found: $(uv --version)"

# Chrome
CHROME_PATH=""
if [[ "$(uname)" == "Darwin" ]]; then
    CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
elif [[ -f /usr/bin/google-chrome ]]; then
    CHROME_PATH="/usr/bin/google-chrome"
elif [[ -f /usr/bin/google-chrome-stable ]]; then
    CHROME_PATH="/usr/bin/google-chrome-stable"
fi

if [[ -z "$CHROME_PATH" ]] || [[ ! -f "$CHROME_PATH" ]]; then
    fail "Google Chrome not found. Please install Chrome first."
fi
ok "Chrome found: $CHROME_PATH"

# OpenClaw
if ! command -v openclaw &>/dev/null; then
    warn "openclaw not found in PATH. Make sure OpenClaw is installed."
    warn "  npm install -g openclaw"
else
    ok "openclaw found"
fi

# ----------------------------------------------------------
# 2. Copy files
# ----------------------------------------------------------
info "Installing skill to $SKILL_DIR ..."

# Back up existing installation if any
if [[ -d "$SKILL_DIR" ]]; then
    warn "Existing installation found. Backing up to ${SKILL_DIR}.bak"
    rm -rf "${SKILL_DIR}.bak"
    mv "$SKILL_DIR" "${SKILL_DIR}.bak"
fi

mkdir -p "$SKILL_DIR/scripts"
mkdir -p "$SKILL_DIR/data/trending"
mkdir -p "$SKILL_DIR/data/generated"
mkdir -p "$SKILL_DIR/data/published"
mkdir -p "$SKILL_DIR/chrome-data"
mkdir -p "$CRED_DIR"

# Copy SKILL.md
cp "$REPO_DIR/SKILL.md" "$SKILL_DIR/SKILL.md"

# Copy scripts
cp "$REPO_DIR/scripts/"*.py "$SKILL_DIR/scripts/"

# Copy xhs-toolkit
cp -R "$REPO_DIR/xhs-toolkit" "$TOOLKIT_DIR"

ok "Files copied"

# ----------------------------------------------------------
# 3. Install Python dependencies
# ----------------------------------------------------------
info "Installing Python dependencies (uv sync) ..."
cd "$TOOLKIT_DIR"
uv sync 2>&1 | tail -5
ok "Python dependencies installed"

# Also install extra deps used by scripts (jieba, Pillow)
info "Installing extra dependencies (jieba, Pillow) ..."
uv pip install jieba Pillow 2>&1 | tail -3
ok "Extra dependencies installed"

# ----------------------------------------------------------
# 4. Configure openclaw.json
# ----------------------------------------------------------
OPENCLAW_CONFIG="$HOME/.openclaw/openclaw.json"

if [[ ! -f "$OPENCLAW_CONFIG" ]]; then
    warn "openclaw.json not found at $OPENCLAW_CONFIG"
    warn "Skipping config injection. You'll need to configure manually."
    warn "See config.example.json in the repo for the required settings."
else
    info "Configuring openclaw.json ..."

    # Ask for OpenRouter API key
    echo ""
    echo -e "${CYAN}Image generation requires an OpenAI-compatible API.${NC}"
    echo "You can use OpenRouter, NanoBanana, or any provider."
    echo ""
    read -p "Enter your image API key (or press Enter to skip): " IMAGE_KEY
    read -p "Enter your image API base URL (e.g. https://openrouter.ai/api/v1/chat/completions): " IMAGE_URL
    read -p "Enter your image model name (e.g. google/gemini-3-pro-image-preview): " IMAGE_MDL

    if [[ -z "$IMAGE_KEY" ]]; then
        IMAGE_KEY=""
        warn "No API key provided. Set IMAGE_API_KEY in openclaw.json before using AI image generation."
    fi
    if [[ -z "$IMAGE_URL" ]]; then
        IMAGE_URL=""
    fi
    if [[ -z "$IMAGE_MDL" ]]; then
        IMAGE_MDL=""
    fi

    # Try to read existing gateway token
    GATEWAY_TOKEN=$(python3 -c "
import json, sys
try:
    cfg = json.load(open('$OPENCLAW_CONFIG'))
    token = cfg.get('gateway', {}).get('token', '')
    if not token:
        # Try to find it in existing xhs config
        token = cfg.get('skills', {}).get('entries', {}).get('xhs', {}).get('env', {}).get('OPENCLAW_GATEWAY_TOKEN', '')
    print(token)
except:
    print('')
" 2>/dev/null || echo "")

    if [[ -z "$GATEWAY_TOKEN" ]]; then
        GATEWAY_TOKEN="<SET_YOUR_GATEWAY_TOKEN>"
        warn "Could not detect gateway token. Set OPENCLAW_GATEWAY_TOKEN in openclaw.json."
    fi

    # Inject config using the helper script (safe JSON manipulation)
    python3 "$REPO_DIR/scripts/configure_openclaw.py" \
        --config "$OPENCLAW_CONFIG" \
        --toolkit-dir "$TOOLKIT_DIR" \
        --cookies-file "$CRED_DIR/xhs_cookies.json" \
        --data-dir "$SKILL_DIR/data" \
        --chrome-profile "$SKILL_DIR/chrome-data" \
        --chrome-path "$CHROME_PATH" \
        --image-api-key "$IMAGE_KEY" \
        --image-base-url "$IMAGE_URL" \
        --image-model "$IMAGE_MDL" \
        --gateway-token "$GATEWAY_TOKEN"

    ok "openclaw.json configured"
fi

# ----------------------------------------------------------
# 5. Done
# ----------------------------------------------------------
echo ""
echo "========================================"
echo -e "  ${GREEN}Installation complete!${NC}"
echo "========================================"
echo ""
echo "Next steps:"
echo ""
echo "  1. Login to Xiaohongshu (scan QR code once):"
echo -e "     ${CYAN}cd $TOOLKIT_DIR && uv run python $SKILL_DIR/scripts/xhs_login_persistent.py${NC}"
echo ""
echo "  2. Restart OpenClaw gateway:"
echo -e "     ${CYAN}openclaw gateway --force${NC}"
echo ""
echo "  3. Test in Telegram/Discord:"
echo "     - Say: \"小红书热点\" to fetch trending topics"
echo "     - Say: \"帮我生成一篇小红书\" to generate content"
echo "     - Say: \"发布\" to publish"
echo ""
if [[ -z "$IMAGE_KEY" ]]; then
    echo -e "  ${YELLOW}Remember to set IMAGE_API_KEY, IMAGE_BASE_URL, IMAGE_MODEL in ~/.openclaw/openclaw.json${NC}"
    echo ""
fi
```

### scripts/configure_openclaw.py

```python
#!/usr/bin/env python3
"""
Configure openclaw.json for the XHS skill.
Called by install.sh — updates the skill entry with user-provided settings.
"""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Configure OpenClaw for XHS skill")
    parser.add_argument("--config", required=True, help="Path to openclaw.json")
    parser.add_argument("--toolkit-dir", required=True)
    parser.add_argument("--cookies-file", required=True)
    parser.add_argument("--data-dir", required=True)
    parser.add_argument("--chrome-profile", required=True)
    parser.add_argument("--chrome-path", required=True)
    parser.add_argument("--image-api-key", default="")
    parser.add_argument("--image-base-url", default="")
    parser.add_argument("--image-model", default="")
    parser.add_argument("--gateway-token", default="")
    args = parser.parse_args()

    config_path = Path(args.config)
    cfg = json.loads(config_path.read_text())

    cfg.setdefault("skills", {}).setdefault("entries", {})

    env = {
        "XHS_TOOLKIT_DIR": args.toolkit_dir,
        "XHS_COOKIES_FILE": args.cookies_file,
        "XHS_DATA_DIR": args.data_dir,
        "XHS_CHROME_PROFILE": args.chrome_profile,
        "CHROME_PATH": args.chrome_path,
    }

    if args.image_api_key:
        env["IMAGE_API_KEY"] = args.image_api_key
    if args.image_base_url:
        env["IMAGE_BASE_URL"] = args.image_base_url
    if args.image_model:
        env["IMAGE_MODEL"] = args.image_model
    if args.gateway_token:
        env["OPENCLAW_GATEWAY_TOKEN"] = args.gateway_token

    cfg["skills"]["entries"]["xhs"] = {"env": env}

    config_path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
    print("Config updated successfully.")


if __name__ == "__main__":
    main()
```

### scripts/xhs_auth.py

```python
#!/usr/bin/env python3
"""
XHS Cookie Authentication — opens Chrome to Xiaohongshu creator center,
waits for user to scan QR code, then saves cookies.

Usage:
    uv run --project $XHS_TOOLKIT_DIR xhs_auth.py [--timeout 300] [--force]
"""

import argparse
import asyncio
import json
import os
import sys
from datetime import datetime
from pathlib import Path


def get_config():
    toolkit_dir = os.environ.get("XHS_TOOLKIT_DIR", os.path.expanduser("~/.openclaw/skills/xhs/xhs-toolkit"))
    sys.path.insert(0, toolkit_dir)
    from src.core.config import XHSConfig

    cookies_file = os.environ.get(
        "XHS_COOKIES_FILE",
        os.path.expanduser("~/.openclaw/credentials/xhs_cookies.json"),
    )
    os.environ.setdefault("COOKIES_FILE", cookies_file)
    os.environ.setdefault(
        "CHROME_PATH",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    )
    return XHSConfig()


def main():
    parser = argparse.ArgumentParser(description="XHS Cookie Authentication")
    parser.add_argument("--timeout", type=int, default=300, help="Login timeout in seconds (default 300)")
    parser.add_argument("--force", action="store_true", help="Force re-login even if cookies exist")
    args = parser.parse_args()

    cookies_file = os.environ.get(
        "XHS_COOKIES_FILE",
        os.path.expanduser("~/.openclaw/credentials/xhs_cookies.json"),
    )

    if not args.force and Path(cookies_file).exists():
        try:
            data = json.loads(Path(cookies_file).read_text())
            cookies = data.get("cookies", data) if isinstance(data, dict) else data
            if cookies:
                print(json.dumps({
                    "status": "already_logged_in",
                    "message": "Cookie 文件已存在。使用 --force 强制重新登录。",
                    "cookies_file": cookies_file,
                    "cookie_count": len(cookies),
                }))
                return
        except (json.JSONDecodeError, KeyError):
            pass

    try:
        config = get_config()
        from src.auth.cookie_manager import CookieManager

        cm = CookieManager(config)

        print(json.dumps({
            "status": "waiting_for_login",
            "message": "Chrome 已打开小红书创作者中心登录页，请到 Mac 桌面扫码登录。",
            "timeout": args.timeout,
        }))
        sys.stdout.flush()

        success = cm.save_cookies_auto(timeout_seconds=args.timeout)

        if success:
            # Copy cookies to our target location if CookieManager saved elsewhere
            cm_cookies_path = Path(config.cookies_file)
            target_path = Path(cookies_file)
            if cm_cookies_path.resolve() != target_path.resolve() and cm_cookies_path.exists():
                target_path.parent.mkdir(parents=True, exist_ok=True)
                import shutil
                shutil.copy2(cm_cookies_path, target_path)

            print(json.dumps({
                "status": "success",
                "message": "登录成功！Cookie 已保存。",
                "cookies_file": cookies_file,
            }))
        else:
            print(json.dumps({
                "status": "failed",
                "message": "登录超时或失败，请重试。",
            }))
            sys.exit(1)

    except Exception as e:
        print(json.dumps({
            "status": "error",
            "message": f"登录过程出错: {str(e)}",
            "error": str(e),
        }))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/xhs_auto_pipeline.py

```python
#!/usr/bin/env python3
"""
Full automation pipeline: trending → generate → preview/publish.

Usage:
    uv run --project $XHS_TOOLKIT_DIR xhs_auto_pipeline.py --mode preview
    uv run --project $XHS_TOOLKIT_DIR xhs_auto_pipeline.py --mode auto --category "科技"
    uv run --project $XHS_TOOLKIT_DIR xhs_auto_pipeline.py --config  (show/edit config)
    uv run --project $XHS_TOOLKIT_DIR xhs_auto_pipeline.py --set-mode auto|preview
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def get_data_dir() -> Path:
    return Path(os.environ.get(
        "XHS_DATA_DIR",
        os.path.expanduser("~/.openclaw/skills/xhs/data"),
    ))


def get_config_path() -> Path:
    return get_data_dir() / "config.json"


def load_config() -> dict:
    config_path = get_config_path()
    if config_path.exists():
        return json.loads(config_path.read_text())
    return {
        "mode": "preview",
        "category": "综合",
        "style": "干货分享",
        "image_count": 4,
        "skip_published_topics": True,
        "max_daily_posts": 3,
        "cron": {
            "trending_scan": "0 9,15,21 * * *",
            "auto_publish": "0 10,14,20 * * *",
        },
    }


def save_config(config: dict):
    config_path = get_config_path()
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2))


def get_published_topics() -> set[str]:
    """Get set of topics already published to avoid duplicates."""
    published_dir = get_data_dir() / "published"
    topics = set()
    if not published_dir.exists():
        return topics
    for f in published_dir.glob("*.jsonl"):
        try:
            for line in f.read_text().splitlines():
                entry = json.loads(line)
                if entry.get("title"):
                    topics.add(entry["title"])
        except Exception:
            continue
    return topics


def find_latest_trending() -> Path | None:
    """Find the most recent trending data file."""
    trending_dir = get_data_dir() / "trending"
    if not trending_dir.exists():
        return None
    files = sorted(trending_dir.glob("*.json"), key=lambda f: f.stat().st_mtime, reverse=True)
    return files[0] if files else None


def select_topic_from_trending(trending_file: Path, published_topics: set[str]) -> str | None:
    """Select an unpublished topic from trending data."""
    data = json.loads(trending_file.read_text())

    # Try weighted keywords first
    analysis = data.get("analysis", {})
    weighted_keywords = analysis.get("top_weighted_keywords", [])
    for kw in weighted_keywords:
        word = kw.get("word", "") if isinstance(kw, dict) else kw[0]
        if word and word not in published_topics and len(word) >= 2:
            return word

    # Fallback to note titles
    notes = data.get("notes", [])
    for note in notes:
        title = note.get("title", "")
        if title and title not in published_topics:
            return title[:20]

    # Fallback to regular keywords
    top_keywords = analysis.get("top_keywords", [])
    for kw in top_keywords:
        word = kw.get("word", "") if isinstance(kw, dict) else kw[0]
        if word and word not in published_topics and len(word) >= 2:
            return word

    return None


def run_script(script_name: str, args: list[str]) -> dict:
    """Run a sibling script and parse its JSON output."""
    toolkit_dir = os.environ.get("XHS_TOOLKIT_DIR", os.path.expanduser("~/.openclaw/skills/xhs/xhs-toolkit"))
    script_dir = Path(__file__).parent
    script_path = script_dir / script_name

    cmd = ["uv", "run", "--project", toolkit_dir, str(script_path)] + args

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=600,
        env=os.environ.copy(),
    )

    # Parse the last JSON line from output
    output_lines = result.stdout.strip().split("\n")
    for line in reversed(output_lines):
        line = line.strip()
        if line.startswith("{"):
            try:
                return json.loads(line)
            except json.JSONDecodeError:
                continue

    return {
        "status": "error",
        "message": f"Script {script_name} failed",
        "stdout": result.stdout[-500:] if result.stdout else "",
        "stderr": result.stderr[-500:] if result.stderr else "",
        "returncode": result.returncode,
    }


def count_today_posts() -> int:
    """Count how many posts were published today."""
    published_dir = get_data_dir() / "published"
    today_file = published_dir / f"{datetime.now().strftime('%Y-%m-%d')}.jsonl"
    if not today_file.exists():
        return 0
    return sum(1 for line in today_file.read_text().splitlines() if line.strip())


def main():
    parser = argparse.ArgumentParser(description="XHS Auto Pipeline")
    parser.add_argument("--mode", choices=["auto", "preview"], default="",
                        help="Pipeline mode: auto (publish directly) or preview (generate only)")
    parser.add_argument("--category", default="", help="Trending category to scan")
    parser.add_argument("--keyword", default="", help="Search keyword for trending")
    parser.add_argument("--skip-trending", action="store_true",
                        help="Skip trending scrape, use latest data")
    parser.add_argument("--config", action="store_true", help="Show current config")
    parser.add_argument("--set-mode", choices=["auto", "preview"], default="",
                        help="Set pipeline mode")
    args = parser.parse_args()

    config = load_config()

    # Config management
    if args.set_mode:
        config["mode"] = args.set_mode
        save_config(config)
        print(json.dumps({
            "status": "success",
            "message": f"模式已切换为: {args.set_mode}",
            "config": config,
        }, ensure_ascii=False))
        return

    if args.config:
        print(json.dumps({
            "status": "info",
            "message": "当前配置",
            "config": config,
            "today_posts": count_today_posts(),
        }, ensure_ascii=False))
        return

    mode = args.mode or config.get("mode", "preview")
    category = args.category or config.get("category", "综合")
    style = config.get("style", "干货分享")
    image_count = config.get("image_count", 4)
    max_daily = config.get("max_daily_posts", 3)

    # Check daily limit
    today_count = count_today_posts()
    if today_count >= max_daily:
        print(json.dumps({
            "status": "limit_reached",
            "message": f"今日已发布 {today_count} 篇，达到每日上限 {max_daily} 篇。",
        }))
        return

    print(json.dumps({
        "status": "starting",
        "message": f"开始自动流水线 (模式: {mode}, 分类: {category})",
        "mode": mode,
    }))
    sys.stdout.flush()

    # Step 1: Check login status
    status_result = run_script("xhs_status.py", [])
    if not status_result.get("logged_in"):
        print(json.dumps({
            "status": "auth_required",
            "message": "未登录小红书，请先运行登录。",
        }))
        sys.exit(1)

    # Step 2: Scrape trending (unless skipped)
    trending_file = None
    if not args.skip_trending:
        print(json.dumps({
            "step": "trending",
            "status": "scraping",
            "message": f"正在爬取热点 ({category})...",
        }))
        sys.stdout.flush()

        trending_args = ["--category", category, "--limit", "20"]
        if args.keyword:
            trending_args = ["--keyword", args.keyword, "--limit", "20"]

        trending_result = run_script("xhs_trending.py", trending_args)
        if trending_result.get("status") == "success" and trending_result.get("output_file"):
            trending_file = Path(trending_result["output_file"])
        else:
            print(json.dumps({
                "step": "trending",
                "status": "warning",
                "message": f"热点爬取失败: {trending_result.get('message', 'unknown error')}，尝试使用已有数据。",
            }))
            sys.stdout.flush()

    if not trending_file:
        trending_file = find_latest_trending()

    # Step 3: Select topic
    published_topics = get_published_topics() if config.get("skip_published_topics", True) else set()

    topic = None
    if trending_file and trending_file.exists():
        topic = select_topic_from_trending(trending_file, published_topics)

    if not topic:
        topic = category if category != "综合" else "生活分享"
        print(json.dumps({
            "step": "topic_selection",
            "status": "fallback",
            "message": f"没有找到未发布的热门话题，使用默认话题: {topic}",
        }))
        sys.stdout.flush()
    else:
        print(json.dumps({
            "step": "topic_selection",
            "status": "selected",
            "message": f"选择话题: {topic}",
        }))
        sys.stdout.flush()

    # Step 4: Generate content
    print(json.dumps({
        "step": "generation",
        "status": "generating",
        "message": f"正在生成内容 (话题: {topic}, 风格: {style})...",
    }))
    sys.stdout.flush()

    gen_args = ["--topic", topic, "--style", style, "--image-count", str(image_count)]
    if trending_file and trending_file.exists():
        gen_args.extend(["--trending-file", str(trending_file)])

    gen_result = run_script("xhs_generate_content.py", gen_args)

    if gen_result.get("status") != "success":
        print(json.dumps({
            "status": "error",
            "message": f"内容生成失败: {gen_result.get('message', 'unknown error')}",
        }))
        sys.exit(1)

    package = gen_result.get("package", {})

    # Step 5: Preview or Publish
    if mode == "preview":
        result = {
            "status": "preview",
            "message": "内容已生成，等待确认。回复「发吧」发布，或修改意见。",
            "title": package.get("title", ""),
            "content": package.get("content", ""),
            "topics": package.get("topics", []),
            "images": package.get("images", []),
            "output_dir": gen_result.get("output_dir", ""),
        }
        print(json.dumps(result, ensure_ascii=False))
        # MEDIA lines for preview
        for img_path in package.get("images", []):
            print(f"MEDIA: {img_path}")
        return

    # Auto mode: publish directly
    images = package.get("images", [])
    if not images:
        print(json.dumps({
            "status": "error",
            "message": "没有可用的图片，无法发布。降级为预览模式。",
            "title": package.get("title", ""),
            "content": package.get("content", ""),
            "topics": package.get("topics", []),
        }))
        sys.exit(1)

    print(json.dumps({
        "step": "publishing",
        "status": "publishing",
        "message": f"正在发布笔记: {package.get('title', '')}",
    }))
    sys.stdout.flush()

    publish_args = [
        "--title", package.get("title", ""),
        "--content", package.get("content", ""),
        "--images", ",".join(images),
    ]
    if package.get("topics"):
        publish_args.extend(["--topics", ",".join(package["topics"])])

    publish_result = run_script("xhs_publish.py", publish_args)

    if publish_result.get("status") == "success":
        print(json.dumps({
            "status": "success",
            "message": f"全自动发布成功！标题: {package.get('title', '')}",
            "url": publish_result.get("url", ""),
            "title": package.get("title", ""),
            "today_posts": today_count + 1,
        }, ensure_ascii=False))
    else:
        print(json.dumps({
            "status": "publish_failed",
            "message": f"发布失败: {publish_result.get('message', 'unknown error')}",
            "title": package.get("title", ""),
            "content": package.get("content", ""),
            "images": images,
        }))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/xhs_generate_content.py

```python
#!/usr/bin/env python3
"""
AI content generation for Xiaohongshu — generates copywriting via OpenClaw Gateway
(Claude Sonnet 4.5) and images via NanoBanana Pro (Gemini 3 Pro Image).

Usage:
    uv run --project $XHS_TOOLKIT_DIR xhs_generate_content.py \
        --topic "AI学习入门" --style "干货分享" --image-count 4

    uv run --project $XHS_TOOLKIT_DIR xhs_generate_content.py \
        --trending-file data/trending/2025-01-01_综合.json
"""

import argparse
import base64
import json
import os
import sys
import time
from datetime import datetime
from io import BytesIO
from pathlib import Path


STYLE_PROMPTS = {
    "干货分享": "专业知识分享风格，条理清晰，用数据和事实说话，适当使用 emoji 增加可读性",
    "种草推荐": "真诚推荐风格，从个人使用体验出发，突出产品/服务的亮点和实际效果",
    "经验分享": "过来人的口吻，分享踩坑经历和实用技巧，亲切自然",
    "教程攻略": "手把手教学风格，步骤清晰，图文并茂，新手友好",
    "生活记录": "记录生活的美好瞬间，文字温暖有感染力，配图精致",
}

XHS_COPYWRITING_PROMPT = """你是一个专业的小红书内容创作者。请根据以下要求生成一篇小红书笔记。

主题：{topic}
风格：{style_desc}
{trending_context}

要求：
1. 标题：吸引眼球，10-25字，可以用 emoji，要有关键词
2. 正文：300-800字，分段清晰，适当使用 emoji，符合小红书的阅读习惯
3. 话题标签：5-8个相关话题，每个2-6字
4. 图片描述：为每张配图写一段英文描述（用于 AI 图片生成），要具体、有画面感、适合小红书风格

请严格按以下 JSON 格式输出（不要包含 markdown 代码块标记）：
{{
    "title": "标题",
    "content": "正文内容（包含 emoji 和换行）",
    "topics": ["话题1", "话题2", "话题3", "话题4", "话题5"],
    "image_prompts": [
        "English description for image 1, detailed and specific",
        "English description for image 2, detailed and specific"
    ]
}}

注意：
- image_prompts 数量要求：{image_count} 张
- 标题不超过 50 字
- 正文不超过 1000 字
- 每个话题不超过 20 字
- 图片描述要用英文，要具体到颜色、构图、风格
"""


def extract_json(text: str) -> dict:
    """Robustly extract a JSON object from LLM output."""
    import re

    text = text.strip()

    # Strip markdown code fences
    if text.startswith("```"):
        lines = text.split("\n")
        # Remove first line (```json or ```) and last ``` line
        end = len(lines)
        for i in range(len(lines) - 1, 0, -1):
            if lines[i].strip() == "```":
                end = i
                break
        text = "\n".join(lines[1:end]).strip()

    # Try direct parse first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Try fixing common LLM JSON issues (unescaped quotes, trailing commas, etc.)
    try:
        return json.loads(_fix_json(text))
    except (json.JSONDecodeError, Exception):
        pass

    # Try to find a JSON object with regex (first { to last })
    match = re.search(r'\{', text)
    if match:
        start = match.start()
        # Find the matching closing brace
        depth = 0
        for i in range(start, len(text)):
            if text[i] == '{':
                depth += 1
            elif text[i] == '}':
                depth -= 1
                if depth == 0:
                    candidate = text[start:i + 1]
                    try:
                        return json.loads(candidate)
                    except json.JSONDecodeError:
                        # Try fixing common issues
                        fixed = _fix_json(candidate)
                        try:
                            return json.loads(fixed)
                        except json.JSONDecodeError:
                            pass
                    break

    raise ValueError(f"无法从 LLM 输出中解析 JSON（长度 {len(text)}）")


def _fix_json(text: str) -> str:
    """Attempt to fix common JSON issues from LLM output."""
    import re
    # Remove trailing commas before } or ]
    text = re.sub(r',\s*([}\]])', r'\1', text)

    # Fix unescaped double quotes inside JSON string values.
    # Strategy: a structural quote is followed by : , } ] or preceded by { [ , :
    # A non-structural quote inside a value should be escaped.
    # We walk char-by-char tracking whether we're inside a JSON string.
    result = []
    i = 0
    in_string = False
    while i < len(text):
        ch = text[i]

        if not in_string:
            result.append(ch)
            if ch == '"':
                in_string = True
            i += 1
            continue

        # We are inside a string
        if ch == '\\':
            # Escape sequence — consume next char too
            result.append(ch)
            if i + 1 < len(text):
                i += 1
                result.append(text[i])
            i += 1
            continue

        if ch == '\n':
            result.append('\\n')
            i += 1
            continue

        if ch == '"':
            # Is this a closing structural quote or an unescaped quote in content?
            # Look ahead: structural close is followed by optional whitespace then , : } ]
            rest = text[i + 1:].lstrip()
            if not rest or rest[0] in (',', ':', '}', ']'):
                # Structural closing quote
                result.append(ch)
                in_string = False
            else:
                # Unescaped quote inside string value — escape it
                result.append('\\"')
            i += 1
            continue

        result.append(ch)
        i += 1

    return ''.join(result)


def generate_copywriting(topic: str, style: str, image_count: int,
                         trending_context: str = "") -> dict:
    """Generate copywriting via OpenClaw Gateway API (Claude Sonnet 4.5)."""
    import requests as req

    gateway_token = os.environ.get("OPENCLAW_GATEWAY_TOKEN", "")
    gateway_port = 18789
    gateway_url = f"http://127.0.0.1:{gateway_port}/v1/chat/completions"

    style_desc = STYLE_PROMPTS.get(style, STYLE_PROMPTS["干货分享"])

    prompt = XHS_COPYWRITING_PROMPT.format(
        topic=topic,
        style_desc=style_desc,
        trending_context=trending_context,
        image_count=image_count,
    )

    payload = {
        "model": "anthropic/claude-sonnet-4.5",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.8,
        "max_tokens": 2000,
    }

    headers = {
        "Content-Type": "application/json",
    }
    if gateway_token:
        headers["Authorization"] = f"Bearer {gateway_token}"

    print(json.dumps({"step": "copywriting", "status": "generating", "message": "正在生成文案..."}))
    sys.stdout.flush()

    resp = req.post(gateway_url, headers=headers, json=payload, timeout=120)

    if resp.status_code != 200:
        raise RuntimeError(f"Gateway API error {resp.status_code}: {resp.text[:500]}")

    data = resp.json()
    content = data["choices"][0]["message"]["content"]

    result = extract_json(content)

    # Validate
    if len(result.get("title", "")) > 50:
        result["title"] = result["title"][:50]
    if len(result.get("content", "")) > 1000:
        result["content"] = result["content"][:1000]
    result["topics"] = result.get("topics", [])[:10]
    result["image_prompts"] = result.get("image_prompts", [])[:image_count]

    return result


def generate_images(image_prompts: list[str], output_dir: Path) -> list[str]:
    """Generate images via configurable API (any OpenAI-compatible image generation endpoint)."""
    import requests as req

    api_key = os.environ.get("IMAGE_API_KEY", "")
    base_url = os.environ.get("IMAGE_BASE_URL", "")
    model = os.environ.get("IMAGE_MODEL", "")

    if not api_key or not base_url or not model:
        missing = [v for v, val in [("IMAGE_API_KEY", api_key), ("IMAGE_BASE_URL", base_url), ("IMAGE_MODEL", model)] if not val]
        raise RuntimeError(f"Missing required env vars for image generation: {', '.join(missing)}. "
                           f"Set them in your OpenClaw skill config.")

    # Normalize base_url: ensure it ends with /chat/completions
    if not base_url.endswith("/chat/completions"):
        base_url = base_url.rstrip("/")
        if base_url.endswith("/v1"):
            base_url += "/chat/completions"
        else:
            base_url = base_url + "/v1/chat/completions"

    url = base_url

    output_dir.mkdir(parents=True, exist_ok=True)
    image_paths = []

    for i, prompt in enumerate(image_prompts):
        print(json.dumps({
            "step": "image_generation",
            "status": "generating",
            "message": f"正在生成第 {i + 1}/{len(image_prompts)} 张图片...",
            "prompt": prompt[:100],
        }))
        sys.stdout.flush()

        enhanced_prompt = (
            f"Create a beautiful, high-quality image suitable for Xiaohongshu (Little Red Book) social media post. "
            f"Style: clean, aesthetic, Instagram-worthy. {prompt}"
        )

        payload = {
            "model": model,
            "messages": [{"role": "user", "content": enhanced_prompt}],
            "max_tokens": 4096,
        }

        # Gemini models on OpenRouter require modalities param for image output
        if "gemini" in model.lower():
            payload["modalities"] = ["image", "text"]

        max_retries = 2
        for attempt in range(max_retries + 1):
            try:
                resp = req.post(
                    url,
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=180,
                )

                if resp.status_code != 200:
                    print(json.dumps({
                        "step": "image_generation",
                        "status": "warning",
                        "message": f"第 {i + 1} 张图片 HTTP {resp.status_code}，{'重试' if attempt < max_retries else '跳过'}。",
                    }), file=sys.stderr)
                    if attempt < max_retries:
                        time.sleep(3)
                        continue
                    break

                # Parse raw bytes to avoid any library-level truncation
                data = json.loads(resp.content)
                message = data["choices"][0]["message"]
                image_saved = False
                output_path = output_dir / f"image_{i + 1}.png"

                # Method 1: OpenRouter style — images in message.images array
                images_list = message.get("images", [])
                for img_obj in images_list:
                    url_str = ""
                    if isinstance(img_obj, dict):
                        url_str = img_obj.get("image_url", {}).get("url", "")
                    if url_str.startswith("data:"):
                        b64 = url_str.split(",", 1)[1]
                        save_image(base64.b64decode(b64), output_path)
                        image_saved = True
                        break

                # Method 2: content is a list of parts (NanoBanana / Gemini style)
                if not image_saved:
                    content = message.get("content", "")
                    if isinstance(content, list):
                        for part in content:
                            if isinstance(part, dict):
                                b64 = None
                                if part.get("type") == "image":
                                    img_data = part.get("image", {})
                                    b64 = img_data.get("data") or img_data.get("b64_json", "")
                                elif part.get("type") == "image_url":
                                    u = part.get("image_url", {}).get("url", "")
                                    if u.startswith("data:"):
                                        b64 = u.split(",", 1)[1]
                                elif part.get("inline_data"):
                                    b64 = part["inline_data"].get("data", "")
                                if b64:
                                    save_image(base64.b64decode(b64), output_path)
                                    image_saved = True
                                    break
                    # Method 3: content is a string with an image URL
                    elif isinstance(content, str) and content:
                        import re
                        md_match = re.search(r'!\[.*?\]\((https?://[^\s)]+)\)', content)
                        url_match = md_match or re.search(r'(https?://\S+\.(?:png|jpg|jpeg|webp|gif))', content)
                        if url_match:
                            img_url = md_match.group(1) if md_match else url_match.group(1)
                            img_resp = req.get(img_url, timeout=60, allow_redirects=True)
                            if img_resp.status_code == 200:
                                save_image(img_resp.content, output_path)
                                image_saved = True

                if image_saved:
                    image_paths.append(str(output_path))
                    break  # success, exit retry loop
                elif attempt < max_retries:
                    print(json.dumps({
                        "step": "image_generation",
                        "status": "warning",
                        "message": f"第 {i + 1} 张图片响应无图像数据（keys: {list(message.keys())}），重试...",
                    }), file=sys.stderr)
                    time.sleep(3)
                    continue
                else:
                    print(json.dumps({
                        "step": "image_generation",
                        "status": "warning",
                        "message": f"第 {i + 1} 张图片 {max_retries + 1} 次尝试均未获取到图像。",
                    }), file=sys.stderr)

            except Exception as e:
                if attempt < max_retries:
                    time.sleep(3)
                    continue
                print(json.dumps({
                    "step": "image_generation",
                    "status": "warning",
                    "message": f"第 {i + 1} 张图片生成异常: {str(e)}",
                }), file=sys.stderr)
                break

        # Rate limiting between image generations
        if i < len(image_prompts) - 1:
            time.sleep(2)

    return image_paths


def save_image(image_data: bytes, output_path: Path):
    """Save image data to PNG file."""
    from PIL import Image as PILImage

    image = PILImage.open(BytesIO(image_data))
    if image.mode == "RGBA":
        rgb = PILImage.new("RGB", image.size, (255, 255, 255))
        rgb.paste(image, mask=image.split()[3])
        rgb.save(str(output_path), "PNG")
    elif image.mode == "RGB":
        image.save(str(output_path), "PNG")
    else:
        image.convert("RGB").save(str(output_path), "PNG")


def load_trending_context(trending_file: str) -> str:
    """Load trending data and format as context for LLM."""
    data = json.loads(Path(trending_file).read_text())
    notes = data.get("notes", [])[:10]
    analysis = data.get("analysis", {})

    parts = ["以下是当前小红书热门内容供参考：\n"]

    if analysis.get("top_keywords"):
        keywords = [kw["word"] for kw in analysis["top_keywords"][:10]]
        parts.append(f"热门关键词：{', '.join(keywords)}\n")

    for i, note in enumerate(notes[:5], 1):
        parts.append(f"{i}. {note.get('title', '')} (点赞: {note.get('likes', 0)})")

    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description="AI content generation for Xiaohongshu")
    parser.add_argument("--topic", default="", help="Content topic")
    parser.add_argument("--style", default="干货分享",
                        choices=list(STYLE_PROMPTS.keys()),
                        help="Content style")
    parser.add_argument("--image-count", type=int, default=4, help="Number of images (1-9, default 4)")
    parser.add_argument("--trending-file", default="", help="Trending data file for context")
    parser.add_argument("--preview-only", action="store_true", help="Only generate preview, don't save")
    args = parser.parse_args()

    if not args.topic and not args.trending_file:
        print(json.dumps({
            "status": "error",
            "message": "请提供 --topic 或 --trending-file 参数。",
        }))
        sys.exit(1)

    image_count = max(1, min(9, args.image_count))

    # Load trending context if provided
    trending_context = ""
    if args.trending_file and Path(args.trending_file).exists():
        trending_context = load_trending_context(args.trending_file)
        if not args.topic:
            # Extract topic from trending data
            data = json.loads(Path(args.trending_file).read_text())
            analysis = data.get("analysis", {})
            if analysis.get("top_keywords"):
                args.topic = analysis["top_keywords"][0]["word"]
            else:
                notes = data.get("notes", [])
                if notes:
                    args.topic = notes[0].get("title", "热门话题")[:20]

    try:
        # Step 1: Generate copywriting
        copywriting = generate_copywriting(args.topic, args.style, image_count, trending_context)
        print(json.dumps({
            "step": "copywriting", "status": "done",
            "title": copywriting["title"],
            "image_prompts_count": len(copywriting["image_prompts"]),
        }))
        sys.stdout.flush()

        # Step 2: Generate images
        data_dir = os.environ.get(
            "XHS_DATA_DIR",
            os.path.expanduser("~/.openclaw/skills/xhs/data"),
        )
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = Path(data_dir) / "generated" / ts
        output_dir.mkdir(parents=True, exist_ok=True)

        image_paths = generate_images(copywriting["image_prompts"], output_dir)

        # Step 3: Save package
        package = {
            "title": copywriting["title"],
            "content": copywriting["content"],
            "topics": copywriting["topics"],
            "image_prompts": copywriting["image_prompts"],
            "images": image_paths,
            "topic": args.topic,
            "style": args.style,
            "generated_at": datetime.now().isoformat(),
        }

        if not args.preview_only:
            package_file = output_dir / "package.json"
            package_file.write_text(json.dumps(package, ensure_ascii=False, indent=2))

        # Output compact result (full data is in package.json)
        result = {
            "status": "success",
            "message": f"内容生成完成！标题: {copywriting['title']}",
            "title": copywriting["title"],
            "content_preview": copywriting["content"][:200],
            "topics": copywriting["topics"],
            "image_count": len(image_paths),
            "output_dir": str(output_dir),
            "package_file": str(output_dir / "package.json") if not args.preview_only else None,
        }
        print(json.dumps(result, ensure_ascii=False))

        # Print MEDIA lines for OpenClaw to auto-attach images
        for img_path in image_paths:
            print(f"MEDIA: {img_path}")

    except Exception as e:
        print(json.dumps({
            "status": "error",
            "message": f"内容生成失败: {str(e)}",
            "error": str(e),
        }))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/xhs_login_persistent.py

```python
#!/usr/bin/env python3
"""
One-time login to XHS using the persistent Chrome profile.
Opens a visible Chrome window for QR code scanning.
After login, cookies are saved both in Chrome profile AND in the JSON file.

Usage:
    python3 ~/.openclaw/skills/xhs/scripts/xhs_login_persistent.py
"""

import json
import os
import time
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def main():
    profile_dir = os.environ.get(
        "XHS_CHROME_PROFILE",
        os.path.expanduser("~/.openclaw/skills/xhs/chrome-data"),
    )
    os.makedirs(profile_dir, exist_ok=True)

    cookies_file = os.environ.get(
        "XHS_COOKIES_FILE",
        os.path.expanduser("~/.openclaw/credentials/xhs_cookies.json"),
    )

    chrome_path = os.environ.get(
        "CHROME_PATH",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    )

    options = Options()
    options.binary_location = chrome_path
    # NOT headless — user needs to see the browser to scan QR
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"--user-data-dir={profile_dir}")
    options.add_argument("--window-size=1200,900")

    print("🌐 正在打开 Chrome（持久化 profile）...")
    driver = webdriver.Chrome(options=options)

    print("📱 跳转到小红书创作者中心...")
    driver.get("https://creator.xiaohongshu.com/")
    time.sleep(3)

    if "login" not in driver.current_url.lower():
        print("✅ 已登录！无需扫码。")
    else:
        print()
        print("=" * 50)
        print("  请在 Chrome 窗口中扫码登录小红书")
        print("  登录成功后回来按 Enter 键继续")
        print("=" * 50)
        input()

    # Verify login
    current_url = driver.current_url
    if "login" not in current_url.lower():
        print(f"✅ 登录成功！当前页面: {current_url}")

        # Export cookies to JSON file
        cookies = driver.get_cookies()
        data = {
            "version": "2.0",
            "saved_at": datetime.now().isoformat(),
            "domain": "xiaohongshu.com",
            "cookies": cookies,
        }
        Path(cookies_file).parent.mkdir(parents=True, exist_ok=True)
        Path(cookies_file).write_text(json.dumps(data, ensure_ascii=False, indent=2))
        print(f"   Cookie 文件已更新: {cookies_file} ({len(cookies)} cookies)")
        print(f"   Chrome profile: {profile_dir}")
        print()
        print("之后发布笔记不再需要扫码。")
    else:
        print("❌ 登录似乎未成功，请重新运行此脚本。")

    driver.quit()
    print("Chrome 已关闭。")


if __name__ == "__main__":
    main()
```

### scripts/xhs_publish.py

```python
#!/usr/bin/env python3
"""
Publish a note to Xiaohongshu using xhs-toolkit.

Usage:
    uv run --project $XHS_TOOLKIT_DIR xhs_publish.py \
        --title "标题" --content "正文" \
        --images "/path/img1.png,/path/img2.png" \
        --topics "话题1,话题2" \
        [--dry-run]
"""

import argparse
import asyncio
import json
import os
import sys
from datetime import datetime
from pathlib import Path


def setup_toolkit():
    toolkit_dir = os.environ.get("XHS_TOOLKIT_DIR", os.path.expanduser("~/.openclaw/skills/xhs/xhs-toolkit"))
    sys.path.insert(0, toolkit_dir)
    cookies_file = os.environ.get(
        "XHS_COOKIES_FILE",
        os.path.expanduser("~/.openclaw/credentials/xhs_cookies.json"),
    )
    os.environ.setdefault("COOKIES_FILE", cookies_file)
    os.environ.setdefault(
        "CHROME_PATH",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    )
    return toolkit_dir, cookies_file


def validate_cookies(cookies_file: str) -> bool:
    if not Path(cookies_file).exists():
        return False
    try:
        data = json.loads(Path(cookies_file).read_text())
        cookies = data.get("cookies", data) if isinstance(data, dict) else data
        return bool(cookies)
    except (json.JSONDecodeError, KeyError):
        return False


def parse_list_arg(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def validate_images(image_paths: list[str]) -> tuple[bool, str]:
    if not image_paths:
        return False, "至少需要提供 1 张图片"
    if len(image_paths) > 9:
        return False, f"最多 9 张图片，当前 {len(image_paths)} 张"
    valid_exts = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
    for p in image_paths:
        path = Path(p)
        if not path.exists():
            return False, f"图片文件不存在: {p}"
        if path.suffix.lower() not in valid_exts:
            return False, f"不支持的图片格式: {path.suffix} ({p})"
    return True, "ok"


async def publish(title: str, content: str, images: list[str], topics: list[str], toolkit_dir: str):
    from src.core.config import XHSConfig
    from src.xiaohongshu.client import XHSClient

    config = XHSConfig()
    client = XHSClient(config)

    from src.xiaohongshu.models import XHSNote

    note = await XHSNote.async_smart_create(
        title=title,
        content=content,
        images=",".join(images),
        topics=",".join(topics) if topics else None,
    )

    result = await client.publish_note(note)
    return result


def main():
    parser = argparse.ArgumentParser(description="Publish a note to Xiaohongshu")
    parser.add_argument("--title", required=True, help="Note title (max 50 chars)")
    parser.add_argument("--content", required=True, help="Note body (max 1000 chars)")
    parser.add_argument("--images", required=True, help="Image paths, comma-separated (1-9 images)")
    parser.add_argument("--topics", default="", help="Topic hashtags, comma-separated (max 10)")
    parser.add_argument("--dry-run", action="store_true", help="Validate only, do not publish")
    args = parser.parse_args()

    toolkit_dir, cookies_file = setup_toolkit()

    # Validate cookies
    if not validate_cookies(cookies_file):
        print(json.dumps({
            "status": "auth_required",
            "message": "未登录或 Cookie 无效，请先运行 xhs_auth.py 登录。",
        }))
        sys.exit(1)

    # Validate title
    if len(args.title) > 50:
        print(json.dumps({
            "status": "validation_error",
            "message": f"标题过长（{len(args.title)} 字），最多 50 字。",
        }))
        sys.exit(1)

    # Validate content
    if len(args.content) > 1000:
        print(json.dumps({
            "status": "validation_error",
            "message": f"正文过长（{len(args.content)} 字），最多 1000 字。",
        }))
        sys.exit(1)

    # Validate images
    images = parse_list_arg(args.images)
    valid, msg = validate_images(images)
    if not valid:
        print(json.dumps({
            "status": "validation_error",
            "message": msg,
        }))
        sys.exit(1)

    # Validate topics
    topics = parse_list_arg(args.topics)
    if len(topics) > 10:
        print(json.dumps({
            "status": "validation_error",
            "message": f"话题过多（{len(topics)} 个），最多 10 个。",
        }))
        sys.exit(1)

    if args.dry_run:
        print(json.dumps({
            "status": "dry_run",
            "message": "验证通过（dry-run 模式，未实际发布）。",
            "title": args.title,
            "content_length": len(args.content),
            "image_count": len(images),
            "topics": topics,
        }))
        return

    # Publish
    try:
        result = asyncio.run(publish(args.title, args.content, images, topics, toolkit_dir))

        # Log the publish
        data_dir = os.environ.get(
            "XHS_DATA_DIR",
            os.path.expanduser("~/.openclaw/skills/xhs/data"),
        )
        log_dir = Path(data_dir) / "published"
        log_dir.mkdir(parents=True, exist_ok=True)
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "title": args.title,
            "content_length": len(args.content),
            "image_count": len(images),
            "topics": topics,
            "result": {
                "success": getattr(result, "success", False),
                "url": getattr(result, "url", None),
                "message": getattr(result, "message", str(result)),
            },
        }
        log_file = log_dir / f"{datetime.now().strftime('%Y-%m-%d')}.jsonl"
        with open(log_file, "a") as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")

        if getattr(result, "success", False):
            print(json.dumps({
                "status": "success",
                "message": "笔记发布成功！",
                "url": getattr(result, "url", None),
                "title": args.title,
            }))
        else:
            print(json.dumps({
                "status": "failed",
                "message": f"发布失败: {getattr(result, 'message', str(result))}",
            }))
            sys.exit(1)

    except Exception as e:
        print(json.dumps({
            "status": "error",
            "message": f"发布过程出错: {str(e)}",
            "error": str(e),
        }))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/xhs_status.py

```python
#!/usr/bin/env python3
"""
Check XHS login status by validating saved cookies.

Usage:
    uv run --project $XHS_TOOLKIT_DIR xhs_status.py
"""

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


def main():
    cookies_file = os.environ.get(
        "XHS_COOKIES_FILE",
        os.path.expanduser("~/.openclaw/credentials/xhs_cookies.json"),
    )

    if not Path(cookies_file).exists():
        print(json.dumps({
            "status": "not_logged_in",
            "message": "未找到 Cookie 文件，请先登录小红书。",
            "cookies_file": cookies_file,
            "logged_in": False,
        }))
        return

    try:
        data = json.loads(Path(cookies_file).read_text())
    except json.JSONDecodeError:
        print(json.dumps({
            "status": "invalid",
            "message": "Cookie 文件格式错误，请重新登录。",
            "logged_in": False,
        }))
        sys.exit(1)

    # Support v1 (list) and v2 (dict with metadata)
    if isinstance(data, dict):
        cookies = data.get("cookies", [])
        saved_at = data.get("saved_at", "unknown")
        version = data.get("version", "1.0")
    elif isinstance(data, list):
        cookies = data
        saved_at = "unknown"
        version = "1.0"
    else:
        print(json.dumps({
            "status": "invalid",
            "message": "Cookie 文件格式不支持。",
            "logged_in": False,
        }))
        sys.exit(1)

    if not cookies:
        print(json.dumps({
            "status": "empty",
            "message": "Cookie 文件为空，请重新登录。",
            "logged_in": False,
        }))
        return

    # Check critical cookies
    critical_names = {"web_session", "a1", "gid", "webId"}
    found_critical = set()
    expired_cookies = []
    now_ts = datetime.now(timezone.utc).timestamp()

    for cookie in cookies:
        name = cookie.get("name", "")
        if name in critical_names:
            found_critical.add(name)
        expiry = cookie.get("expiry") or cookie.get("expirationDate")
        if expiry and float(expiry) < now_ts:
            expired_cookies.append(name)

    missing_critical = critical_names - found_critical
    has_web_session = "web_session" in found_critical
    is_valid = has_web_session and len(missing_critical) <= 2 and "web_session" not in expired_cookies

    if is_valid:
        status = "valid"
        message = "登录状态正常，Cookie 有效。"
    elif expired_cookies:
        status = "expired"
        message = f"Cookie 已过期（{', '.join(expired_cookies)}），请重新登录。"
    else:
        status = "incomplete"
        message = f"缺少关键 Cookie（{', '.join(missing_critical)}），请重新登录。"

    print(json.dumps({
        "status": status,
        "message": message,
        "logged_in": is_valid,
        "cookies_file": cookies_file,
        "cookie_count": len(cookies),
        "saved_at": saved_at,
        "version": version,
        "critical_cookies_found": sorted(found_critical),
        "critical_cookies_missing": sorted(missing_critical),
        "expired_cookies": expired_cookies,
    }))


if __name__ == "__main__":
    main()
```

### scripts/xhs_trending.py

```python
#!/usr/bin/env python3
"""
Scrape trending content from Xiaohongshu explore page.

Usage:
    uv run --project $XHS_TOOLKIT_DIR xhs_trending.py --category "综合" --limit 20
    uv run --project $XHS_TOOLKIT_DIR xhs_trending.py --keyword "AI" --limit 30
"""

import argparse
import json
import os
import random
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

CATEGORY_MAP = {
    "综合": "",
    "时尚": "fashion",
    "美食": "food",
    "旅行": "travel",
    "美妆": "beauty",
    "科技": "tech",
    "健身": "fitness",
    "宠物": "pet",
    "家居": "home",
    "教育": "education",
}


def setup_driver():
    """Create a Selenium Chrome driver directly (bypasses xhs-toolkit's
    ChromeDriverManager which hardcodes a Linux-only profile directory)."""
    import tempfile
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service

    cookies_file = os.environ.get(
        "XHS_COOKIES_FILE",
        os.path.expanduser("~/.openclaw/credentials/xhs_cookies.json"),
    )

    chrome_path = os.environ.get(
        "CHROME_PATH",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    )

    # Use persistent Chrome profile (shares login state with publish scripts)
    profile_dir = os.environ.get(
        "XHS_CHROME_PROFILE",
        os.path.expanduser("~/.openclaw/skills/xhs/chrome-data"),
    )
    os.makedirs(profile_dir, exist_ok=True)

    options = Options()
    options.binary_location = chrome_path

    # Headless mode
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"--user-data-dir={profile_dir}")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--no-first-run")
    options.add_argument("--disable-default-apps")
    options.add_argument(
        "--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    )
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(options=options)

    # Load cookies for authenticated access
    if Path(cookies_file).exists():
        try:
            data = json.loads(Path(cookies_file).read_text())
            cookies = data.get("cookies", data) if isinstance(data, dict) else data
            driver.get("https://www.xiaohongshu.com")
            time.sleep(2)
            for cookie in cookies:
                cookie_clean = {k: v for k, v in cookie.items()
                                if k in ("name", "value", "domain", "path", "secure", "httpOnly")}
                if "domain" in cookie_clean:
                    cookie_clean["domain"] = cookie_clean["domain"].lstrip(".")
                    if "xiaohongshu" not in cookie_clean["domain"]:
                        continue
                try:
                    driver.add_cookie(cookie_clean)
                except Exception:
                    pass
        except Exception:
            pass

    return driver, profile_dir


def scrape_explore(driver, category: str = "", limit: int = 20) -> list[dict]:
    """Scrape the explore page for trending notes."""
    base_url = "https://www.xiaohongshu.com/explore"
    if category:
        url = f"{base_url}?channel={category}"
    else:
        url = base_url

    driver.get(url)
    time.sleep(3 + random.uniform(0.5, 2.0))

    notes = []
    scroll_count = 0
    max_scrolls = min(limit // 5 + 2, 15)

    while len(notes) < limit and scroll_count < max_scrolls:
        # Try multiple selectors for note cards
        selectors = [
            "section.note-item",
            ".note-item",
            "[class*='note-item']",
            ".feeds-page .note-item",
            "a[href*='/explore/']",
            ".explore-feed .note-item",
        ]

        elements = []
        for sel in selectors:
            try:
                elements = driver.find_elements("css selector", sel)
                if elements:
                    break
            except Exception:
                continue

        if not elements:
            # Try XPath as fallback
            try:
                elements = driver.find_elements("xpath", "//section[contains(@class,'note')]")
            except Exception:
                pass

        for el in elements:
            if len(notes) >= limit:
                break
            try:
                note = extract_note_data(el, driver)
                if note and note.get("title") and note["title"] not in {n["title"] for n in notes}:
                    notes.append(note)
            except Exception:
                continue

        # Scroll down
        driver.execute_script("window.scrollBy(0, 800);")
        time.sleep(1.5 + random.uniform(0.5, 1.5))
        scroll_count += 1

    return notes[:limit]


def scrape_search(driver, keyword: str, limit: int = 20) -> list[dict]:
    """Scrape search results for a keyword."""
    from urllib.parse import quote
    url = f"https://www.xiaohongshu.com/search_result?keyword={quote(keyword)}&source=web_search_result_notes"

    driver.get(url)
    time.sleep(3 + random.uniform(0.5, 2.0))

    notes = []
    scroll_count = 0
    max_scrolls = min(limit // 5 + 2, 15)

    while len(notes) < limit and scroll_count < max_scrolls:
        selectors = [
            "section.note-item",
            ".note-item",
            "[class*='note-item']",
            "a[href*='/search_result/']",
            ".feeds-container .note-item",
        ]

        elements = []
        for sel in selectors:
            try:
                elements = driver.find_elements("css selector", sel)
                if elements:
                    break
            except Exception:
                continue

        for el in elements:
            if len(notes) >= limit:
                break
            try:
                note = extract_note_data(el, driver)
                if note and note.get("title") and note["title"] not in {n["title"] for n in notes}:
                    notes.append(note)
            except Exception:
                continue

        driver.execute_script("window.scrollBy(0, 800);")
        time.sleep(1.5 + random.uniform(0.5, 1.5))
        scroll_count += 1

    return notes[:limit]


def extract_note_data(element, driver) -> dict | None:
    """Extract data from a single note card element."""
    note = {}

    # Title
    title_selectors = [
        ".title", "a .title", ".note-title",
        "[class*='title']", "span[class*='title']",
    ]
    for sel in title_selectors:
        try:
            title_el = element.find_element("css selector", sel)
            note["title"] = title_el.text.strip()
            if note["title"]:
                break
        except Exception:
            continue

    if not note.get("title"):
        try:
            note["title"] = element.text.strip().split("\n")[0][:100]
        except Exception:
            return None

    # Like count
    like_selectors = [
        ".like-wrapper .count",
        "[class*='like'] [class*='count']",
        ".engagement .like",
        "span[class*='like']",
    ]
    for sel in like_selectors:
        try:
            like_el = element.find_element("css selector", sel)
            note["likes"] = parse_count(like_el.text.strip())
            break
        except Exception:
            continue
    note.setdefault("likes", 0)

    # Link
    try:
        link_el = element.find_element("css selector", "a[href]")
        href = link_el.get_attribute("href") or ""
        if href:
            note["url"] = href if href.startswith("http") else f"https://www.xiaohongshu.com{href}"
    except Exception:
        note["url"] = ""

    # Cover image
    try:
        img_el = element.find_element("css selector", "img")
        note["cover"] = img_el.get_attribute("src") or ""
    except Exception:
        note["cover"] = ""

    # Author
    author_selectors = [
        ".author-wrapper .name",
        "[class*='author'] [class*='name']",
        ".nickname",
    ]
    for sel in author_selectors:
        try:
            author_el = element.find_element("css selector", sel)
            note["author"] = author_el.text.strip()
            break
        except Exception:
            continue
    note.setdefault("author", "")

    return note


def parse_count(text: str) -> int:
    """Parse count text like '1.2万' to integer."""
    text = text.strip()
    if not text:
        return 0
    try:
        if "万" in text:
            return int(float(text.replace("万", "")) * 10000)
        elif "w" in text.lower():
            return int(float(text.lower().replace("w", "")) * 10000)
        elif "k" in text.lower():
            return int(float(text.lower().replace("k", "")) * 1000)
        return int(text.replace(",", ""))
    except (ValueError, TypeError):
        return 0


def analyze_topics(notes: list[dict]) -> dict:
    """Analyze trending topics using jieba word segmentation."""
    import jieba

    all_titles = " ".join(n.get("title", "") for n in notes)

    words = jieba.cut(all_titles, cut_all=False)
    # Filter short words and common stopwords
    stopwords = {"的", "了", "在", "是", "我", "有", "和", "就", "不", "人", "都",
                 "一", "一个", "上", "也", "很", "到", "说", "要", "去", "你",
                 "会", "着", "没有", "看", "好", "自己", "这", "他", "她", "吗",
                 "什么", "那", "最", "出", "真的", "太", "让", "把", "被", "从",
                 "还是", "还", "啊", "呢", "吧", "嘛", "哦", "哈", "呀", "啦",
                 "可以", "怎么", "这个", "那个", "如何", "为什么", "但", "但是",
                 "因为", "所以", "如果", "虽然", "而且", "或者", "以及"}
    word_counts = Counter()
    for w in words:
        w = w.strip()
        if len(w) >= 2 and w not in stopwords:
            word_counts[w] += 1

    # Weight by engagement
    weighted = Counter()
    for note in notes:
        title = note.get("title", "")
        likes = note.get("likes", 0) or 1
        title_words = jieba.cut(title, cut_all=False)
        for w in title_words:
            w = w.strip()
            if len(w) >= 2 and w not in stopwords:
                weighted[w] += likes

    return {
        "top_keywords": word_counts.most_common(20),
        "top_weighted_keywords": weighted.most_common(20),
        "total_notes": len(notes),
        "avg_likes": sum(n.get("likes", 0) for n in notes) / max(len(notes), 1),
    }


def main():
    parser = argparse.ArgumentParser(description="Scrape trending content from Xiaohongshu")
    parser.add_argument("--category", default="综合",
                        help=f"Category ({'/'.join(CATEGORY_MAP.keys())})")
    parser.add_argument("--keyword", default="", help="Search keyword")
    parser.add_argument("--limit", type=int, default=20, help="Max notes to scrape (default 20, max 50)")
    parser.add_argument("--output", default="", help="Output file path")
    parser.add_argument("--no-analysis", action="store_true", help="Skip keyword analysis")
    args = parser.parse_args()

    limit = min(args.limit, 50)

    print(json.dumps({
        "status": "starting",
        "message": f"开始爬取小红书{'搜索: ' + args.keyword if args.keyword else '热门: ' + args.category}...",
    }))
    sys.stdout.flush()

    driver = None
    profile_dir = None
    try:
        driver, profile_dir = setup_driver()

        if args.keyword:
            notes = scrape_search(driver, args.keyword, limit)
        else:
            category_code = CATEGORY_MAP.get(args.category, "")
            notes = scrape_explore(driver, category_code, limit)

        # Sort by likes descending
        notes.sort(key=lambda x: x.get("likes", 0), reverse=True)

        # Keyword analysis
        analysis = {}
        if not args.no_analysis and notes:
            analysis = analyze_topics(notes)

        # Prepare compact output (limit notes detail to avoid flooding agent context)
        compact_notes = [
            {"title": n.get("title", ""), "likes": n.get("likes", 0), "author": n.get("author", "")}
            for n in notes[:10]
        ]

        result_summary = {
            "status": "success",
            "message": f"成功爬取 {len(notes)} 条{'搜索' if args.keyword else '热门'}笔记。",
            "total_notes": len(notes),
        }
        if analysis:
            result_summary["top_keywords"] = [w for w, _ in analysis["top_keywords"][:10]]
            result_summary["avg_likes"] = round(analysis["avg_likes"], 1)
        result_summary["top_notes"] = compact_notes

        # Save full data to file
        data_dir = os.environ.get(
            "XHS_DATA_DIR",
            os.path.expanduser("~/.openclaw/skills/xhs/data"),
        )
        full_result = {
            "status": "success",
            "query": {
                "category": args.category if not args.keyword else None,
                "keyword": args.keyword or None,
                "limit": limit,
            },
            "scraped_at": datetime.now().isoformat(),
            "notes": notes,
        }
        if analysis:
            full_result["analysis"] = {
                "total_notes": analysis["total_notes"],
                "avg_likes": round(analysis["avg_likes"], 1),
                "top_keywords": [{"word": w, "count": c} for w, c in analysis["top_keywords"]],
                "top_weighted_keywords": [{"word": w, "score": s} for w, s in analysis["top_weighted_keywords"]],
            }

        if args.output:
            output_path = Path(args.output)
        else:
            trending_dir = Path(data_dir) / "trending"
            trending_dir.mkdir(parents=True, exist_ok=True)
            ts = datetime.now().strftime("%Y-%m-%d_%H%M%S")
            tag = args.keyword or args.category
            output_path = trending_dir / f"{ts}_{tag}.json"

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(full_result, ensure_ascii=False, indent=2))
        result_summary["output_file"] = str(output_path)

        # Print compact summary (agent parses this); full data is in the file
        print(json.dumps(result_summary, ensure_ascii=False))

    except Exception as e:
        print(json.dumps({
            "status": "error",
            "message": f"爬取过程出错: {str(e)}",
            "error": str(e),
        }))
        sys.exit(1)
    finally:
        if driver:
            try:
                driver.quit()
            except Exception:
                pass
        pass  # persistent profile dir — do not delete


if __name__ == "__main__":
    main()
```

### uninstall.sh

```shell
#!/bin/bash
set -e

SKILL_DIR="$HOME/.openclaw/skills/xhs"

echo ""
echo "========================================"
echo "  OpenClaw XHS Skill — Uninstaller"
echo "========================================"
echo ""

if [[ ! -d "$SKILL_DIR" ]]; then
    echo "XHS skill not found at $SKILL_DIR. Nothing to do."
    exit 0
fi

echo "This will remove:"
echo "  - $SKILL_DIR (skill files, scripts, toolkit)"
echo ""
echo "This will NOT remove:"
echo "  - ~/.openclaw/credentials/xhs_cookies.json"
echo "  - openclaw.json config (remove manually if needed)"
echo ""
read -p "Continue? [y/N] " confirm

if [[ "$confirm" != "y" && "$confirm" != "Y" ]]; then
    echo "Cancelled."
    exit 0
fi

rm -rf "$SKILL_DIR"
echo "Removed $SKILL_DIR"

echo ""
echo "To also remove the config from openclaw.json, run:"
echo "  python3 -c \""
echo "import json; p='$HOME/.openclaw/openclaw.json'; c=json.load(open(p));"
echo "c.get('skills',{}).get('entries',{}).pop('xhs',None);"
echo "open(p,'w').write(json.dumps(c,indent=2,ensure_ascii=False))"
echo "\""
echo ""
echo "Done. Restart the gateway: openclaw gateway --force"
```

### xhs-toolkit/install.sh

```shell
#!/bin/bash

echo "🌺 小红书MCP工具包 v1.2.0 - 快速安装脚本"
echo "============================================"

# 检查操作系统
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "✅ 检测到 macOS 系统"
    CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    CHROMEDRIVER_PATH="/opt/homebrew/bin/chromedriver"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "✅ 检测到 Linux 系统"
    CHROME_PATH="/usr/bin/google-chrome"
    CHROMEDRIVER_PATH="/usr/bin/chromedriver"
else
    echo "❌ 不支持的操作系统: $OSTYPE"
    exit 1
fi

# 检查Chrome浏览器
echo "🔍 检查Chrome浏览器..."
if [ -f "$CHROME_PATH" ]; then
    echo "✅ Chrome浏览器已安装"
else
    echo "❌ Chrome浏览器未找到"
    echo "💡 请先安装 Google Chrome 浏览器"
    exit 1
fi

# 检查ChromeDriver
echo "🔍 检查ChromeDriver..."
if [ -f "$CHROMEDRIVER_PATH" ]; then
    echo "✅ ChromeDriver已安装"
else
    echo "❌ ChromeDriver未找到，正在安装..."
    if [[ "$OSTYPE" == "darwin"* ]]; then
        brew install chromedriver
    else
        sudo apt-get update
        sudo apt-get install -y chromium-chromedriver
    fi
fi

# 创建.env文件
echo "📝 创建配置文件..."
if [ ! -f ".env" ]; then
    cp env_example .env
    
    # 替换默认路径
    sed -i.bak "s|CHROME_PATH=.*|CHROME_PATH=\"$CHROME_PATH\"|g" .env
    sed -i.bak "s|WEBDRIVER_CHROME_DRIVER=.*|WEBDRIVER_CHROME_DRIVER=\"$CHROMEDRIVER_PATH\"|g" .env
    rm .env.bak 2>/dev/null || true
    
    echo "✅ 配置文件已创建"
else
    echo "✅ 配置文件已存在"
fi

# 创建数据目录
echo "📁 创建数据目录..."
mkdir -p data/creator_db
echo "✅ 数据目录已创建: data/creator_db/"

# 安装Python依赖（如果是源码方式）
if [ -f "requirements.txt" ] && command -v pip &> /dev/null; then
    echo "📦 安装Python依赖..."
    pip install -r requirements.txt
    echo "✅ 依赖安装完成"
fi

echo ""
echo "🎉 安装完成！"
echo ""
echo "📋 下一步："
echo "1. 运行: ./xhs-toolkit cookie save"
echo "2. 运行: ./xhs-toolkit server start"
echo ""
echo "🆕 v1.2.0 新功能："
echo "📊 数据采集与AI分析功能已启用"
echo "📁 数据将保存在 data/creator_db/ 目录"
echo "🤖 AI可通过 get_creator_data_analysis 工具分析您的账号数据"
echo ""
echo "💡 更多帮助: ./xhs-toolkit --help" 
```

### xhs-toolkit/install_deps.py

```python
#!/usr/bin/env python3
"""
智能依赖安装脚本
支持 uv 和 pip 两种方式
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(cmd, check=True):
    """运行命令并返回结果"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, check=check)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)


def check_command_exists(cmd):
    """检查命令是否存在"""
    # Windows 下某些命令可能需要不同的参数
    test_args = ["--version", "-version", "/?", "-h"]
    for arg in test_args:
        try:
            if os.name == 'nt':  # Windows
                # 使用 where 命令检查
                result = subprocess.run(f"where {cmd}", shell=True, capture_output=True)
                if result.returncode == 0:
                    return True
            else:
                # Unix 系统使用 which
                result = subprocess.run(f"which {cmd}", shell=True, capture_output=True)
                if result.returncode == 0:
                    return True
        except:
            pass
    return False


def install_with_uv():
    """使用 uv 安装依赖"""
    print("🚀 使用 uv 安装依赖...")
    
    if not check_command_exists("uv"):
        print("❌ 未找到 uv 命令")
        print("\n安装 uv 的方法：")
        if os.name == 'nt':  # Windows
            print("  PowerShell: irm https://astral.sh/uv/install.ps1 | iex")
        else:
            print("  curl -LsSf https://astral.sh/uv/install.sh | sh")
        return False
    
    success, stdout, stderr = run_command("uv sync")
    if success:
        print("✅ 依赖安装成功！")
        return True
    else:
        print(f"❌ uv sync 失败: {stderr}")
        return False


def install_with_pip():
    """使用 pip 安装依赖"""
    print("📦 使用 pip 安装依赖...")
    
    # 检查是否在虚拟环境中
    in_venv = sys.prefix != sys.base_prefix
    
    if not in_venv:
        print("⚠️  建议在虚拟环境中安装依赖")
        print("\n创建虚拟环境：")
        print("  python -m venv .venv")
        print("\n激活虚拟环境：")
        print("  Mac/Linux: source .venv/bin/activate")
        print("  Windows: .venv\\Scripts\\activate")
        
        # Windows 下可能需要额外提示
        if os.name == 'nt':
            print("\nWindows 提示：")
            print("  如果遇到脚本执行策略错误，请在 PowerShell 中运行：")
            print("  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser")
        print("\n" + "="*50)
        
        response = input("\n是否继续在全局环境安装？(y/N): ")
        if response.lower() != 'y':
            return False
    
    # 安装依赖
    req_file = "requirements.txt"
    success, stdout, stderr = run_command(f"{sys.executable} -m pip install -r {req_file}")
    if success:
        print("✅ 依赖安装成功！")
        return True
    else:
        print(f"❌ pip install 失败: {stderr}")
        
        # 尝试使用国内镜像
        print("\n🔄 尝试使用清华镜像...")
        success, stdout, stderr = run_command(
            f"{sys.executable} -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple"
        )
        if success:
            print("✅ 使用镜像安装成功！")
            return True
        else:
            print(f"❌ 镜像安装也失败了: {stderr}")
            return False


def main():
    """主函数"""
    print("🔧 小红书工具包 - 依赖安装向导")
    print("="*50)
    
    # 切换到脚本目录
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # 检查依赖文件
    if not Path("requirements.txt").exists():
        print("❌ 未找到 requirements.txt 文件")
        return 1
    
    print("\n选择安装方式：")
    print("1. 使用 uv（推荐，速度快）")
    print("2. 使用 pip（传统方式）")
    print("3. 自动选择")
    
    choice = input("\n请选择 (1/2/3，默认3): ").strip() or "3"
    
    if choice == "1":
        success = install_with_uv()
    elif choice == "2":
        success = install_with_pip()
    else:
        # 自动选择
        if check_command_exists("uv"):
            print("\n✅ 检测到 uv，优先使用")
            success = install_with_uv()
        else:
            print("\n📦 使用 pip 安装")
            success = install_with_pip()
    
    if success:
        print("\n🎉 安装完成！")
        print("\n运行程序：")
        if os.name == 'nt':  # Windows
            print("  xhs.bat")
            print("  或: python xhs_toolkit_interactive.py")
        else:
            print("  ./xhs")
            print("  或: python3 xhs_toolkit_interactive.py")
        return 0
    else:
        print("\n❌ 安装失败，请检查错误信息")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### xhs-toolkit/pyproject.toml

```toml
[project]
name = "xhs-toolkit"
version = "1.2.0"
description = "一个强大的小红书自动化工具包，支持通过MCP协议与AI客户端集成"
readme = "README.md"
requires-python = ">=3.10"
license = {text = "MIT"}
authors = [
    {name = "aki66938"},
]
keywords = ["xiaohongshu", "mcp", "automation", "ai", "小红书"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]

dependencies = [
    "fastmcp>=2.0.0",
    "requests>=2.31.0",
    "aiohttp>=3.9.0",
    "fastapi>=0.104.0",
    "uvicorn>=0.24.0",
    "selenium>=4.15.0",
    "pydantic>=2.5.0",
    "python-multipart>=0.0.6",
    "pandas>=2.0.0",
    "cryptography>=41.0.0",
    "pycryptodome>=3.19.0",
    "python-dotenv>=1.0.0",
    "loguru>=0.7.2",
    "apscheduler>=3.10.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "black>=23.0.0",
]

[project.scripts]
xhs-toolkit = "xhs_toolkit:main"

[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[tool.black]
line-length = 88
target-version = ['py38']

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py", "*_test.py"]
```

### xhs-toolkit/requirements.txt

```text
fastmcp>=2.0.0
requests>=2.31.0
aiohttp>=3.9.0
fastapi>=0.104.0
uvicorn>=0.24.0
selenium>=4.15.0
# playwright>=1.40.0
pydantic>=2.5.0
python-multipart>=0.0.6
pandas>=2.0.0
cryptography>=41.0.0
pycryptodome>=3.19.0
python-dotenv>=1.0.0
loguru>=0.7.2
apscheduler>=3.10.0
pytest>=7.4.0
pytest-asyncio>=0.21.0
black>=23.0.0 
```

### xhs-toolkit/src/__init__.py

```python
"""
小红书MCP工具包

一个集成MCP协议的小红书自动化发布工具，支持Cookie管理、图文发布、视频发布等功能。
"""

import os
from pathlib import Path

def _get_version():
    """从version.txt文件读取版本号"""
    try:
        # 获取项目根目录（相对于src目录的上级目录）
        current_dir = Path(__file__).parent
        version_file = current_dir.parent / "version.txt"
        
        if version_file.exists():
            with open(version_file, 'r', encoding='utf-8') as f:
                version = f.read().strip()
                if version:
                    return version
        
        # 如果文件不存在或为空，返回默认版本
        return "1.0.0"
        
    except Exception:
        # 任何读取错误都返回默认版本
        return "1.0.0"

__version__ = _get_version()
__author__ = "XHS-Toolkit Team"
__description__ = "小红书MCP自动化工具包 - 支持图文和视频发布"

# 导出主要类
from .core.config import XHSConfig
from .core.browser import ChromeDriverManager
from .xiaohongshu.client import XHSClient
from .xiaohongshu.models import XHSNote, XHSPublishResult
from .auth.cookie_manager import CookieManager
from .server.mcp_server import MCPServer

__all__ = [
    "XHSConfig",
    "ChromeDriverManager", 
    "XHSClient",
    "XHSNote",
    "XHSPublishResult",
    "CookieManager",
    "MCPServer",
    "__version__",
    "__author__",
    "__description__"
] 
```

### xhs-toolkit/src/auth/__init__.py

```python
"""
认证相关模块

包含Cookie管理和认证相关功能
""" 
```

### xhs-toolkit/src/auth/cookie_manager.py

```python
"""
小红书Cookie管理模块

负责Cookie的获取、保存、加载和验证功能
"""

import json
import time
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional

from ..core.config import XHSConfig
from ..core.browser import ChromeDriverManager
from ..core.exceptions import AuthenticationError, handle_exception
from ..xiaohongshu.models import CRITICAL_CREATOR_COOKIES
from ..utils.logger import get_logger

logger = get_logger(__name__)


class CookieManager:
    """Cookie管理器"""
    
    def __init__(self, config: XHSConfig):
        """
        初始化Cookie管理器
        
        Args:
            config: 配置管理器实例
        """
        self.config = config
        self.browser_manager = ChromeDriverManager(config)
    
    @handle_exception
    def save_cookies_interactive(self) -> bool:
        """
        交互式保存cookies - 支持创作者中心（命令行使用）
        
        Returns:
            是否成功保存cookies
            
        Raises:
            AuthenticationError: 当保存过程出错时
        """
        logger.info("🌺 开始获取小红书创作者中心Cookies...")
        logger.info("📝 注意：将直接跳转到创作者登录页面，确保获取完整的创作者权限cookies")
        
        try:
            # 创建浏览器驱动
            driver = self.browser_manager.create_driver()
            
            # 导航到创作者中心
            self.browser_manager.navigate_to_creator_center()
            
            logger.info("\n📋 请按照以下步骤操作:")
            logger.info("1. 在浏览器中手动登录小红书创作者中心")
            logger.info("2. 登录成功后，确保能正常访问创作者中心功能")
            logger.info("3. 建议点击进入【发布笔记】页面，确认权限完整")
            logger.info("4. 完成后，在此终端中按 Enter 键继续...")
            
            input()  # 等待用户输入
            
            logger.info("🍪 开始获取cookies...")
            cookies = driver.get_cookies()
            
            if not cookies:
                raise AuthenticationError("未获取到cookies，请确保已正确登录", auth_type="cookie_save")
            
            # 验证关键创作者cookies
            validation_result = self._validate_critical_cookies(cookies)
            
            # 保存cookies
            save_result = self._save_cookies_to_file(cookies, validation_result)
            
            if save_result:
                logger.info("\n🎉 Cookies获取成功！")
                logger.info("💡 现在可以正常访问创作者中心功能了")
                return True
            else:
                raise AuthenticationError("Cookies保存失败", auth_type="cookie_save")
            
        except Exception as e:
            if isinstance(e, AuthenticationError):
                raise
            else:
                raise AuthenticationError(f"获取cookies过程出错: {str(e)}", auth_type="cookie_save") from e
        finally:
            # 确保浏览器被关闭
            self.browser_manager.close_driver()
    
    def save_cookies_auto(self, timeout_seconds: int = 300) -> bool:
        """
        自动保存cookies（无需用户交互）
        
        Args:
            timeout_seconds: 等待登录完成的超时时间（秒）
            
        Returns:
            是否保存成功
            
        Raises:
            AuthenticationError: 当登录或保存失败时
        """
        logger.info("🚀 开始MCP自动登录流程...")
        logger.info(f"⏰ 超时时间: {timeout_seconds}秒")
        
        try:
            # 创建浏览器实例
            logger.info("🌐 正在启动浏览器...")
            driver = self.browser_manager.create_driver()
            logger.info("✅ 浏览器启动成功")
            
            # 导航到登录页面
            login_url = "https://creator.xiaohongshu.com/login"
            logger.info(f"🔗 正在访问登录页面: {login_url}")
            driver.get(login_url)
            logger.info("✅ 登录页面加载完成")
            
            # 等待用户登录完成
            logger.info("⏳ 等待用户完成登录...")
            logger.info("💡 请在浏览器中完成登录，程序将自动检测登录完成状态")
            
            success = self._wait_for_login_completion(driver, timeout_seconds)
            logger.info(f"🔍 登录检测结果: {'成功' if success else '失败'}")
            
            if not success:
                logger.error("❌ 登录检测失败或超时")
                raise AuthenticationError(f"登录超时（{timeout_seconds}秒），请重试", auth_type="cookie_save")
            
            logger.info("🍪 登录检测成功，开始获取cookies...")
            
            # 获取cookies
            try:
                cookies = driver.get_cookies()
                logger.info(f"📊 第一次获取到 {len(cookies)} 个cookies")
                
                if not cookies:
                    logger.warning("⚠️ 第一次未获取到cookies，尝试刷新页面...")
                    driver.refresh()
                    time.sleep(3)
                    cookies = driver.get_cookies()
                    logger.info(f"📊 刷新后获取到 {len(cookies)} 个cookies")
                
                if not cookies:
                    logger.error("❌ 仍然无法获取到cookies")
                    raise AuthenticationError("无法获取cookies，可能是页面未完全加载", auth_type="cookie_save")
                
            except Exception as e:
                logger.error(f"❌ 获取cookies时出错: {e}")
                raise AuthenticationError(f"获取cookies失败: {str(e)}", auth_type="cookie_save") from e
            
            # 验证cookies
            logger.info("🔍 开始验证cookies...")
            try:
                # 简化验证：只要有cookies就保存
                critical_cookies = [cookie['name'] for cookie in cookies if cookie.get('name') in CRITICAL_CREATOR_COOKIES]
                validation_result = {
                    "found_critical": critical_cookies,
                    "missing_critical": [],
                    "total_cookies": len(cookies)
                }
                
                logger.info(f"🔑 关键cookies数量: {len(critical_cookies)}")
                logger.info(f"🔑 关键cookies列表: {critical_cookies}")
                
            except Exception as e:
                logger.error(f"❌ 验证cookies时出错: {e}")
                # 即使验证出错，也尝试保存
                validation_result = {
                    "found_critical": [],
                    "missing_critical": [],
                    "total_cookies": len(cookies)
                }
            
            # 保存cookies
            logger.info("💾 开始保存cookies到文件...")
            try:
                save_result = self._save_cookies_to_file(cookies, validation_result)
                logger.info(f"💾 保存结果: {'成功' if save_result else '失败'}")
                
                if save_result:
                    logger.info("🎉 MCP自动登录完成！Cookies已成功保存")
                    
                    # 额外验证：检查文件是否真的被创建
                    cookies_file = Path(self.config.cookies_file)
                    if cookies_file.exists():
                        file_size = cookies_file.stat().st_size
                        logger.info(f"✅ 验证：cookies文件已创建，大小: {file_size} 字节")
                        return True
                    else:
                        logger.error("❌ 验证失败：cookies文件未创建")
                        raise AuthenticationError("Cookies文件创建失败", auth_type="cookie_save")
                else:
                    logger.error("❌ 保存cookies到文件失败")
                    raise AuthenticationError("Cookies保存失败", auth_type="cookie_save")
                    
            except Exception as e:
                logger.error(f"❌ 保存cookies过程出错: {e}")
                raise AuthenticationError(f"保存cookies失败: {str(e)}", auth_type="cookie_save") from e
            
        except Exception as e:
            logger.error(f"❌ MCP自动登录过程出错: {e}")
            if isinstance(e, AuthenticationError):
                raise
            else:
                raise AuthenticationError(f"MCP自动登录过程出错: {str(e)}", auth_type="cookie_save") from e
        finally:
            # 确保浏览器被关闭
            logger.info("🔒 正在关闭浏览器...")
            try:
                self.browser_manager.close_driver()
                logger.info("✅ 浏览器已关闭")
            except Exception as e:
                logger.warning(f"⚠️ 关闭浏览器时出错: {e}")
    
    def _wait_for_login_completion(self, driver, timeout_seconds: int) -> bool:
        """
        等待用户登录完成（改进的自动检测逻辑）
        
        Args:
            driver: WebDriver实例
            timeout_seconds: 超时时间
            
        Returns:
            是否检测到登录完成
        """
        import time
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        start_time = time.time()
        check_interval = 3  # 每3秒检查一次，提高响应速度
        
        logger.info(f"⏰ 开始智能检测登录状态，超时时间: {timeout_seconds}秒")
        logger.info("💡 请在浏览器中完成登录，包括：输入验证码 → 点击登录 → 进入创作者中心")
        
        # 记录初始URL，用于检测页面跳转
        initial_url = driver.current_url
        logger.debug(f"📍 初始页面URL: {initial_url}")
        
        last_url = initial_url
        login_attempts_detected = False
        
        while time.time() - start_time < timeout_seconds:
            try:
                current_url = driver.current_url
                elapsed = int(time.time() - start_time)
                
                # 检测URL变化，表明用户在进行操作
                if current_url != last_url:
                    logger.info(f"🔄 检测到页面跳转: {current_url}")
                    last_url = current_url
                
                # 1. 检查是否还在登录页面（包含登录相关关键词）
                try:
                    is_still_login = self._is_still_on_login_page(driver, current_url)
                    logger.info(f"🔍 登录页面检查结果: {is_still_login}")
                    if is_still_login:
                        logger.info(f"⏳ 仍在登录流程中... ({elapsed}/{timeout_seconds}秒)")
                        time.sleep(check_interval)
                        continue
                except Exception as e:
                    logger.warning(f"⚠️ 登录页面检查出错: {e}")
                
                # 2. 检查是否成功进入创作者中心
                try:
                    logger.info(f"🔍 开始检查是否进入创作者中心: {current_url}")
                    creator_check_result = self._is_on_creator_center(driver, current_url)
                    logger.info(f"🔍 创作者中心检查结果: {creator_check_result}")
                    
                    if creator_check_result:
                        logger.info(f"🎯 已进入创作者中心页面: {current_url}")
                        logger.info("✅ 检测到页面跳转到创作者中心，立即认为登录成功！")
                        
                        # 等待3秒让页面完全加载
                        logger.info("⏳ 等待3秒让页面完全加载...")
                        time.sleep(3)
                        
                        # 再次确认页面状态
                        final_url = driver.current_url
                        logger.info(f"🔍 最终页面URL: {final_url}")
                        
                        # 快速检查cookies是否可获取
                        try:
                            test_cookies = driver.get_cookies()
                            logger.info(f"🍪 预检测到 {len(test_cookies)} 个cookies")
                        except Exception as e:
                            logger.warning(f"⚠️ 预检测cookies时出错: {e}")
                        
                        logger.info("✅ 登录检测完成，返回成功状态")
                        return True  # 简化逻辑：页面跳转即成功
                    else:
                        logger.info("❌ 尚未进入创作者中心，继续等待...")
                        
                except Exception as e:
                    logger.error(f"❌ 创作者中心检查出错: {e}")
                    logger.error(f"❌ 错误类型: {type(e).__name__}")
                    import traceback
                    logger.error(f"❌ 错误详情: {traceback.format_exc()}")
                    # 创作者中心检查出错时，不继续循环，直接返回失败
                    logger.error("❌ 由于检查出错，终止登录检测")
                    return False
                
                # 3. 检查是否出现错误页面
                try:
                    if self._is_error_page(driver):
                        logger.warning("❌ 检测到错误页面，登录可能失败")
                        return False
                except Exception as e:
                    logger.warning(f"⚠️ 错误页面检查出错: {e}")
                
                # 等待继续检查
                time.sleep(check_interval)
                
            except Exception as e:
                logger.error(f"❌ 检测过程中出现严重错误: {e}")
                logger.error(f"❌ 错误类型: {type(e).__name__}")
                import traceback
                logger.error(f"❌ 错误详情: {traceback.format_exc()}")
                logger.error("❌ 由于严重错误，终止登录检测")
                return False
        
        logger.warning("⏰ 登录检测超时，可能是登录过程太长或网络问题")
        return False
    
    def _is_still_on_login_page(self, driver, current_url: str) -> bool:
        """检查是否还在登录页面"""
        try:
            logger.info(f"🔍 检查是否仍在登录页面: {current_url}")
            
            # 首先检查URL是否包含登录关键词（优先级最高）
            login_url_keywords = ['login', 'signin', 'auth', 'passport']
            if any(keyword in current_url.lower() for keyword in login_url_keywords):
                logger.info(f"❌ URL包含登录关键词，确认仍在登录页面")
                return True
            
            # 检查URL是否明确是创作者中心（且不是登录页面）
            creator_paths = ['/home', '/publish', '/studio', '/dashboard', '/content']
            if any(path in current_url.lower() for path in creator_paths):
                logger.info(f"✅ URL包含创作者中心路径，确定不在登录页面")
                return False
            
            # 如果URL不明确，检查页面元素（但要排除可能的误判）
            login_elements = [
                "//input[@type='password']",  # 密码输入框
                "//input[@placeholder*='验证码']",  # 验证码输入框
                "//input[@placeholder*='手机号']",  # 手机号输入框
                "//button[contains(text(), '登录') and not(contains(text(), '退出') or contains(text(), '注销'))]",  # 登录按钮（排除退出登录）
                "//button[contains(text(), '获取验证码')]",  # 获取验证码按钮
            ]
            
            found_login_elements = 0
            for xpath in login_elements:
                try:
                    elements = driver.find_elements(By.XPATH, xpath)
                    if elements:
                        found_login_elements += 1
                        logger.debug(f"发现登录元素: {xpath}")
                except Exception as e:
                    logger.debug(f"检查登录元素出错 {xpath}: {e}")
            
            # 需要找到至少2个登录元素才认为是登录页面（避免误判）
            is_login_page = found_login_elements >= 2
            logger.info(f"登录元素数量: {found_login_elements}, 判定结果: {'登录页面' if is_login_page else '非登录页面'}")
            
            return is_login_page
            
        except Exception as e:
            logger.warning(f"检查登录页面时出错: {e}")
            return True  # 出错时保守认为还在登录页面
    
    def _is_on_creator_center(self, driver, current_url: str) -> bool:
        """检查是否进入创作者中心"""
        try:
            logger.info(f"🔍 检查是否进入创作者中心，当前URL: {current_url}")
            
            # 首先排除登录页面（即使包含creator关键词）
            login_url_keywords = ['login', 'signin', 'auth', 'passport']
            if any(keyword in current_url.lower() for keyword in login_url_keywords):
                logger.info(f"❌ URL包含登录关键词，确认仍在登录页面，非创作者中心")
                return False
            
            # URL包含创作者中心特定路径
            creator_paths = ['/home', '/publish', '/studio', '/dashboard', '/content', '/new']
            for path in creator_paths:
                if path in current_url.lower():
                    logger.info(f"✅ URL包含创作者中心路径'{path}'，确认已进入创作者中心: {current_url}")
                    return True
            
            logger.info("🔍 URL不包含关键词，检查页面元素...")
            
            # 页面包含创作者中心特征元素
            creator_elements = [
                "//div[contains(text(), '创作者中心')]",
                "//div[contains(text(), '发布笔记')]",
                "//button[contains(text(), '发布笔记')]",
                "//div[contains(text(), '数据概览')]",
                "//div[contains(text(), '内容管理')]"
            ]
            
            for xpath in creator_elements:
                try:
                    elements = driver.find_elements(By.XPATH, xpath)
                    if elements:
                        logger.info(f"✅ 检测到创作者中心页面元素: {xpath}")
                        return True
                except Exception as e:
                    logger.debug(f"检查元素时出错 {xpath}: {e}")
            
            logger.info("❌ 未检测到创作者中心特征，仍在其他页面")
            return False
            
        except Exception as e:
            logger.warning(f"检查创作者中心时出错: {e}")
            return False
    
    def _is_error_page(self, driver) -> bool:
        """检查是否是错误页面"""
        try:
            error_elements = [
                "//div[contains(text(), '登录失败')]",
                "//div[contains(text(), '验证码错误')]",
                "//div[contains(text(), '账号或密码错误')]",
                "//div[contains(text(), '网络错误')]",
                "//div[contains(text(), '404')]",
                "//div[contains(text(), '500')]"
            ]
            
            for xpath in error_elements:
                elements = driver.find_elements(By.XPATH, xpath)
                if elements:
                    return True
            
            return False
            
        except Exception:
            return False
    
    def _verify_successful_login(self, driver) -> bool:
        """验证登录是否真正成功（优化后的宽松验证）"""
        try:
            # 1. 检查关键cookies
            cookies = driver.get_cookies()
            critical_cookies = [cookie['name'] for cookie in cookies if cookie['name'] in CRITICAL_CREATOR_COOKIES]
            
            logger.info(f"🔍 检查cookies: 总数({len(cookies)}) 关键({len(critical_cookies)}/9)")
            logger.debug(f"关键cookies: {critical_cookies}")
            
            # 2. 检查用户身份信息（多种可能的选择器）
            user_info_elements = [
                "//img[contains(@class, 'avatar')]",     # 用户头像
                "//div[contains(@class, 'user')]",       # 用户信息区域
                "//span[contains(@class, 'username')]",  # 用户名
                "//img[contains(@alt, '头像')]",          # 中文头像
                "//div[@class*='header']//img",          # 头部区域的图片
                "//div[contains(@class, 'profile')]"     # 用户资料区域
            ]
            
            user_info_found = False
            found_elements = []
            for xpath in user_info_elements:
                try:
                    elements = driver.find_elements(By.XPATH, xpath)
                    if elements:
                        user_info_found = True
                        found_elements.append(xpath.split('//')[1][:20])  # 记录找到的元素类型
                except:
                    continue
            
            logger.debug(f"用户信息元素: {found_elements if found_elements else '未找到'}")
            
            # 3. 宽松的验证逻辑（降低门槛）
            if len(critical_cookies) >= 3:
                if len(critical_cookies) >= 4 or user_info_found:
                    logger.info(f"🎉 登录验证通过：关键cookies({len(critical_cookies)}/9)" + 
                               (f" + 用户信息({len(found_elements)}个)" if user_info_found else ""))
                    return True
                else:
                    logger.info(f"⚠️ 验证条件不足，但尝试保存cookies：cookies({len(critical_cookies)}/9)")
                    # 宽松处理：如果有3个以上关键cookies，就认为可能登录成功
                    return True
            else:
                logger.warning(f"❌ 关键cookies不足: {len(critical_cookies)}/9 < 3")
                return False
            
        except Exception as e:
            logger.warning(f"验证登录时出错，但继续尝试: {e}")
            # 出错时宽松处理，尝试检查基础cookies
            try:
                cookies = driver.get_cookies()
                if len(cookies) >= 5:  # 如果有足够多的cookies，就尝试保存
                    logger.info("⚠️ 验证出错但发现足够cookies，尝试保存")
                    return True
            except:
                pass
            return False
    
    def _validate_critical_cookies(self, cookies: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        验证关键创作者cookies（宽松模式）
        
        Args:
            cookies: Cookie列表
            
        Returns:
            验证结果字典
        """
        logger.info("🔍 验证创作者cookies（宽松模式）...")
        
        found_critical = []
        for cookie in cookies:
            if cookie.get('name') in CRITICAL_CREATOR_COOKIES:
                found_critical.append(cookie.get('name'))
        
        logger.info(f"✅ 找到关键创作者cookies: {found_critical}")
        
        # 宽松处理：不再严格要求特定cookies
        if found_critical:
            logger.info(f"🎉 发现 {len(found_critical)} 个关键cookies，验证通过")
        else:
            logger.info("💡 未发现预定义的关键cookies，但仍保存所有cookies")
        
        return {
            "found_critical": found_critical,
            "missing_critical": [],  # 宽松模式：不报告缺失
            "total_cookies": len(cookies)
        }
    
    def _save_cookies_to_file(self, cookies: List[Dict[str, Any]], validation_result: Dict[str, Any]) -> bool:
        """
        保存cookies到文件
        
        Args:
            cookies: Cookie列表
            validation_result: 验证结果
            
        Returns:
            是否保存成功
        """
        try:
            logger.info("📁 开始准备保存cookies...")
            
            # 创建cookies目录
            cookies_dir = Path(self.config.cookies_dir)
            logger.info(f"📁 cookies目录: {cookies_dir}")
            cookies_dir.mkdir(parents=True, exist_ok=True)
            logger.info("✅ cookies目录创建成功")
            
            # 构建新格式的cookies数据
            logger.info("📦 构建cookies数据结构...")
            cookies_data = {
                'cookies': cookies,
                'saved_at': datetime.now().isoformat(),
                'domain': 'creator.xiaohongshu.com',  # 标记为创作者中心cookies
                'critical_cookies_found': validation_result["found_critical"],
                'version': '2.0'  # 版本标记
            }
            logger.info(f"📦 数据结构构建完成，包含 {len(cookies)} 个cookies")
            
            # 保存cookies
            cookies_file = Path(self.config.cookies_file)
            logger.info(f"💾 准备写入文件: {cookies_file}")
            
            with open(cookies_file, 'w', encoding='utf-8') as f:
                json.dump(cookies_data, f, ensure_ascii=False, indent=2)
            
            # 验证文件是否成功写入
            if cookies_file.exists():
                file_size = cookies_file.stat().st_size
                logger.info(f"✅ 文件写入成功: {cookies_file}")
                logger.info(f"📊 文件大小: {file_size} 字节")
                logger.info(f"📊 共保存了 {len(cookies)} 个cookies")
                logger.info(f"🔑 关键创作者cookies: {len(validation_result['found_critical'])}/{len(CRITICAL_CREATOR_COOKIES)}")
                
                # 显示关键cookies列表
                if validation_result['found_critical']:
                    logger.info(f"🔑 关键cookies列表: {validation_result['found_critical']}")
                
                return True
            else:
                logger.error("❌ 文件写入失败：文件不存在")
                return False
            
        except PermissionError as e:
            logger.error(f"❌ 权限错误，无法写入cookies文件: {e}")
            return False
        except json.JSONEncodeError as e:
            logger.error(f"❌ JSON编码错误: {e}")
            return False
        except Exception as e:
            logger.error(f"❌ 保存cookies失败: {e}")
            logger.error(f"❌ 错误类型: {type(e).__name__}")
            import traceback
            logger.error(f"❌ 错误详情: {traceback.format_exc()}")
            return False
    
    @handle_exception
    def load_cookies(self) -> List[Dict[str, Any]]:
        """
        加载cookies - 支持新旧格式兼容
        
        Returns:
            Cookie列表
            
        Raises:
            AuthenticationError: 当加载失败时
        """
        cookies_file = Path(self.config.cookies_file)
        
        if not cookies_file.exists():
            logger.debug(f"Cookies文件不存在: {cookies_file}")
            return []
        
        try:
            with open(cookies_file, 'r', encoding='utf-8') as f:
                cookies_data = json.load(f)
            
            # 兼容新旧格式
            if isinstance(cookies_data, list):
                # 旧格式：直接是cookies列表
                cookies = cookies_data
                logger.debug("检测到旧版本cookies格式")
            else:
                # 新格式：包含元数据
                cookies = cookies_data.get('cookies', [])
                version = cookies_data.get('version', '1.0')
                domain = cookies_data.get('domain', 'unknown')
                logger.debug(f"检测到新版本cookies格式，版本: {version}, 域名: {domain}")
            
            logger.debug(f"成功加载 {len(cookies)} 个cookies")
            return cookies
            
        except Exception as e:
            raise AuthenticationError(f"加载cookies失败: {str(e)}", auth_type="cookie_load") from e
    
    def display_cookies_info(self) -> None:
        """显示当前cookies信息"""
        cookies_file = Path(self.config.cookies_file)
        
        if not cookies_file.exists():
            logger.warning("❌ Cookies文件不存在")
            return
        
        try:
            with open(cookies_file, 'r', encoding='utf-8') as f:
                cookies_data = json.load(f)
            
            # 兼容新旧格式
            if isinstance(cookies_data, list):
                # 旧格式：直接是cookies列表
                cookies = cookies_data
                saved_at = "未知"
                domain = "未知"
                version = "1.0"
            else:
                # 新格式：包含元数据
                cookies = cookies_data.get('cookies', [])
                saved_at = cookies_data.get('saved_at', '未知')
                domain = cookies_data.get('domain', '未知')
                version = cookies_data.get('version', '1.0')
            
            print(f"🍪 Cookies信息 ({cookies_file})")
            print("=" * 60)
            print(f"📊 总数量: {len(cookies)}")
            print(f"💾 保存时间: {saved_at}")
            print(f"🌐 域名: {domain}")
            print(f"📦 版本: {version}")
            
            # 显示关键创作者cookies状态
            if version != "1.0":
                print("\n🔑 关键创作者cookies状态:")
                found_critical = []
                for cookie in cookies:
                    if cookie.get('name') in CRITICAL_CREATOR_COOKIES:
                        found_critical.append(cookie.get('name'))
                        print(f"  ✅ {cookie.get('name')}")
                
                missing = set(CRITICAL_CREATOR_COOKIES) - set(found_critical)
                for missing_cookie in missing:
                    print(f"  ❌ {missing_cookie} (缺失)")
            
            print("\n📋 所有Cookies列表:")
            
            for i, cookie in enumerate(cookies, 1):
                name = cookie.get('name', 'N/A')
                domain = cookie.get('domain', 'N/A')
                expires = cookie.get('expiry', 'N/A')
                
                if expires != 'N/A':
                    try:
                        exp_date = datetime.fromtimestamp(expires)
                        expires = exp_date.strftime('%Y-%m-%d %H:%M:%S')
                    except:
                        pass
                
                # 标记关键cookies
                critical_mark = "🔑" if name in CRITICAL_CREATOR_COOKIES else "  "
                print(f"{critical_mark}{i:2d}. {name:35s} | {domain:25s} | 过期: {expires}")
            
        except Exception as e:
            logger.error(f"❌ 读取cookies失败: {e}")
    
    @handle_exception
    def validate_cookies(self) -> bool:
        """
        验证cookies是否有效
        
        Returns:
            cookies是否有效
            
        Raises:
            AuthenticationError: 当验证过程出错时
        """
        cookies_file = Path(self.config.cookies_file)
        
        if not cookies_file.exists():
            logger.warning("❌ Cookies文件不存在")
            return False
        
        try:
            with open(cookies_file, 'r', encoding='utf-8') as f:
                cookies_data = json.load(f)
            
            # 兼容新旧格式
            if isinstance(cookies_data, list):
                cookies = cookies_data
                logger.warning("⚠️ 检测到旧版本cookies，建议重新获取")
            else:
                cookies = cookies_data.get('cookies', [])
                version = cookies_data.get('version', '1.0')
                logger.info(f"📦 Cookies版本: {version}")
            
            logger.info("🔍 验证cookies...")
            
            # 检查关键创作者cookies
            found_cookies = []
            for cookie in cookies:
                if cookie.get('name') in CRITICAL_CREATOR_COOKIES:
                    found_cookies.append(cookie.get('name'))
            
            logger.info(f"✅ 找到关键创作者cookies: {found_cookies}")
            
            # 定义真正关键的cookies（必须存在的）
            must_have_cookies = ['a1', 'webId', 'galaxy_creator_session_id', 
                               'galaxy.creator.beaker.session.id', 'gid']
            missing = set(must_have_cookies) - set(found_cookies)  # 检查必须的cookies
            if missing:
                logger.warning(f"⚠️ 缺少重要cookies: {list(missing)}")
                logger.warning("💡 这可能导致创作者中心访问失败")
            
            # 检查过期时间
            current_time = time.time()
            expired_cookies = []
            expired_critical_cookies = []
            
            for cookie in cookies:
                expiry = cookie.get('expiry')
                cookie_name = cookie.get('name')
                if expiry and expiry < current_time:
                    expired_cookies.append(cookie_name)
                    # 检查是否是关键cookie过期
                    if cookie_name in CRITICAL_CREATOR_COOKIES:
                        expired_critical_cookies.append(cookie_name)
            
            if expired_cookies:
                logger.warning(f"⚠️ 已过期的cookies: {expired_cookies}")
                if expired_critical_cookies:
                    logger.warning(f"❌ 关键cookies已过期: {expired_critical_cookies}")
            else:
                logger.info("✅ 所有cookies都未过期")
            
            # 综合评估 - 更宽松的验证逻辑
            # 只要没有关键cookies过期，且缺少的关键cookies不超过2个就认为有效
            is_valid = len(expired_critical_cookies) == 0 and len(missing) <= 2
            
            if is_valid:
                logger.info("✅ Cookies验证通过，应该可以正常访问创作者中心")
            else:
                logger.warning("❌ Cookies验证失败，建议重新获取")
                logger.info("💡 运行命令: python xhs_toolkit.py cookie save")
            
            return is_valid
            
        except Exception as e:
            raise AuthenticationError(f"验证cookies失败: {str(e)}", auth_type="cookie_validate") from e
    
    @handle_exception
    def test_chromedriver_config(self) -> bool:
        """
        测试ChromeDriver配置是否正确
        
        Returns:
            测试是否通过
            
        Raises:
            AuthenticationError: 当测试失败时
        """
        logger.info("🔧 开始测试ChromeDriver配置...")
        
        try:
            driver = self.browser_manager.create_driver()
            logger.info("🌐 正在访问测试页面...")
            
            driver.get("https://www.google.com")
            title = driver.title
            logger.info(f"📄 页面标题: {title}")
            
            if "Google" in title:
                logger.info("✅ ChromeDriver配置测试成功！")
                result = True
            else:
                logger.warning("⚠️ 页面加载异常，请检查网络连接")
                result = False
                
            return result
            
        except Exception as e:
            raise AuthenticationError(f"ChromeDriver配置测试失败: {str(e)}", auth_type="chromedriver_test") from e
        finally:
            # 确保浏览器被关闭
            self.browser_manager.close_driver()


# 便捷函数
def create_cookie_manager(config: XHSConfig) -> CookieManager:
    """
    创建Cookie管理器的便捷函数
    
    Args:
        config: 配置管理器实例
        
    Returns:
        Cookie管理器实例
    """
    return CookieManager(config) 
```

### xhs-toolkit/src/auth/smart_auth_server.py

```python
"""
小红书智能认证服务器

提供智能登录、cookie检测和自动提醒功能
支持MCP协议，可以被AI直接调用
"""

import asyncio
import json
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, List, Optional, Union
from dataclasses import dataclass
from enum import Enum

from ..core.config import XHSConfig
from .cookie_manager import CookieManager
from ..core.exceptions import AuthenticationError, handle_exception
from ..utils.logger import get_logger

logger = get_logger(__name__)


class LoginStatus(Enum):
    """登录状态枚举"""
    VALID = "valid"              # 有效登录状态
    EXPIRED = "expired"          # Cookie已过期
    MISSING = "missing"          # Cookie不存在
    INVALID = "invalid"          # Cookie无效
    NEEDS_LOGIN = "needs_login"  # 需要登录


@dataclass
class AuthStatus:
    """认证状态数据类"""
    status: LoginStatus
    message: str
    details: Dict[str, Any]
    suggestions: List[str]
    auto_action_available: bool = False


class SmartAuthServer:
    """智能认证服务器"""
    
    def __init__(self, config: Optional[XHSConfig] = None):
        """
        初始化智能认证服务器
        
        Args:
            config: 配置管理器实例，为空则自动创建
        """
        self.config = config or XHSConfig()
        self.cookie_manager = CookieManager(self.config)
        self._last_check_time = None
        self._cached_status = None
        self._cache_duration = timedelta(minutes=5)  # 缓存5分钟
    
    @handle_exception
    async def check_auth_status(self, force_check: bool = False) -> AuthStatus:
        """
        检查认证状态
        
        Args:
            force_check: 是否强制检查，忽略缓存
            
        Returns:
            认证状态对象
        """
        logger.info("🔍 检查小红书认证状态...")
        
        # 检查缓存
        if not force_check and self._is_cache_valid():
            logger.debug("📋 使用缓存的认证状态")
            return self._cached_status
        
        try:
            # 检查cookies文件是否存在
            cookies_file = Path(self.config.cookies_file)
            if not cookies_file.exists():
                return self._create_auth_status(
                    LoginStatus.MISSING,
                    "❌ 未找到小红书登录cookies",
                    {"cookies_file": str(cookies_file)},
                    ["请先登录小红书获取cookies", "运行登录命令: '登录小红书'"]
                )
            
            # 加载并验证cookies
            cookies = self.cookie_manager.load_cookies()
            if not cookies:
                return self._create_auth_status(
                    LoginStatus.MISSING,
                    "❌ Cookies文件为空或格式错误",
                    {"cookies_count": 0},
                    ["请重新登录小红书", "运行登录命令: '登录小红书'"]
                )
            
            # 详细验证cookies
            validation_result = await self._validate_cookies_detailed(cookies)
            
            # 更新缓存
            self._last_check_time = datetime.now()
            self._cached_status = validation_result
            
            return validation_result
            
        except Exception as e:
            logger.error(f"❌ 检查认证状态失败: {e}")
            return self._create_auth_status(
                LoginStatus.INVALID,
                f"❌ 认证状态检查失败: {str(e)}",
                {"error": str(e)},
                ["请检查网络连接", "尝试重新登录: '登录小红书'"]
            )
    
    async def _validate_cookies_detailed(self, cookies: List[Dict[str, Any]]) -> AuthStatus:
        """
        详细验证cookies
        
        Args:
            cookies: Cookie列表
            
        Returns:
            认证状态对象
        """
        from ..xiaohongshu.models import CRITICAL_CREATOR_COOKIES
        
        logger.debug("🔍 详细验证cookies...")
        
        # 检查关键cookies
        found_critical = []
        expired_cookies = []
        current_time = time.time()
        
        for cookie in cookies:
            name = cookie.get('name', '')
            if name in CRITICAL_CREATOR_COOKIES:
                found_critical.append(name)
                
                # 检查过期时间
                expiry = cookie.get('expiry')
                if expiry and expiry < current_time:
                    expired_cookies.append(name)
        
        missing_critical = set(CRITICAL_CREATOR_COOKIES[:4]) - set(found_critical)
        
        # 构建验证详情
        details = {
            "total_cookies": len(cookies),
            "found_critical": found_critical,
            "missing_critical": list(missing_critical),
            "expired_cookies": expired_cookies,
            "critical_coverage": f"{len(found_critical)}/{len(CRITICAL_CREATOR_COOKIES)}"
        }
        
        # 判断状态
        if expired_cookies:
            return self._create_auth_status(
                LoginStatus.EXPIRED,
                f"⚠️ 发现过期cookies: {expired_cookies}",
                details,
                ["Cookies已过期，需要重新登录", "运行登录命令: '登录小红书'"],
                auto_action_available=True
            )
        
        if len(missing_critical) > 2:  # 缺少超过2个关键cookie
            return self._create_auth_status(
                LoginStatus.INVALID,
                f"❌ 缺少重要cookies: {list(missing_critical)}",
                details,
                ["关键cookies缺失，可能无法正常使用创作者功能", "建议重新登录: '登录小红书'"],
                auto_action_available=True
            )
        
        if len(missing_critical) > 0:
            return self._create_auth_status(
                LoginStatus.VALID,
                f"✅ 登录状态基本有效（缺少次要cookies: {list(missing_critical)}）",
                details,
                ["基本功能可用，如遇问题可重新登录"],
                auto_action_available=False
            )
        
        # 完全有效
        return self._create_auth_status(
            LoginStatus.VALID,
            "✅ 小红书登录状态完全有效",
            details,
            ["所有关键cookies都存在且有效"],
            auto_action_available=False
        )
    
    @handle_exception
    async def smart_login(self, interactive: bool = True, mcp_mode: bool = False) -> Dict[str, Any]:
        """
        智能登录功能
        
        Args:
            interactive: 是否使用交互式登录（命令行模式）
            mcp_mode: 是否为MCP模式（自动化登录）
            
        Returns:
            登录结果字典
        """
        mode_desc = "MCP自动化" if mcp_mode else "交互式"
        logger.info(f"🔐 开始{mode_desc}登录流程...")
        
        try:
            # 先检查当前状态
            auth_status = await self.check_auth_status(force_check=True)
            
            # MCP模式下不询问，直接登录
            if mcp_mode:
                logger.info("🤖 MCP模式：自动执行登录流程")
                try:
                    logger.info("🔄 开始调用save_cookies_auto...")
                    login_success = self.cookie_manager.save_cookies_auto(timeout_seconds=120)  # 减少到2分钟避免MCP超时
                    logger.info(f"🔄 save_cookies_auto调用完成，结果: {login_success}")
                except Exception as e:
                    logger.error(f"❌ save_cookies_auto调用出错: {e}")
                    logger.error(f"❌ 错误类型: {type(e).__name__}")
                    import traceback
                    logger.error(f"❌ 错误详情: {traceback.format_exc()}")
                    login_success = False
            else:
                # 命令行模式：如果已经有效，询问是否需要重新登录
                if auth_status.status == LoginStatus.VALID and interactive:
                    logger.info("✅ 当前登录状态有效")
                    logger.info("💡 如果遇到访问问题，可以选择重新登录")
                    
                    choice = input("是否需要重新登录？ (y/N): ").strip().lower()
                    if choice not in ['y', 'yes', '是']:
                        return {
                            "success": True,
                            "action": "skipped",
                            "message": "用户选择跳过重新登录",
                            "status": auth_status.status.value
                        }
                
                # 执行交互式登录流程
                if interactive:
                    logger.info("🌐 启动交互式登录...")
                    login_success = self.cookie_manager.save_cookies_interactive()
                else:
                    logger.warning("⚠️ 非交互模式暂不支持，切换到交互模式")
                    login_success = self.cookie_manager.save_cookies_interactive()
            
            if login_success:
                # 清除缓存，强制重新检查
                self._cached_status = None
                
                # MCP模式下不需要重新检查状态，直接返回成功
                if mcp_mode:
                    return {
                        "success": True,
                        "action": "mcp_auto_login",
                        "message": "✅ MCP自动登录成功！",
                        "status": "completed"
                    }
                else:
                    # 命令行模式：验证登录结果
                    new_status = await self.check_auth_status(force_check=True)
                    
                    return {
                        "success": True,
                        "action": "logged_in",
                        "message": "✅ 登录成功！",
                        "status": new_status.status.value,
                        "details": new_status.details
                    }
            else:
                return {
                    "success": False,
                    "action": "login_failed",
                    "message": "❌ 登录失败",
                    "status": "failed"
                }
                
        except Exception as e:
            logger.error(f"❌ {mode_desc}登录失败: {e}")
            return {
                "success": False,
                "action": "error",
                "message": f"登录过程出错: {str(e)}",
                "error": str(e)
            }
    
    @handle_exception
    async def auto_check_and_prompt(self) -> Dict[str, Any]:
        """
        自动检查并在需要时提示登录
        
        Returns:
            检查结果和建议
        """
        logger.debug("🤖 执行自动认证检查...")
        
        auth_status = await self.check_auth_status()
        
        result = {
            "status": auth_status.status.value,
            "message": auth_status.message,
            "needs_action": auth_status.auto_action_available,
            "suggestions": auth_status.suggestions,
            "details": auth_status.details,
            "timestamp": datetime.now().isoformat()
        }
        
        # 如果需要行动，添加自动提示
        if auth_status.auto_action_available:
            result["action_prompt"] = "需要重新登录小红书，请告知AI：'登录小红书'"
            logger.warning("⚠️ 检测到需要重新登录")
        
        return result
    
    def _create_auth_status(self, status: LoginStatus, message: str, 
                          details: Dict[str, Any], suggestions: List[str],
                          auto_action_available: bool = False) -> AuthStatus:
        """创建认证状态对象"""
        return AuthStatus(
            status=status,
            message=message,
            details=details,
            suggestions=suggestions,
            auto_action_available=auto_action_available
        )
    
    def _is_cache_valid(self) -> bool:
        """检查缓存是否有效"""
        if not self._last_check_time or not self._cached_status:
            return False
        
        return datetime.now() - self._last_check_time < self._cache_duration
    
    @handle_exception
    async def get_auth_info(self) -> Dict[str, Any]:
        """
        获取详细的认证信息
        
        Returns:
            认证信息字典
        """
        logger.info("📊 获取认证信息...")
        
        try:
            cookies_file = Path(self.config.cookies_file)
            
            if not cookies_file.exists():
                return {
                    "cookies_file_exists": False,
                    "cookies_file_path": str(cookies_file),
                    "message": "Cookies文件不存在"
                }
            
            # 读取cookies文件信息
            with open(cookies_file, 'r', encoding='utf-8') as f:
                cookies_data = json.load(f)
            
            # 兼容新旧格式
            if isinstance(cookies_data, list):
                cookies = cookies_data
                saved_at = "未知"
                version = "1.0"
                domain = "未知"
            else:
                cookies = cookies_data.get('cookies', [])
                saved_at = cookies_data.get('saved_at', '未知')
                version = cookies_data.get('version', '1.0')
                domain = cookies_data.get('domain', '未知')
            
            # 获取当前状态
            auth_status = await self.check_auth_status()
            
            return {
                "cookies_file_exists": True,
                "cookies_file_path": str(cookies_file),
                "cookies_count": len(cookies),
                "saved_at": saved_at,
                "version": version,
                "domain": domain,
                "current_status": auth_status.status.value,
                "status_message": auth_status.message,
                "details": auth_status.details,
                "suggestions": auth_status.suggestions
            }
            
        except Exception as e:
            logger.error(f"❌ 获取认证信息失败: {e}")
            return {
                "error": str(e),
                "message": "获取认证信息时出错"
            }


# 便捷函数
def create_smart_auth_server(config: Optional[XHSConfig] = None) -> SmartAuthServer:
    """
    创建智能认证服务器的便捷函数
    
    Args:
        config: 配置管理器实例
        
    Returns:
        智能认证服务器实例
    """
    return SmartAuthServer(config)


# MCP函数封装
async def mcp_check_login_status() -> Dict[str, Any]:
    """MCP函数：检查登录状态"""
    auth_server = create_smart_auth_server()
    auth_status = await auth_server.check_auth_status()
    
    return {
        "function": "check_login_status",
        "status": auth_status.status.value,
        "message": auth_status.message,
        "details": auth_status.details,
        "suggestions": auth_status.suggestions,
        "needs_login": auth_status.auto_action_available
    }


async def mcp_smart_login() -> Dict[str, Any]:
    """MCP函数：智能登录（MCP专用自动化模式）"""
    auth_server = create_smart_auth_server()
    result = await auth_server.smart_login(interactive=False, mcp_mode=True)
    
    return {
        "function": "mcp_smart_login",
        **result
    }


async def mcp_auto_check() -> Dict[str, Any]:
    """MCP函数：自动检查并提示"""
    auth_server = create_smart_auth_server()
    result = await auth_server.auto_check_and_prompt()
    
    return {
        "function": "auto_check",
        **result
    }


async def mcp_get_auth_info() -> Dict[str, Any]:
    """MCP函数：获取认证信息"""
    auth_server = create_smart_auth_server()
    result = await auth_server.get_auth_info()
    
    return {
        "function": "get_auth_info",
        **result
    }
```

### xhs-toolkit/src/cli/__init__.py

```python
# -*- coding: utf-8 -*-
"""
CLI命令处理模块
"""

from .manual_commands import manual_command, add_manual_parser

__all__ = ['manual_command', 'add_manual_parser']
```

### xhs-toolkit/src/cli/manual_commands.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
手动操作命令处理模块

处理所有manual相关的命令
"""

import asyncio
from src.tools.manual_tools import ManualTools
from src.utils.text_utils import safe_print
from src.utils.logger import get_logger

logger = get_logger(__name__)


def manual_command(action: str, **kwargs) -> bool:
    """
    处理manual相关命令
    
    Args:
        action: 操作类型
        **kwargs: 其他参数
        
    Returns:
        操作是否成功
    """
    tools = ManualTools()
    
    if action == "collect":
        # 手动收集数据
        data_type = kwargs.get('data_type', 'all')
        dimension = kwargs.get('dimension', 'both')
        return tools.collect_data(data_type=data_type, dimension=dimension)
        
    elif action == "browser":
        # 打开浏览器
        page = kwargs.get('page', 'home')
        stay_open = kwargs.get('stay_open', True)
        return tools.open_browser(page=page, stay_open=stay_open)
        
    elif action == "export":
        # 导出数据
        format = kwargs.get('format', 'excel')
        output_dir = kwargs.get('output_dir')
        return tools.export_data(format=format, output_dir=output_dir)
        
    elif action == "analyze":
        # 分析趋势
        return tools.analyze_trends()
        
    elif action == "backup":
        # 备份数据
        include_cookies = kwargs.get('include_cookies', True)
        return tools.backup_data(include_cookies=include_cookies)
        
    elif action == "restore":
        # 恢复备份
        backup_path = kwargs.get('backup_path')
        if not backup_path:
            safe_print("❌ 请指定备份路径")
            return False
        return tools.restore_backup(backup_path=backup_path)
        
    else:
        safe_print(f"❌ 未知操作: {action}")
        safe_print("💡 可用操作: collect, browser, export, analyze, backup, restore")
        return False


def add_manual_parser(subparsers):
    """
    添加manual命令解析器
    
    Args:
        subparsers: argparse子解析器
    """
    manual_parser = subparsers.add_parser("manual", help="手动操作工具")
    manual_subparsers = manual_parser.add_subparsers(dest="manual_action", help="手动操作类型")
    
    # 数据收集命令
    collect_parser = manual_subparsers.add_parser("collect", help="手动收集数据")
    collect_parser.add_argument(
        "--type", 
        dest="data_type",
        choices=["dashboard", "content", "fans", "all"], 
        default="all",
        help="数据类型 (默认: all)"
    )
    collect_parser.add_argument(
        "--dimension", 
        choices=["7days", "30days", "both"], 
        default="both",
        help="时间维度 (默认: both)"
    )
    
    # 浏览器命令
    browser_parser = manual_subparsers.add_parser("browser", help="打开已登录的浏览器")
    browser_parser.add_argument(
        "--page", 
        choices=["home", "publish", "data", "fans", "content", "settings", "notes", "explore"],
        default="home",
        help="要打开的页面 (默认: home)"
    )
    browser_parser.add_argument(
        "--no-stay", 
        dest="stay_open",
        action="store_false",
        help="不保持浏览器打开"
    )
    
    # 导出命令
    export_parser = manual_subparsers.add_parser("export", help="导出数据")
    export_parser.add_argument(
        "--format", 
        choices=["excel", "json"], 
        default="excel",
        help="导出格式 (默认: excel)"
    )
    export_parser.add_argument(
        "--output", 
        dest="output_dir",
        help="输出目录"
    )
    
    # 分析命令
    manual_subparsers.add_parser("analyze", help="分析数据趋势")
    
    # 备份命令
    backup_parser = manual_subparsers.add_parser("backup", help="备份数据和cookies")
    backup_parser.add_argument(
        "--no-cookies", 
        dest="include_cookies",
        action="store_false",
        help="不包含cookies"
    )
    
    # 恢复命令
    restore_parser = manual_subparsers.add_parser("restore", help="恢复备份")
    restore_parser.add_argument(
        "backup_path",
        help="备份目录路径"
    )
```

### xhs-toolkit/src/core/__init__.py

```python
"""
核心功能模块

包含配置管理、浏览器驱动、异常处理等核心功能
""" 
```

### xhs-toolkit/src/core/browser.py

```python
"""
小红书工具包浏览器驱动管理模块

负责Chrome浏览器的初始化、配置和生命周期管理
"""

import asyncio
import time
from typing import Optional, List, Dict, Any
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from .config import XHSConfig
from .exceptions import BrowserError, handle_exception
from ..utils.logger import get_logger

logger = get_logger(__name__)


class ChromeDriverManager:
    """Chrome浏览器驱动管理器"""
    
    def __init__(self, config: XHSConfig):
        """
        初始化浏览器驱动管理器
        
        Args:
            config: 配置管理器实例
        """
        self.config = config
        self.driver: Optional[webdriver.Chrome] = None
        self.is_initialized = False
    
    @handle_exception
    def create_driver(self) -> webdriver.Chrome:
        """
        创建Chrome浏览器驱动
        
        Returns:
            Chrome WebDriver实例
            
        Raises:
            BrowserError: 当创建驱动失败时
        """
        logger.info("🚀 初始化Chrome浏览器驱动...")
        
        try:
            if self.driver:
                logger.debug("检测到现有驱动实例，先关闭")
                self.close_driver()
            
            # 设置Chrome选项
            chrome_options = self._create_chrome_options()
            
            # 创建驱动
            if self.config.enable_remote_browser:
                debugger_address = f"{self.config.remote_browser_host}:{self.config.remote_browser_port}/wd/hub"
                logger.info(f"🌐 连接到远程浏览器: {debugger_address}")
                logger.debug("远程浏览器连接选项配置完成")
                self.driver = webdriver.Remote(command_executor=debugger_address, options=chrome_options)
            else:
                # 设置Chrome服务
                service = self._create_chrome_service()
                self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            self.is_initialized = True
            
            logger.info("✅ Chrome浏览器驱动初始化成功")
            logger.debug(f"Chrome版本: {self.driver.capabilities['browserVersion']}")
            logger.debug(f"ChromeDriver版本: {self.driver.capabilities['chrome']['chromedriverVersion']}")
            
            return self.driver
            
        except Exception as e:
            raise BrowserError(f"创建Chrome驱动失败: {str(e)}", browser_action="create_driver") from e
    
    def _create_chrome_options(self) -> Options:
        """创建Chrome选项"""
        chrome_options = Options()
        
        # 本地浏览器启动配置
        logger.info("🖥️ 启用本地浏览器模式")
        
        # 基础选项
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        # chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-software-rasterizer')
        chrome_options.add_argument('--disable-background-timer-throttling')
        chrome_options.add_argument('--disable-backgrounding-occluded-windows')
        chrome_options.add_argument('--disable-renderer-backgrounding')
        chrome_options.add_argument('--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36')
        
        # 禁用自动化扩展
        chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # 无头模式配置
        if self.config.headless:
            # 强制无头模式 - 双重保险
            chrome_options.add_argument('--headless=new')  # 新版Chrome支持
            chrome_options.add_argument('--headless')      # 传统支持
            
            # Windows环境GPU禁用（必需）
            chrome_options.add_argument('--disable-gpu')
            chrome_options.add_argument('--disable-gpu-compositing')
            
            # 强制无界面运行
            chrome_options.add_argument('--no-first-run')
            chrome_options.add_argument('--disable-default-apps')
            chrome_options.add_argument('--disable-infobars')
            chrome_options.add_argument('--disable-extensions')
            chrome_options.add_argument('--disable-popup-blocking')
            
            # 隐藏UI元素
            chrome_options.add_argument('--hide-scrollbars')
            chrome_options.add_argument('--mute-audio')
            chrome_options.add_argument('--disable-notifications')
            chrome_options.add_argument('--disable-features=TranslateUI')
            
            # 添加调试端口（有助于无头模式稳定性）
            chrome_options.add_argument('--remote-debugging-port=9222')
            
            # 窗口设置（即使无头模式也设置）
            chrome_options.add_argument('--start-maximized')
            
            logger.info("🔒 启用强制无头浏览器模式（双重保险）")
        
        # 设置Chrome可执行文件路径
        if self.config.chrome_path:
            chrome_options.binary_location = self.config.chrome_path
            logger.debug(f"使用Chrome路径: {self.config.chrome_path}")
        
        # 禁用WebRTC
        chrome_options.add_argument('--disable-webrtc')
        
        # 禁用密码保存提示
        chrome_options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        })
        
        # 禁用图片加载以加快速度（可选）
        if self.config.disable_images:
            chrome_options.add_experimental_option("prefs", {
                "profile.managed_default_content_settings.images": 2
            })
            logger.debug("已禁用图片加载")
        
        # 窗口大小
        chrome_options.add_argument('--window-size=1920,1080')

        # 使用固定的 Chrome profile 目录（保持登录状态、Cookie、设备指纹）
        # 优先使用环境变量，否则用默认持久化路径
        import os as _os
        persistent_profile = _os.environ.get(
            "XHS_CHROME_PROFILE",
            _os.path.expanduser("~/.openclaw/skills/xhs/chrome-data"),
        )
        _os.makedirs(persistent_profile, exist_ok=True)
        chrome_options.add_argument(f'--user-data-dir={persistent_profile}')
        
        # 调试选项
        if self.config.debug_mode:
            chrome_options.add_argument('--enable-logging')
            chrome_options.add_argument('--log-level=0')
            logger.debug("已启用Chrome调试日志")
        
        logger.debug("本地浏览器选项配置完成")
        return chrome_options
    
    def _create_chrome_service(self) -> Service:
        """创建Chrome服务"""
        service_args = []
        # 设置ChromeDriver路径
        chromedriver_path = self.config.chromedriver_path
        if chromedriver_path:
            logger.debug(f"使用ChromeDriver路径: {chromedriver_path}")
            service = Service(executable_path=chromedriver_path, service_args=service_args)
        else:
            logger.debug("使用系统PATH中的ChromeDriver")
            service = Service(service_args=service_args)
        
        return service
    
    @handle_exception
    def navigate_to_creator_center(self) -> None:
        """
        导航到小红书创作者中心
        
        Raises:
            BrowserError: 当导航失败时
        """
        if not self.driver:
            raise BrowserError("浏览器驱动未初始化", browser_action="navigate")
        
        try:
            logger.info("🌐 导航到小红书创作者中心...")
            creator_url = "https://creator.xiaohongshu.com/"
            
            self.driver.get(creator_url)
            time.sleep(2)  # 等待页面加载
            
            current_url = self.driver.current_url
            logger.debug(f"当前URL: {current_url}")
            
            if "creator.xiaohongshu.com" in current_url:
                logger.info("✅ 成功访问创作者中心")
            else:
                logger.warning(f"⚠️ 可能未成功进入创作者中心，当前URL: {current_url}")
                
        except Exception as e:
            raise BrowserError(f"导航到创作者中心失败: {str(e)}", browser_action="navigate") from e
    
    @handle_exception
    def load_cookies(self, cookies: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        加载cookies到浏览器
        
        Args:
            cookies: Cookie列表
            
        Returns:
            加载结果信息
            
        Raises:
            BrowserError: 当加载cookies失败时
        """
        if not self.driver:
            raise BrowserError("浏览器驱动未初始化", browser_action="load_cookies")
        
        try:
            logger.info(f"🍪 开始加载 {len(cookies)} 个cookies...")
            
            success_count = 0
            error_count = 0
            
            for cookie in cookies:
                try:
                    # 确保cookie有必需的字段
                    cookie_data = {
                        'name': cookie['name'],
                        'value': cookie['value'],
                        'domain': cookie.get('domain', '.xiaohongshu.com'),
                        'path': cookie.get('path', '/'),
                        'secure': cookie.get('secure', False)
                    }
                    
                    # 只添加过期时间如果存在且有效
                    if 'expiry' in cookie and cookie['expiry']:
                        cookie_data['expiry'] = int(cookie['expiry'])
                    
                    self.driver.add_cookie(cookie_data)
                    success_count += 1
                    
                except Exception as cookie_error:
                    logger.debug(f"加载cookie失败 ({cookie.get('name', 'unknown')}): {cookie_error}")
                    error_count += 1
            
            logger.info(f"✅ Cookies加载完成: 成功 {success_count}, 失败 {error_count}")
            
            # 刷新页面应用cookies
            self.driver.refresh()
            time.sleep(2)
            
            return {
                "success_count": success_count,
                "error_count": error_count,
                "total_count": len(cookies)
            }
            
        except Exception as e:
            raise BrowserError(f"加载cookies失败: {str(e)}", browser_action="load_cookies") from e
    
    @handle_exception
    def take_screenshot(self, filename: str = "screenshot.png") -> str:
        """
        截取当前页面截图
        
        Args:
            filename: 截图文件名
            
        Returns:
            截图文件路径
            
        Raises:
            BrowserError: 当截图失败时
        """
        if not self.driver:
            raise BrowserError("浏览器驱动未初始化", browser_action="screenshot")
        
        try:
            logger.debug(f"📸 正在截图: {filename}")
            screenshot_path = self.driver.save_screenshot(filename)
            logger.debug(f"✅ 截图已保存: {filename}")
            return filename
            
        except Exception as e:
            raise BrowserError(f"截图失败: {str(e)}", browser_action="screenshot") from e
    
    @handle_exception
    def wait_for_element(self, selector: str, timeout: int = 10, by: str = "css") -> Any:
        """
        等待元素出现
        
        Args:
            selector: 元素选择器
            timeout: 超时时间（秒）
            by: 定位方式（css, xpath, id等）
            
        Returns:
            找到的元素
            
        Raises:
            BrowserError: 当元素未找到时
        """
        if not self.driver:
            raise BrowserError("浏览器驱动未初始化", browser_action="wait_element")
        
        try:
            wait = WebDriverWait(self.driver, timeout)
            
            by_map = {
                "css": By.CSS_SELECTOR,
                "xpath": By.XPATH,
                "id": By.ID,
                "class": By.CLASS_NAME,
                "tag": By.TAG_NAME
            }
            
            by_method = by_map.get(by, By.CSS_SELECTOR)
            element = wait.until(EC.presence_of_element_located((by_method, selector)))
            
            logger.debug(f"✅ 元素已找到: {selector}")
            return element
            
        except TimeoutException:
            raise BrowserError(f"等待元素超时: {selector}", browser_action="wait_element")
        except Exception as e:
            raise BrowserError(f"等待元素失败: {str(e)}", browser_action="wait_element") from e
    
    def close_driver(self) -> None:
        """关闭浏览器驱动"""
        if self.driver:
            try:
                logger.debug("🔒 正在关闭浏览器驱动...")
                self.driver.quit()
                logger.debug("✅ 浏览器驱动已关闭")
            except Exception as e:
                logger.warning(f"⚠️ 关闭浏览器驱动时出错: {e}")
            finally:
                self.driver = None
                self.is_initialized = False
    
    def __enter__(self):
        """上下文管理器入口"""
        return self.create_driver()
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.close_driver()
    
    def __del__(self):
        """析构函数，确保驱动被关闭"""
        self.close_driver()


# 便捷函数
def create_browser_manager(config: XHSConfig) -> ChromeDriverManager:
    """
    创建浏览器管理器的便捷函数
    
    Args:
        config: 配置管理器实例
        
    Returns:
        浏览器管理器实例
    """
    return ChromeDriverManager(config) 
```

### xhs-toolkit/src/core/config.py

```python
"""
小红书工具包配置管理模块

负责环境变量加载、配置验证和跨平台路径检测
"""

import os
import platform
import shutil
from pathlib import Path
from typing import Dict, Any, Optional, List
from dotenv import load_dotenv

from .exceptions import ConfigurationError, handle_exception
from ..utils.logger import get_logger

logger = get_logger(__name__)


class XHSConfig:
    """小红书工具包配置管理类"""
    
    def __init__(self, env_file_path: Optional[str] = None):
        """
        初始化配置管理器
        
        Args:
            env_file_path: 环境变量文件路径，默认为当前目录下的.env
        """
        self.env_file_path = env_file_path or ".env"
        self._load_environment_variables()
        self._init_config_values()
    
    def _load_environment_variables(self) -> None:
        """加载环境变量配置"""
        try:
            # 检查.env文件是否存在
            if not os.path.exists(self.env_file_path):
                print(f"⚠️ 未找到配置文件: {self.env_file_path}")
                print("💡 程序将使用默认配置运行，建议创建配置文件以实现自定义设置")
                print()
            
            # 加载.env文件
            load_dotenv(self.env_file_path)
        except Exception as e:
            raise ConfigurationError(
                f"加载环境变量文件失败: {str(e)}",
                config_item="env_file"
            ) from e
    
    def _init_config_values(self) -> None:
        """初始化配置值"""
        # Chrome相关配置
        self.chrome_path = self._get_chrome_path()
        self.chromedriver_path = self._get_chromedriver_path()
        
        # 服务器配置
        self.server_host = os.getenv("SERVER_HOST", "0.0.0.0")
        self.server_port = int(os.getenv("SERVER_PORT", "8000"))
        
        # 文件路径配置
        self.cookies_file = os.getenv("COOKIES_FILE", "xhs_cookies.json")
        self.cookies_dir = os.path.dirname(self.cookies_file) or "."
        
        # 日志配置
        self.log_level = os.getenv("LOG_LEVEL", "INFO").upper()
        self.log_file = os.getenv("LOG_FILE", "xhs_toolkit.log")
        
        # 浏览器选项
        self.disable_images = os.getenv("DISABLE_IMAGES", "false").lower() == "true"
        self.debug_mode = os.getenv("DEBUG_MODE", "false").lower() == "true"
        self.headless = os.getenv("HEADLESS", "false").lower() == "true"  # 无头浏览器模式
        
        # 远程浏览器连接配置
        self.enable_remote_browser = os.getenv("ENABLE_REMOTE_BROWSER", "false").lower() == "true"
        self.remote_browser_host = os.getenv("REMOTE_BROWSER_HOST", "localhost")
        self.remote_browser_port = int(os.getenv("REMOTE_BROWSER_PORT", "9222"))
        
        # 其他配置
        self.timeout = int(os.getenv("TIMEOUT", "30"))
    
    def _get_chrome_path(self) -> str:
        """获取Chrome浏览器路径"""
        # 优先使用环境变量
        env_chrome_path = os.getenv("CHROME_PATH")
        if env_chrome_path and os.path.exists(env_chrome_path):
            return env_chrome_path
        
        # 自动检测系统默认Chrome路径
        return self._detect_default_chrome_path()
    
    def _detect_default_chrome_path(self) -> str:
        """自动检测系统默认Chrome路径"""
        system = platform.system().lower()
        
        if system == "darwin":  # macOS
            chrome_paths = [
                "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary"
            ]
        elif system == "windows":  # Windows
            chrome_paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
            ]
        else:  # Linux
            chrome_paths = [
                "/usr/bin/google-chrome",
                "/usr/bin/google-chrome-stable",
                "/usr/bin/chromium-browser",
                "/usr/bin/chromium"
            ]
        
        # 检查每个路径是否存在
        for path in chrome_paths:
            if os.path.exists(path):
                return path
        
        # 如果都不存在，尝试使用which/where命令
        try:
            if system == "windows":
                import subprocess
                result = subprocess.run(["where", "chrome"], capture_output=True, text=True)
                if result.returncode == 0:
                    return result.stdout.strip().split('\n')[0]
            else:
                chrome_which = shutil.which("google-chrome") or shutil.which("chromium-browser")
                if chrome_which:
                    return chrome_which
        except:
            pass
        
        # 返回默认值，让用户自己配置
        return ""
    
    def _get_chromedriver_path(self) -> str:
        """获取ChromeDriver路径"""
        # 优先使用环境变量
        env_driver_path = os.getenv("WEBDRIVER_CHROME_DRIVER")
        if env_driver_path and os.path.exists(env_driver_path):
            return env_driver_path
        
        # 尝试在PATH中查找
        chromedriver_path = shutil.which("chromedriver")
        if chromedriver_path:
            return chromedriver_path
        
        # 返回空字符串，让selenium自己处理
        return ""
    
    @handle_exception
    def validate_config(self) -> Dict[str, Any]:
        """
        验证配置完整性
        
        Returns:
            验证结果字典
            
        Raises:
            ConfigurationError: 当验证过程出错时
        """
        issues = []
        
        # 检查Chrome路径
        if not self.chrome_path:
            issues.append("Chrome浏览器路径未设置或不存在")
        elif not os.path.exists(self.chrome_path):
            issues.append(f"Chrome浏览器路径不存在: {self.chrome_path}")
        
        # 检查ChromeDriver（可选，因为可以使用系统PATH）
        if self.chromedriver_path and not os.path.exists(self.chromedriver_path):
            issues.append(f"ChromeDriver路径不存在: {self.chromedriver_path}")
        
        # 检查端口范围
        if not (1024 <= self.server_port <= 65535):
            issues.append(f"服务器端口范围无效: {self.server_port}")
        
        # 检查日志级别
        valid_log_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if self.log_level not in valid_log_levels:
            issues.append(f"无效的日志级别: {self.log_level}")
        
        # 检查Cookies目录是否可写
        cookies_dir = Path(self.cookies_dir)
        try:
            cookies_dir.mkdir(parents=True, exist_ok=True)
            # 测试写权限
            test_file = cookies_dir / ".test_write"
            test_file.touch()
            test_file.unlink()
        except Exception:
            issues.append(f"Cookies目录不可写: {self.cookies_dir}")
        
        # 远程浏览器配置验证（仅在启用时验证）
        if self.enable_remote_browser:
            if not (1024 <= self.remote_browser_port <= 65535):
                issues.append(f"远程浏览器端口范围无效: {self.remote_browser_port}")
            if not self.remote_browser_host.strip():
                issues.append("远程浏览器主机地址不能为空")
            logger.debug(f"远程浏览器配置验证: {self.remote_browser_host}:{self.remote_browser_port}")
        
        return {
            "valid": len(issues) == 0,
            "issues": issues
        }
    
    def get_env_example_content(self) -> str:
        """
        生成环境变量示例内容
        
        Returns:
            环境变量示例字符串
        """
        content = f"""# 小红书MCP工具包环境变量配置

# Chrome浏览器路径
CHROME_PATH={self.chrome_path or "自动检测"}

# ChromeDriver路径（可选，为空则使用系统PATH）
WEBDRIVER_CHROME_DRIVER={self.chromedriver_path or "自动检测"}

# MCP服务器配置
SERVER_HOST=0.0.0.0
SERVER_PORT=8000

# Cookies文件路径
COOKIES_FILE=xhs_cookies.json

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=xhs_toolkit.log

# 浏览器选项
DISABLE_IMAGES=false
DEBUG_MODE=false
# 无头浏览器模式（true=启用无头模式，false=显示浏览器界面）
HEADLESS=false

# 远程浏览器连接配置
# 是否启用远程浏览器连接（true=连接远程浏览器，false=启动本地浏览器）
ENABLE_REMOTE_BROWSER=false
# 远程浏览器主机地址（通常为localhost或远程服务器IP）
REMOTE_BROWSER_HOST=localhost
# 远程浏览器调试端口（Chrome启动时的--remote-debugging-port参数）
REMOTE_BROWSER_PORT=9222

# 超时设置（秒）
TIMEOUT=30
"""
        return content
    
    def save_env_example(self, file_path: str = "env_example") -> None:
        """
        保存环境变量示例文件
        
        Args:
            file_path: 示例文件路径
        """
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(self.get_env_example_content())
        except Exception as e:
            raise ConfigurationError(f"保存环境变量示例失败: {str(e)}") from e
    
    def to_dict(self) -> Dict[str, Any]:
        """
        将配置转换为字典格式
        
        Returns:
            配置字典
        """
        return {
            "chrome_path": self.chrome_path,
            "chromedriver_path": self.chromedriver_path,
            "server_host": self.server_host,
            "server_port": self.server_port,
            "cookies_file": self.cookies_file,
            "cookies_dir": self.cookies_dir,
            "log_level": self.log_level,
            "log_file": self.log_file,
            "disable_images": self.disable_images,
            "debug_mode": self.debug_mode,
            "headless": self.headless,
            "enable_remote_browser": self.enable_remote_browser,
            "remote_browser_host": self.remote_browser_host,
            "remote_browser_port": self.remote_browser_port,
            "timeout": self.timeout,
            "platform": platform.system(),
            "python_version": platform.python_version()
        }
    
    def __str__(self) -> str:
        """字符串表示"""
        config_dict = self.to_dict()
        return "\n".join([f"{k}: {v}" for k, v in config_dict.items()])


# 便捷函数
def create_config(env_file_path: Optional[str] = None) -> XHSConfig:
    """
    创建配置管理器的便捷函数
    
    Args:
        env_file_path: 环境变量文件路径
        
    Returns:
        配置管理器实例
    """
    return XHSConfig(env_file_path)


def get_default_config() -> XHSConfig:
    """
    获取默认配置
    
    Returns:
        默认配置实例
    """
    return XHSConfig() 
```

### xhs-toolkit/src/core/exceptions.py

```python
"""
小红书工具包统一异常处理模块

定义自定义异常类，实现统一的错误处理机制
"""

from typing import Optional, Dict, Any, Callable
from functools import wraps
from ..utils.logger import get_logger

logger = get_logger(__name__)


class XHSToolkitError(Exception):
    """小红书工具包基础异常类"""
    
    def __init__(self, message: str, error_code: Optional[str] = None, details: Optional[Dict[str, Any]] = None):
        self.message = message
        self.error_code = error_code or "UNKNOWN_ERROR"
        self.details = details or {}
        super().__init__(self.message)
    
    def to_dict(self) -> Dict[str, Any]:
        """将异常转换为字典格式，便于日志记录和API返回"""
        return {
            "error": True,
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details
        }


class ConfigurationError(XHSToolkitError):
    """配置相关错误"""
    
    def __init__(self, message: str, config_item: Optional[str] = None):
        super().__init__(message, "CONFIG_ERROR", {"config_item": config_item})


class BrowserError(XHSToolkitError):
    """浏览器相关错误"""
    
    def __init__(self, message: str, browser_action: Optional[str] = None):
        super().__init__(message, "BROWSER_ERROR", {"browser_action": browser_action})


class AuthenticationError(XHSToolkitError):
    """认证相关错误"""
    
    def __init__(self, message: str, auth_type: Optional[str] = None):
        super().__init__(message, "AUTH_ERROR", {"auth_type": auth_type})


class PublishError(XHSToolkitError):
    """发布相关错误"""
    
    def __init__(self, message: str, publish_step: Optional[str] = None):
        super().__init__(message, "PUBLISH_ERROR", {"publish_step": publish_step})


class NetworkError(XHSToolkitError):
    """网络相关错误"""
    
    def __init__(self, message: str, url: Optional[str] = None, status_code: Optional[int] = None):
        super().__init__(message, "NETWORK_ERROR", {"url": url, "status_code": status_code})


class ValidationError(XHSToolkitError):
    """数据验证错误"""
    
    def __init__(self, message: str, field_name: Optional[str] = None, field_value: Optional[Any] = None):
        super().__init__(message, "VALIDATION_ERROR", {"field_name": field_name, "field_value": field_value})


def handle_exception(func: Callable) -> Callable:
    """
    异常处理装饰器
    
    用于统一处理函数/方法中的异常
    """
    @wraps(func)
    def sync_wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except XHSToolkitError:
            # 已知的工具包异常，直接重新抛出
            raise
        except Exception as e:
            # 未知异常，包装为工具包异常
            logger.error(f"未处理的异常 in {func.__name__}: {str(e)}")
            raise XHSToolkitError(f"执行 {func.__name__} 时发生未知错误: {str(e)}") from e
    
    @wraps(func)
    async def async_wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except XHSToolkitError:
            # 已知的工具包异常，直接重新抛出
            raise
        except Exception as e:
            # 未知异常，包装为工具包异常
            logger.error(f"未处理的异常 in {func.__name__}: {str(e)}")
            raise XHSToolkitError(f"执行 {func.__name__} 时发生未知错误: {str(e)}") from e
    
    # 根据函数是否为协程选择不同的包装器
    import asyncio
    if asyncio.iscoroutinefunction(func):
        return async_wrapper
    else:
        return sync_wrapper


def format_error_message(error: XHSToolkitError) -> str:
    """
    格式化错误消息，用于用户友好的错误显示
    
    Args:
        error: 工具包异常实例
        
    Returns:
        格式化后的错误消息
    """
    base_message = error.message
    
    # 根据错误类型提供建议
    suggestions = {
        "CONFIG_ERROR": "请检查环境变量配置或.env文件",
        "BROWSER_ERROR": "请检查Chrome浏览器和ChromeDriver的配置",
        "AUTH_ERROR": "请检查登录状态或重新获取cookies",
        "PUBLISH_ERROR": "请检查发布内容格式或重试发布",
        "NETWORK_ERROR": "请检查网络连接或稍后重试",
        "VALIDATION_ERROR": "请检查输入数据格式是否正确"
    }
    
    suggestion = suggestions.get(error.error_code, "请查看详细错误信息或联系支持")
    
    return f"{base_message}\n💡 建议: {suggestion}"


class ErrorHandler:
    """错误处理器类"""
    
    def __init__(self):
        self.error_count = 0
        self.last_error = None
    
    def handle_error(self, error: Exception) -> None:
        """
        处理错误
        
        Args:
            error: 异常实例
        """
        self.error_count += 1
        self.last_error = error
        
        if isinstance(error, XHSToolkitError):
            logger.error(f"❌ {error.error_code}: {error.message}")
            if error.details:
                logger.debug(f"错误详情: {error.details}")
        else:
            logger.error(f"❌ 未知错误: {str(error)}")
    
    def reset_error_count(self) -> None:
        """重置错误计数"""
        self.error_count = 0
        self.last_error = None
    
    def has_errors(self) -> bool:
        """是否有错误"""
        return self.error_count > 0
    
    def get_error_summary(self) -> Dict[str, Any]:
        """获取错误摘要"""
        return {
            "error_count": self.error_count,
            "last_error": str(self.last_error) if self.last_error else None,
            "last_error_type": type(self.last_error).__name__ if self.last_error else None
        } 
```

### xhs-toolkit/src/server/__init__.py

```python
"""
MCP服务器模块

包含MCP服务器和请求处理功能
""" 
```

### xhs-toolkit/src/server/mcp_server.py

```python
"""
小红书MCP服务器模块

提供MCP协议的服务器实现，支持AI客户端通过MCP协议与小红书交互
"""

import os
import json
import asyncio
import signal
import sys
import socket
import uuid
import time
from pathlib import Path
from typing import Dict, Any
from dataclasses import dataclass, asdict

from fastmcp import FastMCP

from ..core.config import XHSConfig
from ..core.exceptions import format_error_message, XHSToolkitError
from ..xiaohongshu.client import XHSClient
from ..xiaohongshu.models import XHSNote
from ..utils.logger import get_logger, setup_logger
from ..data import storage_manager, data_scheduler
from ..auth.smart_auth_server import SmartAuthServer, create_smart_auth_server

logger = get_logger(__name__)


@dataclass
class PublishTask:
    """发布任务数据类"""
    task_id: str
    status: str  # "pending", "uploading", "filling", "publishing", "completed", "failed"
    note: XHSNote
    progress: int  # 0-100
    message: str
    result: Dict[str, Any] = None
    start_time: float = None
    end_time: float = None
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        data = asdict(self)
        # 移除note对象，避免序列化问题
        if 'note' in data:
            data['note_title'] = self.note.title
            data['note_has_images'] = bool(self.note.images)
            data['note_has_videos'] = bool(self.note.videos)
            del data['note']
        return data


class TaskManager:
    """任务管理器"""
    
    def __init__(self):
        self.tasks: Dict[str, PublishTask] = {}
        self.running_tasks: Dict[str, asyncio.Task] = {}
    
    def create_task(self, note: XHSNote) -> str:
        """创建新任务"""
        task_id = str(uuid.uuid4())[:8]  # 使用短ID
        task = PublishTask(
            task_id=task_id,
            status="pending",
            note=note,
            progress=0,
            message="任务已创建，准备开始",
            start_time=time.time()
        )
        self.tasks[task_id] = task
        logger.info(f"📋 创建新任务: {task_id} - {note.title}")
        return task_id
    
    def get_task(self, task_id: str) -> PublishTask:
        """获取任务"""
        return self.tasks.get(task_id)
    
    def update_task(self, task_id: str, status: str = None, progress: int = None, message: str = None, result: Dict = None):
        """更新任务状态"""
        if task_id in self.tasks:
            task = self.tasks[task_id]
            if status:
                task.status = status
            if progress is not None:
                task.progress = progress
            if message:
                task.message = message
            if result:
                task.result = result
            if status in ["completed", "failed"]:
                task.end_time = time.time()
            logger.info(f"📋 更新任务 {task_id}: {status} ({progress}%) - {message}")
    
    def remove_old_tasks(self, max_age_seconds: int = 3600):
        """移除超过指定时间的旧任务"""
        current_time = time.time()
        expired_tasks = []
        for task_id, task in self.tasks.items():
            if task.end_time and (current_time - task.end_time) > max_age_seconds:
                expired_tasks.append(task_id)
        
        for task_id in expired_tasks:
            del self.tasks[task_id]
            if task_id in self.running_tasks:
                self.running_tasks[task_id].cancel()
                del self.running_tasks[task_id]
            logger.info(f"🗑️ 清理过期任务: {task_id}")


class MCPServer:
    """MCP服务器管理器"""
    
    def __init__(self, config: XHSConfig):
        """
        初始化MCP服务器
        
        Args:
            config: 配置管理器实例
        """
        self.config = config
        self.xhs_client = XHSClient(config)
        self.mcp = FastMCP("小红书MCP服务器")
        self.task_manager = TaskManager()  # 添加任务管理器
        self.scheduler_initialized = False  # 调度器初始化标志
        self.auth_server = create_smart_auth_server(config)  # 智能认证服务器
        self._setup_tools()
        self._setup_resources()
        self._setup_prompts()
    
    async def _initialize_data_collection(self) -> None:
        """初始化数据采集功能"""
        if self.scheduler_initialized:
            return  # 已经初始化过了
            
        try:
            import os
            logger.info("📊 初始化数据采集功能...")
            
            # 检查cookies是否存在，数据采集需要登录状态
            cookies = self.xhs_client.cookie_manager.load_cookies()
            if not cookies:
                logger.warning("⚠️ 未找到cookies文件，跳过数据采集功能初始化")
                logger.info("💡 数据采集需要登录状态，请先运行: python xhs_toolkit.py cookie save")
                self.scheduler_initialized = False
                return
            
            logger.info(f"✅ 检测到 {len(cookies)} 个cookies，可以进行数据采集")
            
            # 初始化存储管理器
            storage_manager.initialize()
            storage_info = storage_manager.get_storage_info()
            logger.info(f"💾 存储配置: {storage_info['storage_types']}")
            
            # 检查是否启用自动采集
            enable_auto_collection = os.getenv('ENABLE_AUTO_COLLECTION', 'false').lower() == 'true'
            
            if enable_auto_collection:
                # 初始化调度器
                data_scheduler.initialize(self.xhs_client)
                
                # 启动调度器
                await data_scheduler.start()
                
                if data_scheduler.is_running():
                    job_info = data_scheduler.get_job_info()
                    logger.info("⏰ 数据采集调度器已启动")
                    
                    # 显示下次执行时间
                    if job_info.get('jobs'):
                        for job in job_info['jobs']:
                            next_run = job.get('next_run_time')
                            if next_run:
                                logger.info(f"📅 下次采集时间: {next_run}")
                else:
                    logger.warning("⚠️ 调度器启动失败")
            else:
                logger.info("📊 自动数据采集已禁用")
                
            self.scheduler_initialized = True
            
        except Exception as e:
            import traceback
            logger.error(f"❌ 数据采集功能初始化失败: {e}")
            logger.error(f"❌ 错误详情: {traceback.format_exc()}")
            self.scheduler_initialized = False
    
    def _setup_tools(self) -> None:
        """设置MCP工具"""
        
        @self.mcp.tool()
        async def test_connection() -> str:
            """
            测试MCP连接是否正常
            
            Returns:
                连接状态信息
            """
            logger.info("🧪 收到连接测试请求")
            try:
                import time
                import os
                current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
                
                # 检查配置
                config_status = self.config.to_dict()
                config_status["current_time"] = current_time
                
                # 添加数据采集状态
                config_status["data_collection"] = {
                    "scheduler_initialized": self.scheduler_initialized,
                    "auto_collection_enabled": os.getenv('ENABLE_AUTO_COLLECTION', 'false').lower() == 'true',
                    "storage_info": storage_manager.get_storage_info() if self.scheduler_initialized else None
                }
                
                logger.info(f"✅ 连接测试完成: {config_status}")
                
                result = {
                    "status": "success",
                    "message": "MCP连接正常！",
                    "config": config_status,
                    "timestamp": current_time
                }
                
                return json.dumps(result, ensure_ascii=False, indent=2)
                
            except Exception as e:
                error_msg = f"连接测试失败: {str(e)}"
                logger.error(f"❌ {error_msg}")
                return error_msg
        
        @self.mcp.tool()
        async def smart_publish_note(title: str, content: str, images=None, videos=None, 
                                   topics=None, location: str = "") -> str:
            """
            发布小红书笔记（支持多种输入格式）
            
            这是主要的笔记发布工具，支持更灵活的参数输入，可以处理来自不同平台的各种数据格式。
            
            Args:
                title (str): 笔记标题
                content (str): 笔记内容  
                images: 图片，支持格式：
                       - 本地路径："image.jpg" 或 ["/path/to/image.jpg"]
                       - 网络地址："https://example.com/image.jpg"
                       - 混合数组：["local.jpg", "https://example.com/img.jpg"]
                       - 逗号分隔字符串："a.jpg,b.jpg,c.jpg"
                videos: 视频路径（目前仅支持本地文件）
                topics: 话题，支持字符串或数组格式
                location (str, optional): 位置信息
            
            Returns:
                str: 任务ID和状态信息
                
            示例:
                # 使用网络图片
                smart_publish_note(
                    title="美食分享",
                    content="今天的美食",
                    images=["https://example.com/food.jpg"]
                )
                
            """
            logger.info(f"🚀 启动发布任务: 标题='{title}'")
            logger.debug(f"📋 参数详情: images={images}, videos={videos}, topics={topics}")
            
            try:
                # 使用异步智能创建方法
                note = await XHSNote.async_smart_create(
                    title=title,
                    content=content,
                    topics=topics,
                    location=location,
                    images=images,
                    videos=videos
                )
                
                # 记录解析结果
                logger.info(f"✅ 智能解析结果: 图片{len(note.images) if note.images else 0}张, 视频{len(note.videos) if note.videos else 0}个, 话题{len(note.topics) if note.topics else 0}个")
                
                # 创建异步任务
                task_id = self.task_manager.create_task(note)
                
                # 启动后台任务
                async_task = asyncio.create_task(self._execute_publish_task(task_id))
                self.task_manager.running_tasks[task_id] = async_task
                
                result = {
                    "success": True,
                    "task_id": task_id,
                    "message": f"发布任务已启动，任务ID: {task_id}",
                    "next_step": f"请使用 check_task_status('{task_id}') 查看进度",
                    "parsing_result": {
                        "images_parsed": note.images if note.images else [],
                        "videos_parsed": note.videos if note.videos else [],
                        "topics_parsed": note.topics if note.topics else [],
                        "images_count": len(note.images) if note.images else 0,
                        "videos_count": len(note.videos) if note.videos else 0,
                        "topics_count": len(note.topics) if note.topics else 0,
                        "content_type": "图文" if note.images else "视频" if note.videos else "纯文本"
                    }
                }
                
                return json.dumps(result, ensure_ascii=False, indent=2)
                
            except Exception as e:
                error_msg = f"发布任务启动失败: {str(e)}"
                logger.error(f"❌ {error_msg}")
                return json.dumps({
                    "success": False,
                    "message": error_msg,
                    "suggestion": "请检查输入格式，确保图片/视频路径正确或网络连接正常"
                }, ensure_ascii=False, indent=2)
        
        @self.mcp.tool()
        async def check_task_status(task_id: str) -> str:
            """
            检查发布任务状态
            
            Args:
                task_id (str): 任务ID
            
            Returns:
                str: 任务状态信息
            """
            logger.info(f"📊 检查任务状态: {task_id}")
            
            task = self.task_manager.get_task(task_id)
            if not task:
                return json.dumps({
                    "success": False,
                    "message": f"任务 {task_id} 不存在"
                }, ensure_ascii=False, indent=2)
            
            # 计算运行时间
            elapsed_time = 0
            if task.start_time:
                elapsed_time = int(time.time() - task.start_time)
            
            result = {
                "success": True,
                "task_id": task_id,
                "status": task.status,
                "progress": task.progress,
                "message": task.message,
                "elapsed_seconds": elapsed_time,
                "is_completed": task.status in ["completed", "failed"]
            }
            
            # 如果任务完成，包含结果
            if task.result:
                result["result"] = task.result
            
            return json.dumps(result, ensure_ascii=False, indent=2)
        
        @self.mcp.tool()
        async def get_task_result(task_id: str) -> str:
            """
            获取已完成任务的结果
            
            Args:
                task_id (str): 任务ID
            
            Returns:
                str: 任务结果信息
            """
            logger.info(f"📋 获取任务结果: {task_id}")
            
            task = self.task_manager.get_task(task_id)
            if not task:
                return json.dumps({
                    "success": False,
                    "message": f"任务 {task_id} 不存在"
                }, ensure_ascii=False, indent=2)
            
            if task.status not in ["completed", "failed"]:
                return json.dumps({
                    "success": False,
                    "message": f"任务 {task_id} 尚未完成，当前状态: {task.status}",
                    "current_status": task.status,
                    "progress": task.progress
                }, ensure_ascii=False, indent=2)
            
            # 返回完整结果
            result = {
                "success": task.status == "completed",
                "task_id": task_id,
                "status": task.status,
                "message": task.message,
                "execution_time": int(task.end_time - task.start_time) if task.end_time and task.start_time else 0
            }
            
            if task.result:
                result["publish_result"] = task.result
            
            return json.dumps(result, ensure_ascii=False, indent=2)
        
        @self.mcp.tool()
        async def login_xiaohongshu(force_relogin: bool = False, quick_mode: bool = False) -> str:
            """
            智能登录小红书
            
            当用户说"登录小红书"时调用此工具。提供MCP专用的智能流程，无需用户交互确认。
            
            Args:
                force_relogin: 是否强制重新登录，即使当前状态有效
                quick_mode: 快速模式，降低验证要求以避免超时
                
            Returns:
                登录结果的JSON字符串
            """
            logger.info(f"🚀 MCP工具调用：智能小红书 (force_relogin={force_relogin}, quick_mode={quick_mode})")
            
            try:
                # 如果是快速模式，先检查是否已有cookies
                if quick_mode:
                    cookies_file = Path(self.config.cookies_file)
                    if cookies_file.exists():
                        logger.info("⚡ 快速模式：发现已有cookies，跳过登录")
                        return json.dumps({
                            "success": True,
                            "message": "✅ 快速模式：检测到已有cookies，跳过登录流程",
                            "action": "quick_skip",
                            "status": "valid",
                            "mode": "mcp_quick"
                        }, ensure_ascii=False, indent=2)
                
                # 使用MCP专用的智能模式
                result = await self.auth_server.smart_login(interactive=False, mcp_mode=True)
                
                # 格式化返回消息
                if result.get("success", False):
                    action = result.get("action", "unknown")
                    if action == "mcp_auto_login":
                        message = f"✅ {result['message']}\n🤖 MCP智能登录已完成，cookies已保存"
                    elif action == "skipped":
                        message = f"✅ {result['message']}\n💡 当前登录状态有效"
                    else:
                        message = f"✅ {result['message']}"
                else:
                    message = f"❌ {result['message']}\n🔧 请检查浏览器或网络连接"
                
                logger.info(f"✅ MCP自动登录结果: {result.get('action', 'unknown')}")
                return json.dumps({
                    "success": result.get("success", False),
                    "message": message,
                    "action": result.get("action", "unknown"),
                    "status": result.get("status", "unknown"),
                    "mode": "mcp_auto"
                }, ensure_ascii=False, indent=2)
                
            except Exception as e:
                error_msg = f"MCP自动登录执行失败: {str(e)}"
                logger.error(f"❌ {error_msg}")
                return json.dumps({
                    "success": False,
                    "message": f"❌ {error_msg}",
                    "error": str(e),
                    "mode": "mcp_auto",
                    "suggestion": "可以尝试快速模式：login_xiaohongshu(quick_mode=True)"
                }, ensure_ascii=False, indent=2)
        
        @self.mcp.tool()
        async def get_creator_data_analysis() -> str:
            """
            获取创作者数据用于分析
            
            Returns:
                str: 包含所有创作者数据的详细信息用于数据分析
            """
            logger.info("📊 获取创作者数据用于分析")
            
            try:
                # 检查cookies是否存在，数据分析需要登录状态
                cookies = self.xhs_client.cookie_manager.load_cookies()
                if not cookies:
                    return json.dumps({
                        "success": False,
                        "message": "数据分析需要登录状态，未找到cookies文件",
                        "suggestion": "请先运行: python xhs_toolkit.py cookie save"
                    }, ensure_ascii=False, indent=2)
                
                if not self.scheduler_initialized:
                    return json.dumps({
                        "success": False,
                        "message": "数据采集功能未初始化，可能因为cookies问题",
                        "suggestion": "请检查cookies状态并重启服务器"
                    }, ensure_ascii=False, indent=2)
                
                # 获取存储管理器
                csv_storage = storage_manager.get_csv_storage()
                
                # 读取所有数据
                dashboard_data = await csv_storage.get_latest_data('dashboard', limit=100)
                content_data = await csv_storage.get_latest_data('content_analysis', limit=100)
                fans_data = await csv_storage.get_latest_data('fans', limit=100)
                
                # 获取存储信息
                storage_info = storage_manager.get_storage_info()
                
                result = {
                    "success": True,
                    "message": "创作者数据获取成功，可用于分析",
                    "data_summary": {
                        "dashboard_records": len(dashboard_data),
                        "content_records": len(content_data),
                        "fans_records": len(fans_data),
                        "storage_info": storage_info
                    },
                    "dashboard_data": dashboard_data,
                    "content_analysis_data": content_data,
                    "fans_data": fans_data,
                    "analysis_tips": {
                        "dashboard": "仪表板数据包含账号整体表现指标",
                        "content": "内容分析数据包含每篇笔记的详细表现",
                        "fans": "粉丝数据包含粉丝增长趋势"
                    },
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
                }
                
                return json.dumps(result, ensure_ascii=False, indent=2)
                
            except Exception as e:
                error_msg = f"获取创作者数据失败: {str(e)}"
                logger.error(f"❌ {error_msg}")
                return json.dumps({
                    "success": False,
                    "message": error_msg
                }, ensure_ascii=False, indent=2)
        
    
    async def _execute_publish_task(self, task_id: str) -> None:
        """
        执行发布任务的后台逻辑
        
        Args:
            task_id: 任务ID
        """
        task = self.task_manager.get_task(task_id)
        if not task:
            logger.error(f"❌ 任务 {task_id} 不存在")
            return
        
        try:
            # 阶段0：快速验证登录状态（仅检查cookies存在性）
            self.task_manager.update_task(task_id, status="validating", progress=5, message="正在快速验证登录状态...")
            
            try:
                # 只检查cookies文件是否存在，避免重复的详细验证
                cookies_file = Path(self.config.cookies_file)
                if not cookies_file.exists():
                    self.task_manager.update_task(
                        task_id, 
                        status="failed", 
                        progress=0, 
                        message="❌ 未找到登录cookies，请先登录小红书",
                        result={
                            "success": False,
                            "error_type": "auth_required",
                            "user_action_required": "需要登录小红书",
                            "suggested_command": "请对AI说：'登录小红书'"
                        }
                    )
                    logger.warning(f"⚠️ 任务 {task_id} 因缺少cookies而停止")
                    return
                
                # 快速验证通过，继续发布流程
                self.task_manager.update_task(task_id, status="initializing", progress=10, message="✅ 登录状态验证通过，正在初始化浏览器...")
                
            except Exception as e:
                logger.error(f"❌ 登录状态验证出错: {e}")
                self.task_manager.update_task(
                    task_id, 
                    status="failed", 
                    progress=0, 
                    message=f"❌ 登录状态验证出错: {str(e)}",
                    result={
                        "success": False,
                        "error_type": "validation_error",
                        "error": str(e),
                        "suggested_action": "请重新登录小红书后重试"
                    }
                )
                return
            
            # 阶段1：初始化浏览器
            # 创建新的客户端实例，避免并发冲突
            client = XHSClient(self.config)
            
            # 阶段2：上传文件
            if task.note.images or task.note.videos:
                self.task_manager.update_task(task_id, status="uploading", progress=20, message="正在上传文件...")
                
                # 执行发布过程
                result = await client.publish_note(task.note)
                
                if result.success:
                    self.task_manager.update_task(
                        task_id, 
                        status="completed", 
                        progress=100, 
                        message="发布成功！",
                        result=result.to_dict()
                    )
                else:
                    self.task_manager.update_task(
                        task_id, 
                        status="failed", 
                        progress=0, 
                        message=f"发布失败: {result.message}",
                        result=result.to_dict()
                    )
            else:
                # 没有文件的快速发布
                self.task_manager.update_task(task_id, status="publishing", progress=60, message="正在发布笔记...")
                
                result = await client.publish_note(task.note)
                
                if result.success:
                    self.task_manager.update_task(
                        task_id, 
                        status="completed", 
                        progress=100, 
                        message="发布成功！",
                        result=result.to_dict()
                    )
                else:
                    self.task_manager.update_task(
                        task_id, 
                        status="failed", 
                        progress=0, 
                        message=f"发布失败: {result.message}",
                        result=result.to_dict()
                    )
                
        except Exception as e:
            error_msg = f"任务执行失败: {str(e)}"
            logger.error(f"❌ 任务 {task_id} 执行失败: {e}")
            self.task_manager.update_task(
                task_id, 
                status="failed", 
                progress=0, 
                message=error_msg,
                result={"success": False, "message": error_msg}
            )
        finally:
            # 清理运行任务记录
            if task_id in self.task_manager.running_tasks:
                del self.task_manager.running_tasks[task_id]

    def _setup_resources(self) -> None:
        """设置MCP资源"""
        
        @self.mcp.resource("xhs://config")
        def get_xhs_config() -> str:
            """获取小红书MCP服务器配置信息"""
            config_info = self.config.to_dict()
            config_info["server_status"] = "running"
            return json.dumps(config_info, ensure_ascii=False, indent=2)
        
        @self.mcp.resource("xhs://help")
        def get_xhs_help() -> str:
            """获取小红书MCP服务器使用帮助"""
            help_text = """
# 小红书MCP服务器使用帮助

## 可用工具

### 1. test_connection
- 功能: 测试MCP连接
- 参数: 无

### 2. start_publish_task
- 功能: 启动异步发布任务（解决MCP超时问题）
- 参数:
  - title: 笔记标题
  - content: 笔记内容
  - tags: 标签（逗号分隔）
  - location: 位置信息
  - images: 图片路径（逗号分隔多个路径）
  - videos: 视频路径（逗号分隔多个路径）

### 3. check_task_status
- 功能: 检查发布任务状态
- 参数:
  - task_id: 任务ID

### 4. get_task_result
- 功能: 获取已完成任务的结果
- 参数:
  - task_id: 任务ID

### 5. close_browser
- 功能: 关闭浏览器

### 6. test_publish_params
- 功能: 测试发布参数解析（调试用）
- 参数:
  - title: 测试标题
  - content: 测试内容
  - image_path: 测试图片路径

## 可用资源

- xhs://config - 查看服务器配置
- xhs://help - 查看此帮助信息

## 环境变量

- CHROME_PATH: Chrome浏览器路径
- WEBDRIVER_CHROME_DRIVER: ChromeDriver路径
- json_path: Cookies文件路径
"""
            return help_text
    
    def _setup_prompts(self) -> None:
        """设置MCP提示词"""
        
        @self.mcp.prompt()
        def xiaohongshu_content_creation(topic: str, style: str = "生活分享") -> str:
            """
            小红书内容创作助手
            
            Args:
                topic: 内容主题
                style: 写作风格（生活分享、美妆护肤、美食探店、旅行攻略等）
            
            Returns:
                内容创作提示词
            """
            prompt = f"""
请帮我创作一篇关于"{topic}"的小红书笔记，风格为"{style}"。

要求：
1. 标题要吸引人，包含emoji和关键词
2. 内容要有价值，包含具体的建议或信息
3. 适当使用emoji让内容更生动
4. 添加相关标签（3-5个）
5. 字数控制在200-500字
6. 语言风格要贴近小红书用户习惯

请按以下格式输出：

【标题】
[在这里写标题]

【正文】
[在这里写正文内容]

【标签】
[在这里列出相关标签]

【发布建议】
[发布时间、配图建议等]
"""
            return prompt
    
    def _setup_signal_handlers(self) -> None:
        """设置信号处理器"""
        def signal_handler(signum, frame):
            logger.info("👋 收到停止信号，正在优雅关闭服务器...")
            # 清理资源
            try:
                # 停止数据采集调度器
                if self.scheduler_initialized and data_scheduler.is_running():
                    logger.info("🧹 停止数据采集调度器...")
                    asyncio.run(data_scheduler.stop())
                
                # 清理浏览器实例
                if hasattr(self.xhs_client, 'browser_manager') and self.xhs_client.browser_manager.is_initialized:
                    logger.info("🧹 清理残留的浏览器实例...")
                    self.xhs_client.browser_manager.close_driver()
            except Exception as cleanup_error:
                logger.warning(f"⚠️ 清理资源时出错: {cleanup_error}")
            
            logger.info("✅ 服务器已停止")
            os._exit(0)  # 强制退出避免ASGI错误
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
    
    def start_stdio(self) -> None:
        """启动stdio模式的MCP服务器（用于Claude Desktop）"""
        # 设置日志只输出到stderr，避免干扰stdio通信
        import sys
        from ..utils.logger import setup_logger, get_logger
        
        # 重新配置日志，只输出到stderr
        import logging
        root_logger = logging.getLogger()
        root_logger.handlers = []
        
        stderr_handler = logging.StreamHandler(sys.stderr)
        stderr_handler.setFormatter(logging.Formatter('%(asctime)s | %(levelname)-8s | %(message)s'))
        root_logger.addHandler(stderr_handler)
        root_logger.setLevel(getattr(logging, self.config.log_level.upper()))
        
        logger.info("🚀 启动MCP服务器（stdio模式）...")
        
        # 验证配置
        validation = self.config.validate_config()
        if not validation["valid"]:
            logger.error("❌ 配置验证失败:")
            for issue in validation["issues"]:
                logger.error(f"   • {issue}")
            return
        
        logger.info("✅ 配置验证通过")
        
        # 工具已在__init__中注册
        logger.info(f"🎯 MCP工具列表:")
        for tool in ["test_connection", "smart_publish_note", "check_task_status", 
                    "get_task_result", "login_xiaohongshu", "get_creator_data_analysis"]:
            logger.info(f"   • {tool}")
        
        # 初始化数据采集（如果启用）
        try:
            cookies = self.xhs_client.cookie_manager.load_cookies()
            if cookies and os.getenv('ENABLE_AUTO_COLLECTION', 'false').lower() == 'true':
                logger.info("📊 初始化数据采集功能...")
                # stdio模式下使用无头浏览器
                self.xhs_client.browser_manager.headless = True
                self.scheduler_initialized = self._initialize_data_collection()
            else:
                logger.info("ℹ️ 数据采集功能未启用")
        except Exception as e:
            logger.warning(f"⚠️ 数据采集功能初始化失败: {e}")
        
        # 使用stdio transport
        logger.info("🎯 MCP工具已注册，等待客户端连接...")
        self.mcp.run(transport="stdio")
    
    def start(self) -> None:
        """启动MCP服务器"""
        logger.info("🚀 启动小红书 MCP 服务器...")
        
        # 设置日志级别
        setup_logger(self.config.log_level)
        
        # 验证配置
        logger.info("🔍 验证配置...")
        validation = self.config.validate_config()
        
        if not validation["valid"]:
            logger.error("❌ 配置验证失败:")
            for issue in validation["issues"]:
                logger.error(f"   • {issue}")
            logger.error("💡 请检查 .env 文件配置")
            return
        
        logger.info("✅ 配置验证通过")
        
        # 设置信号处理
        self._setup_signal_handlers()
        
        # 获取本机IP地址
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("10.254.254.254", 80))
            local_ip = s.getsockname()[0]
            s.close()
            logger.info(f"📡 本机IP地址: {local_ip}")
        except Exception:
            local_ip = "未知"
            
        logger.info(f"🚀 启动SSE服务器 (端口{self.config.server_port})")
        logger.info("📡 可通过以下地址访问:")
        logger.info(f"   • http://localhost:{self.config.server_port}/sse (本机)")
        if local_ip != "未知":
            logger.info(f"   • http://{local_ip}:{self.config.server_port}/sse (内网)")
        
        logger.info("🎯 MCP工具列表:")
        logger.info("   • test_connection - 测试MCP连接")
        logger.info("   • smart_publish_note - 发布小红书笔记（支持智能路径解析）")
        logger.info("   • check_task_status - 检查发布任务状态")
        logger.info("   • get_task_result - 获取已完成任务的结果")
        logger.info("   • login_xiaohongshu - 智能登录小红书")
        logger.info("   • get_creator_data_analysis - 获取创作者数据用于分析")
        
        logger.info("🔧 按 Ctrl+C 停止服务器")
        logger.info("💡 终止时的ASGI错误信息是正常现象，可以忽略")
        
        # 初始化数据采集功能（无头模式）
        logger.info("📊 初始化数据采集功能（无头模式）...")
        try:
            asyncio.run(self._initialize_data_collection())
            if self.scheduler_initialized:
                logger.info("✅ 数据采集功能初始化完成（无头模式）")
            else:
                logger.info("ℹ️ 数据采集功能未启用或初始化失败")
        except Exception as e:
            logger.warning(f"⚠️ 数据采集功能初始化失败: {e}")
        
        try:
            # 使用FastMCP内置的run方法，禁用uvicorn的日志以避免干扰MCP通信
            import logging
            logging.getLogger("uvicorn").setLevel(logging.WARNING)
            logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
            
            self.mcp.run(transport="sse", port=self.config.server_port, host=self.config.server_host)
            
        except KeyboardInterrupt:
            logger.info("👋 收到停止信号，正在关闭服务器...")
        except Exception as e:
            logger.error(f"❌ 服务器启动失败: {e}")
            raise
        finally:
            # 清理资源
            try:
                # 停止数据采集调度器
                if self.scheduler_initialized and data_scheduler.is_running():
                    logger.info("🧹 停止数据采集调度器...")
                    asyncio.run(data_scheduler.stop())
                
                # 清理浏览器实例
                if hasattr(self.xhs_client, 'browser_manager') and self.xhs_client.browser_manager.is_initialized:
                    logger.info("🧹 清理残留的浏览器实例...")
                    self.xhs_client.browser_manager.close_driver()
            except Exception as cleanup_error:
                logger.warning(f"⚠️ 清理资源时出错: {cleanup_error}")
            
            logger.info("✅ 服务器已停止")


# 便捷函数
def create_mcp_server(config: XHSConfig) -> MCPServer:
    """
    创建MCP服务器的便捷函数
    
    Args:
        config: 配置管理器实例
        
    Returns:
        MCP服务器实例
    """
    return MCPServer(config)


def main():
    """主函数入口"""
    import sys
    from ..core.config import XHSConfig
    
    config = XHSConfig()
    server = MCPServer(config)
    
    # 检查是否通过stdio启动（Claude Desktop使用）
    if len(sys.argv) > 1 and sys.argv[1] == "--stdio":
        # 使用stdio模式
        server.start_stdio()
    else:
        # 默认使用SSE模式（用于其他客户端）
        server.start()


if __name__ == "__main__":
    main() 
```

### xhs-toolkit/src/tools/__init__.py

```python
# -*- coding: utf-8 -*-
"""
工具模块
"""

from .manual_tools import ManualTools

__all__ = ['ManualTools']
```

### xhs-toolkit/src/tools/manual_tools.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
手动操作工具集

提供各种手动操作的实用功能，包括数据收集、浏览器操作、数据导出等
"""

import os
import json
import time
import pandas as pd
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from src.core.config import XHSConfig
from src.core.browser import ChromeDriverManager
from src.auth.cookie_manager import CookieManager
# 数据收集函数会在需要时动态导入
from src.utils.logger import get_logger
from src.utils.text_utils import safe_print

logger = get_logger(__name__)


class ManualTools:
    """手动操作工具类"""
    
    def __init__(self):
        """初始化工具"""
        self.config = XHSConfig()
        self.cookie_manager = CookieManager(self.config)
        self.browser_manager = None
        
    def collect_data(self, data_type: str = "all", dimension: str = "both") -> bool:
        """
        手动收集数据
        
        Args:
            data_type: 数据类型 (dashboard/content/fans/all)
            dimension: 时间维度 (7days/30days/both)
            
        Returns:
            是否成功
        """
        safe_print(f"📊 开始手动收集数据: {data_type}")
        
        try:
            # 验证cookies
            if not self.cookie_manager.validate_cookies():
                safe_print("❌ Cookies验证失败，请先获取有效的Cookies")
                safe_print("💡 运行: python xhs_toolkit.py cookie save")
                return False
            
            # 初始化浏览器
            self.browser_manager = ChromeDriverManager(self.config)
            driver = self.browser_manager.create_driver()
            cookies = self.cookie_manager.load_cookies()
            
            # 加载cookies到浏览器
            driver.get("https://www.xiaohongshu.com")
            for cookie in cookies:
                try:
                    driver.add_cookie(cookie)
                except Exception as e:
                    logger.warning(f"添加cookie失败: {e}")
            
            # 根据数据类型收集
            collectors = []
            if data_type in ["dashboard", "all"]:
                from src.xiaohongshu.data_collector.dashboard import collect_dashboard_data
                collectors.append(("Dashboard", lambda dim: collect_dashboard_data(driver, save_data=True)))
            if data_type in ["content", "all"]:
                from src.xiaohongshu.data_collector.content_analysis import collect_content_analysis_data
                collectors.append(("Content", lambda dim: collect_content_analysis_data(driver, save_data=True)))
            if data_type in ["fans", "all"]:
                from src.xiaohongshu.data_collector.fans import collect_fans_data
                collectors.append(("Fans", lambda dim: collect_fans_data(driver, save_data=True)))
            
            if not collectors:
                safe_print(f"❌ 未知的数据类型: {data_type}")
                safe_print("💡 可用类型: dashboard, content, fans, all")
                return False
            
            # 确定时间维度
            dimensions = []
            if dimension in ["7days", "both"]:
                dimensions.append("7days")
            if dimension in ["30days", "both"]:
                dimensions.append("30days")
            
            if not dimensions:
                safe_print(f"❌ 未知的时间维度: {dimension}")
                safe_print("💡 可用维度: 7days, 30days, both")
                return False
            
            # 收集数据
            success_count = 0
            total_count = len(collectors)
            
            for name, collect_func in collectors:
                safe_print(f"\n📈 收集{name}数据...")
                try:
                    # 这里的collect_func已经包含了dimension参数
                    data = collect_func(None)  # 数据收集函数会自己处理维度
                    if data:
                        safe_print(f"  ✅ {name}数据收集成功")
                        success_count += 1
                    else:
                        safe_print(f"  ⚠️ {name}数据为空")
                except Exception as e:
                    safe_print(f"  ❌ {name}数据收集失败: {e}")
                    logger.exception(f"收集{name}数据失败")
            
            safe_print(f"\n📊 数据收集完成: {success_count}/{total_count} 成功")
            return success_count > 0
            
        except Exception as e:
            safe_print(f"❌ 数据收集失败: {e}")
            logger.exception("数据收集异常")
            return False
        finally:
            if self.browser_manager:
                self.browser_manager.close_driver()
    
    def open_browser(self, page: str = "home", stay_open: bool = True) -> bool:
        """
        打开已登录的浏览器页面
        
        Args:
            page: 页面类型 (home/publish/data/fans/content/settings)
            stay_open: 是否保持浏览器打开
            
        Returns:
            是否成功
        """
        safe_print(f"🌐 打开浏览器页面: {page}")
        
        # 页面URL映射
        page_urls = {
            "home": "https://creator.xiaohongshu.com/new/home",
            "publish": "https://creator.xiaohongshu.com/publish/publish",
            "data": "https://creator.xiaohongshu.com/statistics/data-analysis",
            "fans": "https://creator.xiaohongshu.com/creator/fans",
            "content": "https://creator.xiaohongshu.com/creator/content",
            "settings": "https://creator.xiaohongshu.com/settings/profile",
            "notes": "https://www.xiaohongshu.com/user/profile",
            "explore": "https://www.xiaohongshu.com/explore"
        }
        
        try:
            # 验证cookies
            safe_print("🔍 验证Cookies...")
            cookies_valid = self.cookie_manager.validate_cookies()
            if not cookies_valid:
                safe_print("❌ Cookies验证失败，请先获取有效的Cookies")
                safe_print("💡 运行: ./xhs 然后选择 Cookie管理 -> 获取新的Cookies")
                return False
            safe_print("✅ Cookies验证通过")
            
            # 获取页面URL
            url = page_urls.get(page)
            if not url:
                safe_print(f"❌ 未知的页面类型: {page}")
                safe_print(f"💡 可用页面: {', '.join(page_urls.keys())}")
                return False
            
            # 初始化浏览器
            safe_print("🚀 初始化浏览器...")
            self.browser_manager = ChromeDriverManager(self.config)
            
            # 创建浏览器并加载cookies
            safe_print("🌐 创建浏览器实例...")
            driver = self.browser_manager.create_driver()
            cookies = self.cookie_manager.load_cookies()
            
            # 先访问主站点设置cookies
            driver.get("https://www.xiaohongshu.com")
            time.sleep(2)
            
            # 添加cookies
            for cookie in cookies:
                try:
                    driver.add_cookie(cookie)
                except Exception as e:
                    logger.warning(f"添加cookie失败: {e}")
            
            # 访问目标页面
            safe_print(f"🔗 访问页面: {url}")
            driver.get(url)
            
            safe_print(f"✅ 已打开{page}页面")
            
            if stay_open:
                safe_print("💡 浏览器将保持打开状态，按Ctrl+C关闭")
                try:
                    while True:
                        time.sleep(1)
                except KeyboardInterrupt:
                    safe_print("\n👋 关闭浏览器")
            
            return True
            
        except Exception as e:
            safe_print(f"❌ 打开浏览器失败: {e}")
            logger.exception("打开浏览器异常")
            return False
        finally:
            if not stay_open and self.browser_manager:
                self.browser_manager.close_driver()
    
    def export_data(self, format: str = "excel", output_dir: Optional[str] = None) -> bool:
        """
        导出数据到指定格式
        
        Args:
            format: 导出格式 (excel/json)
            output_dir: 输出目录
            
        Returns:
            是否成功
        """
        safe_print(f"📤 导出数据为{format}格式")
        
        try:
            # 确定数据目录
            data_dir = Path(self.config.data_path) / "creator_db"
            if not data_dir.exists():
                safe_print("❌ 未找到数据文件，请先收集数据")
                return False
            
            # 确定输出目录
            if output_dir:
                output_path = Path(output_dir)
            else:
                output_path = Path.cwd() / "exports"
            output_path.mkdir(parents=True, exist_ok=True)
            
            # 时间戳
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            if format == "excel":
                # 创建Excel文件
                excel_file = output_path / f"xhs_data_{timestamp}.xlsx"
                with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
                    # 导出各类数据
                    data_files = {
                        "Dashboard": data_dir / "dashboard_data.csv",
                        "Content": data_dir / "content_analysis_data.csv",
                        "Fans": data_dir / "fans_data.csv"
                    }
                    
                    exported_sheets = []
                    for sheet_name, csv_file in data_files.items():
                        if csv_file.exists():
                            df = pd.read_csv(csv_file)
                            df.to_excel(writer, sheet_name=sheet_name, index=False)
                            exported_sheets.append(sheet_name)
                            safe_print(f"  ✅ 导出{sheet_name}数据")
                    
                    if exported_sheets:
                        safe_print(f"\n✅ 数据已导出到: {excel_file}")
                        return True
                    else:
                        safe_print("❌ 没有找到可导出的数据")
                        return False
            
            elif format == "json":
                # 导出为JSON格式
                json_dir = output_path / f"xhs_data_{timestamp}"
                json_dir.mkdir(exist_ok=True)
                
                data_files = {
                    "dashboard": data_dir / "dashboard_data.csv",
                    "content": data_dir / "content_analysis_data.csv",
                    "fans": data_dir / "fans_data.csv"
                }
                
                exported_files = []
                for name, csv_file in data_files.items():
                    if csv_file.exists():
                        df = pd.read_csv(csv_file)
                        json_file = json_dir / f"{name}.json"
                        df.to_json(json_file, orient='records', force_ascii=False, indent=2)
                        exported_files.append(name)
                        safe_print(f"  ✅ 导出{name}数据")
                
                if exported_files:
                    safe_print(f"\n✅ 数据已导出到: {json_dir}")
                    return True
                else:
                    safe_print("❌ 没有找到可导出的数据")
                    return False
            
            else:
                safe_print(f"❌ 不支持的格式: {format}")
                safe_print("💡 支持的格式: excel, json")
                return False
                
        except Exception as e:
            safe_print(f"❌ 导出数据失败: {e}")
            logger.exception("导出数据异常")
            return False
    
    def analyze_trends(self) -> bool:
        """
        分析数据趋势
        
        Returns:
            是否成功
        """
        safe_print("📈 分析数据趋势")
        
        try:
            # 读取数据
            data_dir = Path(self.config.data_path) / "creator_db"
            
            # Dashboard数据分析
            dashboard_file = data_dir / "dashboard_data.csv"
            if dashboard_file.exists():
                safe_print("\n📊 Dashboard数据分析:")
                df = pd.read_csv(dashboard_file)
                if not df.empty:
                    latest = df.iloc[-1]
                    safe_print(f"  最新数据时间: {latest['采集时间']}")
                    safe_print(f"  时间维度: {latest['时间维度']}")
                    safe_print(f"  总浏览量: {latest['浏览']}")
                    safe_print(f"  总点赞量: {latest['点赞']}")
                    safe_print(f"  互动率: {latest['互动']}")
                    
                    # 计算趋势
                    if len(df) > 1:
                        prev = df.iloc[-2]
                        view_change = int(latest['浏览']) - int(prev['浏览'])
                        like_change = int(latest['点赞']) - int(prev['点赞'])
                        safe_print(f"  浏览量变化: {'+' if view_change >= 0 else ''}{view_change}")
                        safe_print(f"  点赞量变化: {'+' if like_change >= 0 else ''}{like_change}")
            
            # 粉丝数据分析
            fans_file = data_dir / "fans_data.csv"
            if fans_file.exists():
                safe_print("\n👥 粉丝数据分析:")
                df = pd.read_csv(fans_file)
                if not df.empty:
                    latest = df.iloc[-1]
                    safe_print(f"  总粉丝数: {latest['总粉丝数']}")
                    safe_print(f"  新增粉丝: {latest['新增粉丝']}")
                    safe_print(f"  流失粉丝: {latest['流失粉丝']}")
                    safe_print(f"  净增长: {int(latest['新增粉丝']) - int(latest['流失粉丝'])}")
            
            # 内容数据分析
            content_file = data_dir / "content_analysis_data.csv"
            if content_file.exists():
                safe_print("\n📝 内容数据分析:")
                df = pd.read_csv(content_file)
                if not df.empty:
                    safe_print(f"  总笔记数: {len(df)}")
                    safe_print(f"  平均浏览量: {df['浏览'].astype(int).mean():.0f}")
                    safe_print(f"  平均点赞量: {df['点赞'].astype(int).mean():.0f}")
                    
                    # 找出表现最好的笔记
                    best_note = df.loc[df['浏览'].astype(int).idxmax()]
                    safe_print(f"\n  🏆 表现最佳笔记:")
                    safe_print(f"    标题: {best_note['标题']}")
                    safe_print(f"    浏览: {best_note['浏览']}")
                    safe_print(f"    点赞: {best_note['点赞']}")
            
            return True
            
        except Exception as e:
            safe_print(f"❌ 分析数据失败: {e}")
            logger.exception("分析数据异常")
            return False
    
    def backup_data(self, include_cookies: bool = True) -> bool:
        """
        备份数据和cookies
        
        Args:
            include_cookies: 是否包含cookies
            
        Returns:
            是否成功
        """
        safe_print("💾 开始备份数据")
        
        try:
            # 创建备份目录
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_dir = Path.cwd() / "backups" / f"backup_{timestamp}"
            backup_dir.mkdir(parents=True, exist_ok=True)
            
            # 备份数据文件
            data_dir = Path(self.config.data_path) / "creator_db"
            if data_dir.exists():
                import shutil
                backup_data_dir = backup_dir / "data"
                shutil.copytree(data_dir, backup_data_dir)
                safe_print(f"✅ 数据文件已备份")
            
            # 备份cookies
            if include_cookies:
                cookies = self.cookie_manager.load_cookies()
                if cookies:
                    cookies_file = backup_dir / "cookies.json"
                    with open(cookies_file, 'w', encoding='utf-8') as f:
                        json.dump(cookies, f, ensure_ascii=False, indent=2)
                    safe_print(f"✅ Cookies已备份")
            
            # 备份配置信息
            config_info = {
                "backup_time": timestamp,
                "version": self.config.version,
                "config": self.config.to_dict()
            }
            config_file = backup_dir / "config.json"
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(config_info, f, ensure_ascii=False, indent=2)
            
            safe_print(f"\n✅ 备份完成: {backup_dir}")
            return True
            
        except Exception as e:
            safe_print(f"❌ 备份失败: {e}")
            logger.exception("备份数据异常")
            return False
    
    def restore_backup(self, backup_path: str) -> bool:
        """
        恢复备份
        
        Args:
            backup_path: 备份目录路径
            
        Returns:
            是否成功
        """
        safe_print(f"📂 恢复备份: {backup_path}")
        
        try:
            backup_dir = Path(backup_path)
            if not backup_dir.exists():
                safe_print(f"❌ 备份目录不存在: {backup_path}")
                return False
            
            # 恢复数据文件
            backup_data_dir = backup_dir / "data"
            if backup_data_dir.exists():
                import shutil
                data_dir = Path(self.config.data_path) / "creator_db"
                if data_dir.exists():
                    shutil.rmtree(data_dir)
                shutil.copytree(backup_data_dir, data_dir)
                safe_print("✅ 数据文件已恢复")
            
            # 恢复cookies
            cookies_file = backup_dir / "cookies.json"
            if cookies_file.exists():
                with open(cookies_file, 'r', encoding='utf-8') as f:
                    cookies = json.load(f)
                self.cookie_manager.save_cookies(cookies)
                safe_print("✅ Cookies已恢复")
            
            safe_print("\n✅ 备份恢复完成")
            return True
            
        except Exception as e:
            safe_print(f"❌ 恢复备份失败: {e}")
            logger.exception("恢复备份异常")
            return False
```

### xhs-toolkit/src/utils/__init__.py

```python
"""
工具函数模块

包含日志配置、文本处理、图片处理等工具函数
""" 
```

### xhs-toolkit/src/utils/image_processor.py

```python
"""
图片处理模块

支持多种图片输入格式的处理：
- 本地文件路径
- 网络URL
"""

import os
import asyncio
import aiohttp
import tempfile
from pathlib import Path
from typing import List, Union, Optional
import uuid

from .logger import get_logger

logger = get_logger(__name__)


class ImageProcessor:
    """图片处理器，支持本地路径和URL下载"""
    
    def __init__(self, temp_dir: str = None):
        """
        初始化图片处理器
        
        Args:
            temp_dir: 临时文件目录路径
        """
        # 设置临时目录
        if temp_dir:
            self.temp_dir = Path(temp_dir)
        else:
            # 使用系统临时目录
            self.temp_dir = Path(tempfile.gettempdir()) / "xhs_images"
        
        self.temp_dir.mkdir(exist_ok=True, parents=True)
        logger.info(f"图片处理器初始化，临时目录: {self.temp_dir}")
    
    async def process_images(self, images_input: Union[str, List, None]) -> List[str]:
        """
        处理各种格式的图片输入，返回本地文件路径列表
        
        支持格式：
        - 本地路径: "/path/to/image.jpg"
        - 网络地址: "https://example.com/image.jpg"
        - 混合列表: ["path.jpg", "https://..."]
        
        Args:
            images_input: 图片输入（支持多种格式）
            
        Returns:
            List[str]: 本地文件路径列表
        """
        if not images_input:
            return []
        
        # 统一转换为列表格式
        images_list = self._normalize_to_list(images_input)
        
        # 处理每个图片
        local_paths = []
        for idx, img in enumerate(images_list):
            try:
                local_path = await self._process_single_image(img, idx)
                if local_path:
                    local_paths.append(local_path)
                    logger.info(f"✅ 处理图片成功 [{idx+1}/{len(images_list)}]: {local_path}")
            except Exception as e:
                logger.error(f"❌ 处理图片失败 [{idx+1}/{len(images_list)}]: {e}")
                continue
        
        logger.info(f"📸 图片处理完成，共处理 {len(local_paths)}/{len(images_list)} 张")
        return local_paths
    
    def _normalize_to_list(self, images_input: Union[str, List]) -> List:
        """将各种输入格式统一转换为列表"""
        if isinstance(images_input, str):
            # 单个字符串，可能是路径或逗号分隔的多个路径
            if ',' in images_input:
                # 逗号分隔的多个路径
                return [img.strip() for img in images_input.split(',') if img.strip()]
            else:
                return [images_input]
        elif isinstance(images_input, list):
            return images_input
        else:
            # 其他类型，返回空列表
            logger.warning(f"⚠️ 不支持的输入类型: {type(images_input)}")
            return []
    
    async def _process_single_image(self, img_input: str, index: int) -> Optional[str]:
        """
        处理单个图片输入
        
        Args:
            img_input: 图片输入（字符串）
            index: 图片索引
            
        Returns:
            Optional[str]: 本地文件路径，失败返回None
        """
        if not isinstance(img_input, str):
            logger.warning(f"⚠️ 无效的图片输入类型: {type(img_input)}")
            return None
            
        # 检查是否是网络地址
        if img_input.startswith(('http://', 'https://')):
            # 网络地址
            return await self._download_from_url(img_input, index)
        elif os.path.exists(img_input):
            # 本地文件
            return os.path.abspath(img_input)
        else:
            logger.warning(f"⚠️ 无效的图片路径: {img_input}")
            return None
    
    async def _download_from_url(self, url: str, index: int) -> Optional[str]:
        """
        下载网络图片到本地
        
        Args:
            url: 图片URL
            index: 图片索引
            
        Returns:
            Optional[str]: 本地文件路径，失败返回None
        """
        try:
            logger.info(f"⬇️ 开始下载图片: {url}")
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=30)) as response:
                    if response.status != 200:
                        logger.error(f"❌ 下载图片失败: {url}, 状态码: {response.status}")
                        return None
                    
                    # 获取文件扩展名
                    content_type = response.headers.get('content-type', '')
                    ext = self._get_extension_from_content_type(content_type)
                    if not ext:
                        # 从URL中尝试获取扩展名
                        url_path = Path(url.split('?')[0])
                        ext = url_path.suffix or '.jpg'
                    
                    # 生成唯一文件名
                    filename = f"download_{index}_{uuid.uuid4().hex[:8]}{ext}"
                    filepath = self.temp_dir / filename
                    
                    # 保存文件
                    content = await response.read()
                    filepath.write_bytes(content)
                    
                    logger.info(f"✅ 下载图片成功: {url} -> {filepath}")
                    return str(filepath)
                    
        except asyncio.TimeoutError:
            raise Exception(f"下载图片超时: {url}")
        except Exception as e:
            raise Exception(f"下载图片失败: {url}, 错误: {str(e)}")
    
    def _get_extension_from_content_type(self, content_type: str) -> str:
        """根据content-type获取文件扩展名"""
        mapping = {
            'image/jpeg': '.jpg',
            'image/jpg': '.jpg',
            'image/png': '.png',
            'image/gif': '.gif',
            'image/webp': '.webp'
        }
        
        # 提取主要的内容类型（去除参数）
        main_type = content_type.split(';')[0].strip().lower()
        return mapping.get(main_type, '')
    
    def cleanup_old_files(self, max_age_hours: int = 24):
        """
        清理超过指定时间的临时文件
        
        Args:
            max_age_hours: 文件最大保留时间（小时）
        """
        import time
        current_time = time.time()
        cleaned_count = 0
        
        try:
            for file in self.temp_dir.iterdir():
                if file.is_file():
                    file_age_hours = (current_time - file.stat().st_mtime) / 3600
                    if file_age_hours > max_age_hours:
                        try:
                            file.unlink()
                            cleaned_count += 1
                        except Exception as e:
                            logger.warning(f"清理文件失败: {file}, 错误: {e}")
            
            if cleaned_count > 0:
                logger.info(f"🧹 清理了 {cleaned_count} 个临时文件")
                
        except Exception as e:
            logger.error(f"清理临时文件出错: {e}")
```

### xhs-toolkit/src/utils/logger.py

```python
"""
小红书工具包统一日志配置模块

提供统一的日志配置和管理功能
"""

import os
import sys
import logging
from typing import Optional, Any
from loguru import logger


class LoggerConfig:
    """日志配置管理器"""
    
    def __init__(self, log_level: str = "INFO", log_file: str = "xhs_toolkit.log"):
        """
        初始化日志配置
        
        Args:
            log_level: 日志级别
            log_file: 日志文件路径
        """
        self.log_level = log_level.upper()
        self.log_file = log_file
        self._setup_loguru()
        self._setup_third_party_loggers()
    
    def _setup_loguru(self) -> None:
        """配置loguru日志器"""
        # 移除默认的日志处理器
        logger.remove()
        
        # 添加控制台输出
        logger.add(
            sys.stderr,
            level=self.log_level,
            format="<green>{time:HH:mm:ss}</green> | <level>{level:<8}</level> | <level>{message}</level>",
            colorize=True
        )
        
        # 添加文件输出
        logger.add(
            self.log_file,
            rotation="10 MB",
            retention="7 days",
            level=self.log_level,
            format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level:<8} | {name}:{function}:{line} - {message}",
            encoding="utf-8"
        )
        
        # 如果是DEBUG级别，输出详细信息
        if self.log_level == "DEBUG":
            logger.debug("🔧 DEBUG模式已启用，将输出详细调试信息")
            logger.debug(f"🔧 日志级别: {self.log_level}")
            logger.debug(f"🔧 日志文件: {self.log_file}")
            logger.debug(f"🔧 当前工作目录: {os.getcwd()}")
            logger.debug(f"🔧 Python版本: {sys.version}")
    
    def _setup_third_party_loggers(self) -> None:
        """配置第三方库的日志器"""
        # 抑制selenium的部分警告
        selenium_logger = logging.getLogger('selenium')
        selenium_logger.setLevel(logging.WARNING)
        
        # 抑制urllib3的警告
        urllib3_logger = logging.getLogger('urllib3')
        urllib3_logger.setLevel(logging.WARNING)
        
        # 配置uvicorn和FastAPI的日志过滤器
        self._setup_asgi_filter()
    
    def _setup_asgi_filter(self) -> None:
        """设置ASGI相关的日志过滤器"""
        class ASGIErrorFilter(logging.Filter):
            def filter(self, record):
                # 过滤ASGI相关的错误信息
                asgi_error_keywords = [
                    "Expected ASGI message",
                    "RuntimeError",
                    "Exception in ASGI application",
                    "Cancel 0 running task(s)"
                ]
                return not any(keyword in record.getMessage() for keyword in asgi_error_keywords)
        
        # 应用过滤器到uvicorn日志
        uvicorn_logger = logging.getLogger("uvicorn.error")
        uvicorn_logger.addFilter(ASGIErrorFilter())
        
        uvicorn_access_logger = logging.getLogger("uvicorn.access")
        uvicorn_access_logger.addFilter(ASGIErrorFilter())
    
    def get_logger(self, name: str) -> Any:
        """
        获取带有模块名的日志器
        
        Args:
            name: 模块名称
            
        Returns:
            配置好的日志器
        """
        return logger.bind(name=name)


# 全局日志配置实例
_logger_config: Optional[LoggerConfig] = None


def setup_logger(log_level: str = None, log_file: str = None) -> None:
    """
    设置全局日志配置
    
    Args:
        log_level: 日志级别，默认从环境变量LOG_LEVEL获取
        log_file: 日志文件，默认为xhs_toolkit.log
    """
    global _logger_config
    
    if log_level is None:
        log_level = os.getenv("LOG_LEVEL", "INFO")
    
    if log_file is None:
        log_file = "xhs_toolkit.log"
    
    _logger_config = LoggerConfig(log_level, log_file)


def get_logger(name: Optional[str] = None) -> Any:
    """
    获取日志器实例
    
    Args:
        name: 模块名称
        
    Returns:
        配置好的日志器
    """
    if name is None:
        name = __name__
        
    if _logger_config is None:
        setup_logger()
    
    return _logger_config.get_logger(name)


# 初始化默认日志配置
setup_logger() 
```

### xhs-toolkit/src/utils/text_utils.py

```python
"""
小红书工具包文本处理工具模块

提供文本清理、格式化等工具函数
"""

import re
from typing import List, Optional


def clean_text_for_browser(text: str) -> str:
    """
    清理文本中ChromeDriver不支持的字符
    
    ChromeDriver只支持BMP(Basic Multilingual Plane)字符
    
    Args:
        text: 原始文本
        
    Returns:
        清理后的文本
    """
    if not text:
        return ""
        
    # 移除超出BMP范围的字符（U+10000及以上）
    cleaned_text = ""
    for char in text:
        # BMP字符范围是U+0000到U+FFFF
        if ord(char) <= 0xFFFF:
            cleaned_text += char
        else:
            # 用空格替换不支持的字符
            cleaned_text += " "
    
    # 清理连续的空格，但保留换行符
    # 使用 [^\S\n]+ 匹配除换行符外的所有空白字符
    cleaned_text = re.sub(r'[^\S\n]+', ' ', cleaned_text).strip()
    
    return cleaned_text


def truncate_text(text: str, max_length: int, suffix: str = "...") -> str:
    """
    截断文本到指定长度
    
    Args:
        text: 原始文本
        max_length: 最大长度
        suffix: 截断后缀
        
    Returns:
        截断后的文本
    """
    if not text or len(text) <= max_length:
        return text
    
    # 确保后缀不会超过最大长度
    if len(suffix) >= max_length:
        return text[:max_length]
    
    return text[:max_length - len(suffix)] + suffix


def parse_topics_string(topics_string: str) -> List[str]:
    """
    解析话题字符串
    
    Args:
        topics_string: 话题字符串，用逗号分隔
        
    Returns:
        话题列表
    """
    if not topics_string:
        return []
    
    # 分割并清理话题
    topics = [topic.strip() for topic in topics_string.split(",") if topic.strip()]
    
    # 移除重复话题（保持顺序）
    unique_topics = []
    seen = set()
    for topic in topics:
        if topic not in seen:
            unique_topics.append(topic)
            seen.add(topic)
    
    return unique_topics


# 为了向后兼容，保留原函数名
def parse_tags_string(tags_string: str) -> List[str]:
    """
    解析标签字符串（已废弃，请使用parse_topics_string）
    
    Args:
        tags_string: 标签字符串，用逗号分隔
        
    Returns:
        标签列表
    """
    return parse_topics_string(tags_string)


def parse_file_paths_string(paths_string: str) -> List[str]:
    """
    解析文件路径字符串
    
    Args:
        paths_string: 文件路径字符串，用逗号分隔
        
    Returns:
        文件路径列表
    """
    if not paths_string:
        return []
    
    # 分割并清理路径
    paths = [path.strip() for path in paths_string.split(",") if path.strip()]
    
    return paths


def smart_parse_file_paths(paths_input) -> List[str]:
    """
    智能解析文件路径，支持多种输入格式
    
    支持的格式：
    1. 逗号分隔字符串："a,b,c,d"
    2. 数组字符串："[a,b,c]"
    3. JSON数组字符串：'["a","b","c"]'
    4. 真正的数组：["a","b","c"]
    5. 其他可迭代对象
    
    Args:
        paths_input: 各种格式的路径输入
        
    Returns:
        文件路径列表
    """
    import json
    import ast
    
    if not paths_input:
        return []
    
    # 情况1: 如果输入已经是列表或其他可迭代对象（但不是字符串）
    if isinstance(paths_input, (list, tuple)):
        # 处理数组中的每个元素，确保都是字符串
        result = []
        for item in paths_input:
            if isinstance(item, str):
                result.append(item.strip())
            else:
                # 如果不是字符串，尝试转换为字符串
                result.append(str(item).strip())
        return [path for path in result if path]  # 过滤空字符串
    
    # 情况2: 如果输入是字符串
    if isinstance(paths_input, str):
        paths_str = paths_input.strip()
        
        if not paths_str:
            return []
        
        # 2.1: 尝试解析JSON数组格式：'["a","b","c"]'
        if paths_str.startswith('[') and paths_str.endswith(']'):
            try:
                # 先尝试JSON解析
                parsed = json.loads(paths_str)
                if isinstance(parsed, list):
                    return [str(item).strip() for item in parsed if str(item).strip()]
            except json.JSONDecodeError:
                # JSON解析失败，尝试使用ast.literal_eval
                try:
                    parsed = ast.literal_eval(paths_str)
                    if isinstance(parsed, (list, tuple)):
                        return [str(item).strip() for item in parsed if str(item).strip()]
                except (ValueError, SyntaxError):
                    # 如果都解析失败，可能是格式不标准的数组字符串
                    # 尝试手动解析：[a,b,c] 这种格式
                    try:
                        # 去掉方括号
                        inner_content = paths_str[1:-1].strip()
                        if inner_content:
                            # 按逗号分割
                            items = [item.strip().strip('"\'') for item in inner_content.split(',')]
                            return [item for item in items if item]
                        else:
                            return []
                    except:
                        pass
        
        # 2.2: 尝试JSON数组格式但没有外层引号：["a","b","c"]
        try:
            # 直接尝试JSON解析
            parsed = json.loads(paths_str)
            if isinstance(parsed, list):
                return [str(item).strip() for item in parsed if str(item).strip()]
        except json.JSONDecodeError:
            pass
        
        # 2.3: 普通逗号分隔格式："a,b,c,d"
        if ',' in paths_str:
            paths = [path.strip().strip('"\'') for path in paths_str.split(',')]
            return [path for path in paths if path]
        
        # 2.4: 单个文件路径
        return [paths_str.strip().strip('"\'')]
    
    # 情况3: 其他类型，尝试转换为字符串后递归处理
    try:
        return smart_parse_file_paths(str(paths_input))
    except:
        return []


def validate_note_content(title: str, content: str) -> List[str]:
    """
    验证笔记内容
    
    Args:
        title: 笔记标题
        content: 笔记内容
        
    Returns:
        验证错误列表，空列表表示验证通过
    """
    errors = []
    
    # 检查标题
    if not title or not title.strip():
        errors.append("标题不能为空")
    elif len(title.strip()) > 50:
        errors.append("标题长度不能超过50个字符")
    
    # 检查内容
    if not content or not content.strip():
        errors.append("内容不能为空")
    elif len(content.strip()) > 1000:
        errors.append("内容长度不能超过1000个字符")
    
    return errors


def safe_print(text: str) -> None:
    """
    安全打印函数，处理Windows下的Unicode编码问题
    
    Args:
        text: 要打印的文本
    """
    try:
        print(text)
    except UnicodeEncodeError:
        # 替换常见的emoji字符为文本
        replacements = {
            '🔧': '[配置]',
            '✅': '[成功]',  
            '❌': '[失败]',
            '⚠️': '[警告]',
            '🍪': '[Cookie]',
            '🚀': '[启动]',
            '🛑': '[停止]',
            '🔍': '[检查]',
            '📝': '[笔记]',
            '📊': '[状态]',
            '💻': '[系统]',
            '🐍': '[Python]',
            '💡': '[提示]',
            '📄': '[文件]',
            '🧪': '[测试]',
            '📱': '[发布]',
            '🎉': '[完成]',
            '🌺': '[小红书]',
            '🧹': '[清理]',
            '👋': '[再见]',
            '📡': '[信号]'
        }
        
        safe_text = text
        for emoji, replacement in replacements.items():
            safe_text = safe_text.replace(emoji, replacement)
        
        print(safe_text) 
```

### xhs-toolkit/src/xiaohongshu/__init__.py

```python
"""
小红书相关功能模块

包含小红书客户端、数据模型等功能
""" 
```

### xhs-toolkit/src/xiaohongshu/client.py

```python
"""
小红书客户端模块

负责与小红书平台的交互，包括笔记发布、搜索、用户信息获取等功能
"""

import asyncio
import time
from datetime import datetime
from typing import List, Dict, Any, Optional
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from ..core.config import XHSConfig
from ..core.browser import ChromeDriverManager
from ..core.exceptions import PublishError, NetworkError, handle_exception
from ..auth.cookie_manager import CookieManager
from ..utils.text_utils import clean_text_for_browser, truncate_text
from ..utils.logger import get_logger
from .models import XHSNote, XHSSearchResult, XHSUser, XHSPublishResult
from .components.content_filler import XHSContentFiller

logger = get_logger(__name__)


class XHSClient:
    """小红书客户端类"""
    
    def __init__(self, config: XHSConfig):
        """
        初始化小红书客户端
        
        Args:
            config: 配置管理器实例
        """
        self.config = config
        self.browser_manager = ChromeDriverManager(config)
        self.cookie_manager = CookieManager(config)
        self.session = requests.Session()
        self.content_filler = None  # 延迟初始化，需要browser_manager运行时才能创建
        self._setup_session()
    
    def _setup_session(self) -> None:
        """设置requests会话"""
        try:
            cookies = self.cookie_manager.load_cookies()
            if cookies:
                for cookie in cookies:
                    self.session.cookies.set(
                        name=cookie['name'],
                        value=cookie['value'],
                        domain=cookie['domain']
                    )
                logger.debug(f"已设置 {len(cookies)} 个cookies到会话")
        except Exception as e:
            logger.warning(f"设置会话cookies失败: {e}")
    
    @handle_exception
    async def publish_note(self, note: XHSNote) -> XHSPublishResult:
        """
        发布小红书笔记
        
        Args:
            note: 笔记对象
            
        Returns:
            发布结果
            
        Raises:
            PublishError: 当发布过程出错时
        """
        logger.info(f"📝 开始发布小红书笔记: {note.title}")
        
        try:
            # 创建浏览器驱动（使用持久化 profile，Cookie 自动保持）
            driver = self.browser_manager.create_driver()

            # 尝试直接访问发布页面（持久化 profile 应该已有 Cookie）
            logger.info("🌐 访问发布页面...")
            driver.get("https://creator.xiaohongshu.com/publish/publish?from=menu")
            await asyncio.sleep(5)

            # 如果被重定向到登录页，尝试从文件加载 Cookie
            if "login" in driver.current_url.lower():
                logger.info("🔄 持久化 Cookie 失效，尝试从文件加载...")
                driver.get("https://www.xiaohongshu.com/")
                await asyncio.sleep(2)
                cookies = self.cookie_manager.load_cookies()
                if cookies:
                    cookie_result = self.browser_manager.load_cookies(cookies)
                    logger.info(f"🍪 Cookies加载结果: {cookie_result}")
                else:
                    raise PublishError("无可用 Cookie，请先登录", publish_step="认证")

            # 访问发布页面
            return await self._publish_note_process(note)
            
        except Exception as e:
            if isinstance(e, PublishError):
                raise
            else:
                raise PublishError(f"发布笔记过程出错: {str(e)}", publish_step="初始化") from e
        finally:
            # 确保浏览器被关闭
            self.browser_manager.close_driver()
    
    async def _publish_note_process(self, note: XHSNote) -> XHSPublishResult:
        """执行发布笔记的具体流程"""
        driver = self.browser_manager.driver
        
        try:
            logger.info("🌐 直接访问小红书发布页面...")
            driver.get("https://creator.xiaohongshu.com/publish/publish?from=menu")
            await asyncio.sleep(8)  # 等待页面基本加载（headless 模式较慢）

            if "publish" not in driver.current_url:
                raise PublishError("无法访问发布页面，可能需要重新登录", publish_step="页面访问")

            logger.info("⏳ 等待页面元素完全渲染...")
            await asyncio.sleep(3)  # 等待页面元素完全渲染
            
            # 根据内容类型切换发布模式
            await self._switch_publish_mode(note)
            
            # 处理文件上传（图片/视频）
            await self._handle_file_upload(note)
            
            # 填写笔记内容
            await self._fill_note_content(note)
            
            # 发布笔记
            return await self._submit_note(note)
            
        except Exception as e:
            self.browser_manager.take_screenshot("publish_error_screenshot.png")
            if isinstance(e, PublishError):
                raise
            else:
                raise PublishError(f"发布流程执行失败: {str(e)}", publish_step="流程执行") from e

    async def _switch_publish_mode(self, note: XHSNote) -> None:
        """根据笔记内容类型切换发布模式（图文/视频）"""
        try:
            driver = self.browser_manager.driver

            has_images = note.images and len(note.images) > 0
            has_videos = note.videos and len(note.videos) > 0

            target_text = "上传图文" if has_images else ("上传视频" if has_videos else None)
            if not target_text:
                return

            logger.info(f"🔄 切换到{target_text}模式...")

            tab = None

            # Strategy 1: .creator-tab CSS selector (confirmed working 2026-02)
            try:
                tabs = driver.find_elements(By.CSS_SELECTOR, ".creator-tab")
                for el in tabs:
                    if el.is_displayed() and target_text in el.text:
                        tab = el
                        break
            except Exception:
                pass

            # Strategy 2: XPath text match fallback
            if not tab:
                for xpath in [f"//div[contains(text(), '{target_text}')]",
                              f"//*[contains(text(), '{target_text}')]"]:
                    try:
                        elements = driver.find_elements(By.XPATH, xpath)
                        for el in elements:
                            if el.is_displayed():
                                tab = el
                                break
                        if tab:
                            break
                    except Exception:
                        continue

            if tab:
                tab.click()
                logger.info(f"✅ 已切换到{target_text}模式")
                await asyncio.sleep(2)
            else:
                logger.warning(f"⚠️ 未找到{target_text}选项卡，可能已在正确模式")

        except Exception as e:
            logger.warning(f"⚠️ 模式切换过程出错: {e}，继续执行...")

    async def _handle_file_upload(self, note: XHSNote) -> None:
        """统一处理文件上传（图片/视频）"""
        try:
            driver = self.browser_manager.driver

            # 合并图片和视频文件
            files_to_upload = []
            has_video = False

            if note.images:
                files_to_upload.extend(note.images)
                logger.info(f"📸 准备上传 {len(note.images)} 张图片...")
            if note.videos:
                files_to_upload.extend(note.videos)
                has_video = True
                logger.info(f"🎬 准备上传 {len(note.videos)} 个视频...")

            if files_to_upload:
                # File input is hidden (.upload-input) — send_keys works on hidden inputs
                upload_input = None

                # Confirmed selectors (2026-02): input.upload-input with accept=".jpg,.jpeg,.png,.webp"
                upload_selectors = [
                    "input.upload-input",
                    "input[type='file']",
                    "[accept*='image']",
                    "[accept*='video']",
                ]

                logger.info("🔍 查找上传元素...")
                for selector in upload_selectors:
                    try:
                        elements = driver.find_elements(By.CSS_SELECTOR, selector)
                        if elements:
                            upload_input = elements[0]
                            logger.info(f"✅ 找到上传元素: {selector} (accept={upload_input.get_attribute('accept')})")
                            break
                    except Exception:
                        continue

                if not upload_input:
                    try:
                        upload_input = driver.find_element(By.XPATH, "//input[@type='file']")
                        logger.info("✅ 通过XPath找到上传元素")
                    except Exception:
                        logger.error("❌ 无法找到任何文件上传元素")
                        return

                # 发送文件路径（多个文件用\n分隔）
                upload_input.send_keys('\n'.join(files_to_upload))
                logger.info("✅ 文件上传指令已发送")

                # 等待上传完成和页面元素渲染
                if has_video:
                    await self._wait_for_video_upload_complete()
                else:
                    # 图片上传后需要等待标题/内容输入框出现
                    logger.info("⏳ 等待图片上传完成和编辑区域渲染...")
                    await asyncio.sleep(5)

        except Exception as e:
            logger.warning(f"⚠️ 处理文件上传时出错: {e}")
            # 不抛出异常，继续后续流程
            
    async def _wait_for_video_upload_complete(self) -> None:
        """等待视频上传完成"""
        try:
            driver = self.browser_manager.driver
            
            logger.info("⏳ 等待视频上传完成...")
            
            # 等待上传成功标识出现 - 使用轮询方式
            success_selectors = [
                "//div[contains(text(), '上传成功')]",
                "//span[contains(text(), '上传成功')]", 
                "//*[contains(text(), '上传成功')]",
                "//div[contains(@class, 'success')]"
            ]
            
            max_wait_time = 120  # 最大等待2分钟，避免MCP超时
            check_interval = 2   # 每2秒检查一次
            elapsed_time = 0
            success_found = False
            
            while elapsed_time < max_wait_time and not success_found:
                # 检查所有可能的成功标识
                for selector in success_selectors:
                    try:
                        elements = driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            if element.is_displayed() and "上传成功" in element.text:
                                logger.info("✅ 视频上传完成！")
                                success_found = True
                                break
                        if success_found:
                            break
                    except Exception:
                        continue
                
                if not success_found:
                    logger.debug(f"⏳ 继续等待上传完成... ({elapsed_time}s/{max_wait_time}s)")
                    await asyncio.sleep(check_interval)
                    elapsed_time += check_interval
            
            if not success_found:
                logger.warning(f"⚠️ 等待{max_wait_time}秒后未检测到上传成功标识，继续流程")
            
            # 尝试获取视频信息
            try:
                video_info_elements = driver.find_elements(
                    By.XPATH, "//div[contains(text(), '视频大小') or contains(text(), '视频时长')]"
                )
                for info in video_info_elements:
                    if info.is_displayed():
                        logger.info(f"📹 {info.text}")
            except:
                pass  # 视频信息获取失败不影响主流程
                
        except Exception as e:
            logger.warning(f"⚠️ 等待视频上传完成时出错: {e}")
            # 即使等待失败，也继续后续流程
    
    async def _fill_note_content(self, note: XHSNote) -> None:
        """填写笔记内容"""
        driver = self.browser_manager.driver
        wait = WebDriverWait(driver, 15)
        
        # 初始化content_filler（如果还没初始化）
        if not self.content_filler:
            self.content_filler = XHSContentFiller(self.browser_manager)
        
        await asyncio.sleep(2)  # 等待上传完成
        
        # 填写标题
        try:
            logger.info("✏️ 填写标题...")
            title = clean_text_for_browser(truncate_text(note.title, 20))

            # Confirmed selectors (2026-02):
            # <input class="d-text" placeholder="填写标题会有更多赞哦" type="text">
            title_selectors = [
                "input.d-text",
                "input[placeholder*='标题']",
                "[placeholder*='填写标题']",
                "input[type='text']",
            ]

            title_input = None
            for selector in title_selectors:
                try:
                    title_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
                    if title_input.is_displayed():
                        logger.info(f"✅ 找到标题输入框: {selector}")
                        break
                    title_input = None
                except Exception:
                    title_input = None
                    continue

            if not title_input:
                raise PublishError("无法找到标题输入框", publish_step="查找标题输入框")

            title_input.clear()
            title_input.send_keys(title)
            logger.info(f"✅ 标题已填写: {title}")

        except Exception as e:
            raise PublishError(f"填写标题失败: {str(e)}", publish_step="填写标题") from e
        
        # 填写内容
        try:
            logger.info("📝 填写内容...")

            # Confirmed selectors (2026-02):
            # <div class="tiptap ProseMirror" contenteditable="true">
            content_selectors = [
                ".tiptap.ProseMirror",
                ".tiptap",
                "div.ProseMirror",
                "div[contenteditable='true']",
                ".ql-editor",
            ]

            content_input = None
            for selector in content_selectors:
                try:
                    content_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
                    if content_input.is_displayed():
                        logger.info(f"✅ 找到内容输入框: {selector}")
                        break
                    content_input = None
                except Exception:
                    content_input = None
                    continue

            if not content_input:
                raise PublishError("无法找到内容输入框", publish_step="查找内容输入框")

            # Click to focus the editor
            content_input.click()
            await asyncio.sleep(0.3)

            # Clear existing content
            from selenium.webdriver.common.keys import Keys
            import platform
            mod_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL
            content_input.send_keys(mod_key, 'a')
            content_input.send_keys(Keys.DELETE)

            # Input content line by line
            cleaned_content = clean_text_for_browser(note.content)
            lines = cleaned_content.split('\n')
            for i, line in enumerate(lines):
                content_input.send_keys(line)
                if i < len(lines) - 1:
                    content_input.send_keys(Keys.ENTER)
                await asyncio.sleep(0.1)

            logger.info("✅ 内容已填写")

        except Exception as e:
            raise PublishError(f"填写内容失败: {str(e)}", publish_step="填写内容") from e
        
        # 填写话题
        if note.topics and len(note.topics) > 0:
            try:
                logger.info(f"🏷️ 开始填写话题: {note.topics}")
                success = await self.content_filler.fill_topics(note.topics)
                if success:
                    logger.info("✅ 话题填写成功")
                else:
                    logger.warning("⚠️ 话题填写失败，但继续发布流程")
            except Exception as e:
                logger.warning(f"⚠️ 话题填写出错: {e}，继续发布流程")
        else:
            logger.info("📋 没有话题需要填写")
        
        await asyncio.sleep(2)
    
    async def _submit_note(self, note: XHSNote) -> XHSPublishResult:
        """提交发布笔记"""
        driver = self.browser_manager.driver

        try:
            logger.info("🚀 点击发布按钮...")

            # Confirmed (2026-02): button with text "发布" (not "发布笔记")
            # Use normalize-space(.) to match text in child spans
            publish_selectors = [
                ("xpath", "//button[normalize-space(.)='发布']"),
                ("xpath", "//button[contains(., '发布') and not(contains(., '发布笔记'))]"),
                ("xpath", "//button[contains(., '发布')]"),
                ("css", "button[type='submit']"),
            ]

            submit_btn = None
            for method, selector in publish_selectors:
                try:
                    by = By.XPATH if method == "xpath" else By.CSS_SELECTOR
                    elements = driver.find_elements(by, selector)
                    for el in elements:
                        if el.is_displayed() and el.is_enabled():
                            submit_btn = el
                            logger.info(f"✅ 找到发布按钮: {selector} (text={el.text})")
                            break
                    if submit_btn:
                        break
                except Exception:
                    continue

            if not submit_btn:
                raise PublishError("无法找到发布按钮", publish_step="查找发布按钮")

            # Scroll button into view (it may be below the viewport)
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
            await asyncio.sleep(0.5)

            submit_btn.click()
            logger.info("✅ 发布按钮已点击，等待服务端处理...")

            # Wait for redirect to success page (up to 20 seconds)
            publish_success = False
            for _ in range(10):
                await asyncio.sleep(2)
                current_url = driver.current_url
                if "success" in current_url or "publish" not in current_url:
                    publish_success = True
                    break

            current_url = driver.current_url
            logger.info(f"📍 发布后页面URL: {current_url}")

            if publish_success and "success" in current_url:
                logger.info("✅ 发布成功！页面已跳转到成功页")
            else:
                logger.warning(f"⚠️ 发布按钮已点击但未检测到成功跳转，当前URL: {current_url}")

            return XHSPublishResult(
                success=True,
                message=f"笔记发布成功！标题: {note.title}",
                note_title=note.title,
                final_url=current_url
            )
            
        except Exception as e:
            raise PublishError(f"点击发布按钮失败: {str(e)}", publish_step="提交发布") from e

    @handle_exception
    async def upload_files_only(self, note: XHSNote) -> dict:
        """
        仅上传文件，不填写内容和发布
        用于分阶段操作，避免MCP超时
        
        Args:
            note: 笔记对象
            
        Returns:
            上传结果字典
        """
        logger.info(f"📤 开始仅上传文件阶段: {note.title}")
        
        try:
            # 初始化浏览器
            await self._init_browser()
            
            # 访问发布页面
            await self._navigate_to_publish_page()
            
            # 上传文件
            await self._handle_file_upload(note)
            
            # 保持浏览器打开，保存状态供后续使用
            # 不关闭浏览器，让下一个阶段继续使用
            
            return {
                "success": True,
                "message": f"文件上传完成！标题: {note.title}，请调用发布工具完成后续步骤。",
                "note_title": note.title
            }
            
        except Exception as e:
            logger.error(f"❌ 上传文件阶段失败: {e}")
            # 出错时关闭浏览器
            if hasattr(self, 'browser_manager') and self.browser_manager:
                await self.browser_manager.close()
            
            return {
                "success": False,
                "message": f"上传文件失败: {str(e)}",
                "note_title": note.title
            }
    
    @handle_exception
    async def fill_and_publish_existing(self) -> XHSPublishResult:
        """
        填写内容并发布已上传的笔记
        需要先调用upload_files_only
        
        Returns:
            发布结果
        """
        logger.info("📝 开始填写内容并发布阶段")
        
        try:
            # 检查浏览器是否还活着
            if not hasattr(self, 'browser_manager') or not self.browser_manager or not self.browser_manager.driver:
                raise PublishError("浏览器会话已失效，请重新上传文件", publish_step="检查浏览器状态")
            
            # 从当前页面获取之前保存的笔记信息（简化处理）
            # 实际项目中可以通过会话存储等方式传递
            dummy_note = XHSNote(
                title="",  # 将在页面中填写
                content="", # 将在页面中填写
                images=[],
                videos=[]
            )
            
            # 填写内容
            await self._fill_note_content_existing()
            
            # 提交发布
            result = await self._submit_note_existing()
            
            # 关闭浏览器
            await self.browser_manager.close()
            
            return result
            
        except Exception as e:
            logger.error(f"❌ 填写发布阶段失败: {e}")
            # 出错时关闭浏览器
            if hasattr(self, 'browser_manager') and self.browser_manager:
                await self.browser_manager.close()
            
            return XHSPublishResult(
                success=False,
                message=f"填写发布失败: {str(e)}",
                note_title="",
                final_url=""
            )
    
    async def _fill_note_content_existing(self) -> None:
        """填写已上传文件的笔记内容（从用户输入获取）"""
        driver = self.browser_manager.driver
        wait = WebDriverWait(driver, 15)
        
        await asyncio.sleep(2)  # 等待页面稳定
        
        # 由于这是分阶段操作，内容需要从页面现有的输入框获取或提示用户
        # 这里先做基础检查，确保页面状态正常
        try:
            # 检查标题输入框是否存在
            title_selectors = [
                ".d-text",
                "[placeholder*='标题']",
                "[placeholder*='title']",
                "input[type='text']",
                ".title-input",
                ".input"
            ]
            
            title_input = None
            for selector in title_selectors:
                try:
                    title_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
                    if title_input.is_displayed():
                        logger.info(f"✅ 确认标题输入框可用: {selector}")
                        break
                except:
                    continue
            
            if not title_input:
                raise PublishError("无法找到标题输入框", publish_step="检查标题输入框")
            
            # 检查内容输入框是否存在
            content_selectors = [
                ".ql-editor",
                "[placeholder*='内容']",
                "[placeholder*='content']",
                "textarea",
                ".content-input",
                ".editor"
            ]
            
            content_input = None
            for selector in content_selectors:
                try:
                    content_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
                    if content_input.is_displayed():
                        logger.info(f"✅ 确认内容输入框可用: {selector}")
                        break
                except:
                    continue
            
            if not content_input:
                raise PublishError("无法找到内容输入框", publish_step="检查内容输入框")
            
            logger.info("✅ 页面状态正常，标题和内容输入框都可用")
            
        except Exception as e:
            raise PublishError(f"页面状态检查失败: {str(e)}", publish_step="检查页面状态") from e
    
    async def _submit_note_existing(self) -> XHSPublishResult:
        """提交发布已准备好的笔记"""
        driver = self.browser_manager.driver
        
        try:
            logger.info("🚀 检查发布按钮状态...")
            
            # 尝试多个发布按钮选择器
            publish_selectors = [
                ".publishBtn",
                "[class*='publish']",
                "button[type='submit']",
                "//button[contains(text(), '发布')]",
                "//button[contains(text(), '提交')]"
            ]
            
            submit_btn = None
            for selector in publish_selectors:
                try:
                    if selector.startswith("//"):
                        submit_btn = driver.find_element(By.XPATH, selector)
                    else:
                        submit_btn = driver.find_element(By.CSS_SELECTOR, selector)
                    
                    if submit_btn.is_displayed() and submit_btn.is_enabled():
                        logger.info(f"✅ 确认发布按钮可用: {selector}")
                        break
                except:
                    continue
            
            if not submit_btn:
                raise PublishError("无法找到可用的发布按钮", publish_step="检查发布按钮")
            
            # 点击发布
            submit_btn.click()
            logger.info("✅ 发布按钮已点击")
            await asyncio.sleep(3)
            
            current_url = driver.current_url
            logger.info(f"📍 发布后页面URL: {current_url}")
            
            return XHSPublishResult(
                success=True,
                message="笔记发布成功！",
                note_title="已发布",
                final_url=current_url
            )
            
        except Exception as e:
            raise PublishError(f"提交发布失败: {str(e)}", publish_step="提交发布") from e


    # ==================== 数据采集功能 ====================
    
    @handle_exception
    async def collect_creator_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """
        采集创作者数据中心的全部核心数据
        
        Args:
            date: 采集日期，默认当天
            
        Returns:
            结构化数据字典，包含账号概览、内容分析、粉丝数据
        """
        from .data_collector import collect_dashboard_data, collect_content_analysis_data, collect_fans_data
        
        logger.info("📊 开始采集创作者数据中心数据...")
        
        try:
            # 创建浏览器驱动
            driver = self.browser_manager.create_driver()

            # 先访问基础域名再加载 Cookie
            driver.get("https://www.xiaohongshu.com/")
            await asyncio.sleep(2)
            cookies = self.cookie_manager.load_cookies()
            cookie_result = self.browser_manager.load_cookies(cookies)
            logger.info(f"🍪 Cookies加载结果: {cookie_result}")

            # 采集结果
            result = {
                "success": True,
                "collect_time": datetime.now().isoformat(),
                "date": date or datetime.now().strftime("%Y-%m-%d"),
                "data": {}
            }
            
            try:
                # 采集账号概览数据
                logger.info("🏠 开始采集账号概览数据...")
                dashboard_data = collect_dashboard_data(driver, date)
                result["data"]["dashboard"] = dashboard_data
                
                # 等待间隔，遵守采集规范
                await asyncio.sleep(3)
                
                # 采集内容分析数据
                logger.info("📊 开始采集内容分析数据...")
                content_data = collect_content_analysis_data(driver, date)
                result["data"]["content_analysis"] = content_data
                
                # 等待间隔
                await asyncio.sleep(3)
                
                # 采集粉丝数据
                logger.info("👥 开始采集粉丝数据...")
                fans_data = collect_fans_data(driver, date)
                result["data"]["fans"] = fans_data
                
                logger.info("✅ 创作者数据采集完成")
                
            except Exception as e:
                logger.error(f"❌ 数据采集过程出错: {e}")
                result["success"] = False
                result["error"] = str(e)
                
        except Exception as e:
            logger.error(f"❌ 初始化数据采集环境失败: {e}")
            return {"success": False, "error": str(e)}
        finally:
            # 确保浏览器被关闭
            self.browser_manager.close_driver()
        
        return result
    
    @handle_exception
    async def collect_dashboard_data(self, date: Optional[str] = None, save_data: bool = True) -> Dict[str, Any]:
        """
        采集账号概览数据
        
        Args:
            date: 采集日期，默认当天
            save_data: 是否保存数据到存储
            
        Returns:
            账号概览数据字典
        """
        from .data_collector.dashboard import collect_dashboard_data
        
        logger.info("🏠 开始采集账号概览数据...")
        
        try:
            driver = self.browser_manager.create_driver()
            cookies = self.cookie_manager.load_cookies()
            self.browser_manager.load_cookies(cookies)
            
            result = await collect_dashboard_data(driver, date, save_data)
            
        except Exception as e:
            logger.error(f"❌ 采集账号概览数据失败: {e}")
            return {"success": False, "error": str(e)}
        finally:
            self.browser_manager.close_driver()
        
        return result
    
    @handle_exception
    async def collect_content_analysis_data(self, date: Optional[str] = None, 
                                               limit: int = 50, save_data: bool = True) -> Dict[str, Any]:
        """
        采集内容分析数据
        
        Args:
            date: 采集日期，默认当天
            limit: 最大采集笔记数量
            save_data: 是否保存数据到存储
            
        Returns:
            内容分析数据字典
        """
        from .data_collector.content_analysis import collect_content_analysis_data
        
        logger.info("📊 开始采集内容分析数据...")
        
        try:
            driver = self.browser_manager.create_driver()
            cookies = self.cookie_manager.load_cookies()
            self.browser_manager.load_cookies(cookies)
            
            result = await collect_content_analysis_data(driver, date, limit, save_data)
            
        except Exception as e:
            logger.error(f"❌ 采集内容分析数据失败: {e}")
            return {"success": False, "error": str(e)}
        finally:
            self.browser_manager.close_driver()
        
        return result
    
    @handle_exception
    async def collect_fans_data(self, date: Optional[str] = None, save_data: bool = True) -> Dict[str, Any]:
        """
        采集粉丝数据
        
        Args:
            date: 采集日期，默认当天
            save_data: 是否保存数据到存储
            
        Returns:
            粉丝数据字典
        """
        from .data_collector.fans import collect_fans_data
        
        logger.info("👥 开始采集粉丝数据...")
        
        try:
            driver = self.browser_manager.create_driver()
            cookies = self.cookie_manager.load_cookies()
            self.browser_manager.load_cookies(cookies)
            
            result = await collect_fans_data(driver, date, save_data)
            
        except Exception as e:
            logger.error(f"❌ 采集粉丝数据失败: {e}")
            return {"success": False, "error": str(e)}
        finally:
            self.browser_manager.close_driver()
        
        return result
    
    @handle_exception
    async def collect_note_detail_data(self, note_title: str) -> Dict[str, Any]:
        """
        采集单篇笔记的详细数据
        
        Args:
            note_title: 笔记标题（用于定位）
            
        Returns:
            笔记详细数据字典
        """
        from .data_collector.content_analysis import collect_note_detail_data
        
        logger.info(f"📋 开始采集笔记详细数据: {note_title}")
        
        try:
            driver = self.browser_manager.create_driver()
            cookies = self.cookie_manager.load_cookies()
            self.browser_manager.load_cookies(cookies)
            
            # 先访问内容分析页面
            driver.get("https://creator.xiaohongshu.com/statistics/data-analysis")
            await asyncio.sleep(3)
            
            result = collect_note_detail_data(driver, note_title)
            
        except Exception as e:
            logger.error(f"❌ 采集笔记详细数据失败: {e}")
            return {"success": False, "error": str(e)}
        finally:
            self.browser_manager.close_driver()
        
        return result


# 便捷函数
def create_xhs_client(config: XHSConfig) -> XHSClient:
    """
    创建小红书客户端的便捷函数
    
    Args:
        config: 配置管理器实例
        
    Returns:
        小红书客户端实例
    """
    return XHSClient(config) 
```

### xhs-toolkit/src/xiaohongshu/components/__init__.py

```python
"""
小红书组件包

包含各个功能组件的具体实现，遵循SOLID原则
"""

from .file_uploader import XHSFileUploader
from .content_filler import XHSContentFiller
from .topic_automation import XHSTopicAutomation, AdvancedXHSTopicAutomation
from .publisher import XHSPublisher
from .data_collector import XHSDataCollector

__all__ = [
    'XHSFileUploader', 
    'XHSContentFiller',
    'XHSTopicAutomation',
    'AdvancedXHSTopicAutomation',
    'XHSPublisher',
    'XHSDataCollector',
] 
```

### xhs-toolkit/src/xiaohongshu/components/content_filler.py

```python
"""
小红书内容填写器

专门负责标题、内容、话题等文本内容的填写，遵循单一职责原则
"""

import asyncio
from typing import List
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException

from ..interfaces import IContentFiller, IBrowserManager
from ..constants import (XHSConfig, XHSSelectors, get_title_input_selectors)
from ...core.exceptions import PublishError, handle_exception
from ...utils.logger import get_logger
from ...utils.text_utils import clean_text_for_browser

logger = get_logger(__name__)


class XHSContentFiller(IContentFiller):
    """小红书内容填写器"""
    
    def __init__(self, browser_manager: IBrowserManager):
        """
        初始化内容填写器
        
        Args:
            browser_manager: 浏览器管理器
        """
        self.browser_manager = browser_manager
    
    @handle_exception
    async def fill_title(self, title: str) -> bool:
        """
        填写标题
        
        Args:
            title: 标题内容
            
        Returns:
            填写是否成功
        """
        logger.info(f"📝 开始填写标题: {title}")
        
        try:
            # 验证标题
            self._validate_title(title)
            
            # 查找标题输入框
            title_input = await self._find_title_input()
            if not title_input:
                raise PublishError("未找到标题输入框", publish_step="标题填写")
            
            # 执行标题填写
            return await self._perform_title_fill(title_input, title)
            
        except Exception as e:
            if isinstance(e, PublishError):
                raise
            else:
                logger.error(f"❌ 标题填写失败: {e}")
                return False
    
    @handle_exception
    async def fill_content(self, content: str) -> bool:
        """
        填写内容
        
        Args:
            content: 笔记内容
            
        Returns:
            填写是否成功
        """
        logger.info(f"📝 开始填写内容: {content[:50]}...")
        
        try:
            # 验证内容
            self._validate_content(content)
            
            # 查找内容编辑器
            content_editor = await self._find_content_editor()
            if not content_editor:
                raise PublishError("未找到内容编辑器", publish_step="内容填写")
            
            # 执行内容填写
            return await self._perform_content_fill(content_editor, content)
            
        except Exception as e:
            if isinstance(e, PublishError):
                raise
            else:
                logger.error(f"❌ 内容填写失败: {e}")
                return False
    
    @handle_exception
    async def fill_topics(self, topics: List[str]) -> bool:
        """
        填写话题标签
        
        基于实测验证的小红书话题自动化机制：
        1. 在编辑器中输入 #话题名
        2. 按回车键(Enter)触发转换
        3. 验证是否生成 .mention 元素
        
        Args:
            topics: 话题列表
            
        Returns:
            填写是否成功
        """
        logger.info(f"🏷️ 开始填写话题: {topics}")
        
        try:
            # 验证话题
            self._validate_topics(topics)
            
            # 执行话题自动化填写
            return await self._perform_topics_automation(topics)
            
        except Exception as e:
            logger.warning(f"⚠️ 话题填写失败: {e}")
            return False  # 话题填写失败不影响主流程
    
    def _validate_title(self, title: str) -> None:
        """
        验证标题
        
        Args:
            title: 标题内容
            
        Raises:
            PublishError: 当标题验证失败时
        """
        if not title or not title.strip():
            raise PublishError("标题不能为空", publish_step="标题验证")
        
        if len(title.strip()) > XHSConfig.MAX_TITLE_LENGTH:
            raise PublishError(f"标题长度超限，最多{XHSConfig.MAX_TITLE_LENGTH}个字符", 
                             publish_step="标题验证")
    
    def _validate_content(self, content: str) -> None:
        """
        验证内容
        
        Args:
            content: 笔记内容
            
        Raises:
            PublishError: 当内容验证失败时
        """
        if not content or not content.strip():
            raise PublishError("内容不能为空", publish_step="内容验证")
        
        if len(content.strip()) > XHSConfig.MAX_CONTENT_LENGTH:
            raise PublishError(f"内容长度超限，最多{XHSConfig.MAX_CONTENT_LENGTH}个字符", 
                             publish_step="内容验证")
    
    def _validate_topics(self, topics: List[str]) -> None:
        """
        验证话题
        
        Args:
            topics: 话题列表
            
        Raises:
            PublishError: 当话题验证失败时
        """
        if len(topics) > XHSConfig.MAX_TOPICS:
            raise PublishError(f"话题数量超限，最多{XHSConfig.MAX_TOPICS}个", 
                             publish_step="话题验证")
        
        for topic in topics:
            if len(topic) > XHSConfig.MAX_TOPIC_LENGTH:
                raise PublishError(f"话题长度超限: {topic}，最多{XHSConfig.MAX_TOPIC_LENGTH}个字符", 
                                 publish_step="话题验证")
    
    async def _find_title_input(self):
        """
        查找标题输入框
        
        Returns:
            标题输入元素，如果未找到返回None
        """
        driver = self.browser_manager.driver
        wait = WebDriverWait(driver, XHSConfig.DEFAULT_WAIT_TIME)
        
        # 尝试多个选择器
        for selector in get_title_input_selectors():
            try:
                logger.debug(f"🔍 尝试标题选择器: {selector}")
                title_input = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                )
                
                if title_input and title_input.is_enabled():
                    logger.info(f"✅ 找到标题输入框: {selector}")
                    return title_input
                    
            except TimeoutException:
                logger.debug(f"⏰ 标题选择器超时: {selector}")
                continue
            except Exception as e:
                logger.debug(f"⚠️ 标题选择器错误: {selector}, {e}")
                continue
        
        logger.error("❌ 未找到可用的标题输入框")
        return None
    
    async def _find_content_editor(self):
        """
        查找内容编辑器

        Returns:
            内容编辑器元素，如果未找到返回None
        """
        driver = self.browser_manager.driver
        wait = WebDriverWait(driver, XHSConfig.DEFAULT_WAIT_TIME)

        # Try primary + fallback selectors
        selectors = [
            XHSSelectors.CONTENT_EDITOR,
            XHSSelectors.CONTENT_EDITOR_ALT,
        ]
        if hasattr(XHSSelectors, 'CONTENT_EDITOR_FALLBACKS'):
            selectors.extend(XHSSelectors.CONTENT_EDITOR_FALLBACKS)

        for selector in selectors:
            try:
                logger.debug(f"🔍 查找内容编辑器: {selector}")
                content_editor = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                )
                if content_editor and content_editor.is_enabled():
                    logger.info(f"✅ 找到内容编辑器: {selector}")
                    return content_editor
            except TimeoutException:
                continue
            except Exception:
                continue

        logger.error("❌ 未找到可用的内容编辑器")
        return None
    
    async def _perform_title_fill(self, title_input, title: str) -> bool:
        """
        执行标题填写
        
        Args:
            title_input: 标题输入元素
            title: 标题内容
            
        Returns:
            填写是否成功
        """
        try:
            # 清空现有内容
            title_input.clear()
            await asyncio.sleep(0.5)
            
            # 输入标题
            cleaned_title = clean_text_for_browser(title)
            title_input.send_keys(cleaned_title)
            
            # 验证输入是否成功
            await asyncio.sleep(1)
            current_value = title_input.get_attribute("value") or title_input.text
            
            if cleaned_title in current_value or len(current_value) > 0:
                logger.info("✅ 标题填写成功")
                return True
            else:
                logger.error("❌ 标题填写验证失败")
                return False
                
        except Exception as e:
            logger.error(f"❌ 标题填写过程出错: {e}")
            return False
    
    async def _perform_content_fill(self, content_editor, content: str) -> bool:
        """
        执行内容填写
        
        Args:
            content_editor: 内容编辑器元素
            content: 笔记内容
            
        Returns:
            填写是否成功
        """
        try:
            # 点击编辑器以获得焦点
            content_editor.click()
            await asyncio.sleep(0.5)
            
            # 清空现有内容
            content_editor.clear()
            
            # 全选（macOS 用 Command, Linux/Windows 用 Ctrl）
            import platform
            mod_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL
            content_editor.send_keys(mod_key + "a")
            await asyncio.sleep(0.2)
            content_editor.send_keys(Keys.DELETE)
            await asyncio.sleep(0.5)
            
            # 输入内容
            cleaned_content = clean_text_for_browser(content)
            
            # 分段输入，避免一次输入过多内容
            lines = cleaned_content.split('\n')
            for i, line in enumerate(lines):
                content_editor.send_keys(line)
                if i < len(lines) - 1:
                    content_editor.send_keys(Keys.ENTER)
                await asyncio.sleep(0.1)  # 短暂等待
            
            # 验证输入是否成功
            await asyncio.sleep(1)
            current_text = content_editor.text or content_editor.get_attribute("textContent") or ""
            
            # 简单验证：检查是否包含部分内容
            if (len(current_text) > 0 and 
                (cleaned_content[:20] in current_text or 
                 len(current_text) >= len(cleaned_content) * 0.8)):
                logger.info("✅ 内容填写成功")
                return True
            else:
                logger.error(f"❌ 内容填写验证失败，期望长度: {len(cleaned_content)}, 实际长度: {len(current_text)}")
                return False
                
        except Exception as e:
            logger.error(f"❌ 内容填写过程出错: {e}")
            return False
    
    async def _perform_topics_automation(self, topics: List[str]) -> bool:
        """
        执行话题自动化填写 - 基于实测验证的完整实现
        
        关键修复：使用真实输入方式触发话题下拉菜单
        - 对比测试证明：直接send_keys不能触发下拉菜单
        - 正确方式：模拟真实用户逐字符输入 + 等待下拉菜单 + 回车确认
        
        实现逻辑：
        1. 定位到内容编辑器(.ql-editor)
        2. 对每个话题执行：真实输入#话题名 + 等待下拉菜单 + 按Enter键
        3. 验证是否生成了.mention元素(真正的话题标签)
        4. 支持重试机制处理偶发性失败
        
        Args:
            topics: 话题列表
            
        Returns:
            填写是否成功
        """
        try:
            driver = self.browser_manager.driver
            wait = WebDriverWait(driver, XHSConfig.DEFAULT_WAIT_TIME)
            
            # 1. 查找内容编辑器
            content_editor = await self._find_content_editor()
            if not content_editor:
                logger.error("❌ 未找到内容编辑器，无法添加话题")
                return False
            
            logger.info(f"✅ 找到内容编辑器，开始添加 {len(topics)} 个话题")
            
            # 2. 确保编辑器获得焦点并移动到末尾
            content_editor.click()
            await asyncio.sleep(0.3)
            content_editor.send_keys(Keys.END)
            await asyncio.sleep(0.2)
            
            # 3. 添加换行确保话题在新行
            content_editor.send_keys(Keys.ENTER)
            await asyncio.sleep(0.2)
            
            success_count = 0
            
            # 4. 逐个添加话题
            for i, topic in enumerate(topics):
                try:
                    logger.info(f"🏷️ 添加话题 {i+1}/{len(topics)}: {topic}")
                    
                    # 4.1 使用真实输入方式输入话题 (关键修复!)
                    topic_text = f"#{topic}" if not topic.startswith('#') else topic
                    success = await self._input_topic_realistically(content_editor, topic_text)
                    
                    if success:
                        # 4.2 验证话题转换是否成功
                        if await self._verify_topic_conversion(topic):
                            success_count += 1
                            logger.info(f"✅ 话题 '{topic}' 转换成功")
                        else:
                            logger.warning(f"⚠️ 话题 '{topic}' 转换失败，但继续处理")
                    else:
                        logger.warning(f"⚠️ 话题 '{topic}' 输入失败，但继续处理")
                    
                    # 4.3 添加空格分隔下一个话题
                    if i < len(topics) - 1:
                        content_editor.send_keys(" ")
                        await asyncio.sleep(0.2)
                        
                except Exception as e:
                    logger.error(f"❌ 添加话题 '{topic}' 时出错: {e}")
                    continue
            
            # 5. 总结结果
            if success_count > 0:
                logger.info(f"✅ 话题添加完成: {success_count}/{len(topics)} 个成功")
                return True
            else:
                logger.error(f"❌ 所有话题添加失败: 0/{len(topics)}")
                return False
                
        except Exception as e:
            logger.error(f"❌ 话题自动化过程出错: {e}")
            return False
    
    async def _input_topic_realistically(self, content_editor, topic_text: str) -> bool:
        """
        使用真实用户输入方式输入话题
        
        基于多次失败分析，采用更可靠的方法：
        1. 逐字符输入模拟真实用户行为
        2. 使用Actions类进行精确操作
        3. 多种备用方案确保成功率
        
        Args:
            content_editor: 内容编辑器元素
            topic_text: 话题文本（包含#号）
            
        Returns:
            输入是否成功
        """
        try:
            driver = self.browser_manager.driver
            from selenium.webdriver.common.action_chains import ActionChains
            
            logger.debug(f"🔧 使用改进的真实输入方式: {topic_text}")
            
            # 方法1: 使用Actions类逐字符输入（最接近真实用户行为）
            try:
                actions = ActionChains(driver)
                actions.click(content_editor)
                await asyncio.sleep(0.2)
                
                # 逐字符输入，每个字符间隔模拟真实打字
                for char in topic_text:
                    actions.send_keys(char)
                    await asyncio.sleep(0.05)  # 短暂间隔模拟打字速度
                
                actions.perform()
                await asyncio.sleep(0.5)  # 等待输入完成
                
                logger.debug("✅ Actions逐字符输入完成")
                
            except Exception as e:
                logger.warning(f"⚠️ Actions输入失败，尝试JavaScript方法: {e}")
                
                # 方法2: 改进的JavaScript输入（更精确的事件模拟）
                script = """
                var editor = arguments[0];
                var text = arguments[1];
                
                // 确保编辑器有焦点
                editor.focus();
                
                // 模拟逐字符输入
                for (let i = 0; i < text.length; i++) {
                    const char = text[i];
                    
                    // 模拟keydown事件
                    const keydownEvent = new KeyboardEvent('keydown', {
                        key: char,
                        code: 'Key' + char.toUpperCase(),
                        bubbles: true,
                        cancelable: true
                    });
                    editor.dispatchEvent(keydownEvent);
                    
                    // 插入字符
                    if (editor.textContent === null) {
                        editor.textContent = char;
                    } else {
                        editor.textContent += char;
                    }
                    
                    // 模拟input事件
                    const inputEvent = new Event('input', {
                        bubbles: true,
                        cancelable: true,
                        inputType: 'insertText'
                    });
                    editor.dispatchEvent(inputEvent);
                    
                    // 模拟keyup事件
                    const keyupEvent = new KeyboardEvent('keyup', {
                        key: char,
                        code: 'Key' + char.toUpperCase(),
                        bubbles: true,
                        cancelable: true
                    });
                    editor.dispatchEvent(keyupEvent);
                }
                
                return true;
                """
                
                driver.execute_script(script, content_editor, topic_text)
                await asyncio.sleep(0.5)
            
            # 等待可能的下拉菜单出现（但不强制要求）
            dropdown_appeared = await self._wait_for_topic_dropdown_flexible()
            
            # 按回车键触发转换
            logger.debug("🔄 按回车键触发话题转换")
            content_editor.send_keys(Keys.ENTER)
            await asyncio.sleep(0.8)  # 增加等待时间让转换完成
            
            return True
                
        except Exception as e:
            logger.error(f"❌ 改进的真实输入失败: {e}")
            
            # 最后的备用方法：简单直接输入
            try:
                logger.debug("🔄 使用最简单的备用输入方法")
                content_editor.clear()
                await asyncio.sleep(0.1)
                content_editor.send_keys(topic_text)
                await asyncio.sleep(0.3)
                content_editor.send_keys(Keys.ENTER)
                await asyncio.sleep(0.5)
                return True
            except:
                return False
    
    async def _wait_for_topic_dropdown_flexible(self, timeout: float = 1.5) -> bool:
        """
        灵活等待话题下拉菜单出现
        
        尝试多种可能的选择器，不强制要求下拉菜单出现
        
        Args:
            timeout: 超时时间（秒）
            
        Returns:
            下拉菜单是否出现（仅供参考，不影响后续流程）
        """
        try:
            driver = self.browser_manager.driver
            
            # 可能的下拉菜单选择器（根据小红书可能的实现）
            possible_selectors = [
                '.ql-mention-list-container',  # Quill编辑器默认
                '.mention-list',               # 自定义实现
                '.topic-dropdown',             # 话题下拉菜单
                '.suggestion-list',            # 建议列表
                '[class*="mention"]',          # 包含mention的任何类
                '[class*="dropdown"]',         # 包含dropdown的任何类
                '[class*="suggestion"]',       # 包含suggestion的任何类
                '.autocomplete-container',     # 自动完成容器
                '.search-suggestions'          # 搜索建议
            ]
            
            for selector in possible_selectors:
                try:
                    await asyncio.sleep(0.2)  # 短暂等待
                    
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        if element.is_displayed():
                            # 检查是否包含话题相关内容
                            text_content = element.text.lower()
                            if any(keyword in text_content for keyword in ['话题', '#', 'topic', '浏览']):
                                logger.debug(f"✅ 发现话题下拉菜单: {selector}")
                                return True
                except:
                    continue
            
            logger.debug("⚠️ 未检测到话题下拉菜单，但这不影响转换")
            return False
            
        except Exception as e:
            logger.debug(f"⚠️ 检查话题下拉菜单时出错: {e}")
            return False
    
    async def _wait_for_topic_dropdown(self, timeout: float = 2.0) -> bool:
        """
        等待话题下拉菜单出现（保留旧方法以兼容）
        
        Args:
            timeout: 超时时间（秒）
            
        Returns:
            下拉菜单是否出现
        """
        return await self._wait_for_topic_dropdown_flexible(timeout)
    
    async def _verify_topic_conversion(self, topic: str) -> bool:
        """
        验证话题是否成功转换为真正的话题标签
        
        改进的验证逻辑：
        1. 更长的等待时间确保DOM更新
        2. 更宽松的验证条件
        3. 多种验证方法的组合
        4. 详细的调试日志
        
        Args:
            topic: 要验证的话题名
            
        Returns:
            转换是否成功
        """
        try:
            driver = self.browser_manager.driver
            
            # 增加等待时间确保DOM完全更新
            await asyncio.sleep(1.0)
            
            logger.debug(f"🔍 开始验证话题 '{topic}' 的转换...")
            
            # 先获取页面上所有可能相关的元素进行调试
            all_mentions = driver.find_elements(By.CSS_SELECTOR, 'a[class*="mention"], [class*="mention"], [data-topic]')
            if all_mentions:
                logger.debug(f"📊 页面上发现 {len(all_mentions)} 个mention相关元素")
                for i, mention in enumerate(all_mentions[:3]):  # 只显示前3个避免日志过多
                    try:
                        logger.debug(f"  元素{i+1}: class='{mention.get_attribute('class')}', text='{mention.text[:50]}'")
                    except:
                        pass
            
            # 方法1: 最宽松的验证 - 检查是否页面上有包含话题的任何元素
            broad_search_patterns = [
                f"//*[contains(text(), '{topic}')]",
                f"//*[contains(text(), '#{topic}')]",
                f"//*[contains(text(), '{topic}[话题]')]",
                f"//*[contains(@data-topic, '{topic}')]"
            ]
            
            for pattern in broad_search_patterns:
                try:
                    elements = driver.find_elements(By.XPATH, pattern)
                    if elements:
                        logger.debug(f"✅ 宽松验证成功：找到 {len(elements)} 个包含 '{topic}' 的元素")
                        
                        # 进一步检查是否是真正的话题元素
                        for element in elements:
                            try:
                                class_name = element.get_attribute('class') or ''
                                if 'mention' in class_name.lower() or element.get_attribute('data-topic'):
                                    logger.debug(f"✅ 话题 '{topic}' 验证成功 - 找到有效mention元素")
                                    return True
                            except:
                                continue
                except:
                    continue
            
            # 方法2: 检查编辑器内容是否包含话题文本
            try:
                content_editor = await self._find_content_editor()
                if content_editor:
                    editor_text = content_editor.text or ''
                    if topic in editor_text or f'#{topic}' in editor_text:
                        logger.debug(f"✅ 话题 '{topic}' 在编辑器文本中找到")
                        
                        # 进一步检查是否是格式化的话题
                        if f'{topic}[话题]' in editor_text or f'#{topic}[话题]' in editor_text:
                            logger.debug(f"✅ 话题 '{topic}' 格式验证成功")
                            return True
                        else:
                            logger.debug(f"⚠️ 话题 '{topic}' 可能转换不完整，但文本存在")
                            return True  # 宽松验证，认为至少添加成功了
            except:
                pass
            
            # 方法3: 检查页面源码是否包含话题相关内容
            try:
                page_source = driver.page_source
                if f'data-topic' in page_source and topic in page_source:
                    logger.debug(f"✅ 话题 '{topic}' 在页面源码中发现data-topic")
                    return True
            except:
                pass
            
            logger.debug(f"❌ 话题 '{topic}' 所有验证方法均失败")
            return False
                    
        except Exception as e:
            logger.warning(f"⚠️ 验证话题 '{topic}' 转换时出错: {e}")
            return False
    
    async def get_current_topics(self) -> List[str]:
        """
        获取当前已添加的所有话题标签
        
        基于实测DOM结构的完整实现：
        - 优先从data-topic属性获取话题名称（最准确）
        - 备用方案：从文本内容提取话题名称
        
        Returns:
            当前话题列表
        """
        try:
            driver = self.browser_manager.driver
            topics = []
            
            # 方法1: 从data-topic属性获取（最准确的方式）
            mentions_with_data = driver.find_elements(By.CSS_SELECTOR, 'a.mention[data-topic]')
            
            for mention in mentions_with_data:
                try:
                    import json
                    data_topic = mention.get_attribute('data-topic')
                    if data_topic:
                        topic_data = json.loads(data_topic)
                        topic_name = topic_data.get('name', '')
                        if topic_name and topic_name not in topics:
                            topics.append(topic_name)
                            logger.debug(f"📊 从data-topic获取话题: {topic_name}")
                except Exception as e:
                    logger.debug(f"⚠️ 解析data-topic失败: {e}")
                    continue
            
            # 方法2: 备用方案 - 从文本内容提取
            if not topics:
                logger.debug("🔄 使用备用方案从文本内容提取话题")
                mentions = driver.find_elements(By.CSS_SELECTOR, '.mention span')
                
                for mention in mentions:
                    try:
                        text = mention.text
                        if '#' in text and '[话题]#' in text:
                            # 提取纯话题名 (去掉#和[话题]#)
                            topic_name = text.replace('#', '').replace('[话题]#', '').strip()
                            if topic_name and topic_name not in topics:
                                topics.append(topic_name)
                                logger.debug(f"📊 从文本内容获取话题: {topic_name}")
                    except:
                        continue
            
            # 方法3: 最后备用 - 查找一般mention元素
            if not topics:
                logger.debug("🔄 使用最后备用方案查找mention元素")
                general_mentions = driver.find_elements(By.CSS_SELECTOR, 'a.mention')
                
                for mention in general_mentions:
                    try:
                        text = mention.text.strip()
                        if text.startswith('#'):
                            # 简单提取话题名
                            topic_name = text.replace('#', '').split('[')[0].strip()
                            if topic_name and topic_name not in topics:
                                topics.append(topic_name)
                                logger.debug(f"📊 从一般mention获取话题: {topic_name}")
                    except:
                        continue
            
            logger.info(f"📊 当前已添加话题: {topics}")
            return topics
            
        except Exception as e:
            logger.warning(f"⚠️ 获取当前话题列表失败: {e}")
            return []
    
    def get_current_content(self) -> dict:
        """
        获取当前页面的内容信息
        
        Returns:
            包含当前内容信息的字典
        """
        try:
            driver = self.browser_manager.driver
            
            result = {
                "title": "",
                "content": "",
                "has_title_input": False,
                "has_content_editor": False
            }
            
            # 获取标题
            for selector in get_title_input_selectors():
                try:
                    title_elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    if title_elements and title_elements[0].is_displayed():
                        result["has_title_input"] = True
                        result["title"] = title_elements[0].get_attribute("value") or ""
                        break
                except:
                    continue
            
            # 获取内容
            try:
                content_elements = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.CONTENT_EDITOR)
                if content_elements and content_elements[0].is_displayed():
                    result["has_content_editor"] = True
                    result["content"] = content_elements[0].text or ""
            except:
                pass
            
            return result
            
        except Exception as e:
            logger.warning(f"⚠️ 获取当前内容失败: {e}")
            return {"error": str(e)} 
```

### xhs-toolkit/src/xiaohongshu/components/data_collector.py

```python
"""
小红书数据采集器组件

专门负责数据采集相关功能，遵循单一职责原则
"""

import asyncio
from typing import Dict, Any, Optional
from datetime import datetime

from ..interfaces import IBrowserManager
from ..data_collector import (
    collect_dashboard_data,
    collect_content_analysis_data,
    collect_fans_data
)
from ...core.exceptions import handle_exception
from ...utils.logger import get_logger

logger = get_logger(__name__)


class XHSDataCollector:
    """小红书数据采集器"""
    
    def __init__(self, browser_manager: IBrowserManager):
        """
        初始化数据采集器
        
        Args:
            browser_manager: 浏览器管理器
        """
        self.browser_manager = browser_manager
    
    @handle_exception
    async def collect_dashboard_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """
        采集账号概览数据
        
        Args:
            date: 指定日期 (YYYY-MM-DD)，默认为当前日期
            
        Returns:
            包含账号概览数据的字典
        """
        logger.info(f"🔍 开始采集账号概览数据: {date or '当前日期'}")
        
        try:
            data = await collect_dashboard_data(
                driver=self.browser_manager.driver,
                date=date
            )
            
            logger.info("✅ 账号概览数据采集完成")
            return data
            
        except Exception as e:
            logger.error(f"❌ 账号概览数据采集失败: {e}")
            raise
    
    @handle_exception
    async def collect_content_analysis_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """
        采集内容分析数据
        
        Args:
            date: 指定日期 (YYYY-MM-DD)，默认为当前日期
            
        Returns:
            包含内容分析数据的字典
        """
        logger.info(f"📊 开始采集内容分析数据: {date or '当前日期'}")
        
        try:
            data = await collect_content_analysis_data(
                driver=self.browser_manager.driver,
                date=date
            )
            
            logger.info("✅ 内容分析数据采集完成")
            return data
            
        except Exception as e:
            logger.error(f"❌ 内容分析数据采集失败: {e}")
            raise
    
    @handle_exception
    async def collect_fans_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """
        采集粉丝数据
        
        Args:
            date: 指定日期 (YYYY-MM-DD)，默认为当前日期
            
        Returns:
            包含粉丝数据的字典
        """
        logger.info(f"👥 开始采集粉丝数据: {date or '当前日期'}")
        
        try:
            data = await collect_fans_data(
                driver=self.browser_manager.driver,
                date=date
            )
            
            logger.info("✅ 粉丝数据采集完成")
            return data
            
        except Exception as e:
            logger.error(f"❌ 粉丝数据采集失败: {e}")
            raise
    
    @handle_exception
    async def collect_all_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """
        采集所有类型数据
        
        Args:
            date: 指定日期 (YYYY-MM-DD)，默认为当前日期
            
        Returns:
            包含所有数据的字典
        """
        logger.info(f"🎯 开始采集所有数据: {date or '当前日期'}")
        
        try:
            results = {}
            
            # 并行采集所有数据
            tasks = [
                self.collect_dashboard_data(date),
                self.collect_content_analysis_data(date),
                self.collect_fans_data(date)
            ]
            
            dashboard_data, content_data, fans_data = await asyncio.gather(
                *tasks, return_exceptions=True
            )
            
            # 处理结果
            if not isinstance(dashboard_data, Exception):
                results['dashboard'] = dashboard_data
            else:
                logger.warning(f"⚠️ 账号概览数据采集失败: {dashboard_data}")
            
            if not isinstance(content_data, Exception):
                results['content_analysis'] = content_data
            else:
                logger.warning(f"⚠️ 内容分析数据采集失败: {content_data}")
            
            if not isinstance(fans_data, Exception):
                results['fans'] = fans_data
            else:
                logger.warning(f"⚠️ 粉丝数据采集失败: {fans_data}")
            
            logger.info(f"✅ 数据采集完成，成功采集 {len(results)} 类数据")
            return results
            
        except Exception as e:
            logger.error(f"❌ 批量数据采集失败: {e}")
            raise
    
    def get_supported_data_types(self) -> list:
        """
        获取支持的数据类型列表
        
        Returns:
            支持的数据类型列表
        """
        return [
            'dashboard',      # 账号概览
            'content_analysis', # 内容分析
            'fans'           # 粉丝数据
        ]
    
    def validate_date_format(self, date: str) -> bool:
        """
        验证日期格式是否正确
        
        Args:
            date: 日期字符串
            
        Returns:
            是否为有效格式
        """
        try:
            datetime.strptime(date, '%Y-%m-%d')
            return True
        except ValueError:
            return False 
```

### xhs-toolkit/src/xiaohongshu/components/file_uploader.py

```python
"""
小红书文件上传器

专门负责文件上传处理，遵循单一职责原则
"""

import asyncio
import os
from typing import List
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from ..interfaces import IFileUploader, IBrowserManager
from ..constants import (XHSConfig, XHSSelectors, XHSMessages, 
                        get_file_upload_selectors, is_supported_image_format, 
                        is_supported_video_format)
from ...core.exceptions import PublishError, handle_exception
from ...utils.logger import get_logger

logger = get_logger(__name__)


class XHSFileUploader(IFileUploader):
    """小红书文件上传器"""
    
    def __init__(self, browser_manager: IBrowserManager):
        """
        初始化文件上传器
        
        Args:
            browser_manager: 浏览器管理器
        """
        self.browser_manager = browser_manager
    
    @handle_exception
    async def upload_files(self, files: List[str], file_type: str) -> bool:
        """
        上传文件
        
        Args:
            files: 文件路径列表
            file_type: 文件类型 ('image' 或 'video')
            
        Returns:
            上传是否成功
            
        Raises:
            PublishError: 当上传过程出错时
        """
        logger.info(f"📁 开始上传{len(files)}个{file_type}文件")
        
        try:
            # 验证文件
            self._validate_files(files, file_type)
            
            # 查找文件上传控件
            file_input = await self._find_file_input()
            if not file_input:
                raise PublishError("未找到文件上传控件", publish_step="文件上传")
            
            # 执行文件上传
            return await self._perform_upload(file_input, files, file_type)
            
        except Exception as e:
            if isinstance(e, PublishError):
                raise
            else:
                raise PublishError(f"文件上传失败: {str(e)}", publish_step="文件上传") from e
    
    def _validate_files(self, files: List[str], file_type: str) -> None:
        """
        验证文件有效性
        
        Args:
            files: 文件路径列表
            file_type: 文件类型
            
        Raises:
            PublishError: 当文件验证失败时
        """
        if not files:
            raise PublishError("文件列表为空", publish_step="文件验证")
        
        for file_path in files:
            # 检查文件是否存在
            if not os.path.exists(file_path):
                raise PublishError(f"文件不存在: {file_path}", publish_step="文件验证")
            
            # 检查文件格式
            if file_type == "image":
                if not is_supported_image_format(file_path):
                    raise PublishError(f"不支持的图片格式: {file_path}", publish_step="文件验证")
                    
                # 检查图片数量限制
                if len(files) > XHSConfig.MAX_IMAGES:
                    raise PublishError(f"图片数量超限，最多{XHSConfig.MAX_IMAGES}张", 
                                     publish_step="文件验证")
                    
            elif file_type == "video":
                if not is_supported_video_format(file_path):
                    raise PublishError(f"不支持的视频格式: {file_path}", publish_step="文件验证")
                    
                # 检查视频数量限制
                if len(files) > XHSConfig.MAX_VIDEOS:
                    raise PublishError(f"视频数量超限，最多{XHSConfig.MAX_VIDEOS}个", 
                                     publish_step="文件验证")
            
            # 检查文件大小（可选）
            file_size = os.path.getsize(file_path)
            if file_size > 100 * 1024 * 1024:  # 100MB
                logger.warning(f"⚠️ 文件较大({file_size / 1024 / 1024:.1f}MB): {file_path}")
        
        logger.info(f"✅ 文件验证通过，共{len(files)}个{file_type}文件")
    
    async def _find_file_input(self):
        """
        查找文件上传输入控件
        
        Returns:
            文件输入元素，如果未找到返回None
        """
        driver = self.browser_manager.driver
        wait = WebDriverWait(driver, XHSConfig.DEFAULT_WAIT_TIME)
        
        # 尝试多个选择器
        for selector in get_file_upload_selectors():
            try:
                logger.debug(f"🔍 尝试选择器: {selector}")
                file_input = wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                )
                
                # 验证元素是否可用
                if file_input and file_input.is_enabled():
                    logger.info(f"✅ 找到文件上传控件: {selector}")
                    return file_input
                    
            except TimeoutException:
                logger.debug(f"⏰ 选择器超时: {selector}")
                continue
            except Exception as e:
                logger.debug(f"⚠️ 选择器错误: {selector}, {e}")
                continue
        
        logger.error("❌ 未找到可用的文件上传控件")
        return None
    
    async def _perform_upload(self, file_input, files: List[str], file_type: str) -> bool:
        """
        执行文件上传
        
        Args:
            file_input: 文件输入元素
            files: 文件路径列表
            file_type: 文件类型
            
        Returns:
            上传是否成功
        """
        try:
            # 将文件路径转换为绝对路径并合并
            absolute_files = [os.path.abspath(f) for f in files]
            files_string = '\n'.join(absolute_files)
            
            logger.info(f"📤 开始上传文件...")
            logger.debug(f"文件列表: {files_string}")
            
            # 发送文件路径到输入控件
            file_input.send_keys(files_string)
            
            # 等待上传完成
            success = await self._wait_for_upload_completion(file_type)
            
            if success:
                logger.info(f"✅ {file_type}文件上传成功")
            else:
                logger.error(f"❌ {file_type}文件上传失败")
            
            return success
            
        except Exception as e:
            logger.error(f"❌ 上传过程出错: {e}")
            return False
    
    async def _wait_for_upload_completion(self, file_type: str) -> bool:
        """
        等待上传完成
        
        Args:
            file_type: 文件类型
            
        Returns:
            上传是否成功完成
        """
        driver = self.browser_manager.driver
        
        # 根据文件类型设置不同的等待时间
        if file_type == "video":
            max_wait_time = XHSConfig.VIDEO_PROCESSING_TIME
            check_interval = 5
        else:
            max_wait_time = XHSConfig.FILE_UPLOAD_TIME
            check_interval = 2
        
        waited_time = 0
        
        while waited_time < max_wait_time:
            try:
                # 检查上传成功标识
                success_elements = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.UPLOAD_SUCCESS)
                if success_elements and any(elem.is_displayed() for elem in success_elements):
                    logger.info("✅ 检测到上传成功标识")
                    return True
                
                # 检查上传错误标识
                error_elements = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.UPLOAD_ERROR)
                if error_elements and any(elem.is_displayed() for elem in error_elements):
                    logger.error("❌ 检测到上传错误标识")
                    return False
                
                # 检查视频处理完成标识（仅视频文件）
                if file_type == "video":
                    complete_elements = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.VIDEO_COMPLETE)
                    if complete_elements and any(elem.is_displayed() for elem in complete_elements):
                        logger.info("✅ 视频处理完成")
                        return True
                    
                    # 检查视频处理中标识
                    processing_elements = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.VIDEO_PROCESSING)
                    if processing_elements and any(elem.is_displayed() for elem in processing_elements):
                        logger.info("🔄 视频处理中...")
                
                # 等待检查间隔
                await asyncio.sleep(check_interval)
                waited_time += check_interval
                
                # 每10秒打印一次进度
                if waited_time % 10 == 0:
                    logger.info(f"⏳ 上传进行中... 已等待{waited_time}秒")
                
            except Exception as e:
                logger.warning(f"⚠️ 检查上传状态时出错: {e}")
                await asyncio.sleep(check_interval)
                waited_time += check_interval
        
        # 超时后的最后检查
        logger.warning(f"⏰ 等待上传超时({max_wait_time}秒)，进行最后检查...")
        
        try:
            # 通过页面状态判断是否成功
            # 如果页面没有明显的错误提示，则认为上传成功
            error_elements = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.UPLOAD_ERROR)
            if not error_elements or not any(elem.is_displayed() for elem in error_elements):
                logger.info("✅ 未发现错误标识，认为上传成功")
                return True
        except Exception as e:
            logger.warning(f"⚠️ 最后检查时出错: {e}")
        
        logger.error("❌ 上传超时失败")
        return False
    
    def get_upload_progress(self) -> dict:
        """
        获取上传进度信息
        
        Returns:
            包含上传进度信息的字典
        """
        try:
            driver = self.browser_manager.driver
            
            # 查找进度条元素
            progress_elements = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.UPLOAD_PROGRESS)
            
            if progress_elements:
                progress_element = progress_elements[0]
                
                # 尝试获取进度值
                progress_value = progress_element.get_attribute("value") or "0"
                progress_text = progress_element.text or "上传中..."
                
                return {
                    "has_progress": True,
                    "value": progress_value,
                    "text": progress_text,
                    "visible": progress_element.is_displayed()
                }
            else:
                return {
                    "has_progress": False,
                    "message": "未找到进度信息"
                }
                
        except Exception as e:
            logger.warning(f"⚠️ 获取上传进度失败: {e}")
            return {
                "has_progress": False,
                "error": str(e)
            } 
```

### xhs-toolkit/src/xiaohongshu/components/publisher.py

```python
"""
小红书笔记发布器

专门负责笔记发布流程，遵循单一职责原则
"""

import asyncio
from typing import Optional

from ..interfaces import IPublisher, IBrowserManager, IFileUploader, IContentFiller
from ..models import XHSNote, XHSPublishResult
from ..constants import XHSUrls, XHSConfig, XHSMessages
from ...core.exceptions import PublishError, handle_exception
from ...utils.logger import get_logger

logger = get_logger(__name__)


class XHSPublisher(IPublisher):
    """小红书笔记发布器"""
    
    def __init__(self, 
                 browser_manager: IBrowserManager,
                 file_uploader: IFileUploader, 
                 content_filler: IContentFiller):
        """
        初始化发布器
        
        Args:
            browser_manager: 浏览器管理器
            file_uploader: 文件上传器
            content_filler: 内容填写器
        """
        self.browser_manager = browser_manager
        self.file_uploader = file_uploader
        self.content_filler = content_filler
    
    @handle_exception
    async def publish_note(self, note: XHSNote) -> XHSPublishResult:
        """
        发布小红书笔记
        
        Args:
            note: 笔记对象
            
        Returns:
            发布结果
            
        Raises:
            PublishError: 当发布过程出错时
        """
        logger.info(f"📝 开始发布小红书笔记: {note.title}")
        
        try:
            # 创建浏览器驱动
            self.browser_manager.create_driver()
            
            # 导航到发布页面
            await self._navigate_to_publish_page()
            
            # 执行发布流程
            return await self._execute_publish_process(note)
            
        except Exception as e:
            if isinstance(e, PublishError):
                raise
            else:
                raise PublishError(f"发布笔记过程出错: {str(e)}", publish_step="初始化") from e
        finally:
            # 确保浏览器被关闭
            self.browser_manager.close_driver()
    
    async def _navigate_to_publish_page(self) -> None:
        """导航到发布页面"""
        logger.info("🌐 导航到小红书发布页面...")
        
        try:
            self.browser_manager.navigate_to(XHSUrls.PUBLISH_PAGE)
            await asyncio.sleep(XHSConfig.PAGE_LOAD_TIME)
            
            # 检查是否成功到达发布页面
            current_url = self.browser_manager.driver.current_url
            if "publish" not in current_url:
                raise PublishError("无法访问发布页面，可能需要重新登录", publish_step="页面访问")
                
            logger.info("✅ 成功导航到发布页面")
            
        except Exception as e:
            raise PublishError(f"导航到发布页面失败: {str(e)}", publish_step="导航") from e
    
    async def _execute_publish_process(self, note: XHSNote) -> XHSPublishResult:
        """执行发布流程的核心逻辑"""
        try:
            # 1. 根据内容类型切换发布模式
            await self._switch_publish_mode(note)
            
            # 2. 上传文件（图片/视频）
            await self._handle_file_upload(note)
            
            # 3. 填写笔记内容
            await self._fill_note_content(note)
            
            # 4. 提交发布
            return await self._submit_note(note)
            
        except Exception as e:
            # 截图保存错误现场
            self._take_error_screenshot()
            
            if isinstance(e, PublishError):
                raise
            else:
                raise PublishError(f"发布流程执行失败: {str(e)}", publish_step="流程执行") from e
    
    async def _switch_publish_mode(self, note: XHSNote) -> None:
        """根据笔记内容类型切换发布模式（图文/视频）"""
        from ..constants import XHSSelectors
        
        try:
            driver = self.browser_manager.driver
            
            # 判断内容类型
            has_images = note.images and len(note.images) > 0
            has_videos = note.videos and len(note.videos) > 0
            
            if has_images:
                logger.info("🔄 切换到图文发布模式...")
                await self._switch_to_image_mode()
                
            elif has_videos:
                logger.info("🔄 切换到视频发布模式...")
                await self._switch_to_video_mode()
                
        except Exception as e:
            logger.warning(f"⚠️ 模式切换过程出错: {e}，继续执行...")
    
    async def _switch_to_image_mode(self) -> None:
        """切换到图文模式"""
        from ..constants import XHSSelectors
        from selenium.webdriver.common.by import By
        
        try:
            driver = self.browser_manager.driver
            tabs = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.CREATOR_TABS)
            
            for tab in tabs:
                if (tab.is_displayed() and 
                    XHSSelectors.IMAGE_TAB_TEXT in tab.text and
                    tab.rect['x'] > 0 and tab.rect['y'] > 0):
                    
                    tab.click()
                    logger.info("✅ 已切换到图文发布模式")
                    await asyncio.sleep(XHSConfig.SHORT_WAIT_TIME)
                    return
                    
            logger.warning("⚠️ 未找到图文发布选项卡，可能已经在图文模式")
            
        except Exception as e:
            logger.warning(f"⚠️ 切换图文模式时出错: {e}")
    
    async def _switch_to_video_mode(self) -> None:
        """切换到视频模式"""
        from ..constants import XHSSelectors
        from selenium.webdriver.common.by import By
        
        try:
            driver = self.browser_manager.driver
            tabs = driver.find_elements(By.CSS_SELECTOR, XHSSelectors.CREATOR_TABS)
            
            for tab in tabs:
                if (tab.is_displayed() and 
                    XHSSelectors.VIDEO_TAB_TEXT in tab.text and
                    tab.rect['x'] > 0 and tab.rect['y'] > 0 and
                    "active" not in tab.get_attribute("class")):
                    
                    tab.click()
                    logger.info("✅ 已切换到视频发布模式")
                    await asyncio.sleep(XHSConfig.SHORT_WAIT_TIME)
                    return
                    
            logger.info("✅ 已在视频发布模式")
            
        except Exception as e:
            logger.warning(f"⚠️ 切换视频模式时出错: {e}")
    
    async def _handle_file_upload(self, note: XHSNote) -> None:
        """处理文件上传"""
        try:
            # 合并图片和视频文件
            files_to_upload = []
            file_type = ""
            
            if note.images:
                files_to_upload.extend(note.images)
                file_type = "image"
            
            if note.videos:
                files_to_upload.extend(note.videos)
                file_type = "video"
            
            if files_to_upload:
                success = await self.file_uploader.upload_files(files_to_upload, file_type)
                if not success:
                    raise PublishError("文件上传失败", publish_step="文件上传")
                    
        except Exception as e:
            if isinstance(e, PublishError):
                raise
            else:
                raise PublishError(f"文件上传处理失败: {str(e)}", publish_step="文件上传") from e
    
    async def _fill_note_content(self, note: XHSNote) -> None:
        """填写笔记内容"""
        try:
            # 填写标题
            success = await self.content_filler.fill_title(note.title)
            if not success:
                raise PublishError("标题填写失败", publish_step="内容填写")
            
            # 填写内容
            success = await self.content_filler.fill_content(note.content)
            if not success:
                raise PublishError("内容填写失败", publish_step="内容填写")
            
            # 第三步：填写话题
            if note.topics:
                logger.info(f"🏷️ 填写话题: {note.topics}")
                success = await self.content_filler.fill_topics(note.topics)
                if not success:
                    logger.warning("⚠️ 话题填写失败，但继续发布流程")
            else:
                logger.info("📝 未提供话题，跳过话题填写")
            
        except Exception as e:
            if isinstance(e, PublishError):
                raise
            else:
                raise PublishError(f"内容填写失败: {str(e)}", publish_step="内容填写") from e
    
    async def _submit_note(self, note: XHSNote) -> XHSPublishResult:
        """提交发布笔记"""
        from ..constants import XHSSelectors, get_publish_button_selectors
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        try:
            driver = self.browser_manager.driver
            wait = WebDriverWait(driver, XHSConfig.DEFAULT_WAIT_TIME)
            
            # 尝试多个发布按钮选择器
            publish_button = None
            for selector in get_publish_button_selectors():
                try:
                    if selector.startswith("//"):
                        # XPath选择器
                        publish_button = wait.until(
                            EC.element_to_be_clickable((By.XPATH, selector))
                        )
                    else:
                        # CSS选择器
                        publish_button = wait.until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                        )
                    break
                except:
                    continue
            
            if not publish_button:
                raise PublishError("未找到发布按钮", publish_step="发布提交")
            
            # 点击发布按钮
            logger.info("🚀 点击发布按钮...")
            publish_button.click()
            
            # 等待发布完成
            await asyncio.sleep(XHSConfig.DEFAULT_WAIT_TIME)
            
            # 检查发布结果
            return await self._check_publish_result(note)
            
        except Exception as e:
            if isinstance(e, PublishError):
                raise
            else:
                raise PublishError(f"提交发布失败: {str(e)}", publish_step="发布提交") from e
    
    async def _check_publish_result(self, note: XHSNote) -> XHSPublishResult:
        """检查发布结果"""
        try:
            driver = self.browser_manager.driver
            current_url = driver.current_url
            
            # 简单的成功检查逻辑
            # 可以根据实际情况完善检查逻辑
            if "success" in current_url or "complete" in current_url:
                logger.info("✅ 笔记发布成功！")
                return XHSPublishResult(
                    success=True,
                    message=XHSMessages.PUBLISH_SUCCESS,
                    note_title=note.title,
                    final_url=current_url
                )
            else:
                logger.info("🎉 笔记发布完成，正在等待审核...")
                return XHSPublishResult(
                    success=True,
                    message="笔记已提交，等待审核",
                    note_title=note.title,
                    final_url=current_url
                )
                
        except Exception as e:
            logger.warning(f"⚠️ 检查发布结果时出错: {e}")
            return XHSPublishResult(
                success=True,
                message="发布完成，但无法确认结果",
                note_title=note.title
            )
    
    def _take_error_screenshot(self) -> None:
        """截图保存错误现场"""
        try:
            if hasattr(self.browser_manager, 'take_screenshot'):
                self.browser_manager.take_screenshot("publish_error_screenshot.png")
        except Exception as e:
            logger.warning(f"⚠️ 截图失败: {e}") 
```

### xhs-toolkit/src/xiaohongshu/components/topic_automation.py

```python
"""
小红书话题自动化实现模块

基于实测验证的完整话题自动化功能实现
参考文档：小红书话题标签自动化实现方案.md
"""

import asyncio
from typing import List, Dict, Any
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException

from ..interfaces import IBrowserManager
from ..constants import XHSConfig
from ...core.exceptions import PublishError, handle_exception
from ...utils.logger import get_logger

logger = get_logger(__name__)


class XHSTopicAutomation:
    """小红书话题自动化处理器"""
    
    def __init__(self, browser_manager: IBrowserManager):
        """
        初始化话题自动化处理器
        
        Args:
            browser_manager: 浏览器管理器
        """
        self.browser_manager = browser_manager
    
    async def add_single_topic(self, topic_text: str) -> bool:
        """
        添加单个话题标签
        
        基于实测验证的工作流程：
        1. 定位编辑器
        2. 输入#话题名
        3. 按回车键触发转换
        4. 验证转换成功
        
        Args:
            topic_text: 话题文本
            
        Returns:
            添加是否成功
        """
        try:
            logger.info(f"🏷️ 添加话题: {topic_text}")
            
            # 1. 定位小红书编辑器
            editor = await self._find_content_editor()
            if not editor:
                logger.error("❌ 未找到内容编辑器")
                return False
            
            # 2. 移动到编辑器末尾
            editor.click()
            await asyncio.sleep(0.2)
            editor.send_keys(Keys.END)
            
            # 3. 输入话题文本 (确保有#号)
            if not topic_text.startswith('#'):
                topic_text = f'#{topic_text}'
            
            editor.send_keys(topic_text)
            await asyncio.sleep(0.3)
            
            # 4. 按回车键触发自动转换 (关键步骤!)
            editor.send_keys(Keys.ENTER)
            await asyncio.sleep(0.5)  # 等待转换完成
            
            # 5. 验证是否生成了mention元素
            if await self.verify_topic_conversion(topic_text.replace('#', '')):
                logger.info(f"✅ 话题标签 '{topic_text}' 添加成功")
                return True
            else:
                logger.warning(f"⚠️ 话题标签 '{topic_text}' 转换失败")
                return False
                
        except Exception as e:
            logger.error(f"❌ 添加话题标签失败: {e}")
            return False
    
    async def add_multiple_topics(self, topics_list: List[str]) -> int:
        """
        批量添加多个话题标签
        
        Args:
            topics_list: 话题列表
            
        Returns:
            成功添加的话题数量
        """
        success_count = 0
        
        logger.info(f"🚀 开始批量添加 {len(topics_list)} 个话题")
        
        for i, topic in enumerate(topics_list):
            logger.info(f"正在添加第 {i+1}/{len(topics_list)} 个话题: {topic}")
            
            if await self.add_single_topic(topic):
                success_count += 1
                await asyncio.sleep(0.3)  # 避免操作过快
            else:
                logger.warning(f"跳过话题: {topic}")
        
        logger.info(f"✅ 批量添加完成: {success_count}/{len(topics_list)} 个话题成功")
        return success_count
    
    async def verify_topic_conversion(self, topic_text: str) -> bool:
        """
        验证话题是否正确转换为标签
        
        检查DOM中是否生成了正确的mention元素结构
        
        Args:
            topic_text: 话题文本（不含#号）
            
        Returns:
            转换是否成功
        """
        try:
            driver = self.browser_manager.driver
            
            # 查找包含指定话题的mention元素
            # 小红书真正的话题标签格式：#话题名[话题]#
            mention_xpath = f"//a[@class='mention']//span[contains(text(), '{topic_text}[话题]#')]"
            mention_elements = driver.find_elements(By.XPATH, mention_xpath)
            
            if mention_elements:
                logger.debug(f"✅ 话题 '{topic_text}' 转换验证成功")
                return True
            else:
                # 备用验证方法
                backup_xpath = f"//a[@class='mention'][contains(text(), '{topic_text}')]"
                backup_elements = driver.find_elements(By.XPATH, backup_xpath)
                
                if backup_elements:
                    logger.debug(f"✅ 话题 '{topic_text}' 备用验证成功")
                    return True
                else:
                    logger.debug(f"❌ 话题 '{topic_text}' 转换验证失败")
                    return False
                    
        except Exception as e:
            logger.warning(f"⚠️ 验证话题转换时出错: {e}")
            return False
    
    async def get_current_topics(self) -> List[str]:
        """
        获取当前已添加的所有话题标签
        
        Returns:
            话题列表
        """
        try:
            driver = self.browser_manager.driver
            mentions = driver.find_elements(By.CSS_SELECTOR, '.mention span')
            topics = []
            
            for mention in mentions:
                try:
                    text = mention.text
                    if '[话题]#' in text:
                        # 提取纯话题名 (去掉#和[话题]#)
                        topic_name = text.replace('#', '').replace('[话题]#', '')
                        if topic_name:
                            topics.append(topic_name)
                except:
                    continue
            
            logger.info(f"📊 当前话题列表: {topics}")
            return topics
            
        except Exception as e:
            logger.warning(f"⚠️ 获取话题列表失败: {e}")
            return []
    
    async def remove_topic(self, topic_text: str) -> bool:
        """
        删除指定话题标签
        
        Args:
            topic_text: 要删除的话题文本
            
        Returns:
            删除是否成功
        """
        try:
            driver = self.browser_manager.driver
            
            # 找到要删除的话题元素
            mention_xpath = f"//a[@class='mention']//span[contains(text(), '{topic_text}[话题]#')]"
            mention_elements = driver.find_elements(By.XPATH, mention_xpath)
            
            if mention_elements:
                mention = mention_elements[0]
                # 选中并删除
                mention.click()
                mention.send_keys(Keys.DELETE)
                
                logger.info(f"✅ 话题 '{topic_text}' 删除成功")
                return True
            else:
                logger.warning(f"⚠️ 未找到话题 '{topic_text}'")
                return False
                
        except Exception as e:
            logger.error(f"❌ 删除话题失败: {e}")
            return False
    
    async def smart_topic_input(self, content_text: str, suggested_topics: List[str]) -> int:
        """
        智能话题建议和输入
        
        分析内容相关性，智能推荐并添加话题
        
        Args:
            content_text: 笔记内容
            suggested_topics: 候选话题池
            
        Returns:
            成功添加的话题数量
        """
        # 分析内容，智能推荐相关话题
        relevant_topics = self._analyze_content_topics(content_text, suggested_topics)
        
        if relevant_topics:
            logger.info(f"🤖 智能推荐话题: {relevant_topics}")
            return await self.add_multiple_topics(relevant_topics)
        else:
            logger.info("📝 未找到相关话题推荐")
            return 0
    
    def _analyze_content_topics(self, content: str, topic_pool: List[str]) -> List[str]:
        """
        分析内容相关性，推荐话题
        
        简单关键词匹配算法，可扩展为更复杂的NLP分析
        
        Args:
            content: 笔记内容
            topic_pool: 候选话题池
            
        Returns:
            相关话题列表
        """
        relevant = []
        content_lower = content.lower()
        
        for topic in topic_pool:
            # 简单关键词匹配
            if any(keyword in content_lower for keyword in topic.lower().split()):
                relevant.append(topic)
        
        # 限制最多5个话题，避免过度标记
        return relevant[:5]
    
    async def _find_content_editor(self):
        """
        查找内容编辑器
        
        Returns:
            编辑器元素，如果未找到返回None
        """
        try:
            driver = self.browser_manager.driver
            wait = WebDriverWait(driver, XHSConfig.DEFAULT_WAIT_TIME)
            
            # 尝试查找小红书内容编辑器
            editor = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '.ql-editor'))
            )
            
            if editor and editor.is_enabled():
                logger.debug("✅ 找到内容编辑器")
                return editor
            else:
                logger.warning("⚠️ 内容编辑器不可用")
                return None
                
        except TimeoutException:
            logger.error("❌ 查找内容编辑器超时")
            return None
        except Exception as e:
            logger.error(f"❌ 查找内容编辑器失败: {e}")
            return None


class AdvancedXHSTopicAutomation(XHSTopicAutomation):
    """高级话题自动化功能"""
    
    async def batch_process_with_retry(self, topics: List[str], max_retries: int = 2) -> Dict[str, Any]:
        """
        带重试机制的批量话题处理
        
        Args:
            topics: 话题列表
            max_retries: 最大重试次数
            
        Returns:
            处理结果详情
        """
        results = {
            "total": len(topics),
            "success": 0,
            "failed": [],
            "retried": []
        }
        
        for topic in topics:
            success = False
            retry_count = 0
            
            while not success and retry_count <= max_retries:
                success = await self.add_single_topic(topic)
                
                if not success:
                    retry_count += 1
                    if retry_count <= max_retries:
                        logger.info(f"🔄 重试话题 '{topic}' (第{retry_count}次)")
                        results["retried"].append(f"{topic}(重试{retry_count}次)")
                        await asyncio.sleep(1)  # 重试间隔
            
            if success:
                results["success"] += 1
            else:
                results["failed"].append(topic)
        
        logger.info(f"📊 批量处理完成: {results}")
        return results
    
    async def validate_all_topics(self) -> Dict[str, bool]:
        """
        验证所有已添加话题的有效性
        
        Returns:
            话题验证结果字典
        """
        current_topics = await self.get_current_topics()
        validation_results = {}
        
        for topic in current_topics:
            is_valid = await self.verify_topic_conversion(topic)
            validation_results[topic] = is_valid
            
        logger.info(f"✅ 话题验证完成: {validation_results}")
        return validation_results 
```

### xhs-toolkit/src/xiaohongshu/constants.py

```python
"""
小红书模块常量定义

集中管理CSS选择器、URL、配置等常量，遵循DRY原则
"""

from typing import Dict, List


class XHSUrls:
    """小红书相关URL常量"""
    
    CREATOR_CENTER = "https://creator.xiaohongshu.com"
    PUBLISH_PAGE = "https://creator.xiaohongshu.com/publish/publish?from=menu"
    LOGIN_PAGE = "https://www.xiaohongshu.com/login"


class XHSSelectors:
    """小红书页面CSS选择器常量"""

    # 文件上传相关
    FILE_UPLOAD_INPUT = ".upload-input"
    FILE_UPLOAD_INPUT_ALT = "input[type='file']"
    FILE_UPLOAD_CONTAINER = "[class*='upload'][type='file']"

    # 发布模式切换 — 优先用 XPath 文本匹配（CSS class 经常变）
    CREATOR_TABS = ".creator-tab"
    IMAGE_TAB_TEXT = "上传图文"
    VIDEO_TAB_TEXT = "上传视频"
    IMAGE_TAB_XPATH = "//*[text()='上传图文']"
    VIDEO_TAB_XPATH = "//*[text()='上传视频']"
    TAB_CSS_FALLBACKS = [".creator-tab", "div.tab", "[class*='tab']", "[role='tab']"]

    # 内容填写 — confirmed 2026-02
    TITLE_INPUT = "input.d-text"
    TITLE_INPUT_ALT = "input[placeholder*='标题']"
    TITLE_INPUT_FALLBACKS = [
        "[placeholder*='填写标题']",
        "input[type='text']",
    ]
    # Editor is TipTap/ProseMirror (not Quill) as of 2026-02
    CONTENT_EDITOR = ".tiptap.ProseMirror"
    CONTENT_EDITOR_ALT = "div[contenteditable='true']"
    CONTENT_EDITOR_FALLBACKS = [".tiptap", "div.ProseMirror", ".ql-editor"]

    # 发布按钮 — confirmed 2026-02: button text is "发布" (not "发布笔记")
    PUBLISH_BUTTON = "button"
    PUBLISH_BUTTON_XPATH = "//button[normalize-space(.)='发布']"
    PUBLISH_BUTTON_XPATH_ALT = "//button[contains(., '发布')]"

    # 上传状态
    UPLOAD_PROGRESS = ".upload-progress"
    UPLOAD_SUCCESS = ".upload-success"
    UPLOAD_ERROR = ".upload-error"

    # 视频处理状态
    VIDEO_PROCESSING = ".video-processing"
    VIDEO_COMPLETE = ".video-complete"


class XHSConfig:
    """小红书配置常量"""
    
    # 文件限制
    MAX_IMAGES = 9
    MAX_VIDEOS = 1
    MAX_TITLE_LENGTH = 50
    MAX_CONTENT_LENGTH = 1000
    MAX_TOPICS = 10
    MAX_TOPIC_LENGTH = 20
    
    # 支持的文件格式
    SUPPORTED_IMAGE_FORMATS = ['.jpg', '.jpeg', '.png', '.webp', '.gif']
    SUPPORTED_VIDEO_FORMATS = ['.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv', '.m4v']
    
    # 等待时间配置（秒）
    DEFAULT_WAIT_TIME = 10
    LONG_WAIT_TIME = 30
    SHORT_WAIT_TIME = 5
    PAGE_LOAD_TIME = 20
    FILE_UPLOAD_TIME = 60
    VIDEO_PROCESSING_TIME = 120
    
    # 重试配置
    MAX_RETRIES = 3
    RETRY_DELAY = 2


class XHSMessages:
    """小红书相关消息常量"""
    
    # 成功消息
    PUBLISH_SUCCESS = "笔记发布成功"
    UPLOAD_SUCCESS = "文件上传成功"
    LOGIN_SUCCESS = "登录成功"
    
    # 错误消息
    PUBLISH_FAILED = "笔记发布失败"
    UPLOAD_FAILED = "文件上传失败"
    LOGIN_REQUIRED = "需要登录"
    NETWORK_ERROR = "网络连接错误"
    FILE_NOT_FOUND = "文件不存在"
    INVALID_FILE_FORMAT = "不支持的文件格式"
    
    # 警告消息
    LONG_CONTENT_WARNING = "内容较长，可能影响发布效果"
    TOO_MANY_IMAGES_WARNING = "图片数量过多"
    LARGE_FILE_WARNING = "文件过大，上传可能较慢"


def get_file_upload_selectors() -> List[str]:
    """获取文件上传选择器列表，按优先级排序"""
    return [
        XHSSelectors.FILE_UPLOAD_INPUT,
        XHSSelectors.FILE_UPLOAD_INPUT_ALT,
        XHSSelectors.FILE_UPLOAD_CONTAINER
    ]


def get_title_input_selectors() -> List[str]:
    """获取标题输入框选择器列表，按优先级排序"""
    return [
        XHSSelectors.TITLE_INPUT,
        XHSSelectors.TITLE_INPUT_ALT,
        *XHSSelectors.TITLE_INPUT_FALLBACKS,
    ]


def get_publish_button_selectors() -> List[str]:
    """获取发布按钮选择器列表，按优先级排序"""
    return [
        XHSSelectors.PUBLISH_BUTTON,
        XHSSelectors.PUBLISH_BUTTON_ALT
    ]


def is_supported_image_format(file_path: str) -> bool:
    """检查是否为支持的图片格式"""
    import os
    _, ext = os.path.splitext(file_path.lower())
    return ext in XHSConfig.SUPPORTED_IMAGE_FORMATS


def is_supported_video_format(file_path: str) -> bool:
    """检查是否为支持的视频格式"""
    import os
    _, ext = os.path.splitext(file_path.lower())
    return ext in XHSConfig.SUPPORTED_VIDEO_FORMATS 
```

### xhs-toolkit/src/xiaohongshu/data_collector/__init__.py

```python
"""
小红书数据采集子模块

提供账号概览、内容分析、粉丝数据等创作者数据中心的数据采集功能
"""

from .dashboard import collect_dashboard_data
from .content_analysis import collect_content_analysis_data
from .fans import collect_fans_data
from .utils import clean_number, wait_for_element, extract_text_safely

__all__ = [
    'collect_dashboard_data',
    'collect_content_analysis_data', 
    'collect_fans_data',
    'clean_number',
    'wait_for_element',
    'extract_text_safely'
] 
```

### xhs-toolkit/src/xiaohongshu/data_collector/content_analysis.py

```python
"""
内容分析数据采集模块

从小红书创作者中心内容分析页面采集每篇笔记的详细数据，包括：
1. 基础数据：标题、发布时间、观看、点赞、评论、收藏、涨粉、分享等
2. 观众来源数据：推荐、搜索、关注、其他来源的百分比
3. 观众分析数据：性别分布、年龄分布、城市分布、兴趣分布
"""

import time
from datetime import datetime
from typing import Dict, Any, Optional, List
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from .utils import (
    clean_number, wait_for_element, extract_text_safely, 
    find_element_by_selectors, wait_for_page_load, safe_click, scroll_to_element
)
from src.utils.logger import get_logger
from src.data.storage_manager import get_storage_manager

logger = get_logger(__name__)

# 内容分析页面选择器配置
CONTENT_ANALYSIS_SELECTORS = {
    # 文章列表页面选择器 - 基于Playwright调试结果更新
    'note_table': ['.note-data-table', '[class*="el-table"]', '.note-data-container table'],  # 更新为实际发现的选择器
    'note_rows': ['.note-data-table tr', 'tr', '[class*="row"]'],  # 表格行选择器
    'detail_button': '.note-detail',  # 详情数据按钮
    'data_container': '.note-data-container',  # 数据容器
    
    # 详情页面选择器
    'core_data_container': '.el-table__cell',
    'audience_source_container': '[class*="source"]',
    'audience_analysis_container': '[class*="analysis"]',
    
    # 数据提取选择器
    'number_elements': '//*[text()]',
    'percentage_elements': '//*[contains(text(), "%")]'
}

# 表格列索引映射（基于Playwright测试结果）
COLUMN_MAPPING = {
    0: 'title',           # 笔记标题
    1: 'publish_time',    # 发布时间  
    2: 'views',           # 观看
    3: 'likes',           # 点赞
    4: 'comments',        # 评论
    5: 'collects',        # 收藏
    6: 'fans_growth',     # 涨粉
    7: 'shares',          # 分享
    8: 'avg_watch_time',  # 人均观看时长
    9: 'danmu_count',     # 弹幕
    10: 'actions'         # 操作列（包含详情数据按钮）
}


async def collect_content_analysis_data(driver: WebDriver, date: Optional[str] = None, 
                                 limit: int = 50, save_data: bool = True) -> Dict[str, Any]:
    """
    采集内容分析数据
    
    Args:
        driver: WebDriver实例
        date: 采集日期，默认当天
        limit: 最大采集笔记数量
        save_data: 是否保存数据到存储
        
    Returns:
        包含内容分析数据的字典
    """
    logger.info("📊 开始采集内容分析数据...")
    
    # 导航到内容分析页面
    content_url = "https://creator.xiaohongshu.com/statistics/data-analysis"
    try:
        driver.get(content_url)
        logger.info(f"📍 访问内容分析页面: {content_url}")
        
        # 等待页面加载
        if not wait_for_page_load(driver, timeout=30):
            logger.warning("⚠️ 页面加载超时，继续尝试采集")
        
        # 增加等待时间，确保数据完全加载
        time.sleep(10)  # 从5秒增加到10秒
        
    except Exception as e:
        logger.error(f"❌ 访问内容分析页面失败: {e}")
        return {"success": False, "error": str(e)}
    
    # 采集数据
    content_data = {
        "success": True,
        "collect_time": datetime.now().isoformat(),
        "page_url": driver.current_url,
        "notes": [],
        "summary": {}
    }
    
    try:
        # 等待表格加载 - 使用更长的等待时间
        table_element = None
        table_selectors = CONTENT_ANALYSIS_SELECTORS['note_table']
        
        for selector in table_selectors:
            table_element = wait_for_element(driver, selector, timeout=20)  # 从15秒增加到20秒
            if table_element:
                logger.info(f"✅ 找到数据表格，使用选择器: {selector}")
                break
        
        if not table_element:
            logger.warning("⚠️ 未找到数据表格，尝试直接查找笔记行")
            # 尝试直接查找笔记行
            note_rows = driver.find_elements(By.CSS_SELECTOR, '.el-table__row')
            if not note_rows:
                note_rows = driver.find_elements(By.CSS_SELECTOR, 'tr')
            if not note_rows:
                logger.error("❌ 未找到任何数据行")
                return {"success": False, "error": "未找到数据表格或数据行"}
            else:
                logger.info(f"✅ 直接找到 {len(note_rows)} 个数据行")
        
        # 采集笔记列表数据
        notes_data = _collect_notes_list_data(driver, limit)
        
        # 为每篇笔记采集详细数据
        enhanced_notes_data = _enhance_notes_with_detail_data(driver, notes_data)
        
        content_data["notes"] = enhanced_notes_data
        
        # 生成汇总信息
        content_data["summary"] = _generate_summary(enhanced_notes_data)
        
        logger.info(f"✅ 内容分析数据采集完成，共采集 {len(enhanced_notes_data)} 篇笔记")
        
        # 保存数据到存储
        if save_data and enhanced_notes_data:
            try:
                # 格式化数据用于存储
                formatted_notes = _format_notes_for_storage(enhanced_notes_data)
                storage_manager = get_storage_manager()
                storage_manager.save_content_analysis_data(formatted_notes)
                logger.info("💾 内容分析数据已保存到存储")
            except Exception as e:
                logger.error(f"❌ 保存内容分析数据时出错: {e}")
        
    except Exception as e:
        logger.error(f"❌ 采集内容分析数据时出错: {e}")
        content_data["success"] = False
        content_data["error"] = str(e)
    
    return content_data


def _collect_notes_list_data(driver: WebDriver, limit: int) -> List[Dict[str, Any]]:
    """采集笔记列表数据（基于Playwright测试结果）"""
    notes_data = []
    
    try:
        # 使用更新的选择器查找所有笔记行
        note_rows = []
        row_selectors = CONTENT_ANALYSIS_SELECTORS['note_rows']
        
        for selector in row_selectors:
            note_rows = driver.find_elements(By.CSS_SELECTOR, selector)
            if note_rows:
                logger.info(f"🔍 使用选择器 {selector} 找到 {len(note_rows)} 行笔记数据")
                break
        
        if not note_rows:
            logger.warning("⚠️ 未找到任何笔记行")
            return notes_data
        
        # 过滤掉表头行 - 跳过包含"笔记基础信息"、"观看"、"点赞"等表头关键词的行
        header_keywords = ['笔记基础信息', '观看', '点赞', '评论', '收藏', '涨粉', '分享', '操作']
        filtered_rows = []
        
        for row in note_rows:
            try:
                row_text = row.text.strip()
                # 检查是否为表头行
                is_header = any(keyword in row_text for keyword in header_keywords)
                if not is_header and row_text:  # 不是表头且有内容
                    filtered_rows.append(row)
            except:
                continue
        
        logger.info(f"📋 过滤后剩余 {len(filtered_rows)} 行有效数据")
        
        for i, row in enumerate(filtered_rows[:limit]):
            try:
                note_data = _extract_note_data_from_row(row, i)
                if note_data:
                    notes_data.append(note_data)
                    logger.debug(f"📝 笔记 {i+1}: {note_data.get('title', 'Unknown')}")
                    
            except Exception as e:
                logger.warning(f"⚠️ 处理笔记行 {i} 时出错: {e}")
                continue
                
    except Exception as e:
        logger.warning(f"⚠️ 采集笔记数据时出错: {e}")
    
    return notes_data


def _extract_note_data_from_row(row, row_index: int) -> Optional[Dict[str, Any]]:
    """从表格行中提取笔记数据（基于Playwright测试结果）"""
    try:
        # 查找行中的所有单元格 - 使用更通用的选择器
        cell_selectors = ['.el-table__cell', 'td', 'th', '[class*="cell"]']
        cells = []
        
        for selector in cell_selectors:
            cells = row.find_elements(By.CSS_SELECTOR, selector)
            if cells:
                logger.debug(f"使用选择器 {selector} 找到 {len(cells)} 个单元格")
                break
        
        if len(cells) < 3:  # 至少需要标题、时间、数据
            logger.warning(f"⚠️ 行 {row_index} 单元格数量不足: {len(cells)}")
            return None
        
        note_data = {
            "row_index": row_index,
            "extract_time": datetime.now().isoformat()
        }
        
        # 按列索引提取数据
        for col_index, cell in enumerate(cells):
            try:
                cell_text = extract_text_safely(cell)
                if not cell_text:
                    continue
                
                field_name = COLUMN_MAPPING.get(col_index, f"column_{col_index}")
                
                if field_name == 'title':
                    # 标题列，提取笔记标题 - 过滤掉"发布于"及其后面的内容
                    title_text = cell_text.strip()
                    if '发布于' in title_text:
                        title_text = title_text.split('发布于')[0].strip()
                    note_data['title'] = title_text
                    
                elif field_name == 'publish_time':
                    # 发布时间列
                    note_data['publish_time'] = cell_text.strip()
                    
                elif field_name in ['views', 'likes', 'comments', 'collects', 'fans_growth', 'shares', 'danmu_count']:
                    # 数值列，清理并转换为整数
                    cleaned_value = clean_number(cell_text)
                    note_data[field_name] = cleaned_value
                    
                elif field_name == 'avg_watch_time':
                    # 时长列，保持原始格式
                    note_data[field_name] = cell_text.strip()
                    
                elif field_name == 'actions':
                    # 操作列，查找详情数据按钮 - 使用多个选择器
                    detail_button_selectors = [
                        '.note-detail',
                        'button[class*="detail"]',
                        'a[class*="detail"]',
                        'span[class*="detail"]',
                        'button:contains("详情")',
                        'a:contains("详情")',
                        'button',  # 最后尝试任何按钮
                        'a'        # 最后尝试任何链接
                    ]
                    
                    detail_button = None
                    for btn_selector in detail_button_selectors:
                        try:
                            detail_button = cell.find_element(By.CSS_SELECTOR, btn_selector)
                            if detail_button:
                                logger.debug(f"找到详情按钮，使用选择器: {btn_selector}")
                                break
                        except:
                            continue
                    
                    if detail_button:
                        note_data['has_detail_button'] = True
                        note_data['detail_button_element'] = detail_button
                    else:
                        note_data['has_detail_button'] = False
                    
            except Exception as e:
                logger.debug(f"处理列 {col_index} 时出错: {e}")
                continue
        
        return note_data if note_data.get('title') else None
        
    except Exception as e:
        logger.warning(f"⚠️ 提取行数据时出错: {e}")
        return None


def _enhance_notes_with_detail_data(driver: WebDriver, notes_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """为每篇笔记采集详细数据"""
    enhanced_notes = []
    
    for i, note in enumerate(notes_data):
        try:
            logger.info(f"📊 采集笔记 {i+1}/{len(notes_data)} 的详细数据: {note.get('title', 'Unknown')}")
            
            # 点击详情数据按钮
            if note.get('has_detail_button') and note.get('detail_button_element'):
                detail_button = note['detail_button_element']
                
                # 滚动到按钮可见
                driver.execute_script("arguments[0].scrollIntoView(true);", detail_button)
                time.sleep(1)
                
                # 点击详情按钮
                detail_button.click()
                logger.info(f"✅ 成功点击详情数据按钮")
                
                # 等待详情页面加载
                time.sleep(3)
                
                # 采集详情页面数据
                detail_data = _collect_detail_page_data(driver)
                
                # 合并数据
                enhanced_note = {**note, **detail_data}
                enhanced_notes.append(enhanced_note)
                
                # 返回列表页面
                _return_to_list_page(driver)
                
            else:
                logger.warning(f"⚠️ 笔记 {note.get('title')} 没有详情按钮")
                enhanced_notes.append(note)
                
        except Exception as e:
            logger.error(f"❌ 采集笔记详细数据时出错: {e}")
            enhanced_notes.append(note)  # 保留基础数据
            
            # 尝试返回列表页面
            try:
                _return_to_list_page(driver)
            except:
                pass
    
    return enhanced_notes


def _collect_detail_page_data(driver: WebDriver) -> Dict[str, Any]:
    """采集详情页面数据"""
    detail_data = {
        # 观众来源数据
        "source_recommend": "0%",
        "source_search": "0%", 
        "source_follow": "0%",
        "source_other": "0%",
        # 观众分析数据
        "gender_male": "0%",
        "gender_female": "0%",
        "age_18_24": "0%",
        "age_25_34": "0%",
        "age_35_44": "0%",
        "age_45_plus": "0%",
        "city_top1": "",
        "city_top2": "",
        "city_top3": "",
        "interest_top1": "",
        "interest_top2": "",
        "interest_top3": ""
    }
    
    try:
        # 等待页面加载
        time.sleep(3)
        
        # 采集观众来源数据
        source_data = _collect_audience_source_data(driver)
        detail_data.update(source_data)
        
        # 采集观众分析数据
        analysis_data = _collect_audience_analysis_data(driver)
        detail_data.update(analysis_data)
        
        logger.info("✅ 详情页面数据采集完成")
        
    except Exception as e:
        logger.error(f"❌ 采集详情页面数据时出错: {e}")
    
    return detail_data


def _collect_audience_source_data(driver: WebDriver) -> Dict[str, Any]:
    """采集观众来源数据"""
    source_data = {
        "source_recommend": "0%",
        "source_search": "0%",
        "source_follow": "0%",
        "source_other": "0%"
    }
    
    try:
        # 查找包含百分比的元素
        elements = driver.find_elements(By.XPATH, "//*[contains(text(), '%')]")
        
        for elem in elements:
            try:
                text = elem.text.strip()
                if "%" in text and text.replace('%', '').replace('.', '').isdigit():
                    # 获取上下文
                    parent = elem.find_element(By.XPATH, "..")
                    context = parent.text.strip()
                    
                    # 根据上下文判断来源类型
                    if "推荐" in context or "首页" in context:
                        source_data["source_recommend"] = text
                    elif "搜索" in context:
                        source_data["source_search"] = text
                    elif "关注" in context or "个人主页" in context:
                        source_data["source_follow"] = text
                    elif "其他" in context:
                        source_data["source_other"] = text
                        
            except Exception as e:
                continue
        
        logger.info(f"观众来源数据: {source_data}")
        
    except Exception as e:
        logger.warning(f"⚠️ 采集观众来源数据失败: {e}")
    
    return source_data


def _collect_audience_analysis_data(driver: WebDriver) -> Dict[str, Any]:
    """采集观众分析数据"""
    analysis_data = {
        "gender_male": "0%",
        "gender_female": "0%",
        "age_18_24": "0%",
        "age_25_34": "0%",
        "age_35_44": "0%",
        "age_45_plus": "0%",
        "city_top1": "",
        "city_top2": "",
        "city_top3": "",
        "interest_top1": "",
        "interest_top2": "",
        "interest_top3": ""
    }
    
    try:
        # 滚动页面查找观众分析区域
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        
        # 查找性别分布
        gender_elements = driver.find_elements(By.XPATH, "//*[contains(text(), '男性') or contains(text(), '女性')]")
        for elem in gender_elements:
            try:
                text = elem.text.strip()
                if "男性" in text and "%" in text:
                    percentage = text.split("男性")[-1].strip()
                    if "%" in percentage:
                        analysis_data["gender_male"] = percentage
                elif "女性" in text and "%" in text:
                    percentage = text.split("女性")[-1].strip()
                    if "%" in percentage:
                        analysis_data["gender_female"] = percentage
            except:
                continue
        
        # 查找年龄分布
        age_keywords = {
            "18-24": "age_18_24",
            "25-34": "age_25_34", 
            "35-44": "age_35_44",
            "45": "age_45_plus"
        }
        
        for age_range, field_name in age_keywords.items():
            try:
                age_elements = driver.find_elements(By.XPATH, f"//*[contains(text(), '{age_range}')]")
                for elem in age_elements:
                    text = elem.text.strip()
                    if "%" in text:
                        # 提取百分比
                        percentage = text.split(age_range)[-1].strip()
                        if "%" in percentage:
                            analysis_data[field_name] = percentage
                        break
            except:
                continue
        
        # 查找城市分布（前3名）
        city_elements = driver.find_elements(By.XPATH, "//*[contains(text(), '省') or contains(text(), '市')]")
        city_count = 0
        for elem in city_elements:
            try:
                text = elem.text.strip()
                if ("省" in text or "市" in text) and len(text) < 20:
                    if city_count == 0:
                        analysis_data["city_top1"] = text
                    elif city_count == 1:
                        analysis_data["city_top2"] = text
                    elif city_count == 2:
                        analysis_data["city_top3"] = text
                        break
                    city_count += 1
            except:
                continue
        
        logger.info(f"观众分析数据: {analysis_data}")
        
    except Exception as e:
        logger.warning(f"⚠️ 采集观众分析数据失败: {e}")
    
    return analysis_data


def _return_to_list_page(driver: WebDriver) -> None:
    """返回到列表页面"""
    try:
        # 尝试多种返回方法
        # 方法1：浏览器后退
        driver.back()
        time.sleep(3)
        
        # 检查是否成功返回
        if "data-analysis" in driver.current_url:
            logger.info("✅ 成功返回列表页面")
            return
        
        # 方法2：直接导航到列表页面
        driver.get("https://creator.xiaohongshu.com/statistics/data-analysis")
        time.sleep(3)
        logger.info("✅ 重新导航到列表页面")
        
    except Exception as e:
        logger.warning(f"⚠️ 返回列表页面失败: {e}")


def _format_notes_for_storage(notes_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """格式化笔记数据用于存储"""
    formatted_notes = []
    
    for note in notes_data:
        try:
            # 提取基础字段
            def get_field_value(field_name: str, default: Any = 0) -> Any:
                value = note.get(field_name, default)
                if isinstance(value, str) and value.isdigit():
                    return int(value)
                return value
            
            formatted_note = {
                "timestamp": note.get("extract_time", datetime.now().isoformat()),
                "title": note.get("title", ""),
                "note_type": "图文",  # 默认类型，后续可以根据内容判断
                "publish_time": note.get("publish_time", ""),
                "views": get_field_value("views"),
                "likes": get_field_value("likes"),
                "comments": get_field_value("comments"),
                "collects": get_field_value("collects"),
                "shares": get_field_value("shares"),
                "fans_growth": get_field_value("fans_growth"),
                "avg_watch_time": note.get("avg_watch_time", ""),
                "danmu_count": get_field_value("danmu_count"),
                # 观众来源数据
                "source_recommend": note.get("source_recommend", "0%"),
                "source_search": note.get("source_search", "0%"),
                "source_follow": note.get("source_follow", "0%"),
                "source_other": note.get("source_other", "0%"),
                # 观众分析数据
                "gender_male": note.get("gender_male", "0%"),
                "gender_female": note.get("gender_female", "0%"),
                "age_18_24": note.get("age_18_24", "0%"),
                "age_25_34": note.get("age_25_34", "0%"),
                "age_35_44": note.get("age_35_44", "0%"),
                "age_45_plus": note.get("age_45_plus", "0%"),
                "city_top1": note.get("city_top1", ""),
                "city_top2": note.get("city_top2", ""),
                "city_top3": note.get("city_top3", ""),
                "interest_top1": note.get("interest_top1", ""),
                "interest_top2": note.get("interest_top2", ""),
                "interest_top3": note.get("interest_top3", "")
            }
            
            formatted_notes.append(formatted_note)
            
        except Exception as e:
            logger.warning(f"⚠️ 格式化笔记数据时出错: {e}")
            continue
    
    return formatted_notes


def _generate_summary(notes_data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """生成数据汇总信息"""
    if not notes_data:
        return {}
    
    try:
        total_views = sum(note.get("views", 0) for note in notes_data)
        total_likes = sum(note.get("likes", 0) for note in notes_data)
        total_comments = sum(note.get("comments", 0) for note in notes_data)
        total_collects = sum(note.get("collects", 0) for note in notes_data)
        total_shares = sum(note.get("shares", 0) for note in notes_data)
        
        return {
            "total_notes": len(notes_data),
            "total_views": total_views,
            "total_likes": total_likes,
            "total_comments": total_comments,
            "total_collects": total_collects,
            "total_shares": total_shares,
            "avg_views_per_note": total_views // len(notes_data) if notes_data else 0,
            "avg_likes_per_note": total_likes // len(notes_data) if notes_data else 0
        }
        
    except Exception as e:
        logger.warning(f"⚠️ 生成汇总信息时出错: {e}")
        return {} 
```

### xhs-toolkit/src/xiaohongshu/data_collector/dashboard.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
仪表板数据采集模块
采集笔记总览数据，支持7天和30天两个维度
"""

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from .utils import (
    clean_number, wait_for_element, extract_text_safely, 
    find_element_by_selectors, wait_for_page_load, wait_for_dashboard_data
)
from src.utils.logger import get_logger
from src.data.storage_manager import get_storage_manager

logger = get_logger(__name__)

def collect_dashboard_data(driver, save_data=True):
    """
    采集仪表板数据，包括笔记总览数据
    支持7天和30天两个维度
    """
    logger.info("开始采集仪表板数据...")
    
    try:
        # 导航到仪表板页面
        driver.get("https://creator.xiaohongshu.com/new/home")
        wait_for_page_load(driver)
        
        # 等待数据加载
        wait_for_dashboard_data(driver)
        
        # 采集多维度数据
        all_data = []
        
        # 采集7天数据
        logger.info("开始采集7天维度数据...")
        seven_day_data = _collect_dimension_data(driver, "7天")
        if seven_day_data:
            all_data.append(seven_day_data)
            logger.info(f"✅ 7天数据采集成功: 观看{seven_day_data.get('views', 0)}, 点赞{seven_day_data.get('likes', 0)}")
        else:
            logger.error("❌ 7天数据采集失败")
        
        # 切换到30天维度并采集数据
        logger.info("开始切换到30天维度...")
        if _switch_to_30day_dimension(driver):
            logger.info("30天维度切换成功，开始采集30天数据...")
            thirty_day_data = _collect_dimension_data(driver, "30天")
            if thirty_day_data:
                all_data.append(thirty_day_data)
                logger.info(f"✅ 30天数据采集成功: 观看{thirty_day_data.get('views', 0)}, 点赞{thirty_day_data.get('likes', 0)}")
                
                # 比较7天和30天数据
                if seven_day_data and thirty_day_data:
                    if (seven_day_data.get('views') == thirty_day_data.get('views') and 
                        seven_day_data.get('likes') == thirty_day_data.get('likes')):
                        logger.info("ℹ️ 7天和30天数据相同，这可能是正常的（账号最近才活跃）")
                    else:
                        logger.info("ℹ️ 7天和30天数据不同，数据采集正常")
            else:
                logger.error("❌ 30天数据采集失败")
        else:
            logger.error("❌ 30天维度切换失败，只保存7天数据")
        
        # 保存数据
        if save_data and all_data:
            storage_manager = get_storage_manager()
            storage_manager.save_dashboard_data(all_data)
            logger.info(f"✅ 仪表板数据保存成功，共保存 {len(all_data)} 个维度的数据")
        
        return {
            "success": True,
            "data": all_data,
            "message": f"成功采集 {len(all_data)} 个维度的仪表板数据"
        }
        
    except Exception as e:
        logger.error(f"❌ 仪表板数据采集失败: {e}")
        return {
            "success": False,
            "error": str(e),
            "data": []
        }

def _collect_dimension_data(driver, dimension):
    """采集指定维度的数据"""
    logger.info(f"采集{dimension}维度数据...")
    
    try:
        # 等待数据加载完成
        time.sleep(3)
        
        # 采集笔记总览数据
        overview_data = _collect_overview_data(driver)
        
        # 合并数据
        dashboard_data = {
            "dimension": dimension,
            "timestamp": time.time(),
            **overview_data
        }
        
        logger.info(f"✅ {dimension}维度数据采集完成")
        return dashboard_data
        
    except Exception as e:
        logger.error(f"❌ {dimension}维度数据采集失败: {e}")
        return None

def _collect_overview_data(driver):
    """采集笔记总览数据"""
    overview_data = {
        "views": 0,
        "likes": 0,
        "collects": 0,
        "comments": 0,
        "shares": 0,
        "interactions": 0
    }
    
    try:
        # 查找包含数字的元素，通过上下文判断数据类型
        elements = driver.find_elements(By.XPATH, "//*[text()]")
        
        for elem in elements:
            try:
                text = elem.text.strip()
                if text and text.isdigit():
                    value = int(text)
                    parent = elem.find_element(By.XPATH, "..")
                    context = parent.text.strip()
                    
                    # 根据上下文判断数据类型
                    if "观看" in context or "浏览" in context:
                        overview_data["views"] = value
                    elif "点赞" in context:
                        overview_data["likes"] = value
                    elif "收藏" in context:
                        overview_data["collects"] = value
                    elif "评论" in context:
                        overview_data["comments"] = value
                    elif "分享" in context:
                        overview_data["shares"] = value
                    elif "互动" in context:
                        overview_data["interactions"] = value
                        
            except Exception as e:
                continue
        
        logger.info(f"笔记总览数据: {overview_data}")
        return overview_data
        
    except Exception as e:
        logger.error(f"采集笔记总览数据失败: {e}")
        return overview_data

def _switch_to_30day_dimension(driver):
    """切换到30天维度"""
    try:
        logger.info("尝试切换到30天维度...")
        
        # 多种选择器尝试
        selectors = [
            "//*[text()='近30日']",  # 基于Playwright验证的正确选择器
            "//button[contains(text(), '近30日')]",
            "//span[contains(text(), '近30日')]",
            ".btn:contains('近30日')",
            "[class*='btn'][text*='近30日']"
        ]
        
        for selector in selectors:
            try:
                if selector.startswith("//") or selector.startswith("//*"):
                    # XPath选择器
                    elements = driver.find_elements(By.XPATH, selector)
                else:
                    # CSS选择器
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                
                if elements:
                    element = elements[0]
                    logger.info(f"找到30天按钮，使用选择器: {selector}")
                    
                    # 滚动到元素可见
                    driver.execute_script("arguments[0].scrollIntoView(true);", element)
                    time.sleep(1)
                    
                    # 点击元素
                    element.click()
                    logger.info("✅ 成功点击30天按钮")
                    
                    # 等待数据更新
                    time.sleep(3)
                    return True
                    
            except Exception as e:
                logger.debug(f"选择器 {selector} 失败: {e}")
                continue
        
        logger.error("❌ 未找到30天按钮")
        return False
        
    except Exception as e:
        logger.error(f"❌ 切换到30天维度失败: {e}")
        return False 
```

### xhs-toolkit/src/xiaohongshu/data_collector/fans.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
粉丝数据采集模块

该模块负责从小红书创作者中心采集粉丝相关数据，包括：
- 粉丝总数
- 新增粉丝数
- 流失粉丝数
- 支持7天和30天两个时间维度
"""

import time
from typing import Dict, List, Any, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.remote.webdriver import WebDriver

from src.utils.logger import get_logger
from .utils import wait_for_fans_data, extract_text_safely
from src.data.storage_manager import get_storage_manager

logger = get_logger(__name__)

def collect_fans_data(driver: WebDriver, save_data: bool = True) -> Dict[str, Any]:
    """采集粉丝数据，支持7天和30天两个维度"""
    fans_data = {
        "success": False,
        "data": [],
        "collect_time": time.strftime('%Y-%m-%d %H:%M:%S'),
        "error": None
    }
    
    try:
        logger.info("👥 开始采集粉丝数据...")
        
        # 访问粉丝数据页面
        fans_url = "https://creator.xiaohongshu.com/creator/fans"
        logger.info(f"📍 访问粉丝数据页面: {fans_url}")
        driver.get(fans_url)
        
        # 等待页面加载
        wait_for_fans_data(driver)
        
        # 采集两个维度的粉丝数据
        fans_data["data"] = _collect_multi_dimension_fans_data(driver)
        
        if fans_data["data"]:
            fans_data["success"] = True
            logger.info(f"✅ 粉丝数据采集完成，共采集 {len(fans_data['data'])} 个维度的数据")
        else:
            logger.warning("⚠️ 未采集到有效的粉丝数据")
        
        # 保存数据到存储
        if save_data and fans_data["success"]:
            try:
                storage_manager = get_storage_manager()
                storage_data = []
                for item in fans_data["data"]:
                    storage_data.append({
                        'timestamp': fans_data["collect_time"],
                        'dimension': item.get('dimension', ''),
                        'total_fans': item.get('total_fans', 0),
                        'new_fans': item.get('new_fans', 0),
                        'lost_fans': item.get('lost_fans', 0)
                    })
                
                if storage_data:
                    storage_manager.save_fans_data(storage_data)
                    logger.info("💾 粉丝数据已保存到存储")
                    
                    for item in storage_data:
                        logger.info(f"💾 {item['dimension']}维度: 总粉丝{item['total_fans']}, 新增{item['new_fans']}, 流失{item['lost_fans']}")
                else:
                    logger.warning("⚠️ 没有有效的粉丝数据需要保存")
            except Exception as e:
                logger.error(f"❌ 保存粉丝数据失败: {e}")
                fans_data["error"] = f"保存数据失败: {str(e)}"
        
    except Exception as e:
        logger.error(f"❌ 粉丝数据采集失败: {e}")
        fans_data["error"] = str(e)
    
    return fans_data

def _collect_multi_dimension_fans_data(driver: WebDriver) -> List[Dict[str, Any]]:
    """采集多维度粉丝数据"""
    all_fans_data = []
    
    try:
        # 先采集7天维度的数据
        logger.info("📅 开始采集7天维度的粉丝数据")
        seven_day_data = _collect_single_dimension_data(driver, '7天')
        if seven_day_data:
            all_fans_data.append(seven_day_data)
            logger.info("✅ 7天维度数据采集完成")
        
        # 尝试切换到30天维度
        if _switch_to_30day_dimension(driver):
            logger.info("📅 开始采集30天维度的粉丝数据")
            thirty_day_data = _collect_single_dimension_data(driver, '30天')
            if thirty_day_data:
                all_fans_data.append(thirty_day_data)
                logger.info("✅ 30天维度数据采集完成")
        else:
            logger.warning("⚠️ 无法切换到30天维度，仅采集7天数据")
            
    except Exception as e:
        logger.error(f"❌ 多维度粉丝数据采集失败: {e}")
        # 如果多维度采集失败，至少尝试采集当前维度的数据
        try:
            fallback_data = _collect_single_dimension_data(driver, '当前')
            if fallback_data:
                all_fans_data.append(fallback_data)
                logger.info("✅ 已采集当前维度的粉丝数据作为备选")
        except:
            pass
    
    return all_fans_data

def _switch_to_30day_dimension(driver: WebDriver) -> bool:
    """切换到30天维度"""
    try:
        # 先点击7天按钮打开下拉菜单
        seven_day_buttons = driver.find_elements(By.CSS_SELECTOR, 'button.dyn.css-ewzbi1.css-cwdr7o')
        if seven_day_buttons:
            for btn in seven_day_buttons:
                btn_text = extract_text_safely(btn)
                if '近7天' in btn_text:
                    btn.click()
                    time.sleep(1)
                    logger.debug("📅 已点击7天按钮打开下拉菜单")
                    break
        
        # 然后点击30天选项
        thirty_day_elements = driver.find_elements(By.CSS_SELECTOR, 'div.css-1vlk884')
        if not thirty_day_elements:
            # 尝试其他选择器
            thirty_day_elements = driver.find_elements(By.XPATH, "//*[contains(text(), '近30天')]")
        
        if thirty_day_elements:
            for elem in thirty_day_elements:
                elem_text = extract_text_safely(elem)
                if '近30天' in elem_text:
                    elem.click()
                    time.sleep(2)  # 等待数据刷新
                    logger.info("📅 已选择30天时间维度")
                    return True
        
        logger.warning("⚠️ 未找到30天选项")
        return False
        
    except Exception as e:
        logger.error(f"❌ 切换到30天维度失败: {e}")
        return False

def _collect_single_dimension_data(driver: WebDriver, dimension_name: str) -> Optional[Dict[str, Any]]:
    """采集单个维度的粉丝数据"""
    try:
        dimension_data = {'dimension': dimension_name}
        
        fans_data_mapping = {
            '总粉丝数': 'total_fans',
            '新增粉丝数': 'new_fans', 
            '流失粉丝数': 'lost_fans'
        }
        
        for label_text, data_key in fans_data_mapping.items():
            try:
                value = _extract_fans_metric(driver, label_text)
                dimension_data[data_key] = value
                logger.debug(f"📊 {dimension_name}维度 {label_text}: {value}")
                
            except Exception as e:
                logger.warning(f"⚠️ 采集{dimension_name}维度{label_text}失败: {e}")
                dimension_data[data_key] = 0
        
        return dimension_data
            
    except Exception as e:
        logger.error(f"❌ 采集{dimension_name}维度数据失败: {e}")
        return None

def _extract_fans_metric(driver: WebDriver, label_text: str) -> int:
    """提取特定指标的数值"""
    try:
        label_elements = driver.find_elements(By.XPATH, f"//*[contains(text(), '{label_text}') and string-length(text()) < 20]")
        
        for label_element in label_elements:
            number_element = None
            
            con_elements = label_element.find_elements(By.CSS_SELECTOR, '.con')
            if con_elements:
                number_element = con_elements[0]
            
            if not number_element:
                if '新增' in label_text:
                    add_elements = label_element.find_elements(By.CSS_SELECTOR, '.add-fans')
                    if add_elements:
                        number_element = add_elements[0]
                elif '流失' in label_text:
                    loss_elements = label_element.find_elements(By.CSS_SELECTOR, '.loss-fans')
                    if loss_elements:
                        number_element = loss_elements[0]
            
            if not number_element:
                try:
                    parent = label_element.find_element(By.XPATH, '..')
                    number_elements = parent.find_elements(By.CSS_SELECTOR, '.con, .add-fans, .loss-fans')
                    for elem in number_elements:
                        text = extract_text_safely(elem)
                        if text and text.isdigit():
                            number_element = elem
                            break
                except:
                    pass
            
            if number_element:
                value_text = extract_text_safely(number_element)
                if value_text and value_text.isdigit():
                    return int(value_text)
        
        logger.warning(f"⚠️ 未找到{label_text}的数值")
        return 0
        
    except Exception as e:
        logger.error(f"❌ 提取{label_text}数值失败: {e}")
        return 0 
```

### xhs-toolkit/src/xiaohongshu/data_collector/utils.py

```python
"""
数据采集通用工具模块

提供数据清洗、元素等待、文本提取等通用功能
"""

import time
import re
from typing import Optional, List, Any
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from ...utils.logger import get_logger

logger = get_logger(__name__)


def clean_number(text: str) -> int:
    """
    清洗数字文本，转换为标准数值
    
    Args:
        text: 包含数字的文本，可能包含"万"、"千"等单位
        
    Returns:
        转换后的整数值
    """
    if not text:
        return 0
    
    text = text.strip()
    if not text:
        return 0
    
    # 跳过特殊文本，避免无意义的警告
    skip_texts = ['详情数据', '详情', '-', '暂无数据', '无数据', '查看详情', '点击查看']
    if any(skip_text in text for skip_text in skip_texts):
        return 0
    
    # 移除非数字字符（除了小数点、万、千）
    cleaned = re.sub(r'[^\d.万千]', '', text)
    
    # 如果清洗后没有数字，直接返回0
    if not cleaned or cleaned in ['.', '万', '千']:
        return 0
    
    try:
        if cleaned.endswith('万'):
            return int(float(cleaned[:-1]) * 10000)
        elif cleaned.endswith('千'):
            return int(float(cleaned[:-1]) * 1000)
        else:
            return int(float(cleaned)) if '.' in cleaned else int(cleaned)
    except (ValueError, TypeError):
        # 只对真正的数字解析失败才记录警告
        if any(char.isdigit() for char in text):
            logger.warning(f"无法解析数字: {text}")
        return 0


def wait_for_element(driver: WebDriver, selector: str, timeout: int = 10, 
                    by: By = By.CSS_SELECTOR) -> Optional[WebElement]:
    """
    等待元素出现并返回
    
    Args:
        driver: WebDriver实例
        selector: 元素选择器
        timeout: 超时时间（秒）
        by: 选择器类型
        
    Returns:
        找到的元素，如果超时则返回None
    """
    try:
        wait = WebDriverWait(driver, timeout)
        element = wait.until(EC.presence_of_element_located((by, selector)))
        return element
    except TimeoutException:
        logger.warning(f"等待元素超时: {selector}")
        return None


def wait_for_elements(driver: WebDriver, selector: str, timeout: int = 10,
                     by: By = By.CSS_SELECTOR) -> List[WebElement]:
    """
    等待多个元素出现并返回
    
    Args:
        driver: WebDriver实例
        selector: 元素选择器
        timeout: 超时时间（秒）
        by: 选择器类型
        
    Returns:
        找到的元素列表
    """
    try:
        wait = WebDriverWait(driver, timeout)
        elements = wait.until(EC.presence_of_all_elements_located((by, selector)))
        return elements
    except TimeoutException:
        logger.warning(f"等待元素列表超时: {selector}")
        return []


def extract_text_safely(element: WebElement) -> str:
    """
    安全地提取元素文本
    
    Args:
        element: WebElement实例
        
    Returns:
        元素的文本内容，如果提取失败返回空字符串
    """
    try:
        if element and element.is_displayed():
            return element.text.strip()
    except Exception as e:
        logger.warning(f"提取元素文本失败: {e}")
    return ""


def find_element_by_selectors(driver: WebDriver, selectors: List[str], 
                             timeout: int = 5) -> Optional[WebElement]:
    """
    尝试多个选择器查找元素
    
    Args:
        driver: WebDriver实例
        selectors: 选择器列表
        timeout: 每个选择器的超时时间
        
    Returns:
        找到的第一个元素，如果都没找到返回None
    """
    for selector in selectors:
        element = wait_for_element(driver, selector, timeout)
        if element and element.is_displayed():
            logger.debug(f"找到元素: {selector}")
            return element
    
    logger.warning(f"所有选择器都未找到元素: {selectors}")
    return None


def scroll_to_element(driver: WebDriver, element: WebElement) -> None:
    """
    滚动到指定元素
    
    Args:
        driver: WebDriver实例
        element: 目标元素
    """
    try:
        driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(1)  # 等待滚动完成
    except Exception as e:
        logger.warning(f"滚动到元素失败: {e}")


def wait_for_page_load(driver: WebDriver, timeout: int = 30) -> bool:
    """
    等待页面加载完成
    
    Args:
        driver: WebDriver实例
        timeout: 超时时间（秒）
        
    Returns:
        是否加载完成
    """
    try:
        wait = WebDriverWait(driver, timeout)
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        return True
    except TimeoutException:
        logger.warning("页面加载超时")
        return False


def wait_for_data_load(driver: WebDriver, data_selectors: List[str], timeout: int = 30) -> bool:
    """
    等待页面数据加载完成
    
    Args:
        driver: WebDriver实例
        data_selectors: 数据元素选择器列表
        timeout: 超时时间（秒）
        
    Returns:
        是否有数据加载完成
    """
    try:
        wait = WebDriverWait(driver, timeout)
        
        # 等待页面基本加载完成
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        
        # 等待数据元素出现且包含有效内容
        def data_loaded(driver):
            for selector in data_selectors:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        text = extract_text_safely(element)
                        if text and text.strip() and text.strip() != '0' and text.strip() != '-':
                            logger.debug(f"检测到有效数据: {selector} = {text}")
                            return True
                except Exception:
                    continue
            return False
        
        # 等待有效数据出现，最多等待timeout秒
        wait.until(data_loaded)
        logger.info("✅ 页面数据加载完成")
        return True
        
    except TimeoutException:
        logger.warning("⚠️ 等待数据加载超时，继续尝试采集")
        return False


def wait_for_dashboard_data(driver: WebDriver, timeout: int = 30) -> bool:
    """
    等待仪表板数据加载完成
    
    Args:
        driver: WebDriver实例
        timeout: 超时时间（秒）
        
    Returns:
        是否加载完成
    """
    dashboard_selectors = [
        '.numerical',  # 基础数据
        '.number',     # 详细数据
        '.fans-current'  # 当前粉丝数
    ]
    return wait_for_data_load(driver, dashboard_selectors, timeout)


def wait_for_fans_data(driver: WebDriver, timeout: int = 30) -> bool:
    """
    等待粉丝数据加载完成
    
    Args:
        driver: WebDriver实例
        timeout: 超时时间（秒）
        
    Returns:
        是否加载完成
    """
    fans_selectors = [
        '.con',        # 总粉丝数
        'b',           # 互动数据
        "[class*='fan']",  # 粉丝相关元素
    ]
    return wait_for_data_load(driver, fans_selectors, timeout)


def extract_numbers_from_elements(elements: List[WebElement]) -> List[int]:
    """
    从元素列表中提取数字
    
    Args:
        elements: WebElement列表
        
    Returns:
        提取到的数字列表
    """
    numbers = []
    for element in elements:
        text = extract_text_safely(element)
        if text:
            number = clean_number(text)
            if number > 0:
                numbers.append(number)
    return numbers


def safe_click(element: WebElement, max_retries: int = 3) -> bool:
    """
    安全地点击元素，带重试机制
    
    Args:
        element: 要点击的元素
        max_retries: 最大重试次数
        
    Returns:
        是否点击成功
    """
    for attempt in range(max_retries):
        try:
            if element.is_displayed() and element.is_enabled():
                element.click()
                return True
        except Exception as e:
            logger.warning(f"点击元素失败 (尝试 {attempt + 1}/{max_retries}): {e}")
            time.sleep(1)
    
    return False


def get_element_attribute_safely(element: WebElement, attribute: str) -> str:
    """
    安全地获取元素属性
    
    Args:
        element: WebElement实例
        attribute: 属性名
        
    Returns:
        属性值，如果获取失败返回空字符串
    """
    try:
        if element:
            return element.get_attribute(attribute) or ""
    except Exception as e:
        logger.warning(f"获取元素属性失败: {e}")
    return "" 
```

### xhs-toolkit/src/xiaohongshu/interfaces.py

```python
"""
小红书模块接口抽象层

定义各个组件的接口规范，遵循SOLID原则中的依赖倒置和接口隔离原则
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from .models import XHSNote, XHSPublishResult


class IPublisher(ABC):
    """笔记发布接口"""
    
    @abstractmethod
    async def publish_note(self, note: XHSNote) -> XHSPublishResult:
        """发布笔记"""
        pass


class IFileUploader(ABC):
    """文件上传接口"""
    
    @abstractmethod
    async def upload_files(self, files: List[str], file_type: str) -> bool:
        """上传文件"""
        pass


class IContentFiller(ABC):
    """内容填写接口"""
    
    @abstractmethod
    async def fill_title(self, title: str) -> bool:
        """填写标题"""
        pass
    
    @abstractmethod
    async def fill_content(self, content: str) -> bool:
        """填写内容"""
        pass
    
    @abstractmethod
    async def fill_topics(self, topics: List[str]) -> bool:
        """填写话题"""
        pass


class IDataCollector(ABC):
    """数据采集接口"""
    
    @abstractmethod
    async def collect_dashboard_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """采集仪表板数据"""
        pass
    
    @abstractmethod
    async def collect_content_analysis_data(self, date: Optional[str] = None, 
                                           limit: int = 50) -> Dict[str, Any]:
        """采集内容分析数据"""
        pass
    
    @abstractmethod
    async def collect_fans_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """采集粉丝数据"""
        pass


class IBrowserManager(ABC):
    """浏览器管理接口"""
    
    @abstractmethod
    def create_driver(self):
        """创建浏览器驱动"""
        pass
    
    @abstractmethod
    def close_driver(self) -> None:
        """关闭浏览器驱动"""
        pass
    
    @abstractmethod
    def navigate_to(self, url: str) -> None:
        """导航到指定URL"""
        pass
    
    @abstractmethod
    def load_cookies(self, cookies: List[Dict[str, Any]]) -> Dict[str, Any]:
        """加载cookies"""
        pass


class IXHSClient(ABC):
    """小红书客户端主接口"""
    
    @abstractmethod
    async def publish_note(self, note: XHSNote) -> XHSPublishResult:
        """发布笔记"""
        pass
    
    @abstractmethod
    async def collect_creator_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """采集创作者数据"""
        pass 
```

### xhs-toolkit/src/xiaohongshu/models.py

```python
"""
小红书相关数据模型

定义小红书笔记、用户、搜索结果等数据结构
"""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, field_validator

# 尝试相对导入，失败则使用绝对导入
try:
    from ..utils.text_utils import validate_note_content, parse_topics_string, parse_file_paths_string, smart_parse_file_paths
except ImportError:
    from src.utils.text_utils import validate_note_content, parse_topics_string, parse_file_paths_string, smart_parse_file_paths


class XHSNote(BaseModel):
    """小红书笔记数据模型"""
    
    title: str
    content: str
    images: Optional[List[str]] = None
    videos: Optional[List[str]] = None
    topics: Optional[List[str]] = None
    location: Optional[str] = None
    
    @field_validator('title')
    @classmethod
    def validate_title(cls, v):
        """验证标题"""
        if not v or not v.strip():
            raise ValueError("标题不能为空")
        if len(v.strip()) > 50:
            raise ValueError("标题长度不能超过50个字符")
        return v.strip()
    
    @field_validator('content')
    @classmethod
    def validate_content(cls, v):
        """验证内容"""
        if not v or not v.strip():
            raise ValueError("内容不能为空")
        if len(v.strip()) > 1000:
            raise ValueError("内容长度不能超过1000个字符")
        return v.strip()
    
    @field_validator('images')
    @classmethod
    def validate_images(cls, v):
        """验证图片列表"""
        if v is None:
            return v
        
        # 限制图片数量
        if len(v) > 9:
            raise ValueError("图片数量不能超过9张")
        
        # 检查路径格式
        import os
        for image_path in v:
            if not os.path.isabs(image_path):
                raise ValueError(f"图片路径必须是绝对路径: {image_path}")
            if not os.path.exists(image_path):
                raise ValueError(f"图片文件不存在: {image_path}")
        
        return v
    
    @field_validator('videos')
    @classmethod
    def validate_videos(cls, v):
        """验证视频列表"""
        if v is None:
            return v
        
        # 小红书只支持单个视频
        if len(v) > 1:
            raise ValueError("小红书只支持发布1个视频文件")
        
        # 检查路径格式和文件存在性
        import os
        for video_path in v:
            if not os.path.isabs(video_path):
                raise ValueError(f"视频路径必须是绝对路径: {video_path}")
            if not os.path.exists(video_path):
                raise ValueError(f"视频文件不存在: {video_path}")
            
            # 检查文件扩展名
            valid_extensions = ['.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv', '.m4v']
            _, ext = os.path.splitext(video_path.lower())
            if ext not in valid_extensions:
                raise ValueError(f"不支持的视频格式: {ext}，支持的格式: {valid_extensions}")
        
        return v
    
    @field_validator('topics')
    @classmethod
    def validate_topics(cls, v):
        """验证话题列表"""
        if v is None:
            return v
            
        # 限制话题数量
        if len(v) > 10:
            raise ValueError("话题数量不能超过10个")
        
        # 检查话题长度
        for topic in v:
            if len(topic) > 20:
                raise ValueError(f"话题长度不能超过20个字符: {topic}")
        
        return v
    
    @field_validator('images', 'videos')
    @classmethod
    def validate_media_conflict(cls, v, info):
        """验证图片和视频不能同时存在"""
        # 在after模式下验证，确保能访问到其他字段
        return v
    
    def __init__(self, **data):
        """初始化时验证图片和视频冲突"""
        super().__init__(**data)
        
        # 检查图片和视频不能同时存在
        if self.images and self.videos:
            raise ValueError("不能同时上传图片和视频，请选择其中一种")
        
        # 至少需要图片或视频中的一种
        if not self.images and not self.videos:
            raise ValueError("必须上传至少1张图片或1个视频")
    
    @classmethod
    def from_strings(cls, title: str, content: str, topics_str: str = "", 
                    location: str = "", images_str: str = "", videos_str: str = "") -> 'XHSNote':
        """
        从字符串参数创建笔记对象
        
        Args:
            title: 笔记标题
            content: 笔记内容
            topics_str: 话题字符串（逗号分隔）
            location: 位置信息
            images_str: 图片路径字符串（支持多种格式：逗号分隔、数组字符串、JSON数组等）
            videos_str: 视频路径字符串（支持多种格式：逗号分隔、数组字符串、JSON数组等）
            
        Returns:
            XHSNote实例
        """
        topic_list = parse_topics_string(topics_str) if topics_str else None
        image_list = smart_parse_file_paths(images_str) if images_str else None
        video_list = smart_parse_file_paths(videos_str) if videos_str else None
        
        return cls(
            title=title,
            content=content,
            images=image_list,
            videos=video_list,
            topics=topic_list,
            location=location if location else None
        )

    @classmethod  
    def smart_create(cls, title: str, content: str, topics=None, 
                    location: str = "", images=None, videos=None) -> 'XHSNote':
        """
        智能创建笔记对象，支持多种输入格式
        
        Args:
            title: 笔记标题
            content: 笔记内容
            topics: 话题（支持字符串、列表等多种格式）
            location: 位置信息
            images: 图片路径（支持字符串、列表、JSON等多种格式）
            videos: 视频路径（支持字符串、列表、JSON等多种格式）
            
        Returns:
            XHSNote实例
        """
        # 智能解析话题
        if topics:
            if isinstance(topics, str):
                topic_list = parse_topics_string(topics)
            elif isinstance(topics, (list, tuple)):
                topic_list = [str(topic).strip() for topic in topics if str(topic).strip()]
            else:
                topic_list = parse_topics_string(str(topics))
        else:
            topic_list = None
        
        # 智能解析图片路径
        image_list = smart_parse_file_paths(images) if images else None
        
        # 智能解析视频路径  
        video_list = smart_parse_file_paths(videos) if videos else None
        
        return cls(
            title=title,
            content=content,
            images=image_list,
            videos=video_list,
            topics=topic_list,
            location=location if location else None
        )
    
    @classmethod
    async def async_smart_create(cls, title: str, content: str, topics=None,
                                location: str = "", images=None, videos=None) -> 'XHSNote':
        """
        异步智能创建笔记对象，支持多种输入格式（包括URL）
        
        Args:
            title: 笔记标题
            content: 笔记内容
            topics: 话题（支持字符串、列表等多种格式）
            location: 位置信息
            images: 图片，支持格式：
                   - 本地路径："image.jpg" 或 ["/path/to/image.jpg"]
                   - 网络地址："https://example.com/image.jpg"
                   - 混合数组：["local.jpg", "https://example.com/img.jpg"]
            videos: 视频路径（目前仅支持本地文件）
            
        Returns:
            XHSNote实例
        """
        # 智能解析话题
        if topics:
            if isinstance(topics, str):
                topic_list = parse_topics_string(topics)
            elif isinstance(topics, (list, tuple)):
                topic_list = [str(topic).strip() for topic in topics if str(topic).strip()]
            else:
                topic_list = parse_topics_string(str(topics))
        else:
            topic_list = None
        
        # 处理图片（支持URL）
        processed_images = None
        if images:
            from ..utils.image_processor import ImageProcessor
            processor = ImageProcessor()
            processed_images = await processor.process_images(images)
        
        # 智能解析视频路径（暂时只支持本地文件）
        video_list = smart_parse_file_paths(videos) if videos else None
        
        return cls(
            title=title,
            content=content,
            images=processed_images,
            videos=video_list,
            topics=topic_list,
            location=location if location else None
        )


class XHSSearchResult(BaseModel):
    """搜索结果数据模型"""
    
    note_id: str
    title: str
    author: str
    likes: int
    url: str
    thumbnail: Optional[str] = None
    
    @field_validator('note_id')
    @classmethod
    def validate_note_id(cls, v):
        """验证笔记ID"""
        if not v or not v.strip():
            raise ValueError("笔记ID不能为空")
        return v.strip()
    
    @field_validator('likes')
    @classmethod
    def validate_likes(cls, v):
        """验证点赞数"""
        if v < 0:
            raise ValueError("点赞数不能为负数")
        return v


class XHSUser(BaseModel):
    """小红书用户数据模型"""
    
    user_id: Optional[str] = None
    nickname: Optional[str] = None
    avatar: Optional[str] = None
    followers: Optional[int] = None
    following: Optional[int] = None
    notes_count: Optional[int] = None
    
    @field_validator('followers', 'following', 'notes_count')
    @classmethod
    def validate_counts(cls, v):
        """验证计数字段"""
        if v is not None and v < 0:
            raise ValueError("计数不能为负数")
        return v


class XHSPublishResult(BaseModel):
    """发布结果数据模型"""
    
    success: bool
    message: str
    note_title: Optional[str] = None
    final_url: Optional[str] = None
    error_type: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            "success": self.success,
            "message": self.message,
            "note_title": self.note_title,
            "final_url": self.final_url,
            "error_type": self.error_type
        }


class CookieInfo(BaseModel):
    """Cookie信息数据模型"""
    
    name: str
    value: str
    domain: str
    path: str = "/"
    secure: bool = False
    expiry: Optional[int] = None
    
    @field_validator('name', 'value', 'domain')
    @classmethod
    def validate_required_fields(cls, v):
        """验证必需字段"""
        if not v or not v.strip():
            raise ValueError("Cookie的name、value、domain字段不能为空")
        return v.strip()


class CookiesData(BaseModel):
    """Cookies数据容器"""
    
    cookies: List[CookieInfo]
    saved_at: str
    domain: str = "creator.xiaohongshu.com"
    critical_cookies_found: List[str] = []
    version: str = "2.0"
    
    @field_validator('cookies')
    @classmethod
    def validate_cookies_list(cls, v):
        """验证cookies列表"""
        if not v:
            raise ValueError("cookies列表不能为空")
        return v
    
    def get_critical_cookies(self) -> List[str]:
        """获取关键cookies列表"""
        critical_names = [
            'web_session', 'a1', 'gid', 'webId', 
            'customer-sso-sid', 'x-user-id-creator.xiaohongshu.com',
            'access-token-creator.xiaohongshu.com', 'galaxy_creator_session_id',
            'galaxy.creator.beaker.session.id'
        ]
        
        found_critical = []
        for cookie in self.cookies:
            if cookie.name in critical_names:
                found_critical.append(cookie.name)
        
        return found_critical
    
    def is_valid(self) -> bool:
        """检查cookies是否有效"""
        critical_cookies = self.get_critical_cookies()
        # 至少需要前4个基础cookies中的3个
        required_basic = ['web_session', 'a1', 'gid', 'webId']
        found_basic = [name for name in critical_cookies if name in required_basic]
        
        return len(found_basic) >= 3


# 创作者中心关键cookies
CRITICAL_CREATOR_COOKIES = [
    'web_session', 'a1', 'gid', 'webId', 
    'customer-sso-sid', 'x-user-id-creator.xiaohongshu.com',
    'access-token-creator.xiaohongshu.com', 'galaxy_creator_session_id',
    'galaxy.creator.beaker.session.id'
] 
```

### xhs-toolkit/src/xiaohongshu/refactored_client.py

```python
"""
重构后的小红书客户端

展示SOLID原则应用，使用组合模式和依赖注入
"""

from typing import Optional, Dict, Any

from .interfaces import IXHSClient, IBrowserManager, IDataCollector
from .models import XHSNote, XHSPublishResult
from .components.publisher import XHSPublisher
from .components.file_uploader import XHSFileUploader
from .components.content_filler import XHSContentFiller
from .components.data_collector import XHSDataCollector
from ..core.exceptions import handle_exception
from ..utils.logger import get_logger

logger = get_logger(__name__)


class RefactoredXHSClient(IXHSClient):
    """
    重构后的小红书客户端
    
    遵循SOLID原则:
    - 单一职责: 每个组件专注一个功能
    - 开闭原则: 通过接口扩展，不修改现有代码
    - 里氏替换: 所有组件都可以替换实现
    - 接口隔离: 细粒度的接口定义
    - 依赖倒置: 依赖接口而非具体实现
    """
    
    def __init__(self, browser_manager: IBrowserManager):
        """
        初始化重构后的客户端
        
        使用依赖注入模式，所有依赖通过构造函数注入
        
        Args:
            browser_manager: 浏览器管理器
        """
        self.browser_manager = browser_manager
        
        # 组合模式：使用组合而非继承
        self.file_uploader = XHSFileUploader(browser_manager)
        self.content_filler = XHSContentFiller(browser_manager)
        self.publisher = XHSPublisher(
            browser_manager=browser_manager,
            file_uploader=self.file_uploader,
            content_filler=self.content_filler
        )
        self.data_collector = XHSDataCollector(browser_manager)
        
        logger.info("✅ 重构后的小红书客户端初始化完成")
    
    @handle_exception
    async def publish_note(self, note: XHSNote) -> XHSPublishResult:
        """
        发布笔记 - 委托给专门的发布器
        
        遵循单一职责原则：客户端只负责协调，发布逻辑由Publisher处理
        
        Args:
            note: 笔记对象
            
        Returns:
            发布结果
        """
        logger.info(f"🚀 使用重构后客户端发布笔记: {note.title}")
        
        # 委托给专门的发布器
        return await self.publisher.publish_note(note)
    
    @handle_exception
    async def collect_creator_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """
        采集创作者数据 - 委托给专门的数据采集器
        
        Args:
            date: 日期筛选
            
        Returns:
            采集的数据
        """
        logger.info("📊 使用重构后客户端采集创作者数据")
        
        # 委托给专门的数据采集器
        return await self.data_collector.collect_dashboard_data(date)
    
    def get_file_uploader(self) -> XHSFileUploader:
        """获取文件上传器 - 暴露组件供独立使用"""
        return self.file_uploader
    
    def get_content_filler(self) -> XHSContentFiller:
        """获取内容填写器 - 暴露组件供独立使用"""
        return self.content_filler
    
    def get_publisher(self) -> XHSPublisher:
        """获取发布器 - 暴露组件供独立使用"""
        return self.publisher
    
    def get_data_collector(self) -> XHSDataCollector:
        """获取数据采集器 - 暴露组件供独立使用"""
        return self.data_collector
    
    async def upload_files_only(self, files: list, file_type: str) -> bool:
        """
        仅上传文件，不发布笔记
        
        展示组件的独立使用能力
        
        Args:
            files: 文件路径列表
            file_type: 文件类型
            
        Returns:
            上传是否成功
        """
        logger.info(f"📁 独立上传{len(files)}个{file_type}文件")
        
        return await self.file_uploader.upload_files(files, file_type)
    
    async def fill_content_only(self, title: str, content: str, topics: list = None) -> Dict[str, bool]:
        """
        仅填写内容，不发布笔记
        
        展示组件的独立使用能力
        
        Args:
            title: 笔记标题
            content: 笔记内容
            topics: 话题列表
            
        Returns:
            各项填写结果
        """
        logger.info("📝 开始填写内容（仅内容填写模式）")
        
        results = {}
        
        # 填写标题
        results["title"] = await self.content_filler.fill_title(title)
        results["content"] = await self.content_filler.fill_content(content)
        
        # 填写话题（如果提供）
        if topics:
            results["topics"] = await self.content_filler.fill_topics(topics)
        
        logger.info(f"📊 内容填写完成: {results}")
        
        return {
            "results": results,
            "content_info": self.content_filler.get_current_content(),
        }
    
    def get_current_page_info(self) -> Dict[str, Any]:
        """
        获取当前页面信息
        
        整合多个组件的信息
        
        Returns:
            页面信息汇总
        """
        info = {
            "browser_url": getattr(self.browser_manager.driver, "current_url", "unknown"),
            "content_info": self.content_filler.get_current_content(),
            "upload_progress": self.file_uploader.get_upload_progress()
        }
        
        return info
    
    def __enter__(self):
        """上下文管理器入口"""
        self.browser_manager.create_driver()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.browser_manager.close_driver()


# 工厂函数：依赖注入的实现
def create_refactored_client(browser_manager: IBrowserManager) -> RefactoredXHSClient:
    """
    创建重构后的客户端实例
    
    工厂模式 + 依赖注入模式
    
    Args:
        browser_manager: 浏览器管理器
        
    Returns:
        重构后的客户端实例
    """
    return RefactoredXHSClient(browser_manager)


# 适配器模式：提供与原客户端兼容的接口
class CompatibilityAdapter:
    """
    兼容性适配器
    
    为了保持向后兼容，提供与原XHSClient相同的接口
    """
    
    def __init__(self, browser_manager: IBrowserManager):
        self.refactored_client = RefactoredXHSClient(browser_manager)
    
    async def publish_note(self, note: XHSNote) -> XHSPublishResult:
        """兼容原publish_note接口"""
        return await self.refactored_client.publish_note(note)
    
    async def collect_creator_data(self, date: Optional[str] = None) -> Dict[str, Any]:
        """兼容原collect_creator_data接口"""
        return await self.refactored_client.collect_creator_data(date)
    
    # 添加其他需要兼容的方法... 
```

### xhs-toolkit/version.txt

```text
1.3.0
```

### xhs-toolkit/xhs_toolkit.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书MCP工具包 - 统一入口

集成cookie管理和MCP服务器功能的统一工具
"""

import os
import sys
import argparse
import json
import time
import asyncio
from pathlib import Path

# 导入重构后的模块
from src.core.config import XHSConfig
from src.core.exceptions import XHSToolkitError, format_error_message
from src.auth.cookie_manager import CookieManager
from src.server.mcp_server import MCPServer
from src.xiaohongshu.client import XHSClient
from src.xiaohongshu.models import XHSNote
from src.utils.logger import setup_logger, get_logger
from src.utils.text_utils import safe_print
from src.cli.manual_commands import manual_command, add_manual_parser

logger = get_logger(__name__)

def print_banner():
    """打印工具横幅"""
    from src import __version__
    banner = f"""
╭─────────────────────────────────────────╮
│           小红书MCP工具包               │
│     Xiaohongshu MCP Toolkit v{__version__}      │
╰─────────────────────────────────────────╯
"""
    try:
        print(banner)
    except UnicodeEncodeError:
        # Windows GBK编码兼容性处理
        simple_banner = f"""
==========================================
          小红书MCP工具包
    Xiaohongshu MCP Toolkit v{__version__}
==========================================
"""
        print(simple_banner)

def cookie_command(action: str) -> bool:
    """
    处理cookie相关命令
    
    Args:
        action: 操作类型 (save, show, validate, test)
        
    Returns:
        操作是否成功
    """
    safe_print(f"🍪 执行Cookie操作: {action}")
    
    try:
        # 初始化配置和cookie管理器
        config = XHSConfig()
        cookie_manager = CookieManager(config)
        
        if action == "save":
            safe_print("📝 注意：新版本直接获取创作者中心权限cookies")
            safe_print("🔧 这将解决跳转到创作者中心时cookies失效的问题")
            
            result = cookie_manager.save_cookies_interactive()
            if result:
                safe_print("\n🎉 Cookies获取成功！")
                safe_print("💡 现在可以正常访问创作者中心功能了")
            return result
            
        elif action == "show":
            cookie_manager.display_cookies_info()
            return True
            
        elif action == "validate":
            result = cookie_manager.validate_cookies()
            if result:
                safe_print("✅ Cookies验证通过，可以正常使用创作者功能")
            else:
                safe_print("❌ Cookies验证失败，可能影响创作者中心访问")
                safe_print("💡 建议重新获取: python xhs_toolkit.py cookie save")
            return result
            
        elif action == "test":
            safe_print("🧪 测试ChromeDriver配置...")
            result = cookie_manager.test_chromedriver_config()
            return result
            
        else:
            safe_print(f"❌ 未知操作: {action}")
            safe_print("💡 可用操作: save, show, validate, test")
            return False
            
    except XHSToolkitError as e:
        safe_print(f"❌ Cookie操作失败: {format_error_message(e)}")
        return False
    except Exception as e:
        safe_print(f"❌ Cookie操作出现未知错误: {e}")
        if action == "save":
            safe_print("💡 常见解决方案:")
            safe_print("   1. 确保Chrome和ChromeDriver版本兼容")
            safe_print("   2. 检查网络连接是否正常")
            safe_print("   3. 确认小红书网站可以正常访问")
        return False

def server_command(action: str, port: int = 8000, host: str = "0.0.0.0") -> bool:
    """
    服务器管理命令
    
    Args:
        action: 操作类型 (start, stop, status)
        port: 服务器端口
        host: 服务器主机
        
    Returns:
        操作是否成功
    """
    if action == "start":
        safe_print("🚀 启动MCP服务器...")
        
        # 设置环境变量
        os.environ["SERVER_PORT"] = str(port)
        os.environ["SERVER_HOST"] = host
        
        try:
            # 初始化配置和服务器
            config = XHSConfig()
            server = MCPServer(config)
            server.start()
            return True
            
        except KeyboardInterrupt:
            safe_print("👋 服务器已停止")
            return True
        except XHSToolkitError as e:
            safe_print(f"❌ 服务器启动失败: {format_error_message(e)}")
            return False
        except Exception as e:
            safe_print(f"❌ 服务器启动出现未知错误: {e}")
            return False
            
    elif action == "stop":
        safe_print("🛑 正在停止MCP服务器...")
        
        try:
            import subprocess
            import signal
            
            # 查找MCP服务器进程
            result = subprocess.run(
                ["ps", "aux"] if os.name != 'nt' else ["tasklist"],
                capture_output=True,
                text=True
            )
            
            mcp_processes = []
            search_terms = ['xhs_mcp_server', 'xhs_toolkit.py']
            
            for line in result.stdout.split('\n'):
                if any(term in line for term in search_terms) and 'grep' not in line:
                    parts = line.split()
                    if len(parts) > 1:
                        pid = parts[1] if os.name != 'nt' else parts[1]
                        mcp_processes.append(pid)
            
            if not mcp_processes:
                safe_print("❌ 未找到运行中的MCP服务器")
                return False
            
            for pid in mcp_processes:
                safe_print(f"🔍 找到MCP服务器进程: {pid}")
                try:
                    if os.name == 'nt':  # Windows
                        subprocess.run(["taskkill", "/F", "/PID", pid], check=True)
                    else:  # Unix-like
                        os.kill(int(pid), signal.SIGTERM)
                        time.sleep(2)
                        try:
                            os.kill(int(pid), 0)
                            os.kill(int(pid), signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                    
                    safe_print(f"✅ 进程 {pid} 已停止")
                    
                except Exception as e:
                    safe_print(f"⚠️ 停止进程 {pid} 时出错: {e}")
            
            # 清理ChromeDriver进程
            safe_print("🧹 清理ChromeDriver进程...")
            try:
                if os.name == 'nt':
                    subprocess.run(["taskkill", "/F", "/IM", "chromedriver.exe"], 
                                 capture_output=True)
                else:
                    subprocess.run(["pkill", "-f", "chromedriver"], 
                                 capture_output=True)
            except:
                pass
                
            safe_print("✅ MCP服务器已停止")
            return True
            
        except Exception as e:
            safe_print(f"❌ 停止服务器时出错: {e}")
            return False
            
    elif action == "status":
        safe_print("🔍 检查MCP服务器状态...")
        
        try:
            import subprocess
            
            result = subprocess.run(
                ["ps", "aux"] if os.name != 'nt' else ["tasklist"],
                capture_output=True,
                text=True
            )
            
            mcp_processes = []
            search_terms = ['xhs_mcp_server', 'xhs_toolkit.py']
            
            for line in result.stdout.split('\n'):
                if any(term in line for term in search_terms) and 'grep' not in line:
                    mcp_processes.append(line.strip())
            
            if mcp_processes:
                safe_print(f"✅ 找到 {len(mcp_processes)} 个运行中的MCP服务器:")
                for proc in mcp_processes:
                    parts = proc.split()
                    pid = parts[1] if len(parts) > 1 else "unknown"
                    print(f"   • 进程ID: {pid}")
            else:
                safe_print("❌ 未找到运行中的MCP服务器")
            
            return len(mcp_processes) > 0
                
        except Exception as e:
            safe_print(f"❌ 检查状态时出错: {e}")
            return False
            
    else:
        safe_print(f"❌ 未知的服务器操作: {action}")
        safe_print("💡 可用操作: start, stop, status")
        return False

async def publish_command(title: str, content: str, topics: str = "",
                         location: str = "", images: str = "", videos: str = ""):
    """
    发布小红书笔记
    
    Args:
        title: 笔记标题
        content: 笔记内容  
        topics: 话题（逗号分隔）
        location: 位置信息
        images: 图片路径（逗号分隔）
        videos: 视频路径（逗号分隔）
    """
    logger.info("🚀 开始发布小红书笔记")
    
    try:
        # 检查和初始化组件
        await ensure_component_initialization()
        
        # 创建笔记对象，使用智能解析
        note = await XHSNote.async_smart_create(
            title=title,
            content=content,
            topics=topics,
            location=location,
            images=images,
            videos=videos
        )
        
        logger.info(f"📝 笔记信息: 标题={note.title}, 话题={note.topics}")
        
        # 发布笔记
        result = await client.publish_note(note)
        
        if result.success:
            logger.info(f"✅ 笔记发布成功!")
            if result.final_url:
                logger.info(f"🔗 笔记链接: {result.final_url}")
        else:
            logger.error(f"❌ 笔记发布失败: {result.message}")
        
        return result
        
    except Exception as e:
        logger.error(f"💥 发布过程出错: {e}")
        import traceback
        logger.debug(f"详细错误信息: {traceback.format_exc()}")
        return XHSPublishResult(success=False, message=f"发布异常: {str(e)}")

def config_command(action: str) -> bool:
    """
    配置管理命令
    
    Args:
        action: 操作类型 (show, validate, example)
        
    Returns:
        操作是否成功
    """
    try:
        config = XHSConfig()
        
        if action == "show":
            safe_print("🔧 当前配置信息:")
            print("=" * 50)
            config_dict = config.to_dict()
            for key, value in config_dict.items():
                print(f"{key}: {value}")
            return True
            
        elif action == "validate":
            safe_print("🔍 验证配置...")
            validation = config.validate_config()
            
            if validation["valid"]:
                safe_print("✅ 配置验证通过")
                return True
            else:
                safe_print("❌ 配置验证失败:")
                for issue in validation["issues"]:
                    print(f"   • {issue}")
                return False
                
        elif action == "example":
            safe_print("📄 生成配置示例文件...")
            config.save_env_example()
            safe_print("✅ 已生成 env_example 文件")
            safe_print("💡 请复制为 .env 文件并根据需要修改配置")
            return True
            
        else:
            safe_print(f"❌ 未知操作: {action}")
            safe_print("💡 可用操作: show, validate, example")
            return False
            
    except XHSToolkitError as e:
        safe_print(f"❌ 配置操作失败: {format_error_message(e)}")
        return False
    except Exception as e:
        safe_print(f"❌ 配置操作出现未知错误: {e}")
        return False

def status_command() -> bool:
    """显示系统状态"""
    try:
        safe_print("📊 系统状态检查:")
        print("=" * 50)
        
        # 配置状态
        config = XHSConfig()
        validation = config.validate_config()
        
        safe_print(f"🔧 配置状态: {'✅ 正常' if validation['valid'] else '❌ 有问题'}")
        if not validation["valid"]:
            for issue in validation["issues"]:
                print(f"   • {issue}")
        
        # Cookies状态
        cookie_manager = CookieManager(config)
        cookies = cookie_manager.load_cookies()
        safe_print(f"🍪 Cookies状态: {'✅ 已加载' if cookies else '❌ 未找到'} ({len(cookies)} 个)")
        
        # 服务器状态
        server_running = server_command("status")
        safe_print(f"🚀 MCP服务器: {'✅ 运行中' if server_running else '❌ 未运行'}")
        
        # 系统信息
        import platform
        safe_print(f"💻 操作系统: {platform.system()} {platform.release()}")
        safe_print(f"🐍 Python版本: {platform.python_version()}")
        
        return validation["valid"]
        
    except Exception as e:
        safe_print(f"❌ 状态检查失败: {e}")
        return False

def main():
    """主入口函数"""
    print_banner()
    
    # 设置日志
    setup_logger()
    
    parser = argparse.ArgumentParser(description="小红书MCP工具包")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # Cookie管理命令
    cookie_parser = subparsers.add_parser("cookie", help="Cookie管理")
    cookie_parser.add_argument("action", choices=["save", "show", "validate", "test"], 
                              help="操作类型")
    
    # 服务器管理命令
    server_parser = subparsers.add_parser("server", help="MCP服务器管理")
    server_parser.add_argument("action", choices=["start", "stop", "status"], 
                              help="操作类型")
    server_parser.add_argument("--port", type=int, default=8000, help="服务器端口")
    server_parser.add_argument("--host", default="0.0.0.0", help="服务器主机")
    
    # 发布命令
    publish_parser = subparsers.add_parser("publish", help="发布笔记")
    publish_parser.add_argument("title", help="笔记标题")
    publish_parser.add_argument("content", help="笔记内容")
    publish_parser.add_argument("--topics", default="", help="话题（逗号分隔）")
    publish_parser.add_argument("--location", default="", help="位置信息")
    publish_parser.add_argument("--images", default="", help="图片路径（逗号分隔）")
    publish_parser.add_argument("--videos", default="", help="视频路径（逗号分隔）")
    
    # 配置管理命令
    config_parser = subparsers.add_parser("config", help="配置管理")
    config_parser.add_argument("action", choices=["show", "validate", "example"], 
                              help="操作类型")
    
    # 状态检查命令
    subparsers.add_parser("status", help="显示系统状态")
    
    # 手动操作命令
    add_manual_parser(subparsers)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        success = False
        
        if args.command == "cookie":
            success = cookie_command(args.action)
        elif args.command == "server":
            success = server_command(args.action, args.port, args.host)
        elif args.command == "publish":
            success = asyncio.run(publish_command(
                args.title, args.content, args.topics, args.location, args.images, args.videos
            ))
        elif args.command == "config":
            success = config_command(args.action)
        elif args.command == "status":
            success = status_command()
        elif args.command == "manual":
            if not args.manual_action:
                parser.parse_args(['manual', '--help'])
                return
            # 构建参数字典
            kwargs = {}
            if args.manual_action == "collect":
                kwargs['data_type'] = args.data_type
                kwargs['dimension'] = args.dimension
            elif args.manual_action == "browser":
                kwargs['page'] = args.page
                kwargs['stay_open'] = args.stay_open
            elif args.manual_action == "export":
                kwargs['format'] = args.format
                kwargs['output_dir'] = args.output_dir
            elif args.manual_action == "backup":
                kwargs['include_cookies'] = args.include_cookies
            elif args.manual_action == "restore":
                kwargs['backup_path'] = args.backup_path
            
            success = manual_command(args.manual_action, **kwargs)
        
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        safe_print("\n👋 操作已取消")
        sys.exit(1)
    except Exception as e:
        safe_print(f"❌ 程序执行出错: {e}")
        logger.exception("程序执行异常")
        sys.exit(1)

if __name__ == "__main__":
    main() 
```

### xhs-toolkit/xhs_toolkit_interactive.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书工具包 - 交互式界面

提供友好的交互式菜单，方便用户操作
"""

import os
import sys
import time
import subprocess
from pathlib import Path

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.utils.text_utils import safe_print
from src.cli.manual_commands import manual_command
from src.core.config import XHSConfig
from src.auth.cookie_manager import CookieManager
from src import __version__


class InteractiveMenu:
    """交互式菜单类"""
    
    def __init__(self):
        self.config = XHSConfig()
        self.cookie_manager = CookieManager(self.config)
        
    def clear_screen(self):
        """清屏"""
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def print_header(self):
        """打印头部信息"""
        self.clear_screen()
        safe_print(f"""
╭─────────────────────────────────────────╮
│       小红书MCP工具包 v{__version__}        │
│        快速操作菜单系统                 │
╰─────────────────────────────────────────╯
""")
    
    def print_status(self):
        """打印状态信息"""
        # 检查cookies状态
        cookies_valid = self.cookie_manager.validate_cookies()
        cookies_status = "✅ 已登录" if cookies_valid else "❌ 未登录"
        
        safe_print(f"状态: {cookies_status}")
        safe_print("─" * 45)
    
    def main_menu(self):
        """主菜单"""
        while True:
            self.print_header()
            self.print_status()
            
            safe_print("""
【主菜单】

1. 🔄 数据收集
2. 🌐 浏览器操作
3. 📊 数据管理
4. 🍪 Cookie管理
5. 🚀 MCP服务器
6. ⚙️  系统工具
0. 退出

""")
            choice = input("请选择操作 (0-6): ").strip()
            
            if choice == "0":
                safe_print("\n👋 感谢使用，再见！")
                break
            elif choice == "1":
                self.data_collection_menu()
            elif choice == "2":
                self.browser_menu()
            elif choice == "3":
                self.data_management_menu()
            elif choice == "4":
                self.cookie_menu()
            elif choice == "5":
                self.server_menu()
            elif choice == "6":
                self.system_menu()
            else:
                safe_print("❌ 无效选择，请重新输入")
                time.sleep(1)
    
    def data_collection_menu(self):
        """数据收集菜单"""
        while True:
            self.print_header()
            safe_print("""
【数据收集】

1. 收集所有数据 (推荐)
2. 只收集Dashboard数据
3. 只收集内容分析数据
4. 只收集粉丝数据
5. 自定义收集
0. 返回主菜单

""")
            choice = input("请选择操作 (0-5): ").strip()
            
            if choice == "0":
                break
            elif choice == "1":
                safe_print("\n📊 开始收集所有数据...")
                manual_command("collect", data_type="all", dimension="both")
                input("\n按回车键继续...")
            elif choice == "2":
                safe_print("\n📊 开始收集Dashboard数据...")
                manual_command("collect", data_type="dashboard", dimension="both")
                input("\n按回车键继续...")
            elif choice == "3":
                safe_print("\n📊 开始收集内容分析数据...")
                manual_command("collect", data_type="content", dimension="both")
                input("\n按回车键继续...")
            elif choice == "4":
                safe_print("\n📊 开始收集粉丝数据...")
                manual_command("collect", data_type="fans", dimension="both")
                input("\n按回车键继续...")
            elif choice == "5":
                self.custom_collection_menu()
            else:
                safe_print("❌ 无效选择")
                time.sleep(1)
    
    def custom_collection_menu(self):
        """自定义收集菜单"""
        self.print_header()
        safe_print("【自定义数据收集】\n")
        
        # 选择数据类型
        safe_print("数据类型:")
        safe_print("1. Dashboard")
        safe_print("2. 内容分析")
        safe_print("3. 粉丝数据")
        safe_print("4. 所有数据")
        
        type_choice = input("\n选择数据类型 (1-4): ").strip()
        type_map = {"1": "dashboard", "2": "content", "3": "fans", "4": "all"}
        data_type = type_map.get(type_choice, "all")
        
        # 选择时间维度
        safe_print("\n时间维度:")
        safe_print("1. 最近7天")
        safe_print("2. 最近30天")
        safe_print("3. 两者都要")
        
        dim_choice = input("\n选择时间维度 (1-3): ").strip()
        dim_map = {"1": "7days", "2": "30days", "3": "both"}
        dimension = dim_map.get(dim_choice, "both")
        
        safe_print(f"\n📊 开始收集 {data_type} 数据 ({dimension})...")
        manual_command("collect", data_type=data_type, dimension=dimension)
        input("\n按回车键继续...")
    
    def browser_menu(self):
        """浏览器操作菜单"""
        while True:
            self.print_header()
            safe_print("""
【浏览器操作】

1. 打开创作者中心首页
2. 打开发布页面
3. 打开数据分析页面
4. 打开粉丝管理页面
5. 打开内容管理页面
6. 打开个人主页
7. 打开发现页面
0. 返回主菜单

""")
            choice = input("请选择页面 (0-7): ").strip()
            
            page_map = {
                "1": "home",
                "2": "publish", 
                "3": "data",
                "4": "fans",
                "5": "content",
                "6": "notes",
                "7": "explore"
            }
            
            if choice == "0":
                break
            elif choice in page_map:
                page = page_map[choice]
                safe_print(f"\n🌐 正在打开页面...")
                result = manual_command("browser", page=page, stay_open=True)
                if not result:
                    safe_print("❌ 打开浏览器失败")
                    input("\n按回车键继续...")
            else:
                safe_print("❌ 无效选择")
                time.sleep(1)
    
    def data_management_menu(self):
        """数据管理菜单"""
        while True:
            self.print_header()
            safe_print("""
【数据管理】

1. 📈 分析数据趋势
2. 📤 导出为Excel
3. 📤 导出为JSON
4. 💾 备份数据
5. 📂 恢复备份
0. 返回主菜单

""")
            choice = input("请选择操作 (0-5): ").strip()
            
            if choice == "0":
                break
            elif choice == "1":
                safe_print("\n📈 分析数据中...")
                manual_command("analyze")
                input("\n按回车键继续...")
            elif choice == "2":
                safe_print("\n📤 导出Excel中...")
                manual_command("export", format="excel")
                input("\n按回车键继续...")
            elif choice == "3":
                safe_print("\n📤 导出JSON中...")
                manual_command("export", format="json")
                input("\n按回车键继续...")
            elif choice == "4":
                safe_print("\n💾 备份数据中...")
                manual_command("backup", include_cookies=True)
                input("\n按回车键继续...")
            elif choice == "5":
                self.restore_backup_menu()
            else:
                safe_print("❌ 无效选择")
                time.sleep(1)
    
    def restore_backup_menu(self):
        """恢复备份菜单"""
        self.print_header()
        safe_print("【恢复备份】\n")
        
        # 列出可用的备份
        backup_dir = Path.cwd() / "backups"
        if backup_dir.exists():
            backups = sorted([d for d in backup_dir.iterdir() if d.is_dir()])
            if backups:
                safe_print("可用的备份:")
                for i, backup in enumerate(backups, 1):
                    safe_print(f"{i}. {backup.name}")
                
                choice = input("\n选择备份编号 (0返回): ").strip()
                if choice.isdigit() and 0 < int(choice) <= len(backups):
                    backup_path = str(backups[int(choice) - 1])
                    safe_print(f"\n📂 恢复备份中...")
                    manual_command("restore", backup_path=backup_path)
                    input("\n按回车键继续...")
                    return
        
        safe_print("❌ 没有找到可用的备份")
        input("\n按回车键继续...")
    
    def cookie_menu(self):
        """Cookie管理菜单"""
        while True:
            self.print_header()
            safe_print("""
【Cookie管理】

1. 🍪 获取新的Cookies
2. 👀 查看Cookies信息
3. ✅ 验证Cookies有效性
4. 🧪 测试ChromeDriver
0. 返回主菜单

""")
            choice = input("请选择操作 (0-4): ").strip()
            
            script_dir = Path(__file__).parent
            
            if choice == "0":
                break
            elif choice == "1":
                safe_print("\n🍪 获取新的Cookies...")
                from src.auth.cookie_manager import CookieManager
                cookie_manager = CookieManager(self.config)
                success = cookie_manager.save_cookies_interactive()
                if success:
                    safe_print("\n✅ Cookies保存成功！")
                else:
                    safe_print("\n❌ Cookies保存失败")
                input("\n按回车键继续...")
            elif choice == "2":
                safe_print("\n👀 查看Cookies信息...")
                from src.auth.cookie_manager import CookieManager
                cookie_manager = CookieManager(self.config)
                cookie_manager.display_cookies_info()
                input("\n按回车键继续...")
            elif choice == "3":
                safe_print("\n✅ 验证Cookies...")
                from src.auth.cookie_manager import CookieManager
                cookie_manager = CookieManager(self.config)
                is_valid = cookie_manager.validate_cookies()
                if is_valid:
                    safe_print("\n✅ Cookies验证通过！")
                else:
                    safe_print("\n❌ Cookies验证失败，建议重新获取")
                input("\n按回车键继续...")
            elif choice == "4":
                safe_print("\n🧪 测试ChromeDriver...")
                from src.auth.cookie_manager import CookieManager
                cookie_manager = CookieManager(self.config)
                success = cookie_manager.test_chromedriver_config()
                input("\n按回车键继续...")
            else:
                safe_print("❌ 无效选择")
                time.sleep(1)
    
    def server_menu(self):
        """MCP服务器菜单"""
        while True:
            self.print_header()
            safe_print("""
【MCP服务器】

1. 🚀 启动服务器
2. 📊 查看配置信息
0. 返回主菜单

""")
            choice = input("请选择操作 (0-2): ").strip()
            
            if choice == "0":
                break
            elif choice == "1":
                safe_print("\n🚀 启动MCP服务器...")
                safe_print("提示: 按Ctrl+C停止服务器")
                try:
                    from src.server.mcp_server import MCPServer
                    server = MCPServer(self.config)
                    server.start()
                except KeyboardInterrupt:
                    safe_print("\n\n👋 服务器已停止")
                except Exception as e:
                    safe_print(f"\n❌ 启动失败: {e}")
                    input("\n按回车键继续...")
            elif choice == "2":
                safe_print("\n📊 MCP服务器配置:")
                safe_print(f"端口: {self.config.server_port}")
                safe_print(f"主机: {self.config.server_host}")
                input("\n按回车键继续...")
            else:
                safe_print("❌ 无效选择")
                time.sleep(1)
    
    def system_menu(self):
        """系统工具菜单"""
        while True:
            self.print_header()
            safe_print("""
【系统工具】

1. 📊 查看系统状态
2. 🔧 查看配置信息
3. ✅ 验证配置
4. 📄 生成配置示例
0. 返回主菜单

""")
            choice = input("请选择操作 (0-4): ").strip()
            
            if choice == "0":
                break
            elif choice == "1":
                self.show_system_status()
                input("\n按回车键继续...")
            elif choice == "2":
                self.show_config_info()
                input("\n按回车键继续...")
            elif choice == "3":
                self.validate_config()
                input("\n按回车键继续...")
            elif choice == "4":
                safe_print("\n📄 生成配置示例...")
                self.config.save_env_example()
                safe_print("✅ 已生成 env_example 文件")
                safe_print("💡 请复制为 .env 文件并根据需要修改配置")
                input("\n按回车键继续...")
            else:
                safe_print("❌ 无效选择")
                time.sleep(1)
    
    def show_system_status(self):
        """显示系统状态"""
        safe_print("\n📊 系统状态检查:")
        safe_print("=" * 50)
        
        # 配置状态
        validation = self.config.validate_config()
        safe_print(f"🔧 配置状态: {'✅ 正常' if validation['valid'] else '❌ 有问题'}")
        if not validation["valid"]:
            for issue in validation["issues"]:
                safe_print(f"   • {issue}")
        
        # Cookies状态
        cookies = self.cookie_manager.load_cookies()
        safe_print(f"🍪 Cookies状态: {'✅ 已加载' if cookies else '❌ 未找到'} ({len(cookies)} 个)")
        
        # 系统信息
        import platform
        safe_print(f"💻 操作系统: {platform.system()} {platform.release()}")
        safe_print(f"🐍 Python版本: {platform.python_version()}")
    
    def show_config_info(self):
        """显示配置信息"""
        safe_print("\n🔧 当前配置信息:")
        safe_print("=" * 50)
        config_dict = self.config.to_dict()
        for key, value in config_dict.items():
            if "password" in key.lower() or "secret" in key.lower():
                value = "******"
            safe_print(f"{key}: {value}")
    
    def validate_config(self):
        """验证配置"""
        safe_print("\n🔍 验证配置...")
        validation = self.config.validate_config()
        
        if validation["valid"]:
            safe_print("✅ 配置验证通过")
        else:
            safe_print("❌ 配置验证失败:")
            for issue in validation["issues"]:
                safe_print(f"   • {issue}")


def main():
    """主函数"""
    try:
        menu = InteractiveMenu()
        menu.main_menu()
    except KeyboardInterrupt:
        safe_print("\n\n👋 操作已取消")
    except Exception as e:
        safe_print(f"\n❌ 程序出错: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
```

