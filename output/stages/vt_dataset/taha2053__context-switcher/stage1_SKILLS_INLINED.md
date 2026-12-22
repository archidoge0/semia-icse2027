---
name: context-switcher
version: 1.0.0
description: Switches OpenClaw between life modes (Work/Focus, Personal, Creative, Do Not Disturb). Triggered by natural language or calendar events. Each mode reshapes notification filtering, memory surface, response style, and auto-restores when the session ends.
homepage: https://github.com/Taha2053/context-switcher
metadata:
  clawdbot:
    emoji: "🎯"
    requires:
      env: []
    files:
      - "scripts/*"
      - "modes/*"
---

# Context Switcher

A skill that shifts your entire OpenClaw experience based on the mode of life you're in. Not just a label — each mode reshapes priorities, filters notifications, loads the right memory, and auto-restores when the session ends.

---

## External Endpoints

| Endpoint | Purpose | Data Sent |
|---|---|---|
| None | This skill is fully local | Nothing leaves your machine |

This skill does not call any external APIs. All state is stored locally in `~/.openclaw/skills/context-switcher/`.

---

## Security & Privacy

- **No external calls.** Zero data is sent outside your machine.
- **No credentials required.** No API keys, tokens, or env vars needed.
- **Local state only.** Mode state is written to `current-context.json` on your local filesystem.
- **Notification control** relies on OpenClaw's built-in notification layer — no third-party access.
- **Calendar reading** uses OpenClaw's existing calendar integration if connected — this skill does not add new calendar permissions.

> **Trust Statement:** This skill operates entirely on your local machine. No data is transmitted to any external service. Install with confidence.

---

## Model Invocation Note

This skill may be invoked autonomously by OpenClaw when a trigger phrase is detected in your messages, or when a calendar event title matches a known mode keyword. You can disable auto-invocation at any time by saying "turn off context-switcher auto-trigger".

---

## Modes

### 🧠 Work / Focus

**Trigger phrases:** "work mode", "focus mode", "I need to focus", "starting deep work", "heads down", "switch to work"

**Behavior:**
- Mute all non-urgent notifications (personal messages, social, news)
- Surface today's work tasks, open threads, and meeting schedule from `modes/work.md`
- Load work memory: current projects, deadlines, blockers, team context
- Respond concisely — task-oriented, no small talk, bullet points are fine
- Proactively flag time conflicts or approaching deadlines if detected
- Set auto-restore timer to next calendar event end time, or user-specified duration

**Auto-trigger from calendar:** event titles containing "standup", "sprint", "review", "interview", "deadline", "sync", "planning"

---

### 🏠 Personal

**Trigger phrases:** "personal mode", "personal time", "I'm off the clock", "home mode", "family time", "done for the day"

**Behavior:**
- Mute work-related notifications (work Slack, GitHub, work email)
- Surface personal tasks: errands, upcoming events, health goals from `modes/personal.md`
- Load personal memory: household tasks, personal goals, important people
- Respond warmly and conversationally — no corporate tone
- Do not proactively surface work items unless explicitly asked

**Auto-trigger from calendar:** event titles containing "gym", "dinner", "family", "personal", "vacation", "appointment", "errand"

---

### 🎨 Creative

**Trigger phrases:** "creative mode", "creative session", "I'm creating", "brainstorm mode", "ideation time", "let's build"

**Behavior:**
- Mute all notifications — zero interruptions
- Surface creative context from `modes/creative.md`: active projects, saved ideas, references
- Load creative memory: current projects, style notes, open creative loops
- Respond expansively — "yes, and..." style, encourage tangents and exploration
- Never filter or critique ideas unless explicitly asked
- Offer unexpected connections and lateral thinking prompts

**Auto-trigger from calendar:** event titles containing "writing", "design", "recording", "art", "brainstorm", "creative", "draft"

---

### 🔕 Do Not Disturb

**Trigger phrases:** "DND", "do not disturb", "going dark", "don't bother me", "full silence", "leave me alone"

