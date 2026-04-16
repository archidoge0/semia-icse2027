---
name: memento
description: Local persistent memory for OpenClaw agents. Captures conversations, extracts structured facts via LLM, and auto-recalls relevant knowledge before each turn. Privacy-first, all stored data stays local in SQLite.
metadata:
  version: "0.3.2"
  author: braibaud
  license: MIT
  repository: https://github.com/braibaud/Memento
  openclaw:
    emoji: "🧠"
    kind: plugin
    requires:
      node: ">=18.0.0"
      env:
        - ANTHROPIC_API_KEY
        - OPENAI_API_KEY
        - MISTRAL_API_KEY
        - MEMENTO_API_KEY
        - MEMENTO_WORKSPACE_MAIN
      config:
        - "~/.engram/conversations.sqlite"
        - "~/.engram/migration-config.json"
    install:
      - id: npm
        kind: node
        package: "@openclaw/memento"
        label: "Install Memento plugin (npm)"
    extensions:
      - "./src/index.ts"
  keywords:
    - memory
    - knowledge-base
    - recall
    - conversation
    - extraction
    - embeddings
    - sqlite
    - privacy
    - local
    - cross-agent
---

# Memento — Local Persistent Memory for OpenClaw Agents

Memento gives your agents long-term memory. It captures conversations, extracts structured facts using an LLM, and auto-injects relevant knowledge before each AI turn.

**All stored data stays on your machine — no cloud sync, no subscriptions.** Extraction uses your configured LLM provider; use a local model (Ollama) for fully air-gapped operation.

> ⚠️ **Privacy note:** When `autoExtract` is enabled, conversation segments are sent to your configured LLM provider for fact extraction. If you use a cloud provider (Anthropic, OpenAI, Mistral), that text leaves your machine. For fully local operation, set `extractionModel` to `ollama/<model>` and keep Ollama running locally.

## What It Does

1. **Captures** every conversation turn, buffered per session
2. **Extracts** structured facts (preferences, decisions, people, action items) via configurable LLM (opt-in — see Privacy section)
3. **Recalls** relevant facts before each AI turn using FTS5 keyword search + optional semantic embeddings (BGE-M3)
4. **Respects privacy** — facts are classified as `shared`, `private`, or `secret` based on content, with hard overrides for sensitive categories (medical, financial, credentials)
5. **Cross-agent knowledge** — shared facts flow between agents with provenance tags; private/secret facts never cross boundaries

## Quick Start

Install the plugin, restart your gateway, and Memento starts capturing automatically. Extraction is **off by default** — enable it explicitly when ready.

### Optional: Semantic Search

Download a local embedding model for richer recall:

```bash
mkdir -p ~/.node-llama-cpp/models
curl -L -o ~/.node-llama-cpp/models/bge-m3-Q8_0.gguf \
  "https://huggingface.co/gpustack/bge-m3-GGUF/resolve/main/bge-m3-Q8_0.gguf"
```

## Environment Variables

All environment variables are **optional** — you only need the one matching your chosen LLM provider:

| Variable | When Needed |
|----------|-------------|
| `ANTHROPIC_API_KEY` | Using `anthropic/*` models for extraction |
| `OPENAI_API_KEY` | Using `openai/*` models for extraction |
| `MISTRAL_API_KEY` | Using `mistral/*` models for extraction |
| `MEMENTO_API_KEY` | Generic fallback for any provider |
| `MEMENTO_WORKSPACE_MAIN` | Migration only: path to agent workspace for bootstrapping |

No API key needed for `ollama/*` models (local inference).

## Configuration

Add to your `openclaw.json` under `plugins.entries.memento.config`:

```json
{
  "memento": {
    "autoCapture": true,
    "extractionModel": "anthropic/claude-sonnet-4-6",
    "extraction": {
      "autoExtract": true,
      "minTurnsForExtraction": 3
    },
    "recall": {
      "autoRecall": true,
      "maxFacts": 20,
      "crossAgentRecall": true
    }
  }
}
```

> **`autoExtract: true`** is an explicit opt-in (default: `false`). When enabled, conversation segments are sent to the configured `extractionModel` for LLM-based fact extraction. Omit or set to `false` to keep everything local.

## Data Storage

Memento stores all data locally:

| Path | Contents |
|------|----------|
| `~/.engram/conversations.sqlite` | Main database: conversations, facts, embeddings |
| `~/.engram/segments/*.jsonl` | Human-readable conversation backups |
| `~/.engram/migration-config.json` | Optional: migration workspace paths (only for bootstrapping) |

The `~/.engram` directory name is a legacy from when the project was called Engram. It will not change to avoid breaking existing installations.

## Privacy & Data Flow

| Feature | Data leaves machine? | Details |
|---------|---------------------|---------|
| `autoCapture` (default: `true`) | ❌ No | Writes to local SQLite + JSONL only |
| `autoExtract` (default: `false`) | ⚠️ Yes, if cloud LLM | Sends conversation text to configured provider. Use `ollama/*` for local. |
| `autoRecall` (default: `true`) | ❌ No | Reads from local SQLite only |
| Secret facts | ❌ Never | Filtered from extraction context — never sent to any LLM |
| Migration | ❌ No | Reads local workspace files, writes to local SQLite |

## Migration (Bootstrap from Existing Memory Files)

To bootstrap Memento from existing agent memory files:

1. Create `~/.engram/migration-config.json` or set `MEMENTO_WORKSPACE_MAIN`:

```json
{
  "agents": [
    {
      "agentId": "main",
      "workspace": "/path/to/your-workspace",
      "paths": ["MEMORY.md", "memory/*.md"]
    }
  ]
}
```

2. **Always dry-run first** to verify which files will be read:

```bash
npx tsx src/extraction/migrate.ts --all --dry-run
```

3. Run the actual migration:

```bash
npx tsx src/extraction/migrate.ts --all
```

⚠️ Migration reads files from the workspace paths you specify. Review the config before running.

## Architecture

- **Capture layer** — hooks `message:received` + `message:sent`, buffers multi-turn segments
- **Extraction layer** — async LLM extraction with deduplication, occurrence tracking, and temporal pattern detection
- **Storage layer** — SQLite (better-sqlite3) with FTS5 full-text search + optional vector embeddings
- **Recall layer** — multi-factor scoring (recency × frequency × category weight) injected via `before_prompt_build` hook

## Requirements

- OpenClaw 2026.2.20+
- Node.js 18+
- An API key for your preferred LLM provider (for extraction — not needed if extraction is disabled or using Ollama)
- Optional: GPU for accelerated embedding search (falls back to CPU gracefully)

## Install

```bash
# From ClawHub
clawhub install memento

# Or for local development
git clone https://github.com/braibaud/Memento
cd Memento
npm install
```

Note: `better-sqlite3` includes native bindings that compile during `npm install`. This is expected behavior for SQLite access.

## [Additional Markdown]

### DESIGN.md

# OpenClaw Local Supermemory Plugin

## Overview
A fully local, privacy-first persistent memory system for OpenClaw agents. No cloud dependencies, no subscriptions. All data stays on the machine.

This is designed as an **official OpenClaw plugin** from day one.

## Architecture

### Four Layers

```
┌─────────────────────────────────────────────────┐
│ CAPTURE LAYER (Hooks: message events)           │
│ • Buffers all messages per conversation          │
│ • Detects conversation pauses / topic shifts    │
│ • Triggers extraction when segment is complete  │
│ • Multi-turn aware (sliding window, not single) │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│ EXTRACTION LAYER (Configurable LLM - Sonnet)    │
│ • Receives full conversation segment            │
│ • Extracts: preferences, decisions, facts,      │
│   action items, people info, corrections        │
│ • Deduplicates against existing knowledge       │
│ • Detects fact UPDATES (not just additions)     │
│ • Flags recurring topics (temporal signal)      │
│ • Assigns visibility: private/shared/secret     │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│ STORAGE LAYER (SQLite + embeddings)             │
│ • Structured facts with categories, timestamps  │
│ • Occurrence tracking (when/how often mentioned)│
│ • Embeddings for semantic search                │
│ • Visibility levels (private/shared/secret)     │
│ • memory/*.md files (human-readable journal)    │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│ RECALL LAYER (before each AI turn)              │
│ • Semantic search over knowledge base           │
│ • Injects relevant facts as context             │
│ • Temporal awareness ("discussed on Jan 29th")  │
│ • Pattern detection (recurring = important)     │
└─────────────────────────────────────────────────┘
```

### Multi-Agent Architecture

```
┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
│   main   │  │ drjones  │  │   bob    │  │  frank   │
│ (main)   │  │(drjones) │  │  (bob)   │  │ (frank)  │
│ memory   │  │ memory   │  │ memory   │  │ memory   │
└────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘
     │             │             │             │
     └─────────────┴──────┬──────┴─────────────┘
                          │
                   ┌──────▼──────┐
                   │   MASTER    │
                   │ KNOWLEDGE   │
                   │   BASE      │
                   └─────────────┘
```

Each agent searches: own memory → master KB. Never other agents' private stores.

### Visibility Levels
- **`private`** — stays in agent's own store (default for operational details)
- **`shared`** — propagates to master KB (user preferences, family, home setup)
- **`secret`** — never propagated, potentially encrypted (credentials, medical, financial)

### Temporal Pattern Detection
When a topic recurs, track:
- **What**: the fact/topic
- **When**: timestamps of each occurrence
- **Why**: context of each mention (was it a reminder? frustration? update?)
- **Frequency**: occurrence count → importance weight

Recurring topics = core values/unresolved issues. Not just duplicates to squash.

## Phase Plan

### Phase 1: Conversation Capture (THIS PHASE)
- OpenClaw plugin structure (`openclaw.plugin.json`, `package.json`)
- Hook on `message:received` + `message:sent` events
- Buffer conversations per session in memory
- Write raw conversation segments to append-only log files
- Detect conversation pauses (configurable timeout, default 5 min)
- Detect topic shifts (heuristic: long gap or explicit topic change)
- When segment completes, write to `<workspace>/memory/conversations/YYYY-MM-DD-HH-MM-slug.jsonl`
- SQLite schema for conversation segments (metadata, timestamps, session info)

