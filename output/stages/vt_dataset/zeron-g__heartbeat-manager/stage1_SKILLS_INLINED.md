---
name: heartbeat-manager
description: Agent 心跳管理系统：自动检查任务状态、智能超时分析、日报/周报、健康度评分。与 OpenClaw 心跳同步运行。
---

# Heartbeat Manager

> 自动化任务监控 · 智能超时分析 · 日报/周报 · 健康度评分

---

## ⚠️ 安装前须知

### 凭证声明
本 Skill **不内置、不存储任何邮件凭证**。邮件功能（告警、日报、周报）需要你在安装后自行配置：
- 提供一个 Gmail 账号及其 App Password
- 填入 `config/.env`（该文件永远不会被上传或共享）

> 若不配置邮件，Skill 仍可正常运行心跳检查（任务监控、健康度评分），仅邮件通知功能不可用。

### 副作用声明
本 Skill 会在运行时产生以下副作用：

| 操作 | 说明 | 可关闭 |
|------|------|--------|
| 写入本地文件 | 更新 `workspace/` 下的 MASTER.md、state.json 等 | ❌ 核心功能 |
| 写入日志 | 追加 `logs/heartbeat.log` | ✅ `settings.yaml` |
| IMAP 读取邮件 | 检查指定邮箱未读邮件 | ✅ `email.enabled: false` |
| SMTP 发送邮件 | 发送告警、日报、周报 | ✅ `email.enabled: false` |
| Git commit + push | 自动提交工作区变更至远程 | ✅ `git.auto_push: false` |

---

## Quick Start

### 1. 安装依赖

```bash
pip install pyyaml jinja2 python-dotenv
# 或使用 uv（推荐）
uv venv .venv && uv pip install --python .venv/bin/python pyyaml jinja2 python-dotenv
```

### 2. 配置邮件（可选，但强烈推荐）

```bash
cp config/.env.example config/.env
```

编辑 `config/.env`：

```env
# Gmail 发件账号
EMAIL_SENDER=your-agent@gmail.com
# Gmail 应用专用密码（非登录密码）
# 获取方式：Google 账号 → 安全性 → 两步验证 → 应用专用密码
EMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
# 收件人列表（逗号分隔）
EMAIL_RECIPIENTS=you@example.com
```

> 如何获取 Gmail App Password：
> 1. 开启 Google 账号两步验证
> 2. 访问 myaccount.google.com/apppasswords
> 3. 生成一个应用专用密码并粘贴到上方

### 3. 调整配置（可选）

编辑 `config/settings.yaml`：

```yaml
email:
  enabled: true          # 改为 false 可完全禁用邮件功能

git:
  auto_push: true        # 改为 false 可禁用自动推送
```

### 4. 验证配置

```bash
python tools/heartbeat_run.py status
```

### 5. 首次心跳

```bash
python tools/heartbeat_run.py beat
```

---

## 功能概览

### `beat` — 心跳检查（每30分钟）

1. 检查 `daily.md` 例行任务完成情况
2. 检查 `todo.md` 待办 + `@due:HH:MM` 超期检测
3. 检查 `ongoing.json` 任务状态机
4. 智能超时分析（正常推进 vs 完全卡死）
5. 检查邮件（需配置凭证）
6. 计算健康度评分（0-100）
7. 更新 `MASTER.md` 主控表
8. Git 同步（可选）

### `reset` — 每日重置（00:00）

- 发送昨日完成任务日报邮件（需配置凭证）
- 重置 `daily.md` 为新一天
- 清理已完成的 ongoing 任务

### `weekly` — 周报（每周日 23:59）

- 汇总本周健康度趋势与任务统计（需配置凭证）

### `status` — 查看状态

- 无需凭证，打印当前 MASTER 快照

---

## OpenClaw 集成

在 `HEARTBEAT.md` 中添加：

```bash
cd /path/to/heartbeat-manager && python tools/heartbeat_run.py beat
```

OpenClaw 内置心跳触发时将自动执行本 Skill。

---

## 任务文件格式

**`daily.md`** — 每日例行任务
```markdown
# DAILY | 2026-02-25
- [ ] 晨间邮件检查
- [ ] 更新记忆库
- [x] 系统状态确认 @done:14:30
```

**`todo.md`** — 动态待办
```markdown
- [ ] 修复登录 bug @due:18:00
- [ ] 写周报
```

**`ongoing.json`** — 任务状态机
```json
{
  "tasks": [{
    "id": "01", "title": "毕业论文",
    "status": "WIP", "priority": "P0",
    "eta": "2026-03-01", "progress": 65,
    "context": "第三章进行中"
  }]
}
```

状态流转：`IDLE → WIP → DONE`，`WIP → WAIT → WIP`，`WIP → BLOCK`（智能检测卡死）

---

## 健康度评分

| 维度 | 权重 | 说明 |
|------|------|------|
| Daily 完成率 | 25% | 例行任务完成比例 |
| Todo 完成率 | 20% | 超期扣分 |
| Ongoing 状态 | 25% | BLOCK/超期扣分 |
| 邮件处理 | 15% | 未读过多扣分 |
| Git 同步 | 15% | push 成功满分 |

连续 3 次低于 60 分 → 邮件告警

---

## 许可

MIT License

## [Additional Markdown]

### templates/daily_template.md

# Daily Tasks | {{ date }}

- [ ] 晨间邮件检查
- [ ] 更新记忆库
- [ ] 工作区整理
- [ ] 系统状态确认
- [ ] 晚间回顾总结

### workspace/MASTER.md

# EVA MASTER | 2026-02-25 16:29

## SYS
beat:0/3ok | streak:0 | score:55 | last:16:29

## DAILY [0/5]
- [ ] 晨间邮件检查
- [ ] 更新记忆库
- [ ] 工作区整理
- [ ] 系统状态确认
- [ ] 晚间回顾总结

## TODO [0/2]
- [ ] 完成 heartbeat-manager 测试
- [ ] 配置 cron 定时任务

## ONGOING
|id|task|st|prio|prog|eta|
|--|--|--|--|--|--|
|01|每日新闻汇总|WIP|P0|—|持续|
|02|飞行简报系统|WAIT|P1|—|02-28|

## MAIL
unread:0 flag:0 last:16:29

## ALERTS
- 健康度告警: 连续 3 次低于阈值

### workspace/daily.md

# Daily Tasks | 2026-02-25

- [ ] 晨间邮件检查
- [ ] 更新记忆库
- [ ] 工作区整理
- [ ] 系统状态确认
- [ ] 晚间回顾总结

### workspace/todo.md

# Todo

- [ ] 完成 heartbeat-manager 测试
- [ ] 配置 cron 定时任务


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zeron-g",
  "slug": "heartbeat-manager",
  "displayName": "Heartbeat Manager",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1772056449279,
    "commit": "https://github.com/openclaw/skills/commit/5214454effe54344a54801aa3e65b9a3b9464cf9"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1772055011247,
      "commit": "https://github.com/openclaw/skills/commit/a765d3ad39ffcfb1445fb785933c277506ab4db1"
    }
  ]
}
```

### config/settings.yaml

```yaml
# heartbeat-manager 配置文件
# 邮件凭证（账号、密码、收件人）请配置在 config/.env，不要写在此文件中

# 心跳间隔（分钟）
heartbeat_interval: 30

# 邮件功能
# 注意：邮件凭证（EMAIL_SENDER / EMAIL_APP_PASSWORD / EMAIL_RECIPIENTS）
#       必须在 config/.env 中配置，此文件仅存放非敏感的行为设置
email:
  enabled: true                 # 改为 false 可完全禁用所有邮件功能
  smtp_host: smtp.gmail.com
  smtp_port: 587
  imap_host: imap.gmail.com
  imap_port: 993
  # 高优先级发件人关键词（邮件检查时优先标记，填发件人邮箱的一部分即可）
  high_priority_senders: []

# 智能超时分析
timeout:
  eta_grace_hours: 2            # 超过 eta 多少小时后触发分析
  stale_beats: 3                # 连续 N 个心跳无进展视为卡死
  progress_threshold: 5         # progress 变化低于此值视为无进展

# 健康度评分
health:
  alert_threshold: 60           # 低于此分数计为低分
  alert_consecutive: 3          # 连续低分次数触发邮件告警