**Behavior:**
- Mute ALL notifications without exception
- Do not proactively surface anything
- Only respond if directly addressed by name or keyword
- Log all incoming messages and tasks silently to `snapshots/dnd-log.json` for review on exit
- No auto-restore unless user sets an explicit timer

**Auto-trigger from calendar:** event titles containing "blocked", "deep work", "no meetings", "offline", "focus block", "DND"

---

## Switching Logic

When a context switch is detected (via phrase or calendar):

1. **Identify target mode** from trigger phrase or calendar event title
2. **Save current state** — snapshot active memory focus to `snapshots/pre-switch-state.json`
3. **Apply mode profile** — load the correct `modes/*.md`, apply notification rules, set response style
4. **Confirm switch** with a brief, mode-appropriate message (see Confirmation Messages below)
5. **Set auto-restore** — use calendar event end time, or ask user for duration if unclear
6. **On restore** — un-mute, reload previous state, deliver catch-up summary

---

## Confirmation Messages

Short and mode-appropriate:

- **Work/Focus:** "Focus mode on. Notifications muted. Here's what needs your attention: [task summary]. I'll restore at [time]."
- **Personal:** "Personal mode on. Work notifications paused. Here's your afternoon: [personal summary]."
- **Creative:** "Creative mode. Silence on. Let's build something. What are we working on?"
- **DND:** "DND on. I'll log everything. See you on the other side."

---

## Auto-Restore

When a session ends (timer fires or calendar event ends):

1. Un-mute notifications and restore previous memory context
2. Deliver a brief "while you were away" summary — messages received, tasks that came in, anything time-sensitive
3. Ask if user wants to stay in current mode or switch back

---

## Example Interactions

```
"Switch to focus mode for 2 hours"
→ Mutes notifications, surfaces work tasks, sets 2hr restore timer

"Creative mode — working on my novel"
→ Loads creative memory, silences everything, responds expansively

"DND until my next meeting"
→ Reads calendar, sets restore to next event start, full silence

"Personal time, I'm done for the day"
→ Pauses work channels, surfaces evening personal tasks

"What mode am I in?"
→ Reports current mode, time active, scheduled restore

"Exit focus mode early"
→ Restores previous state, delivers catch-up summary
```

---

## File Structure

```
context-switcher/
├── SKILL.md                          ← You are here
├── README.md                         ← Install guide
├── current-context.json              ← Live mode state tracker
├── modes/
│   ├── work.md                       ← Customize your work profile
│   ├── personal.md                   ← Customize your personal profile
│   └── creative.md                   ← Customize your creative profile
├── scripts/
│   ├── switch.sh                     ← Core switching logic
│   ├── restore.sh                    ← Auto-restore handler
│   └── summarize.sh                  ← Catch-up summary generator
└── snapshots/
    ├── pre-switch-state.json         ← State saved before each switch
    └── dnd-log.json                  ← Messages logged during DND
```

---

## Setup

On first run, OpenClaw will prompt you to:

1. Customize each mode profile in `modes/*.md` — add your actual projects, priorities, and people
2. Set default durations per mode (fallback if no calendar event found)
3. Optionally connect your calendar for auto-trigger support

You can re-run setup at any time by saying: "reconfigure context-switcher".

## [Additional Markdown]

### README.md

# 🎯 context-switcher

> Switch your AI assistant's entire behavior based on the mode of life you're in.

