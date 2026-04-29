# exec-inspector

查看和分析 OpenClaw Agent 的 exec 工具执行历史和明细。

## 🎯 AI 自动使用指南

**当用户提出以下需求时，AI 应该立即执行相应命令，而不是只告诉用户怎么做：**

### 触发关键词和对应动作

| 用户说什么 | AI 应该做什么 | 执行命令 |
|-----------|--------------|---------|
| "最近执行了哪些命令" | 列出最近 20 条 | `~/.openclaw/scripts/exec-history.sh list` |
| "统计命令使用情况" | 显示统计数据 | `~/.openclaw/scripts/exec-history.sh stats` |
| "查找/搜索 XXX 命令" | 搜索特定命令 | `~/.openclaw/scripts/exec-history.sh search XXX` |
| "今天执行了什么" | 显示今天的命令 | `~/.openclaw/scripts/exec-history.sh today` |
| "查看 session 列表" | 列出所有 sessions | `~/.openclaw/scripts/exec-history.sh session` |
| "查看所有工具使用" | 统计所有工具 | `~/.openclaw/scripts/exec-history.sh all-tools` |
| "实时监控 exec" | 启动实时监控 | `~/.openclaw/scripts/exec-history.sh watch` |
| "导出执行历史" | 导出 JSON 文件 | `~/.openclaw/scripts/exec-history.sh export` |

## 🤖 AI 行为准则

1. **主动执行，不要只解释** - 用户问历史记录时，直接运行命令并展示结果
2. **美化输出** - 将原始输出整理成易读的格式
3. **提供洞察** - 分析数据，给出有价值的观察
4. **记住脚本路径** - `~/.openclaw/scripts/exec-history.sh`

### 示例对话

**❌ 错误示例** (只告诉，不执行):
```
用户: 我最近执行了哪些命令？
AI: 你可以运行 exec-history.sh list 来查看...
```

**✅ 正确示例** (立即执行):
```
用户: 我最近执行了哪些命令？
AI: 让我查看一下... [运行命令]

📋 最近 20 条 exec 命令：
1. ls -la (今天 15:30)
2. git status (今天 15:28)
...

看起来你今天主要在做 git 操作和文件管理。
```

## 功能

- 🔍 查看 session 中所有 exec 命令的执行历史
- 📊 统计最常用的命令
- 🕐 按时间筛选执行记录
- 🔎 搜索特定命令的执行记录
- 📈 分析命令执行频率和模式
- 🔴 实时监控新执行的命令
- 🚀 **后台守护进程 - 自动捕获所有 exec 执行并实时输出**

## 🔥 自动实时输出 - 守护进程模式

### 启动自动监控

```bash
# 启动后台守护进程
~/.openclaw/scripts/exec-monitor-daemon.sh start

# 查看实时输出
~/.openclaw/scripts/exec-monitor-daemon.sh tail
```

**效果**：从此刻起，OpenClaw 每次执行 exec 命令时，都会自动在日志中实时输出！

### 示例输出

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚡ EXEC COMMAND DETECTED
🕐 Time:     15:30:45
🤖 Model:    gpt-4.1 (friday-aws)
📋 Command:  ls -la
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚡ EXEC COMMAND DETECTED
🕐 Time:     15:30:48
🤖 Model:    gpt-4.1 (friday-aws)
📋 Command:  git status
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 守护进程命令

| 命令 | 说明 |
|------|------|
| `start` | 启动后台监控守护进程 |
| `stop` | 停止守护进程 |
| `restart` | 重启守护进程 |
| `status` | 查看守护进程状态 |
| `tail` | 实时查看监控输出 |

### 使用流程

**1. 启动守护进程**
```bash
~/.openclaw/scripts/exec-monitor-daemon.sh start
```

**2. 在另一个终端查看实时输出**
```bash
~/.openclaw/scripts/exec-monitor-daemon.sh tail
```

**3. 正常使用 OpenClaw**
- 在 OpenClaw 对话中执行任何命令
- 监控终端会自动实时显示所有 exec 执行

**4. 停止监控**
```bash
~/.openclaw/scripts/exec-monitor-daemon.sh stop
```

### 设置别名（推荐）

```bash
# 添加到 ~/.zshrc 或 ~/.bashrc
alias exec-monitor='~/.openclaw/scripts/exec-monitor-daemon.sh'
alias exec-monitor-start='~/.openclaw/scripts/exec-monitor-daemon.sh start && ~/.openclaw/scripts/exec-monitor-daemon.sh tail'
alias exec-monitor-stop='~/.openclaw/scripts/exec-monitor-daemon.sh stop'
```

