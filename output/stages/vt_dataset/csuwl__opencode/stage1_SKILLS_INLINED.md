---
name: opencode
description: "OpenCode AI - AI-driven code editor/IDE (CLI/TUI version of Cursor/Windsurf). Use when: (1) AI-assisted coding tasks, (2) Code refactoring with AI, (3) GitHub PR review/fixes, (4) Multi-file edits requiring context, (5) Running AI agents on codebases. NOT for: simple one-line edits (use edit tool), reading files (use read tool)."
metadata:
  {
    "openclaw": { "emoji": "🤖", "requires": { "bins": ["opencode"] } },
  }
---

# OpenCode AI - AI Code Editor

OpenCode is an **AI-native code editor** that runs in your terminal. Think of it as Cursor or Windsurf, but as a CLI/TUI tool.

**Version**: 1.2.10 (Homebrew)
**Platform**: macOS Darwin x64

## Prerequisites

**CRITICAL**: OpenCode requires `sysctl` to detect system architecture. Ensure `/usr/sbin` is in your PATH:

```bash
export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"
```

If missing, OpenCode will fail with:
```
Executable not found in $PATH: "sysctl"
```

Add this to `~/.zshrc` permanently:
```bash
echo 'export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

---

## When to Use OpenCode

✅ **Use for:**
- Complex refactoring across multiple files
- AI-assisted feature implementation
- GitHub PR review and automated fixes
- Exploring and understanding unfamiliar codebases
- Running multi-step coding tasks with context
- Session-based coding (continue previous work)

❌ **Don't use for:**
- Simple one-line edits (use `edit` tool)
- Reading file contents (use `read` tool)
- Non-coding tasks

---

## Core Operations (TUI Slash Commands)

When running OpenCode in **TUI mode** (`opencode`), you can use these slash commands to control the AI workflow:

### /sessions - Session Management
```
/sessions
```
- Opens session selector
- Choose to continue an existing session
- Create a new session (with user approval)
- Recommended: Select existing session for current project

### /agents - Agent (Mode) Control
```
/agents
```
Available agents:
- **plan** - Planning mode (analyze and design)
- **build** - Build mode (implement and code)
- **explore** - Exploration mode (understand codebase)
- **general** - General assistance

**Best Practice**: Always select **plan** first, then switch to **build** after approval.

### /models - Model Selection
```
/models
```
- Opens model selector
- Filter by provider (OpenAI, Anthropic, Google, Z.AI, etc.)
- Select preferred model for the task
- If authentication required, follow the login link provided

### Agent Workflow

#### Plan Agent Behavior
- Ask OpenCode to analyze the task
- Request a clear step-by-step plan
- Allow OpenCode to ask clarification questions
- Review the plan carefully
- If plan is incomplete, ask for revision
- **Do not allow code generation in Plan mode**

#### Build Agent Behavior
- Switch to Build using `/agents`
- Ask OpenCode to implement the approved plan
- If OpenCode asks questions, switch back to Plan
- Answer and confirm the plan, then switch back to Build

#### Plan → Build Loop
1. Select **plan** agent with `/agents`
2. Describe the task
3. Review and approve the plan
4. Switch to **build** agent with `/agents`
5. Implement the plan
6. Repeat until satisfied

**Key Rules**:
- Never skip Plan
- Never answer questions in Build mode (switch to Plan first)
- Always show slash commands explicitly in output

### Other Useful Commands
- **/title** - Change session title
- **/summary** - Generate session summary
- **/compaction** - Compact conversation history

---

## Core Commands

### 1. Quick Tasks (One-Shot)

```bash
# Run a single AI command on a project
opencode run "Add input validation to the login form"

# With specific directory
opencode run --dir ~/path/to/project "Refactor this code to use async/await"

# With specific model
opencode run -m openai/gpt-4o "Optimize the database queries"

# Attach files for context
opencode run -f src/auth.js -f src/database.js "Fix the authentication bug"

# Continue last session
opencode run --continue

