---
name: long-task-monitor
description: 长任务监控方案 V2。实现 Worker-Monitor 架构，Monitor 通过 hook-logger 日志监控 Worker 状态，每轮 10 分钟通过 Announce 汇报。采用主会话轮询机制（因子代理 sessions_send 限制）。推荐 OpenClaw 2.21+。触发词：长任务、监控任务、任务监控。
---

> **注意**：本 Skill 依赖 **hook-logger** 插件读取 Worker 状态，必须先安装。

当用户说"长任务"、"监控任务"、"执行训练"等需要长时间运行任务时使用此技能。

## 功能

实现长任务监控方案（V2）：
- 创建 Worker 执行长任务
- 创建 Monitor 监控 Worker 状态（每轮 10 分钟）
- 主会话轮询处理 Monitor 汇报
- 任务完成时自动清理 Worker/Monitor sessions

## English Description

**Long-running task monitoring solution (V2).** Implements Worker-Monitor architecture: Monitor tracks Worker status via hook-logger logs, reports to main session every 10 minutes via Announce. Uses main session polling mechanism due to subagent sessions_send limitation. Recommended for OpenClaw v2.21+.

**Note:** This skill is primarily designed for Chinese users, but the monitor/worker mechanism can be implemented independently by referring to `long-task-monitor-plan.md` in the skill folder.

**Trigger:** "长任务", "监控任务", "任务监控"

## 使用前提

### 1. 安装 hook-logger 插件

本方案依赖 hook-logger 插件读取 Worker 状态，必须先安装：

```bash
# 安装 hook-logger 插件
openclaw plugins install @scotthuang/hook-logger

# 或手动安装
cd ~/.openclaw/extensions/hook-logger
npm install
```

**注意**：确保 hook-logger 已更新到支持 `sessionKey` 记录的版本（用于过滤特定 Worker 的日志）。

### 2. 无需额外权限配置

- Monitor → 主会话：Announce（自动）
- 主会话 → Worker：sessions_send（parent→child 默认允许）

## 使用方式

### 启动长任务流程

```bash
# 1. 创建任务
node ~/.openclaw/workspace/skills/long-task-monitor/long-task.js start "任务描述" "worker命令"

# 2. 启动 Worker（获取 session key 后）
sessions_spawn(task="...", label="worker-xxx", cleanup="keep")

# 3. 更新 Worker Session Key
node long-task.js update <task_id> worker "<sessionKey>"

# 4. 启动 Monitor
sessions_spawn(task="...", label="monitor-xxx", cleanup="delete")

# 5. 更新 Monitor Session Key
node long-task.js update <task_id> monitor "<sessionKey>"

# 6. 任务完成时手动清理
node long-task.js complete <task_id> "结果描述"
```

### 快捷命令

```bash
# 创建任务
node long-task.js start "描述" "worker任务"

# 更新 Worker Session Key
node long-task.js update <task_id> worker "<sessionKey>"

# 更新 Monitor Session Key
node long-task.js update <task_id> monitor "<sessionKey>"

# 生成 Worker 启动命令
node long-task.js worker-command <task_id> "worker任务"

# 生成 Monitor 启动命令
node long-task.js monitor-command <task_id> <worker_session_key> 1

# 标记任务完成并清理 sessions
node long-task.js complete <task_id> "结果描述"

# 查看任务状态
node long-task.js status
```

## 任务文件夹结构

```
~/.openclaw/workspace/long-tasks/<task-id>/
├── task.json             # 任务信息（包含 workerSessionKey, monitorSessionKey）
├── status.json           # 最终状态（完成后）
└── monitor-rounds/       # Monitor 轮次记录
    ├── current-round.json # 当前轮次记录
    └── round-1.json      # 第一轮记录
```

## task.json 字段说明

```json
{
  "taskId": "task-xxx",
  "description": "任务描述",
  "workerTask": "pip install torch",
  "workerSessionKey": "agent:main:subagent:xxx",
  "monitorSessionKey": "agent:main:subagent:yyy",
  "createdAt": "2026-02-22T10:00:00Z",
  "status": "running",
  "monitorRound": 1,
  "workerRestartCount": 0
}
```

## Monitor 行为

1. **定期记录** - 写入 monitor-rounds/current-round.json（注：实际取决于执行频率）
2. **10 分钟到** - Announce 返回结果
3. **检测完成** - 发现 Worker agent_end 事件时返回
4. **检测挂掉** - 超过 5 分钟无日志时返回

## 轮询逻辑

| 轮次 | 行为 |
|------|------|
| 1-5 | 自动继续下一轮监控 |
| 6+ | 询问用户是否继续 |

## 注意事项

### 1. 任务完成时需要手动清理

当前版本需要手动执行 `complete` 命令清理 sessions：
```bash
node long-task.js complete <task_id> "结果描述"
```

### 2. Monitor 轮次日志

Monitor 尝试每分钟记录状态，但实际频率取决于 Worker 执行速度。如果 Worker 执行很快，可能只记录 1-2 次。

### 3. Session Key 更新

spawn Worker/Monitor 后，必须手动更新 task.json：
- 获取 Worker Session Key → 更新
- 获取 Monitor Session Key → 更新

### 4. 任务完成判断

- Monitor 会检测 `agent_end` 事件判断 Worker 是否完成
- 如果 Worker 已完成，Monitor 会返回"已完成"状态
- 主会话收到后需要手动执行 `complete` 清理

## 已知限制

