---
name: shortcut
version: 1.4.1
description: Manage stories on Shortcut.com kanban boards. Use when creating, updating, or listing tasks/stories on Shortcut project management boards. Supports creating stories with descriptions and types (feature/bug/chore), updating story status, and listing active/completed stories. Includes full checklist task management and comment support.
---

# Shortcut Kanban Integration

Manage tasks and stories on Shortcut.com project boards via API.

## Prerequisites

- Shortcut API token configured via one of:
  - Environment variable: `SHORTCUT_API_TOKEN`
  - File: `~/.config/shortcut/api-token`
- Access to a Shortcut workspace with appropriate permissions

### Setup

1. Get your API token from Shortcut.com (Settings → API Tokens)
2. Store it either:
   - As environment variable: `export SHORTCUT_API_TOKEN="your-token"`
   - In a file: `echo "your-token" > ~/.config/shortcut/api-token && chmod 600 ~/.config/shortcut/api-token`
3. Initialize workflow states for your workspace:
   ```bash
   scripts/shortcut-init-workflow.sh
   ```
   This creates `~/.config/shortcut/workflow-states` with your workspace's actual state IDs.
4. Optionally add to `~/.bashrc` for persistence:
   ```bash
   export SHORTCUT_API_TOKEN=$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')
   source ~/.config/shortcut/workflow-states
   ```

## Available Operations

### List Stories

```bash
scripts/shortcut-list-stories.sh [--active|--completed|--all] [--json]
```

Options:
- `--active` - Show only incomplete stories (default)
- `--completed` - Show only completed stories
- `--all` - Include archived stories
- `--json` - Output raw JSON

### Show Story Details

```bash
scripts/shortcut-show-story.sh <story-id>
```

Displays full story information including:
- Story name and status
- Description (if present)
- Checklist items with completion status

### Create Story

```bash
scripts/shortcut-create-story.sh "Story name" [--description "text"] [--type feature|bug|chore]
```

Story types:
- `feature` (default) - New functionality
- `bug` - Bug fix
- `chore` - Maintenance task

### Update Story

```bash
scripts/shortcut-update-story.sh <story-id> [--complete|--todo|--in-progress] [--description "new text"]
```

**Workflow states:** The script uses state IDs from `~/.config/shortcut/workflow-states` (created by `shortcut-init-workflow.sh`). If not configured, it falls back to common defaults:
- Backlog: `500000006`
- To Do: `500000007`
- In Progress: `500000008`
- In Review: `500000009`
- Done: `500000010`

**Note:** Different Shortcut workspaces may use different state IDs. Always run `shortcut-init-workflow.sh` to configure your workspace's actual IDs.

### Manage Checklist Tasks

**Create a task:**
```bash
scripts/shortcut-create-task.sh <story-id> "task description"
```

**Update task completion status:**
```bash
scripts/shortcut-update-task.sh <story-id> <task-id> [--complete|--incomplete]
```

**Edit task description:**
```bash
scripts/shortcut-edit-task.sh <story-id> <task-id> "new description"
```

**Delete a task:**
```bash
scripts/shortcut-delete-task.sh <story-id> <task-id>
```

Use `shortcut-show-story.sh` to see task IDs.

### Manage Comments

**Add a comment:**
```bash
scripts/shortcut-add-comment.sh <story-id> "comment text"
```

**Update a comment:**
```bash
scripts/shortcut-update-comment.sh <story-id> <comment-id> "new text"
```

**Delete a comment:**
```bash
scripts/shortcut-delete-comment.sh <story-id> <comment-id>
```

Use `shortcut-show-story.sh` to see comment IDs.

## Workflow

1. List existing stories to understand current board state
2. Create new stories with descriptive names and appropriate types
3. Update story status as work progresses

## Notes

- Scripts use `SHORTCUT_API_TOKEN` environment variable or fall back to `~/.config/shortcut/api-token`
- Stories are created in "Unstarted" state by default (workflow_state_id: 500000006)
- If your workspace uses different workflow state IDs, you may need to adjust the scripts
- The token must have permissions for the workspace you want to manage

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Shortcut skill will be documented in this file.

## [1.4.1] - 2026-02-08

### Changed
- Cleaned up personal/workspace-specific references from README
- Updated documentation to use standard config paths (~/.config/shortcut/)
- Removed internal submission documentation

## [1.4.0] - 2026-02-08

