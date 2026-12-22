---
name: feishu-interactive-cards
version: 1.0.2
description: Create and send interactive cards to Feishu (Lark) with buttons, forms, polls, and rich UI elements. Use when replying to Feishu messages and there is ANY uncertainty - send an interactive card instead of plain text to let users choose via buttons. Automatically handles callbacks via long-polling connection. Use for confirmations, choices, forms, todos, polls, or any scenario requiring user interaction in Feishu.
---

# Feishu Interactive Cards

## Core Principle

**When replying to Feishu and there is ANY uncertainty: send an interactive card instead of plain text.**

Interactive cards let users respond via buttons rather than typing, making interactions faster and clearer.

## When to Use

**Must use interactive cards:**
- User needs to make a choice (yes/no, multiple options)
- Confirmation required before action
- Displaying todos or task lists
- Creating polls or surveys
- Collecting form input
- Any uncertain situation

**Plain text is OK:**
- Simple notifications (no response needed)
- Pure data display (no interaction)
- Confirmed command results

**Example:**
- Wrong: "I deleted the file for you" (direct execution)
- Right: Send card "Confirm delete file?" [Confirm] [Cancel]

## Quick Start

### 1. Start Callback Server (Long-Polling Mode)

```bash
cd E:\openclaw\workspace\skills\feishu-interactive-cards\scripts
node card-callback-server.js
```

**Features:**
- Uses Feishu long-polling (no public IP needed)
- Auto-reconnects
- Sends callbacks to OpenClaw Gateway automatically

### 2. Send Interactive Card

```bash
# Confirmation card
node scripts/send-card.js confirmation "Confirm delete file?" --chat-id oc_xxx

# Todo list
node scripts/send-card.js todo --chat-id oc_xxx

# Poll
node scripts/send-card.js poll "Team activity" --options "Bowling,Movie,Dinner" --chat-id oc_xxx

# Custom card
node scripts/send-card.js custom --template examples/custom-card.json --chat-id oc_xxx
```

### 3. Use in Agent

When Agent needs to send Feishu messages:

```javascript
// Wrong: Send plain text
await message({ 
  action: "send", 
  channel: "feishu", 
  message: "Confirm delete?" 
});

// Right: Send interactive card
await exec({
  command: `node E:\\openclaw\\workspace\\skills\\feishu-interactive-cards\\scripts\\send-card.js confirmation "Confirm delete file test.txt?" --chat-id ${chatId}`
});
```

## Card Templates

See `examples/` directory for complete card templates:
- `confirmation-card.json` - Confirmation dialogs
- `todo-card.json` - Task lists with checkboxes
- `poll-card.json` - Polls and surveys
- `form-card.json` - Forms with input fields

For detailed card design patterns and best practices, see [references/card-design-guide.md](references/card-design-guide.md).

## Callback Handling

Callback server automatically sends all card interactions to OpenClaw Gateway. For detailed integration guide, see [references/gateway-integration.md](references/gateway-integration.md).

**Quick example:**

```javascript
// Handle confirmation
if (callback.data.action.value.action === "confirm") {
  const file = callback.data.action.value.file;
  
  // ⚠️ SECURITY: Validate and sanitize file path before use
  // Use OpenClaw's built-in file operations instead of shell commands
  const fs = require('fs').promises;
  const path = require('path');
  
  try {
    // Validate file path (prevent directory traversal)
    const safePath = path.resolve(file);
    if (!safePath.startsWith(process.cwd())) {
      throw new Error('Invalid file path');
    }
    
    // Use fs API instead of shell command
    await fs.unlink(safePath);
    
    // Update card
    await updateCard(callback.context.open_message_id, {
      header: { title: "Done", template: "green" },
      elements: [
        { tag: "div", text: { content: `File ${path.basename(safePath)} deleted`, tag: "lark_md" } }
      ]
    });
  } catch (error) {
    // Handle error
    await updateCard(callback.context.open_message_id, {
      header: { title: "Error", template: "red" },
      elements: [
        { tag: "div", text: { content: `Failed to delete file: ${error.message}`, tag: "lark_md" } }
      ]
    });
  }
}
```

## Best Practices

### Card Design
- Clear titles and content
- Obvious button actions
- Use `danger` type for destructive operations
- Carry complete state in button `value` to avoid extra queries

### Interaction Flow
```
User request -> Agent decides -> Send card -> User clicks button 
-> Callback server -> Gateway -> Agent handles -> Update card/execute
```

### Error Handling
- Timeout: Send reminder if user doesn't respond
- Duplicate clicks: Built-in deduplication (3s window)
- Failures: Update card to show error message

### Performance
- Async processing: Quick response, long tasks in background
- Batch operations: Combine related actions in one card

## Configuration

Configure in `~/.openclaw/openclaw.json`:

```json
{
  "channels": {
    "feishu": {
      "accounts": {
        "main": {
          "appId": "YOUR_APP_ID",
          "appSecret": "YOUR_APP_SECRET"
        }
      }
    }
  },
  "gateway": {
    "enabled": true,
    "port": 18789,
    "token": "YOUR_GATEWAY_TOKEN"
  }
}
```

Callback server reads config automatically.

## Troubleshooting

**Button clicks not working:**
- Check callback server is running
- Verify Feishu backend uses "long-polling" mode
- Ensure `card.action.trigger` event is subscribed

**Gateway not receiving callbacks:**
- Start Gateway: `E:\openclaw\workspace\scripts\gateway.cmd`
- Check token in `~/.openclaw\openclaw.json`

**Card display issues:**
- Use provided templates as base
- Validate JSON format
- Check required fields

## Security

**⚠️ CRITICAL: Never pass user input directly to shell commands!**

This skill includes comprehensive security guidelines. Please read [references/security-best-practices.md](references/security-best-practices.md) before implementing callback handlers.

Key security principles:
- Always validate and sanitize user input
- Use Node.js built-in APIs instead of shell commands
- Implement proper permission checks
- Prevent command injection vulnerabilities
- Use event_id for deduplication

## References