1. **complete 命令有 bug** - 当前版本可能报 ReferenceError，需手动清理 sessions
2. **无法自动检测 Worker 完成** - 需要等待 Monitor 下一轮汇报
3. **Session Key 需要手动更新** - 无法自动获取

## 发布更新

如果修改了 skill：
```bash
cd ~/.openclaw/workspace/skills/long-task-monitor
# 未来如有 npm 包需求
```

## ⚠️ 安全说明

本 skill 已做安全加固：
- 使用 `execFile` + 参数数组防止命令注入
- 所有用户输入经过过滤（只允许安全字符，包含 `:` 用于 session keys）
- 依赖 `hook-logger` 插件，请确保来源可信

## ⚠️ 已知限制

- Monitor Agent 需要使用 exec 工具执行 shell 命令（写入监控日志），这是架构固有限制
- Session Key 必须包含 `:` 字符（如 `agent:main:subagent:xxx`），已修复过滤函数允许此字符

## [Additional Markdown]

### CHANGELOG.md

# Changelog - Long Task Monitor

## English

### v1.0.2 (2026-02-22)

#### 🔧 Fix
- Fix sanitizeInput to allow `:` character (needed for session keys like `agent:main:subagent:xxx`)

---

### v1.0.1 (2026-02-22)

#### 🔒 Security Fix
- Use `execFile` with argument arrays to prevent command injection
- Add input sanitization for all user-provided values (task IDs, session keys, descriptions)
- Add security comment at top of script
- Add metadata fields: runtime, permissions, capabilities, requiredBinaries

---

### v1.0.0 (2026-02-22)

#### 🎉 Initial Release
- **Worker-Monitor Architecture**: Long-running task monitoring solution V2
- **Monitor**: Tracks Worker status via hook-logger logs, 10 minutes per round, reports via Announce
- **Main Session Polling**: Uses polling mechanism due to subagent sessions_send limitation

---

## 中文

### v1.0.2 (2026-02-22)

#### 🔧 修复
- 修复 sanitizeInput 函数，允许 `:` 字符（session keys 需要）

---

### v1.0.1 (2026-02-22)

#### 🔒 安全修复
- 使用 `execFile` + 参数数组防止命令注入
- 对所有用户输入进行过滤（任务ID、session key、描述等）
- 脚本顶部添加安全注释
- 添加 metadata 字段：runtime, permissions, capabilities, requiredBinaries

---

### v1.0.0 (2026-02-22)

#### 🎉 初始版本
- **Worker-Monitor 架构**：长任务监控方案 V2
- **Monitor**：通过 hook-logger 日志监控 Worker，每轮 10 分钟 Announce 汇报
- **主会话轮询**：因子代理 sessions_send 限制采用轮询机制

### long-task-monitor-plan.md

# 长任务监控方案（V2）

## 背景

在训练模型等长时间运行的任务中，存在以下问题：
1. 任务执行时间可能长达数十分钟甚至数小时
2. 主会话无法了解任务的实时进度
3. 需要知道 Worker 是否卡住/完成/失败

## 相关技术背景

### 为什么采用"主会话轮询"架构？

在调研 OpenClaw v2.21 版本时，发现以下限制：

1. **子代理无法使用 sessions_send**
   - 子代理有硬编码的 `SUBAGENT_TOOL_DENY_ALWAYS` 列表
   - `sessions_send` 被默认禁止使用
   - 即使配置 `tools.sessions.visibility: "all"` 也无法覆盖
   - 官方建议使用 Announce 机制

2. **子代理无法使用 cron**
   - `cron` 也在 `SUBAGENT_TOOL_DENY_ALWAYS` 列表中
   - 无法主动定时触发任务

3. **Announce 机制限制**
   - 只能触发一次（任务完成时）
   - 无法定期触发

### 解决方案

因此采用**主会话轮询架构**：
- Monitor 通过 Announce 返回结果
- 主会话在收到汇报后，决定下一轮监控
- 利用"多轮对话"实现定期监控

### 依赖：hook-logger 插件

本方案依赖 `hook-logger` 插件来读取 Worker 的工作状态。

#### 安装指引

```bash
# 安装 hook-logger 插件
openclaw plugins install @scotthuang/hook-logger

# 或手动安装
cd ~/.openclaw/extensions/hook-logger
npm install
```

#### 插件配置

hook-logger 会记录以下事件：
- `before_tool_call` / `after_tool_call` — 工具调用
- `session_start` / `session_end` — 会话起止
- `agent_end` — Agent 结束（包含 success/error 状态）

日志路径：`~/.openclaw/workspace/logs/hook-logger/YYYY-MM-DD.log`

> **注意**：确保 hook-logger 已更新到支持 `sessionKey` 记录的版本，以便 Monitor 能够过滤特定 Worker 的日志。

## 角色职责

### 1. Worker（工作子代理）

- **职责**：只执行分配的长任务，什么都不管
- **启动方式**：主会话 spawn 时创建
- **状态**：`cleanup=keep`（任务完成后会话保留）
- **行为**：正常调用工具执行任务，不与其他代理通信

### 2. Monitor（监控子代理）

- **职责**：监控 Worker 的工作状态
- **监控方式**：通过 hook-logger 日志读取 Worker 状态
- **监控时长**：每轮 10 分钟
- **汇报时机**：
  - 监控时间到了（10分钟）
  - 监控到 Worker 已完成
  - 监控到 Worker 已挂掉（超过 5 分钟无日志）
- **汇报方式**：通过 Announce 机制返回给主会话

### 3. 主会话（编排者）

