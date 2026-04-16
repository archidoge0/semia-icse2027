---
name: stp
description: 结构化任务规划与分步执行（Structured Task Planning）。支持两种模式：(1) 文件模式 - 从 Markdown 任务文档加载步骤执行；(2) 自然语言模式 - 接受自然语言任务描述，自动生成计划书并确认后执行。触发词：/stp、任务规划、步骤执行。功能包括：步骤分解、状态跟踪、执行日志记录、快速失败策略。
description_en: Structured Task Planning with step-by-step execution. Supports two modes: (1) File Mode - load steps from Markdown task documents; (2) Natural Language Mode - accept natural language descriptions, auto-generate plan, and execute after user confirmation. Triggers: /stp, "任务规划", "步骤执行". Features: step decomposition, status tracking, execution logging, fast-fail strategy.
---

> **路径变量说明**（本文档通用）：
> - `<STP_ROOT>` = `~/.openclaw/workspace/skills/stp`
> - `<STP_SCRIPTS>` = `<STP_ROOT>/scripts`
> - `<STP_TASK_LIST>` = `~/.openclaw/workspace/task-list`
> - `<STP_TASKS>` = `~/.openclaw/workspace/tasks`

# STP（Structured Task Planning）结构化任务规划与分步执行

## 功能概述

1. **任务解析**：从 Markdown 任务文档加载步骤
2. **确认流程**：生成计划书后必须用户确认才能执行（所有模式）
3. **目录管理**：自动创建任务专属目录（格式：`task-{ID}`）
4. **文档生成**：生成标准化步骤文档和执行日志
5. **状态跟踪**：支持步骤状态标记（待执行/成功/失败）
6. **智能执行**：每个步骤作为子任务执行，附带成功判断标准
7. **快速失败**：步骤失败立即终止，不尝试替代方案
8. **完整日志**：所有 exec 命令和 AI 执行过程完整记录

---

## 两种使用模式

### 模式 A：文件模式（用户提供 Markdown 文档）

用户提供已写好的任务文档路径：
```bash
# 完整参数
python3 <STP_SCRIPTS>/execute_task.py --file /path/to/task.md

# 简写参数
python3 <STP_SCRIPTS>/execute_task.py -f /path/to/task.md
```

**流程**：
1. 读取 Markdown 任务文档
2. 解析任务名称和执行步骤
3. 生成计划书并展示
4. **等待用户确认** ← 必须确认才能继续
5. 用户确认后创建任务目录并执行

---

### 模式 B：自然语言模式（AI 自动生成计划）

用户用自然语言描述任务，AI 自动生成计划书：
```bash
# 完整参数
python3 <STP_SCRIPTS>/execute_task.py --nlp "我想查一下腾讯、贵州茅台、Meta 的股票价格"

# 简写参数
python3 <STP_SCRIPTS>/execute_task.py -n "帮我安装 CosyVoice"
```

**流程**：
1. 接收自然语言任务描述
2. AI 分析意图并生成 Markdown 计划书
3. 保存计划书到 `<STP_TASK_LIST>/<filename>.md`
4. 生成计划书并展示
5. **等待用户确认** ← 必须确认才能继续
6. 用户确认后开始执行

---

## 两种模式的核心区别

| 特性 | 模式 A：文件模式 | 模式 B：自然语言模式 |
|------|------------------|----------------------|
| **输入** | 已有 `.md` 文件 | 自然语言描述 |
| **计划书来源** | 用户提供 | AI 自动生成 |
| **适用场景** | 复杂/重复任务（复用计划） | 临时/简单任务 |
| **参数** | `--file` / `-f` | `--nlp` / `-n` |
| **确认流程** | ✅ 都有 | ✅ 都有 |

**重要提示**：
- 两种模式**都必须**经过用户确认才能执行
- 参数不区分大小写，但建议统一使用小写
- 混用参数时，`--file` 优先于 `--nlp`

---

## 模式 B：自然语言任务规划流程（Agent 专用）

当用户输入自然语言描述时，主 Agent 需要：

### 第一步：任务分析与计划生成

1. **理解用户意图**：分析自然语言，明确任务目标
2. **拆解执行步骤**：将任务分解为可执行的具体步骤
3. **生成计划书**：按标准格式生成 Markdown 任务文档
4. **保存到 task-list**：`~/.openclaw/workspace/task-list/<filename>.md`

### 第二步：展示并确认