- [Security Best Practices](references/security-best-practices.md) - **READ THIS FIRST!**
- [Feishu Card Documentation](https://open.feishu.cn/document/ukTMukTMukTM/uczM3QjL3MzN04yNzcDN)
- [OpenClaw Docs](https://docs.openclaw.ai)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.0.2] - 2026-02-06

### 🔒 Security Fixes
- **CRITICAL**: Fixed arbitrary file read vulnerability in `scripts/send-card.js`
  - Added path validation to restrict `--template` parameter to allowed directories only
  - Only allows reading from `examples/` and `templates/` directories
  - Added file extension validation (only `.json` files allowed)
  - Added JSON format validation to prevent reading non-card files
  - Prevents data exfiltration via template parameter

### 🛡️ Security Improvements
- Template files must be in allowed directories: `examples/`, `templates/`
- Only `.json` files can be used as templates
- Path traversal attacks are now blocked
- Clear error messages for security violations

## [1.0.1] - 2026-02-06

### 🔒 Security Fixes
- **CRITICAL**: Fixed command injection vulnerability in callback handlers
  - Removed dangerous `exec({ command: \`rm ${file}\` })` pattern
  - Replaced with safe Node.js `fs.promises.unlink()` API
  - Added path validation to prevent directory traversal attacks
  - Added comprehensive security best practices documentation

### 📚 Documentation
- Added `references/security-best-practices.md` with detailed security guidelines
- Updated `SKILL.md` with security warnings and safe code examples
- Updated `references/gateway-integration.md` with secure callback handling patterns
- Added security comments to `examples/confirmation-card.json`

### ✅ Security Checklist
- [x] Input validation for all user-controlled data
- [x] No direct shell command execution with user input
- [x] Path normalization and workspace boundary checks
- [x] Error handling without information leakage
- [x] Security documentation and examples

## [1.0.0] - 2026-02-05

### 🎉 Initial Release
- Interactive card creation and sending
- Long-polling callback server
- Gateway integration
- Multiple card templates (confirmation, todo, poll, form)
- Comprehensive documentation

### README.md

# 🎴 Feishu Interactive Cards

Create and send interactive cards to Feishu (Lark) with buttons, forms, polls, and rich UI elements. Use when replying to Feishu messages and there is ANY uncertainty - send an interactive card instead of plain text to let users choose via buttons.

## ✨ Features

- 🎯 **Interactive Buttons** - Let users respond with clicks instead of typing
- 📝 **Forms & Inputs** - Collect structured data easily
- 📊 **Polls & Surveys** - Quick voting and feedback
- ✅ **Todo Lists** - Task management with checkboxes
- 🔄 **Auto Callbacks** - Long-polling mode (no public IP needed)
- 🔒 **Security First** - Built-in input validation and safe APIs

## 🚀 Quick Start

### 1. Install

```bash
clawhub install feishu-interactive-cards
```

### 2. Start Callback Server

```bash
cd ~/.openclaw/skills/feishu-interactive-cards/scripts
node card-callback-server.js
```

### 3. Send Your First Card

```bash
node scripts/send-card.js confirmation "Confirm delete file?" --chat-id oc_xxx
```

## 📚 Documentation

See [SKILL.md](SKILL.md) for complete documentation including:
- Card templates and examples
- Callback handling patterns
- Security best practices
- Integration guide

## 🔒 Security

**Version 1.0.2** includes critical security fixes:
- ✅ Fixed command injection vulnerability (v1.0.1)
- ✅ Fixed arbitrary file read vulnerability (v1.0.2)
- ✅ Safe file operations using Node.js APIs
- ✅ Path validation and sanitization
- ✅ Template file restrictions (only allowed directories)
- ✅ Comprehensive security documentation

See [references/security-best-practices.md](references/security-best-practices.md) for details.

## 📦 What's Included

```
feishu-interactive-cards/
├── SKILL.md                    # Main documentation
├── CHANGELOG.md                # Version history
├── examples/                   # Card templates
│   ├── confirmation-card.json
│   ├── todo-card.json
│   ├── poll-card.json
│   └── form-card.json
├── scripts/                    # Helper scripts
│   ├── card-callback-server.js
│   └── send-card.js
└── references/                 # Guides
    ├── gateway-integration.md
    ├── card-design-guide.md
    └── security-best-practices.md
```

## 🤝 Contributing

Contributions welcome! Please ensure:
- All user input is validated
- No shell command injection vulnerabilities
- Security best practices are followed

## 📄 License

MIT

## 🔗 Links

- [OpenClaw Docs](https://docs.openclaw.ai)
- [ClawHub](https://clawhub.com)
- [Feishu Open Platform](https://open.feishu.cn)

### references/card-design-guide.md

# 飞书交互式卡片设计指南

## 卡片结构

每个飞书交互式卡片由以下部分组成：

```json
{
  "config": {
    "wide_screen_mode": true  // 宽屏模式
  },
  "header": {
    "title": { "content": "标题", "tag": "plain_text" },
    "template": "blue"  // 颜色主题
  },
  "elements": [
    // 卡片内容元素
  ]
}
```

## 可用元素类型

### 1. 文本元素 (div)

```json
{
  "tag": "div",
  "text": {
    "content": "**粗体文本** 或 *斜体文本*",
    "tag": "lark_md"  // 支持 Markdown
  }
}
```

### 2. 分隔线 (hr)

```json
{
  "tag": "hr"
}
```

### 3. 按钮组 (action)

```json
{
  "tag": "action",
  "actions": [
    {
      "tag": "button",
      "text": { "content": "按钮文字", "tag": "plain_text" },
      "type": "primary",  // primary, default, danger
      "value": {
        "action": "action_name",
        "param1": "value1"
      }
    }
  ]
}
```

### 4. 表单 (form)

```json
{
  "tag": "form",
  "name": "form_name",
  "elements": [
    {
      "tag": "input",
      "name": "field_name",
      "placeholder": { "content": "提示文字", "tag": "plain_text" },
      "max_length": 100
    },
    {
      "tag": "textarea",
      "name": "field_name",
      "placeholder": { "content": "提示文字", "tag": "plain_text" },
      "rows": 3
    },
    {
      "tag": "select_static",
      "name": "field_name",
      "placeholder": { "content": "请选择", "tag": "plain_text" },
      "options": [
        { "text": { "content": "选项1", "tag": "plain_text" }, "value": "opt1" }
      ]
    }
  ]
}
```

## 颜色主题

header.template 可用值：
- `blue` - 蓝色（默认）
- `green` - 绿色（成功）
- `orange` - 橙色（警告）
- `red` - 红色（危险）
- `purple` - 紫色
- `yellow` - 黄色

## 按钮类型

button.type 可用值：
- `primary` - 主要按钮（蓝色）
- `default` - 默认按钮（白色）
- `danger` - 危险按钮（红色）

## 设计原则

### 1. 清晰的视觉层次

```json
{
  "elements": [
    {
      "tag": "div",
      "text": { "content": "**主标题**", "tag": "lark_md" }
    },
    {
      "tag": "div",
      "text": { "content": "详细说明文字", "tag": "lark_md" }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "action",
      "actions": [/* 按钮 */]
    }
  ]
}
```

### 2. 合理的按钮布局

- 每行最多 3-4 个按钮
- 主要操作使用 `primary` 类型
- 危险操作使用 `danger` 类型
- 取消操作使用 `default` 类型

### 3. 状态携带

在按钮的 `value` 中携带完整状态：

```json
{
  "tag": "button",
  "text": { "content": "确认删除", "tag": "plain_text" },
  "type": "danger",
  "value": {
    "action": "confirm_delete",
    "file_path": "/path/to/file.txt",
    "file_size": 1024,
    "timestamp": 1234567890
  }
}
```

这样回调处理时无需额外查询。

## 常见模式

### 确认对话框

```json
{
  "header": {
    "title": { "content": "⚠️ 确认操作", "tag": "plain_text" },
    "template": "orange"
  },
  "elements": [
    {
      "tag": "div",
      "text": { "content": "**确认执行此操作？**\n\n此操作不可撤销。", "tag": "lark_md" }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "✅ 确认", "tag": "plain_text" },
          "type": "danger",
          "value": { "action": "confirm" }
        },
        {
          "tag": "button",
          "text": { "content": "❌ 取消", "tag": "plain_text" },
          "type": "default",
          "value": { "action": "cancel" }
        }
      ]
    }
  ]
}
```

### 多选一

```json
{
  "header": {
    "title": { "content": "🎯 请选择", "tag": "plain_text" },
    "template": "blue"
  },
  "elements": [
    {
      "tag": "div",
      "text": { "content": "**请选择一个选项：**", "tag": "lark_md" }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "选项 A", "tag": "plain_text" },
          "type": "primary",
          "value": { "action": "select", "option": "A" }
        },
        {
          "tag": "button",
          "text": { "content": "选项 B", "tag": "plain_text" },
          "type": "primary",
          "value": { "action": "select", "option": "B" }
        },
        {
          "tag": "button",
          "text": { "content": "选项 C", "tag": "plain_text" },
          "type": "primary",
          "value": { "action": "select", "option": "C" }
        }
      ]
    }
  ]
}
```

### 进度追踪

```json
{
  "header": {
    "title": { "content": "📊 任务进度", "tag": "plain_text" },
    "template": "blue"
  },
  "elements": [
    {
      "tag": "div",
      "text": { "content": "**当前进度：** 2/5 已完成", "tag": "lark_md" }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "div",
      "text": { "content": "✅ 任务 1 - 已完成", "tag": "lark_md" }
    },
    {
      "tag": "div",
      "text": { "content": "✅ 任务 2 - 已完成", "tag": "lark_md" }
    },
    {
      "tag": "div",
      "text": { "content": "⏳ 任务 3 - 进行中", "tag": "lark_md" }
    },
    {
      "tag": "div",
      "text": { "content": "⬜ 任务 4 - 待开始", "tag": "lark_md" }
    },
    {
      "tag": "div",
      "text": { "content": "⬜ 任务 5 - 待开始", "tag": "lark_md" }
    }
  ]
}
```

## 最佳实践

### 1. 使用 Emoji 增强可读性

- ✅ 成功/确认
- ❌ 失败/取消
- ⚠️ 警告
- 📊 数据/统计
- 📋 列表/清单
- 🎯 目标/选择
- ⏳ 进行中
- ⬜ 待完成

### 2. 文字简洁明确

- ❌ "是否要执行这个操作？"
- ✅ "确认删除文件？"

### 3. 防止误操作

- 危险操作使用 `danger` 类型
- 添加二次确认
- 在文字中说明后果

### 4. 响应式设计

- 使用 `wide_screen_mode: true` 适配宽屏
- 按钮文字不要太长
- 考虑移动端显示效果

## 限制和注意事项

1. **按钮数量**：每个 action 最多 5 个按钮
2. **文字长度**：按钮文字建议不超过 10 个字符
3. **嵌套深度**：避免过深的嵌套结构
4. **表单字段**：每个表单建议不超过 10 个字段
5. **卡片大小**：整个卡片 JSON 不要超过 30KB

## 调试技巧

### 1. 使用测试脚本

```bash
node scripts/send-card.js custom --template test-card.json --chat-id oc_xxx
```

### 2. 检查 JSON 格式

使用在线 JSON 验证工具检查格式是否正确。

### 3. 查看错误日志

飞书 API 会返回详细的错误信息，注意查看。

### 4. 渐进式开发

从简单的卡片开始，逐步添加复杂功能。

### references/gateway-integration.md

# Gateway 集成说明

## 概述

回调服务器会自动将所有飞书卡片交互发送到 OpenClaw Gateway，实现 Agent 对用户交互的实时响应。

## 工作原理

```
用户点击卡片按钮
    ↓
飞书服务器（长连接）
    ↓
card-callback-server.js
    ↓
OpenClaw Gateway (/api/callback)
    ↓
Agent 处理回调
    ↓
执行操作 / 更新卡片
```

## 配置

### 1. OpenClaw 配置文件

路径：`~/.openclaw/openclaw.json`

```json
{
  "gateway": {
    "enabled": true,
    "port": 18789,
    "token": "your-gateway-token-here"
  },
  "channels": {
    "feishu": {
      "accounts": {
        "main": {
          "appId": "cli_xxx",
          "appSecret": "xxx"
        }
      }
    }
  }
}
```

### 2. 自动读取配置

回调服务器会自动从配置文件读取：
- Gateway URL（默认 `http://localhost:18789`）
- Gateway Token
- 飞书应用凭证

无需手动设置环境变量。

## 回调数据格式

### 发送到 Gateway 的数据

```json
{
  "type": "feishu_card_callback",
  "timestamp": "2026-02-06T10:30:00.000Z",
  "data": {
    "event_id": "f7984f25108f8137722bb63c...",
    "operator": {
      "tenant_key": "1b99004b5f805740",
      "user_id": "a63db8e1",
      "open_id": "ou_9da8247e845a9c8a29a458787a21725a",
      "union_id": "on_64e9b02ecbb7964d1e6ad7c4cef54434"
    },
    "action": {
      "value": {
        "action": "toggle_todo",
        "todoId": "todo1"
      },
      "tag": "button"
    },
    "context": {
      "open_message_id": "om_x100b5768...",
      "open_chat_id": "oc_f30cdd9dfc556c0399be35eb4a12b2a2"
    },
    "raw_data": { /* 完整的原始回调数据 */ }
  }
}
```

### 字段说明

- `type`: 固定为 `feishu_card_callback`
- `timestamp`: 回调时间（ISO 8601 格式）
- `data.event_id`: 飞书事件 ID（用于去重）
- `data.operator`: 操作用户信息
  - `open_id`: 用户的 Open ID
  - `user_id`: 用户 ID
  - `tenant_key`: 租户 Key
  - `union_id`: Union ID
- `data.action`: 用户执行的操作
  - `value`: 按钮的 value 字段（包含自定义数据）
  - `tag`: 元素类型（button, select, etc.）
- `data.context`: 上下文信息
  - `open_message_id`: 消息 ID（用于更新卡片）
  - `open_chat_id`: 会话 ID
- `data.raw_data`: 完整的原始回调数据

## Agent 处理回调

### 1. 监听回调事件

Agent 可以通过 Gateway 的 webhook 或轮询机制接收回调。

### 2. 解析回调数据

```javascript
// 示例：处理确认操作
const callback = /* 从 Gateway 接收的回调数据 */;

if (callback.type === 'feishu_card_callback') {
  const action = callback.data.action.value.action;
  
  switch (action) {
    case 'confirm':
      // 执行确认操作
      await handleConfirm(callback);
      break;
    
    case 'cancel':
      // 执行取消操作
      await handleCancel(callback);
      break;
    
    case 'toggle_todo':
      // 切换任务状态
      await handleToggleTodo(callback);
      break;
    
    default:
      console.log('未知操作:', action);
  }
}
```

### 3. 更新卡片

使用飞书 API 更新原卡片：

```javascript
async function updateCard(messageId, newCard) {
  const token = await getTenantAccessToken();
  
  await axios.patch(
    `https://open.feishu.cn/open-apis/im/v1/messages/${messageId}`,
    {
      content: JSON.stringify(newCard)
    },
    {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    }
  );
}
```

### 4. 发送新消息

也可以发送新消息而不是更新原卡片：

```javascript
async function sendFollowUpMessage(chatId, message) {
  const token = await getTenantAccessToken();
  
  await axios.post(
    'https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id',
    {
      receive_id: chatId,
      msg_type: 'text',
      content: JSON.stringify({ text: message })
    },
    {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    }
  );
}
```

## 常见回调场景

### 1. 确认操作

**发送卡片：**
```json
{
  "tag": "button",
  "text": { "content": "✅ 确认删除", "tag": "plain_text" },
  "type": "danger",
  "value": {
    "action": "confirm_delete",
    "file_path": "/path/to/file.txt"
  }
}
```

**处理回调：**
```javascript
if (action.value.action === 'confirm_delete') {
  const filePath = action.value.file_path;
  
  // ⚠️ 安全警告：永远不要直接将用户输入传递给 shell 命令！
  // ❌ 错误示例：await exec({ command: `rm "${filePath}"` });
  // 攻击者可以注入："; rm -rf / #" 来执行任意命令
  
  // ✅ 正确做法：使用 Node.js fs API
  const fs = require('fs').promises;
  const path = require('path');
  
  try {
    // 1. 验证路径（防止目录遍历攻击）
    const safePath = path.resolve(filePath);
    const workspaceRoot = process.cwd();
    
    if (!safePath.startsWith(workspaceRoot)) {
      throw new Error('路径超出工作区范围');
    }
    
    // 2. 检查文件是否存在
    await fs.access(safePath);
    
    // 3. 使用 fs API 删除（安全）
    await fs.unlink(safePath);
    
    // 4. 更新卡片
    await updateCard(messageId, {
      header: { title: "✅ 删除成功", template: "green" },
      elements: [
        { tag: "div", text: { content: `文件 ${path.basename(safePath)} 已删除`, tag: "lark_md" } }
      ]
    });
  } catch (error) {
    // 5. 错误处理
    await updateCard(messageId, {
      header: { title: "❌ 删除失败", template: "red" },
      elements: [
        { tag: "div", text: { content: `错误：${error.message}`, tag: "lark_md" } }
      ]
    });
  }
}
```

### 2. 任务切换

**发送卡片：**
```json
{
  "tag": "button",
  "text": { "content": "⬜ 完成项目报告", "tag": "plain_text" },
  "type": "primary",
  "value": {
    "action": "toggle_todo",
    "todoId": "todo1",
    "currentState": false
  }
}
```

**处理回调：**
```javascript
if (action.value.action === 'toggle_todo') {
  const todoId = action.value.todoId;
  const newState = !action.value.currentState;
  
  // 更新任务状态
  await updateTodoState(todoId, newState);
  
  // 更新卡片（切换按钮状态）
  const buttonText = newState ? "✅ 完成项目报告" : "⬜ 完成项目报告";
  await updateCard(messageId, {
    /* 更新后的卡片 */
  });
}
```

### 3. 表单提交

**发送卡片：**
```json
{
  "tag": "form",
  "name": "user_form",
  "elements": [
    {
      "tag": "input",
      "name": "name",
      "placeholder": { "content": "请输入姓名", "tag": "plain_text" }
    }
  ]
}
```

**处理回调：**
```javascript
if (action.value.action === 'submit_form') {
  const formData = callback.data.action.form_value;
  
  // 处理表单数据
  const name = formData.name;
  const email = formData.email;
  
  // 保存数据
  await saveUserData({ name, email });
  
  // 更新卡片
  await updateCard(messageId, {
    header: { title: "✅ 提交成功", template: "green" },
    elements: [
      { tag: "div", text: { content: "感谢您的提交！", tag: "lark_md" } }
    ]
  });
}
```

### 4. 投票

**发送卡片：**
```json
{
  "tag": "button",
  "text": { "content": "🎳 保龄球", "tag": "plain_text" },
  "type": "default",
  "value": {
    "action": "vote",
    "option": "bowling",
    "pollId": "poll_123"
  }
}
```

**处理回调：**
```javascript
if (action.value.action === 'vote') {
  const option = action.value.option;
  const pollId = action.value.pollId;
  const userId = callback.data.operator.user_id;
  
  // 记录投票
  await recordVote(pollId, userId, option);
  
  // 获取最新投票结果
  const results = await getPollResults(pollId);
  
  // 更新卡片显示结果
  await updateCard(messageId, {
    /* 显示投票结果的卡片 */
  });
}
```

## 错误处理

### 1. Gateway 未运行

回调服务器会静默跳过，不影响卡片功能：

```
⚠️ Gateway 未运行，跳过发送
```

### 2. Token 验证失败

检查配置文件中的 Token 是否正确：

```bash
type %USERPROFILE%\.openclaw\openclaw.json
```

### 3. 超时处理

发送到 Gateway 有 3 秒超时限制，超时会静默失败。

## 调试技巧

### 1. 查看回调日志

回调服务器会打印详细日志：

```
📨 收到卡片回调 | 操作者: ou_xxx | 操作: toggle_todo
✅ 已发送到 Gateway
✅ 响应成功
```

### 2. 测试回调

使用测试脚本模拟回调：

```bash
node scripts/test.js
```

### 3. 检查 Gateway 日志

查看 Gateway 是否收到回调数据。

## 性能优化

### 1. 异步处理

回调处理应该快速响应，耗时操作放到后台：

```javascript
// ❌ 错误：同步等待
await longRunningTask();
await updateCard(messageId, result);

// ✅ 正确：异步处理
updateCard(messageId, { content: "处理中..." });
longRunningTask().then(result => {
  updateCard(messageId, result);
});
```

### 2. 去重机制

回调服务器已内置去重（3 秒内重复请求会被忽略）。

### 3. 批量操作

多个相关操作可以合并处理。

## 安全考虑

### 1. Token 保密

确保 Gateway Token 不要泄露：
- 不要提交到版本控制
- 不要在日志中打印
- 使用环境变量或配置文件

### 2. 验证用户权限

在处理回调时验证用户是否有权限执行操作：

```javascript
if (!hasPermission(callback.data.operator.user_id, action)) {
  await updateCard(messageId, {
    header: { title: "❌ 权限不足", template: "red" },
    elements: [
      { tag: "div", text: { content: "您没有权限执行此操作", tag: "lark_md" } }
    ]
  });
  return;
}
```

### 3. 防止重放攻击

使用 event_id 去重，防止重复处理同一个回调。

## 参考资源

- [OpenClaw Gateway 文档](https://docs.openclaw.ai/gateway)
- [飞书开放平台 - 事件订阅](https://open.feishu.cn/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)
- [飞书开放平台 - 长连接模式](https://open.feishu.cn/document/ukTMukTMukTM/uYjNwUjL2YDM14iN2ATN)

### references/security-best-practices.md

# 安全最佳实践

## 核心原则

**永远不要将用户输入直接传递给 shell 命令或文件系统操作！**

这是最常见也是最危险的安全漏洞之一。

## 常见安全漏洞

### 1. 命令注入漏洞

#### ❌ 危险示例

```javascript
// 用户输入："; rm -rf / #"
const userInput = callback.data.action.value.file;
await exec({ command: `rm ${userInput}` });
// 实际执行：rm ; rm -rf / #
// 结果：删除整个系统！
```

### ✅ 安全做法

```javascript
// 使用 Node.js 内置 API
const fs = require('fs').promises;
const path = require('path');

const userInput = callback.data.action.value.file;

// 1. 验证和规范化路径
const safePath = path.resolve(userInput);

// 2. 检查路径是否在允许的范围内
const workspaceRoot = process.cwd();
if (!safePath.startsWith(workspaceRoot)) {
  throw new Error('路径超出工作区范围');
}

// 3. 使用安全的 API
await fs.unlink(safePath);
```

### 2. 任意文件读取漏洞

#### ❌ 危险示例

```javascript
// 用户输入："/etc/passwd" 或 "~/.ssh/id_rsa"
const templatePath = args['--template'];
const content = fs.readFileSync(templatePath, 'utf8');
// 攻击者可以读取系统中的任意文件！
```

#### ✅ 安全做法

```javascript
const path = require('path');
const fs = require('fs');

const templatePath = args['--template'];

// 1. 规范化路径
const resolvedPath = path.resolve(templatePath);

// 2. 定义允许的目录白名单
const allowedDirs = [
  path.join(__dirname, '..', 'examples'),
  path.join(__dirname, '..', 'templates')
];

// 3. 检查路径是否在白名单内
const isAllowed = allowedDirs.some(dir => resolvedPath.startsWith(dir));

if (!isAllowed) {
  throw new Error('路径不在允许的目录范围内');
}

// 4. 检查文件扩展名
const ext = path.extname(resolvedPath).toLowerCase();
const allowedExtensions = ['.json', '.txt', '.md'];
if (!allowedExtensions.includes(ext)) {
  throw new Error('不支持的文件类型');
}

// 5. 安全读取
const content = fs.readFileSync(resolvedPath, 'utf8');
```

## 输入验证

### 文件路径验证

```javascript
function validateFilePath(userPath) {
  const path = require('path');
  
  // 1. 规范化路径（解析 ../ 等）
  const normalized = path.resolve(userPath);
  
  // 2. 检查是否在工作区内
  const workspace = process.cwd();
  if (!normalized.startsWith(workspace)) {
    throw new Error('路径超出工作区范围');
  }
  
  // 3. 检查是否包含危险字符
  if (/[;&|`$()]/.test(userPath)) {
    throw new Error('路径包含非法字符');
  }
  
  // 4. 检查文件扩展名（如果需要）
  const allowedExtensions = ['.txt', '.md', '.json'];
  const ext = path.extname(normalized);
  if (!allowedExtensions.includes(ext)) {
    throw new Error('不支持的文件类型');
  }
  
  return normalized;
}
```

### 用户 ID 验证

```javascript
function validateUserId(userId) {
  // 检查格式（飞书 user_id 通常是字母数字）
  if (!/^[a-zA-Z0-9_-]+$/.test(userId)) {
    throw new Error('无效的用户 ID');
  }
  
  return userId;
}
```

### 数值验证

```javascript
function validateNumber(value, min, max) {
  const num = parseInt(value, 10);
  
  if (isNaN(num)) {
    throw new Error('无效的数字');
  }
  
  if (num < min || num > max) {
    throw new Error(`数字必须在 ${min} 到 ${max} 之间`);
  }
  
  return num;
}
```

## 权限控制

### 检查用户权限

```javascript
async function checkPermission(userId, action) {
  // 从配置或数据库加载权限
  const permissions = await loadUserPermissions(userId);
  
  if (!permissions.includes(action)) {
    throw new Error('权限不足');
  }
}

// 使用示例
if (callback.data.action.value.action === 'delete_file') {
  const userId = callback.data.operator.user_id;
  
  try {
    await checkPermission(userId, 'file.delete');
    // 执行删除操作
  } catch (error) {
    await updateCard(messageId, {
      header: { title: "❌ 权限不足", template: "red" },
      elements: [
        { tag: "div", text: { content: "您没有权限删除文件", tag: "lark_md" } }
      ]
    });
  }
}
```

### 管理员白名单

```javascript
const ADMIN_USERS = [
  'ou_xxx', // 管理员 1
  'ou_yyy'  // 管理员 2
];

function isAdmin(userId) {
  return ADMIN_USERS.includes(userId);
}

// 使用示例
if (callback.data.action.value.action === 'system_restart') {
  if (!isAdmin(callback.data.operator.open_id)) {
    await updateCard(messageId, {
      header: { title: "❌ 权限不足", template: "red" },
      elements: [
        { tag: "div", text: { content: "只有管理员可以重启系统", tag: "lark_md" } }
      ]
    });
    return;
  }
  
  // 执行重启
}
```

## 防止重放攻击

### 使用 event_id 去重

```javascript
const processedEvents = new Set();

function handleCallback(callback) {
  const eventId = callback.data.event_id;
  
  // 检查是否已处理
  if (processedEvents.has(eventId)) {
    console.log('重复事件，跳过');
    return;
  }
  
  // 标记为已处理
  processedEvents.add(eventId);
  
  // 清理旧事件（保留最近 1000 个）
  if (processedEvents.size > 1000) {
    const oldest = Array.from(processedEvents)[0];
    processedEvents.delete(oldest);
  }
  
  // 处理回调
  // ...
}
```

### 时间戳验证

```javascript
function validateTimestamp(timestamp, maxAgeSeconds = 300) {
  const now = Date.now();
  const eventTime = new Date(timestamp).getTime();
  const age = (now - eventTime) / 1000;
  
  if (age > maxAgeSeconds) {
    throw new Error('事件已过期');
  }
  
  if (age < -60) {
    throw new Error('事件时间异常（未来时间）');
  }
}

// 使用示例
try {
  validateTimestamp(callback.timestamp);
  // 处理回调
} catch (error) {
  console.log('时间戳验证失败:', error.message);
  return;
}
```

## 敏感信息保护

### 不要在卡片中显示敏感信息

```javascript
// ❌ 错误：显示完整路径
await updateCard(messageId, {
  elements: [
    { tag: "div", text: { content: `文件路径：/home/user/.ssh/id_rsa`, tag: "lark_md" } }
  ]
});

// ✅ 正确：只显示文件名
const path = require('path');
await updateCard(messageId, {
  elements: [
    { tag: "div", text: { content: `文件名：${path.basename(filePath)}`, tag: "lark_md" } }
  ]
});
```

### 不要在日志中打印敏感信息

```javascript
// ❌ 错误
console.log('用户密码:', password);
console.log('API Token:', token);

// ✅ 正确
console.log('用户密码: [已隐藏]');
console.log('API Token: [已隐藏]');
```

### 使用环境变量存储密钥

```javascript
// ❌ 错误：硬编码
const API_KEY = 'sk_live_xxx';

// ✅ 正确：环境变量
const API_KEY = process.env.API_KEY;

if (!API_KEY) {
  throw new Error('API_KEY 未设置');
}
```

## 错误处理

### 不要泄露内部错误信息

```javascript
// ❌ 错误：暴露内部错误
try {
  await someOperation();
} catch (error) {
  await updateCard(messageId, {
    elements: [
      { tag: "div", text: { content: `错误：${error.stack}`, tag: "lark_md" } }
    ]
  });
}

// ✅ 正确：显示友好的错误信息
try {
  await someOperation();
} catch (error) {
  console.error('内部错误:', error); // 记录到日志
  
  await updateCard(messageId, {
    elements: [
      { tag: "div", text: { content: "操作失败，请稍后重试", tag: "lark_md" } }
    ]
  });
}
```

## 速率限制

### 防止滥用

```javascript
const userRequestCounts = new Map();

function checkRateLimit(userId, maxRequests = 10, windowSeconds = 60) {
  const now = Date.now();
  const userRequests = userRequestCounts.get(userId) || [];
  
  // 清理过期请求
  const validRequests = userRequests.filter(time => now - time < windowSeconds * 1000);
  
  // 检查是否超过限制
  if (validRequests.length >= maxRequests) {
    throw new Error('请求过于频繁，请稍后再试');
  }
  
  // 记录新请求
  validRequests.push(now);
  userRequestCounts.set(userId, validRequests);
}

// 使用示例
try {
  checkRateLimit(callback.data.operator.user_id);
  // 处理回调
} catch (error) {
  await updateCard(messageId, {
    header: { title: "⚠️ 请求过于频繁", template: "orange" },
    elements: [
      { tag: "div", text: { content: error.message, tag: "lark_md" } }
    ]
  });
}
```

## 安全检查清单

在发布技能前，请确保：

- [ ] 所有用户输入都经过验证
- [ ] 没有直接将用户输入传递给 shell 命令
- [ ] 文件路径经过规范化和范围检查
- [ ] 使用目录白名单限制文件访问
- [ ] 文件扩展名经过验证
- [ ] 实现了权限控制
- [ ] 使用 event_id 防止重放攻击
- [ ] 敏感信息不会泄露到卡片或日志
- [ ] 错误信息不会暴露内部实现
- [ ] 实现了速率限制
- [ ] 使用环境变量存储密钥
- [ ] 代码经过安全审计

## 已知漏洞修复历史

### v1.0.2 (2026-02-06)
- **修复**: 任意文件读取漏洞
- **位置**: `scripts/send-card.js` 的 `--template` 参数
- **影响**: 攻击者可以读取系统中的任意文件并发送到飞书
- **修复方案**: 添加目录白名单、文件扩展名验证、JSON 格式验证

### v1.0.1 (2026-02-06)
- **修复**: 命令注入漏洞
- **位置**: `references/gateway-integration.md` 和 `SKILL.md` 的示例代码
- **影响**: 攻击者可以通过文件路径参数执行任意命令
- **修复方案**: 使用 Node.js fs API 替代 shell 命令，添加路径验证

## 参考资源

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Node.js Security Best Practices](https://nodejs.org/en/docs/guides/security/)
- [飞书开放平台安全指南](https://open.feishu.cn/document/home/security-guide)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leecyang",
  "slug": "feishu-interactive-cards",
  "displayName": "Feishu Interactive Cards",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770386690427,
    "commit": "https://github.com/openclaw/skills/commit/92eb945ff71467870bddaeb5d000359a676125f8"
  },
  "history": []
}
```

### examples/confirmation-card.json

```json
{
  "config": { "wide_screen_mode": true },
  "header": {
    "title": { "content": "⚠️ 确认操作", "tag": "plain_text" },
    "template": "orange"
  },
  "elements": [
    {
      "tag": "div",
      "text": {
        "content": "**确认删除文件 test.txt？**\n\n此操作不可撤销。\n\n⚠️ **安全提示**：文件路径会在服务端进行验证，确保只能删除工作区内的文件。",
        "tag": "lark_md"
      }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "✅ 确认", "tag": "plain_text" },
          "type": "danger",
          "value": { 
            "action": "confirm", 
            "operation": "delete_file", 
            "file": "test.txt",
            "comment": "⚠️ SECURITY: This file path will be validated on the server side. Never pass user input directly to shell commands!"
          }
        },
        {
          "tag": "button",
          "text": { "content": "❌ 取消", "tag": "plain_text" },
          "type": "default",
          "value": { "action": "cancel" }
        }
      ]
    }
  ]
}
```

### examples/form-card.json

```json
{
  "config": { "wide_screen_mode": true },
  "header": {
    "title": { "content": "📝 信息收集", "tag": "plain_text" },
    "template": "blue"
  },
  "elements": [
    {
      "tag": "div",
      "text": {
        "content": "**请填写以下信息**",
        "tag": "lark_md"
      }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "form",
      "name": "user_form",
      "elements": [
        {
          "tag": "div",
          "text": { "content": "**姓名**", "tag": "lark_md" }
        },
        {
          "tag": "input",
          "name": "name",
          "placeholder": { "content": "请输入姓名", "tag": "plain_text" },
          "max_length": 50
        },
        {
          "tag": "div",
          "text": { "content": "", "tag": "plain_text" }
        },
        {
          "tag": "div",
          "text": { "content": "**邮箱**", "tag": "lark_md" }
        },
        {
          "tag": "input",
          "name": "email",
          "placeholder": { "content": "请输入邮箱", "tag": "plain_text" },
          "max_length": 100
        },
        {
          "tag": "div",
          "text": { "content": "", "tag": "plain_text" }
        },
        {
          "tag": "div",
          "text": { "content": "**部门**", "tag": "lark_md" }
        },
        {
          "tag": "select_static",
          "name": "department",
          "placeholder": { "content": "选择部门", "tag": "plain_text" },
          "options": [
            { "text": { "content": "技术部", "tag": "plain_text" }, "value": "tech" },
            { "text": { "content": "产品部", "tag": "plain_text" }, "value": "product" },
            { "text": { "content": "运营部", "tag": "plain_text" }, "value": "operations" },
            { "text": { "content": "市场部", "tag": "plain_text" }, "value": "marketing" }
          ]
        },
        {
          "tag": "div",
          "text": { "content": "", "tag": "plain_text" }
        },
        {
          "tag": "div",
          "text": { "content": "**备注**", "tag": "lark_md" }
        },
        {
          "tag": "textarea",
          "name": "notes",
          "placeholder": { "content": "其他信息（可选）", "tag": "plain_text" },
          "max_length": 500,
          "rows": 3
        }
      ]
    },
    {
      "tag": "hr"
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "✅ 提交", "tag": "plain_text" },
          "type": "primary",
          "value": { "action": "submit_form" }
        },
        {
          "tag": "button",
          "text": { "content": "❌ 取消", "tag": "plain_text" },
          "type": "default",
          "value": { "action": "cancel" }
        }
      ]
    }
  ]
}
```

### examples/poll-card.json

```json
{
  "config": { "wide_screen_mode": true },
  "header": {
    "title": { "content": "📊 团队投票", "tag": "plain_text" },
    "template": "purple"
  },
  "elements": [
    {
      "tag": "div",
      "text": {
        "content": "**本周团建活动选择**\n\n请投票选择你最想参加的活动：",
        "tag": "lark_md"
      }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "🎳 保龄球", "tag": "plain_text" },
          "type": "default",
          "value": { "action": "vote", "option": "bowling" }
        },
        {
          "tag": "button",
          "text": { "content": "🎬 看电影", "tag": "plain_text" },
          "type": "default",
          "value": { "action": "vote", "option": "movie" }
        },
        {
          "tag": "button",
          "text": { "content": "🍕 聚餐", "tag": "plain_text" },
          "type": "default",
          "value": { "action": "vote", "option": "dinner" }
        }
      ]
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "🏃 户外运动", "tag": "plain_text" },
          "type": "default",
          "value": { "action": "vote", "option": "outdoor" }
        },
        {
          "tag": "button",
          "text": { "content": "🎮 电竞", "tag": "plain_text" },
          "type": "default",
          "value": { "action": "vote", "option": "gaming" }
        },
        {
          "tag": "button",
          "text": { "content": "📊 查看结果", "tag": "plain_text" },
          "type": "primary",
          "value": { "action": "view_poll_results" }
        }
      ]
    }
  ]
}
```

### examples/todo-card.json

```json
{
  "config": { "wide_screen_mode": true },
  "header": {
    "title": { "content": "📋 今日任务清单", "tag": "plain_text" },
    "template": "blue"
  },
  "elements": [
    {
      "tag": "div",
      "text": {
        "content": "**今日任务** (0/3 已完成)",
        "tag": "lark_md"
      }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "div",
      "text": {
        "content": "**🔴 高优先级**",
        "tag": "lark_md"
      }
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "⬜ 完成项目报告", "tag": "plain_text" },
          "type": "primary",
          "value": { 
            "action": "toggle_todo", 
            "todoId": "todo1",
            "todos": [
              { "id": "todo1", "text": "完成项目报告", "completed": false, "priority": "high" },
              { "id": "todo2", "text": "回复客户邮件", "completed": false, "priority": "high" },
              { "id": "todo3", "text": "准备周会材料", "completed": false, "priority": "medium" }
            ]
          }
        }
      ]
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "⬜ 回复客户邮件", "tag": "plain_text" },
          "type": "primary",
          "value": { 
            "action": "toggle_todo", 
            "todoId": "todo2",
            "todos": [
              { "id": "todo1", "text": "完成项目报告", "completed": false, "priority": "high" },
              { "id": "todo2", "text": "回复客户邮件", "completed": false, "priority": "high" },
              { "id": "todo3", "text": "准备周会材料", "completed": false, "priority": "medium" }
            ]
          }
        }
      ]
    },
    {
      "tag": "div",
      "text": { "content": "", "tag": "plain_text" }
    },
    {
      "tag": "div",
      "text": {
        "content": "**🟡 中优先级**",
        "tag": "lark_md"
      }
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "⬜ 准备周会材料", "tag": "plain_text" },
          "type": "primary",
          "value": { 
            "action": "toggle_todo", 
            "todoId": "todo3",
            "todos": [
              { "id": "todo1", "text": "完成项目报告", "completed": false, "priority": "high" },
              { "id": "todo2", "text": "回复客户邮件", "completed": false, "priority": "high" },
              { "id": "todo3", "text": "准备周会材料", "completed": false, "priority": "medium" }
            ]
          }
        }
      ]
    },
    {
      "tag": "hr"
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": { "content": "✅ 全部完成", "tag": "plain_text" },
          "type": "primary",
          "value": { 
            "action": "complete_all_todos",
            "todos": [
              { "id": "todo1", "text": "完成项目报告", "completed": false, "priority": "high" },
              { "id": "todo2", "text": "回复客户邮件", "completed": false, "priority": "high" },
              { "id": "todo3", "text": "准备周会材料", "completed": false, "priority": "medium" }
            ]
          }
        },
        {
          "tag": "button",
          "text": { "content": "🔄 重置全部", "tag": "plain_text" },
          "type": "default",
          "value": { 
            "action": "reset_all_todos",
            "todos": [
              { "id": "todo1", "text": "完成项目报告", "completed": false, "priority": "high" },
              { "id": "todo2", "text": "回复客户邮件", "completed": false, "priority": "high" },
              { "id": "todo3", "text": "准备周会材料", "completed": false, "priority": "medium" }
            ]
          }
        }
      ]
    },
    {
      "tag": "note",
      "elements": [
        {
          "tag": "plain_text",
          "content": "💡 提示：点击任务可以切换完成状态"
        }
      ]
    }
  ]
}
```

### package.json

```json
{
  "name": "feishu-interactive-cards",
  "version": "1.0.2",
  "description": "Create and send interactive cards to Feishu (Lark) with buttons, forms, polls, and rich UI elements. Automatically handles callbacks via long-polling connection.",
  "keywords": [
    "feishu",
    "lark",
    "interactive-cards",
    "openclaw",
    "skill",
    "callback",
    "buttons",
    "forms",
    "polls"
  ],
  "author": "yangyang",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/yourusername/feishu-interactive-cards.git"
  },
  "openclaw": {
    "skillVersion": "1.0.1",
    "requires": {
      "bins": ["node"],
      "channels": ["feishu"]
    },
    "emoji": "🎴"
  }
}
```

### scripts/card-callback-server.js

```javascript
const lark = require('@larksuiteoapi/node-sdk');
const axios = require('axios');
const fs = require('fs');
const path = require('path');
const os = require('os');

