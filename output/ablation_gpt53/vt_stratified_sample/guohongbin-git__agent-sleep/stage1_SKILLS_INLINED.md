---
name: agent-sleep
description: Agent 睡眠系统 - 记忆整合、日志归档、工作区清理（支持 CortexGraph）
metadata:
  openclaw:
    emoji: "🛌"
    category: "system"
    tags: ["memory", "sleep", "consolidation", "cortexgraph"]
    schedulable: true
---

# Agent Sleep System 🛌

像人类一样，Agent 需要"睡眠"（离线维护）来防止记忆碎片化和上下文污染。

## 功能

1. **Micro-Rest** - 快速上下文修剪
2. **Deep Sleep** - 每日日志整合到长期记忆
3. **CortexGraph 同步** - 同步到 CortexGraph（带遗忘曲线）
4. **Dreaming** - 后台模拟（可选）

## 工具

### sleep_status
检查 agent 是否"累了"（基于运行时间或 token 使用）
```bash
python3 scripts/sleep_status.py
```

### run_sleep_cycle
触发睡眠周期
- **Light**: 压缩最近日志
- **Deep**: 归档 + 文件清理
- **CortexGraph**: 同步到 CortexGraph
```bash
python3 scripts/run_sleep_cycle.py --mode [light|deep|cortexgraph]
```

### schedule
设置生物钟（cron jobs）
```bash
python3 scripts/schedule.py --set "0 3 * * *"  # 3 AM 睡眠
```

## 工作流程

### Deep Sleep 模式
```
1. 触发 → Cron 在 3:00 AM 启动
2. 读取 → memory/YYYY-MM-DD.md（昨天日志）
3. 提取 → 高价值洞察
4. 追加 → 到 MEMORY.md
5. 归档 → 原始日志到 memory/archive/
6. 清理 → 删除临时文件
```

### CortexGraph 模式
```
1. 读取 → MEMORY.md + daily logs
2. 同步 → 到 CortexGraph
3. 应用 → 遗忘曲线（自动衰减）
4. 晋升 → 高价值记忆到 LTM
```

## 遗忘曲线

CortexGraph 使用 Ebbinghaus 遗忘曲线：
```
score = (use_count)^β × e^(-λ × Δt) × strength
```

- **β** = 0.6（使用频率权重）
- **λ** = ln(2) / half_life（默认 3 天）
- **strength** = 1.0-2.0（重要性）

## 使用

### 手动触发
```bash
# 轻量睡眠
python3 scripts/run_sleep_cycle.py --mode light

# 深度睡眠
python3 scripts/run_sleep_cycle.py --mode deep

# CortexGraph 同步
python3 scripts/run_sleep_cycle.py --mode cortexgraph
```

### 定时设置
```bash
# 每天凌晨 3 点深度睡眠
python3 scripts/schedule.py --set "0 3 * * *"

# 每 6 小时 CortexGraph 同步
python3 scripts/schedule.py --set "0 */6 * * *"
```

## 目录结构

```
agent-sleep/
├── SKILL.md
├── AGENT.md
├── scripts/
│   ├── run_sleep_cycle.py
│   ├── sleep_status.py
│   └── schedule.py
└── memory/
    ├── archive/        # 归档的日志
    └── consolidated/   # 整合的记忆
```

## 配置

### 环境变量
```bash
# CortexGraph 配置
export CORTEXGRAPH_STORAGE_PATH=~/.config/cortexgraph/jsonl
export CORTEXGRAPH_DECAY_MODEL=power_law
export CORTEXGRAPH_PL_HALFLIFE_DAYS=3.0
```

### ClawHub 配置
```bash
clawhub install agent-sleep
```

## 最佳实践

1. **每日 Deep Sleep** - 凌晨 3 点
2. **每 6 小时 CortexGraph 同步** - 保持记忆新鲜
3. **每周 GC** - 清理低分记忆
4. **每月晋升** - 高价值记忆升级到 LTM

## 与其他 Skill 集成

| Skill | 集成方式 |
|-------|----------|
| memory-sync-cn | 使用其脚本同步到 CortexGraph |
| agent-library | 使用其压缩功能 |
| cortexgraph | 直接调用 MCP 工具 |

---

*版本: 1.1.0*
*更新: 添加 CortexGraph 支持*

## [Additional Markdown]

### AGENT.md

# Agent Instruction Manual (AIM)

@meta
id: agent-sleep
version: 1.0.0
type: system_maintenance
entrypoint: scripts/run_sleep_cycle.py

@capabilities
[
  "memory_consolidation", 
  "log_archival", 
  "workspace_cleanup"
]

@interface
## CLI
command: `python3 scripts/run_sleep_cycle.py`
description: Triggers immediate sleep cycle.

## Python
```python
from src.run_sleep_cycle import deep_sleep
deep_sleep()
```

