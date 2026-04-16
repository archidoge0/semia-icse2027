---
name: manus
description: Create and manage AI agent tasks via Manus API. Manus is an autonomous AI agent that can browse the web, use tools, and deliver complete work products.
homepage: https://manus.im
metadata: {"clawdbot":{"emoji":"🤖","requires":{"env":["MANUS_API_KEY"]},"primaryEnv":"MANUS_API_KEY"}}
---

# Manus AI Agent

Use the Manus API to create autonomous AI tasks. Manus can browse the web, use tools, and deliver complete results (reports, code, presentations, etc.).

## API Base

`https://api.manus.ai/v1`

## Authentication

Header: `API_KEY: <your-key>`

Set via:
- `MANUS_API_KEY` env var
- Or `skills.manus.apiKey` in clawdbot config

## Recommended Workflow

When using Manus for tasks that produce files (slides, reports, etc.):

1. **Create the task** with `createShareableLink: true`
2. **Poll for completion** using the task_id
3. **Extract output files** from the response and download them locally
4. **Deliver to user** via direct file attachment (don't rely on manus.im share links)

## Create a Task

```bash
curl -X POST "https://api.manus.ai/v1/tasks" \
  -H "API_KEY: $MANUS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Your task description here",
    "agentProfile": "manus-1.6",
    "taskMode": "agent",
    "createShareableLink": true
  }'
```

Response:
```json
{
  "task_id": "abc123",
  "task_title": "Task Title",
  "task_url": "https://manus.im/app/abc123"
}
```

## Agent Profiles

| Profile | Description | Use for |
|---------|-------------|---------|
| `manus-1.6` | Standard (default) | Most tasks |
| `manus-1.6-lite` | Faster, lighter | Quick/simple stuff |
| `manus-1.6-max` | Complex, thorough | Deep research/analysis |

**Default:** Always use `manus-1.6` unless user specifies otherwise.

## Task Modes

| Mode | Description |
|------|-------------|
| `chat` | Conversational mode |
| `adaptive` | Auto-selects best approach |
| `agent` | Full autonomous agent mode (recommended for file creation) |

## Get Task Status & Output

```bash
curl "https://api.manus.ai/v1/tasks/{task_id}" \
  -H "API_KEY: $MANUS_API_KEY"
```

Status values: `pending`, `running`, `completed`, `failed`

**Important:** When status is `completed`, check the `output` array for files:
- Look for `type: "output_file"` entries
- Download files from `fileUrl` directly
- Save locally and send to user as attachments

## Extracting Output Files

The task response includes output like:
```json
{
  "output": [
    {
      "content": [
        {
          "type": "output_file",
          "fileUrl": "https://private-us-east-1.manuscdn.com/...",
          "fileName": "presentation.pdf"
        }
      ]
    }
  ]
}
```

Download these files with curl and deliver directly to the user rather than relying on share URLs.

## List Tasks

```bash
curl "https://api.manus.ai/v1/tasks" \
  -H "API_KEY: $MANUS_API_KEY"
```

## Best Practices

1. **Always poll for completion** before telling user the task is done
2. **Download output files locally** instead of giving manus.im links (they can be unreliable)
3. **Use `agent` mode** for tasks that create files/documents
4. **Set reasonable expectations** — Manus tasks can take 2-10+ minutes for complex work

## Docs

- API Reference: https://open.manus.ai/docs
- Main Docs: https://manus.im/docs

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tallman2014",
  "slug": "manus-monitor",
  "displayName": "Manus Monitor",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770623642908,
    "commit": "https://github.com/openclaw/skills/commit/9fee17c46459638b21993e1daa3acd0e9b2c21dd"
  },
  "history": []
}
```

### scripts/manus-monitor-start.sh

```shell
#!/bin/bash
# 启动 Manus 任务监控
# 当有进行中任务时，自动创建 cron 每分钟轮询