// 从 OpenClaw 配置文件读取飞书配置
function loadFeishuConfig() {
  try {
    const configPath = path.join(os.homedir(), '.openclaw', 'openclaw.json');
    
    if (fs.existsSync(configPath)) {
      const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
      
      const feishuConfig = config.channels?.feishu?.accounts?.main;
      if (feishuConfig) {
        return {
          appId: feishuConfig.appId,
          appSecret: feishuConfig.appSecret
        };
      }
    }
  } catch (error) {
    console.error('⚠️ 无法读取飞书配置:', error.message);
  }
  
  // 如果配置文件不存在，尝试从环境变量读取
  return {
    appId: process.env.FEISHU_APP_ID || '',
    appSecret: process.env.FEISHU_APP_SECRET || ''
  };
}

// 从 OpenClaw 配置文件读取 Gateway 配置
function loadGatewayConfig() {
  try {
    const configPath = path.join(os.homedir(), '.openclaw', 'openclaw.json');
    
    if (fs.existsSync(configPath)) {
      const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
      
      return {
        url: process.env.OPENCLAW_GATEWAY_URL || config.gateway?.url || `http://localhost:${config.gateway?.port || 18789}`,
        token: process.env.OPENCLAW_GATEWAY_TOKEN || config.gateway?.token || '',
        enabled: config.gateway?.enabled !== false // 默认启用
      };
    }
  } catch (error) {
    console.log('⚠️ 无法读取 OpenClaw 配置:', error.message);
  }
  
  // 返回默认配置
  return {
    url: process.env.OPENCLAW_GATEWAY_URL || 'http://localhost:18789',
    token: process.env.OPENCLAW_GATEWAY_TOKEN || '',
    enabled: false
  };
}