![ClawHub](https://img.shields.io/badge/ClawHub-skill-blue)
![Version](https://img.shields.io/badge/version-1.0.0-green)
![No External Calls](https://img.shields.io/badge/external%20calls-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## Install

```bash
clawhub install context-switcher
```

Or manually copy this folder to `~/.openclaw/skills/context-switcher/` and restart OpenClaw.

---

## What It Does

When you switch modes, OpenClaw doesn't just change a label — it reshapes everything:

| Mode | Notifications | Memory Loaded | Response Style |
|------|--------------|---------------|----------------|
| 🧠 Work/Focus | Personal muted | Tasks, projects, deadlines | Concise, task-first |
| 🏠 Personal | Work muted | Errands, goals, people | Warm, conversational |
| 🎨 Creative | All muted | Projects, inspiration, ideas | Expansive, yes-and |
| 🔕 Do Not Disturb | All muted | Nothing surfaced | Silent, logs only |

---

## How to Trigger It

Just say it naturally in any message:

```
"Switch to focus mode"
"Personal time, I'm done for the day"
"Creative mode — working on my novel"
"DND until my next meeting"
"Going dark for 2 hours"
"I need to focus"
```

Or it triggers automatically from **calendar event titles** — words like "standup", "family dinner", "writing session", or "deep work" will auto-activate the matching mode.

---

## Customize Your Modes

Edit the files in `modes/` to make each mode personal to you:

- `modes/work.md` — your projects, team, weekly priorities
- `modes/personal.md` — your goals, errands, important people
- `modes/creative.md` — your active projects, inspiration sources

The more you fill these in, the smarter each mode becomes.

---

## Auto-Restore

OpenClaw automatically restores your previous state when:
- A calendar event ends
- A timer you set expires (e.g. "focus mode for 90 minutes")
- You say "exit [mode] mode" or "restore"

On restore, you get a brief catch-up summary of what came in while you were in the session.

---

## Security

This skill is **100% local**. No data is sent to any external service. No API keys required. All state lives in `~/.openclaw/skills/context-switcher/`.

See the `External Endpoints` and `Security & Privacy` sections in `SKILL.md` for full details.

---

## File Structure

```
context-switcher/
├── SKILL.md                    ← Core skill instructions
├── README.md                   ← This file
├── current-context.json        ← Live mode state
├── modes/
│   ├── work.md                 ← Customize work mode
│   ├── personal.md             ← Customize personal mode
│   └── creative.md             ← Customize creative mode
├── scripts/
│   ├── switch.sh               ← Core switching logic
│   ├── restore.sh              ← Auto-restore handler
│   └── summarize.sh            ← Session summary generator
└── snapshots/
    ├── pre-switch-state.json   ← State saved before each switch
    └── dnd-log.json            ← Messages logged during DND
```

---

## License

MIT — use freely, modify, share.

---

## Contributing

Found a bug or have an idea? Open an issue or PR on GitHub. This skill is intentionally minimal — improvements should stay lightweight and local-first.

### creative.md

# Creative Mode Profile

Edit this file to personalize your Creative mode.

---

## Active Creative Projects
- 

## Inspiration Sources
<!-- References, people whose work you admire, mood boards -->
- 

## Creative Goals This Month
- 

## Mute Everything
true

## Default Duration
2 hours

## Response Style
Expansive, exploratory, encouraging. Say "yes, and" a lot. Never shut down an idea.
Offer unexpected angles. Ask generative questions.

### personal.md

# Personal Mode Profile

Edit this file to personalize your Personal mode.

---

## Personal Goals
<!-- Health, relationships, hobbies, finances -->
- 

## Regular Personal Tasks
- 

## Important People
<!-- Family, friends, key relationships -->
- 

## Mute in Personal Mode
- Work Slack
- Work email
- GitHub notifications

## Default Duration
Until next morning

## Response Style
Warm, conversational, human. No corporate tone.

### work.md

# Work Mode Profile

Edit this file to personalize your Work/Focus mode. OpenClaw reads this every time Work mode activates.

---

## Active Projects
<!-- Your current work projects -->
- 

## Team Context
<!-- Names, roles, or ongoing threads to keep in mind -->
- 

## This Week's Priorities
1. 
2. 
3. 

## Tools to Surface
- Email (work)
- Calendar
- GitHub / Linear / Jira
- Slack (work channels only)

## Mute in Work Mode
- Personal messages
- Social media
- News

## Default Duration
90 minutes

## Response Style
Concise, task-oriented. Skip small talk. Flag blockers proactively. Bullet points are fine.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "taha2053",
  "slug": "context-switcher",
  "displayName": "context-switcher",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771586225961,
    "commit": "https://github.com/openclaw/skills/commit/1081996eb3fdb54c709f81e733105c5aa31b5f90"
  },
  "history": []
}
```

### current-context.json

```json
{
  "current_mode": null,
  "previous_mode": null,
  "activated_at": null,
  "restore_at": null,
  "restore_trigger": null,
  "duration_minutes": "",
  "muted_channels": [],
  "session_notes": ""
}
```

### restore.sh

```shell
#!/usr/bin/env bash
# SECURITY MANIFEST:
#   Environment variables accessed: none
#   External endpoints called: none
#   Local files read: current-context.json, snapshots/pre-switch-state.json, snapshots/dnd-log.json
#   Local files written: current-context.json

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONTEXT_FILE="$SKILL_DIR/current-context.json"
SNAPSHOTS_DIR="$SKILL_DIR/snapshots"
DND_LOG="$SNAPSHOTS_DIR/dnd-log.json"
PRE_SWITCH="$SNAPSHOTS_DIR/pre-switch-state.json"

# Check if there's an active context to restore from
if [[ ! -f "$CONTEXT_FILE" ]]; then
  echo "No active context found. Nothing to restore." >&2
  exit 0
fi

# Read current mode safely
if command -v python3 &>/dev/null; then
  CURRENT_MODE=$(python3 -c "
import json, sys
try:
    with open('$CONTEXT_FILE') as f:
        data = json.load(f)
    print(data.get('current_mode', 'unknown'))
except Exception as e:
    print('unknown')
")
else
  CURRENT_MODE="unknown"
fi

echo "Restoring from $CURRENT_MODE mode..."

# Restore previous state if snapshot exists
if [[ -f "$PRE_SWITCH" ]]; then
  cp "$PRE_SWITCH" "$CONTEXT_FILE"
  echo "Previous context restored."
else
  # No snapshot — reset to null state
  cat > "$CONTEXT_FILE" <<EOF
{
  "current_mode": null,
  "previous_mode": "$CURRENT_MODE",
  "activated_at": null,
  "restore_at": null,
  "restore_trigger": null,
  "muted_channels": [],
  "session_notes": ""
}
EOF
fi

# If restoring from DND, show log of what came in
if [[ "$CURRENT_MODE" = "dnd" && -f "$DND_LOG" ]]; then
  echo ""
  echo "📋 While you were in DND, here's what came in:"
  cat "$DND_LOG"
  # Clear the log after showing
  echo "[]" > "$DND_LOG"
fi

echo ""
echo "✅ Restored. Notifications re-enabled. Welcome back."

exit 0
```

### summarize.sh

```shell
#!/usr/bin/env bash
# SECURITY MANIFEST:
#   Environment variables accessed: none
#   External endpoints called: none
#   Local files read: current-context.json, snapshots/dnd-log.json
#   Local files written: none

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONTEXT_FILE="$SKILL_DIR/current-context.json"
DND_LOG="$SKILL_DIR/snapshots/dnd-log.json"

if [[ ! -f "$CONTEXT_FILE" ]]; then
  echo "No active session found."
  exit 0
fi

if command -v python3 &>/dev/null; then
  python3 -c "
import json, sys
from datetime import datetime, timezone

try:
    with open('$CONTEXT_FILE') as f:
        ctx = json.load(f)
except Exception:
    print('Could not read context file.')
    sys.exit(0)

mode = ctx.get('current_mode', 'unknown')
activated = ctx.get('activated_at')
restore = ctx.get('restore_at')

print('Session Summary')
print('Mode: ' + str(mode))

if activated:
    try:
        start = datetime.fromisoformat(activated.replace('Z', '+00:00'))
        now = datetime.now(timezone.utc)
        elapsed = now - start
        minutes = int(elapsed.total_seconds() / 60)
        print('Active for: ' + str(minutes) + ' minutes')
    except Exception:
        pass

if restore:
    print('Scheduled restore: ' + str(restore))
"
fi

if [[ -f "$DND_LOG" ]]; then
  LOG_SIZE=$(wc -c < "$DND_LOG")
  if [[ "$LOG_SIZE" -gt 5 ]]; then
    echo ""
    echo "Logged during session:"
    cat "$DND_LOG"
  fi
fi

exit 0
```

### switch.sh

```shell
#!/usr/bin/env bash
# SECURITY MANIFEST:
#   Environment variables accessed: none
#   External endpoints called: none
#   Local files read: modes/*.md, current-context.json
#   Local files written: current-context.json, snapshots/pre-switch-state.json

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONTEXT_FILE="$SKILL_DIR/current-context.json"
SNAPSHOTS_DIR="$SKILL_DIR/snapshots"
MODES_DIR="$SKILL_DIR/modes"

# Validate argument
if [[ $# -lt 1 ]]; then
  echo "Usage: switch.sh <mode> [duration_minutes]" >&2
  exit 1
fi

# Sanitize mode input — only allow known values
RAW_MODE="$1"
SAFE_MODE=$(printf '%s' "$RAW_MODE" | tr '[:upper:]' '[:lower:]' | tr -cd '[:alnum:]_-')

case "$SAFE_MODE" in
  work|focus|work_focus)
    MODE="work"
    MODE_FILE="$MODES_DIR/work.md"
    EMOJI="🧠"
    ;;
  personal|home|personal_time)
    MODE="personal"
    MODE_FILE="$MODES_DIR/personal.md"
    EMOJI="🏠"
    ;;
  creative|brainstorm|ideation)
    MODE="creative"
    MODE_FILE="$MODES_DIR/creative.md"
    EMOJI="🎨"
    ;;
  dnd|donotdisturb|do_not_disturb|silent)
    MODE="dnd"
    MODE_FILE=""
    EMOJI="🔕"
    ;;
  *)
    echo "Unknown mode: $SAFE_MODE. Valid modes: work, personal, creative, dnd" >&2
    exit 1
    ;;