### Added
- `shortcut-init-workflow.sh` script to auto-detect workspace-specific state IDs
- Support for configuring state IDs via `~/.config/shortcut/workflow-states`
- Environment variable overrides for all workflow states

### Changed
- Removed hardcoded "coalface" workspace references (now workspace-agnostic)
- Scripts now auto-load state IDs from config file or fall back to env vars/defaults
- Updated documentation to recommend running init script during setup

### Fixed
- Made skill portable across different Shortcut workspaces

## [1.3.0] - 2026-02-08

### Fixed
- Corrected workflow state IDs in `shortcut-update-story.sh` to match actual coalface workspace states
  - Backlog: 500000006
  - To Do: 500000007 (was incorrectly 500000006)
  - In Progress: 500000008 (was incorrectly 500000007)
  - In Review: 500000009 (new)
  - Done: 500000010

### Changed
- Updated SKILL.md documentation to reflect correct state IDs
- Added instructions for finding workspace-specific state IDs via API

## [1.2.0] - 2026-02-07

### Added
- Full checklist task management (create, update, edit, delete tasks)
- Comment management (add, update, delete comments)
- Story description support in create/update operations

## [1.1.0] - 2026-02-06

### Added
- Initial release with basic story management
- Create, list, show, and update stories
- Support for feature/bug/chore story types

### README.md

# Shortcut Skill for OpenClaw

Manage stories on Shortcut.com kanban boards directly from your OpenClaw agent.

## Features

- **List stories** - View active, completed, or all stories on your board
- **Create stories** - Add new tasks with descriptions and types (feature/bug/chore)
- **Update stories** - Change story status and descriptions

## Installation

```bash
# Install via OpenClaw skills system
openclaw skills install shortcut
```

Or manually:
1. Download `shortcut.skill` from releases
2. Place in your OpenClaw skills directory
3. Restart OpenClaw gateway

## Prerequisites

- Shortcut.com account with API access
- API token from Shortcut.com (Settings → API Tokens)
- Token must have permissions for the workspace(s) you want to manage

## Usage

Once installed, your OpenClaw agent can handle requests like:

- "Add a story to the board: Fix login bug"
- "Show me active stories on Shortcut"
- "Mark story #38 as started"

## Scripts

The skill includes three bash scripts:

- `shortcut-list-stories.sh` - List stories with filters
- `shortcut-create-story.sh` - Create new stories
- `shortcut-update-story.sh` - Update existing stories

All scripts use the Shortcut API v3.

## Configuration

1. Store your Shortcut API token:
   ```bash
   echo "your-token" > ~/.config/shortcut/api-token
   chmod 600 ~/.config/shortcut/api-token
   ```

2. Initialize workflow states for your workspace:
   ```bash
   scripts/shortcut-init-workflow.sh
   ```

This will auto-detect your workspace's workflow state IDs and save them to `~/.config/shortcut/workflow-states`.

## License

MIT

## Author

@catwalksophie


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "catwalksophie",
  "slug": "shortcut",
  "displayName": "Shortcut",
  "latest": {
    "version": "1.4.1",
    "publishedAt": 1770542761501,
    "commit": "https://github.com/openclaw/skills/commit/384f243693163eb6808f0c5c6321f7f014fe5723"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1770356380719,
      "commit": "https://github.com/openclaw/skills/commit/f8b390da9eeddc3a68694928f32a377b39ef6f62"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770218449268,
      "commit": "https://github.com/clawdbot/skills/commit/d159e38e51b8160b06bb9b4c61544965857ffd05"
    }
  ]
}
```

### scripts/shortcut-add-comment.sh

```shell
#!/bin/bash
# Add a comment to a Shortcut story
# Usage: ./shortcut-add-comment.sh <story-id> "comment text"

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
TEXT="${2:-}"

if [ -z "$STORY_ID" ] || [ -z "$TEXT" ]; then
  echo "Usage: $0 <story-id> \"comment text\""
  exit 1
fi

# Build payload
PAYLOAD=$(jq -n --arg text "$TEXT" '{
  text: $text
}')

# Create comment
RESPONSE=$(curl -s -X POST \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  -d "$PAYLOAD" \
  "$BASE_URL/stories/$STORY_ID/comments")

# Output
COMMENT_ID=$(echo "$RESPONSE" | jq -r '.id')
TEXT_OUT=$(echo "$RESPONSE" | jq -r '.text')

if [ "$COMMENT_ID" != "null" ]; then
  echo "✅ Added comment #$COMMENT_ID: $TEXT_OUT"