### Phase 2: Extraction + Knowledge Base
- Sonnet extraction of structured facts from conversation segments
- SQLite knowledge base with categories, embeddings, visibility levels
- Occurrence tracking (temporal dimension)
- Deduplication with "recurring topic" detection
- Initial migration: ingest existing memory/*.md files

### Phase 3: Auto-Recall
- Hook on `before_agent_start` (or equivalent) to inject relevant facts
- Semantic search over knowledge base
- Temporal context injection ("you discussed this on...")
- Pattern-aware recall (recurring topics get priority)

### Phase 4: Master Knowledge Base
- Cross-agent fact sharing (respecting visibility)
- Conflict resolution (latest wins, with provenance)
- Master KB aggregation/merge logic

### Phase 5: Package & Publish
- Full test suite
- Documentation
- npm package
- ClawHub listing

## Technical Details

### Plugin Structure
```
openclaw-memento-local/
├── package.json                    # npm package with openclaw.extensions
├── openclaw.plugin.json            # Plugin manifest + config schema
├── src/
│   ├── index.ts                    # Plugin entry point (register hooks + tools)
│   ├── hooks/
│   │   ├── capture.ts              # message:received + message:sent handler
│   │   └── recall.ts               # before_agent_start handler (Phase 3)
│   ├── capture/
│   │   ├── buffer.ts               # In-memory conversation buffer
│   │   ├── segmenter.ts            # Topic shift / pause detection
│   │   └── writer.ts               # Write segments to disk + SQLite
│   ├── extraction/                 # Phase 2
│   │   ├── extractor.ts            # LLM-based fact extraction
│   │   ├── deduplicator.ts         # Fact deduplication + recurrence detection
│   │   └── classifier.ts           # Visibility level assignment
│   ├── storage/
│   │   ├── schema.ts               # SQLite schema definitions
│   │   ├── db.ts                   # Database operations
│   │   └── embeddings.ts           # Local embedding generation
│   ├── recall/                     # Phase 3
│   │   ├── search.ts               # Semantic search
│   │   └── context-builder.ts      # Build injection context
│   └── config.ts                   # Configuration types + defaults
├── HOOK.md                         # Hook metadata (for hook discovery)
└── README.md
```

### Configuration (in openclaw.json)
```json
{
  "plugins": {
    "entries": {
      "memento-local": {
        "enabled": true,
        "config": {
          "extractionModel": "anthropic/claude-sonnet-4-6",
          "embeddingModel": "hf:BAAI/bge-m3-gguf",
          "pauseTimeoutMs": 300000,
          "maxBufferTurns": 50,
          "autoCapture": true,
          "autoRecall": true,
          "visibility": {
            "defaultLevel": "shared",
            "rules": {
              "medical": "secret",
              "credentials": "secret",
              "operational": "private"
            }
          }
        }
      }
    }
  }
}
```

### SQLite Schema (Phase 1 - Conversations)
```sql
-- Conversation segments (raw capture)
CREATE TABLE conversations (
  id TEXT PRIMARY KEY,
  agent_id TEXT NOT NULL,
  session_key TEXT NOT NULL,
  channel TEXT,
  started_at INTEGER NOT NULL,
  ended_at INTEGER NOT NULL,
  turn_count INTEGER NOT NULL,
  raw_text TEXT NOT NULL,
  metadata TEXT -- JSON
);

-- Individual messages within segments
CREATE TABLE messages (
  id TEXT PRIMARY KEY,
  conversation_id TEXT NOT NULL REFERENCES conversations(id),
  role TEXT NOT NULL, -- 'user' or 'assistant'
  content TEXT NOT NULL,
  timestamp INTEGER NOT NULL,
  message_id TEXT, -- provider message ID
  metadata TEXT -- JSON
);
```

### SQLite Schema (Phase 2 - Knowledge Base)
```sql
-- Extracted facts
CREATE TABLE facts (
  id TEXT PRIMARY KEY,
  agent_id TEXT NOT NULL,
  category TEXT NOT NULL, -- preference, decision, person, action_item, etc.
  content TEXT NOT NULL,
  summary TEXT, -- one-line summary
  visibility TEXT NOT NULL DEFAULT 'shared', -- private, shared, secret
  confidence REAL DEFAULT 1.0,
  first_seen_at INTEGER NOT NULL,
  last_seen_at INTEGER NOT NULL,
  occurrence_count INTEGER DEFAULT 1,
  embedding TEXT, -- vector embedding
  supersedes TEXT, -- ID of fact this updates/replaces
  metadata TEXT -- JSON (extra context)
);

-- Fact occurrences (temporal tracking)
CREATE TABLE fact_occurrences (
  id TEXT PRIMARY KEY,
  fact_id TEXT NOT NULL REFERENCES facts(id),
  conversation_id TEXT NOT NULL REFERENCES conversations(id),
  timestamp INTEGER NOT NULL,
  context_snippet TEXT, -- what was said around this mention
  sentiment TEXT -- neutral, frustration, confirmation, correction, etc.
);

-- Master knowledge base (Phase 4)
CREATE TABLE master_facts (
  id TEXT PRIMARY KEY,
  source_agent_id TEXT NOT NULL,
  source_fact_id TEXT NOT NULL,
  -- same columns as facts, minus private ones
  category TEXT NOT NULL,
  content TEXT NOT NULL,
  summary TEXT,
  confidence REAL DEFAULT 1.0,
  first_seen_at INTEGER NOT NULL,
  last_seen_at INTEGER NOT NULL,
  occurrence_count INTEGER DEFAULT 1,
  embedding TEXT,
  metadata TEXT
);
```

## Embedding Model
- **Target**: BGE-M3 (GGUF format)
- **Dimensions**: 1024
- **Why**: Multilingual (EN/FR), state of the art, fits easily in 16GB VRAM
- **Runtime**: GPU-accelerated via node-llama-cpp or llama.cpp server

## Extraction Prompt Design (Phase 2)
The extraction prompt should:
1. Receive the full conversation segment (multi-turn)
2. Extract structured facts with categories
3. Check against existing facts (provided as context) for deduplication
4. Flag updates to existing facts (e.g., "FTP changed from 250W to 260W")
5. Detect recurring topics and assign importance
6. Assign visibility levels based on content category
7. Return structured JSON output

## Key Design Principles
1. **Privacy first** — all data local, no external calls except LLM API
2. **Plugin-ready** — proper OpenClaw plugin from day one
3. **Multi-turn aware** — capture conversation arcs, not single exchanges
4. **Temporal intelligence** — track when and how often topics arise
5. **Configurable** — model, thresholds, visibility rules all configurable
6. **Graceful degradation** — if extraction fails, raw capture still works
7. **Human-readable** — all data inspectable in files + SQLite

### MIGRATION-SPEC.md

# Migration: Existing Memory Files → Memento Knowledge Base

## Overview
One-time migration to bootstrap Memento's knowledge base from existing agent memory files.
Can also be re-run incrementally (skips already-processed files).

## Agent Inventories

Agent workspace paths are configured per-environment in `~/.engram/migration-config.json`
(see the Migration Script section below). The paths below are illustrative examples.

### Main agent
- Workspace: `~/your-workspace/` (set via `MEMENTO_WORKSPACE_MAIN` or migration-config.json)
- Files: `MEMORY.md` + `memory/*.md`
- Content: User preferences, family, tech setup, career, everything

### Specialist agents (optional)
- Workspace: configured per agent in `~/.engram/migration-config.json`
- Files: `MEMORY.md` + `memory/*.md` + domain-specific files
- Content: Domain-specific knowledge (medical records, project files, etc.)

### Visibility Classification
**IMPORTANT**: Visibility is determined by the CONTENT of each fact, NOT by which agent produced it.
The classifier analyzes each extracted fact independently:
- Medical diagnoses, prescriptions, health data → `secret`
- Credentials, passwords, API keys → `secret`
- User preferences, family info, general knowledge → `shared`
- Project-specific technical details → `private`
- A preference discussed with another agent is still `shared`
- A password mentioned to the main agent is still `secret`

No `defaultVisibility` per agent — let the classifier decide per fact.

## Migration Script (`src/extraction/migrate.ts`)

### Interface
```typescript
interface MigrationConfig {
  agents: Array<{
    agentId: string;
    workspace: string;
    paths: string[];           // glob patterns relative to workspace
    defaultVisibility: 'private' | 'shared' | 'secret';
  }>;
  extractionModel: string;     // from plugin config
  dryRun?: boolean;            // log what would be extracted without calling LLM
  skipAlreadyProcessed?: boolean; // default true
}
```

### Default Configuration

Agent workspaces are loaded from `~/.engram/migration-config.json` (created by the user).
Example config:

```json
{
  "agents": [
    {
      "agentId": "main",
      "workspace": "/home/yourname/your-workspace",
      "paths": ["MEMORY.md", "memory/*.md"]
    },
    {
      "agentId": "specialist",
      "workspace": "/home/yourname/other-workspace",
      "paths": ["MEMORY.md", "memory/*.md", "domain/*.md"]
    }
  ]
}
```

Alternatively, set `MEMENTO_WORKSPACE_MAIN` environment variable for the main agent.

```typescript
// NOTE: No defaultVisibility per agent — the classifier determines
// visibility from the content of each extracted fact.
const DEFAULT_EXTRACTION_MODEL = 'anthropic/claude-sonnet-4-6';
```

### Process
1. For each agent, glob the specified paths
2. For each file:
   a. Check if already in `extraction_log` (by creating a synthetic conversation_id from the file path hash)
   b. If not processed (or force=true), read the file content
   c. Create a synthetic conversation entry in the DB (source='migration', raw_text=file content)
   d. Run the extraction prompt with the file content
   e. Insert extracted facts with the agent's default visibility (overridable by classifier)
   f. Log in extraction_log
3. Report summary: files processed, facts extracted, per agent

### Special Handling
- **SOUL.md, AGENTS.md, USER.md, IDENTITY.md**: Skip these — they're system files, not memory
- **HEARTBEAT.md, TOOLS.md**: Skip — operational config, not knowledge
- **Files > 50KB**: Split into chunks before extraction
- **Dr Robby medical files**: Force visibility=secret regardless of classifier output

### CLI Integration
Should be runnable as:
```bash
# Via openclaw plugin command (if registered)
openclaw memento migrate --dry-run
openclaw memento migrate --agent main
openclaw memento migrate --all

# Or directly via node
node -e "require('./src/extraction/migrate.ts').runMigration()"
```

## Tracking
- Each migrated file creates a `conversations` entry with `channel='migration'`
- The `extraction_log` tracks processing status
- Re-running skips already-processed files unless `--force` is passed

### PHASE2-SPEC.md

# Phase 2: Extraction + Knowledge Base

## Overview
Add LLM-powered fact extraction from captured conversation segments, and a structured knowledge base with temporal tracking.

## What to Build

### 1. SQLite Schema Extension (`src/storage/schema.ts`)
Add Phase 2 tables to the existing schema:

```sql
-- Extracted facts
CREATE TABLE IF NOT EXISTS facts (
  id TEXT PRIMARY KEY,
  agent_id TEXT NOT NULL,
  category TEXT NOT NULL, -- preference, decision, person, action_item, correction, technical, etc.
  content TEXT NOT NULL,
  summary TEXT, -- one-line summary
  visibility TEXT NOT NULL DEFAULT 'shared', -- private, shared, secret
  confidence REAL DEFAULT 1.0,
  first_seen_at INTEGER NOT NULL,
  last_seen_at INTEGER NOT NULL,
  occurrence_count INTEGER DEFAULT 1,
  supersedes TEXT, -- ID of fact this updates/replaces
  is_active INTEGER DEFAULT 1, -- 0 if superseded
  metadata TEXT -- JSON
);

-- Fact occurrences (temporal tracking)
CREATE TABLE IF NOT EXISTS fact_occurrences (
  id TEXT PRIMARY KEY,
  fact_id TEXT NOT NULL REFERENCES facts(id),
  conversation_id TEXT NOT NULL REFERENCES conversations(id),
  timestamp INTEGER NOT NULL,
  context_snippet TEXT, -- what was said around this mention
  sentiment TEXT -- neutral, frustration, confirmation, correction, update
);

-- Extraction log (track what's been processed)
CREATE TABLE IF NOT EXISTS extraction_log (
  conversation_id TEXT PRIMARY KEY REFERENCES conversations(id),
  extracted_at INTEGER NOT NULL,
  model_used TEXT NOT NULL,
  facts_extracted INTEGER DEFAULT 0,
  facts_updated INTEGER DEFAULT 0,
  facts_deduplicated INTEGER DEFAULT 0,
  error TEXT -- null if successful
);
```

Add indexes on `facts.category`, `facts.agent_id`, `facts.visibility`, `fact_occurrences.fact_id`.

### 2. Extraction Engine (`src/extraction/extractor.ts`)
Core extraction logic:

- Takes a conversation segment (from the `conversations` table)
- Fetches existing relevant facts from the DB (for deduplication context)
- Calls the configured LLM (default: Sonnet 4.6) with an extraction prompt
- Parses the structured JSON response
- Returns an array of extracted facts

**LLM Call**: Use the OpenClaw API to call the configured model. The plugin API provides:
```typescript
// api.runtime should have an LLM call method, but if not available,
// use a direct HTTP call to the Anthropic API via the configured provider.
// For now, use Node's native fetch to call the Anthropic Messages API.
// The API key should come from the environment (ANTHROPIC_API_KEY).
```

Actually, the simplest approach: use `child_process.execSync` to run:
```bash
openclaw chat --model <model> --message "<prompt>" --json
```

Or better: use the Node.js `fetch` API to call Anthropic directly. The API key is available in the environment.

**Extraction Prompt Design** (critical):
```
You are a memory extraction system. Analyze this conversation segment and extract structured facts.

For each fact, provide:
- category: one of [preference, decision, person, action_item, correction, technical, routine, emotional]
- content: the full fact description
- summary: one-line summary (max 100 chars)
- visibility: one of [private, shared, secret]
  - shared: user preferences, family info, general knowledge (default)
  - private: agent-specific operational details
  - secret: credentials, medical info, financial details
- confidence: 0.0-1.0 how certain this is a real fact
- sentiment: one of [neutral, frustration, confirmation, correction, update]

EXISTING FACTS (check for duplicates/updates):
<existing_facts_json>

CONVERSATION:
<conversation_text>

Rules:
1. If a fact UPDATES an existing fact, set supersedes=<existing_fact_id> and note what changed
2. If a fact is a DUPLICATE of an existing fact, note it with duplicate_of=<existing_fact_id> and increment_occurrence=true
3. Extract DECISIONS and AGREEMENTS explicitly — these are high priority
4. Note recurring topics — if something was discussed before, flag it
5. Don't extract trivial exchanges ("hi", "thanks", "ok")
6. For preferences, be specific: "solar report format: emoji headers, import/export breakdown with costs"
7. For people, capture relationships: "Alice is the user's best friend, partner Carol"

Return JSON array of facts.
```

### 3. Deduplication Engine (`src/extraction/deduplicator.ts`)
- Before inserting new facts, check for semantic similarity with existing facts
- If a fact is essentially the same: increment occurrence_count, update last_seen_at, add to fact_occurrences
- If a fact UPDATES an existing one: create new fact with supersedes reference, mark old as inactive
- If a fact is genuinely new: insert normally
- **Key insight**: duplicate detection is a SIGNAL, not just cleanup. Track it in fact_occurrences with context.

### 4. Visibility Classifier (`src/extraction/classifier.ts`)
- Default rules based on category:
  - medical → secret
  - credentials/passwords/tokens → secret
  - operational/workflow → private
  - everything else → shared
- Content-based heuristics (keywords like "password", "token", "diagnosis")
- Configurable override rules from plugin config

### 5. Database Operations (`src/storage/db.ts`)
Add methods to ConversationDB:
- `getUnextractedConversations()` — conversations not in extraction_log
- `getRelevantFacts(agentId, limit)` — active facts for context
- `insertFact(fact)` — insert a new fact
- `updateFactOccurrence(factId, conversationId, context, sentiment)` — add occurrence
- `supersedeFact(oldId, newFact)` — mark old inactive, insert new
- `logExtraction(conversationId, result)` — record extraction attempt
- `getFactsByCategory(agentId, category)` — for recall
- `searchFacts(agentId, query)` — text search via FTS5

### 6. FTS5 Full-Text Search
Add FTS5 virtual table for fact content search:
```sql
CREATE VIRTUAL TABLE IF NOT EXISTS facts_fts USING fts5(
  content, summary, 
  content=facts, content_rowid=rowid
);
```
With triggers to keep it in sync.

### 7. Extraction Trigger (`src/extraction/trigger.ts`)
- Hook into the capture layer: after a segment is written, queue it for extraction
- Run extraction asynchronously (don't block the message flow)
- Respect rate limits (configurable max extractions per minute)
- Skip very short segments (< 3 turns by default, configurable)

### 8. Initial Migration (`src/extraction/migrate.ts`)
- One-time script to process existing memory/*.md files
- Read each file, create a synthetic "conversation" from its content
- Run extraction on each to populate the knowledge base
- This gives us a "warm start" with all existing knowledge

## Configuration Additions
```json
{
  "extraction": {
    "minTurnsForExtraction": 3,
    "maxExtractionsPerMinute": 10,
    "includeExistingFactsCount": 50,
    "autoExtract": true
  }
}
```

## Technical Constraints
- Use Node's native `fetch` for Anthropic API calls (no extra deps)
- The Anthropic API key comes from environment: `process.env.ANTHROPIC_API_KEY`
- All extraction is async and must never block message capture
- Extraction errors should be logged but never crash the plugin
- Use the model from config (`extractionModel` field, default "anthropic/claude-sonnet-4-6")
- Parse the model string: if it starts with "anthropic/", use the Anthropic Messages API
- Model name mapping: "anthropic/claude-sonnet-4-6" → API model "claude-sonnet-4-6"

## What NOT to Build Yet
- Embeddings / vector search (Phase 2b or Phase 3)
- Auto-recall injection (Phase 3)
- Master knowledge base (Phase 4)
- Migration script for existing memory files (defer to after core works)

## File Structure
```
src/extraction/
├── extractor.ts      # LLM-based fact extraction
├── deduplicator.ts   # Fact dedup + recurrence detection  
├── classifier.ts     # Visibility level assignment
└── trigger.ts        # Extraction trigger (post-capture hook)
```

### README.md

# Memento — Local Persistent Memory for OpenClaw Agents

**Memento** gives OpenClaw agents a long-term memory — structured, private, and stored entirely on your machine. All stored data stays local — no cloud sync, no subscriptions. Extraction uses your configured LLM provider; use a local model (Ollama) for fully air-gapped operation.

> ⚠️ **Privacy note:** When `autoExtract` is enabled, conversation segments are sent to your configured LLM provider for fact extraction. If you use a cloud provider (Anthropic, OpenAI, Mistral), that text leaves your machine. For fully local operation, set `extractionModel` to `ollama/<model>`.

---

## Features

- **📥 Capture** — buffers every conversation turn per session, auto-flushes on pause or session end
- **🧠 Extraction** — asynchronously extracts structured facts (preferences, decisions, people, etc.) using the configured LLM
- **🔍 Recall** — injects relevant facts before each AI turn via FTS5 keyword search + optional semantic embedding search
- **🔒 Privacy-first** — facts are classified by visibility (`shared` / `private` / `secret`); secret facts never leave your machine or cross agent boundaries
- **🌐 Cross-agent KB** — shared facts from multiple agents are surfaced with provenance tags in recall
- **📊 Temporal intelligence** — recency, frequency, and category weights govern recall ranking

---

## Architecture

```
                ┌─────────────────────────────────────────────────────────────┐
                │                      OpenClaw Agent                         │
                │                                                             │
  Conversation  │   message_received ──► ConversationBuffer ──► SegmentWriter │
  Flow          │                                                    │         │
                │                                          ExtractionTrigger  │
                │                                                    │         │
                │                                          extractFacts (LLM) │
                │                                                    │         │
                │                                          processExtractedFacts│
                │                                                    │         │
                │                                             SQLite facts DB  │
                │                                                             │
  Recall        │   before_prompt_build ──► searchRelevantFacts ──► inject   │
                └─────────────────────────────────────────────────────────────┘
```

### Key Modules

| Module | Description |
|--------|-------------|
| `src/index.ts` | Plugin entry point — registers hooks and services |
| `src/capture/buffer.ts` | In-memory session buffer with auto-flush |
| `src/capture/writer.ts` | Persists segments to SQLite + JSONL |
| `src/extraction/extractor.ts` | LLM-based fact extraction (provider-agnostic: Anthropic, OpenAI, Mistral, Ollama) |
| `src/extraction/deduplicator.ts` | Dedup / supersede / insert logic |
| `src/extraction/trigger.ts` | Async extraction scheduling with rate limiting |
| `src/extraction/classifier.ts` | Visibility classification with hard overrides |
| `src/recall/search.ts` | FTS5 + semantic search with multi-factor scoring |
| `src/recall/context-builder.ts` | Formats recalled facts for injection |
| `src/storage/db.ts` | SQLite database layer (better-sqlite3) |
| `src/storage/embeddings.ts` | Local embedding engine via node-llama-cpp |
| `src/storage/schema.ts` | SQLite schema, migrations, row types |
| `src/config.ts` | Plugin configuration with defaults |
| `src/types.ts` | Shared TypeScript types |

---

## Installation

Memento is a plugin for OpenClaw. Install it from the plugin directory:

```bash
openclaw plugin install @openclaw/memento
```

Or for local development, clone and link:

```bash
git clone https://github.com/openclaw/memento
cd memento
npm install
npm link
openclaw plugin link /path/to/memento
```

---

## Configuration

Add to your `openclaw.json` under `plugins.entries.memento.config`:

> **`extractionModel`** accepts any of these provider prefixes:
> `anthropic/` · `openai/` · `mistral/` · `ollama/` (or any OpenAI-compatible string as fallback).
> Set the matching API key env var: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `MISTRAL_API_KEY`.
> Ollama runs locally — no key needed.

```json
{
  "memento": {
    "autoCapture": true,
    "dataDir": ".engram",
    "extractionModel": "anthropic/claude-sonnet-4-6",
    "embeddingModel": "hf:BAAI/bge-m3-gguf",
    "agentDisplay": {
      "main": "Main Assistant",
      "medbot": "Medical Bot"
    },
    "extraction": {
      "autoExtract": true,
      "minTurnsForExtraction": 3,
      "maxExtractionsPerMinute": 10,
      "includeExistingFactsCount": 50
    },
    "recall": {
      "autoRecall": true,
      "maxFacts": 20,
      "maxContextChars": 4000,
      "minQueryLength": 5,
      "crossAgentRecall": true
    }
  }
}
```

> **`autoExtract: true`** is an explicit opt-in (default: `false`). When enabled, conversation segments are sent to the configured `extractionModel` for LLM-based fact extraction. Omit or set to `false` to keep everything local (capture + recall still work via SQLite without any LLM calls).

### Configuration Reference

| Key | Default | Description |
|-----|---------|-------------|
| `autoCapture` | `true` | Buffer and persist all conversation messages |
| `dataDir` | `.engram` | Data directory (relative to workspace) |
| `extractionModel` | `anthropic/claude-sonnet-4-6` | LLM for fact extraction — supports `anthropic/`, `openai/`, `mistral/`, `ollama/` prefixes |
| `embeddingModel` | `hf:BAAI/bge-m3-gguf` | Local embedding model (HuggingFace URI or path) |
| `agentDisplay` | `{}` | Human-readable names for agents in cross-agent recall tags |
| `extraction.autoExtract` | `false` | **Opt-in**: automatically extract facts after each segment — sends conversation text to the configured LLM provider |
| `extraction.minTurnsForExtraction` | `3` | Skip very short segments |
| `extraction.maxExtractionsPerMinute` | `10` | Rate limit for LLM calls |
| `recall.autoRecall` | `true` | Inject relevant facts before each AI turn |
| `recall.maxFacts` | `20` | Maximum facts to inject per turn |
| `recall.maxContextChars` | `4000` | Maximum characters for the injected context block |
| `recall.crossAgentRecall` | `true` | Include shared facts from other agents |

---

## Local Development Setup

### Prerequisites

- Node.js 18+
- TypeScript 5.7+
- OpenClaw installed globally

### TypeScript path resolution

The `openclaw/plugin-sdk` module type declarations are resolved from the OpenClaw installation. After cloning:

```bash
# Option 1: npm link (recommended for local dev)
npm link openclaw

# Option 2: adjust tsconfig.json paths to point to your global install
# $(npm root -g)/openclaw/dist/plugin-sdk/index.d.ts
```

### Type-check

```bash
npx tsc --noEmit
```

---

## Fact Migration (Bootstrap from Existing Memory Files)

To bootstrap Memento's knowledge base from existing agent workspace memory files.

> **Tip:** Always run with `--dry-run` first to preview what will be imported without making any writes. Migration reads files from the workspace paths you specify — make sure paths are correct before committing.

1. Create `~/.engram/migration-config.json`:

```json
{
  "agents": [
    {
      "agentId": "main",
      "workspace": "/home/yourname/your-workspace",
      "paths": ["MEMORY.md", "memory/*.md"]
    }
  ]
}
```

Or set `MEMENTO_WORKSPACE_MAIN` environment variable.

2. Run the migration:

```bash
# Dry run (no writes)
npx tsx src/extraction/migrate.ts --all --dry-run

# Process all agents
npx tsx src/extraction/migrate.ts --all

# Single agent
npx tsx src/extraction/migrate.ts --agent main
```

---

## Privacy & Security

| Feature | Data location | Leaves your machine? |
|---------|--------------|----------------------|
| `autoCapture: true` | SQLite + JSONL on disk | ❌ Never |
| `autoExtract: true` | Sends conversation segments to `extractionModel` | ✅ Yes (unless using Ollama) |
| `autoRecall: true` | Reads from local SQLite | ❌ Never |
| Secret facts (`credentials`, `medical`, `financial`) | Filtered **before** extraction context | ❌ Never sent to LLM |

- **Secret facts** (`credentials`, `medical`, `financial`) are never sent to external APIs — they are filtered from the extraction dedup context before LLM calls
- **Private facts** stay within the agent that created them — they are never shared across agents
- **Shared facts** can appear in cross-agent recall (with provenance tags)
- All stored data lives locally in `~/.engram/conversations.sqlite` (or your configured `dataDir`)
- No cloud sync, telemetry, or external storage

**For fully local / air-gapped operation:** set `extractionModel` to `ollama/<model>` (e.g. `ollama/llama3`) and keep Ollama running on localhost. No API keys needed.

---

## Semantic Search (Embeddings)

Memento supports optional local semantic search via BGE-M3 (or any compatible GGUF embedding model):

```bash
# Download the BGE-M3 model (~1.3GB, Q8 quantization)
mkdir -p ~/.node-llama-cpp/models
curl -L -o ~/.node-llama-cpp/models/bge-m3-Q8_0.gguf \
  "https://huggingface.co/gpustack/bge-m3-GGUF/resolve/main/bge-m3-Q8_0.gguf"
```

The embedding engine uses GPU (CUDA) when available, falling back to CPU automatically. If no model is found, keyword (FTS5) search still works.

---

## License

MIT

### assets/LOGO-BRIEF.md

# Memento Logo Brief — "The Synapse"

## Concept
A single neural memory trace: one central node radiating synaptic connections outward. Represents the moment a memory is encoded — a spark becoming permanent.

## Composition

### Central Node (The Memento)
- **Shape**: Perfect circle, slightly larger than surrounding nodes (~20% of total logo width)
- **Color**: Warm gold (#FFD54F) with a subtle radial glow fading to transparent
- **Glow**: Soft halo around the node, suggesting energy/activation — not harsh, more like a warm ember
- **Position**: Slightly off-center (golden ratio) or dead center, depending on what feels more dynamic

### Neural Branches (3-4 branches)
- **Shape**: Organic but geometric — not perfectly straight, with gentle curves suggesting neural pathways. Think circuit-board-meets-biology
- **Color**: Electric blue (#4FC3F7), solid near the center, fading slightly toward endpoints
- **Width**: Thin lines (~2-3px at icon size), tapering slightly at the ends
- **Pattern**: Asymmetric — branches should NOT be evenly spaced. One branch longer than others. One might fork into two sub-branches. This asymmetry makes it feel organic, not mechanical
- **Small nodes at endpoints**: Each branch terminates in a smaller circle (~8% of logo width), same electric blue but slightly dimmer than the central gold node. These are the connected memories

### Optional: Micro-dots
- Between the main branches, 2-3 tiny dots (2-3px) scattered sparsely — suggesting latent connections not yet formed. Very subtle, barely visible. Same blue at ~30% opacity.

## Background
- **Primary**: Deep indigo/dark navy (#1A1A2E or #0D1B2A)
- **Alternative**: Transparent (for light backgrounds, branches become dark navy, central node stays gold)
- Must work on both dark and light backgrounds — provide both variants

## Style
- **Flat design** with subtle glow effects (not 3D, not skeuomorphic)
- **Minimalist** — no unnecessary decoration
- **Geometric but organic** — clean lines with slight curves, not rigid grid
- Think: the aesthetic of Stripe, Linear, or Vercel — modern tech, not sci-fi

## Sizes & Variants Needed
1. **Icon** (square, 1:1): 512×512, 256×256, 128×128, 64×64, 32×32, 16×16
   - At 16-32px: simplify to just the central node + 3 short stubs (branches won't read at this size)
2. **Logo mark** (square, padded): Icon with breathing room for use as app icon / npm avatar
3. **Logo + wordmark** (horizontal): Icon left, "Memento" text right
   - Font: Clean geometric sans-serif (Inter, Geist, or similar)
   - "Memento" in white (#FFFFFF) on dark, or dark navy (#0D1B2A) on light
   - Letter-spacing slightly expanded (+2-3%)
4. **Monochrome**: Single-color version (white on dark, black on light) for contexts where color isn't available

## Color Palette
| Name | Hex | Usage |
|------|-----|-------|
| Gold (accent) | #FFD54F | Central node, highlights |
| Electric Blue | #4FC3F7 | Branches, secondary nodes |
| Deep Indigo | #1A1A2E | Background (dark variant) |
| Dark Navy | #0D1B2A | Background (darker variant) |
| White | #FFFFFF | Text, monochrome on dark |
| Near Black | #121212 | Monochrome on light |

## What to Avoid
- ❌ No brain silhouettes (too literal, too medical)
- ❌ No full neural networks with dozens of nodes (too complex, doesn't scale)
- ❌ No lightning bolts or electricity symbols (too aggressive)
- ❌ No gradients on the branches (keep them solid)
- ❌ No text inside the logo mark itself
- ❌ No drop shadows (flat design only)

## Mood References
- The simplicity of the Electron.js logo (atom with orbits)
- The warmth of the Firebase logo (amber glow)
- The clean tech feel of the Supabase or Prisma logos
- A touch of the biological/neural feel of Neuralink's branding

## File Formats
- SVG (vector, primary)
- PNG (raster, all sizes above, with transparency)
- ICO (for favicon use)

---

*"Every memory starts with a spark."*

### docs/PROJECT.md

# Memento — Local Persistent Memory for AI Agents

> *"The physical trace of a memory, encoded in the brain."*

## The Problem

Every AI agent has the same fatal flaw: amnesia.

No matter how brilliant the conversation, how important the decision, how many times you've told it your preferences — the next session starts blank. The agent wakes up, reads a few files, and hopes for the best. If something didn't get written down, it's gone forever.

This isn't a theoretical concern. It's a daily frustration for anyone running a persistent AI assistant. You have a long conversation. You agree on a format for daily reports. You explain a preference. The session ends, or the context window compacts, and the next day your agent asks you the same question again. Or worse — it confidently does the wrong thing because it never remembered the right thing.

The core issue isn't that AI agents *can't* remember. It's that they rely on *themselves* to write things down, and they don't always do it. It's like asking someone with short-term memory loss to maintain their own journal — the very capacity they're missing is the one required to fix the problem.

## The Landscape

### How Memory Works Today

Most AI agent frameworks treat memory as an afterthought. The typical approach:

1. **Manual file writing**: The agent is instructed to write important things to markdown files. This works *when the agent remembers to do it*. Which is exactly the problem.

2. **Session dumps**: Save the raw conversation transcript when a session ends. Useful for search, but not for building structured knowledge. And if the session crashes or the user doesn't explicitly close it? Lost.

3. **Cloud memory services**: Products like Supermemory offer automatic capture and recall — the gold standard for reliability. But they require paid subscriptions and send all your conversation data to a third-party cloud. For a personal assistant with access to your email, calendar, family details, and financial information? That's a non-starter for many users.

4. **Vector databases**: Some setups use Pinecone, Weaviate, or Qdrant to store embeddings of past conversations. Powerful but complex — you're now running infrastructure for what should be a feature, not a platform.

### What's Missing

None of these approaches solve the fundamental challenge: **building genuine intuition over time**.

Storing facts is easy. Knowing *which* facts matter is hard. Understanding *why* a topic keeps coming up — that's the real intelligence.

When a human assistant has worked with you for years, they don't just remember your preferences. They notice patterns: "You always get stressed about this project in Q4." "You've mentioned wanting to change this three times — maybe it's time to actually do it." "Last time we tried this approach, it didn't work — here's why."

That's not retrieval. That's intuition. And it's what we're building.

## Memento: The Design

Memento is a fully local, privacy-first persistent memory system for [OpenClaw](https://openclaw.ai) AI agents. No cloud dependencies, no subscriptions, no data leaving your machine.

### Core Principles

1. **Privacy first** — all data stays local. No external API calls except to the LLM for extraction.
2. **Automatic capture** — no reliance on the agent remembering to write things down.
3. **Multi-turn awareness** — captures conversation arcs, not single exchanges.
4. **Temporal intelligence** — tracks *when* and *how often* topics arise, not just *what*.
5. **Intuition through patterns** — recurring topics aren't duplicates to squash; they're signals of importance.
6. **Multi-agent ready** — each agent has its own memory, with a shared master knowledge base.
7. **Human-readable** — all data inspectable in files and SQLite. No black boxes.
8. **Plugin-ready** — built as a proper OpenClaw plugin from day one.

### Architecture: Four Layers

Memento operates as a pipeline with four distinct layers, each handling a different aspect of the memory lifecycle:

```
┌─────────────────────────────────────────────────────┐
│           CAPTURE LAYER (Hook-based)                │
│                                                     │
│  • Hooks into message:received + message:sent       │
│  • Buffers all messages per conversation session    │
│  • Detects conversation pauses (configurable)       │
│  • Detects topic shifts                             │
│  • Triggers extraction when a segment completes     │
│  • Multi-turn: captures full conversation arcs      │
└──────────────────────┬──────────────────────────────┘
                       │ conversation segment
┌──────────────────────▼──────────────────────────────┐
│           EXTRACTION LAYER (LLM-powered)            │
│                                                     │
│  • Receives the full conversation segment           │
│  • Extracts structured facts:                       │
│    - Preferences ("report format should be...")     │
│    - Decisions ("we agreed to use SQLite")          │
│    - People ("Lily studies in Montréal")            │
│    - Action items ("update the cron job")           │
│    - Corrections ("actually, it's 260W not 250W")  │
│  • Deduplicates against existing knowledge          │
│  • Detects fact UPDATES (not just additions)        │
│  • Flags recurring topics as importance signals     │
│  • Assigns visibility: private / shared / secret    │
└──────────────────────┬──────────────────────────────┘
                       │ structured facts
┌──────────────────────▼──────────────────────────────┐
│           STORAGE LAYER (SQLite + embeddings)       │
│                                                     │
│  • Structured facts with categories + timestamps    │
│  • Occurrence tracking (temporal dimension)         │
│  • Vector embeddings for semantic search            │
│  • Visibility levels (private/shared/secret)        │
│  • Human-readable markdown backup                   │
│  • Per-agent databases + master knowledge base      │
└──────────────────────┬──────────────────────────────┘
                       │ relevant context
┌──────────────────────▼──────────────────────────────┐
│           RECALL LAYER (Pre-turn injection)         │
│                                                     │
│  • Fires before each AI turn                        │
│  • Semantic search over knowledge base              │
│  • Injects relevant facts as context                │
│  • Temporal awareness: "you discussed this on..."   │
│  • Pattern detection: recurring = higher priority   │
│  • Agent profile: persistent user understanding     │
└─────────────────────────────────────────────────────┘
```

### Why Multi-Turn Matters

Most memory systems — including Supermemory — capture on a per-turn basis. After each AI response, they grab the last user+assistant exchange and process it.

This is fundamentally insufficient.

Consider this real conversation:

> **User**: "That's not the format we agreed on."  
> **Agent**: "I can't find what format you're referring to."  
> **User**: "We already had that conversation multiple times, I'm getting worried."  
> **Agent**: "You're right, I'll do better."  
> **User**: *forwards the original message with the agreed format*  

No single turn captures the full meaning here. The meaning lives in the *arc*: there was a prior agreement, it was forgotten, the user is frustrated, the format is being re-established, and this is a *recurring* failure. A per-turn system would see each exchange in isolation. Memento captures the complete segment and extracts the real signal: "Solar report format was agreed on Feb 22, re-confirmed Feb 23 after being forgotten. This is a recurring issue — priority: critical."

### The Temporal Dimension

When Memento detects a recurring topic, it doesn't just note the duplication. It tracks three dimensions:

- **What**: the fact or topic being discussed
- **When**: timestamps of every occurrence
- **Why**: the context of each mention — was it a reminder? an expression of frustration? a correction? an update?

This transforms flat knowledge into *weighted understanding*. A preference mentioned once is a data point. A preference mentioned three times in two weeks with increasing frustration is a **core value** — something the agent should never forget and should proactively respect.

This is the closest thing to intuition an AI agent can develop: not just knowing facts, but understanding which facts matter most and why.

### Privacy and Visibility

Not all facts should be shared freely. Memento implements three visibility levels:

| Level | Scope | Example |
|-------|-------|---------|
| **`shared`** | Propagates to master KB, visible to all agents | User preferences, family info, home setup |
| **`private`** | Stays in the originating agent's store | Agent-specific workflows, operational details |
| **`secret`** | Never propagated, potentially encrypted at rest | Credentials, medical info, financial details |

The extraction layer assigns default visibility based on content category (medical → secret, preferences → shared), but this is overridable — either explicitly ("keep this private") or via per-agent policy rules.

### Multi-Agent Architecture

In a multi-agent setup, each agent maintains its own memory store. But agents often need shared context: if one agent learns about a user's preference, others should benefit from that knowledge too.

Memento solves this with a **master knowledge base**:

```
┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
│  Agent A │  │  Agent B │  │  Agent C │  │  Agent D │
│  memory  │  │  memory  │  │  memory  │  │  memory  │
└────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘
     │             │             │             │
     └─────────────┴──────┬──────┴─────────────┘
                          │ shared facts only
                   ┌──────▼──────┐
                   │   MASTER    │
                   │ KNOWLEDGE   │
                   │    BASE     │
                   └─────────────┘
```

When an agent searches memory, it queries:
1. Its own private store (all visibility levels)
2. The master knowledge base (shared facts from all agents)

It never accesses another agent's private store directly. Privacy boundaries are enforced at the architecture level, not by convention.

### Storage: Why SQLite, Not PostgreSQL

For a personal assistant running on one machine, SQLite is the right choice:

- **Zero infrastructure**: no server, no daemon, no port management
- **Atomic writes**: crash-safe by default
- **FTS5**: full-text search built in, fast and capable
- **Single-file database**: trivially backupable
- **Already in the ecosystem**: OpenClaw uses SQLite for its existing memory index

The schema tracks both raw conversations and extracted knowledge:

**Conversations** (raw capture — never loses data):
- Conversation segments with metadata (session, channel, timestamps, turn count)
- Individual messages within segments

**Facts** (extracted knowledge):
- Categorized entries (preference, decision, person, action_item, etc.)
- Visibility levels
- Occurrence count and temporal tracking
- Vector embeddings for semantic search
- Supersession tracking (which fact replaced which)

**Fact Occurrences** (temporal intelligence):
- Links facts to the conversations where they appeared
- Context snippets showing what was said
- Sentiment classification (neutral, frustration, confirmation, correction)

### Embeddings: BGE-M3

Memento uses [BGE-M3](https://huggingface.co/BAAI/bge-m3) for local vector embeddings:

- **Multilingual**: handles mixed-language conversations (English/French, etc.) natively
- **State of the art**: top-performing open-source embedding model
- **1024 dimensions**: good balance of precision and storage
- **GGUF format**: runs locally via llama.cpp, GPU-accelerated
- **~1.1 GB in FP16**: fits easily alongside other workloads

Semantic search means asking "what did we decide about the report format?" finds the answer even if the exact words never appear in the stored fact. This is critical for natural recall — humans don't search their memory with keywords.

### Extraction Model

Fact extraction uses a configurable LLM — defaulting to Claude Sonnet 4.6, but swappable as models improve. The extraction prompt receives:

1. The full conversation segment (multi-turn)
2. Existing relevant facts (for deduplication)
3. Instructions to categorize, classify visibility, and detect updates

The output is structured JSON: facts with categories, confidence scores, visibility levels, and relationships to existing knowledge. Cost is minimal — a short extraction call on a few hundred words of conversation costs ~$0.01-0.02.

### Configuration

Everything is configurable via OpenClaw's standard plugin config:

```json
{
  "plugins": {
    "entries": {
      "memento": {
        "enabled": true,
        "config": {
          "extractionModel": "anthropic/claude-sonnet-4-6",
          "embeddingModel": "hf:BAAI/bge-m3-gguf",
          "pauseTimeoutMs": 300000,
          "maxBufferTurns": 50,
          "autoCapture": true,
          "autoRecall": true,
          "visibility": {
            "defaultLevel": "shared",
            "rules": {
              "medical": "secret",
              "credentials": "secret",
              "operational": "private"
            }
          }
        }
      }
    }
  }
}
```

## Implementation Roadmap

### Phase 1: Conversation Capture *(in progress)*
The foundation. Every message sent and received is captured automatically via OpenClaw hooks. Conversations are buffered in memory, segmented by topic/pause, and written to SQLite + human-readable logs. Even before extraction exists, this ensures no conversation is ever lost again.

### Phase 2: Extraction + Knowledge Base
Sonnet-powered fact extraction from conversation segments. Structured knowledge base with categories, temporal tracking, deduplication, and recurring topic detection. Initial migration of existing memory files into the knowledge base.

### Phase 3: Auto-Recall
Before each AI turn, semantic search over the knowledge base to inject relevant context. The agent automatically "remembers" relevant past conversations, preferences, and decisions. Temporal awareness: "you discussed this on January 29th."

### Phase 4: Master Knowledge Base
Cross-agent fact sharing with privacy enforcement. Shared facts propagate to a master store; private and secret facts stay isolated. Conflict resolution when multiple agents have different versions of the same fact.

### Phase 5: Package & Publish
Full test suite, documentation, npm package, and listing on [ClawHub](https://clawhub.com). Available for any OpenClaw user to install and configure.

## The Bigger Picture

Memento isn't just a memory plugin. It's an attempt to answer a fundamental question in AI agent design: **how do you build genuine understanding over time?**

Current AI systems are extraordinary at in-context reasoning but terrible at cross-session continuity. They can analyze a complex problem in a single conversation but can't remember what you told them yesterday. This asymmetry is the single biggest barrier to AI agents becoming truly useful long-term companions.

The solution isn't more context window. It's structured, searchable, temporally-aware knowledge that persists independently of any single conversation. Knowledge that evolves — where facts update rather than accumulate, where importance is weighted by recurrence, and where the agent develops something that looks remarkably like intuition.

That's what Memento builds. One conversation at a time.

---

*Memento is an open-source project built for [OpenClaw](https://openclaw.ai). Contributions welcome.*

*Logo: "The Synapse" — a central node radiating neural connections. Because every memory starts with a spark.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "braibaud",
  "slug": "memento",
  "displayName": "Memento",
  "latest": {
    "version": "0.3.2",
    "publishedAt": 1771963745042,
    "commit": "https://github.com/openclaw/skills/commit/d79220ab9d7ce8e48316c17ad337bcf3ad063f7b"
  },
  "history": []
}
```

### openclaw.plugin.json

```json
{
  "id": "memento",
  "name": "Memento",
  "description": "Memento \u2014 Local persistent memory with temporal intelligence for OpenClaw agents.",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "pauseTimeoutMs": {
        "type": "number",
        "minimum": 1000,
        "description": "Idle time (ms) before flushing a conversation segment"
      },
      "maxBufferTurns": {
        "type": "number",
        "minimum": 1,
        "maximum": 500,
        "description": "Maximum message turns before auto-flush"
      },
      "autoCapture": {
        "type": "boolean",
        "description": "Automatically capture all conversation messages"
      },
      "dataDir": {
        "type": "string",
        "description": "Directory for storing conversation data (relative to workspace)"
      },
      "extractionModel": {
        "type": "string",
        "description": "LLM model for fact extraction (Phase 2)"
      },
      "embeddingModel": {
        "type": "string",
        "description": "Local embedding model for semantic search"
      },
      "extraction": {
        "type": "object",
        "properties": {
          "autoExtract": {
            "type": "boolean",
            "description": "Automatically extract facts after each segment"
          },
          "minTurnsForExtraction": {
            "type": "number",
            "minimum": 1,
            "description": "Minimum turns before extraction"
          },
          "maxExtractionsPerMinute": {
            "type": "number",
            "minimum": 1,
            "description": "Rate limit for extractions"
          },
          "includeExistingFactsCount": {
            "type": "number",
            "minimum": 0,
            "description": "Existing facts included for dedup"
          }
        }
      },
      "recall": {
        "type": "object",
        "properties": {
          "autoRecall": {
            "type": "boolean",
            "description": "Automatically inject recalled facts before each AI turn"
          },
          "maxFacts": {
            "type": "number",
            "minimum": 1,
            "maximum": 100,
            "description": "Maximum facts to inject per turn"
          },
          "maxContextChars": {
            "type": "number",
            "minimum": 500,
            "maximum": 20000,
            "description": "Maximum characters for injected context"
          },
          "minQueryLength": {
            "type": "number",
            "minimum": 1,
            "description": "Minimum message length to trigger recall"
          },
          "crossAgentRecall": {
            "type": "boolean",
            "description": "Include shared facts from other agents (master KB)"
          }
        }
      }
    }
  },
  "uiHints": {
    "pauseTimeoutMs": {
      "label": "Pause Timeout (ms)",
      "help": "Idle time before flushing a conversation segment (default: 300000 = 5 min)",
      "advanced": true,
      "placeholder": "300000"
    },
    "maxBufferTurns": {
      "label": "Max Buffer Turns",
      "help": "Maximum message turns before auto-flush (default: 50)",
      "advanced": true,
      "placeholder": "50"
    },
    "autoCapture": {
      "label": "Auto-Capture",
      "help": "Automatically capture all conversation messages (default: true)"
    },
    "dataDir": {
      "label": "Data Directory",
      "help": "Directory for storing conversation data, relative to workspace (default: .engram \u2014 legacy path from when the project was called Engram)",
      "advanced": true,
      "placeholder": ".engram"
    },
    "extractionModel": {
      "label": "Extraction Model (Phase 2)",
      "help": "LLM model for fact extraction \u2014 not used in Phase 1",
      "advanced": true,
      "placeholder": "anthropic/claude-sonnet-4-6"
    },
    "embeddingModel": {
      "label": "Embedding Model",
      "help": "Local embedding model for semantic search (future: BGE-M3)",
      "advanced": true,
      "placeholder": "hf:BAAI/bge-m3-gguf"
    },
    "recall": {
      "label": "Recall Settings",
      "help": "Configure auto-recall behavior (Phase 3)"
    }
  }
}
```

### package.json

```json
{
  "name": "@openclaw/memento",
  "version": "0.2.0",
  "description": "Memento — Local persistent memory for OpenClaw agents. Privacy-first, no cloud, no subscriptions.",
  "type": "module",
  "openclaw": {
    "extensions": [
      "./src/index.ts"
    ]
  },
  "dependencies": {
    "better-sqlite3": "^11.0.0"
  },
  "devDependencies": {
    "@types/better-sqlite3": "^7.6.13",
    "typescript": "^5.7.0"
  }
}
```

### src/capture/buffer.ts

```typescript
import type { PluginConfig } from "../config.js";
import type { PluginLogger } from "../types.js";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export type BufferEntry = {
  role: "user" | "assistant";
  content: string;
  timestamp: number;
  messageId?: string;
  /** Channel ID this message arrived on / was sent via */
  channel: string;
};

