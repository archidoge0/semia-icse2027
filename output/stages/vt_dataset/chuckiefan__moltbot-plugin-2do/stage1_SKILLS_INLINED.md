---
name: moltbot-plugin-2do
description: "Create tasks and send them to 2Do app via email. Use when the user wants to: (1) add, create, or record a task/todo/reminder in any form - e.g. '添加任务', '创建待办', '新建任务', '加个任务', '记录任务', 'add task', 'create todo'; (2) ask to be reminded of something - e.g. '提醒我', '别忘了', '记得', '帮我记一下', 'remind me', 'remember to'; (3) mention something they need to do and want it tracked - e.g. '明天要开会', '周五前交报告', '下午去买菜'; (4) want to add items to a todo list or task manager - e.g. '加到待办', '放到任务列表', '记到清单里'; (5) describe a task with list/tag organization - e.g. '添加到工作列表', '标签是紧急'; (6) mention urgency or importance - e.g. '紧急', '重要', 'urgent', 'important'. Parses natural language (Chinese and English) to extract task title, due date/time, priority, optional list name, and optional tags, then sends a formatted email to the user's configured 2Do inbox."
metadata:
  {"openclaw": {"emoji": "✅", "requires": {"env": ["TWODO_EMAIL", "SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS"], "bins": ["node"]}}}
---

# 2Do Task Email

Create tasks from natural language and send them to 2Do app via email. Supports both Chinese and English input.

## Execution

### Natural language mode (recommended)

Pass the user's raw message. The script parses task title, due date, priority, list, and tags automatically:

```bash
bash {baseDir}/scripts/send-task.sh --raw "USER_MESSAGE_HERE"
```

### Structured mode

When task components are already extracted:

```bash
bash {baseDir}/scripts/send-task.sh --title "TITLE" --list "LIST_NAME" --tags "TAG1,TAG2"
```

## Parameters

| Parameter | Description | Required |
|-----------|-------------|----------|
| `--raw` | Raw natural language input, auto-parsed | Either --raw or --title |
| `--title` | Task title | Either --raw or --title |
| `--list` | Target list name | No |
| `--tags` | Tags, comma-separated | No |

## Natural Language Patterns

### Task prefixes

Chinese: "添加任务：", "创建待办：", "提醒我：", "记录任务：", "新建任务：", "加个任务："

English: "add task:", "create todo:", "remind me to", "remember to"

No-prefix input is also supported — the entire input becomes the task title.

### Date/time extraction

Relative dates: 今天, 明天, 后天, 大后天

Week days: 周一~周日, 下周一~下周日, 星期X

Specific dates: X月X日/号

Time: 上午/下午/晚上 X点 X分/半

Extracted dates are automatically converted to 2Do's `start()` and `due()` format in the email subject for proper task scheduling.

### List and tag assignment

Chinese: "列表是X", "到X列表", "标签是X和Y"

English: ", list X", ", tag X and Y"

### Priority

Chinese: 紧急(high), 重要(medium), 不急(low)

English: urgent(high), important(medium), low priority(low)

## Output

Success: `✅ 任务已发送到 2Do: {task title}`

Failure: error message with non-zero exit code.

## Configuration

Required environment variables:

- `TWODO_EMAIL` - Recipient email address configured in 2Do
- `SMTP_HOST` - SMTP server (e.g. smtp.gmail.com)
- `SMTP_PORT` - SMTP port (587 for STARTTLS, 465 for SSL)
- `SMTP_USER` - SMTP username
- `SMTP_PASS` - SMTP password (app-specific password recommended)

Optional:

- `TITLE_PREFIX` - Email subject prefix for matching 2Do capture rules (e.g. "2Do:")

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [1.0.2] - 2026-02-04

### Fixed

- 修复 2Do 日期格式使用 2 位年份导致在某些 locale 下被错误解析的问题
  - 将 `format2DoDate` 输出格式从 `M-D-YY`（如 `2-5-26`）改为 `M-D-YYYY`（如 `2-5-2026`）
  - 避免 2Do app 将日期误解析为错误的年/月/日

## [1.0.1] - 2026-02-04

### Added

- 任务日期/时间转换为 2Do 的 `start()` 和 `due()` 格式，写入邮件主题
  - 仅日期：`due(M-D-YY)`
  - 含时间：`start(M-D-YY Ham/pm) due(M-D-YY Ham/pm)`
- 新增 `format2DoDate()` 函数，支持 2Do 日期格式输出
- 新增 7 个 `format2DoDate` 单元测试和 5 个 `buildEmailSubject` 日期相关测试

### Changed

- `buildEmailSubject()` 现在会自动在邮件主题中包含 `start()`/`due()` 日期信息
- 之前日期仅记录在邮件正文，现在同时写入主题以便 2Do 正确识别开始/截止时间

## [1.0.0] - 2026-02-04

### Added

- 核心 MVP 功能：自然语言任务解析、邮件发送到 2Do
- 中英文双语支持（中文/英文命令前缀）
- 日期/时间提取（今天/明天/后天/大后天、周X/下周X、X月X日、上午/下午X点）
- 优先级识别（紧急/重要/urgent/important）
- 列表指定（到X列表、列表是X、list X）
- 标签指定（标签是X和Y、tag X and Y）
- 邮件标题前缀配置（TITLE_PREFIX 环境变量）
- AgentSkills 规范的 description 触发机制，支持自然表达触发
- 59 个单元测试覆盖核心功能

### CLAUDE.md

# moltbot-plugin-2do - Moltbot Skill

## 项目概述

这是一个 Moltbot (OpenClaw) 插件项目，允许用户通过任何 Moltbot 支持的消息平台（QQ、企业微信、Slack、iMessage、Telegram、WhatsApp、Discord 等）以自然语言告诉 Moltbot 待办任务，Moltbot 会将任务通过邮件发送至用户配置的 2Do 邮箱，利用 2Do app 的 Email to 2Do 功能自动捕获并添加任务。

## 项目目标

1. **核心功能**：解析用户的自然语言输入，提取任务信息，通过邮件发送到 2Do
2. **开源发布**：发布到 ClawHub 插件市场，并在 GitHub 开源
3. **跨平台支持**：支持所有 Moltbot 支持的消息渠道

---

## 技术背景

### Moltbot (OpenClaw) 简介

Moltbot（现正式名称为 OpenClaw，原名 Clawdbot）是一个开源的自托管个人 AI 助手框架。

**核心特性：**
- 支持多消息平台：WhatsApp、Telegram、Discord、Slack、Signal、iMessage、企业微信等
- 通过 Skills 系统扩展功能
- 遵循 AgentSkills 规范（Anthropic 开发的开放标准）

**官方资源：**
- 官方文档：https://docs.openclaw.ai 或 https://docs.molt.bot
- GitHub：https://github.com/openclaw/openclaw
- 技能市场：https://clawhub.com

### 2Do App Email 功能

2Do 是一款强大的任务管理应用，支持通过 Email to 2Do 插件将邮件自动转换为任务。

**邮件格式规范：**
- **邮件主题** → 任务标题
- **邮件正文** → 任务备注（Notes）
- **指定列表**：在主题末尾添加 `list(列表名)`
- **指定标签**：在主题末尾添加 `tag(标签1, 标签2)`
- **组合使用**：`任务标题 list(工作) tag(紧急, 重要)`

**2Do Email 工作原理：**
1. 用户在 2Do 中配置 IMAP 邮箱账户
2. 2Do 监控该邮箱的 INBOX 文件夹
3. 根据配置的规则（如特定发件人、主题关键词、标记邮件等）捕获邮件
4. 将符合条件的邮件转换为任务

**支持的邮箱类型：**
- Gmail（推荐，支持 OAuth 2.0）
- iCloud
- Outlook/Office 365（仅 IMAP）
- 其他支持 IMAP 的邮箱

---

## 项目架构

### 目录结构