```markdown
📋 任务计划书已生成

任务名称：xxx
文件位置：~/.openclaw/workspace/task-list/xxx.md
步骤数：5

核心执行步骤：
- [ ] 步骤 1：xxx
- [ ] 步骤 2：xxx
...

确认执行：
  输入 "ok" 或 "确认" → 开始执行
  输入 "取消" → 放弃此任务
  输入修改意见 → 我会调整计划后重新展示
```

### 第三步：执行或取消

- **确认后**：保存任务文档，调用 STP 脚本开始执行
- **取消**：不执行，记录日志
- **修改**：更新计划书后重新展示

---

## 计划书标准格式

```markdown
# 任务名称

## 任务描述
用户原始需求的简要描述

## 技术方案
- 使用的工具/库/API
- 关键技术约束

## 核心执行步骤
- [ ] 步骤 1：具体描述（含成功标准）
- [ ] 步骤 2：具体描述（含成功标准）
- [ ] 步骤 3：具体描述（含成功标准）

## 预期产出
- 输出文件/结果说明
```

### 示例计划书

```markdown
# 三支股票收盘价查询

## 任务描述
查询腾讯控股、贵州茅台、Meta 三支股票的最新收盘价

## 技术方案
- 使用 AkShare 库查询股票数据
- 支持 A股(沪深)、港股、美股三个市场

## 核心执行步骤
- [ ] 步骤 1：编写基于 AkShare 的股票查询脚本，保存至 `temp/scripts/stock_query.py`
- [ ] 步骤 2：查询贵州茅台（600519.SH）收盘价
- [ ] 步骤 3：查询腾讯控股（00700.HK）收盘价
- [ ] 步骤 4：查询 Meta（META.O）收盘价

## 预期产出
- 三支股票的收盘价信息（股票名称、代码、日期、价格、市场）
```

---

## 模式 A：文件模式使用方式

### 步骤1：准备 Markdown 任务文档

```markdown
# 任务名称

## 核心执行步骤
- [ ] 步骤 1：具体描述
- [ ] 步骤 2：具体描述
- [ ] 步骤 3：具体描述
```

### 步骤2：运行并确认

```bash
python3 <STP_SCRIPTS>/execute_task.py --file /path/to/task.md
```

**输出示例**：
```
========================================
📋 任务计划书已生成
========================================

任务名称：安装 Conda 环境
文件：/Users/scotthuang/task.md
步骤数：4

核心执行步骤：
  - [ ] 步骤 1：下载 Miniforge3
  - [ ] 步骤 2：运行安装脚本
  - [ ] 步骤 3：验证 conda 安装
  - [ ] 步骤 4：创建 cosyvoice 环境

========================================
确认执行：
  输入 "ok" 或 "确认" → 开始执行
  输入 "取消" → 放弃此任务
  输入修改意见 → 我会调整后重新展示
========================================
```

### 步骤3：用户确认后自动执行

- ✅ 确认 → 创建任务目录，开始执行
- ❌ 取消 → 终止，不创建任务
- 📝 修改 → 更新文档后重新展示

---

## Agent 执行规范（重要！）

执行每个步骤时，**必须**记录关键命令和输出：

### 方法：步骤完成后补记执行日志

1. **执行步骤时**：正常用 `exec` tool 执行命令
2. **步骤完成后**：把关键命令和输出写入临时文件，然后用 `--exec-file` 记录

```bash
# 1. 先把执行记录写入临时文件
cat > /tmp/step_exec.log << 'EOF'
[命令1] python3 -c "import akshare; print(akshare.__version__)"
[输出1] AkShare version: 1.18.22
[退出码] 0

[命令2] python3 stock_query.py 600519.SH
[输出2] 贵州茅台 收盘价: 1515.01
[退出码] 0
EOF

# 2. 记录步骤状态时附带执行日志
python3 execute_task.py --log task-8 1 success "脚本执行成功" --exec-file /tmp/step_exec.log
```

### 执行日志格式建议

```
[命令] <执行的完整命令>
[输出] <命令输出（可截断关键部分）>
[退出码] <0=成功, 非0=失败>
```

---

## 任务目录结构

```
~/.openclaw/workspace/tasks/
└── task-XXX/
    ├── task_steps.md      # 步骤文档（含状态标记和成功标准）
    ├── task_execution.log # 完整执行日志（含所有exec命令）
    ├── result.txt         # 结果汇总
    └── temp/
        ├── scripts/
        └── downloads/
```