# 日志
logging:
  level: INFO
  rotate_days: 7

# Git 同步
git:
  auto_commit: true             # 每次心跳自动 git commit
  auto_push: true               # 自动 push 到远程（改为 false 可禁用）
  commit_prefix: "[heartbeat]"

# 工作区路径（相对于 skill 根目录）
workspace_dir: workspace
```

### tools/__init__.py

```python
#!/usr/bin/env python3
"""heartbeat-manager 工具包"""
```

### tools/checker.py

```python
#!/usr/bin/env python3
"""各项检查逻辑模块：daily / todo / ongoing 状态检查"""

import json
import logging
import re
from datetime import datetime
from pathlib import Path
from typing import Optional

logger = logging.getLogger("heartbeat.checker")

WORKSPACE = Path(__file__).parent.parent / "workspace"


def _read_file(name: str) -> Optional[str]:
    """安全读取工作区文件"""
    path = WORKSPACE / name
    if not path.exists():
        logger.warning("文件不存在: %s", path)
        return None
    try:
        return path.read_text(encoding="utf-8")
    except Exception as e:
        logger.error("读取文件失败 %s: %s", name, e)
        return None


def check_daily() -> dict:
    """
    检查 daily.md 完成情况

    返回:
        {
            "total": int,
            "done": int,
            "pending": [str],
            "items": [{"text": str, "done": bool}],
            "error": str | None
        }
    """
    result = {"total": 0, "done": 0, "pending": [], "items": [], "error": None}
    content = _read_file("daily.md")
    if content is None:
        result["error"] = "daily.md 不存在"
        return result

    for line in content.splitlines():
        line = line.strip()
        # 匹配 - [x] 或 - [ ] 格式
        m = re.match(r"^-\s*\[([ xX])\]\s*(.+)$", line)
        if m:
            done = m.group(1).lower() == "x"
            text = m.group(2).strip()
            result["items"].append({"text": text, "done": done})
            result["total"] += 1
            if done:
                result["done"] += 1
            else:
                result["pending"].append(text)

    logger.info("daily 检查: %d/%d 完成", result["done"], result["total"])
    return result


def check_todo() -> dict:
    """
    检查 todo.md 待办事项

    返回:
        {
            "total": int,
            "done": int,
            "pending": [str],
            "overdue": [{"text": str, "due": str}],
            "items": [{"text": str, "done": bool, "due": str | None}],
            "error": str | None
        }
    """
    result = {
        "total": 0, "done": 0, "pending": [], "overdue": [],
        "items": [], "error": None,
    }
    content = _read_file("todo.md")
    if content is None:
        result["error"] = "todo.md 不存在"
        return result

    now = datetime.now()

    for line in content.splitlines():
        line = line.strip()
        m = re.match(r"^-\s*\[([ xX])\]\s*(.+)$", line)
        if m:
            done = m.group(1).lower() == "x"
            text = m.group(2).strip()

            # 解析 @due:HH:MM
            due_str = None
            due_match = re.search(r"@due:(\d{1,2}:\d{2})", text)
            if due_match:
                due_str = due_match.group(1)

            item = {"text": text, "done": done, "due": due_str}
            result["items"].append(item)
            result["total"] += 1

            if done:
                result["done"] += 1
            else:
                result["pending"].append(text)

                # 检查是否超期
                if due_str and not done:
                    try:
                        due_time = datetime.strptime(due_str, "%H:%M").replace(
                            year=now.year, month=now.month, day=now.day
                        )
                        if now > due_time:
                            result["overdue"].append({"text": text, "due": due_str})
                    except ValueError:
                        pass

    logger.info(
        "todo 检查: %d/%d 完成, %d 超期",
        result["done"], result["total"], len(result["overdue"]),
    )
    return result


def check_ongoing() -> dict:
    """
    检查 ongoing.json 任务状态

    返回:
        {
            "total": int,
            "by_status": {"WIP": int, "WAIT": int, ...},
            "tasks": [dict],
            "stale": [dict],       # 可能卡死的任务
            "overdue": [dict],     # 超过 eta 的任务
            "error": str | None
        }
    """
    result = {
        "total": 0, "by_status": {}, "tasks": [],
        "stale": [], "overdue": [], "error": None,
    }
    content = _read_file("ongoing.json")
    if content is None:
        result["error"] = "ongoing.json 不存在"
        return result

    try:
        data = json.loads(content)
    except json.JSONDecodeError as e:
        result["error"] = f"ongoing.json 解析失败: {e}"
        logger.error(result["error"])
        return result

    tasks = data if isinstance(data, list) else data.get("tasks", [])
    result["total"] = len(tasks)
    result["tasks"] = tasks

    now = datetime.now()

    for task in tasks:
        status = task.get("status", "IDLE")
        result["by_status"][status] = result["by_status"].get(status, 0) + 1

        # 检查 eta 是否过期（仅对活跃任务）
        if status in ("WIP", "WAIT"):
            eta = task.get("eta", "")
            if eta and eta != "持续":
                try:
                    # 支持 MM-DD 或 YYYY-MM-DD 格式
                    if len(eta) <= 5:
                        eta_date = datetime.strptime(eta, "%m-%d").replace(year=now.year)
                    else:
                        eta_date = datetime.strptime(eta, "%Y-%m-%d")
                    if now.date() > eta_date.date():
                        result["overdue"].append(task)
                except ValueError:
                    pass

    logger.info(
        "ongoing 检查: 共%d, 状态=%s, 超期=%d",
        result["total"], result["by_status"], len(result["overdue"]),
    )
    return result


def clean_done_todos() -> int:
    """
    清理已完成的 todo 项（完成即删除）

    返回: 删除的条目数
    """
    path = WORKSPACE / "todo.md"
    if not path.exists():
        return 0

    content = path.read_text(encoding="utf-8")
    lines = content.splitlines()
    new_lines = []
    removed = 0

    for line in lines:
        stripped = line.strip()
        if re.match(r"^-\s*\[[xX]\]", stripped):
            removed += 1
        else:
            new_lines.append(line)

    if removed > 0:
        # 原子写入
        tmp_path = path.with_suffix(".tmp")
        tmp_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
        tmp_path.rename(path)
        logger.info("清理了 %d 条已完成 todo", removed)

    return removed
```

### tools/daily_reset.py

```python
#!/usr/bin/env python3
"""每日 00:00 重置 + 日报发送模块"""

import json
import logging
from datetime import datetime, timedelta
from pathlib import Path

logger = logging.getLogger("heartbeat.daily_reset")

WORKSPACE = Path(__file__).parent.parent / "workspace"
TEMPLATES = Path(__file__).parent.parent / "templates"


def _load_daily_template() -> str:
    """加载 daily 模板"""
    path = TEMPLATES / "daily_template.md"
    if path.exists():
        return path.read_text(encoding="utf-8")
    # 默认模板
    return (
        "# Daily Tasks | {{ date }}\n\n"
        "- [ ] 晨间邮件检查\n"
        "- [ ] 更新记忆库\n"
        "- [ ] 工作区整理\n"
        "- [ ] 系统状态确认\n"
        "- [ ] 晚间回顾总结\n"
    )


def _collect_yesterday_summary() -> dict:
    """收集昨日完成情况"""
    summary = {
        "date": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d"),
        "daily": {"done": 0, "total": 0, "items": []},
        "todo": {"completed": 0, "items": []},
        "ongoing": {"done": [], "active": []},
        "health": {"scores": [], "average": 0},
    }

    # 读取当前 daily.md（重置前）
    daily_path = WORKSPACE / "daily.md"
    if daily_path.exists():
        import re
        content = daily_path.read_text(encoding="utf-8")
        for line in content.splitlines():
            m = re.match(r"^-\s*\[([ xX])\]\s*(.+)$", line.strip())
            if m:
                done = m.group(1).lower() == "x"
                text = m.group(2).strip()
                summary["daily"]["total"] += 1
                if done:
                    summary["daily"]["done"] += 1
                summary["daily"]["items"].append({"text": text, "done": done})

    # 读取 ongoing.json 中已完成的任务
    ongoing_path = WORKSPACE / "ongoing.json"
    if ongoing_path.exists():
        try:
            data = json.loads(ongoing_path.read_text(encoding="utf-8"))
            tasks = data if isinstance(data, list) else data.get("tasks", [])
            for task in tasks:
                if task.get("status") == "DONE":
                    summary["ongoing"]["done"].append(task.get("title", "?"))
                elif task.get("status") in ("WIP", "WAIT"):
                    summary["ongoing"]["active"].append(task.get("title", "?"))
        except (json.JSONDecodeError, Exception):
            pass

    # 读取健康度历史
    state_path = WORKSPACE / "state.json"
    if state_path.exists():
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
            today_str = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
            for h in state.get("health_history", []):
                if h.get("time", "").startswith(today_str):
                    summary["health"]["scores"].append(h["score"])
            if summary["health"]["scores"]:
                summary["health"]["average"] = round(
                    sum(summary["health"]["scores"]) / len(summary["health"]["scores"]), 1
                )
        except (json.JSONDecodeError, Exception):
            pass

    return summary


