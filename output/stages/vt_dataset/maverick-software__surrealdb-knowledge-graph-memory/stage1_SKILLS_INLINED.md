# SurrealDB Knowledge Graph Memory v2.2

A comprehensive knowledge graph memory system with semantic search, episodic memory, working memory, automatic context injection, and **per-agent isolation** — enabling every agent to become a continuously self-improving AI.

## Description

Use this skill for:
- **Semantic Memory** — Store and retrieve facts with confidence-weighted vector search
- **Episodic Memory** — Record task histories and learn from past experiences
- **Working Memory** — Track active task state with crash recovery
- **Auto-Injection** — Automatically inject relevant context into agent prompts
- **Outcome Calibration** — Facts gain/lose confidence based on task outcomes
- **Self-Improvement** — Scheduled extraction and relation discovery make every agent smarter over time

**Triggers:** "remember this", "store fact", "what do you know about", "memory search", "find similar tasks", "learn from history"

> **Security:** This skill reads workspace memory files and sends their content to OpenAI for extraction. It registers two background cron jobs and (optionally) patches OpenClaw source files. All behaviors are opt-in or documented. See [SECURITY.md](SECURITY.md) for the full breakdown before enabling.
>
> **Required:** `OPENAI_API_KEY`, `surreal` binary, `python3` ≥3.10

---

## 🔄 Self-Improving Agent Loop

This is the core concept: **every agent equipped with this skill improves itself automatically**, with no manual intervention required. Two scheduled cron jobs — knowledge extraction and relationship correlation — run on a fixed schedule and continuously grow the knowledge graph. Combined with auto-injection, the agent gets progressively smarter with each conversation.

### The Cycle

```
[Agent Conversation]
       ↓  stores important facts via knowledge_store_sync
[Memory Files]  ← agent writes to MEMORY.md / daily memory/*.md files
       ↓  every 6 hours — extraction cron fires
[Entity + Fact Extraction]  ← LLM reads files, extracts structured facts + entities
       ↓  facts stored with embeddings + agent_id tag
[Knowledge Graph]  ← SurrealDB: facts, entities, mentions
       ↓  daily at 3 AM — relation discovery cron fires
[Relationship Correlation]  ← AI finds semantic links between facts
       ↓  relates_to edges created between connected facts
[Richer Knowledge Graph]  ← facts are no longer isolated; they form a web
       ↓  on every new message — auto-injection reads the graph
[Context Window]  ← relevant facts + relations + episodes injected automatically
       ↓
[Better Responses]  ← agent uses accumulated knowledge to respond more accurately
       ↑  new insights written back to memory files → cycle repeats
```

### What Each Scheduled Job Does

#### Job 1 — Knowledge Extraction (every 6 hours)
**Script:** `scripts/extract-knowledge.py extract`

- Reads `MEMORY.md` and all `memory/YYYY-MM-DD.md` files in the workspace
- Uses an LLM (GPT-4) to extract structured facts, entities, and key concepts
- Hashes file content to skip unchanged files — only processes diffs
- Stores each fact with:
  - A vector embedding (OpenAI `text-embedding-3-small`) for semantic search
  - A `confidence` score (defaults to 0.9)
  - An `agent_id` tag so facts stay isolated to the right agent
  - `source` metadata pointing back to the originating file
- Result: raw conversational knowledge becomes searchable, structured memory

#### Job 2 — Relationship Correlation (daily at 3 AM)
**Script:** `scripts/extract-knowledge.py discover-relations`

- Queries the graph for facts that have no relationships yet ("isolated facts")
- Batches them and asks an LLM to identify semantic connections between them
- Creates `relates_to` edges in SurrealDB linking related facts
- Result: isolated facts become a **connected knowledge web** — the agent can now traverse relationships, not just keyword-match
- Over time, the graph evolves from a flat list into a rich semantic network

### Why This Makes Agents Self-Improving

When auto-injection is enabled, every new conversation starts with the most relevant slice of the accumulated knowledge graph. As the agent:
1. Has conversations → writes insights to memory files
2. Extraction job fires → converts those insights into structured facts
3. Relation job fires → connects those facts to existing knowledge
4. Next conversation → auto-injection pulls in richer, more connected context

...the agent effectively gets smarter with every cycle. It learns from its own outputs, grounds future responses in its accumulated history, and avoids repeating mistakes (via episodic memory and outcome calibration).

### OpenClaw Cron Jobs (as configured)

These jobs are registered in OpenClaw and run automatically:

| Job Name | Cron ID | Schedule | What it runs |
|----------|---------|----------|--------------|
| Memory Knowledge Extraction | `b9936b69-c652-4683-9eae-876cd02128c7` | Every 6 hours (`0 */6 * * *`) | `python3 scripts/extract-knowledge.py extract` |
| Memory Relation Discovery | `2a3dd973-5d4d-46cf-848d-0cf31ab53fa1` | Daily at 3 AM (`0 3 * * *`) | `python3 scripts/extract-knowledge.py discover-relations` |

Both jobs use `sessionTarget: "main"` and deliver via `systemEvent`, so the main agent session receives the command and executes it inline.

To check job status at any time:
```bash
# Via OpenClaw cron list (in Koda's chat)
# Or via CLI:
openclaw cron list
```

### Adding Cron Jobs for a New Agent

When spawning a new agent that should self-improve, register its own extraction job:

```bash
# OpenClaw cron add (via Koda) — example for a 'scout-monitor' agent
# Schedule: every 6h, extract facts tagged to scout-monitor
python3 scripts/extract-knowledge.py extract --agent-id scout-monitor
```

The `--agent-id` flag ensures extracted facts are isolated to that agent's pool and don't pollute the main agent's knowledge. Each agent self-improves independently while still reading shared `scope='global'` facts.

---

## Features (v2.2)

| Feature | Description |
|---------|-------------|
| **Semantic Facts** | Vector-indexed facts with confidence scoring |
| **Episodic Memory** | Task histories with decisions, problems, solutions, learnings |
| **Working Memory** | YAML-based task state that survives crashes |
| **Outcome Calibration** | Facts used in successful tasks gain confidence |
| **Auto-Injection** | Relevant facts/episodes injected into prompts automatically |
| **Entity Extraction** | Automatic entity linking and relationship discovery |
| **Confidence Decay** | Stale facts naturally decay over time |
| **Agent Isolation** | Each agent has its own scoped memory pool; `scope='global'` facts are shared across all agents |
| **Self-Improving Loop** | Scheduled extraction + relation discovery automatically grow the graph |

---

## Agent Isolation (v2.2)

Each agent in OpenClaw has its own scoped memory pool. Facts are tagged with `agent_id` on write; all read queries filter to `(agent_id = $agent_id OR scope = 'global')`.

### How it works

```
Agent A (main)          Agent B (scout-monitor)
   ┌──────────┐              ┌──────────┐
   │ 391 facts│              │   0 facts│   ← isolated pools
   └──────────┘              └──────────┘
         ↑                         ↑
         └──── scope='global' ─────┘   ← shared facts visible to both
```

### Storing facts

All `knowledge_store` / `knowledge_store_sync` calls accept `agent_id`:

```bash
# Stored to scout-monitor's pool only
mcporter call surrealdb-memory.knowledge_store \
    content="API is healthy at /ping" \
    agent_id='scout-monitor'

# Stored globally (visible to all agents)
mcporter call surrealdb-memory.knowledge_store \
    content="Project uses Python 3.12" \
    agent_id='main' scope='global'
```

### Auto-injection (agent-aware)

With `references/enhanced-loop-hook-agent-isolation.md` applied to `src/agents/enhanced-loop-hook.ts`, the enhanced loop automatically extracts the agent ID from the session key and passes it to `memory_inject`. No manual configuration needed — each agent's auto-injection is silently scoped to its own facts.

### Extraction (agent-aware)

Pass `--agent-id` to `extract-knowledge.py` so cron-extracted facts are correctly tagged:

```bash
python3 scripts/extract-knowledge.py extract --agent-id scout-monitor
```

Default is `"main"`. Update cron jobs accordingly for non-main agents.

### Backward compatibility

Existing facts without an explicit `agent_id` are treated as owned by `"main"`. Nothing is lost on upgrade to v2.2.

---

## Dashboard UI

The Memory tab in the Control dashboard provides a two-column layout:

### Left Column: Dashboard
- **📊 Statistics** — Live counts of facts, entities, relations, and archived items
- **Confidence Bar** — Visual display of average confidence score
- **Sources Breakdown** — Facts grouped by source file
- **🏥 System Health** — Status of SurrealDB, schema, and Python dependencies
- **🔗 DB Studio** — Quick link to SurrealDB's web interface

### Right Column: Operations
- **📥 Knowledge Extraction**
  - *Extract Changes* — Incrementally extract facts from modified files
  - *Find Relations* — Discover semantic relationships between existing facts
  - *Full Sync* — Complete extraction + relation discovery
  - Progress bar with real-time status updates
  
- **🔧 Maintenance**
  - *Apply Decay* — Reduce confidence of stale facts
  - *Prune Stale* — Archive facts below threshold
  - *Full Sweep* — Complete maintenance cycle

- **💡 Tips** — Quick reference for operations

When the system needs setup, an **Installation** section appears with manual controls.

---

## Prerequisites

1. **SurrealDB** installed and running:
   ```bash
   # Install (one-time)
   ./scripts/install.sh
   
   # Start server
   surreal start --bind 127.0.0.1:8000 --user root --pass root file:~/.openclaw/memory/knowledge.db
   ```

2. **Python dependencies** (use the skill's venv):
   ```bash
   cd /path/to/surrealdb-memory
   python3 -m venv .venv
   source .venv/bin/activate
   pip install surrealdb openai pyyaml
   ```

3. **OpenAI API key** for embeddings (set in OpenClaw config or environment)

4. **mcporter** configured with this skill's MCP server

## MCP Server Setup

Add to your `config/mcporter.json`:

```json
{
  "servers": {
    "surrealdb-memory": {
      "command": ["python3", "/path/to/surrealdb-memory/scripts/mcp-server-v2.py"],
      "env": {
        "OPENAI_API_KEY": "${OPENAI_API_KEY}",
        "SURREAL_URL": "http://localhost:8000",
        "SURREAL_USER": "root",
        "SURREAL_PASS": "root"
      }
    }
  }
}
```

---

## MCP Tools (11 total)

### Core Tools
| Tool | Description |
|------|-------------|
| `knowledge_search` | Semantic search for facts |
| `knowledge_recall` | Get a fact with full context (relations, entities) |
| `knowledge_store` | Store a new fact |
| `knowledge_stats` | Get database statistics |

### v2 Tools
| Tool | Description |
|------|-------------|
| `knowledge_store_sync` | Store with importance routing (high importance = immediate write) |
| `episode_search` | Find similar past tasks |
| `episode_learnings` | Get actionable learnings from history |
| `episode_store` | Record a completed task episode |
| `working_memory_status` | Get current task state |
| `context_aware_search` | Search with task context boosting |
| `memory_inject` | **Intelligent context injection for prompts** |

### memory_inject Tool

The `memory_inject` tool returns formatted context ready for prompt injection:

```bash
# Scoped to a specific agent (returns only that agent's facts + global facts)
mcporter call surrealdb-memory.memory_inject \
    query="user message" \
    max_facts:7 \
    max_episodes:3 \
    confidence_threshold:0.9 \
    include_relations:true \
    agent_id='scout-monitor'
```

**Output:**
```markdown
## Semantic Memory (Relevant Facts)
📌 [60% relevant, 100% confidence] Relevant fact here...

## Related Entities
• Entity Name (type)

## Episodic Memory (Past Experiences)
✅ Task: Previous task goal [similarity]
   → Key learning from that task
```

---

## Auto-Injection (Enhanced Loop Integration)

When enabled, memory is automatically injected into every agent turn:

1. **Enable in Mode UI:**
   - Open Control dashboard → Mode tab
   - Scroll to "🧠 Memory & Knowledge Graph" section
   - Toggle "Auto-Inject Context"
   - Configure limits (max facts, max episodes, confidence threshold)

2. **How it works:**
   - On each user message, `memory_inject` is called automatically
   - Relevant facts are searched based on the user's query
   - If average fact confidence < threshold, episodic memories are included
   - Formatted context is injected into the agent's system prompt
   - **v2.2:** With `references/enhanced-loop-hook-agent-isolation.md` applied, the active agent's ID is automatically extracted from the session key and passed as `agent_id` — each agent's injection is silently scoped to its own facts

3. **Configuration (in Mode settings):**
   | Setting | Default | Description |
   |---------|---------|-------------|
   | Auto-Inject Context | Off | Master toggle |
   | Max Facts | 7 | Maximum semantic facts to inject |
   | Max Episodes | 3 | Maximum episodic memories |
   | Confidence Threshold | 90% | Include episodes when below this |
   | Include Relations | On | Include entity relationships |

---

## CLI Commands

```bash
# Activate venv
source .venv/bin/activate

# Store a fact
python scripts/memory-cli.py store "Important fact" --confidence 0.9

# Search
python scripts/memory-cli.py search "query"

# Get stats
python scripts/knowledge-tool.py stats

# Run maintenance
python scripts/memory-cli.py maintain

# Extract from files (incremental)
python scripts/extract-knowledge.py extract

# Extract for a specific agent
python scripts/extract-knowledge.py extract --agent-id scout-monitor

# Force full extraction (all files, not just changed)
python scripts/extract-knowledge.py extract --full

# Discover semantic relationships
python scripts/extract-knowledge.py discover-relations
```

---

## Database Schema (v2)

### Tables
- `fact` — Semantic facts with embeddings and confidence
- `entity` — Extracted entities (people, places, concepts)
- `relates_to` — Relationships between facts
- `mentions` — Fact-to-entity links
- `episode` — Task histories with outcomes
- `working_memory` — Active task snapshots

### Key Fields (fact)
- `content` — The fact text
- `embedding` — Vector for semantic search
- `confidence` — Base confidence (0-1)
- `success_count` / `failure_count` — Outcome tracking
- `scope` — global, client, or agent
- `agent_id` — Which agent owns this fact (v2.2)

### Key Fields (episode)
- `goal` — What was attempted
- `outcome` — success, failure, abandoned
- `decisions` — Key decisions made
- `problems` — Problems encountered (structured)
- `solutions` — Solutions applied (structured)
- `key_learnings` — Extracted lessons

---

## Confidence Scoring

Effective confidence is calculated from:
- **Base confidence** (0.0–1.0)
- **+ Inherited boost** from supporting facts
- **+ Entity boost** from well-established entities
- **+ Outcome adjustment** based on success/failure history
- **- Contradiction drain** from conflicting facts
- **- Time decay** (configurable, ~5% per month)

---

## Maintenance

### Automated — OpenClaw Cron (as deployed)

The self-improving loop runs via two registered OpenClaw cron jobs:

```
Every 6h  → python3 scripts/extract-knowledge.py extract
             (reads memory files, extracts facts into the graph)

Daily 3AM → python3 scripts/extract-knowledge.py discover-relations
             (finds semantic relationships between existing facts)
```

These jobs are pre-registered in OpenClaw. To verify they're active:
```bash
openclaw cron list
# or ask Koda: "list cron jobs"
```

To manually trigger extraction:
```bash
# From the Memory dashboard UI: click "Extract Changes" or "Find Relations"
# Or via CLI:
cd ~/openclaw/skills/surrealdb-memory && source .venv/bin/activate
python3 scripts/extract-knowledge.py extract
python3 scripts/extract-knowledge.py discover-relations
```

### Manual (UI)
Use the **Maintenance** section in the Memory tab:
- **Apply Decay** — Reduce confidence of stale facts
- **Prune Stale** — Archive facts below 0.3 confidence
- **Full Sweep** — Run complete maintenance cycle

---

## Files

### Scripts
| File | Purpose |
|------|---------|
| `mcp-server-v2.py` | MCP server with all 11 tools |
| `mcp-server.py` | Legacy v1 MCP server |
| `episodes.py` | Episodic memory module |
| `working_memory.py` | Working memory module |
| `memory-cli.py` | CLI for manual operations |
| `extract-knowledge.py` | Bulk extraction from files (supports `--agent-id`) |
| `knowledge-tools.py` | Higher-level extraction |
| `schema-v2.sql` | v2 database schema |
| `migrate-v2.py` | Migration script |

### Integration
| File | Purpose |
|------|---------|
| `openclaw-integration/gateway/memory.ts` | Gateway server methods |
| `openclaw-integration/ui/memory-view.ts` | Memory dashboard UI |
| `openclaw-integration/ui/memory-controller.ts` | UI controller |

---

## Troubleshooting

**"Connection refused"**
→ Start SurrealDB: `surreal start --bind 127.0.0.1:8000 --user root --pass root file:~/.openclaw/memory/knowledge.db`

**"No MCP servers configured"**
→ Ensure mcporter is run from a directory containing `config/mcporter.json` with the surrealdb-memory server defined

**Memory injection returning null**
→ Check that `OPENAI_API_KEY` is set in the environment
→ Verify SurrealDB is running and schema is initialized

**Empty search results**
→ Run extraction from the UI or via CLI: `python3 scripts/extract-knowledge.py extract`

**"No facts to analyze" on relation discovery**
→ This is normal if all facts are already related — the graph is well-connected. Run extraction first if the graph is empty.

**Progress bar not updating**
→ Ensure the gateway has been restarted after UI updates
→ Check browser console for polling errors

**Facts from wrong agent appearing**
→ Check that `agent_id` is being passed correctly to all store/search calls
→ Verify `references/enhanced-loop-hook-agent-isolation.md` is applied for auto-injection scoping

---

## Migration from v1 / v2.1

```bash
# Apply v2 schema (additive, won't delete existing data)
./scripts/migrate-v2.sh

# Or manually:
source .venv/bin/activate
python scripts/migrate-v2.py
```

All existing facts without an `agent_id` are treated as owned by `"main"` — backward compatible.

---

## Stats

Check your knowledge graph via UI (Dashboard section) or CLI:
```bash
mcporter call surrealdb-memory.knowledge_stats
```

Example output:
```json
{
  "facts": 379,
  "entities": 485,
  "relations": 106,
  "episodes": 3,
  "avg_confidence": 0.99
}
```

---

*v2.2 — Agent isolation, self-improving loop, cron-based extraction & relationship correlation*

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the SurrealDB Memory skill will be documented in this file.

## [2.2.0] - 2026-02-19

### Added
- **Per-agent memory isolation** — each agent now reads and writes only its own facts
  - `knowledge_store` / `knowledge_store_sync`: write `agent_id` + `scope: "agent"` on every new fact
  - `knowledge_search`, `knowledge_recall`, `context_aware_search`, `memory_inject`: all queries now filter `WHERE (agent_id = $agent_id OR scope = 'global' OR agent_id IS NONE)`
  - `episode_search` / `episode_learnings`: pass `agent_id` to `EpisodicMemory()` constructor (which already supported it)
  - All MCP tool schemas updated to document the optional `agent_id` parameter
  - Tool dispatch updated to forward `agent_id` from call arguments
- **Global-scope facts** — set `scope: "global"` when storing to make a fact visible to all agents (user preferences, shared project context, etc.)
- **`enhanced-loop-hook.ts` patch** (`references/enhanced-loop-hook-agent-isolation.patch`) — when auto-injection is enabled, the hook now extracts the agent ID from the session key (`agent:scout-monitor:webchat` → `scout-monitor`) and passes it as `agent_id` to `memory_inject`
- **`extract-knowledge.py` agent tagging** — new `--agent-id` CLI argument (default: `"main"`); extracted facts are tagged with the specified agent ID
- **Backward compatible** — existing facts with no `agent_id` (schema defaults to `"main"`) still match the filter predicate via `agent_id IS NONE`, so no data migration needed

### Changed
- `extract-knowledge.py`: `run_extraction`, `run_single_file_extraction`, `extract_from_file`, `store_fact` all accept and propagate `agent_id`
- `mcp-server-v2.py`: `context_aware_search` internal `EpisodicMemory()` call now passes `agent_id`; `memory_inject` episode lookup also scoped to agent

### Verified
- Live DB test: `main` (391 facts) → 391 visible; `scout-monitor` (0 facts) → 0 visible ✅
- Write isolation: fact written as `scout-monitor` invisible to `main` ✅
- Global scope: fact with `scope='global'` visible to all agents regardless of `agent_id` ✅
- End-to-end mcporter: `agent_id='scout-monitor'` returns 0; `agent_id='main'` returns correct results ✅

## [2.1.1] - 2026-02-18

### Fixed
- **Clawdbot → OpenClaw migration**: All stale path references updated
  - `gateway/memory.ts`: Skill search path `~/clawd/` → `~/openclaw/`
  - `extract-knowledge.py`: Workspace path → `OPENCLAW_WORKSPACE` env var with `~/.openclaw/workspace` default
  - `working_memory.py`: `CLAWD_WORKSPACE` → `OPENCLAW_WORKSPACE` env var
  - `integrate-openclaw.sh`: All Clawdbot references → OpenClaw
  - `migrate-sqlite.py`: Description references updated
  - `schema-v2-additive.sql`: Namespace `clawdbot` → `openclaw`
- Aligned skill.json version with CHANGELOG (was stuck at 2.0.0)

## [2.1.0] - 2026-02-17

### Added
- **Redesigned Dashboard UI** - Two-column layout for better UX
  - Left column: Dashboard (stats, confidence bar, system health)
  - Right column: Operations (extraction, maintenance, tips)
  - Installation section now only shows when setup is needed
- **Progress Bars** for extraction operations
  - Real-time progress tracking with percentage
  - Pulsing animation during initialization
  - Step counters (e.g., "3/7 files")
  - Auto-refresh of stats on completion
- **memory_inject Tool** for intelligent context injection
  - Returns formatted context ready for prompt injection
  - Configurable max facts, max episodes, confidence threshold
  - Includes related entities when enabled

### Changed
- UI now shows "Online/Setup Required" badge in header
- Auto-Repair button only appears when system needs setup
- Removed OpenAI warning from UI (implied for AI systems)
- Updated documentation with new UI layout details
- Updated skill.json with accurate requirements and security declarations

### Fixed
- Progress bars now show immediately when operations start
- Better state management for extraction polling

## [2.0.0] - 2026-02-17

### Added
- **Working Memory (Tier 1.5)** - Active task state persistence
  - `working_memory.py` - Manages current task state between iterations
  - Survives session crashes - restart picks up where it left off
  - Creates `.working-memory/` directory with YAML task files
  - Tracks decisions, problems, solutions, learnings

- **Episodic Memory** - Task histories for learning from experience
  - `episodes.py` - Store and search completed task narratives
  - New `episode` table in SurrealDB with vector search
  - Learn from past successes and failures
  - Get relevant learnings for similar new tasks

- **Synchronous Fact Writes** - Real-time storage for important discoveries
  - `knowledge_store_sync` tool with importance-based routing
  - High importance (>0.7) → immediate write to graph
  - Low importance → queued for batch extraction

- **Context-Aware Retrieval** - Factor current task into memory search
  - `context_aware_search` tool boosts facts relevant to both query AND task
  - Includes related episodes in results
  - Better memory recall during complex multi-step tasks

- **Outcome Calibration** - Learn from task success/failure
  - Facts used in successful tasks gain confidence (+0.03)
  - Facts contributing to failures lose confidence (-0.05)
  - New `success_count`, `failure_count` fields on facts
  - `fn::outcome_adjustment()` function in SurrealDB

- **Memory Scoping** - Foundation for multi-tenant (AgentForge prep)
  - Scope fields: `global`, `client`, `agent`
  - Scoped retrieval with priority weighting
  - Agent and client isolation support

- **New MCP Tools** (via `mcp-server-v2.py`):
  - `knowledge_store_sync` - Importance-based sync/batch routing
  - `episode_search` - Find similar past tasks
  - `episode_learnings` - Get actionable insights from history
  - `episode_store` - Store completed episodes
  - `working_memory_status` - Get current task progress
  - `context_aware_search` - Task-aware memory retrieval

### Changed
- Schema upgraded to v2 (`schema-v2.sql`)
- MCP server version 2.0.0 with new tool definitions
- Enhanced confidence calculation with outcome adjustment

### Migration
Run `./scripts/migrate-v2.sh` to apply schema changes.

## [1.3.0] - 2026-02-11

### Added
- **Metadata transparency** for ClawHub compliance:
  - Declared `OPENAI_API_KEY` as required environment variable
  - Added `capabilities` section documenting system-modifying behaviors
  - Added `securityNotes` for credential and API key guidance
  - Added `installWarnings` array with pre-install considerations
- Security section in README.md with mitigation guidance
- Security section in SKILL.md with behavior table

### Fixed
- Fixed schema filename reference in `memory.ts` (`schema.surql` → `schema.sql`)

### Security
- Documented network installer behavior (`curl | sh`) with mitigation
- Documented source patching behavior with mitigation
- Documented default credential usage (root/root) with warning
- Documented API key scope requirements

### Changed
- Bumped version to 1.3.0 for metadata changes

## [1.2.0] - 2026-02-09

### Added
- **MCP Server** (`scripts/mcp-server.py`) with 4 tools:
  - `knowledge_search` - Semantic search for facts
  - `knowledge_recall` - Recall fact with full context
  - `knowledge_store` - Store new facts
  - `knowledge_stats` - Get knowledge graph statistics
- **Simple CLI** (`scripts/knowledge-tool.py`) for quick access
- MCP configuration in `package.json`

### Fixed
- Fixed recursive `close_db()` bug that caused stack overflow
- Fixed SQL `ORDER BY` clause to use alias instead of full expression
- Fixed `SELECT * FROM $fact_id` query to use `db.select()` method

## [1.1.0] - 2026-02-09

### Added
- Gateway integration (`openclaw-integration/gateway/memory.ts`)
- Relation discovery with AI
- Control UI support
- Health checks and auto-repair

### Changed
- Improved extraction pipeline
- Better error handling

## [1.0.0] - 2026-01-31

### Added
- Initial release
- SurrealDB schema with vector search
- Knowledge extraction from memory files
- Confidence scoring with decay
- CLI tools for CRUD operations
- Entity and relationship management

### INSTRUCTIONS.md

# SurrealDB Memory v2 - Instructions

Complete setup and usage guide for the SurrealDB Knowledge Graph Memory skill.

## Installation

### 1. Install SurrealDB

**Option A: Automatic (runs curl | sh)**
```bash
./scripts/install.sh
```

**Option B: Manual (recommended)**
```bash
# Linux/macOS
curl -sSf https://install.surrealdb.com | sh

# Or download from https://surrealdb.com/install
```

### 2. Set Up Python Environment

```bash
cd /path/to/surrealdb-memory

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r scripts/requirements.txt
```

### 3. Set API Key

```bash
export OPENAI_API_KEY="sk-..."
```

### 4. Start SurrealDB Server

```bash
# Create data directory
mkdir -p ~/.openclaw/memory

# Start server (keep running or use systemd)
surreal start --bind 127.0.0.1:8000 --user root --pass root file:~/.openclaw/memory/knowledge.db
```

### 5. Initialize Schema

```bash
# For new installations
./scripts/init-db.sh

# For existing v1 installations upgrading to v2
python3 scripts/migrate-v2.py
```

### 6. Configure MCP Server

Add to your mcporter config (`~/.config/mcporter/servers.json` or workspace `config/mcporter.json`):

```json
{
  "mcpServers": {
    "surrealdb-memory": {
      "command": "/path/to/.venv/bin/python3 /path/to/scripts/mcp-server-v2.py"
    }
  }
}
```

### 7. Create Working Memory Directory

```bash
mkdir -p ~/.openclaw/workspace/.working-memory
```

---

## Usage

### For Agents (AI Assistants)

#### Searching Knowledge

```bash
# Semantic search
mcporter call surrealdb-memory.knowledge_search query="user preferences" limit:5

# Search with task context (boosts relevant facts)
mcporter call surrealdb-memory.context_aware_search \
    query="API auth" \
    task_context="Building OAuth integration"
```

#### Storing Facts

```bash
# Regular storage (may be batched)
mcporter call surrealdb-memory.knowledge_store \
    content="User prefers dark mode" \
    confidence:0.9

# Important fact - immediate write
mcporter call surrealdb-memory.knowledge_store_sync \
    content="API key rotated on 2026-02-17" \
    importance:0.85
```

#### Working with Episodes

```bash
# Find similar past tasks
mcporter call surrealdb-memory.episode_search query="deploy website"

# Get learnings for current task
mcporter call surrealdb-memory.episode_learnings task_goal="Deploy REST API"

# Check current task status
mcporter call surrealdb-memory.working_memory_status
```

#### Full Statistics

```bash
mcporter call surrealdb-memory.knowledge_stats
# Returns: { facts, entities, relations, episodes, avg_confidence }
```

### For Developers

#### Working Memory API

```python
from working_memory import WorkingMemory

wm = WorkingMemory()

# Start a task
wm.start_task("Build feature X", plan=[
    {"action": "Research requirements"},
    {"action": "Implement core logic"},
    {"action": "Write tests"},
    {"action": "Deploy"}
])

# Update progress
wm.update_step(0, status="complete", result_summary="Found 5 requirements")
wm.update_step(1, status="in_progress")

# Record decisions
wm.add_decision("Using REST over GraphQL for simplicity")

# Record learnings
wm.add_learning("Always check rate limits on external APIs")

# Complete and store episode
episode = wm.complete_task(outcome="success")
```

#### Episodic Memory API

```python
from episodes import EpisodicMemory

em = EpisodicMemory()

# Search for similar episodes
similar = em.find_similar_episodes("Deploy marketing pipeline", limit=5)

# Get learnings
learnings = em.get_learnings_for_task("API integration")

# Store an episode
em.store_episode(episode_data)
```

---

## Dashboard Integration

### Installing the Memory Tab

1. **Copy gateway handler:**
   ```bash
   cp openclaw-integration/gateway/memory.ts /path/to/openclaw/src/gateway/server-methods/
   ```

2. **Add to server-methods.ts:**
   ```typescript
   import { memoryHandlers } from "./server-methods/memory.js";
   
   // Add to coreGatewayHandlers:
   ...memoryHandlers,
   ```

3. **Copy UI files:**
   ```bash
   cp openclaw-integration/ui/memory-view.ts /path/to/openclaw/src/control-ui/views/
   cp openclaw-integration/ui/memory-controller.ts /path/to/openclaw/src/control-ui/controllers/
   ```

4. **Register the tab** in nav.ts:
   ```typescript
   { id: "memory", label: "Memory", icon: "🧠", section: "System" }
   ```

5. **Rebuild:**
   ```bash
   cd /path/to/openclaw && npm run build
   ```

---

## Maintenance

### Daily Tasks (via cron or heartbeat)

```bash
# Run extraction check
python3 scripts/extract-knowledge.py check

# If needed, run extraction
python3 scripts/extract-knowledge.py extract
```

### Weekly Tasks

```bash
# Full maintenance (decay + prune)
python3 scripts/memory-cli.py maintain

# Discover new relationships
python3 scripts/extract-knowledge.py discover-relations
```

### Heartbeat Integration

Add to `HEARTBEAT.md`:
```markdown
## Memory Maintenance (rotate through, 1-2x per week)
- Check if knowledge extraction is needed
- Run relation discovery if >100 unlinked facts
- Review episode outcomes for calibration
```

---

## Systemd Service (Optional)

Create `/etc/systemd/user/surrealdb.service`:

```ini
[Unit]
Description=SurrealDB Server
After=network.target

[Service]
Type=simple
ExecStart=/home/%u/.surrealdb/surreal start --bind 127.0.0.1:8000 --user root --pass root file:/home/%u/.openclaw/memory/knowledge.db
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
```

Enable and start:
```bash
systemctl --user daemon-reload
systemctl --user enable surrealdb
systemctl --user start surrealdb
```

---

## Troubleshooting

### Connection Issues

```bash
# Check if server is running
curl http://localhost:8000/health

# Check port usage
lsof -i :8000
```

### Schema Issues

```bash
# Re-apply v2 schema (safe)
python3 scripts/migrate-v2.py

# Force recreate tables
python3 scripts/migrate-v2.py --force
```

### MCP Server Issues

```bash
# Test MCP server directly
python3 scripts/mcp-server-v2.py

# Check mcporter can reach it
mcporter list surrealdb-memory
```

### Embedding Issues

```bash
# Verify API key is set
echo $OPENAI_API_KEY

# Test embedding generation
python3 -c "import openai; print(openai.embeddings.create(model='text-embedding-3-small', input='test').data[0].embedding[:5])"
```

---

## Configuration

Create `~/.openclaw/surrealdb-memory.yaml` for custom settings:

```yaml
connection: "http://localhost:8000"
namespace: openclaw
database: memory
user: root
password: root

embedding:
  provider: openai
  model: text-embedding-3-small
  dimensions: 1536

confidence:
  decay_rate: 0.05       # per month
  support_threshold: 0.7
  contradict_drain: 0.20
  outcome_weight: 0.2    # v2: how much outcomes affect confidence

maintenance:
  prune_after_days: 30
  min_confidence: 0.2

working_memory:
  path: ~/.working-memory
  checkpoint_interval: 60  # seconds
```

---

## Version Upgrade

### Upgrading from v1 to v2

1. **Backup data:**
   ```bash
   cp -r ~/.openclaw/memory ~/.openclaw/memory.backup
   ```

2. **Apply v2 schema:**
   ```bash
   python3 scripts/migrate-v2.py
   ```

3. **Update MCP config** to use `mcp-server-v2.py`

4. **Create working memory directory:**
   ```bash
   mkdir -p ~/.openclaw/workspace/.working-memory
   ```

5. **Verify:**
   ```bash
   mcporter call surrealdb-memory.knowledge_stats
   # Should show "episodes" count
   ```

All existing facts are preserved. New v2 fields have safe defaults.

### README.md

# SurrealDB Knowledge Graph Memory v2

> A comprehensive knowledge graph memory system for OpenClaw with semantic search, episodic memory, and automatic context injection.

## ✨ Features

- **🧠 Semantic Memory** — Vector-indexed facts with confidence scoring
- **📚 Episodic Memory** — Task histories with decisions, problems, solutions, learnings
- **💾 Working Memory** — YAML-based task state that survives crashes
- **🔄 Auto-Injection** — Relevant facts/episodes automatically injected into agent prompts
- **📈 Outcome Calibration** — Facts used in successful tasks gain confidence
- **🔗 Entity Extraction** — Automatic entity linking and relationship discovery
- **⏰ Confidence Decay** — Stale facts naturally decay over time

## 🖥️ Dashboard UI

Two-column layout in the Control dashboard:

| Left: Dashboard | Right: Operations |
|-----------------|-------------------|
| 📊 Live statistics (facts, entities, relations) | 📥 Extract Changes / Find Relations / Full Sync |
| 📈 Confidence bar with average score | 🔧 Apply Decay / Prune Stale / Full Sweep |
| 🏥 System health status | 💡 Tips & quick reference |
| 🔗 Link to DB Studio | Progress bars with real-time updates |

The Installation section only appears when setup is needed — keeping the UI clean when everything is working.

## 🚀 Quick Start

```bash
# 1. Install SurrealDB
./scripts/install.sh

# 2. Start the server
surreal start --bind 127.0.0.1:8000 --user root --pass root file:~/.openclaw/memory/knowledge.db

# 3. Initialize schema
./scripts/init-db.sh

# 4. Set up Python environment
python3 -m venv .venv
source .venv/bin/activate
pip install surrealdb openai pyyaml
```

## 🔧 MCP Integration

Add to your `config/mcporter.json`:

```json
{
  "servers": {
    "surrealdb-memory": {
      "command": ["python3", "/path/to/surrealdb-memory/scripts/mcp-server-v2.py"],
      "env": {
        "OPENAI_API_KEY": "${OPENAI_API_KEY}"
      }
    }
  }
}
```

## 🛠 Available Tools (11)

| Tool | Description |
|------|-------------|
| `knowledge_search` | Semantic search for facts |
| `knowledge_recall` | Get fact with full context |
| `knowledge_store` | Store a new fact |
| `knowledge_stats` | Database statistics |
| `knowledge_store_sync` | Store with importance routing |
| `episode_search` | Find similar past tasks |
| `episode_learnings` | Get learnings from history |
| `episode_store` | Record completed episode |
| `working_memory_status` | Current task state |
| `context_aware_search` | Task-boosted search |
| `memory_inject` | **Context injection for prompts** |

## 🎯 Auto-Injection

Enable automatic memory injection in the Mode UI:

1. Open Control dashboard → **Mode** tab
2. Scroll to **🧠 Memory & Knowledge Graph**
3. Toggle **Auto-Inject Context**
4. Configure limits as needed

When enabled, every user message triggers:
1. Semantic search against the knowledge graph
2. If confidence is below threshold, episodic memories are included
3. Formatted context is injected into the agent's system prompt

## 📊 Example Output

```markdown
## Semantic Memory (Relevant Facts)
📌 [60% relevant, 100% confidence] User prefers direct communication
📌 [55% relevant, 95% confidence] Previous project used React

## Related Entities
• User (person)
• React (technology)

## Episodic Memory (Past Experiences)
✅ Task: Deploy marketing site [58% similar]
   → Used Vercel for deployment
```

## 📥 Extraction with Progress

Run extraction from the UI with real-time progress tracking:

- **Progress bar** with percentage and gradient fill
- **Current step** indicator (e.g., "Extracting facts from MEMORY.md")
- **Counter** showing file progress (3/7)
- **Pulsing animation** while initializing

Operations automatically refresh statistics when complete.

## 📁 File Structure

```
surrealdb-memory/
├── SKILL.md                 # Detailed documentation
├── skill.json               # Clawhub manifest
├── README.md                # This file
├── scripts/
│   ├── mcp-server-v2.py     # MCP server (11 tools)
│   ├── episodes.py          # Episodic memory module
│   ├── working_memory.py    # Working memory module
│   ├── memory-cli.py        # CLI interface
│   ├── extract-knowledge.py # Bulk extraction
│   ├── schema-v2.sql        # Database schema
│   └── ...
├── openclaw-integration/
│   ├── gateway/memory.ts    # Gateway methods
│   └── ui/                  # Dashboard UI
└── .venv/                   # Python environment
```

## 📈 Stats

```bash
mcporter call surrealdb-memory.knowledge_stats
```

```json
{
  "facts": 379,
  "entities": 485,
  "relations": 106,
  "episodes": 3,
  "avg_confidence": 0.99
}
```

## 📖 Documentation

See [SKILL.md](./SKILL.md) for complete documentation including:
- Detailed setup instructions
- All CLI commands
- Database schema details
- Confidence scoring algorithm
- Maintenance procedures
- Troubleshooting guide

## 📜 License

MIT

### SECURITY.md

# Security Notes — SurrealDB Knowledge Graph Memory

This document explains what this skill does, what access it requires, and what to review before enabling each feature. Read this before installing.

---

## What This Skill Does (Summary)

| Behavior | Expected? | Opt-out? |
|----------|-----------|----------|
| Reads `MEMORY.md` and `memory/*.md` and sends content to OpenAI | ✅ Yes — required for extraction | Disable extraction cron or keep files secrets-free |
| Generates vector embeddings via OpenAI API | ✅ Yes — required for semantic search | Disable auto-injection in Mode UI |
| Injects facts into the agent system prompt on each turn | ✅ Yes — the core memory feature | Toggle in Mode UI → Memory section |
| Registers 2 cron jobs in the main agent session | ⚠️ Expected but elevated | Disable via OpenClaw cron manager |
| Patches OpenClaw source files via sed | ❌ Optional / not default | Only runs with `--apply` flag |
| Runs `curl \| sh` to install SurrealDB | ❌ Not recommended | Use `--skip-surreal` and install manually |
| Uses default credentials `root/root` | ⚠️ Dev only | Change before any networked deployment |

---

## Required Credentials

| Variable | Required | Purpose |
|----------|----------|---------|
| `OPENAI_API_KEY` | **Yes** | Embeddings (text-embedding-3-small) + fact extraction (GPT-4) |
| `SURREAL_USER` | No (default: root) | SurrealDB auth — change from default |
| `SURREAL_PASS` | No (default: root) | SurrealDB auth — change from default |
| `SURREAL_URL` | No (default: localhost:8000) | SurrealDB connection |

No AWS, GCP, Azure, or unrelated credentials are requested.

---

## Required Binaries

- `surreal` — SurrealDB server (local, binds to localhost)
- `python3` (>=3.10)
- `pip` packages: `surrealdb`, `openai`, `pyyaml`

---

## Detailed Risk Notes

### 1. Memory Files Sent to OpenAI

`scripts/extract-knowledge.py` reads your memory files and sends their content to OpenAI for LLM-based fact extraction and embedding generation.

**What gets sent:** `MEMORY.md` and all `memory/YYYY-MM-DD.md` files in your workspace.

**What to do before enabling:**
- Audit those files for any secrets, API keys, passwords, or private data
- If you find secrets, remove them from the files before running extraction
- Consider using a minimal-scope OpenAI key for this purpose

### 2. Auto-Injection Modifies the System Prompt

When enabled, `memory_inject` is called on every user message and the result is appended to the agent system prompt. This means the knowledge graph contents directly influence agent behavior.

**What to do:** Review what's in the knowledge graph (`mcporter call surrealdb-memory.knowledge_stats`) before enabling auto-injection. Start with a low `max_facts` limit (3–5) and increase once you're comfortable.

### 3. Cron Jobs in Main Session

Two cron jobs are registered in the main agent session:
- **Extraction** (every 6h): reads memory files → sends to OpenAI → stores facts
- **Relation discovery** (daily 3 AM): queries graph → asks LLM to find relationships

Both run as `systemEvent` in `sessionTarget: "main"`. This means they fire in your primary agent session and can read workspace files and contact external APIs on a schedule.

**What to do:** After installation, verify both jobs in the OpenClaw cron manager. Disable either or both if you want to run extraction manually first.

### 4. Source Patching (Optional)

`scripts/integrate-openclaw.sh` uses `sed` to patch OpenClaw source files to add the Memory UI tab. **This is entirely optional** — the MCP server and extraction scripts work without it.

**Default behavior:** The script runs in dry-run mode and prints what it would do. Nothing is changed unless you pass `--apply`.

**If you do apply:**
- Automatic backups are created for each patched file
- You should have a clean git commit before running
- Test on a development copy of OpenClaw before applying to production

### 5. SurrealDB Network Installer

`scripts/install.sh` can run `curl -sSf https://install.surrealdb.com | sh`. This is a network script piped to your shell.

**Recommendation:** Do NOT use this path. Install SurrealDB manually from the official releases: https://surrealdb.com/install

Use `./install.sh --skip-surreal` to install only the Python dependencies without touching SurrealDB.

### 6. Default Credentials

SurrealDB is configured with `root/root` by default. This is fine for a local dev instance bound to `127.0.0.1`, but should be changed immediately for:
- Any deployment on a shared machine
- Any deployment accessible on a network
- Production use

---

## Recommended Setup Checklist

- [ ] Install SurrealDB manually (not via curl|sh)
- [ ] Bind SurrealDB to `127.0.0.1` only
- [ ] Change default `root/root` credentials
- [ ] Audit `MEMORY.md` and `memory/*.md` for secrets before enabling extraction
- [ ] Use a minimal-scope OpenAI key
- [ ] Enable extraction cron and verify it runs once manually before scheduling
- [ ] Enable auto-injection only after reviewing knowledge graph contents
- [ ] If applying the integration script, run `--dry-run` first and review all diffs
- [ ] Have a git backup of OpenClaw source before running `--apply`

### UPGRADE-V2.md

# SurrealDB Memory v2.0 Upgrade Guide

This upgrade adds **Working Memory**, **Episodic Memory**, **Synchronous Writes**, **Context-Aware Retrieval**, and **Outcome Calibration** to the knowledge graph.

## Quick Start

```bash
# 1. Ensure SurrealDB is running
pgrep surreal || ~/.surrealdb/surreal start --user root --pass root file:~/.openclaw/memory/knowledge.db &

# 2. Apply v2 schema
./scripts/migrate-v2.sh

# 3. Update MCP config to use v2 server
# In your mcp config, change:
#   "command": "python3 scripts/mcp-server.py"
# To:
#   "command": "python3 scripts/mcp-server-v2.py"

# 4. Create working memory directory
mkdir -p ~/.openclaw/workspace/.working-memory
```

## Architecture Overview

```
Tier 1: Context Window (conversation)
    ↕ (continuous read/write during loop iterations)
Tier 1.5: Working Memory (.working-memory/current-task.yaml)  ← NEW
    ↕ (persisted every N iterations)
Tier 2: File-Based Memory (daily logs, MEMORY.md)
    ↕ (cron extraction + sync writes for important facts)
Tier 3: Knowledge Graph (facts, entities, relations, episodes)  ← ENHANCED
```

## New Capabilities

### 1. Working Memory (Tier 1.5)

Track current task state that survives crashes:

```python
from working_memory import WorkingMemory

wm = WorkingMemory()

# Start a task
wm.start_task("Deploy marketing pipeline", plan=[
    {"action": "Audit existing templates"},
    {"action": "Fix broken templates"},
    {"action": "Configure Mailchimp API"},
    {"action": "Test end-to-end"}
])

# Update progress
wm.update_step(1, status="complete", result_summary="Found 12 templates, 3 broken")
wm.update_step(2, status="in_progress")

# Record decisions and learnings
wm.add_decision("Using Mailchimp over SendGrid - client already has account")
wm.add_learning("Always check for OAuth token expiry before deployments")

# Complete and create episode
episode = wm.complete_task(outcome="success")
```

### 2. Episodic Memory

Learn from past task attempts:

```python
from episodes import EpisodicMemory

em = EpisodicMemory()

# Find similar past tasks
similar = em.find_similar_episodes("Deploy marketing pipeline", limit=5)

# Get actionable learnings
learnings = em.get_learnings_for_task("Deploy API integration")
# Returns: ["Always validate OAuth tokens first", "⚠️ Past failure: Token expired mid-deploy"]
```

### 3. Synchronous Fact Writes

Important discoveries get stored immediately:

```python
# Via MCP tool
mcporter call surrealdb-memory.knowledge_store_sync \
    content="Client X API uses OAuth2 not API keys" \
    importance:0.85 \
    source="explicit"

# Result: {"sync_written": true, "fact_id": "fact:abc123"}
```

### 4. Context-Aware Retrieval

Search with awareness of current task:

```python
# Via MCP tool
mcporter call surrealdb-memory.context_aware_search \
    query="API authentication" \
    task_context="Deploy marketing automation for ClientX"

# Returns facts relevant to BOTH query AND task, plus related episodes
```

### 5. Outcome Calibration

Facts that lead to success gain confidence; facts that correlate with failure lose confidence:

```sql
-- In SurrealDB, facts now have:
success_count: 3,
failure_count: 0,
last_outcome: "success"

-- Effective confidence includes outcome adjustment:
fn::effective_confidence_v2(fact_id)
```

## New MCP Tools

| Tool | Description |
|------|-------------|
| `knowledge_store_sync` | Sync write for important facts (>0.7 importance) |
| `episode_search` | Find similar past tasks |
| `episode_learnings` | Get actionable insights from history |
| `episode_store` | Store completed task episode |
| `working_memory_status` | Get current task progress |
| `context_aware_search` | Task-aware memory retrieval |

## Schema Changes

New tables:
- `episode` - Task histories with semantic search
- `working_memory` - Snapshots for crash recovery

New fields on `fact`:
- `scope` - global, client, agent
- `client_id`, `agent_id` - Multi-tenant support
- `success_count`, `failure_count` - Outcome tracking
- `last_outcome` - Most recent outcome

New functions:
- `fn::effective_confidence_v2()` - Includes outcome adjustment
- `fn::outcome_adjustment()` - Calculate confidence delta from outcomes
- `fn::scoped_search()` - Multi-tenant aware search
- `fn::context_aware_search()` - Task context boosting

## Integration Points

### Agent Loop Integration

```python
# At task start
wm = WorkingMemory()
if wm.has_active_task():
    # Resume from crash
    state = wm.get_state()
    current_step = wm.get_current_step()
else:
    # Start fresh
    wm.start_task(goal, plan)

# During iterations
wm.update_step(step_id, status="complete", result_summary="...")
wm.record_fact_used("fact:123")  # Track what knowledge we used

# On completion
episode = wm.complete_task(outcome="success")
em = EpisodicMemory()
em.store_episode(episode)  # Saves to graph with embedding
```

### Heartbeat/Cron Integration

Add to `HEARTBEAT.md`:
```markdown
## Memory Maintenance
- Check working memory for abandoned tasks (>24h no update)
- Run outcome calibration for recently completed episodes
```

## Backward Compatibility

- Original 4 tools (`knowledge_search`, `knowledge_recall`, `knowledge_store`, `knowledge_stats`) work unchanged
- Existing facts remain valid; new fields have defaults
- Can run v1 and v2 servers simultaneously (different ports)

## Troubleshooting

**"Episode table not found"**
```bash
./scripts/migrate-v2.sh
```

**"Working memory module not available"**
```bash
pip install pyyaml  # Required for working_memory.py
```

**"context_aware_search returns empty"**
- Ensure `OPENAI_API_KEY` is set for embeddings
- Check that task_context is meaningful text

### references/conflict-patterns.md

# Conflict Detection Patterns

Rules for detecting contradictions between facts.

## Detection Methods

| Method | Accuracy | Cost | When to Use |
|--------|----------|------|-------------|
| Negation patterns | Medium | Free | First pass, always |
| Sentiment opposition | Medium | Free | When subjects overlap |
| Semantic similarity + LLM | High | $$ | High-confidence facts only |

## Negation Patterns

Simple regex-based detection. Fast and free.

### Direct Negation
```
Pattern: "X is Y" vs "X is not Y"
Example: 
  - "Charles is patient" 
  - "Charles is not patient"
Strength: 0.9
```

### Antonym Pairs
```
Pairs:
  likes ↔ dislikes
  prefers ↔ avoids
  always ↔ never
  loves ↔ hates
  good ↔ bad
  yes ↔ no
  true ↔ false
  can ↔ cannot
  will ↔ won't
  should ↔ shouldn't

Example:
  - "Charles likes verbose explanations"
  - "Charles dislikes verbose explanations"
Strength: 0.8
```

### Quantifier Conflicts
```
Conflicts:
  all ↔ none
  always ↔ never
  everyone ↔ no one
  everything ↔ nothing
  
Example:
  - "Charles always responds quickly"
  - "Charles never responds quickly"
Strength: 0.85
```

## Sentiment Opposition

Detect opposing sentiment toward same subject.

### Implementation
```python
positive = {"likes", "prefers", "enjoys", "loves", "wants", "good", "yes", "always"}
negative = {"dislikes", "hates", "avoids", "bad", "no", "never", "not"}

def check_sentiment_conflict(fact1, fact2):
    words1 = set(fact1.lower().split())
    words2 = set(fact2.lower().split())
    
    # Must share subject (2+ common words)
    common = words1 & words2
    if len(common) < 2:
        return 0.0
    
    # Check sentiment
    f1_pos = words1 & positive
    f1_neg = words1 & negative
    f2_pos = words2 & positive
    f2_neg = words2 & negative
    
    if (f1_pos and f2_neg) or (f1_neg and f2_pos):
        return 0.6
    
    return 0.0
```

## Temporal Conflicts

Facts that were true at different times.

### Detection
- Look for temporal markers: "now", "currently", "used to", "before", "after"
- Date mentions: "in 2023", "last year", "recently"

### Resolution
- **Don't mark as contradiction** if clearly temporal
- Create `updates` edge instead of `contradicts`
- Keep both facts with temporal context

```surql
RELATE fact:new->relates_to->fact:old SET 
  relationship = "updates",
  strength = 1.0,
  detection_method = "temporal";
```

## LLM-Based Detection

For high-stakes conflicts, use LLM verification.

### When to Use
- Both facts have confidence > 0.7
- Pattern-based detection found potential conflict
- Cost is justified by importance

### Prompt Template
```
Given these two statements, determine if they contradict each other.

Statement A: "{fact1}"
Statement B: "{fact2}"

Respond with:
- "CONTRADICT" if they directly contradict
- "COMPATIBLE" if they can both be true
- "TEMPORAL" if one updates/supersedes the other
- "UNCLEAR" if relationship is ambiguous

Explain briefly.
```

### Implementation
```python
async def llm_check_contradiction(fact1: str, fact2: str) -> tuple[str, float]:
    """Use LLM to verify contradiction. Returns (type, confidence)."""
    response = await llm.complete(PROMPT.format(fact1=fact1, fact2=fact2))
    
    if "CONTRADICT" in response:
        return ("contradicts", 0.9)
    elif "TEMPORAL" in response:
        return ("updates", 0.8)
    else:
        return (None, 0.0)
```

## Conflict Resolution Flow

```
New Fact Arrives
       │
       ▼
┌─────────────────┐
│ Embed & Search  │
│ Similar Facts   │
└────────┬────────┘
         │
         ▼ (similarity > 0.85)
┌─────────────────┐
│ Pattern Check   │ ─── No Match ───▶ Store Fact
└────────┬────────┘
         │ Match
         ▼
┌─────────────────┐
│ Sentiment Check │ ─── No Conflict ─▶ Store Fact
└────────┬────────┘
         │ Conflict
         ▼
┌─────────────────┐
│ Both High Conf? │ ─── No ──────────▶ Create Edge, Drain Old
└────────┬────────┘
         │ Yes
         ▼
┌─────────────────┐
│ LLM Verify      │ ─── Not Conflict ─▶ Store Fact
└────────┬────────┘
         │ Confirmed
         ▼
┌─────────────────┐
│ Create Edge     │
│ Drain Lower     │
│ Flag for Review │
└─────────────────┘
```

## Edge Strength Guidelines

| Scenario | Strength |
|----------|----------|
| Direct negation ("is" vs "is not") | 0.9 |
| Antonym pair detected | 0.8 |
| Sentiment opposition | 0.6 |
| LLM confirmed contradiction | 0.9 |
| LLM detected temporal update | 0.8 (for `updates` edge) |
| Manual override | 1.0 |

## Handling Ambiguity

When conflict is unclear:
1. **Don't create edge** - avoid false positives
2. **Log for review** - human can clarify later
3. **Lower confidence slightly** on both facts (-0.05)

```surql
-- Flag ambiguous pair for review
CREATE review CONTENT {
  fact_a: $fact1,
  fact_b: $fact2,
  reason: "potential_conflict",
  similarity: $sim,
  created_at: time::now()
};
```

### references/enhanced-loop-hook-agent-isolation.md

# Enhanced Loop Hook — Agent Isolation Patch

Patches `src/agents/enhanced-loop-hook.ts` to extract the active agent's ID from the session key and pass it to `memory_inject`, so each agent's auto-injection is silently scoped to its own fact pool.

## What it does

- Imports `parseAgentSessionKey` from `session-key-utils`
- Adds `agentId` param to `injectMemoryContext()` (defaults to `"main"`)
- Appends `agent_id='<agentId>'` to the `mcporter` call args
- Extracts `agentId` from the session key at both injection call sites

## Apply

```bash
git apply references/enhanced-loop-hook-agent-isolation.md.patch
# or manually apply the diff below
```

## Diff

```diff
diff --git a/src/agents/enhanced-loop-hook.ts b/src/agents/enhanced-loop-hook.ts
index 3c16cf9b9..4fda9b04d 100644
--- a/src/agents/enhanced-loop-hook.ts
+++ b/src/agents/enhanced-loop-hook.ts
@@ -18,6 +18,7 @@ import { promisify } from "node:util";
 import { loadConfig } from "../config/config.js";
 import { emitAgentEvent } from "../infra/agent-events.js";
 import { createSubsystemLogger } from "../logging/subsystem.js";
+import { parseAgentSessionKey } from "../sessions/session-key-utils.js";
 import { resolveOpenClawAgentDir } from "./agent-paths.js";
 import { ensureAuthProfileStore } from "./auth-profiles.js";
 import { resolveApiKeyForProvider } from "./model-auth.js";
@@ -45,6 +46,7 @@ interface MemoryInjectResult {
 async function injectMemoryContext(
   query: string,
   config: EnhancedLoopConfig["memory"],
+  agentId: string = "main",
 ): Promise<string | null> {
   if (!config.autoInject) {
     log.debug("Memory injection disabled in config");
@@ -90,6 +92,7 @@ async function injectMemoryContext(
       `max_episodes:${config.maxEpisodes}`,
       `confidence_threshold:${config.episodeConfidenceThreshold}`,
       `include_relations:${config.includeRelations}`,
+      `agent_id='${agentId.replace(/'/g, "")}'`,
     ].join(" ");
 
     const cmd = `${mcporterPath} call surrealdb-memory.memory_inject ${args}`;
@@ -585,9 +588,13 @@ IMPORTANT: Update the step "status" values as you complete work. When you finish
         });
         if (config.memory?.autoInject && userGoal) {
           try {
-            const memoryContext = await injectMemoryContext(userGoal, config.memory);
+            const agentId = parseAgentSessionKey(sessionId)?.agentId ?? "main";
+            const memoryContext = await injectMemoryContext(userGoal, config.memory, agentId);
             if (memoryContext) {
-              log.info("Memory context injected into prompt", { length: memoryContext.length });
+              log.info("Memory context injected into prompt", {
+                length: memoryContext.length,
+                agentId,
+              });
               const existingPrompt = runParams.extraSystemPrompt || "";
               (runParams as { extraSystemPrompt?: string }).extraSystemPrompt =
                 existingPrompt + "\n\n" + memoryContext;
@@ -784,7 +791,12 @@ Current goal: ${userGoal}
       // Memory context injection from knowledge graph
       if (config.memory?.autoInject && userGoal) {
         try {
-          const memoryContext = await injectMemoryContext(userGoal, config.memory);
+          const sessionId =
+            (params as { sessionKey?: string; sessionId?: string }).sessionKey ??
+            (params as { sessionKey?: string; sessionId?: string }).sessionId ??
+            "default";
+          const agentId = parseAgentSessionKey(sessionId)?.agentId ?? "main";
+          const memoryContext = await injectMemoryContext(userGoal, config.memory, agentId);
           if (memoryContext) {
             const existingPrompt = runParams.extraSystemPrompt || "";
             (runParams as { extraSystemPrompt?: string }).extraSystemPrompt =
```

### references/surql-examples.md

# SurrealQL Query Examples

Quick reference for common knowledge graph queries.

## Basic CRUD

### Create Fact
```surql
CREATE fact CONTENT {
  content: "Charles prefers direct communication",
  embedding: [0.1, 0.2, ...],  -- 1536 dims
  source: "explicit",
  confidence: 0.9,
  tags: ["preference", "communication"]
};
```

### Read Fact
```surql
SELECT * FROM fact:abc123;

-- With effective confidence
SELECT *, fn::effective_confidence(id) AS eff_conf FROM fact:abc123;
```

### Update Fact
```surql
-- Boost confidence on confirmation
UPDATE fact:abc123 SET 
  confidence = math::min(1.0, confidence + 0.1),
  last_confirmed = time::now();

-- Add tag
UPDATE fact:abc123 SET tags += "important";
```

### Delete/Archive
```surql
-- Soft delete (archive)
UPDATE fact:abc123 SET archived = true;

-- Hard delete
DELETE fact:abc123;
```

## Relationships

### Create Support Edge
```surql
RELATE fact:supporter->relates_to->fact:supported SET 
  relationship = "supports",
  strength = 0.8,
  detection_method = "manual";
```

### Create Contradiction Edge
```surql
RELATE fact:new->relates_to->fact:old SET 
  relationship = "contradicts",
  strength = 0.7,
  detection_method = "pattern";
```

### Link Fact to Entity
```surql
RELATE fact:abc->mentions->entity:charles SET 
  role = "subject";
```

## Semantic Search

### Basic Vector Search
```surql
SELECT *,
  vector::similarity::cosine(embedding, $query_vec) AS similarity
FROM fact
WHERE archived = false
ORDER BY similarity DESC
LIMIT 10;
```

### Confidence-Weighted Search
```surql
SELECT *,
  vector::similarity::cosine(embedding, $query_vec) AS similarity,
  fn::effective_confidence(id) AS eff_conf,
  vector::similarity::cosine(embedding, $query_vec) * fn::effective_confidence(id) AS score
FROM fact
WHERE archived = false
  AND vector::similarity::cosine(embedding, $query_vec) > 0.5
ORDER BY score DESC
LIMIT 10;
```

### Search with Tag Filter
```surql
SELECT * FROM fact
WHERE archived = false
  AND "preference" IN tags
  AND vector::similarity::cosine(embedding, $query_vec) > 0.6
ORDER BY vector::similarity::cosine(embedding, $query_vec) DESC;
```

## Graph Traversal

### Get Supporting Facts
```surql
SELECT 
  in.content AS supporter_content,
  in.confidence AS supporter_conf,
  strength
FROM relates_to 
WHERE out = fact:target 
  AND relationship = "supports";
```

### Get Contradicting Facts
```surql
SELECT 
  in.content,
  in.confidence,
  strength,
  detected_at
FROM relates_to 
WHERE out = fact:target 
  AND relationship = "contradicts";
```

### Get All Related Facts (1 hop)
```surql
SELECT 
  <-relates_to<-fact AS supporters,
  ->relates_to->fact AS supported,
  ->mentions->entity AS entities
FROM fact:target;
```

### Find Facts About Entity
```surql
SELECT in.* FROM mentions WHERE out = entity:charles;
```

### Entity Co-occurrence
```surql
-- Find facts that mention both entities
SELECT * FROM fact WHERE 
  ->mentions->entity CONTAINS entity:charles
  AND ->mentions->entity CONTAINS entity:koda;
```

## Maintenance Queries

### Apply Time Decay
```surql
UPDATE fact SET 
  confidence = confidence * 0.95
WHERE last_accessed < time::now() - 30d
  AND archived = false;
```

### Find Pruning Candidates
```surql
SELECT id, content, fn::effective_confidence(id) AS eff_conf
FROM fact
WHERE fn::effective_confidence(id) < 0.3
  AND last_confirmed < time::now() - 30d
  AND archived = false;
```

### Prune Low-Confidence Facts
```surql
DELETE FROM fact 
WHERE fn::effective_confidence(id) < 0.2
  AND last_confirmed < time::now() - 30d;
```

### Find Near-Duplicates
```surql
-- For each fact, find others with >0.95 similarity
SELECT 
  id,
  content,
  (SELECT id, content, vector::similarity::cosine(embedding, $parent.embedding) AS sim
   FROM fact 
   WHERE id != $parent.id 
     AND vector::similarity::cosine(embedding, $parent.embedding) > 0.95
  ) AS duplicates
FROM fact
WHERE archived = false;
```

### Cleanup Orphans
```surql
-- Remove edges pointing to archived facts
DELETE FROM relates_to 
WHERE in.archived = true OR out.archived = true;

-- Remove mentions of archived facts
DELETE FROM mentions WHERE in.archived = true;

-- Remove entities with no mentions (after 30 days)
DELETE FROM entity 
WHERE count(<-mentions) = 0 
  AND created_at < time::now() - 30d;
```

## Statistics

### Basic Counts
```surql
SELECT 
  (SELECT count() FROM fact WHERE archived = false)[0].count AS facts,
  (SELECT count() FROM entity)[0].count AS entities,
  (SELECT count() FROM relates_to)[0].count AS relationships;
```

### Confidence Distribution
```surql
SELECT 
  count() AS total,
  math::mean(confidence) AS avg_conf,
  math::min(confidence) AS min_conf,
  math::max(confidence) AS max_conf
FROM fact
WHERE archived = false
GROUP ALL;
```

### Most Connected Entities
```surql
SELECT 
  name,
  type,
  count(<-mentions) AS mention_count
FROM entity
ORDER BY mention_count DESC
LIMIT 10;
```

### Facts by Source
```surql
SELECT source, count() AS count
FROM fact
WHERE archived = false
GROUP BY source;
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "surrealdb-knowledge-graph-memory",
  "displayName": "Self-improving Agent Memory Upgrade (SurrealDB)",
  "latest": {
    "version": "2.2.0",
    "publishedAt": 1771626828624,
    "commit": "https://github.com/openclaw/skills/commit/f1c5c75a380b669c05fb5db6528d420e5d087d81"
  },
  "history": [
    {
      "version": "2.0.0",
      "publishedAt": 1771463263363,
      "commit": "https://github.com/openclaw/skills/commit/0ddedf93fa418bcaff50f502760b47b5d147d76b"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771314945738,
      "commit": "https://github.com/openclaw/skills/commit/5d72fe55a3759880d5073bb7fbbf7865fcf4cb4d"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770820781680,
      "commit": "https://github.com/openclaw/skills/commit/dd55bea30804f908b04804dddcc3df8d4feb84b0"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770706651408,
      "commit": "https://github.com/openclaw/skills/commit/cf8ef372d530aa4746d2e9736d0a600eb4b9e0c9"
    }
  ]
}
```

### openclaw-integration/gateway/memory.ts

```typescript
import { spawn, exec } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";
import * as os from "node:os";
import { promisify } from "node:util";

import type { GatewayRequestHandlers } from "./types.js";

const execAsync = promisify(exec);

const SURREALDB_PORT = 8000;
const DATA_DIR = path.join(os.homedir(), ".openclaw", "memory");
const DB_FILE = path.join(DATA_DIR, "knowledge.db");

// Find skill directory (search common locations)
function findSkillDir(): string | null {
  const candidates = [
    path.join(os.homedir(), "openclaw", "skills", "surrealdb-memory"),
    path.join(os.homedir(), "openclaw", "skills", "surrealdb-memory"),
    path.join(os.homedir(), "openclaw-workspace", "skills", "surrealdb-memory"),
    path.join(os.homedir(), ".openclaw", "skills", "surrealdb-memory"),
  ];

  for (const dir of candidates) {
    if (fs.existsSync(path.join(dir, "SKILL.md"))) {
      return dir;
    }
  }
  return null;
}

function which(cmd: string): string | null {
  const paths = (process.env.PATH || "").split(path.delimiter);
  const extensions = process.platform === "win32" ? [".exe", ".cmd", ".bat", ""] : [""];

  for (const dir of paths) {
    for (const ext of extensions) {
      const fullPath = path.join(dir, cmd + ext);
      try {
        fs.accessSync(fullPath, fs.constants.X_OK);
        return fullPath;
      } catch {
        // Not found, continue
      }
    }
  }

  // Also check common install locations
  const extraPaths = [
    path.join(os.homedir(), ".surrealdb", "surreal"),
    "/usr/local/bin/surreal",
  ];

  for (const fullPath of extraPaths) {
    try {
      fs.accessSync(fullPath, fs.constants.X_OK);
      return fullPath;
    } catch {
      // Not found, continue
    }
  }

  return null;
}

async function checkSurrealDbInstalled(): Promise<{
  installed: boolean;
  path: string | null;
  version: string | null;
}> {
  const surrealPath = which("surreal");
  if (!surrealPath) {
    return { installed: false, path: null, version: null };
  }

  try {
    const { stdout } = await execAsync(`"${surrealPath}" version`, { timeout: 5000 });
    const version = stdout.trim().split("\n")[0] || "unknown";
    return { installed: true, path: surrealPath, version };
  } catch (e) {
    return { installed: true, path: surrealPath, version: `error: ${e}` };
  }
}

async function checkSurrealDbRunning(): Promise<{
  running: boolean;
  port: number;
  error?: string;
}> {
  try {
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 3000);

    const response = await fetch(`http://localhost:${SURREALDB_PORT}/health`, {
      signal: controller.signal,
    });
    clearTimeout(timeout);

    return { running: response.ok, port: SURREALDB_PORT };
  } catch (e) {
    return {
      running: false,
      port: SURREALDB_PORT,
      error: e instanceof Error ? e.message : String(e),
    };
  }
}

async function checkSchemaInitialized(): Promise<{
  initialized: boolean;
  error?: string;
}> {
  try {
    const surrealPath = which("surreal");
    if (!surrealPath) {
      return { initialized: false, error: "surreal not found" };
    }

    const { stdout } = await execAsync(
      `echo "INFO FOR DB;" | "${surrealPath}" sql --conn http://localhost:${SURREALDB_PORT} --user root --pass root --ns openclaw --db memory`,
      { timeout: 10000 }
    );

    const hasFact = stdout.includes("fact");
    return { initialized: hasFact };
  } catch (e) {
    return {
      initialized: false,
      error: e instanceof Error ? e.message : String(e),
    };
  }
}

function checkPythonDeps(): {
  ok: boolean;
  dependencies: Record<string, boolean>;
} {
  // For now, just check if Python is available
  const pythonPath = which("python3") || which("python");
  return {
    ok: !!pythonPath,
    dependencies: {
      python: !!pythonPath,
      surrealdb: false, // Would need to run pip list to check
      openai: false,
      yaml: false,
    },
  };
}

async function getFullHealth() {
  const [binary, server, schema] = await Promise.all([
    checkSurrealDbInstalled(),
    checkSurrealDbRunning(),
    checkSchemaInitialized(),
  ]);

  return {
    timestamp: new Date().toISOString(),
    surrealdb_binary: binary,
    surrealdb_server: server,
    schema,
    python_deps: checkPythonDeps(),
    data_dir: {
      path: DATA_DIR,
      exists: fs.existsSync(DATA_DIR),
    },
  };
}

async function getStats() {
  try {
    const surrealPath = which("surreal");
    if (!surrealPath) {
      return { error: "surreal not found" };
    }

    const queries = [
      "SELECT count() FROM fact WHERE archived = false GROUP ALL;",
      "SELECT count() FROM entity GROUP ALL;",
      "SELECT count() FROM relates_to GROUP ALL;",
      "SELECT count() FROM episode GROUP ALL;",
      "SELECT count() FROM fact WHERE archived = true GROUP ALL;",
      "SELECT math::mean(confidence) AS avg FROM fact WHERE archived = false GROUP ALL;",
    ].join("\n");

    const { stdout } = await execAsync(
      `echo "${queries}" | "${surrealPath}" sql --conn http://localhost:${SURREALDB_PORT} --user root --pass root --ns openclaw --db memory`,
      { timeout: 15000 }
    );

    // Parse the results (very basic parsing)
    const lines = stdout.split("\n").filter((l) => l.includes("count") || l.includes("avg"));

    // Default values
    let facts = 0,
      entities = 0,
      relationships = 0,
      episodes = 0,
      archived = 0,
      avg_confidence = 0;

    for (const line of lines) {
      const countMatch = line.match(/count:\s*(\d+)/);
      const avgMatch = line.match(/avg:\s*([\d.]+)/);

      if (countMatch) {
        const val = parseInt(countMatch[1], 10);
        if (facts === 0) facts = val;
        else if (entities === 0) entities = val;
        else if (relationships === 0) relationships = val;
        else if (episodes === 0) episodes = val;
        else if (archived === 0) archived = val;
      }
      if (avgMatch) {
        avg_confidence = parseFloat(avgMatch[1]);
      }
    }

    return {
      facts,
      entities,
      relationships,
      episodes,
      archived,
      avg_confidence,
      by_source: [],
    };
  } catch (e) {
    return { error: e instanceof Error ? e.message : String(e) };
  }
}

async function installSurrealDb(): Promise<{
  success: boolean;
  stdout?: string;
  stderr?: string;
  error?: string;
}> {
  try {
    const { stdout, stderr } = await execAsync(
      "curl -sSf https://install.surrealdb.com | sh",
      { timeout: 300000 }
    );
    return { success: true, stdout, stderr };
  } catch (e) {
    return {
      success: false,
      error: e instanceof Error ? e.message : String(e),
    };
  }
}

async function installPythonDeps(): Promise<{
  success: boolean;
  stdout?: string;
  stderr?: string;
  error?: string;
}> {
  try {
    const skillDir = findSkillDir();
    if (skillDir && fs.existsSync(path.join(skillDir, ".venv"))) {
      // Use existing venv
      const { stdout, stderr } = await execAsync(
        `source "${path.join(skillDir, ".venv", "bin", "activate")}" && pip install surrealdb openai pyyaml`,
        { timeout: 120000, shell: "/bin/bash" }
      );
      return { success: true, stdout, stderr };
    }

    // Try pip with --user
    const { stdout, stderr } = await execAsync(
      "pip3 install --user surrealdb openai pyyaml || pip install --user surrealdb openai pyyaml",
      { timeout: 120000, shell: "/bin/bash" }
    );
    return { success: true, stdout, stderr };
  } catch (e) {
    return {
      success: false,
      error: e instanceof Error ? e.message : String(e),
    };
  }
}

async function startSurrealDb(): Promise<{
  success: boolean;
  pid?: number;
  error?: string;
}> {
  try {
    // Ensure data dir exists
    fs.mkdirSync(DATA_DIR, { recursive: true });

    const surrealPath = which("surreal") || path.join(os.homedir(), ".surrealdb", "surreal");

    const child = spawn(
      surrealPath,
      ["start", "--bind", "127.0.0.1:8000", "--user", "root", "--pass", "root", `file:${DB_FILE}`],
      {
        detached: true,
        stdio: "ignore",
      }
    );

    child.unref();

    // Wait a bit for startup
    await new Promise((r) => setTimeout(r, 3000));

    // Check if it started
    const running = await checkSurrealDbRunning();
    if (running.running) {
      return { success: true, pid: child.pid };
    }

    return { success: false, error: "Server did not start" };
  } catch (e) {
    return {
      success: false,
      error: e instanceof Error ? e.message : String(e),
    };
  }
}

async function initSchema(): Promise<{
  success: boolean;
  stdout?: string;
  stderr?: string;
  error?: string;
}> {
  try {
    const skillDir = findSkillDir();
    if (!skillDir) {
      return { success: false, error: "surrealdb-memory skill not found" };
    }

    // Try v2 schema first, fall back to v1
    let schemaFile = path.join(skillDir, "scripts", "schema-v2.sql");
    if (!fs.existsSync(schemaFile)) {
      schemaFile = path.join(skillDir, "scripts", "schema.sql");
    }
    if (!fs.existsSync(schemaFile)) {
      return { success: false, error: "schema file not found" };
    }

    const surrealPath = which("surreal") || path.join(os.homedir(), ".surrealdb", "surreal");

    try {
      const { stdout, stderr } = await execAsync(
        `"${surrealPath}" import --conn http://localhost:${SURREALDB_PORT} --user root --pass root --ns openclaw --db memory "${schemaFile}"`,
        { timeout: 30000 }
      );
      return { success: true, stdout, stderr };
    } catch (importError) {
      // If import fails due to existing tables, try the Python migration for v2
      const migrateScript = path.join(skillDir, "scripts", "migrate-v2.py");
      if (fs.existsSync(migrateScript)) {
        const venvPython = path.join(skillDir, ".venv", "bin", "python3");
        const pythonCmd = fs.existsSync(venvPython) ? venvPython : "python3";
        try {
          const { stdout: migrateOut } = await execAsync(`"${pythonCmd}" "${migrateScript}"`, { timeout: 60000 });
          return { success: true, stdout: migrateOut };
        } catch {
          // Fall through to schema check
        }
      }
      
      // Check if schema is actually there
      const checkResult = await checkSchemaInitialized();
      if (checkResult.initialized) {
        return { success: true, stdout: "Schema already initialized" };
      }
      throw importError;
    }
  } catch (e) {
    const errorMsg = e instanceof Error ? e.message : String(e);
    // Consider "already exists" as success
    if (errorMsg.includes("already exists")) {
      return { success: true, stdout: "Schema already exists" };
    }
    return {
      success: false,
      error: errorMsg,
    };
  }
}

async function autoRepair(): Promise<{
  success: boolean;
  steps: Array<{ step: string; result: unknown }>;
}> {
  const steps: Array<{ step: string; result: unknown }> = [];

  // 1. Check/install binary
  const binary = await checkSurrealDbInstalled();
  if (!binary.installed) {
    steps.push({ step: "install_binary", result: await installSurrealDb() });
  } else {
    steps.push({ step: "install_binary", result: { skipped: true, reason: "already installed" } });
  }

  // 2. Check/start server
  const server = await checkSurrealDbRunning();
  if (!server.running) {
    steps.push({ step: "start_server", result: await startSurrealDb() });
    await new Promise((r) => setTimeout(r, 2000));
  } else {
    steps.push({ step: "start_server", result: { skipped: true, reason: "already running" } });
  }

  // 3. Check/init schema
  const schema = await checkSchemaInitialized();
  if (!schema.initialized) {
    steps.push({ step: "init_schema", result: await initSchema() });
  } else {
    steps.push({ step: "init_schema", result: { skipped: true, reason: "already initialized" } });
  }

  // Final health check
  const finalHealth = await getFullHealth();
  const success =
    finalHealth.surrealdb_binary.installed &&
    finalHealth.surrealdb_server.running &&
    finalHealth.schema.initialized;

  return { success, steps };
}

async function runMaintenance(
  operation: string
): Promise<{ success: boolean; [key: string]: unknown }> {
  try {
    const surrealPath = which("surreal");
    if (!surrealPath) {
      return { success: false, error: "surreal not found" };
    }

    let query = "";
    switch (operation) {
      case "decay":
        query =
          "UPDATE fact SET confidence = confidence * 0.95 WHERE last_accessed < time::now() - 30d AND archived = false;";
        break;
      case "prune":
        query =
          "DELETE FROM fact WHERE confidence < 0.2 AND last_confirmed < time::now() - 30d;";
        break;
      case "full":
        query = `
          UPDATE fact SET confidence = confidence * 0.95 WHERE last_accessed < time::now() - 30d AND archived = false;
          DELETE FROM fact WHERE confidence < 0.2 AND last_confirmed < time::now() - 30d;
        `;
        break;
      default:
        return { success: false, error: `Unknown operation: ${operation}` };
    }

    const { stdout } = await execAsync(
      `echo "${query}" | "${surrealPath}" sql --conn http://localhost:${SURREALDB_PORT} --user root --pass root --ns openclaw --db memory`,
      { timeout: 60000 }
    );

    return { success: true, operation, output: stdout };
  } catch (e) {
    return {
      success: false,
      error: e instanceof Error ? e.message : String(e),
    };
  }
}

export const memoryHandlers: GatewayRequestHandlers = {
  "memory.health": async ({ respond }) => {
    try {
      const health = await getFullHealth();
      respond(true, health, undefined);
    } catch (e) {
      respond(true, { error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.stats": async ({ respond }) => {
    try {
      const stats = await getStats();
      respond(true, stats, undefined);
    } catch (e) {
      respond(true, { error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.repair": async ({ respond }) => {
    try {
      const result = await autoRepair();
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.install.binary": async ({ respond }) => {
    try {
      const result = await installSurrealDb();
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.install.python": async ({ respond }) => {
    try {
      const result = await installPythonDeps();
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.install.start": async ({ respond }) => {
    try {
      const result = await startSurrealDb();
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.install.schema": async ({ respond }) => {
    try {
      const result = await initSchema();
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.maintenance": async ({ params, respond }) => {
    try {
      const operation = (params as { operation?: string })?.operation || "full";
      const result = await runMaintenance(operation);
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.activity": async ({ respond }) => {
    try {
      // Return recent memory activity (extractions, queries, etc.)
      // For now, return empty activity until we implement activity tracking
      respond(true, {
        recentExtractions: [],
        recentQueries: [],
        lastExtraction: null,
        lastQuery: null,
      }, undefined);
    } catch (e) {
      respond(true, { error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.extractionProgress": async ({ respond }) => {
    try {
      // Check for extraction progress file
      const progressFile = path.join(DATA_DIR, "extraction-progress.json");
      if (fs.existsSync(progressFile)) {
        const data = JSON.parse(fs.readFileSync(progressFile, "utf-8"));
        // Add running flag based on phase
        const running = data.phase !== "complete";
        respond(true, { ...data, running }, undefined);
      } else {
        respond(true, { running: false }, undefined);
      }
    } catch (e) {
      respond(true, { running: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "memory.runExtraction": async ({ params, respond }) => {
    try {
      console.log("[memory.runExtraction] params:", JSON.stringify(params));
      const { full = false, reconcile = false, relations = false } = params as { 
        full?: boolean; 
        reconcile?: boolean;
        relations?: boolean;
      };
      console.log("[memory.runExtraction] parsed: full=", full, "reconcile=", reconcile, "relations=", relations);
      const skillDir = findSkillDir();
      if (!skillDir) {
        respond(true, { success: false, error: "surrealdb-memory skill not found" }, undefined);
        return;
      }

      const script = path.join(skillDir, "scripts", "extract-knowledge.py");
      if (!fs.existsSync(script)) {
        respond(true, { success: false, error: "extract-knowledge.py not found" }, undefined);
        return;
      }

      const venvPython = path.join(skillDir, ".venv", "bin", "python3");
      const pythonCmd = fs.existsSync(venvPython) ? venvPython : "python3";
      
      // Build command based on operation type
      let command: string;
      if (relations) {
        command = `"${pythonCmd}" "${script}" discover-relations`;
      } else if (reconcile) {
        command = `"${pythonCmd}" "${script}" reconcile`;
      } else {
        command = `"${pythonCmd}" "${script}" extract${full ? " --full" : ""}`;
      }

      const { stdout, stderr } = await execAsync(command, { timeout: 300000, cwd: skillDir });

      respond(true, { success: true, output: stdout, stderr, _debug: { command, relations, reconcile, full } }, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },
};
```

### openclaw-integration/ui/memory-controller.ts

```typescript
import type { GatewayBrowserClient } from "../gateway";
import type { MemoryHealthStatus, MemoryStats } from "../views/memory";

export type ExtractionProgress = {
  running: boolean;
  phase?: string;
  current?: number;
  total?: number;
  percent?: number;
  message?: string;
  detail?: string;
  error?: string;
};

export type MemoryState = {
  client: GatewayBrowserClient | null;
  connected: boolean;
  memoryLoading: boolean;
  memoryHealth: MemoryHealthStatus | null;
  memoryStats: MemoryStats | null;
  memoryError: string | null;
  memoryMaintenanceLog: string | null;
  memoryInstallLog: string | null;
  memoryExtractionLog: string | null;
  memoryExtractionProgress: ExtractionProgress | null;
  memoryBusyAction: string | null;
  _progressPollInterval?: ReturnType<typeof setInterval>;
};

function getErrorMessage(err: unknown) {
  if (err instanceof Error) return err.message;
  return String(err);
}

export async function loadMemoryStatus(state: MemoryState) {
  if (!state.client || !state.connected) return;
  if (state.memoryLoading) return;

  state.memoryLoading = true;
  state.memoryError = null;

  try {
    // Load health status
    const healthRes = (await state.client.request("memory.health", {})) as
      | MemoryHealthStatus
      | { error: string }
      | undefined;

    if (healthRes && "error" in healthRes) {
      state.memoryError = healthRes.error;
    } else if (healthRes) {
      state.memoryHealth = healthRes;
    }

    // Load stats if server is running
    if (state.memoryHealth?.surrealdb_server?.running) {
      const statsRes = (await state.client.request("memory.stats", {})) as
        | MemoryStats
        | { error: string }
        | undefined;

      if (statsRes && "error" in statsRes) {
        state.memoryStats = { ...statsRes, facts: 0, entities: 0, relationships: 0, archived: 0, avg_confidence: 0, by_source: [] } as MemoryStats;
      } else if (statsRes) {
        state.memoryStats = statsRes;
      }
    }
  } catch (err) {
    state.memoryError = getErrorMessage(err);
  } finally {
    state.memoryLoading = false;
  }
}

export async function autoRepairMemory(state: MemoryState) {
  if (!state.client || !state.connected) return;
  if (state.memoryBusyAction) return;

  state.memoryBusyAction = "repair";
  state.memoryError = null;
  state.memoryInstallLog = null;

  try {
    const result = (await state.client.request("memory.repair", {
      timeoutMs: 120000,
    })) as { success: boolean; steps: unknown[]; error?: string } | undefined;

    if (result) {
      state.memoryInstallLog = JSON.stringify(result, null, 2);
      if (!result.success && result.error) {
        state.memoryError = result.error;
      }
    }

    // Refresh status
    await loadMemoryStatus(state);
  } catch (err) {
    state.memoryError = getErrorMessage(err);
  } finally {
    state.memoryBusyAction = null;
  }
}

export async function installMemoryBinary(state: MemoryState) {
  if (!state.client || !state.connected) return;
  if (state.memoryBusyAction) return;

  state.memoryBusyAction = "binary";
  state.memoryInstallLog = null;

  try {
    const result = (await state.client.request("memory.install.binary", {
      timeoutMs: 120000,
    })) as { success: boolean; stdout?: string; stderr?: string; error?: string } | undefined;

    if (result) {
      state.memoryInstallLog = result.stdout || result.stderr || result.error || JSON.stringify(result);
    }

    await loadMemoryStatus(state);
  } catch (err) {
    state.memoryError = getErrorMessage(err);
  } finally {
    state.memoryBusyAction = null;
  }
}

export async function installMemoryPython(state: MemoryState) {
  if (!state.client || !state.connected) return;
  if (state.memoryBusyAction) return;

  state.memoryBusyAction = "python";
  state.memoryInstallLog = null;

  try {
    const result = (await state.client.request("memory.install.python", {
      timeoutMs: 120000,
    })) as { success: boolean; stdout?: string; stderr?: string; error?: string } | undefined;

    if (result) {
      state.memoryInstallLog = result.stdout || result.stderr || result.error || JSON.stringify(result);
    }

    await loadMemoryStatus(state);
  } catch (err) {
    state.memoryError = getErrorMessage(err);
  } finally {
    state.memoryBusyAction = null;
  }
}

export async function startMemoryServer(state: MemoryState) {
  if (!state.client || !state.connected) return;
  if (state.memoryBusyAction) return;

  state.memoryBusyAction = "start";
  state.memoryInstallLog = null;

  try {
    const result = (await state.client.request("memory.install.start", {
      timeoutMs: 30000,
    })) as { success: boolean; pid?: number; error?: string } | undefined;

    if (result) {
      state.memoryInstallLog = JSON.stringify(result, null, 2);
    }

    // Wait a moment for server to start
    await new Promise((r) => setTimeout(r, 2000));
    await loadMemoryStatus(state);
  } catch (err) {
    state.memoryError = getErrorMessage(err);
  } finally {
    state.memoryBusyAction = null;
  }
}

export async function initMemorySchema(state: MemoryState) {
  if (!state.client || !state.connected) return;
  if (state.memoryBusyAction) return;

  state.memoryBusyAction = "schema";
  state.memoryInstallLog = null;

  try {
    const result = (await state.client.request("memory.install.schema", {
      timeoutMs: 30000,
    })) as { success: boolean; stdout?: string; stderr?: string; error?: string } | undefined;

    if (result) {
      state.memoryInstallLog = result.stdout || result.stderr || result.error || JSON.stringify(result);
    }

    await loadMemoryStatus(state);
  } catch (err) {
    state.memoryError = getErrorMessage(err);
  } finally {
    state.memoryBusyAction = null;
  }
}

export async function runMemoryMaintenance(
  state: MemoryState,
  operation: "decay" | "prune" | "full"
) {
  if (!state.client || !state.connected) return;
  if (state.memoryBusyAction) return;

  state.memoryBusyAction = operation;
  state.memoryMaintenanceLog = null;

  try {
    const result = (await state.client.request("memory.maintenance", {
      operation,
      timeoutMs: 60000,
    })) as { success: boolean; [key: string]: unknown } | undefined;

    if (result) {
      state.memoryMaintenanceLog = JSON.stringify(result, null, 2);
    }

    await loadMemoryStatus(state);
  } catch (err) {
    state.memoryError = getErrorMessage(err);
  } finally {
    state.memoryBusyAction = null;
  }
}

export async function pollExtractionProgress(state: MemoryState) {
  if (!state.client || !state.connected) return;
  
  try {
    const result = (await state.client.request("memory.extractionProgress", {})) as ExtractionProgress | undefined;
    if (result) {
      state.memoryExtractionProgress = result;
      
      // If completed, stop polling and refresh stats
      if (!result.running && state._progressPollInterval) {
        clearInterval(state._progressPollInterval);
        state._progressPollInterval = undefined;
        await loadMemoryStatus(state);
      }
    }
  } catch {
    // Ignore polling errors
  }
}

function startProgressPolling(state: MemoryState) {
  // Clear any existing interval
  if (state._progressPollInterval) {
    clearInterval(state._progressPollInterval);
  }
  
  // Poll every 500ms
  state._progressPollInterval = setInterval(() => {
    pollExtractionProgress(state);
  }, 500);
  
  // Initial poll
  pollExtractionProgress(state);
}

function stopProgressPolling(state: MemoryState) {
  if (state._progressPollInterval) {
    clearInterval(state._progressPollInterval);
    state._progressPollInterval = undefined;
  }
}

export async function runMemoryExtraction(
  state: MemoryState,
  operation: "extract" | "relations" | "full"
) {
  if (!state.client || !state.connected) return;
  if (state.memoryBusyAction) return;

  const actionName = operation === "relations" ? "relations" : operation === "full" ? "full-extract" : "extract";
  state.memoryBusyAction = actionName;
  state.memoryExtractionLog = null;
  state.memoryExtractionProgress = { running: true, phase: "starting", percent: 0, message: "Starting..." };

  // Start polling for progress
  startProgressPolling(state);

  try {
    const params: { full?: boolean; reconcile?: boolean; relations?: boolean; timeoutMs: number } = {
      timeoutMs: 300000, // 5 minutes - extraction can take a while
    };

    if (operation === "extract") {
      // Just extract changed files
    } else if (operation === "relations") {
      params.relations = true;
    } else if (operation === "full") {
      params.full = true;
    }

    const result = (await state.client.request("memory.runExtraction", params)) as 
      | { success: boolean; output?: string; stderr?: string; error?: string }
      | undefined;

    if (result) {
      if (result.success) {
        state.memoryExtractionLog = result.output || "Extraction completed successfully";
      } else {
        state.memoryExtractionLog = result.error || result.stderr || "Extraction failed";
        state.memoryError = result.error || "Extraction failed";
      }
    }

    await loadMemoryStatus(state);
  } catch (err) {
    state.memoryError = getErrorMessage(err);
    state.memoryExtractionLog = getErrorMessage(err);
  } finally {
    stopProgressPolling(state);
    state.memoryBusyAction = null;
    state.memoryExtractionProgress = null;
  }
}
```

### openclaw-integration/ui/memory-view.ts

```typescript
import { html, nothing } from "lit";

export type MemoryHealthStatus = {
  surrealdb_binary: {
    installed: boolean;
    path: string | null;
    version: string | null;
  };
  surrealdb_server: {
    running: boolean;
    port: number;
    error?: string;
  };
  schema: {
    initialized: boolean;
    error?: string;
  };
  python_deps: {
    ok: boolean;
    dependencies: Record<string, boolean>;
  };
  data_dir: {
    path: string;
    exists: boolean;
  };
};

export type MemoryStats = {
  facts: number;
  entities: number;
  relationships: number;
  archived: number;
  avg_confidence: number;
  by_source: Array<{ source: string; count: number }>;
  error?: string;
};

export type ExtractionProgress = {
  running: boolean;
  phase?: string;
  current?: number;
  total?: number;
  percent?: number;
  message?: string;
  detail?: string;
};

export type MemoryProps = {
  loading: boolean;
  health: MemoryHealthStatus | null;
  stats: MemoryStats | null;
  error: string | null;
  maintenanceLog: string | null;
  installLog: string | null;
  extractionLog: string | null;
  extractionProgress: ExtractionProgress | null;
  busyAction: string | null;
  onRefresh: () => void;
  onAutoRepair: () => void;
  onInstallBinary: () => void;
  onInstallPython: () => void;
  onStartServer: () => void;
  onInitSchema: () => void;
  onRunMaintenance: (op: "decay" | "prune" | "full") => void;
  onRunExtraction: (op: "extract" | "relations" | "full") => void;
};

function isExtractionRunning(props: MemoryProps): boolean {
  return props.extractionProgress?.running || 
         props.busyAction === "extract" || 
         props.busyAction === "relations" || 
         props.busyAction === "full-extract";
}

function getExtractionLabel(busyAction: string | null): string {
  switch (busyAction) {
    case "extract": return "Extracting facts...";
    case "relations": return "Discovering relationships...";
    case "full-extract": return "Running full sync...";
    default: return "Processing...";
  }
}

export function renderMemory(props: MemoryProps) {
  const isHealthy = props.health?.surrealdb_server?.running && 
                    props.health?.schema?.initialized && 
                    props.health?.python_deps?.ok;

  return html`
    <style>
      .memory-page {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 20px;
        max-width: 1400px;
      }
      @media (max-width: 1000px) {
        .memory-page { grid-template-columns: 1fr; }
      }
      .memory-column {
        display: flex;
        flex-direction: column;
        gap: 16px;
      }
      .memory-header {
        grid-column: 1 / -1;
      }
      .stat-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 12px;
      }
      .stat-box {
        background: var(--bg-tertiary, #161b22);
        border-radius: 8px;
        padding: 16px 12px;
        text-align: center;
      }
      .stat-value {
        font-size: 32px;
        font-weight: 700;
        line-height: 1.2;
      }
      .stat-label {
        font-size: 11px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: var(--text-muted);
        margin-top: 4px;
      }
      .health-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 0;
        border-bottom: 1px solid var(--border-color, #30363d);
      }
      .health-row:last-child { border-bottom: none; }
      .health-label { font-weight: 500; }
      .health-detail {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 12px;
        color: var(--text-muted);
      }
      .health-badge {
        width: 20px;
        height: 20px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 11px;
        font-weight: 600;
      }
      .health-badge.ok { background: var(--success-color, #238636); color: white; }
      .health-badge.warn { background: var(--warning-color, #9e6a03); color: white; }
      .tool-section {
        padding: 16px 0;
        border-bottom: 1px solid var(--border-color, #30363d);
      }
      .tool-section:last-child { border-bottom: none; }
      .tool-title {
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 6px;
      }
      .tool-desc {
        font-size: 12px;
        color: var(--text-muted);
        margin-bottom: 12px;
      }
      .tool-buttons {
        display: flex;
        gap: 8px;
        flex-wrap: wrap;
      }
      .confidence-bar {
        margin-top: 16px;
        background: var(--bg-tertiary, #161b22);
        border-radius: 8px;
        padding: 14px 16px;
      }
      .confidence-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
      }
      .confidence-label { font-size: 13px; color: var(--text-muted); }
      .confidence-value { font-size: 24px; font-weight: 700; }
      .confidence-track {
        height: 6px;
        background: var(--border-color, #30363d);
        border-radius: 3px;
        overflow: hidden;
      }
      .confidence-fill {
        height: 100%;
        border-radius: 3px;
        transition: width 0.3s ease;
      }
      .log-output {
        background: var(--bg-tertiary, #0d1117);
        padding: 12px;
        border-radius: 6px;
        font-size: 11px;
        font-family: monospace;
        overflow-x: auto;
        max-height: 120px;
        overflow-y: auto;
        margin-top: 12px;
        white-space: pre-wrap;
        word-break: break-word;
      }
      .section-collapsed .tool-section { display: none; }
      .section-collapsed .collapse-toggle::after { content: "▸ Show"; }
      .collapse-toggle {
        font-size: 11px;
        color: var(--text-muted);
        cursor: pointer;
        padding: 4px 8px;
        border-radius: 4px;
        background: var(--bg-tertiary);
      }
      .collapse-toggle:hover { background: var(--border-color); }
      .sources-list {
        margin-top: 12px;
        font-size: 12px;
      }
      .source-row {
        display: flex;
        justify-content: space-between;
        padding: 4px 0;
        color: var(--text-muted);
      }
      @keyframes progress-pulse {
        0%, 100% { opacity: 1; width: 5%; }
        50% { opacity: 0.7; width: 25%; }
      }
    </style>

    <div class="memory-page">
      <!-- Header -->
      <section class="card memory-header">
        <div class="row" style="justify-content: space-between; align-items: center;">
          <div>
            <div class="card-title" style="display: flex; align-items: center; gap: 8px;">
              🧠 Knowledge Graph Memory
              ${isHealthy 
                ? html`<span class="chip chip-ok" style="font-size: 11px;">Online</span>`
                : html`<span class="chip chip-warn" style="font-size: 11px;">Setup Required</span>`
              }
            </div>
            <div class="card-sub">SurrealDB-powered semantic memory with confidence scoring and graph relationships.</div>
          </div>
          <div class="row" style="gap: 8px;">
            <button class="btn" ?disabled=${props.loading || props.busyAction !== null} @click=${props.onRefresh}>
              ${props.loading ? "Loading…" : "↻ Refresh"}
            </button>
            ${!isHealthy ? html`
              <button class="btn primary" ?disabled=${props.busyAction !== null} @click=${props.onAutoRepair}>
                ${props.busyAction === "repair" ? "Repairing…" : "🔧 Auto-Repair"}
              </button>
            ` : nothing}
          </div>
        </div>
        ${props.error ? html`<div class="callout danger" style="margin-top: 12px;">${props.error}</div>` : nothing}
      </section>

      <!-- Left Column: Dashboard -->
      <div class="memory-column">
        ${renderDashboard(props)}
      </div>

      <!-- Right Column: Operations -->
      <div class="memory-column">
        ${renderOperations(props)}
      </div>
    </div>
  `;
}

function renderDashboard(props: MemoryProps) {
  const stats = props.stats;
  const health = props.health;
  const isActive = health?.surrealdb_server?.running ?? false;
  const hasData = stats && !stats.error;
  const displayStats = hasData ? stats : { facts: 0, entities: 0, relationships: 0, archived: 0, avg_confidence: 0, by_source: [] };

  return html`
    <section class="card">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px;">
        <div class="card-title">📊 Dashboard</div>
        ${isActive
          ? html`<a href="http://localhost:8000" target="_blank" class="btn small" title="Open SurrealDB Studio">🔗 DB Studio</a>`
          : nothing
        }
      </div>

      <!-- Stats Grid -->
      <div class="stat-grid">
        <div class="stat-box">
          <div class="stat-value" style="color: ${isActive ? 'var(--primary-color, #58a6ff)' : 'var(--text-muted)'};">
            ${displayStats.facts}
          </div>
          <div class="stat-label">Facts</div>
        </div>
        <div class="stat-box">
          <div class="stat-value" style="color: ${isActive ? 'var(--success-color, #3fb950)' : 'var(--text-muted)'};">
            ${displayStats.entities}
          </div>
          <div class="stat-label">Entities</div>
        </div>
        <div class="stat-box">
          <div class="stat-value" style="color: ${isActive ? 'var(--warning-color, #d29922)' : 'var(--text-muted)'};">
            ${displayStats.relationships}
          </div>
          <div class="stat-label">Relations</div>
        </div>
        <div class="stat-box">
          <div class="stat-value" style="color: var(--text-muted);">
            ${displayStats.archived}
          </div>
          <div class="stat-label">Archived</div>
        </div>
      </div>

      <!-- Confidence Bar -->
      <div class="confidence-bar">
        <div class="confidence-header">
          <span class="confidence-label">Average Confidence</span>
          <span class="confidence-value">${displayStats.avg_confidence.toFixed(2)}</span>
        </div>
        <div class="confidence-track">
          <div class="confidence-fill" style="width: ${displayStats.avg_confidence * 100}%; background: ${isActive ? 'var(--primary-color, #58a6ff)' : 'var(--text-muted)'};"></div>
        </div>
      </div>

      <!-- Sources -->
      ${hasData && displayStats.by_source && displayStats.by_source.length > 0 ? html`
        <div class="sources-list">
          <div style="font-size: 12px; color: var(--text-muted); margin-bottom: 6px;">By Source</div>
          ${displayStats.by_source.slice(0, 5).map(s => html`
            <div class="source-row">
              <span>${s.source}</span>
              <span class="chip" style="font-size: 10px;">${s.count}</span>
            </div>
          `)}
        </div>
      ` : nothing}
    </section>

    <!-- Health Status -->
    <section class="card">
      <div class="card-title" style="margin-bottom: 12px;">🏥 System Health</div>
      
      <div class="health-row">
        <span class="health-label">SurrealDB</span>
        <div class="health-detail">
          <span>${health?.surrealdb_binary?.installed ? (health.surrealdb_binary.version || 'Installed') : 'Not installed'}</span>
          <div class="health-badge ${health?.surrealdb_binary?.installed ? 'ok' : 'warn'}">
            ${health?.surrealdb_binary?.installed ? '✓' : '✗'}
          </div>
        </div>
      </div>

      <div class="health-row">
        <span class="health-label">Database</span>
        <div class="health-detail">
          <span>${health?.surrealdb_server?.running ? `Port ${health.surrealdb_server.port}` : 'Offline'}</span>
          <div class="health-badge ${health?.surrealdb_server?.running ? 'ok' : 'warn'}">
            ${health?.surrealdb_server?.running ? '✓' : '✗'}
          </div>
        </div>
      </div>

      <div class="health-row">
        <span class="health-label">Schema</span>
        <div class="health-detail">
          <span>${health?.schema?.initialized ? 'Ready' : 'Not initialized'}</span>
          <div class="health-badge ${health?.schema?.initialized ? 'ok' : 'warn'}">
            ${health?.schema?.initialized ? '✓' : '✗'}
          </div>
        </div>
      </div>

      <div class="health-row">
        <span class="health-label">Python</span>
        <div class="health-detail">
          <span>${health?.python_deps?.ok ? 'All deps' : 'Missing'}</span>
          <div class="health-badge ${health?.python_deps?.ok ? 'ok' : 'warn'}">
            ${health?.python_deps?.ok ? '✓' : '✗'}
          </div>
        </div>
      </div>
    </section>
  `;
}

function renderOperations(props: MemoryProps) {
  const isServerRunning = props.health?.surrealdb_server?.running ?? false;
  const hasPythonDeps = props.health?.python_deps?.ok ?? false;
  const canRunTools = isServerRunning && hasPythonDeps;
  const isHealthy = canRunTools && props.health?.schema?.initialized;

  return html`
    <section class="card">
      <div class="card-title" style="margin-bottom: 4px;">🛠️ Operations</div>
      
      <!-- Extraction Tools -->
      <div class="tool-section">
        <div class="tool-title">📥 Knowledge Extraction</div>
        <div class="tool-desc">Extract facts from MEMORY.md and memory/*.md files using AI.</div>
        
        ${isExtractionRunning(props) ? html`
          <!-- Progress Bar -->
          <div class="progress-container" style="margin: 12px 0;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
              <span style="font-size: 12px; font-weight: 500;">
                ${props.extractionProgress?.message || getExtractionLabel(props.busyAction)}
              </span>
              <span style="font-size: 12px; color: var(--text-muted);">
                ${props.extractionProgress?.percent != null ? `${Math.round(props.extractionProgress.percent)}%` : ''}
                ${props.extractionProgress?.current != null && props.extractionProgress?.total != null 
                  ? `(${props.extractionProgress.current}/${props.extractionProgress.total})` 
                  : ''}
              </span>
            </div>
            <div style="height: 8px; background: var(--border-color, #30363d); border-radius: 4px; overflow: hidden;">
              <div class="progress-bar-fill" style="
                height: 100%; 
                width: ${props.extractionProgress?.percent ?? 5}%; 
                background: linear-gradient(90deg, var(--primary-color, #58a6ff), var(--success-color, #3fb950));
                border-radius: 4px;
                transition: width 0.3s ease;
                ${!props.extractionProgress?.percent ? 'animation: progress-pulse 1.5s ease-in-out infinite;' : ''}
              "></div>
            </div>
            ${props.extractionProgress?.detail ? html`
              <div style="font-size: 11px; color: var(--text-muted); margin-top: 4px;">
                ${props.extractionProgress.detail}
              </div>
            ` : nothing}
          </div>
        ` : html`
          <div class="tool-buttons">
            <button class="btn" ?disabled=${!canRunTools || props.busyAction !== null}
              @click=${() => props.onRunExtraction("extract")}
              title="Extract new/changed facts">
              Extract Changes
            </button>
            <button class="btn" ?disabled=${!canRunTools || props.busyAction !== null}
              @click=${() => props.onRunExtraction("relations")}
              title="Discover relationships between facts">
              Find Relations
            </button>
            <button class="btn primary" ?disabled=${!canRunTools || props.busyAction !== null}
              @click=${() => props.onRunExtraction("full")}
              title="Full extraction + relation discovery">
              Full Sync
            </button>
          </div>
        `}
        
        ${!canRunTools && !isExtractionRunning(props) ? html`
          <div style="font-size: 11px; color: var(--warning-color); margin-top: 8px;">
            ⚠️ Database and Python deps required
          </div>
        ` : nothing}
        ${props.extractionLog && !isExtractionRunning(props) ? html`<div class="log-output">${props.extractionLog}</div>` : nothing}
      </div>

      <!-- Maintenance -->
      <div class="tool-section">
        <div class="tool-title">🔧 Maintenance</div>
        <div class="tool-desc">Apply confidence decay and prune low-quality facts.</div>
        <div class="tool-buttons">
          <button class="btn" ?disabled=${!isServerRunning || props.busyAction !== null}
            @click=${() => props.onRunMaintenance("decay")}>
            ${props.busyAction === "decay" ? "Running…" : "Apply Decay"}
          </button>
          <button class="btn" ?disabled=${!isServerRunning || props.busyAction !== null}
            @click=${() => props.onRunMaintenance("prune")}>
            ${props.busyAction === "prune" ? "Running…" : "Prune Stale"}
          </button>
          <button class="btn" ?disabled=${!isServerRunning || props.busyAction !== null}
            @click=${() => props.onRunMaintenance("full")}>
            ${props.busyAction === "full" ? "Running…" : "Full Sweep"}
          </button>
        </div>
        ${props.maintenanceLog ? html`<div class="log-output">${props.maintenanceLog}</div>` : nothing}
      </div>

      <!-- Installation (only show if not healthy) -->
      ${!isHealthy ? html`
        <div class="tool-section">
          <div class="tool-title">📦 Setup</div>
          <div class="tool-desc">Manual installation if auto-repair doesn't work.</div>
          <div class="tool-buttons">
            <button class="btn small" ?disabled=${props.busyAction !== null} @click=${props.onInstallBinary}>
              ${props.busyAction === "binary" ? "…" : "Install DB"}
            </button>
            <button class="btn small" ?disabled=${props.busyAction !== null} @click=${props.onInstallPython}>
              ${props.busyAction === "python" ? "…" : "Python Deps"}
            </button>
            <button class="btn small" ?disabled=${props.busyAction !== null} @click=${props.onStartServer}>
              ${props.busyAction === "start" ? "…" : "Start Server"}
            </button>
            <button class="btn small" ?disabled=${props.busyAction !== null} @click=${props.onInitSchema}>
              ${props.busyAction === "schema" ? "…" : "Init Schema"}
            </button>
          </div>
          ${props.installLog ? html`<div class="log-output">${props.installLog}</div>` : nothing}
        </div>
      ` : nothing}
    </section>

    <!-- Quick Tips -->
    <section class="card" style="background: var(--bg-tertiary, #161b22);">
      <div style="font-size: 13px; font-weight: 600; margin-bottom: 8px;">💡 Tips</div>
      <div style="font-size: 12px; color: var(--text-muted); line-height: 1.6;">
        • <strong>Extract Changes</strong> runs incrementally on modified files<br>
        • <strong>Find Relations</strong> discovers semantic connections between facts<br>
        • Run <strong>Full Sweep</strong> weekly to maintain quality<br>
        • Facts below 0.3 confidence are auto-archived
      </div>
    </section>
  `;
}
```

### package.json

```json
{
  "name": "surrealdb-memory",
  "version": "2.2.0",
  "description": "Knowledge graph memory system with SurrealDB, working memory, episodic memory, outcome calibration, context-aware search, MCP tools, confidence scoring, and LLM-powered extraction",
  "keywords": [
    "memory",
    "knowledge-graph",
    "surrealdb",
    "vector-search",
    "embeddings",
    "mcp",
    "llm",
    "episodic-memory",
    "working-memory",
    "outcome-learning"
  ],
  "author": "OpenClaw",
  "license": "MIT",
  "openclaw": {
    "type": "skill",
    "triggers": [
      "remember",
      "store fact",
      "what do you know",
      "memory search",
      "knowledge graph",
      "find relations"
    ],
    "requires": {
      "python": ">=3.10",
      "surrealdb": ">=2.0.0"
    },
    "env": {
      "OPENAI_API_KEY": {
        "required": true,
        "description": "OpenAI API key for text-embedding-3-small embeddings and GPT-4o-mini extraction. Recommend using a scoped key with limited permissions."
      }
    },
    "capabilities": {
      "network_installer": {
        "description": "Runs 'curl -sSf https://install.surrealdb.com | sh' to install SurrealDB binary",
        "files": [
          "scripts/install.sh",
          "openclaw-integration/gateway/memory.ts"
        ],
        "mitigation": "Review installer at URL before running, or install SurrealDB manually from official releases"
      },
      "source_patching": {
        "description": "scripts/integrate-openclaw.sh uses sed to patch OpenClaw source files (server-methods.ts, navigation.ts, app.ts) to add Memory UI tab",
        "files": [
          "scripts/integrate-openclaw.sh"
        ],
        "mitigation": "Run integration manually with code review, or skip UI integration entirely"
      },
      "service_management": {
        "description": "Gateway handlers can start SurrealDB server and run schema imports",
        "files": [
          "openclaw-integration/gateway/memory.ts"
        ],
        "mitigation": "Start SurrealDB manually instead of using auto-repair"
      },
      "python_packages": {
        "description": "Installs surrealdb, openai, pyyaml Python packages via pip",
        "files": [
          "scripts/install.sh",
          "openclaw-integration/gateway/memory.ts"
        ],
        "mitigation": "Use a dedicated venv and review requirements.txt"
      },
      "local_file_access": {
        "description": "Reads MEMORY.md and memory/*.md files for knowledge extraction",
        "files": [
          "scripts/extract-knowledge.py"
        ],
        "mitigation": "Review extracted content before enabling auto-extraction"
      }
    },
    "securityNotes": {
      "default_credentials": "Examples use root/root for SurrealDB. Change these in production and bind to localhost only.",
      "api_key_scope": "OPENAI_API_KEY is used for embeddings and LLM extraction. Use a key with minimal permissions.",
      "auto_repair": "Gateway auto-repair can run network installers. Disable autonomous invocation or review before allowing."
    },
    "installWarnings": [
      "This skill executes 'curl https://install.surrealdb.com | sh' - review the installer URL before running",
      "Integration script patches OpenClaw source files - backup your installation first",
      "Default SurrealDB credentials (root/root) are insecure - change for any network-exposed deployment",
      "Knowledge extraction sends content to OpenAI API - review what files will be processed"
    ],
    "mcp": {
      "server": "scripts/mcp-server-v2.py",
      "name": "surrealdb-memory",
      "tools": [
        "knowledge_search",
        "knowledge_recall",
        "knowledge_store",
        "knowledge_stats",
        "knowledge_store_sync",
        "episode_search",
        "episode_learnings",
        "episode_store",
        "working_memory_status",
        "context_aware_search"
      ]
    },
    "gateway": {
      "handlers": "openclaw-integration/gateway/memory.ts"
    }
  },
  "scripts": {
    "install": "./scripts/install.sh",
    "init": "./scripts/init-db.sh",
    "migrate:v2": "python3 scripts/migrate-v2.py",
    "extract": "python3 scripts/extract-knowledge.py extract",
    "extract:full": "python3 scripts/extract-knowledge.py extract --full",
    "status": "python3 scripts/extract-knowledge.py status",
    "reconcile": "python3 scripts/extract-knowledge.py reconcile",
    "discover": "python3 scripts/extract-knowledge.py discover-relations",
    "wm:status": "python3 scripts/working_memory.py status",
    "episodes:stats": "python3 scripts/episodes.py stats"
  }
}
```

### scripts/episodes.py

```python
#!/usr/bin/env python3
"""
Episodic Memory - Task Histories and Learning from Experience

This module manages episodes (complete task narratives) in the knowledge graph,
enabling the agent to learn from past experiences and recall relevant strategies.

Usage:
    from episodes import EpisodicMemory
    
    em = EpisodicMemory()
    episode_id = em.store_episode(episode_data)
    similar = em.find_similar_episodes("Deploy marketing pipeline")
    em.update_fact_outcomes(episode_id, outcome="success")
"""

import os
import json
from datetime import datetime
from typing import Optional, List, Dict, Any

# Configuration
SURREAL_CONFIG = {
    "connection": os.environ.get("SURREAL_URL", "http://localhost:8000"),
    "namespace": "openclaw",
    "database": "memory",
    "user": os.environ.get("SURREAL_USER", "root"),
    "password": os.environ.get("SURREAL_PASS", "root"),
}

SYNC_WRITE_THRESHOLD = 0.7  # Facts above this importance get written immediately

try:
    from surrealdb import Surreal
    import openai
    DEPS_AVAILABLE = True
except ImportError:
    DEPS_AVAILABLE = False


def get_db():
    """Get database connection."""
    if not DEPS_AVAILABLE:
        return None
    db = Surreal(SURREAL_CONFIG["connection"])
    db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
    db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
    return db


def close_db(db):
    """Safely close database connection."""
    if db:
        try:
            db.close()
        except (NotImplementedError, AttributeError):
            pass


def get_embedding(text: str) -> list:
    """Generate embedding for text."""
    if not DEPS_AVAILABLE:
        return []
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return []
    client = openai.OpenAI(api_key=api_key)
    response = client.embeddings.create(input=text, model="text-embedding-3-small")
    return response.data[0].embedding


class EpisodicMemory:
    """
    Manages episodic memory - complete task narratives with semantic search.
    
    Episodes capture:
    - What task was attempted
    - What decisions were made
    - What problems were encountered
    - What solutions worked
    - What was learned
    """
    
    def __init__(self, agent_id: str = "main"):
        self.agent_id = agent_id
    
    def store_episode(self, episode_data: Dict[str, Any]) -> Optional[str]:
        """
        Store a completed episode in the knowledge graph.
        
        Args:
            episode_data: Dict from WorkingMemory.complete_task()
        
        Returns:
            Episode ID if successful
        """
        if not DEPS_AVAILABLE:
            return None
        
        try:
            db = get_db()
            
            # Create embedding from goal + key learnings
            embed_text = f"{episode_data.get('goal', '')} {' '.join(episode_data.get('key_learnings', []))}"
            embedding = get_embedding(embed_text) if embed_text.strip() else None
            
            # Use SurrealQL query to handle datetime properly
            # SurrealDB requires datetime values via time::now() or time::parse()
            result = db.query("""
                CREATE episode SET
                    task = $task,
                    goal = $goal,
                    started_at = time::now(),
                    completed_at = time::now(),
                    outcome = $outcome,
                    duration_hours = $duration_hours,
                    steps_taken = $steps_taken,
                    decisions = $decisions,
                    problems = $problems,
                    solutions = $solutions,
                    key_learnings = $key_learnings,
                    facts_used = $facts_used,
                    facts_created = $facts_created,
                    embedding = $embedding,
                    session_key = $session_key,
                    agent_id = $agent_id,
                    metadata = $metadata
            """, {
                "task": episode_data.get("task", ""),
                "goal": episode_data.get("goal", ""),
                "outcome": episode_data.get("outcome", "unknown"),
                "duration_hours": episode_data.get("duration_hours"),
                "steps_taken": episode_data.get("steps_taken", 0),
                "decisions": episode_data.get("decisions", []),
                "problems": [p if isinstance(p, str) else str(p) for p in episode_data.get("problems", [])],
                "solutions": [s if isinstance(s, str) else str(s) for s in episode_data.get("solutions", [])],
                "key_learnings": episode_data.get("key_learnings", []),
                "facts_used": episode_data.get("facts_used", []),
                "facts_created": episode_data.get("facts_created", []),
                "embedding": embedding,
                "session_key": episode_data.get("session_key"),
                "agent_id": episode_data.get("agent_id", self.agent_id),
                "metadata": {"final_confidence": episode_data.get("final_confidence", 0.5)}
            })
            
            # Extract episode ID from result
            episode_id = None
            if isinstance(result, list) and result:
                first = result[0]
                if isinstance(first, dict):
                    episode_id = str(first.get("id", ""))
            elif isinstance(result, dict):
                episode_id = str(result.get("id", ""))
            
            # Update fact outcomes based on episode result
            if episode_id and episode_data.get("outcome") in ["success", "failure"]:
                self._update_fact_outcomes(
                    db,
                    episode_data.get("facts_used", []),
                    episode_data.get("outcome")
                )
            
            close_db(db)
            return episode_id
            
        except Exception as e:
            print(f"Error storing episode: {e}")
            return None
    
    def _update_fact_outcomes(self, db, fact_ids: List[str], outcome: str):
        """Update outcome counters on facts used in this episode."""
        for fact_id in fact_ids:
            try:
                if outcome == "success":
                    db.query(f"""
                        UPDATE {fact_id} SET 
                            success_count = success_count + 1,
                            last_outcome = 'success'
                    """)
                elif outcome == "failure":
                    db.query(f"""
                        UPDATE {fact_id} SET 
                            failure_count = failure_count + 1,
                            last_outcome = 'failure'
                    """)
            except Exception as e:
                print(f"Warning: Could not update fact {fact_id}: {e}")
    
    def find_similar_episodes(
        self,
        query: str,
        limit: int = 5,
        outcome_filter: str = None
    ) -> List[Dict[str, Any]]:
        """
        Find episodes similar to a query/goal.
        
        Args:
            query: Search query (usually the current task goal)
            limit: Max results
            outcome_filter: Filter by outcome (success, failure, or None for all)
        
        Returns:
            List of similar episodes with relevance scores
        """
        if not DEPS_AVAILABLE:
            return []
        
        try:
            db = get_db()
            embedding = get_embedding(query)
            
            if not embedding:
                # Fallback to text search
                results = db.query("""
                    SELECT * FROM episode
                    WHERE goal CONTAINS $query OR task CONTAINS $query
                    ORDER BY completed_at DESC
                    LIMIT $limit
                """, {"query": query, "limit": limit})
            else:
                # Semantic search
                where_clause = "embedding IS NOT NONE AND agent_id = $agent_id"
                if outcome_filter:
                    where_clause += f" AND outcome = '{outcome_filter}'"
                
                results = db.query(f"""
                    SELECT *,
                        vector::similarity::cosine(embedding, $embedding) AS similarity
                    FROM episode
                    WHERE {where_clause}
                    ORDER BY similarity DESC
                    LIMIT $limit
                """, {"embedding": embedding, "agent_id": self.agent_id, "limit": limit})
            
            close_db(db)
            
            episodes = results if isinstance(results, list) else []
            return [
                {
                    "id": str(ep.get("id", "")),
                    "goal": ep.get("goal", ""),
                    "outcome": ep.get("outcome", ""),
                    "duration_hours": ep.get("duration_hours"),
                    "decisions": ep.get("decisions", []),
                    "problems": ep.get("problems", []),
                    "solutions": ep.get("solutions", []),
                    "key_learnings": ep.get("key_learnings", []),
                    "similarity": ep.get("similarity", 0),
                    "completed_at": str(ep.get("completed_at", ""))
                }
                for ep in episodes
            ]
            
        except Exception as e:
            print(f"Error finding episodes: {e}")
            return []
    
    def get_episode(self, episode_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific episode by ID."""
        if not DEPS_AVAILABLE:
            return None
        
        try:
            db = get_db()
            result = db.select(episode_id)
            close_db(db)
            return result if isinstance(result, dict) else result[0] if result else None
        except Exception as e:
            print(f"Error getting episode: {e}")
            return None
    
    def get_learnings_for_task(self, task_goal: str, limit: int = 10) -> List[str]:
        """
        Get relevant learnings from past similar tasks.
        
        Returns a flat list of key learnings from similar episodes.
        """
        similar = self.find_similar_episodes(task_goal, limit=5, outcome_filter=None)
        
        learnings = []
        for ep in similar:
            # Prioritize successful episode learnings
            if ep.get("outcome") == "success":
                learnings.extend(ep.get("key_learnings", []))
            # Also include failure warnings
            elif ep.get("outcome") == "failure":
                for problem in ep.get("problems", []):
                    if isinstance(problem, dict):
                        learnings.append(f"⚠️ Past failure: {problem.get('problem', '')}")
                    else:
                        learnings.append(f"⚠️ Past failure: {problem}")
        
        return learnings[:limit]
    
    def get_stats(self) -> Dict[str, Any]:
        """Get episodic memory statistics."""
        if not DEPS_AVAILABLE:
            return {"error": "Dependencies not available"}
        
        try:
            db = get_db()
            
            total = db.query("SELECT count() FROM episode GROUP ALL")
            successes = db.query("SELECT count() FROM episode WHERE outcome = 'success' GROUP ALL")
            failures = db.query("SELECT count() FROM episode WHERE outcome = 'failure' GROUP ALL")
            avg_duration = db.query("SELECT math::mean(duration_hours) AS avg FROM episode WHERE duration_hours IS NOT NONE GROUP ALL")
            
            close_db(db)
            
            return {
                "total_episodes": total[0].get("count", 0) if total else 0,
                "successes": successes[0].get("count", 0) if successes else 0,
                "failures": failures[0].get("count", 0) if failures else 0,
                "avg_duration_hours": avg_duration[0].get("avg", 0) if avg_duration else 0,
            }
            
        except Exception as e:
            return {"error": str(e)}


class SyncFactWriter:
    """
    Handles synchronous fact writes for high-importance discoveries.
    
    Facts above the importance threshold get written immediately;
    lower-importance facts queue for batch extraction.
    """
    
    def __init__(self, agent_id: str = "main", threshold: float = SYNC_WRITE_THRESHOLD):
        self.agent_id = agent_id
        self.threshold = threshold
    
    def store_fact_sync(
        self,
        content: str,
        importance: float = 0.5,
        source: str = "inferred",
        confidence: float = None,
        tags: List[str] = None,
        scope: str = "agent",
        client_id: str = None
    ) -> Optional[str]:
        """
        Store a fact, synchronously if importance is high enough.
        
        Args:
            content: The fact content
            importance: How important this fact is (0-1)
            source: explicit, inferred, etc.
            confidence: Fact confidence (defaults based on source)
            tags: Categorization tags
            scope: global, client, or agent
            client_id: For client-scoped facts
        
        Returns:
            Fact ID if stored synchronously, None if queued for batch
        """
        if importance < self.threshold:
            # Queue for batch extraction (return None, caller should log to daily file)
            return None
        
        if not DEPS_AVAILABLE:
            return None
        
        # Set default confidence based on source
        if confidence is None:
            confidence = 0.9 if source == "explicit" else 0.7
        
        try:
            db = get_db()
            embedding = get_embedding(content)
            
            result = db.create("fact", {
                "content": content,
                "embedding": embedding,
                "source": source,
                "confidence": confidence,
                "tags": tags or [],
                "scope": scope,
                "client_id": client_id,
                "agent_id": self.agent_id,
                "success_count": 0,
                "failure_count": 0
            })
            
            fact_id = result[0]["id"] if isinstance(result, list) else result.get("id")
            close_db(db)
            
            return str(fact_id)
            
        except Exception as e:
            print(f"Error storing fact: {e}")
            return None


# ============================================
# CLI Interface
# ============================================

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Episodic Memory CLI")
    parser.add_argument("action", choices=["find", "get", "stats", "learnings"])
    parser.add_argument("--query", help="Search query")
    parser.add_argument("--id", help="Episode ID")
    parser.add_argument("--outcome", help="Filter by outcome")
    parser.add_argument("--limit", type=int, default=5)
    
    args = parser.parse_args()
    em = EpisodicMemory()
    
    if args.action == "find":
        if not args.query:
            print("Error: --query required")
            return
        episodes = em.find_similar_episodes(args.query, args.limit, args.outcome)
        for ep in episodes:
            sim = ep.get("similarity", 0)
            print(f"[{sim:.2f}] {ep['outcome']:8} | {ep['goal'][:60]}")
            if ep.get("key_learnings"):
                for learning in ep["key_learnings"][:2]:
                    print(f"    → {learning[:70]}")
    
    elif args.action == "get":
        if not args.id:
            print("Error: --id required")
            return
        ep = em.get_episode(args.id)
        if ep:
            print(json.dumps(ep, indent=2, default=str))
        else:
            print("Episode not found")
    
    elif args.action == "stats":
        stats = em.get_stats()
        print(f"Total episodes: {stats.get('total_episodes', 0)}")
        print(f"Successes: {stats.get('successes', 0)}")
        print(f"Failures: {stats.get('failures', 0)}")
        print(f"Avg duration: {stats.get('avg_duration_hours', 0):.1f}h")
    
    elif args.action == "learnings":
        if not args.query:
            print("Error: --query required")
            return
        learnings = em.get_learnings_for_task(args.query, args.limit)
        for learning in learnings:
            print(f"• {learning}")


if __name__ == "__main__":
    main()
```

### scripts/extract-knowledge.py

```python
#!/usr/bin/env python3
"""
Knowledge Extraction from Memory Files

Reads MEMORY.md and memory/*.md, uses LLM to extract structured facts,
compares with existing knowledge graph, and updates accordingly.

Usage:
    python3 extract-knowledge.py extract              # Extract from changed files
    python3 extract-knowledge.py extract --full       # Full extraction (all files)
    python3 extract-knowledge.py status               # Show extraction status
    python3 extract-knowledge.py reconcile            # Deep reconciliation (prune stale)
"""

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

# ============================================
# Configuration
# ============================================

WORKSPACE_DIR = Path.home() / ".openclaw" / "workspace"
STATE_FILE = Path.home() / ".openclaw" / "memory" / "extraction-state.json"
SESSION_CACHE_FILE = Path.home() / ".openclaw" / "memory" / "session-cache.json"
PROGRESS_FILE = Path.home() / ".openclaw" / "memory" / "extraction-progress.json"

SURREAL_CONFIG = {
    "connection": "http://localhost:8000",
    "namespace": "openclaw",
    "database": "memory",
    "user": "root",
    "password": "root",
}

# Chunking for extraction (larger than embedding chunks)
EXTRACTION_CHUNK_SIZE = 2000  # chars
EXTRACTION_CHUNK_OVERLAP = 200

try:
    from surrealdb import Surreal
    SURREALDB_AVAILABLE = True
except ImportError:
    SURREALDB_AVAILABLE = False

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


# ============================================
# State Management
# ============================================

def load_state() -> dict:
    """Load extraction state from disk."""
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text())
        except:
            pass
    return {
        "last_extraction": None,
        "file_hashes": {},
        "extraction_count": 0,
        "facts_extracted": 0,
    }

def save_state(state: dict):
    """Save extraction state to disk."""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2))


# ============================================
# Progress Tracking
# ============================================

def write_progress(phase: str, current: int, total: int, message: str, detail: str = ""):
    """Write progress to file for UI polling."""
    progress = {
        "phase": phase,
        "current": current,
        "total": total,
        "percent": round(current / total * 100) if total > 0 else 0,
        "message": message,
        "detail": detail,
        "timestamp": datetime.now().isoformat(),
    }
    PROGRESS_FILE.parent.mkdir(parents=True, exist_ok=True)
    PROGRESS_FILE.write_text(json.dumps(progress))
    # Also print for log output
    print(f"[{progress['percent']}%] {message}" + (f" - {detail}" if detail else ""))

def clear_progress():
    """Clear progress file when done."""
    if PROGRESS_FILE.exists():
        PROGRESS_FILE.unlink()


# ============================================
# File Discovery
# ============================================

def list_memory_files(workspace: Path) -> list[Path]:
    """List all memory files in workspace."""
    files = []
    
    # MEMORY.md
    memory_file = workspace / "MEMORY.md"
    if memory_file.exists():
        files.append(memory_file)
    
    # memory.md (alternative)
    alt_memory = workspace / "memory.md"
    if alt_memory.exists() and alt_memory not in files:
        files.append(alt_memory)
    
    # memory/*.md
    memory_dir = workspace / "memory"
    if memory_dir.exists():
        for f in memory_dir.rglob("*.md"):
            if f.is_file():
                files.append(f)
    
    return files

def hash_file(path: Path) -> str:
    """Get hash of file content."""
    content = path.read_text(encoding="utf-8", errors="ignore")
    return hashlib.sha256(content.encode()).hexdigest()[:16]

def get_changed_files(files: list[Path], state: dict) -> list[Path]:
    """Filter to files that changed since last extraction."""
    changed = []
    for f in files:
        current_hash = hash_file(f)
        stored_hash = state.get("file_hashes", {}).get(str(f))
        if stored_hash != current_hash:
            changed.append(f)
    return changed


# ============================================
# Content Chunking
# ============================================

def chunk_content(content: str, chunk_size: int = EXTRACTION_CHUNK_SIZE, 
                  overlap: int = EXTRACTION_CHUNK_OVERLAP) -> list[dict]:
    """Split content into chunks for extraction."""
    lines = content.split("\n")
    chunks = []
    current_lines = []
    current_size = 0
    start_line = 1
    
    for i, line in enumerate(lines, 1):
        line_size = len(line) + 1
        
        if current_size + line_size > chunk_size and current_lines:
            # Flush current chunk
            chunks.append({
                "text": "\n".join(current_lines),
                "start_line": start_line,
                "end_line": i - 1,
            })
            
            # Overlap: keep some lines
            overlap_lines = []
            overlap_size = 0
            for prev_line in reversed(current_lines):
                if overlap_size + len(prev_line) > overlap:
                    break
                overlap_lines.insert(0, prev_line)
                overlap_size += len(prev_line) + 1
            
            current_lines = overlap_lines
            current_size = overlap_size
            start_line = i - len(overlap_lines)
        
        current_lines.append(line)
        current_size += line_size
    
    # Final chunk
    if current_lines:
        chunks.append({
            "text": "\n".join(current_lines),
            "start_line": start_line,
            "end_line": len(lines),
        })
    
    return chunks


# ============================================
# LLM Extraction
# ============================================

EXTRACTION_PROMPT = """You are extracting structured knowledge from personal notes/memory files.

Given this text, extract discrete facts. For each fact:
1. Write a concise, single-assertion statement
2. Identify entities mentioned (people, projects, concepts, places)
3. Assign confidence (0.0-1.0): 1.0 for definitive statements, lower for uncertain/inferred
4. Mark source: "explicit" if directly stated, "inferred" if derived

Rules:
- Extract only meaningful facts, not meta-commentary
- Keep facts atomic (one assertion per fact)
- Preserve important context in the fact statement
- Skip obvious/trivial information
- If no meaningful facts, return empty array

Text:
---
{content}
---

Return JSON array:
[
  {{
    "content": "fact statement",
    "entities": ["Entity1", "Entity2"],
    "confidence": 0.9,
    "source": "explicit"
  }}
]

Only return the JSON array, no other text."""

def extract_facts_from_chunk(chunk_text: str, file_path: str) -> list[dict]:
    """Use LLM to extract facts from a chunk."""
    if not OPENAI_AVAILABLE:
        return []
    
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return []
    
    client = openai.OpenAI(api_key=api_key)
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": EXTRACTION_PROMPT.format(content=chunk_text)}
            ],
            temperature=0.3,
            max_tokens=2000,
        )
        
        result_text = response.choices[0].message.content.strip()
        
        # Parse JSON (handle markdown code blocks)
        if result_text.startswith("```"):
            result_text = re.sub(r"```(?:json)?\n?", "", result_text)
            result_text = result_text.strip()
        
        facts = json.loads(result_text)
        
        # Add file source to each fact
        for fact in facts:
            fact["file_source"] = str(file_path)
        
        return facts
    
    except Exception as e:
        print(f"  Warning: Extraction failed for chunk: {e}", file=sys.stderr)
        return []


# ============================================
# Database Operations
# ============================================

def get_embedding(text: str) -> list[float]:
    """Generate embedding for text."""
    if not OPENAI_AVAILABLE:
        return []
    
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return []
    
    client = openai.OpenAI(api_key=api_key)
    response = client.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

def find_similar_facts(db, content: str, threshold: float = 0.85) -> list[dict]:
    """Find existing facts similar to content."""
    embedding = get_embedding(content)
    if not embedding:
        return []
    
    # SurrealDB v2.x requires computed fields for ordering
    results = db.query("""
        SELECT id, content, confidence, source,
               vector::similarity::cosine(embedding, $embedding) AS similarity
        FROM fact
        WHERE archived = false
            AND vector::similarity::cosine(embedding, $embedding) > $threshold
        ORDER BY similarity DESC
        LIMIT 5
    """, {"embedding": embedding, "threshold": threshold})
    
    # Results come as flat list of dicts
    return results if isinstance(results, list) else []

def store_fact(db, fact: dict, agent_id: str = "main") -> str:
    """Store a new fact in the database, tagged with the source agent."""
    embedding = get_embedding(fact["content"])
    
    result = db.create("fact", {
        "content": fact["content"],
        "embedding": embedding,
        "source": fact.get("source", "extracted"),
        "confidence": fact.get("confidence", 0.7),
        "file_source": fact.get("file_source", ""),
        "extracted_at": datetime.now().isoformat(),
        "tags": [],
        "agent_id": agent_id,
        "scope": "agent",
    })
    
    fact_id = result[0]["id"] if isinstance(result, list) else result["id"]
    
    # Link entities
    for entity_name in fact.get("entities", []):
        # Find or create entity
        existing = db.query(
            "SELECT id FROM entity WHERE name = $name LIMIT 1",
            {"name": entity_name}
        )
        
        # Query returns flat list of dicts
        entity_id = None
        if existing and isinstance(existing, list) and len(existing) > 0:
            first = existing[0]
            if isinstance(first, dict) and "id" in first:
                entity_id = first["id"]
        
        if not entity_id:
            # Create new entity
            entity_emb = get_embedding(entity_name)
            ent_result = db.create("entity", {
                "name": entity_name,
                "type": "extracted",
                "embedding": entity_emb,
                "confidence": 0.6,
            })
            entity_id = ent_result[0]["id"] if isinstance(ent_result, list) else ent_result["id"]
        
        # Link fact to entity
        try:
            db.query(
                "RELATE $fact->mentions->$entity SET role = 'subject'",
                {"fact": fact_id, "entity": entity_id}
            )
        except Exception as e:
            print(f"  Warning: Could not link entity {entity_name}: {e}", file=sys.stderr)
    
    return str(fact_id)

def update_fact_confidence(db, fact_id: str, new_confidence: float):
    """Update confidence of existing fact."""
    db.query(
        "UPDATE $fact_id SET confidence = $confidence, last_confirmed = time::now()",
        {"fact_id": fact_id, "confidence": new_confidence}
    )


# ============================================
# Extraction Logic
# ============================================

def extract_from_file(db, file_path: Path, verbose: bool = False, 
                      file_idx: int = 0, total_files: int = 1, agent_id: str = "main") -> dict:
    """Extract knowledge from a single file, tagging facts with the source agent."""
    content = file_path.read_text(encoding="utf-8", errors="ignore")
    chunks = chunk_content(content)
    
    stats = {"chunks": len(chunks), "facts_new": 0, "facts_updated": 0, "facts_skipped": 0}
    rel_path = str(file_path.relative_to(WORKSPACE_DIR)) if WORKSPACE_DIR in file_path.parents or file_path.parent == WORKSPACE_DIR else file_path.name
    
    if verbose:
        print(f"  Processing {len(chunks)} chunks...")
    
    for i, chunk in enumerate(chunks):
        # Update progress with chunk detail
        overall_progress = file_idx + (i / len(chunks)) if len(chunks) > 0 else file_idx
        write_progress(
            "extracting",
            int(overall_progress * 100),
            total_files * 100,
            f"File {file_idx + 1}/{total_files}: {rel_path}",
            f"Chunk {i + 1}/{len(chunks)}"
        )
        
        facts = extract_facts_from_chunk(chunk["text"], str(file_path))
        
        for fact in facts:
            # Check for similar existing facts
            similar = find_similar_facts(db, fact["content"])
            
            if similar and isinstance(similar, list) and len(similar) > 0:
                # Fact exists - update confidence if new one is higher
                existing = similar[0]
                if isinstance(existing, dict):
                    if fact.get("confidence", 0.7) > existing.get("confidence", 0):
                        update_fact_confidence(db, existing["id"], fact["confidence"])
                        stats["facts_updated"] += 1
                    else:
                        stats["facts_skipped"] += 1
                else:
                    # Unexpected structure, treat as new
                    store_fact(db, fact, agent_id=agent_id)
                    stats["facts_new"] += 1
            else:
                # New fact - store it
                store_fact(db, fact, agent_id=agent_id)
                stats["facts_new"] += 1
        
        if verbose and (i + 1) % 5 == 0:
            print(f"    Chunk {i + 1}/{len(chunks)} done")
    
    return stats


def run_extraction(full: bool = False, verbose: bool = False, agent_id: str = "main"):
    """Run knowledge extraction from memory files."""
    # Write immediate progress so UI doesn't show stale "Starting..."
    write_progress("init", 0, 1, "Working", "Scanning files...")
    
    if not SURREALDB_AVAILABLE:
        print("Error: surrealdb package not installed", file=sys.stderr)
        clear_progress()
        return {"success": False, "error": "surrealdb not available"}
    
    state = load_state()
    files = list_memory_files(WORKSPACE_DIR)
    
    if full:
        changed = files
    else:
        changed = get_changed_files(files, state)
    
    if not changed:
        print("No files changed since last extraction.")
        clear_progress()
        return {"success": True, "files_processed": 0, "message": "No changes"}
    
    write_progress("init", 0, len(changed), f"Starting extraction of {len(changed)} file(s)")
    print(f"Extracting from {len(changed)} file(s)...")
    
    # Connect to database
    try:
        db = Surreal(SURREAL_CONFIG["connection"])
        db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
        db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
    except Exception as e:
        print(f"Error: Could not connect to database: {e}", file=sys.stderr)
        return {"success": False, "error": str(e)}
    
    total_stats = {"files": 0, "facts_new": 0, "facts_updated": 0, "facts_skipped": 0}
    
    try:
        for file_idx, file_path in enumerate(changed):
            rel_path = str(file_path.relative_to(WORKSPACE_DIR))
            write_progress(
                "extracting",
                file_idx,
                len(changed),
                f"Processing file {file_idx + 1}/{len(changed)}",
                rel_path
            )
            print(f"\n📄 {rel_path}")
            stats = extract_from_file(db, file_path, verbose, file_idx, len(changed), agent_id=agent_id)
            
            # Update file hash
            state["file_hashes"][str(file_path)] = hash_file(file_path)
            
            total_stats["files"] += 1
            total_stats["facts_new"] += stats["facts_new"]
            total_stats["facts_updated"] += stats["facts_updated"]
            total_stats["facts_skipped"] += stats["facts_skipped"]
            
            print(f"   ✓ {stats['facts_new']} new, {stats['facts_updated']} updated, {stats['facts_skipped']} skipped")
    
    finally:
        try:
            db.close()
        except NotImplementedError:
            pass  # HTTP connections don't need explicit close
    
    # Update state
    state["last_extraction"] = datetime.now().isoformat()
    state["extraction_count"] = state.get("extraction_count", 0) + 1
    state["facts_extracted"] = state.get("facts_extracted", 0) + total_stats["facts_new"]
    save_state(state)
    
    write_progress("complete", len(changed), len(changed), "Extraction complete", 
                   f"{total_stats['facts_new']} new, {total_stats['facts_updated']} updated")
    
    print(f"\n✅ Extraction complete:")
    print(f"   Files: {total_stats['files']}")
    print(f"   New facts: {total_stats['facts_new']}")
    print(f"   Updated: {total_stats['facts_updated']}")
    print(f"   Skipped (duplicates): {total_stats['facts_skipped']}")
    
    # Clear progress after short delay so UI can see completion
    clear_progress()
    
    return {"success": True, **total_stats}


def run_single_file_extraction(file_path_str: str, verbose: bool = False, agent_id: str = "main"):
    """Extract knowledge from a single file, tagging facts with the given agent."""
    if not SURREALDB_AVAILABLE:
        print("Error: surrealdb package not installed", file=sys.stderr)
        return {"success": False, "error": "surrealdb not available"}
    
    # Resolve file path
    file_path = Path(file_path_str)
    if not file_path.is_absolute():
        file_path = WORKSPACE_DIR / file_path
    
    if not file_path.exists():
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        return {"success": False, "error": "file not found"}
    
    print(f"Extracting from: {file_path.relative_to(WORKSPACE_DIR)}")
    
    try:
        db = Surreal(SURREAL_CONFIG["connection"])
        db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
        db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
        
        stats = extract_from_file(db, file_path, verbose, agent_id=agent_id)
        
        print(f"✓ {stats['facts_new']} new, {stats['facts_updated']} updated, {stats['facts_skipped']} skipped")
        
        # Update state for this file
        state = load_state()
        file_rel = str(file_path.relative_to(WORKSPACE_DIR))
        if "file_hashes" not in state:
            state["file_hashes"] = {}
        state["file_hashes"][file_rel] = hash_file(file_path)
        state["facts_extracted"] = state.get("facts_extracted", 0) + stats["facts_new"]
        save_state(state)
        
        return {"success": True, **stats}
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}
    
    finally:
        try:
            db.close()
        except NotImplementedError:
            pass


def run_reconcile(verbose: bool = False):
    """Deep reconciliation - prune stale facts, clean orphans."""
    # Write immediate progress
    write_progress("reconcile", 0, 4, "Working", "Connecting to database...")
    
    if not SURREALDB_AVAILABLE:
        print("Error: surrealdb package not installed", file=sys.stderr)
        clear_progress()
        return {"success": False, "error": "surrealdb not available"}
    
    print("Running deep reconciliation...")
    
    try:
        db = Surreal(SURREAL_CONFIG["connection"])
        db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
        db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
    except Exception as e:
        print(f"Error: Could not connect to database: {e}", file=sys.stderr)
        return {"success": False, "error": str(e)}
    
    stats = {"decayed": 0, "pruned": 0, "orphans_cleaned": 0}
    
    try:
        # 1. Apply confidence decay to old facts
        write_progress("reconcile", 1, 4, "Applying confidence decay", "Reducing confidence of stale facts...")
        decay_result = db.query("""
            UPDATE fact SET confidence = confidence * 0.95 
            WHERE last_accessed < time::now() - 30d 
                AND archived = false
                AND confidence > 0.1
        """)
        stats["decayed"] = len(decay_result[0]) if decay_result and decay_result[0] else 0
        print(f"  📉 Decayed {stats['decayed']} stale facts")
        
        # 2. Prune very low confidence facts
        write_progress("reconcile", 2, 4, "Pruning low-confidence facts", "Removing facts below threshold...")
        prune_result = db.query("""
            DELETE FROM fact 
            WHERE confidence < 0.15 
                AND last_confirmed < time::now() - 30d
        """)
        stats["pruned"] = len(prune_result[0]) if prune_result and prune_result[0] else 0
        print(f"  🗑️  Pruned {stats['pruned']} low-confidence facts")
        
        # 3. Clean orphaned edges
        write_progress("reconcile", 3, 4, "Cleaning orphaned edges", "Removing broken relationships...")
        db.query("DELETE FROM relates_to WHERE in.archived = true OR out.archived = true")
        db.query("DELETE FROM mentions WHERE in.archived = true")
        
        # 4. Clean orphaned entities (no mentions for 30+ days)
        write_progress("reconcile", 4, 4, "Cleaning orphaned entities", "Removing unused entities...")
        orphan_result = db.query("""
            DELETE FROM entity 
            WHERE count(<-mentions) = 0 
                AND created_at < time::now() - 30d
        """)
        stats["orphans_cleaned"] = len(orphan_result[0]) if orphan_result and orphan_result[0] else 0
        print(f"  🧹 Cleaned {stats['orphans_cleaned']} orphaned entities")
    
    finally:
        try:
            db.close()
        except NotImplementedError:
            pass  # HTTP connections don't need explicit close
    
    # Update state
    state = load_state()
    state["last_reconciliation"] = datetime.now().isoformat()
    save_state(state)
    
    write_progress("complete", 4, 4, "Reconciliation complete",
                   f"Decayed: {stats['decayed']}, Pruned: {stats['pruned']}, Orphans: {stats['orphans_cleaned']}")
    clear_progress()
    
    print(f"\n✅ Reconciliation complete")
    return {"success": True, **stats}


def show_status():
    """Show extraction status."""
    state = load_state()
    
    print("📊 Knowledge Extraction Status")
    print("=" * 40)
    
    last = state.get("last_extraction")
    if last:
        print(f"Last extraction: {last}")
    else:
        print("Last extraction: Never")
    
    last_recon = state.get("last_reconciliation")
    if last_recon:
        print(f"Last reconciliation: {last_recon}")
    
    print(f"Total extractions: {state.get('extraction_count', 0)}")
    print(f"Total facts extracted: {state.get('facts_extracted', 0)}")
    print(f"Files tracked: {len(state.get('file_hashes', {}))}")
    
    # Check for pending changes
    files = list_memory_files(WORKSPACE_DIR)
    changed = get_changed_files(files, state)
    
    print()
    if changed:
        print(f"⚠️  {len(changed)} file(s) changed since last extraction:")
        for f in changed[:5]:
            print(f"   - {f.relative_to(WORKSPACE_DIR)}")
        if len(changed) > 5:
            print(f"   ... and {len(changed) - 5} more")
    else:
        print("✅ All files up to date")
    
    return state


def run_deduplicate(threshold: float = 0.95, dry_run: bool = False):
    """Find and remove duplicate facts based on semantic similarity."""
    if not SURREALDB_AVAILABLE:
        print("Error: surrealdb package not installed", file=sys.stderr)
        return {"success": False, "error": "surrealdb not available"}
    
    print(f"Finding duplicates (threshold: {threshold:.0%})...")
    
    try:
        db = Surreal(SURREAL_CONFIG["connection"])
        db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
        db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
        
        # Get all facts
        facts = db.query("SELECT id, content, embedding, confidence, created_at FROM fact WHERE archived = false")
        
        if not facts:
            print("No facts to deduplicate")
            return {"success": True, "duplicates": 0}
        
        print(f"Checking {len(facts)} facts for duplicates...")
        
        # Find duplicates using pairwise similarity
        duplicates = []
        seen_ids = set()
        
        for i, fact1 in enumerate(facts):
            if str(fact1["id"]) in seen_ids:
                continue
            
            emb1 = fact1.get("embedding", [])
            if not emb1:
                continue
            
            for fact2 in facts[i+1:]:
                if str(fact2["id"]) in seen_ids:
                    continue
                
                emb2 = fact2.get("embedding", [])
                if not emb2:
                    continue
                
                # Cosine similarity
                dot = sum(a * b for a, b in zip(emb1, emb2))
                norm1 = sum(a * a for a in emb1) ** 0.5
                norm2 = sum(b * b for b in emb2) ** 0.5
                similarity = dot / (norm1 * norm2) if norm1 and norm2 else 0
                
                if similarity >= threshold:
                    # Keep the one with higher confidence, or older if equal
                    keep, remove = (fact1, fact2) if fact1.get("confidence", 0) >= fact2.get("confidence", 0) else (fact2, fact1)
                    duplicates.append({
                        "keep": str(keep["id"]),
                        "remove": str(remove["id"]),
                        "similarity": similarity,
                        "keep_content": keep["content"][:60],
                        "remove_content": remove["content"][:60],
                    })
                    seen_ids.add(str(remove["id"]))
        
        print(f"Found {len(duplicates)} duplicate pairs")
        
        if duplicates and not dry_run:
            print("Removing duplicates...")
            for dup in duplicates:
                db.query("UPDATE type::thing($id) SET archived = true", {"id": dup["remove"]})
            print(f"Archived {len(duplicates)} duplicate facts")
        elif duplicates and dry_run:
            print("\nDry run - would remove:")
            for dup in duplicates[:10]:
                print(f"  [{dup['similarity']:.1%}] \"{dup['remove_content']}...\"")
            if len(duplicates) > 10:
                print(f"  ... and {len(duplicates) - 10} more")
        
        return {"success": True, "duplicates": len(duplicates), "dry_run": dry_run}
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}
    
    finally:
        try:
            db.close()
        except NotImplementedError:
            pass


def run_relation_discovery(batch_size: int = 20, verbose: bool = False):
    """Use AI to discover relationships between facts."""
    if not SURREALDB_AVAILABLE:
        print("Error: surrealdb package not installed", file=sys.stderr)
        return {"success": False, "error": "surrealdb not available"}
    
    if not OPENAI_AVAILABLE:
        print("Error: openai package not installed", file=sys.stderr)
        return {"success": False, "error": "openai not available"}
    
    write_progress("relations", 0, 100, "Starting relationship discovery", "Connecting to database...")
    print("Discovering relationships between facts...")
    
    try:
        db = Surreal(SURREAL_CONFIG["connection"])
        db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
        db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
    except Exception as e:
        print(f"Error: Could not connect to database: {e}", file=sys.stderr)
        clear_progress()
        return {"success": False, "error": str(e)}
    
    stats = {"analyzed": 0, "relations_found": 0, "supports": 0, "contradicts": 0, "relates_to": 0, "updates": 0}
    
    try:
        # Get facts without many relations (prioritize isolated facts)
        write_progress("relations", 5, 100, "Finding isolated facts", "Querying database...")
        facts = db.query("""
            SELECT id, content, confidence, source, created_at
            FROM fact
            WHERE archived = false
            ORDER BY created_at DESC
            LIMIT 100
        """)
        
        if not facts or len(facts) == 0:
            print("No facts to analyze")
            clear_progress()
            return {"success": True, "message": "No facts to analyze", **stats}
        
        print(f"Analyzing {len(facts)} facts for relationships...")
        
        # Process in batches
        for batch_start in range(0, len(facts), batch_size):
            batch = facts[batch_start:batch_start + batch_size]
            batch_num = batch_start // batch_size + 1
            total_batches = (len(facts) + batch_size - 1) // batch_size
            
            write_progress(
                "relations",
                10 + int(80 * batch_start / len(facts)),
                100,
                f"Analyzing batch {batch_num}/{total_batches}",
                f"Processing {len(batch)} facts..."
            )
            
            # Find relations for this batch
            relations = discover_relations_for_batch(db, batch, verbose)
            
            for rel in relations:
                try:
                    from_rec = rel["from_record"]
                    to_rec = rel["to_record"]
                    
                    # Check if relation already exists
                    existing = db.query("""
                        SELECT id FROM relates_to 
                        WHERE in = $from AND out = $to AND relationship = $relationship
                        LIMIT 1
                    """, {"from": from_rec, "to": to_rec, "relationship": rel["kind"]})
                    
                    if existing and len(existing) > 0:
                        continue  # Skip existing relation
                    
                    # Create the relation - pass RecordID objects, use schema field names
                    # Schema: relationship (string), strength (float), detected_at, detection_method
                    db.query("""
                        RELATE $from->relates_to->$to SET 
                            relationship = $relationship,
                            strength = $strength,
                            detection_method = 'ai_discovery'
                    """, {
                        "from": from_rec,
                        "to": to_rec,
                        "relationship": rel["kind"],
                        "strength": rel.get("confidence", 0.7),
                    })
                    
                    stats["relations_found"] += 1
                    stats[rel["kind"]] = stats.get(rel["kind"], 0) + 1
                    
                    if verbose:
                        print(f"  + {rel['kind']}: {rel.get('reason', '')[:50]}")
                
                except Exception as e:
                    if verbose:
                        print(f"  Warning: Could not create relation: {e}")
            
            stats["analyzed"] += len(batch)
        
        write_progress("relations", 95, 100, "Finalizing", "Updating statistics...")
        
    finally:
        try:
            db.close()
        except NotImplementedError:
            pass
    
    # Update state
    state = load_state()
    state["last_relation_discovery"] = datetime.now().isoformat()
    state["relations_discovered"] = state.get("relations_discovered", 0) + stats["relations_found"]
    save_state(state)
    
    write_progress("complete", 100, 100, "Relationship discovery complete",
                   f"Found {stats['relations_found']} new relations")
    clear_progress()
    
    print(f"\n✅ Relationship discovery complete:")
    print(f"   Facts analyzed: {stats['analyzed']}")
    print(f"   New relations: {stats['relations_found']}")
    print(f"   - supports: {stats['supports']}")
    print(f"   - contradicts: {stats['contradicts']}")
    print(f"   - relates_to: {stats['relates_to']}")
    print(f"   - updates: {stats['updates']}")
    
    return {"success": True, **stats}


RELATION_DISCOVERY_PROMPT = """Analyze these facts and identify meaningful relationships between them.

Facts (with IDs):
{facts_list}

For each relationship you find, specify:
- from_id: The source fact ID
- to_id: The target fact ID  
- kind: One of "supports", "contradicts", "relates_to", or "updates"
- confidence: 0.0-1.0 how certain you are
- reason: Brief explanation

Relationship types:
- supports: Fact A provides evidence or reinforcement for Fact B
- contradicts: Fact A conflicts with or negates Fact B
- relates_to: Facts share a topic, entity, or concept
- updates: Fact A is a newer/corrected version of Fact B

Rules:
- Only include strong, meaningful relationships
- Don't relate every fact - quality over quantity
- Consider semantic meaning, not just keyword overlap
- If facts share an entity but aren't meaningfully related, skip them

Return JSON array (or empty array if no strong relationships):
[
  {{"from_id": "fact:xxx", "to_id": "fact:yyy", "kind": "supports", "confidence": 0.8, "reason": "Both describe X's preference for Y"}}
]

Only return the JSON array."""


def discover_relations_for_batch(db, batch_facts: list, verbose: bool = False) -> list[dict]:
    """Use LLM to find relationships in a batch of facts."""
    if len(batch_facts) < 2:
        return []
    
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return []
    
    # Build a lookup from string ID to RecordID object
    id_lookup = {}
    for f in batch_facts:
        # The id is a RecordID object, str() gives "fact:xxx"
        id_str = str(f['id'])
        id_lookup[id_str] = f['id']
    
    # Format facts for prompt
    facts_list = "\n".join([
        f"[{f['id']}] {f['content']}" 
        for f in batch_facts
    ])
    
    client = openai.OpenAI(api_key=api_key)
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": RELATION_DISCOVERY_PROMPT.format(facts_list=facts_list)}
            ],
            temperature=0.3,
            max_tokens=2000,
        )
        
        result_text = response.choices[0].message.content.strip()
        
        # Parse JSON
        if result_text.startswith("```"):
            result_text = re.sub(r"```(?:json)?\n?", "", result_text)
            result_text = result_text.strip()
        
        relations = json.loads(result_text)
        
        # Validate and transform
        valid_relations = []
        for rel in relations:
            if all(k in rel for k in ["from_id", "to_id", "kind"]):
                from_id_str = rel["from_id"]
                to_id_str = rel["to_id"]
                
                # Look up the RecordID objects
                from_record = id_lookup.get(from_id_str)
                to_record = id_lookup.get(to_id_str)
                
                if from_record and to_record and rel["kind"] in ["supports", "contradicts", "relates_to", "updates"]:
                    valid_relations.append({
                        "from": from_id_str,
                        "to": to_id_str,
                        "from_record": from_record,
                        "to_record": to_record,
                        "kind": rel["kind"],
                        "confidence": rel.get("confidence", 0.7),
                        "reason": rel.get("reason", ""),
                    })
        
        return valid_relations
    
    except Exception as e:
        if verbose:
            print(f"  Warning: Relation discovery failed: {e}")
        return []


def run_rebuild_links():
    """Rebuild entity links for all facts by re-extracting entities."""
    if not SURREALDB_AVAILABLE:
        print("Error: surrealdb package not installed", file=sys.stderr)
        return {"success": False, "error": "surrealdb not available"}
    
    print("Rebuilding entity links...")
    
    try:
        db = Surreal(SURREAL_CONFIG["connection"])
        db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
        db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
        
        # Get all facts
        facts = db.query("SELECT id, content FROM fact WHERE archived = false")
        
        if not facts:
            print("No facts to process")
            return {"success": True, "links_created": 0}
        
        print(f"Processing {len(facts)} facts...")
        links_created = 0
        
        for i, fact in enumerate(facts):
            fact_id = fact["id"]
            content = fact["content"]
            
            # Extract entities from content
            entities = extract_entities_simple(content)
            
            for entity_name in entities:
                # Find or create entity
                existing = db.query(
                    "SELECT id FROM entity WHERE name = $name LIMIT 1",
                    {"name": entity_name}
                )
                
                entity_id = None
                if existing and len(existing) > 0 and isinstance(existing[0], dict):
                    entity_id = existing[0]["id"]
                
                if not entity_id:
                    # Create entity
                    entity_emb = get_embedding(entity_name)
                    ent_result = db.create("entity", {
                        "name": entity_name,
                        "type": "extracted",
                        "embedding": entity_emb,
                        "confidence": 0.6,
                    })
                    entity_id = ent_result[0]["id"] if isinstance(ent_result, list) else ent_result["id"]
                
                # Create link (ignore if exists)
                try:
                    db.query(
                        "RELATE $fact->mentions->$entity SET role = 'subject'",
                        {"fact": fact_id, "entity": entity_id}
                    )
                    links_created += 1
                except Exception:
                    pass  # Link may already exist
            
            if (i + 1) % 20 == 0:
                print(f"  Processed {i + 1}/{len(facts)} facts...")
        
        print(f"\n✅ Created {links_created} entity links")
        return {"success": True, "links_created": links_created}
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}
    
    finally:
        try:
            db.close()
        except NotImplementedError:
            pass


def extract_entities_simple(text: str) -> list[str]:
    """Simple entity extraction using regex patterns."""
    import re
    
    entities = set()
    
    # Skip common words
    skip_words = {"the", "a", "an", "this", "that", "it", "i", "we", "they", "he", "she", 
                  "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
                  "do", "does", "did", "will", "would", "could", "should", "may", "might",
                  "remember", "know", "think", "said", "says", "told", "new", "use", "using"}
    
    # Capitalized words/phrases (names, projects)
    for match in re.findall(r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\b', text):
        if match.lower() not in skip_words and len(match) > 1:
            entities.add(match)
    
    # Kebab-case identifiers (project names)
    for match in re.findall(r'\b([a-z]+-[a-z]+(?:-[a-z]+)*)\b', text):
        if len(match) > 3:
            entities.add(match)
    
    return list(entities)


# ============================================
# CLI
# ============================================

def main():
    parser = argparse.ArgumentParser(description="Knowledge Extraction from Memory Files")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Global --agent-id option (usable with any subcommand)
    parser.add_argument("--agent-id", default="main", help="Agent ID to tag extracted facts with (default: main)")

    # extract
    extract_p = subparsers.add_parser("extract", help="Extract knowledge from memory files")
    extract_p.add_argument("--full", action="store_true", help="Process all files, not just changed")
    extract_p.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    extract_p.add_argument("--file", "-f", help="Extract from single file only")
    
    # status
    subparsers.add_parser("status", help="Show extraction status")
    
    # reconcile
    reconcile_p = subparsers.add_parser("reconcile", help="Deep reconciliation (prune, decay, clean)")
    reconcile_p.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    # check (for heartbeat - returns exit code)
    check_p = subparsers.add_parser("check", help="Check if extraction needed (for heartbeat)")
    
    # dedupe
    dedupe_p = subparsers.add_parser("dedupe", help="Find and remove duplicate facts")
    dedupe_p.add_argument("--threshold", "-t", type=float, default=0.95, help="Similarity threshold (default: 0.95)")
    dedupe_p.add_argument("--dry-run", action="store_true", help="Show duplicates without removing")
    
    # discover-relations
    relations_p = subparsers.add_parser("discover-relations", help="Use AI to find relationships between facts")
    relations_p.add_argument("--batch-size", "-b", type=int, default=20, help="Facts per batch (default: 20)")
    relations_p.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    # rebuild-links
    rebuild_p = subparsers.add_parser("rebuild-links", help="Rebuild entity links for existing facts")
    
    args = parser.parse_args()
    
    agent_id = getattr(args, "agent_id", "main") or "main"

    if args.command == "extract":
        if args.file:
            result = run_single_file_extraction(args.file, verbose=args.verbose, agent_id=agent_id)
        else:
            result = run_extraction(full=args.full, verbose=args.verbose, agent_id=agent_id)
        sys.exit(0 if result.get("success") else 1)
    
    elif args.command == "status":
        show_status()
    
    elif args.command == "reconcile":
        result = run_reconcile(verbose=args.verbose)
        sys.exit(0 if result.get("success") else 1)
    
    elif args.command == "check":
        state = load_state()
        files = list_memory_files(WORKSPACE_DIR)
        changed = get_changed_files(files, state)
        if changed:
            print(f"EXTRACTION_NEEDED:{len(changed)}")
            sys.exit(1)  # Extraction needed
        else:
            print("UP_TO_DATE")
            sys.exit(0)  # No extraction needed
    
    elif args.command == "dedupe":
        result = run_deduplicate(threshold=args.threshold, dry_run=args.dry_run)
        sys.exit(0 if result.get("success") else 1)
    
    elif args.command == "rebuild-links":
        result = run_rebuild_links()
        sys.exit(0 if result.get("success") else 1)
    
    elif args.command == "discover-relations":
        result = run_relation_discovery(batch_size=args.batch_size, verbose=args.verbose)
        sys.exit(0 if result.get("success") else 1)


if __name__ == "__main__":
    main()
```

### scripts/init-db.sh

```shell
#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCHEMA_FILE="${SCRIPT_DIR}/schema.sql"

# Default connection settings
DB_HOST="${SURREALDB_HOST:-http://localhost:8000}"
DB_USER="${SURREALDB_USER:-root}"
DB_PASS="${SURREALDB_PASS:-root}"
DB_NS="${SURREALDB_NS:-openclaw}"
DB_DB="${SURREALDB_DB:-memory}"

echo "=== Initializing SurrealDB Memory Schema ==="
echo "Host: $DB_HOST"
echo "Namespace: $DB_NS"
echo "Database: $DB_DB"
echo ""

# Check if surreal is available
if ! command -v surreal &> /dev/null; then
    echo "ERROR: surreal command not found. Run install.sh first."
    exit 1
fi

# Check if server is running
echo "Checking database connection..."
if ! curl -s "${DB_HOST}/health" > /dev/null 2>&1; then
    echo ""
    echo "WARNING: Database not responding at $DB_HOST"
    echo ""
    echo "Start the database first:"
    echo "  surreal start --user root --pass root file:~/.openclaw/memory/knowledge.db"
    echo ""
    read -p "Start database now? [Y/n] " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Nn]$ ]]; then
        echo "Aborted."
        exit 1
    fi
    
    # Start database in background
    DATA_DIR="${HOME}/.openclaw/memory"
    mkdir -p "$DATA_DIR"
    surreal start --user "$DB_USER" --pass "$DB_PASS" "file:${DATA_DIR}/knowledge.db" &
    SURREAL_PID=$!
    echo "Started SurrealDB (PID: $SURREAL_PID)"
    sleep 2
fi

# Import schema
echo ""
echo "Importing schema..."
surreal import \
    --conn "$DB_HOST" \
    --user "$DB_USER" \
    --pass "$DB_PASS" \
    --ns "$DB_NS" \
    --db "$DB_DB" \
    "$SCHEMA_FILE"

echo ""
echo "=== Schema Initialized Successfully ==="
echo ""
echo "Database ready at: $DB_HOST"
echo "Namespace: $DB_NS"
echo "Database: $DB_DB"
echo ""
echo "Test with:"
echo "  surreal sql --conn $DB_HOST --user $DB_USER --pass $DB_PASS --ns $DB_NS --db $DB_DB"
```

### scripts/install.sh

```shell
#!/bin/bash
set -e

echo "=== SurrealDB Memory Skill Installer ==="

# Detect OS
OS="$(uname -s)"
case "${OS}" in
    Linux*)     PLATFORM=linux;;
    Darwin*)    PLATFORM=macos;;
    MINGW*|MSYS*|CYGWIN*) PLATFORM=windows;;
    *)          PLATFORM="unknown";;
esac

echo "Detected platform: $PLATFORM"

# Check if SurrealDB is already installed
if command -v surreal &> /dev/null; then
    CURRENT_VERSION=$(surreal version 2>/dev/null | head -1 || echo "unknown")
    echo "SurrealDB already installed: $CURRENT_VERSION"
    read -p "Reinstall/update? [y/N] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Skipping SurrealDB installation."
        SKIP_INSTALL=true
    fi
fi

if [ -z "$SKIP_INSTALL" ]; then
    echo "Installing SurrealDB..."
    
    case "${PLATFORM}" in
        linux)
            curl -sSf https://install.surrealdb.com | sh
            ;;
        macos)
            if command -v brew &> /dev/null; then
                brew install surrealdb/tap/surreal
            else
                curl -sSf https://install.surrealdb.com | sh
            fi
            ;;
        windows)
            echo "On Windows, run: iwr https://windows.surrealdb.com -useb | iex"
            echo "Or use: choco install surreal"
            exit 1
            ;;
        *)
            echo "Unknown platform. Install manually from https://surrealdb.com/install"
            exit 1
            ;;
    esac
    
    echo "SurrealDB installed successfully!"
fi

# Verify installation
if ! command -v surreal &> /dev/null; then
    echo "ERROR: surreal command not found in PATH"
    echo "Add ~/.surrealdb to your PATH or reinstall"
    exit 1
fi

surreal version

# Create data directory
DATA_DIR="${HOME}/.openclaw/memory"
mkdir -p "$DATA_DIR"
echo "Data directory: $DATA_DIR"

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REQUIREMENTS="${SCRIPT_DIR}/requirements.txt"

if [ -f "$REQUIREMENTS" ]; then
    pip3 install -q -r "$REQUIREMENTS" 2>/dev/null || pip install -q -r "$REQUIREMENTS"
else
    pip3 install -q surrealdb openai pyyaml 2>/dev/null || pip install -q surrealdb openai pyyaml
fi

echo ""
echo "=== Installation Complete ==="
echo ""
echo "Next steps:"
echo "  1. Start SurrealDB:  surreal start --user root --pass root file:~/.openclaw/memory/knowledge.db"
echo "  2. Initialize schema: ./scripts/init-db.sh"
echo "  3. (Optional) Migrate: python3 scripts/migrate-sqlite.py"
```

### scripts/integrate-openclaw.sh

```shell
#!/bin/bash
set -e

# SurrealDB Memory Skill - OpenClaw Integration Installer
# This script patches OpenClaw to add the Memory UI tab and gateway handlers

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
INTEGRATION_DIR="${SKILL_DIR}/openclaw-integration"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║       SurrealDB Memory - OpenClaw Integration Installer      ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Find OpenClaw installation
if [ -n "$OPENCLAW_DIR" ]; then
    CLAWDBOT_ROOT="$OPENCLAW_DIR"
elif [ -d "$HOME/openclaw" ]; then
    CLAWDBOT_ROOT="$HOME/openclaw"
elif [ -d "/opt/openclaw" ]; then
    CLAWDBOT_ROOT="/opt/openclaw"
else
    echo -e "${RED}ERROR: Could not find OpenClaw installation.${NC}"
    echo "Set OPENCLAW_DIR environment variable or install OpenClaw first."
    exit 1
fi

echo "Found OpenClaw at: $CLAWDBOT_ROOT"
echo ""

# Check if already integrated
if [ -f "${CLAWDBOT_ROOT}/src/gateway/server-methods/memory.ts" ]; then
    echo -e "${YELLOW}Memory handlers already present.${NC}"
    read -p "Overwrite? [y/N] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Skipping handler installation."
        SKIP_HANDLERS=true
    fi
fi

# Backup function
backup_file() {
    local file="$1"
    if [ -f "$file" ]; then
        cp "$file" "${file}.backup.$(date +%Y%m%d%H%M%S)"
    fi
}

echo "=== Step 1: Installing Gateway Handlers ==="
if [ -z "$SKIP_HANDLERS" ]; then
    # Copy memory.ts handler
    echo "  Copying memory.ts handler..."
    cp "${INTEGRATION_DIR}/gateway/memory.ts" "${CLAWDBOT_ROOT}/src/gateway/server-methods/memory.ts"
    
    # Patch server-methods.ts to register handlers
    METHODS_FILE="${CLAWDBOT_ROOT}/src/gateway/server-methods.ts"
    if ! grep -q 'memoryHandlers' "$METHODS_FILE"; then
        echo "  Patching server-methods.ts..."
        backup_file "$METHODS_FILE"
        
        # Add import
        sed -i '/import { skillsHandlers } from "\.\/server-methods\/skills\.js";/a import { memoryHandlers } from "./server-methods/memory.js";' "$METHODS_FILE"
        
        # Add to handlers object
        sed -i '/\.\.\.skillsHandlers,/a \  ...memoryHandlers,' "$METHODS_FILE"
        
        # Add to READ_METHODS
        sed -i '/"chat\.history",/a \  "memory.health",\n  "memory.stats",' "$METHODS_FILE"
        
        echo -e "  ${GREEN}✓ Gateway handlers installed${NC}"
    else
        echo -e "  ${YELLOW}Handlers already registered${NC}"
    fi
else
    echo -e "  ${YELLOW}Skipped${NC}"
fi

echo ""
echo "=== Step 2: Installing UI Components ==="

# Check UI source exists
UI_SRC="${CLAWDBOT_ROOT}/ui/src/ui"
if [ ! -d "$UI_SRC" ]; then
    echo -e "${YELLOW}UI source not found. Skipping UI integration.${NC}"
    echo "UI will need to be installed manually or use the standalone web-ui.py"
else
    # Copy view and controller
    echo "  Copying memory view and controller..."
    cp "${INTEGRATION_DIR}/ui/memory-view.ts" "${UI_SRC}/views/memory.ts"
    cp "${INTEGRATION_DIR}/ui/memory-controller.ts" "${UI_SRC}/controllers/memory.ts"
    
    # Patch navigation.ts
    NAV_FILE="${UI_SRC}/navigation.ts"
    if ! grep -q '"memory"' "$NAV_FILE"; then
        echo "  Patching navigation.ts..."
        backup_file "$NAV_FILE"
        
        # Add to TAB_GROUPS
        sed -i 's/"apikeys"\]/"apikeys", "memory"\]/' "$NAV_FILE"
        
        # Add to Tab type
        sed -i '/| "apikeys"/a \  | "memory"' "$NAV_FILE"
        
        # Add to TAB_PATHS
        sed -i '/apikeys: "\/apikeys",/a \  memory: "\/memory",' "$NAV_FILE"
        
        # Add iconForTab case
        sed -i '/case "apikeys":/a \    case "memory":\n      return "database";' "$NAV_FILE"
        
        # Add titleForTab case
        sed -i '/case "apikeys":/,/return "API Keys";/a \    case "memory":\n      return "Memory";' "$NAV_FILE"
        
        # Add subtitleForTab case  
        sed -i '/case "apikeys":/,/"Manage API keys/a \    case "memory":\n      return "Knowledge graph memory with confidence scoring and maintenance.";' "$NAV_FILE"
        
        echo -e "  ${GREEN}✓ Navigation updated${NC}"
    else
        echo -e "  ${YELLOW}Navigation already has memory tab${NC}"
    fi
    
    # Add database icon if missing
    ICONS_FILE="${UI_SRC}/icons.ts"
    if ! grep -q 'database:' "$ICONS_FILE"; then
        echo "  Adding database icon..."
        backup_file "$ICONS_FILE"
        sed -i '/key: html`/a \  database: html`<svg viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/></svg>`,' "$ICONS_FILE"
        echo -e "  ${GREEN}✓ Database icon added${NC}"
    fi
    
    # Patch app.ts for state
    APP_FILE="${UI_SRC}/app.ts"
    if ! grep -q 'memoryLoading' "$APP_FILE"; then
        echo "  Patching app.ts for memory state..."
        backup_file "$APP_FILE"
        
        # Add state variables after skillMessages
        sed -i '/@state() skillMessages/a \
  // Memory (SurrealDB knowledge graph)\
  @state() memoryLoading = false;\
  @state() memoryHealth: unknown = null;\
  @state() memoryStats: unknown = null;\
  @state() memoryError: string | null = null;\
  @state() memoryMaintenanceLog: string | null = null;\
  @state() memoryInstallLog: string | null = null;\
  @state() memoryBusyAction: string | null = null;' "$APP_FILE"
        
        echo -e "  ${GREEN}✓ App state updated${NC}"
    fi
    
    # Patch app-render.ts
    RENDER_FILE="${UI_SRC}/app-render.ts"
    if ! grep -q 'renderMemory' "$RENDER_FILE"; then
        echo "  Patching app-render.ts..."
        backup_file "$RENDER_FILE"
        
        # Add imports (this is complex, doing a simple append for now)
        echo -e "  ${YELLOW}Note: You may need to manually add imports to app-render.ts${NC}"
        echo "  Add these lines to imports:"
        echo '    import { renderMemory } from "./views/memory";'
        echo '    import { loadMemoryStatus, autoRepairMemory, ... } from "./controllers/memory";'
    fi
    
    echo ""
    echo -e "${GREEN}✓ UI components installed${NC}"
fi

echo ""
echo "=== Step 3: Rebuilding OpenClaw ==="
echo "Run these commands to complete installation:"
echo ""
echo "  cd $CLAWDBOT_ROOT"
echo "  npm run build"
echo "  npm run ui:build"
echo "  openclaw gateway restart"
echo ""

echo "=== Step 4: Start SurrealDB ==="
echo "Run these commands to start the database:"
echo ""
echo "  cd ${SKILL_DIR}/scripts"
echo "  ./install.sh      # Install SurrealDB if needed"
echo "  ./init-db.sh      # Initialize schema"
echo ""

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                    Installation Complete!                     ║"
echo "╠══════════════════════════════════════════════════════════════╣"
echo "║  After rebuilding, you'll see a 'Memory' tab in the UI.     ║"
echo "║  Use the Auto-Repair button for one-click database setup.    ║"
echo "╚══════════════════════════════════════════════════════════════╝"
```

### scripts/knowledge-tool.py

```python
#!/usr/bin/env python3
"""
Simple knowledge graph tool for direct CLI usage.
Usage: knowledge-tool.py <command> [args]

Commands:
  search <query> [--limit N]
  recall <fact_id|query>
  store <content> [--confidence N]
  stats
"""

import argparse
import json
import os
import sys

# Configuration
SURREAL_CONFIG = {
    "connection": "http://localhost:8000",
    "namespace": "openclaw",
    "database": "memory",
    "user": "root",
    "password": "root",
}

def get_db():
    from surrealdb import Surreal
    db = Surreal(SURREAL_CONFIG["connection"])
    db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
    db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
    return db

def get_embedding(text):
    import openai
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return None
    client = openai.OpenAI(api_key=api_key)
    response = client.embeddings.create(input=text, model="text-embedding-3-small")
    return response.data[0].embedding

def cmd_search(args):
    db = get_db()
    embedding = get_embedding(args.query)
    
    if embedding:
        results = db.query("""
            SELECT id, content, confidence, source,
                vector::similarity::cosine(embedding, $embedding) AS similarity
            FROM fact
            WHERE archived = false
            ORDER BY similarity DESC
            LIMIT $limit
        """, {"embedding": embedding, "limit": args.limit})
    else:
        results = db.query("""
            SELECT id, content, confidence, source
            FROM fact
            WHERE archived = false AND content CONTAINS $query
            ORDER BY confidence DESC
            LIMIT $limit
        """, {"query": args.query, "limit": args.limit})
    
    output = {
        "query": args.query,
        "count": len(results) if results else 0,
        "facts": [
            {
                "id": str(f.get("id", "")),
                "content": f.get("content", ""),
                "confidence": round(f.get("confidence", 0), 3),
                "similarity": round(f.get("similarity", 0), 3) if f.get("similarity") else None,
            }
            for f in (results or [])
        ]
    }
    print(json.dumps(output, indent=2))

def cmd_recall(args):
    db = get_db()
    
    # If it looks like an ID, use it directly
    if args.target.startswith("fact:"):
        fact_id = args.target
    else:
        # Search for it
        embedding = get_embedding(args.target)
        if embedding:
            results = db.query("""
                SELECT id, vector::similarity::cosine(embedding, $embedding) AS sim
                FROM fact
                WHERE archived = false
                ORDER BY sim DESC
                LIMIT 1
            """, {"embedding": embedding})
        else:
            results = db.query("""
                SELECT id FROM fact WHERE content CONTAINS $query LIMIT 1
            """, {"query": args.target})
        
        if not results:
            print(json.dumps({"error": "No matching fact found"}))
            return
        fact_id = results[0]["id"]
    
    # Get fact
    fact = db.query("SELECT * FROM $id", {"id": fact_id})
    if not fact:
        print(json.dumps({"error": f"Fact not found: {fact_id}"}))
        return
    
    fact = fact[0]
    
    # Get relations
    supporting = db.query("""
        SELECT in.content AS content, in.confidence AS confidence, strength
        FROM relates_to WHERE out = $id AND relationship = "supports"
    """, {"id": fact_id}) or []
    
    contradicting = db.query("""
        SELECT in.content AS content, in.confidence AS confidence, strength
        FROM relates_to WHERE out = $id AND relationship = "contradicts"
    """, {"id": fact_id}) or []
    
    entities = db.query("""
        SELECT out.name AS name, out.type AS type, role
        FROM mentions WHERE in = $id
    """, {"id": fact_id}) or []
    
    output = {
        "fact": {
            "id": str(fact.get("id", "")),
            "content": fact.get("content", ""),
            "confidence": fact.get("confidence", 0),
            "source": fact.get("source", ""),
            "tags": fact.get("tags", []),
        },
        "supporting": supporting,
        "contradicting": contradicting,
        "entities": entities,
    }
    print(json.dumps(output, indent=2))

def cmd_store(args):
    db = get_db()
    embedding = get_embedding(args.content)
    
    result = db.create("fact", {
        "content": args.content,
        "embedding": embedding or [],
        "source": "explicit",
        "confidence": args.confidence,
        "tags": [],
    })
    
    fact_id = result[0]["id"] if isinstance(result, list) else result.get("id")
    print(json.dumps({
        "success": True,
        "fact_id": str(fact_id),
        "content": args.content,
    }, indent=2))

def cmd_stats(args):
    db = get_db()
    
    facts = db.query("SELECT count() FROM fact WHERE archived = false GROUP ALL")
    entities = db.query("SELECT count() FROM entity GROUP ALL")
    relations = db.query("SELECT count() FROM relates_to GROUP ALL")
    avg_conf = db.query("SELECT math::mean(confidence) AS avg FROM fact WHERE archived = false GROUP ALL")
    
    output = {
        "facts": facts[0].get("count", 0) if facts else 0,
        "entities": entities[0].get("count", 0) if entities else 0,
        "relations": relations[0].get("count", 0) if relations else 0,
        "avg_confidence": round(avg_conf[0].get("avg", 0), 3) if avg_conf else 0,
    }
    print(json.dumps(output, indent=2))

def main():
    parser = argparse.ArgumentParser(description="Knowledge Graph Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # search
    p_search = subparsers.add_parser("search", help="Search for facts")
    p_search.add_argument("query", help="Search query")
    p_search.add_argument("--limit", type=int, default=10, help="Max results")
    p_search.set_defaults(func=cmd_search)
    
    # recall
    p_recall = subparsers.add_parser("recall", help="Recall a fact with context")
    p_recall.add_argument("target", help="Fact ID or search query")
    p_recall.set_defaults(func=cmd_recall)
    
    # store
    p_store = subparsers.add_parser("store", help="Store a new fact")
    p_store.add_argument("content", help="Fact content")
    p_store.add_argument("--confidence", type=float, default=0.9, help="Confidence 0-1")
    p_store.set_defaults(func=cmd_store)
    
    # stats
    p_stats = subparsers.add_parser("stats", help="Get statistics")
    p_stats.set_defaults(func=cmd_stats)
    
    args = parser.parse_args()
    
    try:
        args.func(args)
    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/knowledge-tools.py

```python
#!/usr/bin/env python3
"""
Knowledge Store & Recall Tools for SurrealDB Memory

These tools provide the agent interface to the knowledge graph.
- knowledge_store: Store facts with confidence scoring
- knowledge_recall: Retrieve relevant knowledge with graph context

Usage:
    python3 knowledge-tools.py store "Charles prefers direct communication" --source explicit
    python3 knowledge-tools.py recall "communication preferences" --limit 5
    python3 knowledge-tools.py context <session_key>  # Get cached context for session
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

# Session cache for async prefetch results
SESSION_CACHE_FILE = Path.home() / ".openclaw" / "memory" / "session-cache.json"

try:
    from surrealdb import Surreal
    SURREALDB_AVAILABLE = True
except ImportError:
    SURREALDB_AVAILABLE = False

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

# ============================================
# Configuration
# ============================================

CONFIG = {
    "connection": "http://localhost:8000",
    "namespace": "openclaw",
    "database": "memory",
    "user": "root",
    "password": "root",
    "embedding": {
        "model": "text-embedding-3-small",
        "dimensions": 1536,
    },
    "confidence": {
        "explicit": 0.9,
        "inferred": 0.6,
        "recalled": 0.7,
    },
}


# ============================================
# Embedding
# ============================================

def get_embedding(text: str) -> list[float]:
    """Generate embedding using OpenAI."""
    if not OPENAI_AVAILABLE:
        raise RuntimeError("openai package not installed")
    
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")
    
    client = openai.OpenAI(api_key=api_key)
    response = client.embeddings.create(
        input=text,
        model=CONFIG["embedding"]["model"]
    )
    return response.data[0].embedding


# ============================================
# Entity Extraction
# ============================================

def extract_entities(text: str) -> list[dict]:
    """Extract entities from text using patterns."""
    entities = []
    
    skip_words = {"the", "a", "an", "this", "that", "it", "i", "we", "they", "he", "she", 
                  "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
                  "do", "does", "did", "will", "would", "could", "should", "may", "might",
                  "remember", "know", "think", "said", "says", "told"}
    
    words = re.findall(r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\b', text)
    for word in words:
        if word.lower() not in skip_words and len(word) > 1:
            entities.append({"name": word, "type": "unknown"})
    
    projects = re.findall(r'\b([a-z]+-[a-z]+(?:-[a-z]+)*)\b', text)
    for project in projects:
        if len(project) > 3:
            entities.append({"name": project, "type": "project"})
    
    seen = set()
    unique = []
    for e in entities:
        key = e["name"].lower()
        if key not in seen:
            seen.add(key)
            unique.append(e)
    
    return unique


# ============================================
# Contradiction Detection
# ============================================

NEGATION_PAIRS = [
    ("is", "is not"), ("likes", "dislikes"), ("prefers", "avoids"),
    ("always", "never"), ("loves", "hates"), ("can", "cannot"),
    ("will", "won't"), ("good", "bad"), ("yes", "no"),
]

def check_contradiction(fact1: str, fact2: str) -> float:
    """Check if two facts contradict. Returns strength 0-1."""
    f1 = fact1.lower()
    f2 = fact2.lower()
    
    for pos, neg in NEGATION_PAIRS:
        if pos in f1 and neg in f2:
            return 0.8
        if neg in f1 and pos in f2:
            return 0.8
    
    f1_words = set(f1.split())
    f2_words = set(f2.split())
    common = f1_words & f2_words
    
    positive = {"likes", "prefers", "enjoys", "loves", "wants", "good", "yes", "always"}
    negative = {"dislikes", "hates", "avoids", "bad", "no", "never", "not"}
    
    if len(common) >= 2:
        f1_pos = f1_words & positive
        f1_neg = f1_words & negative
        f2_pos = f2_words & positive
        f2_neg = f2_words & negative
        
        if (f1_pos and f2_neg) or (f1_neg and f2_pos):
            return 0.6
    
    return 0.0


# ============================================
# Database Operations
# ============================================

class KnowledgeDB:
    def __init__(self):
        self.db = None
    
    def connect(self):
        if not SURREALDB_AVAILABLE:
            raise RuntimeError("surrealdb package not installed")
        self.db = Surreal(CONFIG["connection"])
        self.db.signin({"username": CONFIG["user"], "password": CONFIG["password"]})
        self.db.use(CONFIG["namespace"], CONFIG["database"])
    
    def close(self):
        if self.db:
            try:
                self.db.close()
            except NotImplementedError:
                pass  # HTTP connections don't need explicit close
    
    def store(self, content: str, source: str = "explicit", confidence: float = None,
              tags: list = None) -> dict:
        """Store a fact with embedding and entity extraction."""
        
        if confidence is None:
            confidence = CONFIG["confidence"].get(source, 0.6)
        
        embedding = get_embedding(content)
        similar = self.search(content, limit=5, min_score=0.85)
        
        result = self.db.create("fact", {
            "content": content,
            "embedding": embedding,
            "source": source,
            "confidence": confidence,
            "tags": tags or [],
        })
        
        fact_id = result[0]["id"] if isinstance(result, list) else result["id"]
        
        contradictions = []
        for sim in similar:
            strength = check_contradiction(content, sim.get("content", ""))
            if strength > 0.5:
                self.db.query("""
                    RELATE $new->relates_to->$old SET 
                        relationship = "contradicts",
                        strength = $strength,
                        detection_method = "pattern"
                """, {"new": fact_id, "old": sim["id"], "strength": strength})
                contradictions.append(sim["content"][:50])
        
        entities = extract_entities(content)
        linked_entities = []
        for entity in entities:
            existing = self.db.query(
                "SELECT * FROM entity WHERE name = $name",
                {"name": entity["name"]}
            )
            
            entity_id = None
            if existing and existing[0]:
                result_list = existing[0] if isinstance(existing, list) else existing
                if isinstance(result_list, list) and len(result_list) > 0:
                    first = result_list[0]
                    if isinstance(first, dict) and "id" in first:
                        entity_id = first["id"]
            
            if not entity_id:
                entity_emb = get_embedding(entity["name"])
                ent_result = self.db.create("entity", {
                    "name": entity["name"],
                    "type": entity["type"],
                    "embedding": entity_emb,
                    "confidence": 0.5,
                })
                entity_id = ent_result[0]["id"] if isinstance(ent_result, list) else ent_result["id"]
            
            self.db.query(
                "RELATE $fact->mentions->$entity SET role = 'subject'",
                {"fact": fact_id, "entity": entity_id}
            )
            linked_entities.append(entity["name"])
        
        return {
            "id": str(fact_id),
            "content": content,
            "confidence": confidence,
            "entities": linked_entities,
            "contradictions": contradictions,
        }
    
    def search(self, query: str, limit: int = 10, min_score: float = 0.5) -> list:
        """Semantic search with confidence weighting."""
        embedding = get_embedding(query)
        
        results = self.db.query("""
            SELECT 
                id, content, confidence, source, tags,
                vector::similarity::cosine(embedding, $embedding) AS similarity,
                (vector::similarity::cosine(embedding, $embedding) * confidence) AS weighted_score
            FROM fact
            WHERE archived = false
                AND vector::similarity::cosine(embedding, $embedding) > $min_score
            ORDER BY weighted_score DESC
            LIMIT $limit
        """, {"embedding": embedding, "min_score": min_score, "limit": limit})
        
        # Results come directly as list of dicts (not nested)
        facts = results if isinstance(results, list) else []
        
        # Convert RecordID objects to strings
        for fact in facts:
            if isinstance(fact, dict) and "id" in fact and hasattr(fact["id"], "__str__"):
                fact["id"] = str(fact["id"])
        return facts
    
    def recall_with_context(self, query: str, limit: int = 5) -> dict:
        """Recall facts with graph context (related facts, entities)."""
        
        facts = self.search(query, limit=limit, min_score=0.4)
        
        if not facts:
            return {"facts": [], "entities": [], "context": ""}
        
        all_entities = set()
        related_facts = []
        
        for fact in facts:
            if not isinstance(fact, dict):
                continue
            fact_id = fact.get("id")
            if not fact_id:
                continue
            
            try:
                entities = self.db.query("""
                    SELECT out.name AS name, out.type AS type, role
                    FROM mentions WHERE in = type::thing($fact_id)
                """, {"fact_id": fact_id})
                
                # Results come directly as list
                if entities and isinstance(entities, list):
                    for e in entities:
                        if isinstance(e, dict) and "name" in e:
                            all_entities.add(e["name"])
                
                supporters = self.db.query("""
                    SELECT in.content AS content, in.confidence AS confidence
                    FROM relates_to 
                    WHERE out = type::thing($fact_id) AND relationship = "supports"
                    LIMIT 3
                """, {"fact_id": fact_id})
                
                if supporters and isinstance(supporters, list):
                    for s in supporters:
                        if isinstance(s, dict) and s.get("content") not in [f.get("content") for f in facts]:
                            related_facts.append(s)
                
                self.db.query("""
                    UPDATE type::thing($fact_id) SET 
                        access_count = access_count + 1,
                        last_accessed = time::now()
                """, {"fact_id": fact_id})
            except Exception:
                pass  # Skip errors in graph traversal
        
        context_lines = ["## Relevant Knowledge"]
        for fact in facts[:5]:
            conf = fact.get("confidence", 0)
            context_lines.append(f"- {fact['content']} (confidence: {conf:.1%})")
        
        if related_facts:
            context_lines.append("\n### Supporting Context")
            for rf in related_facts[:3]:
                context_lines.append(f"- {rf['content']}")
        
        if all_entities:
            context_lines.append(f"\n### Entities: {', '.join(list(all_entities)[:10])}")
        
        return {
            "facts": facts,
            "related": related_facts,
            "entities": list(all_entities),
            "context": "\n".join(context_lines),
        }


# ============================================
# Session Cache (for async prefetch)
# ============================================

def load_session_cache() -> dict:
    if SESSION_CACHE_FILE.exists():
        try:
            with open(SESSION_CACHE_FILE) as f:
                return json.load(f)
        except:
            pass
    return {}

def save_session_cache(cache: dict):
    SESSION_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(SESSION_CACHE_FILE, "w") as f:
        json.dump(cache, f)

def cache_context(session_key: str, context: str, query: str):
    cache = load_session_cache()
    cache[session_key] = {
        "context": context,
        "query": query,
        "timestamp": datetime.now().isoformat(),
    }
    if len(cache) > 100:
        sorted_keys = sorted(cache.keys(), key=lambda k: cache[k].get("timestamp", ""))
        for k in sorted_keys[:-100]:
            del cache[k]
    save_session_cache(cache)

def get_cached_context(session_key: str) -> str:
    cache = load_session_cache()
    entry = cache.get(session_key)
    if entry:
        return entry.get("context", "")
    return ""


# ============================================
# Health Check
# ============================================

def check_health() -> dict:
    health = {
        "surrealdb_available": SURREALDB_AVAILABLE,
        "openai_available": OPENAI_AVAILABLE,
        "api_key_set": bool(os.environ.get("OPENAI_API_KEY")),
        "server_reachable": False,
        "error": None,
    }
    
    if SURREALDB_AVAILABLE:
        try:
            db = KnowledgeDB()
            db.connect()
            db.close()
            health["server_reachable"] = True
        except Exception as e:
            health["error"] = str(e)
    
    return health


# ============================================
# CLI Commands
# ============================================

def cmd_store(args):
    """Store a fact."""
    try:
        db = KnowledgeDB()
        db.connect()
        try:
            result = db.store(
                content=args.content,
                source=args.source,
                confidence=args.confidence,
                tags=args.tags.split(",") if args.tags else None,
            )
            print(json.dumps(result, indent=2))
        finally:
            db.close()
    except Exception as e:
        print(json.dumps({
            "status": "error",
            "error": str(e),
            "content": args.content,
            "fallback": "Fact not stored - knowledge graph unavailable",
        }, indent=2))
        sys.exit(0)

def cmd_recall(args):
    """Recall knowledge with context."""
    try:
        db = KnowledgeDB()
        db.connect()
        try:
            result = db.recall_with_context(args.query, limit=args.limit)
            
            if args.format == "context":
                print(result["context"])
            else:
                print(json.dumps(result, indent=2, default=str))
            
            if args.session:
                cache_context(args.session, result["context"], args.query)
        finally:
            db.close()
    except Exception as e:
        fallback = {
            "status": "degraded",
            "error": str(e),
            "facts": [],
            "related": [],
            "entities": [],
            "context": "# Knowledge graph unavailable",
            "fallback": "Proceeding without stored knowledge context",
        }
        if args.format == "context":
            print("# Knowledge graph unavailable")
        else:
            print(json.dumps(fallback, indent=2))
        sys.exit(0)

def cmd_prefetch(args):
    """Prefetch and cache knowledge for a session."""
    try:
        db = KnowledgeDB()
        db.connect()
        try:
            result = db.recall_with_context(args.query, limit=args.limit)
            facts_count = len(result.get('facts', []))
            cache_context(args.session, result["context"], args.query)
            print(json.dumps({
                "status": "success",
                "cached": facts_count,
                "session": args.session,
            }))
        finally:
            db.close()
    except Exception as e:
        print(json.dumps({
            "status": "skipped",
            "error": str(e),
            "session": args.session,
        }))
        sys.exit(0)

def cmd_context(args):
    """Get cached context for a session."""
    context = get_cached_context(args.session)
    if context:
        print(context)
    else:
        print("# No cached knowledge context")

def cmd_search(args):
    """Simple semantic search."""
    try:
        db = KnowledgeDB()
        db.connect()
        try:
            results = db.search(args.query, limit=args.limit, min_score=args.min_score)
            for i, fact in enumerate(results, 1):
                sim = fact.get("similarity", 0)
                conf = fact.get("confidence", 0)
                print(f"{i}. [{sim:.2f} sim, {conf:.1%} conf] {fact['content']}")
        finally:
            db.close()
    except Exception as e:
        print(f"Search unavailable: {e}")
        sys.exit(0)

def cmd_health(args):
    """Check system health."""
    health = check_health()
    print(json.dumps(health, indent=2))


# ============================================
# Main
# ============================================

def main():
    parser = argparse.ArgumentParser(description="Knowledge Store & Recall Tools")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # store
    store_p = subparsers.add_parser("store", help="Store a fact")
    store_p.add_argument("content", help="Fact content")
    store_p.add_argument("--source", default="explicit", choices=["explicit", "inferred"])
    store_p.add_argument("--confidence", type=float)
    store_p.add_argument("--tags", help="Comma-separated tags")
    store_p.set_defaults(func=cmd_store)
    
    # recall
    recall_p = subparsers.add_parser("recall", help="Recall knowledge with context")
    recall_p.add_argument("query", help="Query string")
    recall_p.add_argument("--limit", type=int, default=5)
    recall_p.add_argument("--session", help="Session key for caching")
    recall_p.add_argument("--format", choices=["json", "context"], default="json")
    recall_p.set_defaults(func=cmd_recall)
    
    # prefetch
    prefetch_p = subparsers.add_parser("prefetch", help="Prefetch and cache for session")
    prefetch_p.add_argument("query", help="Query string")
    prefetch_p.add_argument("session", help="Session key")
    prefetch_p.add_argument("--limit", type=int, default=5)
    prefetch_p.set_defaults(func=cmd_prefetch)
    
    # context
    context_p = subparsers.add_parser("context", help="Get cached context")
    context_p.add_argument("session", help="Session key")
    context_p.set_defaults(func=cmd_context)
    
    # search
    search_p = subparsers.add_parser("search", help="Simple semantic search")
    search_p.add_argument("query", help="Query string")
    search_p.add_argument("--limit", type=int, default=10)
    search_p.add_argument("--min-score", type=float, default=0.5)
    search_p.set_defaults(func=cmd_search)
    
    # health
    health_p = subparsers.add_parser("health", help="Check system health")
    health_p.set_defaults(func=cmd_health)
    
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
```

### scripts/mcp-server-v2.py

```python
#!/usr/bin/env python3
"""
MCP Server v2 for SurrealDB Knowledge Graph Memory

Enhanced with:
- Working memory integration
- Episode storage and retrieval
- Synchronous fact writes for important discoveries
- Context-aware retrieval

Run with: python3 mcp-server-v2.py
"""

import json
import sys
import os
from pathlib import Path
from datetime import datetime

# Add the scripts directory to path for imports
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

# Configuration
SURREAL_CONFIG = {
    "connection": os.environ.get("SURREAL_URL", "http://localhost:8000"),
    "namespace": "openclaw",
    "database": "memory",
    "user": os.environ.get("SURREAL_USER", "root"),
    "password": os.environ.get("SURREAL_PASS", "root"),
}

SYNC_WRITE_THRESHOLD = 0.7

try:
    from surrealdb import Surreal
    import openai
    DEPS_AVAILABLE = True
except ImportError:
    DEPS_AVAILABLE = False

# Import our new modules
try:
    from working_memory import WorkingMemory
    from episodes import EpisodicMemory, SyncFactWriter
    MODULES_AVAILABLE = True
except ImportError:
    MODULES_AVAILABLE = False


# ============================================
# MCP Protocol helpers
# ============================================

def send_response(id, result=None, error=None):
    """Send JSON-RPC response."""
    response = {"jsonrpc": "2.0", "id": id}
    if error:
        response["error"] = error
    else:
        response["result"] = result
    print(json.dumps(response), flush=True)


def send_notification(method, params=None):
    """Send JSON-RPC notification."""
    notification = {"jsonrpc": "2.0", "method": method}
    if params:
        notification["params"] = params
    print(json.dumps(notification), flush=True)


# ============================================
# Database helpers
# ============================================

def get_db():
    """Get database connection."""
    if not DEPS_AVAILABLE:
        return None
    db = Surreal(SURREAL_CONFIG["connection"])
    db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
    db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
    return db


def close_db(db):
    """Safely close database connection."""
    if db:
        try:
            db.close()
        except (NotImplementedError, AttributeError):
            pass


def get_embedding(text: str) -> list:
    """Generate embedding for text."""
    if not DEPS_AVAILABLE:
        return []
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return []
    client = openai.OpenAI(api_key=api_key)
    response = client.embeddings.create(input=text, model="text-embedding-3-small")
    return response.data[0].embedding


# ============================================
# Original Tool implementations (v1)
# ============================================

def knowledge_search(query: str, limit: int = 10, min_confidence: float = 0.3, agent_id: str = "main") -> dict:
    """Search for facts in the knowledge graph, scoped to the given agent (plus global facts)."""
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available (surrealdb, openai)"}
    
    try:
        db = get_db()
        embedding = get_embedding(query)
        
        if not embedding:
            results = db.query("""
                SELECT id, content, confidence, source, tags
                FROM fact
                WHERE (archived = false OR archived IS NONE)
                  AND (agent_id = $agent_id OR scope = 'global' OR agent_id IS NONE)
                  AND content CONTAINS $query
                ORDER BY confidence DESC
                LIMIT $limit
            """, {"query": query, "limit": limit, "agent_id": agent_id})
        else:
            results = db.query("""
                SELECT id, content, confidence, source, tags,
                    vector::similarity::cosine(embedding, $embedding) AS similarity
                FROM fact
                WHERE (archived = false OR archived IS NONE)
                  AND (agent_id = $agent_id OR scope = 'global' OR agent_id IS NONE)
                  AND confidence >= $min_conf
                ORDER BY similarity DESC
                LIMIT $limit
            """, {"embedding": embedding, "limit": limit, "min_conf": min_confidence, "agent_id": agent_id})
        
        close_db(db)
        
        facts = results if isinstance(results, list) else []
        return {
            "query": query,
            "count": len(facts),
            "facts": [
                {
                    "id": str(f.get("id", "")),
                    "content": f.get("content", ""),
                    "confidence": f.get("confidence", 0),
                    "similarity": f.get("similarity", None),
                    "source": f.get("source", ""),
                }
                for f in facts
            ]
        }
    except Exception as e:
        return {"error": str(e)}


def knowledge_recall(fact_id: str = None, query: str = None, agent_id: str = "main") -> dict:
    """Recall a specific fact with its full context, scoped to the given agent."""
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available"}
    
    try:
        db = get_db()
        
        if query and not fact_id:
            search_result = knowledge_search(query, limit=1, agent_id=agent_id)
            if search_result.get("facts"):
                fact_id = search_result["facts"][0]["id"]
            else:
                return {"error": "No matching fact found", "query": query}
        
        if not fact_id:
            return {"error": "Either fact_id or query required"}
        
        fact_result = db.select(fact_id)
        if not fact_result:
            return {"error": f"Fact not found: {fact_id}"}
        
        fact = fact_result if isinstance(fact_result, dict) else fact_result[0] if fact_result else {}
        
        supporting = db.query("""
            SELECT in.id AS id, in.content AS content, in.confidence AS confidence, strength
            FROM relates_to WHERE out = $fact_id AND relationship = "supports"
        """, {"fact_id": fact_id})
        
        contradicting = db.query("""
            SELECT in.id AS id, in.content AS content, in.confidence AS confidence, strength
            FROM relates_to WHERE out = $fact_id AND relationship = "contradicts"
        """, {"fact_id": fact_id})
        
        entities = db.query("""
            SELECT out.id AS id, out.name AS name, out.type AS type, role
            FROM mentions WHERE in = $fact_id
        """, {"fact_id": fact_id})
        
        close_db(db)
        
        return {
            "fact": {
                "id": str(fact.get("id", "")),
                "content": fact.get("content", ""),
                "confidence": fact.get("confidence", 0),
                "source": fact.get("source", ""),
                "tags": fact.get("tags", []),
                "created_at": str(fact.get("created_at", "")),
                "success_count": fact.get("success_count", 0),
                "failure_count": fact.get("failure_count", 0),
            },
            "supporting_facts": supporting if isinstance(supporting, list) else [],
            "contradicting_facts": contradicting if isinstance(contradicting, list) else [],
            "entities": entities if isinstance(entities, list) else [],
        }
    except Exception as e:
        return {"error": str(e)}


def knowledge_store(content: str, source: str = "explicit", confidence: float = 0.9, tags: list = None, agent_id: str = "main") -> dict:
    """Store a new fact in the knowledge graph, tagged with the agent that stored it."""
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available"}
    
    try:
        db = get_db()
        embedding = get_embedding(content)
        
        result = db.create("fact", {
            "content": content,
            "embedding": embedding,
            "source": source,
            "confidence": confidence,
            "tags": tags or [],
            "agent_id": agent_id,
            "scope": "agent",
            "success_count": 0,
            "failure_count": 0,
        })
        
        fact_id = result[0]["id"] if isinstance(result, list) else result.get("id")
        close_db(db)
        
        return {
            "success": True,
            "fact_id": str(fact_id),
            "content": content,
            "confidence": confidence,
        }
    except Exception as e:
        return {"error": str(e)}


def knowledge_stats() -> dict:
    """Get knowledge graph statistics."""
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available"}
    
    try:
        db = get_db()
        
        facts = db.query("SELECT count() FROM fact WHERE (archived = false OR archived IS NONE) GROUP ALL")
        entities = db.query("SELECT count() FROM entity GROUP ALL")
        relations = db.query("SELECT count() FROM relates_to GROUP ALL")
        episodes = db.query("SELECT count() FROM episode GROUP ALL")
        avg_conf = db.query("SELECT math::mean(confidence) AS avg FROM fact WHERE (archived = false OR archived IS NONE) GROUP ALL")
        
        close_db(db)
        
        return {
            "facts": facts[0].get("count", 0) if facts else 0,
            "entities": entities[0].get("count", 0) if entities else 0,
            "relations": relations[0].get("count", 0) if relations else 0,
            "episodes": episodes[0].get("count", 0) if episodes else 0,
            "avg_confidence": avg_conf[0].get("avg", 0) if avg_conf else 0,
        }
    except Exception as e:
        return {"error": str(e)}


# ============================================
# NEW v2 Tool implementations
# ============================================

def knowledge_store_sync(
    content: str,
    importance: float = 0.5,
    source: str = "inferred",
    confidence: float = None,
    tags: list = None,
    context: str = None,
    agent_id: str = "main"
) -> dict:
    """
    Store a fact with importance-based routing.
    High importance (>0.7) → immediate write
    Low importance → returns queue_for_batch=True
    """
    if importance >= SYNC_WRITE_THRESHOLD:
        # Immediate sync write
        if confidence is None:
            confidence = 0.85 if source == "explicit" else 0.7
        
        result = knowledge_store(content, source, confidence, tags, agent_id=agent_id)
        result["sync_written"] = True
        result["importance"] = importance
        return result
    else:
        # Queue for batch (caller should log to daily file)
        return {
            "queued_for_batch": True,
            "content": content,
            "importance": importance,
            "message": "Importance below threshold; log to daily file for batch extraction"
        }


def episode_search(query: str, limit: int = 5, outcome: str = None, agent_id: str = "main") -> dict:
    """Search for similar past episodes/tasks, scoped to the given agent."""
    if not MODULES_AVAILABLE:
        return {"error": "Episode module not available"}
    
    em = EpisodicMemory(agent_id=agent_id)
    episodes = em.find_similar_episodes(query, limit, outcome)
    
    return {
        "query": query,
        "count": len(episodes),
        "episodes": episodes
    }


def episode_learnings(task_goal: str, limit: int = 10, agent_id: str = "main") -> dict:
    """Get relevant learnings from past similar tasks, scoped to the given agent."""
    if not MODULES_AVAILABLE:
        return {"error": "Episode module not available"}
    
    em = EpisodicMemory(agent_id=agent_id)
    learnings = em.get_learnings_for_task(task_goal, limit)
    
    return {
        "task_goal": task_goal,
        "count": len(learnings),
        "learnings": learnings
    }


def episode_store(episode_data: dict) -> dict:
    """Store a completed episode (agent_id should be set inside episode_data)."""
    if not MODULES_AVAILABLE:
        return {"error": "Episode module not available"}
    
    agent_id = episode_data.get("agent_id", "main")
    em = EpisodicMemory(agent_id=agent_id)
    episode_id = em.store_episode(episode_data)
    
    if episode_id:
        return {
            "success": True,
            "episode_id": episode_id,
            "outcome": episode_data.get("outcome", "unknown")
        }
    else:
        return {"error": "Failed to store episode"}


def working_memory_status() -> dict:
    """Get current working memory state."""
    if not MODULES_AVAILABLE:
        return {"error": "Working memory module not available"}
    
    wm = WorkingMemory()
    return wm.get_progress()


def context_aware_search(
    query: str,
    task_context: str = None,
    limit: int = 10,
    include_episodes: bool = True,
    agent_id: str = "main"
) -> dict:
    """
    Search with awareness of current task context, scoped to the given agent (plus global facts).
    Boosts facts relevant to both query AND current task.
    """
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available"}
    
    try:
        db = get_db()
        query_embedding = get_embedding(query)
        task_embedding = get_embedding(task_context) if task_context else None
        
        if not query_embedding:
            return {"error": "Could not generate embedding"}
        
        # Base semantic search scoped to agent + global facts
        base_results = db.query("""
            SELECT id, content, confidence, source, tags,
                vector::similarity::cosine(embedding, $embedding) AS similarity
            FROM fact
            WHERE (archived = false OR archived IS NONE)
              AND (agent_id = $agent_id OR scope = 'global' OR agent_id IS NONE)
            ORDER BY similarity DESC
            LIMIT $limit
        """, {"embedding": query_embedding, "limit": limit * 2, "agent_id": agent_id})
        
        facts = base_results if isinstance(base_results, list) else []
        
        # If we have task context, boost relevant facts
        if task_embedding:
            for fact in facts:
                fact_embedding = fact.get("embedding", [])
                if fact_embedding:
                    # Calculate task relevance
                    task_sim = sum(a*b for a,b in zip(fact_embedding[:100], task_embedding[:100])) / 100
                    if task_sim > 0.3:
                        fact["similarity"] = fact.get("similarity", 0) * 1.5
                        fact["task_relevant"] = True
        
        # Sort by boosted similarity and limit
        facts = sorted(facts, key=lambda f: f.get("similarity", 0), reverse=True)[:limit]
        
        close_db(db)
        
        result = {
            "query": query,
            "task_context": task_context,
            "count": len(facts),
            "facts": [
                {
                    "id": str(f.get("id", "")),
                    "content": f.get("content", ""),
                    "confidence": f.get("confidence", 0),
                    "similarity": f.get("similarity", 0),
                    "task_relevant": f.get("task_relevant", False),
                }
                for f in facts
            ]
        }
        
        # Optionally include relevant episodes (scoped to agent)
        if include_episodes and MODULES_AVAILABLE and task_context:
            em = EpisodicMemory(agent_id=agent_id)
            episodes = em.find_similar_episodes(task_context, limit=3)
            result["related_episodes"] = episodes
        
        return result
        
    except Exception as e:
        return {"error": str(e)}


def memory_inject(
    query: str,
    max_facts: int = 7,
    max_episodes: int = 3,
    confidence_threshold: float = 0.9,
    include_relations: bool = True,
    task_context: str = None,
    agent_id: str = "main"
) -> dict:
    """
    Intelligent context injection from knowledge graph.
    
    Returns formatted context suitable for injection into agent prompts.
    Automatically includes episodic memories when fact confidence is below threshold.
    
    Args:
        query: The search query (usually current user message or task)
        max_facts: Maximum semantic facts to return
        max_episodes: Maximum episodic memories to return (0 to disable)
        confidence_threshold: Include episodes if avg fact confidence below this
        include_relations: Include related entities and supporting facts
        task_context: Optional task context for boosting relevance
    
    Returns:
        Formatted context with facts and episodes, plus metadata
    """
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available"}
    
    # Ensure proper types (mcporter may pass strings)
    max_facts = int(max_facts) if max_facts is not None else 7
    max_episodes = int(max_episodes) if max_episodes is not None else 3
    confidence_threshold = float(confidence_threshold) if confidence_threshold is not None else 0.9
    include_relations = bool(include_relations) if include_relations is not None else True
    
    try:
        db = get_db()
        query_embedding = get_embedding(query)
        
        if not query_embedding:
            return {"error": "Could not generate embedding for query"}
        
        # Search for semantic facts scoped to agent + global facts
        fact_results = db.query("""
            SELECT id, content, confidence, source, tags,
                vector::similarity::cosine(embedding, $embedding) AS similarity
            FROM fact
            WHERE (archived = false OR archived IS NONE)
              AND (agent_id = $agent_id OR scope = 'global' OR agent_id IS NONE)
            ORDER BY similarity DESC
            LIMIT $limit
        """, {"embedding": query_embedding, "limit": max_facts * 2, "agent_id": agent_id})
        
        facts = fact_results if isinstance(fact_results, list) else []
        
        # Apply task context boosting if provided
        if task_context:
            task_embedding = get_embedding(task_context)
            if task_embedding:
                for fact in facts:
                    fact_emb = fact.get("embedding", [])
                    if fact_emb and len(fact_emb) >= 100:
                        task_sim = sum(a*b for a,b in zip(fact_emb[:100], task_embedding[:100])) / 100
                        if task_sim > 0.3:
                            fact["similarity"] = fact.get("similarity", 0) * 1.3
                            fact["task_boosted"] = True
        
        # Sort by similarity and limit
        facts = sorted(facts, key=lambda f: f.get("similarity", 0), reverse=True)[:max_facts]
        
        # Calculate average confidence
        avg_confidence = sum(f.get("confidence", 0) for f in facts) / len(facts) if facts else 0
        
        # Prepare formatted facts for context
        formatted_facts = []
        for f in facts:
            fact_entry = {
                "content": f.get("content", ""),
                "confidence": round(f.get("confidence", 0), 2),
                "relevance": round(f.get("similarity", 0), 2),
            }
            if f.get("task_boosted"):
                fact_entry["task_relevant"] = True
            formatted_facts.append(fact_entry)
        
        # Collect related entities if requested
        related_entities = []
        if include_relations and facts:
            for fact in facts[:3]:  # Only top 3 facts for relations
                fact_id = fact.get("id")
                if fact_id:
                    entities = db.query("""
                        SELECT out.name AS name, out.type AS type, role
                        FROM mentions WHERE in = $fact_id
                        LIMIT 3
                    """, {"fact_id": fact_id})
                    if entities:
                        related_entities.extend([
                            {"name": e.get("name"), "type": e.get("type"), "role": e.get("role")}
                            for e in entities if isinstance(e, dict)
                        ])
        
        close_db(db)
        
        # Include episodes if confidence below threshold
        episodes = []
        episode_context = []
        if max_episodes > 0 and avg_confidence < confidence_threshold and MODULES_AVAILABLE:
            em = EpisodicMemory(agent_id=agent_id)
            search_query = task_context if task_context else query
            episodes = em.find_similar_episodes(search_query, limit=max_episodes)
            
            for ep in episodes:
                ep_entry = {
                    "goal": ep.get("goal", ""),
                    "outcome": ep.get("outcome", ""),
                    "relevance": round(ep.get("similarity", 0), 2),
                }
                if ep.get("key_learnings"):
                    ep_entry["learnings"] = ep["key_learnings"][:3]
                if ep.get("problems") and ep.get("outcome") == "failure":
                    # Extract problem text from structured problems
                    problems = ep["problems"][:2]
                    ep_entry["warnings"] = [
                        p.get("problem", p.get("text", str(p))) if isinstance(p, dict) else str(p)
                        for p in problems
                    ]
                episode_context.append(ep_entry)
        
        # Build formatted context string for injection
        context_parts = []
        
        if formatted_facts:
            context_parts.append("## Semantic Memory (Relevant Facts)")
            for i, f in enumerate(formatted_facts, 1):
                rel = f.get("relevance", 0)
                conf = f.get("confidence", 0)
                marker = "🎯" if f.get("task_relevant") else "📌"
                context_parts.append(f"{marker} [{rel:.0%} relevant, {conf:.0%} confidence] {f['content']}")
        
        if related_entities:
            # Deduplicate entities
            seen = set()
            unique_entities = []
            for e in related_entities:
                key = (e.get("name"), e.get("type"))
                if key not in seen:
                    seen.add(key)
                    unique_entities.append(e)
            
            if unique_entities:
                context_parts.append("\n## Related Entities")
                for e in unique_entities[:5]:
                    context_parts.append(f"• {e.get('name')} ({e.get('type')})")
        
        if episode_context:
            context_parts.append("\n## Episodic Memory (Past Experiences)")
            for ep in episode_context:
                outcome_icon = "✅" if ep.get("outcome") == "success" else "⚠️"
                context_parts.append(f"{outcome_icon} Task: {ep['goal'][:80]} [{ep.get('relevance', 0):.0%} similar]")
                if ep.get("learnings"):
                    for learning in ep["learnings"]:
                        context_parts.append(f"   → {learning}")
                if ep.get("warnings"):
                    for warning in ep["warnings"]:
                        context_parts.append(f"   ⚡ Warning: {warning}")
        
        formatted_context = "\n".join(context_parts) if context_parts else ""
        
        return {
            "formatted_context": formatted_context,
            "metadata": {
                "facts_count": len(formatted_facts),
                "episodes_count": len(episode_context),
                "avg_fact_confidence": round(avg_confidence, 2),
                "confidence_threshold": confidence_threshold,
                "episodes_triggered": avg_confidence < confidence_threshold,
                "entities_found": len(set((e.get("name"), e.get("type")) for e in related_entities)),
            },
            "raw": {
                "facts": formatted_facts,
                "episodes": episode_context,
                "entities": related_entities[:5] if related_entities else [],
            }
        }
        
    except Exception as e:
        return {"error": str(e)}


# ============================================
# MCP Tool definitions
# ============================================

TOOLS = [
    # Original v1 tools
    {
        "name": "knowledge_search",
        "description": "Search the knowledge graph for facts matching a query. Returns semantically similar facts ranked by relevance and confidence. Scoped to the specified agent plus any global facts.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "limit": {"type": "integer", "description": "Max results (default: 10)", "default": 10},
                "min_confidence": {"type": "number", "description": "Min confidence 0-1 (default: 0.3)", "default": 0.3},
                "agent_id": {"type": "string", "description": "Agent ID to scope results to (default: 'main')", "default": "main"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "knowledge_recall",
        "description": "Recall a specific fact with full context (supporting/contradicting facts, entities).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "fact_id": {"type": "string", "description": "Fact ID (e.g., 'fact:abc123')"},
                "query": {"type": "string", "description": "Alternative: search query to find the fact"}
            }
        }
    },
    {
        "name": "knowledge_store",
        "description": "Store a new fact in the knowledge graph, tagged to the specified agent.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "The fact content"},
                "source": {"type": "string", "description": "Source type: 'explicit' or 'inferred'", "default": "explicit"},
                "confidence": {"type": "number", "description": "Confidence 0-1 (default: 0.9)", "default": 0.9},
                "tags": {"type": "array", "items": {"type": "string"}, "description": "Optional tags"},
                "agent_id": {"type": "string", "description": "Agent ID that owns this fact (default: 'main')", "default": "main"}
            },
            "required": ["content"]
        }
    },
    {
        "name": "knowledge_stats",
        "description": "Get knowledge graph statistics (facts, entities, relations, episodes, confidence).",
        "inputSchema": {"type": "object", "properties": {}}
    },
    
    # NEW v2 tools
    {
        "name": "knowledge_store_sync",
        "description": "Store a fact with importance-based routing. High importance (>0.7) writes immediately; low importance queues for batch extraction.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "The fact content"},
                "importance": {"type": "number", "description": "How important (0-1). >0.7 = sync write", "default": 0.5},
                "source": {"type": "string", "description": "Source type", "default": "inferred"},
                "confidence": {"type": "number", "description": "Confidence (auto-set if not provided)"},
                "tags": {"type": "array", "items": {"type": "string"}},
                "context": {"type": "string", "description": "Current task context"}
            },
            "required": ["content"]
        }
    },
    {
        "name": "episode_search",
        "description": "Search for similar past episodes/tasks. Learn from what worked or failed before.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query (usually current task goal)"},
                "limit": {"type": "integer", "default": 5},
                "outcome": {"type": "string", "description": "Filter: 'success', 'failure', or omit for all"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "episode_learnings",
        "description": "Get relevant learnings from past similar tasks. Returns actionable insights.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "task_goal": {"type": "string", "description": "Current task goal"},
                "limit": {"type": "integer", "default": 10}
            },
            "required": ["task_goal"]
        }
    },
    {
        "name": "episode_store",
        "description": "Store a completed episode (task history). Usually called by working memory on task completion.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "episode_data": {
                    "type": "object",
                    "description": "Episode data from WorkingMemory.complete_task()",
                    "properties": {
                        "task": {"type": "string"},
                        "goal": {"type": "string"},
                        "outcome": {"type": "string"},
                        "decisions": {"type": "array"},
                        "problems": {"type": "array"},
                        "solutions": {"type": "array"},
                        "key_learnings": {"type": "array"}
                    }
                }
            },
            "required": ["episode_data"]
        }
    },
    {
        "name": "working_memory_status",
        "description": "Get current working memory state (active task, progress, confidence).",
        "inputSchema": {"type": "object", "properties": {}}
    },
    {
        "name": "context_aware_search",
        "description": "Search with awareness of current task. Boosts facts relevant to both query AND task context.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "What you're looking for"},
                "task_context": {"type": "string", "description": "Current task goal/context"},
                "limit": {"type": "integer", "default": 10},
                "include_episodes": {"type": "boolean", "default": True, "description": "Include related episodes"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "memory_inject",
        "description": "Intelligent context injection from knowledge graph. Returns formatted context suitable for agent prompts. Automatically includes episodic memories when fact confidence is below threshold.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query (usually current user message or task)"},
                "max_facts": {"type": "integer", "default": 7, "description": "Maximum semantic facts to return"},
                "max_episodes": {"type": "integer", "default": 3, "description": "Maximum episodic memories to return (0 to disable)"},
                "confidence_threshold": {"type": "number", "default": 0.9, "description": "Include episodes if avg fact confidence below this (0-1)"},
                "include_relations": {"type": "boolean", "default": True, "description": "Include related entities and supporting facts"},
                "task_context": {"type": "string", "description": "Optional task context for boosting relevance"},
                "agent_id": {"type": "string", "default": "main", "description": "Agent ID to scope memory retrieval to (facts for this agent + global facts)"}
            },
            "required": ["query"]
        }
    }
]


# ============================================
# Request handlers
# ============================================

def handle_initialize(id, params):
    """Handle initialize request."""
    send_response(id, {
        "protocolVersion": "2024-11-05",
        "capabilities": {"tools": {}},
        "serverInfo": {"name": "surrealdb-memory", "version": "2.0.0"}
    })


def handle_tools_list(id, params):
    """Handle tools/list request."""
    send_response(id, {"tools": TOOLS})


def handle_tools_call(id, params):
    """Handle tools/call request."""
    tool_name = params.get("name")
    arguments = params.get("arguments", {})
    
    # Route to appropriate handler
    handlers = {
        "knowledge_search": lambda: knowledge_search(
            arguments.get("query", ""),
            arguments.get("limit", 10),
            arguments.get("min_confidence", 0.3),
            arguments.get("agent_id", "main")
        ),
        "knowledge_recall": lambda: knowledge_recall(
            arguments.get("fact_id"),
            arguments.get("query"),
            arguments.get("agent_id", "main")
        ),
        "knowledge_store": lambda: knowledge_store(
            arguments.get("content", ""),
            arguments.get("source", "explicit"),
            arguments.get("confidence", 0.9),
            arguments.get("tags"),
            arguments.get("agent_id", "main")
        ),
        "knowledge_stats": knowledge_stats,
        "knowledge_store_sync": lambda: knowledge_store_sync(
            arguments.get("content", ""),
            arguments.get("importance", 0.5),
            arguments.get("source", "inferred"),
            arguments.get("confidence"),
            arguments.get("tags"),
            arguments.get("context"),
            arguments.get("agent_id", "main")
        ),
        "episode_search": lambda: episode_search(
            arguments.get("query", ""),
            arguments.get("limit", 5),
            arguments.get("outcome"),
            arguments.get("agent_id", "main")
        ),
        "episode_learnings": lambda: episode_learnings(
            arguments.get("task_goal", ""),
            arguments.get("limit", 10),
            arguments.get("agent_id", "main")
        ),
        "episode_store": lambda: episode_store(arguments.get("episode_data", {})),
        "working_memory_status": working_memory_status,
        "memory_inject": lambda: memory_inject(
            arguments.get("query", ""),
            arguments.get("max_facts", 7),
            arguments.get("max_episodes", 3),
            arguments.get("confidence_threshold", 0.9),
            arguments.get("include_relations", True),
            arguments.get("task_context"),
            arguments.get("agent_id", "main")
        ),
        "context_aware_search": lambda: context_aware_search(
            arguments.get("query", ""),
            arguments.get("task_context"),
            arguments.get("limit", 10),
            arguments.get("include_episodes", True),
            arguments.get("agent_id", "main")
        )
    }
    
    if tool_name in handlers:
        result = handlers[tool_name]()
        send_response(id, {
            "content": [{"type": "text", "text": json.dumps(result, indent=2, default=str)}]
        })
    else:
        send_response(id, error={"code": -32601, "message": f"Unknown tool: {tool_name}"})


def main():
    """Main MCP server loop."""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        
        try:
            request = json.loads(line)
        except json.JSONDecodeError:
            continue
        
        method = request.get("method")
        id = request.get("id")
        params = request.get("params", {})
        
        if method == "initialize":
            handle_initialize(id, params)
        elif method == "tools/list":
            handle_tools_list(id, params)
        elif method == "tools/call":
            handle_tools_call(id, params)
        elif method == "notifications/initialized":
            pass
        else:
            if id is not None:
                send_response(id, error={"code": -32601, "message": f"Unknown method: {method}"})


if __name__ == "__main__":
    main()
```

### scripts/mcp-server.py

```python
#!/usr/bin/env python3
"""
MCP Server for SurrealDB Knowledge Graph Memory

Exposes tools for knowledge recall, search, and storage.
Run with: python3 mcp-server.py
"""

import json
import sys
import os
from pathlib import Path

# Add the scripts directory to path for imports
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

# Configuration
SURREAL_CONFIG = {
    "connection": "http://localhost:8000",
    "namespace": "openclaw", 
    "database": "memory",
    "user": "root",
    "password": "root",
}

try:
    from surrealdb import Surreal
    import openai
    DEPS_AVAILABLE = True
except ImportError:
    DEPS_AVAILABLE = False

# MCP Protocol helpers
def send_response(id, result=None, error=None):
    """Send JSON-RPC response."""
    response = {"jsonrpc": "2.0", "id": id}
    if error:
        response["error"] = error
    else:
        response["result"] = result
    print(json.dumps(response), flush=True)

def send_notification(method, params=None):
    """Send JSON-RPC notification."""
    notification = {"jsonrpc": "2.0", "method": method}
    if params:
        notification["params"] = params
    print(json.dumps(notification), flush=True)

# Database helpers
def get_db():
    """Get database connection."""
    if not DEPS_AVAILABLE:
        return None
    db = Surreal(SURREAL_CONFIG["connection"])
    db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
    db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
    return db

def close_db(db):
    """Safely close database connection."""
    if db:
        try:
            db.close()
        except (NotImplementedError, AttributeError):
            pass  # HTTP connections don't need explicit close

def get_embedding(text: str) -> list:
    """Generate embedding for text."""
    if not DEPS_AVAILABLE:
        return []
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return []
    client = openai.OpenAI(api_key=api_key)
    response = client.embeddings.create(input=text, model="text-embedding-3-small")
    return response.data[0].embedding

# Tool implementations
def knowledge_search(query: str, limit: int = 10, min_confidence: float = 0.3) -> dict:
    """Search for facts in the knowledge graph."""
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available (surrealdb, openai)"}
    
    try:
        db = get_db()
        embedding = get_embedding(query)
        
        if not embedding:
            # Fallback to text search
            results = db.query("""
                SELECT id, content, confidence, source, tags
                FROM fact
                WHERE archived = false
                    AND content CONTAINS $query
                ORDER BY confidence DESC
                LIMIT $limit
            """, {"query": query, "limit": limit})
        else:
            results = db.query("""
                SELECT id, content, confidence, source, tags,
                    vector::similarity::cosine(embedding, $embedding) AS similarity
                FROM fact
                WHERE archived = false
                    AND confidence >= $min_conf
                ORDER BY similarity DESC
                LIMIT $limit
            """, {"embedding": embedding, "limit": limit, "min_conf": min_confidence})
        
        close_db(db)
        
        facts = results if isinstance(results, list) else []
        return {
            "query": query,
            "count": len(facts),
            "facts": [
                {
                    "id": str(f.get("id", "")),
                    "content": f.get("content", ""),
                    "confidence": f.get("confidence", 0),
                    "similarity": f.get("similarity", None),
                    "source": f.get("source", ""),
                }
                for f in facts
            ]
        }
    except Exception as e:
        return {"error": str(e)}

def knowledge_recall(fact_id: str = None, query: str = None) -> dict:
    """Recall a specific fact with its full context (related facts, entities)."""
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available"}
    
    try:
        db = get_db()
        
        # If query provided, search first
        if query and not fact_id:
            search_result = knowledge_search(query, limit=1)
            if search_result.get("facts"):
                fact_id = search_result["facts"][0]["id"]
            else:
                return {"error": "No matching fact found", "query": query}
        
        if not fact_id:
            return {"error": "Either fact_id or query required"}
        
        # Get the fact - use select() method for record IDs
        fact_result = db.select(fact_id)
        if not fact_result:
            return {"error": f"Fact not found: {fact_id}"}
        
        # select() returns a dict directly for single records
        fact = fact_result if isinstance(fact_result, dict) else fact_result[0] if fact_result else {}
        
        # Get supporting facts
        supporting = db.query("""
            SELECT in.id AS id, in.content AS content, in.confidence AS confidence, strength
            FROM relates_to
            WHERE out = $fact_id AND relationship = "supports"
        """, {"fact_id": fact_id})
        
        # Get contradicting facts
        contradicting = db.query("""
            SELECT in.id AS id, in.content AS content, in.confidence AS confidence, strength
            FROM relates_to
            WHERE out = $fact_id AND relationship = "contradicts"
        """, {"fact_id": fact_id})
        
        # Get related entities
        entities = db.query("""
            SELECT out.id AS id, out.name AS name, out.type AS type, role
            FROM mentions
            WHERE in = $fact_id
        """, {"fact_id": fact_id})
        
        close_db(db)
        
        return {
            "fact": {
                "id": str(fact.get("id", "")),
                "content": fact.get("content", ""),
                "confidence": fact.get("confidence", 0),
                "source": fact.get("source", ""),
                "tags": fact.get("tags", []),
                "created_at": str(fact.get("created_at", "")),
            },
            "supporting_facts": supporting if isinstance(supporting, list) else [],
            "contradicting_facts": contradicting if isinstance(contradicting, list) else [],
            "entities": entities if isinstance(entities, list) else [],
        }
    except Exception as e:
        return {"error": str(e)}

def knowledge_store(content: str, source: str = "explicit", confidence: float = 0.9, tags: list = None) -> dict:
    """Store a new fact in the knowledge graph."""
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available"}
    
    try:
        db = get_db()
        embedding = get_embedding(content)
        
        result = db.create("fact", {
            "content": content,
            "embedding": embedding,
            "source": source,
            "confidence": confidence,
            "tags": tags or [],
        })
        
        fact_id = result[0]["id"] if isinstance(result, list) else result.get("id")
        close_db(db)
        
        return {
            "success": True,
            "fact_id": str(fact_id),
            "content": content,
            "confidence": confidence,
        }
    except Exception as e:
        return {"error": str(e)}

def knowledge_stats() -> dict:
    """Get knowledge graph statistics."""
    if not DEPS_AVAILABLE:
        return {"error": "Dependencies not available"}
    
    try:
        db = get_db()
        
        facts = db.query("SELECT count() FROM fact WHERE archived = false GROUP ALL")
        entities = db.query("SELECT count() FROM entity GROUP ALL")
        relations = db.query("SELECT count() FROM relates_to GROUP ALL")
        avg_conf = db.query("SELECT math::mean(confidence) AS avg FROM fact WHERE archived = false GROUP ALL")
        
        close_db(db)
        
        return {
            "facts": facts[0].get("count", 0) if facts else 0,
            "entities": entities[0].get("count", 0) if entities else 0,
            "relations": relations[0].get("count", 0) if relations else 0,
            "avg_confidence": avg_conf[0].get("avg", 0) if avg_conf else 0,
        }
    except Exception as e:
        return {"error": str(e)}

# MCP Tool definitions
TOOLS = [
    {
        "name": "knowledge_search",
        "description": "Search the knowledge graph for facts matching a query. Returns semantically similar facts ranked by relevance and confidence.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query - natural language description of what you're looking for"
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum number of results (default: 10)",
                    "default": 10
                },
                "min_confidence": {
                    "type": "number",
                    "description": "Minimum confidence threshold 0-1 (default: 0.3)",
                    "default": 0.3
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "knowledge_recall",
        "description": "Recall a specific fact with its full context including supporting facts, contradicting facts, and related entities.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "fact_id": {
                    "type": "string",
                    "description": "The ID of the fact to recall (e.g., 'fact:abc123')"
                },
                "query": {
                    "type": "string",
                    "description": "Alternative: search query to find the fact"
                }
            }
        }
    },
    {
        "name": "knowledge_store",
        "description": "Store a new fact in the knowledge graph. Use for important information that should be remembered.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "content": {
                    "type": "string",
                    "description": "The fact content - a clear, single assertion"
                },
                "source": {
                    "type": "string",
                    "description": "Source type: 'explicit' (user stated), 'inferred' (derived)",
                    "default": "explicit"
                },
                "confidence": {
                    "type": "number",
                    "description": "Confidence level 0-1 (default: 0.9 for explicit)",
                    "default": 0.9
                },
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional tags for categorization"
                }
            },
            "required": ["content"]
        }
    },
    {
        "name": "knowledge_stats",
        "description": "Get statistics about the knowledge graph (fact count, entity count, relationships, average confidence).",
        "inputSchema": {
            "type": "object",
            "properties": {}
        }
    }
]

# Request handlers
def handle_initialize(id, params):
    """Handle initialize request."""
    send_response(id, {
        "protocolVersion": "2024-11-05",
        "capabilities": {
            "tools": {}
        },
        "serverInfo": {
            "name": "surrealdb-memory",
            "version": "1.1.0"
        }
    })

def handle_tools_list(id, params):
    """Handle tools/list request."""
    send_response(id, {"tools": TOOLS})

def handle_tools_call(id, params):
    """Handle tools/call request."""
    tool_name = params.get("name")
    arguments = params.get("arguments", {})
    
    if tool_name == "knowledge_search":
        result = knowledge_search(
            query=arguments.get("query", ""),
            limit=arguments.get("limit", 10),
            min_confidence=arguments.get("min_confidence", 0.3)
        )
    elif tool_name == "knowledge_recall":
        result = knowledge_recall(
            fact_id=arguments.get("fact_id"),
            query=arguments.get("query")
        )
    elif tool_name == "knowledge_store":
        result = knowledge_store(
            content=arguments.get("content", ""),
            source=arguments.get("source", "explicit"),
            confidence=arguments.get("confidence", 0.9),
            tags=arguments.get("tags")
        )
    elif tool_name == "knowledge_stats":
        result = knowledge_stats()
    else:
        send_response(id, error={"code": -32601, "message": f"Unknown tool: {tool_name}"})
        return
    
    send_response(id, {
        "content": [
            {"type": "text", "text": json.dumps(result, indent=2)}
        ]
    })

def main():
    """Main MCP server loop."""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        
        try:
            request = json.loads(line)
        except json.JSONDecodeError:
            continue
        
        method = request.get("method")
        id = request.get("id")
        params = request.get("params", {})
        
        if method == "initialize":
            handle_initialize(id, params)
        elif method == "tools/list":
            handle_tools_list(id, params)
        elif method == "tools/call":
            handle_tools_call(id, params)
        elif method == "notifications/initialized":
            pass  # Acknowledgment, no response needed
        else:
            if id is not None:
                send_response(id, error={"code": -32601, "message": f"Unknown method: {method}"})

if __name__ == "__main__":
    main()
```

### scripts/memory-cli.py

```python
#!/usr/bin/env python3
"""
SurrealDB Knowledge Graph Memory CLI

Commands:
  store     - Store a new fact
  search    - Semantic search for facts
  get       - Get a fact with context
  relate    - Create relationship between facts
  decay     - Apply time decay to all facts
  prune     - Remove low-confidence stale facts
  consolidate - Merge near-duplicate facts
  maintain  - Run full maintenance cycle
  stats     - Show database statistics
"""

import argparse
import asyncio
import json
import os
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

import yaml

try:
    from surrealdb import Surreal
except ImportError:
    print("ERROR: surrealdb package not installed. Run: pip install surrealdb")
    sys.exit(1)

try:
    import openai
except ImportError:
    openai = None

# ============================================
# Configuration
# ============================================

DEFAULT_CONFIG = {
    "connection": "ws://localhost:8000/rpc",
    "namespace": "openclaw",
    "database": "memory",
    "user": "root",
    "password": "root",
    "embedding": {
        "provider": "openai",
        "model": "text-embedding-3-small",
        "dimensions": 1536,
    },
    "confidence": {
        "initial_explicit": 0.9,
        "initial_inferred": 0.6,
        "support_threshold": 0.7,
        "support_transfer": 0.15,
        "support_max_boost": 0.2,
        "contradict_threshold": 0.7,
        "contradict_drain": 0.20,
        "entity_boost": 0.02,
        "entity_threshold": 0.8,
        "decay_rate": 0.05,
    },
    "maintenance": {
        "prune_after_days": 30,
        "min_confidence": 0.2,
        "consolidate_similarity": 0.95,
    },
}


def load_config() -> dict:
    """Load configuration from file or use defaults."""
    config_paths = [
        Path.home() / ".openclaw" / "surrealdb-memory.yaml",
        Path.home() / ".config" / "openclaw" / "surrealdb-memory.yaml",
        Path("surrealdb-memory.yaml"),
    ]
    
    for path in config_paths:
        if path.exists():
            with open(path) as f:
                user_config = yaml.safe_load(f)
                # Merge with defaults
                config = DEFAULT_CONFIG.copy()
                if user_config:
                    for key, value in user_config.items():
                        if isinstance(value, dict) and key in config:
                            config[key].update(value)
                        else:
                            config[key] = value
                return config
    
    return DEFAULT_CONFIG


CONFIG = load_config()

# ============================================
# Embedding
# ============================================

def get_embedding(text: str) -> list[float]:
    """Generate embedding for text using configured provider."""
    provider = CONFIG["embedding"]["provider"]
    model = CONFIG["embedding"]["model"]
    
    if provider == "openai":
        if openai is None:
            raise RuntimeError("openai package not installed")
        
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY environment variable not set")
        
        client = openai.OpenAI(api_key=api_key)
        response = client.embeddings.create(input=text, model=model)
        return response.data[0].embedding
    
    else:
        raise RuntimeError(f"Unknown embedding provider: {provider}")


# ============================================
# Entity Extraction (Simple)
# ============================================

def extract_entities(text: str) -> list[dict]:
    """Extract entities from text using simple patterns."""
    entities = []
    
    # Capitalized words (potential names/proper nouns)
    # Skip common words and sentence starters
    skip_words = {"the", "a", "an", "this", "that", "it", "i", "we", "they", "he", "she"}
    words = re.findall(r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\b', text)
    
    for word in words:
        if word.lower() not in skip_words:
            entities.append({
                "name": word,
                "type": "unknown",  # Could enhance with NER
            })
    
    # Project patterns (word-word, CamelCase)
    projects = re.findall(r'\b([a-z]+-[a-z]+|[A-Z][a-z]+[A-Z][a-z]+)\b', text)
    for project in projects:
        entities.append({
            "name": project,
            "type": "project",
        })
    
    # Deduplicate
    seen = set()
    unique = []
    for e in entities:
        key = e["name"].lower()
        if key not in seen:
            seen.add(key)
            unique.append(e)
    
    return unique


# ============================================
# Contradiction Detection
# ============================================

NEGATION_PATTERNS = [
    (r"(.+) is (.+)", r"\1 is not \2"),
    (r"(.+) is not (.+)", r"\1 is \2"),
    (r"(.+) prefers (.+)", r"\1 dislikes \2"),
    (r"(.+) likes (.+)", r"\1 dislikes \2"),
    (r"(.+) always (.+)", r"\1 never \2"),
    (r"(.+) never (.+)", r"\1 always \2"),
]


def check_contradiction(fact1: str, fact2: str) -> float:
    """Check if two facts contradict. Returns contradiction strength (0-1)."""
    f1_lower = fact1.lower().strip()
    f2_lower = fact2.lower().strip()
    
    # Direct negation check
    for pattern, negated in NEGATION_PATTERNS:
        match1 = re.match(pattern, f1_lower)
        if match1:
            negated_form = re.sub(pattern, negated, f1_lower)
            if negated_form in f2_lower or f2_lower in negated_form:
                return 0.8
    
    # Check for opposing sentiment words
    positive = {"likes", "prefers", "enjoys", "loves", "wants", "always", "good", "yes"}
    negative = {"dislikes", "hates", "avoids", "never", "bad", "no", "not"}
    
    f1_words = set(f1_lower.split())
    f2_words = set(f2_lower.split())
    
    # Same subject but opposite sentiment
    common = f1_words & f2_words
    if len(common) >= 2:  # Share subject
        f1_pos = f1_words & positive
        f1_neg = f1_words & negative
        f2_pos = f2_words & positive
        f2_neg = f2_words & negative
        
        if (f1_pos and f2_neg) or (f1_neg and f2_pos):
            return 0.6
    
    return 0.0


# ============================================
# Database Operations
# ============================================

class MemoryDB:
    def __init__(self):
        self.db: Optional[Surreal] = None
    
    async def connect(self):
        """Connect to SurrealDB."""
        # Newer SDK versions use http:// URL and connect in constructor
        url = CONFIG["connection"]
        if url.startswith("ws://"):
            url = url.replace("ws://", "http://").replace("/rpc", "")
        self.db = Surreal(url)
        self.db.signin({"username": CONFIG["user"], "password": CONFIG["password"]})
        self.db.use(CONFIG["namespace"], CONFIG["database"])
    
    async def close(self):
        """Close database connection."""
        if self.db:
            self.db.close()
    
    async def store_fact(
        self,
        content: str,
        source: str = "inferred",
        confidence: Optional[float] = None,
        tags: Optional[list[str]] = None,
    ) -> dict:
        """Store a new fact with embedding and entity extraction."""
        
        # Set confidence based on source
        if confidence is None:
            if source == "explicit":
                confidence = CONFIG["confidence"]["initial_explicit"]
            else:
                confidence = CONFIG["confidence"]["initial_inferred"]
        
        # Generate embedding
        embedding = get_embedding(content)
        
        # Check for similar/contradicting facts
        similar = await self.search(content, max_results=5, min_score=0.85)
        
        # Create the fact
        result = await self.db.create("fact", {
            "content": content,
            "embedding": embedding,
            "source": source,
            "confidence": confidence,
            "tags": tags or [],
        })
        
        fact_id = result[0]["id"] if isinstance(result, list) else result["id"]
        
        # Check for contradictions and create edges
        for sim_fact in similar:
            contradiction_strength = check_contradiction(content, sim_fact["content"])
            if contradiction_strength > 0.5:
                await self.db.query("""
                    RELATE $new->relates_to->$old SET 
                        relationship = "contradicts",
                        strength = $strength,
                        detection_method = "pattern"
                """, {
                    "new": fact_id,
                    "old": sim_fact["id"],
                    "strength": contradiction_strength,
                })
                print(f"  ⚠️  Contradicts: {sim_fact['content'][:50]}...")
        
        # Extract and link entities
        entities = extract_entities(content)
        for entity in entities:
            # Find or create entity
            existing = await self.db.query(
                "SELECT * FROM entity WHERE name = $name",
                {"name": entity["name"]}
            )
            
            if existing and existing[0]:
                entity_id = existing[0][0]["id"]
            else:
                entity_embedding = get_embedding(entity["name"])
                entity_result = await self.db.create("entity", {
                    "name": entity["name"],
                    "type": entity["type"],
                    "embedding": entity_embedding,
                    "confidence": 0.5,
                })
                entity_id = entity_result[0]["id"] if isinstance(entity_result, list) else entity_result["id"]
            
            # Create mention edge
            await self.db.query("""
                RELATE $fact->mentions->$entity SET role = "subject"
            """, {"fact": fact_id, "entity": entity_id})
        
        return {"id": fact_id, "content": content, "confidence": confidence}
    
    async def search(
        self,
        query: str,
        max_results: int = 10,
        min_score: float = 0.5,
    ) -> list[dict]:
        """Semantic search for facts."""
        embedding = get_embedding(query)
        
        results = await self.db.query("""
            SELECT 
                *,
                vector::similarity::cosine(embedding, $embedding) AS similarity,
                fn::effective_confidence(id) AS effective_confidence,
                (vector::similarity::cosine(embedding, $embedding) * fn::effective_confidence(id)) AS weighted_score
            FROM fact
            WHERE archived = false
                AND vector::similarity::cosine(embedding, $embedding) > $min_score
            ORDER BY weighted_score DESC
            LIMIT $limit
        """, {
            "embedding": embedding,
            "min_score": min_score,
            "limit": max_results,
        })
        
        return results[0] if results else []
    
    async def get_fact_context(self, fact_id: str) -> dict:
        """Get a fact with full context."""
        results = await self.db.query(
            "RETURN fn::get_fact_context($fact_id)",
            {"fact_id": fact_id}
        )
        return results[0][0] if results and results[0] else None
    
    async def apply_decay(self) -> int:
        """Apply time decay to all facts."""
        # Get facts that haven't been accessed in over 30 days
        results = await self.db.query("""
            UPDATE fact SET 
                confidence = confidence * 0.95
            WHERE last_accessed < time::now() - 30d
            RETURN BEFORE
        """)
        
        count = len(results[0]) if results and results[0] else 0
        return count
    
    async def prune(self) -> dict:
        """Remove low-confidence stale facts."""
        days = CONFIG["maintenance"]["prune_after_days"]
        min_conf = CONFIG["maintenance"]["min_confidence"]
        
        # Archive heavily contradicted facts
        archived = await self.db.query(f"""
            UPDATE fact SET archived = true
            WHERE fn::effective_confidence(id) < 0.3
                AND fn::contradiction_drain(id) > 0.3
            RETURN BEFORE
        """)
        
        # Delete low-confidence stale facts
        deleted = await self.db.query(f"""
            DELETE FROM fact 
            WHERE fn::effective_confidence(id) < {min_conf}
                AND last_confirmed < time::now() - {days}d
            RETURN BEFORE
        """)
        
        # Cleanup orphaned edges
        await self.db.query("""
            DELETE FROM relates_to WHERE in.archived = true OR out.archived = true;
            DELETE FROM mentions WHERE in.archived = true;
        """)
        
        # Cleanup orphaned entities
        await self.db.query(f"""
            DELETE FROM entity 
            WHERE count(<-mentions) = 0 
                AND created_at < time::now() - {days}d
        """)
        
        return {
            "archived": len(archived[0]) if archived and archived[0] else 0,
            "deleted": len(deleted[0]) if deleted and deleted[0] else 0,
        }
    
    async def consolidate(self) -> int:
        """Merge near-duplicate facts."""
        threshold = CONFIG["maintenance"]["consolidate_similarity"]
        
        # Find potential duplicates
        facts = await self.db.query("SELECT * FROM fact WHERE archived = false")
        if not facts or not facts[0]:
            return 0
        
        merged = 0
        facts = facts[0]
        
        for i, fact in enumerate(facts):
            for other in facts[i+1:]:
                # Calculate similarity
                sim_result = await self.db.query("""
                    RETURN vector::similarity::cosine($e1, $e2)
                """, {"e1": fact["embedding"], "e2": other["embedding"]})
                
                similarity = sim_result[0][0] if sim_result and sim_result[0] else 0
                
                if similarity >= threshold:
                    # Keep the one with higher confidence
                    if fact["confidence"] >= other["confidence"]:
                        keep, remove = fact, other
                    else:
                        keep, remove = other, fact
                    
                    # Boost kept fact's confidence slightly
                    await self.db.query("""
                        UPDATE $id SET 
                            confidence = math::min(1.0, confidence + 0.05),
                            last_confirmed = time::now()
                    """, {"id": keep["id"]})
                    
                    # Archive the duplicate
                    await self.db.query("""
                        UPDATE $id SET archived = true
                    """, {"id": remove["id"]})
                    
                    merged += 1
        
        return merged
    
    async def get_stats(self) -> dict:
        """Get database statistics."""
        facts = await self.db.query("SELECT count() FROM fact WHERE archived = false GROUP ALL")
        entities = await self.db.query("SELECT count() FROM entity GROUP ALL")
        edges = await self.db.query("SELECT count() FROM relates_to GROUP ALL")
        
        avg_conf = await self.db.query("""
            SELECT math::mean(confidence) AS avg FROM fact WHERE archived = false GROUP ALL
        """)
        
        return {
            "facts": facts[0][0]["count"] if facts and facts[0] else 0,
            "entities": entities[0][0]["count"] if entities and entities[0] else 0,
            "relationships": edges[0][0]["count"] if edges and edges[0] else 0,
            "avg_confidence": round(avg_conf[0][0]["avg"], 3) if avg_conf and avg_conf[0] else 0,
        }


# ============================================
# CLI Commands
# ============================================

async def cmd_store(args):
    """Store a new fact."""
    db = MemoryDB()
    await db.connect()
    
    try:
        tags = args.tags.split(",") if args.tags else None
        result = await db.store_fact(
            content=args.content,
            source=args.source,
            confidence=args.confidence,
            tags=tags,
        )
        print(f"✓ Stored fact: {result['id']}")
        print(f"  Content: {result['content']}")
        print(f"  Confidence: {result['confidence']}")
    finally:
        await db.close()


async def cmd_search(args):
    """Search for facts."""
    db = MemoryDB()
    await db.connect()
    
    try:
        results = await db.search(
            query=args.query,
            max_results=args.limit,
            min_score=args.min_score,
        )
        
        if not results:
            print("No results found.")
            return
        
        print(f"Found {len(results)} results:\n")
        for i, fact in enumerate(results, 1):
            eff_conf = fact.get("effective_confidence", fact.get("confidence", 0))
            sim = fact.get("similarity", 0)
            print(f"{i}. [{fact['id']}]")
            print(f"   {fact['content']}")
            print(f"   Confidence: {eff_conf:.2f} | Similarity: {sim:.2f}")
            print()
    finally:
        await db.close()


async def cmd_get(args):
    """Get a fact with context."""
    db = MemoryDB()
    await db.connect()
    
    try:
        result = await db.get_fact_context(args.fact_id)
        
        if not result:
            print(f"Fact not found: {args.fact_id}")
            return
        
        print(json.dumps(result, indent=2, default=str))
    finally:
        await db.close()


async def cmd_relate(args):
    """Create a relationship between two facts."""
    db = MemoryDB()
    await db.connect()
    
    try:
        valid_relationships = ["supports", "contradicts", "updates", "elaborates"]
        if args.relationship not in valid_relationships:
            print(f"Invalid relationship. Choose from: {', '.join(valid_relationships)}")
            return
        
        # Ensure fact IDs have proper format
        fact1 = args.fact1 if args.fact1.startswith("fact:") else f"fact:{args.fact1}"
        fact2 = args.fact2 if args.fact2.startswith("fact:") else f"fact:{args.fact2}"
        
        result = await db.db.query("""
            RELATE $from->relates_to->$to SET 
                relationship = $rel,
                strength = $strength,
                detection_method = "manual"
        """, {
            "from": fact1,
            "to": fact2,
            "rel": args.relationship,
            "strength": args.strength,
        })
        
        print(f"✓ Created relationship: {fact1} --[{args.relationship}]--> {fact2}")
    finally:
        await db.close()


async def cmd_decay(args):
    """Apply time decay."""
    db = MemoryDB()
    await db.connect()
    
    try:
        count = await db.apply_decay()
        print(f"✓ Applied decay to {count} facts")
    finally:
        await db.close()


async def cmd_prune(args):
    """Prune low-confidence facts."""
    db = MemoryDB()
    await db.connect()
    
    try:
        result = await db.prune()
        print(f"✓ Pruning complete:")
        print(f"  Archived: {result['archived']} facts")
        print(f"  Deleted: {result['deleted']} facts")
    finally:
        await db.close()


async def cmd_consolidate(args):
    """Consolidate duplicate facts."""
    db = MemoryDB()
    await db.connect()
    
    try:
        count = await db.consolidate()
        print(f"✓ Consolidated {count} duplicate facts")
    finally:
        await db.close()


async def cmd_maintain(args):
    """Run full maintenance cycle."""
    db = MemoryDB()
    await db.connect()
    
    try:
        print("Running maintenance cycle...")
        
        print("\n1. Applying time decay...")
        decay_count = await db.apply_decay()
        print(f"   Decayed: {decay_count} facts")
        
        print("\n2. Pruning stale facts...")
        prune_result = await db.prune()
        print(f"   Archived: {prune_result['archived']}")
        print(f"   Deleted: {prune_result['deleted']}")
        
        print("\n3. Consolidating duplicates...")
        consolidate_count = await db.consolidate()
        print(f"   Merged: {consolidate_count} facts")
        
        print("\n✓ Maintenance complete!")
    finally:
        await db.close()


async def cmd_stats(args):
    """Show database statistics."""
    db = MemoryDB()
    await db.connect()
    
    try:
        stats = await db.get_stats()
        print("=== Knowledge Graph Statistics ===")
        print(f"Facts: {stats['facts']}")
        print(f"Entities: {stats['entities']}")
        print(f"Relationships: {stats['relationships']}")
        print(f"Avg Confidence: {stats['avg_confidence']}")
    finally:
        await db.close()


# ============================================
# Main
# ============================================

def main():
    parser = argparse.ArgumentParser(
        description="SurrealDB Knowledge Graph Memory CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # store
    store_parser = subparsers.add_parser("store", help="Store a new fact")
    store_parser.add_argument("content", help="The fact content")
    store_parser.add_argument("--source", default="explicit", choices=["explicit", "inferred"])
    store_parser.add_argument("--confidence", type=float, help="Initial confidence (0-1)")
    store_parser.add_argument("--tags", help="Comma-separated tags")
    store_parser.set_defaults(func=cmd_store)
    
    # search
    search_parser = subparsers.add_parser("search", help="Search for facts")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("--limit", type=int, default=10)
    search_parser.add_argument("--min-score", type=float, default=0.5)
    search_parser.set_defaults(func=cmd_search)
    
    # get
    get_parser = subparsers.add_parser("get", help="Get fact with context")
    get_parser.add_argument("fact_id", help="Fact ID (e.g., fact:abc123)")
    get_parser.set_defaults(func=cmd_get)
    
    # relate
    relate_parser = subparsers.add_parser("relate", help="Create relationship between facts")
    relate_parser.add_argument("fact1", help="Source fact ID")
    relate_parser.add_argument("relationship", choices=["supports", "contradicts", "updates", "elaborates"],
                               help="Relationship type")
    relate_parser.add_argument("fact2", help="Target fact ID")
    relate_parser.add_argument("--strength", type=float, default=0.5, help="Relationship strength (0-1)")
    relate_parser.set_defaults(func=cmd_relate)
    
    # decay
    decay_parser = subparsers.add_parser("decay", help="Apply time decay")
    decay_parser.set_defaults(func=cmd_decay)
    
    # prune
    prune_parser = subparsers.add_parser("prune", help="Prune stale facts")
    prune_parser.set_defaults(func=cmd_prune)
    
    # consolidate
    consolidate_parser = subparsers.add_parser("consolidate", help="Merge duplicates")
    consolidate_parser.set_defaults(func=cmd_consolidate)
    
    # maintain
    maintain_parser = subparsers.add_parser("maintain", help="Full maintenance")
    maintain_parser.set_defaults(func=cmd_maintain)
    
    # stats
    stats_parser = subparsers.add_parser("stats", help="Show statistics")
    stats_parser.set_defaults(func=cmd_stats)
    
    args = parser.parse_args()
    asyncio.run(args.func(args))


if __name__ == "__main__":
    main()
```

### scripts/migrate-sqlite.py

```python
#!/usr/bin/env python3
"""
Migrate existing OpenClaw SQLite memory to SurrealDB knowledge graph.

Usage:
    python3 migrate-sqlite.py [--source ~/.openclaw/memory/main.sqlite] [--dry-run]
"""

import argparse
import asyncio
import json
import os
import sqlite3
import sys
from pathlib import Path

try:
    from surrealdb import Surreal
except ImportError:
    print("ERROR: surrealdb package not installed. Run: pip install surrealdb")
    sys.exit(1)

try:
    import yaml
except ImportError:
    yaml = None

# Import config from memory-cli
sys.path.insert(0, str(Path(__file__).parent))
from importlib import import_module

# Load config
DEFAULT_CONFIG = {
    "connection": "ws://localhost:8000/rpc",
    "namespace": "openclaw",
    "database": "memory",
    "user": "root",
    "password": "root",
}


def load_config() -> dict:
    """Load configuration."""
    config_paths = [
        Path.home() / ".openclaw" / "surrealdb-memory.yaml",
        Path("surrealdb-memory.yaml"),
    ]
    
    for path in config_paths:
        if path.exists() and yaml:
            with open(path) as f:
                user_config = yaml.safe_load(f)
                config = DEFAULT_CONFIG.copy()
                if user_config:
                    config.update(user_config)
                return config
    
    return DEFAULT_CONFIG


CONFIG = load_config()


def find_sqlite_databases() -> list[Path]:
    """Find existing OpenClaw SQLite memory databases."""
    memory_dir = Path.home() / ".openclaw" / "memory"
    if not memory_dir.exists():
        return []
    
    return list(memory_dir.glob("*.sqlite"))


def read_sqlite_chunks(db_path: Path) -> list[dict]:
    """Read chunks from SQLite database."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            SELECT id, path, source, start_line, end_line, text, embedding, updated_at
            FROM chunks
        """)
        
        rows = cursor.fetchall()
        chunks = []
        
        for row in rows:
            embedding = json.loads(row["embedding"]) if row["embedding"] else None
            chunks.append({
                "id": row["id"],
                "path": row["path"],
                "source": row["source"],
                "start_line": row["start_line"],
                "end_line": row["end_line"],
                "text": row["text"],
                "embedding": embedding,
                "updated_at": row["updated_at"],
            })
        
        return chunks
    finally:
        conn.close()


async def migrate_chunks(chunks: list[dict], db: Surreal, dry_run: bool = False) -> dict:
    """Migrate chunks to SurrealDB facts."""
    stats = {"migrated": 0, "skipped": 0, "errors": 0}
    
    for chunk in chunks:
        try:
            # Skip if no embedding
            if not chunk["embedding"]:
                print(f"  SKIP (no embedding): {chunk['path']}:{chunk['start_line']}")
                stats["skipped"] += 1
                continue
            
            # Determine source type
            source = "migrated"
            if "MEMORY.md" in chunk["path"]:
                source = "explicit"
            
            # Initial confidence based on source file
            confidence = 0.7 if "MEMORY.md" in chunk["path"] else 0.5
            
            if dry_run:
                print(f"  [DRY-RUN] Would migrate: {chunk['path']}:{chunk['start_line']}-{chunk['end_line']}")
                print(f"            Text: {chunk['text'][:80]}...")
                stats["migrated"] += 1
                continue
            
            # Check for existing fact with same content
            existing = await db.query("""
                SELECT * FROM fact WHERE content = $content
            """, {"content": chunk["text"]})
            
            if existing and existing[0]:
                print(f"  SKIP (exists): {chunk['path']}:{chunk['start_line']}")
                stats["skipped"] += 1
                continue
            
            # Create fact
            result = await db.create("fact", {
                "content": chunk["text"],
                "embedding": chunk["embedding"],
                "source": source,
                "confidence": confidence,
                "tags": [chunk["path"]],
                "metadata": {
                    "migrated_from": str(chunk["id"]),
                    "original_path": chunk["path"],
                    "original_lines": f"{chunk['start_line']}-{chunk['end_line']}",
                },
            })
            
            print(f"  ✓ Migrated: {chunk['path']}:{chunk['start_line']}-{chunk['end_line']}")
            stats["migrated"] += 1
            
        except Exception as e:
            print(f"  ERROR: {chunk['path']}:{chunk['start_line']} - {e}")
            stats["errors"] += 1
    
    return stats


async def main():
    parser = argparse.ArgumentParser(description="Migrate SQLite memory to SurrealDB")
    parser.add_argument("--source", type=Path, help="Source SQLite database")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be migrated")
    parser.add_argument("--all", action="store_true", help="Migrate all found databases")
    args = parser.parse_args()
    
    # Find databases to migrate
    if args.source:
        databases = [args.source]
    elif args.all:
        databases = find_sqlite_databases()
    else:
        databases = find_sqlite_databases()
        if not databases:
            print("No SQLite databases found in ~/.openclaw/memory/")
            return
        
        print("Found databases:")
        for i, db in enumerate(databases, 1):
            print(f"  {i}. {db.name}")
        
        choice = input("\nMigrate which? [1/all/none]: ").strip().lower()
        if choice == "none":
            return
        elif choice == "all":
            pass
        elif choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(databases):
                databases = [databases[idx]]
            else:
                print("Invalid choice")
                return
        else:
            databases = [databases[0]]
    
    if not databases:
        print("No databases selected.")
        return
    
    # Connect to SurrealDB
    print("\nConnecting to SurrealDB...")
    db = Surreal(CONFIG["connection"])
    await db.connect()
    await db.signin({"user": CONFIG["user"], "pass": CONFIG["password"]})
    await db.use(CONFIG["namespace"], CONFIG["database"])
    
    try:
        total_stats = {"migrated": 0, "skipped": 0, "errors": 0}
        
        for db_path in databases:
            print(f"\n=== Migrating: {db_path.name} ===")
            
            # Read chunks
            chunks = read_sqlite_chunks(db_path)
            print(f"Found {len(chunks)} chunks")
            
            if not chunks:
                continue
            
            # Migrate
            stats = await migrate_chunks(chunks, db, args.dry_run)
            
            for key in total_stats:
                total_stats[key] += stats[key]
        
        print("\n=== Migration Complete ===")
        print(f"Migrated: {total_stats['migrated']}")
        print(f"Skipped: {total_stats['skipped']}")
        print(f"Errors: {total_stats['errors']}")
        
        if args.dry_run:
            print("\n(This was a dry run. No changes were made.)")
    
    finally:
        await db.close()


if __name__ == "__main__":
    asyncio.run(main())
```

### scripts/migrate-v2.py

```python
#!/usr/bin/env python3
"""
SurrealDB Memory v2 Migration Script

Applies schema v2 changes idempotently - safe to run multiple times.
Handles "already exists" errors gracefully.

Usage:
    python3 migrate-v2.py [--url URL] [--user USER] [--pass PASS]
"""

import argparse
import os
import sys

# Configuration
SURREAL_CONFIG = {
    "connection": os.environ.get("SURREAL_URL", "http://localhost:8000"),
    "namespace": "openclaw",
    "database": "memory",
    "user": os.environ.get("SURREAL_USER", "root"),
    "password": os.environ.get("SURREAL_PASS", "root"),
}

try:
    from surrealdb import Surreal
    DEPS_AVAILABLE = True
except ImportError:
    DEPS_AVAILABLE = False
    print("ERROR: surrealdb package not installed")
    print("Run: pip install surrealdb")
    sys.exit(1)


def get_db():
    """Get database connection."""
    db = Surreal(SURREAL_CONFIG["connection"])
    db.signin({"username": SURREAL_CONFIG["user"], "password": SURREAL_CONFIG["password"]})
    db.use(SURREAL_CONFIG["namespace"], SURREAL_CONFIG["database"])
    return db


STATEMENTS = [
    # Episode table
    ("DEFINE TABLE episode SCHEMAFULL", "episode table"),
    ("DEFINE FIELD task ON TABLE episode TYPE string", "episode.task"),
    ("DEFINE FIELD goal ON TABLE episode TYPE string", "episode.goal"),
    ("DEFINE FIELD started_at ON TABLE episode TYPE option<datetime>", "episode.started_at"),
    ("DEFINE FIELD completed_at ON TABLE episode TYPE option<datetime>", "episode.completed_at"),
    ("DEFINE FIELD outcome ON TABLE episode TYPE string DEFAULT 'in_progress'", "episode.outcome"),
    ("DEFINE FIELD duration_hours ON TABLE episode TYPE option<float>", "episode.duration_hours"),
    ("DEFINE FIELD steps_taken ON TABLE episode TYPE int DEFAULT 0", "episode.steps_taken"),
    ("DEFINE FIELD decisions ON TABLE episode TYPE array DEFAULT []", "episode.decisions"),
    ("DEFINE FIELD problems ON TABLE episode TYPE array DEFAULT []", "episode.problems"),
    ("DEFINE FIELD solutions ON TABLE episode TYPE array DEFAULT []", "episode.solutions"),
    ("DEFINE FIELD key_learnings ON TABLE episode TYPE array DEFAULT []", "episode.key_learnings"),
    ("DEFINE FIELD facts_used ON TABLE episode TYPE array DEFAULT []", "episode.facts_used"),
    ("DEFINE FIELD facts_created ON TABLE episode TYPE array DEFAULT []", "episode.facts_created"),
    ("DEFINE FIELD embedding ON TABLE episode TYPE option<array<float>>", "episode.embedding"),
    ("DEFINE FIELD metadata ON TABLE episode TYPE option<object>", "episode.metadata"),
    ("DEFINE FIELD session_key ON TABLE episode TYPE option<string>", "episode.session_key"),
    ("DEFINE FIELD agent_id ON TABLE episode TYPE string DEFAULT 'main'", "episode.agent_id"),
    ("DEFINE INDEX IF NOT EXISTS episode_embedding_idx ON episode FIELDS embedding MTREE DIMENSION 1536 DIST COSINE", "episode embedding index"),
    ("DEFINE INDEX IF NOT EXISTS episode_outcome_idx ON episode FIELDS outcome", "episode outcome index"),
    ("DEFINE INDEX IF NOT EXISTS episode_agent_idx ON episode FIELDS agent_id", "episode agent index"),
    
    # Working memory table
    ("DEFINE TABLE working_memory SCHEMAFULL", "working_memory table"),
    ("DEFINE FIELD session_key ON TABLE working_memory TYPE string", "wm.session_key"),
    ("DEFINE FIELD agent_id ON TABLE working_memory TYPE string DEFAULT 'main'", "wm.agent_id"),
    ("DEFINE FIELD goal ON TABLE working_memory TYPE string", "wm.goal"),
    ("DEFINE FIELD plan ON TABLE working_memory TYPE array DEFAULT []", "wm.plan"),
    ("DEFINE FIELD decisions_made ON TABLE working_memory TYPE array DEFAULT []", "wm.decisions_made"),
    ("DEFINE FIELD blocked_on ON TABLE working_memory TYPE option<string>", "wm.blocked_on"),
    ("DEFINE FIELD confidence ON TABLE working_memory TYPE float DEFAULT 0.5", "wm.confidence"),
    ("DEFINE FIELD iteration ON TABLE working_memory TYPE int DEFAULT 0", "wm.iteration"),
    ("DEFINE FIELD created_at ON TABLE working_memory TYPE datetime DEFAULT time::now()", "wm.created_at"),
    ("DEFINE FIELD updated_at ON TABLE working_memory TYPE datetime DEFAULT time::now()", "wm.updated_at"),
    ("DEFINE FIELD metadata ON TABLE working_memory TYPE option<object>", "wm.metadata"),
    ("DEFINE INDEX IF NOT EXISTS wm_session_idx ON working_memory FIELDS session_key", "wm session index"),
    ("DEFINE INDEX IF NOT EXISTS wm_agent_idx ON working_memory FIELDS agent_id", "wm agent index"),
    
    # Fact table upgrades
    ("DEFINE FIELD scope ON TABLE fact TYPE string DEFAULT 'agent'", "fact.scope"),
    ("DEFINE FIELD client_id ON TABLE fact TYPE option<string>", "fact.client_id"),
    ("DEFINE FIELD agent_id ON TABLE fact TYPE string DEFAULT 'main'", "fact.agent_id"),
    ("DEFINE FIELD success_count ON TABLE fact TYPE int DEFAULT 0", "fact.success_count"),
    ("DEFINE FIELD failure_count ON TABLE fact TYPE int DEFAULT 0", "fact.failure_count"),
    ("DEFINE FIELD last_outcome ON TABLE fact TYPE option<string>", "fact.last_outcome"),
    ("DEFINE INDEX IF NOT EXISTS fact_scope_idx ON fact FIELDS scope", "fact scope index"),
    ("DEFINE INDEX IF NOT EXISTS fact_agent_idx ON fact FIELDS agent_id", "fact agent index"),
    
    # Entity upgrades
    ("DEFINE FIELD scope ON TABLE entity TYPE string DEFAULT 'agent'", "entity.scope"),
    ("DEFINE FIELD client_id ON TABLE entity TYPE option<string>", "entity.client_id"),
    ("DEFINE FIELD agent_id ON TABLE entity TYPE string DEFAULT 'main'", "entity.agent_id"),
]


def main():
    parser = argparse.ArgumentParser(description="Apply SurrealDB Memory v2 schema")
    parser.add_argument("--url", default=SURREAL_CONFIG["connection"], help="SurrealDB URL")
    parser.add_argument("--user", default=SURREAL_CONFIG["user"], help="Username")
    parser.add_argument("--password", "--pass", default=SURREAL_CONFIG["password"], help="Password")
    parser.add_argument("--force", action="store_true", help="Drop and recreate tables")
    args = parser.parse_args()
    
    SURREAL_CONFIG["connection"] = args.url
    SURREAL_CONFIG["user"] = args.user
    SURREAL_CONFIG["password"] = args.password
    
    print(f"=== SurrealDB Memory v2 Migration ===")
    print(f"URL: {SURREAL_CONFIG['connection']}")
    print(f"NS/DB: {SURREAL_CONFIG['namespace']}/{SURREAL_CONFIG['database']}")
    print()
    
    try:
        db = get_db()
    except Exception as e:
        print(f"ERROR: Could not connect to SurrealDB: {e}")
        print("Start it with: surreal start --user root --pass root file:~/.openclaw/memory/knowledge.db")
        sys.exit(1)
    
    if args.force:
        print("Force mode: dropping episode and working_memory tables...")
        try:
            db.query("REMOVE TABLE episode")
            db.query("REMOVE TABLE working_memory")
        except:
            pass
        print()
    
    success = 0
    skipped = 0
    errors = 0
    
    for stmt, desc in STATEMENTS:
        try:
            db.query(stmt)
            print(f"✓ {desc}")
            success += 1
        except Exception as e:
            err = str(e)
            if "already exists" in err.lower():
                print(f"○ {desc} (already exists)")
                skipped += 1
            else:
                print(f"✗ {desc}: {err[:60]}")
                errors += 1
    
    print()
    print(f"=== Migration Complete ===")
    print(f"Applied: {success}, Skipped: {skipped}, Errors: {errors}")
    
    if errors == 0:
        print()
        print("New capabilities:")
        print("  • Episodes table for task histories")
        print("  • Working memory snapshots")
        print("  • Scoped facts (global/client/agent)")
        print("  • Outcome-based confidence calibration")
        print()
        print("Next steps:")
        print("  1. Update MCP config to use mcp-server-v2.py")
        print("  2. Create .working-memory/ directory in workspace")
        print("  3. Start using episode_* and working_memory_* tools")


if __name__ == "__main__":
    main()
```

### scripts/migrate-v2.sh

```shell
#!/bin/bash
# Migrate SurrealDB Knowledge Graph to v2 schema
# Adds: Episodes, Working Memory, Scoping, Outcome Calibration

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCHEMA_FILE="$SCRIPT_DIR/schema-v2.sql"
SURREAL_URL="${SURREAL_URL:-http://localhost:8000}"
SURREAL_NS="${SURREAL_NS:-openclaw}"
SURREAL_DB="${SURREAL_DB:-memory}"
SURREAL_USER="${SURREAL_USER:-root}"
SURREAL_PASS="${SURREAL_PASS:-root}"

echo "=== SurrealDB Memory v2 Migration ==="
echo "URL: $SURREAL_URL"
echo "NS/DB: $SURREAL_NS/$SURREAL_DB"
echo ""

# Check if SurrealDB is running
if ! curl -s "$SURREAL_URL/health" > /dev/null 2>&1; then
    echo "ERROR: SurrealDB not reachable at $SURREAL_URL"
    echo "Start it with: surreal start --user root --pass root file:~/.openclaw/memory/knowledge.db"
    exit 1
fi

# Check if schema file exists
if [ ! -f "$SCHEMA_FILE" ]; then
    echo "ERROR: Schema file not found: $SCHEMA_FILE"
    exit 1
fi

echo "Applying v2 schema..."
echo ""

# Use surreal CLI if available, otherwise use HTTP API
if command -v surreal &> /dev/null || [ -f ~/.surrealdb/surreal ]; then
    SURREAL_BIN="${SURREAL_BIN:-$(command -v surreal || echo ~/.surrealdb/surreal)}"
    
    "$SURREAL_BIN" import \
        --endpoint "$SURREAL_URL" \
        --namespace "$SURREAL_NS" \
        --database "$SURREAL_DB" \
        --username "$SURREAL_USER" \
        --password "$SURREAL_PASS" \
        "$SCHEMA_FILE"
else
    # Use Python as fallback
    python3 << EOF
import sys
sys.path.insert(0, "$SCRIPT_DIR")

from surrealdb import Surreal

db = Surreal("$SURREAL_URL")
db.signin({"username": "$SURREAL_USER", "password": "$SURREAL_PASS"})
db.use("$SURREAL_NS", "$SURREAL_DB")

with open("$SCHEMA_FILE") as f:
    schema = f.read()

# Execute each statement
for stmt in schema.split(';'):
    stmt = stmt.strip()
    if stmt and not stmt.startswith('--'):
        try:
            db.query(stmt)
            print(f"✓ Executed: {stmt[:60]}...")
        except Exception as e:
            print(f"⚠ Warning: {e}")

print("\nSchema v2 applied successfully!")
EOF
fi

echo ""
echo "=== Migration Complete ==="
echo ""
echo "New capabilities:"
echo "  • Episodes table for task histories"
echo "  • Working memory snapshots"
echo "  • Scoped facts (global/client/agent)"
echo "  • Outcome-based confidence calibration"
echo "  • Context-aware retrieval functions"
echo ""
echo "Next steps:"
echo "  1. Update MCP config to use mcp-server-v2.py"
echo "  2. Create .working-memory/ directory in workspace"
echo "  3. Start using episode_* and working_memory_* tools"
echo ""
```

### scripts/requirements.txt

```text
surrealdb>=0.3.0
openai>=1.0.0
pyyaml>=6.0
```

### scripts/schema-v2-additive.sql

```sql
-- SurrealDB Knowledge Graph Memory Schema v2.0 - Additive Migration
-- Only adds NEW tables and indexes; modifies existing fields safely
-- Run with: surreal import --conn http://localhost:8000 --ns openclaw --db memory schema-v2-additive.surql

-- ============================================
-- NEW TABLE: Episodes (Task Histories)
-- ============================================

DEFINE TABLE IF NOT EXISTS episode SCHEMAFULL;
DEFINE FIELD task ON TABLE episode TYPE string;
DEFINE FIELD goal ON TABLE episode TYPE string;
DEFINE FIELD started_at ON TABLE episode TYPE option<datetime>;
DEFINE FIELD completed_at ON TABLE episode TYPE option<datetime>;
DEFINE FIELD outcome ON TABLE episode TYPE string DEFAULT "in_progress";
DEFINE FIELD duration_hours ON TABLE episode TYPE option<float>;
DEFINE FIELD steps_taken ON TABLE episode TYPE int DEFAULT 0;
DEFINE FIELD decisions ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD problems ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD solutions ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD key_learnings ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD facts_used ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD facts_created ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD embedding ON TABLE episode TYPE option<array<float>>;
DEFINE FIELD metadata ON TABLE episode TYPE object DEFAULT {};
DEFINE FIELD session_key ON TABLE episode TYPE option<string>;
DEFINE FIELD agent_id ON TABLE episode TYPE string DEFAULT "main";

DEFINE INDEX IF NOT EXISTS episode_embedding_idx ON episode FIELDS embedding MTREE DIMENSION 1536 DIST COSINE;
DEFINE INDEX IF NOT EXISTS episode_outcome_idx ON episode FIELDS outcome;
DEFINE INDEX IF NOT EXISTS episode_agent_idx ON episode FIELDS agent_id;

-- ============================================
-- NEW TABLE: Working Memory Snapshots
-- ============================================

DEFINE TABLE IF NOT EXISTS working_memory SCHEMAFULL;
DEFINE FIELD session_key ON TABLE working_memory TYPE string;
DEFINE FIELD agent_id ON TABLE working_memory TYPE string DEFAULT "main";
DEFINE FIELD goal ON TABLE working_memory TYPE string;
DEFINE FIELD plan ON TABLE working_memory TYPE array DEFAULT [];
DEFINE FIELD decisions_made ON TABLE working_memory TYPE array DEFAULT [];
DEFINE FIELD blocked_on ON TABLE working_memory TYPE option<string>;
DEFINE FIELD confidence ON TABLE working_memory TYPE float DEFAULT 0.5;
DEFINE FIELD iteration ON TABLE working_memory TYPE int DEFAULT 0;
DEFINE FIELD created_at ON TABLE working_memory TYPE datetime DEFAULT time::now();
DEFINE FIELD updated_at ON TABLE working_memory TYPE datetime DEFAULT time::now();
DEFINE FIELD metadata ON TABLE working_memory TYPE object DEFAULT {};

DEFINE INDEX IF NOT EXISTS wm_session_idx ON working_memory FIELDS session_key;
DEFINE INDEX IF NOT EXISTS wm_agent_idx ON working_memory FIELDS agent_id;
```

### scripts/schema-v2.sql

```sql
-- SurrealDB Knowledge Graph Memory Schema v2.0
-- Adds: Episodes, Working Memory support, Scoping, Outcome Calibration
-- 
-- MIGRATION: Run via Python for idempotent application:
--   python3 scripts/migrate-v2.py
-- 
-- Or manually per statement (DEFINE FIELD errors if exists, which is fine)

-- ============================================
-- NEW TABLE: Episodes (Task Histories)
-- ============================================

DEFINE TABLE episode SCHEMAFULL;
DEFINE FIELD task ON TABLE episode TYPE string;
DEFINE FIELD goal ON TABLE episode TYPE string;
DEFINE FIELD started_at ON TABLE episode TYPE option<datetime>;
DEFINE FIELD completed_at ON TABLE episode TYPE option<datetime>;
DEFINE FIELD outcome ON TABLE episode TYPE string DEFAULT "in_progress";
DEFINE FIELD duration_hours ON TABLE episode TYPE option<float>;
DEFINE FIELD steps_taken ON TABLE episode TYPE int DEFAULT 0;
DEFINE FIELD decisions ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD problems ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD solutions ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD key_learnings ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD facts_used ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD facts_created ON TABLE episode TYPE array DEFAULT [];
DEFINE FIELD embedding ON TABLE episode TYPE option<array<float>>;
DEFINE FIELD metadata ON TABLE episode TYPE option<object>;
DEFINE FIELD session_key ON TABLE episode TYPE option<string>;
DEFINE FIELD agent_id ON TABLE episode TYPE string DEFAULT "main";

DEFINE INDEX episode_embedding_idx ON episode FIELDS embedding MTREE DIMENSION 1536 DIST COSINE;
DEFINE INDEX episode_outcome_idx ON episode FIELDS outcome;
DEFINE INDEX episode_agent_idx ON episode FIELDS agent_id;

-- ============================================
-- NEW TABLE: Working Memory Snapshots (optional DB backup)
-- ============================================

DEFINE TABLE working_memory SCHEMAFULL;
DEFINE FIELD session_key ON TABLE working_memory TYPE string;
DEFINE FIELD agent_id ON TABLE working_memory TYPE string DEFAULT "main";
DEFINE FIELD goal ON TABLE working_memory TYPE string;
DEFINE FIELD plan ON TABLE working_memory TYPE array DEFAULT [];
DEFINE FIELD decisions_made ON TABLE working_memory TYPE array DEFAULT [];
DEFINE FIELD blocked_on ON TABLE working_memory TYPE option<string>;
DEFINE FIELD confidence ON TABLE working_memory TYPE float DEFAULT 0.5;
DEFINE FIELD iteration ON TABLE working_memory TYPE int DEFAULT 0;
DEFINE FIELD created_at ON TABLE working_memory TYPE datetime DEFAULT time::now();
DEFINE FIELD updated_at ON TABLE working_memory TYPE datetime DEFAULT time::now();
DEFINE FIELD metadata ON TABLE working_memory TYPE option<object>;

DEFINE INDEX wm_session_idx ON working_memory FIELDS session_key;
DEFINE INDEX wm_agent_idx ON working_memory FIELDS agent_id;

-- ============================================
-- UPGRADES TO EXISTING TABLES
-- ============================================

-- Add scope fields to facts (for multi-tenant support)
DEFINE FIELD scope ON TABLE fact TYPE string DEFAULT "agent";
DEFINE FIELD client_id ON TABLE fact TYPE option<string>;
DEFINE FIELD agent_id ON TABLE fact TYPE string DEFAULT "main";

-- Add outcome tracking to facts
DEFINE FIELD success_count ON TABLE fact TYPE int DEFAULT 0;
DEFINE FIELD failure_count ON TABLE fact TYPE int DEFAULT 0;
DEFINE FIELD last_outcome ON TABLE fact TYPE option<string>;

-- Indexes for scoped queries
DEFINE INDEX fact_scope_idx ON fact FIELDS scope;
DEFINE INDEX fact_agent_idx ON fact FIELDS agent_id;

-- Add scope to entities
DEFINE FIELD scope ON TABLE entity TYPE string DEFAULT "agent";
DEFINE FIELD client_id ON TABLE entity TYPE option<string>;
DEFINE FIELD agent_id ON TABLE entity TYPE string DEFAULT "main";

-- ============================================
-- FUNCTIONS: Outcome-Based Confidence
-- ============================================

-- Calculate confidence adjustment based on outcome history
DEFINE FUNCTION fn::outcome_adjustment($fact_id: record<fact>) {
  LET $fact = SELECT success_count, failure_count FROM $fact_id;
  LET $successes = $fact[0].success_count OR 0;
  LET $failures = $fact[0].failure_count OR 0;
  LET $total = $successes + $failures;
  
  IF $total = 0 THEN RETURN 0 END;
  
  LET $win_rate = $successes / $total;
  LET $adjustment = ($win_rate - 0.5) * 0.2;
  
  RETURN $adjustment;
};

-- Enhanced effective confidence with outcome calibration
DEFINE FUNCTION fn::effective_confidence_v2($fact_id: record<fact>) {
  LET $fact = SELECT confidence FROM $fact_id;
  LET $base = $fact[0].confidence OR 0;
  
  LET $boost = fn::inherited_boost($fact_id);
  LET $entity = fn::entity_boost($fact_id);
  LET $drain = fn::contradiction_drain($fact_id);
  LET $decay = fn::time_decay($fact_id);
  LET $outcome = fn::outcome_adjustment($fact_id);
  
  LET $effective = $base + $boost + $entity + $outcome - $drain - $decay;
  
  RETURN IF $effective > 1.0 THEN 1.0 
    ELSE IF $effective < 0.0 THEN 0.0 
    ELSE $effective END;
};

-- ============================================
-- FUNCTIONS: Scoped Search
-- ============================================

DEFINE FUNCTION fn::scoped_search($query_embedding: array<float>, $scope: string, $client_id: option<string>, $agent_id: string, $limit: int) {
  SELECT 
    *,
    vector::similarity::cosine(embedding, $query_embedding) AS similarity,
    fn::effective_confidence_v2(id) AS effective_confidence,
    IF scope = 'agent' AND agent_id = $agent_id THEN 
      vector::similarity::cosine(embedding, $query_embedding) * fn::effective_confidence_v2(id) * 1.3
    ELSE IF scope = 'client' AND client_id = $client_id THEN 
      vector::similarity::cosine(embedding, $query_embedding) * fn::effective_confidence_v2(id) * 1.1
    ELSE 
      vector::similarity::cosine(embedding, $query_embedding) * fn::effective_confidence_v2(id)
    END AS weighted_score
  FROM fact
  WHERE archived = false
    AND (scope = 'global' OR client_id = $client_id OR (scope = 'agent' AND agent_id = $agent_id))
  ORDER BY weighted_score DESC
  LIMIT $limit;
};

-- ============================================
-- FUNCTIONS: Episode Search
-- ============================================

DEFINE FUNCTION fn::search_episodes($query_embedding: array<float>, $agent_id: string, $limit: int) {
  SELECT 
    *,
    vector::similarity::cosine(embedding, $query_embedding) AS similarity
  FROM episode
  WHERE embedding IS NOT NONE
    AND agent_id = $agent_id
  ORDER BY similarity DESC
  LIMIT $limit;
};
```

### scripts/schema.sql

```sql
-- SurrealDB Knowledge Graph Memory Schema
-- Version: 1.0.1
-- Note: Uses OVERWRITE to make schema idempotent (safe to re-run)

-- ============================================
-- TABLES
-- ============================================

-- Facts: Individual pieces of knowledge
DEFINE TABLE fact SCHEMAFULL OVERWRITE;
DEFINE FIELD content ON fact TYPE string;
DEFINE FIELD embedding ON fact TYPE array<float>;
DEFINE FIELD source ON fact TYPE string DEFAULT "inferred";  -- explicit, inferred, migrated
DEFINE FIELD confidence ON fact TYPE float DEFAULT 0.6;
DEFINE FIELD created_at ON fact TYPE datetime DEFAULT time::now();
DEFINE FIELD last_confirmed ON fact TYPE datetime DEFAULT time::now();
DEFINE FIELD last_accessed ON fact TYPE datetime DEFAULT time::now();
DEFINE FIELD access_count ON fact TYPE int DEFAULT 0;
DEFINE FIELD tags ON fact TYPE array<string> DEFAULT [];
DEFINE FIELD archived ON fact TYPE bool DEFAULT false;
DEFINE FIELD metadata ON fact TYPE object DEFAULT {};

-- Entities: People, projects, concepts, places
DEFINE TABLE entity SCHEMAFULL OVERWRITE;
DEFINE FIELD name ON entity TYPE string;
DEFINE FIELD type ON entity TYPE string;  -- person, project, concept, place, organization
DEFINE FIELD aliases ON entity TYPE array<string> DEFAULT [];
DEFINE FIELD embedding ON entity TYPE array<float>;
DEFINE FIELD confidence ON entity TYPE float DEFAULT 0.5;
DEFINE FIELD created_at ON entity TYPE datetime DEFAULT time::now();
DEFINE FIELD metadata ON entity TYPE object DEFAULT {};

-- ============================================
-- EDGE TABLES (TYPE RELATION for graph edges)
-- ============================================

-- Relationships between facts
DEFINE TABLE relates_to TYPE RELATION SCHEMAFULL;
DEFINE FIELD relationship ON relates_to TYPE string;  -- supports, contradicts, updates, elaborates
DEFINE FIELD strength ON relates_to TYPE float DEFAULT 0.5;
DEFINE FIELD detected_at ON relates_to TYPE datetime DEFAULT time::now();
DEFINE FIELD detection_method ON relates_to TYPE string DEFAULT "similarity";  -- similarity, negation, llm, manual

-- Facts mention entities
DEFINE TABLE mentions TYPE RELATION SCHEMAFULL;
DEFINE FIELD role ON mentions TYPE string DEFAULT "subject";  -- subject, object, context
DEFINE FIELD created_at ON mentions TYPE datetime DEFAULT time::now();

-- ============================================
-- INDEXES
-- ============================================

-- Vector index for semantic search on facts
DEFINE INDEX fact_embedding_idx ON fact FIELDS embedding MTREE DIMENSION 1536 DIST COSINE;

-- Vector index for entity search
DEFINE INDEX entity_embedding_idx ON entity FIELDS embedding MTREE DIMENSION 1536 DIST COSINE;

-- Fast lookups
DEFINE INDEX fact_source_idx ON fact FIELDS source;
DEFINE INDEX fact_archived_idx ON fact FIELDS archived;
DEFINE INDEX fact_confidence_idx ON fact FIELDS confidence;
DEFINE INDEX entity_type_idx ON entity FIELDS type;
DEFINE INDEX entity_name_idx ON entity FIELDS name;

-- ============================================
-- FUNCTIONS: Confidence Calculations
-- ============================================

-- Inherited boost from supporting high-confidence facts
DEFINE FUNCTION fn::inherited_boost($fact_id: record<fact>) {
  LET $threshold = 0.7;
  LET $transfer_rate = 0.15;
  LET $max_boost = 0.2;
  
  LET $supporters = SELECT in.confidence AS conf, strength 
    FROM relates_to 
    WHERE out = $fact_id 
      AND relationship = "supports"
      AND in.confidence >= $threshold;
  
  LET $total = math::sum((SELECT (conf * strength * $transfer_rate) AS boost FROM $supporters).boost);
  
  RETURN IF $total > $max_boost THEN $max_boost ELSE $total END;
};

-- Confidence drain from contradicting high-confidence facts
DEFINE FUNCTION fn::contradiction_drain($fact_id: record<fact>) {
  LET $threshold = 0.7;
  LET $drain_rate = 0.20;
  
  LET $contradictors = SELECT in.confidence AS conf, strength 
    FROM relates_to 
    WHERE out = $fact_id 
      AND relationship = "contradicts"
      AND in.confidence >= $threshold;
  
  RETURN math::sum((SELECT (conf * strength * $drain_rate) AS drain FROM $contradictors).drain);
};

-- Entity-based boost (mentions well-established entities)
DEFINE FUNCTION fn::entity_boost($fact_id: record<fact>) {
  LET $boost_per_entity = 0.02;
  LET $entity_threshold = 0.8;
  
  LET $strong_entities = SELECT count() AS cnt 
    FROM mentions 
    WHERE in = $fact_id 
      AND out.confidence > $entity_threshold;
  
  RETURN ($strong_entities[0].cnt OR 0) * $boost_per_entity;
};

-- Time decay based on staleness
DEFINE FUNCTION fn::time_decay($fact_id: record<fact>) {
  LET $decay_rate = 0.05;
  LET $fact = SELECT last_confirmed FROM $fact_id;
  LET $days_stale = duration::days(time::now() - $fact[0].last_confirmed);
  LET $months_stale = $days_stale / 30;
  
  RETURN IF $months_stale > 0 THEN $months_stale * $decay_rate ELSE 0 END;
};

-- Final effective confidence
DEFINE FUNCTION fn::effective_confidence($fact_id: record<fact>) {
  LET $fact = SELECT confidence FROM $fact_id;
  LET $base = $fact[0].confidence OR 0;
  
  LET $boost = fn::inherited_boost($fact_id);
  LET $entity = fn::entity_boost($fact_id);
  LET $drain = fn::contradiction_drain($fact_id);
  LET $decay = fn::time_decay($fact_id);
  
  LET $effective = $base + $boost + $entity - $drain - $decay;
  
  RETURN IF $effective > 1.0 THEN 1.0 
    ELSE IF $effective < 0.0 THEN 0.0 
    ELSE $effective END;
};

-- ============================================
-- FUNCTIONS: Search & Retrieval
-- ============================================

-- Search facts with effective confidence weighting
DEFINE FUNCTION fn::search_facts($query_embedding: array<float>, $limit: int) {
  SELECT 
    *,
    vector::similarity::cosine(embedding, $query_embedding) AS similarity,
    fn::effective_confidence(id) AS effective_confidence,
    vector::similarity::cosine(embedding, $query_embedding) * fn::effective_confidence(id) AS weighted_score
  FROM fact
  WHERE archived = false
  ORDER BY weighted_score DESC
  LIMIT $limit;
};

-- Get fact with full context (related facts and entities)
DEFINE FUNCTION fn::get_fact_context($fact_id: record<fact>) {
  LET $fact = SELECT * FROM $fact_id;
  
  LET $supporting = SELECT 
      in.id AS fact_id,
      in.content AS content,
      in.confidence AS confidence,
      strength
    FROM relates_to 
    WHERE out = $fact_id AND relationship = "supports";
  
  LET $contradicting = SELECT 
      in.id AS fact_id,
      in.content AS content,
      in.confidence AS confidence,
      strength
    FROM relates_to 
    WHERE out = $fact_id AND relationship = "contradicts";
  
  LET $entities = SELECT 
      out.id AS entity_id,
      out.name AS name,
      out.type AS type,
      role
    FROM mentions 
    WHERE in = $fact_id;
  
  RETURN {
    fact: $fact[0],
    effective_confidence: fn::effective_confidence($fact_id),
    supporting: $supporting,
    contradicting: $contradicting,
    entities: $entities
  };
};

-- ============================================
-- EVENTS (optional - for real-time updates)
-- ============================================

-- Update last_accessed when fact is queried
DEFINE EVENT fact_accessed ON TABLE fact WHEN $event = "UPDATE" AND $after.access_count > $before.access_count THEN {
  UPDATE $after.id SET last_accessed = time::now();
};
```

### scripts/web-ui.py

```python
#!/usr/bin/env python3
"""
SurrealDB Memory - Web Management UI

A standalone web interface for managing the knowledge graph memory.
Includes installation, health checks, stats, and maintenance operations.

Usage:
    python3 web-ui.py [--port 8765]
    
Then open http://localhost:8765
"""

import argparse
import asyncio
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlparse

# Try imports
try:
    from surrealdb import Surreal
    SURREALDB_AVAILABLE = True
except ImportError:
    SURREALDB_AVAILABLE = False

# ============================================
# Configuration
# ============================================

SCRIPT_DIR = Path(__file__).parent
DATA_DIR = Path.home() / ".openclaw" / "memory"
DB_FILE = DATA_DIR / "knowledge.db"

CONFIG = {
    "connection": "ws://localhost:8000/rpc",
    "namespace": "openclaw",
    "database": "memory",
    "user": "root",
    "password": "root",
}

# ============================================
# Health & Status Checks
# ============================================

def check_surrealdb_installed() -> dict:
    """Check if SurrealDB binary is installed."""
    surreal_path = shutil.which("surreal")
    if surreal_path:
        try:
            result = subprocess.run(
                ["surreal", "version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            version = result.stdout.strip().split("\n")[0] if result.stdout else "unknown"
            return {"installed": True, "path": surreal_path, "version": version}
        except Exception as e:
            return {"installed": True, "path": surreal_path, "version": f"error: {e}"}
    return {"installed": False, "path": None, "version": None}


def check_surrealdb_running() -> dict:
    """Check if SurrealDB server is running."""
    import socket
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex(('localhost', 8000))
        sock.close()
        return {"running": result == 0, "port": 8000}
    except Exception as e:
        return {"running": False, "port": 8000, "error": str(e)}


def check_schema_initialized() -> dict:
    """Check if schema is initialized (requires running server)."""
    if not SURREALDB_AVAILABLE:
        return {"initialized": False, "error": "surrealdb package not installed"}
    
    async def check():
        try:
            db = Surreal(CONFIG["connection"])
            await db.connect()
            await db.signin({"user": CONFIG["user"], "pass": CONFIG["password"]})
            await db.use(CONFIG["namespace"], CONFIG["database"])
            
            # Check if fact table exists
            result = await db.query("INFO FOR DB")
            await db.close()
            
            tables = result[0] if result else {}
            has_fact = "fact" in str(tables)
            return {"initialized": has_fact, "tables": tables}
        except Exception as e:
            return {"initialized": False, "error": str(e)}
    
    return asyncio.run(check())


def check_python_deps() -> dict:
    """Check Python dependencies."""
    deps = {
        "surrealdb": SURREALDB_AVAILABLE,
        "openai": False,
        "yaml": False,
    }
    try:
        import openai
        deps["openai"] = True
    except ImportError:
        pass
    try:
        import yaml
        deps["yaml"] = True
    except ImportError:
        pass
    
    all_ok = all(deps.values())
    return {"ok": all_ok, "dependencies": deps}


def get_full_health() -> dict:
    """Get complete health status."""
    return {
        "timestamp": datetime.now().isoformat(),
        "surrealdb_binary": check_surrealdb_installed(),
        "surrealdb_server": check_surrealdb_running(),
        "schema": check_schema_initialized(),
        "python_deps": check_python_deps(),
        "data_dir": {
            "path": str(DATA_DIR),
            "exists": DATA_DIR.exists(),
        }
    }


# ============================================
# Database Operations
# ============================================

async def get_stats() -> dict:
    """Get database statistics."""
    if not SURREALDB_AVAILABLE:
        return {"error": "surrealdb package not installed"}
    
    try:
        db = Surreal(CONFIG["connection"])
        await db.connect()
        await db.signin({"user": CONFIG["user"], "pass": CONFIG["password"]})
        await db.use(CONFIG["namespace"], CONFIG["database"])
        
        facts = await db.query("SELECT count() FROM fact WHERE archived = false GROUP ALL")
        entities = await db.query("SELECT count() FROM entity GROUP ALL")
        edges = await db.query("SELECT count() FROM relates_to GROUP ALL")
        archived = await db.query("SELECT count() FROM fact WHERE archived = true GROUP ALL")
        
        avg_conf = await db.query("""
            SELECT math::mean(confidence) AS avg FROM fact WHERE archived = false GROUP ALL
        """)
        
        by_source = await db.query("""
            SELECT source, count() AS count FROM fact WHERE archived = false GROUP BY source
        """)
        
        await db.close()
        
        return {
            "facts": facts[0][0]["count"] if facts and facts[0] else 0,
            "entities": entities[0][0]["count"] if entities and entities[0] else 0,
            "relationships": edges[0][0]["count"] if edges and edges[0] else 0,
            "archived": archived[0][0]["count"] if archived and archived[0] else 0,
            "avg_confidence": round(avg_conf[0][0]["avg"], 3) if avg_conf and avg_conf[0] and avg_conf[0][0].get("avg") else 0,
            "by_source": by_source[0] if by_source else [],
        }
    except Exception as e:
        return {"error": str(e)}


async def run_maintenance(operation: str) -> dict:
    """Run maintenance operation."""
    if not SURREALDB_AVAILABLE:
        return {"error": "surrealdb package not installed"}
    
    try:
        db = Surreal(CONFIG["connection"])
        await db.connect()
        await db.signin({"user": CONFIG["user"], "pass": CONFIG["password"]})
        await db.use(CONFIG["namespace"], CONFIG["database"])
        
        result = {"operation": operation}
        
        if operation == "decay":
            res = await db.query("""
                UPDATE fact SET confidence = confidence * 0.95
                WHERE last_accessed < time::now() - 30d AND archived = false
                RETURN BEFORE
            """)
            result["affected"] = len(res[0]) if res and res[0] else 0
            
        elif operation == "prune":
            # Archive contradicted
            archived = await db.query("""
                UPDATE fact SET archived = true
                WHERE confidence < 0.3 AND archived = false
                RETURN BEFORE
            """)
            # Delete very low confidence
            deleted = await db.query("""
                DELETE FROM fact WHERE confidence < 0.2 AND last_confirmed < time::now() - 30d
                RETURN BEFORE
            """)
            result["archived"] = len(archived[0]) if archived and archived[0] else 0
            result["deleted"] = len(deleted[0]) if deleted and deleted[0] else 0
            
        elif operation == "consolidate":
            # This would require more complex logic - just report for now
            result["message"] = "Consolidation requires embedding comparison - run via CLI"
            
        elif operation == "full":
            # Run all
            decay = await db.query("""
                UPDATE fact SET confidence = confidence * 0.95
                WHERE last_accessed < time::now() - 30d AND archived = false
                RETURN BEFORE
            """)
            prune = await db.query("""
                DELETE FROM fact WHERE confidence < 0.2 AND last_confirmed < time::now() - 30d
                RETURN BEFORE
            """)
            result["decay_affected"] = len(decay[0]) if decay and decay[0] else 0
            result["pruned"] = len(prune[0]) if prune and prune[0] else 0
        
        await db.close()
        result["success"] = True
        return result
        
    except Exception as e:
        return {"error": str(e), "success": False}


# ============================================
# Installation / Repair
# ============================================

def install_surrealdb() -> dict:
    """Install SurrealDB binary."""
    try:
        # Detect platform
        import platform
        system = platform.system().lower()
        
        if system == "darwin":
            # macOS - try homebrew first
            if shutil.which("brew"):
                result = subprocess.run(
                    ["brew", "install", "surrealdb/tap/surreal"],
                    capture_output=True,
                    text=True,
                    timeout=300
                )
            else:
                result = subprocess.run(
                    ["sh", "-c", "curl -sSf https://install.surrealdb.com | sh"],
                    capture_output=True,
                    text=True,
                    timeout=300
                )
        elif system == "linux":
            result = subprocess.run(
                ["sh", "-c", "curl -sSf https://install.surrealdb.com | sh"],
                capture_output=True,
                text=True,
                timeout=300
            )
        else:
            return {"success": False, "error": f"Unsupported platform: {system}"}
        
        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


def install_python_deps() -> dict:
    """Install Python dependencies."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "surrealdb", "openai", "pyyaml"],
            capture_output=True,
            text=True,
            timeout=120
        )
        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


def start_surrealdb() -> dict:
    """Start SurrealDB server."""
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        
        # Start in background
        process = subprocess.Popen(
            ["surreal", "start", "--user", "root", "--pass", "root", f"file:{DB_FILE}"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            start_new_session=True
        )
        
        # Wait a moment for startup
        import time
        time.sleep(2)
        
        # Check if running
        if process.poll() is None:
            return {"success": True, "pid": process.pid}
        else:
            stdout, stderr = process.communicate(timeout=5)
            return {
                "success": False,
                "error": stderr.decode() if stderr else "Process exited",
            }
    except Exception as e:
        return {"success": False, "error": str(e)}


def init_schema() -> dict:
    """Initialize database schema."""
    try:
        schema_file = SCRIPT_DIR / "schema.sql"
        if not schema_file.exists():
            return {"success": False, "error": "schema.sql not found"}
        
        result = subprocess.run(
            [
                "surreal", "import",
                "--conn", "http://localhost:8000",
                "--user", "root",
                "--pass", "root",
                "--ns", "openclaw",
                "--db", "memory",
                str(schema_file)
            ],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


def auto_repair() -> dict:
    """Attempt to automatically repair/setup the system."""
    steps = []
    
    # 1. Check/install binary
    binary = check_surrealdb_installed()
    if not binary["installed"]:
        steps.append({"step": "install_binary", "result": install_surrealdb()})
        binary = check_surrealdb_installed()
    else:
        steps.append({"step": "install_binary", "result": {"skipped": True, "reason": "already installed"}})
    
    # 2. Check/install Python deps
    deps = check_python_deps()
    if not deps["ok"]:
        steps.append({"step": "install_python", "result": install_python_deps()})
    else:
        steps.append({"step": "install_python", "result": {"skipped": True, "reason": "all deps installed"}})
    
    # 3. Check/start server
    server = check_surrealdb_running()
    if not server["running"]:
        steps.append({"step": "start_server", "result": start_surrealdb()})
        import time
        time.sleep(2)
    else:
        steps.append({"step": "start_server", "result": {"skipped": True, "reason": "already running"}})
    
    # 4. Check/init schema
    schema = check_schema_initialized()
    if not schema.get("initialized"):
        steps.append({"step": "init_schema", "result": init_schema()})
    else:
        steps.append({"step": "init_schema", "result": {"skipped": True, "reason": "already initialized"}})
    
    # Final health check
    final_health = get_full_health()
    
    return {
        "steps": steps,
        "final_health": final_health,
        "success": (
            final_health["surrealdb_binary"]["installed"] and
            final_health["surrealdb_server"]["running"] and
            final_health["schema"].get("initialized", False)
        )
    }


# ============================================
# Web Server
# ============================================

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SurrealDB Memory - Management UI</title>
    <style>
        :root {
            --bg: #0d1117;
            --bg-secondary: #161b22;
            --border: #30363d;
            --text: #c9d1d9;
            --text-muted: #8b949e;
            --primary: #58a6ff;
            --success: #3fb950;
            --warning: #d29922;
            --danger: #f85149;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.6;
            padding: 20px;
            max-width: 1200px;
            margin: 0 auto;
        }
        h1 { color: var(--primary); margin-bottom: 8px; }
        h2 { color: var(--text); margin: 24px 0 12px; font-size: 18px; }
        .subtitle { color: var(--text-muted); margin-bottom: 24px; }
        .card {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 16px;
        }
        .card-title {
            font-size: 16px;
            font-weight: 600;
            margin-bottom: 12px;
        }
        .row { display: flex; gap: 16px; flex-wrap: wrap; }
        .col { flex: 1; min-width: 280px; }
        .stat {
            text-align: center;
            padding: 16px;
            background: var(--bg);
            border-radius: 6px;
        }
        .stat-value { font-size: 32px; font-weight: 700; color: var(--primary); }
        .stat-label { color: var(--text-muted); font-size: 13px; }
        .status {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 13px;
            font-weight: 500;
        }
        .status-ok { background: rgba(63, 185, 80, 0.15); color: var(--success); }
        .status-warn { background: rgba(210, 153, 34, 0.15); color: var(--warning); }
        .status-error { background: rgba(248, 81, 73, 0.15); color: var(--danger); }
        .status::before { content: ''; width: 8px; height: 8px; border-radius: 50%; background: currentColor; }
        .btn {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 8px 16px;
            border: 1px solid var(--border);
            border-radius: 6px;
            background: var(--bg-secondary);
            color: var(--text);
            font-size: 14px;
            cursor: pointer;
            transition: all 0.15s;
        }
        .btn:hover { border-color: var(--primary); color: var(--primary); }
        .btn:disabled { opacity: 0.5; cursor: not-allowed; }
        .btn-primary { background: var(--primary); border-color: var(--primary); color: #fff; }
        .btn-primary:hover { background: #4c9aed; }
        .btn-danger { border-color: var(--danger); color: var(--danger); }
        .btn-danger:hover { background: var(--danger); color: #fff; }
        .health-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 0;
            border-bottom: 1px solid var(--border);
        }
        .health-item:last-child { border-bottom: none; }
        .log {
            background: var(--bg);
            border-radius: 4px;
            padding: 12px;
            font-family: monospace;
            font-size: 12px;
            max-height: 200px;
            overflow-y: auto;
            white-space: pre-wrap;
            color: var(--text-muted);
        }
        .actions { display: flex; gap: 8px; margin-top: 16px; flex-wrap: wrap; }
        #toast {
            position: fixed;
            bottom: 20px;
            right: 20px;
            padding: 12px 20px;
            border-radius: 6px;
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            display: none;
            z-index: 1000;
        }
        #toast.show { display: block; animation: slideIn 0.3s ease; }
        @keyframes slideIn { from { transform: translateY(20px); opacity: 0; } }
        .spinner { animation: spin 1s linear infinite; }
        @keyframes spin { to { transform: rotate(360deg); } }
    </style>
</head>
<body>
    <h1>🧠 SurrealDB Memory</h1>
    <p class="subtitle">Knowledge Graph Management UI</p>

    <div class="row">
        <div class="col">
            <div class="card">
                <div class="card-title">📊 Statistics</div>
                <div class="row" id="stats">
                    <div class="stat col"><div class="stat-value" id="stat-facts">-</div><div class="stat-label">Facts</div></div>
                    <div class="stat col"><div class="stat-value" id="stat-entities">-</div><div class="stat-label">Entities</div></div>
                    <div class="stat col"><div class="stat-value" id="stat-relations">-</div><div class="stat-label">Relations</div></div>
                    <div class="stat col"><div class="stat-value" id="stat-confidence">-</div><div class="stat-label">Avg Confidence</div></div>
                </div>
                <div class="actions">
                    <button class="btn" onclick="loadStats()">↻ Refresh</button>
                </div>
            </div>
        </div>
    </div>

    <div class="row">
        <div class="col">
            <div class="card">
                <div class="card-title">🏥 Health Status</div>
                <div id="health">
                    <div class="health-item">
                        <span>SurrealDB Binary</span>
                        <span class="status status-warn" id="health-binary">Checking...</span>
                    </div>
                    <div class="health-item">
                        <span>Database Server</span>
                        <span class="status status-warn" id="health-server">Checking...</span>
                    </div>
                    <div class="health-item">
                        <span>Schema Initialized</span>
                        <span class="status status-warn" id="health-schema">Checking...</span>
                    </div>
                    <div class="health-item">
                        <span>Python Dependencies</span>
                        <span class="status status-warn" id="health-python">Checking...</span>
                    </div>
                </div>
                <div class="actions">
                    <button class="btn" onclick="loadHealth()">↻ Check Health</button>
                    <button class="btn btn-primary" onclick="autoRepair()">🔧 Auto-Repair</button>
                </div>
            </div>
        </div>

        <div class="col">
            <div class="card">
                <div class="card-title">🔧 Maintenance</div>
                <p style="color: var(--text-muted); margin-bottom: 16px; font-size: 14px;">
                    Run maintenance operations to keep the knowledge graph healthy.
                </p>
                <div class="actions">
                    <button class="btn" onclick="runMaintenance('decay')">📉 Apply Decay</button>
                    <button class="btn" onclick="runMaintenance('prune')">🗑️ Prune Stale</button>
                    <button class="btn btn-primary" onclick="runMaintenance('full')">🔄 Full Maintenance</button>
                </div>
                <div id="maintenance-log" class="log" style="margin-top: 12px; display: none;"></div>
            </div>
        </div>
    </div>

    <div class="card">
        <div class="card-title">🛠️ Installation</div>
        <div class="row">
            <div class="col">
                <h3 style="font-size: 14px; margin-bottom: 8px;">Manual Steps</h3>
                <div class="actions">
                    <button class="btn" onclick="installBinary()">Install SurrealDB</button>
                    <button class="btn" onclick="installPython()">Install Python Deps</button>
                    <button class="btn" onclick="startServer()">Start Server</button>
                    <button class="btn" onclick="initSchema()">Init Schema</button>
                </div>
            </div>
        </div>
        <div id="install-log" class="log" style="margin-top: 12px; display: none;"></div>
    </div>

    <div id="toast"></div>

    <script>
        const API = '';
        
        function toast(message, type = 'info') {
            const el = document.getElementById('toast');
            el.textContent = message;
            el.className = 'show';
            el.style.borderColor = type === 'error' ? 'var(--danger)' : type === 'success' ? 'var(--success)' : 'var(--border)';
            setTimeout(() => el.className = '', 3000);
        }
        
        async function api(endpoint, method = 'GET') {
            try {
                const res = await fetch(API + '/api/' + endpoint, { method });
                return await res.json();
            } catch (e) {
                toast('API Error: ' + e.message, 'error');
                return { error: e.message };
            }
        }
        
        function setStatus(id, ok, text) {
            const el = document.getElementById(id);
            el.className = 'status ' + (ok ? 'status-ok' : 'status-error');
            el.textContent = text || (ok ? 'OK' : 'Error');
        }
        
        async function loadHealth() {
            const data = await api('health');
            if (data.error) return;
            
            const b = data.surrealdb_binary;
            setStatus('health-binary', b.installed, b.installed ? b.version : 'Not installed');
            
            const s = data.surrealdb_server;
            setStatus('health-server', s.running, s.running ? 'Running on :8000' : 'Not running');
            
            const sc = data.schema;
            setStatus('health-schema', sc.initialized, sc.initialized ? 'Initialized' : sc.error || 'Not initialized');
            
            const p = data.python_deps;
            setStatus('health-python', p.ok, p.ok ? 'All installed' : 'Missing deps');
        }
        
        async function loadStats() {
            const data = await api('stats');
            if (data.error) {
                document.getElementById('stat-facts').textContent = '!';
                return;
            }
            document.getElementById('stat-facts').textContent = data.facts || 0;
            document.getElementById('stat-entities').textContent = data.entities || 0;
            document.getElementById('stat-relations').textContent = data.relationships || 0;
            document.getElementById('stat-confidence').textContent = data.avg_confidence || '-';
        }
        
        async function runMaintenance(op) {
            const log = document.getElementById('maintenance-log');
            log.style.display = 'block';
            log.textContent = 'Running ' + op + '...';
            
            const data = await api('maintenance/' + op, 'POST');
            log.textContent = JSON.stringify(data, null, 2);
            
            if (data.success) {
                toast('Maintenance complete', 'success');
                loadStats();
            } else {
                toast('Maintenance failed: ' + (data.error || 'unknown'), 'error');
            }
        }
        
        async function autoRepair() {
            toast('Running auto-repair...');
            const log = document.getElementById('install-log');
            log.style.display = 'block';
            log.textContent = 'Starting auto-repair...\\n';
            
            const data = await api('repair', 'POST');
            log.textContent = JSON.stringify(data, null, 2);
            
            if (data.success) {
                toast('System repaired successfully!', 'success');
            } else {
                toast('Some issues remain - check log', 'error');
            }
            loadHealth();
            loadStats();
        }
        
        async function installBinary() {
            toast('Installing SurrealDB...');
            const data = await api('install/binary', 'POST');
            showInstallLog(data);
            loadHealth();
        }
        
        async function installPython() {
            toast('Installing Python deps...');
            const data = await api('install/python', 'POST');
            showInstallLog(data);
            loadHealth();
        }
        
        async function startServer() {
            toast('Starting server...');
            const data = await api('install/start', 'POST');
            showInstallLog(data);
            loadHealth();
        }
        
        async function initSchema() {
            toast('Initializing schema...');
            const data = await api('install/schema', 'POST');
            showInstallLog(data);
            loadHealth();
            loadStats();
        }
        
        function showInstallLog(data) {
            const log = document.getElementById('install-log');
            log.style.display = 'block';
            log.textContent = JSON.stringify(data, null, 2);
            if (data.success) toast('Success!', 'success');
            else toast('Failed - check log', 'error');
        }
        
        // Initial load
        loadHealth();
        loadStats();
    </script>
</body>
</html>
"""


class MemoryUIHandler(SimpleHTTPRequestHandler):
    """HTTP handler for the memory UI."""
    
    def log_message(self, format, *args):
        """Suppress default logging."""
        pass
    
    def send_json(self, data, status=200):
        """Send JSON response."""
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        
        if path == '/' or path == '/index.html':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode())
            
        elif path == '/api/health':
            self.send_json(get_full_health())
            
        elif path == '/api/stats':
            self.send_json(asyncio.run(get_stats()))
            
        else:
            self.send_error(404)
    
    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path
        
        if path == '/api/repair':
            self.send_json(auto_repair())
            
        elif path == '/api/install/binary':
            self.send_json(install_surrealdb())
            
        elif path == '/api/install/python':
            self.send_json(install_python_deps())
            
        elif path == '/api/install/start':
            self.send_json(start_surrealdb())
            
        elif path == '/api/install/schema':
            self.send_json(init_schema())
            
        elif path.startswith('/api/maintenance/'):
            op = path.split('/')[-1]
            self.send_json(asyncio.run(run_maintenance(op)))
            
        else:
            self.send_error(404)
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()


def main():
    parser = argparse.ArgumentParser(description="SurrealDB Memory Web UI")
    parser.add_argument("--port", type=int, default=8765, help="Port to serve on")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind to")
    args = parser.parse_args()
    
    server = HTTPServer((args.host, args.port), MemoryUIHandler)
    
    print(f"""
╔══════════════════════════════════════════════════════════════╗
║           SurrealDB Memory - Management UI                  ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║   Open in browser:  http://{args.host}:{args.port}               ║
║                                                              ║
║   Features:                                                  ║
║     • Health monitoring                                      ║
║     • One-click installation                                 ║
║     • Auto-repair                                            ║
║     • Maintenance operations                                 ║
║     • Statistics dashboard                                   ║
║                                                              ║
║   Press Ctrl+C to stop                                       ║
╚══════════════════════════════════════════════════════════════╝
""")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()


if __name__ == "__main__":
    main()
```

### scripts/working_memory.py

```python
#!/usr/bin/env python3
"""
Working Memory (Tier 1.5) - Active Task State Management

This module provides structured persistence of current task state,
enabling crash recovery and continuous read/write during agent loops.

Usage:
    from working_memory import WorkingMemory
    
    wm = WorkingMemory()
    wm.start_task("Deploy marketing pipeline", plan=[...])
    wm.update_step(1, status="complete", result="Found 12 templates")
    wm.add_decision("Using Mailchimp over SendGrid")
    state = wm.get_state()
    wm.complete_task(outcome="success")  # Creates episode
"""

import os
import json
import yaml
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field, asdict

# ============================================
# Configuration
# ============================================

WORKSPACE_DIR = Path(os.environ.get("OPENCLAW_WORKSPACE", Path.home() / ".openclaw" / "workspace"))
WORKING_MEMORY_DIR = WORKSPACE_DIR / ".working-memory"
CURRENT_TASK_FILE = WORKING_MEMORY_DIR / "current-task.yaml"
HISTORY_DIR = WORKING_MEMORY_DIR / "history"

# ============================================
# Data Structures
# ============================================

@dataclass
class PlanStep:
    id: int
    action: str
    status: str = "pending"  # pending, in_progress, complete, blocked, skipped
    result_summary: Optional[str] = None
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    dependencies: List[int] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class WorkingMemoryState:
    goal: str
    plan: List[PlanStep] = field(default_factory=list)
    decisions_made: List[str] = field(default_factory=list)
    problems_encountered: List[Dict[str, str]] = field(default_factory=list)
    solutions_applied: List[Dict[str, str]] = field(default_factory=list)
    blocked_on: Optional[str] = None
    confidence: float = 0.5
    iteration: int = 0
    started_at: str = field(default_factory=lambda: datetime.now().isoformat())
    last_updated: str = field(default_factory=lambda: datetime.now().isoformat())
    session_key: Optional[str] = None
    agent_id: str = "main"
    facts_used: List[str] = field(default_factory=list)  # fact IDs
    facts_created: List[str] = field(default_factory=list)
    key_learnings: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

# ============================================
# Working Memory Manager
# ============================================

class WorkingMemory:
    """
    Manages active task state with file-based persistence.
    
    Read/write every loop iteration is fast (YAML files, no DB round-trip).
    Survives session crashes - restart picks up where it left off.
    """
    
    def __init__(self, workspace: Path = None, agent_id: str = "main"):
        self.workspace = workspace or WORKSPACE_DIR
        self.wm_dir = self.workspace / ".working-memory"
        self.current_task_file = self.wm_dir / "current-task.yaml"
        self.history_dir = self.wm_dir / "history"
        self.agent_id = agent_id
        self._state: Optional[WorkingMemoryState] = None
        self._ensure_dirs()
    
    def _ensure_dirs(self):
        """Create working memory directories if they don't exist."""
        self.wm_dir.mkdir(parents=True, exist_ok=True)
        self.history_dir.mkdir(parents=True, exist_ok=True)
    
    def _serialize_state(self, state: WorkingMemoryState) -> dict:
        """Convert state to serializable dict."""
        data = asdict(state)
        # Convert PlanStep dataclasses to dicts
        data["plan"] = [asdict(step) if isinstance(step, PlanStep) else step for step in state.plan]
        return data
    
    def _deserialize_state(self, data: dict) -> WorkingMemoryState:
        """Convert dict back to WorkingMemoryState."""
        plan = [PlanStep(**step) if isinstance(step, dict) else step for step in data.get("plan", [])]
        data["plan"] = plan
        return WorkingMemoryState(**data)
    
    def _save(self):
        """Persist current state to disk."""
        if self._state:
            self._state.last_updated = datetime.now().isoformat()
            with open(self.current_task_file, "w") as f:
                yaml.dump(self._serialize_state(self._state), f, default_flow_style=False, sort_keys=False)
    
    def _load(self) -> Optional[WorkingMemoryState]:
        """Load state from disk."""
        if self.current_task_file.exists():
            try:
                with open(self.current_task_file) as f:
                    data = yaml.safe_load(f)
                    if data:
                        return self._deserialize_state(data)
            except Exception as e:
                print(f"Warning: Could not load working memory: {e}")
        return None
    
    # ========================================
    # Public API
    # ========================================
    
    def has_active_task(self) -> bool:
        """Check if there's an active task."""
        return self.current_task_file.exists()
    
    def get_state(self) -> Optional[WorkingMemoryState]:
        """Get current working memory state."""
        if self._state is None:
            self._state = self._load()
        return self._state
    
    def start_task(
        self,
        goal: str,
        plan: List[Dict[str, Any]] = None,
        session_key: str = None,
        confidence: float = 0.5,
        metadata: Dict[str, Any] = None
    ) -> WorkingMemoryState:
        """
        Start a new task. Archives any existing task first.
        
        Args:
            goal: What we're trying to accomplish
            plan: List of step dicts with 'action' and optional 'dependencies'
            session_key: Session identifier for tracking
            confidence: Initial confidence in completing the task
            metadata: Additional context
        
        Returns:
            The new working memory state
        """
        # Archive existing task if any
        if self.has_active_task():
            existing = self.get_state()
            if existing:
                self._archive_task(existing, outcome="abandoned")
        
        # Build plan steps
        plan_steps = []
        if plan:
            for i, step_data in enumerate(plan):
                step = PlanStep(
                    id=i + 1,
                    action=step_data.get("action", step_data.get("description", f"Step {i+1}")),
                    dependencies=step_data.get("dependencies", []),
                    metadata=step_data.get("metadata", {})
                )
                plan_steps.append(step)
        
        self._state = WorkingMemoryState(
            goal=goal,
            plan=plan_steps,
            confidence=confidence,
            session_key=session_key,
            agent_id=self.agent_id,
            metadata=metadata or {}
        )
        self._save()
        return self._state
    
    def update_step(
        self,
        step_id: int,
        status: str = None,
        result_summary: str = None,
        metadata: Dict[str, Any] = None
    ):
        """
        Update a plan step's status and results.
        
        Args:
            step_id: The step number (1-indexed)
            status: New status (pending, in_progress, complete, blocked, skipped)
            result_summary: Brief summary of what happened
            metadata: Additional step-specific data
        """
        state = self.get_state()
        if not state:
            raise ValueError("No active task")
        
        for step in state.plan:
            if step.id == step_id:
                if status:
                    step.status = status
                    if status == "in_progress" and not step.started_at:
                        step.started_at = datetime.now().isoformat()
                    elif status == "complete" and not step.completed_at:
                        step.completed_at = datetime.now().isoformat()
                if result_summary:
                    step.result_summary = result_summary
                if metadata:
                    step.metadata.update(metadata)
                break
        
        state.iteration += 1
        self._save()
    
    def add_decision(self, decision: str):
        """Record a decision made during the task."""
        state = self.get_state()
        if state:
            state.decisions_made.append(decision)
            self._save()
    
    def add_problem(self, problem: str, context: str = None):
        """Record a problem encountered."""
        state = self.get_state()
        if state:
            state.problems_encountered.append({
                "problem": problem,
                "context": context,
                "timestamp": datetime.now().isoformat()
            })
            self._save()
    
    def add_solution(self, problem: str, solution: str):
        """Record a solution applied to a problem."""
        state = self.get_state()
        if state:
            state.solutions_applied.append({
                "problem": problem,
                "solution": solution,
                "timestamp": datetime.now().isoformat()
            })
            self._save()
    
    def add_learning(self, learning: str):
        """Record a key learning from the task."""
        state = self.get_state()
        if state:
            state.key_learnings.append(learning)
            self._save()
    
    def record_fact_used(self, fact_id: str):
        """Record that a fact from the knowledge graph was used."""
        state = self.get_state()
        if state and fact_id not in state.facts_used:
            state.facts_used.append(fact_id)
            self._save()
    
    def record_fact_created(self, fact_id: str):
        """Record that a new fact was stored during this task."""
        state = self.get_state()
        if state and fact_id not in state.facts_created:
            state.facts_created.append(fact_id)
            self._save()
    
    def set_blocked(self, reason: str):
        """Mark task as blocked."""
        state = self.get_state()
        if state:
            state.blocked_on = reason
            self._save()
    
    def unblock(self):
        """Clear blocked status."""
        state = self.get_state()
        if state:
            state.blocked_on = None
            self._save()
    
    def update_confidence(self, confidence: float):
        """Update task completion confidence."""
        state = self.get_state()
        if state:
            state.confidence = max(0.0, min(1.0, confidence))
            self._save()
    
    def get_current_step(self) -> Optional[PlanStep]:
        """Get the current active step (first in_progress or first pending)."""
        state = self.get_state()
        if not state:
            return None
        
        # First look for in_progress
        for step in state.plan:
            if step.status == "in_progress":
                return step
        
        # Then first pending with satisfied dependencies
        for step in state.plan:
            if step.status == "pending":
                deps_satisfied = all(
                    any(s.id == dep and s.status == "complete" for s in state.plan)
                    for dep in step.dependencies
                )
                if deps_satisfied:
                    return step
        
        return None
    
    def get_progress(self) -> Dict[str, Any]:
        """Get task progress summary."""
        state = self.get_state()
        if not state:
            return {"active": False}
        
        total = len(state.plan)
        completed = sum(1 for s in state.plan if s.status == "complete")
        in_progress = sum(1 for s in state.plan if s.status == "in_progress")
        
        return {
            "active": True,
            "goal": state.goal,
            "total_steps": total,
            "completed": completed,
            "in_progress": in_progress,
            "percent": round(completed / total * 100) if total > 0 else 0,
            "current_step": self.get_current_step(),
            "blocked_on": state.blocked_on,
            "confidence": state.confidence,
            "iteration": state.iteration
        }
    
    def complete_task(self, outcome: str = "success", summary: str = None) -> Dict[str, Any]:
        """
        Complete the current task and create an episode.
        
        Args:
            outcome: success, failure, or abandoned
            summary: Optional summary of the task
        
        Returns:
            Episode data for storage in knowledge graph
        """
        state = self.get_state()
        if not state:
            raise ValueError("No active task to complete")
        
        # Calculate duration
        started = datetime.fromisoformat(state.started_at)
        duration_hours = (datetime.now() - started).total_seconds() / 3600
        
        # Build episode
        episode = {
            "task": summary or state.goal,
            "goal": state.goal,
            "started_at": state.started_at,
            "completed_at": datetime.now().isoformat(),
            "outcome": outcome,
            "duration_hours": round(duration_hours, 2),
            "steps_taken": len([s for s in state.plan if s.status == "complete"]),
            "decisions": state.decisions_made,
            "problems": state.problems_encountered,
            "solutions": state.solutions_applied,
            "key_learnings": state.key_learnings,
            "facts_used": state.facts_used,
            "facts_created": state.facts_created,
            "final_confidence": state.confidence,
            "session_key": state.session_key,
            "agent_id": state.agent_id
        }
        
        # Archive the task
        self._archive_task(state, outcome)
        
        # Clear current task
        self._state = None
        if self.current_task_file.exists():
            self.current_task_file.unlink()
        
        return episode
    
    def _archive_task(self, state: WorkingMemoryState, outcome: str):
        """Archive a completed/abandoned task to history."""
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        archive_file = self.history_dir / f"{timestamp}-{outcome}.yaml"
        
        data = self._serialize_state(state)
        data["archived_at"] = datetime.now().isoformat()
        data["final_outcome"] = outcome
        
        with open(archive_file, "w") as f:
            yaml.dump(data, f, default_flow_style=False, sort_keys=False)
    
    def get_recent_history(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Get recent task history."""
        history = []
        files = sorted(self.history_dir.glob("*.yaml"), reverse=True)
        
        for f in files[:limit]:
            try:
                with open(f) as fh:
                    data = yaml.safe_load(fh)
                    history.append({
                        "file": f.name,
                        "goal": data.get("goal"),
                        "outcome": data.get("final_outcome"),
                        "archived_at": data.get("archived_at"),
                        "duration_hours": data.get("duration_hours")
                    })
            except:
                pass
        
        return history


# ============================================
# CLI Interface
# ============================================

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Working Memory CLI")
    parser.add_argument("action", choices=["status", "start", "step", "decision", "complete", "history", "clear"])
    parser.add_argument("--goal", help="Task goal (for start)")
    parser.add_argument("--step-id", type=int, help="Step ID (for step)")
    parser.add_argument("--status", help="Step status")
    parser.add_argument("--result", help="Step result summary")
    parser.add_argument("--text", help="Decision or learning text")
    parser.add_argument("--outcome", default="success", help="Task outcome (for complete)")
    parser.add_argument("--limit", type=int, default=5, help="History limit")
    
    args = parser.parse_args()
    wm = WorkingMemory()
    
    if args.action == "status":
        progress = wm.get_progress()
        if progress["active"]:
            print(f"Goal: {progress['goal']}")
            print(f"Progress: {progress['completed']}/{progress['total_steps']} ({progress['percent']}%)")
            print(f"Confidence: {progress['confidence']:.0%}")
            if progress['blocked_on']:
                print(f"Blocked: {progress['blocked_on']}")
            if progress['current_step']:
                print(f"Current: {progress['current_step'].action}")
        else:
            print("No active task")
    
    elif args.action == "start":
        if not args.goal:
            print("Error: --goal required")
            return
        wm.start_task(args.goal)
        print(f"Started task: {args.goal}")
    
    elif args.action == "step":
        if not args.step_id:
            print("Error: --step-id required")
            return
        wm.update_step(args.step_id, status=args.status, result_summary=args.result)
        print(f"Updated step {args.step_id}")
    
    elif args.action == "decision":
        if not args.text:
            print("Error: --text required")
            return
        wm.add_decision(args.text)
        print(f"Added decision: {args.text}")
    
    elif args.action == "complete":
        episode = wm.complete_task(outcome=args.outcome)
        print(f"Completed task: {episode['outcome']}")
        print(f"Duration: {episode['duration_hours']}h")
        print(f"Steps completed: {episode['steps_taken']}")
    
    elif args.action == "history":
        history = wm.get_recent_history(args.limit)
        for h in history:
            print(f"{h['outcome']:10} | {h['goal'][:50]}")
    
    elif args.action == "clear":
        if wm.current_task_file.exists():
            wm.current_task_file.unlink()
        print("Cleared working memory")


if __name__ == "__main__":
    main()
```

### skill.json

```json
{
  "name": "surrealdb-memory",
  "version": "2.2.0",
  "displayName": "SurrealDB Knowledge Graph Memory",
  "description": "A comprehensive knowledge graph memory system with semantic search, episodic memory, working memory, per-agent isolation, and automatic context injection.",
  "author": "Clawdbot",
  "license": "MIT",
  "repository": "https://github.com/clawdbot/clawdbot",
  "keywords": [
    "memory",
    "knowledge-graph",
    "surrealdb",
    "semantic-search",
    "episodic-memory",
    "vector-search",
    "embeddings",
    "mcp",
    "agent-isolation"
  ],
  "categories": ["memory", "knowledge-management", "ai-tools"],

  "requirements": {
    "env": {
      "OPENAI_API_KEY": {
        "required": true,
        "description": "Used for generating vector embeddings (text-embedding-3-small) and LLM fact extraction (GPT-4). Your memory files will be sent to OpenAI."
      },
      "SURREAL_USER": {
        "required": false,
        "default": "root",
        "description": "SurrealDB username. Change from default for production use."
      },
      "SURREAL_PASS": {
        "required": false,
        "default": "root",
        "description": "SurrealDB password. Change from default for production use."
      },
      "SURREAL_URL": {
        "required": false,
        "default": "http://localhost:8000",
        "description": "SurrealDB connection URL. Bind to localhost only."
      }
    },
    "binaries": ["surreal", "python3"],
    "python": ">=3.10",
    "surrealdb": ">=2.0.0",
    "pythonPackages": ["surrealdb", "openai", "pyyaml"]
  },

  "security": {
    "systemPromptOverride": {
      "severity": "expected",
      "description": "Auto-injection appends relevant facts and episodes to the agent system prompt on each turn. Enable only after reviewing what files will be processed. Controlled via Mode UI toggle."
    },
    "localFileToLLM": {
      "severity": "expected",
      "description": "extract-knowledge.py reads MEMORY.md and memory/*.md files and sends their content to OpenAI for fact extraction and embedding. Audit those files for secrets before enabling extraction."
    },
    "cronPersistence": {
      "severity": "expected",
      "description": "Two OpenClaw cron jobs are registered: extraction (every 6h) and relation discovery (daily 3 AM). Both run as systemEvent in the main agent session. They can be disabled individually from the cron manager."
    },
    "sourcePatching": {
      "severity": "unexpected",
      "description": "scripts/integrate-openclaw.sh patches OpenClaw source files via sed. This is OPTIONAL for UI tab installation. It runs in dry-run mode by default and requires --apply to make changes. Manual integration is strongly preferred.",
      "mitigation": "Run with --dry-run to review changes before applying. Backups are created automatically. Manual integration instructions are in SKILL.md."
    },
    "networkInstaller": {
      "severity": "unexpected",
      "description": "scripts/install.sh can run 'curl -sSf https://install.surrealdb.com | sh' to install SurrealDB. This is NOT recommended. Install SurrealDB manually from https://surrealdb.com/install.",
      "mitigation": "Use --skip-surreal flag to skip the curl installer entirely and install SurrealDB manually first."
    },
    "defaultCredentials": {
      "severity": "warning",
      "description": "Default SurrealDB credentials (root/root) are used for local development. Change these before any production or multi-user deployment. SurrealDB should always be bound to localhost (127.0.0.1) only."
    }
  },

  "permissions": [
    "read:workspace-files (MEMORY.md, memory/*.md)",
    "write:surrealdb-local",
    "network:openai-api (embeddings + extraction)",
    "cron:register (2 jobs — extraction + relation discovery)",
    "optional:patch-openclaw-source (integrate-openclaw.sh, requires --apply)"
  ],

  "features": [
    "Semantic fact storage with vector search",
    "Episodic memory for task histories",
    "Working memory with crash recovery",
    "Automatic context injection into agent prompts",
    "Outcome-based confidence calibration",
    "Entity extraction and relationship discovery",
    "Confidence decay and maintenance",
    "Per-agent isolation (agent_id scoping)",
    "Self-improving loop via scheduled cron jobs",
    "MCP server with 11 tools"
  ],

  "integration": {
    "mcp": true,
    "gateway": true,
    "ui": true,
    "enhancedLoop": true
  },

  "mcpServer": {
    "command": ["python3", "scripts/mcp-server-v2.py"],
    "env": {
      "OPENAI_API_KEY": "${OPENAI_API_KEY}",
      "SURREAL_URL": "${SURREAL_URL:-http://localhost:8000}",
      "SURREAL_USER": "${SURREAL_USER:-root}",
      "SURREAL_PASS": "${SURREAL_PASS:-root}"
    },
    "tools": [
      "knowledge_search",
      "knowledge_recall",
      "knowledge_store",
      "knowledge_stats",
      "knowledge_store_sync",
      "episode_search",
      "episode_learnings",
      "episode_store",
      "working_memory_status",
      "context_aware_search",
      "memory_inject"
    ]
  },

  "files": {
    "skill": "SKILL.md",
    "security": "SECURITY.md",
    "schema": "scripts/schema-v2.sql",
    "mcpServer": "scripts/mcp-server-v2.py",
    "gatewayIntegration": "openclaw-integration/gateway/memory.ts",
    "uiView": "openclaw-integration/ui/memory-view.ts",
    "uiController": "openclaw-integration/ui/memory-controller.ts",
    "enhancedLoopPatch": "references/enhanced-loop-hook-agent-isolation.md"
  },

  "setup": {
    "recommended": "manual",
    "steps": [
      "1. Install SurrealDB manually from https://surrealdb.com/install (do NOT use scripts/install.sh's curl|sh path)",
      "2. Start server bound to localhost: surreal start --bind 127.0.0.1:8000 --user root --pass root file:~/.openclaw/memory/knowledge.db",
      "3. Change default credentials from root/root before any networked deployment",
      "4. Create Python venv and install deps: python3 -m venv .venv && source .venv/bin/activate && pip install -r scripts/requirements.txt",
      "5. Initialize schema: ./scripts/init-db.sh",
      "6. Configure mcporter with surrealdb-memory server (see SKILL.md)",
      "7. (Optional) Apply enhanced-loop patch for agent-isolated auto-injection: see references/enhanced-loop-hook-agent-isolation.md",
      "8. (Optional) Install UI tab manually — review scripts/integrate-openclaw.sh with --dry-run before applying",
      "9. Enable auto-injection in Mode UI after confirming memory files contain no secrets"
    ]
  },

  "cron": {
    "jobs": [
      {
        "name": "Memory Knowledge Extraction",
        "schedule": "0 */6 * * *",
        "description": "Reads workspace memory files and extracts structured facts into the knowledge graph using OpenAI",
        "sessionTarget": "main",
        "disableToOptOut": true
      },
      {
        "name": "Memory Relation Discovery",
        "schedule": "0 3 * * *",
        "description": "Discovers semantic relationships between existing facts in the knowledge graph",
        "sessionTarget": "main",
        "disableToOptOut": true
      }
    ]
  }
}
```