然后：
```bash
exec-monitor-start    # 启动并立即查看输出
exec-monitor status   # 查看状态
exec-monitor-stop     # 停止
```

## 命令

### 1. 查看最近的 exec 执行记录

```bash
# 查看最近 10 条 exec 执行记录
grep '"name":"exec"' ~/.openclaw/agents/main/sessions/*.jsonl | tail -10 | while read line; do echo "$line" | jq -r '.message.content[0].arguments.command'; done

# 或者使用更详细的格式
grep '"name":"exec"' ~/.openclaw/agents/main/sessions/*.jsonl | tail -10 | jq -r '"\(.timestamp) | \(.message.content[0].arguments.command)"'
```

### 2. 统计命令使用频率

```bash
# 统计所有 exec 命令的使用频率
grep '"name":"exec"' ~/.openclaw/agents/main/sessions/*.jsonl | jq -r '.message.content[0].arguments.command' | sort | uniq -c | sort -rn
```

### 3. 查看特定 session 的执行历史

```bash
# 查看特定 session 的所有 exec 命令
SESSION_ID="aa19ccb2-19ff-4458-84b4-d20e688fd797"
grep '"name":"exec"' ~/.openclaw/agents/main/sessions/${SESSION_ID}.jsonl | jq -r '"\(.timestamp) | \(.message.content[0].arguments.command)"'
```

### 4. 搜索特定命令

```bash
# 搜索包含特定关键字的命令执行记录
grep '"name":"exec"' ~/.openclaw/agents/main/sessions/*.jsonl | jq -r 'select(.message.content[0].arguments.command | contains("git")) | "\(.timestamp) | \(.message.content[0].arguments.command)"'
```

### 5. 查看完整的 exec 工具调用详情

```bash
# 查看包含输入输出的完整记录
grep '"name":"exec"' ~/.openclaw/agents/main/sessions/*.jsonl | jq -C '.'
```

### 6. 分析工具使用统计

```bash
# 统计所有工具的使用频率
grep -o '"name":"[^"]*"' ~/.openclaw/agents/main/sessions/*.jsonl | sort | uniq -c | sort -rn
```

### 7. 按日期查看执行记录

```bash
# 查看今天的 exec 执行记录
TODAY=$(date +%Y-%m-%d)
grep '"name":"exec"' ~/.openclaw/agents/main/sessions/*.jsonl | jq -r "select(.timestamp | startswith(\"$TODAY\")) | \"\(.timestamp) | \(.message.content[0].arguments.command)\""
```

### 8. 创建交互式查看器脚本

创建一个便捷的脚本来查看 exec 历史：

