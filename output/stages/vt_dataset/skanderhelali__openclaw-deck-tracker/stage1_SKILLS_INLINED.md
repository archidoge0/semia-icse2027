---
name: deck-tracker
version: 0.1.1
description: Track OpenClaw tasks on NextCloud Deck board. Auto-add tasks to Queue, move through states.
metadata:
  openclaw:
    emoji: "📋"
---

# Deck Tracker v1.0.0

Track tasks on a NextCloud Deck board.

## Board Structure

This skill assumes a board with 4 stacks (columns):

| Stack | Default ID | Purpose |
|-------|------------|---------|
| Queue | 1 | New incoming tasks |
| In Progress | 2 | Currently working on |
| Waiting | 3 | Blocked/waiting for user |
| Done Today | 4 | Completed tasks |

## Configuration

Set the following environment variables (e.g. in your `.bashrc` or OpenClaw config):

```bash
export DECK_URL="https://your-nextcloud.com/index.php/apps/deck/api/v1.0"
export DECK_USER="your_username"
export DECK_PASS="your_app_password" # Use an App Password!
export BOARD_ID=1
```

If your stack IDs differ from the defaults (1, 2, 3, 4), override them:

```bash
export STACK_QUEUE=10
export STACK_PROGRESS=11
export STACK_WAITING=12
export STACK_DONE=13
```

## Commands

### List all cards on the board

```bash
deck list
```

### Add a new task to Queue

```bash
deck add "Task title" "Optional description"
```
**Options:**
- `--progress`: Automatically move the new card to "In Progress" immediately.
- `--stack <id>`: Create in a specific stack ID (default: Queue).

Example with auto-start:
```bash
deck add "Urgent Fix" "Fixing production bug" --progress
```

### Move a card to a different stack

```bash
deck move <card_id> <queue|progress|waiting|done>
```

### Get card details

```bash
deck get <card_id>
```

### Update card title/description

```bash
deck update <card_id> [--title "New title"] [--description "New desc"]
```

### Log a status update to a card

```bash
deck log <card_id> <status> "Message"
```
**Statuses:** `progress`, `success`, `error`, `warning`, `info`.

### Start automated heartbeat monitoring

```bash
deck monitor <card_id> [target_id]
```
Spawns a background process that appends a "Still working..." log entry every 60 seconds. Additionally, it sends a chat notification to the specified `target_id` (defaults to Skander) every 120 seconds. The process terminates automatically when the card is moved out of the "In Progress" stack (to Done or Waiting). Use for tasks expected to take >2 minutes.

### Dump all completed tasks as JSON

```bash
deck dump-done
```
Outputs the JSON payload for all cards in "Done Today". Useful for memory synthesis.

### Archive all completed cards

```bash
deck archive-done
```

Moves all cards in "Done Today" to the archived state. Useful for daily cleanup via cron.

### Delete a card

```bash
deck delete <card_id>
```

## Workflow & Memory Protocol

1. **New task arrives** → `deck add "Title" "Rich Initial Description"` (Use `--progress` to start immediately).
2. **Detailed Descriptions:** Start descriptions with **Objective**, **Plan**, and **Constraints**.
3. **Log updates** → `deck log <id> progress "Finished step 1"`.
4. **Closing Task:** Use `deck update <id> --description "Rich Summary"` to include **Technical Summary**, **Operations Performed**, and **Outcome**.
5. **Memory Synthesis:** Before archiving, use `deck dump-done` to parse the day's work and reinforce long-term memory.
6. **Daily cleanup** → `deck archive-done`.

### 🚨 AI Protocol: Complex Descriptions

When updating cards with multi-line markdown descriptions, ALWAYS use the **temp file method** to prevent shell expansion errors:

```bash
# 1. Write rich description to temp file
cat > /tmp/deck_desc_<id>.txt << 'EOF'
[Rich Markdown]
EOF

# 2. Update deck using the temp file
deck update <id> --description "$(cat /tmp/deck_desc_<id>.txt)"
```

## [Additional Markdown]

### README.md

# OpenClaw Deck Tracker