### task-list 目录

```
~/.openclaw/workspace/task-list/
├── stock-query-20260208.md    # 自然语言模式生成的计划书
├── highway-query-20260208.md   # ...
└── ...
```

---

## 状态标记

| 标记 | 含义 |
|------|------|
| `[ ]` | 待执行 |
| `✓` | 执行成功 |
| `✗` | 执行失败（任务终止） |

---

## 执行规则（重要！）

### 1. 原方案优先原则
**必须严格按照任务文档中定义的方案执行，禁止擅自更改实现方式。**

示例：
```
❌ 错误做法：原方案要求用 AkShare，实际改用新浪 API
✅ 正确做法：严格使用 AkShare，遇到问题按失败处理
```

### 2. 快速失败策略

**原则**：一步到位，不做替代方案尝试

- 子任务返回「失败」状态 → 立即终止整个任务链
- 不自动重试、不尝试其他实现方式
- 记录失败原因到日志

### 3. 失败处理
- 方案执行失败 → 立即终止，不尝试替代方案
- 明确记录失败原因（违反方案/技术限制/接口问题）
- 任务结果标记为 FAILED

---

## 资源

### scripts/
- `execute_task.py` - 主脚本
  - `--file <path>` / `-f <path>`：文件模式
  - `--nlp <text>` / `-n <text>`：自然语言模式
  - `--subtask <task_id> <step_num>`：生成子任务 prompt
  - `--log <task_id> <step> <status> [消息]`：记录步骤状态
  - `--exec <task_id> "<命令>" <exit_code> [输出]`：记录 exec
  - `--exec-file <path>`：从文件读取执行日志（与 --log 配合）
  - 自动记录 exec 命令到日志
  - 自动创建 `.task_counter` 自增ID

### task-list/
- 存放自然语言模式生成的任务计划书
- 路径：`<STP_TASK_LIST>`
- 文件命名格式：`<简短描述>-<YYYYMMDD>.md`

---

## 使用示例

### 示例 1：文件模式（推荐用于复杂任务）

```bash
# 准备任务文件
cat > ~/task-docs/cosyvoice-install.md << 'EOF'
# Mac M系列芯片安装CosyVoice

## 技术方案
- 使用 Conda 管理环境
- CPU 模式运行（PyTorch）

## 核心执行步骤
- [ ] 步骤 1：下载 Miniforge3 安装脚本
- [ ] 步骤 2：运行安装脚本
- [ ] 步骤 3：验证 conda 安装
- [ ] 步骤 4：创建 cosyvoice 环境
EOF

# 执行（会先展示计划书并等待确认）
python3 <STP_SCRIPTS>/execute_task.py -f ~/task-docs/cosyvoice-install.md
```

### 示例 2：自然语言模式（推荐用于临时任务）

```bash
# 直接描述需求
python3 <STP_SCRIPTS>/execute_task.py -n "帮我安装 CosyVoice"
```

### 示例 3：Agent 集成（主 Agent 调用）

```python
# 用户输入自然语言
user_input = "帮我查一下腾讯和茅台的股票价格"

# Agent 调用自然语言模式
import subprocess
result = subprocess.run([
    'python3', '<STP_SCRIPTS>/execute_task.py', 
    '--nlp', user_input
], capture_output=True, text=True)

# 检查输出，如果是确认状态...
# 读取生成的计划书文件
# 展示给用户确认
```

> **注意**：`stp` 是 `structured-task-planning` 的缩写。

## [Additional Markdown]

### CHANGELOG.md

# Changelog - STP (Structured Task Planning)

## v1.1.1 (2026-02-13)

### ✨ 新增功能
- **计划书标准格式**：新增技术方案、预期产出字段，规范化任务文档结构
- **执行日志格式建议**：明确 `[命令]`、`[输出]`、`[退出码]` 格式，便于追溯
- **Agent 执行规范**：添加步骤完成后补记执行日志的方法（`--exec-file`）

### 🔧 优化
- 完善自然语言模式的任务分析流程指导
- 丰富示例计划书（股票查询示例）
- 优化确认流程展示格式

---

## v1.1.0 (2026-02-08)