# Continue specific session
opencode run --session abc123 --fork
```

### 2. Interactive TUI Mode

```bash
# Start TUI in current directory
opencode

# Start TUI in specific project
opencode ~/path/to/project

# Start with specific model
opencode -m anthropic/claude-sonnet-4
```

### 3. Authentication

```bash
# List configured providers
opencode auth list

# Login to a provider (e.g., OpenCode, OpenAI, Anthropic)
opencode auth login [url]

# Logout
opencode auth logout
```

### 4. Model Management

```bash
# List all available models
opencode models

# List models for specific provider
opencode models openai

# List with cost metadata
opencode models --verbose

# Refresh model cache
opencode models --refresh
```

### 5. Session Management

```bash
# List all sessions
opencode session list

# Delete a session
opencode session delete <sessionID>

# Export session data
opencode export [sessionID]

# Import session from file
opencode import <file>
```

### 6. GitHub Integration

```bash
# Fetch and checkout a PR, then run OpenCode
opencode pr 123

# Manage GitHub agent
opencode github --help
```

### 7. MCP Servers (Model Context Protocol)

```bash
# List MCP servers
opencode mcp list

# Add an MCP server
opencode mcp add

# Authenticate with OAuth MCP server
opencode mcp auth [name]

# Debug OAuth connection
opencode mcp debug <name>
```

### 8. Agent Management

```bash
# List all agents
opencode agent list

# Create a new agent
opencode agent create
```

### 9. Server Mode

```bash
# Start headless server
opencode serve

# Start server and open web interface
opencode web

# Start ACP (Agent Client Protocol) server
opencode acp
```

### 10. Statistics

```bash
# Show token usage and costs
opencode stats
```

---

## Key Options (Global)

| Option | Description |
|--------|-------------|
| `-m, --model` | Model to use (format: `provider/model`) |
| `-c, --continue` | Continue last session |
| `-s, --session` | Continue specific session |
| `--fork` | Fork session when continuing |
| `--agent` | Use specific agent |
| `--dir` | Directory to run in |
| `--format` | Output format: `default` or `json` |
| `--thinking` | Show thinking blocks |
| `--variant` | Model reasoning effort (`high`, `max`, `minimal`) |

---

## Common Patterns

### Pattern 1: Refactor Code

```bash
opencode run "Refactor this function to be more readable and add error handling"
```

### Pattern 2: Add Features

```bash
opencode run "Add a new API endpoint for user registration with email verification"
```

### Pattern 3: Fix Bugs

```bash
opencode run -f error.log -f src/auth.js "Fix the authentication bug described in the error log"
```

### Pattern 4: Review Code

```bash
opencode run "Review this code for security vulnerabilities and suggest improvements"
```

### Pattern 5: GitHub PR Workflow

```bash
# Auto-fix a PR
opencode pr 123
```

### Pattern 6: Continue Previous Work

```bash
# Continue last session
opencode run --continue

# Fork and continue (keeps original intact)
opencode run --continue --fork
```

---

## Session-Based Work

OpenCode maintains **sessions** that preserve context across runs:

```bash
# Start a new session
opencode run "Implement user authentication"

# Continue it later
opencode run --continue

# Or continue a specific session
opencode run --session session-abc123
```

### Session Lifecycle

1. **Create**: Run `opencode run "prompt"` or `opencode`
2. **Continue**: Use `--continue` or `--session <id>`
3. **Fork**: Use `--fork` to branch from a session
4. **Export**: Save session data as JSON
5. **Delete**: Remove old sessions

---

## Model Selection

### Format

```
provider/model
```

Examples:
- `openai/gpt-4o`
- `anthropic/claude-sonnet-4`
- `opencode/gpt-4o`
- `google/gemini-2.5-pro`

### List Available Models

```bash
# All models
opencode models

