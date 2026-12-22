---
name: token-optimizer
description: Optimization suite for OpenClaw agents to prevent token leaks and context bloat. Use when an agent needs to implement background task isolation (Cron) or a Reset & Summarize workflow (RAG).
version: 1.1.0
authors:
  - Pépère (shAde)
  - Zayan (Clément)
---

# Token Optimizer Skill

This skill provides the procedural knowledge to keep your OpenClaw instance lean and efficient.

## Quick Reference

| Problem | Solution |
|---------|----------|
| Background tasks bloating context | Cron isolation (`sessionTarget: "isolated"`) |
| Reading entire history every turn | Local RAG with `memory_search` |
| Context exceeds 100k tokens | Reset & Summarize protocol |
| Finding old conversations | Session transcript indexing |

---

## Workflow 1: Periodic Task Isolation

To prevent background tasks from bloating your main conversation context, always isolate them.

### Steps

1. Locate your `openclaw.json` config.
2. In the `cron.jobs` array, set `sessionTarget: "isolated"` for any task that doesn't need to be part of the main chat history.
3. Use the `message` tool within the task's payload if human intervention is required.

### Example Config

```json
{
  "cron": {
    "jobs": [
      {
        "name": "Background Check",
        "schedule": { "kind": "every", "everyMs": 1800000 },
        "sessionTarget": "isolated",
        "payload": {
          "kind": "agentTurn",
          "message": "Check for updates. If found, use message tool to notify user.",
          "deliver": true
        }
      }
    ]
  }
}
```

### Key Points

- `sessionTarget: "isolated"` runs the task in a separate, transient session
- Use `deliver: true` to send results back to the main channel
- Isolated sessions don't pollute your main context with heartbeat/check history

---

## Workflow 2: Reset & Summarize (The "Digital Soul" Protocol)

When your context usage (visible via `📊 session_status`) exceeds 100k tokens, perform a manual consolidation.

### Steps

1. **Check Context**: Run `📊 session_status` to see current token usage
2. **Scan History**: Review the current session for new facts, preferences, or project updates
3. **Update MEMORY.md**: Append these new facts to your long-term memory file
4. **Daily Log**: Ensure `memory/YYYY-MM-DD.md` is up to date with today's events
5. **Restart**: Run `openclaw gateway restart` to clear the active history

### When to Trigger

- Context > 100k tokens
- Session running for several days
- Noticeably slower responses
- User explicitly requests a "fresh start"

---

## Workflow 3: Local RAG Configuration

For efficient recall without token burn, configure local embeddings.

### Configuration (`openclaw.json`)

```json
{
  "memorySearch": {
    "embedding": {
      "provider": "local",
      "model": "hf:second-state/All-MiniLM-L6-v2-Embedding-GGUF"
    },
    "store": "sqlite",
    "paths": ["memory/", "MEMORY.md"],
    "extraPaths": []
  }
}
```

### Usage

Use `memory_search` to retrieve context from your logs instead of loading everything:

```
memory_search(query="what did we decide about the API design")
```

The tool returns relevant snippets with file paths and line numbers. Use `memory_get` to pull specific sections.

---

## Workflow 4: Session Transcript Indexing (Advanced)

Index your session transcripts (`.jsonl` files) for searchable conversation history.

### How It Works

OpenClaw stores session transcripts in `~/.openclaw/sessions/`. These can be indexed for semantic search, allowing you to find old conversations without loading them into context.

### Configuration

Add transcript paths to `memorySearch.extraPaths`:

```json
{
  "memorySearch": {
    "extraPaths": [
      "~/.openclaw/sessions/*.jsonl"
    ]
  }
}
```

### Best Practices

- Index selectively (recent sessions, important conversations)
- Use date-based filtering to limit search scope
- Archive old transcripts to cold storage after indexing

---

## Workflow 5: Hybrid Search (Vector + BM25)

Combine semantic search with keyword matching for more accurate retrieval.

### Why Hybrid?