// OpenClaw Gateway 配置
const GATEWAY_CONFIG = loadGatewayConfig();
const GATEWAY_URL = GATEWAY_CONFIG.url;
const GATEWAY_TOKEN = GATEWAY_CONFIG.token;
const GATEWAY_ENABLED = GATEWAY_CONFIG.enabled && GATEWAY_TOKEN;

console.log('🔧 初始化飞书卡片回调服务器...\n');
console.log('📡 Gateway URL:', GATEWAY_URL);
console.log('🔑 Gateway Token:', GATEWAY_TOKEN ? '已配置 ✅' : '未配置 ⚠️');
console.log('🔌 Gateway 集成:', GATEWAY_ENABLED ? '已启用 ✅' : '已禁用 ⚠️');
console.log('');

// 向 OpenClaw Gateway 发送回调信息
async function sendToGateway(callbackData) {
  if (!GATEWAY_ENABLED) {
    return; // 静默跳过
  }

  try {
    const payload = {
      type: 'feishu_card_callback',
      timestamp: new Date().toISOString(),
      data: callbackData
    };

    await axios.post(`${GATEWAY_URL}/api/callback`, payload, {
      headers: {
        'Authorization': `Bearer ${GATEWAY_TOKEN}`,
        'Content-Type': 'application/json'
      },
      timeout: 3000 // 3秒超时
    });

    console.log('✅ 已发送到 Gateway');
  } catch (error) {
    // 静默失败，不影响主流程
    if (error.code === 'ECONNREFUSED') {
      console.log('⚠️ Gateway 未运行');
    } else if (error.response?.status === 401) {
      console.log('⚠️ Gateway Token 验证失败');
    } else {
      console.log('⚠️ 发送到 Gateway 失败:', error.message);
    }
  }
}


// 请求去重 - 防止快速重复点击
const requestCache = new Map();
const REQUEST_CACHE_TTL = 3000; // 3秒内的重复请求将被忽略

function isDuplicateRequest(eventId, actionValue) {
  const key = `${eventId}_${JSON.stringify(actionValue)}`;
  const now = Date.now();
  
  if (requestCache.has(key)) {
    const timestamp = requestCache.get(key);
    if (now - timestamp < REQUEST_CACHE_TTL) {
      return true; // 重复请求
    }
  }
  
  requestCache.set(key, now);
  
  // 清理过期的缓存
  for (const [k, v] of requestCache.entries()) {
    if (now - v > REQUEST_CACHE_TTL) {
      requestCache.delete(k);
    }
  }
  
  return false;
}