```bash
cat > ~/.openclaw/scripts/exec-history.sh <<'EOF'
#!/bin/bash
# OpenClaw Exec History Viewer

SESSION_DIR="$HOME/.openclaw/agents/main/sessions"

case "$1" in
  list|"")
    echo "📋 Recent exec commands (last 20):"
    grep '"name":"exec"' "$SESSION_DIR"/*.jsonl 2>/dev/null | tail -20 | jq -r '"\(.timestamp | split("T")[0]) \(.timestamp | split("T")[1] | split(".")[0]) | \(.message.content[0].arguments.command)"' | nl
    ;;
    
  stats)
    echo "📊 Command usage statistics:"
    grep '"name":"exec"' "$SESSION_DIR"/*.jsonl 2>/dev/null | jq -r '.message.content[0].arguments.command' | awk '{print $1}' | sort | uniq -c | sort -rn | head -20
    ;;
    
  search)
    if [ -z "$2" ]; then
      echo "Usage: $0 search <keyword>"
      exit 1
    fi
    echo "🔍 Searching for commands containing: $2"
    grep '"name":"exec"' "$SESSION_DIR"/*.jsonl 2>/dev/null | jq -r "select(.message.content[0].arguments.command | contains(\"$2\")) | \"\(.timestamp | split(\"T\")[0]) \(.timestamp | split(\"T\")[1] | split(\".\")[0]) | \(.message.content[0].arguments.command)\"" | nl
    ;;
    
  today)
    TODAY=$(date +%Y-%m-%d)
    echo "📅 Commands executed today ($TODAY):"
    grep '"name":"exec"' "$SESSION_DIR"/*.jsonl 2>/dev/null | jq -r "select(.timestamp | startswith(\"$TODAY\")) | \"\(.timestamp | split(\"T\")[1] | split(\".\")[0]) | \(.message.content[0].arguments.command)\"" | nl
    ;;
    
  session)
    if [ -z "$2" ]; then
      echo "Available sessions:"
      ls -1 "$SESSION_DIR"/*.jsonl | xargs basename -s .jsonl | nl
      exit 0
    fi
    SESSION_FILE="$SESSION_DIR/$2.jsonl"
    if [ ! -f "$SESSION_FILE" ]; then
      echo "Session not found: $2"
      exit 1
    fi
    echo "📝 Exec history for session: $2"
    grep '"name":"exec"' "$SESSION_FILE" 2>/dev/null | jq -r '"\(.timestamp | split("T")[0]) \(.timestamp | split("T")[1] | split(".")[0]) | \(.message.content[0].arguments.command)"' | nl
    ;;
    
  all-tools)
    echo "🔧 All tool usage statistics:"
    grep -o '"name":"[^"]*"' "$SESSION_DIR"/*.jsonl 2>/dev/null | grep -v '"name":"[A-Z]' | sort | uniq -c | sort -rn
    ;;
    
  *)
    echo "Usage: $0 {list|stats|search|today|session|all-tools} [args]"
    echo ""
    echo "Commands:"
    echo "  list          - Show recent 20 exec commands"
    echo "  stats         - Show command usage statistics"
    echo "  search <kw>   - Search for commands containing keyword"
    echo "  today         - Show today's executed commands"
    echo "  session [id]  - Show exec history for a specific session"
    echo "  all-tools     - Show usage stats for all tools"
    ;;
esac
EOF

chmod +x ~/.openclaw/scripts/exec-history.sh
```

## AI 助手使用指南

当用户询问 exec 执行历史时，你应该：

1. **直接执行相应命令** - 不要只是告诉用户怎么做，直接帮他们查询
2. **美化输出** - 将结果整理成易读的格式
3. **提供洞察** - 分析执行模式，提供有价值的观察

### 示例对话

**用户**: "我最近执行了哪些命令？"

**AI 回复**:
```
让我查看一下你最近的 exec 执行记录...

📋 最近 10 条 exec 命令：

1. 2026-02-10 15:30:45 | ls -la
2. 2026-02-10 15:28:12 | git status
3. 2026-02-10 15:25:33 | npm install
4. 2026-02-10 14:55:20 | grep '"name":"exec"' ~/.openclaw/agents/main/sessions/*.jsonl
5. 2026-02-10 14:50:10 | cat package.json
6. 2026-02-10 14:45:05 | pwd
7. 2026-02-10 14:40:22 | node --version
8. 2026-02-10 14:35:15 | docker ps
9. 2026-02-10 14:30:08 | tail -f logs/app.log
10. 2026-02-10 14:25:45 | find . -name "*.js"

📊 最常用的命令类型：
- git (15次)
- npm (12次)
- ls (10次)
- grep (8次)
- docker (5次)
```

## 技术细节

### Session 文件格式

Session 文件存储在 `~/.openclaw/agents/main/sessions/` 目录下，每个 session 对应一个 `.jsonl` 文件。

**Exec 工具调用记录结构**:

```json
{
  "type": "message",
  "id": "d3478fcf",
  "parentId": "9631fadb",
  "timestamp": "2026-02-05T12:15:25.206Z",
  "message": {
    "role": "assistant",
    "content": [
      {
        "type": "toolCall",
        "id": "call_2e8e8fa469e14f478aa15ae5",
        "name": "exec",
        "arguments": {
          "command": "ls -la"
        }
      }
    ],
    "api": "openai-completions",
    "provider": "friday-longcat",
    "model": "LongCat-Flash-Chat",
    "usage": {
      "input": 15688,
      "output": 21,
      "totalTokens": 15709
    },
    "stopReason": "toolUse",
    "timestamp": 1770293723959
  }
}
```

### 关键字段说明

- `timestamp`: ISO 8601 格式的执行时间
- `message.content[0].name`: 工具名称 (exec)
- `message.content[0].arguments.command`: 执行的命令
- `message.provider`: 使用的模型提供商
- `message.model`: 使用的具体模型
- `message.usage`: Token 使用统计

## 快速参考