def generate_daily_report(summary: dict) -> str:
    """生成日报邮件内容"""
    try:
        from jinja2 import Environment, FileSystemLoader
        env = Environment(loader=FileSystemLoader(str(TEMPLATES)))
        template = env.get_template("email_review.j2")
        return template.render(summary=summary)
    except ImportError:
        logger.info("jinja2 不可用，使用纯文本日报")
    except Exception as e:
        logger.warning("模板渲染失败，回退纯文本: %s", e)

    # 纯文本回退
    lines = []
    lines.append(f"📋 EVA 日报 | {summary['date']}")
    lines.append("=" * 40)
    lines.append("")

    # Daily
    d = summary["daily"]
    lines.append(f"## 例行任务 [{d['done']}/{d['total']}]")
    for item in d["items"]:
        mark = "✅" if item["done"] else "❌"
        lines.append(f"  {mark} {item['text']}")
    lines.append("")

    # Ongoing
    o = summary["ongoing"]
    if o["done"]:
        lines.append("## 已完成任务")
        for t in o["done"]:
            lines.append(f"  ✅ {t}")
        lines.append("")
    if o["active"]:
        lines.append("## 进行中任务")
        for t in o["active"]:
            lines.append(f"  🔄 {t}")
        lines.append("")

    # Health
    h = summary["health"]
    if h["scores"]:
        lines.append(f"## 系统健康度")
        lines.append(f"  平均分: {h['average']}")
        lines.append(f"  心跳次数: {len(h['scores'])}")
        lines.append(f"  分数范围: {min(h['scores'])} - {max(h['scores'])}")
    lines.append("")
    lines.append("---")
    lines.append("Generated by EVA Heartbeat Manager")

    return "\n".join(lines)


def reset_daily():
    """
    执行每日重置:
    1. 收集昨日摘要
    2. 发送日报邮件
    3. 重置 daily.md
    4. 清理已完成的 ongoing 任务

    返回:
        {"report_sent": bool, "daily_reset": bool, "cleanup_count": int, "error": str | None}
    """
    result = {"report_sent": False, "daily_reset": False, "cleanup_count": 0, "error": None}

    try:
        # 1. 收集昨日摘要
        summary = _collect_yesterday_summary()

        # 2. 生成并发送日报
        report = generate_daily_report(summary)
        from tools.mail import send_mail
        subject = f"[EVA日报] {summary['date']} | daily:{summary['daily']['done']}/{summary['daily']['total']}"
        result["report_sent"] = send_mail(subject, report)

        # 3. 重置 daily.md
        template = _load_daily_template()
        today = datetime.now().strftime("%Y-%m-%d")
        new_content = template.replace("{{ date }}", today)

        daily_path = WORKSPACE / "daily.md"
        tmp = daily_path.with_suffix(".tmp")
        tmp.write_text(new_content, encoding="utf-8")
        tmp.rename(daily_path)
        result["daily_reset"] = True
        logger.info("daily.md 已重置")

        # 4. 清理已完成的 ongoing 任务（标记为 DONE 的移除或归档）
        ongoing_path = WORKSPACE / "ongoing.json"
        if ongoing_path.exists():
            data = json.loads(ongoing_path.read_text(encoding="utf-8"))
            tasks = data if isinstance(data, list) else data.get("tasks", [])
            active_tasks = [t for t in tasks if t.get("status") != "DONE"]
            removed = len(tasks) - len(active_tasks)
            result["cleanup_count"] = removed

            if removed > 0:
                tmp = ongoing_path.with_suffix(".tmp")
                tmp.write_text(
                    json.dumps(active_tasks, ensure_ascii=False, indent=2),
                    encoding="utf-8",
                )
                tmp.rename(ongoing_path)
                logger.info("清理了 %d 个已完成 ongoing 任务", removed)

    except Exception as e:
        result["error"] = str(e)
        logger.error("每日重置异常: %s", e)

    return result
```

### tools/git_ops.py

```python
#!/usr/bin/env python3
"""Git 同步操作模块"""

import subprocess
import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger("heartbeat.git")


def _get_repo_root() -> Path:
    """获取 Git 仓库根目录"""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, check=True,
            cwd=Path(__file__).parent.parent,
        )
        return Path(result.stdout.strip())
    except subprocess.CalledProcessError:
        # 如果不在 git 仓库中，使用 skill 根目录
        return Path(__file__).parent.parent


def _load_config() -> dict:
    """加载 git 配置"""
    import yaml
    config_path = Path(__file__).parent.parent / "config" / "settings.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    return cfg.get("git", {})


def git_add_workspace() -> bool:
    """暂存工作区文件"""
    repo = _get_repo_root()
    workspace = Path(__file__).parent.parent / "workspace"

    try:
        subprocess.run(
            ["git", "add", str(workspace)],
            capture_output=True, text=True, check=True,
            cwd=repo,
        )
        logger.info("git add workspace 成功")
        return True
    except subprocess.CalledProcessError as e:
        logger.error("git add 失败: %s", e.stderr)
        return False


def git_commit(message: str = "") -> bool:
    """提交更改"""
    config = _load_config()
    if not config.get("auto_commit", True):
        logger.info("自动提交已禁用，跳过")
        return True

    repo = _get_repo_root()
    prefix = config.get("commit_prefix", "[heartbeat]")
    if not message:
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        message = f"{prefix} beat @ {now}"
    else:
        message = f"{prefix} {message}"

    try:
        # 先检查是否有需要提交的更改
        status = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True, text=True, check=True,
            cwd=repo,
        )
        if not status.stdout.strip():
            logger.info("无更改需要提交")
            return True

        subprocess.run(
            ["git", "commit", "-m", message],
            capture_output=True, text=True, check=True,
            cwd=repo,
        )
        logger.info("git commit 成功: %s", message)
        return True

    except subprocess.CalledProcessError as e:
        logger.error("git commit 失败: %s", e.stderr)
        return False


def git_push() -> bool:
    """推送到远程"""
    config = _load_config()
    if not config.get("auto_push", True):
        logger.info("自动推送已禁用，跳过")
        return True

    repo = _get_repo_root()

    try:
        subprocess.run(
            ["git", "push"],
            capture_output=True, text=True, check=True,
            cwd=repo,
            timeout=30,
        )
        logger.info("git push 成功")
        return True

    except subprocess.TimeoutExpired:
        logger.error("git push 超时")
        return False
    except subprocess.CalledProcessError as e:
        logger.error("git push 失败: %s", e.stderr)
        return False


def sync() -> dict:
    """
    完整同步流程：add → commit → push

    返回:
        {"add": bool, "commit": bool, "push": bool, "error": str | None}
    """
    result = {"add": False, "commit": False, "push": False, "error": None}

    result["add"] = git_add_workspace()
    if not result["add"]:
        result["error"] = "git add 失败"
        return result

    result["commit"] = git_commit()
    if not result["commit"]:
        result["error"] = "git commit 失败"
        return result

    result["push"] = git_push()
    if not result["push"]:
        result["error"] = "git push 失败"

    return result
```

### tools/health_score.py

```python
#!/usr/bin/env python3
"""健康度评分模块：0-100分系统"""

import json
import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger("heartbeat.health")

WORKSPACE = Path(__file__).parent.parent / "workspace"
STATE_FILE = WORKSPACE / "state.json"