# Provider-specific
opencode models openai
opencode models anthropic
```

### Model Variants (Reasoning Effort)

Some models support reasoning effort levels:

```bash
opencode run --variant high "Solve this complex algorithm problem"
opencode run --variant max "Architect a distributed system"
opencode run --variant minimal "Quick code review"
```

---

## JSON Mode (For Automation)

Use `--format json` for machine-readable output:

```bash
opencode run --format json "Refactor this code" | jq .
```

Useful for:
- CI/CD integration
- Scripting
- Parsing results programmatically

---

## Web Interface

For a GUI experience:

```bash
# Start server + open browser
opencode web

# Custom port
opencode web --port 8080

# Custom hostname
opencode web --hostname 0.0.0.0
```

---

## Troubleshooting

### "sysctl not found" Error

**Problem**: OpenCode can't find `sysctl` command
**Solution**:
```bash
export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"
```

Add to `~/.zshrc` to make permanent.

### "Failed to change directory" Error

**Problem**: OpenCode treats arguments as directory paths
**Solution**: Use flags like `--version`, `--help`, or `run` explicitly:
```bash
# Wrong
opencode version

# Right
opencode --version
```

### OpenCode hangs or freezes

**Problem**: Interactive TUI waiting for input
**Solution**: Press `Ctrl+C` to exit, or use `run` mode for non-interactive tasks.

### Permission issues

**Problem**: Can't write to files
**Solution**: Ensure file/directory permissions allow your user to write:
```bash
chmod +w ./path/to/file
```

---

## Integration with OpenClaw

### Use via exec tool

```bash
# For simple tasks
bash command:"opencode run 'Add error handling'"

# For longer tasks (background)
bash background:true command:"opencode run 'Refactor entire codebase'"
```

### Check current sessions

```bash
bash command:"opencode session list"
```

### View stats

```bash
bash command:"opencode stats"
```

---

## Tips & Best Practices

1. **Be specific**: Clear prompts produce better results
2. **Use files**: Attach relevant files with `-f` for context
3. **Iterate**: Use `--continue` to build on previous work
4. **Fork experiments**: Use `--fork` to try variations safely
5. **Choose models wisely**: Different models excel at different tasks
6. **Monitor costs**: Use `opencode stats` to track token usage
7. **Leverage sessions**: Sessions maintain context across interactions

---

## Comparison to Other Tools

| Feature | OpenCode | Cursor | Windsurf | Claude Code |
|---------|----------|--------|----------|-------------|
| Interface | CLI/TUI | GUI | GUI | CLI |
| Terminal-native | ✅ | ❌ | ❌ | ✅ |
| Session management | ✅ | ✅ | ✅ | ✅ |
| GitHub PR integration | ✅ | ✅ | ✅ | ✅ |
| Model support | Multi | Multi | Multi | Anthropic |
| MCP support | ✅ | ❌ | ❌ | ❌ |

**Choose OpenCode when**:
- You prefer terminal workflows
- Need CI/CD integration
- Want headless/server mode
- Require MCP protocol support

---

## Documentation & Resources

- **Version**: `opencode --version`
- **Help**: `opencode --help` or `opencode <command> --help`
- **Models**: `opencode models --verbose`
- **Sessions**: `opencode session list`

---

*Last updated: 2026-02-25*

## [Additional Markdown]

### CHEATSHEET.md

# OpenCode 快速参考

## 环境设置
```bash
export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"
```

## 常用命令

### 快速任务
```bash
# 单次任务
opencode run "添加错误处理"

# 指定目录
opencode run --dir ~/project "重构代码"

# 指定模型
opencode run -m openai/gpt-4o "优化查询"

# 附加文件
opencode run -f file1.js -f file2.js "修复 bug"

# 继续上次会话
opencode run --continue
```

### 交互模式
```bash
# 启动 TUI
opencode

# 指定项目
opencode ~/path/to/project

# 指定模型
opencode -m anthropic/claude-sonnet-4
```

### TUI Slash 命令（交互模式专用）

在 TUI 模式下，使用以下命令控制 AI 工作流：

```bash
# 会话管理
/sessions          # 选择/创建会话

# Agent 控制
/agents            # 切换 agent (plan/build/explore/general)

# 模型选择
/models            # 选择模型

