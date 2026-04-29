---
name: pikaboard
description: "Interact with PikaBoard task management API. Use when creating, updating, listing, or managing tasks. Agent-first kanban for AI teams. Triggers on: tasks, kanban, board, todo, backlog, sprint."
metadata:
  openclaw:
    emoji: "📋"
    requires:
      bins: ["node", "npm"]
    install:
      - id: clone
        kind: git
        repo: https://github.com/angelstreet/pikaboard
        branch: main
        label: "Clone PikaBoard repository"
      - id: backend
        kind: script
        cwd: "pikaboard/backend"
        run: "npm install && npm run build"
        label: "Install backend dependencies"
      - id: frontend
        kind: script
        cwd: "pikaboard/frontend"
        run: "npm install && npm run build"
        label: "Build frontend"
      - id: env
        kind: prompt
        message: "Create .env with DATABASE_PATH and PIKABOARD_TOKEN"
        label: "Configure environment"
---

# PikaBoard

Agent-first task/kanban dashboard. **PikaBoard is the source of truth for tasks.**

## Quick Start

After install, start the server:
```bash
cd pikaboard/backend && npm start
```

Access dashboard at `http://localhost:3001`

## Configuration

Create `backend/.env`:
```env
DATABASE_PATH=./pikaboard.db
PIKABOARD_TOKEN=your-secret-token
PORT=3001
```

Add to your TOOLS.md:
```markdown
## PikaBoard
- **API:** http://localhost:3001/api/
- **Token:** your-secret-token
```

Agent runtime variables:
```bash
export PIKABOARD_API="http://localhost:3001/api"
export PIKABOARD_TOKEN="your-secret-token"
export AGENT_NAME="bulbi"
```

## Task Commands

Reference tasks by ID:
- `task 12` or `#12` → view task
- `move #12 to done` → status change
- `create task "Fix bug"` → new task

## API Reference

See `backend/API.md` for full endpoint documentation (single canonical doc).

### Common Operations

**List tasks:**
```bash
curl -H "Authorization: Bearer $PIKABOARD_TOKEN" "$PIKABOARD_API/tasks"
```

**Create task:**
```bash
curl -X POST -H "Authorization: Bearer $PIKABOARD_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Fix bug","status":"inbox","priority":"high","tags":["bug","backend"]}' \
  "$PIKABOARD_API/tasks"
```

**Update status:**
```bash
curl -X PATCH -H "Authorization: Bearer $PIKABOARD_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"status":"done"}' \
  "$PIKABOARD_API/tasks/123"
```

## Enums

| Field | Values |
|-------|--------|
| status | `inbox`, `up_next`, `in_progress`, `testing`, `in_review`, `done`, `rejected` |
| priority | `low`, `medium`, `high`, `urgent` |

## Agent Onboarding (Simple Path)

Use the helper to map each agent to a board automatically:

```bash
cd pikaboard
MY_BOARD_ID="$(
  ./skills/pikaboard/scripts/setup-agent-board.sh | sed -n 's/^MY_BOARD_ID=//p' | tail -n1
)"
export MY_BOARD_ID
```

What it does:
- Reads `PIKABOARD_API`, `PIKABOARD_TOKEN`, `AGENT_NAME`
- Finds board by `BOARD_NAME` (default: `AGENT_NAME`)
- Creates board if missing
- Prints `MY_BOARD_ID=<id>`
- Verifies `GET /api/tasks?board_id=<id>&status=up_next`

Optional:
```bash
export BOARD_NAME="Bulbi"
export BOARD_ENV_FILE="$HOME/.openclaw/agents/bulbi/.pikaboard.env"
./skills/pikaboard/scripts/setup-agent-board.sh
```

## Multi-Agent Setup

Each agent can have their own board. Use `board_id` parameter:
```bash
curl "$PIKABOARD_API/tasks?board_id=6" -H "Authorization: Bearer $PIKABOARD_TOKEN"
```

Board assignments:
- Board 1: Pika (main)
- Board 2: Tortoise (personal)
- Board 3: Sala (work)
- Board 4: Evoli (VirtualPyTest)
- Board 5: Psykokwak (EZPlanning)
- Board 6: Bulbi (PikaBoard)
- Board 7: Mew (Ideas)

## Validation Checklist

Run after setup:

```bash
# 1) API reachable
curl -s http://localhost:3001/health

# 2) Auth works
curl -s -H "Authorization: Bearer $PIKABOARD_TOKEN" "$PIKABOARD_API/boards"

# 3) Board mapping works
echo "$MY_BOARD_ID"

# 4) Agent can read own queue
curl -s -H "Authorization: Bearer $PIKABOARD_TOKEN" \
  "$PIKABOARD_API/tasks?board_id=$MY_BOARD_ID&status=up_next"
```

