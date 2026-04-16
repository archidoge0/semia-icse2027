---
name: parallel-task-executor
description: 多任务并行执行管理器。接收多条指令并同步执行，支持优先级调度、任务依赖、结果收集和进度跟踪。适用于需要并发处理多个独立任务的场景。
---

# 多任务并行执行管理器

## 核心能力

接收用户的多条指令，自动识别任务类型、优先级和依赖关系，并在并发执行池中同步处理。

## 任务队列管理

### 任务注册
当收到多条指令时，自动注册为独立任务：

```json
{
  "task_id": "task_123",
  "command": "下载文件",
  "priority": 1,
  "status": "pending",
  "created_at": "2026-02-05T22:30:00Z",
  "depends_on": []
}
```

### 优先级系统

**优先级级别：**
- `P0` - 最高优先级（紧急任务）
- `P1` - 高优先级（重要任务）
- `P2` - 中优先级（普通任务）
- `P3` - 低优先级（可选任务）

**调度策略：**
1. 高优先级任务优先执行
2. 同优先级任务按时间戳 FIFO
3. 低优先级任务在系统空闲时执行

## 并发执行池

### 执行模式

**同步执行模式：**
```json
{
  "mode": "parallel",
  "max_concurrent": 4,
  "tasks": [
    { "task_id": 1, "command": "任务1" },
    { "task_id": 2, "command": "任务2" },
    { "task_id": 3, "command": "任务3" }
  ]
}
```

**串行执行模式：**
```json
{
  "mode": "serial",
  "tasks": [
    { "task_id": 1, "command": "任务1" },
    { "task_id": 2, "command": "任务2" },
    { "task_id": 3, "command": "任务3" }
  ]
}
```

### 并发控制

- **最大并发数：** 默认 4
- **超时时间：** 默认 30 秒
- **重试次数：** 默认 3
- **资源限制：** CPU、内存、I/O

## 任务类型识别

### 自动识别的任务类型

1. **文件操作**
   - 创建/删除文件
   - 移动/重命名文件
   - 下载/上传文件

2. **浏览器操作**
   - 打开网页
   - 填写表单
   - 截图

3. **命令执行**
   - Shell 命令
   - 脚本执行
   - 应用程序启动

4. **数据处理**
   - 解析 JSON/XML
   - 文件转换
   - 数据计算

5. **网络请求**
   - HTTP 请求
   - API 调用
   - 数据库查询

## 任务调度流程

```
接收指令 → 任务注册 → 优先级排序 → 执行池分配 → 并发执行 → 结果收集 → 报告生成
```

### 详细流程

1. **接收指令**
   - 解析用户的多条消息
   - 提取任务命令
   - 识别任务类型

2. **任务注册**
   - 生成唯一任务 ID
   - 设置优先级
   - 检查依赖关系

3. **优先级排序**
   - 按 P0→P1→P2→P3 排序
   - 同优先级按时间排序

4. **执行池分配**
   - 最多 N 个并发任务
   - 检查系统资源
   - 分配到执行槽

5. **并发执行**
   - 执行任务
   - 实时进度更新
   - 错误处理

6. **结果收集**
   - 收集所有任务结果
   - 合并成功/失败状态
   - 生成报告

## 进度追踪

### 实时进度

```json
{
  "total_tasks": 5,
  "completed": 2,
  "running": 2,
  "pending": 1,
  "progress": "40%",
  "eta": "预计剩余 30 秒"
}
```

### 任务状态

- `pending` - 等待中
- `running` - 执行中
- `completed` - 已完成
- `failed` - 失败
- `cancelled` - 已取消

## 结果报告

### 执行报告

```json
{
  "execution_id": "exec_456",
  "total_tasks": 5,
  "completed": 4,
  "failed": 1,
  "success_rate": "80%",
  "duration": "45.2秒",
  "tasks": [
    {
      "task_id": 1,
      "command": "创建文件",
      "status": "completed",
      "result": "成功",
      "duration": "2.1秒"
    },
    {
      "task_id": 2,
      "command": "下载文件",
      "status": "completed",
      "result": "成功",
      "duration": "18.5秒"
    }
  ]
}
```

## 错误处理

### 错误恢复策略

