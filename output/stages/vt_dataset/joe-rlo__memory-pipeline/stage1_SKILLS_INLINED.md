---
name: memory-pipeline
description: Complete agent memory + performance system. Extracts structured facts, builds knowledge graphs, generates briefings, and enforces execution discipline via pre-game routines, tool policies, result compression, and after-action reviews. Includes external knowledge ingestion (ChatGPT exports, etc.) into searchable memory. Use when working on memory management, briefing generation, knowledge consolidation, external data ingestion, agent consistency, or improving execution quality across sessions.
---

# Memory Pipeline

**Give your AI agent a memory that actually works.**

AI agents wake up blank every session. Memory Pipeline fixes that — it extracts what matters from past conversations, connects the dots, and generates a daily briefing so your agent starts each session primed instead of clueless.

## What It Does

| Component | When it runs | What it does |
|-----------|-------------|--------------|
| **Extract** | Between sessions | Pulls structured facts (decisions, preferences, learnings) from daily notes and transcripts |
| **Link** | Between sessions | Builds a knowledge graph — connects related facts, flags contradictions |
| **Brief** | Between sessions | Generates a compact `BRIEFING.md` loaded at session start |
| **Ingest** | On demand | Imports external knowledge (ChatGPT exports, etc.) into searchable memory |
| **Performance Hooks** | During sessions | Pre-game briefing injection, tool discipline, output compression, after-action review |

## Why This Is Different

Most "memory" solutions are just vector search over chat logs. This is a **cognitive architecture** — inspired by how human memory actually works:

- **Extraction over accumulation** — Instead of dumping everything into a database, it identifies what's worth remembering: decisions, preferences, learnings, commitments. The rest is noise.
- **Knowledge graph, not just embeddings** — Facts get linked to each other with bidirectional relationships. Your agent doesn't just find similar text — it understands that a decision about your tech stack relates to a project deadline relates to a preference you stated three weeks ago.
- **Briefing over retrieval** — Rather than hoping the right context gets retrieved at query time, your agent starts every session with a curated cheat sheet. Active projects, recent decisions, personality reminders. Zero cold-start lag.
- **No mid-swing coaching** — Borrowed from performance psychology. Corrections happen *between* sessions, not during. The after-action review feeds into the next briefing. The loop is closed — just not mid-execution.

## Quick Start

### Install

```bash
clawdhub install memory-pipeline
```

### Setup

```bash
bash skills/memory-pipeline/scripts/setup.sh
```

The setup script will detect your workspace, check dependencies (Python 3 + any LLM API key), create the `memory/` directory, and run the full pipeline.

### Requirements

- **Python 3**
- **At least one LLM API key** (auto-detected):
  - OpenAI (`OPENAI_API_KEY` or `~/.config/openai/api_key`)
  - Anthropic (`ANTHROPIC_API_KEY` or `~/.config/anthropic/api_key`)
  - Gemini (`GEMINI_API_KEY` or `~/.config/gemini/api_key`)

### Run Manually

```bash
# Full pipeline
python3 skills/memory-pipeline/scripts/memory-extract.py
python3 skills/memory-pipeline/scripts/memory-link.py
python3 skills/memory-pipeline/scripts/memory-briefing.py
```

### Automate via Heartbeat

Add to your `HEARTBEAT.md` for daily automatic runs:

```markdown
### Daily Memory Pipeline
- **Frequency:** Once per day (morning)
- **Action:** Run the memory pipeline:
  1. `python3 skills/memory-pipeline/scripts/memory-extract.py`
  2. `python3 skills/memory-pipeline/scripts/memory-link.py`
  3. `python3 skills/memory-pipeline/scripts/memory-briefing.py`
```

## Import External Knowledge

Already have years of conversations in ChatGPT? Import them so your agent knows what you know.

### ChatGPT Export

```bash
# 1. Export from ChatGPT: Settings → Data Controls → Export Data
# 2. Drop the zip in your workspace
# 3. Run:
python3 skills/memory-pipeline/scripts/ingest-chatgpt.py ~/imports/chatgpt-export.zip

# Preview first (recommended):
python3 skills/memory-pipeline/scripts/ingest-chatgpt.py ~/imports/chatgpt-export.zip --dry-run
```

**What it does:**
- Parses ChatGPT's conversation tree format
- Filters out throwaway conversations (configurable: `--min-turns`, `--min-length`)
- Supports topic exclusion (edit `EXCLUDE_PATTERNS` to skip unwanted topics)
- Outputs clean, dated markdown files to `memory/knowledge/chatgpt/`
- Files are automatically indexed by OpenClaw's semantic search

**Options:**
- `--dry-run` — Preview without writing files
- `--keep-all` — Skip all filtering
- `--min-turns N` — Minimum user messages to keep (default: 2)
- `--min-length N` — Minimum total characters (default: 200)

### Adding Other Sources

The pattern is extensible. Create `ingest-<source>.py`, parse the format, write markdown to `memory/knowledge/<source>/`. The indexer handles the rest.

## How the Pipeline Works

### Stage 1: Extract

**Script:** `memory-extract.py`

Reads daily notes (`memory/YYYY-MM-DD.md`) and session transcripts, then uses an LLM to extract structured facts:

```json
{"type": "decision", "content": "Use Rust for the backend", "subject": "Project Architecture", "confidence": 0.9}
{"type": "preference", "content": "Prefers Google Drive over Notion", "subject": "Tools", "confidence": 0.95}
```

**Output:** `memory/extracted.jsonl`

### Stage 2: Link

**Script:** `memory-link.py`

Takes extracted facts and builds a knowledge graph:
- Generates embeddings for semantic similarity
- Creates bidirectional links between related facts
- Detects contradictions and marks superseded facts
- Auto-generates domain tags

**Output:** `memory/knowledge-graph.json` + `memory/knowledge-summary.md`

### Stage 3: Briefing

**Script:** `memory-briefing.py`

Generates a compact daily briefing (< 2000 chars) combining:
- Personality traits (from `SOUL.md`)
- User context (from `USER.md`)
- Active projects and recent decisions
- Open todos

**Output:** `BRIEFING.md` (workspace root)

## Performance Hooks (Optional)

Four lifecycle hooks that enforce execution discipline during sessions. Based on a principle from performance psychology: **separate preparation from execution**.

```
User Message → Agent Loop
  ├── before_agent_start  →  Briefing packet (memory + checklist)
  ├── before_tool_call    →  Policy enforcement (deny list)
  ├── tool_result_persist →  Output compression (prevent context bloat)
  └── agent_end           →  After-action review (durable notes)
```

### Configuration

```json
{
  "enabled": true,
  "briefing": {
    "maxChars": 6000,
    "checklist": [
      "Restate the task in one sentence.",
      "List constraints and success criteria.",
      "Retrieve only the minimum relevant memory.",
      "Prefer tools over guessing when facts matter."
    ],
    "memoryFiles": ["memory/IDENTITY.md", "memory/PROJECTS.md"]
  },
  "tools": {
    "deny": ["dangerous_tool"],
    "maxToolResultChars": 12000
  },
  "afterAction": {
    "writeMemoryFile": "memory/AFTER_ACTION.md",
    "maxBullets": 8
  }
}
```

### Hook Details

| Hook | What it does |
|------|-------------|
| `before_agent_start` | Loads memory files, builds bounded briefing packet, injects into system prompt |
| `before_tool_call` | Checks tool against deny list, prevents unsafe calls |
| `tool_result_persist` | Head (60%) + tail (30%) compression of large results |
| `agent_end` | Appends session summary to memory file with tools used and outcomes |

## Output Files

| File | Location | Purpose |
|------|----------|---------|
| `BRIEFING.md` | Workspace root | Daily context cheat sheet |
| `extracted.jsonl` | `memory/` | All extracted facts (append-only) |
| `knowledge-graph.json` | `memory/` | Full graph with embeddings and links |
| `knowledge-summary.md` | `memory/` | Human-readable graph summary |
| `knowledge/chatgpt/*.md` | `memory/` | Ingested ChatGPT conversations |

## Customization

- **Change LLM models** — Edit model names in each script (supports OpenAI, Anthropic, Gemini)
- **Adjust extraction** — Modify the extraction prompt in `memory-extract.py` to focus on different fact types
- **Tune link sensitivity** — Change the similarity threshold in `memory-link.py` (default: 0.3)
- **Filter ingestion** — Edit `EXCLUDE_PATTERNS` in `ingest-chatgpt.py` for topic exclusion

## Troubleshooting

| Problem | Fix |
|---------|-----|
| No facts extracted | Check that daily notes or transcripts exist; verify API key |
| Low-quality links | Add OpenAI key for embedding-based similarity; adjust threshold |
| Briefing too long | Reduce facts in template or let LLM generation handle it (auto-constrained to 2000 chars) |

## See Also

- [Setup Guide](references/setup.md) — Detailed installation and configuration

## [Additional Markdown]

### references/setup.md

# Memory Pipeline Setup Guide

Complete setup instructions for the memory-pipeline skill.

## Prerequisites

1. **Python 3.8+** with `requests` library
2. **LLM API Key** — At least one of:
   - OpenAI (recommended — enables embeddings for better linking)
   - Anthropic (Claude Haiku)
   - Gemini (Flash)

## Installation Steps

### 1. Install the Skill

If you received a `.skill` file:
```bash
clawdbot skills install memory-pipeline.skill
```

Or if working with source:
```bash
# Copy to your skills directory
cp -r memory-pipeline ~/.clawdbot/skills/
```

### 2. Set Up API Keys

Choose one (or more) providers:

**OpenAI** (recommended for embeddings):
```bash
# Via environment
export OPENAI_API_KEY="sk-..."

# Via config file
mkdir -p ~/.config/openai
echo "sk-..." > ~/.config/openai/api_key
chmod 600 ~/.config/openai/api_key
```

**Anthropic:**
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
# OR
mkdir -p ~/.config/anthropic
echo "sk-ant-..." > ~/.config/anthropic/api_key
chmod 600 ~/.config/anthropic/api_key
```

**Gemini:**
```bash
export GEMINI_API_KEY="..."
# OR
mkdir -p ~/.config/gemini
echo "..." > ~/.config/gemini/api_key
chmod 600 ~/.config/gemini/api_key
```

### 3. Install Python Dependencies

```bash
pip3 install requests
```

### 4. Make Scripts Executable

```bash
cd ~/.clawdbot/skills/memory-pipeline/scripts
chmod +x memory-extract.py memory-link.py memory-briefing.py
```

### 5. Test the Pipeline

Run each script to verify setup:

```bash
cd ~/.clawdbot/skills/memory-pipeline/scripts