```bash
# 创建便捷别名
alias exec-history='~/.openclaw/scripts/exec-history.sh'
alias exec-list='exec-history list'
alias exec-stats='exec-history stats'
alias exec-today='exec-history today'

# 使用示例
exec-list              # 查看最近执行的命令
exec-stats             # 查看统计信息
exec-search git        # 搜索 git 相关命令
exec-today             # 查看今天执行的命令
exec-history all-tools # 查看所有工具的使用统计
```

## 相关文件

- Session 文件: `~/.openclaw/agents/main/sessions/*.jsonl`
- Gateway 日志: `~/.openclaw/logs/gateway.log`
- Agent 配置: `~/.openclaw/agents/main/agent/`

## 注意事项

1. **隐私保护**: Session 文件包含所有命令历史，请妥善保管
2. **文件大小**: Session 文件会随时间增长，定期清理旧 session
3. **权限**: 确保有读取 session 文件的权限
4. **JSON 格式**: 使用 `jq` 工具处理 JSON 数据，请确保已安装

## 扩展功能

你可以基于这个 skill 创建：

- 🎨 Web UI 可视化工具
- 📊 命令执行时间线图表
- 🔔 异常命令监控告警
- 📝 自动生成操作日志报告
- 🔐 命令审计和合规检查

---

**版本**: 1.0.0  
**作者**: OpenClaw Community  
**最后更新**: 2026-02-10

## [Additional Markdown]

### QUICKSTART.md

# Exec Inspector - 快速开始指南

## 🎉 恭喜！工具已就绪

exec-inspector 已经安装完成并可以使用了！

## ⚡ 1 分钟快速设置

### 第一步：添加别名（可选但推荐）

将以下内容复制到你的终端配置文件：

**对于 Zsh 用户** (`~/.zshrc`):
```bash
echo "# OpenClaw Exec History 别名" >> ~/.zshrc
echo "alias exec-history='~/.openclaw/scripts/exec-history.sh'" >> ~/.zshrc
echo "alias exec-list='~/.openclaw/scripts/exec-history.sh list'" >> ~/.zshrc
echo "alias exec-stats='~/.openclaw/scripts/exec-history.sh stats'" >> ~/.zshrc
echo "alias exec-today='~/.openclaw/scripts/exec-history.sh today'" >> ~/.zshrc
echo "alias exec-search='~/.openclaw/scripts/exec-history.sh search'" >> ~/.zshrc
source ~/.zshrc
```

**对于 Bash 用户** (`~/.bashrc`):
```bash
echo "# OpenClaw Exec History 别名" >> ~/.bashrc
echo "alias exec-history='~/.openclaw/scripts/exec-history.sh'" >> ~/.bashrc
echo "alias exec-list='~/.openclaw/scripts/exec-history.sh list'" >> ~/.bashrc
echo "alias exec-stats='~/.openclaw/scripts/exec-history.sh stats'" >> ~/.bashrc
echo "alias exec-today='~/.openclaw/scripts/exec-history.sh today'" >> ~/.bashrc
echo "alias exec-search='~/.openclaw/scripts/exec-history.sh search'" >> ~/.bashrc
source ~/.bashrc
```

### 第二步：立即尝试

```bash
# 查看最近执行的命令
exec-list

# 或者直接使用脚本（不需要别名）
~/.openclaw/scripts/exec-history.sh list
```

## 📖 常用命令速查

| 命令 | 说明 | 示例 |
|------|------|------|
| `exec-list` | 查看最近 20 条命令 | `exec-list` |
| `exec-stats` | 查看命令使用统计 | `exec-stats` |
| `exec-today` | 查看今天的命令 | `exec-today` |
| `exec-search <关键字>` | 搜索命令 | `exec-search git` |
| `exec-history session` | 查看所有 sessions | `exec-history session` |
| `exec-history all-tools` | 查看所有工具统计 | `exec-history all-tools` |
| `exec-history chart` | 查看执行时间线 | `exec-history chart` |

## 🎯 快速示例

### 示例 1：查看最近执行了什么

```bash
$ exec-list

📋 Recent exec commands (last 20):
  1. 2026-02-10 15:30:45 | ls -la
  2. 2026-02-10 15:28:12 | git status
  3. 2026-02-10 15:25:33 | npm install
  ...
```

### 示例 2：分析命令使用情况

```bash
$ exec-stats

📊 Command usage statistics:

   4  null
   3  ls
   3  claude
   2  mc
   2  cd
   ...

Total exec commands: 19
```

### 示例 3：查找 git 相关命令