SCRIPT_DIR="$(dirname "$0")"
MANUS_SCRIPT="$SCRIPT_DIR/manus-monitor.sh"

# 检查是否已有监控 cron
if openclaw cron list 2>/dev/null | grep -q "manus-task-monitor"; then
  echo "监控已存在，无需重复创建"
  exit 0
fi

# 创建 cron 任务
openclaw cron add << EOF
{
  "name": "manus-task-monitor",
  "schedule": {
    "kind": "every",
    "everyMs": 60000
  },
  "payload": {
    "kind": "agentTurn",
    "message": "执行 $MANUS_SCRIPT 脚本检查 Manus 任务状态。如果有进行中任务，记录日志；如果状态变化，发送通知到 Telegram。然后检查进行中任务数量，如果为 0，删除此 cron 监控任务。"
  },
  "sessionTarget": "isolated",
  "delivery": {
    "mode": "none"
  },
  "enabled": true
}
EOF

echo "Manus 任务监控已启动"
```

### scripts/manus-monitor-stop.sh

```shell
#!/bin/bash
# 停止 Manus 任务监控

# 查找并删除监控 cron
jobs=$(openclaw cron list 2>/dev/null)

echo "$jobs" | jq -r '.[] | select(.name == "manus-task-monitor") | .id' | while read job_id; do
  if [ -n "$job_id" ]; then
    openclaw cron remove "$job_id"
    echo "已删除监控任务: $job_id"
  fi
done

if [ $(echo "$jobs" | jq -r '.[] | select(.name == "manus-task-monitor") | .id' | wc -l) -eq 0 ]; then
  echo "没有找到Manus监控任务"
fi
```

### scripts/manus-monitor.sh

```shell
#!/bin/bash
# Manus Task Monitor
# 每分钟检查保存的任务状态，状态变化时通知用户

DATA_DIR="$(dirname "$0")/../data"
TASK_LIST="$DATA_DIR/task_list.txt"
STATUS_FILE="$DATA_DIR/task_status.json"

# 确保数据目录存在
mkdir -p "$DATA_DIR"

# 初始化状态文件
init_status_file() {
  if [ ! -f "$STATUS_FILE" ]; then
    echo "{}" > "$STATUS_FILE"
  fi
}

# 获取任务状态
get_task_status() {
  local task_id="$1"
  curl -s "https://api.manus.ai/v1/tasks/$task_id" \
    -H "API_KEY: $MANUS_API_KEY" | jq -r '.status // "unknown"'
}

# 发送通知到 Telegram
send_notification() {
  local task_id="$1"
  local old_status="$2"
  local new_status="$3"
  local title="$4"

  # 构建消息
  local message="Manus 任务状态更新 🎉

任务：${title:-未知}
状态：${old_status} → **${new_status}**
链接：https://manus.im/app/${task_id}"

  # 发送到 Telegram（通过 OpenClaw 消息工具）
  # 这里使用 curl 直接调用 Telegram Bot API
  local bot_token="${TELEGRAM_BOT_TOKEN:-}"
  local chat_id="${TELEGRAM_CHAT_ID:-}"

  if [ -n "$bot_token" ] && [ -n "$chat_id" ]; then
    curl -s -X POST "https://api.telegram.org/bot${bot_token}/sendMessage" \
      -d "chat_id=${chat_id}" \
      -d "text=${message}" \
      -d "parse_mode=Markdown" > /dev/null
  fi

  # 也输出到 stdout，让 cron 记录日志
  echo "通知已发送: $task_id $old_status -> $new_status"
}