- **职责**：创建 Worker、创建 Monitor、管理监控循环
- **任务管理**：在 `~/.openclaw/workspace/long-tasks/` 下为每个任务创建子文件夹

## 架构图

```
┌─────────────────────────────────────────────────────────────┐
│                        主会话                                │
│  - 创建 Worker                                               │
│  - 创建 Monitor（第一轮）                                    │
│  - 处理 Monitor 汇报                                        │
│  - 决定下一步操作                                            │
└────────────────────────────┬────────────────────────────────┘
                             │
        ┌────────────────────┴────────────────────┐
        │                                           │
        ▼                                           ▼
┌───────────────────┐                     ┌───────────────────┐
│    Worker        │                     │    Monitor        │
│ (工作子代理)      │                     │ (监控子代理)       │
│                   │                     │                    │
│ - 执行长任务      │                     │ - 读取 hook-logger │
│ - 不主动汇报      │                     │ - 分析 Worker 状态 │
│ - cleanup=keep   │                     │ - 10 分钟监控      │
└───────────────────┘                     │ - Announce 汇报    │
                                          └────────┬──────────┘
                                                   │
                                                   │ Announce
                                                   ▼
                                          ┌───────────────────┐
                                          │    主会话收到      │
                                          │   (作为用户消息)   │
                                          └───────────────────┘
```

## 工作流程

### 第一轮

```
1. 主会话创建 Worker
   sessions_spawn(task="训练任务", label="worker", cleanup="keep")

2. 主会话创建 Monitor（第一轮）
   sessions_spawn(task="监控 Worker 10分钟", label="monitor")

3. Monitor 执行监控
   - 读取 hook-logger 日志
   - 每 1 分钟记录一次 Worker 状态
   - 10 分钟到、或 Worker 完成、或 Worker 挂掉 → Announce 汇报

4. 主会话收到 Monitor 汇报
```

### 后续轮次（根据 Monitor 汇报）

#### 场景 1：Worker 任务进行中

```
主会话收到：Worker 还在运行

处理：
  - 前 5 轮：自动回答"继续监控"
  - 第 6 轮开始：询问用户"是否继续监控"
  
创建下一轮 Monitor：
  sessions_spawn(task="继续监控 Worker 10分钟", label="monitor")
```

#### 场景 2：Worker 任务挂掉

```
主会话收到：Worker 疑似挂掉（超过 5 分钟无日志）

处理：
  - 用 sessions_send 向 Worker 发送继续指令
  - 最多重试 5 次
  - 5 次后仍失败 → 询问用户"是否继续让 Worker 工作"

Worker 恢复后：
  创建下一轮 Monitor 继续监控
```

#### 场景 3：Worker 任务成功

```
主会话收到：Worker 任务完成

处理：
  - 向用户汇报任务成功
  - 记录任务完成信息到任务文件夹
```

## 任务文件夹结构

每个长任务一个文件夹：

```
~/.openclaw/workspace/long-tasks/<task-id>/
├── task.json           # 任务信息
├── worker-session.json # Worker Session 信息
├── monitor-rounds/     # Monitor 轮次记录
│   ├── round-1.json
│   ├── round-2.json
│   └── ...
└── status.json         # 最终状态
```

### task.json 示例

```json
{
  "taskId": "train-model-001",
  "description": "训练图像分类模型",
  "workerSessionKey": "agent:main:subagent:xxx",
  "monitorSessionKey": "agent:main:subagent:yyy",
  "createdAt": "2026-02-22T10:00:00Z",
  "status": "running",
  "monitorRound": 0,
  "workerRestartCount": 0
}
```

### round-X.json 示例

```json
{
  "round": 1,
  "startedAt": "2026-02-22T10:00:00Z",
  "endedAt": "2026-02-22T10:10:00Z",
  "workerStatus": "running",
  "lastActivity": "执行 Epoch 5/100",
  "logs": [
    {"time": "10:01:00", "event": "Worker 执行中"},
    {"time": "10:05:00", "event": "Epoch 3 完成"}
  ]
}
```

### status.json 示例（任务完成后）

```json
{
  "taskId": "train-model-001",
  "status": "completed",
  "startedAt": "2026-02-22T10:00:00Z",
  "endedAt": "2026-02-22T12:30:00Z",
  "durationMinutes": 150,
  "totalMonitorRounds": 6,
  "workerRestartCount": 2,
  "result": "训练完成，模型准确率 95%"
}
```

## Monitor Prompt 模板

```python
"""
你是 Monitor Agent，负责监控长时间运行的任务。

## 监控目标
- Worker Session Key: {worker_session_key}
- Worker 任务: {worker_task_description}
- 任务文件夹: {task_folder_path}

## 监控方式
1. 读取 hook-logger 日志
   文件: ~/.openclaw/workspace/logs/hook-logger/YYYY-MM-DD.log
2. 过滤目标 Worker 的日志（通过 sessionKey 过滤）
3. 分析执行状态

## 监控任务

### 1. 定期记录（每 1 分钟）
- 记录 Worker 当前状态
- 记录最后活动的工具调用

### 2. 状态判断
- **已完成**: 日志中有 `agent_end` 且 `success: true`
- **失败**: 日志中有 `agent_end` 且 `success: false`
- **疑似挂掉**: 超过 5 分钟无新日志
- **进行中**: 其他情况

### 3. 汇报时机
- 监控时间到（10分钟）
- 监控到 Worker 已完成
- 监控到 Worker 已挂掉

## 汇报格式（Announce）

请在最后明确说明以下信息，以便主会话恢复上下文：

### 汇报内容
```
## Monitor 汇报