[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-blue?style=flat-square)](https://github.com/openclaw/openclaw)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Track OpenClaw agent tasks on a [NextCloud Deck](https://apps.nextcloud.com/apps/deck) board.

This skill provides a robust CLI (`deck`) for AI agents to manage their own task lifecycle—from queue to completion—with support for persistent heartbeat monitoring, progress logging, and daily archiving.

## Features

- **Task Lifecycle Management:** Create, move, update, and archive cards.
- **Heartbeat Monitoring:** `deck monitor` spawns a background process to log "Still working..." updates every 60s and notify the user via chat every 120s (preventing "is it stuck?" anxiety).
- **Rich Logging:** Append timestamped progress updates to card descriptions.
- **Automated Hygiene:** Utilities to dump completed tasks for memory synthesis (`deck dump-done`) and archive them (`deck archive-done`).
- **AI-Native Protocols:** Includes specific guidance for LLMs on avoiding shell expansion issues with complex markdown.

## Installation

1. **Install via ClawHub (Recommended):**
   ```bash
   clawhub install deck-tracker
   ```

2. **Manual Installation:**
   Clone this repo into your OpenClaw skills directory:
   ```bash
   cd ~/.openclaw/workspace/skills
   git clone https://github.com/SkanderHelali/openclaw-deck-tracker deck-tracker
   ```

## Configuration

This skill requires connection details for your NextCloud instance.

**⚠️ SECURITY WARNING:** Never hardcode your password in scripts or command arguments. Use environment variables.

Add the following to your `~/.bashrc` or OpenClaw environment config:

```bash
# Connection Details
export DECK_URL="https://your-nextcloud.com/index.php/apps/deck/api/v1.0"
export DECK_USER="your_username"
export DECK_PASS="your_app_password"  # Create an App Password in NextCloud Security settings!
export BOARD_ID=1                     # The ID of the board to track

# Stack IDs (Optional - Defaults provided)
# Inspect your board via API or browser network tab to find these IDs
export STACK_QUEUE=1
export STACK_PROGRESS=2
export STACK_WAITING=3
export STACK_DONE=4
```

### Finding Stack IDs
You can list stacks on your board to find their IDs:
```bash
curl -u user:pass "https://cloud.example.com/index.php/apps/deck/api/v1.0/boards/1/stacks" | jq '.[] | {id, title}'
```

## Usage

### Basic Commands

```bash
# List all tasks
deck list

# Add a task (and optionally move to progress immediately)
deck add "Fix Backup Script" "Debug cron failure" --progress

# Move a task
deck move <id> done

# Update details
deck update <id> --title "New Title" --description "New Description"
```

### Advanced Workflows

**Background Monitoring:**
For long-running tasks, the agent should start a monitor. This updates the card every minute and pings the user every 2 minutes.
```bash
deck monitor <card_id>
```

**Rich Logging:**
Append a status update to the card description without overwriting it.
```bash
deck log <id> progress "Compiling binaries..."
```

**Daily Cleanup:**
Archive all cards in the "Done" stack (useful for nightly maintenance crons).
```bash
deck archive-done
```

## AI Agent Protocol

If you are an AI assistant using this tool, follow these rules:

1. **Check First:** Always run `deck list` before starting work to see if a task is already tracked.
2. **Track Everything:** `deck add ... --progress` is your first action for any user request.
3. **Safe Updates:** When writing complex markdown descriptions (with quotes, backticks, etc.), **ALWAYS** write to a temporary file first to avoid shell syntax errors:
   ```bash
   cat > /tmp/desc.txt << 'EOF'
   My complex *markdown* here.
   EOF
   deck update <id> --description "$(cat /tmp/desc.txt)"
   ```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "skanderhelali",
  "slug": "openclaw-deck-tracker",
  "displayName": "NextCloud Deck Tracker",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770913749200,
    "commit": "https://github.com/openclaw/skills/commit/eba3194a834832a7faa35ec4efb30c7b621c9ec2"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770739995452,
      "commit": "https://github.com/openclaw/skills/commit/cae8afb281ab9009ae2175d9dee82f31e02e476a"
    }
  ]
}
```