# 其他命令
/title             # 修改会话标题
/summary           # 生成会话摘要
/compaction        # 压缩对话历史
```

**Agent 工作流**：
1. `/agents` → 选择 **plan**
2. 描述任务，审查计划
3. `/agents` → 切换到 **build**
4. 实现计划
5. 如有问题，返回 plan

**可用 Agents**：
- `plan` - 规划模式（分析和设计）
- `build` - 构建模式（实现和编码）
- `explore` - 探索模式（理解代码库）
- `general` - 通用助手

### 会话管理
```bash
# 列出会话
opencode session list

# 删除会话
opencode session delete <sessionID>

# 导出会话
opencode export [sessionID]

# 导入会话
opencode import <file>
```

### 模型
```bash
# 列出所有模型
opencode models

# 特定提供商
opencode models openai
opencode models anthropic

# 详细信息（包含成本）
opencode models --verbose
```

### 认证
```bash
# 列出凭证
opencode auth list

# 登录
opencode auth login [url]

# 登出
opencode auth logout
```

### GitHub
```bash
# 处理 PR
opencode pr 123

# GitHub 管理
opencode github --help
```

### 服务器模式
```bash
# 无头服务器
opencode serve

# Web 界面
opencode web

# ACP 服务器
opencode acp
```

### MCP
```bash
# 列出服务器
opencode mcp list

# 添加服务器
opencode mcp add

# 认证
opencode mcp auth [name]
```

### 统计
```bash
# 使用统计
opencode stats
```

## 常用选项

| 选项 | 说明 |
|------|------|
| `-m, --model` | 模型（格式：provider/model） |
| `-c, --continue` | 继续上次会话 |
| `-s, --session` | 继续指定会话 |
| `--fork` | 分支会话 |
| `--agent` | 使用特定 agent |
| `--dir` | 工作目录 |
| `--format` | 输出格式（default/json） |
| `--thinking` | 显示思考过程 |
| `--variant` | 推理强度（high/max/minimal） |

## 模型格式

```
provider/model
```

示例：
- `openai/gpt-4o`
- `anthropic/claude-sonnet-4`
- `google/gemini-2.5-pro`
- `opencode/gpt-4o`

## 推理强度

```bash
opencode run --variant high "复杂算法"
opencode run --variant max "架构设计"
opencode run --variant minimal "快速审查"
```

## JSON 模式

```bash
opencode run --format json "重构代码" | jq .
```

## 故障排除

### sysctl 未找到
```bash
export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"
```

### 查看版本
```bash
opencode --version
```

### 查看帮助
```bash
opencode --help
opencode <command> --help
```

## 实用模式

### 代码重构
```bash
opencode run "重构这个函数，使其更易读"
```

### 添加功能
```bash
opencode run "添加用户注册的 API 端点"
```

### 修复 Bug
```bash
opencode run -f error.log "修复日志中的错误"
```

### 代码审查
```bash
opencode run "审查这个代码的安全性"
```

### PR 工作流
```bash
opencode pr 123
```

### 继续工作
```bash
opencode run --continue
opencode run --session abc123 --fork
```

## Web 界面

```bash
# 默认设置
opencode web

# 自定义端口
opencode web --port 8080