# 主监控逻辑
monitor_tasks() {
  if [ ! -f "$TASK_LIST" ] || [ ! -s "$TASK_LIST" ]; then
    echo "没有保存的任务，退出"
    return 0
  fi

  init_status_file

  # 读取旧状态
  old_status_json=$(cat "$STATUS_FILE")

  running_count=0
  temp_file=$(mktemp)

  echo "=== 开始检查任务状态 ===" >> /tmp/manus-monitor.log
  date >> /tmp/manus-monitor.log

  while IFS='|' read -r task_id timestamp description status title; do
    if [ -z "$task_id" ]; then
      continue
    fi

    # 获取最新状态
    current_status=$(get_task_status "$task_id")

    # 检查状态是否变化
    old_status=$(echo "$old_status_json" | jq -r ".\"$task_id\" // \"unknown\"")

    if [ "$current_status" != "$old_status" ]; then
      # 状态变化，发送通知
      echo "状态变化: $task_id $old_status -> $current_status" >> /tmp/manus-monitor.log
      send_notification "$task_id" "$old_status" "$current_status" "${description:-$title}"

      # 更新状态
      old_status_json=$(echo "$old_status_json" | jq ".\"$task_id\" = \"$current_status\"")
    fi

    # 统计进行中任务
    if [ "$current_status" != "completed" ] && [ "$current_status" != "failed" ]; then
      running_count=$((running_count + 1))
    fi

  done < "$TASK_LIST"

  # 保存新状态
  echo "$old_status_json" > "$STATUS_FILE"

  echo "进行中任务数量: $running_count" >> /tmp/manus-monitor.log

  # 返回进行中任务数量
  echo "$running_count"
}

# 运行监控
monitor_tasks
```

### scripts/manus.sh

```shell
#!/bin/bash
# Manus API helper script
# Usage: manus.sh <action> [args]

API_BASE="https://api.manus.ai/v1"
DATA_DIR="$(dirname "$0")/../data"
TASK_LIST="$DATA_DIR/task_list.txt"

# Ensure data directory exists
mkdir -p "$DATA_DIR"

if [ -z "$MANUS_API_KEY" ]; then
  echo "Error: MANUS_API_KEY not set" >&2
  exit 1
fi

action="$1"
shift

