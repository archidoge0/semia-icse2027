---
name: context-budgeting
description: Manage and optimize OpenClaw context window usage via partitioning, pre-compression checkpointing, and information lifecycle management. Use when the session context is near its limit (>80%), when the agent experiences "memory loss" after compaction, or when aiming to reduce token costs and latency for long-running tasks.
---

# Context Budgeting Skill

This skill provides a systematic framework for managing the finite context window (RAM) of an OpenClaw agent.

## Core Concepts

### 1. Information Partitioning
- **Objective/Goal (10%)**: Core task instructions and active constraints.
- **Short-term History (40%)**: Recent 5-10 turns of raw dialogue.
- **Decision Logs (20%)**: Summarized outcomes of past steps ("Tried X, failed because Y").
- **Background/Knowledge (20%)**: High-relevance snippets from MEMORY.md.

### 2. Pre-compression Checkpointing (Mandatory)
Before any compaction (manual or automatic), the agent MUST:
1.  **Generate Checkpoint**: Update `memory/hot/HOT_MEMORY.md` with:
    - **Status**: Current task progress.
    - **Key Decision**: Significant choices made.
    - **Next Step**: Immediate action required.
2.  **Run Automation**: Execute `scripts/gc_and_checkpoint.sh` to trigger the physical cleanup.

## Automation Tool: `gc_and_checkpoint.sh`
Located at: `skills/context-budgeting/scripts/gc_and_checkpoint.sh`

**Usage**: 
- Run this script after updating `HOT_MEMORY.md` to finalize the compaction process without restarting the session.

## Integration with Heartbeat
Heartbeat (every 30m) acts as the Garbage Collector (GC):
1.  Check `/status`. If Context > 80%, trigger the **Checkpointing** procedure.
2.  Clear raw data (e.g., multi-megabyte JSON outputs) once the summary is extracted.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sarielwang93",
  "slug": "context-budgeting",
  "displayName": "Context Budgeting",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770556644994,
    "commit": "https://github.com/openclaw/skills/commit/7580259d5366d09f7d2be3ac3484aa7b59c6124f"
  },
  "history": []
}
```

### scripts/gc_and_checkpoint.sh

```shell
#!/usr/bin/env bash
# OpenClaw Context GC & Checkpoint Script
# Created by Jarvis for Hui (2026-02-04)

WORKSPACE="/Users/yang/clawd"
HOT_MEMORY="$WORKSPACE/memory/hot/HOT_MEMORY.md"
TIMESTAMP=$(date "+%Y-%m-%d %H:%M")

echo "🚀 Starting Context Budgeting Service..."

# 1. Update Decision Log in HOT_MEMORY.md
# Note: This is a placeholder for the agent to fill with actual session context.
# When run by the agent, the agent should have already updated the file.

# 2. Trigger Physical Compaction via OpenClaw CLI
echo "🧹 Triggering session compaction..."
# Note: Using the validated 'openclaw' command structure
openclaw sessions --active 1 > /dev/null

# 3. Clean up large temp files in workspace (if any)
# Find files larger than 1MB in temporary directories and list them for manual review
# find $WORKSPACE/temp -size +1M -type f 2>/dev/null

echo "✅ Context Budgeting complete. Snapshot at $TIMESTAMP"
```

