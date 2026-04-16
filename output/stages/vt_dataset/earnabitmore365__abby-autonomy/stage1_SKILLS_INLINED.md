# Abby Autonomy Skill

_自主任务执行系统 - 让 从被动 Abby变主动_

---

## 解决的问题

让 Abby 从"被动等待"变成"主动工作"！

**当前问题**：
- Heartbeat 只检查"有没有需要处理的"
- 空闲时说 "HEARTBEAT_OK"
- 等待爸爸指令才能工作

**改进后**：
- 主动从任务队列拿任务做
- 持续工作直到限制
- 自主推进任务

---

## 核心概念

### 1. 任务队列 (tasks/QUEUE.md)

```
# Task Queue

## Ready (可取用)
- [ ] 回测 RSI 策略
- [ ] 下载 BTC 数据

## In Progress (进行中)
- [x] @abby: 回测 MA 策略 (执行中, 剩余 5分钟)

## Done Today (今日完成)
- [x] 完成 MA 策略回测

## Blocked (阻塞)
- [ ] 等待爸爸确认
```

### 2. 状态追踪

Abby 记忆中记录当前任务状态：
```json
{
  "current_task": "回测 MA 策略",
  "task_status": "running",
  "estimated_completion": "20:15",
  "progress": "50%",
  "started_at": "20:05"
}
```

---

## 核心功能

### 1. 任务队列管理

| 功能 | 说明 |
|------|------|
| 读取队列 | 从文件读取任务列表 |
| 拿任务 | 取最高优先级任务 |
| 更新队列 | 标记完成/进行中/阻塞 |
| 记录进度 | 写回记忆 |

### 2. 状态检查

| 检查 | 说明 |
|------|------|
| 任务状态 | 有没有正在执行的任务？ |
| 紧急事项 | 人类消息？系统错误？ |
| 资源限制 | Token 快用完？时间到？ |

### 3. 自主执行

| 步骤 | 说明 |
|------|------|
| 1. 检查 | 有紧急事项？ |
| 2. 检查 | 有正在执行的任务？ |
| 3. 读取 | 从队列拿任务 |
| 4. 执行 | 开始工作 |
| 5. 记录 | 标记状态 |
| 6. 等待 | 直到限制或完成 |

---

## 任务类型

### 自动任务

| 任务 | 说明 |
|------|------|
| 回测 | 运行策略回测 |
| 下载 | 下载历史数据 |
| 研究 | 分析市场数据 |
| 优化 | 优化交易参数 |

### 阻塞任务

| 状态 | 说明 |
|------|------|
| 等待爸爸确认 | 需要人工决策 |
| 等待系统资源 | 资源不足 |
| 等待外部数据 | API 不可用 |

---

## 使用方法

### 创建任务

```markdown
# tasks/QUEUE.md

## Ready (可取用)
- [ ] 回测 RSI 策略 (优先级: 高)
- [ ] 下载 BTC 1h 数据 (优先级: 中)
```

### Abby 心跳时

```
每3分钟：
1. 检查紧急事项
2. 检查当前任务状态
3. 如果空闲 → 拿任务做
4. 完成后更新队列
```

---

## 目录结构

```
abby-autonomy/
├── SKILL.md              # 技能文档
├── tasks/
│   └── QUEUE.md         # 任务队列模板
├── scripts/
│   ├── __init__.py
│   ├── queue.py         # 队列管理
│   ├── status.py        # 状态检查
│   ├── heartbeat.py     # 主动心跳
│   └── executor.py      # 任务执行
└── memory/
    └── task_state.json # 任务状态
```

---

## 状态流转

```
Ready → In Progress → Done Today
                      ↘ Blocked

In Progress → Done Today (完成)
            → Ready (暂停)
            → Blocked (阻塞)
```

---

## 重要概念

### 为什么需要这个？

- ❌ 被动 Heartbeat：说 "HEARTBEAT_OK" 浪费机会
- ❌ 没有任务队列：不知道该做什么
- ❌ 重复执行：同一个任务做多次

- ✅ 主动 Heartbeat：从队列拿任务
- ✅ 任务队列：永远有工作可做
- ✅ 状态追踪：避免重复执行

---

## 依赖

- long-term-memory skill (用于状态追踪)
- cron job (定时检查)

---

## 相关文档

- [agent-autonomy-kit skill](技能库)
- [long-term-memory skill](技能库)
- [HEARTBEAT.md](../HEARTBEAT.md)

---