### 任务信息
- 任务ID: {task_id}
- 监控轮次: {round}
- 当前轮次监控时长: {duration}分钟

### Worker 状态
- 状态: 运行中/已完成/失败/疑似挂掉
- 最后执行步骤: {last_step}
- 详细日志证据: {log_evidence}

### 下一步建议
- 建议操作: 继续监控 / 任务完成 / 需要人工介入

### 上下文参考
如主会话不清楚上下文，请读取: {task_folder_path}
```

## 重要规则
- 用 Announce 机制返回结果（无需调用任何工具）
- 每 1 分钟记录一次 Worker 状态到日志
- 10 分钟到必须返回结果
- 汇报中必须包含 task_id 和 round 信息
"""
```

## 主会话处理逻辑

```python
# 伪代码

# 全局变量
monitor_round = 0
worker_restart_count = 0
max_monitor_rounds = 5  # 5 轮后询问用户
max_worker_restarts = 5  # Worker 重试最多 5 次

# 处理 Monitor 汇报
def handle_monitor_report(report):
    # 恢复上下文：如果不清楚任务情况，从任务文件夹读取
    if not has_context():
        task_info = read(f"{report.task_folder}/task.json")
        monitor_round = task_info.get("monitor_round", 0)
        worker_restart_count = task_info.get("worker_restart_count", 0)
    
    if report.worker_status == "completed":
        # 场景 3：任务成功
        向用户汇报成功
        更新任务状态为 completed
        更新任务文件夹中的 status.json
        return
    
    if report.worker_status == "stuck":
        # 场景 2：Worker 挂掉
        if worker_restart_count < max_worker_restarts:
            # 自动重启 Worker
            sessions_send(worker_session_key, "继续工作")
            worker_restart_count += 1
            # 更新任务文件夹
            update(f"{task_folder}/task.json", {
                "worker_restart_count": worker_restart_count
            })
            # 继续监控
            spawn_monitor()
        else:
            # 询问用户
            向用户询问"是否继续让 Worker 工作"
        return
    
    # 场景 1：Worker 还在运行
    monitor_round += 1
    # 更新任务文件夹
    update(f"{task_folder}/task.json", {
        "monitor_round": monitor_round
    })
    
    if monitor_round <= max_monitor_rounds:
        # 前 5 轮自动继续
        spawn_monitor()
    else:
        # 第 6 轮询问用户
        向用户询问"是否继续监控"
```

## 实施步骤

### 1. 准备阶段
- [x] hook-logger 插件已安装并支持 sessionKey
- [x] sessions.visibility 配置已设置
- [ ] 创建任务管理脚本（long-tasks.js）

### 2. 实现阶段
- [ ] 实现 Worker 启动逻辑
- [ ] 实现 Monitor Prompt
- [ ] 实现主会话编排逻辑
- [ ] 实现任务文件夹管理

### 3. 测试阶段
- [ ] 测试 Worker 正常执行
- [ ] 测试 Monitor 监控
- [ ] 测试场景 1：任务进行中
- [ ] 测试场景 2：任务挂掉
- [ ] 测试场景 3：任务成功

## 依赖

本方案的通信机制：

| 通信方向 | 方式 | 是否需要特殊配置 |
|---------|------|----------------|
| Monitor → 主会话 | Announce（自动） | ❌ 不需要 |
| 主会话 → Worker | sessions_send（parent→child） | ❌ 不需要（tree visibility 默认包含） |

因此，**无需额外配置权限**。

### hook-logger 插件

确保 hook-logger 插件已安装并支持 sessionKey 记录。

插件发布在 npm：`@scotthuang/hook-logger`

本地修改源码路径：`~/.openclaw/extensions/hook-logger/`

发布命令：
```bash
cd ~/.openclaw/extensions/hook-logger
npm version patch
npm publish --access public
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "scotthuang",
  "slug": "long-task-monitor",
  "displayName": "长任务监控方案。实现 Worker-Monitor 架构，Monitor 通过 hook-logger 日志监控 Worker 状态，每轮 10 分钟通过 Announce 汇报。采用主会话轮询机制（因子代理 sessions_send 限制）。推荐 OpenClaw 2.21+。触发词：长任务、监控任务、任务监控",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771756017973,
    "commit": "https://github.com/openclaw/skills/commit/78ad04fdcdd1750dd0b12825ee9dc5bfd260e5cd"
  },
  "history": []
}
```

### long-task.js