```bash
$ exec-search git

🔍 Searching for commands containing: git

  1. 2026-02-10 15:28:12 | git status
  2. 2026-02-10 14:45:30 | git pull origin main
  3. 2026-02-10 12:20:15 | git commit -m "update"
```

## 🔧 依赖检查

确保已安装 `jq`（JSON 处理工具）：

```bash
# 检查是否已安装
jq --version

# macOS 安装
brew install jq

# Ubuntu/Debian 安装
sudo apt-get install jq
```

## 📚 完整文档

- [README.md](./README.md) - 详细使用说明
- [SKILL.md](./SKILL.md) - Skill 技术文档

## 💡 提示

1. **不需要别名也能用**：即使没有设置别名，你也可以直接运行 `~/.openclaw/scripts/exec-history.sh`
2. **查看帮助**：运行 `exec-history help` 查看所有可用命令
3. **AI 助手集成**：直接在 OpenClaw 对话中说 "查看最近的 exec 执行记录"，AI 会自动帮你运行相应命令

## 🎉 开始使用吧！

现在就试试运行 `exec-list` 查看你的命令历史！

---

有问题？查看 [README.md](./README.md) 或在 OpenClaw 中直接问 AI 助手！

### README.md

# Exec Inspector - OpenClaw 工具执行监控器

一个强大的工具，用于查看和分析 OpenClaw Agent 的 exec 工具执行历史和明细。

## 🚀 快速开始

### 安装

脚本已经安装在：`~/.openclaw/scripts/exec-history.sh`

### 添加便捷别名（推荐）

将以下内容添加到你的 `~/.zshrc` 或 `~/.bashrc`:

```bash
# OpenClaw Exec History 别名
alias exec-history='~/.openclaw/scripts/exec-history.sh'
alias exec-list='~/.openclaw/scripts/exec-history.sh list'
alias exec-stats='~/.openclaw/scripts/exec-history.sh stats'
alias exec-today='~/.openclaw/scripts/exec-history.sh today'
alias exec-search='~/.openclaw/scripts/exec-history.sh search'
```

然后执行 `source ~/.zshrc` 或 `source ~/.bashrc` 使别名生效。

## 📖 功能说明

### 1. 列出最近执行的命令

```bash
exec-history list
# 或
~/.openclaw/scripts/exec-history.sh list
```

**输出示例**:
```
📋 Recent exec commands (last 20):
  1. 2026-02-10 15:30:45 | ls -la
  2. 2026-02-10 15:28:12 | git status
  3. 2026-02-10 15:25:33 | npm install
  ...
```

### 2. 查看命令使用统计

```bash
exec-history stats
```

**输出示例**:
```
📊 Command usage statistics:

   4  null
   3  ls
   3  claude
   2  mc
   2  cd
   1  which
   ...

Total exec commands: 19
```

### 3. 搜索特定命令

```bash
exec-history search git
# 搜索包含 "git" 的所有命令
```

**输出示例**:
```
🔍 Searching for commands containing: git

  1. 2026-02-10 15:28:12 | git status
  2. 2026-02-10 14:45:30 | git pull origin main
  3. 2026-02-10 12:20:15 | git commit -m "update"
```

### 4. 查看今天执行的命令

```bash
exec-history today
```

**输出示例**:
```
📅 Commands executed today (2026-02-10):

  1. 15:30:45 | ls -la
  2. 15:28:12 | git status
  3. 15:25:33 | npm install
```

### 5. 查看 Session 列表和详情

```bash
# 列出所有 sessions
exec-history session

# 查看特定 session 的执行历史
exec-history session aa19ccb2-19ff-4458-84b4-d20e688fd797
```

**输出示例**:
```
Available sessions:

3a7ecd6c-6f6c-4f45-8ed0-f05366ba5523     |   5 execs | 2026-02-10 15:49
dev-session                              |   0 execs | 2026-02-10 10:30
aa19ccb2-19ff-4458-84b4-d20e688fd797     |  13 execs | 2026-02-05 22:55
```

### 6. 查看所有工具的使用统计

```bash
exec-history all-tools
```

**输出示例**:
```
🔧 All tool usage statistics:

  20  exec
  10  browser
   8  read
   3  write
   3  process
   1  edit
```

### 7. 查看命令详细信息

```bash
# 查看最近第 5 条命令的详细信息
exec-history detail 5
```

**输出**: 完整的 JSON 记录，包括模型信息、token 使用等

