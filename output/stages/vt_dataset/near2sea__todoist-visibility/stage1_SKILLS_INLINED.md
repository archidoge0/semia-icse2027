---
name: todoist-visibility
description: 基于 Todoist 的任务可见性管理。用于创建、更新和追踪任务状态（进行中🟡、等待中🟠、已完成🟢），并记录进度评论。当用户提到 Todoist 任务管理、任务状态追踪、或需要使用 Todoist API 时触发。
---

# Todoist 任务可见性 Skill

基于 Todoist API 的任务管理工具，提供清晰的任务状态可视化。

## 功能

- 创建任务并设置状态 section
- 更新任务状态
- 添加进度评论
- 查询项目和任务

## 状态映射

| 状态 | Section | Emoji |
|------|---------|-------|
| in_progress | 进行中 | 🟡 |
| waiting | 等待中 | 🟠 |
| done | 已完成 | 🟢 |

## 配置

使用前需要设置环境变量：

```bash
# Todoist API Token
export TODOIST_TOKEN="your-api-token"

# 项目 ID
export TODOIST_PROJECT_ID="your-project-id"

# Section IDs（需要在 Todoist 中创建对应的 section）
export SECTION_IN_PROGRESS="section-id-for-in-progress"
export SECTION_WAITING="section-id-for-waiting"
export SECTION_DONE="section-id-for-done"
```

## 脚本使用

### 1. todoist_api.sh - 通用 API 封装

```bash
# 获取所有项目
./scripts/todoist_api.sh GET projects

# 获取项目的 sections
./scripts/todoist_api.sh GET "sections?project_id=123"

# 获取项目的任务
./scripts/todoist_api.sh GET "tasks?project_id=123"

# 创建任务
./scripts/todoist_api.sh POST tasks '{"content": "新任务", "project_id": "123"}'
```

### 2. sync_task.sh - 任务同步

```bash
# 创建进行中的任务
./scripts/sync_task.sh create '{
  "content": "完成任务",
  "description": "任务详细描述",
  "status": "in_progress"
}'

# 更新任务状态为已完成
./scripts/sync_task.sh update '{"status": "done"}' 12345

# 更新任务状态为等待中
./scripts/sync_task.sh update '{"status": "waiting"}' 12345
```

### 3. add_comment.sh - 添加进度评论

```bash
# 添加进度日志
./scripts/add_comment.sh 12345 "已完成数据收集"

# 记录问题和进度
./scripts/add_comment.sh 12345 "遇到问题：API 超时，正在重试"
```

## 工作流程

对于复杂任务：

1. **创建任务** - 在"进行中"状态创建任务，描述中包含完整计划
2. **记录进度** - 每完成一个子步骤，调用 `add_comment.sh` 记录
3. **更新状态** - 根据需要移动任务到"等待中"或"已完成"

## 获取配置信息

### 获取 API Token

1. 访问 [Todoist Settings](https://todoist.com/app/settings/integrations/developer)
2. 复制 API Token

### 获取项目 ID

```bash
# 列出所有项目
./scripts/todoist_api.sh GET projects | jq '.[] | {id, name}'
```

### 创建 Sections 并获取 ID

在 Todoist 项目中创建三个 section：
- 🟡 In Progress
- 🟠 Waiting
- 🟢 Done

然后获取 section IDs：

```bash
# 列出项目的所有 sections
./scripts/todoist_api.sh GET "sections?project_id=YOUR_PROJECT_ID" | jq '.[] | {id, name}'
```

## 注意事项

- 所有脚本需要 `curl` 和 `jq` 工具
- 环境变量需要在会话中持久化保存
- API 有速率限制，避免频繁调用

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "near2sea",
  "slug": "todoist-visibility",
  "displayName": "Todoist 任务可见性管理",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771568542237,
    "commit": "https://github.com/openclaw/skills/commit/fb7eadb2197366984f2ce3b3e27c49296cb213ef"
  },
  "history": []
}
```

### scripts/add_comment.sh

```shell
#!/bin/bash
# add_comment.sh - 为 Todoist 任务添加进度评论
# 用法: ./add_comment.sh <task_id> <comment>