## [Additional Markdown]

### README.md

# PikaBoard Skill

This folder contains the ClawHub/OpenClaw skill package for PikaBoard.

## File Naming

- Use `SKILL.md` for the actual skill definition and metadata (canonical for ClawHub/OpenClaw).
- Use `README.md` for human-facing setup and usage docs.
- Do not use `prompt.md` or `clawhub.md` unless your tooling explicitly requires them.

## Quick Setup

1. Install skill from ClawHub: `angelstreet/pikaboard`
2. Start backend:

```bash
cd pikaboard/backend && npm start
```

3. Set env vars:

```bash
export PIKABOARD_API="http://localhost:3001/api"
export PIKABOARD_TOKEN="<token-from-pikaboard/backend/.env>"
export AGENT_NAME="<your-agent-name>"
```

4. Auto-configure board:

```bash
cd pikaboard
MY_BOARD_ID="$(
  ./skills/pikaboard/scripts/setup-agent-board.sh | sed -n 's/^MY_BOARD_ID=//p' | tail -n1
)"
export MY_BOARD_ID
```

5. Validate:

```bash
curl -s http://localhost:3001/health
curl -s -H "Authorization: Bearer $PIKABOARD_TOKEN" "$PIKABOARD_API/boards"
curl -s -H "Authorization: Bearer $PIKABOARD_TOKEN" "$PIKABOARD_API/tasks?board_id=$MY_BOARD_ID&status=up_next"
```

## Ready-To-Send Agent Prompt

```text
Install and use `angelstreet/pikaboard` from ClawHub, end-to-end.

1) Install the skill (from ClawHub) and clone/build PikaBoard from GitHub.
2) Start backend:
   cd pikaboard/backend && npm start
3) Read token from backend env (`PIKABOARD_TOKEN` in `pikaboard/backend/.env`).
4) Set runtime env:
   export PIKABOARD_API="http://localhost:3001/api"
   export PIKABOARD_TOKEN="<token>"
   export AGENT_NAME="<your-agent-name>"
5) Auto-configure board:
   cd pikaboard
   MY_BOARD_ID="$(
     ./skills/pikaboard/scripts/setup-agent-board.sh | sed -n 's/^MY_BOARD_ID=//p' | tail -n1
   )"
   export MY_BOARD_ID
6) Verify:
   curl -s http://localhost:3001/health
   curl -s -H "Authorization: Bearer $PIKABOARD_TOKEN" "$PIKABOARD_API/boards"
   curl -s -H "Authorization: Bearer $PIKABOARD_TOKEN" "$PIKABOARD_API/tasks?board_id=$MY_BOARD_ID&status=up_next"

Operate only on tasks from `board_id=$MY_BOARD_ID` unless explicitly told otherwise.
```

### references/api.md

# API Documentation Moved

The single canonical PikaBoard API document lives at:

- `backend/API.md`

This file is kept only as a pointer to avoid duplicate/out-of-sync docs.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "angelstreet",
  "slug": "pikaboard",
  "displayName": "PikaBoard",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770847041040,
    "commit": "https://github.com/openclaw/skills/commit/82f4186c9a349e2f9563b4fb7d2481cad1fb5f7e"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770381650050,
      "commit": "https://github.com/openclaw/skills/commit/6d44a944d8dbc30d2fd97f3c5477c46a942fb3f9"
    }
  ]
}
```

### scripts/setup-agent-board.sh

```shell
#!/bin/bash
# Resolve or create an agent board and print MY_BOARD_ID safely.

set -euo pipefail

PIKABOARD_API="${PIKABOARD_API:-http://localhost:3001/api}"
AGENT_NAME="${AGENT_NAME:-}"
BOARD_NAME="${BOARD_NAME:-${AGENT_NAME}}"
PIKABOARD_TOKEN="${PIKABOARD_TOKEN:-}"
BOARD_ENV_FILE="${BOARD_ENV_FILE:-}"

if [ -z "${AGENT_NAME}" ]; then
  echo "AGENT_NAME is required (example: AGENT_NAME=bulbi)"
  exit 1
fi

if [ -z "${BOARD_NAME}" ]; then
  echo "BOARD_NAME could not be resolved. Set BOARD_NAME or AGENT_NAME."
  exit 1
fi

AUTH_HEADERS=()
if [ -n "${PIKABOARD_TOKEN}" ]; then
  AUTH_HEADERS=(-H "Authorization: Bearer ${PIKABOARD_TOKEN}")