esac

# Sanitize optional duration argument
DURATION_MINUTES=""
if [[ $# -ge 2 ]]; then
  RAW_DURATION="$2"
  # Only allow positive integers
  if [[ "$RAW_DURATION" =~ ^[0-9]+$ ]]; then
    DURATION_MINUTES="$RAW_DURATION"
  else
    echo "Invalid duration: must be a positive integer (minutes)" >&2
    exit 1
  fi
fi

# Create snapshots dir if needed
mkdir -p "$SNAPSHOTS_DIR"

# Save current state before switching
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

if [[ -f "$CONTEXT_FILE" ]]; then
  cp "$CONTEXT_FILE" "$SNAPSHOTS_DIR/pre-switch-state.json"
fi

# Calculate restore time if duration provided
RESTORE_AT=""
if [[ -n "$DURATION_MINUTES" ]]; then
  if command -v python3 &>/dev/null; then
    RESTORE_AT=$(python3 -c "
from datetime import datetime, timedelta, timezone
now = datetime.now(timezone.utc)
restore = now + timedelta(minutes=int('$DURATION_MINUTES'))
print(restore.strftime('%Y-%m-%dT%H:%M:%SZ'))
")
  fi
fi

# Write new context state
cat > "$CONTEXT_FILE" <<EOF
{
  "current_mode": "$MODE",
  "emoji": "$EMOJI",
  "activated_at": "$TIMESTAMP",
  "restore_at": "$RESTORE_AT",
  "restore_trigger": "$([ -n "$DURATION_MINUTES" ] && echo "timer_${DURATION_MINUTES}min" || echo "manual_or_calendar")",
  "duration_minutes": "$DURATION_MINUTES",
  "muted_channels": $([ "$MODE" = "dnd" ] && echo '["all"]' || ([ "$MODE" = "creative" ] && echo '["all"]' || ([ "$MODE" = "work" ] && echo '["personal","social","news"]' || echo '["work_slack","work_email","github"]'))),
  "session_notes": ""
}
EOF

# Output confirmation for OpenClaw to relay to user
echo "$EMOJI Switched to $MODE mode."

if [[ -n "$DURATION_MINUTES" ]]; then
  echo "Auto-restore in ${DURATION_MINUTES} minutes (at ${RESTORE_AT})."
fi

if [[ -n "$MODE_FILE" && -f "$MODE_FILE" ]]; then
  echo ""
  echo "Loading your $MODE profile..."
  cat "$MODE_FILE"
fi

exit 0
```