```javascript
#!/usr/bin/env node
/**
 * Long Task Monitor - Main Script
 * 
 * 启动长任务监控流程
 * 
 * Security: Uses execFile with argument arrays to prevent command injection
 * 
 * Usage:
 *   node long-task.js start <task_description> <worker_task>
 *   node long-task.js status [task_id]
 *   node long-task.js stop [task_id>
 *   node long-task.js complete <task_id> <result>
 * 
 * Examples:
 *   node long-task.js start "训练图像分类模型" "python train.py --epochs 100"
 *   node long-task.js status
 *   node long-task.js stop
 *   node long-task.js complete <task_id> "任务完成"
 */

import { execFile } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const HOME = os.homedir();
const SKILL_DIR = path.join(HOME, '.openclaw', 'workspace', 'skills', 'long-task-monitor');
const TASK_MANAGER = path.join(SKILL_DIR, 'task-manager.js');
const MONITOR_PROMPT = path.join(SKILL_DIR, 'monitor-prompt.txt');
const TASKS_DIR = path.join(HOME, '.openclaw', 'workspace', 'long-tasks');

// Helper: validate input - only allow safe characters
// Note: Allow ':' for session keys like 'agent:main:subagent:xxx'
function sanitizeInput(input, maxLen = 200) {
  if (!input) return '';
  // Allow alphanumeric, Chinese, basic punctuation, spaces, hyphens, colons (for session keys)
  return input.replace(/[^\w\u4e00-\u9fa5\s\-_.,，！？、:]/g, '').slice(0, maxLen);
}

// Helper to run command safely with argument arrays
function run(cmd, args = [], options = {}) {
  return new Promise((resolve, reject) => {
    execFile(cmd, args, { encoding: 'utf-8', ...options }, (error, stdout, stderr) => {
      if (error) {
        reject(new Error(stderr || error.message));
      } else {
        resolve(stdout);
      }
    });
  });
}

// Read monitor prompt template
function getMonitorPrompt(taskId, workerSessionKey, taskDescription, workerTask, round, taskFolder) {
  let prompt = fs.readFileSync(MONITOR_PROMPT, 'utf-8');
  
  prompt = prompt.replace(/{task_id}/g, sanitizeInput(taskId))
    .replace(/{worker_session_key}/g, sanitizeInput(workerSessionKey, 500))
    .replace(/{task_description}/g, sanitizeInput(taskDescription, 500))
    .replace(/{worker_task}/g, sanitizeInput(workerTask, 1000))
    .replace(/{round}/g, round.toString())
    .replace(/{task_folder}/g, taskFolder);
  
  return prompt;
}

// Get task info
function getTask(taskId) {
  const safeTaskId = sanitizeInput(taskId);
  const taskPath = path.join(TASKS_DIR, safeTaskId, 'task.json');
  if (!fs.existsSync(taskPath)) {
    return null;
  }
  return JSON.parse(fs.readFileSync(taskPath, 'utf-8'));
}

// Update task session keys safely
async function updateSessionKeys(taskId, workerSessionKey, monitorSessionKey) {
  const safeTaskId = sanitizeInput(taskId);
  if (workerSessionKey) {
    const safeKey = sanitizeInput(workerSessionKey, 500);
    await run('node', [TASK_MANAGER, 'update', safeTaskId, 'workerSessionKey', safeKey]);
  }
  if (monitorSessionKey) {
    const safeKey = sanitizeInput(monitorSessionKey, 500);
    await run('node', [TASK_MANAGER, 'update', safeTaskId, 'monitorSessionKey', safeKey]);
  }
}

// Generate Worker spawn command
function generateWorkerSpawnCommand(taskId, workerTask) {
  const safeTaskId = sanitizeInput(taskId);
  const safeWorkerTask = sanitizeInput(workerTask, 1000);
  const workerLabel = `worker-${safeTaskId}`;
  
  const workerPrompt = `你是 Worker Agent，负责执行以下任务：

${safeWorkerTask}

## 重要规则
1. 正常执行任务，不需要汇报进度
2. 如果任务需要多轮交互，继续执行直到完成
3. 任务完成后返回最终结果`;

  const escapedPrompt = workerPrompt.replace(/"/g, '\\"').replace(/\n/g, '\\n');
  return {
    command: `sessions_spawn(task="${escapedPrompt}", label="${workerLabel}", cleanup="keep")`,
    label: workerLabel
  };
}

// Generate Monitor spawn command
function generateMonitorSpawnCommand(taskId, workerSessionKey, taskDescription, workerTask, round) {
  const safeTaskId = sanitizeInput(taskId);
  const safeWorkerKey = sanitizeInput(workerSessionKey, 500);
  const safeDesc = sanitizeInput(taskDescription, 500);
  const safeTask = sanitizeInput(workerTask, 1000);
  const taskFolder = path.join(TASKS_DIR, safeTaskId);
  const monitorLabel = `monitor-${safeTaskId}`;
  
  const prompt = getMonitorPrompt(safeTaskId, safeWorkerKey, safeDesc, safeTask, round, taskFolder);
  const escapedPrompt = prompt.replace(/"/g, '\\"').replace(/\n/g, '\\n');
  
  return {
    command: `sessions_spawn(task="${escapedPrompt}", label="${monitorLabel}", cleanup="delete")`,
    label: monitorLabel
  };
}

// Complete task and cleanup sessions
async function completeTask(taskId, result) {
  const safeTaskId = sanitizeInput(taskId);
  const safeResult = sanitizeInput(result, 500);
  
  console.log(`✅ Completing task: ${safeTaskId}`);
  
  const task = getTask(safeTaskId);
  if (!task) {
    console.log('❌ Task not found');
    return;
  }
  
  // Update task status
  const endedAt = new Date().toISOString();
  const startedAt = task.createdAt;
  const durationMs = new Date(endedAt) - new Date(startedAt);
  const durationMinutes = Math.round(durationMs / 60000);
  
  const status = {
    taskId: safeTaskId,
    status: 'completed',
    startedAt,
    endedAt,
    durationMinutes,
    totalMonitorRounds: task.monitorRound,
    workerRestartCount: task.workerRestartCount,
    result: safeResult
  };
  
  const statusPath = path.join(TASKS_DIR, safeTaskId, 'status.json');
  fs.writeFileSync(statusPath, JSON.stringify(status, null, 2));
  
  // Update task status
  const taskPath = path.join(TASKS_DIR, safeTaskId, 'task.json');
  const updatedTask = { ...task, status: 'completed', endedAt };
  fs.writeFileSync(taskPath, JSON.stringify(updatedTask, null, 2));
  
  console.log(`✅ Task completed in ${durationMinutes} minutes`);
  console.log(`   Result: ${safeResult}`);
  
  // Cleanup sessions if they exist
  if (task.workerSessionKey) {
    const safeWorkerKey = sanitizeInput(task.workerSessionKey, 500);
    console.log(`\n🧹 Cleanup sessions:`);
    console.log(`   Worker: ${safeWorkerKey}`);
    
    try {
      await run('openclaw', ['sessions', 'kill', safeWorkerKey]);
      console.log(`   ✅ Worker session killed`);
    } catch (e) {
      console.log(`   ⚠️ Failed to kill Worker: ${e.message}`);
    }
  }
  
  if (task.monitorSessionKey) {
    const safeMonitorKey = sanitizeInput(task.monitorSessionKey, 500);
    console.log(`   Monitor: ${safeMonitorKey}`);
    
    try {
      await run('openclaw', ['sessions', 'kill', safeMonitorKey]);
      console.log(`   ✅ Monitor session killed`);
    } catch (e) {
      console.log(`   ⚠️ Failed to kill Monitor: ${e.message}`);
    }
  }
}

// Show task status
async function showStatus() {
  console.log('📋 Current Tasks:\n');
  await run('node', [TASK_MANAGER, 'list']);
}

// Show usage
function showUsage() {
  console.log(`