else
  echo "❌ Failed to add comment"
  echo "$RESPONSE" | jq .
  exit 1
fi
```

### scripts/shortcut-create-story.sh

```shell
#!/bin/bash
# Create a new Shortcut story
# Usage: ./shortcut-create-story.sh "Story name" [--description "text"] [--type feature|bug|chore]

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

# Args
STORY_NAME="${1:-}"
DESCRIPTION=""
STORY_TYPE="feature"

if [ -z "$STORY_NAME" ]; then
  echo "Usage: $0 \"Story name\" [--description \"text\"] [--type feature|bug|chore]"
  exit 1
fi
shift

# Parse optional args
while [[ $# -gt 0 ]]; do
  case $1 in
    --description)
      DESCRIPTION="$2"
      shift 2
      ;;
    --type)
      STORY_TYPE="$2"
      shift 2
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Build JSON payload
PAYLOAD=$(jq -n \
  --arg name "$STORY_NAME" \
  --arg type "$STORY_TYPE" \
  --arg desc "$DESCRIPTION" \
  '{
    name: $name,
    story_type: $type,
    workflow_state_id: 500000006
  } + (if $desc != "" then {description: $desc} else {} end)')

# Create story
RESPONSE=$(curl -s -X POST \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  -d "$PAYLOAD" \
  "$BASE_URL/stories")

# Output
STORY_ID=$(echo "$RESPONSE" | jq -r '.id')
STORY_URL=$(echo "$RESPONSE" | jq -r '.app_url')

if [ "$STORY_ID" != "null" ]; then
  echo "✅ Created story #$STORY_ID: $STORY_NAME"
  echo "   $STORY_URL"
else
  echo "❌ Failed to create story"
  echo "$RESPONSE" | jq .
  exit 1
fi
```

### scripts/shortcut-create-task.sh

```shell
#!/bin/bash
# Create a new checklist task in a Shortcut story
# Usage: ./shortcut-create-task.sh <story-id> "task description"

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
DESCRIPTION="${2:-}"

if [ -z "$STORY_ID" ] || [ -z "$DESCRIPTION" ]; then
  echo "Usage: $0 <story-id> \"task description\""
  exit 1
fi

# Build payload
PAYLOAD=$(jq -n --arg desc "$DESCRIPTION" '{
  description: $desc,
  complete: false
}')

# Create task
RESPONSE=$(curl -s -X POST \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  -d "$PAYLOAD" \
  "$BASE_URL/stories/$STORY_ID/tasks")

# Output
TASK_ID=$(echo "$RESPONSE" | jq -r '.id')
DESC_OUT=$(echo "$RESPONSE" | jq -r '.description')

if [ "$TASK_ID" != "null" ]; then
  echo "✅ Created task #$TASK_ID: $DESC_OUT"
else
  echo "❌ Failed to create task"
  echo "$RESPONSE" | jq .
  exit 1
fi
```

### scripts/shortcut-delete-comment.sh

```shell
#!/bin/bash
# Delete a comment from a Shortcut story
# Usage: ./shortcut-delete-comment.sh <story-id> <comment-id>

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
COMMENT_ID="${2:-}"

if [ -z "$STORY_ID" ] || [ -z "$COMMENT_ID" ]; then
  echo "Usage: $0 <story-id> <comment-id>"
  exit 1
fi

# Delete comment
HTTP_CODE=$(curl -s -w "%{http_code}" -o /tmp/shortcut-delete-comment-response.json \
  -X DELETE \
  -H "Shortcut-Token: $TOKEN" \
  "$BASE_URL/stories/$STORY_ID/comments/$COMMENT_ID")

if [ "$HTTP_CODE" = "204" ]; then
  echo "✅ Deleted comment #$COMMENT_ID"
else
  echo "❌ Failed to delete comment (HTTP $HTTP_CODE)"
  cat /tmp/shortcut-delete-comment-response.json | jq . 2>/dev/null || cat /tmp/shortcut-delete-comment-response.json
  exit 1
fi
```

### scripts/shortcut-delete-task.sh

```shell
#!/bin/bash
# Delete a checklist task from a Shortcut story
# Usage: ./shortcut-delete-task.sh <story-id> <task-id>

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
TASK_ID="${2:-}"

if [ -z "$STORY_ID" ] || [ -z "$TASK_ID" ]; then
  echo "Usage: $0 <story-id> <task-id>"
  exit 1
fi