// 验证响应格式
function validateResponse(response) {
  if (!response) return false;
  
  // toast 是可选的
  if (response.toast) {
    if (!response.toast.type || !response.toast.content) {
      console.error('❌ Toast 格式错误');
      return false;
    }
  }
  
  // card 是可选的，但如果存在必须格式正确
  if (response.card) {
    if (response.card.type !== 'raw' || !response.card.data) {
      console.error('❌ Card 格式错误');
      return false;
    }
  }
  
  return true;
}

// 创建安全的响应包装器
function createSafeResponse(response) {
  try {
    if (!validateResponse(response)) {
      console.error('❌ 响应验证失败，返回默认响应');
      return {
        toast: {
          type: 'info',
          content: '操作成功'
        }
      };
    }
    return response;
  } catch (error) {
    console.error('❌ 创建响应时出错:', error);
    return {
      toast: {
        type: 'error',
        content: '操作失败，请重试'
      }
    };
  }
}


// 辅助函数：格式化满意度文本
function getSatisfactionText(value) {
  const map = {
    'very_satisfied': '😄 非常满意',
    'satisfied': '🙂 满意',
    'neutral': '😐 一般',
    'dissatisfied': '😞 不满意',
    'very_dissatisfied': '😡 非常不满意'
  };
  return map[value] || '未选择';
}

// 辅助函数：格式化功能列表
function getFeaturesText(features) {
  if (!features) return '未选择';
  
  const map = {
    'analytics': '📊 数据分析',
    'recommendation': '🤖 智能推荐',
    'chat': '💬 即时通讯',
    'file_management': '📁 文件管理',
    'notifications': '🔔 消息提醒',
    'ui_design': '🎨 界面设计'
  };
  
  // 如果是数组（多选）
  if (Array.isArray(features)) {
    return features.map(f => map[f] || f).join('、');
  }
  
  // 如果是字符串（单选）
  return map[features] || features;
}

// 辅助函数：格式化投票选项
function getVoteOptionText(option) {
  const map = {
    'bowling': '🎳 保龄球',
    'movie': '🎬 看电影',
    'dinner': '🍕 聚餐',
    'outdoor': '🏃 户外运动',
    'gaming': '🎮 电竞'
  };
  return map[option] || option;
}

// 辅助函数：格式化会议室
function getRoomText(room) {
  const map = {
    'A301': '🏢 A座301（10人）',
    'A302': '🏢 A座302（20人）',
    'B201': '🏢 B座201（50人）',
    'B202': '🏢 B座202（100人）'
  };
  return map[room] || room;
}

// 辅助函数：格式化推荐意愿
function getRecommendText(value) {
  const map = {
    'very_likely': '👍 非常愿意',
    'likely': '🙂 愿意',
    'neutral': '😐 不确定',
    'unlikely': '😞 不太愿意',
    'very_unlikely': '👎 完全不愿意'
  };
  return map[value] || '未选择';
}

// 辅助函数：创建标准卡片结构
function createCard(header, elements) {
  return {
    type: 'raw',
    data: {
      config: { wide_screen_mode: true },
      header: {
        title: { content: header.title, tag: "plain_text" },
        template: header.template || "blue"
      },
      elements: elements
    }
  };
}

// 辅助函数：创建标准响应
function createResponse(toast, card) {
  const response = {};
  
  if (toast) {
    response.toast = {
      type: toast.type || 'info',
      content: toast.content
    };
  }
  
  if (card) {
    response.card = card;
  }
  
  return response;
}

// 辅助函数：创建 TODO 卡片响应
function createTodoCardResponse(todos) {
  // 统计信息
  const total = todos.length;
  const completed = todos.filter(t => t.completed).length;
  const progress = total > 0 ? Math.round((completed / total) * 100) : 0;
  
  // 按优先级分组
  const highPriority = todos.filter(t => t.priority === 'high');
  const mediumPriority = todos.filter(t => t.priority === 'medium');
  const lowPriority = todos.filter(t => t.priority === 'low');
  
  const elements = [
    {
      tag: "div",
      text: {
        content: `**今日任务清单** 📋\n\n进度：${completed}/${total} 已完成 (${progress}%)`,
        tag: "lark_md"
      }
    },
    {
      tag: "hr"
    }
  ];
  
  // 添加高优先级任务
  if (highPriority.length > 0) {
    elements.push({
      tag: "div",
      text: {
        content: "**🔴 高优先级**",
        tag: "lark_md"
      }
    });
    
    highPriority.forEach(todo => {
      elements.push({
        tag: "action",
        actions: [
          {
            tag: "button",
            text: { 
              content: todo.completed ? `✅ ${todo.text}` : `⬜ ${todo.text}`, 
              tag: "plain_text" 
            },
            type: todo.completed ? "default" : "primary",
            value: { 
              action: "toggle_todo", 
              todoId: todo.id,
              todos: todos
            }
          }
        ]
      });
    });
    
    elements.push({
      tag: "div",
      text: { content: "", tag: "plain_text" }
    });
  }
  
  // 添加中优先级任务
  if (mediumPriority.length > 0) {
    elements.push({
      tag: "div",
      text: {
        content: "**🟡 中优先级**",
        tag: "lark_md"
      }
    });
    
    mediumPriority.forEach(todo => {
      elements.push({
        tag: "action",
        actions: [
          {
            tag: "button",
            text: { 
              content: todo.completed ? `✅ ${todo.text}` : `⬜ ${todo.text}`, 
              tag: "plain_text" 
            },
            type: todo.completed ? "default" : "primary",
            value: { 
              action: "toggle_todo", 
              todoId: todo.id,
              todos: todos
            }
          }
        ]
      });
    });
    
    elements.push({
      tag: "div",
      text: { content: "", tag: "plain_text" }
    });
  }
  
  // 添加低优先级任务
  if (lowPriority.length > 0) {
    elements.push({
      tag: "div",
      text: {
        content: "**🟢 低优先级**",
        tag: "lark_md"
      }
    });
    
    lowPriority.forEach(todo => {
      elements.push({
        tag: "action",
        actions: [
          {
            tag: "button",
            text: { 
              content: todo.completed ? `✅ ${todo.text}` : `⬜ ${todo.text}`, 
              tag: "plain_text" 
            },
            type: todo.completed ? "default" : "primary",
            value: { 
              action: "toggle_todo", 
              todoId: todo.id,
              todos: todos
            }
          }
        ]
      });
    });
  }
  
  // 添加操作按钮
  elements.push(
    {
      tag: "hr"
    },
    {
      tag: "action",
      actions: [
        {
          tag: "button",
          text: { content: "✅ 全部完成", tag: "plain_text" },
          type: "primary",
          value: { action: "complete_all_todos", todos: todos }
        },
        {
          tag: "button",
          text: { content: "🔄 重置全部", tag: "plain_text" },
          type: "default",
          value: { action: "reset_all_todos", todos: todos }
        },
        {
          tag: "button",
          text: { content: "🗑️ 清除已完成", tag: "plain_text" },
          type: "danger",
          value: { action: "clear_completed_todos", todos: todos }
        }
      ]
    },
    {
      tag: "note",
      elements: [
        {
          tag: "plain_text",
          content: "💡 提示：点击任务可以切换完成状态"
        }
      ]
    }
  );
  
  return {
    type: 'raw',
    data: {
      config: { wide_screen_mode: true },
      header: {
        title: { content: "📋 今日任务清单", tag: "plain_text" },
        template: completed === total && total > 0 ? "green" : "blue"
      },
      elements: elements
    }
  };
}