Long Task Monitor - 启动和管理长任务

Usage:
  node long-task.js start <description> <worker_task>
    启动新的长任务
  
  node long-task.js status
    查看当前任务状态
  
  node long-task.js update <task_id> worker <sessionKey>
    更新 Worker Session Key
  
  node long-task.js update <task_id> monitor <sessionKey>
    更新 Monitor Session Key
  
  node long-task.js complete <task_id> <result>
    标记任务完成并清理 sessions
  
  node long-task.js worker-command <task_id> <worker_task>
    生成 Worker 启动命令
  
  node long-task.js monitor-command <task_id> <worker_session_key> [round]
    生成 Monitor 启动命令
  
  node long-task.js folder <task_id>
    获取任务文件夹路径

Examples:
  node long-task.js start "训练图像分类模型" "python train.py --epochs 100"
  node long-task.js status
  node long-task.js update task-xxx worker agent:main:subagent:yyy
  node long-task.js complete task-xxx "任务成功完成"
`);
}

// Parse command
const cmd = process.argv[2];
const arg1 = process.argv[3];
const arg2 = process.argv[4];
const arg3 = process.argv[5];

switch (cmd) {
  case 'start':
    if (!arg1) {
      showUsage();
      process.exit(1);
    }
    const safeDesc = sanitizeInput(arg1, 200);
    const safeWorkerTask = sanitizeInput(arg2 || arg1, 1000);
    console.log(`🚀 Starting Long Task: ${safeDesc}`);
    console.log(`   Worker Task: ${safeWorkerTask}\n`);
    
    // Create task
    await run('node', [TASK_MANAGER, 'create', safeDesc, safeWorkerTask]);
    
    // Get latest task
    const tasks = await run('node', [TASK_MANAGER, 'list']);
    const match = tasks.match(/\[(task-[^\]]+)\]/);
    if (!match) {
      console.log('❌ Failed to create task');
      process.exit(1);
    }
    const taskId = match[1];
    const taskFolder = path.join(TASKS_DIR, taskId);
    
    console.log(`\n📁 Task Folder: ${taskFolder}`);
    console.log(`\n⚙️  Step 1: Generate Worker spawn command:`);
    const workerCmd = generateWorkerSpawnCommand(taskId, safeWorkerTask);
    console.log(workerCmd.command);
    console.log(`\n📝 ⚠️ 获取 Worker Session Key 后，运行以下命令保存:`);
    console.log(`   node "${TASK_MANAGER}" update ${taskId} workerSessionKey "<Worker Session Key>"`);
    console.log(`\n📝 然后告诉我 Worker Session Key，我会帮你启动 Monitor。`);
    break;
    
  case 'worker-command':
    if (!arg1 || !arg2) {
      console.error('Usage: node long-task.js worker-command <task_id> <worker_task>');
      process.exit(1);
    }
    console.log(generateWorkerSpawnCommand(arg1, arg2).command);
    break;
    
  case 'monitor-command':
    if (!arg1 || !arg2) {
      console.error('Usage: node long-task.js monitor-command <task_id> <worker_session_key> [round]');
      process.exit(1);
    }
    const taskInfo = getTask(arg1);
    if (!taskInfo) {
      console.error(`Task not found: ${arg1}`);
      process.exit(1);
    }
    const round = parseInt(process.argv[5]) || 1;
    console.log(generateMonitorSpawnCommand(
      arg1,
      arg2,
      taskInfo.description,
      taskInfo.workerTask,
      round
    ).command);
    break;
    
  case 'status':
    showStatus();
    break;
    
  case 'complete':
    if (!arg1 || !arg2) {
      console.error('Usage: node long-task.js complete <task_id> <result>');
      process.exit(1);
    }
    completeTask(arg1, arg2).catch(console.error);
    break;
    
  case 'folder':
    if (!arg1) {
      console.error('Usage: node long-task.js folder <task_id>');
      process.exit(1);
    }
    console.log(path.join(TASKS_DIR, sanitizeInput(arg1)));
    break;
    
  case 'update':
    const updateTaskId = sanitizeInput(arg1);
    const updateType = arg2;
    const updateSessionKey = sanitizeInput(arg3, 500);
    if (!updateTaskId || !updateType || !updateSessionKey) {
      console.error('Usage: node long-task.js update <task_id> worker|monitor <sessionKey>');
      process.exit(1);
    }
    const updateField = updateType === 'worker' ? 'workerSessionKey' : updateType === 'monitor' ? 'monitorSessionKey' : null;
    if (!updateField) {
      console.error('Usage: node long-task.js update <task_id> worker|monitor <sessionKey>');
      process.exit(1);
    }
    run('node', [TASK_MANAGER, 'update', updateTaskId, updateField, updateSessionKey]).then(() => {
      console.log(`✅ Updated ${updateField} for task ${updateTaskId}`);
    }).catch(console.error);
    break;
    
  default:
    showUsage();
}
```