# Delete task
HTTP_CODE=$(curl -s -w "%{http_code}" -o /tmp/shortcut-delete-response.json \
  -X DELETE \
  -H "Shortcut-Token: $TOKEN" \
  "$BASE_URL/stories/$STORY_ID/tasks/$TASK_ID")

if [ "$HTTP_CODE" = "204" ]; then
  echo "✅ Deleted task #$TASK_ID"
else
  echo "❌ Failed to delete task (HTTP $HTTP_CODE)"
  cat /tmp/shortcut-delete-response.json | jq . 2>/dev/null || cat /tmp/shortcut-delete-response.json
  exit 1
fi
```

### scripts/shortcut-edit-task.sh

```shell
#!/bin/bash
# Edit a checklist task's description in a Shortcut story
# Usage: ./shortcut-edit-task.sh <story-id> <task-id> "new description"

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
TASK_ID="${2:-}"
DESCRIPTION="${3:-}"

if [ -z "$STORY_ID" ] || [ -z "$TASK_ID" ] || [ -z "$DESCRIPTION" ]; then
  echo "Usage: $0 <story-id> <task-id> \"new description\""
  exit 1
fi

# Build payload
PAYLOAD=$(jq -n --arg desc "$DESCRIPTION" '{
  description: $desc
}')

# Update task
RESPONSE=$(curl -s -X PUT \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  -d "$PAYLOAD" \
  "$BASE_URL/stories/$STORY_ID/tasks/$TASK_ID")

# Output
DESC_OUT=$(echo "$RESPONSE" | jq -r '.description')

if [ "$DESC_OUT" != "null" ]; then
  echo "✅ Updated task #$TASK_ID: $DESC_OUT"
else
  echo "❌ Failed to update task"
  echo "$RESPONSE" | jq .
  exit 1
fi
```

### scripts/shortcut-init-workflow.sh

```shell
#!/bin/bash
# Initialize workflow state IDs for your Shortcut workspace
# Usage: ./shortcut-init-workflow.sh

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

if [ -z "$TOKEN" ]; then
  echo "❌ SHORTCUT_API_TOKEN not found"
  echo "Set it via environment variable or store in ~/.config/shortcut/api-token"
  exit 1
fi

echo "🔍 Fetching workflow states from your Shortcut workspace..."
echo

STATES=$(curl -s -X GET \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  "$BASE_URL/workflows")

if [ $? -ne 0 ]; then
  echo "❌ Failed to fetch workflow states"
  exit 1
fi

# Parse and display states
echo "Available workflow states:"
echo "$STATES" | jq -r '.[] | .states[] | "  \(.name): \(.id)"'
echo

# Generate config file
CONFIG_DIR="$HOME/.config/shortcut"
mkdir -p "$CONFIG_DIR"

cat > "$CONFIG_DIR/workflow-states" << 'EOF'
# Shortcut workflow state IDs for your workspace
# Generated by shortcut-init-workflow.sh
# Edit these to match your workspace's actual state IDs

EOF

echo "$STATES" | jq -r '.[] | .states[] | "export SHORTCUT_STATE_\(.name | ascii_upcase | gsub(" "; "_"))=\(.id)"' >> "$CONFIG_DIR/workflow-states"

echo "✅ Workflow states saved to: $CONFIG_DIR/workflow-states"
echo
echo "To use these states, either:"
echo "  1. Source the file: source $CONFIG_DIR/workflow-states"
echo "  2. Add to ~/.bashrc: echo 'source $CONFIG_DIR/workflow-states' >> ~/.bashrc"
echo "  3. The scripts will auto-load it from $CONFIG_DIR/workflow-states"
echo
echo "Current configuration:"
cat "$CONFIG_DIR/workflow-states"
```

### scripts/shortcut-list-stories.sh

```shell
#!/bin/bash
# List all active Shortcut stories
# Usage: ./shortcut-list-stories.sh [options]
#   --all        Include archived stories
#   --json       Output raw JSON
#   --completed  Show only completed stories
#   --active     Show only active (non-completed) stories

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

# Parse args
SHOW_ARCHIVED=false
OUTPUT_JSON=false
FILTER_COMPLETED=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --all)
      SHOW_ARCHIVED=true
      shift
      ;;
    --json)
      OUTPUT_JSON=true
      shift
      ;;
    --completed)
      FILTER_COMPLETED="true"
      shift
      ;;
    --active)
      FILTER_COMPLETED="false"
      shift
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Build query
if [ "$SHOW_ARCHIVED" = true ]; then
  QUERY='{}'