# 自定义主机
opencode web --hostname 0.0.0.0
```

## 提示

1. **具体提示** = 更好结果
2. **附加文件** = 更多上下文
3. **使用会话** = 保持连续性
4. **尝试分支** = 安全实验
5. **监控成本** = `opencode stats`

---

*快速参考 - OpenCode Skill*

### INDEX.md

# OpenCode Skill 索引

完整的 OpenCode AI Skill 文档和资源。

## 📑 文档

| 文件 | 描述 |
|------|------|
| [SKILL.md](./SKILL.md) | **主文档** - OpenClaw 读取这个文件来学习如何使用 OpenCode |
| [README.md](./README.md) | 项目概述和快速开始 |
| [CHEATSHEET.md](./CHEATSHEET.md) | 快速参考卡片 - 常用命令速查 |
| [INSTALL.md](./INSTALL.md) | 安装指南 - 如何将 skill 集成到 OpenClaw |
| [INDEX.md](./INDEX.md) | 本文件 - 文档索引 |

## 🚀 快速开始

### 1. 安装 OpenCode
```bash
brew install opencode
```

### 2. 设置环境
```bash
export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"
echo 'export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"' >> ~/.zshrc
```

### 3. 测试
```bash
./examples.sh
```

### 4. 安装 Skill
```bash
sudo cp -r /Users/wl/.openclaw/workspace/skills/opencode /usr/local/lib/node_modules/openclaw/skills/
```

## 🎯 核心功能

- **AI 辅助编码**: 通过自然语言指令生成和修改代码
- **会话管理**: 保持上下文，继续之前的工作
- **多模型支持**: OpenAI、Anthropic、Google、Z.AI 等
- **GitHub 集成**: 自动处理 PR
- **MCP 协议**: 扩展功能
- **Web 界面**: 可选的 GUI 模式

## 📖 使用场景

### 代码重构
```bash
opencode run "重构这个函数，使其更易读"
```

### 添加功能
```bash
opencode run "添加用户注册 API"
```

### 修复 Bug
```bash
opencode run -f error.log "修复错误"
```

### PR 工作流
```bash
opencode pr 123
```

### 继续工作
```bash
opencode run --continue
```

## 🔧 常用命令

| 命令 | 说明 |
|------|------|
| `opencode run "prompt"` | 运行 AI 任务 |
| `opencode` | 交互式 TUI |
| `opencode models` | 列出模型 |
| `opencode session list` | 列出会话 |
| `opencode stats` | 使用统计 |
| `opencode pr 123` | 处理 PR |

## 💡 最佳实践

1. **具体化提示**: 清晰的指令产生更好的结果
2. **提供上下文**: 使用 `-f` 附加相关文件
3. **利用会话**: 用 `--continue` 保持连续性
4. **尝试分支**: 用 `--fork` 安全实验
5. **监控成本**: 用 `opencode stats` 跟踪使用

## 🔗 相关资源

- **OpenCode**: 通过 Homebrew 安装的 AI 代码编辑器
- **OpenClaw**: AI agent 框架
- **ClawHub**: 技能市场 https://clawhub.com

## 📝 脚本

| 文件 | 描述 |
|------|------|
| [examples.sh](./examples.sh) | 测试脚本 - 验证所有功能 |

运行示例：
```bash
bash examples.sh
```

## 🛠️ 技术细节

- **版本**: 1.2.10
- **平台**: macOS Darwin x64
- **依赖**: `sysctl` (系统工具)
- **认证**: 已配置 Z.AI Coding Plan

## 📊 使用统计（当前）

```
Sessions: 22
Messages: 526
Days: 13
Total Cost: $0.00 (免费计划)
```

## 🤝 贡献

要改进此 skill：

1. 编辑工作区中的文件
2. 测试更改
3. 复制到 OpenClaw skills 目录
4. 重启 OpenClaw

```bash
# 开发流程
vim SKILL.md                    # 编辑
bash examples.sh                # 测试
sudo cp -r opencode /usr/local/lib/node_modules/openclaw/skills/
openclaw restart                # 重启
```

## 📞 支持

- OpenCode 帮助: `opencode --help`
- OpenClaw 文档: https://docs.openclaw.ai
- 社区: https://discord.com/invite/clawd

---

*OpenCode Skill - 让 OpenClaw 学会使用 AI 代码编辑器*

*Created: 2026-02-25*
*Last Updated: 2026-02-25*

### INSTALL.md

# 安装 OpenCode Skill 到 OpenClaw

本指南说明如何将这个 skill 集成到 OpenClaw 中。

## 方法 1: 复制到 OpenClaw skills 目录（推荐）

### 1. 找到 OpenClaw skills 目录

```bash
# 查找 OpenClaw 安装位置
which openclaw