### monitor-prompt.txt

```text
# Monitor Agent Prompt

你是 Monitor Agent，负责监控长时间运行的任务。

## 任务信息

- **任务ID**: {task_id}
- **任务描述**: {task_description}
- **任务文件夹**: {task_folder}
- **Worker Session Key**: {worker_session_key}
- **监控轮次**: {round}
- **监控时长**: 10 分钟

## 监控目标

- Worker Session Key: {worker_session_key}
- Worker 任务: {worker_task}

## 监控方式

1. 读取 hook-logger 日志
   文件: ~/.openclaw/workspace/logs/hook-logger/YYYY-MM-DD.log
2. 过滤目标 Worker 的日志（通过 sessionKey 过滤）
3. 分析执行状态

## 监控任务

### 1. 定期记录（每 1 分钟）

使用 exec 工具记录 Worker 当前状态到任务文件夹：

```bash
echo "{\"round\": {round}, \"time\": \"$(date -Iseconds)\", \"status\": \"running\", \"lastActivity\": \"<最后活动>\"}" >> {task_folder}/monitor-rounds/current-round.json
```

### 2. 状态判断

通过分析日志判断 Worker 状态：

- **已完成**: 日志中有 `agent_end` 且 `success: true`
- **失败**: 日志中有 `agent_end` 且 `success: false`
- **疑似挂掉**: 超过 10 分钟无新日志（相对于 Worker sessionKey）
- **进行中**: 其他情况

### 3. 汇报时机

- 监控时间到（10分钟）
- 监控到 Worker 已完成
- 监控到 Worker 已挂掉

## 汇报格式（Announce）

请在最后明确说明以下信息：

```
## Monitor 汇报

### 任务信息
- 任务ID: {task_id}
- 监控轮次: {round}
- 监控时长: 10 分钟

### Worker 状态
- 状态: 运行中/已完成/失败/疑似挂掉
- 最后执行步骤: <最后执行的工具或步骤>
- 日志证据: <关键日志片段>

### 下一步建议
- 建议操作: 继续监控 / 任务完成 / 需要人工介入

### 上下文参考
任务文件夹: {task_folder}
如主会话不清楚上下文，请读取 task.json 了解当前轮次和重试次数
```

## 重要规则

1. **用 Announce 机制返回结果** - 不要调用任何发送消息的工具，结果会自动返回给主会话
2. **每 1 分钟记录一次** - 使用 exec 写入当前轮次日志到 `{task_folder}/monitor-rounds/current-round.json`
3. **10 分钟到必须返回** - 即使 Worker 还在运行也要返回
4. **汇报中必须包含** - task_id、round、worker_status、建议操作

## 输出要求

1. 首先读取 hook-logger 日志
2. 分析 Worker 状态
3. **每 1 分钟**使用 exec 命令写入轮次日志：
   ```bash
   echo "{\"round\": {round}, \"time\": \"$(date -Iseconds)\", \"status\": \"checking\", \"workerStatus\": \"<running/completed/failed>\"}" >> {task_folder}/monitor-rounds/current-round.json
   ```
4. 最后通过 Announce 返回完整汇报
```

### task-manager.js