1. **自动重试**
   - 失败任务自动重试
   - 最多重试 3 次
   - 指数退避策略

2. **错误隔离**
   - 单个任务失败不影响其他任务
   - 失败任务独立处理
   - 失败报告详细

3. **错误通知**
   - 实时错误状态
   - 失败原因分析
   - 建议解决方案

## 使用示例

### 示例1：多条独立任务

```bash
# 用户发送
"创建文件A，创建文件B，下载文件C"

# 系统自动处理为 3 个并发任务
# 结果：
# ✓ 任务1: 创建文件A - 成功
# ✓ 任务2: 创建文件B - 成功
# ✓ 任务3: 下载文件C - 成功
```

### 示例2：带优先级任务

```bash
# 用户发送
"高优先级：删除临时文件，中优先级：备份文件，低优先级：整理文档"

# 系统按优先级排序执行
# 结果：
# ✓ 高优先级：删除临时文件 - 成功
# ✓ 中优先级：备份文件 - 成功
# ✓ 低优先级：整理文档 - 成功
```

### 示例3：任务依赖

```bash
# 用户发送
"先创建目录，再创建文件"

# 系统自动识别依赖关系
# 结果：
# ✓ 任务1: 创建目录 - 成功
# ✓ 任务2: 创建文件 - 成功（依赖任务1完成）
```

## 配置参数

可在 `~/.openclaw/openclaw.json` 中配置：

```json
{
  "parallel-executor": {
    "max_concurrent_tasks": 4,
    "task_timeout_seconds": 30,
    "max_retries": 3,
    "default_priority": "P1",
    "enable_progress_tracking": true,
    "enable_error_recovery": true
  }
}
```

## 最佳实践

### 任务拆分原则
- 将复杂任务拆分为独立小任务
- 避免任务间强依赖
- 合理设置任务优先级

### 并发控制
- 高优先级任务可提高并发数
- 避免过度并发导致系统负载过高
- 监控系统资源使用

### 错误处理
- 允许部分失败
- 详细记录错误信息
- 提供恢复建议

## 资源

- [执行报告格式](references/reports.md)
- [任务优先级规范](references/priorities.md)
- [调度算法说明](references/scheduler.md)

## [Additional Markdown]

### references/priorities.md

# 任务优先级规范

## 优先级级别

### P0 - 最高优先级（紧急）

**触发条件：**
- 系统关键错误需要立即修复
- 安全漏洞需要紧急处理
- 数据丢失风险需要立即操作
- 依赖系统崩溃

**典型任务：**
- 紧急系统备份
- 关键数据恢复
- 安全漏洞修复
- 系统崩溃恢复

**执行策略：**
- 立即执行
- 最高并发优先
- 资源优先分配
- 超时时间：10 秒

### P1 - 高优先级（重要）

**触发条件：**
- 重要业务功能需要完成
- 重要文件需要处理
- 定期任务
- 重要通知

**典型任务：**
- 重要文件备份
- 定期系统检查
- 重要数据迁移
- 重要通知发送

**执行策略：**
- 优先执行
- 高并发优先
- 资源合理分配
- 超时时间：30 秒

### P2 - 中优先级（普通）

**触发条件：**
- 常规任务
- 优化任务
- 收集任务
- 非紧急操作

**典型任务：**
- 常规文件整理
- 日志清理
- 定期备份
- 系统更新

**执行策略：**
- 按顺序执行
- 中等并发
- 资源正常分配
- 超时时间：60 秒

### P3 - 低优先级（可选）

**触发条件：**
- 可选操作
- 后台任务
- 清理任务
- 统计任务

**典型任务：**
- 临时文件清理
- 历史数据归档
- 日志归档
- 统计分析

**执行策略：**
- 后台执行
- 低并发
- 资源按需分配
- 超时时间：120 秒

## 优先级设置规则

### 自动识别优先级

系统根据任务类型自动设置优先级：

```python
{
  "系统关键任务": "P0",
  "安全相关任务": "P0",
  "数据恢复任务": "P0",
  "重要业务任务": "P1",
  "定期维护任务": "P1",
  "常规操作任务": "P2",
  "清理归档任务": "P3"
}
```

### 用户指定优先级

用户可以在命令中指定优先级：