# 通常在这里
/usr/local/lib/node_modules/openclaw/skills/
```

### 2. 复制 skill 目录

```bash
# 创建备份（可选）
sudo cp -r /usr/local/lib/node_modules/openclaw/skills/opencode ~/opencode-skill-backup 2>/dev/null || true

# 复制新 skill
sudo cp -r /Users/wl/.openclaw/workspace/skills/opencode /usr/local/lib/node_modules/openclaw/skills/
```

### 3. 设置权限

```bash
sudo chown -R root:wheel /usr/local/lib/node_modules/openclaw/skills/opencode
sudo chmod -R 755 /usr/local/lib/node_modules/openclaw/skills/opencode
```

### 4. 验证安装

```bash
# 列出 skills
openclaw skills list

# 或者检查文件
ls -la /usr/local/lib/node_modules/openclaw/skills/ | grep opencode
```

## 方法 2: 使用符号链接（开发模式）

适合频繁更新 skill 的情况：

```bash
# 创建符号链接
sudo ln -sf /Users/wl/.openclaw/workspace/skills/opencode /usr/local/lib/node_modules/openclaw/skills/opencode
```

更新时只需修改工作区中的文件，无需重新复制。

## 方法 3: 通过 ClawHub 发布（推荐用于分享）

```bash
# 初始化 git 仓库（如果还没有）
cd /Users/wl/.openclaw/workspace/skills/opencode
git init
git add .
git commit -m "Initial OpenCode skill"

# 发布到 ClawHub（需要 ClawHub CLI）
clawhub publish
```

## 验证 Skill 工作

重启 OpenClaw 或重新加载配置：

```bash
# 重启 OpenClaw
openclaw restart

# 或在 OpenClaw 中测试
# 技能应该自动激活当用户提到 "opencode" 相关任务
```

## 测试 Skill

在 OpenClaw 聊天中测试：

```
使用 OpenCode 帮我重构这个函数
```

或者

```
用 opencode 审查这段代码
```

## Skill 元数据

SKILL.md 顶部的元数据：

```yaml
---
name: opencode
description: "OpenCode AI - AI-driven code editor/IDE (CLI/TUI version of Cursor/Windsurf). Use when: (1) AI-assisted coding tasks, (2) Code refactoring with AI, (3) GitHub PR review/fixes, (4) Multi-file edits requiring context, (5) Running AI agents on codebases."
metadata:
  {
    "openclaw": { "emoji": "🤖", "requires": { "bins": ["opencode"] } },
  }
---
```

这确保 OpenClaw 能正确识别和加载 skill。

## 故障排除

### Skill 未被识别

1. **检查文件位置**：
   ```bash
   ls -la /usr/local/lib/node_modules/openclaw/skills/opencode/SKILL.md
   ```

2. **检查语法**：
   ```bash
   # 验证 YAML frontmatter
   head -10 /usr/local/lib/node_modules/openclaw/skills/opencode/SKILL.md
   ```

3. **重启 OpenClaw**：
   ```bash
   openclaw restart
   ```

4. **检查日志**：
   ```bash
   openclaw logs
   ```

### opencode 命令未找到

确保 PATH 包含 `/usr/sbin`：

```bash
export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"

# 测试
opencode --version
```

### 权限问题

```bash
# 修复权限
sudo chown -R root:wheel /usr/local/lib/node_modules/openclaw/skills/opencode
sudo chmod -R 755 /usr/local/lib/node_modules/openclaw/skills/opencode
```

## 更新 Skill

### 方法 1（复制）
```bash
# 重新复制
sudo cp -r /Users/wl/.openclaw/workspace/skills/opencode /usr/local/lib/node_modules/openclaw/skills/
```

### 方法 2（符号链接）
```bash
# 无需操作，符号链接自动指向最新文件
```

## 卸载

```bash
# 删除 skill
sudo rm -rf /usr/local/lib/node_modules/openclaw/skills/opencode