set -e

# 配置变量
TODOIST_TOKEN="${TODOIST_TOKEN:-}"

# 检查配置
if [[ -z "$TODOIST_TOKEN" ]]; then
    echo "错误: TODOIST_TOKEN 未设置"
    echo "请设置: export TODOIST_TOKEN='your-token'"
    exit 1
fi

# 参数检查
if [[ $# -lt 2 ]]; then
    echo "用法: $0 <task_id> <comment>"
    echo ""
    echo "示例:"
    echo "  $0 12345 '已完成数据收集'"
    echo "  $0 12345 '遇到问题：API 超时，正在重试'"
    exit 1
fi

TASK_ID="$1"
COMMENT="$2"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

API_BASE="https://api.todoist.com/rest/v2"

# 构建评论 JSON（包含时间戳）
COMMENT_JSON=$(cat <<EOF
{
  "task_id": "$TASK_ID",
  "content": "[$TIMESTAMP] $COMMENT"
}
EOF
)

# 发送请求
curl -s -X POST \
    -H "Authorization: Bearer ${TODOIST_TOKEN}" \
    -H "Content-Type: application/json" \
    -d "$COMMENT_JSON" \
    "${API_BASE}/comments"

echo ""
echo "✅ 评论已添加到任务 $TASK_ID"
```

### scripts/config.sh

```shell
# Todoist 可见性 Skill 配置模板
# 复制此文件为 ~/.todoist_config.sh 并填入实际值

# Todoist API Token
# 获取地址: https://todoist.com/app/settings/integrations/developer
export TODOIST_TOKEN="your-api-token-here"

# 项目 ID（在 Todoist URL 中可以看到，或通过 API 查询）
export TODOIST_PROJECT_ID="your-project-id-here"

# Section IDs（需要在 Todoist 项目中创建对应的 section）
# 🟡 In Progress
export SECTION_IN_PROGRESS="section-id-here"

# 🟠 Waiting
export SECTION_WAITING="section-id-here"

# 🟢 Done
export SECTION_DONE="section-id-here"

# 使用方法:
# 1. 复制此文件: cp config.template.sh ~/.todoist_config.sh
# 2. 编辑 ~/.todoist_config.sh 填入实际值
# 3. 在使用脚本前加载配置: source ~/.todoist_config.sh
```

### scripts/sync_task.sh

```shell
#!/bin/bash
# sync_task.sh - 创建或更新 Todoist 任务并设置 section
# 用法: ./sync_task.sh <action> <task_json> [task_id]
# action: create | update

set -e

# 配置变量（需要用户设置）
TODOIST_TOKEN="${TODOIST_TOKEN:-}"
PROJECT_ID="${TODOIST_PROJECT_ID:-}"
SECTION_IN_PROGRESS="${SECTION_IN_PROGRESS:-}"  # 进行中 section ID
SECTION_WAITING="${SECTION_WAITING:-}"          # 等待中 section ID
SECTION_DONE="${SECTION_DONE:-}"                # 已完成 section ID

# 检查配置
if [[ -z "$TODOIST_TOKEN" ]]; then
    echo "错误: TODOIST_TOKEN 未设置"
    exit 1
fi

if [[ -z "$PROJECT_ID" ]]; then
    echo "错误: TODOIST_PROJECT_ID 未设置"
    echo "请设置: export TODOIST_PROJECT_ID='your-project-id'"
    exit 1
fi

# 参数检查
if [[ $# -lt 2 ]]; then
    echo "用法: $0 <action> <task_json> [task_id]"
    echo ""
    echo "action: create | update"
    echo ""
    echo "状态 section:"
    echo "  - in_progress: 进行中 🟡"
    echo "  - waiting: 等待中 🟠"
    echo "  - done: 已完成 🟢"
    echo ""
    echo "示例:"
    echo "  $0 create '{\"content\": \"新任务\", \"status\": \"in_progress\"}'"
    echo "  $0 update '{\"status\": \"done\"}' 12345"
    exit 1
fi

ACTION="$1"
TASK_JSON="$2"
TASK_ID="$3"

API_BASE="https://api.todoist.com/api/v1"

# 解析 status 并映射到 section_id
parse_status() {
    local json="$1"
    local status=$(echo "$json" | grep -o '"status"[[:space:]]*:[[:space:]]*"[^"]*"' | sed 's/"status"[[:space:]]*:[[:space:]]*"\([^"]*\)"/\1/')

    case "$status" in
        "in_progress")
            echo "$SECTION_IN_PROGRESS"
            ;;
        "waiting")
            echo "$SECTION_WAITING"
            ;;
        "done")
            echo "$SECTION_DONE"
            ;;
        *)
            echo ""
            ;;
    esac
}

