---
name: tiered-memory
description: "EvoClaw Tiered Memory Architecture v2.2.0 - LLM-powered three-tier memory system with automatic daily note ingestion, structured metadata extraction, URL preservation, validation, and cloud-first sync."
version: "2.2.0"
---

# Tiered Memory System v2.2.0

> *A mind that remembers everything is as useless as one that remembers nothing. The art is knowing what to keep.* 🧠

EvoClaw-compatible three-tier memory system inspired by human cognition and PageIndex tree retrieval.

## What's New in v2.2.0

🔄 **Automatic Daily Note Ingestion**
- Consolidation (`daily`/`monthly`/`full` modes) now auto-runs `ingest-daily`
- Bridges `memory/YYYY-MM-DD.md` files → tiered memory system
- No more manual ingestion required — facts flow automatically
- Fixes the "two disconnected data paths" problem

## What's New in v2.1.0

🎯 **Structured Metadata Extraction**
- Automatic extraction of URLs, shell commands, and file paths from facts
- Preserved during distillation and consolidation
- Searchable by URL fragment

✅ **Memory Completeness Validation**
- Check daily notes for missing URLs, commands, and next steps
- Proactive warnings for incomplete information
- Actionable suggestions for improvement

🔍 **Enhanced Search**
- Search facts by URL fragment
- Get all stored URLs from warm memory
- Metadata-aware fact storage

🛡️ **URL Preservation**
- URLs explicitly preserved during LLM distillation
- Fallback metadata extraction if LLM misses them
- Command-line support for adding metadata manually

## Architecture

```
┌─────────────────────────────────────────────────────┐
│              AGENT CONTEXT (~8-15KB)                │
│                                                     │
│  ┌──────────┐  ┌────────────────────────────────┐  │
│  │  Tree    │  │  Retrieved Memory Nodes         │  │
│  │  Index   │  │  (on-demand, 1-3KB)            │  │
│  │  (~2KB)  │  │                                │  │
│  │          │  │  Fetched per conversation      │  │
│  │  Always  │  │  based on tree reasoning       │  │
│  │  loaded  │  │                                │  │
│  └────┬─────┘  └────────────────────────────────┘  │
│       │                                             │
└───────┼─────────────────────────────────────────────┘
        │
        │ LLM-powered tree search
        │
┌───────▼─────────────────────────────────────────────┐
│              MEMORY TIERS                           │
│                                                     │
│  🔴 HOT (5KB)      🟡 WARM (50KB)     🟢 COLD (∞)  │
│                                                     │
│  Core memory       Scored facts      Full archive  │
│  - Identity        - 30-day         - Turso DB     │
│  - Owner profile   - Decaying       - Queryable    │
│  - Active context  - On-device      - 10-year      │
│  - Lessons (20 max)                                │
│                                                     │
│  Always in         Retrieved via     Retrieved via │
│  context           tree search       tree search   │
└─────────────────────────────────────────────────────┘
```

## Design Principles

### From Human Memory
- **Consolidation** — Short-term → long-term happens during consolidation cycles
- **Relevance Decay** — Unused memories fade; accessed memories strengthen
- **Strategic Forgetting** — Not remembering everything is a feature
- **Hierarchical Organization** — Navigate categories, not scan linearly

### From PageIndex
- **Vectorless Retrieval** — LLM reasoning instead of embedding similarity
- **Tree-Structured Index** — O(log n) navigation, not O(n) scan
- **Explainable Results** — Every retrieval traces a path through categories
- **Reasoning-Based Search** — "Why relevant?" not "how similar?"

### Cloud-First (EvoClaw)
- **Device is replaceable** — Soul lives in cloud (Turso)
- **Critical sync** — Hot + tree sync after every conversation
- **Disaster recovery** — Full restore in <2 minutes
- **Multi-device** — Same agent across phone/desktop/embedded

## Memory Tiers

### 🔴 Hot Memory (5KB max)

**Purpose:** Core identity and active context, always in agent's context window.

**Structure:**
```json
{
  "identity": {
    "agent_name": "Agent",
    "owner_name": "User",
    "owner_preferred_name": "User",
    "relationship_start": "2026-01-15",
    "trust_level": 0.95
  },
  "owner_profile": {
    "personality": "technical, direct communication",
    "family": ["Sarah (wife)", "Luna (daughter, 3yo)"],
    "topics_loved": ["AI architecture", "blockchain", "system design"],
    "topics_avoid": ["small talk about weather"],
    "timezone": "Australia/Sydney",
    "work_hours": "9am-6pm"
  },
  "active_context": {
    "projects": [
      {
        "name": "EvoClaw",
        "description": "Self-evolving agent framework",
        "status": "Active - BSC integration for hackathon"
      }
    ],
    "events": [
      {"text": "Hackathon deadline Feb 15", "timestamp": 1707350400}
    ],
    "tasks": [
      {"text": "Deploy to BSC testnet", "status": "pending", "timestamp": 1707350400}
    ]
  },
  "critical_lessons": [
    {
      "text": "Always test on testnet before mainnet",
      "category": "blockchain",
      "importance": 0.9,
      "timestamp": 1707350400
    }
  ]
}
```

**Auto-pruning:**
- Lessons: Max 20, removes lowest-importance when full
- Events: Keeps last 10 only
- Tasks: Max 10 pending
- Total size: Hard limit at 5KB, progressively prunes if exceeded

**Generates:** `MEMORY.md` — auto-rebuilt from structured hot state

### 🟡 Warm Memory (50KB max, 30-day retention)

**Purpose:** Recent distilled facts with decay scoring.

**Entry format:**
```json
{
  "id": "abc123def456",
  "text": "Decided to use zero go-ethereum deps for EvoClaw to keep binary small",
  "category": "projects/evoclaw/architecture",
  "importance": 0.8,
  "created_at": 1707350400,
  "access_count": 3,
  "score": 0.742,
  "tier": "warm"
}
```

**Scoring:**
```
score = importance × recency_decay(age) × reinforcement(access_count)

recency_decay(age) = exp(-age_days / 30)
reinforcement(access) = 1 + 0.1 × access_count
```

**Tier classification:**
- `score >= 0.7` → Hot (promote to hot state)
- `score >= 0.3` → Warm (keep)
- `score >= 0.05` → Cold (archive)
- `score < 0.05` → Frozen (delete after retention period)

**Eviction triggers:**
1. Age > 30 days AND score < 0.3
2. Total warm size > 50KB (evicts lowest-scored)
3. Manual consolidation

### 🟢 Cold Memory (Unlimited, Turso)

**Purpose:** Long-term archive, queryable but never bulk-loaded.

**Schema:**
```sql
CREATE TABLE cold_memories (
  id TEXT PRIMARY KEY,
  agent_id TEXT NOT NULL,
  text TEXT NOT NULL,
  category TEXT NOT NULL,
  importance REAL DEFAULT 0.5,
  created_at INTEGER NOT NULL,
  access_count INTEGER DEFAULT 0
);

CREATE TABLE critical_state (
  agent_id TEXT PRIMARY KEY,
  data TEXT NOT NULL,  -- {hot_state, tree_nodes, timestamp}
  updated_at INTEGER NOT NULL
);
```

**Retention:** 10 years (configurable)
**Cleanup:** Monthly consolidation removes frozen entries older than retention period

## Tree Index

**Purpose:** Hierarchical category map for O(log n) retrieval.

**Constraints:**
- Max 50 nodes
- Max depth 4 levels
- Max 2KB serialized
- Max 10 children per node

**Example:**
```
Memory Tree Index
==================================================
📂 Root (warm:15, cold:234)
  📁 owner — Owner profile and preferences
     Memories: warm=5, cold=89
  📁 projects — Active projects
     Memories: warm=8, cold=67
    📁 projects/evoclaw — EvoClaw framework
       Memories: warm=6, cold=45
      📁 projects/evoclaw/bsc — BSC integration
         Memories: warm=3, cold=12
  📁 technical — Technical setup and config
     Memories: warm=2, cold=34
  📁 lessons — Learned lessons and rules
     Memories: warm=0, cold=44

Nodes: 7/50
Size: 1842 / 2048 bytes
```

**Operations:**
- `--add PATH DESC` — Add category node
- `--remove PATH` — Remove node (only if no data)
- `--prune` — Remove dead nodes (no activity in 60+ days)
- `--show` — Pretty-print tree

## Distillation Engine

**Purpose:** Three-stage compression of conversations.

**Pipeline:**
```
Raw conversation (500B)
  ↓ Stage 1→2: Extract structured info
Distilled fact (80B)
  ↓ Stage 2→3: Generate one-line summary
Core summary (20B)
```

### Stage 1→2: Raw → Distilled

**Input:** Raw conversation text
**Output:** Structured JSON

```json
{
  "fact": "User decided to use raw JSON-RPC for BSC to avoid go-ethereum dependency",
  "emotion": "determined",
  "people": ["User"],
  "topics": ["blockchain", "architecture", "dependencies"],
  "actions": ["decided to use raw JSON-RPC", "avoid go-ethereum"],
  "outcome": "positive"
}
```

**Modes:**
- `rule`: Regex/heuristic extraction (fast, no LLM)
- `llm`: LLM-powered extraction (accurate, requires endpoint)

**Usage:**
```bash
# Rule-based (default)
distiller.py --text "Had a productive chat about the BSC integration..." --mode rule

# LLM-powered
distiller.py --text "..." --mode llm --llm-endpoint http://localhost:8080/complete

# With core summary
distiller.py --text "..." --mode rule --core-summary
```

### Stage 2→3: Distilled → Core Summary

**Purpose:** One-line summary for tree index

**Example:**
```
Distilled: {
  "fact": "User decided raw JSON-RPC for BSC, no go-ethereum",
  "outcome": "positive"
}

Core summary: "BSC integration: raw JSON-RPC (no deps)"
```

**Target:** <30 bytes

## LLM-Powered Tree Search

**Purpose:** Semantic search through tree structure using LLM reasoning.

**How it works:**

1. **Build prompt** with tree structure + query
2. **LLM reasons** about which categories are relevant
3. **Returns** category paths with relevance scores
4. **Fetches** memories from those categories

**Example:**

Query: *"What did we decide about the hackathon deadline?"*

**Keyword search** returns:
- `projects/evoclaw` (0.8)
- `technical/deployment` (0.4)

**LLM search** reasons:
- `projects/evoclaw/bsc` (0.95) — "BSC integration for hackathon"
- `active_context/events` (0.85) — "Deadline mentioned here"

**LLM prompt template:**
```
You are a memory retrieval system. Given a memory tree index and a query, 
identify which categories are relevant.

Memory Tree Index:
  projects/evoclaw — EvoClaw framework (warm:6, cold:45)
  projects/evoclaw/bsc — BSC integration (warm:3, cold:12)
  ...

User Query: What did we decide about the hackathon deadline?

Output (JSON):
[
  {"path": "projects/evoclaw/bsc", "relevance": 0.95, "reason": "BSC work for hackathon"},
  {"path": "active_context/events", "relevance": 0.85, "reason": "deadline tracking"}
]
```

**Usage:**
```bash
# Keyword search (fast)
tree_search.py --query "BSC integration" --tree-file memory-tree.json --mode keyword

# LLM search (accurate)
tree_search.py --query "what did we decide about hackathon?" \
  --tree-file memory-tree.json --mode llm --llm-endpoint http://localhost:8080/complete

# Generate prompt for external LLM
tree_search.py --query "..." --tree-file memory-tree.json \
  --mode llm --llm-prompt-file prompt.txt
```

## Multi-Agent Support

**Agent ID scoping** — All operations support `--agent-id` flag.

**File layout:**
```
memory/
  default/
    warm-memory.json
    memory-tree.json
    hot-memory-state.json
    metrics.json
  agent-2/
    warm-memory.json
    memory-tree.json
    ...
MEMORY.md              # default agent
MEMORY-agent-2.md      # agent-2
```

**Cold storage:** Agent-scoped queries via `agent_id` column

**Usage:**
```bash
# Store for agent-2
memory_cli.py store --text "..." --category "..." --agent-id agent-2

# Retrieve for agent-2
memory_cli.py retrieve --query "..." --agent-id agent-2

# Consolidate agent-2
memory_cli.py consolidate --mode daily --agent-id agent-2
```

## Consolidation Modes

**Purpose:** Periodic memory maintenance and optimization.

### Quick (hourly)
- Warm eviction (score-based)
- Archive expired to cold
- Recalculate all scores
- Rebuild MEMORY.md

### Daily
- Everything in Quick
- Tree prune (remove dead nodes, 60+ days no activity)

### Monthly
- Everything in Daily
- Tree rebuild (LLM-powered restructuring, future)
- Cold cleanup (delete frozen entries older than retention)

### Full
- Everything in Monthly
- Full recalculation of all scores
- Deep tree analysis
- Generate consolidation report

**Usage:**
```bash
# Quick consolidation (default)
memory_cli.py consolidate

# Daily (run via cron)
memory_cli.py consolidate --mode daily

# Monthly (run via cron)
memory_cli.py consolidate --mode monthly --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN"
```

**Recommended schedule:**
- Quick: Every 2-4 hours (heartbeat)
- Daily: Midnight via cron
- Monthly: 1st of month via cron

## Critical Sync (Cloud-First)

**Purpose:** Cloud backup of hot state + tree after every conversation.

**What syncs:**
- Hot memory state (identity, owner profile, active context, lessons)
- Tree index (structure + counts)
- Timestamp

**Recovery:** If device lost, restore from cloud in <2 minutes

**Usage:**
```bash
# Manual critical sync
memory_cli.py sync-critical --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN" --agent-id default

# Automatic: Call after every important conversation
# In agent code:
#   1. Process conversation
#   2. Store distilled facts
#   3. Call sync-critical
```

**Retry strategy:** Exponential backoff if cloud unreachable (5s, 10s, 20s, 40s)

## Metrics & Observability

**Tracked metrics:**
```json
{
  "tree_index_size_bytes": 1842,
  "tree_node_count": 37,
  "hot_memory_size_bytes": 4200,
  "warm_memory_count": 145,
  "warm_memory_size_kb": 38.2,
  "retrieval_count": 234,
  "evictions_today": 12,
  "reinforcements_today": 67,
  "consolidation_count": 8,
  "last_consolidation": 1707350400,
  "context_tokens_saved": 47800,
  "timestamp": "2026-02-10T14:30:00"
}
```

**Usage:**
```bash
memory_cli.py metrics --agent-id default
```

**Key metrics:**
- **context_tokens_saved** — Estimated tokens saved vs. flat MEMORY.md
- **retrieval_count** — How often memories are accessed
- **evictions_today** — Memory pressure indicator
- **warm_memory_size_kb** — Storage usage

## Commands Reference

### Store

```bash
memory_cli.py store --text "Fact text" --category "path/to/category" [--importance 0.8] [--agent-id default]
```

**Importance guide:**
- `0.9-1.0` — Critical decisions, credentials, core identity
- `0.7-0.8` — Project decisions, architecture, preferences
- `0.5-0.6` — General facts, daily events
- `0.3-0.4` — Casual mentions, low priority

**Example:**
```bash
memory_cli.py store \
  --text "Decided to deploy EvoClaw on BSC testnet before mainnet" \
  --category "projects/evoclaw/deployment" \
  --importance 0.85 \
  --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN"

# Store with explicit metadata (v2.1.0+)
memory_cli.py store \
  --text "Z-Image ComfyUI model for photorealistic images" \
  --category "tools/image-generation" \
  --importance 0.8 \
  --url "https://docs.comfy.org/tutorials/image/z-image/z-image" \
  --command "huggingface-cli download Tongyi-MAI/Z-Image" \
  --path "/home/user/models/"
```

### Validate (v2.1.0)

```bash
memory_cli.py validate [--file PATH] [--agent-id default]
```

**Purpose:** Check daily notes for incomplete information (missing URLs, commands, next steps).

**Example:**
```bash
# Validate today's daily notes
memory_cli.py validate

# Validate specific file
memory_cli.py validate --file memory/2026-02-13.md
```

**Output:**
```json
{
  "status": "warning",
  "warnings_count": 2,
  "warnings": [
    "Tool 'Z-Image' mentioned without URL/documentation link",
    "Action 'install' mentioned without command example"
  ],
  "suggestions": [
    "Add URLs for mentioned tools/services",
    "Include command examples for setup/installation steps",
    "Document next steps after decisions"
  ]
}
```

### Extract Metadata (v2.1.0)

```bash
memory_cli.py extract-metadata --file PATH
```

**Purpose:** Extract structured metadata (URLs, commands, paths) from a file.

**Example:**
```bash
memory_cli.py extract-metadata --file memory/2026-02-13.md
```

**Output:**
```json
{
  "file": "memory/2026-02-13.md",
  "metadata": {
    "urls": [
      "https://docs.comfy.org/tutorials/image/z-image/z-image",
      "https://github.com/Lightricks/LTX-Video"
    ],
    "commands": [
      "huggingface-cli download Tongyi-MAI/Z-Image",
      "git clone https://github.com/Lightricks/LTX-Video.git"
    ],
    "paths": [
      "/home/peter/ai-stack/comfyui/models",
      "./configs/ltx-video-2-config.yaml"
    ]
  },
  "summary": {
    "urls_count": 2,
    "commands_count": 2,
    "paths_count": 2
  }
}
```

### Search by URL (v2.1.0)

```bash
memory_cli.py search-url --url FRAGMENT [--limit 5] [--agent-id default]
```

**Purpose:** Search facts by URL fragment.

**Example:**
```bash
# Find all facts with comfy.org URLs
memory_cli.py search-url --url "comfy.org"

# Find GitHub repos
memory_cli.py search-url --url "github.com" --limit 10
```

**Output:**
```json
{
  "query": "comfy.org",
  "results_count": 1,
  "results": [
    {
      "id": "abc123",
      "text": "Z-Image ComfyUI model for photorealistic images",
      "category": "tools/image-generation",
      "metadata": {
        "urls": ["https://docs.comfy.org/tutorials/image/z-image/z-image"],
        "commands": ["huggingface-cli download Tongyi-MAI/Z-Image"],
        "paths": []
      }
    }
  ]
}
```

### Retrieve

```bash
memory_cli.py retrieve --query "search query" [--limit 5] [--llm] [--llm-endpoint URL] [--agent-id default]
```

**Modes:**
- Default: Keyword-based tree + warm + cold search
- `--llm`: LLM-powered semantic tree search

**Example:**
```bash
# Keyword search
memory_cli.py retrieve --query "BSC deployment decision" --limit 5

# LLM search (more accurate)
memory_cli.py retrieve \
  --query "what did we decide about blockchain integration?" \
  --llm --llm-endpoint http://localhost:8080/complete \
  --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN"
```

### Distill

```bash
memory_cli.py distill --text "raw conversation" [--llm] [--llm-endpoint URL]
```

**Example:**
```bash
# Rule-based distillation
memory_cli.py distill --text "User: Let's deploy to testnet first. Agent: Good idea, safer that way."

# LLM distillation
memory_cli.py distill \
  --text "Long conversation with nuance..." \
  --llm --llm-endpoint http://localhost:8080/complete
```

**Output:**
```json
{
  "distilled": {
    "fact": "Decided to deploy to testnet before mainnet",
    "emotion": "cautious",
    "people": [],
    "topics": ["deployment", "testnet", "safety"],
    "actions": ["deploy to testnet"],
    "outcome": "positive"
  },
  "mode": "rule",
  "original_size": 87,
  "distilled_size": 156
}
```