else
  QUERY='{"archived": false}'
fi

# Fetch stories
RESPONSE=$(curl -s -X POST \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  -d "$QUERY" \
  "$BASE_URL/stories/search")

# Output
if [ "$OUTPUT_JSON" = true ]; then
  echo "$RESPONSE" | jq .
  exit 0
fi

# Filter by completion if requested
if [ -n "$FILTER_COMPLETED" ]; then
  RESPONSE=$(echo "$RESPONSE" | jq --arg completed "$FILTER_COMPLETED" '[.[] | select(.completed == ($completed == "true"))]')
fi

# Pretty print
echo "$RESPONSE" | jq -r '.[] | 
  "[\(.id)] \(if .completed then "✅" else "  " end) \(.name)" + 
  (if .workflow_state_id then " (state: \(.workflow_state_id))" else "" end)'

echo ""
echo "Total: $(echo "$RESPONSE" | jq 'length') stories"
```

### scripts/shortcut-show-story.sh

```shell
#!/bin/bash
# Show details of a Shortcut story including checklist items
# Usage: ./shortcut-show-story.sh <story-id>

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
if [ -z "$STORY_ID" ]; then
  echo "Usage: $0 <story-id>"
  exit 1
fi

# Fetch story
RESPONSE=$(curl -s -H "Shortcut-Token: $TOKEN" "$BASE_URL/stories/$STORY_ID")

# Check for error
NAME=$(echo "$RESPONSE" | jq -r '.name')
if [ "$NAME" = "null" ]; then
  echo "❌ Story not found or error"
  echo "$RESPONSE" | jq .
  exit 1
fi

# Pretty print
echo "Story #$STORY_ID: $NAME"
echo "Status: $(echo "$RESPONSE" | jq -r 'if .completed then "✅ Completed" else "🔲 Active" end')"
echo "State ID: $(echo "$RESPONSE" | jq -r '.workflow_state_id')"

DESCRIPTION=$(echo "$RESPONSE" | jq -r '.description')
if [ -n "$DESCRIPTION" ] && [ "$DESCRIPTION" != "null" ]; then
  echo ""
  echo "Description:"
  echo "$DESCRIPTION"
fi

# Show checklist tasks
TASK_COUNT=$(echo "$RESPONSE" | jq '.tasks | length')
if [ "$TASK_COUNT" -gt 0 ]; then
  echo ""
  echo "Checklist items:"
  echo "$RESPONSE" | jq -r '.tasks[] | 
    "  [\(.id)] " + (if .complete then "✅" else "☐" end) + " \(.description)"'
fi

# Show comments (exclude deleted)
COMMENT_COUNT=$(echo "$RESPONSE" | jq '[.comments[] | select(.deleted == false)] | length')
if [ "$COMMENT_COUNT" -gt 0 ]; then
  echo ""
  echo "Comments:"
  echo "$RESPONSE" | jq -r '.comments[] | select(.deleted == false) | 
    "  [\(.id)] \(.text)"'
fi
```

### scripts/shortcut-update-comment.sh

```shell
#!/bin/bash
# Update a comment on a Shortcut story
# Usage: ./shortcut-update-comment.sh <story-id> <comment-id> "new text"

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
COMMENT_ID="${2:-}"
TEXT="${3:-}"

if [ -z "$STORY_ID" ] || [ -z "$COMMENT_ID" ] || [ -z "$TEXT" ]; then
  echo "Usage: $0 <story-id> <comment-id> \"new text\""
  exit 1
fi

# Build payload
PAYLOAD=$(jq -n --arg text "$TEXT" '{
  text: $text
}')

# Update comment
RESPONSE=$(curl -s -X PUT \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  -d "$PAYLOAD" \
  "$BASE_URL/stories/$STORY_ID/comments/$COMMENT_ID")

# Output
TEXT_OUT=$(echo "$RESPONSE" | jq -r '.text')

if [ "$TEXT_OUT" != "null" ]; then
  echo "✅ Updated comment #$COMMENT_ID: $TEXT_OUT"
else
  echo "❌ Failed to update comment"
  echo "$RESPONSE" | jq .
  exit 1
fi
```

### scripts/shortcut-update-story.sh

```shell
#!/bin/bash
# Update a Shortcut story (move state, mark complete, add description)
# Usage: ./shortcut-update-story.sh <story-id> [options]
#   --complete         Mark as complete
#   --todo             Move to To Do
#   --in-progress      Move to In Progress
#   --description "text"  Update description

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
if [ -z "$STORY_ID" ]; then
  echo "Usage: $0 <story-id> [options]"
  exit 1
