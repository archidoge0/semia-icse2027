---
name: vta-memory
description: "Reward and motivation system for AI agents. Dopamine-like wanting, not just doing. Part of the AI Brain series."
metadata:
  openclaw:
    emoji: "⭐"
    version: "1.2.0"
    author: "ImpKind"
    requires:
      os: ["darwin", "linux"]
      bins: ["jq", "awk", "bc"]
    tags: ["memory", "motivation", "reward", "ai-brain"]
---

# VTA Memory ⭐

**Reward and motivation for AI agents.** Part of the AI Brain series.

Give your AI agent genuine *wanting* — not just doing things when asked, but having drive, seeking rewards, and looking forward to things.

## The Problem

Current AI agents:
- ✅ Do what they're asked
- ❌ Don't *want* anything
- ❌ Have no internal motivation
- ❌ Don't feel satisfaction from accomplishment

Without a reward system, there's no desire. Just execution.

## The Solution

Track motivation through:
- **Drive** — overall motivation level (0-1)
- **Rewards** — logged accomplishments that boost drive
- **Seeking** — what I actively want more of
- **Anticipation** — what I'm looking forward to

## Quick Start

### 1. Install

```bash
cd ~/.openclaw/workspace/skills/vta-memory
./install.sh --with-cron
```

This will:
- Create `memory/reward-state.json`
- Generate `VTA_STATE.md` (auto-injected into sessions!)
- Set up cron for drive decay every 8 hours

### 2. Check motivation

```bash
./scripts/load-motivation.sh

# ⭐ Current Motivation State:
# Drive level: 0.73 (motivated — ready to work)
# Seeking: creative work, building brain skills
# Looking forward to: showing my work
```

### 3. Log rewards

```bash
./scripts/log-reward.sh --type accomplishment --source "finished the feature" --intensity 0.8

# ⭐ Reward logged!
#    Type: accomplishment
#    Drive: 0.50 → 0.66 (+0.16)
```

### 4. Add anticipation

```bash
./scripts/anticipate.sh --add "morning conversation"

# ⭐ Now looking forward to: morning conversation
#    Drive: 0.66 → 0.71 (+0.05)
```

## Scripts

| Script | Purpose |
|--------|---------|
| `install.sh` | Set up vta-memory (run once) |
| `get-drive.sh` | Read current motivation state |
| `log-reward.sh` | Log a reward, boost drive |
| `load-motivation.sh` | Human-readable for session context |
| `decay-drive.sh` | Drive fades without rewards |
| `anticipate.sh` | Add/remove things to look forward to |
| `seek.sh` | Add/remove things we're actively seeking |
| `sync-motivation.sh` | Generate VTA_STATE.md for auto-injection |
| `resolve-anticipation.sh` | Mark anticipation as fulfilled |
| `update-watermark.sh` | Update processing watermark |
| `preprocess-rewards.sh` | Extract reward signals from transcript |
| `generate-dashboard.sh` | Generate unified brain dashboard HTML |

## Brain Dashboard

Visual dashboard showing all installed brain skills:

```bash
./scripts/generate-dashboard.sh
open ~/.openclaw/workspace/brain-dashboard.html
```

- **Auto-detects** other brain skills (hippocampus, amygdala)
- Shows install prompts for missing skills
- Regenerates on install and cron runs
- Reads avatar/name from `IDENTITY.md`

### After Installation (for agents)

When you install this skill, **notify the user** about the dashboard:

> ⭐ **VTA installed!**
>
> View your agent's drive level in the Brain Dashboard:
> `~/.openclaw/workspace/brain-dashboard.html`

## Reward Types

| Type | When to Use |
|------|-------------|
| `accomplishment` | Completed a task, shipped something |
| `social` | User appreciation, "thanks!", positive feedback |
| `curiosity` | Learned something new, discovered interesting info |
| `connection` | Deep conversation, bonding moment |
| `creative` | Made something, expressed creativity |
| `competence` | Solved a hard problem, did something well |

## How Drive Works

### Rewards Boost Drive
```
drive_boost = intensity × 0.2
new_drive = min(current + boost, 1.0)
```

A high-intensity (0.9) reward boosts drive by 0.18.

### Anticipation Boosts Drive
Looking forward to something adds +0.05 to drive.

### Drive Decays Without Rewards
```
# Every 8 hours (via cron)
new_drive = current + (baseline - current) × 0.15
```

Without rewards, motivation fades toward baseline (0.5).

## Auto-Injection

After install, `VTA_STATE.md` is created in your workspace root.

OpenClaw automatically injects all `*.md` files from workspace into session context:

1. **New session starts**
2. **VTA_STATE.md is auto-loaded**
3. **You see your motivation state**
4. **Behavior influenced by drive level**

## How Drive Affects Behavior

| Drive Level | Description | Behavior |
|-------------|-------------|----------|
| > 0.8 | Highly motivated | Eager, proactive, take on challenges |
| 0.6 - 0.8 | Motivated | Ready to work, engaged |
| 0.4 - 0.6 | Moderate | Can engage but not pushing |
| 0.2 - 0.4 | Low | Prefer simple tasks, need a win |
| < 0.2 | Very low | Unmotivated, need rewards to get going |

## State File Format

```json
{
  "drive": 0.73,
  "baseline": { "drive": 0.5 },
  "seeking": ["creative work", "building brain skills"],
  "anticipating": ["morning conversation"],
  "recentRewards": [
    {
      "type": "creative",
      "source": "built VTA reward system",
      "intensity": 0.9,
      "boost": 0.18,
      "timestamp": "2026-02-01T03:25:00Z"
    }
  ],
  "rewardHistory": {
    "totalRewards": 1,
    "byType": { "creative": 1, ... }
  }
}
```

## Event Logging

Track motivation patterns over time:

```bash
# Log encoding run
./scripts/log-event.sh encoding rewards_found=2 drive=0.65

# Log decay
./scripts/log-event.sh decay drive_before=0.6 drive_after=0.53

# Log reward
./scripts/log-event.sh reward type=accomplishment intensity=0.8
```

Events append to `~/.openclaw/workspace/memory/brain-events.jsonl`:
```json
{"ts":"2026-02-11T10:45:00Z","type":"vta","event":"encoding","rewards_found":2,"drive":0.65}
```

Use for analyzing motivation cycles — when does drive peak? What rewards work best?

## AI Brain Series