case "$action" in
  create)
    # Create a task: manus.sh create "your prompt here" [profile]
    prompt="$1"
    profile="${2:-manus-1.6}"
    curl -s -X POST "$API_BASE/tasks" \
      -H "API_KEY: $MANUS_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"prompt\": $(echo "$prompt" | jq -Rs .), \"agentProfile\": \"$profile\", \"taskMode\": \"agent\", \"createShareableLink\": true}"
    ;;
  
  get)
    # Get task: manus.sh get <task_id>
    task_id="$1"
    curl -s "$API_BASE/tasks/$task_id" \
      -H "API_KEY: $MANUS_API_KEY"
    ;;
  
  status)
    # Get task status only: manus.sh status <task_id>
    task_id="$1"
    curl -s "$API_BASE/tasks/$task_id" \
      -H "API_KEY: $MANUS_API_KEY" | jq -r '.status // "unknown"'
    ;;
  
  wait)
    # Wait for task completion: manus.sh wait <task_id> [timeout_seconds]
    task_id="$1"
    timeout="${2:-600}"
    elapsed=0
    interval=10
    
    while [ $elapsed -lt $timeout ]; do
      status=$(curl -s "$API_BASE/tasks/$task_id" -H "API_KEY: $MANUS_API_KEY" | jq -r '.status // "unknown"')
      
      if [ "$status" = "completed" ]; then
        echo "completed"
        exit 0
      elif [ "$status" = "failed" ]; then
        echo "failed"
        exit 1
      fi
      
      sleep $interval
      elapsed=$((elapsed + interval))
      echo "waiting... ($elapsed/$timeout sec, status: $status)" >&2
    done
    
    echo "timeout"
    exit 1
    ;;
  
  files)
    # List output files: manus.sh files <task_id>
    task_id="$1"
    curl -s "$API_BASE/tasks/$task_id" \
      -H "API_KEY: $MANUS_API_KEY" | jq -r '.output[]?.content[]? | select(.type == "output_file") | "\(.fileName)\t\(.fileUrl)"'
    ;;
  
  download)
    # Download output files: manus.sh download <task_id> [output_dir]
    task_id="$1"
    output_dir="${2:-.}"
    mkdir -p "$output_dir"
    
    curl -s "$API_BASE/tasks/$task_id" \
      -H "API_KEY: $MANUS_API_KEY" | jq -r '.output[]?.content[]? | select(.type == "output_file") | "\(.fileName)\t\(.fileUrl)"' | \
    while IFS=$'\t' read -r filename url; do
      if [ -n "$filename" ] && [ -n "$url" ]; then
        # Sanitize filename
        safe_name=$(echo "$filename" | tr -cd '[:alnum:]._-' | head -c 100)
        [ -z "$safe_name" ] && safe_name="output_file"
        echo "Downloading: $safe_name" >&2
        curl -sL "$url" -o "$output_dir/$safe_name"
        echo "$output_dir/$safe_name"
      fi
    done
    ;;
  
  list)
    # List tasks: manus.sh list
    curl -s "$API_BASE/tasks" \
      -H "API_KEY: $MANUS_API_KEY"
    ;;
  
  save)
    # Save a task_id to local list: manus.sh save <task_id> [description]
    task_id="$1"
    description="${2:-}"
    timestamp=$(date +%s)
    
    if [ -z "$task_id" ]; then
      echo "Error: task_id required" >&2
      exit 1
    fi
    
    # Check if already exists
    if grep -q "^$task_id|" "$TASK_LIST" 2>/dev/null; then
      echo "Task already saved: $task_id" >&2
      exit 0
    fi
    
    echo "$task_id|$timestamp|$description" >> "$TASK_LIST"
    echo "" >> "$TASK_LIST"  # Ensure newline at end
    echo "Saved: $task_id${description:+ - $description}"

    # 自动启动监控
    SCRIPT_DIR="$(dirname "$0")"
    if [ -f "$SCRIPT_DIR/manus-monitor-start.sh" ]; then
      "$SCRIPT_DIR/manus-monitor-start.sh" > /dev/null 2>&1
    fi
    ;;
  
  saved)
    # List saved tasks: manus.sh saved
    if [ ! -f "$TASK_LIST" ] || [ ! -s "$TASK_LIST" ]; then
      echo "No saved tasks found."
      exit 0
    fi
    
    echo "=== Saved Tasks ==="
    while IFS='|' read -r task_id timestamp description status title; do
      if [ -n "$task_id" ]; then
        date_str=$(date -d "@$timestamp" "+%Y-%m-%d %H:%M" 2>/dev/null || echo "$timestamp")
        echo "$task_id | $date_str | ${description:-$title} | $status"
      fi
    done < "$TASK_LIST"
    ;;
  
  status-all)
    # Get status for all saved tasks: manus.sh status-all
    if [ ! -f "$TASK_LIST" ] || [ ! -s "$TASK_LIST" ]; then
      echo "No saved tasks found."
      exit 0
    fi
    
    echo "=== Task Status ==="
    while IFS='|' read -r task_id timestamp description status title; do
      if [ -n "$task_id" ]; then
        echo "$task_id | $status | ${description:-$title}"
      fi
    done < "$TASK_LIST"
    ;;
  
  refresh)
    # Refresh and update status for all saved tasks: manus.sh refresh
    if [ ! -f "$TASK_LIST" ] || [ ! -s "$TASK_LIST" ]; then
      echo "No saved tasks found."
      exit 0
    fi
    
    echo "=== Task Status (Updated) ==="
    temp_file=$(mktemp)
    
    while IFS='|' read -r task_id timestamp description; do
      if [ -n "$task_id" ]; then
        response=$(curl -s "$API_BASE/tasks/$task_id" \
          -H "API_KEY: $MANUS_API_KEY")
        
        status=$(echo "$response" | jq -r '.status // "unknown"')
        title=$(echo "$response" | jq -r '.metadata.task_title // ""')
        # Truncate title to 50 chars
        title=$(echo "$title" | cut -c1-50)
        
        # Update status in temp file
        echo "$task_id|$timestamp|$description|$status|$title" >> "$temp_file"
        echo "" >> "$temp_file"  # Ensure newline at end
        
        echo "$task_id | $status | ${description:-$title}"
      fi
    done < "$TASK_LIST"
    
    # Replace original file with updated info
    mv "$temp_file" "$TASK_LIST"

    # 检查是否所有任务都完成了，如果完成则停止监控
    SCRIPT_DIR="$(dirname "$0")"
    running_count=$("$SCRIPT_DIR/manus.sh" running 2>/dev/null | grep -c "running/pending" || echo "0")
    if [ "$running_count" -eq 0 ] && [ -f "$SCRIPT_DIR/manus-monitor-stop.sh" ]; then
      "$SCRIPT_DIR/manus-monitor-stop.sh" > /dev/null 2>&1
      echo "(所有任务已完成，监控已停止)"
    fi
    ;;
  
  running)
    # List only running/pending tasks: manus.sh running
    if [ ! -f "$TASK_LIST" ] || [ ! -s "$TASK_LIST" ]; then
      echo "No saved tasks found."
      exit 0
    fi
    
    echo "=== Running/Pending Tasks ==="
    count=0
    
    while IFS='|' read -r task_id timestamp description status title; do
      if [ -n "$task_id" ] && [ "$status" != "completed" ] && [ "$status" != "failed" ]; then
        echo "$task_id | $status | ${description:-$title}"
        count=$((count + 1))
      fi
    done < "$TASK_LIST"
    
    if [ $count -eq 0 ]; then
      echo "No running or pending tasks."
    else
      echo ""
      echo "Total: $count running/pending task(s)."
    fi
    ;;
  
  delete)
    # Delete a saved task: manus.sh delete <task_id>
    task_id="$1"
    
    if [ -z "$task_id" ]; then
      echo "Error: task_id required" >&2
      exit 1
    fi
    
    if [ ! -f "$TASK_LIST" ]; then
      echo "No saved tasks found." >&2
      exit 1
    fi
    
    if grep -q "^$task_id|" "$TASK_LIST"; then
      grep -v "^$task_id|" "$TASK_LIST" > "$TASK_LIST.tmp" && mv "$TASK_LIST.tmp" "$TASK_LIST"
      echo "Deleted: $task_id"
    else
      echo "Task not found: $task_id" >&2
      exit 1
    fi
    ;;
  
  clear)
    # Clear all saved tasks: manus.sh clear
    if [ -f "$TASK_LIST" ]; then
      rm -f "$TASK_LIST"
      echo "All saved tasks cleared."
    else
      echo "No saved tasks to clear."
    fi
    ;;
  
  *)
    echo "Usage: manus.sh <command> [args]"
    echo ""
    echo "Commands:"
    echo "  create \"prompt\" [profile]  - Create a new task (default: manus-1.6)"
    echo "  get <task_id>              - Get full task details"
    echo "  status <task_id>          - Get task status (pending/running/completed/failed)"
    echo "  wait <task_id> [timeout]   - Wait for task completion (default: 600s)"
    echo "  files <task_id>            - List output files"
    echo "  download <task_id> [dir]   - Download all output files"
    echo "  list                       - List all tasks from API"
    echo "  save <task_id> [desc]      - Save a task_id to local list"
    echo "  saved                      - List saved tasks"
    echo "  status-all                 - Get status for all saved tasks"
    echo "  running                    - List only running/pending tasks"
    echo "  refresh                    - Refresh and update all task statuses"
    echo "  delete <task_id>          - Delete a saved task"
    echo "  clear                      - Clear all saved tasks"
    echo ""
    echo "Profiles: manus-1.6 (default), manus-1.6-lite, manus-1.6-max"
    exit 1
    ;;
esac
```