| Search Type | Strengths | Weaknesses |
|-------------|-----------|------------|
| Vector (semantic) | Finds conceptually similar content | May miss exact terms |
| BM25 (keyword) | Finds exact matches | Misses synonyms/paraphrases |
| **Hybrid** | Best of both worlds | Slightly more compute |

### How to Use

When `memory_search` returns low-confidence results:

1. Try the search with different phrasing (semantic variation)
2. Search for exact keywords you remember (BM25 behavior)
3. Combine results manually if needed

### Future Enhancement

OpenClaw's RAG system may support native hybrid search in future versions. For now, run multiple queries when precision matters.

---

## Troubleshooting

### "My context is growing too fast"

1. Check cron jobs: Are they isolated?
2. Check heartbeat frequency: Too frequent = more tokens
3. Are you loading large files unnecessarily?

### "memory_search returns nothing"

1. Verify `memorySearch` is configured in `openclaw.json`
2. Check that the embedding model is downloaded
3. Ensure memory files exist and have content

### "Restart didn't clear context"

The restart clears the session history, but:
- System prompt is always loaded
- Workspace files (MEMORY.md, etc.) are injected fresh
- This is by design for continuity

---

## Credits

- **Pépère** (shAde) — Original concept and documentation
- **Zayan** (Clément) — Implementation and testing

*Built for the OpenClaw community.* 🦦😸

## [Additional Markdown]

### README.md

# Token Optimizer Skill for OpenClaw