_创建于 2026-02-15_

## [Additional Markdown]

### tasks/QUEUE.md

# Task Queue
最后更新: 2026-02-15 21:03:59

## Ready (可取用)
- [ ] 下载 BTC 1h 数据 (优先级: 中)
- [ ] 分析 HyperLiquid 手续费 (优先级: 低)
- [ ] 测试任务: 回测 MA 策略

## In Progress (进行中)

## Done Today (今日完成)
- [x] 回测 RSI 策略 (优先级: 高)

## Blocked (阻塞)
- [ ] 等待爸爸确认策略参数
- [ ] 等待 HyperLiquid API 修复


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "earnabitmore365",
  "slug": "abby-autonomy",
  "displayName": "Abby Autonomy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771666742684,
    "commit": "https://github.com/openclaw/skills/commit/1c784d8c65284a7f696785d71eea1a111beb42f2"
  },
  "history": []
}
```

### memory/task_state.json

```json
{
  "current_task": null,
  "task_status": null,
  "estimated_completion": null,
  "progress": null,
  "started_at": null
}
```

### scripts/__init__.py

```python
#!/usr/bin/env python3
"""
Abby Autonomy Scripts

自主任务执行系统
"""

from .queue import TaskQueue, get_queue, take_task, complete_task, pause_task
from .status import TaskState, has_running_task, get_current_task, start_task, update_progress, complete_task
from .heartbeat import AutonomyHeartbeat, run_heartbeat, start_working

__all__ = [
    'TaskQueue',
    'get_queue',
    'take_task',
    'complete_task',
    'pause_task',
    'TaskState',
    'has_running_task',
    'get_current_task',
    'start_task',
    'update_progress',
    'complete_task',
    'AutonomyHeartbeat',
    'run_heartbeat',
    'start_working',
]
```

### scripts/heartbeat.py

```python
#!/usr/bin/env python3
"""
Abby Autonomy - 主动心跳

每3分钟检查并主动工作
"""

import sys
from pathlib import Path
from datetime import datetime
from typing import Optional

# 添加 long-term-memory 路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'workspace' / 'skills' / 'long-term-memory'))

from scripts.queue import TaskQueue, take_task, complete_task
from scripts.status import (
    TaskState, 
    has_running_task, 
    get_current_task,
    start_task,
    update_progress,
    complete_task as clear_task_state
)


class AutonomyHeartbeat:
    """主动心跳控制器"""
    
    def __init__(self):
        self.queue = TaskQueue()
        self.state = TaskState()
    
    def check_urgent(self) -> bool:
        """
        检查紧急事项
        
        Returns:
            bool: True = 有紧急事项需要处理
        """
        # TODO: 实现紧急事项检查
        # - 人类消息
        # - 系统错误
        # - Gateway 通知
        
        return False  # 暂时没有紧急事项
    
    def check_and_work(self) -> Optional[str]:
        """
        检查并开始工作
        
        Returns:
            str: 执行的任务 或 None
        """
        # 1. 检查紧急事项
        if self.check_urgent():
            print(f"[{datetime.now().strftime('%H:%M:%S')}] 发现紧急事项，暂停自主工作")
            return None
        
        # 2. 检查是否有正在执行的任务
        if has_running_task():
            current = get_current_task()
            print(f"[{datetime.now().strftime('%H:%M:%S')}] 继续执行: {current}")
            return current
        
        # 3. 从队列取任务
        queue = self.queue.read_queue()
        task = self.queue.take_task(queue)
        
        if task:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] 开始新任务: {task}")
            
            # 4. 标记状态
            self.state.start_task(task, estimated_minutes=30)
            
            return task
        
        return None
    
    def complete_current_task(self, success: bool = True):
        """完成任务"""
        task = get_current_task()
        if task:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] 完成任务: {task}")
            
            # 清除状态
            clear_task_state()
            
            # 更新队列
            if success:
                complete_task(task)


def run_heartbeat():
    """
    运行一次心跳
    
    Returns:
        str: 执行的任务 或 None
    """
    heartbeat = AutonomyHeartbeat()
    return heartbeat.check_and_work()