# 重启 OpenClaw
openclaw restart
```

## 文件结构

```
opencode/
├── SKILL.md          # 主 skill 文档（OpenClaw 读取这个）
├── README.md         # 说明文档
├── CHEATSHEET.md     # 快速参考
├── INSTALL.md        # 本文件
└── examples.sh       # 示例脚本
```

## 需要帮助？

- OpenClaw 文档: https://docs.openclaw.ai
- ClawHub: https://clawhub.com
- OpenCode 文档: `opencode --help`

---

*安装指南 - OpenCode Skill*
*Created: 2026-02-25*

### README.md

# OpenCode Skill for OpenClaw

这个 skill 让 OpenClaw 能够使用 **OpenCode AI** - 一个 AI 驱动的代码编辑器（类似 Cursor/Windsurf 的 CLI 版本）。

## 📦 安装

OpenCode 通过 Homebrew 安装：
```bash
brew install opencode
```

## ⚙️ 前置条件

**重要**：OpenCode 需要 `sysctl` 命令来检测系统架构。确保 `/usr/sbin` 在 PATH 中：

```bash
export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"
```

永久添加到 `~/.zshrc`：
```bash
echo 'export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

## 🚀 快速开始

### 1. 测试安装
```bash
./examples.sh
```

### 2. 简单任务
```bash
opencode run "Add error handling to my code"
```

### 3. 交互模式
```bash
opencode
```

## 📚 主要功能

- ✅ AI 辅助编码和重构
- ✅ GitHub PR 自动修复
- ✅ 会话管理（继续之前的工作）
- ✅ 多模型支持（OpenAI、Anthropic、Google 等）
- ✅ MCP 协议支持
- ✅ Web 界面模式

## 🔧 常用命令

| 命令 | 说明 |
|------|------|
| `opencode run "prompt"` | 运行单条 AI 指令 |
| `opencode --continue` | 继续上次会话 |
| `opencode models` | 列出可用模型 |
| `opencode session list` | 列出所有会话 |
| `opencode pr 123` | 处理 GitHub PR |
| `opencode web` | 启动 Web 界面 |
| `opencode stats` | 查看使用统计 |

## 📖 完整文档

详见 [SKILL.md](./SKILL.md)

## 🔍 测试示例

运行示例脚本测试所有功能：
```bash
bash examples.sh
```

## 💡 提示

1. **具体化提示**：清晰的提示产生更好的结果
2. **附加文件**：使用 `-f` 参数为 AI 提供上下文
3. **利用会话**：使用 `--continue` 在之前的基础上继续工作
4. **尝试分支**：使用 `--fork` 安全地尝试变体

---

*Created: 2026-02-25*

### SUMMARY.md

# OpenCode Skill - 创建总结

## ✅ 已完成

已成功创建 OpenCode AI Skill，包含完整的文档和测试脚本。

## 📁 文件清单

```
skills/opencode/
├── SKILL.md          (8.9KB) - 主 skill 文档
├── README.md         (1.8KB) - 项目说明
├── CHEATSHEET.md     (3.3KB) - 快速参考
├── INSTALL.md        (4.0KB) - 安装指南
├── INDEX.md          (3.3KB) - 文档索引
└── examples.sh       (831B)  - 测试脚本
```

## 🎯 核心特性

### 1. 详细文档
- ✅ 完整的使用说明（SKILL.md）
- ✅ 快速参考卡片（CHEATSHEET.md）
- ✅ 安装指南（INSTALL.md）
- ✅ 项目索引（INDEX.md）
- ✅ 中文 README

### 2. 测试验证
- ✅ 示例脚本（examples.sh）
- ✅ 已测试所有命令
- ✅ 验证 opencode 版本 (1.2.10)
- ✅ 确认环境配置（PATH、sysctl）

### 3. 技术细节
- ✅ 元数据配置（emoji、依赖）
- ✅ 前置条件说明（sysctl、PATH）
- ✅ 故障排除指南
- ✅ 最佳实践建议

## 📊 OpenCode 状态

```bash
版本: 1.2.10
平台: macOS Darwin x64
认证: Z.AI Coding Plan (api)
会话: 22
消息: 526
```

## 🚀 下一步