### ✨ 新功能
- **路径变量标准化**：添加 `<STP_ROOT>`、`<STP_SCRIPTS>`、`<STP_TASK_LIST>`、`<STP_TASKS>` 变量定义，提升文档可移植性
- **步骤细分支持**：支持步骤编号格式为 `1.1`、`1.2` 等嵌套子步骤
- **新增路径变量说明**：在 SKILL.md 顶部添加路径变量说明和使用

### 🔧 优化
- **硬编码路径清理**：移除所有硬编码路径（如 `~/.openclaw/workspace/skills/stp/scripts/` → `<STP_SCRIPTS>/`）
- **脚本精简**：删除冗余的 `update_step.py`，保留统一的 `execute_task.py`
- **文档结构优化**：统一使用路径变量，提高文档可维护性

### 🐛 修复
- 修复了路径不一致导致的问题
- 优化了执行日志记录方式

### 📝 文档更新
- SKILL.md 添加路径变量说明
- 更新示例代码使用路径变量
- 完善使用说明

---

## v1.0.0 (2026-02-06)

### 🎉 初始版本
- 支持两种模式：文件模式和自然语言模式
- 任务文档解析和步骤生成
- 状态跟踪和执行日志
- 快速失败策略
- 子任务执行支持


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "scotthuang",
  "slug": "stp",
  "displayName": "结构化任务规划与分步执行(Structured Task Planning & Execution)",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770919299800,
    "commit": "https://github.com/openclaw/skills/commit/d6ea08d67e41075d190311558a54c4d3249a482d"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770514846019,
      "commit": "https://github.com/openclaw/skills/commit/2f437a3d4dce160e5b66d089d5df06df01a9285d"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770401530920,
      "commit": "https://github.com/openclaw/skills/commit/fae69c23d7a98059e1ecb8af9e9649ded823340d"
    }
  ]
}
```

### scripts/execute_task.py

```python
#!/usr/bin/env python3
"""
结构化任务规划与执行脚本
从 Markdown 任务文档加载步骤，生成标准化任务目录和步骤文档
支持子任务模式：每个步骤作为独立任务执行
"""

import os
import sys
import re
import json
from datetime import datetime
from pathlib import Path

WORKSPACE_ROOT = Path.home() / ".openclaw" / "workspace" / "tasks"
TASK_COUNTER_FILE = WORKSPACE_ROOT / ".task_counter"


def get_next_task_id() -> int:
    """获取下一个任务 ID"""
    WORKSPACE_ROOT.mkdir(parents=True, exist_ok=True)
    
    if TASK_COUNTER_FILE.exists():
        with open(TASK_COUNTER_FILE, 'r') as f:
            try:
                current = int(f.read().strip())
            except:
                current = 0
    else:
        current = 0
    
    next_id = current + 1
    
    with open(TASK_COUNTER_FILE, 'w') as f:
        f.write(str(next_id))
    
    return next_id


def load_task_from_md(md_path: str) -> tuple:
    """从 Markdown 文件加载任务信息"""
    path = Path(md_path)
    if not path.exists():
        print(f"❌ 错误：任务文件不存在 - {md_path}")
        return None, [], {}

    content = path.read_text(encoding='utf-8')
    task_name = ""
    steps = []
    success_criteria = {}  # {step_num: criteria_text}
    lines = content.split('\n')

    for line in lines:
        if line.strip().startswith('# '):
            task_name = line.strip('# ').strip()
            break
    if not task_name:
        task_name = path.stem

    step_headers = ['步骤', '执行步骤', '任务步骤']
    end_headers = ['附', '参考', '状态说明']
    in_steps_section = False
    current_step = 0

    for line in lines:
        stripped = line.strip()
        
        if stripped.startswith('##') or stripped.startswith('###'):
            header_text = stripped.lstrip('#').strip()
            if in_steps_section:
                if any(end in header_text for end in end_headers):
                    break
            else:
                if any(kw in header_text for kw in step_headers):
                    in_steps_section = True

        if in_steps_section:
            # 解析成功标准（可能在步骤后面或单独段落）
            if stripped.startswith('**成功标准**') or stripped.startswith('成功标准') or stripped.startswith('- **成功标准'):
                if current_step > 0:
                    criteria = stripped.split('：', 1)[-1].strip()
                    if criteria:
                        success_criteria[current_step] = criteria
                continue
            
            # 解析步骤行
            step_match = re.match(r'^-\s*\[\s*\]\s*(?:步骤\s*(\d+)[:：]?\s*)?(.+)$', stripped)
            if step_match:
                step_num = step_match.group(1)
                step_desc = step_match.group(2).strip()
                
                if step_num:
                    current_step = int(step_num)
                else:
                    current_step += 1
                
                if step_desc and len(step_desc) > 2:
                    steps.append({"num": current_step, "desc": step_desc})

    return task_name, steps, success_criteria