// 创建事件分发器，注册卡片回调事件
const eventDispatcher = new lark.EventDispatcher({
  loggerLevel: lark.LoggerLevel.info,
}).register({
  // 注册卡片回传交互事件
  'card.action.trigger': async (data) => {
    try {
      // 长连接模式下，数据结构是扁平的，action、operator 等直接在顶层
      const { action, operator, event_id, context } = data;
      const actionValue = action?.value;

      console.log(`\n📨 收到卡片回调 | 操作者: ${operator?.open_id} | 操作: ${actionValue?.action}`);

      // 发送原始回调数据到 Gateway（异步，不阻塞主流程）
      sendToGateway({
        event_id: event_id,
        operator: operator,
        action: action,
        context: context,
        raw_data: data
      }).catch(err => {
        // 静默处理错误
      });

      // 检查是否为重复请求
      if (isDuplicateRequest(event_id, actionValue)) {
        console.log('⚠️ 检测到重复请求，忽略');
        return {
          toast: {
            type: 'info',
            content: '请勿重复点击'
          }
        };
      }

      // 根据不同的操作返回不同的响应
      let response;

    switch (actionValue?.action) {
      case 'great':
        response = {
          toast: {
            type: 'success',
            content: '谢谢你的鼓励！',
            i18n: {
              zh_cn: '谢谢你的鼓励！',
              en_us: 'Thank you for your encouragement!'
            }
          },
          // 返回原卡片，保持不变
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "🎉 交互式卡片测试", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**老板你好！** 🐑\n\n这是我发送的第一张真正的飞书交互式卡片！\n\n你可以点击下面的按钮进行交互：",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "✅ 很棒！", tag: "plain_text" },
                      type: "primary",
                      value: { action: "great" }
                    },
                    {
                      tag: "button",
                      text: { content: "📋 查看 TODO", tag: "plain_text" },
                      type: "default",
                      value: { action: "view_todo" }
                    },
                    {
                      tag: "button",
                      text: { content: "🌤️ 查看天气", tag: "plain_text" },
                      type: "default",
                      value: { action: "view_weather" }
                    }
                  ]
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: "💡 **提示**：点击按钮后，我会收到你的操作通知（需要配置回调）",
                    tag: "lark_md"
                  }
                }
              ]
            }
          }
        };
        break;

      case 'view_todo':
        response = {
          toast: {
            type: 'info',
            content: '正在加载 TODO 列表...'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "📋 今日 TODO 清单", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**THE Thing（必做）**\n✅ 完成项目报告\n\n**Would Be Nice（次要）**\n⏰ 回复邮件\n📝 整理文档",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "✅ 全部完成", tag: "plain_text" },
                      type: "primary",
                      value: { action: "complete_all" }
                    },
                    {
                      tag: "button",
                      text: { content: "🔙 返回", tag: "plain_text" },
                      type: "default",
                      value: { action: "back" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'view_weather':
        response = {
          toast: {
            type: 'info',
            content: '正在获取天气信息...'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "🌤️ 今日天气", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**北京**\n\n🌡️ 温度：22°C\n💧 湿度：45%\n🌬️ 风力：3级\n☀️ 天气：晴朗",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "🔙 返回", tag: "plain_text" },
                      type: "default",
                      value: { action: "back" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'complete_all':
        response = {
          toast: {
            type: 'success',
            content: '🎉 太棒了！所有任务已完成！'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "✅ 任务已完成", tag: "plain_text" },
                template: "green"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**恭喜！** 🎉\n\n所有任务都已完成！\n\n继续保持这个节奏！",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "🔙 返回", tag: "plain_text" },
                      type: "default",
                      value: { action: "back" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'answer_q1':
        // 第一题回答后，显示第二题
        const q1Answer = actionValue?.answer;
        console.log('📊 问题1回答:', q1Answer);
        
        response = {
          toast: {
            type: 'success',
            content: '✅ 已记录您的回答'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "📋 用户满意度调查 (2/3)", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: `✅ **问题1已回答**：${getSatisfactionText(q1Answer)}`,
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: "**2. 您最喜欢我们的哪些功能？**（可多选）",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "📊 数据分析", tag: "plain_text" },
                      type: "default",
                      value: { action: "toggle_feature", feature: "analytics", q1: q1Answer, selected: [] }
                    },
                    {
                      tag: "button",
                      text: { content: "🤖 智能推荐", tag: "plain_text" },
                      type: "default",
                      value: { action: "toggle_feature", feature: "recommendation", q1: q1Answer, selected: [] }
                    },
                    {
                      tag: "button",
                      text: { content: "💬 即时通讯", tag: "plain_text" },
                      type: "default",
                      value: { action: "toggle_feature", feature: "chat", q1: q1Answer, selected: [] }
                    }
                  ]
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "📁 文件管理", tag: "plain_text" },
                      type: "default",
                      value: { action: "toggle_feature", feature: "file_management", q1: q1Answer, selected: [] }
                    },
                    {
                      tag: "button",
                      text: { content: "🔔 消息提醒", tag: "plain_text" },
                      type: "default",
                      value: { action: "toggle_feature", feature: "notifications", q1: q1Answer, selected: [] }
                    },
                    {
                      tag: "button",
                      text: { content: "🎨 界面设计", tag: "plain_text" },
                      type: "default",
                      value: { action: "toggle_feature", feature: "ui_design", q1: q1Answer, selected: [] }
                    }
                  ]
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: "**已选择**：无",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "➡️ 下一题", tag: "plain_text" },
                      type: "primary",
                      value: { action: "answer_q2", q1: q1Answer, features: [] }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'toggle_feature':
        // 切换功能选择
        const feature = actionValue?.feature;
        const q1Ans = actionValue?.q1;
        
        // 安全地获取当前选择列表
        let selected = [];
        if (actionValue?.selected) {
          if (Array.isArray(actionValue.selected)) {
            selected = actionValue.selected.filter(item => typeof item === 'string');
          } else if (typeof actionValue.selected === 'string') {
            selected = [actionValue.selected];
          }
        }
        
        // 安全地切换选择状态
        const index = selected.indexOf(feature);
        if (index > -1) {
          // 已选中，取消选择
          selected = selected.filter(f => f !== feature);
        } else {
          // 未选中，添加选择
          if (!selected.includes(feature)) {
            selected = [...selected, feature];
          }
        }
        
        console.log('🔄 切换功能选择:', feature, '当前选择:', selected);
        
        // 定义所有功能按钮
        const allFeatures = [
          { id: "analytics", text: "📊 数据分析" },
          { id: "recommendation", text: "🤖 智能推荐" },
          { id: "chat", text: "💬 即时通讯" },
          { id: "file_management", text: "📁 文件管理" },
          { id: "notifications", text: "🔔 消息提醒" },
          { id: "ui_design", text: "🎨 界面设计" }
        ];
        
        // 构建按钮 - 第一行
        const row1Actions = allFeatures.slice(0, 3).map(f => ({
          tag: "button",
          text: { content: f.text, tag: "plain_text" },
          type: selected.includes(f.id) ? "primary" : "default",
          value: { 
            action: "toggle_feature", 
            feature: f.id, 
            q1: q1Ans, 
            selected: selected 
          }
        }));
        
        // 构建按钮 - 第二行
        const row2Actions = allFeatures.slice(3, 6).map(f => ({
          tag: "button",
          text: { content: f.text, tag: "plain_text" },
          type: selected.includes(f.id) ? "primary" : "default",
          value: { 
            action: "toggle_feature", 
            feature: f.id, 
            q1: q1Ans, 
            selected: selected 
          }
        }));
        
        response = {
          toast: {
            type: 'info',
            content: index > -1 ? '❌ 已取消' : '✅ 已选择'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "📋 用户满意度调查 (2/3)", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: `✅ **问题1已回答**：${getSatisfactionText(q1Ans)}`,
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: "**2. 您最喜欢我们的哪些功能？**（可多选）",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "action",
                  actions: row1Actions
                },
                {
                  tag: "action",
                  actions: row2Actions
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: `**已选择 (${selected.length})**：${selected.length > 0 ? getFeaturesText(selected) : '无'}`,
                    tag: "lark_md"
                  }
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "➡️ 下一题", tag: "plain_text" },
                      type: "primary",
                      value: { action: "answer_q2", q1: q1Ans, features: selected }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'answer_q2':
        // 第二题回答后，显示第三题
        const q2Features = actionValue?.features || [];
        const q1Prev = actionValue?.q1;
        console.log('📊 问题2回答:', q2Features);
        
        response = {
          toast: {
            type: 'success',
            content: '✅ 已记录您的回答'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "📋 用户满意度调查 (3/3)", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: `✅ **问题1已回答**：${getSatisfactionText(q1Prev)}\n\n` +
                             `✅ **问题2已回答**：${q2Features.length > 0 ? getFeaturesText(q2Features) : '无'}`,
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: "**3. 您是否愿意推荐我们的产品给朋友？**",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "👍 非常愿意", tag: "plain_text" },
                      type: "primary",
                      value: { action: "submit_survey", q1: q1Prev, q2: q2Features, q3: "very_likely" }
                    },
                    {
                      tag: "button",
                      text: { content: "🙂 愿意", tag: "plain_text" },
                      type: "default",
                      value: { action: "submit_survey", q1: q1Prev, q2: q2Features, q3: "likely" }
                    },
                    {
                      tag: "button",
                      text: { content: "😐 不确定", tag: "plain_text" },
                      type: "default",
                      value: { action: "submit_survey", q1: q1Prev, q2: q2Features, q3: "neutral" }
                    }
                  ]
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "😞 不太愿意", tag: "plain_text" },
                      type: "default",
                      value: { action: "submit_survey", q1: q1Prev, q2: q2Features, q3: "unlikely" }
                    },
                    {
                      tag: "button",
                      text: { content: "👎 完全不愿意", tag: "plain_text" },
                      type: "default",
                      value: { action: "submit_survey", q1: q1Prev, q2: q2Features, q3: "very_unlikely" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'submit_survey':
        // 处理问卷提交
        const surveyQ1 = actionValue?.q1;
        const surveyQ2 = actionValue?.q2 || [];
        const surveyQ3 = actionValue?.q3;
        
        console.log('📊 完整问卷数据:', JSON.stringify({ q1: surveyQ1, q2: surveyQ2, q3: surveyQ3 }, null, 2));
        
        response = {
          toast: {
            type: 'success',
            content: '✅ 问卷提交成功！感谢您的反馈！'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "✅ 提交成功", tag: "plain_text" },
                template: "green"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**感谢您的反馈！** 🎉\n\n您的意见对我们非常重要，我们会认真考虑您的建议。",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: "**您的回答总结：**\n\n" +
                             `📊 **满意度**：${getSatisfactionText(surveyQ1)}\n\n` +
                             `💡 **喜欢的功能**：${surveyQ2.length > 0 ? getFeaturesText(surveyQ2) : '无'}\n\n` +
                             `👥 **推荐意愿**：${getRecommendText(surveyQ3)}`,
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "note",
                  elements: [
                    {
                      tag: "plain_text",
                      content: "💝 再次感谢您的参与！"
                    }
                  ]
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "🔙 返回", tag: "plain_text" },
                      type: "default",
                      value: { action: "back" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'vote':
        // 处理投票
        const voteOption = actionValue?.option;
        console.log('🗳️ 投票选项:', voteOption);
        
        response = {
          toast: {
            type: 'success',
            content: '✅ 投票成功！'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "✅ 投票成功", tag: "plain_text" },
                template: "green"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: `**感谢您的投票！** 🎉\n\n您选择了：${getVoteOptionText(voteOption)}`,
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "📊 查看结果", tag: "plain_text" },
                      type: "primary",
                      value: { action: "view_poll_results" }
                    },
                    {
                      tag: "button",
                      text: { content: "🔙 返回", tag: "plain_text" },
                      type: "default",
                      value: { action: "back" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'view_poll_results':
        response = {
          toast: {
            type: 'info',
            content: '查看投票结果'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "📊 投票结果", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**本周团建活动投票结果**\n\n" +
                             "🎳 保龄球：3票 (30%)\n" +
                             "🎬 看电影：2票 (20%)\n" +
                             "🍕 聚餐：4票 (40%)\n" +
                             "🏃 户外运动：1票 (10%)\n" +
                             "🎮 电竞：0票 (0%)\n\n" +
                             "总投票数：10票",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "🔙 返回", tag: "plain_text" },
                      type: "default",
                      value: { action: "back" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'submit_appointment':
        // 处理会议室预约
        const appointmentData = action?.form_value || {};
        console.log('📅 预约数据:', JSON.stringify(appointmentData, null, 2));
        
        response = {
          toast: {
            type: 'success',
            content: '✅ 预约成功！'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "✅ 预约成功", tag: "plain_text" },
                template: "green"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**会议室预约成功！** 🎉\n\n**预约信息：**",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: `🏢 **会议室**：${getRoomText(appointmentData.room)}\n\n` +
                             `📋 **会议主题**：${appointmentData.title || '未填写'}\n\n` +
                             `👥 **预计人数**：${appointmentData.attendees || '未填写'}人\n\n` +
                             `📝 **备注**：${appointmentData.notes || '无'}`,
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "note",
                  elements: [
                    {
                      tag: "plain_text",
                      content: "💡 预约确认邮件已发送到您的邮箱"
                    }
                  ]
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "🔙 返回", tag: "plain_text" },
                      type: "default",
                      value: { action: "back" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'toggle_todo':
        // 切换 TODO 完成状态
        const todoId = actionValue?.todoId;
        let todos = actionValue?.todos || [];
        
        // 安全地处理 todos 数组
        if (!Array.isArray(todos)) {
          console.error('❌ todos 不是数组');
          todos = [];
        }
        
        // 切换指定 TODO 的完成状态
        todos = todos.map(todo => {
          if (todo.id === todoId) {
            return { ...todo, completed: !todo.completed };
          }
          return todo;
        });
        
        const toggledTodo = todos.find(t => t.id === todoId);
        console.log('✅ 切换 TODO:', todoId, '状态:', toggledTodo?.completed);
        
        // 重新生成卡片
        response = {
          toast: {
            type: 'success',
            content: toggledTodo?.completed ? '✅ 任务已完成' : '⬜ 任务已取消完成'
          },
          card: createTodoCardResponse(todos)
        };
        break;

      case 'complete_all_todos':
        // 全部标记为完成
        let allTodos = actionValue?.todos || [];
        allTodos = allTodos.map(todo => ({ ...todo, completed: true }));
        
        console.log('✅ 全部任务标记为完成');
        
        response = {
          toast: {
            type: 'success',
            content: '🎉 所有任务已完成！'
          },
          card: createTodoCardResponse(allTodos)
        };
        break;

      case 'reset_all_todos':
        // 重置全部任务
        let resetTodos = actionValue?.todos || [];
        resetTodos = resetTodos.map(todo => ({ ...todo, completed: false }));
        
        console.log('🔄 重置所有任务');
        
        response = {
          toast: {
            type: 'info',
            content: '🔄 已重置所有任务'
          },
          card: createTodoCardResponse(resetTodos)
        };
        break;

      case 'clear_completed_todos':
        // 清除已完成的任务
        let remainingTodos = actionValue?.todos || [];
        const beforeCount = remainingTodos.length;
        remainingTodos = remainingTodos.filter(todo => !todo.completed);
        const clearedCount = beforeCount - remainingTodos.length;
        
        console.log('🗑️ 清除已完成任务:', clearedCount, '个');
        
        if (remainingTodos.length === 0) {
          // 如果没有剩余任务，显示空状态
          response = {
            toast: {
              type: 'success',
              content: `🗑️ 已清除 ${clearedCount} 个已完成任务`
            },
            card: {
              type: 'raw',
              data: {
                config: { wide_screen_mode: true },
                header: {
                  title: { content: "🎉 所有任务已完成", tag: "plain_text" },
                  template: "green"
                },
                elements: [
                  {
                    tag: "div",
                    text: {
                      content: "**太棒了！** 🎉\n\n所有任务都已完成并清除！\n\n继续保持这个节奏！",
                      tag: "lark_md"
                    }
                  },
                  {
                    tag: "hr"
                  },
                  {
                    tag: "action",
                    actions: [
                      {
                        tag: "button",
                        text: { content: "🔙 返回", tag: "plain_text" },
                        type: "default",
                        value: { action: "back" }
                      }
                    ]
                  }
                ]
              }
            }
          };
        } else {
          response = {
            toast: {
              type: 'success',
              content: `🗑️ 已清除 ${clearedCount} 个已完成任务`
            },
            card: createTodoCardResponse(remainingTodos)
          };
        }
        break;

      case 'rate':
        // 处理评分
        const stars = actionValue?.stars || 0;
        console.log('⭐ 评分:', stars);
        
        response = {
          toast: {
            type: 'success',
            content: `感谢您的${stars}星评价！`
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "✅ 评价成功", tag: "plain_text" },
                template: "green"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: `**感谢您的评价！** 🎉\n\n您给出了 ${'⭐'.repeat(stars)} 的评分`,
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "🔙 返回", tag: "plain_text" },
                      type: "default",
                      value: { action: "back" }
                    }
                  ]
                }
              ]
            }
          }
        };
        break;

      case 'cancel':
        response = {
          toast: {
            type: 'info',
            content: '已取消问卷'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "🎉 交互式卡片测试", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**老板你好！** 🐑\n\n这是我发送的第一张真正的飞书交互式卡片！\n\n你可以点击下面的按钮进行交互：",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "✅ 很棒！", tag: "plain_text" },
                      type: "primary",
                      value: { action: "great" }
                    },
                    {
                      tag: "button",
                      text: { content: "📋 查看 TODO", tag: "plain_text" },
                      type: "default",
                      value: { action: "view_todo" }
                    },
                    {
                      tag: "button",
                      text: { content: "🌤️ 查看天气", tag: "plain_text" },
                      type: "default",
                      value: { action: "view_weather" }
                    }
                  ]
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: "💡 **提示**：点击按钮后，我会收到你的操作通知（需要配置回调）",
                    tag: "lark_md"
                  }
                }
              ]
            }
          }
        };
        break;

      case 'back':
        response = {
          toast: {
            type: 'info',
            content: '返回主页'
          },
          card: {
            type: 'raw',
            data: {
              config: { wide_screen_mode: true },
              header: {
                title: { content: "🎉 交互式卡片测试", tag: "plain_text" },
                template: "blue"
              },
              elements: [
                {
                  tag: "div",
                  text: {
                    content: "**老板你好！** 🐑\n\n这是我发送的第一张真正的飞书交互式卡片！\n\n你可以点击下面的按钮进行交互：",
                    tag: "lark_md"
                  }
                },
                {
                  tag: "hr"
                },
                {
                  tag: "action",
                  actions: [
                    {
                      tag: "button",
                      text: { content: "✅ 很棒！", tag: "plain_text" },
                      type: "primary",
                      value: { action: "great" }
                    },
                    {
                      tag: "button",
                      text: { content: "📋 查看 TODO", tag: "plain_text" },
                      type: "default",
                      value: { action: "view_todo" }
                    },
                    {
                      tag: "button",
                      text: { content: "🌤️ 查看天气", tag: "plain_text" },
                      type: "default",
                      value: { action: "view_weather" }
                    }
                  ]
                },
                {
                  tag: "hr"
                },
                {
                  tag: "div",
                  text: {
                    content: "💡 **提示**：点击按钮后，我会收到你的操作通知（需要配置回调）",
                    tag: "lark_md"
                  }
                }
              ]
            }
          }
        };
        break;

      default:
        console.log(`⚠️ 未知操作: ${JSON.stringify(actionValue)}`);
        response = {
          toast: {
            type: 'info',
            content: '操作成功'
          }
        };
    }

    console.log(`✅ 响应成功\n`);
    return createSafeResponse(response);
    
  } catch (error) {
    console.error('❌ 处理回调时出错:', error);
    console.error('错误堆栈:', error.stack);
    
    // 返回安全的错误响应
    return {
      toast: {
        type: 'error',
        content: '处理失败，请稍后重试'
      }
    };
  }
}
});