```bash
# 高优先级任务
"P0: 删除紧急日志文件"

# 低优先级任务
"P3: 归档历史数据"
```

### 优先级提升

当任务之间存在依赖关系时，自动提升依赖任务的优先级：

```bash
# 如果任务2依赖任务1
"任务2"  # P2

# 系统自动提升为 P1
```

## 优先级冲突处理

### 策略1：高优先级优先

```json
{
  "P0": 4,
  "P1": 3,
  "P2": 2,
  "P3": 1
}
```

### 策略2：时间戳优先

```json
{
  "P0": 1,
  "P1": 2,
  "P2": 3,
  "P3": 4
}
```

### 策略3：混合策略

```json
{
  "优先级 + 时间戳": {
    "P0": 1,
    "P1": 2,
    "P2": 3,
    "P3": 4,
    "同优先级": 按时间戳
  }
}
```

## 优先级队列

### 队列结构

```json
{
  "P0": [
    { "task_id": "T1", "command": "紧急备份", "time": "22:30:00" },
    { "task_id": "T2", "command": "数据恢复", "time": "22:30:01" }
  ],
  "P1": [
    { "task_id": "T3", "command": "重要备份", "time": "22:30:02" },
    { "task_id": "T4", "command": "系统检查", "time": "22:30:05" }
  ],
  "P2": [
    { "task_id": "T5", "command": "文件整理", "time": "22:30:10" },
    { "task_id": "T6", "command": "日志清理", "time": "22:30:15" }
  ],
  "P3": [
    { "task_id": "T7", "command": "临时清理", "time": "22:30:20" }
  ]
}
```

## 优先级调整

### 动态调整

```json
{
  "触发条件": "系统资源紧张时",
  "调整策略": {
    "降低P1": "优先执行P0",
    "降低P2": "优先执行P1",
    "保持P0": "最高优先级不变"
  }
}
```

### 人工调整

用户可以通过命令调整优先级：

```bash
# 提升任务优先级
"P1: 创建文件"  # 修改为 P0

# 降低任务优先级
"P1: 创建文件"  # 修改为 P2
```

### references/reports.md

# 执行报告格式

## 报告结构

每次并行任务执行完成后，生成标准格式的执行报告。

### 报告模板

```json
{
  "execution_id": "exec_456",
  "timestamp": "2026-02-05T22:30:00Z",
  "total_tasks": 5,
  "completed": 4,
  "failed": 1,
  "success_rate": "80%",
  "duration": "45.2秒",
  "mode": "parallel",
  "config": {
    "max_concurrent": 4,
    "timeout": 30,
    "retries": 3
  },
  "tasks": [
    {
      "task_id": 1,
      "task_name": "创建文件",
      "command": "创建文件A",
      "status": "completed",
      "result": "成功",
      "duration": 2.1,
      "start_time": "2026-02-05T22:30:01Z",
      "end_time": "2026-02-05T22:30:03Z"
    },
    {
      "task_id": 2,
      "task_name": "下载文件",
      "command": "下载文件C",
      "status": "failed",
      "error": "网络超时",
      "error_code": "TIMEOUT",
      "retry_count": 3,
      "duration": 30.5,
      "start_time": "2026-02-05T22:30:01Z",
      "end_time": "2026-02-05T22:30:31Z"
    }
  ],
  "summary": {
    "avg_duration": "11.0秒",
    "max_duration": "30.5秒",
    "min_duration": "2.1秒",
    "failed_tasks": [
      {
        "task_id": 2,
        "task_name": "下载文件",
        "error": "网络超时"
      }
    ]
  }
}
```

### 任务状态代码

- `completed` - 成功完成
- `failed` - 执行失败
- `cancelled` - 被取消
- `timeout` - 超时
- `skipped` - 跳过

### 错误代码

- `TIMEOUT` - 执行超时
- `NETWORK_ERROR` - 网络错误
- `PERMISSION_DENIED` - 权限不足
- `FILE_NOT_FOUND` - 文件不存在
- `INVALID_INPUT` - 输入无效
- `UNKNOWN_ERROR` - 未知错误

## 详细任务报告

### 成功任务详情