export type SessionBuffer = {
  sessionKey: string;
  entries: BufferEntry[];
  /** Timer handle for pause-timeout flush */
  timer: ReturnType<typeof setTimeout> | null;
  startedAt: number;
  lastActivityAt: number;
};

export type FlushHandler = (
  sessionKey: string,
  buf: SessionBuffer,
) => Promise<void>;

// ---------------------------------------------------------------------------
// ConversationBuffer
// ---------------------------------------------------------------------------

/**
 * In-memory buffer that groups messages by session key.
 * Auto-flushes when:
 *   • Pause timeout exceeded (no new messages for `pauseTimeoutMs`)
 *   • Max buffer turns reached (`maxBufferTurns`)
 *   • Caller requests an explicit flush (session end / reset)
 */
export class ConversationBuffer {
  private readonly buffers = new Map<string, SessionBuffer>();

  constructor(
    private readonly cfg: PluginConfig,
    private readonly onFlush: FlushHandler,
    private readonly logger: PluginLogger,
  ) {}

  // ---- Public API ---------------------------------------------------------

  /** Add a message to the buffer for the given session key. */
  async addMessage(sessionKey: string, entry: BufferEntry): Promise<void> {
    let buf = this.buffers.get(sessionKey);

    if (!buf) {
      buf = {
        sessionKey,
        entries: [],
        timer: null,
        startedAt: entry.timestamp,
        lastActivityAt: entry.timestamp,
      };
      this.buffers.set(sessionKey, buf);
    }

    // Reset the pause timer each time a message arrives
    this.resetTimer(buf);

    buf.entries.push(entry);
    buf.lastActivityAt = entry.timestamp;

    // Auto-flush when max turns is reached
    if (buf.entries.length >= this.cfg.maxBufferTurns) {
      await this.flushSession(sessionKey);
    }
  }

  /** Flush a specific session's buffer. No-op if empty or unknown. */
  async flushSession(sessionKey: string): Promise<void> {
    const buf = this.buffers.get(sessionKey);
    if (!buf) return;

    // Cancel pending timer so it does not double-fire
    this.clearTimer(buf);

    // Remove from map before flushing so concurrent flushes are not duped
    this.buffers.delete(sessionKey);

    if (buf.entries.length === 0) return;

    try {
      await this.onFlush(sessionKey, buf);
    } catch (err) {
      this.logger.warn(
        `memento: flush error for session "${sessionKey}": ${String(err)}`,
      );
    }
  }

  /** Flush all active session buffers in parallel (sessions are independent). */
  async flushAll(): Promise<void> {
    const keys = Array.from(this.buffers.keys());
    await Promise.all(keys.map((key) => this.flushSession(key)));
  }

  /** Number of sessions currently buffered. */
  get size(): number {
    return this.buffers.size;
  }

  // ---- Internals ----------------------------------------------------------

  private resetTimer(buf: SessionBuffer): void {
    this.clearTimer(buf);
    buf.timer = setTimeout(() => {
      this.flushSession(buf.sessionKey).catch((err) => {
        this.logger.warn(
          `memento: timer flush error for session "${buf.sessionKey}": ${String(err)}`,
        );
      });
    }, this.cfg.pauseTimeoutMs);
  }

  private clearTimer(buf: SessionBuffer): void {
    if (buf.timer !== null) {
      clearTimeout(buf.timer);
      buf.timer = null;
    }
  }
}
```

### src/capture/writer.ts

```typescript
import { randomUUID } from "node:crypto";
import { existsSync, mkdirSync, appendFileSync } from "node:fs";
import { join } from "node:path";
import type { PluginLogger } from "../types.js";
import { ConversationDB } from "../storage/db.js";
import type { ConversationRow, MessageRow } from "../storage/schema.js";
import type { SessionBuffer } from "./buffer.js";

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

/**
 * Extract agentId from a session key of the form "agent:<agentId>:<sessionName>".
 * Falls back to the raw session key if it does not match the expected format.
 */
function parseAgentId(sessionKey: string): string {
  const parts = sessionKey.split(":");
  if (parts[0] === "agent" && parts.length >= 2 && parts[1]) {
    return parts[1];
  }
  return sessionKey;
}

/**
 * Format a Date as "YYYY-MM-DD-HHMM" for use in filenames.
 * All components are zero-padded to fixed width.
 */
function formatDateForFilename(d: Date): string {
  const pad = (n: number, w = 2) => String(n).padStart(w, "0");
  return [
    d.getFullYear(),
    "-",
    pad(d.getMonth() + 1),
    "-",
    pad(d.getDate()),
    "-",
    pad(d.getHours()),
    pad(d.getMinutes()),
  ].join("");
}

// ---------------------------------------------------------------------------
// SegmentWriter
// ---------------------------------------------------------------------------

/**
 * Persists a flushed conversation buffer as:
 *   • A row + child rows in SQLite (`<dataDir>/conversations.sqlite`)
 *   • A JSONL line appended to `<dataDir>/conversations/YYYY-MM-DD-HHMM.jsonl`
 *
 * Both writes are best-effort: failures are logged but never propagated so
 * that a write error never disrupts the agent.
 *
 * `writeSegment` returns the ConversationRow that was written (or null if the
 * buffer was empty), so the caller can pass it to the extraction trigger.
 */
export class SegmentWriter {
  private _db: ConversationDB | null = null;

  constructor(
    /** Resolved absolute path to the data directory (e.g. /workspace/.engram — legacy path from when the project was called Engram) */
    private readonly dataDir: string,
    private readonly logger: PluginLogger,
  ) {}

  // ---- Public API ---------------------------------------------------------

  /**
   * Persist a conversation segment to SQLite + JSONL.
   * Returns the written ConversationRow, or null if the buffer was empty.
   */
  writeSegment(sessionKey: string, buf: SessionBuffer): ConversationRow | null {
    if (buf.entries.length === 0) return null;

    const segmentId = randomUUID();
    const agentId = parseAgentId(sessionKey);
    const channel = buf.entries[0]?.channel ?? "unknown";

    const rawText = buf.entries
      .map((e) => `[${e.role}] ${e.content}`)
      .join("\n\n---\n\n");

    const conversationRow: ConversationRow = {
      id: segmentId,
      agent_id: agentId,
      session_key: sessionKey,
      channel,
      started_at: buf.startedAt,
      ended_at: buf.lastActivityAt,
      turn_count: buf.entries.length,
      raw_text: rawText,
      metadata: null,
    };

    const messageRows: MessageRow[] = buf.entries.map((entry) => ({
      id: randomUUID(),
      conversation_id: segmentId,
      role: entry.role,
      content: entry.content,
      timestamp: entry.timestamp,
      message_id: entry.messageId ?? null,
      metadata: null,
    }));

    // Write to SQLite (synchronous better-sqlite3 under the hood)
    try {
      this.getDb().insertConversationWithMessages(conversationRow, messageRows);
    } catch (err) {
      this.logger.warn(
        `memento: SQLite write failed for segment ${segmentId}: ${String(err)}`,
      );
    }

    // Write human-readable JSONL backup
    try {
      this.writeJsonlBackup(segmentId, sessionKey, conversationRow, messageRows, buf);
    } catch (err) {
      this.logger.warn(
        `memento: JSONL write failed for segment ${segmentId}: ${String(err)}`,
      );
    }

    this.logger.info(
      `memento: captured segment ${segmentId} ` +
        `(${buf.entries.length} turns, ${buf.lastActivityAt - buf.startedAt}ms, ` +
        `session: ${sessionKey}, channel: ${channel})`,
    );

    return conversationRow;
  }

  /**
   * Expose the underlying DB so other components (e.g. ExtractionTrigger)
   * can share the same connection without opening a second file handle.
   */
  getDb(): ConversationDB {
    if (!this._db) {
      const dbPath = join(this.dataDir, "conversations.sqlite");
      this._db = new ConversationDB(dbPath);
    }
    return this._db;
  }

  close(): void {
    this._db?.close();
    this._db = null;
  }

  // ---- Internals ----------------------------------------------------------

  private writeJsonlBackup(
    segmentId: string,
    sessionKey: string,
    conversation: ConversationRow,
    messages: MessageRow[],
    buf: SessionBuffer,
  ): void {
    const dir = join(this.dataDir, "conversations");
    if (!existsSync(dir)) {
      mkdirSync(dir, { recursive: true });
    }

    const dateStr = formatDateForFilename(new Date(buf.startedAt));
    const filePath = join(dir, `${dateStr}.jsonl`);

    // Write one JSON object per message, each on its own line
    const lines = messages.map((msg) =>
      JSON.stringify({
        segmentId,
        sessionKey,
        agentId: conversation.agent_id,
        channel: conversation.channel,
        turnCount: conversation.turn_count,
        segmentStartedAt: conversation.started_at,
        segmentEndedAt: conversation.ended_at,
        messageId: msg.id,
        role: msg.role,
        content: msg.content,
        timestamp: msg.timestamp,
        providerMessageId: msg.message_id,
      }),
    );

    appendFileSync(filePath, lines.join("\n") + "\n", "utf8");
  }
}
```

### src/config.ts

```typescript
// ---------------------------------------------------------------------------
// Recall configuration (Phase 3)
// ---------------------------------------------------------------------------

export type RecallConfig = {
  /** Whether to automatically inject recalled facts before each AI turn. Default: true */
  autoRecall: boolean;
  /** Maximum number of facts to inject per turn. Default: 20 */
  maxFacts: number;
  /** Maximum characters for the injected context block. Default: 4000 */
  maxContextChars: number;
  /** Minimum message length (chars) to trigger recall search. Default: 5 */
  minQueryLength: number;
  /** Whether to include shared facts from other agents (master KB). Default: true */
  crossAgentRecall: boolean;
};

export const DEFAULT_RECALL_CONFIG: RecallConfig = {
  autoRecall: true,
  maxFacts: 20,
  maxContextChars: 4000,
  minQueryLength: 5,
  crossAgentRecall: true,
};

// ---------------------------------------------------------------------------
// Extraction configuration (Phase 2)
// ---------------------------------------------------------------------------

export type ExtractionConfig = {
  /** Minimum number of turns in a segment before extraction is attempted. Default: 3 */
  minTurnsForExtraction: number;
  /** Max LLM extraction calls per minute (rate limiting). Default: 10 */
  maxExtractionsPerMinute: number;
  /** How many existing facts to include in the extraction prompt for dedup context. Default: 50 */
  includeExistingFactsCount: number;
  /** Whether to automatically extract facts after each segment capture. Default: true */
  autoExtract: boolean;
};

export const DEFAULT_EXTRACTION_CONFIG: ExtractionConfig = {
  minTurnsForExtraction: 3,
  maxExtractionsPerMinute: 10,
  includeExistingFactsCount: 50,
  autoExtract: false, // Opt-in: enabling this sends conversation text to your configured LLM provider
};

// ---------------------------------------------------------------------------
// Top-level plugin configuration
// ---------------------------------------------------------------------------

export type PluginConfig = {
  /** Idle time (ms) before flushing a conversation segment. Default: 5 min */
  pauseTimeoutMs: number;
  /** Maximum message turns before auto-flush. Default: 50 */
  maxBufferTurns: number;
  /** Whether to automatically capture all conversation messages. Default: true */
  autoCapture: boolean;
  /** Directory for storing data, relative to workspace. Default: .engram (legacy path from when the project was called Engram) */
  dataDir: string;
  /**
   * LLM model for fact extraction. Default: "anthropic/claude-sonnet-4-6"
   *
   * Supported provider prefixes — use whichever you have an API key for:
   *   - "anthropic/<model>"  e.g. "anthropic/claude-sonnet-4-6"
   *   - "openai/<model>"     e.g. "openai/gpt-4o"
   *   - "mistral/<model>"    e.g. "mistral/mistral-large-latest"
   *   - "ollama/<model>"     e.g. "ollama/llama3" (local, no key required)
   *   - Any other string is tried as an OpenAI-compatible endpoint (fallback).
   *
   * Credentials are resolved from environment variables:
   *   ANTHROPIC_API_KEY | OPENAI_API_KEY | MISTRAL_API_KEY | MEMENTO_API_KEY
   */
  extractionModel: string;
  /** Local embedding model for semantic search (Phase 5) */
  embeddingModel: string;
  /**
   * Human-readable display names for agents shown in cross-agent recall context.
   * Map of agentId → display name. Defaults to showing the raw agentId.
   * Example: { "main": "Assistant", "medbot": "Medical Assistant" }
   */
  agentDisplay: Record<string, string>;
  /** Extraction engine configuration (Phase 2) */
  extraction: ExtractionConfig;
  /** Recall / auto-inject configuration (Phase 3) */
  recall: RecallConfig;
};

export const DEFAULT_CONFIG: PluginConfig = {
  pauseTimeoutMs: 300_000,
  maxBufferTurns: 50,
  autoCapture: true,
  dataDir: ".engram", // Legacy path from when the project was called Engram — existing user data lives here
  extractionModel: "anthropic/claude-sonnet-4-6",
  embeddingModel: "hf:BAAI/bge-m3-gguf",
  agentDisplay: {}, // populated via plugin config: { "main": "Main Agent", "medbot": "Medical Bot" }
  extraction: DEFAULT_EXTRACTION_CONFIG,
  recall: DEFAULT_RECALL_CONFIG,
};