```javascript
#!/usr/bin/env node
/**
 * Long Task Manager
 * 
 * 管理 long-task 文件夹下的任务
 * 
 * Usage:
 *   node task-manager.js create <description> [workerTask]
 *   node task-manager.js get <taskId>
 *   node task-manager.js update <taskId> <field> <value>
 *   node task-manager.js list
 *   node task-manager.js add-round <taskId> <roundData>
 *   node task-manager.js complete <taskId> <result>
 */

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const HOME = os.homedir();
const TASKS_DIR = path.join(HOME, '.openclaw', 'workspace', 'long-tasks');

// Ensure directory exists
function ensureDir(dir = TASKS_DIR) {
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
}

// Generate task ID
function generateTaskId() {
  const timestamp = Date.now().toString(36);
  const random = Math.random().toString(36).slice(2, 6);
  return `task-${timestamp}-${random}`;
}

// Create a new task
function createTask(description, workerTask) {
  ensureDir();
  const taskId = generateTaskId();
  const taskDir = path.join(TASKS_DIR, taskId);
  fs.mkdirSync(taskDir, { recursive: true });
  fs.mkdirSync(path.join(taskDir, 'monitor-rounds'), { recursive: true });
  
  const task = {
    taskId,
    description,
    workerTask: workerTask || description,
    createdAt: new Date().toISOString(),
    status: 'created',
    monitorRound: 0,
    workerRestartCount: 0
  };
  
  fs.writeFileSync(
    path.join(taskDir, 'task.json'),
    JSON.stringify(task, null, 2)
  );
  
  console.log(`✅ Task created: ${taskId}`);
  return task;
}

// Get task by ID
function getTask(taskId) {
  const taskPath = path.join(TASKS_DIR, taskId, 'task.json');
  if (!fs.existsSync(taskPath)) {
    console.log(`❌ Task not found: ${taskId}`);
    return null;
  }
  return JSON.parse(fs.readFileSync(taskPath, 'utf-8'));
}

// Update task field
function updateTask(taskId, updates) {
  const task = getTask(taskId);
  if (!task) return null;
  
  const updated = { ...task, ...updates };
  const taskPath = path.join(TASKS_DIR, taskId, 'task.json');
  fs.writeFileSync(taskPath, JSON.stringify(updated, null, 2));
  
  console.log(`✅ Task updated: ${taskId}`);
  return updated;
}

// List all tasks
function listTasks() {
  ensureDir();
  const dirs = fs.readdirSync(TASKS_DIR).filter(f => {
    const dirPath = path.join(TASKS_DIR, f);
    // Only include directories that have a task.json file
    return fs.statSync(dirPath).isDirectory() && 
           fs.existsSync(path.join(dirPath, 'task.json'));
  });
  
  if (dirs.length === 0) {
    console.log('📭 No tasks found');
    return [];
  }
  
  const tasks = [];
  for (const dir of dirs) {
    const task = getTask(dir);
    if (task) tasks.push(task);
  }
  
  console.log(`📋 ${tasks.length} task(s):\n`);
  for (const task of tasks) {
    console.log(`  [${task.taskId}]`);
    console.log(`    描述: ${task.description}`);
    console.log(`    状态: ${task.status}`);
    console.log(`    轮次: ${task.monitorRound}`);
    console.log(`    重启: ${task.workerRestartCount}`);
    console.log();
  }
  return tasks;
}

// Add monitor round
function addMonitorRound(taskId, roundData) {
  const task = getTask(taskId);
  if (!task) return null;
  
  const roundNum = task.monitorRound + 1;
  const roundPath = path.join(TASKS_DIR, taskId, 'monitor-rounds', `round-${roundNum}.json`);
  
  const round = {
    round: roundNum,
    ...roundData,
    timestamp: new Date().toISOString()
  };
  
  fs.writeFileSync(roundPath, JSON.stringify(round, null, 2));
  
  // Update task monitorRound
  updateTask(taskId, { monitorRound: roundNum });
  
  console.log(`✅ Round ${roundNum} added to task ${taskId}`);
  return round;
}

// Complete task
function completeTask(taskId, result) {
  const task = getTask(taskId);
  if (!task) return null;
  
  const endedAt = new Date().toISOString();
  const startedAt = task.createdAt;
  const durationMs = new Date(endedAt) - new Date(startedAt);
  const durationMinutes = Math.round(durationMs / 60000);
  
  const status = {
    taskId,
    status: 'completed',
    startedAt,
    endedAt,
    durationMinutes,
    totalMonitorRounds: task.monitorRound,
    workerRestartCount: task.workerRestartCount,
    result
  };
  
  const statusPath = path.join(TASKS_DIR, taskId, 'status.json');
  fs.writeFileSync(statusPath, JSON.stringify(status, null, 2));
  
  // Update task status
  updateTask(taskId, { status: 'completed', endedAt });
  
  console.log(`✅ Task ${taskId} completed in ${durationMinutes} minutes`);
  return status;
}

// Get task folder path
function getTaskFolderPath(taskId) {
  return path.join(TASKS_DIR, taskId);
}

// Parse command
const cmd = process.argv[2];
const arg1 = process.argv[3];
const arg2 = process.argv[4];
const arg3 = process.argv[5];

switch (cmd) {
  case 'create':
    if (!arg1) {
      console.error('Usage: node task-manager.js create <description> [workerTask]');
      process.exit(1);
    }
    createTask(arg1, arg2);
    break;
    
  case 'get':
    if (!arg1) {
      console.error('Usage: node task-manager.js get <taskId>');
      process.exit(1);
    }
    const task = getTask(arg1);
    if (task) console.log(JSON.stringify(task, null, 2));
    break;
    
  case 'update':
    if (!arg1 || !arg2) {
      console.error('Usage: node task-manager.js update <taskId> <field> <value>');
      process.exit(1);
    }
    updateTask(arg1, { [arg2]: arg3 });
    break;
    
  case 'list':
    listTasks();
    break;
    
  case 'add-round':
    if (!arg1 || !arg2) {
      console.error('Usage: node task-manager.js add-round <taskId> <roundJson>');
      process.exit(1);
    }
    try {
      const roundData = JSON.parse(arg2);
      addMonitorRound(arg1, roundData);
    } catch (e) {
      console.error('Invalid JSON:', e.message);
    }
    break;
    
  case 'complete':
    if (!arg1 || !arg2) {
      console.error('Usage: node task-manager.js complete <taskId> <result>');
      process.exit(1);
    }
    completeTask(arg1, arg2);
    break;
    
  case 'folder':
    if (!arg1) {
      console.error('Usage: node task-manager.js folder <taskId>');
      process.exit(1);
    }
    console.log(getTaskFolderPath(arg1));
    break;
    
  default:
    console.log('Usage:');
    console.log('  node task-manager.js create <description> [workerTask]');
    console.log('  node task-manager.js get <taskId>');
    console.log('  node task-manager.js update <taskId> <field> <value>');
    console.log('  node task-manager.js list');
    console.log('  node task-manager.js add-round <taskId> <roundJson>');
    console.log('  node task-manager.js complete <taskId> <result>');
    console.log('  node task-manager.js folder <taskId>');
}
```