```json
{
  "task_id": 1,
  "task_name": "创建文件",
  "command": "创建文件A",
  "status": "completed",
  "result": {
    "success": true,
    "output": "/Users/eric/fileA.txt",
    "metadata": {
      "size": 1024,
      "created_at": "2026-02-05T22:30:03Z"
    }
  },
  "duration": 2.1,
  "start_time": "2026-02-05T22:30:01Z",
  "end_time": "2026-02-05T22:30:03Z"
}
```

### 失败任务详情

```json
{
  "task_id": 2,
  "task_name": "下载文件",
  "command": "下载文件C",
  "status": "failed",
  "error": {
    "type": "network_error",
    "code": "TIMEOUT",
    "message": "网络连接超时，超过 30 秒",
    "retry_count": 3,
    "last_error": "Could not connect to server"
  },
  "duration": 30.5,
  "start_time": "2026-02-05T22:30:01Z",
  "end_time": "2026-02-05T22:30:31Z"
}
```

## 进度报告

### 实时进度

```json
{
  "execution_id": "exec_456",
  "total_tasks": 5,
  "completed": 2,
  "running": 2,
  "pending": 1,
  "progress": "40%",
  "eta": "预计剩余 30 秒"
}
```

### 任务队列状态

```json
{
  "total_tasks": 5,
  "pending_tasks": [
    { "task_id": 3, "command": "删除文件", "priority": "P2" },
    { "task_id": 4, "command": "移动文件", "priority": "P2" }
  ],
  "running_tasks": [
    { "task_id": 1, "command": "创建文件", "status": "completed" },
    { "task_id": 2, "command": "下载文件", "status": "running" }
  ]
}
```

### references/scheduler.md

# 调度算法说明

## 调度器架构

### 核心组件

```
┌─────────────────────────────────────────┐
│         任务接收器                       │
├─────────────────────────────────────────┤
│  1. 解析用户指令                          │
│  2. 识别任务类型                          │
│  3. 生成任务ID                            │
│  4. 设置默认优先级                        │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│         任务调度器                        │
├─────────────────────────────────────────┤
│  1. 优先级排序                            │
│  2. 依赖关系检查                          │
│  3. 资源分配                              │
│  4. 执行槽分配                            │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│         并发执行池                        │
├─────────────────────────────────────────┤
│  1. 任务执行                              │
│  2. 进度跟踪                              │
│  3. 错误处理                              │
│  4. 结果收集                              │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│         结果收集器                        │
├─────────────────────────────────────────┤
│  1. 合并结果                              │
│  2. 生成报告                              │
│  3. 错误通知                              │
└─────────────────────────────────────────┘
```

## 调度算法

### 1. 优先级排序算法

```python
def sort_by_priority(tasks):
    """
    按优先级排序任务
    P0 > P1 > P2 > P3
    同优先级按时间戳 FIFO
    """
    priority_order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    return sorted(
        tasks,
        key=lambda t: (
            priority_order.get(t.priority, 3),
            t.timestamp
        )
    )
```

### 2. 资源分配算法

```python
def allocate_resources(tasks, max_concurrent):
    """
    分配执行槽
    按优先级顺序分配
    """
    allocated = []
    for task in tasks:
        if len(allocated) >= max_concurrent:
            allocated.append(task)
        else:
            allocated.append(task)
    return allocated
```

### 3. 依赖关系处理算法

```python
def resolve_dependencies(tasks):
    """
    解析任务依赖关系
    """
    task_graph = {}
    for task in tasks:
        task_graph[task.id] = task

    def can_execute(task_id):
        task = task_graph[task_id]
        if not task.dependencies:
            return True
        return all(dep.status == "completed" for dep in task.dependencies)

    return {t.id: can_execute(t.id) for t in tasks}
```

### 4. 错误重试算法

```python
def retry_with_backoff(task, max_retries=3):
    """
    带指数退避的重试策略
    """
    import time
    base_delay = 1  # 秒
    for attempt in range(max_retries):
        try:
            result = execute_task(task)
            return result
        except Exception as e:
            if attempt == max_retries - 1:
                raise e
            delay = base_delay * (2 ** attempt)
            time.sleep(delay)
```

## 执行策略

### 策略1：优先级驱动