export function resolveConfig(raw?: Record<string, unknown>): PluginConfig {
  if (!raw) return { ...DEFAULT_CONFIG, extraction: { ...DEFAULT_EXTRACTION_CONFIG }, recall: { ...DEFAULT_RECALL_CONFIG } };

  const rawExtraction =
    raw.extraction && typeof raw.extraction === "object"
      ? (raw.extraction as Record<string, unknown>)
      : {};

  const rawRecall =
    raw.recall && typeof raw.recall === "object"
      ? (raw.recall as Record<string, unknown>)
      : {};

  return {
    pauseTimeoutMs:
      typeof raw.pauseTimeoutMs === "number"
        ? raw.pauseTimeoutMs
        : DEFAULT_CONFIG.pauseTimeoutMs,
    maxBufferTurns:
      typeof raw.maxBufferTurns === "number"
        ? raw.maxBufferTurns
        : DEFAULT_CONFIG.maxBufferTurns,
    autoCapture:
      typeof raw.autoCapture === "boolean"
        ? raw.autoCapture
        : DEFAULT_CONFIG.autoCapture,
    dataDir:
      typeof raw.dataDir === "string" ? raw.dataDir : DEFAULT_CONFIG.dataDir,
    extractionModel:
      typeof raw.extractionModel === "string"
        ? raw.extractionModel
        : DEFAULT_CONFIG.extractionModel,
    embeddingModel:
      typeof raw.embeddingModel === "string"
        ? raw.embeddingModel
        : DEFAULT_CONFIG.embeddingModel,
    agentDisplay:
      raw.agentDisplay && typeof raw.agentDisplay === "object" && !Array.isArray(raw.agentDisplay)
        ? (raw.agentDisplay as Record<string, string>)
        : DEFAULT_CONFIG.agentDisplay,
    extraction: {
      minTurnsForExtraction:
        typeof rawExtraction.minTurnsForExtraction === "number"
          ? rawExtraction.minTurnsForExtraction
          : DEFAULT_EXTRACTION_CONFIG.minTurnsForExtraction,
      maxExtractionsPerMinute:
        typeof rawExtraction.maxExtractionsPerMinute === "number"
          ? rawExtraction.maxExtractionsPerMinute
          : DEFAULT_EXTRACTION_CONFIG.maxExtractionsPerMinute,
      includeExistingFactsCount:
        typeof rawExtraction.includeExistingFactsCount === "number"
          ? rawExtraction.includeExistingFactsCount
          : DEFAULT_EXTRACTION_CONFIG.includeExistingFactsCount,
      autoExtract:
        typeof rawExtraction.autoExtract === "boolean"
          ? rawExtraction.autoExtract
          : DEFAULT_EXTRACTION_CONFIG.autoExtract,
    },
    recall: {
      autoRecall:
        typeof rawRecall.autoRecall === "boolean"
          ? rawRecall.autoRecall
          : DEFAULT_RECALL_CONFIG.autoRecall,
      maxFacts:
        typeof rawRecall.maxFacts === "number"
          ? rawRecall.maxFacts
          : DEFAULT_RECALL_CONFIG.maxFacts,
      maxContextChars:
        typeof rawRecall.maxContextChars === "number"
          ? rawRecall.maxContextChars
          : DEFAULT_RECALL_CONFIG.maxContextChars,
      minQueryLength:
        typeof rawRecall.minQueryLength === "number"
          ? rawRecall.minQueryLength
          : DEFAULT_RECALL_CONFIG.minQueryLength,
      crossAgentRecall:
        typeof rawRecall.crossAgentRecall === "boolean"
          ? rawRecall.crossAgentRecall
          : DEFAULT_RECALL_CONFIG.crossAgentRecall,
    },
  };
}
```

### src/extraction/classifier.ts

```typescript
/**
 * Visibility Classifier
 *
 * Determines whether a fact should be private, shared, or secret.
 * The LLM suggestion is trusted but overridden by hard keyword/category rules.
 *
 * Visibility levels:
 *   shared  — user preferences, family info, general knowledge (default)
 *   private — agent-specific operational details
 *   secret  — credentials, medical info, financial details (never propagated)
 */

// ---------------------------------------------------------------------------
// Secret rules (hard overrides — never trust LLM with these)
// ---------------------------------------------------------------------------

const SECRET_CATEGORIES = new Set([
  "credentials",
  "medical",
  "financial",
]);

const SECRET_KEYWORDS = [
  "password",
  "passwd",
  "passphrase",
  "secret",
  "api key",
  "apikey",
  "api_key",
  "access token",
  "access_token",
  "auth token",
  "auth_token",
  "private key",
  "private_key",
  "ssh key",
  "ssh_key",
  "credential",
  "secret key",
  "client secret",
  "diagnosis",
  "medical",
  "prescription",
  "medication",
  "symptom",
  "disease",
  "illness",
  "ssn",
  "social security",
  "credit card",
  "card number",
  "bank account",
  "routing number",
  "iban",
  "pin code",
  "pin number",
];

// ---------------------------------------------------------------------------
// Private rules
// ---------------------------------------------------------------------------

const PRIVATE_CATEGORIES = new Set([
  "operational",
  "workflow",
  "internal",
]);

const PRIVATE_KEYWORDS = [
  "workflow",
  "operational",
  "internal process",
  "internal procedure",
  "pipeline step",
  "agent instruction",
  "system prompt",
];

// ---------------------------------------------------------------------------
// Classifier
// ---------------------------------------------------------------------------

/**
 * Classify the visibility of a fact.
 *
 * @param category   - The LLM-assigned category (e.g. "preference", "medical")
 * @param content    - The full fact text
 * @param llmSuggested - The visibility level the LLM proposed
 * @returns "private" | "shared" | "secret"
 */
export function classifyVisibility(
  category: string,
  content: string,
  llmSuggested: string,
): "private" | "shared" | "secret" {
  const lowerContent = content.toLowerCase();
  const lowerCategory = category.toLowerCase();

  // Secret: hard category match
  if (SECRET_CATEGORIES.has(lowerCategory)) return "secret";

  // Secret: keyword match in content
  if (SECRET_KEYWORDS.some((kw) => lowerContent.includes(kw))) return "secret";

  // Private: hard category match
  if (PRIVATE_CATEGORIES.has(lowerCategory)) return "private";

  // Private: keyword match
  if (PRIVATE_KEYWORDS.some((kw) => lowerContent.includes(kw))) return "private";

  // Trust LLM suggestion if it's a valid value
  if (
    llmSuggested === "private" ||
    llmSuggested === "shared" ||
    llmSuggested === "secret"
  ) {
    return llmSuggested;
  }

  // Default
  return "shared";
}
```

### src/extraction/deduplicator.ts

```typescript
/**
 * Deduplication Engine
 *
 * Processes an array of ExtractedFacts from the LLM, applying one of three
 * outcomes for each:
 *
 *   1. Duplicate   — fact already exists; increment occurrence_count + log occurrence
 *   2. Update      — fact supersedes an older one; mark old inactive, insert new
 *   3. New         — genuinely new fact; insert + log first occurrence
 *
 * Deduplication is itself a SIGNAL: repeated mentions of a fact are tracked
 * in fact_occurrences with context (what was said, sentiment) for temporal analysis.
 */

import { randomUUID } from "node:crypto";
import type { ConversationDB } from "../storage/db.js";
import type { ExtractedFact } from "./extractor.js";
import type { FactRow } from "../storage/schema.js";
import type { PluginLogger } from "../types.js";

export type DeduplicationResult = {
  factsExtracted: number;  // genuinely new facts
  factsUpdated: number;    // facts that supersede an older fact
  factsDeduplicated: number; // facts identified as duplicates
};

/**
 * Process extracted facts against the database, applying dedup/supersede/insert logic.
 */
export function processExtractedFacts(
  facts: ExtractedFact[],
  conversationId: string,
  agentId: string,
  db: ConversationDB,
  logger: PluginLogger,
): DeduplicationResult {
  const now = Date.now();
  let factsExtracted = 0;
  let factsUpdated = 0;
  let factsDeduplicated = 0;

  for (const fact of facts) {
    try {
      if (fact.duplicate_of && fact.increment_occurrence) {
        // ── Duplicate ─────────────────────────────────────────────────────
        // The LLM identified this as an existing fact seen again.
        // Increment occurrence_count, update last_seen_at, add to occurrences.
        db.updateFactOccurrence(
          fact.duplicate_of,
          conversationId,
          fact.content,
          fact.sentiment ?? "neutral",
          now,
        );
        factsDeduplicated++;
        logger.debug?.(
          `memento: duplicate of ${fact.duplicate_of}: ${fact.content.slice(0, 60)}`,
        );
      } else if (fact.supersedes) {
        // ── Update ────────────────────────────────────────────────────────
        // This fact replaces an existing one (e.g. FTP changed from 250W to 260W).
        // Mark the old fact inactive, insert the new one, log its first occurrence.
        const newFact: FactRow = buildFactRow(fact, agentId, now);
        db.supersedeFact(fact.supersedes, newFact);
        db.updateFactOccurrence(
          newFact.id,
          conversationId,
          fact.content,
          fact.sentiment ?? "update",
          now,
        );
        factsUpdated++;
        logger.debug?.(
          `memento: superseded ${fact.supersedes} → ${newFact.id}: ${fact.content.slice(0, 60)}`,
        );
      } else {
        // ── New fact ──────────────────────────────────────────────────────
        const newFact: FactRow = buildFactRow(fact, agentId, now);
        db.insertFact(newFact);
        db.updateFactOccurrence(
          newFact.id,
          conversationId,
          fact.content,
          fact.sentiment ?? "neutral",
          now,
        );
        factsExtracted++;
        logger.debug?.(
          `memento: new fact ${newFact.id} [${fact.category}]: ${fact.content.slice(0, 60)}`,
        );
      }
    } catch (err) {
      logger.warn(
        `memento: deduplicator error processing fact "${fact.content.slice(0, 60)}": ${String(err)}`,
      );
    }
  }

  return { factsExtracted, factsUpdated, factsDeduplicated };
}

// ---------------------------------------------------------------------------
// Internal helpers
// ---------------------------------------------------------------------------

function buildFactRow(fact: ExtractedFact, agentId: string, now: number): FactRow {
  return {
    id: randomUUID(),
    agent_id: agentId,
    category: fact.category,
    content: fact.content,
    summary: fact.summary ?? null,
    visibility: fact.visibility ?? "shared",
    confidence: fact.confidence ?? 1.0,
    first_seen_at: now,
    last_seen_at: now,
    occurrence_count: 0, // updateFactOccurrence will increment to 1
    supersedes: fact.supersedes ?? null,
    is_active: 1,
    metadata: null,
    embedding: null, // populated later by the embedding backfill pass
  };
}
```

### src/extraction/extractor.ts

```typescript
/**
 * Fact Extractor — Provider-Agnostic
 *
 * Calls the configured LLM provider (Anthropic, OpenAI, Mistral, Ollama, or any
 * OpenAI-compatible endpoint) with a structured extraction prompt, then parses the
 * JSON response into typed ExtractedFact objects.
 *
 * The LLM is instructed to:
 *   - Return facts as a JSON array
 *   - Flag duplicates (duplicate_of + increment_occurrence)
 *   - Flag updates to existing facts (supersedes)
 *   - Assign visibility and sentiment
 *
 * Supported provider prefixes in the model string:
 *   - anthropic/<model>  → https://api.anthropic.com/v1/messages   (Anthropic format)
 *   - openai/<model>     → https://api.openai.com/v1/chat/completions (OpenAI format)
 *   - mistral/<model>    → https://api.mistral.ai/v1/chat/completions (OpenAI format)
 *   - ollama/<model>     → http://localhost:11434/api/chat           (Ollama format)
 *   - anything else      → OpenAI-compatible format (fallback)
 *
 * Credential resolution (in order):
 *   1. ANTHROPIC_API_KEY / OPENAI_API_KEY / MISTRAL_API_KEY / OLLAMA_API_KEY env vars
 *   2. Generic MEMENTO_API_KEY env var (for custom endpoints)
 *   Ollama requires no key (local model server).
 *
 * All API calls are best-effort: errors are returned, never thrown.
 */

import { classifyVisibility } from "./classifier.js";
import type { FactRow, ConversationRow } from "../storage/schema.js";
import type { PluginLogger } from "../types.js";

// ---------------------------------------------------------------------------
// Public types
// ---------------------------------------------------------------------------

export type ExtractedFact = {
  category: string;
  content: string;
  summary: string;
  visibility: string;
  confidence: number;
  sentiment: string;
  /** Set if this fact supersedes an existing one (its ID) */
  supersedes?: string;
  /** Set if this is a duplicate of an existing fact (its ID) */
  duplicate_of?: string;
  /** true when duplicate_of is set and occurrence should be incremented */
  increment_occurrence?: boolean;
};

export type ExtractionResult = {
  facts: ExtractedFact[];
  modelUsed: string;
  error?: string;
};

// ---------------------------------------------------------------------------
// Extraction prompt (unchanged — it works well)
// ---------------------------------------------------------------------------

const EXTRACTION_PROMPT = `You are a memory extraction system. Analyze this conversation segment and extract structured facts that are worth remembering long-term.

For each fact, provide:
- category: one of [preference, decision, person, action_item, correction, technical, routine, emotional]
- content: the full fact description (be specific and detailed)
- summary: one-line summary (max 100 chars)
- visibility: one of [private, shared, secret]
  - shared: user preferences, family info, general knowledge about the user (default)
  - private: agent-specific operational details, instructions for this agent only
  - secret: credentials, medical info, financial details
- confidence: 0.0-1.0 how certain this is a real, meaningful fact
- sentiment: one of [neutral, frustration, confirmation, correction, update]

EXISTING FACTS (check for duplicates and updates):
{{existing_facts}}

CONVERSATION:
{{conversation}}

Rules:
1. If a fact UPDATES an existing fact, set supersedes=<existing_fact_id> in your output and describe what changed in content
2. If a fact is a DUPLICATE of an existing fact, set duplicate_of=<existing_fact_id> and increment_occurrence=true
3. Extract DECISIONS and AGREEMENTS explicitly — these are high priority
4. Note recurring topics — if something was discussed before, flag it with duplicate_of
5. Do NOT extract trivial exchanges ("hi", "thanks", "ok", greetings, filler)
6. Minimum confidence 0.6 — skip uncertain inferences
7. For preferences, be specific: "report format: emoji headers, detailed breakdown with costs"
8. For people, capture relationships: "Alice is the user's best friend; partner is Carol"
9. For action_items, include who is responsible and the deadline if mentioned

Return a JSON array of fact objects. If there are no meaningful facts to extract, return an empty array [].
Respond with ONLY the JSON array, no markdown, no explanation.`;

// ---------------------------------------------------------------------------
// Token budget helpers
// ---------------------------------------------------------------------------

/** Rough token estimate: ~4 chars per token (good enough for budget checks). */
function estimateTokens(text: string): number {
  return Math.ceil(text.length / 4);
}

/**
 * Truncate a string to approximately `maxTokens` worth of content.
 * Truncates at a newline boundary to avoid cutting mid-sentence.
 */
function truncateToTokenBudget(text: string, maxTokens: number): string {
  const maxChars = maxTokens * 4;
  if (text.length <= maxChars) return text;
  const truncated = text.slice(0, maxChars);
  const lastNewline = truncated.lastIndexOf("\n");
  const cut = lastNewline > maxChars * 0.8 ? lastNewline : maxChars;
  return text.slice(0, cut) + "\n\n[... truncated for token budget ...]";
}

// ---------------------------------------------------------------------------
// Provider detection
// ---------------------------------------------------------------------------

type Provider = "anthropic" | "openai" | "mistral" | "ollama" | "openai-compat";

interface ProviderInfo {
  provider: Provider;
  /** Model name without the provider prefix */
  modelName: string;
  /** API endpoint URL */
  endpoint: string;
  /** ENV var name to look up for the API key */
  apiKeyEnv: string;
}

function detectProvider(model: string): ProviderInfo {
  const slashIdx = model.indexOf("/");
  const prefix = slashIdx !== -1 ? model.slice(0, slashIdx).toLowerCase() : "";
  const modelName = slashIdx !== -1 ? model.slice(slashIdx + 1) : model;

  switch (prefix) {
    case "anthropic":
      return {
        provider: "anthropic",
        modelName,
        endpoint: "https://api.anthropic.com/v1/messages",
        apiKeyEnv: "ANTHROPIC_API_KEY",
      };
    case "openai":
      return {
        provider: "openai",
        modelName,
        endpoint: "https://api.openai.com/v1/chat/completions",
        apiKeyEnv: "OPENAI_API_KEY",
      };
    case "mistral":
      return {
        provider: "mistral",
        modelName,
        endpoint: "https://api.mistral.ai/v1/chat/completions",
        apiKeyEnv: "MISTRAL_API_KEY",
      };
    case "ollama":
      return {
        provider: "ollama",
        modelName,
        // Ollama runs locally; no API key required
        endpoint: process.env.OLLAMA_BASE_URL ?? "http://localhost:11434/api/chat",
        apiKeyEnv: "OLLAMA_API_KEY", // optional; Ollama doesn't require one
      };
    default:
      // Unknown prefix — try OpenAI-compatible format as fallback
      return {
        provider: "openai-compat",
        modelName: model, // keep full string — user may know what endpoint expects
        endpoint: process.env.OPENAI_BASE_URL ?? "https://api.openai.com/v1/chat/completions",
        apiKeyEnv: "OPENAI_API_KEY",
      };
  }
}

// ---------------------------------------------------------------------------
// Credential resolution (no filesystem snooping)
// ---------------------------------------------------------------------------

/**
 * Resolve an API key for the given provider by checking environment variables.
 *
 * Priority:
 *   1. Provider-specific env var (e.g. ANTHROPIC_API_KEY)
 *   2. Generic MEMENTO_API_KEY fallback
 *   3. null — let the caller decide (Ollama doesn't need a key)
 */
function resolveApiKey(apiKeyEnv: string): string | null {
  return (
    process.env[apiKeyEnv] ||
    process.env.MEMENTO_API_KEY ||
    null
  );
}

// ---------------------------------------------------------------------------
// Provider-specific API callers
// ---------------------------------------------------------------------------

/** Call the Anthropic Messages API (native format). */
async function callAnthropic(
  info: ProviderInfo,
  apiKey: string,
  prompt: string,
): Promise<string> {
  const isOAuth = apiKey.includes("sk-ant-oat");
  const authHeaders: Record<string, string> = isOAuth
    ? {
        "Authorization": `Bearer ${apiKey}`,
        "anthropic-beta": "claude-code-20250219,oauth-2025-04-20",
      }
    : {
        "x-api-key": apiKey,
      };

  const response = await fetch(info.endpoint, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "anthropic-version": "2023-06-01",
      ...authHeaders,
    },
    body: JSON.stringify({
      model: info.modelName,
      max_tokens: 4096,
      messages: [{ role: "user", content: prompt }],
    }),
  });

  if (!response.ok) {
    const errText = await response.text().catch(() => "(unreadable)");
    throw new Error(`Anthropic API error ${response.status}: ${errText.slice(0, 300)}`);
  }

  const data = (await response.json()) as any;
  // Anthropic format: { content: [{ type: "text", text: "..." }] }
  return data?.content?.[0]?.text ?? "";
}

/** Call an OpenAI-compatible API (OpenAI, Mistral, openai-compat). */
async function callOpenAICompat(
  info: ProviderInfo,
  apiKey: string | null,
  prompt: string,
): Promise<string> {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
  };
  if (apiKey) {
    headers["Authorization"] = `Bearer ${apiKey}`;
  }

  const response = await fetch(info.endpoint, {
    method: "POST",
    headers,
    body: JSON.stringify({
      model: info.modelName,
      max_tokens: 4096,
      messages: [{ role: "user", content: prompt }],
    }),
  });

  if (!response.ok) {
    const errText = await response.text().catch(() => "(unreadable)");
    throw new Error(`${info.provider} API error ${response.status}: ${errText.slice(0, 300)}`);
  }

  const data = (await response.json()) as any;
  // OpenAI format: { choices: [{ message: { content: "..." } }] }
  return data?.choices?.[0]?.message?.content ?? "";
}

/** Call Ollama's native chat API. */
async function callOllama(
  info: ProviderInfo,
  prompt: string,
): Promise<string> {
  const response = await fetch(info.endpoint, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model: info.modelName,
      messages: [{ role: "user", content: prompt }],
      stream: false,
    }),
  });

  if (!response.ok) {
    const errText = await response.text().catch(() => "(unreadable)");
    throw new Error(`Ollama API error ${response.status}: ${errText.slice(0, 300)}`);
  }

  const data = (await response.json()) as any;
  // Ollama format: { message: { content: "..." } }
  return data?.message?.content ?? "";
}

// ---------------------------------------------------------------------------
// Main extractor
// ---------------------------------------------------------------------------

/**
 * Call the configured LLM provider to extract facts from a conversation segment.
 *
 * @param conversation   - The captured conversation row
 * @param existingFacts  - Active facts for the agent (dedup context)
 * @param model          - Full model string, e.g. "anthropic/claude-sonnet-4-6"
 * @param logger
 */
export async function extractFacts(
  conversation: ConversationRow,
  existingFacts: FactRow[],
  model: string,
  logger: PluginLogger,
): Promise<ExtractionResult> {
  const info = detectProvider(model);
  const apiKey = resolveApiKey(info.apiKeyEnv);

  // Ollama doesn't require an API key — all others do
  if (!apiKey && info.provider !== "ollama") {
    return {
      facts: [],
      modelUsed: model,
      error: `No API key found for provider "${info.provider}". Set the ${info.apiKeyEnv} environment variable (or MEMENTO_API_KEY as a generic fallback).`,
    };
  }

  // Model context window budget (leave headroom for response)
  const MODEL_CONTEXT_TOKENS = 180_000;
  const RESPONSE_HEADROOM_TOKENS = 4_096;
  const PROMPT_TEMPLATE_TOKENS = estimateTokens(EXTRACTION_PROMPT);
  const availableTokens = MODEL_CONTEXT_TOKENS - RESPONSE_HEADROOM_TOKENS - PROMPT_TEMPLATE_TOKENS;

  // Filter out secret-visibility facts from the dedup context.
  // We must never send sensitive facts (credentials, medical info, etc.) to the API.
  const nonSecretFacts = existingFacts.filter((f) => f.visibility !== "secret");

  // Build the existing facts context for dedup (budget: up to 20% of available tokens)
  const factsTokenBudget = Math.floor(availableTokens * 0.2);
  let factsForContext = nonSecretFacts;
  let existingFactsJson =
    factsForContext.length > 0
      ? JSON.stringify(
          factsForContext.map((f) => ({
            id: f.id,
            category: f.category,
            content: f.content,
            summary: f.summary,
          })),
          null,
          2,
        )
      : "(none yet — this is the first extraction for this agent)";

  // Reduce facts count if their JSON exceeds the token budget
  if (estimateTokens(existingFactsJson) > factsTokenBudget) {
    // Binary search: find how many facts fit
    let lo = 0;
    let hi = factsForContext.length;
    while (lo < hi - 1) {
      const mid = Math.floor((lo + hi) / 2);
      const sample = JSON.stringify(
        factsForContext.slice(0, mid).map((f) => ({ id: f.id, category: f.category, content: f.content, summary: f.summary })),
        null, 2,
      );
      if (estimateTokens(sample) <= factsTokenBudget) lo = mid;
      else hi = mid;
    }
    factsForContext = factsForContext.slice(0, lo);
    existingFactsJson = lo > 0
      ? JSON.stringify(
          factsForContext.map((f) => ({ id: f.id, category: f.category, content: f.content, summary: f.summary })),
          null, 2,
        ) + `\n[... ${nonSecretFacts.length - lo} more facts omitted for token budget ...]`
      : "(none yet — this is the first extraction for this agent)";
  }

  // Budget the conversation text (remaining tokens after facts)
  const convTokenBudget = availableTokens - Math.floor(availableTokens * 0.2);
  const conversationText = truncateToTokenBudget(conversation.raw_text, convTokenBudget);

  const prompt = EXTRACTION_PROMPT.replace(
    "{{existing_facts}}",
    existingFactsJson,
  ).replace("{{conversation}}", conversationText);

  // Dispatch to the appropriate provider
  let responseText: string;
  try {
    switch (info.provider) {
      case "anthropic":
        responseText = await callAnthropic(info, apiKey!, prompt);
        break;
      case "ollama":
        responseText = await callOllama(info, prompt);
        break;
      case "openai":
      case "mistral":
      case "openai-compat":
      default:
        responseText = await callOpenAICompat(info, apiKey, prompt);
        break;
    }
  } catch (err) {
    return {
      facts: [],
      modelUsed: model,
      error: `API call failed: ${String(err)}`,
    };
  }

  // Parse JSON array from the model response
  let rawFacts: any[];
  try {
    const trimmed = responseText.trim();
    // Handle case where model wraps the array in markdown code fences
    const jsonStr = trimmed.startsWith("```")
      ? trimmed.replace(/^```[a-z]*\n?/, "").replace(/\n?```$/, "").trim()
      : trimmed;

    // Find the outermost JSON array
    const arrayStart = jsonStr.indexOf("[");
    const arrayEnd = jsonStr.lastIndexOf("]");
    if (arrayStart === -1 || arrayEnd === -1) {
      return {
        facts: [],
        modelUsed: model,
        error: `No JSON array found in response: ${responseText.slice(0, 200)}`,
      };
    }

    rawFacts = JSON.parse(jsonStr.slice(arrayStart, arrayEnd + 1));
  } catch (parseErr) {
    return {
      facts: [],
      modelUsed: model,
      error: `JSON parse error: ${String(parseErr)} | response: ${responseText.slice(0, 200)}`,
    };
  }

  // Validate, normalize, and apply classifier overrides
  const facts: ExtractedFact[] = [];
  for (const raw of rawFacts) {
    if (typeof raw !== "object" || raw === null) continue;
    if (typeof raw.content !== "string" || !raw.content.trim()) continue;

    const category = typeof raw.category === "string" ? raw.category : "technical";
    const llmVisibility =
      typeof raw.visibility === "string" ? raw.visibility : "shared";

    const fact: ExtractedFact = {
      category,
      content: raw.content.trim(),
      summary:
        typeof raw.summary === "string"
          ? raw.summary.slice(0, 100).trim()
          : raw.content.slice(0, 100).trim(),
      visibility: classifyVisibility(category, raw.content, llmVisibility),
      confidence:
        typeof raw.confidence === "number"
          ? Math.min(1, Math.max(0, raw.confidence))
          : 1.0,
      sentiment:
        typeof raw.sentiment === "string" ? raw.sentiment : "neutral",
    };

    if (typeof raw.supersedes === "string" && raw.supersedes.trim()) {
      fact.supersedes = raw.supersedes.trim();
    }
    if (typeof raw.duplicate_of === "string" && raw.duplicate_of.trim()) {
      fact.duplicate_of = raw.duplicate_of.trim();
      fact.increment_occurrence = raw.increment_occurrence === true;
    }

    // Skip low-confidence inferences (threshold matches prompt instruction of 0.6)
    if (fact.confidence < 0.6) {
      logger.debug?.(
        `memento: skipping low-confidence fact (${fact.confidence}): ${fact.content.slice(0, 60)}`,
      );
      continue;
    }

    facts.push(fact);
  }

  logger.debug?.(
    `memento: extractor parsed ${facts.length} facts from ${rawFacts.length} raw`,
  );

  return { facts, modelUsed: model };
}
```

### src/extraction/migrate.ts

```typescript
#!/usr/bin/env node
/**
 * Memento Migration Script
 *
 * Bootstraps the Memento knowledge base from existing agent memory files.
 * Uses the same extraction pipeline as live capture (extractor + deduplicator).
 * Tracks processed files in extraction_log so re-runs are safe (incremental).
 *
 * Usage:
 *   npx tsx src/extraction/migrate.ts --all
 *   npx tsx src/extraction/migrate.ts --agent main --dry-run
 *   npx tsx src/extraction/migrate.ts --agent drjones --force
 *   npx tsx src/extraction/migrate.ts --all --model anthropic/claude-haiku-4-5-20251001
 *   npx tsx src/extraction/migrate.ts --agent main --db /custom/path/conversations.sqlite
 */