# 获取 section_id
SECTION_ID=$(parse_status "$TASK_JSON")

# 构建 API 请求
if [[ "$ACTION" == "create" ]]; then
    # 创建任务
    if [[ -n "$SECTION_ID" ]]; then
        TASK_JSON=$(echo "$TASK_JSON" | sed "s/\"status\"[[:space:]]*:[[:space:]]*\"[^\"]*\"/\"section_id\": \"$SECTION_ID\"/")
    fi

    # 添加 project_id
    if ! echo "$TASK_JSON" | grep -q '"project_id"'; then
        TASK_JSON=$(echo "$TASK_JSON" | sed "s/}/, \"project_id\": \"$PROJECT_ID\"}/")
    fi

    curl -s -X POST \
        -H "Authorization: Bearer ${TODOIST_TOKEN}" \
        -H "Content-Type: application/json" \
        -d "$TASK_JSON" \
        "${API_BASE}/tasks"

elif [[ "$ACTION" == "update" ]]; then
    # 更新任务
    if [[ -z "$TASK_ID" ]]; then
        echo "错误: 更新任务需要提供 task_id"
        exit 1
    fi

    if [[ -n "$SECTION_ID" ]]; then
        TASK_JSON=$(echo "$TASK_JSON" | sed "s/\"status\"[[:space:]]*:[[:space:]]*\"[^\"]*\"/\"section_id\": \"$SECTION_ID\"/")
    fi

    curl -s -X POST \
        -H "Authorization: Bearer ${TODOIST_TOKEN}" \
        -H "Content-Type: application/json" \
        -d "$TASK_JSON" \
        "${API_BASE}/tasks/${TASK_ID}"

else
    echo "错误: 未知操作 '$ACTION'"
    echo "支持的操作: create, update"
    exit 1
fi
```

### scripts/todoist_api.sh

```shell
#!/bin/bash
# todoist_api.sh - Todoist REST API 封装脚本
# 用法: ./todoist_api.sh <method> <endpoint> [data]

set -e

# 配置变量（需要用户设置）
TODOIST_TOKEN="${TODOIST_TOKEN:-}"
API_BASE="https://api.todoist.com/api/v1"

# 检查 token
if [[ -z "$TODOIST_TOKEN" ]]; then
    echo "错误: TODOIST_TOKEN 未设置"
    echo "请设置环境变量: export TODOIST_TOKEN='your-token'"
    exit 1
fi

# 参数检查
if [[ $# -lt 2 ]]; then
    echo "用法: $0 <method> <endpoint> [data]"
    echo ""
    echo "示例:"
    echo "  $0 GET projects"
    echo "  $0 GET tasks?project_id=123"
    echo "  $0 POST tasks '{\"content\": \"新任务\", \"project_id\": \"123\"}'"
    echo "  $0 POST tasks/12345 '{\"content\": \"更新任务\"}'"
    exit 1
fi

METHOD="$1"
ENDPOINT="$2"
DATA="$3"

# 构建完整 URL
URL="${API_BASE}/${ENDPOINT}"

# 发送请求
if [[ -n "$DATA" ]]; then
    curl -s -X "$METHOD" \
        -H "Authorization: Bearer ${TODOIST_TOKEN}" \
        -H "Content-Type: application/json" \
        -d "$DATA" \
        "$URL"
else
    curl -s -X "$METHOD" \
        -H "Authorization: Bearer ${TODOIST_TOKEN}" \
        "$URL"
fi
```