fi
shift

# Workflow state IDs (can be overridden via env vars or config file)
# To find your workspace's state IDs:
# curl -X GET -H "Shortcut-Token: $SHORTCUT_API_TOKEN" \
#   https://api.app.shortcut.com/api/v3/workflows | jq '.[] | .states[] | "\(.name): \(.id)"'

if [ -f ~/.config/shortcut/workflow-states ]; then
  source ~/.config/shortcut/workflow-states
else
  # Default state IDs (common Shortcut workspace defaults)
  STATE_BACKLOG="${SHORTCUT_STATE_BACKLOG:-500000006}"
  STATE_TODO="${SHORTCUT_STATE_TODO:-500000007}"
  STATE_IN_PROGRESS="${SHORTCUT_STATE_IN_PROGRESS:-500000008}"
  STATE_IN_REVIEW="${SHORTCUT_STATE_IN_REVIEW:-500000009}"
  STATE_DONE="${SHORTCUT_STATE_DONE:-500000010}"
fi

# Build update payload
UPDATES=()

while [[ $# -gt 0 ]]; do
  case $1 in
    --complete)
      UPDATES+=("\"workflow_state_id\": $STATE_DONE")
      shift
      ;;
    --todo)
      UPDATES+=("\"workflow_state_id\": $STATE_TODO")
      shift
      ;;
    --in-progress)
      UPDATES+=("\"workflow_state_id\": $STATE_IN_PROGRESS")
      shift
      ;;
    --description)
      UPDATES+=("\"description\": \"$2\"")
      shift 2
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

if [ ${#UPDATES[@]} -eq 0 ]; then
  echo "No updates specified"
  exit 1
fi

# Join updates with commas
PAYLOAD="{$(IFS=,; echo "${UPDATES[*]}")}"

# Update story
RESPONSE=$(curl -s -X PUT \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  -d "$PAYLOAD" \
  "$BASE_URL/stories/$STORY_ID")

# Output
STORY_NAME=$(echo "$RESPONSE" | jq -r '.name')
if [ "$STORY_NAME" != "null" ]; then
  echo "✅ Updated story #$STORY_ID: $STORY_NAME"
else
  echo "❌ Failed to update story"
  echo "$RESPONSE" | jq .
  exit 1
fi
```

### scripts/shortcut-update-task.sh

```shell
#!/bin/bash
# Update a checklist task in a Shortcut story
# Usage: ./shortcut-update-task.sh <story-id> <task-id> [--complete|--incomplete]

set -euo pipefail

TOKEN="${SHORTCUT_API_TOKEN:-$(cat ~/.config/shortcut/api-token 2>/dev/null | tr -d '\n')}"
BASE_URL="https://api.app.shortcut.com/api/v3"

STORY_ID="${1:-}"
TASK_ID="${2:-}"

if [ -z "$STORY_ID" ] || [ -z "$TASK_ID" ]; then
  echo "Usage: $0 <story-id> <task-id> [--complete|--incomplete]"
  exit 1
fi
shift 2

# Parse action
ACTION=""
while [[ $# -gt 0 ]]; do
  case $1 in
    --complete)
      ACTION="complete"
      shift
      ;;
    --incomplete)
      ACTION="incomplete"
      shift
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

if [ -z "$ACTION" ]; then
  echo "Must specify --complete or --incomplete"
  exit 1
fi

# Build payload
if [ "$ACTION" = "complete" ]; then
  PAYLOAD='{"complete": true}'
else
  PAYLOAD='{"complete": false}'
fi

# Update task
RESPONSE=$(curl -s -X PUT \
  -H "Content-Type: application/json" \
  -H "Shortcut-Token: $TOKEN" \
  -d "$PAYLOAD" \
  "$BASE_URL/stories/$STORY_ID/tasks/$TASK_ID")

# Output
DESCRIPTION=$(echo "$RESPONSE" | jq -r '.description')
COMPLETE=$(echo "$RESPONSE" | jq -r '.complete')

if [ "$DESCRIPTION" != "null" ]; then
  STATUS=$([ "$COMPLETE" = "true" ] && echo "✅" || echo "☐")
  echo "$STATUS Updated task #$TASK_ID: $DESCRIPTION"
else
  echo "❌ Failed to update task"
  echo "$RESPONSE" | jq .
  exit 1
fi
```