// 加载飞书配置
const FEISHU_CONFIG = loadFeishuConfig();

if (!FEISHU_CONFIG.appId || !FEISHU_CONFIG.appSecret) {
  console.error('❌ 错误：未找到飞书应用配置');
  console.error('请确保以下任一配置存在：');
  console.error('1. ~/.openclaw/openclaw.json 中配置 channels.feishu.accounts.main');
  console.error('2. 设置环境变量 FEISHU_APP_ID 和 FEISHU_APP_SECRET');
  process.exit(1);
}

// 启动长连接客户端
const wsClient = new lark.WSClient({
  appId: FEISHU_CONFIG.appId,
  appSecret: FEISHU_CONFIG.appSecret,
  loggerLevel: lark.LoggerLevel.info,
});

// 启动长连接，注册事件分发器
wsClient.start({
  eventDispatcher: eventDispatcher,
}).then(() => {
  console.log('\n🚀 飞书卡片回调服务器启动成功！');
  console.log('📡 使用长连接模式接收回调');
  console.log('✅ 无需配置公网域名或回调地址');
  console.log('✅ 已注册 card.action.trigger 事件处理器');
  console.log('📋 App ID:', FEISHU_CONFIG.appId);
  console.log('\n💡 提示：');
  console.log('1. 长连接已建立，可以接收卡片交互回调');
  console.log('2. 发送测试卡片: node send-card.js confirmation "测试" --chat-id oc_xxx');
  console.log('3. 点击卡片按钮即可看到回调处理');
  console.log('\n⚠️  如果点击按钮后没有收到回调，请检查：');
  console.log('   - 飞书开发者后台是否选择了"长连接"模式');
  console.log('   - 是否已订阅 card.action.trigger 事件');
  console.log('   - App ID 和 App Secret 是否正确\n');
}).catch((error) => {
  console.error('❌ 启动失败:', error);
  console.error('错误详情:', error.stack);
  process.exit(1);
});

// 优雅退出
process.on('SIGINT', () => {
  console.log('\n\n👋 正在关闭服务器...');
  process.exit(0);
});
```

### scripts/card-templates.js

```javascript
/**
 * 飞书交互式卡片模板库
 * 提供常用的卡片模板生成函数
 */

/**
 * 创建确认卡片
 * @param {string} message - 确认消息
 * @param {object} options - 可选配置
 * @returns {object} 卡片 JSON
 */
function createConfirmationCard(message, options = {}) {
  const {
    title = '⚠️ 确认操作',
    template = 'orange',
    confirmText = '✅ 确认',
    cancelText = '❌ 取消',
    confirmType = 'danger',
    operation = 'confirm',
    data = {}
  } = options;
  
  return {
    config: { wide_screen_mode: true },
    header: {
      title: { content: title, tag: "plain_text" },
      template: template
    },
    elements: [
      {
        tag: "div",
        text: {
          content: message,
          tag: "lark_md"
        }
      },
      {
        tag: "hr"
      },
      {
        tag: "action",
        actions: [
          {
            tag: "button",
            text: { content: confirmText, tag: "plain_text" },
            type: confirmType,
            value: { action: operation, ...data }
          },
          {
            tag: "button",
            text: { content: cancelText, tag: "plain_text" },
            type: "default",
            value: { action: "cancel" }
          }
        ]
      }
    ]
  };
}

/**
 * 创建投票卡片
 * @param {string} question - 投票问题
 * @param {array} options - 投票选项数组
 * @param {object} config - 可选配置
 * @returns {object} 卡片 JSON
 */
function createPollCard(question, options = [], config = {}) {
  const {
    title = '📊 投票',
    template = 'purple',
    showResults = true
  } = config;
  
  // 将选项分组，每行最多3个按钮
  const optionRows = [];
  for (let i = 0; i < options.length; i += 3) {
    optionRows.push(options.slice(i, i + 3));
  }
  
  const elements = [
    {
      tag: "div",
      text: {
        content: `**${question}**\n\n请选择：`,
        tag: "lark_md"
      }
    },
    {
      tag: "hr"
    }
  ];
  
  // 添加选项按钮
  optionRows.forEach(row => {
    elements.push({
      tag: "action",
      actions: row.map(option => ({
        tag: "button",
        text: { content: option, tag: "plain_text" },
        type: "default",
        value: { action: "vote", option: option }
      }))
    });
  });
  
  // 添加查看结果按钮
  if (showResults) {
    elements.push({
      tag: "hr"
    });
    elements.push({
      tag: "action",
      actions: [
        {
          tag: "button",
          text: { content: "📊 查看结果", tag: "plain_text" },
          type: "primary",
          value: { action: "view_poll_results" }
        }
      ]
    });
  }
  
  return {
    config: { wide_screen_mode: true },
    header: {
      title: { content: title, tag: "plain_text" },
      template: template
    },
    elements: elements
  };
}

/**
 * 创建 TODO 清单卡片
 * @param {array} todos - TODO 项数组 [{ id, text, completed, priority }]
 * @param {object} config - 可选配置
 * @returns {object} 卡片 JSON
 */
function createTodoCard(todos = [], config = {}) {
  const {
    title = '📋 任务清单',
    showProgress = true,
    showActions = true
  } = config;
  
  // 统计信息
  const total = todos.length;
  const completed = todos.filter(t => t.completed).length;
  const progress = total > 0 ? Math.round((completed / total) * 100) : 0;
  
  // 按优先级分组
  const highPriority = todos.filter(t => t.priority === 'high');
  const mediumPriority = todos.filter(t => t.priority === 'medium');
  const lowPriority = todos.filter(t => t.priority === 'low');
  
  const elements = [];
  
  // 添加进度信息
  if (showProgress) {
    elements.push({
      tag: "div",
      text: {
        content: `**${title}**\n\n进度：${completed}/${total} 已完成 (${progress}%)`,
        tag: "lark_md"
      }
    });
    elements.push({ tag: "hr" });
  }
  
  // 添加高优先级任务
  if (highPriority.length > 0) {
    elements.push({
      tag: "div",
      text: { content: "**🔴 高优先级**", tag: "lark_md" }
    });
    
    highPriority.forEach(todo => {
      elements.push({
        tag: "action",
        actions: [
          {
            tag: "button",
            text: { 
              content: todo.completed ? `✅ ${todo.text}` : `⬜ ${todo.text}`, 
              tag: "plain_text" 
            },
            type: todo.completed ? "default" : "primary",
            value: { action: "toggle_todo", todoId: todo.id, todos: todos }
          }
        ]
      });
    });
    
    elements.push({ tag: "div", text: { content: "", tag: "plain_text" } });
  }
  
  // 添加中优先级任务
  if (mediumPriority.length > 0) {
    elements.push({
      tag: "div",
      text: { content: "**🟡 中优先级**", tag: "lark_md" }
    });
    
    mediumPriority.forEach(todo => {
      elements.push({
        tag: "action",
        actions: [
          {
            tag: "button",
            text: { 
              content: todo.completed ? `✅ ${todo.text}` : `⬜ ${todo.text}`, 
              tag: "plain_text" 
            },
            type: todo.completed ? "default" : "primary",
            value: { action: "toggle_todo", todoId: todo.id, todos: todos }
          }
        ]
      });
    });
    
    elements.push({ tag: "div", text: { content: "", tag: "plain_text" } });
  }
  
  // 添加低优先级任务
  if (lowPriority.length > 0) {
    elements.push({
      tag: "div",
      text: { content: "**🟢 低优先级**", tag: "lark_md" }
    });
    
    lowPriority.forEach(todo => {
      elements.push({
        tag: "action",
        actions: [
          {
            tag: "button",
            text: { 
              content: todo.completed ? `✅ ${todo.text}` : `⬜ ${todo.text}`, 
              tag: "plain_text" 
            },
            type: todo.completed ? "default" : "primary",
            value: { action: "toggle_todo", todoId: todo.id, todos: todos }
          }
        ]
      });
    });
  }
  
  // 添加操作按钮
  if (showActions) {
    elements.push({ tag: "hr" });
    elements.push({
      tag: "action",
      actions: [
        {
          tag: "button",
          text: { content: "✅ 全部完成", tag: "plain_text" },
          type: "primary",
          value: { action: "complete_all_todos", todos: todos }
        },
        {
          tag: "button",
          text: { content: "🔄 重置全部", tag: "plain_text" },
          type: "default",
          value: { action: "reset_all_todos", todos: todos }
        },
        {
          tag: "button",
          text: { content: "🗑️ 清除已完成", tag: "plain_text" },
          type: "danger",
          value: { action: "clear_completed_todos", todos: todos }
        }
      ]
    });
    
    elements.push({
      tag: "note",
      elements: [
        { tag: "plain_text", content: "💡 提示：点击任务可以切换完成状态" }
      ]
    });
  }
  
  return {
    config: { wide_screen_mode: true },
    header: {
      title: { content: title, tag: "plain_text" },
      template: completed === total && total > 0 ? "green" : "blue"
    },
    elements: elements
  };
}

/**
 * 创建通知卡片
 * @param {string} message - 通知消息
 * @param {object} options - 可选配置
 * @returns {object} 卡片 JSON
 */
function createNotificationCard(message, options = {}) {
  const {
    title = '📢 通知',
    template = 'blue',
    type = 'info', // info, success, warning, error
    showButton = false,
    buttonText = '知道了',
    buttonAction = 'acknowledge'
  } = options;
  
  const icons = {
    info: 'ℹ️',
    success: '✅',
    warning: '⚠️',
    error: '❌'
  };
  
  const templates = {
    info: 'blue',
    success: 'green',
    warning: 'orange',
    error: 'red'
  };
  
  const elements = [
    {
      tag: "div",
      text: {
        content: `${icons[type]} ${message}`,
        tag: "lark_md"
      }
    }
  ];
  
  if (showButton) {
    elements.push({ tag: "hr" });
    elements.push({
      tag: "action",
      actions: [
        {
          tag: "button",
          text: { content: buttonText, tag: "plain_text" },
          type: "primary",
          value: { action: buttonAction }
        }
      ]
    });
  }
  
  return {
    config: { wide_screen_mode: true },
    header: {
      title: { content: title, tag: "plain_text" },
      template: template || templates[type]
    },
    elements: elements
  };
}

/**
 * 创建选择卡片（单选或多选）
 * @param {string} question - 问题
 * @param {array} choices - 选项数组
 * @param {object} options - 可选配置
 * @returns {object} 卡片 JSON
 */