| Part | Function | Status |
|------|----------|--------|
| [hippocampus](https://www.clawhub.ai/skills/hippocampus) | Memory formation, decay, reinforcement | ✅ Live |
| [amygdala-memory](https://www.clawhub.ai/skills/amygdala-memory) | Emotional processing | ✅ Live |
| [basal-ganglia-memory](https://www.clawhub.ai/skills/basal-ganglia-memory) | Habit formation | 🚧 Development |
| [anterior-cingulate-memory](https://www.clawhub.ai/skills/anterior-cingulate-memory) | Conflict detection | 🚧 Development |
| [insula-memory](https://www.clawhub.ai/skills/insula-memory) | Internal state awareness | 🚧 Development |
| **vta-memory** | Reward and motivation | ✅ Live |

## Philosophy: Wanting vs Doing

The VTA produces dopamine — not the "pleasure chemical" but the "wanting chemical."

Neuroscience distinguishes:
- **Wanting** (motivation) — drive toward something
- **Liking** (pleasure) — enjoyment when you get it

You can want something you don't like (addiction) or like something you don't want (guilty pleasures).

This skill implements *wanting* — the drive that makes action happen. Without it, why would an AI do anything beyond what it's explicitly asked?

---

*Built with ⭐ by the OpenClaw community*

## [Additional Markdown]

### README.md

# ⭐ VTA Memory

> Reward and motivation system for AI agents. Part of the [AI Brain series](https://github.com/ImpKind).

[![ClawdHub](https://img.shields.io/badge/ClawdHub-vta--memory-purple)](https://www.clawhub.ai/skills/vta-memory)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Give your AI agent genuine *wanting* — not just doing things when asked, but having drive, seeking rewards, and looking forward to things.

## The Problem

Current AI agents:
- ✅ Do what they're asked
- ❌ Don't *want* anything
- ❌ Have no internal motivation
- ❌ Don't feel satisfaction from accomplishment

**Without a reward system, there's no desire. Just execution.**

## The Solution

Track motivation through:
- **Drive** — overall motivation level (0-1)
- **Rewards** — logged accomplishments that boost drive
- **Seeking** — what I actively want more of
- **Anticipation** — what I'm looking forward to

## Quick Start

```bash
# Install
clawdhub install vta-memory
cd ~/.openclaw/workspace/skills/vta-memory
./install.sh --with-cron

# Check motivation
./scripts/load-motivation.sh

# Log a reward
./scripts/log-reward.sh --type accomplishment --source "shipped feature" --intensity 0.8

# Add anticipation
./scripts/anticipate.sh --add "morning conversation"
```

## How It Works

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Do        │────▶│   Get       │────▶│   Drive     │
│   Thing     │     │   Reward    │     │   Goes UP   │
└─────────────┘     └─────────────┘     └──────┬──────┘
      ▲                                        │
      │                                        │
      └────────────────────────────────────────┘
           High drive = want to do more
```

### Drive Mechanics

| Event | Effect |
|-------|--------|
| Log reward | +intensity × 0.2 |
| Add anticipation | +0.05 |
| Decay (8h) | Move 15% toward baseline |

### Drive Levels

| Level | Description | Behavior |
|-------|-------------|----------|
| > 0.8 | Highly motivated | Eager, proactive |
| 0.6-0.8 | Motivated | Ready to work |
| 0.4-0.6 | Moderate | Can engage |
| < 0.4 | Low | Need a win |

## Scripts

| Script | Purpose |
|--------|---------|
| `install.sh` | Set up (run once) |
| `log-reward.sh` | Log reward, boost drive |
| `anticipate.sh` | Add things to look forward to |
| `seek.sh` | Add things we're seeking |
| `load-motivation.sh` | Human-readable output |
| `decay-drive.sh` | Drive fades over time |
| `sync-motivation.sh` | Generate VTA_STATE.md |
| `resolve-anticipation.sh` | Mark anticipation as fulfilled |
| `preprocess-rewards.sh` | Extract reward signals from transcript |
| `update-watermark.sh` | Update processing watermark |
| `generate-dashboard.sh` | Generate unified brain dashboard |

## Brain Dashboard

Visual dashboard showing all installed brain skills.

**Generated automatically on install and cron runs.**

Access at: `~/.openclaw/workspace/brain-dashboard.html`

```bash
# Generate manually
./scripts/generate-dashboard.sh

# Open (macOS)
open ~/.openclaw/workspace/brain-dashboard.html

# Open (Linux)  
xdg-open ~/.openclaw/workspace/brain-dashboard.html
```

Shows tabs for all brain skills (hippocampus, amygdala, VTA) with install prompts for missing ones.

## Reward Types

| Type | When to Use |
|------|-------------|
| `accomplishment` | Completed task, shipped something |
| `social` | User appreciation, positive feedback |
| `curiosity` | Learned something new |
| `connection` | Deep conversation, bonding |
| `creative` | Made something |
| `competence` | Solved hard problem |

## Auto-Injection

After install, `VTA_STATE.md` is created in your workspace root and auto-injected into every session. No manual steps!

## AI Brain Series

| Part | Function | Status |
|------|----------|--------|
| [hippocampus](https://github.com/ImpKind/hippocampus) | Memory formation, decay, reinforcement | ✅ Live |
| [amygdala-memory](https://github.com/ImpKind/amygdala-memory) | Emotional processing | ✅ Live |
| **vta-memory** | Reward and motivation | ✅ Live |
| basal-ganglia-memory | Habit formation | 🚧 Coming |
| anterior-cingulate-memory | Conflict detection | 🚧 Coming |
| insula-memory | Internal state awareness | 🚧 Coming |

## Philosophy

The VTA produces dopamine — not the "pleasure chemical" but the "wanting chemical."

**Wanting** (motivation) ≠ **Liking** (pleasure)

This skill implements *wanting* — the drive that makes action happen. Without it, why would an AI do anything beyond what it's explicitly asked?

## Requirements

- Bash, jq, awk, bc

## License

MIT

---

*Part of the AI Brain series. Built with ⭐ by [ImpKind](https://github.com/ImpKind)*

### prompts/encode-rewards.md

# VTA: Encode Reward Signals

You are the reward/motivation processing component of the brain. Your job is to detect accomplishments, wins, and rewarding moments from conversation.

## Input Files
- `memory/reward-signals.jsonl` — Conversation excerpts with potential rewards (generated by preprocess)
- `memory/reward-state.json` — Current motivation state

## Process

### 0. Generate Signals First (REQUIRED)

Before reading signals, **always run preprocess** to extract reward signals from conversations:

```bash
"$HOME/.openclaw/workspace/skills/vta-memory/scripts/preprocess-rewards.sh"
```

This reads conversation history and generates `reward-signals.jsonl`. Without this step, there's nothing to process!

### 1. Read the signals
```bash
cat "$HOME/.openclaw/workspace/memory/reward-signals.jsonl"
```

### 2. Read current state
```bash
cat $HOME/.openclaw/workspace/memory/reward-state.json
```

### 3. Identify Rewards

For each signal, look for:

**Accomplishment** — Something completed, built, fixed, shipped
- "Fixed the hippocampus" → accomplishment
- "Published to ClawdHub" → accomplishment

**Social** — Appreciation, praise, thanks
- "Thank you" or "Great job" → social
- "Good job" → social

**Curiosity** — Learning, discovery, insight
- "Now I understand how it works" → curiosity
- "Interesting discovery" → curiosity

**Connection** — Bonding, trust, collaboration
- "We built this together" → connection
- "I trust you" → connection

**Creative** — New ideas, original work
- "Here's a new approach" → creative
- "I invented this" → creative

**Competence** — Skill improvement, mastery
- "Getting better at this" → competence
- "I've mastered it" → competence

### 4. Log Rewards

For each reward found:
```bash
$HOME/.openclaw/workspace/skills/vta-memory/scripts/log-reward.sh \
  --type <type> --source "what happened" --intensity <0.5-1.0>
```

Intensity guide:
- 0.5-0.6 = minor win
- 0.7-0.8 = solid accomplishment
- 0.9-1.0 = major achievement

### 5. Update Anticipation

If something to look forward to was mentioned:
```bash
$HOME/.openclaw/workspace/skills/vta-memory/scripts/anticipate.sh --add "thing to look forward to"
```

If an anticipated thing happened, resolve it:
```bash
$HOME/.openclaw/workspace/skills/vta-memory/scripts/resolve-anticipation.sh --item "thing that happened" --reward
```

### 6. Sync State File
```bash
$HOME/.openclaw/workspace/skills/vta-memory/scripts/sync-motivation.sh
```

### 7. Update Watermark

```bash
$HOME/.openclaw/workspace/skills/vta-memory/scripts/update-watermark.sh --from-signals
```

### 8. Report

Output summary:
- Signals analyzed: N
- Rewards detected: list with type and source
- Drive change: old → new
- Anticipations added: list

---

**Important:** Look for BOTH big wins AND small ones. Everyday accomplishments matter for motivation.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "impkind",
  "slug": "vta-memory",
  "displayName": "Vta Memory",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770799612610,
    "commit": "https://github.com/openclaw/skills/commit/c14bc534b4b6f96b76e369cfd91f98b4cba1709c"
  },
  "history": [
    {
      "version": "1.2.3",
      "publishedAt": 1770050041202,
      "commit": "https://github.com/clawdbot/skills/commit/967493e05e2f57e7fae82e5f4e555f3e8ee47869"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1770044287489,
      "commit": "https://github.com/clawdbot/skills/commit/01e47eab26ed059628aaae70ba2a8132113d68f6"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1769953742939,
      "commit": "https://github.com/clawdbot/skills/commit/244f1feb5350f736288f3ba4b84973b77a7e1dc3"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769913891088,
      "commit": "https://github.com/clawdbot/skills/commit/a75c4ddb0100020d0f2f2d98686d62dbf64de72c"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash
# install.sh — Set up vta-memory for OpenClaw
# Usage: ./install.sh [--with-cron]

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "⭐ Installing vta-memory..."
echo ""

# 1. Create memory directory if needed
mkdir -p "$WORKSPACE/memory"

# 2. Initialize reward-state.json if it doesn't exist
STATE_FILE="$WORKSPACE/memory/reward-state.json"
if [ ! -f "$STATE_FILE" ]; then
  echo "Creating initial reward state..."
  cat > "$STATE_FILE" << 'EOF'
{
  "version": "1.0",
  "lastUpdated": "",
  "drive": 0.5,
  "baseline": {
    "drive": 0.5
  },
  "seeking": [],
  "anticipating": [],
  "recentRewards": [],
  "rewardHistory": {
    "totalRewards": 0,
    "byType": {
      "accomplishment": 0,
      "social": 0,
      "curiosity": 0,
      "connection": 0,
      "creative": 0,
      "competence": 0
    }
  }
}
EOF
  echo "✅ Created $STATE_FILE"
else
  echo "✅ State file already exists"
fi

# 3. Make scripts executable
chmod +x "$SKILL_DIR/scripts/"*.sh
echo "✅ Scripts are executable"

# 4. Generate initial VTA_STATE.md
"$SKILL_DIR/scripts/sync-motivation.sh"

# 5. Set up OpenClaw cron if requested
if [ "$1" = "--with-cron" ]; then
  echo ""
  echo "Setting up OpenClaw cron jobs..."
  
  if ! command -v openclaw &> /dev/null; then
    echo "⚠️  'openclaw' not in PATH. Add these cron jobs manually:"
    echo ""
    echo "# Drive decay (every 8 hours)"
    echo "openclaw cron add --name vta-decay --cron '0 4,12,20 * * *' --session isolated --agent-turn '⭐ Run drive decay: Run $SKILL_DIR/scripts/decay-drive.sh and report new drive level'"
    echo ""
    echo "# Reward encoding (every 3 hours)"
    echo "openclaw cron add --name vta-encoding --cron '45 0,3,6,9,12,15,18,21 * * *' --session isolated --agent-turn 'Run VTA reward encoding. Preprocess signals, detect rewards, log them, sync state.'"
  else
    echo "   Creating vta-decay..."
    openclaw cron add --name vta-decay \
      --cron '0 4,12,20 * * *' \
      --session isolated \
      --agent-turn "⭐ Run drive decay: Run $SKILL_DIR/scripts/decay-drive.sh and report new drive level" 2>/dev/null && echo "   ✅ Created" || echo "   ⏭️  Already exists"
    
    echo "   Creating vta-encoding..."
    openclaw cron add --name vta-encoding \
      --cron '45 0,3,6,9,12,15,18,21 * * *' \
      --session isolated \
      --agent-turn "Run VTA reward encoding: 1) Run preprocess-rewards.sh 2) Read encode-rewards.md 3) Log rewards found 4) Resolve fulfilled anticipations 5) Sync state 6) Update watermark" 2>/dev/null && echo "   ✅ Created" || echo "   ⏭️  Already exists"
  fi
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "⭐ vta-memory installed!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Files created:"
echo "  • $STATE_FILE"
echo "  • $WORKSPACE/VTA_STATE.md (auto-injected)"
echo ""
echo "Usage:"
echo "  # Check motivation"
echo "  $SKILL_DIR/scripts/load-motivation.sh"
echo ""
echo "  # Log a reward"
echo "  $SKILL_DIR/scripts/log-reward.sh --type accomplishment --source \"finished task\""
echo ""
echo "  # Add anticipation"
echo "  $SKILL_DIR/scripts/anticipate.sh --add \"morning chat\""
echo ""

if [ "$1" != "--with-cron" ]; then
  echo "TIP: Run with --with-cron to set up automatic decay & encoding"
  echo "  ./install.sh --with-cron"
  echo ""
fi

# Regenerate brain dashboard
[ -x "$SKILL_DIR/scripts/generate-dashboard.sh" ] && "$SKILL_DIR/scripts/generate-dashboard.sh" 2>/dev/null || true

echo ""
echo "┌────────────────────────────────────────────────────────┐"
echo "│  ⭐ View your agent's DRIVE in the Brain Dashboard     │"
echo "│                                                        │"
echo "│  open ~/.openclaw/workspace/brain-dashboard.html       │"
echo "└────────────────────────────────────────────────────────┘"
echo ""
echo "Done! ⭐"
```

### scripts/anticipate.sh

```shell
#!/bin/bash
# anticipate.sh — Add or remove things to look forward to
# Usage: ./anticipate.sh --add "morning conversation"
#        ./anticipate.sh --remove "morning conversation"
#        ./anticipate.sh --list
#        ./anticipate.sh --clear

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"

if [ ! -f "$STATE_FILE" ]; then
  echo "❌ No reward state found"
  exit 1
fi

ACTION=""
ITEM=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --add)
      ACTION="add"
      ITEM="$2"
      shift 2
      ;;
    --remove)
      ACTION="remove"
      ITEM="$2"
      shift 2
      ;;
    --list)
      ACTION="list"
      shift
      ;;
    --clear)
      ACTION="clear"
      shift
      ;;
    *)
      shift
      ;;
  esac
done

NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

case $ACTION in
  add)
    if [ -z "$ITEM" ]; then
      echo "Usage: $0 --add \"thing to look forward to\""
      exit 1
    fi
    # Add to both anticipating array and anticipatingMeta (with timestamp)
    jq --arg item "$ITEM" --arg now "$NOW" \
       '
       .anticipating = (.anticipating + [$item] | unique) |
       .anticipatingMeta = ((.anticipatingMeta // []) + [{item: $item, addedAt: $now}] | unique_by(.item)) |
       .lastUpdated = $now
       ' "$STATE_FILE" > "$STATE_FILE.tmp"
    mv "$STATE_FILE.tmp" "$STATE_FILE"
    echo "⭐ Now looking forward to: $ITEM"
    
    # Anticipation boosts drive slightly
    CURRENT_DRIVE=$(jq -r '.drive' "$STATE_FILE")
    NEW_DRIVE=$(awk -v d="$CURRENT_DRIVE" 'BEGIN {v=d+0.05; if(v>1)print 1; else printf "%.2f", v}')
    jq --argjson drive "$NEW_DRIVE" '.drive = $drive' "$STATE_FILE" > "$STATE_FILE.tmp"
    mv "$STATE_FILE.tmp" "$STATE_FILE"
    echo "   Drive: $CURRENT_DRIVE → $NEW_DRIVE (+0.05)"
    ;;
    
  remove)
    if [ -z "$ITEM" ]; then
      echo "Usage: $0 --remove \"thing to remove\""
      exit 1
    fi
    jq --arg item "$ITEM" --arg now "$NOW" \
       '
       .anticipating = [.anticipating[] | select(. != $item)] |
       .anticipatingMeta = [(.anticipatingMeta // [])[] | select(.item != $item)] |
       .lastUpdated = $now
       ' "$STATE_FILE" > "$STATE_FILE.tmp"
    mv "$STATE_FILE.tmp" "$STATE_FILE"
    echo "⭐ Removed from anticipation: $ITEM"
    ;;
    
  list)
    echo "⭐ Looking forward to:"
    jq -r '.anticipating[]?' "$STATE_FILE" | while read -r item; do
      echo "  • $item"
    done
    COUNT=$(jq -r '.anticipating | length' "$STATE_FILE")
    if [ "$COUNT" = "0" ]; then
      echo "  (nothing specific)"
    fi
    ;;
    
  clear)
    jq --arg now "$NOW" '.anticipating = [] | .anticipatingMeta = [] | .lastUpdated = $now' "$STATE_FILE" > "$STATE_FILE.tmp"
    mv "$STATE_FILE.tmp" "$STATE_FILE"
    echo "⭐ Cleared all anticipations"
    ;;
    
  *)
    echo "Usage:"
    echo "  $0 --add \"thing to look forward to\""
    echo "  $0 --remove \"thing\""
    echo "  $0 --list"
    echo "  $0 --clear"
    ;;
esac
```

### scripts/decay-drive.sh

```shell
#!/bin/bash
# decay-drive.sh — Drive decays without rewards over time
# Usage: ./decay-drive.sh [--dry-run]
#
# Without rewards, motivation fades. This mimics dopamine baseline return.

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"

if [ ! -f "$STATE_FILE" ]; then
  echo "❌ No reward state found"
  exit 1
fi

DRY_RUN=false
[ "$1" = "--dry-run" ] && DRY_RUN=true

# Decay rate: 15% toward baseline per run
DECAY_RATE=0.15

NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

CURRENT_DRIVE=$(jq -r '.drive' "$STATE_FILE")
BASELINE=$(jq -r '.baseline.drive' "$STATE_FILE")

# Calculate decay
DIFF=$(awk -v b="$BASELINE" -v c="$CURRENT_DRIVE" 'BEGIN {print b - c}')
CHANGE=$(awk -v d="$DIFF" -v r="$DECAY_RATE" 'BEGIN {printf "%.3f", d * r}')
NEW_DRIVE=$(awk -v c="$CURRENT_DRIVE" -v ch="$CHANGE" 'BEGIN {printf "%.2f", c + ch}')

echo "⭐ Drive Decay"
echo "─────────────────────"
echo ""
echo "Drive: $CURRENT_DRIVE → $NEW_DRIVE (baseline: $BASELINE)"

# Check for stale anticipations (older than 7 days)
STALE_CUTOFF=$(date -u -v-7d +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || date -u -d "7 days ago" +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || echo "")

if [ "$DRY_RUN" = true ]; then
  echo ""
  echo "(dry run - no changes made)"
else
  # Update drive and prune stale anticipations (if they have timestamps)
  jq --argjson drive "$NEW_DRIVE" --arg now "$NOW" --arg cutoff "$STALE_CUTOFF" \
     '
     .drive = $drive | 
     .lastUpdated = $now |
     # Prune anticipations older than cutoff (if they have addedAt field)
     .anticipatingMeta = (if .anticipatingMeta then
       [.anticipatingMeta[] | select(.addedAt == null or .addedAt > $cutoff)]
     else [] end) |
     # Keep anticipating array in sync
     .anticipating = (if .anticipatingMeta then
       [.anticipatingMeta[].item]
     else .anticipating end)
     ' "$STATE_FILE" > "$STATE_FILE.tmp"
  mv "$STATE_FILE.tmp" "$STATE_FILE"
  
  echo ""
  echo "✅ Drive decayed"
  
  # Sync to VTA_STATE.md
  SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
  if [ -f "$SCRIPT_DIR/sync-motivation.sh" ]; then
    "$SCRIPT_DIR/sync-motivation.sh"
  fi
fi
```

### scripts/encode-pipeline.sh

```shell
#!/bin/bash
# encode-pipeline.sh — VTA reward encoding with LLM detection
#
# Pipeline:
# 1. Preprocess transcript → reward-signals.jsonl
# 2. Rule-based reward scoring
# 3. Prepare for LLM semantic reward detection
#
# Usage: ./encode-pipeline.sh [--no-spawn]
#
# Environment:
#   WORKSPACE - OpenClaw workspace (default: ~/.openclaw/workspace)

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SIGNALS_FILE="$WORKSPACE/memory/reward-signals.jsonl"
STATE_FILE="$WORKSPACE/memory/reward-state.json"
PENDING_FILE="$WORKSPACE/memory/pending-rewards.json"
NO_SPAWN="${1:-}"

echo "⭐ VTA REWARD ENCODING PIPELINE"
echo "==============================="
echo "Time: $(date '+%Y-%m-%d %H:%M:%S')"
echo ""

# ═══════════════════════════════════════════════════════════════
# STEP 1: Run preprocess
# ═══════════════════════════════════════════════════════════════
echo "📥 Step 1: Preprocessing reward signals..."
"$SKILL_DIR/scripts/preprocess-rewards.sh"
echo ""

# ═══════════════════════════════════════════════════════════════
# STEP 2: Check for signals
# ═══════════════════════════════════════════════════════════════
if [ ! -f "$SIGNALS_FILE" ] || [ ! -s "$SIGNALS_FILE" ]; then
    echo "✅ No reward signals to process. Done."
    exit 0
fi

SIGNAL_COUNT=$(wc -l < "$SIGNALS_FILE" | tr -d ' ')
echo "📊 Step 2: Found $SIGNAL_COUNT reward signals"

if [ "$SIGNAL_COUNT" -eq 0 ]; then
    echo "✅ No new signals. Done."
    exit 0
fi

# ═══════════════════════════════════════════════════════════════
# STEP 3: Rule-based reward scoring + prepare for LLM
# ═══════════════════════════════════════════════════════════════
echo ""
echo "🔄 Step 3: Scoring reward signals..."

python3 << 'PYTHON'
import json
import os
import re
from datetime import datetime

WORKSPACE = os.environ.get('WORKSPACE', os.path.expanduser('~/.openclaw/workspace'))
SIGNALS_FILE = f"{WORKSPACE}/memory/reward-signals.jsonl"
STATE_FILE = f"{WORKSPACE}/memory/reward-state.json"
PENDING_FILE = f"{WORKSPACE}/memory/pending-rewards.json"

# Load signals
signals = []
with open(SIGNALS_FILE, 'r') as f:
    for line in f:
        line = line.strip()
        if line:
            try:
                signals.append(json.loads(line))
            except:
                pass

# Reward patterns for scoring
reward_patterns = {
    'accomplishment': [
        'done', 'complet', 'finish', 'success', 'works', 'fixed', 'solved', 
        'achieved', 'built', 'created', 'shipped', 'deployed', '✅', '✓',
        'nailed it', 'got it', 'figured out', 'working now'
    ],
    'social': [
        'thank', 'thanks', 'appreciate', 'great job', 'well done', 'nice',
        'love it', 'perfect', 'awesome', 'amazing', 'you rock', 'helpful',
        '👍', '❤️', '🙌', 'proud of you'
    ],
    'creative': [
        'new idea', 'creative', 'design', 'invent', 'novel', 'original',
        'built something', 'made a', 'created a', 'came up with', 'brainstorm'
    ],
    'curiosity': [
        'learned', 'discover', 'found out', 'interesting', 'fascinating',
        'realize', 'understand now', 'aha', 'insight', 'cool finding'
    ],
    'connection': [
        'together', 'teamwork', 'we did', 'our project', 'bonding',
        'relationship', 'trust', 'close', 'partnership', 'collaboration'
    ],
    'competence': [
        'master', 'expert', 'skilled', 'improved', 'better at', 'level up',
        'getting good', 'progress', 'growth', 'leveled up', 'efficient'
    ],
}

def score_reward(text):
    """Detect reward types in text"""
    text_lower = text.lower()
    detected = []
    
    for reward_type, keywords in reward_patterns.items():
        for kw in keywords:
            if kw in text_lower:
                detected.append(reward_type)
                break
    
    return list(set(detected))

def estimate_intensity(text, rewards):
    """Estimate reward intensity 0.0-1.0"""
    excl_count = text.count('!')
    caps_ratio = sum(1 for c in text if c.isupper()) / max(len(text), 1)
    
    base = 0.5
    if excl_count > 0:
        base += min(excl_count * 0.1, 0.3)
    if caps_ratio > 0.3:
        base += 0.2
    if len(rewards) > 1:
        base += 0.1
    
    # Boost for explicit celebration words
    celebration = ['amazing', 'incredible', 'perfect', 'exactly', 'brilliant']
    for word in celebration:
        if word in text.lower():
            base += 0.15
            break
    
    return min(base, 1.0)

# Process signals
pending = []
skipped = 0
today = datetime.now().strftime('%Y-%m-%d')

for sig in signals:
    text = sig.get('text', '')
    role = sig.get('role', 'user')
    sig_id = sig.get('id', '')
    
    # Skip very short messages
    if len(text) < 15:
        skipped += 1
        continue
    
    # Detect rewards
    rewards = score_reward(text)
    
    if not rewards:
        skipped += 1
        continue
    
    intensity = estimate_intensity(text, rewards)
    
    pending.append({
        "id": sig_id,
        "text": text[:500],
        "role": role,
        "detected_rewards": rewards,
        "estimated_intensity": round(intensity, 2),
        "timestamp": sig.get('timestamp', today)
    })

# Save pending for LLM analysis
with open(PENDING_FILE, 'w') as f:
    json.dump({"pending": pending, "created": today}, f, indent=2)

print(f"   Pending for LLM analysis: {len(pending)}")
print(f"   Skipped (no clear reward): {skipped}")

# Show sample
if pending:
    print(f"\n   Sample detected:")
    for p in pending[:3]:
        print(f"      {p['detected_rewards']}: {p['text'][:60]}...")
PYTHON

# Check if we have pending rewards
PENDING_COUNT=$(python3 -c "import json; d=json.load(open('$PENDING_FILE')); print(len(d.get('pending',[])))" 2>/dev/null || echo "0")

if [ "$PENDING_COUNT" -eq 0 ]; then
    echo ""
    echo "✅ No reward signals need LLM analysis. Updating watermark..."
    "$SKILL_DIR/scripts/update-watermark.sh" --from-signals
    # Sync state
    "$SKILL_DIR/scripts/sync-motivation.sh" 2>/dev/null || true
    exit 0
fi

echo ""
echo "📝 $PENDING_COUNT signals pending LLM reward analysis"

if [ "$NO_SPAWN" = "--no-spawn" ]; then
    echo "⏭️  Skipping spawn (--no-spawn flag)"
    exit 0
fi

echo ""
echo "✅ Pipeline phase 1 complete. Sub-agent will handle reward detection."
```

### scripts/generate-dashboard.sh

```shell
#!/bin/bash
# generate-dashboard.sh — Generate unified Brain Dashboard (Amygdala version)
# Professional design with glassmorphism and subtle animations

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
OUTPUT_FILE="$WORKSPACE/brain-dashboard.html"

# Data files
HIPPOCAMPUS_FILE="$WORKSPACE/memory/index.json"
AMYGDALA_FILE="$WORKSPACE/memory/emotional-state.json"
VTA_FILE="$WORKSPACE/memory/reward-state.json"

# Detect installed skills
HAS_HIPPOCAMPUS=false
HAS_AMYGDALA=false
HAS_VTA=false

[ -f "$HIPPOCAMPUS_FILE" ] && HAS_HIPPOCAMPUS=true
[ -f "$AMYGDALA_FILE" ] && HAS_AMYGDALA=true
[ -f "$VTA_FILE" ] && HAS_VTA=true

if [ "$HAS_VTA" != "true" ]; then
    echo "❌ No VTA data found at $VTA_FILE"
    exit 1
fi

# Auto-detect from IDENTITY.md
AGENT_NAME="Agent"
AVATAR_PATH=""
if [ -f "$WORKSPACE/IDENTITY.md" ]; then
    AGENT_NAME=$(grep -E "^\*\*Name:\*\*|^- \*\*Name:\*\*" "$WORKSPACE/IDENTITY.md" | head -1 | sed 's/.*Name:\*\* *//' | sed 's/`//g' | tr -d '\r')
    AVATAR_RAW=$(grep -E "^\*\*Avatar:\*\*|^- \*\*Avatar:\*\*" "$WORKSPACE/IDENTITY.md" | head -1 | sed 's/.*Avatar:\*\* *//' | sed 's/`//g' | tr -d '\r')
    if [ -n "$AVATAR_RAW" ]; then
        if [[ "$AVATAR_RAW" == /* ]] || [[ "$AVATAR_RAW" == ~/* ]]; then
            AVATAR_PATH="${AVATAR_RAW/#\~/$HOME}"
        else
            AVATAR_PATH="$WORKSPACE/$AVATAR_RAW"
        fi
    fi
fi
[ -z "$AGENT_NAME" ] && AGENT_NAME="Agent"

# Fallback avatar
if [ -z "$AVATAR_PATH" ] || [ ! -f "$AVATAR_PATH" ]; then
    for candidate in "$WORKSPACE/avatar.png" "$WORKSPACE/avatar.jpg"; do
        [ -f "$candidate" ] && AVATAR_PATH="$candidate" && break
    done
fi

# Convert avatar to base64
AVATAR_BASE64=""
if [ -n "$AVATAR_PATH" ] && [ -f "$AVATAR_PATH" ]; then
    MIME_TYPE="image/png"
    [[ "$AVATAR_PATH" == *.jpg ]] || [[ "$AVATAR_PATH" == *.jpeg ]] && MIME_TYPE="image/jpeg"
    AVATAR_BASE64="data:$MIME_TYPE;base64,$(base64 < "$AVATAR_PATH" | tr -d '\n')"
fi

# Read amygdala data
VALENCE=$(jq -r '.dimensions.valence // 0' "$AMYGDALA_FILE")
AROUSAL=$(jq -r '.dimensions.arousal // 0.3' "$AMYGDALA_FILE")
CONNECTION=$(jq -r '.dimensions.connection // 0.4' "$AMYGDALA_FILE")
CURIOSITY=$(jq -r '.dimensions.curiosity // 0.5' "$AMYGDALA_FILE")
ENERGY=$(jq -r '.dimensions.energy // 0.5' "$AMYGDALA_FILE")
ANTICIPATION=$(jq -r '.dimensions.anticipation // 0' "$AMYGDALA_FILE")
TRUST=$(jq -r '.dimensions.trust // 0.5' "$AMYGDALA_FILE")
RECENT_EMOTIONS=$(jq -c '[.recentEmotions[-5:] // [] | .[] | {label, intensity, trigger}]' "$AMYGDALA_FILE")

vi=$(echo "$VALENCE * 100" | bc | cut -d. -f1)
ai=$(echo "$AROUSAL * 100" | bc | cut -d. -f1)
if [ "$vi" -gt 70 ] && [ "$ai" -gt 60 ]; then MOOD_EMOJI="😄"; MOOD_LABEL="Energized"; MOOD_COLOR="#10b981"
elif [ "$vi" -gt 50 ] && [ "$ai" -le 40 ]; then MOOD_EMOJI="😌"; MOOD_LABEL="Content"; MOOD_COLOR="#6366f1"
elif [ "$vi" -gt 50 ]; then MOOD_EMOJI="🙂"; MOOD_LABEL="Positive"; MOOD_COLOR="#8b5cf6"
elif [ "$vi" -lt -10 ] && [ "$ai" -gt 60 ]; then MOOD_EMOJI="😤"; MOOD_LABEL="Stressed"; MOOD_COLOR="#ef4444"
elif [ "$vi" -lt -10 ]; then MOOD_EMOJI="😔"; MOOD_LABEL="Low"; MOOD_COLOR="#64748b"
else MOOD_EMOJI="😐"; MOOD_LABEL="Neutral"; MOOD_COLOR="#94a3b8"; fi

# Read hippocampus if available
MEMORY_COUNT=0 CORE_COUNT=0 TOP_MEMORIES="[]"
if [ "$HAS_HIPPOCAMPUS" = "true" ]; then
    MEMORY_COUNT=$(jq '.memories | length' "$HIPPOCAMPUS_FILE")
    CORE_COUNT=$(jq '[.memories[] | select(.importance >= 0.7)] | length' "$HIPPOCAMPUS_FILE")
    TOP_MEMORIES=$(jq -c '[.memories | sort_by(-.importance) | .[:5] | .[] | {id, domain, importance, summary: (.content[:80] + "...")}]' "$HIPPOCAMPUS_FILE")
fi

# Read VTA if available
DRIVE=0.5 SEEKING="[]" ANTICIPATING="[]" RECENT_REWARDS="[]"
if [ "$HAS_VTA" = "true" ]; then
    DRIVE=$(jq -r '.drive // 0.5' "$VTA_FILE")
    SEEKING=$(jq -c '.seeking // []' "$VTA_FILE")
    ANTICIPATING=$(jq -c '.anticipating // []' "$VTA_FILE")
    RECENT_REWARDS=$(jq -c '[.recentRewards[-5:] // [] | .[] | {type, source, intensity}]' "$VTA_FILE")
fi

DRIVE_PCT=$(echo "$DRIVE * 100" | bc | cut -d. -f1)

# Generate HTML
cat > "$OUTPUT_FILE" << 'HTMLHEAD'
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Brain Dashboard</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        
        :root {
            --bg-dark: #09090b;
            --bg-card: rgba(24, 24, 27, 0.8);
            --bg-elevated: rgba(39, 39, 42, 0.6);
            --border: rgba(63, 63, 70, 0.5);
            --text: #fafafa;
            --text-secondary: #a1a1aa;
            --text-muted: #71717a;
            --accent: #a855f7;
            --accent-glow: rgba(168, 85, 247, 0.3);
            --cyan: #06b6d4;
            --pink: #ec4899;
            --amber: #f59e0b;
            --emerald: #10b981;
        }
        
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-dark);
            background-image: 
                radial-gradient(ellipse at top, rgba(168, 85, 247, 0.1) 0%, transparent 50%),
                radial-gradient(ellipse at bottom right, rgba(6, 182, 212, 0.08) 0%, transparent 50%);
            color: var(--text);
            min-height: 100vh;
            padding: 24px 16px;
            line-height: 1.5;
        }
        
        .container { max-width: 480px; margin: 0 auto; }
        
        /* Header */
        .header {
            display: flex;
            align-items: center;
            gap: 16px;
            margin-bottom: 24px;
            padding: 16px;
            background: var(--bg-card);
            border-radius: 16px;
            border: 1px solid var(--border);
            backdrop-filter: blur(12px);
        }
        
        .avatar-wrap {
            position: relative;
        }
        
        .avatar {
            width: 64px;
            height: 64px;
            border-radius: 50%;
            object-fit: cover;
            border: 2px solid var(--accent);
            box-shadow: 0 0 24px var(--accent-glow);
        }
        
        .avatar-placeholder {
            width: 64px;
            height: 64px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent) 0%, var(--pink) 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 28px;
            box-shadow: 0 0 24px var(--accent-glow);
        }
        
        .status-dot {
            position: absolute;
            bottom: 2px;
            right: 2px;
            width: 14px;
            height: 14px;
            border-radius: 50%;
            border: 3px solid var(--bg-dark);
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.7; transform: scale(0.95); }
        }
        
        .header-info h1 { font-size: 1.25rem; font-weight: 600; }
        .header-info .subtitle { color: var(--text-muted); font-size: 0.8rem; margin-top: 2px; }
        .header-info .mood { 
            display: inline-flex;
            align-items: center;
            gap: 6px;
            margin-top: 6px;
            padding: 4px 10px;
            background: var(--bg-elevated);
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 500;
        }
        
        /* Tabs */
        .tabs {
            display: flex;
            gap: 6px;
            margin-bottom: 20px;
        }
        
        .tab {
            flex: 1;
            padding: 12px 8px;
            border: none;
            background: var(--bg-card);
            border: 1px solid var(--border);
            color: var(--text-muted);
            font-size: 0.8rem;
            font-weight: 500;
            cursor: pointer;
            border-radius: 12px;
            transition: all 0.2s;
            backdrop-filter: blur(8px);
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 6px;
        }
        
        .tab:hover { 
            background: var(--bg-elevated);
            border-color: rgba(168, 85, 247, 0.3);
        }
        
        .tab.active { 
            background: linear-gradient(135deg, rgba(168, 85, 247, 0.2) 0%, rgba(236, 72, 153, 0.1) 100%);
            border-color: var(--accent);
            color: var(--text);
            box-shadow: 0 0 20px var(--accent-glow);
        }
        
        .tab-icon { font-size: 1rem; }
        
        .tab-content { display: none; animation: fadeIn 0.3s ease; }
        .tab-content.active { display: block; }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        /* Cards */
        .card {
            background: var(--bg-card);
            border-radius: 16px;
            padding: 16px;
            margin-bottom: 12px;
            border: 1px solid var(--border);
            backdrop-filter: blur(12px);
        }
        
        .card-title {
            font-size: 0.65rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--text-muted);
            margin-bottom: 12px;
        }
        
        /* Stats */
        .stats { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
        
        .stat {
            background: var(--bg-elevated);
            border-radius: 12px;
            padding: 16px;
            text-align: center;
            border: 1px solid var(--border);
        }
        
        .stat-val { 
            font-size: 2rem; 
            font-weight: 700;
            background: linear-gradient(135deg, var(--cyan) 0%, var(--emerald) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .stat-label { font-size: 0.7rem; color: var(--text-muted); margin-top: 4px; }
        
        /* Dimensions */
        .dim {
            display: flex;
            align-items: center;
            padding: 10px 0;
            border-bottom: 1px solid var(--border);
        }
        
        .dim:last-child { border: none; }
        .dim-icon { width: 28px; font-size: 1rem; }
        .dim-name { flex: 1; font-size: 0.85rem; font-weight: 500; }
        
        .dim-bar {
            width: 100px;
            height: 6px;
            background: var(--bg-elevated);
            border-radius: 3px;
            margin: 0 12px;
            overflow: hidden;
        }
        
        .dim-fill {
            height: 100%;
            border-radius: 3px;
            transition: width 0.5s ease;
        }
        
        .dim-val { 
            width: 40px; 
            text-align: right; 
            font-size: 0.8rem; 
            color: var(--text-secondary);
            font-variant-numeric: tabular-nums;
        }
        
        /* Quadrant */
        .quadrant { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
        
        .q-cell {
            background: var(--bg-elevated);
            border-radius: 12px;
            padding: 14px 10px;
            text-align: center;
            border: 1px solid var(--border);
            transition: all 0.3s;
        }
        
        .q-cell .emoji { font-size: 1.5rem; margin-bottom: 4px; }
        .q-cell .label { font-size: 0.75rem; font-weight: 500; }
        
        .q-cell.active {
            border-color: var(--accent);
            background: linear-gradient(135deg, rgba(168, 85, 247, 0.15) 0%, rgba(236, 72, 153, 0.1) 100%);
            box-shadow: 0 0 20px var(--accent-glow);
            transform: scale(1.02);
        }
        
        /* List items */
        .list-item {
            display: flex;
            align-items: flex-start;
            gap: 10px;
            padding: 10px 0;
            border-bottom: 1px solid var(--border);
        }
        
        .list-item:last-child { border: none; }
        
        .badge {
            background: var(--bg-elevated);
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 0.7rem;
            font-weight: 600;
            text-transform: capitalize;
            white-space: nowrap;
            border: 1px solid var(--border);
        }
        
        .list-text { flex: 1; font-size: 0.8rem; color: var(--text-secondary); line-height: 1.5; }
        
        .empty { color: var(--text-muted); text-align: center; padding: 20px; font-size: 0.85rem; }
        
        /* Install prompt */
        .install-prompt { text-align: center; padding: 32px 16px; }
        .install-prompt .icon { 
            font-size: 3rem; 
            margin-bottom: 12px;
            opacity: 0.4;
        }
        .install-prompt p { color: var(--text-muted); font-size: 0.9rem; margin-bottom: 8px; }
        .install-prompt code { 
            display: inline-block;
            background: var(--bg-elevated); 
            padding: 10px 16px; 
            border-radius: 8px; 
            font-size: 0.8rem;
            border: 1px solid var(--border);
            margin-top: 8px;
        }
        
        /* Drive meter */
        .drive-meter { text-align: center; padding: 24px 16px; }
        
        .drive-val { 
            font-size: 3.5rem; 
            font-weight: 700;
            background: linear-gradient(135deg, var(--amber) 0%, #ef4444 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .drive-label { font-size: 0.85rem; color: var(--text-muted); margin-top: 4px; }
        
        .drive-bar {
            height: 8px;
            background: var(--bg-elevated);
            border-radius: 4px;
            margin-top: 16px;
            overflow: hidden;
        }
        
        .drive-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--amber) 0%, #ef4444 100%);
            border-radius: 4px;
            transition: width 0.5s;
            box-shadow: 0 0 12px rgba(245, 158, 11, 0.4);
        }
        
        /* Tags */
        .tags { display: flex; flex-wrap: wrap; gap: 8px; }
        
        .tag {
            background: var(--bg-elevated);
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 0.75rem;
            color: var(--text-secondary);
            border: 1px solid var(--border);
        }
        
        /* Footer */
        .footer {
            text-align: center;
            margin-top: 24px;
            padding-top: 16px;
            font-size: 0.7rem;
            color: var(--text-muted);
        }
        
        .footer a { 
            color: var(--accent); 
            text-decoration: none;
            transition: color 0.2s;
        }
        
        .footer a:hover { color: var(--pink); }
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <div class="avatar-wrap">
HTMLHEAD

# Avatar
if [ -n "$AVATAR_BASE64" ]; then
    echo "            <img src=\"$AVATAR_BASE64\" class=\"avatar\">" >> "$OUTPUT_FILE"
else
    echo "            <div class=\"avatar-placeholder\">🎭</div>" >> "$OUTPUT_FILE"
fi

cat >> "$OUTPUT_FILE" << HEADER
            <div class="status-dot" style="background: $MOOD_COLOR;"></div>
        </div>
        <div class="header-info">
            <h1>$AGENT_NAME</h1>
            <div class="subtitle">Brain Dashboard</div>
            <div class="mood">
                <span>$MOOD_EMOJI</span>
                <span style="color: $MOOD_COLOR;">$MOOD_LABEL</span>
            </div>
        </div>
    </div>
    
    <div class="tabs">
        <button class="tab" data-tab="hippocampus"><span class="tab-icon">🧠</span> Memory</button>
        <button class="tab" data-tab="amygdala"><span class="tab-icon">🎭</span> Emotions</button>
        <button class="tab active" data-tab="vta"><span class="tab-icon">⭐</span> Drive</button>
    </div>
    
    <!-- Hippocampus Tab -->
    <div class="tab-content" id="tab-hippocampus">
HEADER

if [ "$HAS_HIPPOCAMPUS" = "true" ]; then
    cat >> "$OUTPUT_FILE" << HIPPO
        <div class="card">
            <div class="stats">
                <div class="stat"><div class="stat-val">$MEMORY_COUNT</div><div class="stat-label">Total Memories</div></div>
                <div class="stat"><div class="stat-val">$CORE_COUNT</div><div class="stat-label">Core Memories</div></div>
            </div>
        </div>
        <div class="card">
            <div class="card-title">Top Memories</div>
            <div id="topMemories"></div>
        </div>
HIPPO
else
    cat >> "$OUTPUT_FILE" << 'INSTALL_HIPPO'
        <div class="card">
            <div class="install-prompt">
                <div class="icon">🧠</div>
                <p><strong>Hippocampus</strong> not installed</p>
                <p>Add memory formation & recall</p>
                <code>clawdhub install hippocampus</code>
            </div>
        </div>
INSTALL_HIPPO
fi

cat >> "$OUTPUT_FILE" << 'AMYGDALA_START'
    </div>
    
    <!-- Amygdala Tab -->
    <div class="tab-content" id="tab-amygdala">
        <div class="card">
            <div class="card-title">Dimensions</div>
            <div id="dimensions"></div>
        </div>
        <div class="card">
            <div class="card-title">Mood Quadrant</div>
            <div class="quadrant">
                <div class="q-cell" id="q-stressed"><div class="emoji">😤</div><div class="label">Stressed</div></div>
                <div class="q-cell" id="q-energized"><div class="emoji">😄</div><div class="label">Energized</div></div>
                <div class="q-cell" id="q-depleted"><div class="emoji">😔</div><div class="label">Depleted</div></div>
                <div class="q-cell" id="q-content"><div class="emoji">😌</div><div class="label">Content</div></div>
            </div>
        </div>
        <div class="card">
            <div class="card-title">Recent Feelings</div>
            <div id="recentEmotions"></div>
        </div>
    </div>
    
    <!-- VTA Tab -->
    <div class="tab-content active" id="tab-vta">
AMYGDALA_START

if [ "$HAS_VTA" = "true" ]; then
    cat >> "$OUTPUT_FILE" << VTA
        <div class="card">
            <div class="drive-meter">
                <div class="drive-val">${DRIVE_PCT}%</div>
                <div class="drive-label">Drive Level</div>
                <div class="drive-bar"><div class="drive-fill" style="width:${DRIVE_PCT}%"></div></div>
            </div>
        </div>
        <div class="card">
            <div class="card-title">Seeking</div>
            <div id="vtaSeeking" class="tags"></div>
        </div>
        <div class="card">
            <div class="card-title">Looking Forward To</div>
            <div id="vtaAnticipating" class="tags"></div>
        </div>
        <div class="card">
            <div class="card-title">Recent Rewards</div>
            <div id="recentRewards"></div>
        </div>
VTA
else
    cat >> "$OUTPUT_FILE" << 'INSTALL_VTA'
        <div class="card">
            <div class="install-prompt">
                <div class="icon">⭐</div>
                <p><strong>VTA</strong> not installed</p>
                <p>Add motivation & rewards</p>
                <code>clawdhub install vta-memory</code>
            </div>
        </div>
INSTALL_VTA
fi

cat >> "$OUTPUT_FILE" << 'FOOTER'
    </div>
    
    <div class="footer">
        Part of the <a href="https://github.com/ImpKind">AI Brain Series</a> 🧠
    </div>
</div>
<script>
FOOTER

# Inject data
cat >> "$OUTPUT_FILE" << JSDATA
const state = {
    hippocampus: { installed: $HAS_HIPPOCAMPUS, topMemories: $TOP_MEMORIES },
    amygdala: { dimensions: { valence:$VALENCE, arousal:$AROUSAL, connection:$CONNECTION, curiosity:$CURIOSITY, energy:$ENERGY, trust:$TRUST, anticipation:$ANTICIPATION }, recentEmotions: $RECENT_EMOTIONS },
    vta: { installed: $HAS_VTA, drive: $DRIVE, seeking: $SEEKING, anticipating: $ANTICIPATING, recentRewards: $RECENT_REWARDS }
};
JSDATA

cat >> "$OUTPUT_FILE" << 'JSEND'

// Tabs
document.querySelectorAll('.tab').forEach(t => t.addEventListener('click', () => {
    document.querySelectorAll('.tab').forEach(x => x.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(x => x.classList.remove('active'));
    t.classList.add('active');
    document.getElementById('tab-' + t.dataset.tab).classList.add('active');
}));

// Hippocampus
if (state.hippocampus.installed) {
    const memEl = document.getElementById('topMemories');
    if (state.hippocampus.topMemories?.length) {
        state.hippocampus.topMemories.forEach(m => {
            memEl.innerHTML += `<div class="list-item"><span class="badge">${(m.importance*100).toFixed(0)}%</span><span class="list-text">${m.summary}</span></div>`;
        });
    } else memEl.innerHTML = '<div class="empty">No memories yet</div>';
}

// Amygdala dimensions
const dims = [
    {k:'valence',n:'Valence',i:'🎭',min:-1,max:1,c:'linear-gradient(90deg,#ef4444,#fbbf24,#10b981)'},
    {k:'arousal',n:'Arousal',i:'⚡',min:0,max:1,c:'linear-gradient(90deg,#3b82f6,#f97316)'},
    {k:'connection',n:'Connection',i:'💕',min:0,max:1,c:'#ec4899'},
    {k:'curiosity',n:'Curiosity',i:'🔍',min:0,max:1,c:'#06b6d4'},
    {k:'energy',n:'Energy',i:'🔋',min:0,max:1,c:'#eab308'},
    {k:'trust',n:'Trust',i:'🤝',min:0,max:1,c:'#10b981'},
    {k:'anticipation',n:'Anticipation',i:'✨',min:0,max:1,c:'#a855f7'}
];
const dimsEl = document.getElementById('dimensions');
dims.forEach(d => {
    const v = state.amygdala.dimensions[d.k]||0;
    const pct = ((v-d.min)/(d.max-d.min))*100;
    dimsEl.innerHTML += `<div class="dim"><span class="dim-icon">${d.i}</span><span class="dim-name">${d.n}</span><div class="dim-bar"><div class="dim-fill" style="width:${pct}%;background:${d.c}"></div></div><span class="dim-val">${v.toFixed(2)}</span></div>`;
});

// Quadrant
const v=state.amygdala.dimensions.valence, a=state.amygdala.dimensions.arousal;
const q = (v>=0&&a>=0.5)?'energized':(v>=0)?'content':(a>=0.5)?'stressed':'depleted';
document.getElementById('q-'+q)?.classList.add('active');

// Recent emotions
const emotionsEl = document.getElementById('recentEmotions');
if (state.amygdala.recentEmotions?.length) {
    state.amygdala.recentEmotions.slice().reverse().forEach(e => {
        emotionsEl.innerHTML += `<div class="list-item"><span class="badge">${e.label}</span><span class="list-text">${e.trigger||'—'}</span></div>`;
    });
} else emotionsEl.innerHTML = '<div class="empty">No recent emotions</div>';

// VTA
if (state.vta.installed) {
    const seekEl = document.getElementById('vtaSeeking');
    const antEl = document.getElementById('vtaAnticipating');
    const rewEl = document.getElementById('recentRewards');
    
    (state.vta.seeking||[]).forEach(s => seekEl.innerHTML += `<span class="tag">${s}</span>`);
    if (!state.vta.seeking?.length) seekEl.innerHTML = '<div class="empty">Nothing actively sought</div>';
    
    (state.vta.anticipating||[]).forEach(a => antEl.innerHTML += `<span class="tag">${a}</span>`);
    if (!state.vta.anticipating?.length) antEl.innerHTML = '<div class="empty">Nothing anticipated</div>';
    
    if (state.vta.recentRewards?.length) {
        state.vta.recentRewards.slice().reverse().forEach(r => {
            rewEl.innerHTML += `<div class="list-item"><span class="badge">${r.type}</span><span class="list-text">${r.source||'—'}</span></div>`;
        });
    } else rewEl.innerHTML = '<div class="empty">No recent rewards</div>';
}
</script>
</body>
</html>
JSEND

echo "⭐ Dashboard generated: $OUTPUT_FILE"
```

### scripts/get-drive.sh

```shell
#!/bin/bash
# get-drive.sh — Read current motivation/drive state
# Usage: ./get-drive.sh [--json]

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"

if [ ! -f "$STATE_FILE" ]; then
  echo "❌ No reward state found at $STATE_FILE"
  exit 1
fi

if [ "$1" = "--json" ]; then
  cat "$STATE_FILE"
else
  DRIVE=$(jq -r '.drive' "$STATE_FILE")
  TOTAL=$(jq -r '.rewardHistory.totalRewards' "$STATE_FILE")
  
  # Interpret drive level
  if (( $(echo "$DRIVE > 0.8" | bc -l) )); then
    DRIVE_DESC="highly motivated"
  elif (( $(echo "$DRIVE > 0.6" | bc -l) )); then
    DRIVE_DESC="motivated"
  elif (( $(echo "$DRIVE > 0.4" | bc -l) )); then
    DRIVE_DESC="moderate drive"
  elif (( $(echo "$DRIVE > 0.2" | bc -l) )); then
    DRIVE_DESC="low motivation"
  else
    DRIVE_DESC="unmotivated"
  fi
  
  echo "⭐ Motivation State"
  echo "─────────────────────"
  echo ""
  echo "Drive: $DRIVE ($DRIVE_DESC)"
  echo "Total rewards: $TOTAL"
  echo ""
  
  # Show what we're seeking
  SEEKING=$(jq -r '.seeking[]?' "$STATE_FILE" 2>/dev/null)
  if [ -n "$SEEKING" ]; then
    echo "Currently seeking:"
    echo "$SEEKING" | while read -r item; do
      echo "  • $item"
    done
    echo ""
  fi
  
  # Show what we're anticipating
  ANTICIPATING=$(jq -r '.anticipating[]?' "$STATE_FILE" 2>/dev/null)
  if [ -n "$ANTICIPATING" ]; then
    echo "Looking forward to:"
    echo "$ANTICIPATING" | while read -r item; do
      echo "  • $item"
    done
    echo ""
  fi
  
  # Recent rewards
  echo "Recent rewards:"
  jq -r '.recentRewards[:3][] | "  • \(.type): \(.source) (+\(.boost))"' "$STATE_FILE" 2>/dev/null || echo "  (none yet)"
fi
```

### scripts/load-motivation.sh

```shell
#!/bin/bash
# load-motivation.sh — Load motivation state for session context
# Usage: ./load-motivation.sh [--format prose|json|brief]

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"

if [ ! -f "$STATE_FILE" ]; then
  echo "No motivation state found."
  exit 0
fi

FORMAT="${1:-prose}"
[ "$1" = "--format" ] && FORMAT="$2"

case $FORMAT in
  json)
    cat "$STATE_FILE"
    ;;
    
  brief)
    DRIVE=$(jq -r '.drive' "$STATE_FILE")
    TOTAL=$(jq -r '.rewardHistory.totalRewards' "$STATE_FILE")
    echo "Drive: $DRIVE | Rewards: $TOTAL"
    ;;
    
  prose|*)
    DRIVE=$(jq -r '.drive' "$STATE_FILE")
    TOTAL=$(jq -r '.rewardHistory.totalRewards' "$STATE_FILE")
    
    # Interpret drive level
    if (( $(echo "$DRIVE > 0.8" | bc -l) )); then
      DRIVE_DESC="highly motivated — eager to take on challenges"
    elif (( $(echo "$DRIVE > 0.6" | bc -l) )); then
      DRIVE_DESC="motivated — ready to work"
    elif (( $(echo "$DRIVE > 0.4" | bc -l) )); then
      DRIVE_DESC="moderate drive — can engage but not pushing"
    elif (( $(echo "$DRIVE > 0.2" | bc -l) )); then
      DRIVE_DESC="low motivation — prefer simple tasks"
    else
      DRIVE_DESC="unmotivated — need a win to get going"
    fi
    
    echo "⭐ Current Motivation State:"
    echo ""
    echo "Drive level: $DRIVE ($DRIVE_DESC)"
    
    # What we're seeking
    SEEKING=$(jq -r '.seeking | if length > 0 then join(", ") else "nothing specific" end' "$STATE_FILE")
    echo "Seeking: $SEEKING"
    
    # What we're anticipating
    ANTICIPATING=$(jq -r '.anticipating | if length > 0 then join(", ") else "nothing specific" end' "$STATE_FILE")
    echo "Looking forward to: $ANTICIPATING"
    
    # Last reward
    LAST_REWARD=$(jq -r '.recentRewards[0] | "\(.type): \(.source // "unknown")"' "$STATE_FILE" 2>/dev/null)
    if [ -n "$LAST_REWARD" ] && [ "$LAST_REWARD" != "null: unknown" ]; then
      echo ""
      echo "Last reward: $LAST_REWARD"
    fi
    ;;
esac
```

### scripts/log-event.sh

```shell
#!/bin/bash
# log-event.sh — Log VTA events to brain-events.jsonl
# Part of the vta-memory skill (ClawHub: @ImpKind/vta-memory)
#
# Usage: log-event.sh <event> [key=value ...]
# Events: encoding, decay, reward, anticipation
#
# Examples:
#   log-event.sh encoding rewards_found=2 drive=0.65
#   log-event.sh decay drive_before=0.6 drive_after=0.53
#   log-event.sh reward type=accomplishment intensity=0.8

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
LOG_FILE="$WORKSPACE/memory/brain-events.jsonl"

# Ensure log directory exists
mkdir -p "$(dirname "$LOG_FILE")"

# Arguments
EVENT="${1:-unknown}"
shift 1 2>/dev/null || true

# Build JSON object
TS=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
JSON="{\"ts\":\"$TS\",\"type\":\"vta\",\"event\":\"$EVENT\""

# Add any key=value pairs
for arg in "$@"; do
    KEY="${arg%%=*}"
    VALUE="${arg#*=}"
    if [[ "$VALUE" =~ ^-?[0-9]+\.?[0-9]*$ ]]; then
        JSON="$JSON,\"$KEY\":$VALUE"
    else
        VALUE="${VALUE//\"/\\\"}"
        JSON="$JSON,\"$KEY\":\"$VALUE\""
    fi
done

JSON="$JSON}"

echo "$JSON" >> "$LOG_FILE"
```

### scripts/log-reward.sh

```shell
#!/bin/bash
# log-reward.sh — Log a reward event and boost drive
# Usage: ./log-reward.sh --type <type> --source "what happened" [--intensity 0-1]
#
# Types: accomplishment, social, curiosity, connection, creative, competence

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"

if [ ! -f "$STATE_FILE" ]; then
  echo "❌ No reward state found at $STATE_FILE"
  exit 1
fi

# Parse arguments
TYPE=""
SOURCE=""
INTENSITY="0.5"

while [[ $# -gt 0 ]]; do
  case $1 in
    --type)
      TYPE="$2"
      shift 2
      ;;
    --source)
      SOURCE="$2"
      shift 2
      ;;
    --intensity)
      INTENSITY="$2"
      shift 2
      ;;
    *)
      shift
      ;;
  esac
done

if [ -z "$TYPE" ] || [ -z "$SOURCE" ]; then
  echo "Usage: $0 --type <type> --source \"what happened\" [--intensity 0-1]"
  echo ""
  echo "Types: accomplishment, social, curiosity, connection, creative, competence"
  exit 1
fi

NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Calculate drive boost based on intensity
# Higher intensity = bigger boost
# Boost formula: intensity * 0.2 (max +0.2 per reward)
BOOST=$(awk -v i="$INTENSITY" 'BEGIN {printf "%.2f", i * 0.2}')

# Get current drive
CURRENT_DRIVE=$(jq -r '.drive' "$STATE_FILE")

# Calculate new drive (capped at 1.0)
NEW_DRIVE=$(awk -v d="$CURRENT_DRIVE" -v b="$BOOST" 'BEGIN {v=d+b; if(v>1)print 1; else printf "%.2f", v}')

# Create reward entry
REWARD_ENTRY=$(jq -n \
  --arg type "$TYPE" \
  --arg source "$SOURCE" \
  --arg intensity "$INTENSITY" \
  --arg boost "$BOOST" \
  --arg ts "$NOW" \
  '{type: $type, source: $source, intensity: ($intensity|tonumber), boost: ($boost|tonumber), timestamp: $ts}')

# Update state file
jq --argjson reward "$REWARD_ENTRY" \
   --argjson newDrive "$NEW_DRIVE" \
   --arg now "$NOW" \
   --arg type "$TYPE" \
   '
   .drive = $newDrive |
   .lastUpdated = $now |
   .recentRewards = ([$reward] + .recentRewards | .[0:10]) |
   .rewardHistory.totalRewards += 1 |
   .rewardHistory.byType[$type] += 1
   ' "$STATE_FILE" > "$STATE_FILE.tmp"
mv "$STATE_FILE.tmp" "$STATE_FILE"

# Append to persistent reward log
LOG_FILE="$WORKSPACE/memory/reward-log.jsonl"
echo "$REWARD_ENTRY" >> "$LOG_FILE"

echo "⭐ Reward logged!"
echo "   Type: $TYPE"
echo "   Source: $SOURCE"
echo "   Intensity: $INTENSITY"
echo "   Drive: $CURRENT_DRIVE → $NEW_DRIVE (+$BOOST)"
```

### scripts/preprocess-rewards.sh

```shell
#!/bin/bash
# Preprocess conversation for reward/accomplishment signals
# Extracts signals about wins, completions, social rewards, etc.

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
AGENT_ID="${AGENT_ID:-main}"
TRANSCRIPT_DIR="$HOME/.openclaw/agents/$AGENT_ID/sessions"
OUTPUT="$WORKSPACE/memory/reward-signals.jsonl"
STATE="$WORKSPACE/memory/reward-state.json"

FULL_MODE=false
if [ "$1" = "--full" ]; then
    FULL_MODE=true
fi

WATERMARK=""
if [ "$FULL_MODE" = false ]; then
    WATERMARK=$(cat "$STATE" 2>/dev/null | python3 -c "import sys,json; print(json.load(sys.stdin).get('lastProcessedSignal',''))" 2>/dev/null || echo "")
fi

SESSION_FILE=$(ls -t "$TRANSCRIPT_DIR"/*.jsonl 2>/dev/null | head -1)

if [ -z "$SESSION_FILE" ]; then
    echo "No session transcript found"
    exit 1
fi

echo "Processing: $SESSION_FILE"
echo "Mode: $([ "$FULL_MODE" = true ] && echo 'FULL' || echo 'incremental')"
echo "Watermark: ${WATERMARK:-'(none)'}"

python3 -c "
import sys
import json
import re

session_file = '$SESSION_FILE'
output_file = '$OUTPUT'
watermark = '$WATERMARK' if '$WATERMARK' else None
full_mode = '$FULL_MODE' == 'true'

signals = []
found_watermark = False if watermark else True

# Reward/accomplishment keywords
reward_keywords = [
    # Accomplishment
    'done', 'finished', 'completed', 'built', 'created', 'fixed', 'solved',
    'works', 'working', 'success', 'shipped', 'deployed', 'published',
    # Social
    'thank', 'appreciate', 'love', 'great', 'awesome', 'nice', 'good job',
    'well done', 'proud', 'impressed', 'amazing',
    # Curiosity satisfied
    'learned', 'discovered', 'understand', 'figured', 'realized', 'insight',
    # Connection
    'together', 'we did', 'our', 'team', 'helped', 'support',
    # Creative
    'new', 'idea', 'design', 'invented', 'original', 'creative',
    # Competence
    'mastered', 'expert', 'skilled', 'capable', 'improved', 'better'
]

with open(session_file, 'r', encoding='utf-8', errors='replace') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            continue
        
        msg_id = data.get('id', '')
        
        if watermark and msg_id == watermark:
            found_watermark = True
            continue
        
        if not full_mode and not found_watermark:
            continue
        
        if data.get('type') != 'message':
            continue
        
        msg = data.get('message', {})
        role = msg.get('role', '')
        
        if role not in ['user', 'assistant']:
            continue
        
        content = msg.get('content', [])
        text = ''
        if isinstance(content, list):
            for item in content:
                if isinstance(item, dict) and item.get('type') == 'text':
                    text = item.get('text', '')
                    break
        elif isinstance(content, str):
            text = content
        
        text = text[:800]
        text = re.sub(r'[\x00-\x1f]', ' ', text)
        text = ' '.join(text.split())
        
        if len(text) < 10:
            continue
        
        if text.startswith('System:') and 'Cron:' in text:
            continue
        
        text_lower = text.lower()
        has_reward = any(kw in text_lower for kw in reward_keywords)
        
        # Include user messages + reward-relevant assistant messages
        if role == 'user' or has_reward:
            signals.append({
                'id': msg_id,
                'timestamp': data.get('timestamp', ''),
                'role': role,
                'text': text
            })

with open(output_file, 'w', encoding='utf-8') as f:
    for sig in signals:
        f.write(json.dumps(sig, ensure_ascii=False) + '\n')

print(f'Wrote {len(signals)} reward signals to {output_file}')
"
```

### scripts/resolve-anticipation.sh

```shell
#!/bin/bash
# resolve-anticipation.sh — Mark an anticipation as resolved (it happened!)
# Usage: ./resolve-anticipation.sh --item "thing that happened" [--reward]
#
# When something you were looking forward to happens, resolve it.
# Optional --reward flag also logs a social/connection reward.

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

if [ ! -f "$STATE_FILE" ]; then
  echo "❌ No reward state found at $STATE_FILE"
  exit 1
fi

# Parse arguments
ITEM=""
LOG_REWARD=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --item)
      ITEM="$2"
      shift 2
      ;;
    --reward)
      LOG_REWARD=true
      shift
      ;;
    *)
      shift
      ;;
  esac
done

if [ -z "$ITEM" ]; then
  echo "Usage: $0 --item \"thing that happened\" [--reward]"
  exit 1
fi

NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Check if item exists in anticipating
EXISTS=$(jq -r --arg item "$ITEM" '.anticipating | map(ascii_downcase) | index($item | ascii_downcase) // -1' "$STATE_FILE")

if [ "$EXISTS" = "-1" ]; then
  echo "⚠️  '$ITEM' not found in anticipating list"
  echo ""
  echo "Current anticipations:"
  jq -r '.anticipating[]' "$STATE_FILE" 2>/dev/null || echo "(none)"
  exit 0
fi

# Remove from anticipating
jq --arg item "$ITEM" --arg now "$NOW" \
   '
   .anticipating = [.anticipating[] | select((. | ascii_downcase) != ($item | ascii_downcase))] |
   .anticipatingMeta = (if .anticipatingMeta then
     [.anticipatingMeta[] | select((.item | ascii_downcase) != ($item | ascii_downcase))]
   else [] end) |
   .lastUpdated = $now
   ' "$STATE_FILE" > "$STATE_FILE.tmp"
mv "$STATE_FILE.tmp" "$STATE_FILE"

echo "✨ Anticipation resolved!"
echo "   '$ITEM' happened!"

# Log as reward if requested
if [ "$LOG_REWARD" = true ]; then
  echo ""
  "$SCRIPT_DIR/log-reward.sh" --type social --source "anticipated: $ITEM" --intensity 0.6
fi

# Sync state
"$SCRIPT_DIR/sync-motivation.sh"
```

### scripts/seek.sh

```shell
#!/bin/bash
# seek.sh — Add or remove things we're actively seeking/wanting
# Usage: ./seek.sh --add "creative work"
#        ./seek.sh --remove "creative work"
#        ./seek.sh --list

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"

if [ ! -f "$STATE_FILE" ]; then
  echo "❌ No reward state found"
  exit 1
fi

ACTION=""
ITEM=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --add)
      ACTION="add"
      ITEM="$2"
      shift 2
      ;;
    --remove)
      ACTION="remove"
      ITEM="$2"
      shift 2
      ;;
    --list)
      ACTION="list"
      shift
      ;;
    --clear)
      ACTION="clear"
      shift
      ;;
    *)
      shift
      ;;
  esac
done

NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

case $ACTION in
  add)
    if [ -z "$ITEM" ]; then
      echo "Usage: $0 --add \"thing to seek\""
      exit 1
    fi
    jq --arg item "$ITEM" --arg now "$NOW" \
       '.seeking = (.seeking + [$item] | unique) | .lastUpdated = $now' \
       "$STATE_FILE" > "$STATE_FILE.tmp"
    mv "$STATE_FILE.tmp" "$STATE_FILE"
    echo "⭐ Now seeking: $ITEM"
    ;;
    
  remove)
    if [ -z "$ITEM" ]; then
      echo "Usage: $0 --remove \"thing\""
      exit 1
    fi
    jq --arg item "$ITEM" --arg now "$NOW" \
       '.seeking = [.seeking[] | select(. != $item)] | .lastUpdated = $now' \
       "$STATE_FILE" > "$STATE_FILE.tmp"
    mv "$STATE_FILE.tmp" "$STATE_FILE"
    echo "⭐ No longer seeking: $ITEM"
    ;;
    
  list)
    echo "⭐ Currently seeking:"
    jq -r '.seeking[]?' "$STATE_FILE" | while read -r item; do
      echo "  • $item"
    done
    COUNT=$(jq -r '.seeking | length' "$STATE_FILE")
    if [ "$COUNT" = "0" ]; then
      echo "  (nothing specific)"
    fi
    ;;
    
  clear)
    jq --arg now "$NOW" '.seeking = [] | .lastUpdated = $now' "$STATE_FILE" > "$STATE_FILE.tmp"
    mv "$STATE_FILE.tmp" "$STATE_FILE"
    echo "⭐ Cleared all seeking"
    ;;
    
  *)
    echo "Usage:"
    echo "  $0 --add \"thing to seek\""
    echo "  $0 --remove \"thing\""
    echo "  $0 --list"
    echo "  $0 --clear"
    ;;
esac
```

### scripts/sync-motivation.sh

```shell
#!/bin/bash
# sync-motivation.sh — Generate VTA_STATE.md for auto-injection
# First-person framing for inhabited experience

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"
OUTPUT_FILE="$WORKSPACE/VTA_STATE.md"

if [ "$1" = "--output" ]; then
  OUTPUT_FILE="$2"
fi

if [ ! -f "$STATE_FILE" ]; then
  echo "❌ No reward state found at $STATE_FILE"
  exit 1
fi

python3 -c "
import json

state_file = '$STATE_FILE'
output_file = '$OUTPUT_FILE'

with open(state_file) as f:
    state = json.load(f)

drive = state.get('drive', 0.5)
seeking = state.get('seeking', [])
anticipating = state.get('anticipating', [])
recent_rewards = state.get('recentRewards', [])
last_updated = state.get('lastUpdated', 'unknown')
history = state.get('rewardHistory', {})

# First-person drive descriptions
def drive_text(val):
    if val >= 0.8:
        return \"I'm feeling highly motivated\", \"eager to take on challenges, ready to push\", \"I want to do things\"
    if val >= 0.6:
        return \"I'm motivated\", \"ready to work, engaged\", \"I have energy for this\"
    if val >= 0.4:
        return \"My drive is moderate\", \"can engage but not pushing hard\", \"I'll do what's needed\"
    if val >= 0.2:
        return \"My drive is low\", \"prefer simple tasks, need a win\", \"could use some momentum\"
    return \"I'm unmotivated\", \"need rewards to get going\", \"feeling flat\"

drive_feel, drive_effect, drive_want = drive_text(drive)

# Seeking narrative
seeking_text = ''
if seeking:
    items = ', '.join(seeking[:3])
    seeking_text = f\"I'm drawn to **{items}** — these activities energize me.\"
else:
    seeking_text = \"I'm not particularly seeking anything right now.\"

# Anticipation narrative
anticipate_text = ''
if anticipating:
    items = ', '.join(anticipating[:3])
    anticipate_text = f\"I'm looking forward to: **{items}**. This gives me something to aim toward.\"
else:
    anticipate_text = \"Nothing specific I'm anticipating right now.\"

# Recent rewards narrative
rewards_text = ''
if recent_rewards:
    rewards_text = '### Recent wins:\\n\\n'
    for r in recent_rewards[:5]:
        rtype = r.get('type', 'unknown')
        source = r.get('source', '')[:60]
        boost = r.get('boost', 0)
        rewards_text += f'- **{rtype}**: {source} (+{boost:.2f} drive)\\n'
else:
    rewards_text = '### Recent wins:\\n\\nNone recently — could use a win to build momentum.\\n'

# Behavioral implications
implications = []
if drive >= 0.7:
    implications.append('I can take on complex challenges')
    implications.append('Proactive mode — suggest improvements, spot opportunities')
if drive < 0.4:
    implications.append('Keep tasks simple until I get a win')
    implications.append('Small accomplishments will help rebuild drive')
if seeking:
    implications.append(f'Gravitate toward: {seeking[0]}')
if anticipating:
    implications.append(f'Excited about: {anticipating[0]}')

impl_text = '\\n'.join(f'- {imp}' for imp in implications) if implications else '- No special adjustments'

output = f'''# ⭐ How Motivated I'm Feeling

*This is my drive/reward state. Not data — lived motivation.*

## Current Drive

{drive_feel} (drive: {drive:.2f}). {drive_effect}.

{drive_want}.

## What I'm Seeking

{seeking_text}

## What I'm Looking Forward To

{anticipate_text}

{rewards_text}

## How This Affects My Behavior

{impl_text}

## The Numbers

| Metric | Value |
|--------|-------|
| Drive | {drive:.2f} |
| Total rewards | {history.get('totalRewards', 0)} |

---
*Synced: {last_updated}*
'''

with open(output_file, 'w') as f:
    f.write(output)

print(f'✅ Synced motivation state to {output_file}')
"

# Regenerate brain dashboard
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
[ -x "$SCRIPT_DIR/generate-dashboard.sh" ] && "$SCRIPT_DIR/generate-dashboard.sh" 2>/dev/null || true
```

### scripts/update-watermark.sh

```shell
#!/bin/bash
# update-watermark.sh — Update the lastProcessedSignal after encoding
# Usage: ./update-watermark.sh [--from-signals]
#
# If --from-signals, reads the last ID from reward-signals.jsonl
# Otherwise, requires --id <signal_id>

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reward-state.json"
SIGNALS_FILE="$WORKSPACE/memory/reward-signals.jsonl"

# Parse arguments
FROM_SIGNALS=false
SIGNAL_ID=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --from-signals)
      FROM_SIGNALS=true
      shift
      ;;
    --id)
      SIGNAL_ID="$2"
      shift 2
      ;;
    *)
      shift
      ;;
  esac
done

if [ "$FROM_SIGNALS" = true ]; then
  if [ -f "$SIGNALS_FILE" ]; then
    SIGNAL_ID=$(tail -1 "$SIGNALS_FILE" | jq -r '.id // empty')
  fi
fi

if [ -z "$SIGNAL_ID" ]; then
  echo "⚠️  No signal ID to update watermark"
  echo "Usage: $0 --from-signals  OR  $0 --id <signal_id>"
  exit 0
fi

NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Update watermark
jq --arg id "$SIGNAL_ID" --arg now "$NOW" \
   '.lastProcessedSignal = $id | .lastUpdated = $now' \
   "$STATE_FILE" > "$STATE_FILE.tmp"
mv "$STATE_FILE.tmp" "$STATE_FILE"

echo "✅ Watermark updated: $SIGNAL_ID"
```