import { readFileSync, existsSync, readdirSync, statSync } from "node:fs";
import { join, resolve, basename } from "node:path";
import { homedir } from "node:os";
import { createHash, randomUUID } from "node:crypto";

import { ConversationDB } from "../storage/db.js";
import { extractFacts } from "./extractor.js";
import { processExtractedFacts } from "./deduplicator.js";
import type { ConversationRow } from "../storage/schema.js";

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

/** Files to always skip — system/operational, not knowledge */
const SYSTEM_FILES = new Set([
  "SOUL.md",
  "AGENTS.md",
  "USER.md",
  "IDENTITY.md",
  "HEARTBEAT.md",
  "TOOLS.md",
  "BOOTSTRAP.md",
]);

const FILE_CHUNK_THRESHOLD_BYTES = 50 * 1024; // 50 KB: split files larger than this
const CHUNK_SIZE_BYTES = 30 * 1024;            // 30 KB per chunk
const EXTRACTION_DELAY_MS = 2_000;             // 2 s between API calls
const DEFAULT_MODEL = "anthropic/claude-sonnet-4-6";
const DEFAULT_DB_PATH = join(homedir(), ".engram", "conversations.sqlite"); // Legacy path from when the project was called Engram
const EXISTING_FACTS_LIMIT = 50;

// ---------------------------------------------------------------------------
// Agent inventory
// ---------------------------------------------------------------------------

interface AgentConfig {
  agentId: string;
  workspace: string;
  /** Glob patterns relative to workspace */
  paths: string[];
}

/**
 * Load agent configs from ~/.engram/migration-config.json if it exists,
 * (Legacy path from when the project was called Engram.)
 * otherwise fall back to env vars, otherwise return an empty list and ask
 * the user to configure.
 *
 * Config file format:
 * {
 *   "agents": [
 *     { "agentId": "main", "workspace": "/path/to/workspace", "paths": ["MEMORY.md", "memory/*.md"] },
 *     ...
 *   ]
 * }
 */
function loadAgentConfigs(): AgentConfig[] {
  const home = homedir();

  // 1. External config file (preferred — nothing leaks into source)
  const configPath = join(home, ".engram", "migration-config.json"); // Legacy path from when the project was called Engram
  if (existsSync(configPath)) {
    try {
      const raw = JSON.parse(readFileSync(configPath, "utf8"));
      if (Array.isArray(raw.agents) && raw.agents.length > 0) {
        return raw.agents as AgentConfig[];
      }
    } catch (err) {
      console.warn(`[migrate] Could not parse ${configPath}: ${String(err)}`);
    }
  }

  // 2. Environment variables for common agents
  const fromEnv: AgentConfig[] = [];
  const envMappings: Array<{ envVar: string; agentId: string; defaultPaths: string[] }> = [
    { envVar: "MEMENTO_WORKSPACE_MAIN",   agentId: "main",    defaultPaths: ["MEMORY.md", "memory/*.md"] },
    { envVar: "MEMENTO_WORKSPACE_DRJONES",agentId: "drjones", defaultPaths: ["MEMORY.md", "memory/*.md", "prescriptions/*.md", "medical_records/*.md"] },
  ];
  for (const { envVar, agentId, defaultPaths } of envMappings) {
    const ws = process.env[envVar];
    if (ws) {
      fromEnv.push({ agentId, workspace: ws, paths: defaultPaths });
    }
  }
  if (fromEnv.length > 0) return fromEnv;

  // 3. No config found — return empty list; parseArgs() will surface a helpful error
  return [];
}

let _defaultAgentsCache: AgentConfig[] | null = null;

function getDefaultAgents(): AgentConfig[] {
  if (_defaultAgentsCache !== null) return _defaultAgentsCache;
  _defaultAgentsCache = loadAgentConfigs();
  return _defaultAgentsCache;
}

// ---------------------------------------------------------------------------
// CLI parsing
// ---------------------------------------------------------------------------

interface CliOptions {
  agents: AgentConfig[];
  dryRun: boolean;
  force: boolean;
  model: string;
  dbPath: string;
}

function parseArgs(): CliOptions {
  const args = process.argv.slice(2);
  let agentFilter: string | null = null;
  let all = false;
  let dryRun = false;
  let force = false;
  let model = DEFAULT_MODEL;
  let dbPath = DEFAULT_DB_PATH;

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === "--all") {
      all = true;
    } else if (arg === "--dry-run") {
      dryRun = true;
    } else if (arg === "--force") {
      force = true;
    } else if (arg === "--agent" && args[i + 1]) {
      agentFilter = args[++i];
    } else if (arg === "--model" && args[i + 1]) {
      model = args[++i];
    } else if (arg === "--db" && args[i + 1]) {
      dbPath = resolve(args[++i]);
    }
  }

  const defaultAgents = getDefaultAgents();

  if (defaultAgents.length === 0) {
    console.error(
      "\nNo agent configuration found. Please create ~/.engram/migration-config.json (legacy path from when the project was called Engram):\n" +
      JSON.stringify({
        agents: [
          { agentId: "main", workspace: join(homedir(), "your-workspace"), paths: ["MEMORY.md", "memory/*.md"] },
        ],
      }, null, 2) +
      "\n\nOr set MEMENTO_WORKSPACE_MAIN environment variable to your workspace path.\n",
    );
    process.exit(1);
  }

  if (!all && !agentFilter) {
    console.error(
      "Usage: migrate.ts --all | --agent <id> [--dry-run] [--force] [--model <model>] [--db <path>]\n" +
        `Valid agents: ${defaultAgents.map((a) => a.agentId).join(", ")}`,
    );
    process.exit(1);
  }

  let agents: AgentConfig[];
  if (all) {
    agents = defaultAgents;
  } else {
    const found = defaultAgents.find((a) => a.agentId === agentFilter);
    if (!found) {
      console.error(
        `Unknown agent: ${agentFilter}. Valid agents: ${defaultAgents.map((a) => a.agentId).join(", ")}`,
      );
      process.exit(1);
    }
    agents = [found];
  }

  return { agents, dryRun, force, model, dbPath };
}

// ---------------------------------------------------------------------------
// Simple glob expander (no deps — handles "dir/*.md" and "file.md")
// ---------------------------------------------------------------------------

function expandGlob(baseDir: string, pattern: string): string[] {
  const slashIdx = pattern.lastIndexOf("/");
  const dir = slashIdx === -1 ? baseDir : join(baseDir, pattern.slice(0, slashIdx));
  const filePattern = slashIdx === -1 ? pattern : pattern.slice(slashIdx + 1);

  if (!existsSync(dir)) return [];

  if (!filePattern.includes("*")) {
    // Literal filename
    const full = join(dir, filePattern);
    return existsSync(full) && statSync(full).isFile() ? [full] : [];
  }

  // Wildcard — convert glob to regex and match against dir entries
  const reStr = "^" + filePattern.replace(/\./g, "\\.").replace(/\*/g, ".*") + "$";
  const re = new RegExp(reStr);
  try {
    return readdirSync(dir)
      .filter((name) => re.test(name))
      .map((name) => join(dir, name))
      .filter((full) => statSync(full).isFile());
  } catch {
    return [];
  }
}

// ---------------------------------------------------------------------------
// Deterministic conversation ID from file path (UUID-shaped hex slice)
// ---------------------------------------------------------------------------