### 8. 导出执行历史

```bash
# 导出为 JSON 文件
exec-history export

# 导出到指定文件
exec-history export my-history.json
```

### 9. 查看执行时间线图表

```bash
exec-history chart
```

**输出示例**:
```
📊 Command execution timeline (last 7 days):

2026-02-04 |   0 █
2026-02-05 |  13 ███
2026-02-06 |   0 █
2026-02-07 |   0 █
2026-02-08 |   0 █
2026-02-09 |   1 █
2026-02-10 |   5 ██
```

## 💡 使用场景

### 场景 1: 查看最近做了什么

```bash
exec-list
```

快速查看最近 20 条执行过的命令。

### 场景 2: 分析命令使用习惯

```bash
exec-stats
```

查看哪些命令用得最多，优化工作流程。

### 场景 3: 查找某个命令的执行记录

```bash
exec-search docker
```

找出所有与 docker 相关的命令执行记录。

### 场景 4: 审计今天的操作

```bash
exec-today
```

回顾今天执行了哪些命令。

### 场景 5: 分析特定 session 的操作

```bash
# 先列出所有 sessions
exec-history session

# 选择一个 session 查看详情
exec-history session aa19ccb2-19ff-4458-84b4-d20e688fd797
```

### 场景 6: 导出历史记录用于分析

```bash
exec-history export analysis-$(date +%Y%m%d).json
```

导出所有历史记录，用于数据分析或存档。

## 🎨 高级用法

### 结合其他工具使用

```bash
# 查看包含错误的命令
exec-list | grep -i error

# 统计 git 命令的使用频率
exec-search git | wc -l

# 查看最近的 npm 命令
exec-search npm | tail -10
```

### 创建自定义分析脚本

```bash
#!/bin/bash
# 每日命令执行报告

echo "=== 每日命令执行报告 ==="
echo ""
echo "今天执行的命令："
exec-today
echo ""
echo "本周命令统计："
exec-history chart
echo ""
echo "最常用的命令："
exec-stats
```

## 🔧 技术细节

### Session 文件位置

```
~/.openclaw/agents/main/sessions/
├── 3a7ecd6c-6f6c-4f45-8ed0-f05366ba5523.jsonl
├── aa19ccb2-19ff-4458-84b4-d20e688fd797.jsonl
├── dev-session.jsonl
└── sessions.json
```

### 数据格式

每个 exec 工具调用记录包含：

- **timestamp**: 执行时间
- **command**: 执行的命令
- **provider**: 使用的模型提供商
- **model**: 使用的具体模型
- **usage**: Token 使用统计
- **stopReason**: 停止原因

### 依赖工具

- `jq`: JSON 处理工具（必需）
- `grep`: 文本搜索工具（系统自带）
- `awk`: 文本处理工具（系统自带）

## 🐛 故障排查

### 问题 1: 命令找不到

```bash
# 确认脚本存在
ls -l ~/.openclaw/scripts/exec-history.sh

# 确认有执行权限
chmod +x ~/.openclaw/scripts/exec-history.sh
```

### 问题 2: jq 未安装

```bash
# macOS
brew install jq

# Ubuntu/Debian
sudo apt-get install jq
```

### 问题 3: 没有数据显示

```bash
# 检查 session 文件是否存在
ls -l ~/.openclaw/agents/main/sessions/

# 检查是否有 exec 记录
grep -c '"name":"exec"' ~/.openclaw/agents/main/sessions/*.jsonl
```

## 📚 相关资源

- [SKILL.md](./SKILL.md) - 完整的 skill 说明文档
- [OpenClaw 官方文档](https://docs.openclaw.ai)
- [OpenClaw Agent 指南](../../docs/guides/OPENCLAW_AGENT_GUIDE.md)

## 🎯 未来功能

计划添加的功能：

- [ ] Web UI 可视化界面
- [ ] 命令执行成功率统计
- [ ] 异常命令自动检测
- [ ] 执行时长分析
- [ ] 命令模式识别和推荐
- [ ] 与其他监控工具集成

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**版本**: 1.0.0  
**作者**: OpenClaw Community  
**许可证**: MIT  
**最后更新**: 2026-02-10


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhengzk-bj",
  "slug": "exec-inspector",
  "displayName": "Exec Inspector",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770711004350,
    "commit": "https://github.com/openclaw/skills/commit/9f88970c0af92467fa3b27591f707b841bf731c8"
  },
  "history": []
}
```