```
2do-task-email/
├── SKILL.md                    # Moltbot Skill 定义文件（必需）
├── README.md                   # 项目说明文档
├── LICENSE                     # 开源许可证
├── src/
│   ├── email-sender.ts         # 邮件发送核心模块
│   ├── task-parser.ts          # 自然语言任务解析器
│   ├── config.ts               # 配置管理
│   └── types.ts                # TypeScript 类型定义
├── scripts/
│   └── send-task.sh            # 发送任务的 shell 脚本（可选）
├── tests/
│   └── task-parser.test.ts     # 单元测试
├── examples/
│   └── usage-examples.md       # 使用示例
└── docs/
    ├── setup-guide.md          # 配置指南
    └── 2do-email-setup.md      # 2Do 邮箱配置指南
```

### SKILL.md 规范

Skill 文件必须遵循 AgentSkills 规范，包含 YAML frontmatter 和 Markdown 说明：

```markdown
---
name: moltbot-plugin-2do
description: 通过自然语言创建任务并发送到 2Do app，支持列表和指定标签
emoji: ✅
version: 1.0.0
author: chuckiefan
homepage: https://github.com/chuckiefan/moltbot-plugin-2do
metadata:
  openclaw:
    requires:
      env:
        - TWODO_EMAIL          # 2Do 配置的邮箱地址
        - SMTP_HOST            # SMTP 服务器地址
        - SMTP_PORT            # SMTP 端口
        - SMTP_USER            # SMTP 用户名
        - SMTP_PASS            # SMTP 密码（或应用专用密码）
      bins: []                 # 不需要额外的 CLI 工具
---

# 2Do Task Email

通过自然语言创建任务并自动发送到你的 2Do app。

## 功能

- 解析自然语言任务描述
- 支持指定任务列表和标签
- 通过邮件发送到 2Do
- 支持所有 Moltbot 消息渠道

## 使用方式

### 基本用法

告诉我: "添加任务：明天下午3点开会"

### 指定列表

告诉我: "添加任务到工作列表：完成项目报告"

### 指定标签

告诉我: "添加任务：买菜，标签是家务和购物"

### 完整示例

告诉我: "添加任务：周五前提交代码审查，列表是工作，标签是紧急和开发"

## 配置

在使用前，请确保已配置以下环境变量：

1. `TWODO_EMAIL` - 你在 2Do 中配置的邮箱地址
2. `SMTP_HOST` - 发送邮件的 SMTP 服务器
3. `SMTP_PORT` - SMTP 端口（通常是 587 或 465）
4. `SMTP_USER` - SMTP 用户名
5. `SMTP_PASS` - SMTP 密码

## 实现细节

当用户请求添加任务时：

1. 解析用户输入，提取任务标题、列表名、标签
2. 构造邮件主题：`{任务标题} list({列表名}) tag({标签1}, {标签2})`
3. 构造邮件正文：包含任务详情和创建时间
4. 通过 SMTP 发送邮件到用户的 2Do 邮箱
5. 确认任务已发送
```

---

## 核心功能实现

### 1. 自然语言解析

解析用户输入，支持以下格式：
- "添加任务：{任务内容}"
- "创建待办：{任务内容}"
- "提醒我：{任务内容}"
- "记录任务：{任务内容}，列表是{列表名}"
- "添加任务：{任务内容}，标签是{标签1}和{标签2}"

**解析结果结构：**
```typescript
interface ParsedTask {
  title: string;          // 任务标题
  list?: string;          // 目标列表名（可选）
  tags?: string[];        // 标签数组（可选）
  notes?: string;         // 备注（可选）
  dueDate?: Date;         // 截止日期（可选，如果能从语义中提取）
}
```

### 2. 邮件构造

根据 2Do 的邮件格式规范构造邮件：

**邮件主题格式：**
```
{任务标题}[ list({列表名})][ tag({标签1}, {标签2}, ...)]
```

**邮件正文格式：**
```
任务详情：{原始用户输入}

创建时间：{ISO 时间戳}
来源：Moltbot 2Do Task Email Skill
```

### 3. 邮件发送

使用 SMTP 协议发送邮件，支持：
- TLS/SSL 加密
- 应用专用密码（推荐用于 Gmail、iCloud 等）
- 错误处理和重试机制

---

## 配置要求

### 用户需要配置的环境变量

在 `~/.openclaw/openclaw.json` 中配置：

```json
{
  "skills": {
    "entries": {
      "2do-task-email": {
        "enabled": true,
        "env": {
          "TWODO_EMAIL": "your-2do-email@example.com",
          "SMTP_HOST": "smtp.gmail.com",
          "SMTP_PORT": "587",
          "SMTP_USER": "your-email@gmail.com",
          "SMTP_PASS": "your-app-specific-password"
        }
      }
    }
  }
}
```

### 2Do App 配置

用户需要在 2Do 中完成以下配置：

1. **启用 Email to 2Do 插件**（iOS/Mac App 内购买）
2. **添加邮箱账户**：
   - 设置 > Email to 2Do > Add Account
   - 选择邮箱类型（Gmail/iCloud/Other）
   - 完成 OAuth 或输入 IMAP 凭据
3. **配置捕获规则**（推荐）：
   - 设置特定发件人规则
   - 或设置特定主题关键词
   - 或使用"捕获所有邮件"模式

---

## 开发计划

### Phase 1: 基础功能 (MVP)

- [ ] 创建项目结构和 SKILL.md
- [ ] 实现基础任务解析（提取任务标题）
- [ ] 实现邮件发送功能
- [ ] 基本错误处理
- [ ] 编写使用文档

### Phase 2: 增强解析

- [ ] 支持列表指定（自然语言）
- [ ] 支持标签指定（自然语言）
- [ ] 支持日期/时间提取（"明天"、"下周一"等）
- [ ] 中英文双语支持

### Phase 3: 高级功能

- [ ] 任务确认交互（发送前预览）
- [ ] 批量任务添加
- [ ] 自定义邮件模板
- [ ] 配置验证和健康检查命令

### Phase 4: 发布

- [ ] 完善 README 和文档
- [ ] 添加 LICENSE（推荐 MIT）
- [ ] 发布到 ClawHub
- [ ] 创建 GitHub 仓库并开源

---

## 技术栈建议

### 核心依赖

- **Node.js >= 18**（Moltbot 要求 Node.js >= 22）
- **TypeScript**（推荐，提供类型安全）
- **nodemailer**：邮件发送
- **date-fns** 或 **dayjs**：日期处理

### 开发依赖

- **vitest** 或 **jest**：单元测试
- **eslint** + **prettier**：代码规范
- **tsup** 或 **esbuild**：打包构建

---

## 安全注意事项

1. **敏感信息处理**：
   - SMTP 密码应使用应用专用密码
   - 环境变量不应写入日志
   - 支持加密存储配置

2. **输入验证**：
   - 验证邮箱地址格式
   - 防止邮件注入攻击
   - 限制任务标题长度

3. **隐私保护**：
   - 不收集用户数据
   - 不与第三方共享任务内容
   - 所有处理在本地完成

---

## 参考资源

### Moltbot/OpenClaw