def _load_state() -> dict:
    """加载持久化状态"""
    if not STATE_FILE.exists():
        return {
            "beat_count": 0,
            "beat_ok_count": 0,
            "streak": 0,
            "health_history": [],
            "last_beat": None,
        }
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, Exception):
        return {
            "beat_count": 0,
            "beat_ok_count": 0,
            "streak": 0,
            "health_history": [],
            "last_beat": None,
        }


def _save_state(state: dict):
    """保存持久化状态（原子写入）"""
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(
        json.dumps(state, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    tmp.rename(STATE_FILE)


def _load_config() -> dict:
    """加载健康度配置"""
    import yaml
    config_path = Path(__file__).parent.parent / "config" / "settings.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    return cfg.get("health", {})


def calculate_score(
    daily_result: dict,
    todo_result: dict,
    ongoing_result: dict,
    mail_result: dict,
    git_result: dict,
) -> int:
    """
    计算当次心跳健康度评分（0-100）

    评分维度:
    - daily 完成率: 25分
    - todo 完成率 + 超期扣分: 20分
    - ongoing 状态健康度: 25分
    - 邮件状态: 15分
    - git 同步: 15分
    """
    score = 0

    # 1. daily 完成率 (25分)
    if daily_result.get("error"):
        score += 10  # 文件缺失给基础分
    elif daily_result["total"] > 0:
        ratio = daily_result["done"] / daily_result["total"]
        score += int(ratio * 25)
    else:
        score += 25  # 无 daily 项视为全部完成

    # 2. todo 完成率 + 超期 (20分)
    if todo_result.get("error"):
        score += 10
    else:
        if todo_result["total"] > 0:
            ratio = todo_result["done"] / todo_result["total"]
            base = int(ratio * 20)
            # 每个超期项扣3分
            penalty = len(todo_result.get("overdue", [])) * 3
            score += max(0, base - penalty)
        else:
            score += 20

    # 3. ongoing 状态 (25分)
    if ongoing_result.get("error"):
        score += 10
    else:
        by_status = ongoing_result.get("by_status", {})
        total = ongoing_result.get("total", 0)
        if total == 0:
            score += 25
        else:
            # BLOCK 和超期严重扣分
            block_count = by_status.get("BLOCK", 0)
            overdue_count = len(ongoing_result.get("overdue", []))
            done_count = by_status.get("DONE", 0)

            base = 25
            base -= block_count * 8   # 每个 BLOCK 扣8分
            base -= overdue_count * 4  # 每个超期扣4分
            base += min(5, done_count * 2)  # 完成奖励，最多5分
            score += max(0, min(25, base))

    # 4. 邮件状态 (15分)
    if mail_result.get("error"):
        score += 5  # 邮件检查失败给基础分
    else:
        base = 15
        # 未读过多扣分
        unread = mail_result.get("unread_count", 0)
        if unread > 10:
            base -= 5
        elif unread > 5:
            base -= 2
        score += max(0, base)

    # 5. git 同步 (15分)
    if git_result is None:
        score += 15  # git 未执行视为正常
    elif git_result.get("error"):
        score += 5
    else:
        if git_result.get("push", False):
            score += 15
        elif git_result.get("commit", False):
            score += 10
        else:
            score += 5

    return min(100, max(0, score))


def record_score(score: int) -> dict:
    """
    记录健康度分数，检查是否需要告警

    返回:
        {
            "score": int,
            "streak": int,
            "beat_count": int,
            "beat_ok_count": int,
            "alert_needed": bool,
            "consecutive_low": int,
        }
    """
    config = _load_config()
    state = _load_state()
    threshold = config.get("alert_threshold", 60)
    alert_consecutive = config.get("alert_consecutive", 3)

    state["beat_count"] = state.get("beat_count", 0) + 1
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    state["last_beat"] = now_str

    # 记录分数历史（保留最近 100 条）
    history = state.get("health_history", [])
    history.append({"time": now_str, "score": score})
    if len(history) > 100:
        history = history[-100:]
    state["health_history"] = history

    # 计算连续低分次数
    consecutive_low = 0
    for entry in reversed(history):
        if entry["score"] < threshold:
            consecutive_low += 1
        else:
            break

    alert_needed = consecutive_low >= alert_consecutive

    # 更新 streak 和 ok 计数
    if score >= threshold:
        state["beat_ok_count"] = state.get("beat_ok_count", 0) + 1
        state["streak"] = state.get("streak", 0) + 1
    else:
        state["streak"] = 0

    _save_state(state)

    result = {
        "score": score,
        "streak": state["streak"],
        "beat_count": state["beat_count"],
        "beat_ok_count": state["beat_ok_count"],
        "alert_needed": alert_needed,
        "consecutive_low": consecutive_low,
    }

    if alert_needed:
        logger.warning("健康度告警: 连续 %d 次低于 %d 分", consecutive_low, threshold)

    return result


def get_stats() -> dict:
    """获取健康度统计信息"""
    state = _load_state()
    history = state.get("health_history", [])

    if not history:
        return {
            "current": 0,
            "average": 0,
            "min": 0,
            "max": 0,
            "streak": 0,
            "total_beats": 0,
        }

    scores = [h["score"] for h in history]
    recent = scores[-10:] if len(scores) >= 10 else scores

    return {
        "current": scores[-1] if scores else 0,
        "average": round(sum(recent) / len(recent), 1),
        "min": min(scores),
        "max": max(scores),
        "streak": state.get("streak", 0),
        "total_beats": state.get("beat_count", 0),
    }
```

### tools/heartbeat_run.py

```python
#!/usr/bin/env python3
"""
heartbeat-manager 主入口

用法:
    python heartbeat_run.py beat     # 执行一次心跳
    python heartbeat_run.py reset    # 执行每日重置（0点日报）
    python heartbeat_run.py weekly   # 生成并发送周报
    python heartbeat_run.py status   # 查看当前状态
"""

import sys
import os
import logging
import logging.handlers
import fcntl
import time
from datetime import datetime
from pathlib import Path

# 确保项目根目录在 Python 路径中
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

LOG_DIR = PROJECT_ROOT / "logs"
LOCK_FILE = PROJECT_ROOT / ".heartbeat.lock"


def setup_logging():
    """配置日志：控制台 + 文件轮转（保留7天）"""
    LOG_DIR.mkdir(exist_ok=True)

    root_logger = logging.getLogger("heartbeat")
    root_logger.setLevel(logging.INFO)

    # 避免重复添加 handler
    if root_logger.handlers:
        return root_logger

    # 控制台输出
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    console.setFormatter(logging.Formatter(
        "[%(asctime)s] %(name)s %(levelname)s: %(message)s",
        datefmt="%H:%M:%S",
    ))
    root_logger.addHandler(console)

    # 文件轮转（按日，保留7天）
    log_file = LOG_DIR / "heartbeat.log"
    file_handler = logging.handlers.TimedRotatingFileHandler(
        log_file, when="midnight", backupCount=7, encoding="utf-8",
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(
        "[%(asctime)s] %(name)s %(levelname)s: %(message)s",
    ))
    root_logger.addHandler(file_handler)

    return root_logger


def acquire_lock():
    """文件锁防并发"""
    try:
        lock_fd = open(LOCK_FILE, "w")
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        lock_fd.write(str(os.getpid()))
        lock_fd.flush()
        return lock_fd
    except (IOError, OSError):
        return None


def release_lock(lock_fd):
    """释放文件锁"""
    if lock_fd:
        try:
            fcntl.flock(lock_fd, fcntl.LOCK_UN)
            lock_fd.close()
            LOCK_FILE.unlink(missing_ok=True)
        except Exception:
            pass


def cmd_beat():
    """
    执行一次心跳

    流程:
    1. 读取 MASTER.md
    2. 检查 daily.md
    3. 检查 todo.md（含超期告警）
    4. 检查 ongoing.json（含智能超时分析）
    5. 检查邮件
    6. 计算健康度
    7. 更新 MASTER.md
    8. git commit + push
    9. 全绿 → HEARTBEAT_OK；有问题 → 告警
    """
    logger = logging.getLogger("heartbeat.beat")
    logger.info("===== 心跳开始 =====")
    start_time = time.time()

    alerts = []
    all_ok = True

    # 1. 检查 daily.md
    logger.info("[1/7] 检查 daily.md")
    from tools.checker import check_daily
    daily_result = check_daily()
    if daily_result.get("error"):
        alerts.append(f"daily: {daily_result['error']}")

    # 2. 检查 todo.md（含超期告警）
    logger.info("[2/7] 检查 todo.md")
    from tools.checker import check_todo
    todo_result = check_todo()
    if todo_result.get("error"):
        alerts.append(f"todo: {todo_result['error']}")

    # 超期告警
    if todo_result.get("overdue"):
        all_ok = False
        for od in todo_result["overdue"]:
            alerts.append(f"TODO超期: {od['text']} (due:{od['due']})")
        from tools.mail import send_alert
        overdue_texts = "\n".join(
            f"  - {od['text']} (due:{od['due']})" for od in todo_result["overdue"]
        )
        send_alert("TODO 超期告警", f"以下任务已超期:\n{overdue_texts}")

    # 3. 检查 ongoing.json
    logger.info("[3/7] 检查 ongoing.json")
    from tools.checker import check_ongoing
    ongoing_result = check_ongoing()
    if ongoing_result.get("error"):
        alerts.append(f"ongoing: {ongoing_result['error']}")

    # 4. 智能超时分析
    logger.info("[4/7] 智能超时分析")
    from tools.task_analyzer import analyze_all
    analysis = analyze_all()
    if analysis["stuck"]:
        all_ok = False
        for s in analysis["stuck"]:
            alerts.append(f"任务卡死: [{s['task_id']}] {s['title']}")
    for action in analysis.get("actions_taken", []):
        logger.info("  动作: %s", action)

    # 5. 检查邮件
    logger.info("[5/7] 检查邮件")
    from tools.mail import check_mail
    mail_result = check_mail()
    if mail_result.get("error"):
        alerts.append(f"mail: {mail_result['error']}")
        # 邮件失败不算致命错误，降级继续

    # 6. 计算健康度
    logger.info("[6/7] 计算健康度")
    from tools.health_score import calculate_score, record_score
    # git_result 稍后获取，先传 None
    score = calculate_score(daily_result, todo_result, ongoing_result, mail_result, None)

    health_info = record_score(score)
    logger.info("  健康度: %d 分 (streak:%d)", score, health_info["streak"])

    # 健康度告警
    if health_info["alert_needed"]:
        all_ok = False
        alerts.append(
            f"健康度告警: 连续 {health_info['consecutive_low']} 次低于阈值"
        )
        from tools.mail import send_alert
        send_alert(
            "健康度持续低分",
            f"连续 {health_info['consecutive_low']} 次健康度低于 60 分\n"
            f"当前分数: {score}",
        )

    # 7. 更新 MASTER.md
    logger.info("[7/7] 更新 MASTER.md")
    from tools.renderer import render_master, write_master
    master_content = render_master(
        daily_result, todo_result, ongoing_result,
        mail_result, health_info, alerts,
    )
    write_master(master_content)

    # 8. 清理已完成 todo
    from tools.checker import clean_done_todos
    cleaned = clean_done_todos()
    if cleaned:
        logger.info("清理了 %d 条已完成 todo", cleaned)

    # 9. git 同步
    logger.info("[+] Git 同步")
    from tools.git_ops import sync
    git_result = sync()
    if git_result.get("error"):
        alerts.append(f"git: {git_result['error']}")

    # 最终状态
    elapsed = time.time() - start_time
    if all_ok and not alerts:
        logger.info("===== HEARTBEAT_OK (%.1fs) =====", elapsed)
        return True
    else:
        logger.warning(
            "===== 心跳完成（有告警: %d 条, %.1fs） =====",
            len(alerts), elapsed,
        )
        for a in alerts:
            logger.warning("  告警: %s", a)
        return False


def cmd_reset():
    """执行每日重置 + 日报"""
    logger = logging.getLogger("heartbeat.reset")
    logger.info("===== 每日重置开始 =====")

    from tools.daily_reset import reset_daily
    result = reset_daily()

    if result.get("error"):
        logger.error("每日重置异常: %s", result["error"])
    else:
        logger.info(
            "每日重置完成: 日报=%s, daily重置=%s, 清理=%d",
            "已发送" if result["report_sent"] else "未发送",
            "成功" if result["daily_reset"] else "失败",
            result["cleanup_count"],
        )

    # 重置后执行一次心跳
    cmd_beat()


def cmd_weekly():
    """生成并发送周报"""
    logger = logging.getLogger("heartbeat.weekly")
    logger.info("===== 周报生成 =====")

    from tools.weekly_report import send_weekly_report
    sent = send_weekly_report()

    if sent:
        logger.info("周报发送成功")
    else:
        logger.error("周报发送失败")


def cmd_status():
    """输出当前状态摘要"""
    from tools.health_score import get_stats
    from tools.checker import check_daily, check_todo, check_ongoing

    stats = get_stats()
    daily = check_daily()
    todo = check_todo()
    ongoing = check_ongoing()

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    print(f"\n📊 EVA Heartbeat Status | {now}")
    print("=" * 40)
    print(f"  健康度: {stats['current']} (avg:{stats['average']})")
    print(f"  连续OK: {stats['streak']} | 总心跳: {stats['total_beats']}")
    print(f"  Daily: {daily['done']}/{daily['total']}")
    print(f"  Todo: {todo['done']}/{todo['total']} (超期:{len(todo.get('overdue', []))})")
    print(f"  Ongoing: {ongoing['total']} (状态:{ongoing['by_status']})")
    print()


def main():
    """主入口"""
    setup_logging()
    logger = logging.getLogger("heartbeat")

    # 解析命令
    cmd = sys.argv[1] if len(sys.argv) > 1 else "beat"
    cmd = cmd.lower().strip()

    if cmd == "status":
        # status 不需要锁
        cmd_status()
        return

    # 获取文件锁
    lock_fd = acquire_lock()
    if not lock_fd:
        logger.error("无法获取锁，可能有另一个实例在运行")
        sys.exit(1)

    try:
        if cmd == "beat":
            ok = cmd_beat()
            sys.exit(0 if ok else 1)
        elif cmd == "reset":
            cmd_reset()
        elif cmd == "weekly":
            cmd_weekly()
        else:
            print(f"未知命令: {cmd}")
            print("可用命令: beat, reset, weekly, status")
            sys.exit(2)
    except Exception as e:
        logger.exception("执行异常: %s", e)
        # 单步失败不阻断——尝试发送告警
        try:
            from tools.mail import send_alert
            send_alert("心跳异常", f"命令 {cmd} 执行异常:\n{e}")
        except Exception:
            pass
        sys.exit(1)
    finally:
        release_lock(lock_fd)


if __name__ == "__main__":
    main()
```

### tools/mail.py

```python
#!/usr/bin/env python3
"""
邮件收发模块：IMAP 读取 + SMTP 发送

凭证来源：config/.env（EMAIL_SENDER / EMAIL_APP_PASSWORD / EMAIL_RECIPIENTS）
行为开关：config/settings.yaml → email.enabled（false 时所有邮件功能跳过）
"""

import smtplib
import imaplib
import email
import email.utils
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import decode_header
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

logger = logging.getLogger("heartbeat.mail")

# 未配置时的占位返回值
_MAIL_DISABLED = {
    "unread_count": 0, "flagged_count": 0, "flagged_from": [],
    "high_priority": [], "last_check": "--:--", "error": None, "disabled": True
}


def _load_config() -> dict:
    import yaml
    p = Path(__file__).parent.parent / "config" / "settings.yaml"
    with open(p, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _is_email_enabled() -> bool:
    """检查 settings.yaml 中 email.enabled 开关"""
    try:
        return _load_config().get("email", {}).get("enabled", True)
    except Exception:
        return False


def _load_credentials() -> tuple[str, str, list[str]]:
    """
    从 config/.env 读取邮件凭证。

    返回: (sender, app_password, recipients_list)
    若 .env 不存在或未配置，抛出 RuntimeError 并给出引导说明。
    """
    from dotenv import dotenv_values
    env_path = Path(__file__).parent.parent / "config" / ".env"

    if not env_path.exists():
        raise RuntimeError(
            "邮件功能未配置。\n"
            "请按以下步骤配置：\n"
            "  1. cp config/.env.example config/.env\n"
            "  2. 编辑 config/.env，填入 EMAIL_SENDER / EMAIL_APP_PASSWORD / EMAIL_RECIPIENTS\n"
            "  3. 获取 Gmail App Password：https://myaccount.google.com/apppasswords"
        )

    values = dotenv_values(env_path)
    sender   = values.get("EMAIL_SENDER", "").strip()
    password = values.get("EMAIL_APP_PASSWORD", "").strip()
    raw_rcpt = values.get("EMAIL_RECIPIENTS", "").strip()

    missing = []
    if not sender:   missing.append("EMAIL_SENDER")
    if not password or password == "xxxx xxxx xxxx xxxx": missing.append("EMAIL_APP_PASSWORD")
    if not raw_rcpt: missing.append("EMAIL_RECIPIENTS")

    if missing:
        raise RuntimeError(
            f"config/.env 中以下字段未填写：{', '.join(missing)}\n"
            "请参考 config/.env.example 完成配置。"
        )

    recipients = [r.strip() for r in raw_rcpt.split(",") if r.strip()]
    return sender, password, recipients


def _decode_str(value: str) -> str:
    if not value:
        return ""
    parts = decode_header(value)
    result = []
    for part, charset in parts:
        if isinstance(part, bytes):
            result.append(part.decode(charset or "utf-8", errors="replace"))
        else:
            result.append(part)
    return "".join(result)


# ──────────────────────────────────────────────────────────────────────────────
# 公开接口
# ──────────────────────────────────────────────────────────────────────────────

def check_mail(since_hours: int = 1) -> dict:
    """
    检查邮箱未读/标记/高优先级邮件。

    若邮件功能未启用或未配置，静默返回空结果（不报错）。
    """
    if not _is_email_enabled():
        logger.debug("邮件功能已禁用（settings.yaml email.enabled=false）")
        return {**_MAIL_DISABLED, "disabled": True}

    result = {
        "unread_count": 0, "flagged_count": 0, "flagged_from": [],
        "high_priority": [], "last_check": datetime.now().strftime("%H:%M"),
        "error": None, "disabled": False
    }

    try:
        sender, password, _ = _load_credentials()
    except RuntimeError as e:
        result["error"] = str(e)
        logger.warning("邮件未配置，跳过邮件检查。\n%s", e)
        return result

    config = _load_config()
    email_cfg = config.get("email", {})
    conn = None

    try:
        conn = imaplib.IMAP4_SSL(
            email_cfg.get("imap_host", "imap.gmail.com"),
            email_cfg.get("imap_port", 993)
        )
        conn.login(sender, password)
        conn.select("INBOX", readonly=True)

        # 未读数量
        _, data = conn.search(None, "UNSEEN")
        if data[0]:
            result["unread_count"] = len(data[0].split())

        # 标记邮件
        since_date = (datetime.now() - timedelta(hours=since_hours)).strftime("%d-%b-%Y")
        _, data = conn.search(None, f"FLAGGED SINCE {since_date}")
        if data[0]:
            flagged_ids = data[0].split()
            result["flagged_count"] = len(flagged_ids)
            for mid in flagged_ids[-5:]:
                _, msg_data = conn.fetch(mid, "(RFC822.HEADER)")
                if msg_data and msg_data[0]:
                    msg = email.message_from_bytes(msg_data[0][1])
                    result["flagged_from"].append(_decode_str(msg.get("From", "")))

        # 高优先级发件人
        hp_senders = email_cfg.get("high_priority_senders", [])
        for keyword in hp_senders:
            _, data = conn.search(None, f'FROM "{keyword}" SINCE {since_date}')
            if data[0]:
                for mid in data[0].split()[-3:]:
                    _, msg_data = conn.fetch(mid, "(RFC822.HEADER)")
                    if msg_data and msg_data[0]:
                        msg = email.message_from_bytes(msg_data[0][1])
                        result["high_priority"].append({
                            "from":    _decode_str(msg.get("From", "")),
                            "subject": _decode_str(msg.get("Subject", "")),
                            "date":    msg.get("Date", ""),
                        })

        logger.info("邮件检查完成: 未读=%d, 标记=%d", result["unread_count"], result["flagged_count"])

    except Exception as e:
        result["error"] = f"IMAP 连接失败: {e}"
        logger.error("邮件检查异常: %s", e)
    finally:
        if conn:
            try: conn.logout()
            except Exception: pass

    return result


def send_mail(
    subject: str,
    body: str,
    recipients: Optional[list] = None,
    html: bool = False,
) -> bool:
    """
    发送邮件。

    若邮件功能未启用或未配置，静默返回 False（不报错、不阻断心跳）。
    """
    if not _is_email_enabled():
        logger.debug("邮件功能已禁用，跳过发送：%s", subject)
        return False

    try:
        sender, password, default_recipients = _load_credentials()
    except RuntimeError as e:
        logger.warning("邮件未配置，跳过发送「%s」。\n%s", subject, e)
        return False

    to_list = recipients if recipients is not None else default_recipients
    config  = _load_config()
    email_cfg = config.get("email", {})

    try:
        msg = MIMEMultipart("alternative")
        msg["From"]    = sender
        msg["To"]      = ", ".join(to_list)
        msg["Subject"] = subject
        msg["Date"]    = email.utils.formatdate(localtime=True)
        msg.attach(MIMEText(body, "html" if html else "plain", "utf-8"))

        with smtplib.SMTP(
            email_cfg.get("smtp_host", "smtp.gmail.com"),
            email_cfg.get("smtp_port", 587)
        ) as server:
            server.starttls()
            server.login(sender, password)
            server.send_message(msg)

        logger.info("邮件发送成功: %s -> %s", subject, to_list)
        return True

    except Exception as e:
        logger.error("邮件发送失败: %s", e)
        return False


def send_alert(title: str, details: str) -> bool:
    """发送告警邮件"""
    body = (
        f"⚠️ 心跳告警\n{'='*40}\n"
        f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"告警: {title}\n{'='*40}\n\n{details}\n"
    )
    return send_mail(f"[ALERT] EVA Heartbeat: {title}", body)
```

### tools/renderer.py

```python
#!/usr/bin/env python3
"""MASTER.md 渲染模块：将各项检查结果渲染为 token 极简格式"""

import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger("heartbeat.renderer")

WORKSPACE = Path(__file__).parent.parent / "workspace"


def render_master(
    daily_result: dict,
    todo_result: dict,
    ongoing_result: dict,
    mail_result: dict,
    health_info: dict,
    alerts: list = None,
) -> str:
    """
    渲染 MASTER.md 内容

    参数:
        daily_result: checker.check_daily() 的结果
        todo_result: checker.check_todo() 的结果
        ongoing_result: checker.check_ongoing() 的结果
        mail_result: mail.check_mail() 的结果
        health_info: health_score.record_score() 的结果
        alerts: 告警信息列表

    返回:
        MASTER.md 的完整内容
    """
    now = datetime.now()
    lines = []

    # 标题
    lines.append(f"# EVA MASTER | {now.strftime('%Y-%m-%d %H:%M')}")
    lines.append("")

    # SYS 段
    beat_count = health_info.get("beat_count", 0)
    beat_ok = health_info.get("beat_ok_count", 0)
    streak = health_info.get("streak", 0)
    score = health_info.get("score", 0)
    last = now.strftime("%H:%M")
    lines.append("## SYS")
    lines.append(f"beat:{beat_ok}/{beat_count}ok | streak:{streak} | score:{score} | last:{last}")
    lines.append("")

    # DAILY 段
    d_done = daily_result.get("done", 0)
    d_total = daily_result.get("total", 0)
    lines.append(f"## DAILY [{d_done}/{d_total}]")
    if daily_result.get("error"):
        lines.append(f"（{daily_result['error']}）")
    else:
        for item in daily_result.get("items", []):
            mark = "x" if item["done"] else " "
            lines.append(f"- [{mark}] {item['text']}")
    lines.append("")

    # TODO 段
    t_done = todo_result.get("done", 0)
    t_total = todo_result.get("total", 0)
    lines.append(f"## TODO [{t_done}/{t_total}]")
    if todo_result.get("error"):
        lines.append(f"（{todo_result['error']}）")
    else:
        for item in todo_result.get("items", []):
            mark = "x" if item["done"] else " "
            lines.append(f"- [{mark}] {item['text']}")
        if todo_result.get("overdue"):
            lines.append("")
            lines.append("**超期:**")
            for od in todo_result["overdue"]:
                lines.append(f"- ⏰ {od['text']} (due:{od['due']})")
    lines.append("")

    # ONGOING 段
    lines.append("## ONGOING")
    if ongoing_result.get("error"):
        lines.append(f"（{ongoing_result['error']}）")
    else:
        tasks = ongoing_result.get("tasks", [])
        if tasks:
            lines.append("|id|task|st|prio|prog|eta|")
            lines.append("|--|--|--|--|--|--|")
            for t in tasks:
                tid = t.get("id", "?")
                title = t.get("title", "?")
                st = t.get("status", "?")
                prio = t.get("priority", "—")
                prog = t.get("progress", "—")
                if isinstance(prog, (int, float)) and prog > 0:
                    prog = f"{prog}%"
                else:
                    prog = "—"
                eta = t.get("eta", "—")
                lines.append(f"|{tid}|{title}|{st}|{prio}|{prog}|{eta}|")
        else:
            lines.append("（无活跃任务）")
    lines.append("")

    # MAIL 段
    lines.append("## MAIL")
    if mail_result.get("error"):
        lines.append(f"error:{mail_result['error']}")
    else:
        unread = mail_result.get("unread_count", 0)
        flagged = mail_result.get("flagged_count", 0)
        flagged_from = mail_result.get("flagged_from", [])
        last_check = mail_result.get("last_check", "—")

        flag_detail = ""
        if flagged > 0 and flagged_from:
            # 提取发件人关键词
            senders = []
            for f in flagged_from[:3]:
                # 取邮件地址中 @ 前面的部分
                if "<" in f:
                    addr = f.split("<")[1].rstrip(">")
                else:
                    addr = f
                name = addr.split("@")[0] if "@" in addr else addr
                senders.append(name)
            flag_detail = f"({','.join(senders)})"

        lines.append(f"unread:{unread} flag:{flagged}{flag_detail} last:{last_check}")
    lines.append("")

    # ALERTS 段
    lines.append("## ALERTS")
    if alerts:
        for alert in alerts:
            lines.append(f"- {alert}")
    else:
        lines.append("（无）")
    lines.append("")

    return "\n".join(lines)


def write_master(content: str):
    """原子写入 MASTER.md"""
    path = WORKSPACE / "MASTER.md"
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(content, encoding="utf-8")
    tmp_path.rename(path)
    logger.info("MASTER.md 已更新")
```

### tools/task_analyzer.py

```python
#!/usr/bin/env python3
"""智能超时/卡死分析模块"""

import json
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

logger = logging.getLogger("heartbeat.analyzer")

WORKSPACE = Path(__file__).parent.parent / "workspace"


def _load_config() -> dict:
    """加载超时分析配置"""
    import yaml
    config_path = Path(__file__).parent.parent / "config" / "settings.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    return cfg.get("timeout", {})


def _load_ongoing() -> list:
    """加载 ongoing.json"""
    path = WORKSPACE / "ongoing.json"
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else data.get("tasks", [])
    except (json.JSONDecodeError, Exception) as e:
        logger.error("加载 ongoing.json 失败: %s", e)
        return []


def _save_ongoing(tasks: list):
    """保存 ongoing.json（原子写入）"""
    path = WORKSPACE / "ongoing.json"
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    tmp_path.rename(path)


def _get_recent_history(task: dict, n: int = 3) -> list:
    """获取任务最近 N 条历史记录"""
    history = task.get("history", [])
    return history[-n:] if history else []


def _calc_progress_delta(history: list) -> float:
    """计算历史记录中 progress 的变化量"""
    if len(history) < 2:
        return 0.0
    progresses = [h.get("progress", 0) for h in history]
    return progresses[-1] - progresses[0]


def _context_changed(history: list) -> bool:
    """检查历史记录中 context 是否有变化"""
    if len(history) < 2:
        return False
    contexts = [h.get("context", "") for h in history]
    return len(set(contexts)) > 1


def analyze_task(task: dict, config: Optional[dict] = None) -> dict:
    """
    分析单个任务是否卡死

    返回:
        {
            "task_id": str,
            "title": str,
            "status": str,          # "normal" | "slow" | "stuck"
            "reason": str,
            "action": str,          # "none" | "log" | "alert"
            "details": str
        }
    """
    if config is None:
        config = _load_config()

    task_id = task.get("id", "?")
    title = task.get("title", "未命名")
    result = {
        "task_id": task_id,
        "title": title,
        "status": "normal",
        "reason": "",
        "action": "none",
        "details": "",
    }

    # 只分析 WIP 和 WAIT 状态的任务
    task_status = task.get("status", "IDLE")
    if task_status not in ("WIP", "WAIT"):
        return result

    now = datetime.now()
    stale_beats = config.get("stale_beats", 3)
    progress_threshold = config.get("progress_threshold", 5)
    eta_grace_hours = config.get("eta_grace_hours", 2)

    # 获取最近历史
    history = _get_recent_history(task, stale_beats)
    progress_delta = _calc_progress_delta(history)
    context_changed = _context_changed(history)

    # 检查是否超过 eta
    eta_overdue = False
    eta = task.get("eta", "")
    if eta and eta != "持续":
        try:
            if len(eta) <= 5:
                eta_date = datetime.strptime(eta, "%m-%d").replace(year=now.year)
            else:
                eta_date = datetime.strptime(eta, "%Y-%m-%d")
            grace = timedelta(hours=eta_grace_hours)
            if now > eta_date + grace:
                eta_overdue = True
        except ValueError:
            pass

    # 检查心跳无进展
    beats_stale = (
        len(history) >= stale_beats
        and abs(progress_delta) < progress_threshold
        and not context_changed
    )

    # 判断逻辑
    if beats_stale and eta_overdue:
        # 完全卡死：超期且无进展
        result["status"] = "stuck"
        result["reason"] = f"超过 ETA 且连续 {stale_beats} 个心跳无进展"
        result["action"] = "alert"
        result["details"] = (
            f"任务 [{task_id}] {title} 疑似卡死\n"
            f"  状态: {task_status}\n"
            f"  ETA: {eta}（已超期）\n"
            f"  最近进度变化: {progress_delta:.1f}%\n"
            f"  context 变化: {'有' if context_changed else '无'}\n"
        )
    elif beats_stale:
        # 无进展但未超期
        result["status"] = "stuck"
        result["reason"] = f"连续 {stale_beats} 个心跳无进展（无 context 变化）"
        result["action"] = "alert"
        result["details"] = (
            f"任务 [{task_id}] {title} 疑似停滞\n"
            f"  最近进度变化: {progress_delta:.1f}%\n"
        )
    elif eta_overdue and progress_delta > 0:
        # 超期但有进展——正常推进只是慢
        result["status"] = "slow"
        result["reason"] = "超过 ETA 但仍有进展"
        result["action"] = "log"
        result["details"] = (
            f"任务 [{task_id}] {title} 进展缓慢\n"
            f"  进度变化: +{progress_delta:.1f}%\n"
        )
    elif eta_overdue:
        # 超期且历史记录不足以判断
        result["status"] = "slow"
        result["reason"] = "超过 ETA，历史记录不足"
        result["action"] = "log"
        result["details"] = f"任务 [{task_id}] {title} 超过 ETA，待观察"

    return result


def analyze_all() -> dict:
    """
    分析所有 ongoing 任务

    返回:
        {
            "total_analyzed": int,
            "stuck": [dict],        # 卡死的任务分析结果
            "slow": [dict],         # 缓慢的任务分析结果
            "normal": int,          # 正常任务数
            "actions_taken": [str], # 执行的动作描述
        }
    """
    config = _load_config()
    tasks = _load_ongoing()

    result = {
        "total_analyzed": 0,
        "stuck": [],
        "slow": [],
        "normal": 0,
        "actions_taken": [],
    }

    for task in tasks:
        if task.get("status") not in ("WIP", "WAIT"):
            continue

        result["total_analyzed"] += 1
        analysis = analyze_task(task, config)

        if analysis["status"] == "stuck":
            result["stuck"].append(analysis)
        elif analysis["status"] == "slow":
            result["slow"].append(analysis)
        else:
            result["normal"] += 1

    # 对卡死任务执行动作
    for stuck in result["stuck"]:
        task_id = stuck["task_id"]

        # 在 ongoing.json 中标记 BLOCK
        for task in tasks:
            if str(task.get("id")) == str(task_id) and task.get("status") != "BLOCK":
                task["status"] = "BLOCK"
                task["blocked_by"] = stuck["reason"]
                task.setdefault("history", []).append({
                    "time": datetime.now().isoformat(),
                    "event": "auto_blocked",
                    "reason": stuck["reason"],
                    "progress": task.get("progress", 0),
                    "context": task.get("context", ""),
                })
                result["actions_taken"].append(f"任务 {task_id} 标记为 BLOCK")

        # 发送告警邮件
        from tools.mail import send_alert
        sent = send_alert(
            f"任务卡死: {stuck['title']}",
            stuck["details"],
        )
        if sent:
            result["actions_taken"].append(f"任务 {task_id} 告警邮件已发送")
        else:
            result["actions_taken"].append(f"任务 {task_id} 告警邮件发送失败")

    # 保存更新后的 ongoing.json
    if result["stuck"]:
        _save_ongoing(tasks)

    logger.info(
        "任务分析完成: 分析=%d, 卡死=%d, 缓慢=%d",
        result["total_analyzed"], len(result["stuck"]), len(result["slow"]),
    )
    return result


def record_beat(task_id: str, progress: int = None, context: str = None):
    """
    为指定任务记录一次心跳历史

    参数:
        task_id: 任务 ID
        progress: 当前进度（0-100）
        context: 当前上下文描述
    """
    tasks = _load_ongoing()
    for task in tasks:
        if str(task.get("id")) == str(task_id):
            entry = {
                "time": datetime.now().isoformat(),
                "event": "heartbeat",
                "progress": progress if progress is not None else task.get("progress", 0),
                "context": context if context is not None else task.get("context", ""),
            }
            task.setdefault("history", []).append(entry)
            task["updated"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            if progress is not None:
                task["progress"] = progress
            if context is not None:
                task["context"] = context
            break

    _save_ongoing(tasks)
```

### tools/weekly_report.py

```python
#!/usr/bin/env python3
"""周报生成模块：每周日 23:59 汇总"""

import json
import logging
from datetime import datetime, timedelta
from pathlib import Path

logger = logging.getLogger("heartbeat.weekly")

WORKSPACE = Path(__file__).parent.parent / "workspace"


def _load_state() -> dict:
    """加载状态文件"""
    state_path = WORKSPACE / "state.json"
    if not state_path.exists():
        return {}
    try:
        return json.loads(state_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, Exception):
        return {}


def generate_weekly_report() -> dict:
    """
    生成周报数据

    返回:
        {
            "period": str,
            "health_trend": {"avg": float, "min": int, "max": int, "total_beats": int},
            "task_summary": {"completed": int, "blocked": int, "active": int},
            "highlights": [str],
            "concerns": [str],
        }
    """
    now = datetime.now()
    week_start = now - timedelta(days=7)

    report = {
        "period": f"{week_start.strftime('%m-%d')} ~ {now.strftime('%m-%d')}",
        "health_trend": {"avg": 0, "min": 0, "max": 0, "total_beats": 0},
        "task_summary": {"completed": 0, "blocked": 0, "active": 0},
        "highlights": [],
        "concerns": [],
    }

    # 健康度趋势
    state = _load_state()
    week_scores = []
    week_start_str = week_start.strftime("%Y-%m-%d")
    for h in state.get("health_history", []):
        t = h.get("time", "")
        if t >= week_start_str:
            week_scores.append(h["score"])

    if week_scores:
        report["health_trend"] = {
            "avg": round(sum(week_scores) / len(week_scores), 1),
            "min": min(week_scores),
            "max": max(week_scores),
            "total_beats": len(week_scores),
        }

        # 趋势分析
        mid = len(week_scores) // 2
        first_half_avg = sum(week_scores[:mid]) / max(1, mid)
        second_half_avg = sum(week_scores[mid:]) / max(1, len(week_scores) - mid)

        if second_half_avg > first_half_avg + 5:
            report["highlights"].append("健康度呈上升趋势 📈")
        elif second_half_avg < first_half_avg - 5:
            report["concerns"].append("健康度呈下降趋势 📉")
        else:
            report["highlights"].append("健康度保持稳定 📊")

    # 任务统计
    ongoing_path = WORKSPACE / "ongoing.json"
    if ongoing_path.exists():
        try:
            data = json.loads(ongoing_path.read_text(encoding="utf-8"))
            tasks = data if isinstance(data, list) else data.get("tasks", [])
            for task in tasks:
                st = task.get("status", "")
                if st == "DONE":
                    report["task_summary"]["completed"] += 1
                elif st == "BLOCK":
                    report["task_summary"]["blocked"] += 1
                    report["concerns"].append(f"任务阻塞: {task.get('title', '?')}")
                elif st in ("WIP", "WAIT"):
                    report["task_summary"]["active"] += 1
        except (json.JSONDecodeError, Exception):
            pass

    # 连续 streak
    streak = state.get("streak", 0)
    if streak >= 20:
        report["highlights"].append(f"连续健康心跳: {streak} 次 🔥")
    elif streak >= 10:
        report["highlights"].append(f"连续健康心跳: {streak} 次 ✅")

    return report


def format_weekly_report(report: dict) -> str:
    """将周报数据格式化为邮件文本"""
    lines = []
    lines.append(f"📊 EVA 周报 | {report['period']}")
    lines.append("=" * 40)
    lines.append("")

    # 健康度趋势
    h = report["health_trend"]
    lines.append("## 健康度趋势")
    lines.append(f"  平均分: {h['avg']}")
    lines.append(f"  分数范围: {h['min']} - {h['max']}")
    lines.append(f"  心跳总次数: {h['total_beats']}")
    lines.append("")

    # 任务统计
    t = report["task_summary"]
    lines.append("## 任务统计")
    lines.append(f"  已完成: {t['completed']}")
    lines.append(f"  进行中: {t['active']}")
    lines.append(f"  阻塞中: {t['blocked']}")
    lines.append("")

    # 亮点
    if report["highlights"]:
        lines.append("## 亮点")
        for item in report["highlights"]:
            lines.append(f"  ✨ {item}")
        lines.append("")

    # 关注点
    if report["concerns"]:
        lines.append("## 需关注")
        for item in report["concerns"]:
            lines.append(f"  ⚠️ {item}")
        lines.append("")

    lines.append("---")
    lines.append("Generated by EVA Heartbeat Manager")

    return "\n".join(lines)


def send_weekly_report() -> bool:
    """生成并发送周报"""
    report = generate_weekly_report()
    body = format_weekly_report(report)

    from tools.mail import send_mail
    subject = f"[EVA周报] {report['period']} | avg:{report['health_trend']['avg']}"

    sent = send_mail(subject, body)
    if sent:
        logger.info("周报发送成功")
    else:
        logger.error("周报发送失败")
    return sent
```

### workspace/ongoing.json

```json
[
  {
    "id": "01",
    "title": "每日新闻汇总",
    "status": "WIP",
    "priority": "P0",
    "created": "2026-02-25",
    "updated": "2026-02-25 00:00",
    "eta": "持续",
    "progress": 0,
    "context": "初始化",
    "blocked_by": null,
    "tags": ["daily", "news"],
    "history": []
  },
  {
    "id": "02",
    "title": "飞行简报系统",
    "status": "WAIT",
    "priority": "P1",
    "created": "2026-02-25",
    "updated": "2026-02-25 00:00",
    "eta": "02-28",
    "progress": 0,
    "context": "等待需求确认",
    "blocked_by": null,
    "tags": ["project"],
    "history": []
  }
]
```

### workspace/state.json

```json
{
  "beat_count": 3,
  "beat_ok_count": 0,
  "streak": 0,
  "health_history": [
    {
      "time": "2026-02-25 16:27",
      "score": 45
    },
    {
      "time": "2026-02-25 16:28",
      "score": 55
    },
    {
      "time": "2026-02-25 16:29",
      "score": 55
    }
  ],
  "last_beat": "2026-02-25 16:29"
}
```