def confirm_execution(task_name: str, task_file: str, steps: list) -> bool:
    """确认执行流程
    
    返回 True 表示确认执行，返回 False 表示取消
    """
    print(f"""
{'='*80}
📋 任务计划书已生成
{'='*80}

任务名称：{task_name}
源文件：{task_file}
步骤数：{len(steps)}

核心执行步骤：
""")
    
    for step in steps:
        print(f"  - [ ] 步骤 {step['num']}：{step['desc']}")
    
    print(f"""
{'='*80}
确认执行：
  输入 "ok" 或 "确认" → 开始执行
  输入 "取消" → 放弃此任务
  输入修改意见 → 我会调整后重新展示
{'='*80}
""")
    
    while True:
        try:
            user_input = input("👉 请输入确认：").strip().lower()
            
            if user_input in ['ok', '确认', 'yes', 'y', '同意']:
                print("\n✅ 开始执行任务...\n")
                return True
            elif user_input in ['取消', 'cancel', 'no', 'n']:
                print("\n❌ 任务已取消\n")
                return False
            else:
                print(f"\n⚠️ 收到修改意见：{user_input}")
                print("请直接编辑任务文件后重新运行，或改用自然语言模式重新规划。\n")
                return False
        except (EOFError, KeyboardInterrupt):
            print("\n\n❌ 任务已取消\n")
            return False


def log_exec(task_dir: str, command: str, result_code: int, output: str = ""):
    """记录 exec 命令到日志
    
    用法：
      log_exec("task-1", "python3 script.py", 0, "output content")
    """
    task_path = Path(task_dir)
    log_file = task_path / "task_execution.log"
    
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
    
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"\n{'='*80}\n")
        f.write(f"[{ts}] EXEC: {command}\n")
        f.write(f"[{ts}] EXEC_RESULT: exit_code={result_code}\n")
        if output:
            f.write(f"[{ts}] EXEC_OUTPUT:\n---\n{output}\n---\n")
        f.write(f"{'='*80}\n")