function createChoiceCard(question, choices = [], options = {}) {
  const {
    title = '❓ 请选择',
    template = 'blue',
    multiSelect = false
  } = options;
  
  const elements = [
    {
      tag: "div",
      text: {
        content: `**${question}**${multiSelect ? '\n\n（可多选）' : ''}`,
        tag: "lark_md"
      }
    },
    {
      tag: "hr"
    }
  ];
  
  // 将选项分组，每行最多2个按钮
  const choiceRows = [];
  for (let i = 0; i < choices.length; i += 2) {
    choiceRows.push(choices.slice(i, i + 2));
  }
  
  choiceRows.forEach(row => {
    elements.push({
      tag: "action",
      actions: row.map(choice => ({
        tag: "button",
        text: { content: choice, tag: "plain_text" },
        type: "default",
        value: { 
          action: multiSelect ? "toggle_choice" : "select_choice", 
          choice: choice 
        }
      }))
    });
  });
  
  if (multiSelect) {
    elements.push({ tag: "hr" });
    elements.push({
      tag: "action",
      actions: [
        {
          tag: "button",
          text: { content: "✅ 确认选择", tag: "plain_text" },
          type: "primary",
          value: { action: "confirm_choices" }
        }
      ]
    });
  }
  
  return {
    config: { wide_screen_mode: true },
    header: {
      title: { content: title, tag: "plain_text" },
      template: template
    },
    elements: elements
  };
}

module.exports = {
  createConfirmationCard,
  createPollCard,
  createTodoCard,
  createNotificationCard,
  createChoiceCard
};
```

### scripts/package.json

```json
{
  "dependencies": {
    "axios": "^1.13.4",
    "@larksuiteoapi/node-sdk": "^1.32.0"
  },
  "scripts": {
    "start": "node card-callback-server.js",
    "send-test": "node send-test-card.js",
    "send-survey": "node send-survey-card.js",
    "send-todo": "node send-todo-card.js",
    "send-poll": "node send-interactive-cards.js poll",
    "send-appointment": "node send-interactive-cards.js appointment",
    "send-feedback": "node send-interactive-cards.js feedback"
  }
}
```

### scripts/send-card.js

```javascript
const axios = require('axios');
const fs = require('fs');
const path = require('path');
const os = require('os');

// 从 OpenClaw 配置文件读取飞书配置
function loadFeishuConfig() {
  try {
    const configPath = path.join(os.homedir(), '.openclaw', 'openclaw.json');
    
    if (fs.existsSync(configPath)) {
      const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
      
      const feishuConfig = config.channels?.feishu?.accounts?.main;
      if (feishuConfig) {
        return {
          appId: feishuConfig.appId,
          appSecret: feishuConfig.appSecret
        };
      }
    }
  } catch (error) {
    console.error('⚠️ 无法读取 OpenClaw 配置:', error.message);
  }
  
  return null;
}

// 获取租户访问令牌
async function getTenantAccessToken(appId, appSecret) {
  const response = await axios.post(
    'https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal',
    { app_id: appId, app_secret: appSecret }
  );
  return response.data.tenant_access_token;
}

// 发送卡片到指定 chat_id
async function sendCardToChatId(appId, appSecret, chatId, card) {
  const token = await getTenantAccessToken(appId, appSecret);
  const response = await axios.post(
    'https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id',
    {
      receive_id: chatId,
      msg_type: 'interactive',
      content: JSON.stringify(card)
    },
    {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json; charset=utf-8'
      }
    }
  );
  return response.data;
}

// 主函数
async function main() {
  const args = process.argv.slice(2);
  
  // 解析命令行参数
  let cardType = 'confirmation';
  let message = '';
  let chatId = '';
  let templatePath = '';
  let options = [];
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--chat-id') {
      chatId = args[++i];
    } else if (args[i] === '--template') {
      templatePath = args[++i];
    } else if (args[i] === '--options') {
      options = args[++i].split(',');
    } else if (!cardType || cardType === 'confirmation') {
      if (i === 0) {
        cardType = args[i];
      } else {
        message = args[i];
      }
    } else {
      message = args[i];
    }
  }
  
  // 验证必填参数
  if (!chatId) {
    console.error('❌ 缺少必填参数: --chat-id');
    console.log('\n用法:');
    console.log('  node send-card.js confirmation "消息内容" --chat-id oc_xxx');
    console.log('  node send-card.js todo --chat-id oc_xxx');
    console.log('  node send-card.js poll "投票标题" --options "选项1,选项2,选项3" --chat-id oc_xxx');
    console.log('  node send-card.js custom --template path/to/card.json --chat-id oc_xxx');
    process.exit(1);
  }
  
  // 加载配置
  const config = loadFeishuConfig();
  if (!config) {
    console.error('❌ 无法加载飞书配置，请检查 ~/.openclaw/openclaw.json');
    process.exit(1);
  }
  
  let card;
  
  // 根据类型生成卡片
  if (cardType === 'custom' && templatePath) {
    // 自定义卡片 - 安全验证
    // ⚠️ SECURITY: 防止任意文件读取攻击
    
    // 1. 规范化路径
    const resolvedPath = path.resolve(templatePath);
    
    // 2. 定义允许的模板目录
    const skillRoot = path.resolve(__dirname, '..');
    const allowedDirs = [
      path.join(skillRoot, 'examples'),
      path.join(skillRoot, 'templates'),
      path.join(process.cwd(), 'templates'),
      path.join(process.cwd(), 'examples')
    ];
    
    // 3. 检查路径是否在允许的目录内
    const isAllowed = allowedDirs.some(dir => resolvedPath.startsWith(dir));
    
    if (!isAllowed) {
      console.error('❌ 安全错误: 模板文件必须位于以下目录之一:');
      allowedDirs.forEach(dir => console.error(`  - ${dir}`));
      console.error(`\n尝试访问: ${resolvedPath}`);
      process.exit(1);
    }
    
    // 4. 检查文件扩展名
    const ext = path.extname(resolvedPath).toLowerCase();
    if (ext !== '.json') {
      console.error('❌ 安全错误: 模板文件必须是 .json 格式');
      process.exit(1);
    }
    
    // 5. 检查文件是否存在
    if (!fs.existsSync(resolvedPath)) {
      console.error('❌ 文件不存在:', resolvedPath);
      process.exit(1);
    }
    
    // 6. 读取并验证 JSON 格式
    try {
      const content = fs.readFileSync(resolvedPath, 'utf8');
      card = JSON.parse(content);
      
      // 验证是否是有效的飞书卡片格式
      if (!card.elements && !card.header) {
        console.error('❌ 无效的卡片格式: 缺少 elements 或 header 字段');
        process.exit(1);
      }
    } catch (error) {
      console.error('❌ 无效的 JSON 格式:', error.message);
      process.exit(1);
    }
  } else if (cardType === 'confirmation') {
    // 确认卡片
    const CardTemplates = require('./card-templates');
    card = CardTemplates.createConfirmationCard(message || '确认此操作？');
  } else if (cardType === 'todo') {
    // TODO 卡片
    const examplePath = path.join(__dirname, '..', 'examples', 'todo-card.json');
    card = JSON.parse(fs.readFileSync(examplePath, 'utf8'));
  } else if (cardType === 'poll') {
    // 投票卡片
    const CardTemplates = require('./card-templates');
    card = CardTemplates.createPollCard(message || '请投票', options);
  } else if (cardType === 'form') {
    // 表单卡片
    const examplePath = path.join(__dirname, '..', 'examples', 'form-card.json');
    card = JSON.parse(fs.readFileSync(examplePath, 'utf8'));
  } else {
    console.error('❌ 未知的卡片类型:', cardType);
    console.log('支持的类型: confirmation, todo, poll, form, custom');
    process.exit(1);
  }
  
  // 发送卡片
  try {
    const result = await sendCardToChatId(config.appId, config.appSecret, chatId, card);
    console.log('✅ 卡片发送成功！');
    console.log('Message ID:', result.data?.message_id);
    console.log('Chat ID:', chatId);
  } catch (error) {
    console.error('❌ 发送失败:', error.response?.data || error.message);
    process.exit(1);
  }
}

// 如果直接运行此脚本
if (require.main === module) {
  main().catch(error => {
    console.error('❌ 错误:', error);
    process.exit(1);
  });
}

module.exports = { sendCardToChatId, getTenantAccessToken };
```

### scripts/test.js

```javascript
#!/usr/bin/env node

/**
 * 飞书交互式卡片技能测试脚本
 * 验证所有核心功能是否正常工作
 */

const fs = require('fs');
const path = require('path');
const CardTemplates = require('./card-templates');

console.log('🧪 开始测试飞书交互式卡片技能...\n');

let passed = 0;
let failed = 0;

function test(name, fn) {
  try {
    fn();
    console.log(`✅ ${name}`);
    passed++;
  } catch (error) {
    console.error(`❌ ${name}`);
    console.error(`   错误: ${error.message}`);
    failed++;
  }
}

// 测试 1: 验证文件结构
test('验证文件结构', () => {
  const requiredFiles = [
    '../SKILL.md',
    '../README.md',
    './card-callback-server.js',
    './send-card.js',
    './card-templates.js',
    './package.json',
    '../examples/confirmation-card.json',
    '../examples/todo-card.json',
    '../examples/poll-card.json',
    '../examples/form-card.json'
  ];
  
  requiredFiles.forEach(file => {
    const filePath = path.join(__dirname, file);
    if (!fs.existsSync(filePath)) {
      throw new Error(`缺少文件: ${file}`);
    }
  });
});

// 测试 2: 验证卡片模板函数
test('验证确认卡片模板', () => {
  const card = CardTemplates.createConfirmationCard('测试消息');
  if (!card.config || !card.header || !card.elements) {
    throw new Error('卡片结构不完整');
  }
  if (card.elements.length < 3) {
    throw new Error('卡片元素数量不足');
  }
});

test('验证投票卡片模板', () => {
  const card = CardTemplates.createPollCard('测试投票', ['选项1', '选项2', '选项3']);
  if (!card.config || !card.header || !card.elements) {
    throw new Error('卡片结构不完整');
  }
});

test('验证 TODO 卡片模板', () => {
  const todos = [
    { id: 'todo1', text: '任务1', completed: false, priority: 'high' },
    { id: 'todo2', text: '任务2', completed: true, priority: 'medium' }
  ];
  const card = CardTemplates.createTodoCard(todos);
  if (!card.config || !card.header || !card.elements) {
    throw new Error('卡片结构不完整');
  }
});

test('验证通知卡片模板', () => {
  const card = CardTemplates.createNotificationCard('测试通知', { type: 'success' });
  if (!card.config || !card.header || !card.elements) {
    throw new Error('卡片结构不完整');
  }
});

test('验证选择卡片模板', () => {
  const card = CardTemplates.createChoiceCard('测试问题', ['选项A', '选项B']);
  if (!card.config || !card.header || !card.elements) {
    throw new Error('卡片结构不完整');
  }
});

// 测试 3: 验证示例卡片 JSON
test('验证示例卡片 JSON 格式', () => {
  const examples = [
    '../examples/confirmation-card.json',
    '../examples/todo-card.json',
    '../examples/poll-card.json',
    '../examples/form-card.json'
  ];
  
  examples.forEach(file => {
    const filePath = path.join(__dirname, file);
    const content = fs.readFileSync(filePath, 'utf8');
    const card = JSON.parse(content);
    
    if (!card.config || !card.header || !card.elements) {
      throw new Error(`${file} 结构不完整`);
    }
  });
});

// 测试 4: 验证 package.json
test('验证 package.json', () => {
  const packagePath = path.join(__dirname, 'package.json');
  const pkg = JSON.parse(fs.readFileSync(packagePath, 'utf8'));
  
  if (!pkg.dependencies || !pkg.dependencies.axios || !pkg.dependencies['@larksuiteoapi/node-sdk']) {
    throw new Error('缺少必要的依赖');
  }
});

// 测试 5: 验证 SKILL.md 格式
test('验证 SKILL.md 格式', () => {
  const skillPath = path.join(__dirname, '..', 'SKILL.md');
  const content = fs.readFileSync(skillPath, 'utf8');
  
  // 检查 YAML frontmatter
  if (!content.startsWith('---')) {
    throw new Error('缺少 YAML frontmatter');
  }
  
  // 检查必要字段
  const requiredFields = ['name:', 'description:', 'when:', 'examples:', 'metadata:'];
  requiredFields.forEach(field => {
    if (!content.includes(field)) {
      throw new Error(`缺少必要字段: ${field}`);
    }
  });
});

// 输出测试结果
console.log('\n' + '='.repeat(50));
console.log(`测试完成: ${passed} 通过, ${failed} 失败`);
console.log('='.repeat(50));

if (failed > 0) {
  console.log('\n⚠️  部分测试失败，请检查错误信息');
  process.exit(1);
} else {
  console.log('\n🎉 所有测试通过！技能已准备就绪！');
  console.log('\n下一步:');
  console.log('1. 启动回调服务器: node card-callback-server.js');
  console.log('2. 发送测试卡片: node send-card.js confirmation "测试" --chat-id oc_xxx');
  console.log('3. 推送到 ClawHub: openclaw skill publish');
  process.exit(0);
}
```

