---
name: mission-claw
description: Log agent activities to Mission Claw dashboard with token usage tracking. Use when completing significant tasks, subagent work, or any action worth recording in the activity feed. Triggers on task completion, activity logging, or tracking agent work.
binaries: [mclaw]
install: npm install -g mission-claw
homepage: https://github.com/tsangwailam/mcclaw
repository: https://github.com/tsangwailam/mcclaw
---

# Mission Claw Activity Logging

Log significant tasks to the Mission Claw activity feed for tracking agent work, token usage, and project progress.

## Prerequisites

- **Mission Claw CLI**: The `mclaw` binary must be installed on the host system.
- **OpenClaw Built-ins**: Relies on the `session_status` tool to retrieve current token usage.

## CLI Usage

```bash
mclaw log "Task description" \
  --agent "AgentName" \
  --project "ProjectName" \
  --status completed \
  --duration "Xm Ys" \
  --input-tokens N \
  --output-tokens N \
  --total-tokens N
```

### Required Fields
- `action` - Brief task description (positional argument)
- `--agent` - Agent name (e.g., "J", "mission-claw", "type-alchemy")
- `--total-tokens` - Total tokens used (**always include**)

### Optional Fields
- `--details` - Longer description of work done
- `--project` - Project name
- `--status` - `completed` (default), `in_progress`, or `failed`
- `--duration` - Time taken (e.g., "5m", "1h 30m")
- `--input-tokens` / `--output-tokens` - Token breakdown

## When to Log

Log after completing:
- Significant development tasks
- Bug fixes or feature implementations
- Research or investigation work
- Configuration changes
- Any task worth tracking

## Getting Token Usage

Before logging, check your session's token usage:
- Use the built-in `session_status` tool to see current tokens
- For subagents, tokens are in the completion announcement

## Examples

```bash
# Feature implementation
mclaw log "Added date-time filter to dashboard" \
  --agent "mission-claw" \
  --project "Mission Claw" \
  --status completed \
  --duration "10m" \
  --total-tokens 15000

# Quick fix
mclaw log "Fixed timezone bug" \
  --agent "J" \
  --project "ContentMorph" \
  --duration "2m" \
  --total-tokens 3500

# In-progress work
mclaw log "Implementing payment flow" \
  --agent "J" \
  --project "TypeAlchemy" \
  --status in_progress
```

## Other Commands

```bash
mclaw list                    # Recent activities
mclaw list --agent J          # Filter by agent
mclaw status                  # Quick stats and service status
mclaw dashboard start         # Start web dashboard (localhost:3101 by default)
```

## API Alternative

The CLI logs to a local daemon (defaulting to `http://localhost:3100`). You can also POST directly to the API:

POST `http://localhost:3100/api/activity`
```json
{
  "action": "Task name",
  "agent": "J",
  "project": "Project",
  "status": "completed",
  "totalTokens": 5000,
  "inputTokens": 4000,
  "outputTokens": 1000
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tsangwailam",
  "slug": "mission-claw",
  "displayName": "Mission Claw",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1770801340414,
    "commit": "https://github.com/openclaw/skills/commit/5184bd11f077f69f3d7d28087b2678d5f099b6f2"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1770749030726,
      "commit": "https://github.com/openclaw/skills/commit/a24b1e4ce36c6ad13fd3c4699b9c776f35d39866"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770734484835,
      "commit": "https://github.com/openclaw/skills/commit/44668c0f7f733da5c833e721105b7474eb195927"
    }
  ]
}
```