def log_step(task_dir: str, step_num: int, status: str, message: str = "", exec_log: str = ""):
    """记录步骤执行日志
    
    用法：
      from execute_task import log_step
      log_step("task-1", 1, "success", "执行了什么")
      log_step("task-1", 2, "failed", "失败原因")
    """
    task_path = Path(task_dir)
    log_file = task_path / "task_execution.log"
    steps_file = task_path / "task_steps.md"
    
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
    step_status = "✓" if status == "success" else "✗"
    log_line = f"[{ts}] | {status.upper()} | 步骤{step_num} | {message}"
    
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"\n{'='*80}\n")
        f.write(log_line + "\n")
        if exec_log:
            f.write(f"\n{exec_log}\n")
        f.write(f"{'='*80}\n")
    
    print(f"📝 {log_line}")
    
    # 更新步骤状态
    if steps_file.exists():
        with open(steps_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        new_lines = []
        current_step = 0
        updated = False
        
        for line in lines:
            stripped = line.strip()
            # 检测是否是步骤行
            step_num_match = re.match(r'^-\s*[\[\]✓✗x]\s*(?:步骤\s*(\d+)[:：]?\s*)?(.+)$', stripped)
            if step_num_match:
                line_step_num = step_num_match.group(1)
                if line_step_num:
                    current_step = int(line_step_num)
                else:
                    current_step += 1
                
                if current_step == step_num:
                    # 替换为新状态
                    new_line = line
                    if '[ ]' in new_line:
                        new_line = new_line.replace('[ ]', step_status, 1)
                    elif '[x]' in new_line:
                        new_line = new_line.replace('[x]', step_status, 1)
                    elif '✓' in new_line:
                        new_line = new_line.replace('✓', step_status, 1)
                    elif '✗' in new_line:
                        new_line = new_line.replace('✗', step_status, 1)
                    new_lines.append(new_line)
                    updated = True
                else:
                    new_lines.append(line)
            else:
                new_lines.append(line)
        
        if updated:
            with open(steps_file, 'w', encoding='utf-8') as f:
                f.writelines(new_lines)
            print(f"✅ 步骤 {step_num} 状态已更新为 {step_status}")
        else:
            print(f"⚠️ 未找到步骤 {step_num}")


def generate_subtask_prompt(task_dir: str, step_num: int, step_desc: str, 
                           success_criteria: str = "", context: str = "") -> str:
    """生成子任务 prompt
    
    包含步骤描述、成功标准、任务上下文、原始方案约束
    """
    prompt = f"""# 子任务：步骤 {step_num}

## 任务描述
{step_desc}

## ⚠️ 原始方案约束（必须严格遵守！）
- **必须严格按照上述任务描述执行，禁止擅自更改实现方式**
- 如果原方案要求使用特定技术栈/库，必须使用，不可替换
- 遇到技术限制或接口问题 → 按失败处理，不尝试替代方案
- **违反方案约束 = 执行失败**

## 成功标准
"""
    
    if success_criteria:
        prompt += f"{success_criteria}\n"
    else:
        prompt += """请根据以下通用标准判断成功：
1. 预期输出文件/目录已正确生成
2. 命令执行无报错（exit_code = 0）
3. 关键输出包含预期内容/关键词

## 执行要求
- 完成后明确返回 "SUCCESS" 或 "FAILED"
- 如果失败，简要说明原因（技术限制/接口问题/违反约束）
- 不要尝试替代方案，失败即终止
"""
    
    if context:
        prompt += f"\n## 上下文信息\n{context}\n"
    
    return prompt


def generate_subtask_script(task_dir: str, task_info: dict) -> str:
    """生成子任务脚本（供 sessions_spawn 使用）"""
    
    subtask_file = Path(task_dir) / f"subtask_{task_info['step_num']}.json"
    
    subtask_data = {
        "task": "执行步骤",
        "step_num": task_info['step_num'],
        "description": task_info['desc'],
        "success_criteria": task_info.get('criteria', ''),
        "workspace": str(task_dir),
        "model": "minimax/MiniMax-M2.1"
    }
    
    subtask_file.write_text(json.dumps(subtask_data, ensure_ascii=False, indent=2), 
                            encoding='utf-8')
    
    return str(subtask_file)

def main():
    # 特殊命令模式检查（必须在最前处理）
    if len(sys.argv) >= 4 and sys.argv[1] == '--log':
        task_dir = sys.argv[2]
        step_num = int(sys.argv[3])
        status = sys.argv[4]
        
        # 解析剩余参数，支持 --exec-file
        remaining = sys.argv[5:] if len(sys.argv) > 5 else []
        message = ""
        exec_log = ""
        
        i = 0
        while i < len(remaining):
            if remaining[i] == '--exec-file' and i + 1 < len(remaining):
                exec_file_path = remaining[i + 1]
                if Path(exec_file_path).exists():
                    exec_log = Path(exec_file_path).read_text(encoding='utf-8')
                i += 2
            else:
                message += remaining[i] + " "
                i += 1
        message = message.strip()
        
        log_step(task_dir, step_num, status, message, exec_log)
        return
    
    if len(sys.argv) >= 4 and sys.argv[1] == '--exec':
        task_dir = sys.argv[2]
        command = sys.argv[3] if len(sys.argv) > 3 else ""
        result_code = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        output = " ".join(sys.argv[5:]) if len(sys.argv) > 5 else ""
        log_exec(task_dir, command, result_code, output)
        return
    
    if len(sys.argv) >= 3 and sys.argv[1] == '--subtask':
        task_dir = sys.argv[2]
        step_num = int(sys.argv[3])
        criteria = " ".join(sys.argv[4:]) if len(sys.argv) > 4 else ""
        
        steps_file = WORKSPACE_ROOT / task_dir / "task_steps.md"
        if not steps_file.exists():
            print(f"❌ 未找到步骤文档: {steps_file}")
            sys.exit(1)
        
        task_name, steps, _ = load_task_from_md(str(steps_file))
        for step in steps:
            if step['num'] == step_num:
                prompt = generate_subtask_prompt(task_dir, step_num, step['desc'], criteria)
                print(prompt)
                return
        print(f"❌ 未找到步骤 {step_num}")
        sys.exit(1)
    
    if len(sys.argv) < 2 or '--help' in sys.argv:
        print("""📋 结构化任务规划与执行

═══════════════════════════════════════════════════════════════════════
  使用前请阅读 SKILL.md 获取详细说明
═══════════════════════════════════════════════════════════════════════

两种模式：

┌─────────────────────────────────────────────────────────────────────┐
│ 模式 A：文件模式                                                    │
├─────────────────────────────────────────────────────────────────────┤
│ 用途：用户提供已写好的任务 Markdown 文档                              │
│                                                                     │
│ 用法：                                                               │
│   python3 execute_task.py --file <任务文档.md>                       │
│   # 或简写：                                                         │
│   python3 execute_task.py -f task.md                                │
│                                                                     │
│ 流程：读取文件 → 生成计划书 → 确认 → 执行                            │
│ 注意：文件模式只读取 .md 文件，自然语言请用模式 B                      │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ 模式 B：自然语言模式                                                 │
├─────────────────────────────────────────────────────────────────────┤
│ 用途：用户用自然语言描述任务，AI 自动生成计划书                        │
│                                                                     │
│ 用法：                                                               │
│   python3 execute_task.py --nlp "我想查股票价格"                     │
│   # 或简写：                                                         │
│   python3 execute_task.py -n "帮我整理今天的工作"                    │
│                                                                     │
│ 流程：理解意图 → 生成计划书 → 确认 → 保存 → 执行                     │
│ 注意：自然语言模式下 AI 会自动生成任务文档                             │
└─────────────────────────────────────────────────────────────────────┘

辅助命令：

  # 记录步骤执行日志
  python3 execute_task.py --log <任务目录> <步骤号> success|failed [消息]
  
  # 记录 exec 命令
  python3 execute_task.py --exec <任务目录> "<命令>" <exit_code> [输出]
  
  # 生成子任务 prompt（供 AI 执行使用）
  python3 execute_task.py --subtask <任务目录> <步骤号> [成功标准]

示例：

  # 文件模式
  python3 execute_task.py -f ~/task-docs/stock.md
  python3 execute_task.py --file /path/to/task.md

  # 自然语言模式
  python3 execute_task.py -n "查询腾讯、茅台、Meta的股票价格"
  python3 execute_task.py --nlp "帮我安装 CosyVoice"

  # 记录执行结果
  python3 execute_task.py --log task-1 1 success "编写股票查询脚本"
  python3 execute_task.py --exec task-1 "python3 test.py" 0 "Test passed"
  python3 execute_task.py --subtask task-1 1 "脚本文件存在且无报错"

输出目录：
  • ~/.openclaw/workspace/tasks/task-XXX/ 任务专属目录
  • task_steps.md 步骤文档（自动更新状态）
  • task_execution.log 完整执行日志（含所有exec）
  • subtask_N.json 子任务配置

状态标记：
  • [ ] 待执行
  • ✓ 执行成功
  • ✗ 执行失败（任务终止）
""")
        sys.exit(0)

    # 解析参数：区分文件模式和自然语言模式
    task_file = None
    nlp_input = None
    
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        arg = args[i]
        
        # 文件模式参数
        if arg in ['--file', '-f']:
            if i + 1 < len(args):
                task_file = args[i + 1]
                i += 2
                continue
        
        # 自然语言模式参数
        if arg in ['--nlp', '-n', '--natural', '--nl']:
            # 收集剩余所有参数作为自然语言输入
            if i + 1 < len(args):
                nlp_input = " ".join(args[i + 1:])
                i = len(args)
                continue
        
        # 位置参数（兼容旧用法）
        if not arg.startswith('-') and not task_file and not nlp_input:
            # 如果是文件路径（包含 / 或 .md 结尾）
            if '/' in arg or arg.endswith('.md'):
                task_file = arg
            else:
                # 默认当作自然语言
                nlp_input = " ".join(args[i:])
                break
        i += 1

    # 必须指定一种模式
    if not task_file and not nlp_input:
        print("❌ 错误：未指定任务（请用 --file <文件> 或 --nlp \"自然语言描述\"）")
        print("\n使用 --help 查看帮助")
        sys.exit(1)

    if task_file:
        # ========== 模式 A：文件模式 ==========
        task_file = os.path.expanduser(task_file)
        
        # 检查是否为有效文件
        if not os.path.exists(task_file):
            print(f"❌ 错误：任务文件不存在 - {task_file}")
            sys.exit(1)
        
        task_name, steps, success_criteria = load_task_from_md(task_file)
        
        if not task_name:
            print("❌ 错误：无法解析任务文件")
            sys.exit(1)
        
        if not steps:
            print("❌ 错误：任务文件中未找到有效步骤")
            sys.exit(1)
        
        # 确认流程
        if not confirm_execution(task_name, task_file, steps):
            sys.exit(0)

    elif nlp_input:
        # ========== 模式 B：自然语言模式 ==========
        print(f"""
{'='*80}
📋 自然语言任务规划
{'='*80}

输入：{nlp_input}

⏳ 正在分析任务意图并生成计划书...

【TODO】AI 在此生成计划书并保存到 task-list/
【TODO】然后调用确认流程

═══════════════════════════════════════════════════════════════════════
注意：自然语言模式需要 AI 配合，当前脚本仅做参数解析。
      完整实现请参考 SKILL.md 中的 Agent 交互流程。
═══════════════════════════════════════════════════════════════════════
""")
        sys.exit(0)

    # ========== 生成任务目录和步骤文档 ==========
    # 使用自增 ID
    task_id = get_next_task_id()
    task_dir = WORKSPACE_ROOT / f"task-{task_id}"
    task_dir.mkdir(parents=True, exist_ok=True)
    
    (task_dir / "temp" / "scripts").mkdir(parents=True, exist_ok=True)
    (task_dir / "temp" / "downloads").mkdir(parents=True, exist_ok=True)
    
    steps_file = task_dir / "task_steps.md"
    log_file = task_dir / "task_execution.log"
    
    # 初始化日志
    with open(log_file, 'w', encoding='utf-8') as f:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        f.write(f"{'='*80}\n")
        f.write(f"TASK: task-{task_id} - {task_name}\n")
        f.write(f"{'='*80}\n")
        f.write(f"[{ts}] INFO: 任务初始化\n")
        f.write(f"[{ts}] INFO: 源文件: {task_file}\n")
        f.write(f"[{ts}] INFO: 总步骤数: {len(steps)}\n")
    
    # 生成步骤文档
    content = f"""# 任务执行步骤文档

## 任务基础信息
- 任务名称：{task_name}
- 任务ID：task-{task_id}
- 任务创建时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 源任务文档：{task_file}
- 总步骤数：{len(steps)}

## 核心执行步骤

"""
    for step in steps:
        content += f"- [ ] 步骤 {step['num']}：{step['desc']}\n"
        if step['num'] in success_criteria:
            content += f"\n  **成功标准**：{success_criteria[step['num']]}\n"

    content += """
## 步骤状态说明
- [ ] 待执行
- ✓ 执行成功
- ✗ 执行失败（任务终止）

## 执行规则
1. 每个步骤作为独立子任务执行
2. 按顺序执行，不可跳级
3. 成功标准：符合文档中定义的判断条件
4. 失败策略：一步失败立即终止，不尝试替代方案
5. 所有 exec 命令必须记录到 task_execution.log
"""
    
    steps_file.write_text(content, encoding='utf-8')
    
    with open(log_file, 'a', encoding='utf-8') as f:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        f.write(f"[{ts}] INFO: 步骤文档生成完成\n")
        f.write(f"[{ts}] INFO: 目录创建完成: {task_dir.name}\n")

    print(f"""
╔════════════════════════════════════════════════════════════════════╗
║                    任务规划完成                           ║
╠════════════════════════════════════════════════════════════════════╣
║ 任务 ID：task-{task_id:<44}║
║ 任务名称：{task_name[:44]:<44}║
║ 步骤总数：{len(steps):<44}║
╠════════════════════════════════════════════════════════════════════╣
║ 任务目录：{task_dir.name:<44}║
║ 步骤文档：{steps_file.name:<44}║
║ 执行日志：{log_file.name:<44}║
╚════════════════════════════════════════════════════════════════════╝

📋 执行方式（推荐）：

  # 方式1：逐个步骤执行（AI 判断成功/失败）
  python3 execute_task.py --subtask {task_dir.name} 1
  # → AI 执行后，调用 --log 更新状态
  
  # 记录执行结果
  python3 execute_task.py --log {task_dir.name} 1 success "执行了什么"
  
  # 记录 exec 命令
  python3 execute_task.py --exec {task_dir.name} "python3 script.py" 0 "输出内容"

  # 失败时
  python3 execute_task.py --log {task_dir.name} 2 failed "失败原因"
  # → 任务自动终止
""")
    
    return task_id


if __name__ == "__main__":
    main()
```