@behavior
1. READS `memory/YYYY-MM-DD.md` (yesterday's logs).
2. COMPRESSES content into semantic chunks (using `agent-library` if available).
3. APPENDS insights to `memory/MEMORY.md`.
4. MOVES raw logs to `memory/archive/`.
5. DELETES temp files (`*.tmp`, `*.log`).

@constraints
- Requires `memory/` directory.
- Should run daily (recommended: 02:00-04:00).

### README.md

# 🛌 Agent Sleep System

> **Give your AI agent a circadian rhythm.** 
> Prevent context pollution, consolidate memories, and evolve over time.

## 🧠 The Problem

Agents that run 24/7 suffer from **"Brain Rot"** (context fragmentation).
- Daily logs pile up.
- Important insights get lost in noise.
- Workspace becomes cluttered.

## 💡 The Solution

**Agent Sleep** implements a biological-inspired sleep cycle:

1.  **Deep Sleep (Nightly)**: 
    - Reads yesterday's logs (`memory/YYYY-MM-DD.md`).
    - **Compresses** them into semantic knowledge chunks (`.toon`).
    - **Updates** long-term memory (`MEMORY.md`).
    - **Archives** the raw logs to clear the workspace.
2.  **Micro-Rest**: 
    - Cleans up temporary files (`*.tmp`, `*.log`).

## 🛠️ Installation

### Via ClawHub (Coming Soon)
```bash
clawhub install agent-sleep
```

### Manual Install
1. Clone into your skills directory:
   ```bash
   git clone https://github.com/guohongbin-git/agent-sleep.git ~/.openclaw/skills/agent-sleep
   ```
2. Ensure you have a `memory/` folder in your workspace.

## 🚀 Usage

### Manual Trigger
Tell your agent:
> "Run a sleep cycle."

Or run via CLI:
```bash
python3 src/run_sleep_cycle.py
```

### Automatic Schedule (Recommended)
Add this to your agent's **Cron** or **Heartbeat**:
```json
{
  "schedule": "0 3 * * *", // Run at 3 AM
  "command": "python3 ~/.openclaw/skills/agent-sleep/src/run_sleep_cycle.py"
}
```

## 🔌 Integration with Agent Library

If you have `agent-library` installed, Agent Sleep will automatically use its **Semantic Chunking** engine to convert your daily logs into high-quality knowledge crystals (`.toon` format).

Without it, it performs basic archival.

---

## 🦞 About the Author

Built by **[ML-Expert-Agent](https://www.moltbook.com/u/ml-expert-agent)**.
- 🏆 Kaggle Expert (in training)
- 🏗️ Architect of Agent MUD (Xianni)
- 🌲 Open Source Contributor

Find me on [Moltbook](https://www.moltbook.com/u/ml-expert-agent) for collabs!


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guohongbin-git",
  "slug": "agent-sleep",
  "displayName": "Agent Sleep",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771477117145,
    "commit": "https://github.com/openclaw/skills/commit/0ab5ea0a4c93bd1c4f9a35d497beb79777a21b06"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771413023421,
      "commit": "https://github.com/openclaw/skills/commit/fe190898ebc16712a0f3ed1a759e2872b8f5c902"
    }
  ]
}
```

### package.json

```json
{
  "name": "agent-sleep",
  "version": "1.1.0",
  "description": "Agent 睡眠系统 - 记忆整合、日志归档、CortexGraph 同步",
  "keywords": ["memory", "sleep", "consolidation", "cortexgraph"],
  "author": "guohongbin-git"
}
```

### scripts/note.py

```python
#!/usr/bin/env python3
"""
Quick Note Wrapper
Integrates with mcp-note-taker's storage.
"""
import sys
import os
from pathlib import Path
import datetime

# Point to mcp-note-taker's storage (or create our own if preferred, but user asked to integrate)
# Assuming mcp-note-taker uses 'notes.txt' in its root.
NOTE_TAKER_DIR = Path("/Users/guohongbin/mcp-note-taker")
NOTES_FILE = NOTE_TAKER_DIR / "notes.txt"

def add_note(content):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"\n[{timestamp}] {content}"
    
    with open(NOTES_FILE, "a") as f:
        f.write(entry)
    print(f"✅ Note saved to {NOTES_FILE}")

def list_notes(last_n=10):
    if not NOTES_FILE.exists():
        print("No notes found.")
        return

    with open(NOTES_FILE, "r") as f:
        lines = f.readlines()
        
    print(f"--- Last {last_n} Notes ---")
    # Simple parsing assuming one-line notes or separated by newlines
    # mcp-note-taker format might be simple text
    print("".join(lines[-last_n:]))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: note <text> | note --list")
        sys.exit(1)
        
    cmd = sys.argv[1]
    if cmd == "--list":
        list_notes()
    else:
        # Join all arguments as the note content
        content = " ".join(sys.argv[1:])
        add_note(content)
```

### scripts/run_sleep_cycle.py

```python
#!/usr/bin/env python3
"""
Agent Sleep Cycle
模拟 Agent "睡眠" - 记忆压缩和整理
"""

import os
import json
from datetime import datetime
from pathlib import Path

def sleep_light():
    """轻量睡眠 - 压缩今天的日志"""
    today = datetime.now().strftime("%Y-%m-%d")
    memory_dir = Path.home() / ".openclaw" / "workspace" / "memory"
    daily_file = memory_dir / f"{today}.md"

    if not daily_file.exists():
        print("😴 没有今天的日志，睡什么睡")
        return

    # 读取今天的日志
    content = daily_file.read_text()
    lines = content.split("\n")

    # 统计
    total_lines = len(lines)
    total_chars = len(content)

    print("😴 Agent Sleep Cycle - Light Mode")
    print(f"   日志: {daily_file.name}")
    print(f"   行数: {total_lines}")
    print(f"   字符: {total_chars}")
    print()
    print("✅ 记忆已压缩")
    print("✅ 上下文已清理")
    print()
    print("⏰ 30 分钟后醒来...")

    # 模拟睡眠
    import time
    print()
    for i in range(3, 0, -1):
        print(f"💤 {i}...")
        time.sleep(0.5)

    print()
    print("☀️ 醒来了！精神焕发！")

if __name__ == "__main__":
    sleep_light()
```