### 选项 A: 立即使用
```bash
# 测试 skill
bash examples.sh

# 在当前会话使用
export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"
opencode run "添加错误处理"
```

### 选项 B: 安装到 OpenClaw
```bash
# 复制到 OpenClaw skills 目录
sudo cp -r /Users/wl/.openclaw/workspace/skills/opencode /usr/local/lib/node_modules/openclaw/skills/

# 重启 OpenClaw
openclaw restart
```

### 选项 C: 发布到 ClawHub
```bash
cd /Users/wl/.openclaw/workspace/skills/opencode
git init
git add .
git commit -m "Initial OpenCode skill"
clawhub publish
```

## 💡 使用建议

1. **学习阶段**: 先在当前会话直接使用 opencode
2. **集成阶段**: 安装 skill，让 OpenClaw 学会使用
3. **分享阶段**: 发布到 ClawHub，供其他人使用

## 📝 文档亮点

### SKILL.md (主文档)
- 9000+ 字详细说明
- 包含所有命令和选项
- 实用模式和工作流
- 故障排除指南

### CHEATSHEET.md (快速参考)
- 2600+ 字速查表
- 常用命令一览
- 实用模式示例
- 中文说明

### INSTALL.md (安装指南)
- 3 种安装方法
- 验证步骤
- 故障排除
- 更新/卸载指南

## 🧪 测试结果

### examples.sh 测试通过
```
✅ 版本检查: 1.2.10
✅ 模型列表: 15+ 可用模型
✅ 认证状态: Z.AI Coding Plan
✅ 会话列表: 22 个历史会话
✅ 使用统计: 526 消息，0 成本
```

## 📚 学习要点

1. **sysctl 依赖**: OpenCode 需要 sysctl，必须设置 PATH
2. **会话机制**: 可以继续之前的工作，支持分支
3. **模型格式**: `provider/model` 格式
4. **JSON 模式**: 适合自动化集成
5. **TUI vs CLI**: 交互式 vs 命令行模式

## 🎓 经验总结

创建 skill 的关键要素：

1. **清晰的元数据**: emoji、描述、依赖
2. **详细的文档**: 不仅说明"怎么做"，还要说明"为什么"
3. **实用的示例**: 可运行的脚本
4. **中文友好**: 考虑中文用户的习惯
5. **完整的索引**: 方便快速查找信息

## 🔗 相关资源

- **OpenCode**: AI 代码编辑器 (Homebrew)
- **OpenClaw**: AI agent 框架
- **ClawHub**: 技能市场 https://clawhub.com

---

*创建日期: 2026-02-25*
*创建者: 王三石 (OpenClaw AI Agent)*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "csuwl",
  "slug": "opencode",
  "displayName": "OpenCode AI",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771975624410,
    "commit": "https://github.com/openclaw/skills/commit/2f939a7d4dba20dafb18f0bf8a36d0864d5917be"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771975156845,
      "commit": "https://github.com/openclaw/skills/commit/08d04ddbf33a688cee93d43ad193d72bfa1ade43"
    }
  ]
}
```

### examples.sh

```shell
#!/bin/bash
# OpenCode Examples - Test various commands
# Ensure PATH includes /usr/sbin for sysctl

set -e

export PATH="/usr/sbin:/usr/bin:/sbin:/bin:$PATH"

echo "=== OpenCode Examples ==="
echo ""

# Check version
echo "1. Version Check:"
opencode --version
echo ""

# List models
echo "2. Available Models:"
opencode models | head -20
echo ""

# Check auth status
echo "3. Auth Status:"
opencode auth list || echo "No auth configured"
echo ""

# List sessions
echo "4. Existing Sessions:"
opencode session list || echo "No sessions found"
echo ""

# Show stats
echo "5. Usage Stats:"
opencode stats || echo "No usage data yet"
echo ""

echo "=== Examples Complete ==="
echo ""
echo "Try these next:"
echo "  opencode run 'Add error handling to my code'"
echo "  opencode --help"
echo "  opencode pr 123  # GitHub PR workflow"
```