**适用场景：** 多任务并行，优先级差异明显

```json
{
  "策略": "优先级驱动",
  "规则": {
    "P0任务": "立即执行",
    "P1任务": "等待P0完成",
    "P2任务": "等待P1完成",
    "P3任务": "后台执行"
  },
  "并发控制": {
    "max_concurrent": 4,
    "P0": 2,
    "P1": 1,
    "P2": 1,
    "P3": 0
  }
}
```

### 策略2：时间驱动

**适用场景：** 任务时间固定，优先级差异小

```json
{
  "策略": "时间驱动",
  "规则": {
    "按任务开始时间排序",
    "先开始的任务先执行"
  },
  "并发控制": {
    "max_concurrent": 4,
    "FIFO队列"
  }
}
```

### 策略3：依赖驱动

**适用场景：** 任务有依赖关系

```json
{
  "策略": "依赖驱动",
  "规则": {
    "检查依赖任务状态",
    "只有依赖完成才能执行"
  },
  "执行顺序": {
    "无依赖": "并发执行",
    "有依赖": "串行执行"
  }
}
```

### 策略4：混合策略

**适用场景：** 通用场景

```json
{
  "策略": "混合策略",
  "规则": {
    "优先级：P0 > P1 > P2 > P3",
    "同优先级：按时间戳",
    "有依赖：优先级 + 依赖检查"
  },
  "并发控制": {
    "max_concurrent": 4,
    "优先级权重": {
      "P0": 10,
      "P1": 7,
      "P2": 4,
      "P3": 1
    }
  }
}
```

## 执行流程

### 阶段1：任务接收

```python
def receive_tasks(user_commands):
    """
    接收并解析用户指令
    """
    tasks = []
    for cmd in user_commands:
        task = Task(
            id=generate_id(),
            command=cmd,
            priority=auto_detect_priority(cmd),
            timestamp=datetime.now()
        )
        tasks.append(task)
    return tasks
```

### 阶段2：任务调度

```python
def schedule_tasks(tasks):
    """
    调度任务执行
    """
    # 1. 排序
    sorted_tasks = sort_by_priority(tasks)

    # 2. 依赖检查
    dependency_map = resolve_dependencies(sorted_tasks)

    # 3. 分配执行槽
    allocated_tasks = allocate_resources(
        [t for t in sorted_tasks if dependency_map[t.id]],
        max_concurrent=4
    )

    return allocated_tasks
```

### 阶段3：并发执行

```python
def execute_tasks(tasks):
    """
    并发执行任务
    """
    results = []
    for task in tasks:
        result = execute_with_retry(task)
        results.append({
            "task_id": task.id,
            "result": result,
            "status": result.status if result else "failed"
        })
    return results
```

### 阶段4：结果收集

```python
def collect_results(tasks, results):
    """
    收集并整理结果
    """
    report = {
        "execution_id": generate_id(),
        "total_tasks": len(tasks),
        "completed": sum(1 for r in results if r.status == "completed"),
        "failed": sum(1 for r in results if r.status == "failed"),
        "success_rate": f"{sum(1 for r in results if r.status == 'completed') / len(results) * 100:.1f}%",
        "tasks": results
    }
    return report
```

## 调度监控

### 实时监控

```python
def monitor_scheduler():
    """
    监控调度器状态
    """
    return {
        "total_tasks": scheduler.total_tasks,
        "pending_tasks": scheduler.pending_tasks,
        "running_tasks": scheduler.running_tasks,
        "completed_tasks": scheduler.completed_tasks,
        "failed_tasks": scheduler.failed_tasks,
        "queue_size": len(scheduler.task_queue),
        "current_execution": scheduler.current_execution
    }
```

### 性能指标

```json
{
  "metrics": {
    "avg_execution_time": "25.3秒",
    "total_execution_time": "2分30秒",
    "throughput": "2.0 任务/分钟",
    "success_rate": "95%",
    "avg_concurrent": "3.2"
  }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "erichy777",
  "slug": "parallel-task-executor",
  "displayName": "Parallel Task Executor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770302486812,
    "commit": "https://github.com/clawdbot/skills/commit/430745f3b4ef8b2f7c7a46170145955a8a4bda2a"
  },
  "history": []
}
```