- [OpenClaw Skills 文档](https://docs.openclaw.ai/tools/skills)
- [ClawHub - 技能市场](https://clawhub.com)
- [awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills)
- [AgentSkills 规范](https://docs.openclaw.ai/tools/skills#format-agentskills--pi-compatible)

### 2Do App

- [2Do 官网](https://www.2doapp.com)
- [Email to 2Do 知识库](https://www.2doapp.com/kb/category/ios/email-to-2do/44/)
- [邮件捕获任务教程](https://www.2doapp.com/kb/article/learn-how-to-capture-emails-as-tasks.html)

### 邮件发送

- [Nodemailer 文档](https://nodemailer.com)
- [Gmail SMTP 设置](https://support.google.com/mail/answer/7126229)
- [Gmail 应用专用密码](https://support.google.com/accounts/answer/185833)

---

## 示例用户交互

### 基本任务

**用户**: 帮我添加一个任务：明天去超市买牛奶

**Moltbot**: ✅ 已创建任务并发送到你的 2Do：
- 任务：明天去超市买牛奶
- 列表：Inbox（默认）

### 指定列表和标签

**用户**: 添加任务到工作列表：周五前完成季度报告，标签是紧急和财务

**Moltbot**: ✅ 已创建任务并发送到你的 2Do：
- 任务：周五前完成季度报告
- 列表：工作
- 标签：紧急, 财务

### 批量任务

**用户**: 帮我添加三个任务到购物列表：买水果、买蔬菜、买零食

**Moltbot**: ✅ 已创建 3 个任务并发送到你的 2Do：
1. 买水果 → 购物列表
2. 买蔬菜 → 购物列表
3. 买零食 → 购物列表

---

## 项目命名建议

- **Skill 名称**: `2do-task-email` 或 `twodo-email-task`
- **显示名称**: 2Do Task Email / 2Do 邮件任务
- **GitHub 仓库**: `moltbot-plugin-2do`

---

## 联系方式

如有问题或建议，请通过以下方式联系：

- GitHub Issues
- Email: [chuckiefan@163.com]

---

*本文档最后更新：2026年2月*

### README.md

# moltbot-plugin-2do

一个 [Moltbot (OpenClaw)](https://docs.openclaw.ai) 插件，通过自然语言创建任务并发送到 [2Do](https://www.2doapp.com) app。

支持所有 Moltbot 消息渠道（QQ、企业微信、Slack、Telegram、WhatsApp、Discord 等），利用 2Do 的 [Email to 2Do](https://www.2doapp.com/kb/category/ios/email-to-2do/44/) 功能自动捕获邮件为任务。

## 功能

- 自然语言意图识别 — 无需固定命令前缀，自然表达即可触发
- 中英文双语解析（中文 + 英文命令前缀）
- 日期/时间提取（明天、下周五、下午3点等）
- 自动设置 2Do 开始时间和截止时间（通过 `start()`/`due()` 格式）
- 优先级识别（紧急/重要/urgent/important）
- 支持指定目标列表和标签
- 支持邮件标题前缀配置（用于精确匹配 2Do 捕获规则）
- 通过 SMTP 邮件发送到 2Do
- 支持所有 Moltbot 消息渠道

## 使用示例

**基本任务：**

> 添加任务：买牛奶

**自然表达（无需固定前缀）：**

> 帮我记一下明天下午3点开会

> 别忘了周五交报告

**英文命令：**

> add task: buy groceries

> remind me to call John tomorrow

**日期/时间（自动设置 2Do 开始/截止时间）：**

> 添加任务：明天下午3点开会

> 添加任务：下周五前提交报告

> 创建待办：3月15号出发

**优先级：**

> 添加任务：修复线上 bug，紧急

> add task: fix production issue, urgent

**指定列表：**

> 添加任务到工作列表：完成项目报告

> add task to shopping list: buy fruits

**指定标签：**

> 添加任务：买菜，标签是家务和购物

> add task: deploy, tag backend and devops

**完整组合：**

> 添加任务：明天完成季度报告，列表是工作，标签是紧急和财务

## 安装与更新

### 前置条件

- Node.js >= 22
- Moltbot (OpenClaw) 已安装
- 2Do app 已配置 Email to 2Do 功能
- 可用的 SMTP 邮箱账户

### 方式一：通过 ClawHub 安装（推荐）

访问 ClawHub 插件页面安装或更新：

[https://clawhub.ai/chuckiefan/moltbot-plugin-2do](https://clawhub.ai/chuckiefan/moltbot-plugin-2do)

按页面提示完成安装即可。后续更新也可通过 ClawHub 页面进行。

### 方式二：通过 Git 手动安装

将项目克隆到 Moltbot 的 skills 目录：

**从 GitHub 安装：**

```bash
cd ~/.openclaw/skills
git clone https://github.com/chuckiefan/moltbot-plugin-2do.git
cd moltbot-plugin-2do
npm install
npm run build
```

**从 Gitee 安装（国内推荐）：**

```bash
cd ~/.openclaw/skills
git clone https://gitee.com/akenz/moltbot-plugin-2do.git
cd moltbot-plugin-2do
npm install
npm run build
```

**更新已安装的插件：**

```bash
cd ~/.openclaw/skills/moltbot-plugin-2do
git pull
npm install
npm run build
```

> 如果同时配置了 GitHub 和 Gitee 远程仓库，可以指定拉取来源：
> - GitHub：`git pull origin master`
> - Gitee：`git pull gitee master`

### 配置

在 `~/.openclaw/openclaw.json` 中添加环境变量：

```json
{
  "skills": {
    "entries": {
      "moltbot-plugin-2do": {
        "enabled": true,
        "env": {
          "TWODO_EMAIL": "your-2do-email@example.com",
          "SMTP_HOST": "smtp.gmail.com",
          "SMTP_PORT": "587",
          "SMTP_USER": "your-email@gmail.com",
          "SMTP_PASS": "your-app-specific-password",
          "TITLE_PREFIX": "2Do:"
        }
      }
    }
  }
}
```

| 环境变量 | 说明 | 必需 |
|---------|------|------|
| `TWODO_EMAIL` | 2Do 中配置的接收邮箱地址 | 是 |
| `SMTP_HOST` | SMTP 服务器地址（如 smtp.gmail.com） | 是 |
| `SMTP_PORT` | SMTP 端口（587 为 STARTTLS，465 为 SSL） | 是 |
| `SMTP_USER` | SMTP 用户名 | 是 |
| `SMTP_PASS` | SMTP 密码（推荐使用[应用专用密码](https://support.google.com/accounts/answer/185833)） | 是 |
| `TITLE_PREFIX` | 邮件标题前缀，用于匹配 2Do 邮件捕获规则（可选） | 否 |

### 可选配置说明

**TITLE_PREFIX**：如果配置了此参数，所有发送的邮件标题会自动添加该前缀。例如设置 `TITLE_PREFIX="2Do:"`，则任务"开会"的邮件标题会变为 `2Do:开会 list(...) tag(...)`。

此功能可以帮助你在 2Do 中设置更精确的邮件捕获规则，只捕获带有特定前缀的邮件，避免其他邮件被误捕获。

### 配置 2Do App

1. 购买并启用 **Email to 2Do** 插件（iOS/Mac 应用内购买）
2. 在 2Do 设置 > Email to 2Do > Add Account 中添加邮箱
3. 配置捕获规则（推荐设置特定发件人规则）

详细指南参考 [2Do Email to 2Do 知识库](https://www.2doapp.com/kb/category/ios/email-to-2do/44/)。

## 项目状态

### 当前版本：v1.0.2

**已完成功能**：

- 核心 MVP 功能
  - 自然语言任务解析（支持多种中文表达方式）
  - 列表指定（"到X列表"、"列表是X"、", list X"）
  - 标签指定（"标签是X和Y"、", tag X and Y"）
  - 2Do 邮件格式构造
  - SMTP 邮件发送（支持 TLS/SSL）

- 2Do 日期/时间集成
  - 任务日期自动转换为 2Do 的 `start()`/`due()` 格式
  - 仅日期时设置截止时间：`due(M-D-YY)`
  - 含时间时同时设置开始和截止时间：`start(M-D-YY Ham/pm) due(M-D-YY Ham/pm)`

- 邮件标题前缀功能
  - 可配置 TITLE_PREFIX 环境变量
  - 自动在邮件标题前添加指定前缀
  - 帮助精确匹配 2Do 邮件捕获规则

- 广泛的意图识别
  - 基于 AgentSkills 规范的 description 触发机制
  - 支持固定前缀触发（添加任务、创建待办、提醒我等）
  - 支持自然表达触发（帮我记一下、别忘了、明天要...等）
  - 无需固定命令格式，自然对话即可创建任务

- 日期/时间提取
  - 相对日期：今天、明天、后天、大后天
  - 星期表达：周一~周日、下周X、星期X
  - 具体日期：X月X日/号
  - 时间：上午/下午/晚上 X点 X分/半
  - 日期+时间组合：明天下午3点

- 中英文双语支持
  - 英文命令前缀：add task、create todo、remind me to、remember to
  - 英文列表和标签：, list X、, tag X and Y
  - 大小写不敏感

- 优先级提取
  - 中文：紧急/加急(高)、重要(中)、不急(低)
  - 英文：urgent(高)、important(中)、low priority(低)

- 测试覆盖
  - 71 个单元测试覆盖核心功能
  - 覆盖日期解析、2Do 日期格式、任务解析、邮件构造等

**代码质量**：
- TypeScript 类型安全
- 完整的文档和使用示例
- 符合 AgentSkills 规范
- MIT 开源协议

### 未来规划

- [ ] 任务确认交互（发送前预览，支持修改后再发送）
- [ ] 批量任务添加（一次解析多个任务）
- [ ] 自定义邮件模板
- [ ] 配置验证命令（测试 SMTP 连接）
- [ ] 发布到 ClawHub 技能市场
- [ ] 国际化支持（i18n）

---

## 开发

```bash
# 安装依赖
pnpm install

# 运行测试
pnpm test

# 构建
pnpm build

# 类型检查
pnpm typecheck
```

## License

[MIT](LICENSE)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chuckiefan",
  "slug": "moltbot-plugin-2do",
  "displayName": "Moltbot Plugin 2do",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770208869704,
    "commit": "https://github.com/clawdbot/skills/commit/f0270d2ff828fbe43c428779abd97921e8fc48c3"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770136701109,
      "commit": "https://github.com/clawdbot/skills/commit/52068531547fe5f83ae26e2a5bcf1ff4190a142a"
    }
  ]
}
```

### package.json

```json
{
  "name": "moltbot-plugin-2do",
  "version": "1.0.2",
  "description": "Moltbot skill to create tasks via natural language and send them to 2Do app via email",
  "type": "module",
  "main": "./dist/main.js",
  "types": "./dist/main.d.ts",
  "scripts": {
    "build": "tsup",
    "dev": "tsup --watch",
    "test": "vitest run",
    "test:watch": "vitest",
    "typecheck": "tsc --noEmit"
  },
  "engines": {
    "node": ">=22"
  },
  "author": "chuckiefan",
  "license": "MIT",
  "homepage": "https://github.com/chuckiefan/moltbot-plugin-2do",
  "repository": {
    "type": "git",
    "url": "https://github.com/chuckiefan/moltbot-plugin-2do.git"
  },
  "keywords": [
    "moltbot",
    "openclaw",
    "2do",
    "task",
    "email",
    "skill"
  ],
  "dependencies": {
    "nodemailer": "^7.0.13"
  },
  "devDependencies": {
    "@tsconfig/node22": "^22.0.1",
    "@types/node": "^22.13.1",
    "@types/nodemailer": "^7.0.4",
    "tsup": "^8.5.1",
    "typescript": "^5.7.3",
    "vitest": "^3.0.5"
  }
}
```

### scripts/send-task.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# 优先使用编译产物，否则回退到 tsx 开发模式
if [ -f "$PROJECT_DIR/dist/main.js" ]; then
    node "$PROJECT_DIR/dist/main.js" "$@"
else
    npx --prefix "$PROJECT_DIR" tsx "$PROJECT_DIR/src/main.ts" "$@"
fi
```

### src/config.ts

```typescript
import type { AppConfig } from "./types.js";

/** 从环境变量读取并验证配置 */
export function loadConfig(): AppConfig {
    const required = ["TWODO_EMAIL", "SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS"] as const;
    const missing = required.filter((key) => !process.env[key]);

    if (missing.length > 0) {
        throw new Error(`缺少必需的环境变量: ${missing.join(", ")}`);
    }

    const port = Number(process.env.SMTP_PORT);
    if (Number.isNaN(port) || port <= 0 || port > 65535) {
        throw new Error(`无效的 SMTP_PORT: ${process.env.SMTP_PORT}`);
    }

    return {
        twodoEmail: process.env.TWODO_EMAIL!,
        smtp: {
            host: process.env.SMTP_HOST!,
            port,
            user: process.env.SMTP_USER!,
            pass: process.env.SMTP_PASS!,
        },
        titlePrefix: process.env.TITLE_PREFIX,
    };
}
```

### src/date-parser.ts

```typescript
/** 日期时间提取结果 */
export interface DateTimeResult {
    dueDate: Date;
    hasTime: boolean;
    cleanText: string;
}

// 星期几映射（JS Date: 0=周日, 1=周一, ..., 6=周六）
const DAY_OF_WEEK: Record<string, number> = {
    "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "日": 0, "天": 0,
};

/** 从中文自然语言中提取日期和时间 */
export function extractDateTime(text: string, now?: Date): DateTimeResult | undefined {
    const ref = now ?? new Date();
    let remaining = text;
    let targetDate = new Date(ref.getFullYear(), ref.getMonth(), ref.getDate());
    let dateFound = false;

    // --- 日期提取（按优先级从高到低） ---

    // X月X日/号
    const specificDateMatch = remaining.match(/(\d{1,2})月(\d{1,2})[日号]/);
    if (specificDateMatch) {
        const month = parseInt(specificDateMatch[1]) - 1;
        const day = parseInt(specificDateMatch[2]);
        targetDate = new Date(ref.getFullYear(), month, day);
        if (targetDate.getTime() < new Date(ref.getFullYear(), ref.getMonth(), ref.getDate()).getTime()) {
            targetDate.setFullYear(targetDate.getFullYear() + 1);
        }
        remaining = remaining.replace(specificDateMatch[0], "");
        dateFound = true;
    }

    // 大后天
    if (!dateFound) {
        const m = remaining.match(/大后天/);
        if (m) {
            targetDate.setDate(targetDate.getDate() + 3);
            remaining = remaining.replace(m[0], "");
            dateFound = true;
        }
    }

    // 后天
    if (!dateFound) {
        const m = remaining.match(/后天/);
        if (m) {
            targetDate.setDate(targetDate.getDate() + 2);
            remaining = remaining.replace(m[0], "");
            dateFound = true;
        }
    }

    // 明天
    if (!dateFound) {
        const m = remaining.match(/明天/);
        if (m) {
            targetDate.setDate(targetDate.getDate() + 1);
            remaining = remaining.replace(m[0], "");
            dateFound = true;
        }
    }

    // 今天
    if (!dateFound) {
        const m = remaining.match(/今天/);
        if (m) {
            remaining = remaining.replace(m[0], "");
            dateFound = true;
        }
    }

    // 下周X
    if (!dateFound) {
        const m = remaining.match(/下(?:周|星期|礼拜)(一|二|三|四|五|六|日|天)/);
        if (m) {
            const target = DAY_OF_WEEK[m[1]];
            const current = ref.getDay();
            const daysToAdd = ((target - current + 7) % 7) + 7;
            targetDate.setDate(targetDate.getDate() + daysToAdd);
            remaining = remaining.replace(m[0], "");
            dateFound = true;
        }
    }

    // 这周X / 本周X / 周X / 星期X
    if (!dateFound) {
        const m = remaining.match(/(?:这|本)?(?:周|星期|礼拜)(一|二|三|四|五|六|日|天)/);
        if (m) {
            const target = DAY_OF_WEEK[m[1]];
            const current = ref.getDay();
            let daysToAdd = (target - current + 7) % 7;
            if (daysToAdd === 0 && target !== current) daysToAdd = 7;
            targetDate.setDate(targetDate.getDate() + daysToAdd);
            remaining = remaining.replace(m[0], "");
            dateFound = true;
        }
    }

    // --- 时间提取 ---
    let hours = 0;
    let minutes = 0;
    let timeFound = false;

    // (时段)X点(X分/半)
    const timeMatch = remaining.match(/(上午|下午|早上|晚上|中午|早|晚)?(\d{1,2})点(?:(\d{1,2})分|半)?/);
    if (timeMatch) {
        const period = timeMatch[1];
        hours = parseInt(timeMatch[2]);
        if (timeMatch[3]) {
            minutes = parseInt(timeMatch[3]);
        } else if (timeMatch[0].includes("半")) {
            minutes = 30;
        }

        // 时段修正
        if (period) {
            if ((period === "下午" || period === "晚上" || period === "晚") && hours < 12) {
                hours += 12;
            } else if ((period === "上午" || period === "早上" || period === "早") && hours === 12) {
                hours = 0;
            }
        }

        remaining = remaining.replace(timeMatch[0], "");
        timeFound = true;
    }

    if (!dateFound && !timeFound) return undefined;

    if (timeFound) {
        targetDate.setHours(hours, minutes, 0, 0);
    }

    // 清理日期表达后残留的 "前"、"之前"
    remaining = remaining.replace(/\s*之?前\s*/, " ");
    remaining = remaining.trim();

    return { dueDate: targetDate, hasTime: timeFound, cleanText: remaining };
}

/** 格式化日期为可读字符串 */
export function formatDueDate(date: Date, hasTime: boolean): string {
    const y = date.getFullYear();
    const m = String(date.getMonth() + 1).padStart(2, "0");
    const d = String(date.getDate()).padStart(2, "0");
    if (!hasTime) return `${y}-${m}-${d}`;
    const h = String(date.getHours()).padStart(2, "0");
    const min = String(date.getMinutes()).padStart(2, "0");
    return `${y}-${m}-${d} ${h}:${min}`;
}

/** 格式化日期为 2Do 邮件主题中 start()/due() 接受的格式：M-D-YYYY 或 M-D-YYYY Ham/pm */
export function format2DoDate(date: Date, hasTime: boolean): string {
    const m = date.getMonth() + 1;
    const d = date.getDate();
    const y = date.getFullYear();
    if (!hasTime) return `${m}-${d}-${y}`;

    let hours = date.getHours();
    const period = hours >= 12 ? "pm" : "am";
    if (hours > 12) hours -= 12;
    if (hours === 0) hours = 12;

    const mins = date.getMinutes();
    if (mins === 0) return `${m}-${d}-${y} ${hours}${period}`;
    return `${m}-${d}-${y} ${hours}:${String(mins).padStart(2, "0")}${period}`;
}
```

### src/email-sender.ts

```typescript
import nodemailer from "nodemailer";
import type { AppConfig, ParsedTask, SendResult } from "./types.js";
import { buildEmailBody, buildEmailSubject } from "./task-parser.js";

/** 创建邮件传输实例 */
function createTransport(config: AppConfig) {
    const isSSL = config.smtp.port === 465;

    return nodemailer.createTransport({
        host: config.smtp.host,
        port: config.smtp.port,
        secure: isSSL,
        auth: {
            user: config.smtp.user,
            pass: config.smtp.pass,
        },
        tls: {
            rejectUnauthorized: true,
            minVersion: "TLSv1.2",
        },
    });
}

/** 发送任务邮件到 2Do */
export async function sendTaskEmail(
    config: AppConfig,
    task: ParsedTask,
    rawInput?: string,
): Promise<SendResult> {
    const transporter = createTransport(config);

    const subject = buildEmailSubject(task, config.titlePrefix);
    const body = buildEmailBody(task, rawInput);

    try {
        const info = await transporter.sendMail({
            from: config.smtp.user,
            to: config.twodoEmail,
            subject,
            text: body,
        });

        return {
            success: true,
            messageId: info.messageId,
        };
    } catch (err) {
        const message = err instanceof Error ? err.message : String(err);
        return {
            success: false,
            error: `邮件发送失败: ${message}`,
        };
    } finally {
        transporter.close();
    }
}
```

### src/main.ts

```typescript
import { parseArgs } from "node:util";
import { loadConfig } from "./config.js";
import { sendTaskEmail } from "./email-sender.js";
import { parseTask } from "./task-parser.js";
import type { ParsedTask } from "./types.js";

function parseCliArgs() {
    const { values } = parseArgs({
        options: {
            raw: { type: "string", short: "r" },
            title: { type: "string", short: "t" },
            list: { type: "string", short: "l" },
            tags: { type: "string" },
        },
        strict: true,
    });
    return values;
}

async function main() {
    const args = parseCliArgs();

    let task: ParsedTask;
    let rawInput: string | undefined;

    if (args.raw) {
        // 自然语言模式：自动解析
        rawInput = args.raw;
        task = parseTask(args.raw);
    } else if (args.title) {
        // 结构化参数模式
        task = {
            title: args.title,
            ...(args.list && { list: args.list }),
            ...(args.tags && { tags: args.tags.split(",").map((t) => t.trim()) }),
        };
    } else {
        console.error("错误: 需要提供 --raw 或 --title 参数");
        process.exit(1);
    }

    const config = loadConfig();
    const result = await sendTaskEmail(config, task, rawInput);

    if (result.success) {
        console.log(`✅ 任务已发送到 2Do: ${task.title}`);
    } else {
        console.error(`❌ ${result.error}`);
        process.exit(1);
    }
}

main();
```

### src/task-parser.ts

```typescript
import { extractDateTime, format2DoDate, formatDueDate } from "./date-parser.js";
import type { ParsedTask, Priority } from "./types.js";

// === 中文前缀模式 ===

// 中文前缀（含列表）：匹配 "添加任务到X列表：" 等
const CN_PREFIX_WITH_LIST = /^(?:添加任务|创建待办|提醒我|记录任务|新建任务|加个任务)\s*到\s*(.+?)\s*列表\s*[：:]\s*/;

// 中文前缀：匹配 "添加任务："、"创建待办：" 等
const CN_PREFIX = /^(?:添加任务|创建待办|提醒我|记录任务|新建任务|加个任务)\s*[：:]\s*/;

// === 英文前缀模式 ===

// 英文前缀（含列表）：匹配 "add task to work list:" 等
const EN_PREFIX_WITH_LIST = /^(?:add\s+task|create\s+todo)\s+to\s+(.+?)\s+list\s*[:：]\s*/i;

// 英文前缀：匹配 "add task:"、"remind me to" 等
const EN_PREFIX = /^(?:add\s+task|create\s+todo)\s*[:：]\s*|^(?:remind\s+me\s+to|remember\s+to)\s*/i;

// === 列表提取模式 ===
const LIST_PATTERNS = [
    // 中文：列表是X / 列表为X
    /[，,]\s*列表(?:是|为)\s*(.+?)(?=[，,]|$)/,
    // 中文：到X列表：
    /到\s*(.+?)\s*列表\s*[：:]\s*/,
    // 中文：到X列表
    /到\s*(.+?)\s*列表(?=[，,]|$)/,
    // 英文：, list X
    /[,]\s*list\s+(.+?)(?=[,]|$)/i,
];

// === 标签提取模式 ===
const TAG_PATTERNS = [
    // 中文：标签是X和Y
    /[，,]\s*标签(?:是|为)\s*(.+?)(?=[，,](?!.*(?:标签|标记))|$)/,
    // 中文：标记为X
    /[，,]\s*标记(?:为|是)\s*(.+?)(?=[，,](?!.*(?:标签|标记))|$)/,
    // 英文：, tag X and Y / tags X, Y
    /[,]\s*tags?\s+(.+?)(?=[,](?!.*\btags?\b)|$)/i,
];

// 标签分隔符（支持中英文）
const TAG_SEPARATORS = /(?:\s+and\s+)|[、和,，\s]+/;

// === 优先级提取模式 ===
const PRIORITY_PATTERNS: Array<{ pattern: RegExp; priority: Priority }> = [
    { pattern: /[，,]\s*(?:很紧急|非常紧急|特别紧急|特急|加急)/, priority: "high" },
    { pattern: /[，,]\s*(?:紧急|很急)/, priority: "high" },
    { pattern: /[，,]\s*(?:很重要|非常重要|特别重要)/, priority: "high" },
    { pattern: /[，,]\s*(?:重要)/, priority: "medium" },
    { pattern: /[，,]\s*(?:不太?急|不太?紧急)/, priority: "low" },
    // 英文
    { pattern: /[,]\s*(?:urgent|high\s*priority)/i, priority: "high" },
    { pattern: /[,]\s*(?:important)/i, priority: "medium" },
    { pattern: /[,]\s*(?:low\s*priority)/i, priority: "low" },
];

/** 从自然语言输入中解析任务信息 */
export function parseTask(input: string, now?: Date): ParsedTask {
    let text = input.trim();

    // 1. 提取列表（从前缀）
    let list: string | undefined;
    const cnListMatch = text.match(CN_PREFIX_WITH_LIST);
    const enListMatch = !cnListMatch ? text.match(EN_PREFIX_WITH_LIST) : null;
    const prefixListMatch = cnListMatch || enListMatch;

    if (prefixListMatch) {
        list = prefixListMatch[1].trim();
        text = text.replace(prefixListMatch[0], "").trim();
    } else {
        // 移除普通前缀（先中文后英文）
        const cnReplaced = text.replace(CN_PREFIX, "");
        text = cnReplaced !== text ? cnReplaced : text.replace(EN_PREFIX, "");
    }

    // 2. 从正文中提取列表（仅在前缀中未提取到时）
    if (!list) {
        for (const pattern of LIST_PATTERNS) {
            const match = text.match(pattern);
            if (match) {
                list = match[1].trim();
                text = text.replace(match[0], "").trim();
                break;
            }
        }
    }

    // 3. 提取标签
    let tags: string[] | undefined;
    for (const pattern of TAG_PATTERNS) {
        const match = text.match(pattern);
        if (match) {
            tags = match[1]
                .split(TAG_SEPARATORS)
                .map((t) => t.trim())
                .filter(Boolean);
            text = text.replace(match[0], "").trim();
            break;
        }
    }

    // 4. 提取优先级
    let priority: Priority | undefined;
    for (const { pattern, priority: p } of PRIORITY_PATTERNS) {
        const match = text.match(pattern);
        if (match) {
            priority = p;
            text = text.replace(match[0], "").trim();
            break;
        }
    }

    // 5. 提取日期时间
    let dueDate: Date | undefined;
    const dtResult = extractDateTime(text, now);
    if (dtResult) {
        dueDate = dtResult.dueDate;
        text = dtResult.cleanText;
    }

    // 6. 清理标题末尾的标点
    const title = text.replace(/[，,]+$/, "").trim();

    if (!title) {
        throw new Error("无法解析任务标题，请提供有效的任务描述");
    }

    return {
        title,
        ...(list && { list }),
        ...(tags && tags.length > 0 && { tags }),
        ...(dueDate && { dueDate }),
        ...(priority && { priority }),
    };
}

/** 构造 2Do 邮件主题 */
export function buildEmailSubject(task: ParsedTask, titlePrefix?: string): string {
    let subject = task.title;

    // 日期时间 → 2Do 的 start()/due() 格式
    if (task.dueDate) {
        const hasTime = task.dueDate.getHours() !== 0 || task.dueDate.getMinutes() !== 0;
        const dateStr = format2DoDate(task.dueDate, hasTime);
        if (hasTime) {
            subject += ` start(${dateStr})`;
        }
        subject += ` due(${dateStr})`;
    }

    if (task.list) {
        subject += ` list(${task.list})`;
    }

    if (task.tags && task.tags.length > 0) {
        subject += ` tag(${task.tags.join(", ")})`;
    }

    // 如果配置了标题前缀，添加到开头
    if (titlePrefix) {
        subject = `${titlePrefix}${subject}`;
    }

    return subject;
}

/** 构造邮件正文 */
export function buildEmailBody(task: ParsedTask, rawInput?: string): string {
    const lines: string[] = [];

    if (rawInput) {
        lines.push(`任务详情：${rawInput}`);
        lines.push("");
    }

    if (task.dueDate) {
        const hasTime = task.dueDate.getHours() !== 0 || task.dueDate.getMinutes() !== 0;
        lines.push(`截止时间：${formatDueDate(task.dueDate, hasTime)}`);
    }

    if (task.priority) {
        const labels: Record<Priority, string> = { high: "高", medium: "中", low: "低" };
        lines.push(`优先级：${labels[task.priority]}`);
    }

    lines.push(`创建时间：${new Date().toISOString()}`);
    lines.push("来源：Moltbot 2Do Task Email Skill");

    return lines.join("\n");
}
```

### src/types.ts

```typescript
/** 优先级 */
export type Priority = "high" | "medium" | "low";

/** 解析后的任务结构 */
export interface ParsedTask {
    /** 任务标题 */
    title: string;
    /** 目标列表名 */
    list?: string;
    /** 标签数组 */
    tags?: string[];
    /** 备注 */
    notes?: string;
    /** 截止日期 */
    dueDate?: Date;
    /** 优先级 */
    priority?: Priority;
}

/** SMTP 邮件配置 */
export interface SmtpConfig {
    host: string;
    port: number;
    user: string;
    pass: string;
}

/** 应用配置 */
export interface AppConfig {
    /** 2Do 接收邮箱地址 */
    twodoEmail: string;
    /** SMTP 配置 */
    smtp: SmtpConfig;
    /** 邮件标题前缀（用于匹配 2Do 捕获规则） */
    titlePrefix?: string;
}

/** 邮件发送结果 */
export interface SendResult {
    success: boolean;
    messageId?: string;
    error?: string;
}
```

### tests/date-parser.test.ts

```typescript
import { describe, expect, it } from "vitest";
import { extractDateTime, format2DoDate, formatDueDate } from "../src/date-parser.js";

// 固定参考时间：2026-02-04 周三 10:00
const REF = new Date(2026, 1, 4, 10, 0, 0);

describe("extractDateTime", () => {
    describe("相对日期", () => {
        it("应解析 '今天'", () => {
            const r = extractDateTime("今天开会", REF)!;
            expect(r.dueDate.getDate()).toBe(4);
            expect(r.dueDate.getMonth()).toBe(1);
            expect(r.cleanText).toBe("开会");
        });

        it("应解析 '明天'", () => {
            const r = extractDateTime("明天去超市", REF)!;
            expect(r.dueDate.getDate()).toBe(5);
            expect(r.cleanText).toBe("去超市");
        });

        it("应解析 '后天'", () => {
            const r = extractDateTime("后天交报告", REF)!;
            expect(r.dueDate.getDate()).toBe(6);
            expect(r.cleanText).toBe("交报告");
        });

        it("应解析 '大后天'", () => {
            const r = extractDateTime("大后天出发", REF)!;
            expect(r.dueDate.getDate()).toBe(7);
            expect(r.cleanText).toBe("出发");
        });
    });

    describe("星期几", () => {
        it("应解析 '周五'（本周）", () => {
            // REF 是周三，周五 = +2 天
            const r = extractDateTime("周五开会", REF)!;
            expect(r.dueDate.getDate()).toBe(6);
            expect(r.cleanText).toBe("开会");
        });

        it("应解析 '星期一'（下一个周一）", () => {
            // REF 是周三，星期一已过 → +5 天 = 周一
            const r = extractDateTime("星期一提交", REF)!;
            expect(r.dueDate.getDate()).toBe(9);
            expect(r.cleanText).toBe("提交");
        });

        it("应解析 '下周三'", () => {
            // REF 是周三，下周三 = +7 天
            const r = extractDateTime("下周三开会", REF)!;
            expect(r.dueDate.getDate()).toBe(11);
            expect(r.cleanText).toBe("开会");
        });

        it("应解析 '下周一'", () => {
            // REF 是周三，下周一 = +5+7=... 让我算一下
            // 周三=3, 目标周一=1, (1-3+7)%7=5, +7=12 天后 → 2月16日
            const r = extractDateTime("下周一汇报", REF)!;
            expect(r.dueDate.getDate()).toBe(16);
            expect(r.cleanText).toBe("汇报");
        });
    });

    describe("具体日期", () => {
        it("应解析 '3月15号'", () => {
            const r = extractDateTime("3月15号开会", REF)!;
            expect(r.dueDate.getMonth()).toBe(2); // March
            expect(r.dueDate.getDate()).toBe(15);
            expect(r.cleanText).toBe("开会");
        });

        it("应解析已过去的日期为明年", () => {
            const r = extractDateTime("1月1日庆祝", REF)!;
            expect(r.dueDate.getFullYear()).toBe(2027);
            expect(r.dueDate.getMonth()).toBe(0);
            expect(r.dueDate.getDate()).toBe(1);
        });
    });

    describe("时间", () => {
        it("应解析 '下午3点'", () => {
            const r = extractDateTime("下午3点开会", REF)!;
            expect(r.dueDate.getHours()).toBe(15);
            expect(r.dueDate.getMinutes()).toBe(0);
            expect(r.hasTime).toBe(true);
            expect(r.cleanText).toBe("开会");
        });

        it("应解析 '上午10点半'", () => {
            const r = extractDateTime("上午10点半出发", REF)!;
            expect(r.dueDate.getHours()).toBe(10);
            expect(r.dueDate.getMinutes()).toBe(30);
            expect(r.cleanText).toBe("出发");
        });

        it("应解析 '晚上8点15分'", () => {
            const r = extractDateTime("晚上8点15分吃饭", REF)!;
            expect(r.dueDate.getHours()).toBe(20);
            expect(r.dueDate.getMinutes()).toBe(15);
        });

        it("应解析不带时段的 '3点'", () => {
            const r = extractDateTime("3点开会", REF)!;
            expect(r.dueDate.getHours()).toBe(3);
            expect(r.hasTime).toBe(true);
        });
    });

    describe("日期 + 时间组合", () => {
        it("应解析 '明天下午3点'", () => {
            const r = extractDateTime("明天下午3点开会", REF)!;
            expect(r.dueDate.getDate()).toBe(5);
            expect(r.dueDate.getHours()).toBe(15);
            expect(r.hasTime).toBe(true);
            expect(r.cleanText).toBe("开会");
        });

        it("应解析 '下周五上午10点'", () => {
            // REF 周三，下周五 = +9 天 → 2月13日
            const r = extractDateTime("下周五上午10点汇报", REF)!;
            expect(r.dueDate.getDate()).toBe(13);
            expect(r.dueDate.getHours()).toBe(10);
            expect(r.cleanText).toBe("汇报");
        });
    });

    describe("边界情况", () => {
        it("无日期时间信息应返回 undefined", () => {
            expect(extractDateTime("买牛奶", REF)).toBeUndefined();
        });

        it("应清理残留的 '前'", () => {
            const r = extractDateTime("周五前交报告", REF)!;
            expect(r.cleanText).toBe("交报告");
        });
    });
});

describe("formatDueDate", () => {
    it("应格式化仅日期", () => {
        const d = new Date(2026, 1, 5);
        expect(formatDueDate(d, false)).toBe("2026-02-05");
    });

    it("应格式化日期和时间", () => {
        const d = new Date(2026, 1, 5, 15, 30);
        expect(formatDueDate(d, true)).toBe("2026-02-05 15:30");
    });
});

describe("format2DoDate", () => {
    it("应格式化仅日期为 M-D-YYYY", () => {
        const d = new Date(2026, 1, 5);
        expect(format2DoDate(d, false)).toBe("2-5-2026");
    });

    it("应格式化下午整点为 M-D-YYYY Hpm", () => {
        const d = new Date(2026, 1, 5, 15, 0);
        expect(format2DoDate(d, true)).toBe("2-5-2026 3pm");
    });

    it("应格式化上午整点为 M-D-YYYY Ham", () => {
        const d = new Date(2026, 1, 5, 10, 0);
        expect(format2DoDate(d, true)).toBe("2-5-2026 10am");
    });

    it("应格式化带分钟的时间为 M-D-YYYY H:MMam/pm", () => {
        const d = new Date(2026, 1, 5, 15, 30);
        expect(format2DoDate(d, true)).toBe("2-5-2026 3:30pm");
    });

    it("应将 12 点格式化为 12pm", () => {
        const d = new Date(2026, 1, 5, 12, 0);
        expect(format2DoDate(d, true)).toBe("2-5-2026 12pm");
    });

    it("应将 0 点格式化为 12am", () => {
        const d = new Date(2026, 1, 5, 0, 0);
        expect(format2DoDate(d, true)).toBe("2-5-2026 12am");
    });

    it("应格式化带前导零分钟", () => {
        const d = new Date(2026, 1, 5, 20, 5);
        expect(format2DoDate(d, true)).toBe("2-5-2026 8:05pm");
    });
});
```

### tests/task-parser.test.ts

```typescript
import { describe, expect, it } from "vitest";
import { buildEmailBody, buildEmailSubject, parseTask } from "../src/task-parser.js";

// 固定参考时间：2026-02-04 周三 10:00
const REF = new Date(2026, 1, 4, 10, 0, 0);

// === 中文解析（原有测试） ===

describe("parseTask - 中文", () => {
    it("应解析基本任务", () => {
        const result = parseTask("添加任务：买牛奶");
        expect(result).toMatchObject({ title: "买牛奶" });
    });

    it("应解析不同前缀的任务", () => {
        expect(parseTask("创建待办：写报告").title).toBe("写报告");
        expect(parseTask("提醒我：打电话").title).toBe("打电话");
        expect(parseTask("记录任务：开会").title).toBe("开会");
    });

    it("应解析无前缀的输入", () => {
        const result = parseTask("买东西");
        expect(result.title).toBe("买东西");
    });

    it("应提取列表信息 - '到X列表' 格式", () => {
        const result = parseTask("添加任务到工作列表：完成项目报告");
        expect(result.title).toBe("完成项目报告");
        expect(result.list).toBe("工作");
    });

    it("应提取列表信息 - '列表是X' 格式", () => {
        const result = parseTask("添加任务：完成报告，列表是工作");
        expect(result.title).toBe("完成报告");
        expect(result.list).toBe("工作");
    });

    it("应提取标签信息 - '标签是X和Y' 格式", () => {
        const result = parseTask("添加任务：买菜，标签是家务和购物");
        expect(result.title).toBe("买菜");
        expect(result.tags).toEqual(["家务", "购物"]);
    });

    it("应同时提取列表和标签", () => {
        const result = parseTask("添加任务：完成季度报告，列表是工作，标签是紧急和财务");
        expect(result.title).toBe("完成季度报告");
        expect(result.list).toBe("工作");
        expect(result.tags).toEqual(["紧急", "财务"]);
    });

    it("应抛出错误当标题为空时", () => {
        expect(() => parseTask("添加任务：")).toThrow("无法解析任务标题");
    });
});

// === 英文解析（Phase 2 新增） ===

describe("parseTask - 英文前缀", () => {
    it("应解析 'add task:'", () => {
        const result = parseTask("add task: buy milk");
        expect(result.title).toBe("buy milk");
    });

    it("应解析 'create todo:'", () => {
        const result = parseTask("create todo: write report");
        expect(result.title).toBe("write report");
    });

    it("应解析 'remind me to'（无冒号）", () => {
        const result = parseTask("remind me to call John");
        expect(result.title).toBe("call John");
    });

    it("应解析 'remember to'", () => {
        const result = parseTask("remember to submit the form");
        expect(result.title).toBe("submit the form");
    });

    it("应解析英文前缀含列表 'add task to work list:'", () => {
        const result = parseTask("add task to work list: finish report");
        expect(result.title).toBe("finish report");
        expect(result.list).toBe("work");
    });

    it("应解析英文列表 ', list X'", () => {
        const result = parseTask("add task: finish report, list work");
        expect(result.title).toBe("finish report");
        expect(result.list).toBe("work");
    });

    it("应解析英文标签 ', tag X and Y'", () => {
        const result = parseTask("add task: buy groceries, tag food and shopping");
        expect(result.title).toBe("buy groceries");
        expect(result.tags).toEqual(["food", "shopping"]);
    });

    it("应解析英文标签 ', tags X, Y'（不区分大小写）", () => {
        const result = parseTask("Add Task: deploy, Tags urgent finance");
        expect(result.title).toBe("deploy");
        expect(result.tags).toEqual(["urgent", "finance"]);
    });
});

// === 优先级提取（Phase 2 新增） ===

describe("parseTask - 优先级", () => {
    it("应提取 '紧急' 为高优先级", () => {
        const result = parseTask("添加任务：完成报告，紧急");
        expect(result.title).toBe("完成报告");
        expect(result.priority).toBe("high");
    });

    it("应提取 '很紧急' 为高优先级", () => {
        const result = parseTask("添加任务：修复 bug，很紧急");
        expect(result.title).toBe("修复 bug");
        expect(result.priority).toBe("high");
    });

    it("应提取 '重要' 为中优先级", () => {
        const result = parseTask("添加任务：写文档，重要");
        expect(result.title).toBe("写文档");
        expect(result.priority).toBe("medium");
    });

    it("应提取 '很重要' 为高优先级", () => {
        const result = parseTask("添加任务：季度汇报，很重要");
        expect(result.title).toBe("季度汇报");
        expect(result.priority).toBe("high");
    });

    it("应提取 '不急' 为低优先级", () => {
        const result = parseTask("添加任务：整理文件，不急");
        expect(result.title).toBe("整理文件");
        expect(result.priority).toBe("low");
    });

    it("应提取英文 'urgent'", () => {
        const result = parseTask("add task: fix production bug, urgent");
        expect(result.title).toBe("fix production bug");
        expect(result.priority).toBe("high");
    });

    it("应提取英文 'important'", () => {
        const result = parseTask("add task: review PR, important");
        expect(result.title).toBe("review PR");
        expect(result.priority).toBe("medium");
    });

    it("应同时提取优先级和标签", () => {
        const result = parseTask("添加任务：完成报告，紧急，标签是工作和财务");
        expect(result.title).toBe("完成报告");
        expect(result.priority).toBe("high");
        expect(result.tags).toEqual(["工作", "财务"]);
    });
});

// === 日期时间提取（Phase 2 新增） ===

describe("parseTask - 日期时间", () => {
    it("应提取 '明天' 并设置 dueDate", () => {
        const result = parseTask("添加任务：明天去超市买菜", REF);
        expect(result.title).toBe("去超市买菜");
        expect(result.dueDate).toBeDefined();
        expect(result.dueDate!.getDate()).toBe(5);
    });

    it("应提取 '下午3点' 并设置时间", () => {
        const result = parseTask("添加任务：下午3点开会", REF);
        expect(result.title).toBe("开会");
        expect(result.dueDate!.getHours()).toBe(15);
    });

    it("应提取 '明天下午2点' 组合日期时间", () => {
        const result = parseTask("提醒我：明天下午2点开会", REF);
        expect(result.title).toBe("开会");
        expect(result.dueDate!.getDate()).toBe(5);
        expect(result.dueDate!.getHours()).toBe(14);
    });

    it("应提取 '周五前' 并清理 '前' 字", () => {
        const result = parseTask("添加任务：周五前交报告", REF);
        expect(result.title).toBe("交报告");
        expect(result.dueDate!.getDate()).toBe(6);
    });

    it("无日期信息时 dueDate 为 undefined", () => {
        const result = parseTask("添加任务：买牛奶");
        expect(result.dueDate).toBeUndefined();
    });

    it("应同时提取日期、列表和标签", () => {
        const result = parseTask("添加任务：明天完成报告，列表是工作，标签是紧急", REF);
        expect(result.title).toBe("完成报告");
        expect(result.dueDate!.getDate()).toBe(5);
        expect(result.list).toBe("工作");
        expect(result.tags).toEqual(["紧急"]);
    });
});

// === buildEmailSubject（保持原有测试） ===

describe("buildEmailSubject", () => {
    it("应构造纯标题主题", () => {
        const subject = buildEmailSubject({ title: "买牛奶" });
        expect(subject).toBe("买牛奶");
    });

    it("应包含列表信息", () => {
        const subject = buildEmailSubject({ title: "买牛奶", list: "购物" });
        expect(subject).toBe("买牛奶 list(购物)");
    });

    it("应包含标签信息", () => {
        const subject = buildEmailSubject({ title: "买牛奶", tags: ["家务", "购物"] });
        expect(subject).toBe("买牛奶 tag(家务, 购物)");
    });

    it("应同时包含列表和标签", () => {
        const subject = buildEmailSubject({
            title: "完成报告",
            list: "工作",
            tags: ["紧急", "财务"],
        });
        expect(subject).toBe("完成报告 list(工作) tag(紧急, 财务)");
    });

    it("应包含仅日期的 due()", () => {
        const dueDate = new Date(2026, 1, 5, 0, 0);
        const subject = buildEmailSubject({ title: "买菜", dueDate });
        expect(subject).toBe("买菜 due(2-5-2026)");
    });

    it("应包含带时间的 start() 和 due()", () => {
        const dueDate = new Date(2026, 1, 5, 15, 0);
        const subject = buildEmailSubject({ title: "开会", dueDate });
        expect(subject).toBe("开会 start(2-5-2026 3pm) due(2-5-2026 3pm)");
    });

    it("应包含带分钟的 start() 和 due()", () => {
        const dueDate = new Date(2026, 1, 5, 15, 30);
        const subject = buildEmailSubject({ title: "开会", dueDate });
        expect(subject).toBe("开会 start(2-5-2026 3:30pm) due(2-5-2026 3:30pm)");
    });

    it("应同时包含日期、列表和标签", () => {
        const dueDate = new Date(2026, 1, 5, 14, 0);
        const subject = buildEmailSubject({
            title: "完成报告",
            dueDate,
            list: "工作",
            tags: ["紧急"],
        });
        expect(subject).toBe("完成报告 start(2-5-2026 2pm) due(2-5-2026 2pm) list(工作) tag(紧急)");
    });

    it("应支持 titlePrefix", () => {
        const subject = buildEmailSubject({ title: "开会" }, "2Do:");
        expect(subject).toBe("2Do:开会");
    });
});

// === buildEmailBody ===

describe("buildEmailBody", () => {
    it("应包含创建时间和来源", () => {
        const body = buildEmailBody({ title: "测试任务" });
        expect(body).toContain("创建时间：");
        expect(body).toContain("来源：Moltbot 2Do Task Email Skill");
    });

    it("应包含原始输入", () => {
        const body = buildEmailBody({ title: "买牛奶" }, "添加任务：买牛奶");
        expect(body).toContain("任务详情：添加任务：买牛奶");
    });

    it("应包含截止时间", () => {
        const dueDate = new Date(2026, 1, 5, 15, 0);
        const body = buildEmailBody({ title: "开会", dueDate });
        expect(body).toContain("截止时间：2026-02-05 15:00");
    });

    it("应包含优先级信息", () => {
        const body = buildEmailBody({ title: "报告", priority: "high" });
        expect(body).toContain("优先级：高");
    });

    it("仅日期无时间时不显示时间部分", () => {
        const dueDate = new Date(2026, 1, 5, 0, 0);
        const body = buildEmailBody({ title: "买菜", dueDate });
        expect(body).toContain("截止时间：2026-02-05");
        expect(body).not.toContain("00:00");
    });
});
```

### tsconfig.json

```json
{
  "extends": "@tsconfig/node22/tsconfig.json",
  "compilerOptions": {
    "outDir": "./dist",
    "rootDir": "./src",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "isolatedModules": true,
    "resolveJsonModule": true
  },
  "include": ["src"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

### tsup.config.ts

```typescript
import { defineConfig } from "tsup";

export default defineConfig({
    entry: ["src/main.ts"],
    format: ["esm"],
    dts: true,
    splitting: false,
    sourcemap: true,
    clean: true,
    outDir: "dist",
    target: "node22",
});
```

### vitest.config.ts

```typescript
import { defineConfig } from "vitest/config";

export default defineConfig({
    test: {
        globals: true,
        environment: "node",
    },
});
```