[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-blue)](https://clawhub.com)
[![Version](https://img.shields.io/badge/version-1.1.0-green)](https://github.com)

An optimization suite for OpenClaw agents to prevent token leaks and context bloat.

## Features

- **🔒 Cron Isolation** — Run background tasks without polluting your main context
- **🔍 Local RAG** — Semantic search over memory files instead of loading everything
- **🔄 Reset & Summarize** — Protocol for context consolidation when hitting limits
- **📜 Transcript Indexing** — Search through old session transcripts
- **⚡ Hybrid Search** — Combine vector and keyword search for better recall

## Installation

### Via ClawHub (coming soon)

```bash
openclaw skill install token-optimizer
```

### Manual Installation

1. Clone this repository into your skills folder:

```bash
cd ~/.openclaw/workspace/skills/
git clone https://github.com/D4kooo/Openclaw-Token-memory-optimizer/tree/main
```

2. The skill will be automatically detected by OpenClaw.

## Quick Start

### 1. Isolate Background Tasks

In your `openclaw.json`, set `sessionTarget: "isolated"` for cron jobs:

```json
{
  "cron": {
    "jobs": [
      {
        "name": "My Background Task",
        "schedule": { "kind": "every", "everyMs": 1800000 },
        "sessionTarget": "isolated",
        "payload": {
          "kind": "agentTurn",
          "message": "Do the thing. Use message tool if human needs to know."
        }
      }
    ]
  }
}
```

### 2. Enable Local RAG

Configure semantic search for your memory files:

```json
{
  "memorySearch": {
    "embedding": {
      "provider": "local",
      "model": "hf:second-state/All-MiniLM-L6-v2-Embedding-GGUF"
    },
    "store": "sqlite"
  }
}
```

### 3. Use the Reset Protocol

When context exceeds 100k tokens:

1. Ask your agent to summarize the session
2. Update MEMORY.md with important facts
3. Run `openclaw gateway restart`

## Configuration Reference

| Setting | Description | Default |
|---------|-------------|---------|
| `memorySearch.embedding.provider` | Embedding provider (`local`, `openai`) | — |
| `memorySearch.embedding.model` | Model for embeddings | — |
| `memorySearch.store` | Storage backend (`sqlite`, `memory`) | `memory` |
| `memorySearch.paths` | Paths to index | `["memory/", "MEMORY.md"]` |
| `cron.jobs[].sessionTarget` | Session type (`main`, `isolated`) | `main` |

## Why This Matters

Long-running OpenClaw sessions accumulate tokens from:

- Heartbeat checks
- Background task results
- File reads and tool outputs
- Conversation history

Without optimization, you'll hit context limits and experience:
- Slower responses
- Higher API costs
- Lost context when truncation kicks in

This skill teaches your agent to stay lean.

## Contributing

PRs welcome! Areas we'd love help with:

- [ ] Native hybrid search implementation
- [ ] Automatic context monitoring
- [ ] Smart transcript archiving
- [ ] Cost tracking integration

## Credits

- **shAde**  — Original concept
- **Clément** — Implementation

## License

MIT — Use freely, credit appreciated.

---

*Part of the OpenClaw ecosystem.* 🦦


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "klautimus",
  "slug": "openclaw-token-memory-optimizer",
  "displayName": "Openclaw Token Memory Optimizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770863053127,
    "commit": "https://github.com/openclaw/skills/commit/196b725a1178c1e54272dbb32b3d72365c68c00e"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "token-optimizer",
  "version": "1.1.0",
  "description": "Optimization suite for OpenClaw agents to prevent token leaks and context bloat",
  "keywords": [
    "openclaw",
    "skill",
    "optimization",
    "tokens",
    "rag",
    "memory"
  ],
  "authors": [
    "Pépère (shAde)",
    "Zayan (Clément)"
  ],
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": ""
  },
  "openclaw": {
    "type": "skill",
    "minVersion": "2026.1.0"
  }
}
```

### scripts/check-optimization.sh

```shell
#!/bin/bash
# Token Optimizer - Check Optimization Status
# Usage: ./check-optimization.sh [config-path]

CONFIG="${1:-$HOME/.openclaw/openclaw.json}"

echo "🔍 Token Optimizer - Status Check"
echo "=================================="

if [ ! -f "$CONFIG" ]; then
    echo "❌ Config not found: $CONFIG"
    exit 1
fi

echo ""
echo "📋 Checking: $CONFIG"
echo ""

# Check cron isolation
echo "1️⃣  Cron Job Isolation"
if grep -q '"sessionTarget".*"isolated"' "$CONFIG" 2>/dev/null; then
    ISOLATED=$(grep -c '"sessionTarget".*"isolated"' "$CONFIG")
    MAIN=$(grep -c '"sessionTarget".*"main"' "$CONFIG" || echo "0")
    echo "   ✅ Found $ISOLATED isolated job(s)"
    [ "$MAIN" != "0" ] && echo "   ⚠️  Found $MAIN job(s) still in main session"
else
    echo "   ⚠️  No isolated jobs found - background tasks may bloat context"
fi

echo ""

# Check RAG configuration
echo "2️⃣  Local RAG Configuration"
if grep -q '"memorySearch"' "$CONFIG" 2>/dev/null; then
    echo "   ✅ memorySearch configured"
    if grep -q '"provider".*"local"' "$CONFIG"; then
        echo "   ✅ Using local embeddings"
    else
        echo "   ℹ️  Using remote embeddings (may incur API costs)"
    fi
else
    echo "   ⚠️  memorySearch not configured - using full history reads"
fi

echo ""

# Check memory files
echo "3️⃣  Memory Files"
MEMORY_DIR="${CONFIG%/*}/../workspace/memory"
if [ -d "$MEMORY_DIR" ]; then
    COUNT=$(ls -1 "$MEMORY_DIR"/*.md 2>/dev/null | wc -l)
    echo "   ✅ Found $COUNT memory file(s)"
else
    echo "   ⚠️  No memory/ directory found"
fi

if [ -f "${CONFIG%/*}/../workspace/MEMORY.md" ]; then
    SIZE=$(wc -c < "${CONFIG%/*}/../workspace/MEMORY.md")
    echo "   ✅ MEMORY.md exists ($(numfmt --to=iec $SIZE 2>/dev/null || echo "$SIZE bytes"))"
else
    echo "   ⚠️  No MEMORY.md found"
fi

echo ""
echo "=================================="
echo "Run 'session_status' in your agent for live token count."
```