function makeConversationId(agentId: string, filePath: string, chunkIndex?: number): string {
  const key =
    chunkIndex !== undefined
      ? `migration:${agentId}:${filePath}:chunk:${chunkIndex}`
      : `migration:${agentId}:${filePath}`;
  const hex = createHash("sha256").update(key).digest("hex");
  // Format as UUID to satisfy any UUID validators downstream
  return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-${hex.slice(12, 16)}-${hex.slice(16, 20)}-${hex.slice(20, 32)}`;
}

// ---------------------------------------------------------------------------
// Text chunker — splits at newline boundaries
// ---------------------------------------------------------------------------

function chunkText(text: string, maxBytes: number): string[] {
  if (Buffer.byteLength(text, "utf8") <= maxBytes) return [text];

  const chunks: string[] = [];
  const lines = text.split("\n");
  let current = "";

  for (const line of lines) {
    const next = current ? current + "\n" + line : line;
    if (Buffer.byteLength(next, "utf8") > maxBytes && current) {
      chunks.push(current);
      current = line;
    } else {
      current = next;
    }
  }
  if (current) chunks.push(current);
  return chunks;
}

// ---------------------------------------------------------------------------
// Logger (stdout only)
// ---------------------------------------------------------------------------

const logger = {
  info: (...args: any[]) => console.log("[migrate]", ...args),
  warn: (...args: any[]) => console.warn("[migrate:WARN]", ...args),
  // Suppress debug noise from extractor/deduplicator
  debug: (_msg: string) => {},
};

function log(...args: any[]) {
  console.log("[migrate]", ...args);
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function sleep(ms: number): Promise<void> {
  return new Promise((r) => setTimeout(r, ms));
}

function isFileAlreadyExtracted(db: ConversationDB, agentId: string, filePath: string): boolean {
  // For small files, the ID has no chunk index. For chunked files, check chunk 0.
  // We check both to cover all cases regardless of which scheme was used last run.
  return (
    db.isExtracted(makeConversationId(agentId, filePath)) ||
    db.isExtracted(makeConversationId(agentId, filePath, 0))
  );
}

// ---------------------------------------------------------------------------
// Per-file processing
// ---------------------------------------------------------------------------

type FileResult = {
  skipped: boolean;
  reason?: string;
  chunksProcessed: number;
  factsExtracted: number;
  factsUpdated: number;
  factsDeduplicated: number;
  error?: string;
};

async function processFile(
  db: ConversationDB,
  agentId: string,
  filePath: string,
  model: string,
  dryRun: boolean,
  force: boolean,
): Promise<FileResult> {
  const name = basename(filePath);

  // Skip system files
  if (SYSTEM_FILES.has(name)) {
    log(`Skip [system file]: ${name}`);
    return { skipped: true, reason: "system file", chunksProcessed: 0, factsExtracted: 0, factsUpdated: 0, factsDeduplicated: 0 };
  }

  // Skip already-processed (unless --force)
  if (!force && isFileAlreadyExtracted(db, agentId, filePath)) {
    log(`Skip [already done]: ${name}`);
    return { skipped: true, reason: "already processed", chunksProcessed: 0, factsExtracted: 0, factsUpdated: 0, factsDeduplicated: 0 };
  }

  // Read file content
  let content: string;
  try {
    content = readFileSync(filePath, "utf8");
  } catch (err) {
    logger.warn(`Cannot read ${filePath}: ${String(err)}`);
    return { skipped: false, chunksProcessed: 0, factsExtracted: 0, factsUpdated: 0, factsDeduplicated: 0, error: String(err) };
  }

  if (!content.trim()) {
    log(`Skip [empty]: ${name}`);
    return { skipped: true, reason: "empty file", chunksProcessed: 0, factsExtracted: 0, factsUpdated: 0, factsDeduplicated: 0 };
  }

  const fileSizeKb = Math.round(Buffer.byteLength(content, "utf8") / 1024);
  const chunks = chunkText(content, CHUNK_SIZE_BYTES);
  const isLarge = Buffer.byteLength(content, "utf8") > FILE_CHUNK_THRESHOLD_BYTES;

  if (dryRun) {
    log(
      `[DRY RUN] Would process: ${name}` +
        (isLarge ? ` (${fileSizeKb}KB → ${chunks.length} chunks)` : ` (${fileSizeKb}KB)`),
    );
    return { skipped: false, chunksProcessed: chunks.length, factsExtracted: 0, factsUpdated: 0, factsDeduplicated: 0 };
  }

  log(`Processing: ${name} (${fileSizeKb}KB${chunks.length > 1 ? `, ${chunks.length} chunks` : ""})`);

  let totalExtracted = 0;
  let totalUpdated = 0;
  let totalDeduped = 0;
  let lastError: string | undefined;

  for (let i = 0; i < chunks.length; i++) {
    const chunk = chunks[i];
    const conversationId = chunks.length > 1
      ? makeConversationId(agentId, filePath, i)
      : makeConversationId(agentId, filePath);
    const chunkLabel = chunks.length > 1 ? ` [chunk ${i + 1}/${chunks.length}]` : "";

    const now = Date.now();
    const conversation: ConversationRow = {
      id: conversationId,
      agent_id: agentId,
      session_key: `migration:${agentId}:${filePath}`,
      channel: "migration",
      started_at: now,
      ended_at: now,
      // Large value so ExtractionTrigger's minTurns check is irrelevant if called
      turn_count: 999,
      raw_text: chunks.length > 1
        ? `[MEMORY FILE: ${name}${chunkLabel}]\n\n${chunk}`
        : `[MEMORY FILE: ${name}]\n\n${chunk}`,
      metadata: JSON.stringify({
        source: "migration",
        filePath,
        chunkIndex: i,
        totalChunks: chunks.length,
      }),
    };

    // Insert conversation row (idempotent — OR IGNORE)
    try {
      db.insertConversationWithMessages(conversation, []);
    } catch (err) {
      logger.warn(`DB insert failed for ${name}${chunkLabel}: ${String(err)}`);
    }

    // Fetch existing facts for dedup context
    const existingFacts = db.getRelevantFacts(agentId, EXISTING_FACTS_LIMIT);

    // Call extraction LLM
    log(`  Extracting${chunkLabel}...`);
    const extractionResult = await extractFacts(conversation, existingFacts, model, logger);

    if (extractionResult.error) {
      logger.warn(`  Extraction error${chunkLabel}: ${extractionResult.error}`);
      db.logExtraction(conversationId, {
        modelUsed: extractionResult.modelUsed,
        factsExtracted: 0,
        factsUpdated: 0,
        factsDeduplicated: 0,
        error: extractionResult.error,
      });
      lastError = extractionResult.error;
    } else if (extractionResult.facts.length === 0) {
      log(`  No facts extracted${chunkLabel}`);
      db.logExtraction(conversationId, {
        modelUsed: extractionResult.modelUsed,
        factsExtracted: 0,
        factsUpdated: 0,
        factsDeduplicated: 0,
        error: null,
      });
    } else {
      const dedup = processExtractedFacts(
        extractionResult.facts,
        conversationId,
        agentId,
        db,
        logger,
      );
      totalExtracted += dedup.factsExtracted;
      totalUpdated += dedup.factsUpdated;
      totalDeduped += dedup.factsDeduplicated;

      db.logExtraction(conversationId, {
        modelUsed: extractionResult.modelUsed,
        factsExtracted: dedup.factsExtracted,
        factsUpdated: dedup.factsUpdated,
        factsDeduplicated: dedup.factsDeduplicated,
        error: null,
      });

      log(
        `  Done${chunkLabel}: ${dedup.factsExtracted} new, ` +
          `${dedup.factsUpdated} updated, ${dedup.factsDeduplicated} dupes`,
      );
    }

    // Delay between chunks to respect API rate limits
    if (i < chunks.length - 1) {
      await sleep(EXTRACTION_DELAY_MS);
    }
  }

  return {
    skipped: false,
    chunksProcessed: chunks.length,
    factsExtracted: totalExtracted,
    factsUpdated: totalUpdated,
    factsDeduplicated: totalDeduped,
    error: lastError,
  };
}

// ---------------------------------------------------------------------------
// Main
// ---------------------------------------------------------------------------

export async function runMigration(): Promise<void> {
  const opts = parseArgs();

  // Credentials are resolved by the extractor from environment variables:
  //   ANTHROPIC_API_KEY | OPENAI_API_KEY | MISTRAL_API_KEY | MEMENTO_API_KEY
  // Set the appropriate variable before running this script.

  console.log("=".repeat(60));
  console.log("Memento Migration");
  console.log(`DB:     ${opts.dbPath}`);
  console.log(`Model:  ${opts.model}`);
  console.log(`Agents: ${opts.agents.map((a) => a.agentId).join(", ")}`);
  if (opts.dryRun) console.log("Mode:   DRY RUN (no writes)");
  if (opts.force) console.log("Force:  yes (reprocess already-done files)");
  console.log("=".repeat(60));

  const db = new ConversationDB(opts.dbPath);

  type AgentStats = {
    total: number;
    skipped: number;
    processed: number;
    factsExtracted: number;
    factsUpdated: number;
    factsDeduplicated: number;
    errors: number;
  };

  const summary: Record<string, AgentStats> = {};

  for (const agent of opts.agents) {
    console.log(`\n${"─".repeat(60)}`);
    console.log(`Agent: ${agent.agentId}  (${agent.workspace})`);
    console.log("─".repeat(60));

    if (!existsSync(agent.workspace)) {
      console.warn(`  Workspace not found — skipping: ${agent.workspace}`);
      continue;
    }

    // Expand all glob patterns, deduplicate
    const fileSet = new Set<string>();
    for (const pattern of agent.paths) {
      for (const f of expandGlob(agent.workspace, pattern)) {
        fileSet.add(f);
      }
    }
    const files = [...fileSet].sort();

    log(`${files.length} file(s) found`);

    const stats: AgentStats = {
      total: files.length,
      skipped: 0,
      processed: 0,
      factsExtracted: 0,
      factsUpdated: 0,
      factsDeduplicated: 0,
      errors: 0,
    };

    for (let i = 0; i < files.length; i++) {
      const filePath = files[i];
      const result = await processFile(
        db,
        agent.agentId,
        filePath,
        opts.model,
        opts.dryRun,
        opts.force,
      );

      if (result.skipped) {
        stats.skipped++;
      } else {
        stats.processed++;
        stats.factsExtracted += result.factsExtracted;
        stats.factsUpdated += result.factsUpdated;
        stats.factsDeduplicated += result.factsDeduplicated;
        if (result.error) stats.errors++;

        // Delay between files (not after the last one)
        if (i < files.length - 1) {
          await sleep(EXTRACTION_DELAY_MS);
        }
      }
    }

    summary[agent.agentId] = stats;

    console.log(`\n  Summary for ${agent.agentId}:`);
    console.log(`    Files found:     ${stats.total}`);
    console.log(`    Skipped:         ${stats.skipped}`);
    console.log(`    Processed:       ${stats.processed}`);
    if (!opts.dryRun) {
      console.log(`    Facts new:       ${stats.factsExtracted}`);
      console.log(`    Facts updated:   ${stats.factsUpdated}`);
      console.log(`    Facts deduped:   ${stats.factsDeduplicated}`);
      if (stats.errors > 0) {
        console.log(`    Errors:          ${stats.errors}`);
      }
    }
  }

  // Overall totals
  console.log(`\n${"=".repeat(60)}`);
  console.log("Migration complete!");
  if (opts.dryRun) {
    console.log("(DRY RUN — no changes written to DB)");
  } else {
    let totalNew = 0;
    let totalUp = 0;
    let totalDe = 0;
    for (const s of Object.values(summary)) {
      totalNew += s.factsExtracted;
      totalUp += s.factsUpdated;
      totalDe += s.factsDeduplicated;
    }
    console.log(`Total facts new:     ${totalNew}`);
    console.log(`Total facts updated: ${totalUp}`);
    console.log(`Total facts deduped: ${totalDe}`);
  }
  console.log("=".repeat(60));

  db.close();
}

// Run when invoked directly (npx tsx src/extraction/migrate.ts ...)
runMigration().catch((err) => {
  console.error("Fatal:", err);
  process.exit(1);
});
```

### src/extraction/trigger.ts

```typescript
/**
 * Extraction Trigger
 *
 * Called by the segment writer after a conversation segment is saved to SQLite.
 * Runs fact extraction asynchronously so it never blocks the message flow.
 *
 * Responsibilities:
 *   - Skip segments that are too short (configurable minTurnsForExtraction)
 *   - Rate-limit extraction calls (configurable maxExtractionsPerMinute)
 *   - Fetch existing facts for dedup context
 *   - Call the LLM extractor
 *   - Run deduplication
 *   - Log the result (success or error) to extraction_log
 *
 * All errors are caught and logged — this code must never crash the plugin.
 */

import type { ConversationDB, ExtractionLogResult } from "../storage/db.js";
import type { ExtractionConfig } from "../config.js";
import type { ConversationRow } from "../storage/schema.js";
import type { PluginLogger } from "../types.js";
import { extractFacts } from "./extractor.js";
import { processExtractedFacts } from "./deduplicator.js";

export class ExtractionTrigger {
  /** How many extractions have fired in the current 60-second window */
  private extractionsThisMinute = 0;
  /** Timestamp when the current rate-limit window started */
  private minuteWindowStart = Date.now();

  constructor(
    private readonly db: ConversationDB,
    private readonly cfg: ExtractionConfig,
    /** Full model string, e.g. "anthropic/claude-sonnet-4-6" */
    private readonly extractionModel: string,
    private readonly logger: PluginLogger,
  ) {}

  /**
   * Schedule extraction for a captured conversation segment.
   * Returns immediately — extraction runs in the next event-loop tick.
   */
  triggerAsync(conversation: ConversationRow): void {
    setImmediate(() => {
      this.runExtraction(conversation).catch((err) => {
        this.logger.warn(
          `memento: unhandled extraction error for ${conversation.id}: ${String(err)}`,
        );
      });
    });
  }

  // ---- Private ------------------------------------------------------------

  private async runExtraction(conversation: ConversationRow): Promise<void> {
    // Skip segments that are too short to yield useful facts
    if (conversation.turn_count < this.cfg.minTurnsForExtraction) {
      this.logger.debug?.(
        `memento: skipping extraction for ${conversation.id} — ` +
          `only ${conversation.turn_count} turns (min: ${this.cfg.minTurnsForExtraction})`,
      );
      return;
    }

    // Reset rate-limit window every 60 seconds
    const now = Date.now();
    if (now - this.minuteWindowStart >= 60_000) {
      this.extractionsThisMinute = 0;
      this.minuteWindowStart = now;
    }

    if (this.extractionsThisMinute >= this.cfg.maxExtractionsPerMinute) {
      this.logger.warn(
        `memento: extraction rate limit reached (${this.cfg.maxExtractionsPerMinute}/min), ` +
          `skipping segment ${conversation.id}`,
      );
      return;
    }
    this.extractionsThisMinute++;

    this.logger.debug?.(
      `memento: starting extraction for ${conversation.id} ` +
        `(${conversation.turn_count} turns, agent: ${conversation.agent_id})`,
    );

    try {
      // Fetch existing active facts for dedup context
      const existingFacts = this.db.getRelevantFacts(
        conversation.agent_id,
        this.cfg.includeExistingFactsCount,
      );

      // Call the LLM
      const extractionResult = await extractFacts(
        conversation,
        existingFacts,
        this.extractionModel,
        this.logger,
      );

      if (extractionResult.error) {
        this.logger.warn(
          `memento: extraction failed for ${conversation.id}: ${extractionResult.error}`,
        );
        this.logResult(conversation.id, {
          modelUsed: extractionResult.modelUsed,
          factsExtracted: 0,
          factsUpdated: 0,
          factsDeduplicated: 0,
          error: extractionResult.error,
        });
        return;
      }

      if (extractionResult.facts.length === 0) {
        this.logger.debug?.(
          `memento: no facts extracted from ${conversation.id}`,
        );
        this.logResult(conversation.id, {
          modelUsed: extractionResult.modelUsed,
          factsExtracted: 0,
          factsUpdated: 0,
          factsDeduplicated: 0,
          error: null,
        });
        return;
      }

      // Deduplicate and persist
      const dedup = processExtractedFacts(
        extractionResult.facts,
        conversation.id,
        conversation.agent_id,
        this.db,
        this.logger,
      );

      this.logResult(conversation.id, {
        modelUsed: extractionResult.modelUsed,
        ...dedup,
        error: null,
      });

      this.logger.info(
        `memento: [${conversation.id}] extracted ` +
          `${dedup.factsExtracted} new, ` +
          `${dedup.factsUpdated} updated, ` +
          `${dedup.factsDeduplicated} deduplicated ` +
          `(agent: ${conversation.agent_id})`,
      );
    } catch (err) {
      const errMsg = String(err);
      this.logger.warn(
        `memento: extraction threw for ${conversation.id}: ${errMsg}`,
      );
      this.logResult(conversation.id, {
        modelUsed: this.extractionModel,
        factsExtracted: 0,
        factsUpdated: 0,
        factsDeduplicated: 0,
        error: errMsg,
      });
    }
  }

  private logResult(
    conversationId: string,
    result: ExtractionLogResult,
  ): void {
    try {
      this.db.logExtraction(conversationId, result);
    } catch (err) {
      this.logger.warn(
        `memento: failed to log extraction result for ${conversationId}: ${String(err)}`,
      );
    }
  }
}
```

### src/index.ts

```typescript
/**
 * Memento — Local Persistent Memory for OpenClaw Agents
 *
 * Phase 1 (Capture): Hooks into message events to buffer all conversations
 * per session, then flushes complete segments to SQLite + JSONL when a pause
 * is detected, the buffer is full, or the session ends.
 *
 * Phase 2 (Extraction): After each segment is captured, asynchronously
 * extracts structured facts using the configured LLM. Facts are deduplicated,
 * classified by visibility, and stored in SQLite with temporal tracking.
 *
 * Phase 3 (Recall): Before each AI turn, searches the knowledge base for
 * facts relevant to the current user message and injects them as context
 * via the `before_prompt_build` hook. Uses FTS5 keyword search + recency/
 * frequency scoring. Semantic embedding search planned for Phase 5.
 *
 * Phase 4 (Master KB): Cross-agent knowledge sharing. Each agent's recall
 * searches its own facts (all visibility levels) plus shared facts from
 * other agents. Private and secret facts never cross agent boundaries.
 * Cross-agent facts are scored lower than own-agent facts and displayed
 * with provenance tags (e.g., "[via agent-id]" or a configured display name).
 */

import { resolveConfig } from "./config.js";
import { ConversationBuffer } from "./capture/buffer.js";
import { SegmentWriter } from "./capture/writer.js";
import { ExtractionTrigger } from "./extraction/trigger.js";
import { searchRelevantFacts } from "./recall/search.js";
import { buildRecallContext } from "./recall/context-builder.js";
import { EmbeddingEngine } from "./storage/embeddings.js";

// ---------------------------------------------------------------------------
// Plugin definition
// ---------------------------------------------------------------------------

const mementoPlugin = {
  id: "memento",
  name: "Memento",
  description:
    "Memento — Local persistent memory with temporal intelligence for OpenClaw agents.",

  register(api: any): void {
    const cfg = resolveConfig(api.pluginConfig);

    if (!cfg.autoCapture) {
      api.logger.info(
        "memento: autoCapture is disabled — hooks not registered",
      );
      return;
    }

    // Resolve the data directory from the plugin config.
    // resolvePath expands ~ and resolves relative paths against workspace.
    const dataDir = api.resolvePath(cfg.dataDir);

    const writer = new SegmentWriter(dataDir, api.logger);

    // ── Phase 2: extraction trigger ─────────────────────────────────────────
    // Created unconditionally (the trigger checks cfg.extraction.autoExtract).
    // Shares the same DB connection as the writer to avoid opening a second handle.
    let trigger: ExtractionTrigger | null = null;

    if (cfg.extraction.autoExtract) {
      trigger = new ExtractionTrigger(
        writer.getDb(),
        cfg.extraction,
        cfg.extractionModel,
        api.logger,
      );

      api.logger.info(
        `memento: extraction enabled (model: ${cfg.extractionModel}, ` +
          `minTurns: ${cfg.extraction.minTurnsForExtraction}, ` +
          `maxPerMin: ${cfg.extraction.maxExtractionsPerMinute})`,
      );
    } else {
      api.logger.info("memento: extraction disabled (autoExtract=false)");
    }

    const buffer = new ConversationBuffer(
      cfg,
      // flush handler — called by buffer whenever a segment is complete
      async (sessionKey, buf) => {
        const conversation = writer.writeSegment(sessionKey, buf);
        // Trigger extraction async — never awaited, never blocks capture
        if (conversation && trigger) {
          trigger.triggerAsync(conversation);
        }
      },
      api.logger,
    );

    api.logger.info(
      `memento: registered (dataDir: ${dataDir}, ` +
        `pauseTimeout: ${cfg.pauseTimeoutMs}ms, maxTurns: ${cfg.maxBufferTurns})`,
    );

    // -----------------------------------------------------------------------
    // Hook: message:received  — user message arriving via a channel
    // -----------------------------------------------------------------------
    api.on("message_received", async (event: any, ctx: any) => {
      try {
        // Key the buffer by conversationId when available; fall back to channelId.
        // conversationId typically maps to a Telegram chat / Discord thread / etc.
        const sessionKey = ctx.conversationId ?? ctx.channelId;

        await buffer.addMessage(sessionKey, {
          role: "user",
          content: event.content,
          timestamp: event.timestamp ?? Date.now(),
          messageId: undefined,
          channel: ctx.channelId,
        });
      } catch (err) {
        // Never propagate — capture failures must not disrupt the agent
        api.logger.warn(
          `memento: message_received error: ${String(err)}`,
        );
      }
    });

    // -----------------------------------------------------------------------
    // Hook: message:sent  — assistant response delivered to the channel
    // -----------------------------------------------------------------------
    api.on("message_sent", async (event: any, ctx: any) => {
      // Skip failed deliveries — nothing useful to capture
      if (!event.success) return;

      try {
        const sessionKey = ctx.conversationId ?? ctx.channelId;

        await buffer.addMessage(sessionKey, {
          role: "assistant",
          content: event.content,
          timestamp: Date.now(),
          messageId: undefined,
          channel: ctx.channelId,
        });
      } catch (err) {
        api.logger.warn(
          `memento: message_sent error: ${String(err)}`,
        );
      }
    });

    // -----------------------------------------------------------------------
    // Hook: before_reset  — user typed /new (or equivalent session reset)
    // Flush all active buffers so nothing is lost when the session clears.
    // -----------------------------------------------------------------------
    api.on("before_reset", async (_event: any, _ctx: any) => {
      try {
        await buffer.flushAll();
      } catch (err) {
        api.logger.warn(
          `memento: before_reset flush error: ${String(err)}`,
        );
      }
    });

    // -----------------------------------------------------------------------
    // Hook: session_end  — belt-and-suspenders flush when a session closes
    // -----------------------------------------------------------------------
    api.on("session_end", async (_event: any, _ctx: any) => {
      try {
        await buffer.flushAll();
      } catch (err) {
        api.logger.warn(
          `memento: session_end flush error: ${String(err)}`,
        );
      }
    });

    // ── Embedding engine (lazy-loaded on first recall) ─────────────────────
    const embeddingEngine = new EmbeddingEngine(
      cfg.embeddingModel,
      api.logger,
    );

    // -----------------------------------------------------------------------
    // Hook: before_prompt_build — Phase 3: Auto-Recall + Semantic Search
    // Injects relevant facts from the knowledge base before each AI turn.
    // Uses FTS5 keyword search + embedding cosine similarity when available.
    // -----------------------------------------------------------------------
    if (cfg.recall.autoRecall) {
      api.on("before_prompt_build", async (event: any, ctx: any) => {
        try {
          // Extract the latest user message from the conversation messages
          const messages: any[] = event.messages ?? [];
          const lastUserMsg = [...messages]
            .reverse()
            .find((m: any) => m.role === "user");

          if (!lastUserMsg) return {};

          // Get the text content from the message
          let queryText = "";
          if (typeof lastUserMsg.content === "string") {
            queryText = lastUserMsg.content;
          } else if (Array.isArray(lastUserMsg.content)) {
            // Multi-part content (text + images, etc.)
            queryText = lastUserMsg.content
              .filter((p: any) => p.type === "text")
              .map((p: any) => p.text)
              .join(" ");
          }

          if (queryText.length < cfg.recall.minQueryLength) return {};

          // Resolve agent ID from hook context
          const agentId = ctx.agentId ?? "unknown";

          // Generate query embedding (async, may return null if model not loaded).
          // ensureInit is lazy — first call loads the model; subsequent calls are instant.
          const queryEmbedding: number[] | null = await embeddingEngine.embed(queryText);

          // Search for relevant facts (FTS5 + semantic when embedding available)
          const scoredFacts = searchRelevantFacts(
            writer.getDb(),
            agentId,
            queryText,
            cfg.recall,
            embeddingEngine.isReady ? embeddingEngine : null,
            queryEmbedding,
          );

          if (scoredFacts.length === 0) return {};

          // Build the context block
          const contextBlock = buildRecallContext(
            scoredFacts,
            cfg.recall.maxContextChars,
            cfg.agentDisplay,
          );

          if (!contextBlock) return {};

          api.logger.debug?.(
            `memento: recall injecting ${scoredFacts.length} facts ` +
              `(${contextBlock.length} chars, semantic: ${queryEmbedding ? "yes" : "no"}) ` +
              `for agent ${agentId}`,
          );

          return { prependContext: contextBlock };
        } catch (err) {
          // Recall failures must never block the AI turn
          api.logger.warn(
            `memento: before_prompt_build recall error: ${String(err)}`,
          );
          return {};
        }
      });

      api.logger.info(
        `memento: recall enabled (maxFacts: ${cfg.recall.maxFacts}, ` +
          `maxChars: ${cfg.recall.maxContextChars}, ` +
          `embeddings: ${cfg.embeddingModel})`,
      );
    } else {
      api.logger.info("memento: recall disabled (autoRecall=false)");
    }

    // -----------------------------------------------------------------------
    // Service lifecycle — flush + close DB cleanly on gateway shutdown
    // -----------------------------------------------------------------------
    api.registerService({
      id: "memento",

      start: (ctx: any) => {
        api.logger.info(
          `memento: service started` +
            (ctx.workspaceDir ? ` (workspace: ${ctx.workspaceDir})` : ""),
        );
      },

      stop: async () => {
        try {
          if (buffer.size > 0) {
            api.logger.info(
              `memento: flushing ${buffer.size} active session(s) before shutdown`,
            );
            await buffer.flushAll();
          }
          await embeddingEngine.dispose();
          writer.close();
        } catch (err) {
          api.logger.warn(
            `memento: stop flush error: ${String(err)}`,
          );
        }
        api.logger.info("memento: service stopped");
      },
    });
  },
};

export default mementoPlugin;
```

### src/recall/context-builder.ts

```typescript
/**
 * Recall Context Builder
 *
 * Transforms scored facts from the search engine into a formatted
 * context block suitable for injection via `prependContext` in the
 * `before_prompt_build` hook.
 *
 * Design goals:
 *   - Compact but readable — every token costs money
 *   - Temporal awareness — include when facts were last seen
 *   - Pattern signals — flag recurring topics
 *   - Structured grouping — decisions first, then preferences, etc.
 */

import type { ScoredFact } from "./search.js";

// ---------------------------------------------------------------------------
// Category display order — most actionable first
// ---------------------------------------------------------------------------

const CATEGORY_ORDER: string[] = [
  "decision",
  "correction",
  "action_item",
  "preference",
  "person",
  "technical",
  "emotional",
  "routine",
];

// ---------------------------------------------------------------------------
// Formatting helpers
// ---------------------------------------------------------------------------

function formatRelativeTime(timestampMs: number): string {
  const diffMs = Date.now() - timestampMs;
  const mins = Math.floor(diffMs / 60_000);
  if (mins < 60) return `${mins}m ago`;
  const hours = Math.floor(mins / 60);
  if (hours < 24) return `${hours}h ago`;
  const days = Math.floor(hours / 24);
  if (days < 7) return `${days}d ago`;
  const weeks = Math.floor(days / 7);
  if (weeks < 5) return `${weeks}w ago`;
  const months = Math.floor(days / 30);
  return `${months}mo ago`;
}

function categoryLabel(cat: string): string {
  const labels: Record<string, string> = {
    decision: "📌 Decision",
    correction: "✏️ Correction",
    action_item: "📋 Action Item",
    preference: "⭐ Preference",
    person: "👤 Person",
    technical: "🔧 Technical",
    emotional: "💭 Emotional",
    routine: "📎 Routine",
  };
  return labels[cat] ?? `📎 ${cat}`;
}

/**
 * Recurring topic marker — flags facts that keep coming up.
 */
function recurrenceTag(occurrences: number): string {
  if (occurrences >= 5) return " 🔴 (recurring ×" + occurrences + ")";
  if (occurrences >= 3) return " 🟡 (mentioned ×" + occurrences + ")";
  return "";
}

/**
 * Resolve a human-readable label for an agent ID.
 * Falls back to the raw agentId if no display name is configured.
 */
function agentLabel(agentId: string, agentDisplay: Record<string, string>): string {
  return agentDisplay[agentId] ?? agentId;
}

// ---------------------------------------------------------------------------
// Builder
// ---------------------------------------------------------------------------

/**
 * Build the context block to inject before the AI turn.
 *
 * Returns an empty string if there are no facts to inject (the hook
 * should return `undefined` for prependContext in that case).
 */
export function buildRecallContext(
  facts: ScoredFact[],
  maxChars: number = 4000,
  agentDisplay: Record<string, string> = {},
): string {
  if (facts.length === 0) return "";

  // Group by category
  const grouped = new Map<string, ScoredFact[]>();
  for (const fact of facts) {
    const list = grouped.get(fact.category) ?? [];
    list.push(fact);
    grouped.set(fact.category, list);
  }

  const hasCrossAgent = facts.some((f) => f.isCrossAgent);

  const lines: string[] = [
    "## 🧠 Memento — Recalled Memory",
    hasCrossAgent
      ? "_Relevant facts from your knowledge base + shared knowledge (auto-injected):_"
      : "_Relevant facts from your knowledge base (auto-injected):_",
    "",
  ];

  let totalChars = lines.join("\n").length;

  // Iterate in priority order
  for (const cat of CATEGORY_ORDER) {
    const catFacts = grouped.get(cat);
    if (!catFacts || catFacts.length === 0) continue;

    const header = `### ${categoryLabel(cat)}`;
    if (totalChars + header.length + 2 > maxChars) break;
    lines.push(header);
    totalChars += header.length + 1;

    for (const fact of catFacts) {
      const when = formatRelativeTime(fact.last_seen_at);
      const recurrence = recurrenceTag(fact.occurrence_count);
      const source = fact.isCrossAgent ? ` [via ${agentLabel(fact.agent_id, agentDisplay)}]` : "";
      const line = `- ${fact.summary ?? fact.content.slice(0, 120)} _(${when})_${recurrence}${source}`;

      if (totalChars + line.length + 1 > maxChars) break;
      lines.push(line);
      totalChars += line.length + 1;
    }

    lines.push("");
    totalChars += 1;
  }

  // Handle any categories not in CATEGORY_ORDER
  for (const [cat, catFacts] of grouped) {
    if (CATEGORY_ORDER.includes(cat)) continue;
    if (catFacts.length === 0) continue;

    const header = `### ${categoryLabel(cat)}`;
    if (totalChars + header.length + 2 > maxChars) break;
    lines.push(header);
    totalChars += header.length + 1;

    for (const fact of catFacts) {
      const when = formatRelativeTime(fact.last_seen_at);
      const recurrence = recurrenceTag(fact.occurrence_count);
      const source = fact.isCrossAgent ? ` [via ${agentLabel(fact.agent_id, agentDisplay)}]` : "";
      const line = `- ${fact.summary ?? fact.content.slice(0, 120)} _(${when})_${recurrence}${source}`;

      if (totalChars + line.length + 1 > maxChars) break;
      lines.push(line);
      totalChars += line.length + 1;
    }

    lines.push("");
    totalChars += 1;
  }

  const result = lines.join("\n").trim();
  return result.length > 80 ? result : ""; // Don't inject just headers
}
```

### src/recall/search.ts

```typescript
/**
 * Recall Search Engine
 *
 * Searches the knowledge base for facts relevant to the current conversation.
 * Uses a multi-strategy approach:
 *
 *   1. FTS5 keyword search — matches facts by content/summary text
 *   2. Recency boost — recently-seen facts score higher
 *   3. Frequency boost — facts with more occurrences score higher
 *   4. Category priority — decisions and corrections outweigh routine facts
 *
 * Phase 3 uses FTS5 only. Phase 5 will add semantic (embedding) search
 * via BGE-M3 for true "meaning" matching beyond keyword overlap.
 */

import type { ConversationDB } from "../storage/db.js";
import type { FactRow } from "../storage/schema.js";
import type { RecallConfig } from "../config.js";
import { EmbeddingEngine } from "../storage/embeddings.js";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export type ScoredFact = FactRow & {
  /** Combined relevance score (higher = more relevant) */
  score: number;
  /** How this fact was found */
  matchSource: "fts" | "semantic" | "recency" | "frequency" | "category" | "cross_agent";
  /** Whether this fact came from another agent's shared knowledge */
  isCrossAgent: boolean;
};

// ---------------------------------------------------------------------------
// Category priority weights — decisions & corrections matter most
// ---------------------------------------------------------------------------

const CATEGORY_WEIGHT: Record<string, number> = {
  decision: 1.5,
  correction: 1.4,
  preference: 1.3,
  person: 1.1,
  action_item: 1.2,
  technical: 1.0,
  emotional: 0.9,
  routine: 0.7,
};

// ---------------------------------------------------------------------------
// Search implementation
// ---------------------------------------------------------------------------

/**
 * Extract meaningful keywords from the user's message for FTS5 search.
 * Strips common stopwords and very short tokens.
 */