### Hot Memory

```bash
# Update hot state
memory_cli.py hot --update KEY JSON [--agent-id default]

# Rebuild MEMORY.md
memory_cli.py hot --rebuild [--agent-id default]

# Show current hot state
memory_cli.py hot [--agent-id default]
```

**Keys:**
- `identity` — Agent/owner identity info
- `owner_profile` — Owner preferences, personality
- `lesson` — Add critical lesson
- `event` — Add event to active context
- `task` — Add task to active context
- `project` — Add/update project

**Examples:**
```bash
# Update owner profile
memory_cli.py hot --update owner_profile '{"timezone": "Australia/Sydney", "work_hours": "9am-6pm"}'

# Add lesson
memory_cli.py hot --update lesson '{"text": "Always test on testnet first", "category": "blockchain", "importance": 0.9}'

# Add project
memory_cli.py hot --update project '{"name": "EvoClaw", "status": "Active", "description": "Self-evolving agent framework"}'

# Rebuild MEMORY.md
memory_cli.py hot --rebuild
```

### Tree

```bash
# Show tree
memory_cli.py tree --show [--agent-id default]

# Add node
memory_cli.py tree --add "path/to/category" "Description" [--agent-id default]

# Remove node
memory_cli.py tree --remove "path/to/category" [--agent-id default]

# Prune dead nodes
memory_cli.py tree --prune [--agent-id default]
```

**Examples:**
```bash
# Add category
memory_cli.py tree --add "projects/evoclaw/bsc" "BSC blockchain integration"

# Remove empty category
memory_cli.py tree --remove "old/unused/path"

# Prune dead nodes (60+ days no activity)
memory_cli.py tree --prune
```

### Cold Storage

```bash
# Initialize Turso tables
memory_cli.py cold --init --db-url URL --auth-token TOKEN

# Query cold storage
memory_cli.py cold --query "search term" [--limit 10] [--agent-id default] --db-url URL --auth-token TOKEN
```

**Examples:**
```bash
# Init tables (once)
memory_cli.py cold --init --db-url "https://your-db.turso.io" --auth-token "your-token"

# Query cold archive
memory_cli.py cold --query "blockchain decision" --limit 10 --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN"
```

## Configuration

**File:** `config.json` (optional, uses defaults if not present)

```json
{
  "agent_id": "default",
  "hot": {
    "max_bytes": 5120,
    "max_lessons": 20,
    "max_events": 10,
    "max_tasks": 10
  },
  "warm": {
    "max_kb": 50,
    "retention_days": 30,
    "eviction_threshold": 0.3
  },
  "cold": {
    "backend": "turso",
    "retention_years": 10
  },
  "scoring": {
    "half_life_days": 30,
    "reinforcement_boost": 0.1
  },
  "tree": {
    "max_nodes": 50,
    "max_depth": 4,
    "max_size_bytes": 2048
  },
  "distillation": {
    "aggression": 0.7,
    "max_distilled_bytes": 100,
    "mode": "rule"
  },
  "consolidation": {
    "warm_eviction": "hourly",
    "tree_prune": "daily",
    "tree_rebuild": "monthly"
  }
}
```

## Integration with OpenClaw Agents

### After Conversation

```python
import subprocess
import json

def process_conversation(user_message, agent_response, category="conversations"):
    # 1. Distill conversation
    text = f"User: {user_message}\nAgent: {agent_response}"
    result = subprocess.run(
        ["python3", "skills/tiered-memory/scripts/memory_cli.py", "distill", "--text", text],
        capture_output=True, text=True
    )
    distilled = json.loads(result.stdout)
    
    # 2. Determine importance
    importance = 0.7 if "decision" in distilled["distilled"]["outcome"] else 0.5
    
    # 3. Store
    subprocess.run([
        "python3", "skills/tiered-memory/scripts/memory_cli.py", "store",
        "--text", distilled["distilled"]["fact"],
        "--category", category,
        "--importance", str(importance),
        "--db-url", os.getenv("TURSO_URL"),
        "--auth-token", os.getenv("TURSO_TOKEN")
    ])
    
    # 4. Critical sync
    subprocess.run([
        "python3", "skills/tiered-memory/scripts/memory_cli.py", "sync-critical",
        "--db-url", os.getenv("TURSO_URL"),
        "--auth-token", os.getenv("TURSO_TOKEN")
    ])
```

### Before Responding (Retrieval)

```python
def get_relevant_context(query):
    result = subprocess.run(
        [
            "python3", "skills/tiered-memory/scripts/memory_cli.py", "retrieve",
            "--query", query,
            "--limit", "5",
            "--llm",
            "--llm-endpoint", "http://localhost:8080/complete",
            "--db-url", os.getenv("TURSO_URL"),
            "--auth-token", os.getenv("TURSO_TOKEN")
        ],
        capture_output=True, text=True
    )
    
    memories = json.loads(result.stdout)
    return "\n".join([f"- {m['text']}" for m in memories])
```

### Heartbeat Consolidation

```python
import schedule

# Hourly quick consolidation
schedule.every(2).hours.do(lambda: subprocess.run([
    "python3", "skills/tiered-memory/scripts/memory_cli.py", "consolidate",
    "--mode", "quick",
    "--db-url", os.getenv("TURSO_URL"),
    "--auth-token", os.getenv("TURSO_TOKEN")
]))

# Daily tree prune
schedule.every().day.at("00:00").do(lambda: subprocess.run([
    "python3", "skills/tiered-memory/scripts/memory_cli.py", "consolidate",
    "--mode", "daily",
    "--db-url", os.getenv("TURSO_URL"),
    "--auth-token", os.getenv("TURSO_TOKEN")
]))

# Monthly full consolidation
schedule.every().month.do(lambda: subprocess.run([
    "python3", "skills/tiered-memory/scripts/memory_cli.py", "consolidate",
    "--mode", "monthly",
    "--db-url", os.getenv("TURSO_URL"),
    "--auth-token", os.getenv("TURSO_TOKEN")
]))
```

## LLM Integration

### Model Recommendations

**For Distillation & Tree Search:**
- Claude 3 Haiku (fast, cheap, excellent structure)
- GPT-4o-mini (good balance)
- Gemini 1.5 Flash (very fast)

**For Tree Rebuilding:**
- Claude 3.5 Sonnet (better reasoning)
- GPT-4o (strong planning)

### Cost Optimization

1. **Use cheaper models** for frequent operations (distill, search)
2. **Batch distillation** — Queue conversations, distill in batch
3. **Cache tree prompts** — Tree structure doesn't change often
4. **Skip LLM for simple** — Use rule-based for short conversations

### Example LLM Endpoint

```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/complete", methods=["POST"])
def complete():
    data = request.json
    prompt = data["prompt"]
    
    # Call your LLM (OpenAI, Anthropic, local model, etc.)
    response = llm_client.complete(prompt)
    
    return jsonify({"text": response})

if __name__ == "__main__":
    app.run(port=8080)
```

## Performance Characteristics

**Context Size:**
- Hot: ~5KB (always loaded)
- Tree: ~2KB (always loaded)
- Retrieved: ~1-3KB per query
- **Total: ~8-15KB** (constant, regardless of agent age)

**Retrieval Speed:**
- Keyword: 10-20ms
- LLM tree search: 300-600ms
- Cold query: 50-100ms

**5-Year Scenario:**
- Hot: Still 5KB (living document)
- Warm: Last 30 days (~50KB)
- Cold: ~50MB in Turso (compressed distilled facts)
- Tree: Still 2KB (different nodes, same size)
- **Context per session: Same as day 1**

## Comparison with Alternatives

| System | Memory Model | Scaling | Accuracy | Cost |
|--------|-------------|---------|----------|------|
| **Flat MEMORY.md** | Linear text | ❌ Months | ⚠️ Degrades | ❌ Linear |
| **Vector RAG** | Embeddings | ✅ Years | ⚠️ Similarity≠relevance | ⚠️ Moderate |
| **EvoClaw Tiered** | Tree + tiers | ✅ Decades | ✅ Reasoning-based | ✅ Fixed |

**Why tree > vectors:**
- **Accuracy:** 98%+ vs. 70-80% (PageIndex benchmark)
- **Explainable:** "Projects → EvoClaw → BSC" vs. "cosine 0.73"
- **Multi-hop:** Natural vs. poor
- **False positives:** Low vs. high

## Troubleshooting

### Tree size exceeding limit

```bash
# Prune dead nodes
memory_cli.py tree --prune

# Check which nodes are largest
memory_cli.py tree --show | grep "Memories:"

# Manually remove unused categories
memory_cli.py tree --remove "unused/category"
```

### Warm memory filling up

```bash
# Run consolidation
memory_cli.py consolidate --mode daily --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN"

# Check stats
memory_cli.py metrics

# Lower eviction threshold (keeps less in warm)
# Edit config.json: "eviction_threshold": 0.4
```

### Hot memory exceeding 5KB

```bash
# Hot auto-prunes, but check structure
memory_cli.py hot

# Remove old projects/tasks manually
memory_cli.py hot --update project '{"name": "OldProject", "status": "Completed"}'

# Rebuild to force pruning
memory_cli.py hot --rebuild
```

### LLM search failing

```bash
# Fallback to keyword search (automatic)
memory_cli.py retrieve --query "..." --limit 5

# Test LLM endpoint
curl -X POST http://localhost:8080/complete -d '{"prompt": "test"}'

# Generate prompt for external testing
tree_search.py --query "..." --tree-file memory/memory-tree.json --mode llm --llm-prompt-file test.txt
```

## Migration from v1.x

**Backward compatible:** Existing `warm-memory.json` and `memory-tree.json` files work as-is.

**New files:**
- `config.json` (optional, uses defaults)
- `hot-memory-state.json` (auto-created)
- `metrics.json` (auto-created)

**Steps:**
1. Update skill: `clawhub update tiered-memory`
2. Run consolidation to rebuild hot state: `memory_cli.py consolidate`
3. Initialize cold storage (optional): `memory_cli.py cold --init --db-url ... --auth-token ...`
4. Configure agent to use new commands (see Integration section)

## Migration from v2.0 to v2.1

**Fully backward compatible:** Existing memory files work without changes.

**What's new:**
- ✅ Metadata automatically extracted from existing facts when loaded
- ✅ New commands: `validate`, `extract-metadata`, `search-url`
- ✅ `store` command now accepts `--url`, `--command`, `--path` flags
- ✅ Distillation preserves URLs and technical details
- ✅ No action required - just update and use new features

**Testing the upgrade:**
```bash
# Update skill
clawhub update tiered-memory

# Test metadata extraction
memory_cli.py extract-metadata --file memory/2026-02-13.md

# Validate your recent notes
memory_cli.py validate

# Search by URL
memory_cli.py search-url --url "github.com"
```

## References