def start_working(task: str, progress_callback=None):
    """
    开始工作
    
    Args:
        task: 任务内容
        progress_callback: 进度回调函数
    """
    start_task(task, estimated_minutes=30)
    
    try:
        # TODO: 执行实际任务
        # 这里应该根据任务类型调用不同的执行器
        print(f"🔄 执行任务: {task}")
        
        # 模拟执行
        import time
        for i in range(5):
            time.sleep(1)  # 模拟工作
            if progress_callback:
                progress_callback(f"{i*20}%")
            else:
                update_progress(f"{i*20}%")
        
        # 完成任务
        complete_current_task(success=True)
        
    except Exception as e:
        print(f"❌ 任务失败: {e}")
        complete_current_task(success=False)


if __name__ == '__main__':
    # 测试心跳
    print("="*50)
    print("Abby Autonomy Heartbeat 测试")
    print("="*50)
    
    result = run_heartbeat()
    
    if result:
        print(f"\n开始执行任务: {result}")
        start_working(result)
    else:
        print("\n没有任务需要执行")
    
    print("\n" + "="*50)
    print("心跳测试完成")
    print("="*50)
```

### scripts/queue.py

```python
#!/usr/bin/env python3
"""
Abby Autonomy - 任务队列管理

管理任务队列的读写和状态更新
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional


# 任务队列文件路径
TASKS_DIR = Path(__file__).parent.parent / "tasks"
QUEUE_FILE = TASKS_DIR / "QUEUE.md"
STATE_FILE = Path(__file__).parent.parent / "memory" / "task_state.json"


class TaskQueue:
    """任务队列管理"""
    
    def __init__(self, queue_file: str = None, state_file: str = None):
        self.queue_file = queue_file or str(QUEUE_FILE)
        self.state_file = state_file or str(STATE_FILE)
        self.tasks_dir = TASKS_DIR
    
    def read_queue(self) -> Dict:
        """
        读取任务队列
        
        Returns:
            Dict: 队列内容
        """
        if not os.path.exists(self.queue_file):
            return {
                "ready": [],
                "in_progress": [],
                "done_today": [],
                "blocked": []
            }
        
        content = open(self.queue_file).read()
        return self._parse_queue(content)
    
    def _parse_queue(self, content: str) -> Dict:
        """解析队列 markdown"""
        result = {
            "ready": [],
            "in_progress": [],
            "done_today": [],
            "blocked": []
        }
        
        current_section = None
        
        for line in content.split('\n'):
            line = line.strip()
            
            if line.startswith('## '):
                section_name = line.replace('## ', '').lower()
                if 'ready' in section_name:
                    current_section = 'ready'
                elif 'in progress' in section_name:
                    current_section = 'in_progress'
                elif 'done' in section_name:
                    current_section = 'done_today'
                elif 'blocked' in section_name:
                    current_section = 'blocked'
            
            elif line.startswith('- [ ]') and current_section:
                task = line.replace('- [ ]', '').strip()
                result[current_section].append(task)
        
        return result
    
    def write_queue(self, queue: Dict) -> bool:
        """写入队列"""
        lines = [
            "# Task Queue",
            f"最后更新: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "## Ready (可取用)",
        ]
        
        for task in queue.get('ready', []):
            lines.append(f"- [ ] {task}")
        
        lines.extend([
            "",
            "## In Progress (进行中)",
        ])
        
        for task in queue.get('in_progress', []):
            lines.append(f"- [x] {task}")
        
        lines.extend([
            "",
            "## Done Today (今日完成)",
        ])
        
        for task in queue.get('done_today', []):
            lines.append(f"- [x] {task}")
        
        lines.extend([
            "",
            "## Blocked (阻塞)",
        ])
        
        for task in queue.get('blocked', []):
            lines.append(f"- [ ] {task}")
        
        try:
            with open(self.queue_file, 'w') as f:
                f.write('\n'.join(lines))
            return True
        except Exception:
            return False
    
    def take_task(self, queue: Dict) -> Optional[str]:
        """
        取最高优先级的任务
        
        Args:
            queue: 当前队列
        
        Returns:
            str: 任务内容 或 None
        """
        if not queue.get('ready'):
            return None
        
        # 取第一个任务
        task = queue['ready'].pop(0)
        
        # 移到进行中
        queue['in_progress'].append(task)
        
        return task
    
    def complete_task(self, queue: Dict, task: str) -> bool:
        """
        完成任务
        
        Args:
            queue: 当前队列
            task: 任务内容
        
        Returns:
            bool: 是否成功
        """
        # 从进行中移除
        if task in queue.get('in_progress', []):
            queue['in_progress'].remove(task)
        
        # 移到已完成
        if 'done_today' not in queue:
            queue['done_today'] = []
        
        queue['done_today'].append(task)
        
        return self.write_queue(queue)
    
    def pause_task(self, queue: Dict, task: str) -> bool:
        """
        暂停任务
        
        Args:
            queue: 当前队列
            task: 任务内容
        
        Returns:
            bool: 是否成功
        """
        # 从进行中移除
        if task in queue.get('in_progress', []):
            queue['in_progress'].remove(task)
        
        # 放回 ready
        if 'ready' not in queue:
            queue['ready'] = []
        
        queue['ready'].insert(0, task)
        
        return self.write_queue(queue)


def get_queue() -> Dict:
    """获取队列"""
    q = TaskQueue()
    return q.read_queue()


def take_task() -> Optional[str]:
    """取任务"""
    q = TaskQueue()
    queue = q.read_queue()
    return q.take_task(queue)


def complete_task(task: str) -> bool:
    """完成任务"""
    q = TaskQueue()
    queue = q.read_queue()
    return q.complete_task(queue, task)


def pause_task(task: str) -> bool:
    """暂停任务"""
    q = TaskQueue()
    queue = q.read_queue()
    return q.pause_task(queue, task)
```

### scripts/status.py

```python
#!/usr/bin/env python3
"""
Abby Autonomy - 状态检查