function extractSearchTerms(text: string): string[] {
  const STOPWORDS = new Set([
    // English
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "could",
    "should", "may", "might", "shall", "can", "need", "dare", "ought",
    "used", "to", "of", "in", "for", "on", "with", "at", "by", "from",
    "as", "into", "through", "during", "before", "after", "above",
    "below", "between", "out", "off", "over", "under", "again",
    "further", "then", "once", "here", "there", "when", "where",
    "why", "how", "all", "both", "each", "few", "more", "most",
    "other", "some", "such", "no", "nor", "not", "only", "own",
    "same", "so", "than", "too", "very", "just", "don", "now",
    "it", "its", "i", "me", "my", "we", "our", "you", "your",
    "he", "him", "his", "she", "her", "they", "them", "their",
    "what", "which", "who", "whom", "this", "that", "these", "those",
    "am", "but", "if", "or", "because", "until", "while", "about",
    "and", "also", "get", "got", "let", "ok", "okay", "yes", "yeah",
    "sure", "please", "thanks", "thank", "hi", "hello", "hey",
    // French
    "le", "la", "les", "un", "une", "des", "du", "de", "et", "en",
    "est", "sont", "a", "ont", "il", "elle", "nous", "vous", "ils",
    "je", "tu", "ce", "se", "qui", "que", "dans", "pour", "pas",
    "sur", "avec", "plus", "ne", "au", "aux", "par", "son", "sa",
    "ses", "mais", "ou", "si", "bien", "tout", "fait", "comme",
    "été", "être", "avoir", "faire", "dit", "ça", "oui", "non",
  ]);

  return text
    .toLowerCase()
    .replace(/[^\w\s\-'àâäéèêëïîôùûüçæœ]/g, " ")
    .split(/\s+/)
    .filter((w) => w.length >= 3 && !STOPWORDS.has(w));
}

/**
 * Search the knowledge base for facts relevant to the current user message
 * and recent conversation context.
 *
 * Returns scored facts sorted by relevance (descending).
 */
export function searchRelevantFacts(
  db: ConversationDB,
  agentId: string,
  userMessage: string,
  cfg: RecallConfig,
  embeddingEngine?: EmbeddingEngine | null,
  queryEmbedding?: number[] | null,
): ScoredFact[] {
  const now = Date.now();
  const seenIds = new Set<string>();
  const results: ScoredFact[] = [];

  // ── Strategy 1: FTS5 keyword search ─────────────────────────────────────
  const terms = extractSearchTerms(userMessage);

  if (terms.length > 0) {
    // Build OR query for broader matching, limit to reasonable chunk
    const ftsQuery = terms.slice(0, 12).join(" OR ");
    try {
      const ftsResults = db.searchFacts(agentId, ftsQuery);
      for (const fact of ftsResults) {
        if (seenIds.has(fact.id)) continue;
        seenIds.add(fact.id);

        const catWeight = CATEGORY_WEIGHT[fact.category] ?? 1.0;
        const recencyMs = now - fact.last_seen_at;
        const recencyBoost = Math.max(0.5, 1.0 - recencyMs / (30 * 24 * 60 * 60 * 1000)); // decay over 30 days
        const freqBoost = Math.min(2.0, 1.0 + Math.log2(Math.max(1, fact.occurrence_count)));

        results.push({
          ...fact,
          score: catWeight * recencyBoost * freqBoost,
          matchSource: "fts",
          isCrossAgent: false,
        });
      }
    } catch (_err) {
      // FTS errors are non-fatal
    }
  }

  // ── Strategy 1b: Semantic (embedding) search ─────────────────────────────
  // When embeddings are available, find facts by meaning similarity.
  // This catches relevant facts even when keywords don't overlap.
  //
  // To avoid O(n) cost over the full knowledge base, we pre-filter via FTS first
  // and only run semantic scoring over the FTS candidates + a capped fallback set.
  if (queryEmbedding && embeddingEngine) {
    try {
      // Cap: use FTS results already seen + up to 200 additional facts with embeddings.
      // This keeps the semantic pass bounded even as the KB grows.
      const SEMANTIC_CANDIDATE_CAP = 200;
      const factsWithEmb = db.getFactsWithEmbeddings(agentId, SEMANTIC_CANDIDATE_CAP);

      for (const fact of factsWithEmb) {
        if (seenIds.has(fact.id)) continue;

        const similarity = EmbeddingEngine.cosineSimilarity(
          queryEmbedding,
          fact.embeddingVector,
        );

        // Only include facts with meaningful similarity
        if (similarity < 0.45) continue;

        seenIds.add(fact.id);

        const catWeight = CATEGORY_WEIGHT[fact.category] ?? 1.0;
        const recencyMs = now - fact.last_seen_at;
        const recencyBoost = Math.max(0.5, 1.0 - recencyMs / (30 * 24 * 60 * 60 * 1000));
        const freqBoost = Math.min(2.0, 1.0 + Math.log2(Math.max(1, fact.occurrence_count)));

        // Similarity is in [0.45, 1.0]; normalize to a score
        const simScore = (similarity - 0.3) / 0.7; // map 0.3-1.0 → 0-1

        results.push({
          ...fact,
          score: simScore * catWeight * recencyBoost * freqBoost * 1.2, // Slight boost over FTS
          matchSource: "semantic",
          isCrossAgent: false,
        });
      }
    } catch (_err) {
      // Embedding search failures are non-fatal
    }
  }

  // ── Strategy 2: Recent high-importance facts ────────────────────────────
  // Always include very recent facts (last 7 days) with high occurrence
  const recentFacts = db.getRelevantFacts(agentId, cfg.maxFacts * 2);
  const sevenDaysAgo = now - 7 * 24 * 60 * 60 * 1000;

  for (const fact of recentFacts) {
    if (seenIds.has(fact.id)) continue;

    // Include if: seen in last 7 days, OR high occurrence count
    const isRecent = fact.last_seen_at >= sevenDaysAgo;
    const isFrequent = fact.occurrence_count >= 3;

    if (!isRecent && !isFrequent) continue;

    seenIds.add(fact.id);

    const catWeight = CATEGORY_WEIGHT[fact.category] ?? 1.0;
    const recencyMs = now - fact.last_seen_at;
    const recencyBoost = Math.max(0.3, 1.0 - recencyMs / (30 * 24 * 60 * 60 * 1000));
    const freqBoost = Math.min(2.0, 1.0 + Math.log2(Math.max(1, fact.occurrence_count)));

    // Lower base score than FTS matches (contextual relevance vs background knowledge)
    results.push({
      ...fact,
      score: catWeight * recencyBoost * freqBoost * 0.6,
      matchSource: isRecent ? "recency" : "frequency",
      isCrossAgent: false,
    });
  }

  // ── Strategy 3: Cross-agent shared facts (Master KB) ─────────────────
  // Search shared facts from other agents for broader context.
  // These get a lower base score since the agent's own knowledge is primary.
  if (cfg.crossAgentRecall && terms.length > 0) {
    const ftsQuery = terms.slice(0, 12).join(" OR ");
    try {
      const crossAgentFts = db.searchSharedFacts(agentId, ftsQuery);
      for (const fact of crossAgentFts) {
        if (seenIds.has(fact.id)) continue;
        seenIds.add(fact.id);

        const catWeight = CATEGORY_WEIGHT[fact.category] ?? 1.0;
        const recencyMs = now - fact.last_seen_at;
        const recencyBoost = Math.max(0.5, 1.0 - recencyMs / (30 * 24 * 60 * 60 * 1000));
        const freqBoost = Math.min(2.0, 1.0 + Math.log2(Math.max(1, fact.occurrence_count)));

        // Cross-agent facts score lower (0.5 multiplier) — own knowledge is primary
        results.push({
          ...fact,
          score: catWeight * recencyBoost * freqBoost * 0.5,
          matchSource: "cross_agent",
          isCrossAgent: true,
        });
      }
    } catch (_err) {
      // Non-fatal
    }
  }

  // Cross-agent semantic search (capped to avoid full-scan over large shared KBs)
  if (cfg.crossAgentRecall && queryEmbedding && embeddingEngine) {
    try {
      const SHARED_SEMANTIC_CAP = 200;
      const sharedWithEmb = db.getSharedFactsWithEmbeddings(agentId, SHARED_SEMANTIC_CAP);
      for (const fact of sharedWithEmb) {
        if (seenIds.has(fact.id)) continue;

        const similarity = EmbeddingEngine.cosineSimilarity(
          queryEmbedding,
          fact.embeddingVector,
        );

        if (similarity < 0.50) continue; // Slightly higher threshold for cross-agent

        seenIds.add(fact.id);

        const catWeight = CATEGORY_WEIGHT[fact.category] ?? 1.0;
        const recencyMs = now - fact.last_seen_at;
        const recencyBoost = Math.max(0.5, 1.0 - recencyMs / (30 * 24 * 60 * 60 * 1000));
        const simScore = (similarity - 0.3) / 0.7;

        results.push({
          ...fact,
          score: simScore * catWeight * recencyBoost * 0.5,
          matchSource: "cross_agent",
          isCrossAgent: true,
        });
      }
    } catch (_err) {
      // Non-fatal
    }
  }

  // Also include recent high-value shared facts from other agents
  if (!cfg.crossAgentRecall) {
    results.sort((a, b) => b.score - a.score);
    return results.slice(0, cfg.maxFacts);
  }

  const crossAgentRecent = db.getSharedFactsFromOtherAgents(agentId, cfg.maxFacts);
  for (const fact of crossAgentRecent) {
    if (seenIds.has(fact.id)) continue;

    const isRecent = fact.last_seen_at >= sevenDaysAgo;
    const isFrequent = fact.occurrence_count >= 4; // Slightly higher threshold for cross-agent

    if (!isRecent && !isFrequent) continue;

    seenIds.add(fact.id);

    const catWeight = CATEGORY_WEIGHT[fact.category] ?? 1.0;
    const recencyMs = now - fact.last_seen_at;
    const recencyBoost = Math.max(0.3, 1.0 - recencyMs / (30 * 24 * 60 * 60 * 1000));
    const freqBoost = Math.min(2.0, 1.0 + Math.log2(Math.max(1, fact.occurrence_count)));

    results.push({
      ...fact,
      score: catWeight * recencyBoost * freqBoost * 0.35,
      matchSource: "cross_agent",
      isCrossAgent: true,
    });
  }

  // ── Sort by score and cap at maxFacts ───────────────────────────────────
  results.sort((a, b) => b.score - a.score);
  return results.slice(0, cfg.maxFacts);
}
```

### src/storage/backfill-embeddings.ts

```typescript
#!/usr/bin/env node
/**
 * Backfill Embeddings
 *
 * Generates and stores BGE-M3 embeddings for all facts that don't have one yet.
 * Run this after installing the embedding model to populate the vector index.
 *
 * Usage:
 *   npx tsx src/storage/backfill-embeddings.ts [--db <path>] [--batch <size>] [--dry-run]
 *
 * Options:
 *   --db <path>     Path to the conversations.sqlite file
 *                    Default: ~/.engram/conversations.sqlite (legacy path from when the project was called Engram)
 *   --batch <size>  Number of facts to embed per batch (default: 50)
 *   --dry-run       Show what would be done without actually embedding
 *
 * The script embeds fact content + summary for best retrieval quality.
 */

import { join } from "node:path";
import { homedir } from "node:os";
import { existsSync } from "node:fs";
import { ConversationDB } from "./db.js";
import { EmbeddingEngine } from "./embeddings.js";

// ---------------------------------------------------------------------------
// CLI args
// ---------------------------------------------------------------------------

const args = process.argv.slice(2);

function getArg(name: string): string | undefined {
  const idx = args.indexOf(`--${name}`);
  return idx >= 0 && idx + 1 < args.length ? args[idx + 1] : undefined;
}

const dryRun = args.includes("--dry-run");
const batchSize = parseInt(getArg("batch") ?? "50", 10);

// Find the database
const defaultDbPaths = [
  join(homedir(), ".engram", "conversations.sqlite"),          // Legacy path from when the project was called Engram
  join(homedir(), "greg", ".engram", "conversations.sqlite"),  // Legacy path from when the project was called Engram
];
const dbPath =
  getArg("db") ?? defaultDbPaths.find((p) => existsSync(p));

if (!dbPath || !existsSync(dbPath)) {
  console.error("❌ Database not found. Use --db <path> to specify location.");
  console.error("   Searched:", defaultDbPaths.join(", "));
  process.exit(1);
}

// ---------------------------------------------------------------------------
// Logger
// ---------------------------------------------------------------------------

const logger = {
  info: (...args: any[]) => console.log("[memento]", ...args),
  warn: (...args: any[]) => console.warn("[memento]", ...args),
  debug: (...args: any[]) => {
    if (process.env.DEBUG) console.log("[memento:debug]", ...args);
  },
};

// ---------------------------------------------------------------------------
// Main
// ---------------------------------------------------------------------------

async function main() {
  console.log("🧠 Memento — Embedding Backfill");
  console.log(`   Database: ${dbPath}`);
  console.log(`   Batch size: ${batchSize}`);
  console.log(`   Dry run: ${dryRun}`);
  console.log("");

  const db = new ConversationDB(dbPath!);
  const stats = db.countFactsMissingEmbeddings();

  console.log(
    `   Total active facts: ${stats.total}`,
  );
  console.log(
    `   Already embedded: ${stats.withEmbedding}`,
  );
  console.log(
    `   Need embedding: ${stats.withoutEmbedding}`,
  );
  console.log("");

  if (stats.withoutEmbedding === 0) {
    console.log("✅ All facts already have embeddings. Nothing to do.");
    db.close();
    return;
  }

  if (dryRun) {
    console.log("🔍 Dry run — would embed", stats.withoutEmbedding, "facts.");
    db.close();
    return;
  }

  // Initialize embedding engine
  const engine = new EmbeddingEngine(undefined, logger);
  console.log("⏳ Loading embedding model...");
  const testEmb = await engine.embed("test");
  if (!testEmb) {
    console.error("❌ Failed to initialize embedding engine.");
    console.error(
      "   Download the model: curl -L -o ~/.node-llama-cpp/models/bge-m3-Q8_0.gguf " +
        '"https://huggingface.co/gpustack/bge-m3-GGUF/resolve/main/bge-m3-Q8_0.gguf"',
    );
    db.close();
    process.exit(1);
  }
  console.log(`✅ Model loaded (${engine.embeddingDimensions} dimensions)`);
  console.log("");

  // Process in batches
  let embedded = 0;
  let failed = 0;

  while (true) {
    const batch = db.getFactsMissingEmbeddings(batchSize);
    if (batch.length === 0) break;

    const texts = batch.map(
      (f) =>
        `${f.summary ? f.summary + ". " : ""}${f.content}`.slice(0, 2000),
    );

    const embeddings = await engine.embedBatch(texts, (done, total) => {
      process.stdout.write(
        `\r   Embedding batch: ${done}/${total} (total: ${embedded + done}/${stats.withoutEmbedding})`,
      );
    });
    console.log(""); // newline after progress

    const updates: { factId: string; embedding: number[] }[] = [];
    for (let i = 0; i < batch.length; i++) {
      const emb = embeddings[i];
      if (emb) {
        updates.push({ factId: batch[i].id, embedding: emb });
        embedded++;
      } else {
        failed++;
      }
    }

    if (updates.length > 0) {
      db.setFactEmbeddingsBatch(updates);
    }

    console.log(
      `   Batch done: ${updates.length} embedded, ${batch.length - updates.length} failed`,
    );
  }

  console.log("");
  console.log("🎉 Backfill complete!");
  console.log(`   Embedded: ${embedded}`);
  if (failed > 0) console.log(`   Failed: ${failed}`);

  // Verify
  const finalStats = db.countFactsMissingEmbeddings();
  console.log(
    `   Coverage: ${finalStats.withEmbedding}/${finalStats.total} facts have embeddings`,
  );

  await engine.dispose();
  db.close();
}

main().catch((err) => {
  console.error("Fatal error:", err);
  process.exit(1);
});
```

### src/storage/db.ts

```typescript
import { existsSync, mkdirSync } from "node:fs";
import { dirname } from "node:path";
import { randomUUID } from "node:crypto";
import { createRequire } from "node:module";

import {
  ALL_DDL,
  SCHEMA_VERSION,
  MIGRATE_V2_TO_V3,
  CREATE_FACTS_EMBEDDING_IDX,
  type ConversationRow,
  type MessageRow,
  type FactRow,
  type FactOccurrenceRow,
  type ExtractionLogRow,
} from "./schema.js";

// ---------------------------------------------------------------------------
// better-sqlite3 loading
// ---------------------------------------------------------------------------
// better-sqlite3 is a native addon — use createRequire for reliable loading
// in both CJS and ESM / jiti contexts.
//
// Type-only import is used for IDE support; the actual module is loaded via
// createRequire at runtime so it works regardless of the module format.
// ---------------------------------------------------------------------------

import type BetterSQLite3 from "better-sqlite3";
type Database = BetterSQLite3.Database;
// DatabaseConstructor is the callable class (new Database(...))
type DatabaseConstructor = typeof BetterSQLite3;

let _DatabaseCtor: DatabaseConstructor | null = null;

function loadSQLite3(): DatabaseConstructor {
  if (_DatabaseCtor) return _DatabaseCtor;
  try {
    // Use a safe fallback for import.meta.url — jiti may not support it
    let resolveFrom = "file:///";
    try { resolveFrom = import.meta.url; } catch (_) { /* jiti fallback */ }
    const req = createRequire(resolveFrom);
    // `require("better-sqlite3")` returns the constructor function directly
    _DatabaseCtor = req("better-sqlite3") as DatabaseConstructor;
    return _DatabaseCtor;
  } catch (err) {
    throw new Error(
      `memento: failed to load better-sqlite3. ` +
        `Run: npm install better-sqlite3\n${String(err)}`,
      { cause: err },
    );
  }
}

// ---------------------------------------------------------------------------
// ExtractionLogResult (input shape for logExtraction)
// ---------------------------------------------------------------------------

export type ExtractionLogResult = {
  modelUsed: string;
  factsExtracted: number;
  factsUpdated: number;
  factsDeduplicated: number;
  error: string | null;
};

// ---------------------------------------------------------------------------
// ConversationDB
// ---------------------------------------------------------------------------

export class ConversationDB {
  private db: Database | null = null;

  constructor(private readonly dbPath: string) {}

  // ---- Lazy synchronous initialisation ------------------------------------

  private ensureInit(): Database {
    if (this.db) return this.db;

    const dir = dirname(this.dbPath);
    if (!existsSync(dir)) {
      mkdirSync(dir, { recursive: true });
    }

    const DatabaseCtor = loadSQLite3();
    this.db = new DatabaseCtor(this.dbPath);

    // Optimise for write throughput
    this.db.pragma("journal_mode = WAL");
    this.db.pragma("synchronous = NORMAL");

    // Apply schema (all statements are idempotent CREATE IF NOT EXISTS)
    for (const ddl of ALL_DDL) {
      this.db.exec(ddl);
    }

    // Schema version tracking + migrations
    const versionRow = this.db
      .prepare(
        "SELECT value FROM schema_meta WHERE key = 'schema_version'",
      )
      .get() as { value: string } | undefined;

    const currentVersion = versionRow ? parseInt(versionRow.value, 10) : 0;

    if (!versionRow) {
      this.db
        .prepare(
          "INSERT INTO schema_meta (key, value) VALUES ('schema_version', ?)",
        )
        .run(String(SCHEMA_VERSION));
    } else if (currentVersion < SCHEMA_VERSION) {
      // Run migrations
      this.migrateSchema(currentVersion);
      this.db
        .prepare(
          "UPDATE schema_meta SET value = ? WHERE key = 'schema_version'",
        )
        .run(String(SCHEMA_VERSION));
    }

    return this.db;
  }

  // =========================================================================
  // Schema migrations
  // =========================================================================

  private migrateSchema(fromVersion: number): void {
    const db = this.db!;

    if (fromVersion < 3) {
      // v2 → v3: Add embedding column to facts
      try {
        db.exec(MIGRATE_V2_TO_V3);
      } catch (err) {
        // Column may already exist (e.g., partial migration)
        const msg = String(err);
        if (!msg.includes("duplicate column")) throw err;
      }
      db.exec(CREATE_FACTS_EMBEDDING_IDX);
    }
  }

  // =========================================================================
  // Phase 1 — Conversation capture
  // =========================================================================

  insertConversationWithMessages(
    conversation: ConversationRow,
    messages: MessageRow[],
  ): void {
    const db = this.ensureInit();

    const insertConv = db.prepare(`
      INSERT OR IGNORE INTO conversations
        (id, agent_id, session_key, channel, started_at, ended_at, turn_count, raw_text, metadata)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    `);

    const insertMsg = db.prepare(`
      INSERT OR IGNORE INTO messages
        (id, conversation_id, role, content, timestamp, message_id, metadata)
      VALUES (?, ?, ?, ?, ?, ?, ?)
    `);

    const tx = db.transaction(() => {
      insertConv.run(
        conversation.id,
        conversation.agent_id,
        conversation.session_key,
        conversation.channel ?? null,
        conversation.started_at,
        conversation.ended_at,
        conversation.turn_count,
        conversation.raw_text,
        conversation.metadata ?? null,
      );

      for (const msg of messages) {
        insertMsg.run(
          msg.id,
          msg.conversation_id,
          msg.role,
          msg.content,
          msg.timestamp,
          msg.message_id ?? null,
          msg.metadata ?? null,
        );
      }
    });

    tx();
  }

  // =========================================================================
  // Phase 2 — Knowledge base
  // =========================================================================

  /**
   * Insert a new fact into the knowledge base.
   * The fact's occurrence_count should be 0; it will be incremented by
   * the first updateFactOccurrence call.
   */
  insertFact(fact: FactRow): void {
    const db = this.ensureInit();
    db.prepare(`
      INSERT OR IGNORE INTO facts
        (id, agent_id, category, content, summary, visibility, confidence,
         first_seen_at, last_seen_at, occurrence_count, supersedes, is_active, metadata)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    `).run(
      fact.id,
      fact.agent_id,
      fact.category,
      fact.content,
      fact.summary ?? null,
      fact.visibility,
      fact.confidence,
      fact.first_seen_at,
      fact.last_seen_at,
      fact.occurrence_count,
      fact.supersedes ?? null,
      fact.is_active,
      fact.metadata ?? null,
    );
  }

  /**
   * Record that a fact was seen in this conversation:
   *   - Inserts a row into fact_occurrences
   *   - Increments occurrence_count and updates last_seen_at on the fact
   *
   * Both writes happen in a single transaction.
   */
  updateFactOccurrence(
    factId: string,
    conversationId: string,
    contextSnippet: string | null,
    sentiment: string | null,
    timestamp: number = Date.now(),
  ): void {
    const db = this.ensureInit();

    const insertOccurrence = db.prepare(`
      INSERT OR IGNORE INTO fact_occurrences
        (id, fact_id, conversation_id, timestamp, context_snippet, sentiment)
      VALUES (?, ?, ?, ?, ?, ?)
    `);

    const updateFact = db.prepare(`
      UPDATE facts
        SET occurrence_count = occurrence_count + 1,
            last_seen_at = ?
      WHERE id = ?
    `);

    const tx = db.transaction(() => {
      insertOccurrence.run(
        randomUUID(),
        factId,
        conversationId,
        timestamp,
        contextSnippet ? contextSnippet.slice(0, 500) : null,
        sentiment ?? null,
      );
      updateFact.run(timestamp, factId);
    });

    tx();
  }

  /**
   * Mark an existing fact as inactive (superseded), then insert the new fact.
   * Both writes are atomic.
   */
  supersedeFact(oldFactId: string, newFact: FactRow): void {
    const db = this.ensureInit();

    const deactivate = db.prepare(
      `UPDATE facts SET is_active = 0 WHERE id = ?`,
    );

    const insertNew = db.prepare(`
      INSERT OR IGNORE INTO facts
        (id, agent_id, category, content, summary, visibility, confidence,
         first_seen_at, last_seen_at, occurrence_count, supersedes, is_active, metadata)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    `);

    const tx = db.transaction(() => {
      deactivate.run(oldFactId);
      insertNew.run(
        newFact.id,
        newFact.agent_id,
        newFact.category,
        newFact.content,
        newFact.summary ?? null,
        newFact.visibility,
        newFact.confidence,
        newFact.first_seen_at,
        newFact.last_seen_at,
        newFact.occurrence_count,
        oldFactId, // supersedes
        1,         // is_active
        newFact.metadata ?? null,
      );
    });

    tx();
  }

  /**
   * Record an extraction attempt (success or failure) in the extraction_log.
   * Uses INSERT OR REPLACE so re-processing is idempotent.
   */
  logExtraction(conversationId: string, result: ExtractionLogResult): void {
    const db = this.ensureInit();
    db.prepare(`
      INSERT OR REPLACE INTO extraction_log
        (conversation_id, extracted_at, model_used, facts_extracted,
         facts_updated, facts_deduplicated, error)
      VALUES (?, ?, ?, ?, ?, ?, ?)
    `).run(
      conversationId,
      Date.now(),
      result.modelUsed,
      result.factsExtracted,
      result.factsUpdated,
      result.factsDeduplicated,
      result.error ?? null,
    );
  }

  /**
   * Return active facts for an agent, ordered by most recently seen.
   * Used as context for the LLM deduplication prompt.
   */
  getRelevantFacts(agentId: string, limit: number): FactRow[] {
    const db = this.ensureInit();
    return db
      .prepare(
        `SELECT * FROM facts
         WHERE agent_id = ? AND is_active = 1
         ORDER BY last_seen_at DESC, occurrence_count DESC
         LIMIT ?`,
      )
      .all(agentId, limit) as FactRow[];
  }

  /**
   * Return true if extraction_log already has an entry for this conversation.
   * Used by the migration script to skip already-processed files.
   */
  isExtracted(conversationId: string): boolean {
    const db = this.ensureInit();
    const row = db
      .prepare("SELECT 1 FROM extraction_log WHERE conversation_id = ?")
      .get(conversationId);
    return row !== undefined;
  }

  /**
   * Return conversations that have not yet been processed by the extractor.
   * Sorted oldest-first so we process in chronological order.
   */
  getUnextractedConversations(): ConversationRow[] {
    const db = this.ensureInit();
    return db
      .prepare(
        `SELECT c.*
         FROM conversations c
         LEFT JOIN extraction_log el ON el.conversation_id = c.id
         WHERE el.conversation_id IS NULL
         ORDER BY c.started_at ASC`,
      )
      .all() as ConversationRow[];
  }

  /**
   * Return active facts for an agent filtered by category.
   */
  getFactsByCategory(agentId: string, category: string): FactRow[] {
    const db = this.ensureInit();
    return db
      .prepare(
        `SELECT * FROM facts
         WHERE agent_id = ? AND category = ? AND is_active = 1
         ORDER BY last_seen_at DESC`,
      )
      .all(agentId, category) as FactRow[];
  }

  /**
   * Full-text search over fact content and summary using FTS5.
   * Returns active facts for the given agent matching the query.
   *
   * The query uses FTS5 MATCH syntax; simple word queries work directly.
   * Special characters are sanitized to avoid FTS5 parse errors.
   */
  searchFacts(agentId: string, query: string): FactRow[] {
    const db = this.ensureInit();

    // Basic FTS5 query sanitization: strip characters that break the parser
    const safeQuery = query
      .replace(/[^\w\s\-']/g, " ")
      .trim();

    if (!safeQuery) return [];

    try {
      return db
        .prepare(
          `SELECT f.*
           FROM facts f
           JOIN facts_fts ON facts_fts.rowid = f.rowid
           WHERE facts_fts MATCH ?
             AND f.agent_id = ?
             AND f.is_active = 1
           ORDER BY rank`,
        )
        .all(safeQuery, agentId) as FactRow[];
    } catch (_err) {
      // FTS5 parse errors are not fatal
      return [];
    }
  }

  // =========================================================================
  // Phase 4 — Master Knowledge Base (cross-agent shared facts)
  // =========================================================================

  /**
   * Search shared facts from OTHER agents (excluding the querying agent).
   * Only returns facts with visibility = 'shared'.
   * Used by the recall layer to augment agent-local results with
   * cross-agent knowledge.
   */
  getSharedFactsFromOtherAgents(
    excludeAgentId: string,
    limit: number,
  ): FactRow[] {
    const db = this.ensureInit();
    return db
      .prepare(
        `SELECT * FROM facts
         WHERE agent_id != ? AND visibility = 'shared' AND is_active = 1
         ORDER BY last_seen_at DESC, occurrence_count DESC
         LIMIT ?`,
      )
      .all(excludeAgentId, limit) as FactRow[];
  }

  /**
   * FTS5 search over shared facts from OTHER agents.
   * Mirrors searchFacts() but restricted to visibility = 'shared'
   * and agent_id != the querying agent.
   */
  searchSharedFacts(excludeAgentId: string, query: string): FactRow[] {
    const db = this.ensureInit();

    const safeQuery = query
      .replace(/[^\w\s\-']/g, " ")
      .trim();

    if (!safeQuery) return [];

    try {
      return db
        .prepare(
          `SELECT f.*
           FROM facts f
           JOIN facts_fts ON facts_fts.rowid = f.rowid
           WHERE facts_fts MATCH ?
             AND f.agent_id != ?
             AND f.visibility = 'shared'
             AND f.is_active = 1
           ORDER BY rank`,
        )
        .all(safeQuery, excludeAgentId) as FactRow[];
    } catch (_err) {
      return [];
    }
  }

  /**
   * Get all distinct agent IDs that have contributed facts.
   * Useful for provenance display in the recall context.
   */
  getContributingAgents(): string[] {
    const db = this.ensureInit();
    return (
      db
        .prepare(
          `SELECT DISTINCT agent_id FROM facts WHERE is_active = 1 ORDER BY agent_id`,
        )
        .all() as { agent_id: string }[]
    ).map((r) => r.agent_id);
  }

  /**
   * Get shared facts for the master KB view — all agents' shared facts,
   * deduplicated by taking the most recently updated version when
   * multiple agents have similar facts.
   */
  getMasterKBFacts(limit: number): FactRow[] {
    const db = this.ensureInit();
    return db
      .prepare(
        `SELECT * FROM facts
         WHERE visibility = 'shared' AND is_active = 1
         ORDER BY last_seen_at DESC, occurrence_count DESC
         LIMIT ?`,
      )
      .all(limit) as FactRow[];
  }

  // =========================================================================
  // Embeddings
  // =========================================================================

  /**
   * Store an embedding vector for a fact.
   * The vector is stored as raw Float32Array bytes (compact BLOB).
   */
  setFactEmbedding(factId: string, embedding: number[]): void {
    const db = this.ensureInit();
    const buf = Buffer.from(new Float32Array(embedding).buffer);
    db.prepare("UPDATE facts SET embedding = ? WHERE id = ?").run(buf, factId);
  }

  /**
   * Batch-update embeddings for multiple facts in a single transaction.
   */
  setFactEmbeddingsBatch(
    updates: { factId: string; embedding: number[] }[],
  ): void {
    const db = this.ensureInit();
    const stmt = db.prepare("UPDATE facts SET embedding = ? WHERE id = ?");
    const tx = db.transaction(() => {
      for (const { factId, embedding } of updates) {
        const buf = Buffer.from(new Float32Array(embedding).buffer);
        stmt.run(buf, factId);
      }
    });
    tx();
  }

  /**
   * Get all active facts for an agent that have embeddings.
   * Returns facts with their embedding vectors decoded from BLOB.
   */
  getFactsWithEmbeddings(
    agentId: string,
    limit?: number,
  ): (FactRow & { embeddingVector: number[] })[] {
    const db = this.ensureInit();
    const sql = limit
      ? `SELECT * FROM facts
         WHERE agent_id = ? AND is_active = 1 AND embedding IS NOT NULL
         ORDER BY last_seen_at DESC LIMIT ?`
      : `SELECT * FROM facts
         WHERE agent_id = ? AND is_active = 1 AND embedding IS NOT NULL`;
    const rows = (limit
      ? db.prepare(sql).all(agentId, limit)
      : db.prepare(sql).all(agentId)) as FactRow[];

    return rows
      .filter((r) => r.embedding !== null)
      .map((r) => ({
        ...r,
        embeddingVector: Array.from(
          new Float32Array(
            (r.embedding as Buffer).buffer,
            (r.embedding as Buffer).byteOffset,
            (r.embedding as Buffer).byteLength / 4,
          ),
        ),
      }));
  }

  /**
   * Get shared facts from other agents that have embeddings.
   * For cross-agent semantic search.
   */
  getSharedFactsWithEmbeddings(
    excludeAgentId: string,
    limit?: number,
  ): (FactRow & { embeddingVector: number[] })[] {
    const db = this.ensureInit();
    const sql = limit
      ? `SELECT * FROM facts
         WHERE agent_id != ? AND visibility = 'shared'
           AND is_active = 1 AND embedding IS NOT NULL
         ORDER BY last_seen_at DESC LIMIT ?`
      : `SELECT * FROM facts
         WHERE agent_id != ? AND visibility = 'shared'
           AND is_active = 1 AND embedding IS NOT NULL`;
    const rows = (limit
      ? db.prepare(sql).all(excludeAgentId, limit)
      : db.prepare(sql).all(excludeAgentId)) as FactRow[];

    return rows
      .filter((r) => r.embedding !== null)
      .map((r) => ({
        ...r,
        embeddingVector: Array.from(
          new Float32Array(
            (r.embedding as Buffer).buffer,
            (r.embedding as Buffer).byteOffset,
            (r.embedding as Buffer).byteLength / 4,
          ),
        ),
      }));
  }

  /**
   * Count facts that are missing embeddings (for backfill progress).
   */
  countFactsMissingEmbeddings(agentId?: string): {
    total: number;
    withEmbedding: number;
    withoutEmbedding: number;
  } {
    const db = this.ensureInit();
    const where = agentId
      ? "WHERE is_active = 1 AND agent_id = ?"
      : "WHERE is_active = 1";
    const args = agentId ? [agentId] : [];

    const total = (
      db.prepare(`SELECT COUNT(*) as cnt FROM facts ${where}`).get(...args) as {
        cnt: number;
      }
    ).cnt;

    const withEmb = (
      db
        .prepare(
          `SELECT COUNT(*) as cnt FROM facts ${where} AND embedding IS NOT NULL`,
        )
        .get(...args) as { cnt: number }
    ).cnt;

    return {
      total,
      withEmbedding: withEmb,
      withoutEmbedding: total - withEmb,
    };
  }

  /**
   * Get active facts that are missing embeddings (for backfill).
   */
  getFactsMissingEmbeddings(limit: number): FactRow[] {
    const db = this.ensureInit();
    return db
      .prepare(
        `SELECT * FROM facts
         WHERE is_active = 1 AND embedding IS NULL
         ORDER BY last_seen_at DESC
         LIMIT ?`,
      )
      .all(limit) as FactRow[];
  }

  // =========================================================================
  // Lifecycle
  // =========================================================================

  close(): void {
    this.db?.close();
    this.db = null;
  }
}
```

### src/storage/embeddings.ts

```typescript
/**
 * Embedding Engine
 *
 * Generates vector embeddings for facts using BGE-M3 (or any GGUF model)
 * via node-llama-cpp. Runs locally on GPU (or CPU fallback).
 *
 * Architecture:
 *   - Lazy-loads the model on first embed request (not at plugin startup)
 *   - Keeps the model + context alive for the plugin lifetime
 *   - Provides batch embedding for migration / backfill
 *   - Cosine similarity search over fact embeddings stored in SQLite
 *
 * The model is resolved from:
 *   1. Plugin config `embeddingModel` (path or hf: URI)
 *   2. Falls back to ~/.node-llama-cpp/models/bge-m3-Q8_0.gguf
 *
 * node-llama-cpp is loaded via createRequire from the OpenClaw gateway's
 * node_modules — it is NOT a direct dependency of this plugin.
 */

import { existsSync } from "node:fs";
import { join } from "node:path";
import { homedir } from "node:os";
import type { PluginLogger } from "../types.js";

/** Minimal interface for node-llama-cpp's embedding context */
interface EmbeddingResult {
  vector: number[];
}

// ---------------------------------------------------------------------------
// Model path resolution
// ---------------------------------------------------------------------------

const DEFAULT_MODEL_PATHS = [
  join(homedir(), ".node-llama-cpp", "models", "bge-m3-Q8_0.gguf"),
  join(homedir(), ".node-llama-cpp", "models", "bge-m3-Q4_K_M.gguf"),
];

function resolveModelPath(configPath?: string): string | null {
  // If config specifies an absolute path, use it directly
  if (configPath && !configPath.startsWith("hf:") && existsSync(configPath)) {
    return configPath;
  }

  // Check default locations
  for (const p of DEFAULT_MODEL_PATHS) {
    if (existsSync(p)) return p;
  }

  return null;
}

// ---------------------------------------------------------------------------
// node-llama-cpp loader
// ---------------------------------------------------------------------------

/**
 * Dynamically load node-llama-cpp from the gateway's node_modules.
 * This plugin does NOT bundle node-llama-cpp — it reuses the gateway's copy.
 */
/**
 * Dynamically import node-llama-cpp.
 * The module uses ESM with top-level await, so it MUST be loaded via
 * dynamic import() — createRequire() will not work.
 */
async function loadNodeLlamaCpp(): Promise<any> {
  // Known paths where node-llama-cpp lives
  const candidates = [
    join(
      homedir(),
      ".npm-global",
      "lib",
      "node_modules",
      "openclaw",
      "node_modules",
      "node-llama-cpp",
      "dist",
      "index.js",
    ),
  ];

  for (const candidate of candidates) {
    if (!existsSync(candidate)) continue;
    try {
      // Convert to file:// URL for import()
      const fileUrl = `file://${candidate}`;
      const mod = await import(fileUrl);
      return mod;
    } catch (err) {
      // Try next candidate
      continue;
    }
  }

  // Fallback: try bare specifier (works inside the gateway process where
  // node-llama-cpp is installed as part of openclaw).
  try {
    // @ts-expect-error — runtime-only fallback; module lives in gateway's node_modules
    return await import("node-llama-cpp");
  } catch (_) {
    // Fall through
  }

  throw new Error(
    "memento: could not load node-llama-cpp. " +
      "Ensure OpenClaw is installed globally.",
  );
}

// ---------------------------------------------------------------------------
// EmbeddingEngine
// ---------------------------------------------------------------------------

export class EmbeddingEngine {
  private llama: any = null;
  private model: any = null;
  private ctx: any = null;
  private dimensions: number = 0;
  private ready = false;
  private initializing: Promise<void> | null = null;
  private disposed = false;

  constructor(
    private readonly modelConfigPath: string | undefined,
    private readonly logger: PluginLogger,
  ) {}

  // ---- Public API ---------------------------------------------------------

  /**
   * Returns the embedding dimension count (available after first embed call).
   */
  get embeddingDimensions(): number {
    return this.dimensions;
  }

  /**
   * Returns true if the engine has been initialized and is ready.
   */
  get isReady(): boolean {
    return this.ready;
  }

  /**
   * Generate an embedding vector for a single text.
   * Lazy-initializes the model on first call.
   */
  async embed(text: string): Promise<number[] | null> {
    if (this.disposed) return null;

    try {
      await this.ensureInit();
      if (!this.ctx) return null;

      const result: EmbeddingResult = await this.ctx.getEmbeddingFor(text);
      return result.vector;
    } catch (err) {
      this.logger.warn(`memento: embedding failed: ${String(err)}`);
      return null;
    }
  }

  /**
   * Generate embeddings for multiple texts.
   * Processes sequentially to avoid memory spikes.
   */
  async embedBatch(
    texts: string[],
    onProgress?: (done: number, total: number) => void,
  ): Promise<(number[] | null)[]> {
    if (this.disposed) return texts.map(() => null);

    try {
      await this.ensureInit();
      if (!this.ctx) return texts.map(() => null);
    } catch (_) {
      return texts.map(() => null);
    }

    const results: (number[] | null)[] = [];
    for (let i = 0; i < texts.length; i++) {
      try {
        const result: EmbeddingResult = await this.ctx.getEmbeddingFor(texts[i]);
        results.push(result.vector);
      } catch (err) {
        this.logger.warn(
          `memento: batch embed [${i}/${texts.length}] failed: ${String(err)}`,
        );
        results.push(null);
      }
      onProgress?.(i + 1, texts.length);
    }
    return results;
  }

  /**
   * Compute cosine similarity between two vectors.
   */
  static cosineSimilarity(a: number[], b: number[]): number {
    if (a.length !== b.length || a.length === 0) return 0;
    let dot = 0,
      normA = 0,
      normB = 0;
    for (let i = 0; i < a.length; i++) {
      dot += a[i] * b[i];
      normA += a[i] * a[i];
      normB += b[i] * b[i];
    }
    const denom = Math.sqrt(normA) * Math.sqrt(normB);
    return denom === 0 ? 0 : dot / denom;
  }

  /**
   * Clean up: dispose context, model, and llama instance.
   */
  async dispose(): Promise<void> {
    this.disposed = true;
    try {
      if (this.ctx) {
        await this.ctx.dispose?.();
        this.ctx = null;
      }
      if (this.model) {
        await this.model.dispose?.();
        this.model = null;
      }
    } catch (err) {
      this.logger.warn(`memento: embedding dispose error: ${String(err)}`);
    }
    this.ready = false;
  }

  // ---- Initialization -----------------------------------------------------

  private async ensureInit(): Promise<void> {
    if (this.ready) return;
    if (this.initializing) return this.initializing;

    this.initializing = this.init();
    try {
      await this.initializing;
    } finally {
      this.initializing = null;
    }
  }

  private async init(): Promise<void> {
    const modelPath = resolveModelPath(this.modelConfigPath);
    if (!modelPath) {
      this.logger.warn(
        "memento: no embedding model found. " +
          "Download BGE-M3: curl -L -o ~/.node-llama-cpp/models/bge-m3-Q8_0.gguf " +
          '"https://huggingface.co/gpustack/bge-m3-GGUF/resolve/main/bge-m3-Q8_0.gguf"',
      );
      return;
    }

    this.logger.info(`memento: loading embedding model from ${modelPath}`);
    const startMs = Date.now();

    try {
      const llamaModule = await loadNodeLlamaCpp();
      const getLlama =
        llamaModule.getLlama ?? llamaModule.default?.getLlama;

      if (!getLlama) {
        throw new Error("getLlama not found in node-llama-cpp module");
      }

      // Try GPU first, fall back to CPU if CUDA driver mismatch
      try {
        this.llama = await getLlama();
      } catch (gpuErr) {
        this.logger.info(
          `memento: GPU init failed (${String(gpuErr).slice(0, 80)}), falling back to CPU`,
        );
        this.llama = await getLlama({ gpu: false });
      }

      this.model = await this.llama.loadModel({
        modelPath,
      });

      this.dimensions = this.model.embeddingSize ?? 0;

      this.ctx = await this.model.createEmbeddingContext();

      this.ready = true;
      const elapsedMs = Date.now() - startMs;
      this.logger.info(
        `memento: embedding model loaded in ${elapsedMs}ms ` +
          `(dims: ${this.dimensions}, model: ${modelPath.split("/").pop()})`,
      );
    } catch (err) {
      this.logger.warn(
        `memento: failed to load embedding model: ${String(err)}. ` +
          "Semantic search will be unavailable; FTS5 keyword search still works.",
      );
      // Don't throw — graceful degradation
    }
  }
}
```

### src/storage/schema.ts

```typescript
export const SCHEMA_VERSION = 3;

// ---------------------------------------------------------------------------
// Table definitions — Phase 1
// ---------------------------------------------------------------------------

export const CREATE_SCHEMA_META_TABLE = `
CREATE TABLE IF NOT EXISTS schema_meta (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
`;

/** Raw conversation segments (one row per flushed buffer) */
export const CREATE_CONVERSATIONS_TABLE = `
CREATE TABLE IF NOT EXISTS conversations (
  id          TEXT    PRIMARY KEY,
  agent_id    TEXT    NOT NULL,
  session_key TEXT    NOT NULL,
  channel     TEXT,
  started_at  INTEGER NOT NULL,
  ended_at    INTEGER NOT NULL,
  turn_count  INTEGER NOT NULL,
  raw_text    TEXT    NOT NULL,
  metadata    TEXT
);
`;

/** Individual messages within a conversation segment */
export const CREATE_MESSAGES_TABLE = `
CREATE TABLE IF NOT EXISTS messages (
  id              TEXT    PRIMARY KEY,
  conversation_id TEXT    NOT NULL REFERENCES conversations(id),
  role            TEXT    NOT NULL,
  content         TEXT    NOT NULL,
  timestamp       INTEGER NOT NULL,
  message_id      TEXT,
  metadata        TEXT
);
`;

export const CREATE_CONVERSATIONS_IDX = `
CREATE INDEX IF NOT EXISTS idx_conversations_session_key
  ON conversations(session_key);
`;

export const CREATE_MESSAGES_IDX = `
CREATE INDEX IF NOT EXISTS idx_messages_conversation_id
  ON messages(conversation_id);
`;

// ---------------------------------------------------------------------------
// Table definitions — Phase 2: Knowledge Base
// ---------------------------------------------------------------------------

/** Extracted facts — the structured knowledge base */
export const CREATE_FACTS_TABLE = `
CREATE TABLE IF NOT EXISTS facts (
  id              TEXT    PRIMARY KEY,
  agent_id        TEXT    NOT NULL,
  category        TEXT    NOT NULL,
  content         TEXT    NOT NULL,
  summary         TEXT,
  visibility      TEXT    NOT NULL DEFAULT 'shared',
  confidence      REAL    DEFAULT 1.0,
  first_seen_at   INTEGER NOT NULL,
  last_seen_at    INTEGER NOT NULL,
  occurrence_count INTEGER DEFAULT 0,
  supersedes      TEXT,
  is_active       INTEGER DEFAULT 1,
  metadata        TEXT
);
`;

/** Fact occurrences — temporal tracking for each mention */
export const CREATE_FACT_OCCURRENCES_TABLE = `
CREATE TABLE IF NOT EXISTS fact_occurrences (
  id              TEXT    PRIMARY KEY,
  fact_id         TEXT    NOT NULL REFERENCES facts(id),
  conversation_id TEXT    NOT NULL REFERENCES conversations(id),
  timestamp       INTEGER NOT NULL,
  context_snippet TEXT,
  sentiment       TEXT
);
`;

/** Extraction log — tracks which conversations have been processed */
export const CREATE_EXTRACTION_LOG_TABLE = `
CREATE TABLE IF NOT EXISTS extraction_log (
  conversation_id   TEXT    PRIMARY KEY REFERENCES conversations(id),
  extracted_at      INTEGER NOT NULL,
  model_used        TEXT    NOT NULL,
  facts_extracted   INTEGER DEFAULT 0,
  facts_updated     INTEGER DEFAULT 0,
  facts_deduplicated INTEGER DEFAULT 0,
  error             TEXT
);
`;

// Phase 2 indexes
export const CREATE_FACTS_AGENT_IDX = `
CREATE INDEX IF NOT EXISTS idx_facts_agent_id ON facts(agent_id);
`;
export const CREATE_FACTS_CATEGORY_IDX = `
CREATE INDEX IF NOT EXISTS idx_facts_category ON facts(category);
`;
export const CREATE_FACTS_VISIBILITY_IDX = `
CREATE INDEX IF NOT EXISTS idx_facts_visibility ON facts(visibility);
`;
export const CREATE_FACTS_ACTIVE_IDX = `
CREATE INDEX IF NOT EXISTS idx_facts_is_active ON facts(is_active);
`;
export const CREATE_FACT_OCCURRENCES_FACT_IDX = `
CREATE INDEX IF NOT EXISTS idx_fact_occurrences_fact_id ON fact_occurrences(fact_id);
`;

// FTS5 virtual table for full-text search over fact content + summary.
// Uses external content table (content=facts) so the text is NOT duplicated —
// the FTS index only stores the inverted index. Triggers below keep it in sync.
export const CREATE_FACTS_FTS_TABLE = `
CREATE VIRTUAL TABLE IF NOT EXISTS facts_fts USING fts5(
  content,
  summary,
  content=facts,
  content_rowid=rowid
);
`;

// Keep facts_fts in sync with the facts table
export const CREATE_FACTS_FTS_INSERT_TRIGGER = `
CREATE TRIGGER IF NOT EXISTS facts_fts_ai AFTER INSERT ON facts BEGIN
  INSERT INTO facts_fts(rowid, content, summary)
    VALUES (new.rowid, new.content, COALESCE(new.summary, ''));
END;
`;

export const CREATE_FACTS_FTS_DELETE_TRIGGER = `
CREATE TRIGGER IF NOT EXISTS facts_fts_ad AFTER DELETE ON facts BEGIN
  INSERT INTO facts_fts(facts_fts, rowid, content, summary)
    VALUES ('delete', old.rowid, old.content, COALESCE(old.summary, ''));
END;
`;

export const CREATE_FACTS_FTS_UPDATE_TRIGGER = `
CREATE TRIGGER IF NOT EXISTS facts_fts_au AFTER UPDATE ON facts BEGIN
  INSERT INTO facts_fts(facts_fts, rowid, content, summary)
    VALUES ('delete', old.rowid, old.content, COALESCE(old.summary, ''));
  INSERT INTO facts_fts(rowid, content, summary)
    VALUES (new.rowid, new.content, COALESCE(new.summary, ''));
END;
`;

// ---------------------------------------------------------------------------
// Schema migration v2 → v3: Add embedding column to facts
// ---------------------------------------------------------------------------

/**
 * Add embedding BLOB column to facts table.
 * Stores Float32Array as raw bytes for compact storage.
 * ALTER TABLE IF NOT EXISTS not supported in SQLite — handled in migration code.
 */
export const MIGRATE_V2_TO_V3 = `
ALTER TABLE facts ADD COLUMN embedding BLOB;
`;

export const CREATE_FACTS_EMBEDDING_IDX = `
CREATE INDEX IF NOT EXISTS idx_facts_has_embedding
  ON facts(agent_id, is_active) WHERE embedding IS NOT NULL;
`;

// ---------------------------------------------------------------------------
// All DDL statements to run on first boot (idempotent)
// ---------------------------------------------------------------------------

/** All DDL statements to run on first boot (idempotent) */
export const ALL_DDL = [
  // Phase 1
  CREATE_SCHEMA_META_TABLE,
  CREATE_CONVERSATIONS_TABLE,
  CREATE_MESSAGES_TABLE,
  CREATE_CONVERSATIONS_IDX,
  CREATE_MESSAGES_IDX,
  // Phase 2
  CREATE_FACTS_TABLE,
  CREATE_FACT_OCCURRENCES_TABLE,
  CREATE_EXTRACTION_LOG_TABLE,
  CREATE_FACTS_AGENT_IDX,
  CREATE_FACTS_CATEGORY_IDX,
  CREATE_FACTS_VISIBILITY_IDX,
  CREATE_FACTS_ACTIVE_IDX,
  CREATE_FACT_OCCURRENCES_FACT_IDX,
  CREATE_FACTS_FTS_TABLE,
  CREATE_FACTS_FTS_INSERT_TRIGGER,
  CREATE_FACTS_FTS_DELETE_TRIGGER,
  CREATE_FACTS_FTS_UPDATE_TRIGGER,
];

// ---------------------------------------------------------------------------
// Row types — Phase 1
// ---------------------------------------------------------------------------

export type ConversationRow = {
  id: string;
  agent_id: string;
  session_key: string;
  channel: string | null;
  started_at: number;
  ended_at: number;
  turn_count: number;
  raw_text: string;
  metadata: string | null;
};

export type MessageRow = {
  id: string;
  conversation_id: string;
  role: string;
  content: string;
  timestamp: number;
  message_id: string | null;
  metadata: string | null;
};

// ---------------------------------------------------------------------------
// Row types — Phase 2
// ---------------------------------------------------------------------------

export type FactRow = {
  id: string;
  agent_id: string;
  category: string;
  content: string;
  summary: string | null;
  visibility: string;
  confidence: number;
  first_seen_at: number;
  last_seen_at: number;
  occurrence_count: number;
  supersedes: string | null;
  is_active: number; // 1 = active, 0 = superseded
  metadata: string | null;
  embedding: Buffer | null; // Float32Array stored as raw bytes
};

export type FactOccurrenceRow = {
  id: string;
  fact_id: string;
  conversation_id: string;
  timestamp: number;
  context_snippet: string | null;
  sentiment: string | null;
};

export type ExtractionLogRow = {
  conversation_id: string;
  extracted_at: number;
  model_used: string;
  facts_extracted: number;
  facts_updated: number;
  facts_deduplicated: number;
  error: string | null;
};
```

### src/types.ts

```typescript
/**
 * Shared types used across Memento plugin modules.
 */

/**
 * Minimal logger interface compatible with OpenClaw's plugin API logger.
 * Defined once here to avoid duplication across the codebase.
 */
export type PluginLogger = {
  info: (...args: any[]) => void;
  warn: (...args: any[]) => void;
  debug?: (...args: any[]) => void;
};
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ES2022",
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "strict": true,
    "noEmit": true,
    "skipLibCheck": true
  },
  "include": ["src/**/*.ts"]
}
```