- **Design:** `/docs/TIERED-MEMORY.md` (EvoClaw)
- **Cloud Sync:** `/docs/CLOUD-SYNC.md` (EvoClaw)
- **Inspiration:** [PageIndex](https://github.com/VectifyAI/PageIndex) (tree-based retrieval)

---

*v2.1.0 — A mind that remembers everything is as useless as one that remembers nothing. The art is knowing what to keep. Now with structured metadata to remember HOW, not just WHAT.* 🧠🌲🔗

## [Additional Markdown]

### API_ENDPOINTS.md

# Memory System API Endpoints

This document describes the HTTP API endpoints added to EvoClaw for the tiered memory system.

## Endpoints

### 1. GET /api/memory/stats

Returns comprehensive statistics about the memory system.

**Response:**
```json
{
  "hot": {
    "size_bytes": 3847,
    "max_bytes": 5120,
    "pct_used": 75.1
  },
  "warm": {
    "count": 18,
    "size_bytes": 4500,
    "max_kb": 50,
    "top_categories": [
      {"category": "technical/security", "count": 3},
      {"category": "projects/evoclaw", "count": 2}
    ]
  },
  "cold": {
    "count": 0,
    "backend": "turso"
  },
  "tree": {
    "nodes": 20,
    "max_nodes": 50,
    "depth": 3
  },
  "scoring": {
    "half_life_days": 30.0,
    "eviction_threshold": 0.3
  },
  "metrics": {
    "last_consolidation": "2026-02-09T13:14:00Z",
    "total_stored": 18,
    "total_evicted": 0,
    "total_retrieved": 0
  }
}
```

**Status Codes:**
- `200 OK` - Success
- `503 Service Unavailable` - Memory system not initialized

---

### 2. GET /api/memory/tree

Returns the hierarchical memory tree index structure.

**Response:**
```json
{
  "tree": {
    "root": {
      "desc": "Memory root",
      "warm_count": 18,
      "cold_count": 0,
      "last_access": 1770607244,
      "children": ["technical", "projects", "lessons", "social"]
    },
    "technical": {
      "desc": "Technical knowledge",
      "warm_count": 5,
      "cold_count": 0,
      "last_access": 1770606835
    }
  },
  "metadata": {
    "node_count": 20,
    "depth": 3,
    "size_bytes": 3051
  }
}
```

**Status Codes:**
- `200 OK` - Success
- `503 Service Unavailable` - Memory system not initialized
- `500 Internal Server Error` - Failed to serialize tree

---

### 3. GET /api/memory/retrieve

Searches memories using the tree index and returns relevant entries.

**Query Parameters:**
- `q` (required) - Search query string
- `limit` (optional) - Max results to return (1-50, default: 5)

**Example:**
```
GET /api/memory/retrieve?q=blockchain&limit=3
```

**Response:**
```json
{
  "query": "blockchain",
  "limit": 3,
  "count": 2,
  "results": [
    {
      "id": "abc123",
      "timestamp": "2026-02-09T13:14:38Z",
      "event_type": "conversation",
      "category": "projects/evoclaw/bsc",
      "importance": 0.8,
      "access_count": 2,
      "last_accessed": "2026-02-09T14:00:00Z",
      "created_at": "2026-02-09T13:14:38Z",
      "content": {
        "fact": "Deployed smart contract to BSC testnet",
        "emotion": "excited",
        "people": ["Bowen"],
        "topics": ["blockchain", "deployment"],
        "actions": ["test contract"],
        "outcome": "successful deployment"
      }
    }
  ]
}
```

**Status Codes:**
- `200 OK` - Success (even if no results found)
- `400 Bad Request` - Missing query parameter or invalid limit
- `503 Service Unavailable` - Memory system not initialized
- `500 Internal Server Error` - Retrieval failed

---

## Integration

These endpoints integrate with the existing EvoClaw HTTP server running on port 8080 (configurable).

The endpoints call `orchestrator.GetMemory()` to access the tiered memory system, which must be initialized via config:

```yaml
memory:
  enabled: true
  hot:
    max_size_bytes: 5120
  warm:
    max_size_kb: 50
    retention_days: 30
  cold:
    database_url: "libsql://..."
    auth_token: "..."
  tree:
    max_nodes: 50
    max_depth: 4
  scoring:
    half_life_days: 30
    eviction_threshold: 0.3
```

---

## Testing

Run tests:
```bash
cd /home/bowen/evoclaw
go test ./internal/api/... -v
```

All endpoints include tests for:
- Memory system not initialized (503)
- Invalid HTTP methods (405)
- Invalid parameters (400)

---

## Files Changed

**EvoClaw (Go):**
- `internal/api/memory.go` - New handlers for memory endpoints
- `internal/api/memory_test.go` - Tests for memory handlers
- `internal/api/server.go` - Added routes for memory endpoints
- `internal/memory/manager.go` - Added `GetWarm()` method

**Commits:**
- `f78d390` - Add memory system API endpoints
- `2a0a4f1` - Add tests for memory API endpoints

### METRICS_TRACKER.md

# Memory Metrics Tracker

Python script for tracking memory system health over time.

## Location

`/home/bowen/clawd/skills/tiered-memory/scripts/metrics_tracker.py`

## Features

### 1. Record Metrics (`--record`)

Appends current memory statistics to a JSONL file for historical tracking.

**Usage:**
```bash
python3 metrics_tracker.py --record
```

**Output:**
```
✓ Recorded metrics at 2026-02-09 14:20:44
```

**Data Format (JSONL):**
```json
{"timestamp": 1770607244, "hot_bytes": 3847, "warm_count": 18, "warm_bytes": 5006, "tree_nodes": 20, "evicted": 0, "cold_count": 0}
```

**Storage:**
- File: `memory/memory-metrics.jsonl`
- Format: One JSON line per check
- Fields:
  - `timestamp` - Unix timestamp
  - `hot_bytes` - Hot memory size in bytes
  - `warm_count` - Number of warm entries
  - `warm_bytes` - Warm memory size in bytes
  - `tree_nodes` - Number of tree nodes
  - `evicted` - Total evicted entries (placeholder)
  - `cold_count` - Cold storage entries (placeholder)

---

### 2. Health Report (`--report`)

Displays current memory system health with visual progress bars.

**Usage:**
```bash
python3 metrics_tracker.py --report
```

**Output:**
```
=== Memory Health Report (2026-02-09) ===

Hot:  3.8KB / 5.0KB (75%)  ███████░░░
Warm: 4.9KB / 50KB  (10%)   ░░░░░░░░░░
Tree: 20/50 nodes
Cold: 0 entries

Warm entry count: 18
Score range: N/A
Last consolidation: 1h ago
```

**Features:**
- Visual progress bars (10-segment)
- Human-readable byte formatting (B/KB/MB)
- Current capacity usage percentages
- Entry counts and node statistics

---

### 3. Trend Analysis (`--trend`)

Shows 7-day trend of memory usage with daily averages.

**Usage:**
```bash
python3 metrics_tracker.py --trend
```

**Output:**
```
=== Memory Trend (last 7 days, 42 samples) ===

Date         Hot        Warm            Tree       Cold      
------------------------------------------------------------
2026-02-03   3.2KB      12 entries      18 nodes   0
2026-02-04   3.5KB      14 entries      19 nodes   0
2026-02-05   3.6KB      15 entries      19 nodes   0
2026-02-06   3.7KB      16 entries      20 nodes   0
2026-02-07   3.8KB      17 entries      20 nodes   0
2026-02-08   3.8KB      18 entries      20 nodes   0
2026-02-09   3.8KB      18 entries      20 nodes   0

Trends:
  Hot:  +614B
  Warm: +6 entries
  Tree: +2 nodes
```

**Features:**
- Groups metrics by day
- Calculates daily averages
- Shows growth/decline trends
- Analyzes last 7 days of data

---

## Integration with memory_cli.py

The tracker calls `memory_cli.py stats` to get current memory statistics:

```bash
python3 memory_cli.py stats
```

Returns JSON with hot/warm/tree stats which the tracker parses and records.

---

## Automation

Add to cron for automatic tracking:

```bash
# Record metrics every hour
0 * * * * cd /home/bowen/clawd && python3 skills/tiered-memory/scripts/metrics_tracker.py --record

# Daily health report at 9 AM
0 9 * * * cd /home/bowen/clawd && python3 skills/tiered-memory/scripts/metrics_tracker.py --report
```

Or use OpenClaw's heartbeat system to check periodically.

---

## Implementation Details

**No External Dependencies:**
- Pure Python 3 stdlib
- Uses subprocess to call memory_cli.py
- JSON for data serialization
- Datetime for timestamp handling

**File Structure:**
- JSONL format for easy append and line-by-line parsing
- Each entry is self-contained
- Can be processed by standard Unix tools (grep, awk, jq)

**Error Handling:**
- Returns exit code 0 on success, 1 on failure
- Prints errors to stderr
- Validates memory_cli.py output

---

## Example Workflow

```bash
# Record metrics now
python3 metrics_tracker.py --record

# Check current health
python3 metrics_tracker.py --report

# View trends after a week
python3 metrics_tracker.py --trend
```

---

## Files

**Created:**
- `skills/tiered-memory/scripts/metrics_tracker.py` - Main script
- `memory/memory-metrics.jsonl` - Time-series data storage

**Used:**
- `skills/tiered-memory/scripts/memory_cli.py` - Stats source

**Commit:**
- `030b462` - Add memory metrics tracking script

### README.md

# Tiered Memory v2.0

> *A mind that remembers everything is as useless as one that remembers nothing.  
> The art is knowing what to keep.* 🧠

Three-tier memory system for OpenClaw agents implementing the EvoClaw Tiered Memory Architecture. Inspired by human cognition and PageIndex tree-based retrieval.

**Version:** 2.0.0  
**License:** MIT  
**Python:** 3.8+ (zero external dependencies)

---

## What's New in v2.0

🆕 **LLM-Powered Tree Search** — Reasoning-based retrieval instead of keyword matching  
🆕 **Distillation Engine** — 3-stage compression (500B → 80B → 20B)  
🆕 **Hot Memory Structure** — Identity, owner profile, active context, lessons (auto-pruning)  
🆕 **Score-Based Tiers** — >=0.7 Hot, >=0.3 Warm, >=0.05 Cold, <0.05 Frozen  
🆕 **Multi-Agent Support** — Agent ID scoping for all operations  
🆕 **Consolidation Modes** — Quick/daily/monthly/full with tree pruning  
🆕 **Critical Sync** — Cloud-first hot+tree sync after every conversation  
🆕 **Metrics & Observability** — Comprehensive memory system metrics  

---

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                 AGENT CONTEXT                        │
│                                                     │
│  ┌──────────────┐  ┌──────────────────────────┐    │
│  │ Memory Tree  │  │  Retrieved Memory Nodes  │    │
│  │ Index (~2KB) │  │  (on-demand, ~1-3KB)     │    │
│  │              │  │                          │    │
│  │ Always in    │  │  Fetched per conversation│    │
│  │ context      │  │  based on tree reasoning │    │
│  └──────┬───────┘  └──────────────────────────┘    │
│         │                                           │
└─────────┼───────────────────────────────────────────┘
          │
          │ Tree Search (LLM reasoning)
          │
┌─────────┼───────────────────────────────────────────┐
│         ▼              MEMORY TIERS                  │
│                                                     │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────┐ │
│  │    HOT      │  │    WARM      │  │    COLD    │ │
│  │  (~5KB)     │  │  (~50KB)     │  │ (Unlimited)│ │
│  │             │  │              │  │            │ │
│  │ Core memory │  │ Recent facts │  │ Full archive│ │
│  │ Always in   │  │ 30-day       │  │ Turso DB   │ │
│  │ tree index  │  │ retention    │  │ Query only │ │
│  │             │  │ On-device    │  │            │ │
│  └─────────────┘  └──────────────┘  └────────────┘ │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │         DISTILLATION ENGINE                   │  │
│  │                                              │  │
│  │  Raw conversation → Distilled facts → Core  │  │
│  │  500 bytes       → 80 bytes        → 20 B  │  │
│  └──────────────────────────────────────────────┘  │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## Features

### 🧠 Human-Like Memory
- **Consolidation** — Short-term → long-term during sleep (cron)
- **Relevance Decay** — Unused memories fade, accessed memories strengthen
- **Strategic Forgetting** — Not remembering everything is a feature
- **Hierarchical Organization** — Navigate categories, not scan linearly

### 🌲 Tree-Based Retrieval
- **Vectorless** — LLM reasoning instead of embedding similarity
- **O(log n) Navigation** — Hierarchical categories, not linear scan
- **Explainable** — Every retrieval traces a path through tree
- **Multi-hop** — Natural navigation across related categories

### 🔴🟡🟢 Three Tiers
- **Hot (5KB):** Identity, owner profile, active context, critical lessons
- **Warm (50KB):** Scored recent facts with decay (30-day retention)
- **Cold (∞):** Unlimited Turso archive (10-year retention)

### 🤖 LLM Integration
- **Tree Search:** Semantic category navigation
- **Distillation:** Extract structured facts from conversations
- **Fallback:** Rule-based when LLM unavailable

### ☁️ Cloud-First
- **Critical Sync:** Hot + tree sync after every conversation
- **Disaster Recovery:** Full restore in <2 minutes
- **Multi-Device:** Same agent across devices

### 📊 Observability
- Tree size, node count, tier sizes
- Retrieval count, accuracy, latency
- Evictions, reinforcements, consolidations
- Context tokens saved vs. flat MEMORY.md

---

## Quick Start

### 1. Install

```bash
# Via ClawHub (recommended)
clawhub install tiered-memory

# Or manually clone
cd skills/
git clone <repo-url> tiered-memory
```

### 2. Initialize

```bash
cd skills/tiered-memory

# Initialize tree categories
python3 scripts/memory_cli.py tree --add "owner" "Owner profile and preferences"
python3 scripts/memory_cli.py tree --add "projects" "Active projects"
python3 scripts/memory_cli.py tree --add "technical" "Technical setup and config"
python3 scripts/memory_cli.py tree --add "lessons" "Lessons learned"

# Initialize cold storage (optional, requires Turso)
export TURSO_URL="https://your-db.turso.io"
export TURSO_TOKEN="your-token"
python3 scripts/memory_cli.py cold --init --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN"
```

### 3. Store a memory

```bash
python3 scripts/memory_cli.py store \
  --text "Decided to use raw JSON-RPC for BSC to avoid go-ethereum dependency" \
  --category "projects/evoclaw/architecture" \
  --importance 0.8
```

### 4. Retrieve memories

```bash
# Keyword search
python3 scripts/memory_cli.py retrieve --query "BSC decision" --limit 5

# LLM search (more accurate)
python3 scripts/memory_cli.py retrieve \
  --query "what did we decide about blockchain?" \
  --llm --llm-endpoint http://localhost:8080/complete
```

### 5. Run consolidation

```bash
python3 scripts/memory_cli.py consolidate --mode daily
```

---

## Commands

| Command | Description |
|---------|-------------|
| `store` | Store a fact in warm (+ optional cold dual-write) |
| `retrieve` | Search across all tiers (keyword or LLM) |
| `distill` | Extract structured fact from conversation |
| `consolidate` | Run consolidation (quick/daily/monthly/full) |
| `sync-critical` | Sync hot+tree to cloud |
| `metrics` | Show memory system metrics |
| `hot` | Manage hot memory (identity, lessons, projects) |
| `tree` | View/manage category tree index |
| `cold` | Init tables, query cold storage |

See [SKILL.md](SKILL.md) for full command reference.

---

## Memory Tiers

### 🔴 Hot Memory (5KB)

**Always in context.** Core identity and active context.

```json
{
  "identity": {"agent_name": "Alex", "owner_name": "Bowen"},
  "owner_profile": {"personality": "technical, direct", "timezone": "Australia/Sydney"},
  "active_context": {
    "projects": [{"name": "EvoClaw", "status": "Active"}],
    "events": [{"text": "Hackathon Feb 15", "timestamp": 1707350400}],
    "tasks": [{"text": "Deploy to testnet", "status": "pending"}]
  },
  "critical_lessons": [
    {"text": "Test on testnet first", "importance": 0.9}
  ]
}
```

**Auto-pruning:** Max 20 lessons, 10 events, 10 tasks. Removes lowest-importance when full.

### 🟡 Warm Memory (50KB)

**Recent facts with decay scoring.** 30-day retention.

```json
{
  "id": "abc123",
  "text": "Decided raw JSON-RPC for BSC to keep binary small",
  "category": "projects/evoclaw/architecture",
  "importance": 0.8,
  "created_at": 1707350400,
  "access_count": 3,
  "score": 0.742,
  "tier": "warm"
}
```

**Scoring:** `score = importance × exp(-age_days/30) × (1 + 0.1 × access_count)`

**Tier classification:**
- `score >= 0.7` → Hot (promote)
- `score >= 0.3` → Warm (keep)
- `score >= 0.05` → Cold (archive)
- `score < 0.05` → Frozen (delete)

### 🟢 Cold Memory (Unlimited)

**Long-term archive in Turso.** Queryable but never bulk-loaded.

```sql
CREATE TABLE cold_memories (
  id TEXT PRIMARY KEY,
  agent_id TEXT NOT NULL,
  text TEXT NOT NULL,
  category TEXT NOT NULL,
  importance REAL,
  created_at INTEGER,
  access_count INTEGER
);
```

**Retention:** 10 years (configurable)

---

## Tree Index

**Hierarchical category map for O(log n) retrieval.**

```
Memory Tree Index
==================================================
📂 Root (warm:15, cold:234)
  📁 owner — Owner profile (warm:5, cold:89)
  📁 projects — Active projects (warm:8, cold:67)
    📁 projects/evoclaw — EvoClaw framework (warm:6, cold:45)
      📁 projects/evoclaw/bsc — BSC integration (warm:3, cold:12)
  📁 technical — Tech setup (warm:2, cold:34)
  📁 lessons — Learned lessons (warm:0, cold:44)

Nodes: 7/50
Size: 1842 / 2048 bytes
```

**Constraints:**
- Max 50 nodes
- Max depth 4
- Max 2KB serialized
- Max 10 children per node

---

## Distillation Engine

**Three-stage compression:**

```
Raw conversation (500B)
  ↓ Extract structured info
Distilled fact (80B)
  ↓ One-line summary
Core summary (20B)
```

**Example:**

```bash
# Input
"User: Let's use raw JSON-RPC for BSC to avoid the go-ethereum dependency.
 Agent: Great idea, keeps the binary smaller."

# Stage 1→2: Distilled
{
  "fact": "Decided raw JSON-RPC for BSC, no go-ethereum",
  "emotion": "determined",
  "topics": ["blockchain", "architecture", "dependencies"],
  "outcome": "positive"
}

# Stage 2→3: Core summary
"BSC integration: raw JSON-RPC (no deps)"
```

**Modes:**
- `rule`: Regex/heuristics (fast, no LLM)
- `llm`: LLM-powered (accurate, requires endpoint)

---

## LLM-Powered Tree Search

**Semantic search using LLM reasoning.**

**Query:** *"What did we decide about the hackathon deadline?"*

**Keyword search returns:**
- `projects/evoclaw` (0.8)
- `technical/deployment` (0.4)

**LLM search reasons:**
- `projects/evoclaw/bsc` (0.95) — "BSC integration for hackathon"
- `active_context/events` (0.85) — "Deadline mentioned here"

**Result:** Fetches memories from both categories.

---

## Multi-Agent Support

**Agent ID scoping** for all operations.

```bash
# Store for agent-2
memory_cli.py store --text "..." --category "..." --agent-id agent-2

# Retrieve for agent-2
memory_cli.py retrieve --query "..." --agent-id agent-2

# Separate file trees
memory/
  default/
    warm-memory.json
    memory-tree.json
  agent-2/
    warm-memory.json
    memory-tree.json
```

---

## Consolidation Modes

| Mode | Actions | Frequency |
|------|---------|-----------|
| **quick** | Evict warm, archive to cold, rebuild hot | Hourly |
| **daily** | quick + prune dead tree nodes | Daily |
| **monthly** | daily + tree rebuild + cold cleanup | Monthly |
| **full** | monthly + full recalculation + deep analysis | On-demand |

```bash
# Quick (hourly, via heartbeat)
memory_cli.py consolidate

# Daily (midnight cron)
memory_cli.py consolidate --mode daily

# Monthly (1st of month cron)
memory_cli.py consolidate --mode monthly --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN"
```

---

## Critical Sync (Cloud-First)

**Backup hot state + tree to cloud after every conversation.**

```bash
memory_cli.py sync-critical --db-url "$TURSO_URL" --auth-token "$TURSO_TOKEN"
```

**What syncs:**
- Hot memory (identity, lessons, active context)
- Tree index (structure + counts)
- Timestamp

**Disaster recovery:** Restore full agent personality in <2 minutes.

---

## Metrics

```bash
memory_cli.py metrics
```

**Output:**
```json
{
  "tree_index_size_bytes": 1842,
  "tree_node_count": 37,
  "hot_memory_size_bytes": 4200,
  "warm_memory_count": 145,
  "warm_memory_size_kb": 38.2,
  "retrieval_count": 234,
  "evictions_today": 12,
  "consolidation_count": 8,
  "context_tokens_saved": 47800,
  "timestamp": "2026-02-10T14:30:00"
}
```

---

## Configuration

**File:** `config.json` (optional, uses defaults if missing)

```json
{
  "agent_id": "default",
  "hot": {
    "max_bytes": 5120,
    "max_lessons": 20,
    "max_events": 10,
    "max_tasks": 10
  },
  "warm": {
    "max_kb": 50,
    "retention_days": 30,
    "eviction_threshold": 0.3
  },
  "cold": {
    "backend": "turso",
    "retention_years": 10
  },
  "scoring": {
    "half_life_days": 30,
    "reinforcement_boost": 0.1
  },
  "tree": {
    "max_nodes": 50,
    "max_depth": 4,
    "max_size_bytes": 2048
  },
  "distillation": {
    "aggression": 0.7,
    "max_distilled_bytes": 100,
    "mode": "rule"
  }
}
```

---

## Integration with OpenClaw

### After Conversation

```python
import subprocess
import json

# 1. Distill
result = subprocess.run(
    ["python3", "skills/tiered-memory/scripts/memory_cli.py", "distill", "--text", conversation],
    capture_output=True, text=True
)
distilled = json.loads(result.stdout)

# 2. Store
subprocess.run([
    "python3", "skills/tiered-memory/scripts/memory_cli.py", "store",
    "--text", distilled["distilled"]["fact"],
    "--category", "conversations",
    "--importance", "0.7"
])

# 3. Critical sync
subprocess.run([
    "python3", "skills/tiered-memory/scripts/memory_cli.py", "sync-critical",
    "--db-url", os.getenv("TURSO_URL"),
    "--auth-token", os.getenv("TURSO_TOKEN")
])
```

### Before Responding

```python
# Retrieve relevant context
result = subprocess.run([
    "python3", "skills/tiered-memory/scripts/memory_cli.py", "retrieve",
    "--query", user_message,
    "--limit", "5",
    "--llm",
    "--llm-endpoint", "http://localhost:8080/complete"
], capture_output=True, text=True)

memories = json.loads(result.stdout)
context = "\n".join([f"- {m['text']}" for m in memories])
```

### Heartbeat Consolidation

```python
import schedule

# Hourly quick consolidation
schedule.every(2).hours.do(lambda: subprocess.run([
    "python3", "skills/tiered-memory/scripts/memory_cli.py", "consolidate"
]))

# Daily consolidation
schedule.every().day.at("00:00").do(lambda: subprocess.run([
    "python3", "skills/tiered-memory/scripts/memory_cli.py", "consolidate", "--mode", "daily"
]))
```

---

## LLM Integration

### Recommended Models

**For Distillation & Search:**
- Claude 3 Haiku (fast, cheap)
- GPT-4o-mini (balanced)
- Gemini 1.5 Flash (very fast)

**For Tree Rebuilding:**
- Claude 3.5 Sonnet (better reasoning)
- GPT-4o (strong planning)

### Example LLM Endpoint

```python
from flask import Flask, request, jsonify
import anthropic

app = Flask(__name__)
client = anthropic.Anthropic()

@app.route("/complete", methods=["POST"])
def complete():
    data = request.json
    prompt = data["prompt"]
    
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    
    return jsonify({"text": response.content[0].text})

if __name__ == "__main__":
    app.run(port=8080)
```

---

## Performance

**Context Size:**
- Hot: ~5KB (always)
- Tree: ~2KB (always)
- Retrieved: ~1-3KB per query
- **Total: ~8-15KB** (constant, regardless of agent age)

**Retrieval Speed:**
- Keyword: 10-20ms
- LLM: 300-600ms
- Cold: 50-100ms

**5-Year Scenario:**
- Hot: Still 5KB (living document)
- Warm: Last 30 days (~50KB)
- Cold: ~50MB in Turso
- Tree: Still 2KB (different nodes, same size)
- **Context: Same as day 1**

---

## Comparison

| System | Scaling | Accuracy | Cost | Explainable |
|--------|---------|----------|------|-------------|
| **Flat MEMORY.md** | ❌ Months | ⚠️ Degrades | ❌ Linear | ❌ No |
| **Vector RAG** | ✅ Years | ⚠️ Similarity≠relevance | ⚠️ Moderate | ❌ Opaque |
| **Tiered v2.0** | ✅ Decades | ✅ Reasoning-based | ✅ Fixed | ✅ Yes |

**Why tree > vectors:**
- **98%+ accuracy** vs. 70-80% (PageIndex benchmark)
- **Explainable** — "Projects → EvoClaw → BSC" vs. "cosine 0.73"
- **Multi-hop** — Natural navigation vs. poor
- **False positives** — Low vs. high

---

## Migration from v1.x

**Backward compatible** — Existing files work as-is.

**Steps:**
1. Update: `clawhub update tiered-memory`
2. Consolidate: `memory_cli.py consolidate`
3. Init cold (optional): `memory_cli.py cold --init --db-url ... --auth-token ...`

---

## File Structure

```
skills/tiered-memory/
├── README.md                      # This file
├── SKILL.md                       # Full documentation
├── config.json                    # Configuration (optional)
├── scripts/
│   ├── memory_cli.py             # Main CLI (rewritten v2.0)
│   ├── distiller.py              # Distillation engine (NEW)
│   └── tree_search.py            # LLM tree search (NEW)
└── memory/                        # Generated at runtime
    ├── default/
    │   ├── warm-memory.json
    │   ├── memory-tree.json
    │   ├── hot-memory-state.json
    │   └── metrics.json
    └── agent-2/
        └── ...
```

---

## Dependencies

**Zero external dependencies** — Python stdlib only (except `urllib` for Turso HTTP).

**Requirements:**
- Python 3.8+
- Turso account (optional, for cold storage)
- LLM endpoint (optional, for LLM-powered features)

---

## Contributing

Contributions welcome! This skill is part of the EvoClaw ecosystem.

**Development:**
```bash
# Run tests (coming soon)
python3 -m pytest tests/

# Lint
python3 -m pylint scripts/memory_cli.py
```

---

## License

MIT License — See [LICENSE](LICENSE)

---

## References

- **Design:** [EvoClaw TIERED-MEMORY.md](https://github.com/clawinfra/evoclaw/docs/TIERED-MEMORY.md)
- **Cloud Sync:** [EvoClaw CLOUD-SYNC.md](https://github.com/clawinfra/evoclaw/docs/CLOUD-SYNC.md)
- **Inspiration:** [PageIndex](https://github.com/VectifyAI/PageIndex) (tree-based retrieval)
- **ClawHub:** [skills.openclaw.org](https://skills.openclaw.org)

---

**v2.0.0** — *A mind that remembers everything is as useless as one that remembers nothing. The art is knowing what to keep.* 🧠🌲


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "tiered-memory",
  "displayName": "Tiered Memory",
  "latest": {
    "version": "2.2.0",
    "publishedAt": 1771038171121,
    "commit": "https://github.com/openclaw/skills/commit/cf0f5f1cc02a7f09d03e738c8aa3229a2d864594"
  },
  "history": [
    {
      "version": "2.1.0",
      "publishedAt": 1770970459153,
      "commit": "https://github.com/openclaw/skills/commit/9d33e32e3b60eb00ee90292c8211aab5b815c109"
    },
    {
      "version": "2.0.0",
      "publishedAt": 1770726090104,
      "commit": "https://github.com/openclaw/skills/commit/f98eac4a74108d46ef0a1c220a26fea841786209"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770605699333,
      "commit": "https://github.com/openclaw/skills/commit/4462187a5a47cee1d29a233553ba43e2d2946dc7"
    }
  ]
}
```

### config.json

```json
{
  "_comment": "Tiered Memory Configuration - customize for your agent",
  "agent_id": "default",
  "hot": {
    "max_bytes": 5120,
    "max_lessons": 20,
    "max_events": 10,
    "max_tasks": 10
  },
  "warm": {
    "max_kb": 50,
    "retention_days": 30,
    "eviction_threshold": 0.3
  },
  "cold": {
    "backend": "turso",
    "retention_years": 10
  },
  "scoring": {
    "half_life_days": 30,
    "reinforcement_boost": 0.1
  },
  "tree": {
    "max_nodes": 50,
    "max_depth": 4,
    "max_size_bytes": 4096
  },
  "distillation": {
    "aggression": 0.7,
    "max_distilled_bytes": 100,
    "mode": "rule"
  },
  "consolidation": {
    "warm_eviction": "hourly",
    "tree_prune": "daily",
    "tree_rebuild": "monthly"
  }
}
```

### scripts/distiller.py

```python
#!/usr/bin/env python3
"""
Distillation Engine for Tiered Memory

Three-stage compression:
  Raw conversation (500B) → Distilled fact (80B) → Core summary (20B)

Modes:
  - rule: Rule-based extraction (regex/heuristics, no LLM)
  - llm: LLM-powered extraction (requires LLM endpoint)

Usage:
  distiller.py --text "raw conversation" --mode rule
  distiller.py --text "raw conversation" --mode llm --llm-endpoint http://...
  distiller.py --file conversation.txt --mode rule --output distilled.json
"""

import argparse
import json
import re
import sys
from datetime import datetime

# ─── Rule-Based Distillation ───

def extract_people(text):
    """Extract people/entities mentioned (simple heuristics)."""
    people = set()
    
    # Patterns for names
    patterns = [
        r'\b([A-Z][a-z]+ [A-Z][a-z]+)\b',  # FirstName LastName
        r'\b([A-Z][a-z]+)(?:\'s| said| told| asked)\b',  # Name's, Name said
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, text)
        people.update(matches)
    
    # Filter common words
    stopwords = {'User', 'Agent', 'I', 'You', 'We', 'They', 'He', 'She', 'It', 'The', 'And'}
    people = {p for p in people if p not in stopwords and len(p) > 2}
    
    return sorted(list(people))


def extract_topics(text):
    """Extract topics/categories (keywords with frequency)."""
    # Remove common words
    stopwords = {
        'the', 'a', 'an', 'and', 'or', 'but', 'is', 'are', 'was', 'were',
        'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did',
        'will', 'would', 'could', 'should', 'may', 'might', 'can', 'must',
        'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her',
        'us', 'them', 'my', 'your', 'his', 'its', 'our', 'their', 'this',
        'that', 'these', 'those', 'what', 'which', 'who', 'when', 'where',
        'why', 'how', 'said', 'told', 'asked', 'like', 'just', 'know',
        'think', 'want', 'need', 'going', 'get', 'got', 'make', 'made'
    }
    
    # Tokenize and count
    words = re.findall(r'\b[a-z]{3,}\b', text.lower())
    freq = {}
    for word in words:
        if word not in stopwords:
            freq[word] = freq.get(word, 0) + 1
    
    # Top 5 by frequency
    sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    return [word for word, count in sorted_words[:5]]


def extract_emotion(text):
    """Detect emotional state changes (basic sentiment)."""
    # Simple emotion keywords
    emotions = {
        'happy': ['happy', 'excited', 'great', 'wonderful', 'love', 'glad', 'pleased', 'delighted'],
        'sad': ['sad', 'unhappy', 'disappointed', 'upset', 'miss', 'lonely', 'depressed'],
        'angry': ['angry', 'frustrated', 'annoyed', 'mad', 'furious', 'irritated'],
        'worried': ['worried', 'concerned', 'anxious', 'nervous', 'afraid', 'scared'],
        'relieved': ['relieved', 'better', 'recovered', 'calmer', 'phew'],
        'grateful': ['thanks', 'thank', 'grateful', 'appreciate', 'thankful'],
    }
    
    text_lower = text.lower()
    detected = []
    
    for emotion, keywords in emotions.items():
        if any(kw in text_lower for kw in keywords):
            detected.append(emotion)
    
    if not detected:
        return 'neutral'
    elif len(detected) == 1:
        return detected[0]
    else:
        # Detect transition (e.g., "worried → relieved")
        return f"{detected[0]} → {detected[-1]}"


def extract_actions(text):
    """Extract actions/verbs (what happened or needs to happen)."""
    # Action verbs pattern
    action_verbs = [
        'decided', 'created', 'built', 'deployed', 'fixed', 'solved', 'completed',
        'started', 'finished', 'implemented', 'designed', 'planned', 'scheduled',
        'contacted', 'called', 'emailed', 'messaged', 'sent', 'received',
        'bought', 'sold', 'ordered', 'delivered', 'shipped',
        'need', 'want', 'should', 'must', 'have to', 'going to',
        'will', 'plan to', 'intend to', 'hope to'
    ]
    
    text_lower = text.lower()
    actions = []
    
    for verb in action_verbs:
        if verb in text_lower:
            # Extract sentence containing the verb
            sentences = re.split(r'[.!?]', text)
            for sent in sentences:
                if verb in sent.lower():
                    # Clean and truncate
                    sent_clean = sent.strip()[:60]
                    if sent_clean and sent_clean not in actions:
                        actions.append(sent_clean)
                    break
    
    return actions[:3]  # Max 3 actions


def extract_outcome(text):
    """Determine outcome/resolution (positive/negative/pending)."""
    positive = ['success', 'worked', 'completed', 'done', 'finished', 'resolved', 'solved', 'great']
    negative = ['failed', 'broken', 'error', 'problem', 'issue', 'wrong', 'stuck']
    pending = ['working on', 'in progress', 'need to', 'will', 'plan to', 'waiting']
    
    text_lower = text.lower()
    
    has_pos = any(kw in text_lower for kw in positive)
    has_neg = any(kw in text_lower for kw in negative)
    has_pend = any(kw in text_lower for kw in pending)
    
    if has_pos and not has_neg:
        return 'positive'
    elif has_neg and not has_pos:
        return 'negative'
    elif has_pend:
        return 'pending'
    else:
        return 'ongoing'


def distill_rule_based(text, max_bytes=100):
    """
    Rule-based distillation: extract structured info from text.
    
    Returns:
        dict: {fact, emotion, people, topics, actions, outcome}
    """
    # Extract components
    people = extract_people(text)
    topics = extract_topics(text)
    emotion = extract_emotion(text)
    actions = extract_actions(text)
    outcome = extract_outcome(text)
    
    # Generate fact (core sentence)
    # Take first substantive sentence
    sentences = [s.strip() for s in re.split(r'[.!?]', text) if len(s.strip()) > 20]
    fact = sentences[0][:80] if sentences else text[:80]
    
    result = {
        'fact': fact,
        'emotion': emotion,
        'people': people,
        'topics': topics,
        'actions': actions,
        'outcome': outcome
    }
    
    # Ensure it fits within max_bytes
    result_json = json.dumps(result)
    if len(result_json) > max_bytes:
        # Truncate actions and topics
        result['actions'] = result['actions'][:2]
        result['topics'] = result['topics'][:3]
        result['people'] = result['people'][:3]
        result_json = json.dumps(result)
        
        if len(result_json) > max_bytes:
            # Further truncate fact
            result['fact'] = result['fact'][:50]
    
    return result


def generate_core_summary(distilled, max_bytes=30):
    """
    Stage 2 → 3: Generate one-line core summary from distilled fact.
    
    Args:
        distilled (dict): Output from distill_rule_based
        max_bytes (int): Max length for core summary
    
    Returns:
        str: One-line core summary
    """
    fact = distilled.get('fact', '')
    people = distilled.get('people', [])
    outcome = distilled.get('outcome', '')
    
    # Template: [People] fact [outcome]
    parts = []
    
    if people:
        parts.append(people[0])
    
    # Shorten fact
    fact_words = fact.split()[:8]
    parts.append(' '.join(fact_words))
    
    if outcome and outcome != 'ongoing':
        parts.append(f"({outcome})")
    
    summary = ' '.join(parts)
    
    # Truncate to max_bytes
    if len(summary) > max_bytes:
        summary = summary[:max_bytes-3] + '...'
    
    return summary


# ─── LLM-Based Distillation ───

def distill_llm(text, llm_endpoint, max_bytes=100):
    """
    LLM-powered distillation (requires external LLM endpoint).
    
    Args:
        text (str): Raw conversation text
        llm_endpoint (str): HTTP endpoint for LLM (POST JSON)
        max_bytes (int): Target size for distilled output
    
    Returns:
        dict: {fact, emotion, people, topics, actions, outcome}
    """
    import urllib.request
    
    prompt = f"""Extract structured information from this conversation:

Conversation:
{text[:1000]}

Output as JSON with these fields:
- fact: One-sentence summary (max 80 chars)
- emotion: Emotional state or change (e.g., "worried → relieved")
- people: List of people mentioned (names only)
- topics: List of main topics/keywords (max 5)
- actions: Actions taken or needed (max 3, brief)
- outcome: positive|negative|pending|ongoing

Keep total JSON under {max_bytes} bytes. Be concise."""

    payload = {
        'prompt': prompt,
        'max_tokens': 200,
        'temperature': 0.3
    }
    
    try:
        req = urllib.request.Request(
            llm_endpoint,
            data=json.dumps(payload).encode(),
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.load(resp)
            # Assuming response is {text: "...json..."}
            response_text = result.get('text', result.get('response', ''))
            
            # Parse JSON from response
            # Handle markdown code blocks
            if '```json' in response_text:
                response_text = response_text.split('```json')[1].split('```')[0]
            elif '```' in response_text:
                response_text = response_text.split('```')[1].split('```')[0]
            
            distilled = json.loads(response_text.strip())
            return distilled
    
    except Exception as e:
        print(f"LLM distillation failed: {e}", file=sys.stderr)
        print("Falling back to rule-based distillation", file=sys.stderr)
        return distill_rule_based(text, max_bytes)


# ─── CLI ───

def main():
    parser = argparse.ArgumentParser(
        description='Conversation distillation engine',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Rule-based distillation
  distiller.py --text "Had a great talk about the garden project..." --mode rule

  # LLM distillation
  distiller.py --text "..." --mode llm --llm-endpoint http://localhost:8080/complete

  # From file
  distiller.py --file conversation.txt --mode rule --output distilled.json

  # Generate core summary
  distiller.py --text "..." --mode rule --core-summary
        """
    )
    
    parser.add_argument('--text', help='Raw conversation text')
    parser.add_argument('--file', help='Read text from file')
    parser.add_argument('--mode', choices=['rule', 'llm'], default='rule',
                        help='Distillation mode (default: rule)')
    parser.add_argument('--llm-endpoint', help='LLM HTTP endpoint (required for --mode llm)')
    parser.add_argument('--max-bytes', type=int, default=100,
                        help='Max distilled size in bytes (default: 100)')
    parser.add_argument('--core-summary', action='store_true',
                        help='Also generate core summary (stage 2→3)')
    parser.add_argument('--output', help='Write output to file (JSON)')
    
    args = parser.parse_args()
    
    # Get input text
    if args.file:
        with open(args.file) as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        parser.error('--text or --file required')
    
    # Validate LLM mode
    if args.mode == 'llm' and not args.llm_endpoint:
        parser.error('--llm-endpoint required for --mode llm')
    
    # Distill
    if args.mode == 'rule':
        distilled = distill_rule_based(text, args.max_bytes)
    else:
        distilled = distill_llm(text, args.llm_endpoint, args.max_bytes)
    
    # Add metadata
    result = {
        'distilled': distilled,
        'mode': args.mode,
        'timestamp': datetime.now().isoformat(),
        'original_size': len(text),
        'distilled_size': len(json.dumps(distilled)),
        'compression_ratio': round(len(text) / len(json.dumps(distilled)), 1)
    }
    
    # Generate core summary if requested
    if args.core_summary:
        core = generate_core_summary(distilled, max_bytes=30)
        result['core_summary'] = core
        result['core_size'] = len(core)
    
    # Output
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Written to {args.output}")
    else:
        print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
```

### scripts/memory_cli.py

```python
#!/usr/bin/env python3
"""
Tiered Memory CLI v2.1.0 - EvoClaw Architecture Implementation

Three-tier memory system with LLM-powered search, distillation, and consolidation.
Enhanced with structured metadata extraction, validation, and URL preservation.

Tiers:
  Hot (5KB):  Core memory — identity, owner profile, active context, critical lessons
  Warm (50KB): Scored recent facts with decay — 30-day retention
  Cold (∞):    Turso archive — unlimited, queryable, 10-year retention

Features:
  - LLM-powered tree search and distillation
  - Structured metadata extraction (URLs, commands, paths)
  - Memory completeness validation
  - URL-aware distillation and search
  - Score-based tier placement (>=0.7 Hot, >=0.3 Warm, >=0.05 Cold, <0.05 Frozen)
  - Auto-pruning hot memory (max 20 lessons, 10 events, 10 tasks)
  - Multi-agent support (agent_id scoping)
  - Consolidation modes (quick/daily/monthly/full)
  - Metrics and observability

Usage:
  memory_cli.py store --text "..." --category "..." [--importance 0.7] [--agent-id default]
  memory_cli.py retrieve --query "..." [--llm] [--limit 5] [--agent-id default]
  memory_cli.py distill --text "conversation" [--llm] [--llm-endpoint http://...]
  memory_cli.py consolidate [--mode quick|daily|monthly|full] [--agent-id default]
  memory_cli.py validate [--file PATH] [--agent-id default]
  memory_cli.py extract-metadata --file PATH
  memory_cli.py search-url --url FRAGMENT [--limit 5] [--agent-id default]
  memory_cli.py sync-critical [--agent-id default]
  memory_cli.py metrics [--agent-id default]
  memory_cli.py hot --update key=value [--agent-id default]
  memory_cli.py tree [--show | --add PATH DESC | --remove PATH] [--agent-id default]
"""

import argparse
import json
import os
import sys
import time
import math
import hashlib
import re
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse

# ─── Structured Metadata Extraction ───

def extract_structured_metadata(text):
    """
    Extract structured metadata from text: URLs, commands, file paths.
    Returns dict with keys: urls, commands, paths
    """
    metadata = {
        'urls': [],
        'commands': [],
        'paths': []
    }
    
    # Extract URLs - look for http/https or domain patterns
    url_pattern = r'https?://[^\s<>"\')]+|www\.[^\s<>"\')]+|(?:^|\s)([a-z0-9-]+\.(com|org|ai|io|net|dev|app|studio|co)[^\s<>"\')]*)'
    matches = re.finditer(url_pattern, text, re.IGNORECASE | re.MULTILINE)
    for match in matches:
        url = match.group(0).strip()
        if match.lastindex and match.group(match.lastindex):
            # Domain without protocol captured by group
            url = match.group(1)
        # Clean up trailing punctuation
        url = url.rstrip('.,;:!?)')
        # Skip if it looks like a path (starts with /)
        if url.startswith('/'):
            continue
        # Validate URL
        try:
            parsed = urlparse(url if url.startswith('http') else f'https://{url}')
            if parsed.netloc:
                metadata['urls'].append(url if url.startswith('http') else url)
        except:
            pass
    
    # Extract shell commands (lines starting with $ or commands in backticks)
    command_patterns = [
        r'`([^`]+)`',  # Backtick commands
        r'^\$\s+(.+)$',  # Lines starting with $
        r'^(?:sudo\s+)?(?:cd|ls|mkdir|rm|mv|cp|wget|curl|git|docker|npm|pip|python|node|go|rust|cargo|ssh|scp)\s+(.+)$'  # Common commands
    ]
    for pattern in command_patterns:
        for match in re.finditer(pattern, text, re.MULTILINE):
            cmd = match.group(1 if match.lastindex else 0).strip()
            if len(cmd) > 3 and len(cmd) < 200:  # Reasonable command length
                metadata['commands'].append(cmd)
    
    # Extract file paths (Unix-style) - but not URL paths
    path_patterns = [
        r'(/[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)+)',  # Absolute paths
        r'(~?/[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)+)',  # Home-relative paths
        r'(\./[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)*)',  # Relative paths
    ]
    for pattern in path_patterns:
        for match in re.finditer(pattern, text):
            path = match.group(1)
            # Filter out URLs mistakenly matched as paths
            # Check for domain-like patterns (e.g., github.com, docs.comfy.org)
            if not any(x in path for x in ['http://', 'https://', '://']) and \
               not re.search(r'\.(com|org|ai|io|net|dev|app|studio|co)/', path) and \
               len(path) > 5:
                metadata['paths'].append(path)
    
    # Deduplicate
    metadata['urls'] = list(dict.fromkeys(metadata['urls']))[:10]  # Max 10 URLs
    metadata['commands'] = list(dict.fromkeys(metadata['commands']))[:5]  # Max 5 commands
    metadata['paths'] = list(dict.fromkeys(metadata['paths']))[:10]  # Max 10 paths
    
    return metadata


def validate_memory_completeness(daily_notes_path, warm_memory_path=None):
    """
    Validate that daily notes have complete actionable information.
    Returns list of warnings about missing details.
    """
    warnings = []
    
    if not os.path.exists(daily_notes_path):
        return [f"Daily notes file not found: {daily_notes_path}"]
    
    with open(daily_notes_path) as f:
        content = f.read()
    
    # Check for tools mentioned without URLs
    tool_keywords = ['z-image', 'LTX-2', 'ComfyUI', 'SadTalker', 'whisper', 'AnimateDiff', 'Stable Diffusion', 'FLUX']
    for tool in tool_keywords:
        if tool.lower() in content.lower():
            # Check if there's a URL nearby (within 500 chars)
            idx = content.lower().find(tool.lower())
            context = content[max(0, idx-250):idx+250]
            if not re.search(r'https?://|www\.', context, re.IGNORECASE):
                warnings.append(f"Tool '{tool}' mentioned without URL/documentation link")
    
    # Check for commands mentioned without examples
    command_keywords = ['download', 'install', 'configure', 'setup', 'deploy']
    for keyword in command_keywords:
        if keyword in content.lower():
            idx = content.lower().find(keyword)
            context = content[max(0, idx-100):idx+200]
            if not re.search(r'`[^`]+`|\$\s+\w+', context):
                warnings.append(f"Action '{keyword}' mentioned without command example")
    
    # Check for decisions without next steps
    decision_keywords = ['decided', 'chose', 'selected', 'will use']
    for keyword in decision_keywords:
        if keyword in content.lower():
            idx = content.lower().find(keyword)
            context = content[max(0, idx-50):idx+300]
            if not any(word in context.lower() for word in ['next', 'todo', 'action', 'download', 'install', 'configure', 'http']):
                section = content[max(0, idx-100):idx+50]
                warnings.append(f"Decision near '{section[-50:].strip()}...' may lack implementation details")
    
    return warnings

# ─── Configuration ───

def load_config():
    """Load configuration from config.json with sensible defaults."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(os.path.dirname(script_dir), 'config.json')
    
    defaults = {
        'agent_id': 'default',
        'hot': {'max_bytes': 5120, 'max_lessons': 20, 'max_events': 10, 'max_tasks': 10},
        'warm': {'max_kb': 50, 'retention_days': 30, 'eviction_threshold': 0.3},
        'cold': {'backend': 'turso', 'retention_years': 10},
        'scoring': {'half_life_days': 30, 'reinforcement_boost': 0.1},
        'tree': {'max_nodes': 50, 'max_depth': 4, 'max_size_bytes': 2048},
        'distillation': {'aggression': 0.7, 'max_distilled_bytes': 100, 'mode': 'rule'},
        'consolidation': {'warm_eviction': 'hourly', 'tree_prune': 'daily', 'tree_rebuild': 'monthly'}
    }
    
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                config = json.load(f)
                # Merge with defaults
                for key in defaults:
                    if key not in config:
                        config[key] = defaults[key]
                    elif isinstance(defaults[key], dict):
                        for subkey in defaults[key]:
                            if subkey not in config[key]:
                                config[key][subkey] = defaults[key][subkey]
                return config
        except Exception as e:
            print(f"Warning: Failed to load config.json: {e}", file=sys.stderr)
    
    return defaults

CONFIG = load_config()

# ─── Security & Robustness ───

import tempfile
import shutil

# Schema version for compatibility checking
SCHEMA_VERSION = "2.0"

def sanitize_agent_id(agent_id):
    """
    Sanitize agent_id to prevent path traversal attacks.
    Only allows alphanumeric, hyphens, underscores, and 'default'.
    """
    if agent_id == 'default':
        return agent_id
    
    # Remove any path separators and parent directory references
    agent_id = agent_id.replace('/', '').replace('\\', '').replace('..', '')
    
    # Only allow safe characters
    if not re.match(r'^[a-zA-Z0-9_-]+$', agent_id):
        raise ValueError(f"Invalid agent_id: {agent_id}. Only alphanumeric, hyphens, and underscores allowed.")
    
    return agent_id

def atomic_write_json(filepath, data, ensure_version=True):
    """
    Atomically write JSON file using temp file + rename pattern.
    Adds schema version if ensure_version=True and data is a dict.
    """
    # Only add version to dicts (not lists)
    if ensure_version and isinstance(data, dict) and '_schema_version' not in data:
        data = dict(data)  # Copy to avoid mutating original
        data['_schema_version'] = SCHEMA_VERSION
    
    # Write to temp file first
    dir_path = os.path.dirname(filepath)
    os.makedirs(dir_path, exist_ok=True)
    
    with tempfile.NamedTemporaryFile(mode='w', dir=dir_path, delete=False, suffix='.tmp') as tmp:
        json.dump(data, tmp, indent=2)
        tmp_path = tmp.name
    
    try:
        # Atomic rename (on POSIX systems)
        shutil.move(tmp_path, filepath)
    except Exception:
        # Cleanup on failure
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise

def load_json_with_version(filepath, expected_version=SCHEMA_VERSION):
    """
    Load JSON file and check schema version.
    Returns (data, is_compatible) tuple.
    """
    if not os.path.exists(filepath):
        return None, True
    
    with open(filepath) as f:
        data = json.load(f)
    
    # Check version if present
    file_version = data.get('_schema_version')
    if file_version and file_version != expected_version:
        print(f"Warning: File {filepath} has version {file_version}, expected {expected_version}", 
              file=sys.stderr)
        return data, False
    
    return data, True

# Turso connection pool (simple implementation)
_turso_pool = {'conn': None, 'last_used': 0, 'ttl': 300}  # 5min TTL

def get_turso_connection(db_url, auth_token):
    """
    Get Turso connection from pool or create new one.
    Reuses connection if less than TTL seconds old.
    """
    global _turso_pool
    
    now = time.time()
    if _turso_pool['conn'] and (now - _turso_pool['last_used']) < _turso_pool['ttl']:
        _turso_pool['last_used'] = now
        return _turso_pool['conn']
    
    # Create new connection
    try:
        import libsql_client
        conn = libsql_client.create_client_sync(url=db_url, auth_token=auth_token)
        _turso_pool['conn'] = conn
        _turso_pool['last_used'] = now
        return conn
    except ImportError:
        print("Error: libsql_client not installed. Run: pip install libsql-client", file=sys.stderr)
        sys.exit(1)

def turso_execute_with_retry(db_url, auth_token, query, params=None, max_retries=3):
    """
    Execute Turso query with exponential backoff retry.
    """
    for attempt in range(max_retries):
        try:
            conn = get_turso_connection(db_url, auth_token)
            if params:
                return conn.execute(query, params)
            else:
                return conn.execute(query)
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            # Exponential backoff: 1s, 2s, 4s
            wait_time = 2 ** attempt
            print(f"Turso query failed (attempt {attempt+1}/{max_retries}): {e}. Retrying in {wait_time}s...",
                  file=sys.stderr)
            time.sleep(wait_time)
            # Invalidate connection on error
            _turso_pool['conn'] = None

# Paths
WORKSPACE = os.environ.get("WORKSPACE", os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
MEMORY_DIR = os.path.join(WORKSPACE, "memory")

def get_agent_paths(agent_id='default'):
    """Get file paths for a specific agent."""
    agent_id = sanitize_agent_id(agent_id)  # Security: prevent path traversal
    agent_dir = os.path.join(MEMORY_DIR, agent_id) if agent_id != 'default' else MEMORY_DIR
    return {
        'warm_file': os.path.join(agent_dir, 'warm-memory.json'),
        'tree_file': os.path.join(agent_dir, 'memory-tree.json'),
        'hot_state_file': os.path.join(agent_dir, 'hot-memory-state.json'),
        'memory_md': os.path.join(WORKSPACE, f'MEMORY-{agent_id}.md' if agent_id != 'default' else 'MEMORY.md'),
        'metrics_file': os.path.join(agent_dir, 'metrics.json'),
        'agent_dir': agent_dir
    }

# ─── Scoring ───

def recency_decay(age_days, half_life=None):
    """Exponential decay: score halves every half_life days."""
    if half_life is None:
        half_life = CONFIG['scoring']['half_life_days']
    return math.exp(-age_days / half_life)

def reinforcement_factor(access_count, boost=None):
    """Reinforcement learning: accessed memories get boosted."""
    if boost is None:
        boost = CONFIG['scoring']['reinforcement_boost']
    return 1.0 + boost * access_count

def calculate_score(importance, created_at, access_count=0):
    """Calculate relevance score: importance × recency × reinforcement."""
    age_days = (time.time() - created_at) / 86400
    decay = recency_decay(age_days)
    reinf = reinforcement_factor(access_count)
    return importance * decay * reinf

def classify_tier(score):
    """Classify score into tier: hot/warm/cold/frozen."""
    if score >= 0.7:
        return 'hot'
    elif score >= 0.3:
        return 'warm'
    elif score >= 0.05:
        return 'cold'
    else:
        return 'frozen'

# ─── Tree Index ───

class MemoryTree:
    """Hierarchical memory index with constraints."""
    
    def __init__(self, tree_file):
        self.tree_file = tree_file
        self.nodes = {}
        self.max_nodes = CONFIG['tree']['max_nodes']
        self.max_depth = CONFIG['tree']['max_depth']
        self.max_size = CONFIG['tree']['max_size_bytes']
        self.load()
    
    def load(self):
        if os.path.exists(self.tree_file):
            with open(self.tree_file) as f:
                self.nodes = json.load(f)
        else:
            self.nodes = {
                'root': {'desc': 'Memory root', 'warm_count': 0, 'cold_count': 0, 
                        'last_access': 0, 'children': []}
            }
    
    def save(self):
        os.makedirs(os.path.dirname(self.tree_file), exist_ok=True)
        
        # Enforce size limit
        serialized = json.dumps(self.nodes)
        if len(serialized) > self.max_size:
            print(f"Warning: Tree size {len(serialized)} exceeds {self.max_size}, pruning...", 
                  file=sys.stderr)
            self._prune_to_fit()
        
        atomic_write_json(self.tree_file, self.nodes, ensure_version=True)
    
    def _prune_to_fit(self):
        """Remove least important nodes to fit size limit."""
        # Score nodes by: warm_count + cold_count + recency
        scored = []
        for path, node in self.nodes.items():
            if path == 'root':
                continue
            score = node.get('warm_count', 0) + node.get('cold_count', 0) * 0.1
            if node.get('last_access', 0) > 0:
                age_days = (time.time() - node['last_access']) / 86400
                score *= recency_decay(age_days, half_life=7)
            scored.append((path, score))
        
        scored.sort(key=lambda x: x[1])
        
        # Remove lowest scored until size fits
        while len(json.dumps(self.nodes)) > self.max_size and scored:
            path_to_remove, _ = scored.pop(0)
            self._remove_node_internal(path_to_remove)
    
    def add_node(self, path, desc):
        """Add a category node to the tree."""
        if len(self.nodes) >= self.max_nodes:
            return False
        
        depth = path.count('/') + 1
        if depth > self.max_depth:
            return False
        
        # Ensure parent exists
        if '/' in path:
            parent_path = path.rsplit('/', 1)[0]
            if parent_path not in self.nodes:
                parent_desc = parent_path.split('/')[-1].replace('_', ' ').title()
                self.add_node(parent_path, parent_desc)
        
        parent_path = path.rsplit('/', 1)[0] if '/' in path else 'root'
        
        if path not in self.nodes:
            self.nodes[path] = {
                'desc': desc[:100],  # Max 100 chars
                'warm_count': 0,
                'cold_count': 0,
                'last_access': 0,
                'children': []
            }
            if parent_path in self.nodes:
                if path not in self.nodes[parent_path].get('children', []):
                    self.nodes[parent_path].setdefault('children', []).append(path)
        
        self.save()
        return True
    
    def remove_node(self, path):
        """Remove a node if it has no data."""
        if path not in self.nodes or path == 'root':
            return False
        
        node = self.nodes[path]
        if node.get('warm_count', 0) > 0 or node.get('cold_count', 0) > 0:
            return False
        
        self._remove_node_internal(path)
        self.save()
        return True
    
    def _remove_node_internal(self, path):
        """Internal removal without save."""
        if path not in self.nodes:
            return
        
        # Remove from parent's children
        parent_path = path.rsplit('/', 1)[0] if '/' in path else 'root'
        if parent_path in self.nodes:
            children = self.nodes[parent_path].get('children', [])
            if path in children:
                children.remove(path)
        
        # Remove children recursively
        for child in list(self.nodes[path].get('children', [])):
            self._remove_node_internal(child)
        
        del self.nodes[path]
    
    def update_counts(self, path, warm_delta=0, cold_delta=0):
        """Update memory counts for a node."""
        if path in self.nodes:
            self.nodes[path]['warm_count'] = max(0, self.nodes[path].get('warm_count', 0) + warm_delta)
            self.nodes[path]['cold_count'] = max(0, self.nodes[path].get('cold_count', 0) + cold_delta)
            self.nodes[path]['last_access'] = time.time()
            self.save()
    
    def prune_dead_nodes(self, max_age_days=60):
        """Remove nodes with no activity in max_age_days."""
        cutoff = time.time() - (max_age_days * 86400)
        to_remove = []
        
        for path, node in self.nodes.items():
            # Skip root and metadata keys
            if path == 'root' or path.startswith('_'):
                continue
            # Skip non-dict entries (e.g., _schema_version)
            if not isinstance(node, dict):
                continue
            
            has_data = node.get('warm_count', 0) > 0 or node.get('cold_count', 0) > 0
            last_access = node.get('last_access', 0)
            is_old = last_access < cutoff
            
            if not has_data and (last_access == 0 or is_old):
                to_remove.append(path)
        
        for path in to_remove:
            self._remove_node_internal(path)
        
        if to_remove:
            self.save()
        
        return len(to_remove)
    
    def show(self):
        """Pretty-print the tree."""
        lines = ["Memory Tree Index", "=" * 50]
        
        def _show(path, indent=0):
            node = self.nodes.get(path, {})
            prefix = "  " * indent
            warm = node.get('warm_count', 0)
            cold = node.get('cold_count', 0)
            desc = node.get('desc', '')
            
            if path == 'root':
                lines.append(f"{prefix}📂 Root (warm:{warm}, cold:{cold})")
            else:
                lines.append(f"{prefix}📁 {path} — {desc}")
                lines.append(f"{prefix}   Memories: warm={warm}, cold={cold}")
            
            for child in sorted(node.get('children', [])):
                _show(child, indent + 1)
        
        _show('root')
        lines.append("")
        lines.append(f"Nodes: {len(self.nodes)}/{self.max_nodes}")
        lines.append(f"Size: {len(json.dumps(self.nodes))} / {self.max_size} bytes")
        return "\n".join(lines)

# ─── Hot Memory (Structured) ───

class HotMemory:
    """Structured core memory with auto-pruning."""
    
    def __init__(self, state_file):
        self.state_file = state_file
        self.max_bytes = CONFIG['hot']['max_bytes']
        self.max_lessons = CONFIG['hot']['max_lessons']
        self.max_events = CONFIG['hot']['max_events']
        self.max_tasks = CONFIG['hot']['max_tasks']
        self.state = {}
        self.load()
    
    def load(self):
        if os.path.exists(self.state_file):
            with open(self.state_file) as f:
                self.state = json.load(f)
        else:
            self.state = {
                'identity': {},
                'owner_profile': {},
                'active_context': {'projects': [], 'events': [], 'tasks': []},
                'critical_lessons': []
            }
    
    def save(self):
        os.makedirs(os.path.dirname(self.state_file), exist_ok=True)
        self._enforce_limits()
        atomic_write_json(self.state_file, self.state, ensure_version=True)
    
    def _enforce_limits(self):
        """Auto-prune to stay within limits."""
        # Prune lessons (keep highest importance)
        lessons = self.state.get('critical_lessons', [])
        if isinstance(lessons, list) and len(lessons) > 0:
            # If lessons are dicts with importance
            if isinstance(lessons[0], dict):
                lessons.sort(key=lambda x: x.get('importance', 0.5), reverse=True)
                self.state['critical_lessons'] = lessons[:self.max_lessons]
            else:
                # Plain strings, just truncate
                self.state['critical_lessons'] = lessons[-self.max_lessons:]
        
        # Prune events (keep most recent)
        context = self.state.get('active_context', {})
        if 'events' in context:
            context['events'] = context['events'][-self.max_events:]
        
        # Prune tasks (keep most recent)
        if 'tasks' in context:
            context['tasks'] = context['tasks'][-self.max_tasks:]
        
        # Enforce total size
        serialized = json.dumps(self.state)
        while len(serialized) > self.max_bytes and self.state.get('critical_lessons'):
            # Remove oldest lesson
            self.state['critical_lessons'].pop(0)
            serialized = json.dumps(self.state)
    
    def update(self, key, data):
        """Update a section of hot memory."""
        if key == 'identity':
            self.state.setdefault('identity', {}).update(data)
        elif key == 'owner_profile':
            self.state.setdefault('owner_profile', {}).update(data)
        elif key == 'lesson':
            lessons = self.state.setdefault('critical_lessons', [])
            lesson = {
                'text': data.get('text', ''),
                'category': data.get('category', 'general'),
                'importance': data.get('importance', 0.7),
                'timestamp': time.time()
            }
            lessons.append(lesson)
        elif key == 'event':
            events = self.state.setdefault('active_context', {}).setdefault('events', [])
            events.append({
                'text': data.get('text', ''),
                'timestamp': time.time()
            })
        elif key == 'task':
            tasks = self.state.setdefault('active_context', {}).setdefault('tasks', [])
            tasks.append({
                'text': data.get('text', ''),
                'status': data.get('status', 'pending'),
                'timestamp': time.time()
            })
        elif key == 'project':
            projects = self.state.setdefault('active_context', {}).setdefault('projects', [])
            name = data.get('name', '')
            # Update existing or add new
            existing = [p for p in projects if p.get('name') == name]
            if existing:
                existing[0].update(data)
            else:
                projects.append(data)
        
        self.save()
    
    def generate_memory_md(self):
        """Generate MEMORY.md from hot state."""
        lines = [
            "# MEMORY.md - Long-Term Context",
            "",
            "*Core memory - auto-generated from tiered memory system*",
            "",
            "---",
            ""
        ]
        
        # Identity
        identity = self.state.get('identity', {})
        if identity:
            lines.append("## 🤖 Agent Identity")
            lines.append("")
            for k, v in identity.items():
                lines.append(f"- **{k.replace('_', ' ').title()}:** {v}")
            lines.append("")
        
        # Owner Profile
        owner = self.state.get('owner_profile', {})
        if owner:
            lines.append("## 👤 Owner Profile")
            lines.append("")
            for k, v in owner.items():
                if isinstance(v, list):
                    lines.append(f"- **{k.replace('_', ' ').title()}:** {', '.join(str(x) for x in v)}")
                else:
                    lines.append(f"- **{k.replace('_', ' ').title()}:** {v}")
            lines.append("")
        
        # Active Context
        context = self.state.get('active_context', {})
        
        if context.get('projects'):
            lines.append("## 💼 Active Projects")
            lines.append("")
            for p in context['projects']:
                lines.append(f"### {p.get('name', 'Unnamed')}")
                if p.get('description'):
                    lines.append(p['description'])
                if p.get('status'):
                    lines.append(f"**Status:** {p['status']}")
                lines.append("")
        
        if context.get('tasks'):
            lines.append("## ✅ Pending Tasks")
            lines.append("")
            for task in context['tasks'][-10:]:
                status = task.get('status', 'pending')
                text = task.get('text', '')
                lines.append(f"- [{status.upper()}] {text}")
            lines.append("")
        
        if context.get('events'):
            lines.append("## 📅 Recent Events")
            lines.append("")
            for event in context['events'][-10:]:
                ts = event.get('timestamp', 0)
                date = datetime.fromtimestamp(ts).strftime('%b %d') if ts else ''
                text = event.get('text', '')
                lines.append(f"- [{date}] {text}")
            lines.append("")
        
        # Critical Lessons
        lessons = self.state.get('critical_lessons', [])
        if lessons:
            lines.append("## 🎯 Critical Lessons")
            lines.append("")
            for lesson in lessons[-20:]:
                if isinstance(lesson, dict):
                    text = lesson.get('text', '')
                    cat = lesson.get('category', '')
                    if cat:
                        lines.append(f"- **[{cat}]** {text}")
                    else:
                        lines.append(f"- {text}")
                else:
                    lines.append(f"- {lesson}")
            lines.append("")
        
        lines.append("---")
        lines.append(f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*")
        
        content = "\n".join(lines)
        
        # Final size check
        if len(content.encode()) > self.max_bytes:
            print(f"Warning: Generated MEMORY.md ({len(content.encode())} bytes) exceeds {self.max_bytes}", 
                  file=sys.stderr)
        
        return content

# ─── Warm Memory ───

class WarmMemory:
    """Scored recent facts with auto-eviction."""
    
    def __init__(self, warm_file):
        self.warm_file = warm_file
        self.facts = []
        self.max_kb = CONFIG['warm']['max_kb']
        self.max_bytes = self.max_kb * 1024
        self.retention_days = CONFIG['warm']['retention_days']
        self.threshold = CONFIG['warm']['eviction_threshold']
        self.load()
    
    def load(self):
        if os.path.exists(self.warm_file):
            with open(self.warm_file) as f:
                self.facts = json.load(f)
        else:
            self.facts = []
    
    def save(self):
        os.makedirs(os.path.dirname(self.warm_file), exist_ok=True)
        atomic_write_json(self.warm_file, self.facts, ensure_version=True)
    
    def add(self, text, category, importance=0.5, metadata=None):
        """
        Add a fact to warm memory with optional structured metadata.
        
        Args:
            text: Fact text
            category: Category path
            importance: 0.0-1.0
            metadata: Dict with optional keys: urls, commands, paths
        
        Returns:
            fact_id
        """
        fact_id = hashlib.md5(f"{text}{time.time()}".encode()).hexdigest()[:12]
        
        # Extract metadata if not provided
        if metadata is None:
            metadata = extract_structured_metadata(text)
        
        fact = {
            'id': fact_id,
            'text': text,
            'category': category,
            'importance': importance,
            'created_at': time.time(),
            'access_count': 0,
            'score': importance,
            'metadata': metadata  # NEW: structured metadata
        }
        self.facts.append(fact)
        self._recalculate_scores()
        self._enforce_limits()
        self.save()
        return fact_id
    
    def _recalculate_scores(self):
        """Recalculate all scores."""
        for fact in self.facts:
            # Ensure required fields exist
            if 'importance' not in fact:
                fact['importance'] = 0.5  # Default importance
            if 'created_at' not in fact and 'timestamp' in fact:
                fact['created_at'] = fact['timestamp']
            elif 'created_at' not in fact:
                fact['created_at'] = time.time()
            if 'access_count' not in fact:
                fact['access_count'] = 0
            
            fact['score'] = calculate_score(
                fact['importance'],
                fact['created_at'],
                fact.get('access_count', 0)
            )
            fact['tier'] = classify_tier(fact['score'])
    
    def _enforce_limits(self):
        """Evict lowest-scored facts if over size limit."""
        self._recalculate_scores()
        
        while self._size() > self.max_bytes and len(self.facts) > 1:
            self.facts.sort(key=lambda x: x['score'])
            self.facts.pop(0)
    
    def _size(self):
        return len(json.dumps(self.facts).encode())
    
    def evict_expired(self):
        """Remove expired facts. Returns evicted."""
        cutoff = time.time() - (self.retention_days * 86400)
        
        keep = []
        evicted = []
        
        self._recalculate_scores()
        
        for fact in self.facts:
            score = fact['score']
            age = time.time() - fact['created_at']
            
            # Evict if: old AND low score
            if fact['created_at'] < cutoff and score < self.threshold:
                evicted.append(fact)
            else:
                keep.append(fact)
        
        self.facts = keep
        self.save()
        return evicted
    
    def search(self, query, limit=5):
        """Search warm facts by keyword overlap."""
        query_words = set(query.lower().split())
        results = []
        
        self._recalculate_scores()
        
        for fact in self.facts:
            fact_words = set(fact['text'].lower().split())
            cat_words = set(re.split(r'[/_\-]', fact.get('category', '').lower()))
            all_words = fact_words | cat_words
            overlap = len(query_words & all_words)
            
            if overlap > 0:
                relevance = (overlap / max(len(query_words), 1)) * fact['score']
                fact['access_count'] += 1
                results.append({**fact, 'relevance': relevance, 'tier': 'warm'})
        
        results.sort(key=lambda x: x['relevance'], reverse=True)
        self.save()
        return results[:limit]
    
    def get_by_category(self, category, limit=10):
        """Get facts by category prefix."""
        self._recalculate_scores()
        matches = [f for f in self.facts if f.get('category', '').startswith(category)]
        matches.sort(key=lambda x: x['score'], reverse=True)
        return matches[:limit]
    
    def search_by_url(self, url_fragment, limit=5):
        """Search facts by URL fragment."""
        results = []
        for fact in self.facts:
            urls = fact.get('metadata', {}).get('urls', [])
            if any(url_fragment.lower() in url.lower() for url in urls):
                results.append(fact)
        results.sort(key=lambda x: x.get('score', 0), reverse=True)
        return results[:limit]
    
    def get_all_urls(self):
        """Extract all unique URLs from warm memory."""
        urls = set()
        for fact in self.facts:
            urls.update(fact.get('metadata', {}).get('urls', []))
        return sorted(urls)

# ─── Cold Memory (Turso) ───

def normalize_db_url(db_url):
    """Convert libsql:// to https:// for HTTP API."""
    if db_url.startswith('libsql://'):
        return db_url.replace('libsql://', 'https://', 1)
    return db_url

def cold_store(fact_id, text, category, importance, agent_id, db_url, auth_token):
    """Store a fact in cold storage."""
    import urllib.request
    
    db_url = normalize_db_url(db_url)
    
    payload = {
        'requests': [
            {
                'type': 'execute',
                'stmt': {
                    'sql': """INSERT INTO cold_memories 
                             (id, agent_id, text, category, importance, created_at, access_count)
                             VALUES (?, ?, ?, ?, ?, ?, 0)""",
                    'args': [
                        {'type': 'text', 'value': fact_id},
                        {'type': 'text', 'value': agent_id},
                        {'type': 'text', 'value': text},
                        {'type': 'text', 'value': category},
                        {'type': 'float', 'value': importance},
                        {'type': 'integer', 'value': str(int(time.time()))}
                    ]
                }
            },
            {'type': 'close'}
        ]
    }
    
    try:
        req = urllib.request.Request(
            f"{db_url}/v2/pipeline",
            data=json.dumps(payload).encode(),
            headers={
                'Authorization': f'Bearer {auth_token}',
                'Content-Type': 'application/json'
            }
        )
        
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except Exception as e:
        print(f"Cold store error: {e}", file=sys.stderr)
        return False

def cold_query(query, agent_id, limit, db_url, auth_token):
    """Query cold storage by keyword."""
    import urllib.request
    
    db_url = normalize_db_url(db_url)
    
    words = query.split()[:3]
    conditions = ' OR '.join([f"text LIKE '%{w}%'" for w in words])
    
    payload = {
        'requests': [
            {
                'type': 'execute',
                'stmt': {
                    'sql': f"""SELECT id, text, category, importance, created_at 
                              FROM cold_memories 
                              WHERE agent_id = ? AND ({conditions})
                              ORDER BY importance DESC, created_at DESC 
                              LIMIT ?""",
                    'args': [
                        {'type': 'text', 'value': agent_id},
                        {'type': 'integer', 'value': str(limit)}
                    ]
                }
            },
            {'type': 'close'}
        ]
    }
    
    try:
        req = urllib.request.Request(
            f"{db_url}/v2/pipeline",
            data=json.dumps(payload).encode(),
            headers={
                'Authorization': f'Bearer {auth_token}',
                'Content-Type': 'application/json'
            }
        )
        
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.load(resp)
            rows = data.get('results', [{}])[0].get('response', {}).get('result', {}).get('rows', [])
            results = []
            for row in rows:
                results.append({
                    'id': row[0]['value'],
                    'text': row[1]['value'],
                    'category': row[2]['value'],
                    'importance': float(row[3]['value']),
                    'created_at': int(row[4]['value']),
                    'tier': 'cold'
                })
            return results
    except Exception as e:
        print(f"Cold query error: {e}", file=sys.stderr)
        return []

def cold_sync_critical(agent_id, hot_state, tree_nodes, db_url, auth_token):
    """Critical sync: hot state + tree to cloud."""
    import urllib.request
    
    db_url = normalize_db_url(db_url)
    
    data = {
        'hot_state': hot_state,
        'tree_nodes': tree_nodes,
        'timestamp': time.time()
    }
    
    payload = {
        'requests': [
            {
                'type': 'execute',
                'stmt': {
                    'sql': """INSERT OR REPLACE INTO critical_state 
                             (agent_id, data, updated_at)
                             VALUES (?, ?, ?)""",
                    'args': [
                        {'type': 'text', 'value': agent_id},
                        {'type': 'text', 'value': json.dumps(data)},
                        {'type': 'integer', 'value': str(int(time.time()))}
                    ]
                }
            },
            {'type': 'close'}
        ]
    }
    
    try:
        req = urllib.request.Request(
            f"{db_url}/v2/pipeline",
            data=json.dumps(payload).encode(),
            headers={
                'Authorization': f'Bearer {auth_token}',
                'Content-Type': 'application/json'
            }
        )
        
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except Exception as e:
        print(f"Critical sync error: {e}", file=sys.stderr)
        return False

def cold_init_tables(db_url, auth_token):
    """Initialize Turso tables."""
    import urllib.request
    
    db_url = normalize_db_url(db_url)
    
    payload = {
        'requests': [
            {
                'type': 'execute',
                'stmt': {
                    'sql': """CREATE TABLE IF NOT EXISTS cold_memories (
                        id TEXT PRIMARY KEY,
                        agent_id TEXT NOT NULL,
                        text TEXT NOT NULL,
                        category TEXT NOT NULL,
                        importance REAL DEFAULT 0.5,
                        created_at INTEGER NOT NULL,
                        access_count INTEGER DEFAULT 0
                    )"""
                }
            },
            {
                'type': 'execute',
                'stmt': {'sql': "CREATE INDEX IF NOT EXISTS idx_cold_agent_category ON cold_memories(agent_id, category)"}
            },
            {
                'type': 'execute',
                'stmt': {'sql': "CREATE INDEX IF NOT EXISTS idx_cold_agent_created ON cold_memories(agent_id, created_at)"}
            },
            {
                'type': 'execute',
                'stmt': {
                    'sql': """CREATE TABLE IF NOT EXISTS critical_state (
                        agent_id TEXT PRIMARY KEY,
                        data TEXT NOT NULL,
                        updated_at INTEGER NOT NULL
                    )"""
                }
            },
            {'type': 'close'}
        ]
    }
    
    try:
        req = urllib.request.Request(
            f"{db_url}/v2/pipeline",
            data=json.dumps(payload).encode(),
            headers={
                'Authorization': f'Bearer {auth_token}',
                'Content-Type': 'application/json'
            }
        )
        
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except Exception as e:
        print(f"Table init error: {e}", file=sys.stderr)
        return False

# ─── Retrieval (Multi-tier with LLM) ───

def retrieve(query, agent_id='default', limit=5, use_llm=False, 
             llm_endpoint=None, db_url=None, auth_token=None):
    """
    Multi-tier retrieval: tree search → warm → cold.
    
    Args:
        query: Search query
        agent_id: Agent identifier
        limit: Max results
        use_llm: Use LLM-powered tree search
        llm_endpoint: HTTP endpoint for LLM
        db_url: Turso URL for cold storage
        auth_token: Turso auth token
    
    Returns:
        list: Retrieved memories with tier labels
    """
    paths = get_agent_paths(agent_id)
    tree = MemoryTree(paths['tree_file'])
    warm = WarmMemory(paths['warm_file'])
    
    results = []
    seen_ids = set()
    
    # 1. Tree search to find relevant categories
    if use_llm and llm_endpoint:
        # Use LLM tree search
        import subprocess
        script_dir = os.path.dirname(os.path.abspath(__file__))
        tree_search = os.path.join(script_dir, 'tree_search.py')
        
        try:
            cmd = [
                'python3', tree_search,
                '--query', query,
                '--tree-file', paths['tree_file'],
                '--mode', 'llm',
                '--llm-endpoint', llm_endpoint,
                '--top-k', str(3)
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
            if result.returncode == 0:
                tree_results = json.loads(result.stdout)
                relevant_paths = [r['path'] for r in tree_results.get('results', [])]
            else:
                # Fallback to keyword
                print("LLM tree search failed, using keyword", file=sys.stderr)
                relevant_paths = [r['path'] for r in tree.nodes.keys() if r != 'root'][:3]
        except Exception as e:
            print(f"Tree search error: {e}", file=sys.stderr)
            relevant_paths = []
    else:
        # Keyword-based tree search
        from tree_search import search_keyword
        tree_results = search_keyword(tree.nodes, query, top_k=3)
        relevant_paths = [r['path'] for r in tree_results]
    
    # 2. Search warm memory (targeted by categories)
    for path in relevant_paths:
        cat_facts = warm.get_by_category(path, limit=limit)
        for fact in cat_facts:
            if fact['id'] not in seen_ids:
                fact['tier'] = 'warm'
                results.append(fact)
                seen_ids.add(fact['id'])
    
    # General warm search
    warm_hits = warm.search(query, limit=limit)
    for fact in warm_hits:
        if fact['id'] not in seen_ids:
            results.append(fact)
            seen_ids.add(fact['id'])
    
    # 3. Cold search if needed
    if len(results) < limit and db_url and auth_token:
        cold_hits = cold_query(query, agent_id, limit - len(results), db_url, auth_token)
        for fact in cold_hits:
            if fact['id'] not in seen_ids:
                results.append(fact)
                seen_ids.add(fact['id'])
    
    # Sort by relevance/score
    results.sort(key=lambda x: x.get('relevance', x.get('score', x.get('importance', 0))), reverse=True)
    return results[:limit]

# ─── Consolidation ───

def _llm_distill_chunk(text, llm_endpoint, tree_categories, api_key=None):
    """
    Use LLM to extract structured facts from a chunk of daily notes.
    Enhanced to preserve URLs and technical details with metadata extraction.
    
    Supports two endpoint formats:
    - Simple: POST {prompt, max_tokens} → {text}
    - OpenAI-compatible: POST {model, messages} → {choices: [{message: {content}}]}
    
    Returns list of dicts: [{text, category, importance, metadata}, ...]
    Returns None on failure (signals caller to use rule-based fallback).
    """
    import urllib.request
    
    cats_str = ", ".join(tree_categories[:20]) if tree_categories else "general, technical, projects, lessons"
    
    # Extract URLs before LLM processing to ensure they're not lost
    extracted_metadata = extract_structured_metadata(text)
    urls_context = ""
    if extracted_metadata['urls']:
        urls_context = f"\n\nIMPORTANT URLs found (MUST include in relevant facts):\n" + "\n".join(f"- {url}" for url in extracted_metadata['urls'][:5])
    
    user_prompt = f"""You are a memory distillation system. Extract important facts from these daily notes.

For each fact, output a JSON object with:
- "text": concise one-line fact (max 150 chars) - INCLUDE URLs if relevant!
- "category": best matching category from [{cats_str}]
- "importance": float 0.0-1.0 
  * 0.9+ for critical: credentials, API keys, URLs for new tools
  * 0.7-0.8 for important: project decisions, completed work, URLs for docs
  * 0.5-0.6 for general: routine updates, meeting notes
- "metadata": object with:
  * "urls": array of relevant URLs (empty if none)
  * "commands": array of shell commands (empty if none)
  * "paths": array of file paths (empty if none)

CRITICAL RULES:
- ALWAYS preserve URLs, especially documentation links, API endpoints, and tool links
- Include commands/paths when they're part of implementation details
- Each fact must be ACTIONABLE (can be used later to complete a task)
- Skip narrative/commentary
- Deduplicate similar facts
{urls_context}

Daily Notes:
{text[:3000]}

Output JSON array (no other text):"""

    # Detect endpoint format: if it ends in /v1/... or contains "openai" or "anthropic", use OpenAI format
    use_openai_format = any(x in llm_endpoint for x in ['/v1/', 'openai', 'integrate.api', 'api.z.ai'])
    
    headers = {'Content-Type': 'application/json'}
    if api_key:
        headers['Authorization'] = f'Bearer {api_key}'
    
    if use_openai_format:
        # OpenAI-compatible chat completions
        payload = {
            'messages': [{'role': 'user', 'content': user_prompt}],
            'max_tokens': 1000,
            'temperature': 0.2
        }
        # If endpoint doesn't specify model, some APIs need it
        if 'model' not in llm_endpoint:
            payload['model'] = 'default'
    else:
        # Simple format
        payload = {
            'prompt': user_prompt,
            'max_tokens': 1000,
            'temperature': 0.2
        }
    
    try:
        req = urllib.request.Request(
            llm_endpoint,
            data=json.dumps(payload).encode(),
            headers=headers
        )
        
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.load(resp)
            
            # Extract response text from various formats
            response_text = ''
            if 'choices' in result and result['choices']:
                # OpenAI format
                choice = result['choices'][0]
                if isinstance(choice.get('message'), dict):
                    response_text = choice['message'].get('content', '')
                elif isinstance(choice.get('text'), str):
                    response_text = choice['text']
            elif 'text' in result:
                response_text = result['text']
            elif 'response' in result:
                response_text = result['response']
            
            if not response_text:
                print("LLM returned empty response", file=sys.stderr)
                return None
            
            # Parse JSON from response (handle markdown code blocks)
            if '```json' in response_text:
                response_text = response_text.split('```json')[1].split('```')[0]
            elif '```' in response_text:
                parts = response_text.split('```')
                if len(parts) >= 3:
                    response_text = parts[1]
            
            # Try to find JSON array in response
            response_text = response_text.strip()
            if not response_text.startswith('['):
                # Try to find the array
                idx = response_text.find('[')
                if idx >= 0:
                    response_text = response_text[idx:]
            
            facts = json.loads(response_text)
            if isinstance(facts, list):
                valid = []
                for f in facts:
                    if isinstance(f, dict) and 'text' in f and len(f['text']) >= 10:
                        # Ensure metadata is present, extract if LLM didn't provide it
                        if 'metadata' not in f or not f['metadata']:
                            f['metadata'] = extract_structured_metadata(f['text'])
                        
                        valid.append({
                            'text': f['text'][:150],
                            'category': f.get('category', 'general'),
                            'importance': max(0.0, min(1.0, float(f.get('importance', 0.6)))),
                            'metadata': f['metadata']
                        })
                return valid
            return []
    
    except Exception as e:
        print(f"LLM distillation failed: {e}", file=sys.stderr)
        return None  # Signal caller to use rule-based fallback


def _rule_based_extract(lines):
    """
    Rule-based fallback: extract facts from daily note lines using patterns.
    Used when LLM distillation is unavailable.
    Enhanced to include metadata extraction.
    
    Returns list of dicts: [{text, category, importance, metadata}, ...]
    """
    decision_re = re.compile(r'\b(decided|agreed|confirmed|fixed|blocked|resolved|deployed|installed|created|published|completed|migrated|downloaded)\b', re.IGNORECASE)
    
    results = []
    current_section = 'general'
    
    for line in lines:
        line = line.strip()
        
        # Track section headers for category context
        if line.startswith('## '):
            section_text = line.lstrip('#').strip().lower()
            if any(w in section_text for w in ['gpu', 'server', 'media', 'video', 'image', 'comfyui', 'ltx']):
                current_section = 'technical/gpu'
            elif any(w in section_text for w in ['evoclaw', 'coverage', 'ci', 'test']):
                current_section = 'projects/evoclaw'
            elif any(w in section_text for w in ['clawchain', 'substrate', 'blockchain']):
                current_section = 'projects/clawchain'
            elif any(w in section_text for w in ['memory', 'tiered', 'consolidat']):
                current_section = 'projects/evoclaw/memory'
            elif any(w in section_text for w in ['cron', 'monitor', 'alert']):
                current_section = 'technical/cron'
            elif any(w in section_text for w in ['twitter', 'social', 'moltbook']):
                current_section = 'social'
            else:
                current_section = 'general'
            continue
        
        fact_text = None
        importance = 0.5
        
        # Completed items
        if line.startswith('- [x]') or line.startswith('- [X]'):
            fact_text = line[5:].strip().lstrip('* ').rstrip()
            importance = 0.7
        # Bold markers (key facts)
        elif line.startswith('**') and '**' in line[2:] and len(line) > 10:
            fact_text = line.replace('**', '').strip().rstrip(':')
            if len(fact_text) < 15:
                continue
            importance = 0.7
        # Decision lines in bullet points
        elif line.startswith('- ') and decision_re.search(line) and len(line) > 30:
            fact_text = line[2:].strip()
            importance = 0.75
        
        if fact_text and len(fact_text) >= 15:
            # Extract metadata from the fact text
            metadata = extract_structured_metadata(fact_text)
            results.append({
                'text': fact_text, 
                'category': current_section, 
                'importance': importance,
                'metadata': metadata
            })
    
    return results


def ingest_daily_notes(days=2, agent_id='default', db_url=None, auth_token=None, dry_run=False, llm_endpoint=None):
    """
    Scan recent daily note files (memory/YYYY-MM-DD.md) and extract facts
    that aren't already in warm memory.
    
    Uses LLM-based distillation as primary method (--llm-endpoint).
    Falls back to rule-based extraction if LLM unavailable or fails.
    """
    paths = get_agent_paths(agent_id)
    warm = WarmMemory(paths['warm_file'])
    tree = MemoryTree(paths['tree_file'])
    
    # Get existing fact texts to avoid duplicates
    existing_texts = set()
    for fact in warm.facts:
        existing_texts.add(fact.get('text', '').lower().strip())
    
    # Get tree categories for LLM context
    tree_categories = [p for p in tree.nodes.keys() if p != 'root']
    
    # Find recent daily note files
    today = datetime.now()
    daily_files = []
    for i in range(days):
        day = today - timedelta(days=i)
        date_str = day.strftime('%Y-%m-%d')
        for f in sorted(os.listdir(MEMORY_DIR)):
            if f.startswith(date_str) and f.endswith('.md'):
                daily_files.append(os.path.join(MEMORY_DIR, f))
    
    daily_files = sorted(set(daily_files))
    
    results = {
        'files_scanned': len(daily_files),
        'mode': 'llm' if llm_endpoint else 'rule',
        'facts_found': 0,
        'facts_stored': 0,
        'facts_skipped': 0,
        'llm_fallbacks': 0,
        'facts': []
    }
    
    for fpath in daily_files:
        try:
            with open(fpath) as f:
                content = f.read()
                lines = content.splitlines()
        except Exception:
            continue
        
        # Try LLM distillation first, fall back to rule-based
        extracted = None
        if llm_endpoint:
            extracted = _llm_distill_chunk(content, llm_endpoint, tree_categories)
            if extracted is None:
                results['llm_fallbacks'] += 1
                extracted = _rule_based_extract(lines)
        else:
            extracted = _rule_based_extract(lines)
        
        for fact_data in extracted:
            fact_text = fact_data['text']
            category = fact_data['category']
            importance = fact_data['importance']
            metadata = fact_data.get('metadata', {})
            
            if len(fact_text) < 10:
                continue
            
            # Skip if duplicate
            if fact_text.lower().strip() in existing_texts:
                results['facts_skipped'] += 1
                continue
            
            results['facts_found'] += 1
            
            if dry_run:
                results['facts'].append({
                    'text': fact_text, 
                    'category': category, 
                    'importance': importance,
                    'metadata': metadata
                })
                continue
            
            # Store fact with metadata
            fact_id = warm.add(fact_text, category, importance, metadata=metadata)
            tree.add_node(category, category.split('/')[-1].replace('_', ' ').title())
            tree.update_counts(category, warm_delta=1)
            existing_texts.add(fact_text.lower().strip())
            results['facts_stored'] += 1
            results['facts'].append({
                'id': fact_id, 
                'text': fact_text, 
                'category': category, 
                'importance': importance,
                'metadata': metadata
            })
            
            # Also store to cold if configured
            if db_url and auth_token:
                cold_store(fact_id, fact_text, category, importance, agent_id, db_url, auth_token)
    
    return results


def consolidate(mode='quick', agent_id='default', db_url=None, auth_token=None, llm_endpoint=None):
    """
    Run consolidation based on mode.
    
    Modes:
        quick: Warm eviction + score recalc
        daily: quick + tree prune + ingest daily notes
        monthly: daily + tree rebuild + cold cleanup
        full: everything with full recalculation
    """
    paths = get_agent_paths(agent_id)
    tree = MemoryTree(paths['tree_file'])
    warm = WarmMemory(paths['warm_file'])
    hot = HotMemory(paths['hot_state_file'])
    
    stats = {
        'mode': mode,
        'agent_id': agent_id,
        'timestamp': datetime.now().isoformat()
    }
    
    # Daily/Monthly/Full: Ingest daily notes FIRST (before eviction)
    # This bridges daily markdown files → tiered memory
    if mode in ['daily', 'monthly', 'full']:
        try:
            ingest_stats = ingest_daily_notes(
                days=2,  # Last 2 days
                agent_id=agent_id,
                db_url=db_url,
                auth_token=auth_token,
                dry_run=False,
                llm_endpoint=llm_endpoint
            )
            stats['ingested_facts'] = ingest_stats.get('stored', 0)
            stats['ingest_skipped'] = ingest_stats.get('skipped', 0)
        except Exception as e:
            stats['ingest_error'] = str(e)
    
    # Quick: Warm eviction
    evicted = warm.evict_expired()
    stats['evicted_warm'] = len(evicted)
    
    # Archive to cold
    archived = 0
    if db_url and auth_token:
        for fact in evicted:
            if cold_store(
                fact['id'],
                fact['text'],
                fact.get('category', 'uncategorized'),
                fact.get('importance', 0.5),
                agent_id,
                db_url,
                auth_token
            ):
                archived += 1
                # Update tree cold count
                tree.update_counts(fact.get('category', 'uncategorized'), cold_delta=1)
    
    stats['archived_cold'] = archived
    
    # Daily: Tree prune
    if mode in ['daily', 'monthly', 'full']:
        pruned = tree.prune_dead_nodes(max_age_days=60)
        stats['pruned_nodes'] = pruned
    
    # Monthly: Tree rebuild (placeholder for LLM)
    if mode in ['monthly', 'full']:
        # TODO: LLM-powered tree rebuild
        # For now, just recalculate all counts
        for path in tree.nodes:
            if path == 'root':
                continue
            warm_facts = warm.get_by_category(path, limit=1000)
            tree.nodes[path]['warm_count'] = len(warm_facts)
        tree.save()
        stats['tree_rebuilt'] = True
    
    # Rebuild hot memory
    content = hot.generate_memory_md()
    with open(paths['memory_md'], 'w') as f:
        f.write(content)
    stats['hot_size_bytes'] = len(content.encode())
    
    # Update metrics
    update_metrics(agent_id, {
        'consolidation_count': 1,
        'last_consolidation': time.time(),
        'evictions_today': stats['evicted_warm']
    })
    
    return stats

# ─── Metrics ───

def load_metrics(agent_id='default'):
    """Load metrics for an agent."""
    paths = get_agent_paths(agent_id)
    if os.path.exists(paths['metrics_file']):
        with open(paths['metrics_file']) as f:
            return json.load(f)
    return {
        'retrieval_count': 0,
        'evictions_today': 0,
        'reinforcements_today': 0,
        'consolidation_count': 0,
        'last_consolidation': 0,
        'context_tokens_saved': 0
    }

def save_metrics(agent_id, metrics):
    """Save metrics for an agent."""
    paths = get_agent_paths(agent_id)
    os.makedirs(paths['agent_dir'], exist_ok=True)
    atomic_write_json(paths['metrics_file'], metrics, ensure_version=True)

def update_metrics(agent_id, updates):
    """Update specific metrics."""
    metrics = load_metrics(agent_id)
    for key, delta in updates.items():
        if key in metrics:
            if isinstance(metrics[key], (int, float)):
                metrics[key] += delta
            else:
                metrics[key] = delta
        else:
            metrics[key] = delta
    save_metrics(agent_id, metrics)

def get_metrics(agent_id='default'):
    """Get comprehensive metrics for an agent."""
    paths = get_agent_paths(agent_id)
    tree = MemoryTree(paths['tree_file'])
    warm = WarmMemory(paths['warm_file'])
    
    metrics = load_metrics(agent_id)
    
    # Calculate current stats
    tree_size = len(json.dumps(tree.nodes))
    warm_size = warm._size()
    
    if os.path.exists(paths['hot_state_file']):
        with open(paths['hot_state_file']) as f:
            hot_size = len(json.dumps(json.load(f)))
    else:
        hot_size = 0
    
    metrics.update({
        'tree_index_size_bytes': tree_size,
        'tree_node_count': len(tree.nodes),
        'hot_memory_size_bytes': hot_size,
        'warm_memory_count': len(warm.facts),
        'warm_memory_size_kb': round(warm_size / 1024, 1),
        'timestamp': datetime.now().isoformat()
    })
    
    return metrics

# ─── CLI ───

def main():
    parser = argparse.ArgumentParser(
        description='Tiered Memory CLI v2.0 - EvoClaw Architecture',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    sub = parser.add_subparsers(dest='command', required=True)
    
    # Common args
    def add_common_args(p):
        p.add_argument('--agent-id', default='default', help='Agent identifier')
        p.add_argument('--db-url', help='Turso database URL')
        p.add_argument('--auth-token', help='Turso auth token')
    
    # store
    p_store = sub.add_parser('store', help='Store a fact in memory')
    p_store.add_argument('--text', required=True)
    p_store.add_argument('--category', required=True)
    p_store.add_argument('--importance', type=float, default=0.5)
    p_store.add_argument('--url', action='append', help='Add URL to metadata (can be used multiple times)')
    p_store.add_argument('--cmd', action='append', dest='shell_command', help='Add shell command to metadata (can be used multiple times)')
    p_store.add_argument('--path', action='append', help='Add file path to metadata (can be used multiple times)')
    add_common_args(p_store)
    
    # retrieve
    p_ret = sub.add_parser('retrieve', help='Search across all tiers')
    p_ret.add_argument('--query', required=True)
    p_ret.add_argument('--limit', type=int, default=5)
    p_ret.add_argument('--llm', action='store_true', help='Use LLM-powered search')
    p_ret.add_argument('--llm-endpoint', help='LLM HTTP endpoint')
    add_common_args(p_ret)
    
    # distill
    p_dist = sub.add_parser('distill', help='Distill conversation to structured fact')
    p_dist.add_argument('--text', help='Raw conversation text')
    p_dist.add_argument('--file', help='Read from file')
    p_dist.add_argument('--llm', action='store_true', help='Use LLM distillation')
    p_dist.add_argument('--llm-endpoint', help='LLM HTTP endpoint')
    p_dist.add_argument('--core-summary', action='store_true', help='Generate core summary')
    
    # consolidate
    p_con = sub.add_parser('consolidate', help='Run consolidation')
    p_con.add_argument('--mode', choices=['quick', 'daily', 'monthly', 'full'], default='quick')
    p_con.add_argument('--llm-endpoint', help='LLM HTTP endpoint for distillation during ingest')
    add_common_args(p_con)
    
    # sync-critical
    p_sync = sub.add_parser('sync-critical', help='Sync hot+tree to cloud')
    add_common_args(p_sync)
    
    # metrics
    p_met = sub.add_parser('metrics', help='Show memory metrics')
    p_met.add_argument('--agent-id', default='default')
    
    # hot
    p_hot = sub.add_parser('hot', help='Manage hot memory')
    p_hot.add_argument('--update', nargs=2, metavar=('KEY', 'JSON'), help='Update hot state')
    p_hot.add_argument('--rebuild', action='store_true', help='Rebuild MEMORY.md')
    add_common_args(p_hot)
    
    # tree
    p_tree = sub.add_parser('tree', help='Manage tree index')
    p_tree.add_argument('--show', action='store_true')
    p_tree.add_argument('--add', nargs=2, metavar=('PATH', 'DESC'))
    p_tree.add_argument('--remove')
    p_tree.add_argument('--prune', action='store_true', help='Remove dead nodes')
    p_tree.add_argument('--agent-id', default='default')
    
    # cold
    p_cold = sub.add_parser('cold', help='Manage cold storage')
    p_cold.add_argument('--init', action='store_true', help='Initialize tables')
    p_cold.add_argument('--query')
    p_cold.add_argument('--limit', type=int, default=10)
    p_cold.add_argument('--agent-id', default='default')
    p_cold.add_argument('--db-url', required=True)
    p_cold.add_argument('--auth-token', required=True)
    
    # ingest-daily
    p_ingest = sub.add_parser('ingest-daily', help='Ingest facts from daily note files (LLM primary, rule-based fallback)')
    p_ingest.add_argument('--days', type=int, default=2, help='How many recent days to scan')
    p_ingest.add_argument('--dry-run', action='store_true', help='Show what would be ingested without storing')
    p_ingest.add_argument('--llm-endpoint', help='LLM HTTP endpoint for distillation (falls back to rule-based if not provided)')
    add_common_args(p_ingest)
    
    # validate
    p_validate = sub.add_parser('validate', help='Validate memory completeness')
    p_validate.add_argument('--file', help='Daily notes file to validate (optional, checks today if not specified)')
    p_validate.add_argument('--agent-id', default='default')
    
    # extract-metadata
    p_extract = sub.add_parser('extract-metadata', help='Extract structured metadata from file')
    p_extract.add_argument('--file', required=True, help='File to extract metadata from')
    
    # search-url
    p_search_url = sub.add_parser('search-url', help='Search facts by URL fragment')
    p_search_url.add_argument('--url', required=True, help='URL fragment to search for')
    p_search_url.add_argument('--limit', type=int, default=5, help='Max results')
    p_search_url.add_argument('--agent-id', default='default')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Commands
    if args.command == 'store':
        paths = get_agent_paths(args.agent_id)
        tree = MemoryTree(paths['tree_file'])
        warm = WarmMemory(paths['warm_file'])
        
        # Build metadata from args or extract from text
        metadata = None
        if (hasattr(args, 'url') and args.url) or \
           (hasattr(args, 'shell_command') and args.shell_command) or \
           (hasattr(args, 'path') and args.path):
            metadata = {
                'urls': getattr(args, 'url', None) or [],
                'commands': getattr(args, 'shell_command', None) or [],
                'paths': getattr(args, 'path', None) or []
            }
        
        # Add to warm with metadata
        fact_id = warm.add(args.text, args.category, args.importance, metadata=metadata)
        
        # Update tree
        tree.add_node(args.category, args.category.split('/')[-1].replace('_', ' ').title())
        tree.update_counts(args.category, warm_delta=1)
        
        # Archive to cold if configured
        cold_synced = False
        if args.db_url and args.auth_token:
            cold_synced = cold_store(
                fact_id, args.text, args.category, args.importance,
                args.agent_id, args.db_url, args.auth_token
            )
            if cold_synced:
                tree.update_counts(args.category, cold_delta=1)
        
        # Get the stored fact to show metadata
        stored_fact = next((f for f in warm.facts if f['id'] == fact_id), None)
        
        print(json.dumps({
            'id': fact_id,
            'category': args.category,
            'tier': classify_tier(args.importance),
            'metadata': stored_fact.get('metadata', {}) if stored_fact else {},
            'cold_synced': cold_synced
        }))
    
    elif args.command == 'retrieve':
        results = retrieve(
            args.query,
            agent_id=args.agent_id,
            limit=args.limit,
            use_llm=args.llm,
            llm_endpoint=args.llm_endpoint,
            db_url=args.db_url,
            auth_token=args.auth_token
        )
        
        update_metrics(args.agent_id, {'retrieval_count': 1})
        print(json.dumps(results, indent=2))
    
    elif args.command == 'distill':
        # Load distiller module
        script_dir = os.path.dirname(os.path.abspath(__file__))
        sys.path.insert(0, script_dir)
        import distiller
        
        if args.file:
            with open(args.file) as f:
                text = f.read()
        elif args.text:
            text = args.text
        else:
            parser.error('--text or --file required')
        
        if args.llm and args.llm_endpoint:
            result = distiller.distill_llm(text, args.llm_endpoint)
        else:
            result = distiller.distill_rule_based(text)
        
        output = {
            'distilled': result,
            'mode': 'llm' if args.llm else 'rule',
            'original_size': len(text),
            'distilled_size': len(json.dumps(result))
        }
        
        if args.core_summary:
            output['core_summary'] = distiller.generate_core_summary(result)
        
        print(json.dumps(output, indent=2))
    
    elif args.command == 'consolidate':
        stats = consolidate(
            mode=args.mode,
            agent_id=args.agent_id,
            db_url=args.db_url,
            auth_token=args.auth_token,
            llm_endpoint=getattr(args, 'llm_endpoint', None)
        )
        print(json.dumps(stats, indent=2))
    
    elif args.command == 'sync-critical':
        paths = get_agent_paths(args.agent_id)
        
        with open(paths['hot_state_file']) as f:
            hot_state = json.load(f)
        
        with open(paths['tree_file']) as f:
            tree_nodes = json.load(f)
        
        if args.db_url and args.auth_token:
            ok = cold_sync_critical(
                args.agent_id,
                hot_state,
                tree_nodes,
                args.db_url,
                args.auth_token
            )
            print(json.dumps({'synced': ok, 'timestamp': datetime.now().isoformat()}))
        else:
            print(json.dumps({'error': 'db-url and auth-token required'}))
    
    elif args.command == 'metrics':
        metrics = get_metrics(args.agent_id)
        print(json.dumps(metrics, indent=2))
    
    elif args.command == 'hot':
        paths = get_agent_paths(args.agent_id)
        hot = HotMemory(paths['hot_state_file'])
        
        if args.update:
            key, data_json = args.update
            data = json.loads(data_json)
            hot.update(key, data)
            
            # Sync to cloud if configured
            if args.db_url and args.auth_token:
                cold_sync_critical(
                    args.agent_id,
                    hot.state,
                    {},
                    args.db_url,
                    args.auth_token
                )
            
            print(json.dumps({'updated': key}))
        
        elif args.rebuild:
            content = hot.generate_memory_md()
            with open(paths['memory_md'], 'w') as f:
                f.write(content)
            print(json.dumps({
                'output': paths['memory_md'],
                'size_bytes': len(content.encode()),
                'max_bytes': hot.max_bytes
            }))
        
        else:
            print(json.dumps(hot.state, indent=2))
    
    elif args.command == 'tree':
        paths = get_agent_paths(args.agent_id)
        tree = MemoryTree(paths['tree_file'])
        
        if args.show:
            print(tree.show())
        elif args.add:
            ok = tree.add_node(args.add[0], args.add[1])
            print(json.dumps({'path': args.add[0], 'added': ok}))
        elif args.remove:
            ok = tree.remove_node(args.remove)
            print(json.dumps({'path': args.remove, 'removed': ok}))
        elif args.prune:
            pruned = tree.prune_dead_nodes()
            print(json.dumps({'pruned': pruned}))
        else:
            print(tree.show())
    
    elif args.command == 'cold':
        if args.init:
            ok = cold_init_tables(args.db_url, args.auth_token)
            print(json.dumps({'initialized': ok}))
        elif args.query:
            results = cold_query(args.query, args.agent_id, args.limit, args.db_url, args.auth_token)
            print(json.dumps(results, indent=2))
    
    elif args.command == 'ingest-daily':
        results = ingest_daily_notes(
            days=args.days,
            agent_id=args.agent_id,
            db_url=args.db_url if hasattr(args, 'db_url') else None,
            auth_token=args.auth_token if hasattr(args, 'auth_token') else None,
            dry_run=args.dry_run,
            llm_endpoint=args.llm_endpoint if hasattr(args, 'llm_endpoint') else None
        )
        print(json.dumps(results, indent=2))
    
    elif args.command == 'validate':
        # Determine file to validate
        if args.file:
            daily_path = args.file
        else:
            # Check today's daily notes
            today = datetime.now().strftime('%Y-%m-%d')
            daily_path = os.path.join(MEMORY_DIR, f'{today}.md')
        
        warnings = validate_memory_completeness(daily_path)
        
        if not warnings:
            print(json.dumps({
                'status': 'ok',
                'message': 'Memory validation passed - no issues found',
                'file': daily_path
            }))
            sys.exit(0)
        
        print(json.dumps({
            'status': 'warning',
            'warnings_count': len(warnings),
            'warnings': warnings,
            'file': daily_path,
            'suggestions': [
                'Add URLs for mentioned tools/services',
                'Include command examples for setup/installation steps',
                'Document next steps after decisions'
            ]
        }, indent=2))
        sys.exit(len(warnings))
    
    elif args.command == 'extract-metadata':
        if not os.path.exists(args.file):
            print(json.dumps({'error': f'File not found: {args.file}'}), file=sys.stderr)
            sys.exit(1)
        
        with open(args.file) as f:
            text = f.read()
        
        metadata = extract_structured_metadata(text)
        
        print(json.dumps({
            'file': args.file,
            'metadata': metadata,
            'summary': {
                'urls_count': len(metadata['urls']),
                'commands_count': len(metadata['commands']),
                'paths_count': len(metadata['paths'])
            }
        }, indent=2))
    
    elif args.command == 'search-url':
        paths = get_agent_paths(args.agent_id)
        warm = WarmMemory(paths['warm_file'])
        
        results = warm.search_by_url(args.url, limit=args.limit)
        
        print(json.dumps({
            'query': args.url,
            'results_count': len(results),
            'results': results
        }, indent=2))

if __name__ == '__main__':
    main()
```

### scripts/metrics_tracker.py

```python
#!/usr/bin/env python3
"""
Memory Metrics Tracker

Tracks memory system health over time by recording stats to JSONL
and generating health reports.

Usage:
  python3 metrics_tracker.py --record   # append to JSONL
  python3 metrics_tracker.py --report   # print text report
  python3 metrics_tracker.py --trend    # show 7-day trend
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
import subprocess

# Paths
WORKSPACE = os.environ.get("WORKSPACE", str(Path(__file__).parent.parent.parent.parent))
MEMORY_DIR = os.path.join(WORKSPACE, "memory")
METRICS_FILE = os.path.join(MEMORY_DIR, "memory-metrics.jsonl")
CLI_PATH = os.path.join(Path(__file__).parent, "memory_cli.py")


def get_memory_stats():
    """Get current memory stats from the CLI."""
    try:
        result = subprocess.run(
            [sys.executable, CLI_PATH, "stats"],
            capture_output=True,
            text=True,
            check=True
        )
        return json.loads(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error getting memory stats: {e}", file=sys.stderr)
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing stats JSON: {e}", file=sys.stderr)
        return None


def record_metrics():
    """Record current metrics to JSONL file."""
    stats = get_memory_stats()
    if not stats:
        return False
    
    # Extract key metrics
    timestamp = int(time.time())
    hot_bytes = stats.get("hot", {}).get("size_bytes", 0)
    warm_count = stats.get("warm", {}).get("count", 0)
    warm_bytes = stats.get("warm", {}).get("size_bytes", 0)
    tree_nodes = stats.get("tree", {}).get("nodes", 0)
    
    # Calculate cold count (not in current CLI output, default to 0)
    cold_count = 0
    
    # Build metrics entry
    entry = {
        "timestamp": timestamp,
        "hot_bytes": hot_bytes,
        "warm_count": warm_count,
        "warm_bytes": warm_bytes,
        "tree_nodes": tree_nodes,
        "evicted": 0,  # Not tracked yet
        "cold_count": cold_count
    }
    
    # Append to JSONL
    os.makedirs(MEMORY_DIR, exist_ok=True)
    with open(METRICS_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
    
    print(f"✓ Recorded metrics at {datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')}")
    return True


def format_bytes(bytes_val):
    """Format bytes as human-readable string."""
    if bytes_val < 1024:
        return f"{bytes_val}B"
    elif bytes_val < 1024 * 1024:
        return f"{bytes_val / 1024:.1f}KB"
    else:
        return f"{bytes_val / (1024 * 1024):.1f}MB"


def progress_bar(pct, width=10):
    """Generate a text progress bar."""
    filled = int(pct / 10)
    bar = "█" * filled + "░" * (width - filled)
    return bar


def print_report():
    """Print a text health report."""
    stats = get_memory_stats()
    if not stats:
        print("Failed to get memory stats", file=sys.stderr)
        return
    
    # Extract data
    hot = stats.get("hot", {})
    warm = stats.get("warm", {})
    tree = stats.get("tree", {})
    
    hot_bytes = hot.get("size_bytes", 0)
    hot_max = hot.get("max_bytes", 5120)
    hot_pct = (hot_bytes / hot_max * 100) if hot_max > 0 else 0
    
    warm_bytes = warm.get("size_bytes", 0)
    warm_max_kb = warm.get("max_kb", 50)
    warm_max_bytes = warm_max_kb * 1024
    warm_pct = (warm_bytes / warm_max_bytes * 100) if warm_max_bytes > 0 else 0
    warm_count = warm.get("count", 0)
    
    tree_nodes = tree.get("nodes", 0)
    tree_max = tree.get("max_nodes", 50)
    
    cold_count = 0  # Not tracked yet
    
    # Calculate score range from warm entries (simplified)
    score_range = "N/A"
    
    # Estimate last consolidation (1 hour ago - placeholder)
    last_consolidation = datetime.now() - timedelta(hours=1)
    time_ago = "1h ago"
    
    # Print report
    print(f"=== Memory Health Report ({datetime.now().strftime('%Y-%m-%d')}) ===")
    print()
    print(f"Hot:  {format_bytes(hot_bytes)} / {format_bytes(hot_max)} ({hot_pct:.0f}%)  {progress_bar(hot_pct)}")
    print(f"Warm: {format_bytes(warm_bytes)} / {warm_max_kb}KB  ({warm_pct:.0f}%)   {progress_bar(warm_pct)}")
    print(f"Tree: {tree_nodes}/{tree_max} nodes")
    print(f"Cold: {cold_count} entries")
    print()
    print(f"Warm entry count: {warm_count}")
    print(f"Score range: {score_range}")
    print(f"Last consolidation: {time_ago}")
    print()


def load_metrics_history(days=7):
    """Load metrics from the last N days."""
    if not os.path.exists(METRICS_FILE):
        return []
    
    cutoff = time.time() - (days * 86400)
    metrics = []
    
    with open(METRICS_FILE, "r") as f:
        for line in f:
            try:
                entry = json.loads(line.strip())
                if entry["timestamp"] >= cutoff:
                    metrics.append(entry)
            except (json.JSONDecodeError, KeyError):
                continue
    
    return metrics


def print_trend():
    """Show 7-day trend of memory usage."""
    metrics = load_metrics_history(7)
    
    if not metrics:
        print("No metrics data available for the last 7 days")
        return
    
    print(f"=== Memory Trend (last 7 days, {len(metrics)} samples) ===")
    print()
    
    # Group by day
    daily_stats = {}
    for entry in metrics:
        date = datetime.fromtimestamp(entry["timestamp"]).strftime("%Y-%m-%d")
        if date not in daily_stats:
            daily_stats[date] = []
        daily_stats[date].append(entry)
    
    # Print daily averages
    print(f"{'Date':<12} {'Hot':<10} {'Warm':<15} {'Tree':<10} {'Cold':<10}")
    print("-" * 60)
    
    for date in sorted(daily_stats.keys()):
        entries = daily_stats[date]
        avg_hot = sum(e["hot_bytes"] for e in entries) // len(entries)
        avg_warm = sum(e["warm_count"] for e in entries) // len(entries)
        avg_tree = sum(e["tree_nodes"] for e in entries) // len(entries)
        avg_cold = sum(e["cold_count"] for e in entries) // len(entries)
        
        hot_str = format_bytes(avg_hot)
        warm_str = f"{avg_warm} entries"
        tree_str = f"{avg_tree} nodes"
        cold_str = f"{avg_cold}"
        
        print(f"{date:<12} {hot_str:<10} {warm_str:<15} {tree_str:<10} {cold_str:<10}")
    
    print()
    
    # Show trends
    if len(metrics) >= 2:
        first = metrics[0]
        last = metrics[-1]
        
        hot_delta = last["hot_bytes"] - first["hot_bytes"]
        warm_delta = last["warm_count"] - first["warm_count"]
        tree_delta = last["tree_nodes"] - first["tree_nodes"]
        
        print("Trends:")
        print(f"  Hot:  {'+' if hot_delta >= 0 else ''}{format_bytes(hot_delta)}")
        print(f"  Warm: {'+' if warm_delta >= 0 else ''}{warm_delta} entries")
        print(f"  Tree: {'+' if tree_delta >= 0 else ''}{tree_delta} nodes")
        print()


def main():
    parser = argparse.ArgumentParser(description="Memory system metrics tracker")
    parser.add_argument("--record", action="store_true", help="Append current metrics to JSONL")
    parser.add_argument("--report", action="store_true", help="Print text health report")
    parser.add_argument("--trend", action="store_true", help="Show 7-day trend")
    
    args = parser.parse_args()
    
    if args.record:
        success = record_metrics()
        sys.exit(0 if success else 1)
    elif args.report:
        print_report()
    elif args.trend:
        print_trend()
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/tree_search.py

```python
#!/usr/bin/env python3
"""
LLM-Powered Tree Search for Tiered Memory

Reasons through the memory tree index to find relevant categories,
instead of simple keyword matching.

Modes:
  - keyword: Simple keyword overlap (fast, no LLM)
  - llm: LLM reasons about relevance (accurate, requires LLM)

Usage:
  tree_search.py --query "..." --tree-file path --mode keyword
  tree_search.py --query "..." --tree-file path --mode llm --llm-prompt-file prompt.txt
  tree_search.py --query "..." --tree-file path --mode llm --llm-endpoint http://...
"""

import argparse
import json
import re
import sys

# ─── Keyword Search (Fast, No LLM) ───

def search_keyword(tree, query, top_k=5):
    """
    Keyword-based search: find nodes by term overlap.
    
    Args:
        tree (dict): Memory tree index {path: {desc, warm_count, cold_count, ...}}
        query (str): Search query
        top_k (int): Max results to return
    
    Returns:
        list: [{path, relevance, reason}] sorted by relevance
    """
    query_words = set(query.lower().split())
    results = []
    
    for path, node in tree.items():
        if path == 'root':
            continue
        
        # Handle both dict nodes (warm memory) and string nodes (cold memory)
        if isinstance(node, dict):
            desc = node.get('desc', '')
        elif isinstance(node, str):
            desc = node
        else:
            continue
        
        # Extract words from path and description
        path_words = set(re.split(r'[/_\-\s]', path.lower()))
        desc_words = set(desc.lower().split())
        all_words = path_words | desc_words
        
        # Calculate overlap
        overlap = len(query_words & all_words)
        
        if overlap > 0:
            # Base score from overlap
            score = overlap / max(len(query_words), 1)
            
            # Boost by importance indicators
            warm_count = node.get('warm_count', 0)
            cold_count = node.get('cold_count', 0)
            
            # Nodes with more memories are more important
            importance_boost = min(1.0 + (warm_count * 0.1) + (cold_count * 0.01), 2.0)
            score *= importance_boost
            
            # Boost by recency (last_access)
            import time
            last_access = node.get('last_access', 0)
            if last_access > 0:
                age_days = (time.time() - last_access) / 86400
                recency_boost = 1.0 + (0.5 if age_days < 7 else 0.2 if age_days < 30 else 0)
                score *= recency_boost
            
            reason = f"Keywords: {', '.join(query_words & all_words)}"
            
            results.append({
                'path': path,
                'relevance': round(score, 3),
                'reason': reason,
                'warm_count': warm_count,
                'cold_count': cold_count
            })
    
    results.sort(key=lambda x: x['relevance'], reverse=True)
    return results[:top_k]


# ─── LLM Search (Accurate, Needs LLM) ───

def build_llm_prompt(tree, query):
    """
    Build prompt for LLM to reason about tree relevance.
    
    Returns:
        str: Prompt text ready to send to LLM
    """
    # Simplify tree for context efficiency
    tree_simple = []
    for path, node in tree.items():
        if path == 'root':
            continue
        tree_simple.append({
            'path': path,
            'desc': node.get('desc', ''),
            'warm': node.get('warm_count', 0),
            'cold': node.get('cold_count', 0)
        })
    
    # Sort by importance (warm + cold count)
    tree_simple.sort(key=lambda x: x['warm'] + x['cold'], reverse=True)
    
    # Build compact representation
    tree_lines = []
    for item in tree_simple[:50]:  # Max 50 nodes to keep prompt small
        tree_lines.append(
            f"  {item['path']} — {item['desc']} (warm:{item['warm']}, cold:{item['cold']})"
        )
    
    tree_text = '\n'.join(tree_lines)
    
    prompt = f"""You are a memory retrieval system. Given a memory tree index and a user query, identify which categories are relevant.

Memory Tree Index:
{tree_text}

User Query: {query}

Task: Which category paths are relevant to this query? Consider:
- Direct topic match (query mentions the category)
- Semantic relevance (query is about something the category covers)
- Multi-hop connections (query needs info from multiple categories)

Output Format (JSON array):
[
  {{"path": "category/path", "relevance": 0.9, "reason": "why relevant"}},
  {{"path": "another/path", "relevance": 0.6, "reason": "secondary relevance"}}
]

Rules:
- relevance: 0.0-1.0 (1.0 = perfect match, 0.5 = somewhat related)
- Return 1-5 categories, sorted by relevance
- If nothing is relevant, return empty array []
- Only return paths that exist in the tree above

Output (JSON only, no explanation):"""

    return prompt


def search_llm(tree, query, llm_endpoint=None, prompt_file=None, top_k=5):
    """
    LLM-powered search: LLM reasons about relevance.
    
    Args:
        tree (dict): Memory tree index
        query (str): Search query
        llm_endpoint (str): HTTP endpoint for LLM completion
        prompt_file (str): Write prompt to file instead of calling LLM
        top_k (int): Max results
    
    Returns:
        list: [{path, relevance, reason}]
    """
    import urllib.request
    
    prompt = build_llm_prompt(tree, query)
    
    # If prompt_file, just write and exit (for piping to LLM externally)
    if prompt_file:
        with open(prompt_file, 'w') as f:
            f.write(prompt)
        print(f"Prompt written to {prompt_file}", file=sys.stderr)
        print("Run with your LLM, then parse the JSON output", file=sys.stderr)
        sys.exit(0)
    
    # Call LLM endpoint
    if not llm_endpoint:
        print("Error: --llm-endpoint required for LLM mode (or use --llm-prompt-file)", file=sys.stderr)
        print("Falling back to keyword search", file=sys.stderr)
        return search_keyword(tree, query, top_k)
    
    payload = {
        'prompt': prompt,
        'max_tokens': 500,
        'temperature': 0.3,
        'stop': ['\n\n']
    }
    
    try:
        req = urllib.request.Request(
            llm_endpoint,
            data=json.dumps(payload).encode(),
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.load(resp)
            response_text = result.get('text', result.get('response', result.get('content', '')))
            
            # Parse JSON from response
            # Handle markdown code blocks
            if '```json' in response_text:
                response_text = response_text.split('```json')[1].split('```')[0]
            elif '```' in response_text:
                response_text = response_text.split('```')[1].split('```')[0]
            
            # Extract JSON array
            response_text = response_text.strip()
            if not response_text.startswith('['):
                # Find first [ and last ]
                start = response_text.find('[')
                end = response_text.rfind(']')
                if start >= 0 and end > start:
                    response_text = response_text[start:end+1]
            
            results = json.loads(response_text)
            
            # Validate results
            validated = []
            for item in results:
                if item.get('path') in tree:
                    validated.append(item)
            
            return validated[:top_k]
    
    except Exception as e:
        print(f"LLM search failed: {e}", file=sys.stderr)
        print("Falling back to keyword search", file=sys.stderr)
        return search_keyword(tree, query, top_k)


# ─── CLI ───

def main():
    parser = argparse.ArgumentParser(
        description='Tree-based memory search with LLM reasoning',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Keyword search (fast, no LLM)
  tree_search.py --query "garden project" --tree-file memory-tree.json --mode keyword

  # LLM search (accurate)
  tree_search.py --query "what did we decide about the hackathon?" \\
    --tree-file memory-tree.json --mode llm --llm-endpoint http://localhost:8080/complete

  # Generate prompt for external LLM
  tree_search.py --query "BSC integration" --tree-file memory-tree.json \\
    --mode llm --llm-prompt-file prompt.txt
  # Then: cat prompt.txt | llm-cli | jq .
        """
    )
    
    parser.add_argument('--query', required=True, help='Search query')
    parser.add_argument('--tree-file', required=True, help='Path to memory-tree.json')
    parser.add_argument('--mode', choices=['keyword', 'llm'], default='keyword',
                        help='Search mode (default: keyword)')
    parser.add_argument('--llm-endpoint', help='LLM HTTP endpoint (for --mode llm)')
    parser.add_argument('--llm-prompt-file', help='Write LLM prompt to file instead of calling')
    parser.add_argument('--top-k', type=int, default=5, help='Max results (default: 5)')
    parser.add_argument('--output', help='Write results to file')
    
    args = parser.parse_args()
    
    # Load tree
    try:
        with open(args.tree_file) as f:
            tree = json.load(f)
    except Exception as e:
        print(f"Error loading tree: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Search
    if args.mode == 'keyword':
        results = search_keyword(tree, args.query, args.top_k)
    else:
        results = search_llm(tree, args.query, args.llm_endpoint, args.llm_prompt_file, args.top_k)
    
    # Output
    output = {
        'query': args.query,
        'mode': args.mode,
        'results': results,
        'count': len(results)
    }
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(output, f, indent=2)
        print(f"Written to {args.output}", file=sys.stderr)
    else:
        print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
```

### skill.toml

```toml
[skill]
name = "tiered-memory"
version = "2.2.0"
description = "EvoClaw Tiered Memory Architecture v2.2.0 - LLM-powered three-tier memory system with automatic daily note ingestion, structured metadata extraction, URL preservation, validation, and cloud-first sync."
author = "Alex Chen"
license = "MIT"
repository = "https://github.com/clawinfra/evoclaw"

[skill.requirements]
# No external dependencies - uses Python stdlib + urllib

[skill.tags]
tags = ["memory", "evoclaw", "llm", "distillation", "metadata", "validation"]
```