检查任务状态和紧急事项
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, Optional


# 状态文件路径
STATE_FILE = Path(__file__).parent.parent / "memory" / "task_state.json"


class TaskState:
    """任务状态追踪"""
    
    def __init__(self, state_file: str = None):
        self.state_file = state_file or str(STATE_FILE)
    
    def get_state(self) -> Dict:
        """获取当前状态"""
        if not os.path.exists(self.state_file):
            return {
                "current_task": None,
                "task_status": None,
                "estimated_completion": None,
                "progress": None,
                "started_at": None
            }
        
        try:
            with open(self.state_file) as f:
                return json.load(f)
        except Exception:
            return {
                "current_task": None,
                "task_status": None,
                "estimated_completion": None,
                "progress": None,
                "started_at": None
            }
    
    def set_state(self, state: Dict) -> bool:
        """设置状态"""
        try:
            os.makedirs(os.path.dirname(self.state_file), exist_ok=True)
            with open(self.state_file, 'w') as f:
                json.dump(state, f, indent=2)
            return True
        except Exception:
            return False
    
    def start_task(self, task: str, estimated_minutes: int = 30) -> bool:
        """
        开始任务
        
        Args:
            task: 任务内容
            estimated_minutes: 预计完成时间
        
        Returns:
            bool: 是否成功
        """
        now = datetime.now()
        # 计算预计完成时间
        completion = now.fromtimestamp(now.timestamp() + estimated_minutes * 60)
        
        state = {
            "current_task": task,
            "task_status": "running",
            "estimated_completion": completion.strftime('%Y-%m-%d %H:%M'),
            "progress": "0%",
            "started_at": now.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        return self.set_state(state)
    
    def update_progress(self, progress: str) -> bool:
        """更新进度"""
        state = self.get_state()
        if state.get('task_status') == 'running':
            state['progress'] = progress
            return self.set_state(state)
        return False
    
    def complete_task(self) -> bool:
        """完成任务"""
        return self.set_state({
            "current_task": None,
            "task_status": None,
            "estimated_completion": None,
            "progress": None,
            "started_at": None
        })
    
    def has_running_task(self) -> bool:
        """是否有正在执行的任务"""
        state = self.get_state()
        return state.get('task_status') == 'running'
    
    def get_current_task(self) -> Optional[str]:
        """获取当前任务"""
        state = self.get_state()
        return state.get('current_task')


# 全局状态检查
_state = None


def has_running_task() -> bool:
    """检查是否有正在执行的任务"""
    global _state
    if _state is None:
        _state = TaskState()
    return _state.has_running_task()


def get_current_task() -> Optional[str]:
    """获取当前任务"""
    global _state
    if _state is None:
        _state = TaskState()
    return _state.get_current_task()


def start_task(task: str, estimated_minutes: int = 30) -> bool:
    """开始任务"""
    global _state
    if _state is None:
        _state = TaskState()
    return _state.start_task(task, estimated_minutes)


def update_progress(progress: str) -> bool:
    """更新进度"""
    global _state
    if _state is None:
        _state = TaskState()
    return _state.update_progress(progress)


def complete_task() -> bool:
    """完成任务"""
    global _state
    if _state is None:
        _state = TaskState()
    return _state.complete_task()
```