# Extract facts
./memory-extract.py

# Build knowledge graph (requires extracted facts)
./memory-link.py

# Generate briefing (works even without facts)
./memory-briefing.py
```

Check the output:
```bash
ls -lh ~/workspace/memory/
cat ~/workspace/BRIEFING.md
```

## Workspace Setup

The scripts auto-detect your workspace, but you can set it explicitly:

```bash
export CLAWDBOT_WORKSPACE="/path/to/your/workspace"
```

Or create the standard workspace:
```bash
mkdir -p ~/.clawdbot/workspace/memory
```

### Expected Workspace Structure

```
workspace/
├── SOUL.md              # Personality definition (optional)
├── USER.md              # User context (optional)
├── IDENTITY.md          # Agent identity (optional)
├── BRIEFING.md          # Generated daily briefing (output)
├── todos.md             # Task lists (optional)
├── memory/
│   ├── YYYY-MM-DD.md    # Daily notes (input)
│   ├── extracted.jsonl  # Extracted facts (output)
│   ├── knowledge-graph.json  # Knowledge graph (output)
│   └── knowledge-summary.md  # Summary (output)
└── ...
```

Session transcripts are read from:
```
~/.clawdbot/agents/main/sessions/*.jsonl
```

## Automation with HEARTBEAT.md

Add to your workspace's `HEARTBEAT.md` to run automatically:

```markdown
# Heartbeat Tasks

Check these tasks periodically (2-4x per day) and rotate through them:

## Memory Consolidation (Daily)

Run once per day, preferably in the morning:

**Check time:** If it's after 8:00 AM and hasn't run today, proceed.

**Steps:**
1. Extract facts from yesterday's notes:
   ```bash
   cd $CLAWDBOT_WORKSPACE && python3 ~/.clawdbot/skills/memory-pipeline/scripts/memory-extract.py
   ```

2. Build knowledge graph:
   ```bash
   cd $CLAWDBOT_WORKSPACE && python3 ~/.clawdbot/skills/memory-pipeline/scripts/memory-link.py
   ```

3. Generate fresh briefing:
   ```bash
   cd $CLAWDBOT_WORKSPACE && python3 ~/.clawdbot/skills/memory-pipeline/scripts/memory-briefing.py
   ```

**Track execution:** Update `memory/heartbeat-state.json`:
```json
{
  "lastChecks": {
    "memory_consolidation": 1703275200
  }
}
```

## Weekly Review (Optional)

Once per week (Sunday evening):
- Read `memory/knowledge-summary.md` for insights
- Review recent decisions in `extracted.jsonl`
- Archive or clean up old daily notes (>30 days)
```

### Tracking Execution

To prevent duplicate runs, maintain state in `memory/heartbeat-state.json`:

```python
import json
import time
from pathlib import Path

state_file = Path("memory/heartbeat-state.json")
state = json.loads(state_file.read_text()) if state_file.exists() else {}

# Check last run
last_run = state.get("lastChecks", {}).get("memory_consolidation", 0)
now = int(time.time())

# Only run if >18 hours since last run
if now - last_run > 18 * 3600:
    # Run pipeline
    ...
    
    # Update state
    state.setdefault("lastChecks", {})["memory_consolidation"] = now
    state_file.write_text(json.dumps(state, indent=2))
```

## Daily Note Format

The extraction works best with structured daily notes. Example format:

```markdown
# 2025-01-15

## Conversations
- Discussed memory pipeline implementation with user
- Decided to use multi-provider LLM support (OpenAI, Anthropic, Gemini)
- User prefers auto-detection of workspace paths over hardcoded values

## Decisions
- Will package memory-pipeline as a Clawdbot skill
- Scripts should be generalized, not tied to specific personalities
- BRIEFING.md generation should read SOUL.md for personality hints

## Learnings
- Clawdbot skills use YAML frontmatter in SKILL.md for triggering
- The progressive disclosure pattern keeps context window efficient
- Skills can bundle scripts, references, and assets

## Todos
- [ ] Test scripts parse without errors
- [ ] Package skill with package_skill.py
- [ ] Document setup steps in references/setup.md
```

## Output Files Explained

### extracted.jsonl

JSONL file (one JSON object per line) containing all extracted facts:

```json
{"type": "decision", "content": "Will use multi-provider LLM support", "subject": "memory-pipeline", "confidence": 0.9, "date": "2025-01-15", "source": "daily-note"}
{"type": "learning", "content": "Clawdbot skills use progressive disclosure to manage context", "subject": "Clawdbot", "confidence": 0.85, "date": "2025-01-15", "source": "daily-note"}
```

This file is **append-only** and **deduplicated** — new facts are only added if they don't already exist.

### knowledge-graph.json

Full knowledge graph structure:

```json
{
  "nodes": [
    {
      "id": 0,
      "type": "decision",
      "content": "...",
      "subject": "...",
      "date": "2025-01-15",
      "confidence": 0.9,
      "keywords": ["keyword1", "keyword2"],
      "tags": ["decision", "project-name"],
      "embedding": [0.123, -0.456, ...],
      "links": [1, 5, 12]
    }
  ],
  "links": [
    {
      "source": 0,
      "target": 1,
      "strength": 0.85,
      "type": "related"
    }
  ],
  "metadata": {
    "created": "2025-01-15T10:30:00",
    "total_facts": 42,
    "has_embeddings": true
  }
}
```

### knowledge-summary.md

Human-readable summary organized by:
- Facts grouped by subject
- Recent decisions
- Recent learnings
- Contradiction tracking

### BRIEFING.md

Daily briefing loaded at session start (requires OpenClaw context loading).

Example output:

```markdown
# BRIEFING.md
*Auto-generated 2025-01-15 10:30*

## Personality Quick-Check
- Professional but direct communication style
- Prefers efficiency over verbosity
- Values technical accuracy

## Active Projects
- **memory-pipeline**: Implementing generalized memory consolidation system
- **Clawdbot**: Contributing skills and improvements
- **documentation**: Writing setup guides and references

## Recent Decisions
- Will package memory-pipeline as installable skill
- Scripts auto-detect workspace paths instead of hardcoding
- Support multiple LLM providers for flexibility

## Key Context
- Working with Clawdbot skill system
- Following progressive disclosure pattern for documentation
- API keys set via environment or ~/.config files

## Don't Forget
- Check `memory_search` BEFORE answering questions about past work
- Write important decisions and learnings to daily notes
```

## Troubleshooting

### "No source text found to extract from"

**Cause:** No daily notes or session transcripts exist.

**Solution:**
1. Create a daily note: `echo "# $(date +%Y-%m-%d)" > workspace/memory/$(date +%Y-%m-%d).md`
2. Or wait for session transcripts to accumulate in `~/.clawdbot/agents/main/sessions/`

### "No API key found"

**Cause:** No LLM API key configured.

**Solution:** Set one of the API keys as shown in step 2 above.

### "Embedding error" or low-quality links

**Cause:** OpenAI API key not available (falling back to keyword similarity).

**Solution:** Add OpenAI API key for better embedding-based linking.

### Scripts not executable

**Cause:** File permissions.

**Solution:**
```bash
chmod +x ~/.clawdbot/skills/memory-pipeline/scripts/*.py
```

### Empty or poor quality briefing

**Cause:** Not enough extracted facts or LLM generation failed.

**Solution:**
1. Run `memory-extract.py` first to populate facts
2. Check API key is working
3. Falls back to template-based briefing if LLM fails (this is expected behavior)

## Advanced Configuration

### Custom Workspace Location

Set explicitly in scripts or via environment:

```bash
export CLAWDBOT_WORKSPACE="/custom/path"
```

### Different LLM Models

Edit the scripts to use different models:

**memory-extract.py:**
- Line ~75: Change `"model": "gpt-4o-mini"` to your preferred model

**memory-link.py:**
- Line ~60: Change `"model": "text-embedding-3-small"` for embeddings

**memory-briefing.py:**
- Line ~145: Change model for briefing generation

### Extraction Prompt Customization

Edit `memory-extract.py` around line 75-85 to customize what gets extracted:

```python
prompt = f"""Extract structured facts focusing on:
- Technical decisions and architecture choices
- API integrations and their configurations
- Performance metrics and optimizations
- Bug fixes and their root causes

For each fact, output JSON with: type, content, subject, confidence

Text to analyze:
{text[:8000]}"""
```

### Link Similarity Threshold

In `memory-link.py` line ~195:

```python
# Default: 0.3 (30% similarity)
if similarity > 0.3:  # Adjust this value
    # Create link
```

Lower = more links (potentially noisy)  
Higher = fewer links (potentially missing connections)

## Integration with Other Skills

The memory-pipeline outputs can be used by other skills:

**memory_search skill** (if available):
- Query `extracted.jsonl` for past facts
- Search `knowledge-graph.json` for related information

**context-manager skill** (if available):
- Load relevant sections from `knowledge-summary.md`
- Include BRIEFING.md in session context

**agent-reflection skill** (if available):
- Analyze `knowledge-graph.json` for patterns
- Identify gaps in knowledge or contradictions

## Migration from Existing Systems

If you have existing memory files:

1. **Convert to daily notes format:**
   ```bash
   # Your existing notes → memory/YYYY-MM-DD.md format
   ```

2. **Run initial extraction:**
   ```bash
   ./memory-extract.py
   ```

3. **Build graph:**
   ```bash
   ./memory-link.py
   ```

The system is additive — it won't break existing files.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joe-rlo",
  "slug": "memory-pipeline",
  "displayName": "Memory Pipeline",
  "latest": {
    "version": "0.4.0",
    "publishedAt": 1770036749512,
    "commit": "https://github.com/clawdbot/skills/commit/53bbcdaf81ffb952da80e6a0302a62a4f1d176a0"
  },
  "history": [
    {
      "version": "0.3.0",
      "publishedAt": 1769916469729,
      "commit": "https://github.com/clawdbot/skills/commit/9c3eb73bb98c49a1e459bc1ec311cd30e3a7f29c"
    },
    {
      "version": "0.2.0",
      "publishedAt": 1769892255752,
      "commit": "https://github.com/clawdbot/skills/commit/df8b8d6f8d91980901a81df4a35b204236e2d106"
    }
  ]
}
```

### openclaw.plugin.json

```json
{
  "id": "memory-pipeline",
  "name": "Memory Pipeline + Performance Routine",
  "description": "Complete agent memory system: fact extraction, knowledge graph, daily briefings, pre-game routine hooks, tool discipline, and after-action review.",
  "kind": "memory",
  "version": "0.1.0",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": { "type": "boolean", "default": true },
      "briefing": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "maxChars": { "type": "number", "default": 6000 },
          "checklist": {
            "type": "array",
            "items": { "type": "string" },
            "default": [
              "Restate the task in one sentence.",
              "List constraints and success criteria.",
              "Retrieve only the minimum relevant memory.",
              "Prefer tools over guessing when facts matter."
            ]
          },
          "memoryFiles": {
            "type": "array",
            "items": { "type": "string" },
            "default": ["memory/IDENTITY.md", "memory/PROJECTS.md"]
          }
        },
        "default": {}
      },
      "tools": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "deny": { "type": "array", "items": { "type": "string" }, "default": [] },
          "maxToolResultChars": { "type": "number", "default": 12000 }
        },
        "default": {}
      },
      "afterAction": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "writeMemoryFile": { "type": "string", "default": "memory/AFTER_ACTION.md" },
          "maxBullets": { "type": "number", "default": 8 }
        },
        "default": {}
      }
    },
    "required": ["enabled"]
  }
}
```

### scripts/ingest-chatgpt.py

```python
#!/usr/bin/env python3
"""
Ingest ChatGPT export into structured memory files.

Usage:
  python3 scripts/ingest-chatgpt.py imports/conversations.json
  python3 scripts/ingest-chatgpt.py imports/chatgpt-export.zip

Options:
  --min-turns N     Skip conversations with fewer than N user messages (default: 2)
  --min-length N    Skip conversations where total content < N chars (default: 200)
  --keep-all        Keep everything, no filtering
  --dry-run         Show what would be created without writing files
"""

import json
import sys
import os
import re
import zipfile
import argparse
from datetime import datetime, timezone
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "memory" / "knowledge" / "chatgpt"


def extract_conversations_json(source_path: str) -> list:
    """Extract conversations.json from a zip or read directly."""
    path = Path(source_path)
    
    if path.suffix == ".zip":
        with zipfile.ZipFile(path) as zf:
            # Look for conversations.json in the zip
            candidates = [n for n in zf.namelist() if n.endswith("conversations.json")]
            if not candidates:
                print(f"ERROR: No conversations.json found in {path}")
                print(f"  Contents: {zf.namelist()[:20]}")
                sys.exit(1)
            with zf.open(candidates[0]) as f:
                return json.load(f)
    elif path.suffix == ".json":
        with open(path) as f:
            return json.load(f)
    else:
        print(f"ERROR: Unsupported file type: {path.suffix}")
        sys.exit(1)


def traverse_conversation(mapping: dict) -> list:
    """Walk the message tree in order, returning [(role, text, timestamp), ...]"""
    if not mapping:
        return []
    
    # Find the root node (no parent or parent not in mapping)
    root_id = None
    for node_id, node in mapping.items():
        parent = node.get("parent")
        if parent is None or parent not in mapping:
            root_id = node_id
            break
    
    if not root_id:
        return []
    
    # Walk the tree depth-first, following first child
    messages = []
    current_id = root_id
    visited = set()
    
    while current_id and current_id not in visited:
        visited.add(current_id)
        node = mapping.get(current_id, {})
        msg = node.get("message")
        
        if msg and msg.get("content"):
            content = msg["content"]
            role = msg.get("author", {}).get("role", "unknown")
            
            # Extract text from content parts
            text = ""
            if content.get("content_type") == "text" and content.get("parts"):
                text = "\n".join(
                    str(p) for p in content["parts"] 
                    if isinstance(p, str) and p.strip()
                )
            elif content.get("content_type") == "code" and content.get("text"):
                text = f"```\n{content['text']}\n```"
            
            timestamp = msg.get("create_time")
            
            if text.strip() and role in ("user", "assistant"):
                messages.append((role, text.strip(), timestamp))
        
        # Follow children (take the first/main branch)
        children = node.get("children", [])
        current_id = children[0] if children else None
    
    return messages


def slugify(text: str, max_len: int = 60) -> str:
    """Convert title to filesystem-safe slug."""
    if not text:
        text = "untitled"
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    text = re.sub(r'-+', '-', text)
    return text[:max_len].rstrip('-')


def format_conversation(title: str, messages: list, create_time: float) -> str:
    """Format a conversation as clean markdown."""
    date_str = "Unknown date"
    if create_time:
        dt = datetime.fromtimestamp(create_time, tz=timezone.utc)
        date_str = dt.strftime("%Y-%m-%d")
    
    lines = [
        f"# {title}",
        f"**Source:** ChatGPT | **Date:** {date_str} | **Turns:** {len([m for m in messages if m[0] == 'user'])}",
        "",
    ]
    
    for role, text, ts in messages:
        if role == "user":
            lines.append(f"## Q: {text[:120]}")
            if len(text) > 120:
                lines.append("")
                lines.append(text)
        else:
            lines.append("")
            lines.append(text)
        lines.append("")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Ingest ChatGPT exports into memory")
    parser.add_argument("source", help="Path to conversations.json or export zip")
    parser.add_argument("--min-turns", type=int, default=2, help="Min user messages to keep (default: 2)")
    parser.add_argument("--min-length", type=int, default=200, help="Min total chars to keep (default: 200)")
    parser.add_argument("--keep-all", action="store_true", help="Keep all conversations")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing")
    args = parser.parse_args()
    
    print(f"📂 Loading from: {args.source}")
    conversations = extract_conversations_json(args.source)
    print(f"📊 Found {len(conversations)} conversations")
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # Topic exclusion filters (case-insensitive, checked against title + first few messages)
    EXCLUDE_PATTERNS = [
        r'asthma', r'pediatric', r'inhaler', r'school.nurse', r'sbhc',
        r'\birb\b', r'pcori', r'\bnih\b', r'\br01\b', r'school.based.health',
        r'\bchc\b', r'flovent', r'albuterol', r'intervention.fidelity',
        r'umass', r'glp-1', r'cognitive.testing', r'research.letter',
        r'journal.submission', r'letter.of.support', r'dropout.rate',
        r'navigator.effectiveness', r'nebulizer', r'spirometry',
        r'pulmonary', r'bronchial', r'wheez', r'aafa',
        r'school.health.center', r'clinical.trial', r'fte.for.nih',
    ]
    exclude_re = re.compile('|'.join(EXCLUDE_PATTERNS), re.IGNORECASE)
    
    kept = 0
    skipped = 0
    excluded = 0
    total_chars = 0
    
    # Track slugs to handle duplicates
    used_slugs = {}
    
    for conv in conversations:
        title = conv.get("title") or "Untitled"
        create_time = conv.get("create_time")
        mapping = conv.get("mapping", {})
        
        messages = traverse_conversation(mapping)
        
        if not messages:
            skipped += 1
            continue
        
        user_turns = len([m for m in messages if m[0] == "user"])
        total_text = sum(len(m[1]) for m in messages)
        
        # Filter
        if not args.keep_all:
            if user_turns < args.min_turns:
                skipped += 1
                continue
            if total_text < args.min_length:
                skipped += 1
                continue
        
        # Exclusion filter: check title + first few user messages
        check_text = title + " " + " ".join(
            m[1][:500] for m in messages[:6] if m[0] == "user"
        )
        if exclude_re.search(check_text):
            excluded += 1
            continue
        
        # Generate filename
        date_prefix = ""
        if create_time:
            dt = datetime.fromtimestamp(create_time, tz=timezone.utc)
            date_prefix = dt.strftime("%Y%m%d-")
        
        slug = slugify(title)
        if not slug:
            slug = "untitled"
        
        full_slug = f"{date_prefix}{slug}"
        
        # Handle duplicate slugs
        if full_slug in used_slugs:
            used_slugs[full_slug] += 1
            full_slug = f"{full_slug}-{used_slugs[full_slug]}"
        else:
            used_slugs[full_slug] = 1
        
        filename = f"{full_slug}.md"
        filepath = OUTPUT_DIR / filename
        
        content = format_conversation(title, messages, create_time)
        
        if args.dry_run:
            print(f"  Would write: {filename} ({user_turns} turns, {total_text} chars)")
        else:
            with open(filepath, "w") as f:
                f.write(content)
        
        kept += 1
        total_chars += total_text
    
    print(f"\n✅ Done!")
    print(f"  Kept: {kept} conversations")
    print(f"  Skipped: {skipped} (below thresholds)")
    print(f"  Excluded: {excluded} (matched exclusion filters)")
    print(f"  Total content: {total_chars:,} characters")
    print(f"  Output: {OUTPUT_DIR}/")
    
    if args.dry_run:
        print(f"\n  (Dry run — no files written)")


if __name__ == "__main__":
    main()
```

### scripts/memory-briefing.py

```python
#!/usr/bin/env python3
"""
Daily Briefing Generator for Clawdbot AI Agents
Generates BRIEFING.md — a compact context file loaded at session start.
Combines personality reminders, active projects, recent decisions, and key facts.
"""

import json
import os
import requests
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional

# Configuration - Auto-detect workspace
def get_workspace_dir() -> Path:
    """Auto-detect workspace directory from environment or standard locations."""
    # 1. Check CLAWDBOT_WORKSPACE env var
    if env_workspace := os.getenv("CLAWDBOT_WORKSPACE"):
        return Path(env_workspace)
    
    # 2. Check current working directory
    cwd = Path.cwd()
    if (cwd / "SOUL.md").exists() or (cwd / "AGENTS.md").exists():
        return cwd
    
    # 3. Fall back to ~/.clawdbot/workspace
    default_workspace = Path.home() / ".clawdbot" / "workspace"
    if not default_workspace.exists():
        default_workspace.mkdir(parents=True, exist_ok=True)
    
    return default_workspace

WORKSPACE_DIR = get_workspace_dir()
MEMORY_DIR = WORKSPACE_DIR / "memory"
EXTRACTED_FILE = MEMORY_DIR / "extracted.jsonl"
KNOWLEDGE_GRAPH = MEMORY_DIR / "knowledge-graph.json"
BRIEFING_FILE = WORKSPACE_DIR / "BRIEFING.md"
IDENTITY_FILE = WORKSPACE_DIR / "IDENTITY.md"
SOUL_FILE = WORKSPACE_DIR / "SOUL.md"
USER_FILE = WORKSPACE_DIR / "USER.md"

# Check for todos files (flexible naming)
TODOS_PATTERNS = [
    WORKSPACE_DIR / "todos.md",
    WORKSPACE_DIR / "TODO.md",
    WORKSPACE_DIR / "todos-*.md",
]

# API Configuration - support multiple providers
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def find_api_key() -> tuple[Optional[str], Optional[str]]:
    """Find available API key and return (provider, key)."""
    if OPENAI_API_KEY:
        return ("openai", OPENAI_API_KEY)
    if ANTHROPIC_API_KEY:
        return ("anthropic", ANTHROPIC_API_KEY)
    if GEMINI_API_KEY:
        return ("gemini", GEMINI_API_KEY)
    
    # Check config files
    config_paths = [
        Path.home() / ".config" / "openai" / "api_key",
        Path.home() / ".config" / "anthropic" / "api_key",
        Path.home() / ".config" / "gemini" / "api_key",
    ]
    
    for path in config_paths:
        if path.exists():
            key = path.read_text().strip()
            provider = path.parent.name
            return (provider, key)
    
    return (None, None)


def load_extracted_facts() -> List[Dict]:
    """Load all extracted facts."""
    if not EXTRACTED_FILE.exists():
        return []
    facts = []
    with open(EXTRACTED_FILE) as f:
        for line in f:
            try:
                facts.append(json.loads(line))
            except:
                pass
    return facts


def load_recent_daily_notes(days: int = 3) -> str:
    """Load recent daily memory notes."""
    parts = []
    today = datetime.now()
    for i in range(days):
        date = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        path = MEMORY_DIR / f"{date}.md"
        if path.exists():
            content = path.read_text()
            parts.append(f"## {date}\n{content[:2000]}")
    return "\n\n".join(parts)


def load_file_safe(path: Path) -> str:
    """Load a file or return empty string."""
    try:
        return path.read_text().strip()
    except:
        return ""


def get_active_todos() -> str:
    """Get active todo items from any todos files found."""
    parts = []
    
    # Find all todos files
    todos_files = []
    for pattern in TODOS_PATTERNS:
        if "*" in str(pattern):
            # Glob pattern
            todos_files.extend(pattern.parent.glob(pattern.name))
        elif pattern.exists():
            todos_files.append(pattern)
    
    for path in todos_files:
        content = load_file_safe(path)
        if content:
            # Extract only active items (unchecked)
            active = [line for line in content.split("\n") 
                      if line.strip().startswith("- [ ]")]
            if active:
                parts.append(f"**{path.name}:**")
                parts.extend(active[:8])  # Max 8 items each
    
    return "\n".join(parts)


def categorize_facts(facts: List[Dict]) -> Dict[str, List[Dict]]:
    """Group facts by type, most recent first."""
    by_type = {}
    for fact in sorted(facts, key=lambda f: f.get("date", ""), reverse=True):
        t = fact.get("type", "fact")
        if t not in by_type:
            by_type[t] = []
        by_type[t].append(fact)
    return by_type


def generate_briefing_with_llm(context: str, provider: str, api_key: str) -> Optional[str]:
    """Use LLM to generate a concise briefing from raw context."""
    
    prompt = f"""You are generating a daily context briefing for an AI agent. This file gets loaded at the start of every session to maintain personality and context continuity.

Generate a BRIEFING.md that is:
- Under 2000 characters (STRICT limit — this must fit in context window)
- Structured with clear sections
- Focused on what the agent NEEDS to remember right now

Include these sections if relevant information exists in the context:
1. **Personality Quick-Check** — Key personality traits and communication style (extract from SOUL.md if available)
2. **Active Projects** — what's being worked on RIGHT NOW (max 4)
3. **Recent Decisions** — decisions made in last 2-3 days that affect behavior
4. **Key Context** — things that would be embarrassing to forget or re-ask about
5. **Don't Forget** — specific items worth highlighting

Be concise and punchy. This is a cheat sheet, not a novel. Only include sections where you have actual content.

Raw context to distill:
{context[:6000]}"""

    try:
        if provider == "openai":
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {api_key}"
                },
                json={
                    "model": "gpt-4o-mini",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.4,
                    "max_tokens": 1000
                },
                timeout=90
            )
        elif provider == "anthropic":
            response = requests.post(
                "https://api.anthropic.com/v1/messages",
                headers={
                    "Content-Type": "application/json",
                    "x-api-key": api_key,
                    "anthropic-version": "2023-06-01"
                },
                json={
                    "model": "claude-haiku-4-20250514",
                    "max_tokens": 1000,
                    "messages": [{"role": "user", "content": prompt}]
                },
                timeout=30
            )
        elif provider == "gemini":
            response = requests.post(
                f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-lite:generateContent?key={api_key}",
                headers={"Content-Type": "application/json"},
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {
                        "temperature": 0.4,
                        "maxOutputTokens": 1000
                    }
                },
                timeout=30
            )
        else:
            return None
        
        response.raise_for_status()
        result = response.json()
        
        # Extract content based on provider
        if provider == "openai":
            content = result["choices"][0]["message"]["content"]
        elif provider == "anthropic":
            content = result["content"][0]["text"]
        elif provider == "gemini":
            content = result["candidates"][0]["content"]["parts"][0]["text"]
        else:
            return None
        
        return content
    except Exception as e:
        print(f"LLM briefing generation failed ({provider}): {e}")
        return None


def generate_fallback_briefing(facts: List[Dict], recent_notes: str, todos: str, 
                                soul: str, identity: str, user: str) -> str:
    """Generate briefing without LLM — template-based."""
    categorized = categorize_facts(facts)
    
    lines = [
        "# BRIEFING.md",
        f"*Auto-generated {datetime.now().strftime('%Y-%m-%d %H:%M')} — loaded at session start*",
        "",
    ]
    
    # Add personality section if SOUL.md exists
    if soul:
        lines.append("## Personality Quick-Check")
        # Extract key points from SOUL.md (first few lines or bullet points)
        soul_lines = [l.strip() for l in soul.split("\n")[:10] if l.strip() and not l.startswith("#")]
        for line in soul_lines[:5]:
            if line.startswith("-"):
                lines.append(line)
            else:
                lines.append(f"- {line}")
        lines.append("")
    
    # Add user context if USER.md exists
    if user:
        lines.append("## User Context")
        user_lines = [l.strip() for l in user.split("\n")[:5] if l.strip() and not l.startswith("#")]
        for line in user_lines[:3]:
            if line:
                lines.append(f"- {line}")
        lines.append("")
    
    lines.append("## Active Projects")
    
    # Pull recent subjects from facts
    subjects = {}
    for fact in facts[:30]:
        subj = fact.get("subject", "Unknown")
        if subj not in subjects:
            subjects[subj] = fact.get("content", "")[:80]
    
    for subj, desc in list(subjects.items())[:5]:
        lines.append(f"- **{subj}**: {desc}")
    
    lines.append("")
    lines.append("## Recent Decisions")
    for fact in categorized.get("decision", [])[:5]:
        lines.append(f"- {fact['content'][:100]}")
    
    if categorized.get("preference"):
        lines.append("")
        lines.append("## Key Preferences")
        for fact in categorized.get("preference", [])[:5]:
            lines.append(f"- {fact['content'][:100]}")
    
    if todos:
        lines.append("")
        lines.append("## Active Todos")
        lines.append(todos)
    
    lines.append("")
    lines.append("## Don't Forget")
    lines.append("- Check `memory_search` BEFORE answering questions about past work")
    lines.append("- Write important decisions and learnings to daily notes")
    
    return "\n".join(lines)


def main():
    print("Generating daily briefing...")
    print(f"Workspace: {WORKSPACE_DIR}")
    print("=" * 50)
    
    # Gather context
    facts = load_extracted_facts()
    print(f"Loaded {len(facts)} extracted facts")
    
    recent_notes = load_recent_daily_notes(3)
    print(f"Loaded recent daily notes ({len(recent_notes)} chars)")
    
    identity = load_file_safe(IDENTITY_FILE)
    soul = load_file_safe(SOUL_FILE)
    user = load_file_safe(USER_FILE)
    todos = get_active_todos()
    
    # Build raw context for LLM
    context_parts = []
    if soul:
        context_parts.append(f"## Soul/Personality\n{soul}")
    if identity:
        context_parts.append(f"## Identity\n{identity}")
    if user:
        context_parts.append(f"## User\n{user}")
    if todos:
        context_parts.append(f"## Active Todos\n{todos}")
    
    # Add recent facts
    categorized = categorize_facts(facts)
    for fact_type in ["decision", "preference", "commitment", "learning"]:
        items = categorized.get(fact_type, [])[:5]
        if items:
            context_parts.append(f"## Recent {fact_type.title()}s")
            for f in items:
                context_parts.append(f"- [{f.get('date','')}] {f['content']}")
    
    if recent_notes:
        context_parts.append(f"## Recent Notes\n{recent_notes[:3000]}")
    
    raw_context = "\n\n".join(context_parts)
    
    # Try LLM generation, fall back to template
    briefing = None
    provider, api_key = find_api_key()
    
    if provider:
        print(f"Using {provider} for briefing generation...")
        briefing = generate_briefing_with_llm(raw_context, provider, api_key)
    
    if not briefing:
        print("Using template-based briefing (no LLM or generation failed)")
        briefing = generate_fallback_briefing(facts, recent_notes, todos, soul, identity, user)
    else:
        print("✓ LLM-generated briefing")
    
    # Ensure it starts with the right header
    if not briefing.startswith("# BRIEFING"):
        briefing = f"# BRIEFING.md\n*Auto-generated {datetime.now().strftime('%Y-%m-%d %H:%M')}*\n\n{briefing}"
    
    # Write
    BRIEFING_FILE.write_text(briefing)
    print(f"✓ Written to {BRIEFING_FILE}")
    print(f"  Size: {len(briefing)} chars")
    
    # Show preview
    preview = briefing[:500]
    print(f"\nPreview:\n{preview}...")


if __name__ == "__main__":
    main()
```

### scripts/memory-extract.py

```python
#!/usr/bin/env python3
"""
Memory Extraction Script for Clawdbot AI Agents
Extracts structured facts from session transcripts or daily memory files.
"""

import json
import os
import re
import requests
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional

# Configuration - Auto-detect workspace
def get_workspace_dir() -> Path:
    """Auto-detect workspace directory from environment or standard locations."""
    # 1. Check CLAWDBOT_WORKSPACE env var
    if env_workspace := os.getenv("CLAWDBOT_WORKSPACE"):
        return Path(env_workspace)
    
    # 2. Check current working directory
    cwd = Path.cwd()
    if (cwd / "SOUL.md").exists() or (cwd / "AGENTS.md").exists():
        return cwd
    
    # 3. Fall back to ~/.clawdbot/workspace
    default_workspace = Path.home() / ".clawdbot" / "workspace"
    if not default_workspace.exists():
        default_workspace.mkdir(parents=True, exist_ok=True)
    
    return default_workspace

WORKSPACE_DIR = get_workspace_dir()
MEMORY_DIR = WORKSPACE_DIR / "memory"
EXTRACTED_FILE = MEMORY_DIR / "extracted.jsonl"
TRANSCRIPTS_DIR = Path.home() / ".clawdbot" / "agents" / "main" / "sessions"

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def find_api_key() -> tuple[Optional[str], Optional[str]]:
    """Find available API key and return (provider, key)."""
    if OPENAI_API_KEY:
        return ("openai", OPENAI_API_KEY)
    if ANTHROPIC_API_KEY:
        return ("anthropic", ANTHROPIC_API_KEY)
    if GEMINI_API_KEY:
        return ("gemini", GEMINI_API_KEY)
    
    # Check config files
    config_paths = [
        Path.home() / ".config" / "openai" / "api_key",
        Path.home() / ".config" / "anthropic" / "api_key",
        Path.home() / ".config" / "gemini" / "api_key",
    ]
    
    for path in config_paths:
        if path.exists():
            key = path.read_text().strip()
            provider = path.parent.name
            return (provider, key)
    
    return (None, None)


def extract_with_openai(text: str, api_key: str) -> List[Dict]:
    """Extract facts using OpenAI API (gpt-4o-mini)."""
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    prompt = f"""Extract structured facts from the following conversation/notes. For each significant fact, decision, preference, learning, or commitment, output a JSON object with these fields:
- type: one of "decision", "preference", "learning", "commitment", "fact"
- content: the actual fact/decision/etc (concise but complete)
- subject: what/who this is about (infer from context - projects, people, technologies, etc.)
- confidence: 0.0-1.0 (how certain is this fact)

Return ONLY a JSON array of fact objects. No other text.

Text to analyze:
{text[:8000]}"""  # Limit to avoid token limits

    payload = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
        "max_tokens": 2000
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=90)
        response.raise_for_status()
        result = response.json()
        content = result["choices"][0]["message"]["content"]
        
        # Try to parse JSON from response
        # Sometimes the model wraps in markdown code blocks
        content = content.strip()
        if content.startswith("```"):
            content = re.sub(r'^```(?:json)?\n', '', content)
            content = re.sub(r'\n```$', '', content)
        
        facts = json.loads(content)
        return facts if isinstance(facts, list) else []
    except Exception as e:
        print(f"OpenAI extraction error: {e}")
        return []


def extract_with_anthropic(text: str, api_key: str) -> List[Dict]:
    """Extract facts using Anthropic API (claude-haiku)."""
    url = "https://api.anthropic.com/v1/messages"
    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01"
    }
    
    prompt = f"""Extract structured facts from the following conversation/notes. For each significant fact, decision, preference, learning, or commitment, output a JSON object with these fields:
- type: one of "decision", "preference", "learning", "commitment", "fact"
- content: the actual fact/decision/etc (concise but complete)
- subject: what/who this is about (infer from context - projects, people, technologies, etc.)
- confidence: 0.0-1.0 (how certain is this fact)

Return ONLY a JSON array of fact objects. No other text.

Text to analyze:
{text[:8000]}"""

    payload = {
        "model": "claude-haiku-4-20250514",
        "max_tokens": 2000,
        "messages": [{"role": "user", "content": prompt}]
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()
        content = result["content"][0]["text"]
        
        # Clean up markdown if present
        content = content.strip()
        if content.startswith("```"):
            content = re.sub(r'^```(?:json)?\n', '', content)
            content = re.sub(r'\n```$', '', content)
        
        facts = json.loads(content)
        return facts if isinstance(facts, list) else []
    except Exception as e:
        print(f"Anthropic extraction error: {e}")
        return []


def extract_with_gemini(text: str, api_key: str) -> List[Dict]:
    """Extract facts using Gemini API (gemini-flash)."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-lite:generateContent?key={api_key}"
    headers = {"Content-Type": "application/json"}
    
    prompt = f"""Extract structured facts from the following conversation/notes. For each significant fact, decision, preference, learning, or commitment, output a JSON object with these fields:
- type: one of "decision", "preference", "learning", "commitment", "fact"
- content: the actual fact/decision/etc (concise but complete)
- subject: what/who this is about (infer from context - projects, people, technologies, etc.)
- confidence: 0.0-1.0 (how certain is this fact)

Return ONLY a JSON array of fact objects. No other text.

Text to analyze:
{text[:8000]}"""

    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }],
        "generationConfig": {
            "temperature": 0.3,
            "maxOutputTokens": 2000
        }
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()
        content = result["candidates"][0]["content"]["parts"][0]["text"]
        
        # Clean up markdown if present
        content = content.strip()
        if content.startswith("```"):
            content = re.sub(r'^```(?:json)?\n', '', content)
            content = re.sub(r'\n```$', '', content)
        
        facts = json.loads(content)
        return facts if isinstance(facts, list) else []
    except Exception as e:
        print(f"Gemini extraction error: {e}")
        return []


def extract_facts(text: str) -> List[Dict]:
    """Extract facts using available LLM API."""
    provider, api_key = find_api_key()
    
    if not provider:
        print("ERROR: No API key found. Set OPENAI_API_KEY, ANTHROPIC_API_KEY, or GEMINI_API_KEY")
        print("Or create a file at ~/.config/openai/api_key (or anthropic/gemini)")
        return []
    
    print(f"Using {provider} for extraction...")
    
    if provider == "openai":
        return extract_with_openai(text, api_key)
    elif provider == "anthropic":
        return extract_with_anthropic(text, api_key)
    elif provider == "gemini":
        return extract_with_gemini(text, api_key)
    
    return []


def read_daily_memory(date: str) -> Optional[str]:
    """Read daily memory file for a given date (YYYY-MM-DD)."""
    file_path = MEMORY_DIR / f"{date}.md"
    if file_path.exists():
        return file_path.read_text()
    return None


def read_transcripts() -> Optional[str]:
    """Read session transcripts. Only reads recent messages to avoid OOM on large files."""
    MAX_CHARS = 15000  # Limit total text to avoid huge LLM calls
    
    if not TRANSCRIPTS_DIR.exists():
        return None
    
    # Find all JSONL files, sorted by modification time (most recent first)
    jsonl_files = sorted(TRANSCRIPTS_DIR.glob("*.jsonl"), key=lambda f: f.stat().st_mtime, reverse=True)
    
    if not jsonl_files:
        return None
    
    text_parts = []
    total_chars = 0
    
    for file in jsonl_files[:3]:  # Check up to 3 most recent session files
        # Only read the tail of large files
        file_size = file.stat().st_size
        read_offset = max(0, file_size - 500_000)  # Last 500KB max
        
        with open(file) as f:
            if read_offset > 0:
                f.seek(read_offset)
                f.readline()  # Skip partial line
            
            for line in f:
                try:
                    entry = json.loads(line)
                    msg = entry.get("message", {})
                    role = msg.get("role", "")
                    if role not in ("user", "assistant"):
                        continue
                    content = msg.get("content", "")
                    if isinstance(content, list):
                        # Extract text from content blocks
                        content = " ".join(
                            b.get("text", "") for b in content 
                            if isinstance(b, dict) and b.get("type") == "text"
                        )
                    if not isinstance(content, str) or not content.strip():
                        continue
                    label = "User" if role == "user" else "Assistant"
                    text_parts.append(f"{label}: {content[:500]}")
                    total_chars += len(text_parts[-1])
                except (json.JSONDecodeError, KeyError):
                    pass
                
                if total_chars >= MAX_CHARS:
                    break
        
        if total_chars >= MAX_CHARS:
            break
    
    if text_parts:
        return "\n".join(text_parts[-100:])  # Last 100 messages max
    
    return None


def load_existing_facts() -> List[Dict]:
    """Load existing facts from extracted.jsonl."""
    if not EXTRACTED_FILE.exists():
        return []
    
    facts = []
    with open(EXTRACTED_FILE) as f:
        for line in f:
            try:
                facts.append(json.loads(line))
            except:
                pass
    return facts


def normalize_for_comparison(text: str) -> str:
    """Normalize text for dedup comparison."""
    t = text.lower().strip()
    t = re.sub(r'[^\w\s]', '', t)  # Remove punctuation
    t = re.sub(r'\s+', ' ', t)  # Collapse whitespace
    return t

def word_overlap_ratio(a: str, b: str) -> float:
    """Calculate Jaccard similarity between word sets."""
    words_a = set(normalize_for_comparison(a).split())
    words_b = set(normalize_for_comparison(b).split())
    if not words_a or not words_b:
        return 0.0
    intersection = words_a & words_b
    union = words_a | words_b
    return len(intersection) / len(union)

def is_duplicate(new_fact: Dict, existing_facts: List[Dict]) -> bool:
    """Check if a fact is a duplicate using normalized text + word overlap."""
    new_content = new_fact.get("content", "")
    new_norm = normalize_for_comparison(new_content)
    
    for existing in existing_facts:
        existing_content = existing.get("content", "")
        existing_norm = normalize_for_comparison(existing_content)
        
        # Exact normalized match
        if new_norm == existing_norm:
            return True
        
        # Substring containment
        if len(new_norm) > 20 and new_norm in existing_norm:
            return True
        if len(existing_norm) > 20 and existing_norm in new_norm:
            return True
        
        # High word overlap (>75% Jaccard similarity) with same subject
        if (new_fact.get("subject", "").lower() == existing.get("subject", "").lower()
                and word_overlap_ratio(new_content, existing_content) > 0.75):
            return True
    
    return False


def main():
    """Main extraction pipeline."""
    today = datetime.now().strftime("%Y-%m-%d")
    
    print(f"Memory Extraction for {today}")
    print(f"Workspace: {WORKSPACE_DIR}")
    print("=" * 50)
    
    # Try to read source text — prefer daily notes (curated), fall back to transcripts
    source = None
    source_type = None
    
    # Try daily memory first (cleaner, smaller, curated)
    print("Checking for daily memory file...")
    daily_text = read_daily_memory(today)
    if daily_text:
        source = daily_text
        source_type = "daily-note"
        print(f"✓ Found today's memory file ({len(source)} chars)")
    else:
        # Try yesterday's file
        yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        daily_text = read_daily_memory(yesterday)
        if daily_text:
            source = daily_text
            source_type = "daily-note"
            today = yesterday  # Set date for extracted facts
            print(f"✓ Found yesterday's memory file ({len(source)} chars)")
        else:
            print("✗ No daily memory files found")
    
    # Try transcripts as fallback or supplement
    if not source:
        print("Checking for session transcripts...")
        transcript_text = read_transcripts()
        if transcript_text:
            source = transcript_text
            source_type = "session"
            print(f"✓ Found session transcripts ({len(source)} chars)")
        else:
            print("✗ No session transcripts found")
    
    if not source:
        print("\nERROR: No source text found to extract from")
        print(f"  Memory dir: {MEMORY_DIR}")
        print(f"  Transcripts dir: {TRANSCRIPTS_DIR}")
        return
    
    # Extract facts
    print("\nExtracting facts...")
    facts = extract_facts(source)
    
    if not facts:
        print("No facts extracted")
        return
    
    print(f"✓ Extracted {len(facts)} facts")
    
    # Load existing facts for deduplication
    existing_facts = load_existing_facts()
    print(f"Loaded {len(existing_facts)} existing facts")
    
    # Deduplicate and save
    new_facts = []
    duplicates = 0
    
    MEMORY_DIR.mkdir(exist_ok=True)
    
    with open(EXTRACTED_FILE, "a") as f:
        for fact in facts:
            # Add metadata
            fact["date"] = today
            fact["source"] = source_type
            
            if is_duplicate(fact, existing_facts):
                duplicates += 1
                continue
            
            # Write to file
            f.write(json.dumps(fact) + "\n")
            new_facts.append(fact)
            existing_facts.append(fact)  # Add to existing for subsequent checks
    
    print(f"\n✓ Saved {len(new_facts)} new facts")
    print(f"✗ Skipped {duplicates} duplicates")
    
    # Show sample facts
    if new_facts:
        print("\nSample extracted facts:")
        for fact in new_facts[:3]:
            print(f"  [{fact['type']}] {fact['content'][:80]}...")
    
    print(f"\nExtracted facts saved to: {EXTRACTED_FILE}")


if __name__ == "__main__":
    main()
```

### scripts/memory-link.py

```python
#!/usr/bin/env python3
"""
Memory Linking Script (A-Mem / Zettelkasten Layer)
Creates a knowledge graph with embeddings and bidirectional links between facts.
"""

import json
import os
import requests
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
from collections import defaultdict, Counter
import math

# Configuration - Auto-detect workspace
def get_workspace_dir() -> Path:
    """Auto-detect workspace directory from environment or standard locations."""
    # 1. Check CLAWDBOT_WORKSPACE env var
    if env_workspace := os.getenv("CLAWDBOT_WORKSPACE"):
        return Path(env_workspace)
    
    # 2. Check current working directory
    cwd = Path.cwd()
    if (cwd / "SOUL.md").exists() or (cwd / "AGENTS.md").exists():
        return cwd
    
    # 3. Fall back to ~/.clawdbot/workspace
    default_workspace = Path.home() / ".clawdbot" / "workspace"
    if not default_workspace.exists():
        default_workspace.mkdir(parents=True, exist_ok=True)
    
    return default_workspace

WORKSPACE_DIR = get_workspace_dir()
MEMORY_DIR = WORKSPACE_DIR / "memory"
EXTRACTED_FILE = MEMORY_DIR / "extracted.jsonl"
KNOWLEDGE_GRAPH_FILE = MEMORY_DIR / "knowledge-graph.json"
KNOWLEDGE_SUMMARY_FILE = MEMORY_DIR / "knowledge-summary.md"

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def find_api_key() -> Optional[str]:
    """Find OpenAI API key for embeddings."""
    if OPENAI_API_KEY:
        return OPENAI_API_KEY
    
    key_path = Path.home() / ".config" / "openai" / "api_key"
    if key_path.exists():
        return key_path.read_text().strip()
    
    return None


def get_embedding(text: str, api_key: str) -> Optional[List[float]]:
    """Get embedding vector from OpenAI."""
    url = "https://api.openai.com/v1/embeddings"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    payload = {
        "model": "text-embedding-3-small",
        "input": text
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()
        return result["data"][0]["embedding"]
    except Exception as e:
        print(f"Embedding error: {e}")
        return None


def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """Calculate cosine similarity between two vectors."""
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    mag1 = math.sqrt(sum(a * a for a in vec1))
    mag2 = math.sqrt(sum(b * b for b in vec2))
    
    if mag1 == 0 or mag2 == 0:
        return 0.0
    
    return dot_product / (mag1 * mag2)


def extract_keywords(content: str, subject: str) -> List[str]:
    """Extract keywords from content (simple approach)."""
    # Combine content and subject
    text = f"{subject} {content}".lower()
    
    # Remove common words
    stop_words = {
        "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
        "of", "with", "by", "from", "as", "is", "was", "are", "were", "be",
        "been", "being", "have", "has", "had", "do", "does", "did", "will",
        "would", "should", "could", "can", "may", "might", "must", "this",
        "that", "these", "those", "i", "you", "he", "she", "it", "we", "they"
    }
    
    # Simple tokenization
    words = text.replace(".", " ").replace(",", " ").replace("!", " ").replace("?", " ").split()
    keywords = [w for w in words if len(w) > 3 and w not in stop_words]
    
    # Get unique keywords, limit to top 10 by frequency
    word_counts = Counter(keywords)
    return [word for word, _ in word_counts.most_common(10)]


def auto_detect_domain_tags(content: str, subject: str) -> List[str]:
    """Auto-detect domain tags from content without hardcoded lists."""
    tags = []
    content_lower = content.lower()
    subject_lower = subject.lower()
    combined = f"{content_lower} {subject_lower}"
    
    # Common technical domains (auto-detected)
    domain_keywords = {
        "blockchain": ["blockchain", "web3", "crypto", "smart contract", "wallet", "nft"],
        "ai": ["ai", "llm", "machine learning", "neural", "model", "gpt", "claude"],
        "development": ["code", "programming", "development", "git", "github", "api"],
        "mobile": ["mobile", "android", "ios", "flutter", "react native", "app"],
        "web": ["web", "website", "frontend", "backend", "server", "http"],
        "database": ["database", "sql", "postgres", "mongodb", "query"],
        "cloud": ["cloud", "aws", "gcp", "azure", "deploy", "kubernetes"],
    }
    
    for domain, keywords in domain_keywords.items():
        if any(keyword in combined for keyword in keywords):
            tags.append(domain)
    
    return tags


def generate_tags(fact: Dict) -> List[str]:
    """Generate tags based on fact type, subject, and content."""
    tags = [fact["type"]]
    
    subject = fact.get("subject", "").lower()
    if subject:
        tags.append(subject)
    
    # Auto-detect domain tags from content
    content = fact.get("content", "")
    domain_tags = auto_detect_domain_tags(content, subject)
    tags.extend(domain_tags)
    
    return list(set(tags))  # Remove duplicates


def check_contradiction(fact1: Dict, fact2: Dict) -> bool:
    """Check if two facts might contradict each other (simple heuristic)."""
    # Same subject but different content
    if fact1.get("subject") != fact2.get("subject"):
        return False
    
    content1 = fact1.get("content", "").lower()
    content2 = fact2.get("content", "").lower()
    
    # Check for negation patterns
    negation_pairs = [
        ("will", "won't"),
        ("is", "isn't"),
        ("do", "don't"),
        ("yes", "no"),
        ("enable", "disable"),
        ("active", "inactive"),
    ]
    
    for pos, neg in negation_pairs:
        if (pos in content1 and neg in content2) or (neg in content1 and pos in content2):
            return True
    
    return False


def load_facts() -> List[Dict]:
    """Load facts from extracted.jsonl."""
    if not EXTRACTED_FILE.exists():
        print(f"ERROR: {EXTRACTED_FILE} not found. Run memory-extract.py first.")
        return []
    
    facts = []
    with open(EXTRACTED_FILE) as f:
        for i, line in enumerate(f):
            try:
                fact = json.loads(line)
                fact["id"] = i  # Assign unique ID
                facts.append(fact)
            except:
                pass
    
    return facts


def build_knowledge_graph(facts: List[Dict], api_key: Optional[str]) -> Dict:
    """Build knowledge graph with embeddings and links."""
    print("Building knowledge graph...")
    
    graph = {
        "nodes": [],
        "links": [],
        "metadata": {
            "created": datetime.now().isoformat(),
            "total_facts": len(facts),
            "has_embeddings": api_key is not None
        }
    }
    
    # Process each fact
    for fact in facts:
        # Generate keywords and tags
        keywords = extract_keywords(fact.get("content", ""), fact.get("subject", ""))
        tags = generate_tags(fact)
        
        # Get embedding if API key available
        embedding = None
        if api_key:
            embed_text = f"{fact.get('subject', '')} {fact.get('content', '')}"
            embedding = get_embedding(embed_text, api_key)
        
        # Create enhanced node
        node = {
            "id": fact["id"],
            "type": fact.get("type"),
            "content": fact.get("content"),
            "subject": fact.get("subject"),
            "date": fact.get("date"),
            "source": fact.get("source"),
            "confidence": fact.get("confidence", 0.8),
            "keywords": keywords,
            "tags": tags,
            "embedding": embedding,
            "valid_from": fact.get("date"),
            "valid_to": None,  # Updated if contradicted
            "links": []  # Will be filled in next step
        }
        
        graph["nodes"].append(node)
    
    # Find related facts and create links
    print("Finding related facts...")
    
    for i, node1 in enumerate(graph["nodes"]):
        if i % 10 == 0:
            print(f"  Processing {i}/{len(graph['nodes'])}...")
        
        for j, node2 in enumerate(graph["nodes"]):
            if i >= j:  # Skip self and already processed pairs
                continue
            
            # Calculate similarity
            similarity = 0.0
            
            # Embedding-based similarity
            if node1["embedding"] and node2["embedding"]:
                similarity = cosine_similarity(node1["embedding"], node2["embedding"])
            else:
                # Fallback: keyword overlap
                keywords1 = set(node1["keywords"])
                keywords2 = set(node2["keywords"])
                if keywords1 and keywords2:
                    overlap = len(keywords1 & keywords2)
                    total = len(keywords1 | keywords2)
                    similarity = overlap / total if total > 0 else 0.0
            
            # Create link if similarity above threshold
            if similarity > 0.3:
                link = {
                    "source": node1["id"],
                    "target": node2["id"],
                    "strength": similarity,
                    "type": "related"
                }
                
                # Check for contradiction
                fact1 = facts[i]
                fact2 = facts[j]
                if check_contradiction(fact1, fact2):
                    link["type"] = "contradicts"
                    
                    # Mark older fact as superseded
                    date1 = node1["date"]
                    date2 = node2["date"]
                    if date1 < date2:
                        node1["valid_to"] = date2
                    else:
                        node2["valid_to"] = date1
                
                graph["links"].append(link)
                node1["links"].append(node2["id"])
                node2["links"].append(node1["id"])
    
    return graph


def generate_summary(graph: Dict) -> str:
    """Generate human-readable summary of the knowledge graph."""
    summary = ["# Knowledge Graph Summary\n"]
    summary.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    summary.append(f"Total Facts: {graph['metadata']['total_facts']}\n")
    summary.append(f"Total Links: {len(graph['links'])}\n\n")
    
    # Group facts by subject
    by_subject = defaultdict(list)
    for node in graph["nodes"]:
        subject = node.get("subject", "Unknown")
        by_subject[subject].append(node)
    
    # Sort subjects by number of facts
    sorted_subjects = sorted(by_subject.items(), key=lambda x: len(x[1]), reverse=True)
    
    summary.append("## Facts by Subject\n\n")
    for subject, nodes in sorted_subjects[:20]:  # Top 20 subjects
        summary.append(f"### {subject} ({len(nodes)} facts)\n\n")
        for node in nodes[:5]:  # Top 5 facts per subject
            valid_status = ""
            if node.get("valid_to"):
                valid_status = f" [SUPERSEDED on {node['valid_to']}]"
            
            summary.append(f"- **[{node['type']}]** {node['content'][:100]}...{valid_status}\n")
            summary.append(f"  - Date: {node['date']} | Confidence: {node['confidence']:.2f}\n")
            summary.append(f"  - Tags: {', '.join(node['tags'][:5])}\n")
            
            if node.get("links"):
                summary.append(f"  - Related to: {len(node['links'])} other facts\n")
            summary.append("\n")
    
    # Recent decisions
    summary.append("## Recent Decisions\n\n")
    decisions = [n for n in graph["nodes"] if n["type"] == "decision"]
    decisions.sort(key=lambda x: x["date"], reverse=True)
    for decision in decisions[:10]:
        summary.append(f"- **{decision['date']}**: {decision['content']}\n")
    
    summary.append("\n## Recent Learnings\n\n")
    learnings = [n for n in graph["nodes"] if n["type"] == "learning"]
    learnings.sort(key=lambda x: x["date"], reverse=True)
    for learning in learnings[:10]:
        summary.append(f"- **{learning['date']}**: {learning['content']}\n")
    
    return "".join(summary)


def main():
    """Main linking pipeline."""
    print("Memory Linking (A-Mem)")
    print(f"Workspace: {WORKSPACE_DIR}")
    print("=" * 50)
    
    # Load facts
    facts = load_facts()
    if not facts:
        return
    
    print(f"Loaded {len(facts)} facts")
    
    # Check for API key
    api_key = find_api_key()
    if api_key:
        print("✓ OpenAI API key found (embeddings enabled)")
    else:
        print("✗ No OpenAI API key (using keyword-based similarity)")
    
    # Build knowledge graph
    graph = build_knowledge_graph(facts, api_key)
    
    # Save knowledge graph
    MEMORY_DIR.mkdir(exist_ok=True)
    with open(KNOWLEDGE_GRAPH_FILE, "w") as f:
        json.dump(graph, f, indent=2)
    
    print(f"\n✓ Knowledge graph saved to: {KNOWLEDGE_GRAPH_FILE}")
    
    # Generate summary
    summary = generate_summary(graph)
    with open(KNOWLEDGE_SUMMARY_FILE, "w") as f:
        f.write(summary)
    
    print(f"✓ Summary saved to: {KNOWLEDGE_SUMMARY_FILE}")
    
    # Stats
    contradictions = sum(1 for link in graph["links"] if link["type"] == "contradicts")
    avg_links = sum(len(node["links"]) for node in graph["nodes"]) / len(graph["nodes"]) if graph["nodes"] else 0
    
    print(f"\nStats:")
    print(f"  - Total facts: {len(facts)}")
    print(f"  - Total links: {len(graph['links'])}")
    print(f"  - Contradictions found: {contradictions}")
    print(f"  - Avg links per fact: {avg_links:.1f}")


if __name__ == "__main__":
    main()
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# memory-pipeline setup — detect environment, check deps, run first pipeline
set -euo pipefail

BOLD='\033[1m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
RED='\033[0;31m'
RESET='\033[0m'

info()  { echo -e "${BOLD}→${RESET} $*"; }
ok()    { echo -e "${GREEN}✔${RESET} $*"; }
warn()  { echo -e "${YELLOW}⚠${RESET} $*"; }
fail()  { echo -e "${RED}✖${RESET} $*"; }

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

echo -e "\n${BOLD}Memory Pipeline + Performance Routine${RESET}"
echo -e "Setup & First Run\n"

# ─── Step 1: Detect workspace ───
info "Detecting workspace..."

WORKSPACE=""
if [ -n "${CLAWDBOT_WORKSPACE:-}" ]; then
  WORKSPACE="$CLAWDBOT_WORKSPACE"
elif [ -f "./SOUL.md" ] || [ -f "./AGENTS.md" ]; then
  WORKSPACE="$(pwd)"
elif [ -f "$HOME/.clawdbot/workspace/SOUL.md" ] || [ -f "$HOME/.clawdbot/workspace/AGENTS.md" ]; then
  WORKSPACE="$HOME/.clawdbot/workspace"
elif [ -f "$HOME/clawd/SOUL.md" ] || [ -f "$HOME/clawd/AGENTS.md" ]; then
  WORKSPACE="$HOME/clawd"
fi

if [ -z "$WORKSPACE" ]; then
  fail "Could not detect workspace."
  echo "  Set CLAWDBOT_WORKSPACE or run from your workspace directory."
  echo "  Example: CLAWDBOT_WORKSPACE=~/my-workspace bash $0"
  exit 1
fi

ok "Workspace: $WORKSPACE"

# ─── Step 2: Check Python ───
info "Checking Python..."

PYTHON=""
if command -v python3 &>/dev/null; then
  PYTHON="python3"
elif command -v python &>/dev/null; then
  PYTHON="python"
fi

if [ -z "$PYTHON" ]; then
  fail "Python 3 not found. Install it first."
  exit 1
fi

PY_VERSION=$($PYTHON --version 2>&1)
ok "Found $PY_VERSION"

# ─── Step 3: Check LLM API key ───
info "Checking for LLM API key..."

LLM_PROVIDER=""

# Check environment variables
if [ -n "${OPENAI_API_KEY:-}" ]; then
  LLM_PROVIDER="OpenAI (env)"
elif [ -n "${ANTHROPIC_API_KEY:-}" ]; then
  LLM_PROVIDER="Anthropic (env)"
elif [ -n "${GEMINI_API_KEY:-}" ]; then
  LLM_PROVIDER="Gemini (env)"
# Check config files
elif [ -f "$HOME/.config/openai/api_key" ] && [ -s "$HOME/.config/openai/api_key" ]; then
  LLM_PROVIDER="OpenAI (config file)"
elif [ -f "$HOME/.config/anthropic/api_key" ] && [ -s "$HOME/.config/anthropic/api_key" ]; then
  LLM_PROVIDER="Anthropic (config file)"
elif [ -f "$HOME/.config/gemini/api_key" ] && [ -s "$HOME/.config/gemini/api_key" ]; then
  LLM_PROVIDER="Gemini (config file)"
fi

if [ -z "$LLM_PROVIDER" ]; then
  fail "No LLM API key found."
  echo ""
  echo "  Set one of these environment variables:"
  echo "    export OPENAI_API_KEY='sk-...'"
  echo "    export ANTHROPIC_API_KEY='sk-ant-...'"
  echo "    export GEMINI_API_KEY='AI...'"
  echo ""
  echo "  Or save to a config file:"
  echo "    mkdir -p ~/.config/openai && echo 'sk-...' > ~/.config/openai/api_key"
  echo ""
  exit 1
fi

ok "Using $LLM_PROVIDER"

# ─── Step 4: Create memory directory ───
info "Setting up memory directory..."

mkdir -p "$WORKSPACE/memory"
ok "memory/ directory ready"

# ─── Step 5: Check for source material ───
info "Checking for source material..."

HAS_SOURCES=false
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null || echo "")

if [ -f "$WORKSPACE/memory/$TODAY.md" ]; then
  ok "Found today's notes: memory/$TODAY.md"
  HAS_SOURCES=true
elif [ -n "$YESTERDAY" ] && [ -f "$WORKSPACE/memory/$YESTERDAY.md" ]; then
  ok "Found yesterday's notes: memory/$YESTERDAY.md"
  HAS_SOURCES=true
elif [ -f "$WORKSPACE/MEMORY.md" ]; then
  ok "Found MEMORY.md"
  HAS_SOURCES=true
fi

# Check for session transcripts
TRANSCRIPT_DIR="$HOME/.clawdbot/agents/main/sessions"
if [ -d "$TRANSCRIPT_DIR" ] && [ "$(ls -A "$TRANSCRIPT_DIR" 2>/dev/null)" ]; then
  TRANSCRIPT_COUNT=$(ls "$TRANSCRIPT_DIR"/*.jsonl 2>/dev/null | wc -l)
  if [ "$TRANSCRIPT_COUNT" -gt 0 ]; then
    ok "Found $TRANSCRIPT_COUNT session transcript(s)"
    HAS_SOURCES=true
  fi
fi

if [ "$HAS_SOURCES" = false ]; then
  warn "No daily notes or transcripts found yet."
  echo "  The pipeline needs something to extract from."
  echo "  Create a daily note first:"
  echo "    echo '# $(date +%Y-%m-%d)' > $WORKSPACE/memory/$TODAY.md"
  echo "    echo '- Started using memory-pipeline' >> $WORKSPACE/memory/$TODAY.md"
  echo ""
  
  # Create a starter note so the pipeline has something
  read -r -p "  Create a starter note now? [Y/n] " REPLY
  REPLY=${REPLY:-Y}
  if [[ "$REPLY" =~ ^[Yy] ]]; then
    cat > "$WORKSPACE/memory/$TODAY.md" << EOF
# $TODAY

## Setup
- Installed memory-pipeline skill
- Running first extraction pipeline
EOF
    ok "Created memory/$TODAY.md"
    HAS_SOURCES=true
  fi
fi

# ─── Step 6: Run the pipeline ───
if [ "$HAS_SOURCES" = true ]; then
  echo ""
  info "Running memory pipeline..."
  echo ""

  # Stage 1: Extract
  info "Stage 1/3: Extracting facts..."
  if CLAWDBOT_WORKSPACE="$WORKSPACE" $PYTHON "$SCRIPT_DIR/memory-extract.py" 2>&1; then
    ok "Extraction complete"
  else
    warn "Extraction had issues (may be normal on first run with minimal notes)"
  fi

  echo ""

  # Stage 2: Link
  info "Stage 2/3: Building knowledge graph..."
  if CLAWDBOT_WORKSPACE="$WORKSPACE" $PYTHON "$SCRIPT_DIR/memory-link.py" 2>&1; then
    ok "Knowledge graph built"
  else
    warn "Linking had issues (needs extracted facts to work with)"
  fi

  echo ""

  # Stage 3: Briefing
  info "Stage 3/3: Generating briefing..."
  if CLAWDBOT_WORKSPACE="$WORKSPACE" $PYTHON "$SCRIPT_DIR/memory-briefing.py" 2>&1; then
    ok "Briefing generated"
  else
    warn "Briefing generation had issues"
  fi
else
  warn "Skipping pipeline run — no source material yet."
fi

# ─── Summary ───
echo ""
echo -e "${BOLD}─── Setup Complete ───${RESET}"
echo ""

# Check what was created
[ -f "$WORKSPACE/memory/extracted.jsonl" ] && ok "memory/extracted.jsonl — extracted facts"
[ -f "$WORKSPACE/memory/knowledge-graph.json" ] && ok "memory/knowledge-graph.json — knowledge graph"
[ -f "$WORKSPACE/memory/knowledge-summary.md" ] && ok "memory/knowledge-summary.md — graph summary"
[ -f "$WORKSPACE/BRIEFING.md" ] && ok "BRIEFING.md — daily briefing"

echo ""
echo -e "${BOLD}Next steps:${RESET}"
echo ""
echo "  1. Start a new OpenClaw session so it picks up the skill"
echo ""
echo "  2. Add to your HEARTBEAT.md for daily automation:"
echo "     python3 skills/memory-pipeline/scripts/memory-extract.py"
echo "     python3 skills/memory-pipeline/scripts/memory-link.py"  
echo "     python3 skills/memory-pipeline/scripts/memory-briefing.py"
echo ""
echo "  3. Write daily notes in memory/YYYY-MM-DD.md — the pipeline"
echo "     extracts facts, builds connections, and generates briefings"
echo "     from whatever you write there."
echo ""
echo "  4. The performance routine hooks (pre-game briefing, tool"
echo "     discipline, output compression, after-action review) will"
echo "     activate automatically once enabled in your OpenClaw config."
echo ""
echo -e "${GREEN}You're all set. Happy remembering.${RESET} ⚡"
```

### src/briefing.ts

```typescript
export function buildBriefingPacket(opts: {
  checklist: string[];
  memoryText: string;
  maxChars: number;
  taskHint: string;
}) {
  const header =
    `# Pre-Game Routine\n` +
    `Task hint: ${truncate(opts.taskHint, 240)}\n\n` +
    `## Checklist\n` +
    opts.checklist.map((x) => `- ${x}`).join("\n") +
    `\n\n## Retrieved Memory (bounded)\n`;
  const body = truncate(opts.memoryText, Math.max(0, opts.maxChars - header.length));
  return truncate(header + body, opts.maxChars);
}

function truncate(s: string, n: number) {
  if (!s) return "";
  if (s.length <= n) return s;
  return s.slice(0, Math.max(0, n - 20)) + "\n[truncated]\n";
}
```

### src/compress.ts

```typescript
export function compressToolResult(result: any, maxChars: number) {
  const s = typeof result === "string" ? result : safeJson(result);
  if (s.length <= maxChars) return result;
  const head = s.slice(0, Math.floor(maxChars * 0.6));
  const tail = s.slice(-Math.floor(maxChars * 0.3));
  const out = `${head}\n[tool output truncated]\n${tail}`;
  return typeof result === "string" ? out : { truncated: true, preview: out };
}

function safeJson(x: any) {
  try {
    return JSON.stringify(x, null, 2);
  } catch {
    return String(x);
  }
}
```

### src/index.ts

```typescript
import path from "node:path";
import { buildBriefingPacket } from "./briefing";
import { loadMemoryFiles, appendAfterAction } from "./memory";
import { compressToolResult } from "./compress";

export default function register(api: any) {
  const cfg = api.config?.plugins?.entries?.["memory-pipeline"] ?? {};
  if (cfg.enabled === false) return;

  const briefingCfg = cfg.briefing ?? {};
  const toolsCfg = cfg.tools ?? {};
  const afterActionCfg = cfg.afterAction ?? {};

  // 1) Purposeful Thinking: build a briefing packet before each run.
  api.hooks.on("before_agent_start", async (ctx: any) => {
    const workspaceRoot = ctx.workspaceRoot ?? api.config?.agents?.defaults?.workspace;
    const files = (briefingCfg.memoryFiles ?? []).map((p: string) =>
      path.isAbsolute(p) ? p : path.join(workspaceRoot, p)
    );
    const memoryText = await loadMemoryFiles(files);
    const packet = buildBriefingPacket({
      checklist: briefingCfg.checklist ?? [],
      memoryText,
      maxChars: briefingCfg.maxChars ?? 6000,
      taskHint: ctx.input?.message ?? "",
    });
    ctx.systemPromptAppend?.(`\n${packet}\n`);
    ctx.systemPromptParts?.push(packet);
    return ctx;
  });

  // 2) Reactive Execution: enforce discipline right before tool calls.
  api.hooks.on("before_tool_call", async (ctx: any) => {
    const deny: string[] = toolsCfg.deny ?? [];
    const toolName = ctx.tool?.name;
    if (toolName && deny.includes(toolName)) {
      throw new Error(`Tool denied by performance-routine policy: ${toolName}`);
    }
    return ctx;
  });

  // 3) Prevent tool bloat: compress tool results before persisting.
  api.hooks.on("tool_result_persist", async (ctx: any) => {
    const limit = toolsCfg.maxToolResultChars ?? 12000;
    ctx.toolResult = compressToolResult(ctx.toolResult, limit);
    return ctx;
  });

  // 4) After Action Review: write durable notes at the end of the run.
  api.hooks.on("agent_end", async (ctx: any) => {
    const workspaceRoot = ctx.workspaceRoot ?? api.config?.agents?.defaults?.workspace;
    const outFile = path.isAbsolute(afterActionCfg.writeMemoryFile)
      ? afterActionCfg.writeMemoryFile
      : path.join(workspaceRoot, afterActionCfg.writeMemoryFile ?? "memory/AFTER_ACTION.md");
    const maxBullets = afterActionCfg.maxBullets ?? 8;
    await appendAfterAction({
      filePath: outFile,
      sessionId: ctx.sessionId,
      runId: ctx.runId,
      maxBullets,
      finalAnswer: ctx.finalAnswerText ?? "",
      toolCalls: ctx.toolCalls ?? [],
    });
    return ctx;
  });
}
```

### src/memory.ts

```typescript
import fs from "node:fs/promises";
import nodePath from "node:path";

export async function loadMemoryFiles(files: string[]) {
  const parts: string[] = [];
  for (const f of files) {
    try {
      const txt = await fs.readFile(f, "utf8");
      parts.push(`## ${f}\n${txt}\n`);
    } catch {
      // Missing files are fine. Keep routine resilient.
    }
  }
  return parts.join("\n");
}

export async function appendAfterAction(opts: {
  filePath: string;
  sessionId: string;
  runId: string;
  maxBullets: number;
  finalAnswer: string;
  toolCalls: Array<{ name: string; ok?: boolean }>;
}) {
  const toolLine = (opts.toolCalls || [])
    .slice(0, 12)
    .map((t) => `- ${t.name}${t.ok === false ? " (failed)" : ""}`)
    .join("\n");

  const bullets = deriveBullets(opts.finalAnswer, opts.maxBullets)
    .map((b) => `- ${b}`)
    .join("\n");

  const entry =
    `\n## After Action Review\n` +
    `session: ${opts.sessionId}\n` +
    `run: ${opts.runId}\n\n` +
    `### What happened\n${bullets}\n\n` +
    `### Tools used\n${toolLine || "- none"}\n`;

  await fs.mkdir(nodePath.dirname(opts.filePath), { recursive: true });
  await fs.appendFile(opts.filePath, entry, "utf8");
}

function deriveBullets(finalAnswer: string, maxBullets: number) {
  const lines = (finalAnswer || "")
    .split("\n")
    .map((l) => l.trim())
    .filter(Boolean);
  const bullets: string[] = [];
  for (const l of lines) {
    if (bullets.length >= maxBullets) break;
    if (l.length < 8) continue;
    bullets.push(l.slice(0, 180));
  }
  if (bullets.length === 0) bullets.push("Completed run. No durable notes extracted.");
  return bullets;
}
```