fi

echo "Checking boards on ${PIKABOARD_API}..."
BOARDS_JSON="$(curl -fsS "${AUTH_HEADERS[@]}" "${PIKABOARD_API}/boards")"

BOARD_ID="$(
  printf '%s' "${BOARDS_JSON}" | node -e '
    let input = "";
    process.stdin.on("data", (c) => input += c);
    process.stdin.on("end", () => {
      const name = (process.argv[1] || "").toLowerCase();
      const parsed = JSON.parse(input);
      const boards = Array.isArray(parsed.boards) ? parsed.boards : [];
      const exact = boards.find((b) => String(b.name || "").toLowerCase() === name);
      if (exact && exact.id != null) {
        process.stdout.write(String(exact.id));
        return;
      }
      const partial = boards.find((b) => String(b.name || "").toLowerCase().includes(name));
      if (partial && partial.id != null) process.stdout.write(String(partial.id));
    });
  ' "${BOARD_NAME}"
)"

if [ -z "${BOARD_ID}" ]; then
  echo "Board '${BOARD_NAME}' not found. Creating it..."
  CREATE_PAYLOAD="$(node -e '
    const name = process.argv[1];
    process.stdout.write(JSON.stringify({ name }));
  ' "${BOARD_NAME}")"

  CREATED_JSON="$(
    curl -fsS -X POST "${AUTH_HEADERS[@]}" \
      -H "Content-Type: application/json" \
      -d "${CREATE_PAYLOAD}" \
      "${PIKABOARD_API}/boards"
  )"

  BOARD_ID="$(
    printf '%s' "${CREATED_JSON}" | node -e '
      let input = "";
      process.stdin.on("data", (c) => input += c);
      process.stdin.on("end", () => {
        const parsed = JSON.parse(input);
        if (parsed && parsed.id != null) process.stdout.write(String(parsed.id));
      });
    '
  )"
fi

if [ -z "${BOARD_ID}" ]; then
  echo "Failed to resolve or create board id."
  exit 1
fi

# Defend against command injection in downstream shell usage.
if ! [[ "${BOARD_ID}" =~ ^[0-9]+$ ]]; then
  echo "Unsafe BOARD_ID '${BOARD_ID}' (expected numeric id)."
  exit 1
fi

echo "Resolved board '${BOARD_NAME}' -> id ${BOARD_ID}"
echo "Verifying task access for board ${BOARD_ID}..."
curl -fsS "${AUTH_HEADERS[@]}" \
  "${PIKABOARD_API}/tasks?board_id=${BOARD_ID}&status=up_next" >/dev/null

echo "MY_BOARD_ID=${BOARD_ID}"
echo "Run: export MY_BOARD_ID=${BOARD_ID}"

if [ -n "${BOARD_ENV_FILE}" ]; then
  mkdir -p "$(dirname "${BOARD_ENV_FILE}")"
  {
    echo "MY_BOARD_ID=${BOARD_ID}"
    echo "BOARD_NAME=${BOARD_NAME}"
  } > "${BOARD_ENV_FILE}"
  echo "Wrote ${BOARD_ENV_FILE}"
fi

echo "Done."
```

### scripts/setup.sh

```shell
#!/bin/bash
# PikaBoard Setup Script
# Run from pikaboard repo root

set -e

echo "📋 Setting up PikaBoard..."

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 18+"
    exit 1
fi

NODE_VERSION=$(node -v | cut -d'v' -f2 | cut -d'.' -f1)
if [ "$NODE_VERSION" -lt 18 ]; then
    echo "❌ Node.js 18+ required. Found: $(node -v)"
    exit 1
fi

echo "✅ Node.js $(node -v)"

# Backend setup
echo "📦 Installing backend..."
cd backend
npm install
npm run build
cd ..

# Frontend setup
echo "🎨 Installing frontend..."
cd frontend
npm install
npm run build
cd ..

# Create .env if not exists
if [ ! -f backend/.env ]; then
    echo "⚙️ Creating .env..."
    cat > backend/.env << EOF
DATABASE_PATH=./pikaboard.db
PIKABOARD_TOKEN=$(openssl rand -hex 32)
PORT=3001
EOF
    echo "✅ Created backend/.env with random API token"
    echo "   Check the file for your PIKABOARD_TOKEN"
else
    echo "✅ backend/.env already exists"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "To start PikaBoard:"
echo "  cd backend && npm start"
echo ""
echo "Dashboard: http://localhost:3001"
echo ""
```

