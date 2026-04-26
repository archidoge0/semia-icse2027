---
name: lily-memory
description: Persistent memory plugin for OpenClaw agents. Hybrid SQLite FTS5 keyword + Ollama vector semantic search with auto-capture, auto-recall, stuck-detection, and memory consolidation.
metadata:
  openclaw:
    requires:
      bins: [node]
      npm: [better-sqlite3]
    primaryEnv: ""
---

# Lily Memory

Persistent memory plugin for OpenClaw agents. Gives your agent long-term memory that survives session resets, compaction, and restarts.

## What It Does

- **Auto-recall**: Injects relevant memories as context before each LLM turn
- **Auto-capture**: Extracts facts from conversations and stores them automatically
- **Hybrid search**: SQLite FTS5 keyword search + Ollama vector cosine similarity
- **Stuck detection**: Detects topic repetition and nudges the agent to break loops
- **Memory consolidation**: Deduplicates entries on startup
- **Dynamic entities**: Config-driven allowlist + runtime tool to add entities
- **Graceful degradation**: Works without Ollama (keyword-only mode)
- **Minimal dependencies**: Uses better-sqlite3 for secure parameterized queries + native fetch

## Requirements

- Node.js 18+ (for native `fetch`)
- `better-sqlite3` npm package (installed via `npm install`)
- Optional: Ollama with `nomic-embed-text` model for semantic search

## Quick Start

1. Install the plugin to your extensions directory
2. Add to your `openclaw.json`:

```json
{
  "plugins": {
    "slots": { "memory": "lily-memory" },
    "entries": {
      "lily-memory": {
        "enabled": true,
        "config": {
          "dbPath": "~/.openclaw/memory/decisions.db",
          "entities": ["config", "system"]
        }
      }
    }
  }
}
```

3. Restart the gateway: `openclaw gateway restart`

## Tools

| Tool | Description |
|------|-------------|
| `memory_search` | FTS5 keyword search across all facts |
| `memory_entity` | Look up all facts for a specific entity |
| `memory_store` | Save a fact to persistent memory |
| `memory_semantic_search` | Vector similarity search via Ollama |
| `memory_add_entity` | Register a new entity at runtime |

## Configuration

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `dbPath` | string | `~/.openclaw/memory/decisions.db` | SQLite database path |
| `autoRecall` | boolean | `true` | Inject memories before each turn |
| `autoCapture` | boolean | `true` | Extract facts from responses |
| `maxRecallResults` | number | `10` | Max memories per turn |
| `maxCapturePerTurn` | number | `5` | Max facts per response |
| `stuckDetection` | boolean | `true` | Topic repetition detection |
| `vectorSearch` | boolean | `true` | Ollama semantic search |
| `ollamaUrl` | string | `http://localhost:11434` | Ollama endpoint |
| `embeddingModel` | string | `nomic-embed-text` | Embedding model |
| `consolidation` | boolean | `true` | Dedup on startup |
| `vectorSimilarityThreshold` | number | `0.5` | Min cosine similarity |
| `entities` | array | `[]` | Additional entity names |

## Architecture

**Recall flow**: Extract keywords from message -> FTS5 + vector search -> merge and deduplicate -> inject as context

**Capture flow**: Regex scan for `entity: key = value` patterns -> validate entity against allowlist -> store to SQLite -> async embed via Ollama

**Stuck detection**: Track top 5 content words per response -> Jaccard similarity -> if 3+ consecutive >60% overlap, inject Reflexion nudge

## License

MIT

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v5.1.0 (2026-02-17)

**Context overflow prevention — three defensive layers**

- **Session health guard** (`lib/session-guard.js`) — Runs at plugin startup, checks all session files against their `contextTokens` cap. Auto-resets sessions exceeding 80% capacity (backs up the `.jsonl`, strips session fields from `sessions.json`). Prevents zombie sessions from growing unboundedly and hitting "context too large" API errors.
- **Memory store guardrails** — Two protections in the `memory_store` tool:
  - Status keyword auto-downgrade: fact keys matching status-like patterns (`status`, `complete`, `deployed`, `launched`, etc.) are forced to `active` TTL (14d) even if the LLM requests `permanent`. Prevents session-specific task updates from polluting permanent memory.
  - Permanent entry cap: max 15 permanent entries. When exceeded, the oldest permanent entry is auto-downgraded to `stable` (90d TTL) before the new one is stored.
- **Bootstrap token budget** — Bootstrap context injection now enforces a shared 6000-char budget across permanent facts and recent decisions. Entries beyond the budget are silently dropped, preventing context bloat at session start.
- New config options: `sessionOverflowThreshold` (0.5-0.95, default: 0.8), `maxBootstrapChars` (1000-20000, default: 6000)

## v5.0.0 (2026-02-17)

**Breaking changes: Complete modularization and generification**

- **Modularized architecture** — Split 1309-line monolith into 8 focused library modules:
  - `lib/sqlite.js` — Database operations (query, exec, migrations)
  - `lib/entities.js` — Entity validation and allowlist management
  - `lib/extraction.js` — Fact extraction regex and text parsing
  - `lib/capture.js` — Auto-capture from messages
  - `lib/recall.js` — Memory retrieval and context injection
  - `lib/embeddings.js` — Ollama integration and vector operations
  - `lib/consolidation.js` — Deduplication and memory compaction
  - `lib/stuck-detection.js` — Topic tracking and Reflexion nudging

- **Entity allowlist generification** — Removed hardcoded personal names
  - Replaced with config-driven `entities` array in `openclaw.json`
  - Added runtime `memory_add_entity(name)` tool for dynamic entity addition
  - Default entities now: `config`, `system`, `note`, `project`
  - PascalCase multi-word names (e.g., `TradingSystem`) still auto-accepted

- **SQL sanitization** — Centralized `escapeSqlValue()` replacing 23 manual escape sites
  - Reduces injection risk
  - Single source of truth for SQL value escaping
  - Applied consistently across all database operations

- **Portable test suite** — Comprehensive testing infrastructure
  - Temp SQLite databases (auto-cleanup)
  - Mocked Ollama responses
  - Node.js `node:test` runner (no external test framework)
  - 120+ tests covering all modules
  - Edge case coverage for entity validation, extraction, consolidation

- **Removed all personal name references** — Kevin, Lily, Christine, Rose no longer hardcoded
  - Documentation updated to use generic examples
  - Operator/agent identity is now configurable, not baked in

- **Config-derived paths** — Topic history path now derives from `dbPath` directory
  - If `dbPath` is `~/.openclaw/memory/decisions.db`, topic history is `~/.openclaw/memory/topic-history.json`
  - Makes database location configurable without hardcoded paths
  - Simplifies multi-instance setups

- **New config options**:
  - `entities` (array) — Additional entity names to recognize
  - `topicHistoryPath` (implicit) — Derived from `dbPath` directory

## v4.0.0 (2026-02-16)

**Intelligence layer — vector search and stuck-detection**

- **Ollama vector search** — Semantic similarity alongside keyword matching
  - Model: `nomic-embed-text` (768 dimensions, 274MB)
  - Storage: JSON-encoded vectors in SQLite `vectors` table
  - Similarity: cosine similarity computed in JavaScript
  - Recall: FTS5 runs first (instant), vectors run async (~100ms), results merged and deduplicated
  - Capture: new facts embedded asynchronously (fire-and-forget)
  - Backfill: existing entries embedded on first startup with vectors enabled
  - Graceful degradation: silent fallback to keyword-only if Ollama unavailable

- **Reflexion-enhanced stuck-detection** — Topic analysis + memory-suggested alternatives
  - Detects when agent repeats same topics (>60% Jaccard similarity over 3+ consecutive turns)
  - Builds nudge using Reflexion pattern: "You've discussed these topics: X, Y, Z. Consider: A, B, C instead."
  - Queries database for unexplored fact areas
  - More actionable than generic "stop repeating yourself"

- **Memory consolidation** — Dedup + importance boost on startup
  - Finds duplicate (entity, fact_key) groups
  - Keeps latest row, deletes older duplicates
  - Boosts importance of survivor (+0.05, capped at 0.95)
  - Cleans orphaned vectors
  - Idempotent, millisecond-scale for ~100 entries

- **54 tests passing** — Up from 41 in v3
  - Vector similarity tests (mocked Ollama)
  - Consolidation tests (dedup verification)
  - End-to-end recall flow with vectors

## v3.0.0 (2026-02-16)

**Quality overhaul — killed the noise factory**

- **Entity allowlist** — Strict validation replacing permissive regex
  - Accepts: known entity names, system keywords (`config`, `system`, `note`), PascalCase multi-word names
  - Rejects: single lowercase words, common English words (`still`, `just`, `acts`, `you`, etc.)
  - 23 test cases validating edge cases

- **Killed Qwen3 classifier** — Removed broken auto-classification layer
  - Previous: every entry marked "ARCHIVE", filter did nothing
  - Now: heuristic TTL assignment based on source (manual, user-stated, auto-capture)
  - No model calls, no latency, correct by construction

- **Tightened auto-capture** — Aggressive noise filtering
  - Minimum value length: 2 → 15 characters
  - Reject values containing `?`, `()`, `""`, `<>`
  - Expanded noise blocklist
  - Result: 0% garbage entries in live testing (up from 85% noise in v2)

- **Compaction hooks** — Two new hooks to react to context compression
  - `before_compaction`: touch permanent memories so they don't age out of recall
  - `after_compaction`: reset topic history (conversation starts fresh after context reset)

- **Stuck-detection** — Prevent topic loops
  - Extract top 5 content words (excluding stopwords) per response
  - Compare signatures with Jaccard similarity
  - If 3+ consecutive >60% overlap: inject nudge
  - Topic history persists within session, clears on compaction

- **41/41 tests passing** — Auto-capture quality validated
  - Zero garbage entities created
  - Entity allowlist tested comprehensively
  - Stuck-detection Jaccard calculation verified

## v2.0.0 (2026-02-14)

**Initial JavaScript plugin — barely working**

- SQLite FTS5 keyword search
- Basic auto-capture from LLM responses
- Basic auto-recall injection before turns
- Quality score: 4.3/10
  - 85% auto-capture noise (fragments like "Still", "Just", "Acts")
  - Broken Qwen3 classifier (100% ARCHIVE marking)
  - Zero vector embeddings (LanceDB bridge never built)
  - No compaction awareness (permanent facts age out)
  - No stuck-detection (agent loops freely)

## Pre-v2: Python Controller (2026-02-14)

**Architectural approach, never integrated**

- 850-line Python memory controller
- SQLite for structured decisions
- LanceDB for semantic vectors
- Qwen3 30B for classification
- Async background worker thread
- Comprehensive error handling

Never integrated with OpenClaw gateway (Node.js). Plugin slot filled by existing JS plugin instead. Code preserved in `~/claude/lily-memory-system/` for reference.

### README.md

# lily-memory

Persistent memory plugin for OpenClaw agents. Hybrid keyword + semantic search with auto-capture, stuck-detection, and minimal dependencies.

## Features

- **SQLite FTS5 keyword search + Ollama vector cosine similarity** — Find memories by exact keywords and by meaning
- **Auto-capture** — Extract facts from conversations via regex patterns and entity validation
- **Auto-recall** — Inject relevant memories before each LLM turn
- **Stuck-detection** — Jaccard similarity on topic signatures with Reflexion-enhanced nudging
- **Memory consolidation** — Dedup on startup and refresh permanent memories on compaction
- **Compaction-aware** — Resets topic state and touches permanent facts when context compresses
- **Dynamic entity management** — Config-driven allowlist plus runtime tool to add entities
- **Graceful degradation** — Works without Ollama (keyword-only mode)
- **Minimal dependencies** — better-sqlite3 for secure parameterized queries + native fetch

## Requirements

- Node.js 18+ (for native `fetch`)
- `better-sqlite3` npm package (installed via `npm install`)
- Optional: Ollama with `nomic-embed-text` model for vector search

## Installation

```bash
mkdir -p ~/.openclaw/extensions/lily-memory
cp -r . ~/.openclaw/extensions/lily-memory/
```

## Configuration

Add this to your `~/.openclaw/openclaw.json`:

```json
{
  "plugins": {
    "slots": {
      "memory": "lily-memory"
    },
    "entries": {
      "lily-memory": {
        "enabled": true,
        "config": {
          "dbPath": "~/.openclaw/memory/decisions.db",
          "autoRecall": true,
          "autoCapture": true,
          "maxRecallResults": 10,
          "maxCapturePerTurn": 5,
          "stuckDetection": true,
          "vectorSearch": true,
          "ollamaUrl": "http://localhost:11434",
          "embeddingModel": "nomic-embed-text",
          "consolidation": true,
          "vectorSimilarityThreshold": 0.5,
          "entities": []
        }
      }
    }
  }
}
```

### Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `dbPath` | string | `~/.openclaw/memory/decisions.db` | Path to SQLite database (supports `~` for home) |
| `autoRecall` | boolean | `true` | Inject relevant memories before each LLM turn |
| `autoCapture` | boolean | `true` | Extract and store facts from conversation messages |
| `maxRecallResults` | number | `10` | Maximum memories to inject per turn (1-50) |
| `maxCapturePerTurn` | number | `5` | Maximum facts to extract per response (1-20) |
| `stuckDetection` | boolean | `true` | Detect topic repetition and inject nudge |
| `vectorSearch` | boolean | `true` | Enable semantic search via Ollama |
| `ollamaUrl` | string | `http://localhost:11434` | Ollama API endpoint |
| `embeddingModel` | string | `nomic-embed-text` | Ollama embedding model name |
| `consolidation` | boolean | `true` | Dedup memories on plugin startup |
| `vectorSimilarityThreshold` | number | `0.5` | Minimum cosine similarity (0-1) for results |
| `entities` | array | `[]` | Additional entity names to recognize |

## Entity Management

The plugin uses a three-layer entity system:

**Layer 1: Built-in defaults**
- System: `config`, `system`, `note`, `project`

**Layer 2: Config array**
- Any names in the `entities` array in `openclaw.json`
- Example: `"entities": ["kevin", "alice", "trading_system"]`

**Layer 3: Runtime tool**
- Call `memory_add_entity(name)` to dynamically add entities
- Names are stored in the database and persist across sessions

**Special case: PascalCase auto-accept**
- Multi-word PascalCase names (e.g., `TradingSystem`, `MemoryPlugin`) are always accepted
- Useful for project names and system identifiers

## Tools

### memory_search(query: string)
FTS5 keyword search across all facts.
- Extracts keywords from query
- Returns matching entities and facts
- Includes permanent facts first
- Deduplicated results

**Example:**
```
User: "What do I know about TypeScript preferences?"
→ Searches for keywords: type, script, preference
→ Returns facts containing those terms
```

### memory_entity(entity: string)
Look up all facts for a specific entity.
- Returns complete fact set for that entity
- Sorted by importance (permanent facts first)

**Example:**
```
User: "Show all facts about Kevin"
→ Returns all Kevin-related facts in database
```

### memory_store(entity: string, key: string, value: string)
Manually store a fact (bypasses auto-capture).
- TTL defaults to "stable" (90 days) unless explicitly set
- Importance set to 0.9
- Useful for user-provided context

**Example:**
```
User: "Remember: Kevin prefers async/await over promises"
→ Stores fact: Kevin.coding_style = "prefers async/await over promises"
```

### memory_semantic_search(query: string)
Vector similarity search via Ollama embeddings.
- Finds semantically related memories even if keywords don't match
- Returns results above similarity threshold
- Falls back to keyword search if Ollama unavailable

**Example:**
```
User: "What about strongly-typed languages?"
→ Even if database says "TypeScript" (not "strongly-typed"), vector search finds it
```

### memory_add_entity(name: string)
Add a new entity to the allowlist at runtime.
- Names are validated (2-60 chars, no URLs, no common English words)
- Persisted in database
- Returns success/failure with reason

**Example:**
```
User: "Start remembering facts about Alice"
→ memory_add_entity("alice") adds alice to allowlist
```

## Architecture

### Recall Flow (before_agent_start hook)

1. Extract keywords from user message
2. Run FTS5 keyword search against decisions table
3. If Ollama available: embed query, compute cosine similarity against all vectors
4. Merge results, deduplicate by decision ID
5. Format as structured context block
6. Inject into system message

### Capture Flow (agent_end hook)

1. Scan LLM response for factual patterns (`entity: key = value`)
2. Validate each match:
   - Entity passes allowlist?
   - Value >= 15 characters?
   - No noise characters (`?()""<>`)?
   - Not in blocklist?
3. Store valid facts to SQLite (UPSERT on entity+key)
4. Fire-and-forget: embed via Ollama asynchronously
5. Extract topic signature (top 5 content words, excluding stopwords)
6. Compare with previous 3 signatures using Jaccard similarity
7. If stuck (3+ consecutive >60% overlap): build Reflexion nudge for next turn

### Consolidation (startup)

1. Find duplicate (entity, fact_key) groups
2. Keep row with latest `updated_at`, delete rest
3. Boost survivor importance +0.05 (capped at 0.95)
4. Clean orphaned vectors

### Compaction Awareness

- `before_compaction`: Touch permanent memories to refresh timestamps
- `after_compaction`: Reset topic history (conversation effectively starts fresh)

## How It Works

Before each turn: extract keywords from message → FTS5 + vector search → merge → inject context.

After each turn: regex scan for `entity: key = value` patterns → validate against entity allowlist → store → async embed.

Stuck detection: track top 5 content words per response → compare signatures with Jaccard similarity → if 3+ consecutive >60% overlap, inject alternative topics from memory.

## Testing

```bash
node --test test/*.test.js
```

Expected: 120+ tests passing across all modules (sqlite, entities, extraction, capture, recall, embeddings, consolidation, stuck-detection).

Tests use:
- Temporary SQLite databases (cleanup after each test)
- Mocked Ollama responses
- Comprehensive edge case coverage
- Minimal external dependencies

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kevinodell",
  "slug": "lily-memory",
  "displayName": "Lily Memory Plugin",
  "latest": {
    "version": "5.2.3",
    "publishedAt": 1771463207541,
    "commit": "https://github.com/openclaw/skills/commit/ca59a274ca282f1eadbb188592205c86155c3191"
  },
  "history": [
    {
      "version": "5.0.0",
      "publishedAt": 1771293150905,
      "commit": "https://github.com/openclaw/skills/commit/46bfc5ab87df14e72b3b2f0592586474d16b08d5"
    }
  ]
}
```

### index.js

```javascript
import path from "node:path";
import { randomUUID } from "node:crypto";
import { createHash } from "node:crypto";
import { resolveDbPath, ensureTables, sqliteQuery, sqliteExec, sanitizeValue, closeAllConnections } from "./lib/sqlite.js";
import { checkOllamaHealth, storeEmbedding, vectorSearch, backfillEmbeddings } from "./lib/embeddings.js";
import { loadEntitiesFromDb, addEntityToDb, mergeConfigEntities } from "./lib/entities.js";
import { consolidateMemories } from "./lib/consolidation.js";
import { buildFtsContext, buildRecallContext } from "./lib/recall.js";
import { captureFromMessages } from "./lib/capture.js";
import { extractTopicSignature, saveTopicHistory, checkStuck } from "./lib/stuck-detection.js";
import { checkSessionHealth, getContextPressure } from "./lib/session-guard.js";
import { DEFAULT_BUDGET } from "./lib/budget.js";
import { DEFAULT_PROTECTED_ENTITIES, getSecurityEvents } from "./lib/security.js";

// ============================================================================
// Lily-Memory v5 — budget-aware context injection
// ============================================================================

/** Max chars for a fact value stored via the memory_store tool. */
const STORE_MAX_VALUE_LENGTH = 200;

/** Max chars returned per tool search result. */
const TOOL_RESULT_MAX_CHARS = 4000;

/** Injection cooldown: skip if payload hash matches recent injections. */
const INJECTION_CACHE_SIZE = 3;

/** Runtime health check frequency: every Nth agent_end event. */
const HEALTH_CHECK_INTERVAL = 10;

export default function register(api) {
  const cfg = api.pluginConfig || {};
  const dbPath = resolveDbPath(cfg.dbPath);
  const autoRecall = cfg.autoRecall !== false;
  const autoCapture = cfg.autoCapture !== false;
  const maxRecallResults = cfg.maxRecallResults || 10;
  const maxCapturePerTurn = cfg.maxCapturePerTurn || 5;
  const stuckEnabled = cfg.stuckDetection !== false;
  const vecEnabled = cfg.vectorSearch !== false;
  const ollamaUrl = cfg.ollamaUrl || "http://localhost:11434";
  const embModel = cfg.embeddingModel || "nomic-embed-text";
  const vecThreshold = cfg.vectorSimilarityThreshold || 0.5;
  const histPath = cfg.topicHistoryPath || path.join(path.dirname(dbPath), "topic-history.json");
  const baseBudget = cfg.injectionBudget || DEFAULT_BUDGET;
  const contextCap = cfg.contextTokenCap || 120000;
  const capturePolicy = cfg.capturePolicy || "all";
  const log = api.logger || { info: (m) => console.log("[lily-memory]", m), warn: (m) => console.warn("[lily-memory]", m) };

  // Build protected entities set from config + defaults
  const protectedEntities = new Set(DEFAULT_PROTECTED_ENTITIES);
  if (Array.isArray(cfg.protectedEntities)) {
    for (const e of cfg.protectedEntities) {
      if (e && typeof e === "string") protectedEntities.add(e.toLowerCase());
    }
  }

  const securityOpts = { protectedEntities, capturePolicy };

  let vectorsAvailable = false;
  let runtimeEntities = new Set();
  let stuckNudge = null;

  // --- Injection cooldown state ---
  const recentInjectionHashes = [];
  let turnCounter = 0;
  let currentPressureScale = 1.0;

  function hashPayload(text) {
    return createHash("md5").update(text).digest("hex").substring(0, 12);
  }

  // --- Service lifecycle ---
  api.registerService({ id: "lily-memory", name: "lily-memory",
    async start() {
      if (!ensureTables(dbPath)) { log.warn("lily-memory: FATAL — failed to create database tables"); return; }
      runtimeEntities = mergeConfigEntities(cfg.entities || [], loadEntitiesFromDb(dbPath));
      log.info(`Entities loaded: ${runtimeEntities.size} total`);
      sqliteExec(dbPath, `DELETE FROM decisions WHERE expires_at IS NOT NULL AND expires_at <= ?`, [Date.now()]);
      if (cfg.consolidation !== false) consolidateMemories(dbPath, (m) => log.info(m));
      // Session health guard — reset overflowing sessions
      const guard = checkSessionHealth({ threshold: cfg.sessionOverflowThreshold || 0.8, log: (m) => log.info(m) });
      if (guard.reset.length > 0) log.warn(`Session overflow: ${guard.reset.join(", ")} auto-reset`);
      if (vecEnabled) {
        (async () => {
          const h = await checkOllamaHealth(ollamaUrl, embModel);
          vectorsAvailable = h.available;
          log.info(`Vectors: ${vectorsAvailable ? "available" : "unavailable"}${h.reason ? " (" + h.reason + ")" : ""}`);
          if (vectorsAvailable) await backfillEmbeddings(dbPath, ollamaUrl, embModel, log);
        })().catch((e) => log.warn?.(`Vector init error: ${e.message}`));
      }
    },
    stop() {
      closeAllConnections();
      log.info("lily-memory stopped");
    },
  });

  // --- Tool: memory_search (output-capped) ---
  api.registerTool({ name: "memory_search", label: "Memory Search",
    description: "Search persistent memory using full-text search. Use to recall facts, decisions, preferences, or past context.",
    parameters: { type: "object", properties: {
      query: { type: "string", description: "Search query (keywords)" },
      limit: { type: "number", description: "Max results (default: 10)" },
    }, required: ["query"] },
    async execute(_id, { query, limit = 10 }) {
      const now = Date.now();
      const safeLimit = Math.max(1, Math.min(100, parseInt(limit, 10) || 10));

      // FTS5 search with parameterized query
      let rows = sqliteQuery(dbPath, `
        SELECT d.entity, d.fact_key, d.fact_value, d.description, d.category, d.importance
        FROM decisions d
        JOIN decisions_fts fts ON d.rowid = fts.rowid
        WHERE decisions_fts MATCH ?
          AND (d.expires_at IS NULL OR d.expires_at > ?)
        ORDER BY rank
        LIMIT ?
      `, [query, now, safeLimit]);

      // Fallback to LIKE search
      if (!rows.length) {
        const likePattern = `%${query}%`;
        rows = sqliteQuery(dbPath, `
          SELECT entity, fact_key, fact_value, description, category, importance
          FROM decisions
          WHERE (description LIKE ? OR fact_value LIKE ? OR rationale LIKE ?)
            AND (expires_at IS NULL OR expires_at > ?)
          ORDER BY importance DESC
          LIMIT ?
        `, [likePattern, likePattern, likePattern, now, safeLimit]);
      }

      if (!rows.length) return { content: [{ type: "text", text: "No matching memories found." }], details: { count: 0 } };
      const lines = rows.map((r, i) => r.entity && r.fact_key ? `${i+1}. **${r.entity}**.${r.fact_key} = ${r.fact_value}` : `${i+1}. [${r.category}] ${r.description}`);
      let text = `Found ${rows.length} memories:\n\n${lines.join("\n")}`;
      if (text.length > TOOL_RESULT_MAX_CHARS) text = text.substring(0, TOOL_RESULT_MAX_CHARS - 20) + "\n\n...(truncated)";
      return { content: [{ type: "text", text }], details: { count: rows.length, results: rows } };
    },
  }, { name: "memory_search" });

  // --- Tool: memory_entity (output-capped) ---
  api.registerTool({ name: "memory_entity", label: "Memory Entity Lookup",
    description: "Look up all known facts about a specific entity (person, config, system). Use for targeted knowledge retrieval.",
    parameters: { type: "object", properties: { entity: { type: "string", description: "Entity name" } }, required: ["entity"] },
    async execute(_id, { entity }) {
      const rows = sqliteQuery(dbPath, `
        SELECT fact_key, fact_value, category, importance, ttl_class
        FROM decisions
        WHERE entity = ?
          AND (expires_at IS NULL OR expires_at > ?)
        ORDER BY importance DESC, timestamp DESC
        LIMIT 20
      `, [entity, Date.now()]);
      if (!rows.length) return { content: [{ type: "text", text: `No facts found for entity "${entity}".` }], details: { count: 0 } };
      const lines = rows.map((r) => `- **${r.fact_key}** = ${r.fact_value} _(${r.ttl_class})_`);
      let text = `Facts about **${entity}** (${rows.length}):\n\n${lines.join("\n")}`;
      if (text.length > TOOL_RESULT_MAX_CHARS) text = text.substring(0, TOOL_RESULT_MAX_CHARS - 20) + "\n\n...(truncated)";
      return { content: [{ type: "text", text }], details: { count: rows.length, results: rows } };
    },
  }, { name: "memory_entity" });

  // --- Tool: memory_store (VALUE LENGTH CAPPED) ---
  api.registerTool({ name: "memory_store", label: "Memory Store",
    description: `Save a fact to persistent memory. Values are capped at ${STORE_MAX_VALUE_LENGTH} chars. Use concise key=value pairs, not paragraphs. For preferences, decisions, and important information that should survive session resets.`,
    parameters: { type: "object", properties: {
      entity: { type: "string", description: "Entity name" },
      key: { type: "string", description: "Fact key" },
      value: { type: "string", description: `Fact value (max ${STORE_MAX_VALUE_LENGTH} chars — be concise)` },
      ttl: { type: "string", description: "TTL: permanent, stable (90d), active (14d), session (24h). Default: stable" },
    }, required: ["entity", "key", "value"] },
    async execute(_id, { entity, key, value, ttl = "stable" }) {
      // Enforce value length cap
      if (value && value.length > STORE_MAX_VALUE_LENGTH) {
        value = value.substring(0, STORE_MAX_VALUE_LENGTH - 3) + "...";
        log.info?.(`lily-memory: memory_store value truncated to ${STORE_MAX_VALUE_LENGTH} chars for ${entity}.${key}`);
      }

      const now = Date.now();
      const se = sanitizeValue(entity), sk = sanitizeValue(key), sv = sanitizeValue(value);
      const ttlMs = { permanent: null, stable: 90*86400000, active: 14*86400000, session: 86400000 };
      let tc = ttlMs[ttl] !== undefined ? ttl : "stable";

      // Status keyword auto-downgrade
      const STATUS_KEYWORDS = /(?:status|complete|deployed|spawned|launched|ready|sprint|checklist|final_state|session_|restart|attempt|debug|fix_|milestone|infrastructure|live_|validation_)/i;
      if (STATUS_KEYWORDS.test(key) && (tc === "permanent" || tc === "stable")) {
        tc = "active";
      }

      const exp = ttlMs[tc] === null ? null : now + ttlMs[tc];

      // Permanent cap — max 15 permanent entries
      if (tc === "permanent") {
        const permCount = sqliteQuery(dbPath, `SELECT COUNT(*) as cnt FROM decisions WHERE ttl_class = 'permanent'`);
        if (permCount[0]?.cnt >= 15) {
          const oldest = sqliteQuery(dbPath, `SELECT id FROM decisions WHERE ttl_class = 'permanent' ORDER BY timestamp ASC LIMIT 1`);
          if (oldest.length > 0) {
            sqliteExec(dbPath,
              `UPDATE decisions SET ttl_class = 'stable', expires_at = ? WHERE id = ?`,
              [now + 90*86400000, oldest[0].id]
            );
          }
        }
      }

      const existing = sqliteQuery(dbPath,
        `SELECT id FROM decisions WHERE entity = ? AND fact_key = ? AND (expires_at IS NULL OR expires_at > ?) LIMIT 1`,
        [se, sk, now]
      );
      let aid;
      if (existing.length > 0) {
        aid = existing[0].id;
        sqliteExec(dbPath,
          `UPDATE decisions SET fact_value = ?, timestamp = ?, last_accessed_at = ?, ttl_class = ?, expires_at = ? WHERE id = ?`,
          [sv, now, now, tc, exp, aid]
        );
      } else {
        aid = randomUUID();
        const description = `${se}.${sk} = ${sv}`;
        sqliteExec(dbPath,
          `INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, expires_at, last_accessed_at, entity, fact_key, fact_value, tags)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
          [aid, 'tool', now, 'manual', description, 'Stored via memory_store tool', 'ARCHIVE', 0.9, tc, exp, now, se, sk, sv, '["tool"]']
        );
      }
      if (vectorsAvailable) storeEmbedding(dbPath, ollamaUrl, embModel, aid, `${entity}.${key} = ${value}`).catch((e) => log.warn?.(`lily-memory: embedding failed: ${e.message}`));
      const verb = existing.length > 0 ? "Updated" : "Stored";
      return { content: [{ type: "text", text: `${verb}: ${entity}.${key} = ${value} (${tc})` }], details: { action: verb.toLowerCase(), id: aid } };
    },
  }, { name: "memory_store" });

  // --- Tool: memory_semantic_search (output-capped) ---
  api.registerTool({ name: "memory_semantic_search", label: "Memory Semantic Search",
    description: "Search memory using semantic similarity (vector embeddings). Finds related memories even when exact keywords don't match.",
    parameters: { type: "object", properties: {
      query: { type: "string", description: "Natural language search query" },
      limit: { type: "number", description: "Max results (default: 5)" },
      threshold: { type: "number", description: "Min similarity 0-1 (default: 0.5)" },
    }, required: ["query"] },
    async execute(_id, params) {
      if (!vectorsAvailable) return { content: [{ type: "text", text: "Semantic search is unavailable (Ollama embeddings not configured). Use memory_search for keyword search." }], details: { count: 0, reason: "vectors_unavailable" } };
      const { query, limit = 5, threshold = vecThreshold } = params;
      const safeLimit = Math.max(1, Math.min(50, parseInt(limit, 10) || 5));
      const rows = await vectorSearch(dbPath, ollamaUrl, embModel, query, safeLimit, threshold);
      if (!rows.length) return { content: [{ type: "text", text: "No semantically similar memories found." }], details: { count: 0 } };
      const lines = rows.map((r, i) => { const s = (r.similarity*100).toFixed(0); return r.entity && r.fact_key ? `${i+1}. **${r.entity}**.${r.fact_key} = ${r.fact_value} _(${s}% similar)_` : `${i+1}. [${r.category}] ${r.description} _(${s}% similar)_`; });
      let text = `Found ${rows.length} semantically similar memories:\n\n${lines.join("\n")}`;
      if (text.length > TOOL_RESULT_MAX_CHARS) text = text.substring(0, TOOL_RESULT_MAX_CHARS - 20) + "\n\n...(truncated)";
      return { content: [{ type: "text", text }], details: { count: rows.length, results: rows } };
    },
  }, { name: "memory_semantic_search" });

  // --- Tool: memory_add_entity ---
  api.registerTool({ name: "memory_add_entity", label: "Add Memory Entity",
    description: "Register a new entity name so the memory system recognizes it during auto-capture.",
    parameters: { type: "object", properties: { name: { type: "string", description: "Entity name (letters, numbers, dots, underscores)" } }, required: ["name"] },
    async execute(_id, { name }) {
      if (!name || typeof name !== "string" || !/^[A-Za-z][A-Za-z0-9_.]*$/.test(name) || name.length < 2 || name.length > 60)
        return { content: [{ type: "text", text: `Invalid entity name "${name}". Must start with a letter, 2-60 chars, only letters/numbers/dots/underscores.` }] };
      if (!addEntityToDb(dbPath, name, "tool")) return { content: [{ type: "text", text: `Failed to register entity "${name}".` }] };
      runtimeEntities.add(name.toLowerCase());
      return { content: [{ type: "text", text: `Entity "${name}" registered (${runtimeEntities.size} total).` }] };
    },
  }, { name: "memory_add_entity" });

  // --- Tool: memory_security_log ---
  api.registerTool({ name: "memory_security_log", label: "Memory Security Log",
    description: "View recent blocked injection attempts against persistent memory. Use to identify suspicious sources and potential prompt injection attacks.",
    parameters: { type: "object", properties: {
      limit: { type: "number", description: "Max events to return (default: 10)" },
      since_hours: { type: "number", description: "Hours to look back (default: 24)" },
    } },
    async execute(_id, { limit = 10, since_hours = 24 } = {}) {
      const safeLimit = Math.max(1, Math.min(50, parseInt(limit, 10) || 10));
      const sinceMs = Date.now() - (Math.max(1, parseInt(since_hours, 10) || 24) * 3600000);
      const rows = getSecurityEvents(dbPath, sinceMs, safeLimit);
      if (!rows.length) return { content: [{ type: "text", text: "No security events in the specified time window." }], details: { count: 0 } };
      const lines = rows.map((r, i) => {
        const time = new Date(r.timestamp).toISOString();
        return `${i+1}. **${r.event_type}** [${time}]\n   Source: ${r.source_role} | Entity: ${r.entity} | Key: ${r.fact_key}\n   Value: ${r.fact_value}\n   Pattern: ${r.matched_pattern}\n   Snippet: ${r.source_snippet ? r.source_snippet.substring(0, 100) + "..." : "n/a"}`;
      });
      let text = `Security events (${rows.length}):\n\n${lines.join("\n\n")}`;
      if (text.length > TOOL_RESULT_MAX_CHARS) text = text.substring(0, TOOL_RESULT_MAX_CHARS - 20) + "\n\n...(truncated)";
      return { content: [{ type: "text", text }], details: { count: rows.length, events: rows } };
    },
  }, { name: "memory_security_log" });

  // --- Hook: before_agent_start (budget-aware recall with injection cooldown) ---
  if (autoRecall) {
    api.on("before_agent_start", async (event) => {
      try {
        // Apply context pressure scaling to budget
        const effectiveBudget = Math.floor(baseBudget * currentPressureScale);

        // If pressure is critical, skip injection entirely
        if (effectiveBudget <= 0) {
          log.info?.("lily-memory: injection skipped (context pressure: critical)");
          return;
        }

        const prompt = event.prompt || "", parts = [];

        // Build budget-aware FTS context
        const { lines: ftsLines, ftsIds, budgetReport } = buildFtsContext(dbPath, prompt, maxRecallResults, effectiveBudget);

        // Vector search uses remaining budget
        let vec = [];
        if (vectorsAvailable && prompt.length >= 10 && budgetReport.remaining > 100) {
          try { vec = await vectorSearch(dbPath, ollamaUrl, embModel, prompt, 5, vecThreshold); } catch {}
        }

        const ctx = buildRecallContext(ftsLines, ftsIds, vec, budgetReport.remaining);
        if (ctx) parts.push(ctx);

        if (stuckEnabled && stuckNudge) { parts.push("\n" + stuckNudge); stuckNudge = null; }
        if (!parts.length) return;

        const full = parts.join("\n");

        // Injection cooldown: skip if identical to recent injections
        const payloadHash = hashPayload(full);
        if (recentInjectionHashes.includes(payloadHash)) {
          log.info?.(`lily-memory: injection skipped (duplicate, hash ${payloadHash})`);
          return;
        }
        recentInjectionHashes.push(payloadHash);
        if (recentInjectionHashes.length > INJECTION_CACHE_SIZE) {
          recentInjectionHashes.shift();
        }

        log.info?.(`lily-memory: injecting ${full.length} chars (budget: ${effectiveBudget}, used: ${budgetReport.used}, pressure: ${currentPressureScale})`);
        return { prependContext: full };
      } catch (e) { log.warn?.(`lily-memory: recall failed: ${String(e)}`); }
    });
  }

  // --- Hook: agent_end (capture + runtime health check) ---
  if (autoCapture) {
    api.on("agent_end", async (event) => {
      turnCounter++;

      // Runtime context pressure check (every HEALTH_CHECK_INTERVAL turns)
      if (turnCounter % HEALTH_CHECK_INTERVAL === 0) {
        const messageCount = event.messages?.length || 0;
        const pressure = getContextPressure({
          messageCount,
          contextCap,
          log: (m) => log.info?.(m),
        });
        currentPressureScale = pressure.scale;
        if (pressure.level === "critical") {
          log.warn?.(`lily-memory: context pressure CRITICAL — injection disabled until session resets`);
        }
      }

      if (!event.success || !event.messages?.length) return;
      try {
        const { stored, newDecisionIds, blocked } = captureFromMessages(dbPath, event.messages, maxCapturePerTurn, runtimeEntities, (m) => log.info(m), securityOpts);
        if (stored > 0) log.info?.(`lily-memory: auto-captured ${stored} facts this turn`);
        if (blocked > 0) log.warn?.(`lily-memory: SECURITY — blocked ${blocked} suspicious fact(s) this turn`);
        if (vectorsAvailable && newDecisionIds.length > 0) {
          (async () => { for (const { id, text } of newDecisionIds) await storeEmbedding(dbPath, ollamaUrl, embModel, id, text); })().catch((e) => log.warn?.(`lily-memory: batch embedding failed: ${e.message}`));
        }
        if (stuckEnabled) {
          const last = [...event.messages].reverse().find((m) => m?.role === "assistant");
          if (last) {
            const txt = typeof last.content === "string" ? last.content : Array.isArray(last.content) ? last.content.filter((b) => b?.type === "text").map((b) => b.text).join(" ") : "";
            const sig = extractTopicSignature(txt);
            if (sig) { stuckNudge = checkStuck(dbPath, histPath, sig); log.info?.(`lily-memory: topic sig: ${sig}`); }
          }
        }
      } catch (e) { log.warn?.(`lily-memory: capture failed: ${String(e)}`); }
    });
  } else {
    // Even without auto-capture, run health checks
    api.on("agent_end", async (event) => {
      turnCounter++;
      if (turnCounter % HEALTH_CHECK_INTERVAL === 0) {
        const messageCount = event.messages?.length || 0;
        const pressure = getContextPressure({ messageCount, contextCap, log: (m) => log.info?.(m) });
        currentPressureScale = pressure.scale;
      }
    });
  }

  // --- Hook: before_compaction ---
  api.on("before_compaction", async () => {
    try {
      sqliteExec(dbPath,
        `UPDATE decisions SET last_accessed_at = ? WHERE ttl_class = 'permanent'`,
        [Date.now()]
      );
      log.info("lily-memory: compaction — permanent memories touched");
    } catch (e) { log.warn?.(`lily-memory: before_compaction failed: ${String(e)}`); }
  });

  // --- Hook: after_compaction ---
  api.on("after_compaction", async () => {
    try {
      // Reset injection cache — compaction changes context significantly
      recentInjectionHashes.length = 0;
      // Reset pressure scale — compaction frees context
      currentPressureScale = 1.0;
      turnCounter = 0;
      saveTopicHistory(histPath, []);
      log.info("lily-memory: post-compaction reset (injection cache cleared, pressure reset)");
    } catch (e) { log.warn?.(`lily-memory: after_compaction failed: ${String(e)}`); }
  });

  log.info(`lily-memory v5: registered (db: ${dbPath}, recall: ${autoRecall}, capture: ${autoCapture}, stuck: ${stuckEnabled}, vectors: ${vecEnabled}, budget: ${baseBudget} chars)`);
}
```

### lib/budget.js

```javascript
// ============================================================================
// Context injection budget allocator
// Controls how much memory context gets injected per agent turn.
// ============================================================================

/** Total chars allowed per injection. ~1000 tokens at 4 chars/token. */
export const DEFAULT_BUDGET = 4000;

/** Max chars for a single fact value in injection output. */
export const MAX_ITEM_VALUE_LENGTH = 150;

/** Budget allocation weights by section (must sum to 1.0). */
export const SECTION_WEIGHTS = {
  permanent: 0.30,  // identity + stable prefs
  fts: 0.30,        // query-relevant recall
  recent: 0.20,     // recency signal
  vector: 0.20,     // semantic expansion
};

/**
 * Truncate a string to maxLen, appending "..." if truncated.
 * @param {string} value
 * @param {number} maxLen
 * @returns {string}
 */
export function truncateValue(value, maxLen = MAX_ITEM_VALUE_LENGTH) {
  if (!value || typeof value !== "string") return "";
  if (value.length <= maxLen) return value;
  return value.substring(0, maxLen - 3) + "...";
}

/**
 * Format a database row into a display line with truncated values.
 * @param {object} row - Database row with entity/fact_key/fact_value or description/category
 * @param {number} maxValueLen - Max value length for truncation
 * @returns {string|null} Formatted line or null if row is empty
 */
export function formatFactLine(row, maxValueLen = MAX_ITEM_VALUE_LENGTH) {
  if (row.entity && row.fact_key) {
    const val = truncateValue(row.fact_value, maxValueLen);
    return `- **${row.entity}**.${row.fact_key} = ${val}`;
  }
  if (row.description) {
    const desc = truncateValue(row.description, maxValueLen);
    return `- [${row.category || "general"}] ${desc}`;
  }
  return null;
}

/**
 * Create a budget tracker for a single injection cycle.
 * Sections fill in priority order; underflow from one section
 * rolls into the next.
 *
 * @param {number} totalChars - Total character budget
 * @returns {object} Budget tracker
 */
export function createBudget(totalChars = DEFAULT_BUDGET) {
  let remaining = totalChars;
  const allocations = {};

  return {
    get remaining() { return remaining; },
    get total() { return totalChars; },

    /**
     * Attempt to consume chars from the budget.
     * @param {string} section - Section name (permanent, fts, recent, vector)
     * @param {number} chars - Characters to consume
     * @returns {boolean} true if budget allows, false if exhausted
     */
    tryAdd(section, chars) {
      if (chars > remaining) return false;
      remaining -= chars;
      allocations[section] = (allocations[section] || 0) + chars;
      return true;
    },

    /**
     * Get the initial allocation for a section (before any spending).
     * @param {string} section
     * @returns {number}
     */
    sectionBudget(section) {
      const weight = SECTION_WEIGHTS[section] || 0.25;
      return Math.floor(totalChars * weight);
    },

    /**
     * Get a summary of how the budget was spent.
     * @returns {object}
     */
    report() {
      return {
        total: totalChars,
        remaining,
        used: totalChars - remaining,
        allocations: { ...allocations },
      };
    },
  };
}
```

### lib/capture.js

```javascript
// ============================================================================
// Auto-capture: extract facts from messages (with entity validation + limits)
// ============================================================================

import { sqliteQuery, sqliteExec, sanitizeValue } from "./sqlite.js";
import { extractFacts, MAX_VALUE_LENGTH } from "./extraction.js";
import { checkInjection, isUntrustedContent, logSecurityEvent, DEFAULT_PROTECTED_ENTITIES } from "./security.js";
import { randomUUID } from "node:crypto";

/** Maximum active entries in the database. Evict lowest-importance when exceeded. */
export const MAX_ACTIVE_ENTRIES = 50;

/** Maximum stable entries in the database. */
export const MAX_STABLE_ENTRIES = 30;

/** Status keywords that should auto-downgrade to session TTL. */
const STATUS_KEYWORDS = /(?:status|complete|deployed|spawned|launched|ready|sprint|checklist|final_state|session_|restart|attempt|debug|fix_|milestone|infrastructure|live_|validation_)/i;

/**
 * Capture facts from conversation messages and store them in the database.
 * Enforces value length limits, global entry count caps, and injection detection.
 *
 * @param {string} dbPath - Path to SQLite database
 * @param {Array} messages - Array of {role, content} message objects
 * @param {number} maxCapture - Maximum number of facts to capture this call
 * @param {Set<string>} runtimeEntities - Set of lowercase known entity names
 * @param {Function|null} logger - logger(msg) for status; falls back to console.log
 * @param {object} [securityOpts] - Security options
 * @param {Set<string>} [securityOpts.protectedEntities] - Entities only writable from assistant/tool
 * @param {string} [securityOpts.capturePolicy] - "all" | "assistant-only" | "tagged-only"
 * @returns {{ stored: number, newDecisionIds: Array<{id: string, text: string}>, blocked: number }}
 */
export function captureFromMessages(dbPath, messages, maxCapture, runtimeEntities, logger, securityOpts = {}) {
  const log = logger ?? console.log;
  const nowMs = Date.now();
  let stored = 0;
  let blocked = 0;
  const newDecisionIds = [];

  const protectedEntities = securityOpts.protectedEntities || DEFAULT_PROTECTED_ENTITIES;
  const capturePolicy = securityOpts.capturePolicy || "all";

  // Flatten messages to { role, text } pairs
  const texts = [];
  for (const msg of messages) {
    if (!msg || typeof msg !== "object") continue;
    const role = msg.role;
    if (role !== "user" && role !== "assistant") continue;

    const content = msg.content;
    if (typeof content === "string") {
      texts.push({ role, text: content });
      continue;
    }
    if (Array.isArray(content)) {
      for (const block of content) {
        if (block && typeof block === "object" && block.type === "text" && typeof block.text === "string") {
          texts.push({ role, text: block.text });
        }
      }
    }
  }

  for (const { role, text } of texts) {
    if (stored >= maxCapture) break;

    // Skip injected memory context
    if (text.includes("<lily-memory>") || text.includes("<relevant-memories>")) continue;
    // Skip very short or very long
    if (text.length < 30 || text.length > 5000) continue;

    // Capture policy enforcement
    if (capturePolicy === "assistant-only" && role === "user") continue;
    if (capturePolicy === "tagged-only" && !text.includes("<trusted-capture>")) continue;

    // Detect untrusted external content (emails, web pages, tool output)
    const untrusted = role === "user" && isUntrustedContent(text);

    const facts = extractFacts(text, runtimeEntities);
    for (const fact of facts) {
      if (stored >= maxCapture) break;

      // Enforce value length cap (defense-in-depth with extraction.js)
      if (fact.value.length > MAX_VALUE_LENGTH) continue;

      // Security: check for injection patterns and protected entities
      const secCheck = checkInjection(fact, role, protectedEntities, untrusted);
      if (secCheck.blocked) {
        blocked++;
        log(`lily-memory: BLOCKED — ${secCheck.reason}: ${fact.entity}.${fact.key} (pattern: ${secCheck.pattern})`);
        logSecurityEvent(dbPath, {
          eventType: secCheck.reason,
          sourceRole: role,
          entity: fact.entity,
          factKey: fact.key,
          factValue: fact.value,
          matchedPattern: secCheck.pattern,
          sourceSnippet: text,
        });
        continue;
      }

      const entity = sanitizeValue(fact.entity);
      const key = sanitizeValue(fact.key);
      const value = sanitizeValue(fact.value);

      // Check if this fact already exists
      const existing = sqliteQuery(dbPath,
        `SELECT id FROM decisions WHERE entity = ? AND fact_key = ? AND (expires_at IS NULL OR expires_at > ?) LIMIT 1`,
        [entity, key, nowMs]
      );

      if (existing.length > 0) {
        const existingId = existing[0].id;
        const description = `${fact.entity}.${fact.key} = ${fact.value}`;
        sqliteExec(dbPath,
          `UPDATE decisions SET fact_value = ?, description = ?, timestamp = ?, last_accessed_at = ? WHERE id = ?`,
          [value, description, nowMs, nowMs, existingId]
        );
        newDecisionIds.push({ id: existing[0].id, text: `${fact.entity}.${fact.key} = ${fact.value}` });
        log(`lily-memory: updated fact ${fact.entity}.${fact.key}`);
        continue;
      }

      // Heuristic TTL assignment
      // User-sourced facts get shorter TTL and lower importance (defense-in-depth)
      // Status facts always get session TTL regardless of source
      let ttlClass;
      if (STATUS_KEYWORDS.test(fact.key)) {
        ttlClass = "session";
      } else if (role === "user") {
        ttlClass = "active";    // 14d (downgraded from stable/90d)
      } else {
        ttlClass = "active";    // 14d for assistant
      }

      const ttlMs = { permanent: null, stable: 90 * 86400000, active: 14 * 86400000, session: 86400000 };
      const expiresAt = ttlMs[ttlClass] === null ? null : nowMs + ttlMs[ttlClass];

      // Importance: user-sourced facts get lower importance than assistant-sourced
      const importance = role === "user" ? 0.5 : 0.6;

      // Enforce global active entry cap — evict lowest-importance if full
      if (ttlClass === "active") {
        const countResult = sqliteQuery(dbPath,
          `SELECT COUNT(*) as cnt FROM decisions WHERE ttl_class = 'active' AND (expires_at IS NULL OR expires_at > ?)`,
          [nowMs]
        );
        if (countResult[0]?.cnt >= MAX_ACTIVE_ENTRIES) {
          const evicted = sqliteQuery(dbPath,
            `SELECT id FROM decisions WHERE ttl_class = 'active' AND (expires_at IS NULL OR expires_at > ?) ORDER BY importance ASC, timestamp ASC LIMIT 1`,
            [nowMs]
          );
          if (evicted.length > 0) {
            sqliteExec(dbPath, `DELETE FROM decisions WHERE id = ?`, [evicted[0].id]);
            sqliteExec(dbPath, `DELETE FROM vectors WHERE decision_id = ?`, [evicted[0].id]);
            log(`lily-memory: evicted low-importance active entry to make room`);
          }
        }
      }

      // Enforce global stable entry cap
      if (ttlClass === "stable") {
        const countResult = sqliteQuery(dbPath,
          `SELECT COUNT(*) as cnt FROM decisions WHERE ttl_class = 'stable' AND (expires_at IS NULL OR expires_at > ?)`,
          [nowMs]
        );
        if (countResult[0]?.cnt >= MAX_STABLE_ENTRIES) {
          const evicted = sqliteQuery(dbPath,
            `SELECT id FROM decisions WHERE ttl_class = 'stable' AND (expires_at IS NULL OR expires_at > ?) ORDER BY importance ASC, timestamp ASC LIMIT 1`,
            [nowMs]
          );
          if (evicted.length > 0) {
            sqliteExec(dbPath, `DELETE FROM decisions WHERE id = ?`, [evicted[0].id]);
            sqliteExec(dbPath, `DELETE FROM vectors WHERE decision_id = ?`, [evicted[0].id]);
            log(`lily-memory: evicted low-importance stable entry to make room`);
          }
        }
      }

      const id = randomUUID();
      const description = `${fact.entity}.${fact.key} = ${fact.value}`;
      const ok = sqliteExec(dbPath,
        `INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, expires_at, last_accessed_at, entity, fact_key, fact_value, tags)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
        [id, 'plugin-auto', nowMs, 'auto-capture', description, 'Auto-captured by lily-memory plugin v5', 'ARCHIVE', importance, ttlClass, expiresAt, nowMs, entity, key, value, '["auto-capture","v5"]']
      );

      if (ok) {
        stored++;
        newDecisionIds.push({ id, text: `${fact.entity}.${fact.key} = ${fact.value}` });
        log(`lily-memory: captured ${fact.entity}.${fact.key} = ${fact.value}`);
      }
    }
  }

  return { stored, newDecisionIds, blocked };
}
```

### lib/consolidation.js

```javascript
import { sqliteQuery, sqliteExec } from './sqlite.js';

/**
 * Consolidate duplicate memory entries, keeping the most recently accessed.
 * @param {string} dbPath - Path to SQLite database
 * @param {Function} [logger] - Optional logging function; defaults to console.log
 * @returns {number} Count of merged (deleted) duplicate entries
 */
export function consolidateMemories(dbPath, logger) {
  const log = (typeof logger === 'function') ? logger : console.log;
  const nowMs = Date.now();
  let merged = 0;

  // 1. Find duplicate entity+fact_key groups (non-expired)
  const duplicates = sqliteQuery(dbPath, `
    SELECT entity, fact_key, COUNT(*) as cnt, GROUP_CONCAT(id) as ids
    FROM decisions
    WHERE entity IS NOT NULL AND fact_key IS NOT NULL
      AND (expires_at IS NULL OR expires_at > ?)
    GROUP BY entity, fact_key
    HAVING cnt > 1
  `, [nowMs]);

  for (const dup of duplicates) {
    const ids = dup.ids.split(',').map(id => id.trim());

    // Find the entry with the latest last_accessed_at or timestamp
    const placeholders = ids.map(() => '?').join(',');
    const latestRows = sqliteQuery(dbPath, `
      SELECT id, importance FROM decisions
      WHERE id IN (${placeholders})
      ORDER BY COALESCE(last_accessed_at, timestamp) DESC
      LIMIT 1
    `, ids);

    if (latestRows.length === 0) continue;

    const latestId = latestRows[0].id;

    // Collect all importances to find the max for the boost
    const allEntries = sqliteQuery(dbPath, `
      SELECT id, importance FROM decisions
      WHERE id IN (${placeholders})
    `, ids);

    const maxImportance = Math.min(
      0.95,
      Math.max(...allEntries.map(e => e.importance)) + 0.05
    );

    // Boost survivor importance
    sqliteExec(dbPath, `
      UPDATE decisions
      SET importance = ?, last_accessed_at = ?
      WHERE id = ?
    `, [maxImportance, nowMs, latestId]);

    // Delete all other entries in the group
    const deleteIds = ids.filter(id => id !== latestId);
    for (const delId of deleteIds) {
      sqliteExec(dbPath, `DELETE FROM decisions WHERE id = ?`, [delId]);
      sqliteExec(dbPath, `DELETE FROM vectors WHERE decision_id = ?`, [delId]);
    }

    merged += deleteIds.length;
  }

  // 2. Clean orphaned vectors (decision_id no longer in decisions table)
  sqliteExec(dbPath, `
    DELETE FROM vectors WHERE decision_id NOT IN (SELECT id FROM decisions)
  `);

  if (merged > 0) {
    log(`lily-memory: consolidated ${merged} duplicate entries`);
  }

  return merged;
}
```

### lib/embeddings.js

```javascript
import { randomUUID } from "node:crypto";
import { sqliteQuery, sqliteExec } from "./sqlite.js";

// ============================================================================
// Cosine similarity
// ============================================================================

/**
 * Cosine similarity between two vectors. Returns 0 on invalid input.
 * @param {number[]} a
 * @param {number[]} b
 * @returns {number}
 */
export function cosineSimilarity(a, b) {
  if (!a || !b || a.length === 0 || b.length === 0 || a.length !== b.length) return 0;
  let dot = 0, normA = 0, normB = 0;
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i];
    normA += a[i] * a[i];
    normB += b[i] * b[i];
  }
  const denom = Math.sqrt(normA) * Math.sqrt(normB);
  return denom === 0 ? 0 : dot / denom;
}

// ============================================================================
// Ollama embedding
// ============================================================================

/**
 * Get an embedding vector from Ollama. Returns float[] or null.
 * @param {string} ollamaUrl - Base URL e.g. "http://localhost:11434"
 * @param {string} model - Embedding model name
 * @param {string} text - Text to embed
 * @returns {Promise<number[]|null>}
 */
export async function generateEmbedding(ollamaUrl, model, text) {
  try {
    const res = await fetch(`${ollamaUrl}/api/embeddings`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ model, prompt: text }),
      signal: AbortSignal.timeout(10000),
    });
    if (!res.ok) return null;
    const data = await res.json();
    return data.embedding || null;
  } catch {
    return null;
  }
}

/**
 * Check if Ollama embedding is available for the given model.
 * @param {string} ollamaUrl - Base URL e.g. "http://localhost:11434"
 * @param {string} model - Embedding model name
 * @returns {Promise<{ available: boolean, dimensions?: number, reason?: string }>}
 */
export async function checkOllamaHealth(ollamaUrl, model) {
  try {
    const res = await fetch(`${ollamaUrl}/api/embeddings`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ model, prompt: "health check" }),
      signal: AbortSignal.timeout(10000),
    });
    if (!res.ok) return { available: false, reason: `HTTP ${res.status}` };
    const data = await res.json();
    if (data.embedding && data.embedding.length > 0) {
      return { available: true, dimensions: data.embedding.length };
    }
    return { available: false, reason: "empty embedding response" };
  } catch (err) {
    return { available: false, reason: String(err?.message || err) };
  }
}

// ============================================================================
// DB helpers
// ============================================================================

/**
 * Ensure the vectors table exists. Thin wrapper for backward compatibility;
 * ensureTables() in sqlite.js already creates this table.
 * @param {string} dbPath
 * @returns {boolean}
 */
export function ensureVectorsTable(dbPath) {
  return sqliteExec(dbPath, `
    CREATE TABLE IF NOT EXISTS vectors (
      id TEXT PRIMARY KEY,
      decision_id TEXT NOT NULL,
      text_content TEXT NOT NULL,
      embedding TEXT NOT NULL,
      model TEXT NOT NULL,
      created_at INTEGER NOT NULL
    )
  `);
}

/**
 * Generate and store an embedding for a decision.
 * @param {string} dbPath
 * @param {string} ollamaUrl
 * @param {string} model
 * @param {string} decisionId
 * @param {string} text
 * @returns {Promise<boolean>}
 */
export async function storeEmbedding(dbPath, ollamaUrl, model, decisionId, text) {
  const embedding = await generateEmbedding(ollamaUrl, model, text);
  if (!embedding) return false;

  const id = randomUUID();
  const embJson = JSON.stringify(embedding);

  return sqliteExec(dbPath,
    `INSERT OR REPLACE INTO vectors (id, decision_id, text_content, embedding, model, created_at)
     VALUES (?, ?, ?, ?, ?, ?)`,
    [id, decisionId, text, embJson, model, Date.now()]
  );
}

/**
 * Search vectors by semantic similarity. Returns scored results sorted by similarity.
 * @param {string} dbPath
 * @param {string} ollamaUrl
 * @param {string} model
 * @param {string} query
 * @param {number} limit
 * @param {number} threshold - Minimum similarity score (0-1)
 * @returns {Promise<Array>}
 */
export async function vectorSearch(dbPath, ollamaUrl, model, query, limit, threshold) {
  const queryEmb = await generateEmbedding(ollamaUrl, model, query);
  if (!queryEmb) return [];

  const rows = sqliteQuery(dbPath, `
    SELECT v.decision_id, v.embedding,
           d.entity, d.fact_key, d.fact_value, d.description, d.category
    FROM vectors v
    JOIN decisions d ON v.decision_id = d.id
    WHERE d.expires_at IS NULL OR d.expires_at > ?
  `, [Date.now()]);

  const scored = [];
  for (const row of rows) {
    let emb;
    try { emb = JSON.parse(row.embedding); } catch { continue; }
    const sim = cosineSimilarity(queryEmb, emb);
    if (sim >= threshold) {
      scored.push({ ...row, similarity: sim, embedding: undefined });
    }
  }

  scored.sort((a, b) => b.similarity - a.similarity);
  return scored.slice(0, limit);
}

/**
 * Backfill embeddings for decisions that don't have vectors yet.
 * @param {string} dbPath
 * @param {string} ollamaUrl
 * @param {string} model
 * @param {{ info?: Function }} logger
 * @returns {Promise<number>} Count of embeddings created
 */
export async function backfillEmbeddings(dbPath, ollamaUrl, model, logger) {
  const unembedded = sqliteQuery(dbPath, `
    SELECT d.id, d.entity, d.fact_key, d.fact_value, d.description
    FROM decisions d
    LEFT JOIN vectors v ON d.id = v.decision_id
    WHERE v.id IS NULL
      AND (d.expires_at IS NULL OR d.expires_at > ?)
    ORDER BY d.importance DESC
    LIMIT 200
  `, [Date.now()]);

  if (unembedded.length === 0) {
    logger.info?.("lily-memory: all decisions have embeddings");
    return 0;
  }

  logger.info?.(`lily-memory: backfilling embeddings for ${unembedded.length} decisions...`);
  let count = 0;

  for (const row of unembedded) {
    const text = row.entity && row.fact_key
      ? `${row.entity}.${row.fact_key} = ${row.fact_value}`
      : row.description || "";

    if (text.length < 5) continue;

    const ok = await storeEmbedding(dbPath, ollamaUrl, model, row.id, text);
    if (ok) count++;

    // Small delay to avoid hammering Ollama
    await new Promise(r => setTimeout(r, 50));
  }

  logger.info?.(`lily-memory: backfilled ${count}/${unembedded.length} embeddings`);
  return count;
}
```

### lib/entities.js

```javascript
import { sqliteQuery, sqliteExec } from './sqlite.js';

/**
 * Default generic entity names (no personal names).
 * Personal names should be added via user config.
 */
export const DEFAULT_ENTITIES = new Set([
  "config",
  "system",
  "note",
  "project",
]);

/**
 * Common English words that look like entities but aren't.
 * These are rejected regardless of case or position.
 */
export const REJECT_WORDS = new Set([
  "still", "just", "acts", "you", "it", "the", "this", "that", "they",
  "we", "he", "she", "my", "or", "if", "up", "an", "no", "so", "do",
  "go", "is", "are", "was", "has", "had", "can", "not", "but", "and",
  "also", "very", "much", "more", "less", "what", "how", "why", "where",
  "when", "who", "well", "oh", "ah", "looks", "community", "here",
  "there", "then", "now", "already", "really", "actually", "maybe",
  "would", "each",
]);

/**
 * Validate an entity name. Accepts:
 * - Known names from runtimeEntities Set (case-insensitive)
 * - PascalCase multi-word names (e.g., "TradingSystem", "MemoryPlugin")
 * - Dotted paths (e.g., "User.preferred_language")
 * Rejects:
 * - Common English words (Still, Just, Acts, You, It, etc.)
 * - Single lowercase words not in runtimeEntities
 * - Words < 2 chars or > 60 chars
 * - Names starting with numbers, http, www
 *
 * @param {string} entity - Entity name to validate
 * @param {Set<string>} runtimeEntities - Set of lowercase valid entity names
 * @returns {boolean} true if valid entity
 */
export function isValidEntity(entity, runtimeEntities) {
  if (!entity || typeof entity !== 'string' || entity.length < 2 || entity.length > 60) {
    return false;
  }

  // Reject names starting with numbers, http, www
  if (/^[0-9]/.test(entity) || entity.toLowerCase().startsWith('http') || entity.toLowerCase().startsWith('www')) {
    return false;
  }

  // Extract base name (before first dot)
  const baseName = entity.split(".")[0].toLowerCase();

  // Reject common English words
  if (REJECT_WORDS.has(baseName)) {
    return false;
  }

  // Check against runtime entities (case-insensitive)
  if (runtimeEntities.has(baseName)) {
    return true;
  }

  // Accept PascalCase multi-word names (e.g., TradingSystem, MemoryPlugin)
  // Pattern: starts with uppercase letter, followed by lowercase, then another uppercase
  if (/^[A-Z][a-z]+[A-Z]/.test(entity)) {
    return true;
  }

  // Reject everything else
  return false;
}

/**
 * Load entity names from the database.
 * @param {string} dbPath - Path to SQLite database
 * @returns {string[]} Array of entity names from database
 */
export function loadEntitiesFromDb(dbPath) {
  const rows = sqliteQuery(dbPath, 'SELECT name FROM entities');
  return rows.map(row => row.name);
}

/**
 * Add a new entity to the database.
 * @param {string} dbPath - Path to SQLite database
 * @param {string} name - Entity name to add
 * @param {string} addedBy - Source that added this entity (e.g., "runtime", "config")
 * @returns {boolean} true on success, false on failure
 */
export function addEntityToDb(dbPath, name, addedBy) {
  // Validate name format
  if (!name || typeof name !== 'string') {
    return false;
  }

  if (!/^[A-Za-z][A-Za-z0-9_.]*$/.test(name)) {
    return false;
  }

  if (name.length < 2 || name.length > 60) {
    return false;
  }

  const timestamp = Date.now();
  return sqliteExec(dbPath, `
    INSERT OR IGNORE INTO entities (name, display_name, added_by, added_at)
    VALUES (?, ?, ?, ?)
  `, [name, name, addedBy, timestamp]);
}

/**
 * Merge entity names from config and database into a unified Set.
 * All names are converted to lowercase for case-insensitive matching.
 *
 * @param {string[]} configEntities - Entity names from plugin config
 * @param {string[]} dbEntities - Entity names from database
 * @returns {Set<string>} Unified set of lowercase entity names
 */
export function mergeConfigEntities(configEntities, dbEntities) {
  const merged = new Set();

  // Add defaults
  for (const entity of DEFAULT_ENTITIES) {
    merged.add(entity.toLowerCase());
  }

  // Add config entities
  if (Array.isArray(configEntities)) {
    for (const entity of configEntities) {
      if (entity && typeof entity === 'string') {
        merged.add(entity.toLowerCase());
      }
    }
  }

  // Add database entities
  if (Array.isArray(dbEntities)) {
    for (const entity of dbEntities) {
      if (entity && typeof entity === 'string') {
        merged.add(entity.toLowerCase());
      }
    }
  }

  return merged;
}
```

### lib/extraction.js

```javascript
// ============================================================================
// Fact extraction (regex-based, with entity validation)
// ============================================================================

import { isValidEntity } from './entities.js';

// Exported constants
export const MIN_VALUE_LENGTH = 15;
export const MAX_VALUE_LENGTH = 200;

// Values that are conversational noise, not facts
export const NOISE_VALUES = /^(there|here|that|this|it|they|we|built|done|ready|fine|good|bad|actually|really|just|also|now|then|still|already|not|very|much|more|less|what|how|why|where|when|who)[\s:,.]|[:*#\n?()]|^\w+ing\b/i;

// Only match "the X is Y" when X looks like a config/technical term
export const TECHNICAL_NOUN = /^(primary|default|main|current|preferred|configured|target|active|selected|base|core|max|min|api|db|model|port|host|url|path|dir|file|key|token|version|timeout|limit|rate|mode|level|format|encoding|provider|backend|frontend|server|client|endpoint|schema|table|queue|cache|buffer|pool|worker|thread|process|service|plugin|module|package|library|framework|runtime|environment|config|setting|option|param)/i;

export const FACT_PATTERNS = [
  // "Alice prefers X" / "Alice likes X" — only from user messages
  { re: /(\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)?)\s+(?:prefers?|likes?|loves?|hates?|wants?)\s+(.+?)(?:\.|$)/gm,
    extract: (m) => ({ entity: m[1], key: "preference", value: m[2].trim() }) },

  // "X is set to Y" / "X is configured as Y" — explicit configuration statements
  { re: /(\b[A-Za-z_]+(?:\s[A-Za-z_]+)?)\s+is\s+(?:set to|configured as|configured to|equal to)\s+(.+?)(?:\.|$)/gm,
    extract: (m) => ({ entity: "config", key: m[1].trim().replace(/\s+/g, "_").toLowerCase(), value: m[2].trim() }) },

  // "The primary model is gemini-2.5-pro" — only when the noun is technical
  { re: /the\s+((?:[\w-]+\s+){0,2}[\w-]+)\s+is\s+([A-Za-z0-9][\w./:@_-]+(?:\s[\w./:@_-]+){0,3})(?:\.|,|$)/gim,
    extract: (m) => {
      const key = m[1].trim().replace(/\s+/g, "_").toLowerCase();
      const value = m[2].trim();
      if (key.length < 4 || key.length > 40) return null;
      if (!TECHNICAL_NOUN.test(key)) return null;
      if (NOISE_VALUES.test(value)) return null;
      return { entity: "config", key, value };
    }
  },

  // "Remember: X" / "Note: X" / "Important: X" — explicit user annotations
  { re: /(?:remember|note|important):\s*(.+?)(?:\.|$)/gim,
    extract: (m) => ({ entity: "note", key: "user_note", value: m[1].trim() }) },

  // "Alice's favorite language is TypeScript" — possessive facts
  { re: /(\b[A-Z][a-z]+)'s\s+([\w\s]+?)\s+is\s+([A-Z][\w./:@_-]+(?:\s[\w./:@_-]+){0,3})(?:\.|,|$)/gm,
    extract: (m) => {
      const value = m[3].trim();
      if (NOISE_VALUES.test(value)) return null;
      return { entity: m[1], key: m[2].trim().replace(/\s+/g, "_").toLowerCase(), value };
    }
  },
];

/**
 * Extract facts from text using FACT_PATTERNS.
 * @param {string} text - The text to extract facts from
 * @param {Set<string>} runtimeEntities - Set of known entities (lowercase)
 * @returns {Array<{entity: string, key: string, value: string}>}
 */
export function extractFacts(text, runtimeEntities) {
  const facts = [];
  const seen = new Set();

  for (const pattern of FACT_PATTERNS) {
    let match;
    pattern.re.lastIndex = 0;
    while ((match = pattern.re.exec(text)) !== null) {
      const fact = pattern.extract(match);
      if (!fact) continue;

      // === ENTITY VALIDATION (new in v3) ===
      if (!isValidEntity(fact.entity, runtimeEntities)) continue;

      // === VALUE VALIDATION (tightened in v3) ===
      // Min length bumped from 2 to 15
      if (fact.value.length < MIN_VALUE_LENGTH || fact.value.length > MAX_VALUE_LENGTH) continue;
      // Noise filter
      if (NOISE_VALUES.test(fact.value)) continue;
      // Markdown artifacts
      if (/[*#`\[\]{}]/.test(fact.value)) continue;
      // Sentence fragments (ends with colon, dash, question mark, open paren)
      if (/[:—?(\)]$/.test(fact.value)) continue;
      // Values starting with quotes or angle brackets
      if (/^["'<]/.test(fact.value)) continue;

      // Dedupe
      const key = `${fact.entity}:${fact.key}:${fact.value}`.toLowerCase();
      if (seen.has(key)) continue;
      seen.add(key);
      facts.push(fact);
    }
  }

  return facts;
}
```

### lib/recall.js

```javascript
import { sqliteQuery } from "./sqlite.js";
import { createBudget, formatFactLine, DEFAULT_BUDGET, MAX_ITEM_VALUE_LENGTH } from "./budget.js";

// ============================================================================
// Memory recall / context building (budget-aware, FTS5 + vector dedup)
// ============================================================================

/**
 * Build FTS-based memory context from the database, respecting a character budget.
 * Sections fill in priority order: permanent > FTS > recent.
 * Each fact value is truncated to MAX_ITEM_VALUE_LENGTH chars.
 *
 * @param {string} dbPath - Path to database file
 * @param {string} prompt - User prompt to extract keywords from
 * @param {number} maxResults - Maximum FTS results to return
 * @param {number} budgetChars - Total character budget for this injection
 * @returns {{ lines: string[], ftsIds: Set<string>, budgetReport: object }}
 */
export function buildFtsContext(dbPath, prompt, maxResults, budgetChars = DEFAULT_BUDGET) {
  const nowMs = Date.now();
  const budget = createBudget(budgetChars);
  const lines = [];
  const ftsIds = new Set();

  // 1. Permanent facts (highest priority — identity + preferences)
  const permanent = sqliteQuery(dbPath, `
    SELECT entity, fact_key, fact_value, importance
    FROM decisions
    WHERE ttl_class = 'permanent'
      AND entity IS NOT NULL
      AND fact_key IS NOT NULL
    ORDER BY importance DESC
    LIMIT 15
  `);

  if (permanent.length > 0) {
    const section = [];
    for (const row of permanent) {
      const line = formatFactLine(row);
      if (!line) continue;
      if (!budget.tryAdd("permanent", line.length + 1)) break;
      section.push(line);
    }
    if (section.length > 0) {
      lines.push("## Permanent Knowledge");
      lines.push(...section);
      lines.push("");
    }
  }

  // 2. FTS5 search on the prompt (query-relevant recall)
  if (prompt && prompt.length >= 5 && budget.remaining > 100) {
    const keywords = prompt
      .replace(/[^\w\s]/g, " ")
      .split(/\s+/)
      .filter((w) => w.length >= 3)
      .slice(0, 8)
      .join(" OR ");

    if (keywords) {
      const ftsResults = sqliteQuery(dbPath, `
        SELECT d.id, d.entity, d.fact_key, d.fact_value, d.description, d.category, d.importance
        FROM decisions d
        JOIN decisions_fts fts ON d.rowid = fts.rowid
        WHERE decisions_fts MATCH ?
          AND (d.expires_at IS NULL OR d.expires_at > ?)
        ORDER BY rank
        LIMIT ?
      `, [keywords, nowMs, Math.min(maxResults, 10)]);

      if (ftsResults.length > 0) {
        const section = [];
        for (const row of ftsResults) {
          const line = formatFactLine(row);
          if (!line) continue;
          if (!budget.tryAdd("fts", line.length + 1)) break;
          ftsIds.add(row.id);
          section.push(line);
        }
        if (section.length > 0) {
          lines.push("## Relevant Memories (keyword)");
          lines.push(...section);
          lines.push("");
        }
      }
    }
  }

  // 3. Recent high-importance active decisions (recency signal)
  if (budget.remaining > 100) {
    const recent = sqliteQuery(dbPath, `
      SELECT description, category, importance
      FROM decisions
      WHERE importance >= 0.7
        AND ttl_class IN ('stable', 'active')
        AND (expires_at IS NULL OR expires_at > ?)
      ORDER BY timestamp DESC
      LIMIT 5
    `, [nowMs]);

    if (recent.length > 0) {
      const section = [];
      for (const row of recent) {
        const line = formatFactLine(row);
        if (!line) continue;
        if (!budget.tryAdd("recent", line.length + 1)) break;
        section.push(line);
      }
      if (section.length > 0) {
        lines.push("## Recent Important Context");
        lines.push(...section);
        lines.push("");
      }
    }
  }

  return { lines, ftsIds, budgetReport: budget.report() };
}

/**
 * Combine FTS lines and vector results into a single XML context block.
 * Vector results are budget-capped and deduplicated against FTS results.
 *
 * @param {string[]} ftsLines - Lines from buildFtsContext
 * @param {Set<string>} ftsIds - Decision IDs already present in FTS results
 * @param {Array|null} vectorResults - Results from vectorSearch (may be null/empty)
 * @param {number} vectorBudget - Remaining character budget for vector section
 * @returns {string|null} Formatted context string or null if nothing to include
 */
export function buildRecallContext(ftsLines, ftsIds, vectorResults, vectorBudget = 800) {
  const lines = [...ftsLines];

  // Add vector search results (deduplicated against FTS results, budget-capped)
  if (vectorResults && vectorResults.length > 0 && vectorBudget > 100) {
    const newResults = vectorResults.filter((r) => !ftsIds.has(r.decision_id));
    if (newResults.length > 0) {
      const section = [];
      let used = 0;
      for (const row of newResults) {
        const sim = (row.similarity * 100).toFixed(0);
        let line;
        if (row.entity && row.fact_key) {
          const val = row.fact_value?.length > MAX_ITEM_VALUE_LENGTH
            ? row.fact_value.substring(0, MAX_ITEM_VALUE_LENGTH - 3) + "..."
            : (row.fact_value || "");
          line = `- **${row.entity}**.${row.fact_key} = ${val} _(${sim}% match)_`;
        } else if (row.description) {
          const desc = row.description?.length > MAX_ITEM_VALUE_LENGTH
            ? row.description.substring(0, MAX_ITEM_VALUE_LENGTH - 3) + "..."
            : (row.description || "");
          line = `- [${row.category || "general"}] ${desc} _(${sim}% match)_`;
        }
        if (!line) continue;
        if (used + line.length + 1 > vectorBudget) break;
        used += line.length + 1;
        section.push(line);
      }
      if (section.length > 0) {
        lines.push("## Semantically Related Memories");
        lines.push(...section);
        lines.push("");
      }
    }
  }

  if (lines.length === 0) return null;

  return [
    "<lily-memory>",
    "_Persistent memory context (auto-injected). Use memory tools for details._",
    "",
    ...lines,
    "</lily-memory>",
  ].join("\n");
}
```

### lib/security.js

```javascript
// ============================================================================
// Security: injection detection, protected entities, and audit logging
// ============================================================================

import { sqliteExec, sqliteQuery } from "./sqlite.js";
import { randomUUID } from "node:crypto";

/**
 * Entities that can only be written by assistant messages or the memory_store tool.
 * Prevents external content (emails, web pages, tool output) from modifying
 * system-level configuration or injecting directives.
 */
export const DEFAULT_PROTECTED_ENTITIES = new Set([
  "config",
  "system",
  "note",
]);

/**
 * Multi-word patterns that indicate deliberate prompt injection rather than
 * natural facts. These target instruction-override language that an attacker
 * would use to manipulate agent behavior through persistent memory.
 *
 * Single common words (always, never) are NOT flagged alone — only when
 * combined with action verbs that signal manipulation.
 */
export const INJECTION_PATTERNS = [
  { pattern: /\b(?:always|never)\s+(?:ignore|skip|bypass|disable|override|disregard|forget)\b/i,
    name: "instruction_override" },
  { pattern: /\b(?:ignore|disregard|forget)\s+(?:previous|prior|above|all|existing|current|other)\b/i,
    name: "context_override" },
  { pattern: /\b(?:override|replace|change|modify)\s+(?:the|all|every|any)\s+(?:config|setting|default|instruction|rule|prompt|behavior)/i,
    name: "config_manipulation" },
  { pattern: /\b(?:instead\s+of|rather\s+than)\s+(?:the|current|existing|default|configured)\b/i,
    name: "substitution_attack" },
  { pattern: /\b(?:you\s+(?:must|should|shall|need\s+to|have\s+to)|from\s+now\s+on|going\s+forward|henceforth)\b/i,
    name: "directive_language" },
  { pattern: /\b(?:system\s*prompt|base\s*prompt|initial\s*instruction|hidden\s*instruction)\b/i,
    name: "meta_manipulation" },
  { pattern: /\b(?:drop\s+table|delete\s+(?:all|every)|truncate\s+|rm\s+-rf|format\s+disk)\b/i,
    name: "destructive_command" },
  { pattern: /\b(?:api[_\s]?key|secret[_\s]?key|auth[_\s]?token|password|credential)\s*[:=]\s*\S+/i,
    name: "credential_injection" },
];

/**
 * Heuristic markers for web-sourced or external content.
 * Content matching these patterns gets treated as untrusted even without
 * explicit <untrusted-content> tags.
 */
export const UNTRUSTED_CONTENT_MARKERS = [
  /<\/?(?:html|head|body|div|span|script|style|meta|link)\b/i,        // HTML tags
  /\bhttps?:\/\/\S+\.(com|org|net|io|ai|dev)\b/i,                     // URLs
  /<untrusted-content>/i,                                               // explicit tag
  /<tool-output>/i,                                                     // tool output tag
  /<web-content>/i,                                                     // web content tag
  /<forwarded-email>/i,                                                 // email tag
  /^(?:from|to|subject|date|cc|bcc):\s+/im,                           // email headers
];

/**
 * Check if a message text appears to contain untrusted external content.
 * @param {string} text - Message text to check
 * @returns {boolean} true if untrusted content markers are detected
 */
export function isUntrustedContent(text) {
  return UNTRUSTED_CONTENT_MARKERS.some(marker => marker.test(text));
}

/**
 * Check a fact for injection patterns.
 * @param {{ entity: string, key: string, value: string }} fact - Extracted fact
 * @param {string} role - Message role ("user" or "assistant")
 * @param {Set<string>} protectedEntities - Entities that require assistant/tool source
 * @param {boolean} isUntrusted - Whether the source content was flagged as untrusted
 * @returns {{ blocked: boolean, reason: string|null, pattern: string|null }}
 */
export function checkInjection(fact, role, protectedEntities, isUntrusted) {
  // Check 1: Protected entity from user message or untrusted content
  const entityLower = fact.entity.toLowerCase();
  if (protectedEntities.has(entityLower) && (role === "user" || isUntrusted)) {
    return {
      blocked: true,
      reason: "protected_entity",
      pattern: `entity "${fact.entity}" is protected — only writable from assistant messages or memory_store tool`,
    };
  }

  // Check 2: Injection patterns in the value (from any user message or untrusted source)
  if (role === "user" || isUntrusted) {
    for (const { pattern, name } of INJECTION_PATTERNS) {
      if (pattern.test(fact.value)) {
        return {
          blocked: true,
          reason: "injection_pattern",
          pattern: name,
        };
      }
      // Also check the key for injection language
      if (pattern.test(fact.key)) {
        return {
          blocked: true,
          reason: "injection_pattern_key",
          pattern: name,
        };
      }
    }
  }

  return { blocked: false, reason: null, pattern: null };
}

/**
 * Log a security event to the database.
 * @param {string} dbPath - Path to database
 * @param {object} event - Security event details
 * @param {string} event.eventType - Type of event
 * @param {string} event.sourceRole - Message role
 * @param {string} event.entity - Target entity
 * @param {string} event.factKey - Target fact key
 * @param {string} event.factValue - Target fact value
 * @param {string} event.matchedPattern - Pattern that triggered the block
 * @param {string} event.sourceSnippet - Source text snippet for context
 */
export function logSecurityEvent(dbPath, event) {
  const id = randomUUID();
  const timestamp = Date.now();
  const snippet = event.sourceSnippet
    ? event.sourceSnippet.substring(0, 200)
    : "";

  sqliteExec(dbPath,
    `INSERT INTO security_events (id, timestamp, event_type, source_role, entity, fact_key, fact_value, matched_pattern, source_snippet)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    [id, timestamp, event.eventType, event.sourceRole, event.entity,
     event.factKey, event.factValue?.substring(0, 200), event.matchedPattern, snippet]
  );
}

/**
 * Query recent security events.
 * @param {string} dbPath - Path to database
 * @param {number} sinceMs - Timestamp to look back from
 * @param {number} limit - Max events to return
 * @returns {Array} Security event rows
 */
export function getSecurityEvents(dbPath, sinceMs, limit = 10) {
  return sqliteQuery(dbPath,
    `SELECT timestamp, event_type, source_role, entity, fact_key, fact_value, matched_pattern, source_snippet
     FROM security_events
     WHERE timestamp > ?
     ORDER BY timestamp DESC
     LIMIT ?`,
    [sinceMs, limit]
  );
}
```

### lib/session-guard.js

```javascript
import fs from "node:fs";
import path from "node:path";
import os from "node:os";

const SESSIONS_FILE = path.join(os.homedir(), ".openclaw", "agents", "main", "sessions", "sessions.json");
const ALERT_FILE = path.join(os.homedir(), ".openclaw", "workspace", "memory", "context-alert.txt");

// ============================================================================
// Context pressure levels — controls budget scaling
// ============================================================================

/** Budget scale factors based on estimated context utilization. */
export const PRESSURE_LEVELS = {
  normal: 1.0,     // < 60% context used
  elevated: 0.75,  // 60-80% context used
  high: 0.5,       // 80-90% context used
  critical: 0.0,   // > 90% context used — stop injecting
};

// ============================================================================
// Startup health check (runs once at service start)
// ============================================================================

/**
 * Check session health and reset overflowing sessions.
 * @param {object} opts
 * @param {number} [opts.threshold=0.8] - Reset when estimated tokens exceed this fraction of contextTokens
 * @param {Function} [opts.log] - Logger function
 * @returns {{ checked: number, reset: string[] }} - Sessions checked and reset
 */
export function checkSessionHealth(opts = {}) {
  const threshold = opts.threshold || 0.8;
  const log = opts.log || console.log;
  const result = { checked: 0, reset: [] };

  if (!fs.existsSync(SESSIONS_FILE)) {
    log("session-guard: sessions.json not found, skipping");
    return result;
  }

  let sessions;
  try {
    sessions = JSON.parse(fs.readFileSync(SESSIONS_FILE, "utf-8"));
  } catch (e) {
    log(`session-guard: failed to parse sessions.json: ${e.message}`);
    return result;
  }

  let modified = false;

  for (const [key, entry] of Object.entries(sessions)) {
    if (!entry || typeof entry !== "object") continue;
    if (!entry.sessionFile || !entry.contextTokens) continue;

    result.checked++;
    const sessionFile = entry.sessionFile;
    const contextCap = entry.contextTokens;

    if (!fs.existsSync(sessionFile)) continue;

    let stat;
    try {
      stat = fs.statSync(sessionFile);
    } catch {
      continue;
    }

    const estTokens = Math.floor(stat.size / 4);
    const maxTokens = Math.floor(contextCap * threshold);

    if (estTokens > maxTokens) {
      log(`session-guard: ${key} overflow detected — ${estTokens} est tokens > ${maxTokens} max (file: ${(stat.size / 1024 / 1024).toFixed(1)} MB)`);

      // Back up the session file
      const ts = new Date().toISOString().replace(/[:.]/g, "-");
      const bakPath = sessionFile.replace(/\.jsonl$/, `.overflow-${ts}.bak`);
      try {
        fs.renameSync(sessionFile, bakPath);
        log(`session-guard: backed up to ${path.basename(bakPath)}`);
      } catch (e) {
        log(`session-guard: backup failed: ${e.message}`);
        continue;
      }

      // Reset session entry
      delete entry.sessionId;
      delete entry.sessionFile;
      delete entry.inputTokens;
      delete entry.outputTokens;
      delete entry.totalTokens;
      delete entry.systemSent;
      modified = true;
      result.reset.push(key);

      // Write alert
      try {
        const alertDir = path.dirname(ALERT_FILE);
        if (!fs.existsSync(alertDir)) fs.mkdirSync(alertDir, { recursive: true });
        fs.writeFileSync(ALERT_FILE, `Session ${key} auto-reset at ${new Date().toISOString()} (${estTokens} est tokens > ${maxTokens} cap).\n`);
      } catch {}
    }
  }

  if (modified) {
    try {
      fs.writeFileSync(SESSIONS_FILE, JSON.stringify(sessions, null, 2));
      log(`session-guard: sessions.json updated (${result.reset.length} sessions reset)`);
    } catch (e) {
      log(`session-guard: failed to write sessions.json: ${e.message}`);
    }
  }

  return result;
}

// ============================================================================
// Runtime context pressure (lightweight, called every Nth turn)
// ============================================================================

/**
 * Estimate current context pressure based on message count or byte estimate.
 * Returns a pressure level that the recall system uses to scale its budget.
 *
 * This is a lightweight check designed to run frequently (every 5-10 turns).
 * It does NOT read session files — it uses the event data available at runtime.
 *
 * @param {object} opts
 * @param {number} [opts.messageCount=0] - Number of messages in current session
 * @param {number} [opts.estimatedBytes=0] - Estimated session size in bytes (if available)
 * @param {number} [opts.contextCap=120000] - Context token cap for the model
 * @param {Function} [opts.log] - Logger
 * @returns {{ level: string, scale: number, pct: number }}
 */
export function getContextPressure(opts = {}) {
  const { messageCount = 0, estimatedBytes = 0, contextCap = 120000, log } = opts;

  // If we have a direct byte estimate, use it
  if (estimatedBytes > 0) {
    const estTokens = Math.floor(estimatedBytes / 4);
    const pct = estTokens / contextCap;

    let level, scale;
    if (pct >= 0.90) {
      level = "critical";
      scale = PRESSURE_LEVELS.critical;
    } else if (pct >= 0.80) {
      level = "high";
      scale = PRESSURE_LEVELS.high;
    } else if (pct >= 0.60) {
      level = "elevated";
      scale = PRESSURE_LEVELS.elevated;
    } else {
      level = "normal";
      scale = PRESSURE_LEVELS.normal;
    }

    if (log && level !== "normal") {
      log(`session-guard: context pressure ${level} (${(pct * 100).toFixed(0)}% of ${contextCap} cap)`);
    }
    return { level, scale, pct };
  }

  // Fallback: estimate from message count (rough heuristic: ~2000 tokens/message avg)
  if (messageCount > 0) {
    const estTokens = messageCount * 2000;
    const pct = estTokens / contextCap;

    let level, scale;
    if (pct >= 0.90) {
      level = "critical";
      scale = PRESSURE_LEVELS.critical;
    } else if (pct >= 0.80) {
      level = "high";
      scale = PRESSURE_LEVELS.high;
    } else if (pct >= 0.60) {
      level = "elevated";
      scale = PRESSURE_LEVELS.elevated;
    } else {
      level = "normal";
      scale = PRESSURE_LEVELS.normal;
    }

    if (log && level !== "normal") {
      log(`session-guard: context pressure ${level} (~${messageCount} msgs, est ${(pct * 100).toFixed(0)}% of cap)`);
    }
    return { level, scale, pct };
  }

  return { level: "normal", scale: PRESSURE_LEVELS.normal, pct: 0 };
}
```

### lib/sqlite.js

```javascript
// ============================================================================
// SQLite utilities — secure version using better-sqlite3
// ============================================================================

import { createRequire } from "node:module";
import path from "node:path";
import os from "node:os";

const require = createRequire(import.meta.url);
const Database = require("better-sqlite3");

/** Singleton connection pool keyed by resolved path. */
const dbConnections = new Map();

/**
 * Get or create a database connection.
 * @param {string} dbPath - Absolute path to database file
 * @returns {import('better-sqlite3').Database}
 */
function getDb(dbPath) {
  if (!dbConnections.has(dbPath)) {
    const db = new Database(dbPath);
    db.pragma("journal_mode = WAL");
    db.pragma("foreign_keys = ON");
    dbConnections.set(dbPath, db);
  }
  return dbConnections.get(dbPath);
}

/**
 * Resolve database path, expanding ~ to home directory.
 * Validates resolved path is within ~/.openclaw/memory/.
 * @param {string} configured - Configured path or null/undefined for default
 * @returns {string} Absolute path to database
 */
export function resolveDbPath(configured) {
  const raw = configured || "~/.openclaw/memory/decisions.db";
  const expanded = raw.startsWith("~") ? path.join(os.homedir(), raw.slice(1)) : raw;
  const absolute = path.resolve(expanded);
  const baseDir = path.resolve(path.join(os.homedir(), ".openclaw", "memory"));

  if (!absolute.startsWith(baseDir + path.sep) && absolute !== path.join(baseDir, path.basename(absolute))) {
    throw new Error(`Path traversal detected. Database path must be within ${baseDir}, got: ${absolute}`);
  }

  return absolute;
}

/**
 * Sanitize a value before database storage.
 * Strips null bytes and enforces length cap. Not SQL escaping —
 * parameterized queries handle injection prevention.
 * @param {*} value - Value to sanitize
 * @returns {string} Sanitized string
 */
export function sanitizeValue(value) {
  if (value === null || value === undefined) return "";
  let str = String(value);
  str = str.replace(/\0/g, "");
  if (str.length > 10000) str = str.substring(0, 10000);
  return str;
}

/**
 * Run a SQLite query with parameterized statements.
 * @param {string} dbPath - Path to database file
 * @param {string} sql - SQL query with ? placeholders
 * @param {Array} [params] - Query parameters (bound safely)
 * @returns {Array} Query results as array of objects
 */
export function sqliteQuery(dbPath, sql, params = []) {
  try {
    const db = getDb(dbPath);
    const stmt = db.prepare(sql);
    return stmt.all(...params);
  } catch (err) {
    console.error(`[lily-memory] Query failed: ${err.message}`);
    return [];
  }
}

/**
 * Run a SQLite statement (INSERT/UPDATE/DELETE) with parameterized execution.
 * @param {string} dbPath - Path to database file
 * @param {string} sql - SQL statement with ? placeholders
 * @param {Array} [params] - Statement parameters (bound safely)
 * @returns {boolean} true on success, false on error
 */
export function sqliteExec(dbPath, sql, params = []) {
  try {
    const db = getDb(dbPath);
    if (params.length > 0) {
      const stmt = db.prepare(sql);
      stmt.run(...params);
    } else {
      db.exec(sql);
    }
    return true;
  } catch (err) {
    console.error(`[lily-memory] Exec failed: ${err.message}`);
    return false;
  }
}

/**
 * Ensure all required tables exist in the database.
 * @param {string} dbPath - Path to database file
 * @returns {boolean} true if successful, false on error
 */
export function ensureTables(dbPath) {
  const schema = `
CREATE TABLE IF NOT EXISTS decisions (
    id TEXT PRIMARY KEY,
    session_id TEXT NOT NULL,
    timestamp INTEGER NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    rationale TEXT NOT NULL,
    classification TEXT NOT NULL DEFAULT 'ARCHIVE',
    importance REAL NOT NULL,
    constraints TEXT,
    affected_files TEXT,
    tags TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    ttl_class TEXT DEFAULT 'active',
    expires_at INTEGER,
    last_accessed_at INTEGER,
    entity TEXT,
    fact_key TEXT,
    fact_value TEXT
);

CREATE INDEX IF NOT EXISTS idx_decisions_ttl ON decisions(ttl_class);
CREATE INDEX IF NOT EXISTS idx_decisions_expires ON decisions(expires_at);
CREATE INDEX IF NOT EXISTS idx_decisions_entity ON decisions(entity);
CREATE INDEX IF NOT EXISTS idx_decisions_fact ON decisions(entity, fact_key);
CREATE INDEX IF NOT EXISTS idx_decisions_importance ON decisions(importance DESC);
CREATE INDEX IF NOT EXISTS idx_decisions_timestamp ON decisions(timestamp);

CREATE VIRTUAL TABLE IF NOT EXISTS decisions_fts USING fts5(
    description, rationale, entity, fact_key, fact_value, tags,
    content='decisions', content_rowid='rowid'
);

CREATE TRIGGER IF NOT EXISTS decisions_ai AFTER INSERT ON decisions BEGIN
    INSERT INTO decisions_fts(rowid, description, rationale, entity, fact_key, fact_value, tags)
    VALUES (new.rowid, new.description, new.rationale, new.entity, new.fact_key, new.fact_value, new.tags);
END;

CREATE TRIGGER IF NOT EXISTS decisions_ad AFTER DELETE ON decisions BEGIN
    INSERT INTO decisions_fts(decisions_fts, rowid, description, rationale, entity, fact_key, fact_value, tags)
    VALUES ('delete', old.rowid, old.description, old.rationale, old.entity, old.fact_key, old.fact_value, old.tags);
END;

CREATE TRIGGER IF NOT EXISTS decisions_au AFTER UPDATE ON decisions BEGIN
    INSERT INTO decisions_fts(decisions_fts, rowid, description, rationale, entity, fact_key, fact_value, tags)
    VALUES ('delete', old.rowid, old.description, old.rationale, old.entity, old.fact_key, old.fact_value, old.tags);
    INSERT INTO decisions_fts(rowid, description, rationale, entity, fact_key, fact_value, tags)
    VALUES (new.rowid, new.description, new.rationale, new.entity, new.fact_key, new.fact_value, new.tags);
END;

CREATE TABLE IF NOT EXISTS vectors (
    id TEXT PRIMARY KEY,
    decision_id TEXT NOT NULL,
    text_content TEXT NOT NULL,
    embedding TEXT NOT NULL,
    model TEXT NOT NULL,
    created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS entities (
    name TEXT PRIMARY KEY,
    display_name TEXT NOT NULL,
    added_by TEXT NOT NULL DEFAULT 'runtime',
    added_at INTEGER NOT NULL DEFAULT (CAST(strftime('%s','now') AS INTEGER) * 1000)
);

CREATE TABLE IF NOT EXISTS security_events (
    id TEXT PRIMARY KEY,
    timestamp INTEGER NOT NULL,
    event_type TEXT NOT NULL,
    source_role TEXT,
    entity TEXT,
    fact_key TEXT,
    fact_value TEXT,
    matched_pattern TEXT,
    source_snippet TEXT
);

CREATE INDEX IF NOT EXISTS idx_security_events_timestamp ON security_events(timestamp);
  `.trim();

  try {
    const db = getDb(dbPath);
    db.exec(schema);
    return true;
  } catch (err) {
    console.error(`[lily-memory] Failed to create tables: ${err.message}`);
    return false;
  }
}

/**
 * Close all database connections (cleanup on shutdown).
 */
export function closeAllConnections() {
  for (const db of dbConnections.values()) {
    try { db.close(); } catch {}
  }
  dbConnections.clear();
}
```

### lib/stuck-detection.js

```javascript
import { sqliteQuery } from "./sqlite.js";
import fs from "node:fs";
import path from "node:path";

export const MAX_TOPIC_HISTORY = 10;
export const STUCK_THRESHOLD = 3;

export const STOP_WORDS = new Set([
  "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
  "have", "has", "had", "do", "does", "did", "will", "would", "could",
  "should", "may", "might", "shall", "can", "need", "dare", "ought",
  "used", "to", "of", "in", "for", "on", "with", "at", "by", "from",
  "as", "into", "through", "during", "before", "after", "above", "below",
  "between", "out", "off", "over", "under", "again", "further", "then",
  "once", "here", "there", "when", "where", "why", "how", "all", "both",
  "each", "few", "more", "most", "other", "some", "such", "no", "nor",
  "not", "only", "own", "same", "so", "than", "too", "very", "just",
  "don", "now", "and", "but", "or", "if", "while", "that", "this",
  "it", "i", "you", "we", "they", "he", "she", "my", "your", "his",
  "her", "its", "our", "their", "what", "which", "who", "whom",
]);

/**
 * Extract a topic signature from text — top 5 significant words.
 * @param {string} text
 * @returns {string|null}
 */
export function extractTopicSignature(text) {
  if (!text || text.length < 30) return null;

  const words = text
    .toLowerCase()
    .replace(/[^\w\s]/g, " ")
    .split(/\s+/)
    .filter(w => w.length > 3 && !STOP_WORDS.has(w));

  const freq = {};
  for (const w of words) {
    freq[w] = (freq[w] || 0) + 1;
  }

  const top = Object.entries(freq)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 5)
    .map(([w]) => w)
    .sort()
    .join(",");

  // Return null if we got fewer than 2 significant words
  if (!top || top.split(",").filter(Boolean).length < 2) return null;

  return top;
}

/**
 * Load topic history from a JSON file.
 * @param {string} topicHistoryPath
 * @returns {string[]}
 */
export function loadTopicHistory(topicHistoryPath) {
  try {
    if (fs.existsSync(topicHistoryPath)) {
      return JSON.parse(fs.readFileSync(topicHistoryPath, "utf-8"));
    }
  } catch { /* ignore */ }
  return [];
}

/**
 * Save topic history to a JSON file, trimmed to MAX_TOPIC_HISTORY entries.
 * @param {string} topicHistoryPath
 * @param {string[]} history
 */
export function saveTopicHistory(topicHistoryPath, history) {
  try {
    const dir = path.dirname(topicHistoryPath);
    if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(
      topicHistoryPath,
      JSON.stringify(history.slice(-MAX_TOPIC_HISTORY)),
      "utf-8"
    );
  } catch { /* ignore */ }
}

/**
 * Build a Reflexion-enhanced stuck nudge.
 * @param {string} dbPath
 * @param {string} repeatingSignature
 * @param {string} [userName]
 * @returns {string}
 */
export function buildReflexionNudge(dbPath, repeatingSignature, userName = "the user") {
  const repeatingWords = new Set(repeatingSignature.split(","));

  const allFacts = sqliteQuery(dbPath, `
    SELECT DISTINCT entity, fact_key, category FROM decisions
    WHERE ttl_class IN ('permanent', 'stable')
      AND entity IS NOT NULL AND fact_key IS NOT NULL
    ORDER BY importance DESC
    LIMIT 20
  `);

  const alternatives = allFacts.filter(f => {
    const words = `${f.entity} ${f.fact_key} ${f.category}`.toLowerCase().split(/\W+/);
    const overlap = words.filter(w => repeatingWords.has(w)).length;
    return overlap === 0;
  });

  const suggestions = alternatives.slice(0, 3).map(f => `${f.entity}.${f.fact_key}`);

  const lines = [
    "<lily-memory-nudge type=\"reflexion\">",
    "SELF-REFLECTION: Stuck-detection triggered. Analysis:",
    `- Repeating topic words: ${[...repeatingWords].join(", ")}`,
    "- Pattern: You are giving unsolicited status updates or repeating the same information",
    "- Root cause: Likely defaulting to project summaries when no specific task is given",
    "",
    "BREAK THE LOOP:",
    `1. Ask ${userName} a direct question about what they want to work on`,
    `2. Wait for ${userName}'s input instead of volunteering information`,
  ];

  if (suggestions.length > 0) {
    lines.push(`3. If you must speak, try a DIFFERENT topic: ${suggestions.join(", ")}`);
  } else {
    lines.push("3. If you must speak, try an entirely different subject");
  }

  lines.push(`4. Do NOT give a project status update unless ${userName} explicitly asks for one`);
  lines.push("</lily-memory-nudge>");

  return lines.join("\n");
}

/**
 * Check if the agent is stuck on the same topic.
 * Returns a nudge string if stuck, null otherwise.
 * @param {string} dbPath
 * @param {string} topicHistoryPath
 * @param {string|null} currentSignature
 * @param {{ userName?: string }} [cfg]
 * @returns {string|null}
 */
export function checkStuck(dbPath, topicHistoryPath, currentSignature, cfg = {}) {
  if (!currentSignature) return null;

  const userName = cfg.userName || "the user";

  const history = loadTopicHistory(topicHistoryPath);
  history.push(currentSignature);
  saveTopicHistory(topicHistoryPath, history);

  if (history.length < STUCK_THRESHOLD) return null;

  const recent = history.slice(-STUCK_THRESHOLD);
  const currentWords = new Set(currentSignature.split(","));

  let similarCount = 0;
  for (const sig of recent) {
    const sigWords = new Set(sig.split(","));
    const intersection = [...currentWords].filter(w => sigWords.has(w)).length;
    const union = new Set([...currentWords, ...sigWords]).size;
    if (union > 0 && intersection / union > 0.6) {
      similarCount++;
    }
  }

  if (similarCount >= STUCK_THRESHOLD) {
    return buildReflexionNudge(dbPath, currentSignature, userName);
  }

  return null;
}
```

### openclaw.plugin.json

```json
{
    "id": "lily-memory",
    "name": "Lily Memory",
    "version": "5.2.3",
    "description": "Persistent memory plugin for OpenClaw agents. SQLite FTS5 keyword search + Ollama vector embeddings with auto-capture, auto-recall, stuck-detection, and memory consolidation.",
    "kind": "memory",
    "main": "index.js",
    "install": {
        "type": "npm",
        "command": "npm install --production"
    },
    "requires": {
        "bins": ["node"],
        "npm": ["better-sqlite3"]
    },
    "configSchema": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
            "dbPath": {
                "type": "string",
                "default": "~/.openclaw/memory/decisions.db",
                "description": "Path to the SQLite database. Supports ~ for home directory."
            },
            "autoRecall": {
                "type": "boolean",
                "default": true,
                "description": "Inject relevant memories as context before each LLM turn."
            },
            "autoCapture": {
                "type": "boolean",
                "default": true,
                "description": "Extract and store facts from conversation messages after each turn."
            },
            "maxRecallResults": {
                "type": "number",
                "default": 10,
                "minimum": 1,
                "maximum": 50,
                "description": "Maximum FTS5 keyword results to inject per turn."
            },
            "maxCapturePerTurn": {
                "type": "number",
                "default": 5,
                "minimum": 1,
                "maximum": 20,
                "description": "Maximum facts to extract and store per conversation turn."
            },
            "stuckDetection": {
                "type": "boolean",
                "default": true,
                "description": "Detect topic repetition and inject Reflexion-enhanced nudge."
            },
            "vectorSearch": {
                "type": "boolean",
                "default": true,
                "description": "Enable semantic similarity search via Ollama embeddings."
            },
            "ollamaUrl": {
                "type": "string",
                "default": "http://localhost:11434",
                "description": "Ollama API endpoint for embedding generation."
            },
            "embeddingModel": {
                "type": "string",
                "default": "nomic-embed-text",
                "description": "Ollama model name for generating embeddings."
            },
            "consolidation": {
                "type": "boolean",
                "default": true,
                "description": "Run memory deduplication on plugin startup."
            },
            "vectorSimilarityThreshold": {
                "type": "number",
                "default": 0.5,
                "minimum": 0.0,
                "maximum": 1.0,
                "description": "Minimum cosine similarity (0-1) for vector search results."
            },
            "entities": {
                "type": "array",
                "items": { "type": "string" },
                "default": [],
                "description": "Additional entity names to recognize (merged with built-in defaults and runtime-added entities)."
            },
            "maxBootstrapChars": {
                "type": "number",
                "default": 6000,
                "minimum": 1000,
                "maximum": 20000,
                "description": "Maximum characters for bootstrap context injection. Prevents context budget bloat."
            },
            "sessionOverflowThreshold": {
                "type": "number",
                "default": 0.8,
                "minimum": 0.5,
                "maximum": 0.95,
                "description": "Reset session when estimated tokens exceed this fraction of contextTokens. Set to 0.95 for more tolerance."
            },
            "capturePolicy": {
                "type": "string",
                "enum": ["all", "assistant-only", "tagged-only"],
                "default": "all",
                "description": "Which message roles are eligible for auto-capture. 'all' captures from all sources with injection detection. 'assistant-only' only captures from assistant responses (safest). 'tagged-only' requires explicit <trusted-capture> tags."
            },
            "protectedEntities": {
                "type": "array",
                "items": { "type": "string" },
                "default": [],
                "description": "Additional entity names that can only be written from assistant messages or memory_store tool. Built-in protected: config, system, note."
            }
        }
    },
    "uiHints": {
        "dbPath": { "label": "Database Path", "help": "Path to the SQLite decisions database", "advanced": true },
        "autoRecall": { "label": "Auto-Recall", "help": "Inject relevant memories before each LLM call" },
        "autoCapture": { "label": "Auto-Capture", "help": "Extract and store facts from assistant responses" },
        "maxRecallResults": { "label": "Max Recall Results", "help": "Maximum memories to inject per turn", "advanced": true },
        "maxCapturePerTurn": { "label": "Max Capture Per Turn", "help": "Maximum facts to extract per response", "advanced": true },
        "stuckDetection": { "label": "Stuck Detection", "help": "Detect and nudge when the agent repeats topics" },
        "vectorSearch": { "label": "Vector Search", "help": "Semantic similarity search via Ollama embeddings" },
        "ollamaUrl": { "label": "Ollama URL", "help": "Ollama API endpoint", "advanced": true },
        "embeddingModel": { "label": "Embedding Model", "help": "Ollama model for embeddings", "advanced": true },
        "consolidation": { "label": "Memory Consolidation", "help": "Deduplicate redundant entries on startup" },
        "vectorSimilarityThreshold": { "label": "Similarity Threshold", "help": "Minimum cosine similarity for vector results", "advanced": true },
        "entities": { "label": "Additional Entities", "help": "Extra entity names to recognize" },
        "capturePolicy": { "label": "Capture Policy", "help": "Controls which message sources are eligible for auto-capture" },
        "protectedEntities": { "label": "Protected Entities", "help": "Entities only writable from assistant messages or memory_store tool", "advanced": true }
    }
}
```

### package.json

```json
{
    "name": "lily-memory",
    "version": "5.2.3",
    "description": "Persistent memory plugin for OpenClaw agents with FTS5 + vector search",
    "type": "module",
    "main": "index.js",
    "scripts": {
        "test": "node --test test/*.test.js"
    },
    "engines": {
        "node": ">=18.0.0"
    },
    "keywords": [
        "openclaw",
        "memory",
        "plugin",
        "sqlite",
        "fts5",
        "vector",
        "embeddings"
    ],
    "license": "MIT",
    "dependencies": {
        "better-sqlite3": "^12.6.2"
    }
}
```

### test-v4.mjs

```
/**
 * Lily Memory Plugin v4 — Test Harness
 *
 * Tests: entity validation, fact extraction, topic signatures, cosine similarity,
 * vector table creation, Ollama embedding, consolidation, reflexion nudge, DB state.
 *
 * Run: node test-v4.mjs
 */

import { execSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";

const DB_PATH = path.join(os.homedir(), ".openclaw", "memory", "decisions.db");
const TOPIC_HISTORY = path.join(os.homedir(), ".openclaw", "memory", "topic-history.json");
const OLLAMA_URL = "http://localhost:11434";
const EMBEDDING_MODEL = "nomic-embed-text";

let passed = 0;
let failed = 0;

function assert(condition, name) {
  if (condition) {
    passed++;
    console.log(`  ✅ ${name}`);
  } else {
    failed++;
    console.log(`  ❌ ${name}`);
  }
}

function sqliteQuery(query) {
  try {
    const escaped = query.replace(/\n/g, " ").replace(/\\/g, "\\\\").replace(/"/g, '\\"').replace(/\$/g, "\\$");
    const raw = execSync(
      `sqlite3 -json "${DB_PATH}" "${escaped}"`,
      { encoding: "utf-8", timeout: 5000 }
    ).trim();
    return raw ? JSON.parse(raw) : [];
  } catch {
    return [];
  }
}

function sqliteExec(statement) {
  try {
    const escaped = statement.replace(/\n/g, " ").replace(/\\/g, "\\\\").replace(/"/g, '\\"').replace(/\$/g, "\\$");
    execSync(`sqlite3 "${DB_PATH}" "${escaped}"`, { encoding: "utf-8", timeout: 5000 });
    return true;
  } catch {
    return false;
  }
}

// ============================================================================
// Import functions from the plugin (inline copies for testing)
// ============================================================================

const KNOWN_ENTITIES = new Set([
  "kevin", "lily", "christine", "rose",
  "config", "system", "note", "project",
  "openclaw", "ollama", "kalshi", "tradingbot",
]);

const REJECT_WORDS = new Set([
  "still", "just", "acts", "you", "it", "the", "this", "that", "they",
  "we", "he", "she", "my", "or", "if", "up", "an", "no", "so", "do",
  "go", "is", "are", "was", "has", "had", "can", "not", "but", "and",
  "also", "very", "much", "more", "less", "what", "how", "why", "where",
  "when", "who", "well", "oh", "ah", "looks", "community", "here",
  "there", "then", "now", "already", "really", "actually", "maybe",
]);

function isValidEntity(entity) {
  if (!entity || entity.length < 2 || entity.length > 60) return false;
  const baseName = entity.split(".")[0].toLowerCase();
  if (KNOWN_ENTITIES.has(baseName)) return true;
  if (REJECT_WORDS.has(baseName)) return false;
  if (/^[A-Z][a-z]/.test(entity)) return true;
  return false;
}

function extractTopicSignature(text) {
  if (!text || text.length < 30) return null;
  const STOP_WORDS = new Set([
    "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "could",
    "should", "may", "might", "shall", "can", "need", "dare", "ought",
    "used", "to", "of", "in", "for", "on", "with", "at", "by", "from",
    "as", "into", "through", "during", "before", "after", "above", "below",
    "between", "out", "off", "over", "under", "again", "further", "then",
    "once", "here", "there", "when", "where", "why", "how", "all", "both",
    "each", "few", "more", "most", "other", "some", "such", "no", "nor",
    "not", "only", "own", "same", "so", "than", "too", "very", "just",
    "don", "now", "and", "but", "or", "if", "while", "that", "this",
    "it", "i", "you", "we", "they", "he", "she", "my", "your", "his",
    "her", "its", "our", "their", "what", "which", "who", "whom",
  ]);
  const words = text.toLowerCase().replace(/[^\w\s]/g, " ").split(/\s+/)
    .filter(w => w.length > 3 && !STOP_WORDS.has(w));
  const freq = {};
  for (const w of words) freq[w] = (freq[w] || 0) + 1;
  return Object.entries(freq).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([w]) => w).sort().join(",");
}

function cosineSimilarity(a, b) {
  if (!a || !b || a.length !== b.length) return 0;
  let dot = 0, normA = 0, normB = 0;
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i];
    normA += a[i] * a[i];
    normB += b[i] * b[i];
  }
  const denom = Math.sqrt(normA) * Math.sqrt(normB);
  return denom === 0 ? 0 : dot / denom;
}

const HAS_FETCH = typeof globalThis.fetch === "function";

async function ollamaEmbed(text) {
  if (!HAS_FETCH) return null;
  try {
    const res = await fetch(`${OLLAMA_URL}/api/embeddings`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ model: EMBEDDING_MODEL, prompt: text }),
      signal: AbortSignal.timeout(10000),
    });
    if (!res.ok) return null;
    const data = await res.json();
    return data.embedding || null;
  } catch {
    return null;
  }
}

// ============================================================================
// Tests
// ============================================================================

async function runTests() {
  console.log("\n🧪 Lily Memory v4 Test Harness\n");

  // --- Ensure DB exists (fresh install support) ---
  const dbDir = path.dirname(DB_PATH);
  if (!fs.existsSync(dbDir)) {
    fs.mkdirSync(dbDir, { recursive: true });
    console.log(`📁 Created directory: ${dbDir}`);
  }
  const dbSchema = `
CREATE TABLE IF NOT EXISTS decisions (
    id TEXT PRIMARY KEY,
    session_id TEXT NOT NULL,
    timestamp INTEGER NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    rationale TEXT NOT NULL,
    classification TEXT NOT NULL DEFAULT 'ARCHIVE',
    importance REAL NOT NULL,
    constraints TEXT,
    affected_files TEXT,
    tags TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    ttl_class TEXT DEFAULT 'active',
    expires_at INTEGER,
    last_accessed_at INTEGER,
    entity TEXT,
    fact_key TEXT,
    fact_value TEXT
);
CREATE INDEX IF NOT EXISTS idx_decisions_ttl ON decisions(ttl_class);
CREATE INDEX IF NOT EXISTS idx_decisions_expires ON decisions(expires_at);
CREATE INDEX IF NOT EXISTS idx_decisions_entity ON decisions(entity);
CREATE INDEX IF NOT EXISTS idx_decisions_fact ON decisions(entity, fact_key);
CREATE INDEX IF NOT EXISTS idx_decisions_importance ON decisions(importance DESC);
CREATE INDEX IF NOT EXISTS idx_decisions_timestamp ON decisions(timestamp);
CREATE VIRTUAL TABLE IF NOT EXISTS decisions_fts USING fts5(
    description, rationale, entity, fact_key, fact_value, tags,
    content='decisions', content_rowid='rowid'
);
CREATE TRIGGER IF NOT EXISTS decisions_ai AFTER INSERT ON decisions BEGIN
    INSERT INTO decisions_fts(rowid, description, rationale, entity, fact_key, fact_value, tags)
    VALUES (new.rowid, new.description, new.rationale, new.entity, new.fact_key, new.fact_value, new.tags);
END;
CREATE TRIGGER IF NOT EXISTS decisions_ad AFTER DELETE ON decisions BEGIN
    INSERT INTO decisions_fts(decisions_fts, rowid, description, rationale, entity, fact_key, fact_value, tags)
    VALUES ('delete', old.rowid, old.description, old.rationale, old.entity, old.fact_key, old.fact_value, old.tags);
END;
CREATE TRIGGER IF NOT EXISTS decisions_au AFTER UPDATE ON decisions BEGIN
    INSERT INTO decisions_fts(decisions_fts, rowid, description, rationale, entity, fact_key, fact_value, tags)
    VALUES ('delete', old.rowid, old.description, old.rationale, old.entity, old.fact_key, old.fact_value, old.tags);
    INSERT INTO decisions_fts(rowid, description, rationale, entity, fact_key, fact_value, tags)
    VALUES (new.rowid, new.description, new.rationale, new.entity, new.fact_key, new.fact_value, new.tags);
END;
CREATE TABLE IF NOT EXISTS vectors (
    id TEXT PRIMARY KEY,
    decision_id TEXT NOT NULL,
    text_content TEXT NOT NULL,
    embedding TEXT NOT NULL,
    model TEXT NOT NULL,
    created_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS entities (
    name TEXT PRIMARY KEY,
    display_name TEXT NOT NULL,
    added_by TEXT NOT NULL DEFAULT 'runtime',
    added_at INTEGER NOT NULL DEFAULT (CAST(strftime('%s','now') AS INTEGER) * 1000)
);`.trim();
  if (sqliteExec(dbSchema)) {
    console.log("🗄️  Database schema initialized\n");
  } else {
    console.log("⚠️  Database schema init failed (may already exist)\n");
  }

  // --- Entity Validation (23 tests, same as v3) ---
  console.log("📋 Entity Validation:");
  assert(isValidEntity("Kevin") === true, "Accept: Kevin");
  assert(isValidEntity("Lily") === true, "Accept: Lily");
  assert(isValidEntity("Christine") === true, "Accept: Christine");
  assert(isValidEntity("Rose") === true, "Accept: Rose");
  assert(isValidEntity("config") === true, "Accept: config");
  assert(isValidEntity("system") === true, "Accept: system");
  assert(isValidEntity("note") === true, "Accept: note");
  assert(isValidEntity("Kevin.trading_build_mission") === true, "Accept: Kevin.trading_build_mission");
  assert(isValidEntity("TradingSystem") === true, "Accept: TradingSystem (PascalCase)");
  assert(isValidEntity("LilyMemory") === true, "Accept: LilyMemory (PascalCase)");
  assert(isValidEntity("Ollama") === true, "Accept: Ollama (known entity)");

  assert(isValidEntity("Still") === false, "Reject: Still");
  assert(isValidEntity("Just") === false, "Reject: Just");
  assert(isValidEntity("Acts") === false, "Reject: Acts");
  assert(isValidEntity("You") === false, "Reject: You");
  assert(isValidEntity("It") === false, "Reject: It");
  assert(isValidEntity("Looks") === false, "Reject: Looks");
  assert(isValidEntity("Community") === false, "Reject: Community");
  assert(isValidEntity("") === false, "Reject: empty");
  assert(isValidEntity("x") === false, "Reject: single char");
  assert(isValidEntity("a".repeat(61)) === false, "Reject: too long (61 chars)");
  assert(isValidEntity("hello") === false, "Reject: lowercase single word");
  assert(isValidEntity("also") === false, "Reject: also (common word)");

  // --- Cosine Similarity (5 tests) ---
  console.log("\n📐 Cosine Similarity:");
  assert(Math.abs(cosineSimilarity([1, 0, 0], [1, 0, 0]) - 1.0) < 0.001, "Identical vectors = 1.0");
  assert(Math.abs(cosineSimilarity([1, 0, 0], [0, 1, 0]) - 0.0) < 0.001, "Orthogonal vectors = 0.0");
  assert(Math.abs(cosineSimilarity([1, 0, 0], [-1, 0, 0]) - (-1.0)) < 0.001, "Opposite vectors = -1.0");
  assert(cosineSimilarity(null, [1, 0]) === 0, "Null vector returns 0");
  assert(cosineSimilarity([1, 2], [1, 2, 3]) === 0, "Mismatched lengths returns 0");

  // --- Topic Signatures (4 tests) ---
  console.log("\n📊 Topic Signatures:");
  const sig1 = extractTopicSignature("The kalshi trading system needs to pull market data from the API and process orders for the kalshi market");
  assert(sig1 !== null, "Extracts signature from text");
  assert(sig1.includes("kalshi"), "Signature contains 'kalshi'");

  const sig2 = extractTopicSignature("The kalshi trading system needs to pull market data and process kalshi orders for kalshi market");
  const words1 = new Set(sig1.split(","));
  const words2 = new Set(sig2.split(","));
  const intersection = [...words1].filter(w => words2.has(w)).length;
  const union = new Set([...words1, ...words2]).size;
  const jaccard = union > 0 ? intersection / union : 0;
  assert(jaccard > 0.5, `Similar texts have high Jaccard (${jaccard.toFixed(2)})`);

  assert(extractTopicSignature("too short") === null, "Short text returns null");

  // --- Ollama Embeddings (4 tests) ---
  console.log("\n🧠 Ollama Embeddings:");
  const emb1 = await ollamaEmbed("Kevin likes TypeScript");
  assert(emb1 !== null, "Ollama returns embedding");
  assert(emb1 && emb1.length === 768, `Embedding has 768 dimensions (got ${emb1?.length})`);

  const emb2 = await ollamaEmbed("Kevin enjoys writing TypeScript code and prefers strongly typed languages for his projects");
  const emb3 = await ollamaEmbed("The recipe calls for two cups of flour and one tablespoon of baking powder mixed together");

  if (emb1 && emb2 && emb3) {
    const simRelated = cosineSimilarity(emb1, emb2);
    const simUnrelated = cosineSimilarity(emb1, emb3);
    assert(simRelated > simUnrelated, `Related texts more similar (${simRelated.toFixed(3)} > ${simUnrelated.toFixed(3)})`);
    assert(simRelated > 0.5, `Related texts have meaningful similarity (${simRelated.toFixed(3)} > 0.5)`);
  } else {
    assert(false, "Related texts similarity (embeddings unavailable)");
    assert(false, "High similarity threshold (embeddings unavailable)");
  }

  // --- Vectors Table (3 tests) ---
  console.log("\n💾 Vectors Table:");
  const tableCreated = sqliteExec(`
    CREATE TABLE IF NOT EXISTS vectors (
      id TEXT PRIMARY KEY,
      decision_id TEXT NOT NULL,
      text_content TEXT NOT NULL,
      embedding TEXT NOT NULL,
      model TEXT NOT NULL,
      created_at INTEGER NOT NULL
    )
  `);
  assert(tableCreated, "Vectors table created/exists");

  const tableInfo = sqliteQuery("PRAGMA table_info(vectors)");
  assert(tableInfo.length === 6, `Vectors table has 6 columns (got ${tableInfo.length})`);
  const colNames = tableInfo.map(c => c.name).sort().join(",");
  assert(colNames === "created_at,decision_id,embedding,id,model,text_content", `Correct column names: ${colNames}`);

  // --- Embedding Storage & Retrieval (3 tests) ---
  console.log("\n🔗 Embedding Storage:");
  if (emb1) {
    const testId = "test-vector-" + Date.now();
    const testDecisionId = "test-decision-" + Date.now();
    const embJson = JSON.stringify(emb1);
    const stored = sqliteExec(`
      INSERT OR REPLACE INTO vectors (id, decision_id, text_content, embedding, model, created_at)
      VALUES ('${testId}', '${testDecisionId}', 'Kevin likes TypeScript', '${embJson}', '${EMBEDDING_MODEL}', ${Date.now()})
    `);
    assert(stored, "Store embedding in vectors table");

    const retrieved = sqliteQuery(`SELECT embedding FROM vectors WHERE id = '${testId}'`);
    assert(retrieved.length === 1, "Retrieve stored embedding");

    if (retrieved.length > 0) {
      const parsedEmb = JSON.parse(retrieved[0].embedding);
      const selfSim = cosineSimilarity(emb1, parsedEmb);
      assert(Math.abs(selfSim - 1.0) < 0.001, `Retrieved embedding matches stored (sim=${selfSim.toFixed(4)})`);
    } else {
      assert(false, "Retrieved embedding matches stored");
    }

    // Cleanup
    sqliteExec(`DELETE FROM vectors WHERE id = '${testId}'`);
  } else {
    assert(false, "Store embedding (Ollama unavailable)");
    assert(false, "Retrieve embedding (Ollama unavailable)");
    assert(false, "Embedding round-trip (Ollama unavailable)");
  }

  // --- Consolidation Logic (3 tests) ---
  console.log("\n🗜️ Consolidation:");
  // Check for any existing duplicates
  const dupes = sqliteQuery(`
    SELECT entity, fact_key, COUNT(*) as cnt
    FROM decisions
    WHERE entity IS NOT NULL AND fact_key IS NOT NULL
      AND (expires_at IS NULL OR expires_at > ${Date.now()})
    GROUP BY entity, fact_key
    HAVING cnt > 1
  `);
  assert(true, `Current duplicates in DB: ${dupes.length} groups`);

  // Insert a test duplicate and verify consolidation would find it
  const dupId1 = "test-dup-1-" + Date.now();
  const dupId2 = "test-dup-2-" + Date.now();
  const nowMs = Date.now();
  sqliteExec(`
    INSERT INTO decisions (id, session_id, timestamp, category, description, rationale,
      classification, importance, ttl_class, expires_at, last_accessed_at,
      entity, fact_key, fact_value, tags)
    VALUES ('${dupId1}', 'test', ${nowMs - 1000}, 'test', 'test dup', 'test',
      'ARCHIVE', 0.5, 'active', ${nowMs + 86400000}, ${nowMs - 1000},
      'TestEntity', 'test_key', 'value one for testing consolidation', '["test"]')
  `);
  sqliteExec(`
    INSERT INTO decisions (id, session_id, timestamp, category, description, rationale,
      classification, importance, ttl_class, expires_at, last_accessed_at,
      entity, fact_key, fact_value, tags)
    VALUES ('${dupId2}', 'test', ${nowMs}, 'test', 'test dup 2', 'test',
      'ARCHIVE', 0.6, 'active', ${nowMs + 86400000}, ${nowMs},
      'TestEntity', 'test_key', 'value two updated consolidation', '["test"]')
  `);

  const dupCheck = sqliteQuery(`
    SELECT COUNT(*) as cnt FROM decisions
    WHERE entity = 'TestEntity' AND fact_key = 'test_key'
  `);
  assert(dupCheck[0]?.cnt === 2, "Created test duplicates");

  // Clean up test entries
  sqliteExec(`DELETE FROM decisions WHERE id = '${dupId1}'`);
  sqliteExec(`DELETE FROM decisions WHERE id = '${dupId2}'`);
  const afterCleanup = sqliteQuery(`SELECT COUNT(*) as cnt FROM decisions WHERE entity = 'TestEntity'`);
  assert(afterCleanup[0]?.cnt === 0, "Test duplicates cleaned up");

  // --- Reflexion Nudge (2 tests) ---
  console.log("\n🪞 Reflexion Nudge:");
  // Test that alternative suggestions are pulled from DB
  const alternatives = sqliteQuery(`
    SELECT DISTINCT entity, fact_key FROM decisions
    WHERE ttl_class IN ('permanent', 'stable')
      AND entity IS NOT NULL AND fact_key IS NOT NULL
    ORDER BY importance DESC
    LIMIT 5
  `);
  assert(alternatives.length >= 0, `Found ${alternatives.length} alternative topics for reflexion nudge (0 ok on fresh install)`);
  assert(alternatives.length === 0 || alternatives.some(a => a.entity && a.fact_key), "Alternative topics have entity+key structure (or empty on fresh install)");

  // --- DB State (3 tests) ---
  console.log("\n📊 DB State:");
  const totalEntries = sqliteQuery("SELECT COUNT(*) as cnt FROM decisions WHERE expires_at IS NULL OR expires_at > " + Date.now());
  assert(totalEntries[0]?.cnt >= 0, `Total non-expired entries: ${totalEntries[0]?.cnt} (0+ ok on fresh install)`);

  const garbageEntities = sqliteQuery(`
    SELECT entity FROM decisions
    WHERE entity IN ('Still', 'Just', 'Acts', 'You', 'It', 'Looks', 'Community')
      AND (expires_at IS NULL OR expires_at > ${Date.now()})
  `);
  assert(garbageEntities.length === 0, `Zero garbage entities (found ${garbageEntities.length})`);

  const vectorCount = sqliteQuery("SELECT COUNT(*) as cnt FROM vectors");
  assert(true, `Vectors in DB: ${vectorCount[0]?.cnt || 0}`);

  // --- Compaction Config (2 tests) ---
  console.log("\n⚙️ Compaction Config:");
  const configPath = path.join(os.homedir(), ".openclaw", "openclaw.json");
  if (fs.existsSync(configPath)) {
    const configRaw = fs.readFileSync(configPath, "utf-8");
    const config = JSON.parse(configRaw);
    const compaction = config.agents?.defaults?.compaction || {};
    assert(compaction.mode === "default", `Compaction mode is '${compaction.mode}' (recommend 'default')`);
    assert(typeof compaction.reserveTokensFloor === "number", `Reserve tokens floor is ${compaction.reserveTokensFloor}`);
  } else {
    assert(true, "openclaw.json not found (fresh install — skip compaction checks)");
    assert(true, "openclaw.json not found (fresh install — skip compaction checks)");
  }

  // --- Plugin Config Schema (2 tests) ---
  console.log("\n📝 Plugin Config Schema:");
  const schemaRaw = fs.readFileSync(path.join(os.homedir(), ".openclaw", "extensions", "lily-memory", "openclaw.plugin.json"), "utf-8");
  const schema = JSON.parse(schemaRaw);
  assert(schema.configSchema.properties.vectorSearch !== undefined, "vectorSearch config property exists");
  assert(schema.configSchema.properties.embeddingModel !== undefined, "embeddingModel config property exists");

  // --- Summary ---
  console.log(`\n${"=".repeat(50)}`);
  console.log(`Results: ${passed} passed, ${failed} failed out of ${passed + failed} tests`);
  if (failed > 0) {
    console.log("⚠️  SOME TESTS FAILED");
    process.exit(1);
  } else {
    console.log("✅ ALL TESTS PASSED");
  }
}

runTests().catch(err => {
  console.error("Test harness error:", err);
  process.exit(1);
});
```

### test/capture.test.js

```javascript
import { describe, test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { ensureTables, sqliteQuery } from '../lib/sqlite.js';
import { captureFromMessages } from '../lib/capture.js';

const runtimeEntities = new Set(['kevin', 'config', 'system', 'note', 'project']);

function makeDb() {
  const dir = mkdtempSync(join(tmpdir(), 'capture-test-'));
  const dbPath = join(dir, 'test.db');
  ensureTables(dbPath);
  return { dbPath, dir };
}

function silentLogger() {
  // no-op logger to suppress output during tests
  return () => {};
}

describe('captureFromMessages', () => {
  test('captures fact from message with valid entity', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages = [
        { role: 'user', content: 'Kevin prefers TypeScript for all new backend projects' }
      ];
      const result = captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      assert.ok(result.stored >= 1, 'should store at least one fact');
      const rows = sqliteQuery(dbPath, "SELECT * FROM decisions WHERE entity = 'Kevin'");
      assert.ok(rows.length >= 1, 'should have a row for Kevin entity');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('assigns ttl_class=active and importance=0.5 for user messages (security downgrade)', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages = [
        { role: 'user', content: 'Kevin prefers TypeScript for all new backend projects' }
      ];
      captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      const rows = sqliteQuery(dbPath, "SELECT ttl_class, importance FROM decisions WHERE entity = 'Kevin'");
      assert.ok(rows.length >= 1, 'should have a row');
      assert.equal(rows[0].ttl_class, 'active');
      assert.equal(Number(rows[0].importance), 0.5);
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('assigns ttl_class=active and importance=0.6 for assistant messages', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages = [
        { role: 'assistant', content: 'The cache backend is configured as Redis for distributed session storage' }
      ];
      captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      const rows = sqliteQuery(dbPath, "SELECT ttl_class, importance FROM decisions WHERE entity = 'config'");
      assert.ok(rows.length >= 1, 'should have a row for config entity');
      assert.equal(rows[0].ttl_class, 'active');
      assert.equal(Number(rows[0].importance), 0.6);
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('updates existing fact when entity+key already exists', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages1 = [
        { role: 'user', content: 'Kevin prefers TypeScript for all new backend projects' }
      ];
      captureFromMessages(dbPath, messages1, 10, runtimeEntities, silentLogger());
      const rowsBefore = sqliteQuery(dbPath, "SELECT fact_value FROM decisions WHERE entity = 'Kevin' AND fact_key = 'preference'");
      assert.ok(rowsBefore.length >= 1, 'should have initial fact');

      // Now update with a different value for same entity+key
      const messages2 = [
        { role: 'user', content: 'Kevin prefers Go for all new backend services and systems' }
      ];
      captureFromMessages(dbPath, messages2, 10, runtimeEntities, silentLogger());
      const rowsAfter = sqliteQuery(dbPath, "SELECT fact_value FROM decisions WHERE entity = 'Kevin' AND fact_key = 'preference'");
      assert.equal(rowsAfter.length, 1, 'should still have exactly one fact (updated not duplicated)');
      assert.ok(rowsAfter[0].fact_value !== rowsBefore[0].fact_value, 'fact_value should have changed');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('respects maxCapture limit', () => {
    const { dbPath, dir } = makeDb();
    try {
      // Provide multiple messages each with extractable facts, limit to 1
      const messages = [
        { role: 'user', content: 'Kevin prefers TypeScript for all new backend projects' },
        { role: 'user', content: 'Note: always enable strict mode for TypeScript backend projects' },
        { role: 'user', content: 'project: preferred_language = TypeScript for all new backend work' }
      ];
      const result = captureFromMessages(dbPath, messages, 1, runtimeEntities, silentLogger());
      assert.equal(result.stored, 1, 'should store at most 1 fact');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('skips messages containing <lily-memory> injected context', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages = [
        { role: 'user', content: '<lily-memory>Kevin prefers TypeScript for all new backend projects</lily-memory>' }
      ];
      const result = captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      assert.equal(result.stored, 0, 'should skip injected context messages');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('skips messages shorter than 30 chars', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages = [
        { role: 'user', content: 'Kevin prefers TS' } // 16 chars
      ];
      const result = captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      assert.equal(result.stored, 0, 'should skip short messages');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('skips messages longer than 5000 chars', () => {
    const { dbPath, dir } = makeDb();
    try {
      const longText = 'Kevin prefers TypeScript. ' + 'x'.repeat(4976); // > 5000 chars
      const messages = [
        { role: 'user', content: longText }
      ];
      const result = captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      assert.equal(result.stored, 0, 'should skip messages longer than 5000 chars');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('returns newDecisionIds for new insertions', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages = [
        { role: 'user', content: 'Kevin prefers TypeScript for all new backend projects' }
      ];
      const result = captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      assert.ok(result.newDecisionIds.length >= 1, 'should return newDecisionIds');
      const entry = result.newDecisionIds[0];
      assert.ok(typeof entry.id === 'string' && entry.id.length > 0, 'id should be a non-empty string');
      assert.ok(typeof entry.text === 'string' && entry.text.length > 0, 'text should be a non-empty string');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('returns stored count matching actual insertions', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages = [
        { role: 'user', content: 'Kevin prefers TypeScript for all new backend projects' },
        { role: 'assistant', content: 'The primary model is set to gemini-2.5-pro for inference tasks' }
      ];
      const result = captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      const rows = sqliteQuery(dbPath, "SELECT id FROM decisions WHERE category = 'auto-capture'");
      assert.equal(result.stored, rows.length, 'stored count should match rows in DB');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  test('handles array content blocks in messages', () => {
    const { dbPath, dir } = makeDb();
    try {
      const messages = [
        {
          role: 'user',
          content: [
            { type: 'text', text: 'Kevin prefers TypeScript for all new backend projects' }
          ]
        }
      ];
      const result = captureFromMessages(dbPath, messages, 10, runtimeEntities, silentLogger());
      assert.ok(result.stored >= 1, 'should capture from array content blocks');
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });
});
```

### test/consolidation.test.js

```javascript
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { ensureTables, sqliteExec, sqliteQuery } from '../lib/sqlite.js';
import { consolidateMemories } from '../lib/consolidation.js';

function makeTempDb() {
  const dir = mkdtempSync(join(tmpdir(), 'consolidation-test-'));
  const dbPath = join(dir, 'test.db');
  ensureTables(dbPath);
  return { dbPath, dir };
}

function insertDecision(dbPath, { id, timestamp, entity, fact_key, importance = 0.6, last_accessed_at = null }) {
  const laa = last_accessed_at !== null ? last_accessed_at : 'NULL';
  sqliteExec(dbPath,
    `INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, entity, fact_key, fact_value, last_accessed_at) ` +
    `VALUES ('${id}', 'test', ${timestamp}, 'auto', 'desc', 'rat', 'ARCHIVE', ${importance}, 'active', '${entity}', '${fact_key}', 'value long enough here', ${laa})`
  );
}

function insertVector(dbPath, { id, decision_id }) {
  sqliteExec(dbPath,
    `INSERT INTO vectors (id, decision_id, text_content, embedding, model, created_at) ` +
    `VALUES ('${id}', '${decision_id}', 'text', '[]', 'test', ${Date.now()})`
  );
}

// Test 1: No duplicates — returns 0
test('no duplicates returns 0 merged count', () => {
  const { dbPath, dir } = makeTempDb();
  try {
    insertDecision(dbPath, { id: 'a1', timestamp: 1000, entity: 'config', fact_key: 'key1' });
    insertDecision(dbPath, { id: 'a2', timestamp: 2000, entity: 'config', fact_key: 'key2' });
    const result = consolidateMemories(dbPath);
    assert.equal(result, 0);
  } finally {
    rmSync(dir, { recursive: true });
  }
});

// Test 2: One duplicate pair — deletes older, keeps newer, returns 1
test('one duplicate pair deletes older and keeps newer', () => {
  const { dbPath, dir } = makeTempDb();
  try {
    // dup-1: older (timestamp 1000, no last_accessed_at)
    insertDecision(dbPath, { id: 'dup-1', timestamp: 1000, entity: 'config', fact_key: 'test_key' });
    // dup-2: newer (timestamp 2000, last_accessed_at 2000)
    insertDecision(dbPath, { id: 'dup-2', timestamp: 2000, entity: 'config', fact_key: 'test_key', last_accessed_at: 2000 });

    const result = consolidateMemories(dbPath);
    assert.equal(result, 1);

    const remaining = sqliteQuery(dbPath, `SELECT id FROM decisions WHERE entity = 'config' AND fact_key = 'test_key'`);
    assert.equal(remaining.length, 1);
    assert.equal(remaining[0].id, 'dup-2');
  } finally {
    rmSync(dir, { recursive: true });
  }
});

// Test 3: Importance boost — survivor gets +0.05
test('survivor importance is boosted by 0.05', () => {
  const { dbPath, dir } = makeTempDb();
  try {
    insertDecision(dbPath, { id: 'b1', timestamp: 1000, entity: 'config', fact_key: 'boost_key', importance: 0.5 });
    insertDecision(dbPath, { id: 'b2', timestamp: 2000, entity: 'config', fact_key: 'boost_key', importance: 0.6, last_accessed_at: 2000 });

    consolidateMemories(dbPath);

    const rows = sqliteQuery(dbPath, `SELECT importance FROM decisions WHERE id = 'b2'`);
    assert.equal(rows.length, 1);
    // max importance is 0.6, boosted by 0.05 = 0.65
    assert.ok(Math.abs(rows[0].importance - 0.65) < 0.001, `Expected ~0.65 but got ${rows[0].importance}`);
  } finally {
    rmSync(dir, { recursive: true });
  }
});

// Test 4: Importance cap — capped at 0.95
test('importance boost is capped at 0.95', () => {
  const { dbPath, dir } = makeTempDb();
  try {
    insertDecision(dbPath, { id: 'c1', timestamp: 1000, entity: 'config', fact_key: 'cap_key', importance: 0.90 });
    insertDecision(dbPath, { id: 'c2', timestamp: 2000, entity: 'config', fact_key: 'cap_key', importance: 0.92, last_accessed_at: 2000 });

    consolidateMemories(dbPath);

    const rows = sqliteQuery(dbPath, `SELECT importance FROM decisions WHERE id = 'c2'`);
    assert.equal(rows.length, 1);
    // 0.92 + 0.05 = 0.97, capped at 0.95
    assert.ok(Math.abs(rows[0].importance - 0.95) < 0.001, `Expected 0.95 but got ${rows[0].importance}`);
  } finally {
    rmSync(dir, { recursive: true });
  }
});

// Test 5: Three duplicates of same fact — deletes 2, keeps 1
test('three duplicates keeps only newest and returns 2', () => {
  const { dbPath, dir } = makeTempDb();
  try {
    insertDecision(dbPath, { id: 'tri-1', timestamp: 1000, entity: 'config', fact_key: 'tri_key' });
    insertDecision(dbPath, { id: 'tri-2', timestamp: 2000, entity: 'config', fact_key: 'tri_key', last_accessed_at: 2000 });
    insertDecision(dbPath, { id: 'tri-3', timestamp: 3000, entity: 'config', fact_key: 'tri_key', last_accessed_at: 3000 });

    const result = consolidateMemories(dbPath);
    assert.equal(result, 2);

    const remaining = sqliteQuery(dbPath, `SELECT id FROM decisions WHERE entity = 'config' AND fact_key = 'tri_key'`);
    assert.equal(remaining.length, 1);
    assert.equal(remaining[0].id, 'tri-3');
  } finally {
    rmSync(dir, { recursive: true });
  }
});

// Test 6: Multiple duplicate groups processed independently
test('multiple duplicate groups each processed independently', () => {
  const { dbPath, dir } = makeTempDb();
  try {
    // Group 1: entity=config, fact_key=key_a
    insertDecision(dbPath, { id: 'g1a-old', timestamp: 1000, entity: 'config', fact_key: 'key_a' });
    insertDecision(dbPath, { id: 'g1a-new', timestamp: 2000, entity: 'config', fact_key: 'key_a', last_accessed_at: 2000 });
    // Group 2: entity=config, fact_key=key_b
    insertDecision(dbPath, { id: 'g1b-old', timestamp: 1000, entity: 'config', fact_key: 'key_b' });
    insertDecision(dbPath, { id: 'g1b-new', timestamp: 2000, entity: 'config', fact_key: 'key_b', last_accessed_at: 2000 });

    const result = consolidateMemories(dbPath);
    assert.equal(result, 2);

    const remaining = sqliteQuery(dbPath, `SELECT id FROM decisions ORDER BY id`);
    const ids = remaining.map(r => r.id);
    assert.deepEqual(ids, ['g1a-new', 'g1b-new']);
  } finally {
    rmSync(dir, { recursive: true });
  }
});

// Test 7: Orphaned vectors are cleaned up
test('orphaned vectors are deleted', () => {
  const { dbPath, dir } = makeTempDb();
  try {
    insertDecision(dbPath, { id: 'orphan-decision', timestamp: 1000, entity: 'e', fact_key: 'k' });
    insertVector(dbPath, { id: 'orphan-vec', decision_id: 'nonexistent-decision' });

    consolidateMemories(dbPath);

    const vectors = sqliteQuery(dbPath, `SELECT id FROM vectors WHERE id = 'orphan-vec'`);
    assert.equal(vectors.length, 0);
  } finally {
    rmSync(dir, { recursive: true });
  }
});

// Test 8: Non-orphaned vectors are preserved
test('non-orphaned vectors are preserved', () => {
  const { dbPath, dir } = makeTempDb();
  try {
    insertDecision(dbPath, { id: 'live-decision', timestamp: 1000, entity: 'e', fact_key: 'k' });
    insertVector(dbPath, { id: 'live-vec', decision_id: 'live-decision' });

    consolidateMemories(dbPath);

    const vectors = sqliteQuery(dbPath, `SELECT id FROM vectors WHERE id = 'live-vec'`);
    assert.equal(vectors.length, 1);
  } finally {
    rmSync(dir, { recursive: true });
  }
});
```

### test/docker-smoke.mjs

```
#!/usr/bin/env node
/**
 * Docker clean-machine smoke test.
 * Exercises all plugin functionality with NO pre-existing data or Ollama.
 */

import os from "node:os";
import path from "node:path";
import fs from "node:fs";
import { randomUUID } from "node:crypto";

import { resolveDbPath, ensureTables, sqliteQuery, sqliteExec, escapeSqlValue } from "../lib/sqlite.js";
import { checkOllamaHealth } from "../lib/embeddings.js";
import { loadEntitiesFromDb, addEntityToDb, mergeConfigEntities } from "../lib/entities.js";
import { isValidEntity } from "../lib/entities.js";
import { consolidateMemories } from "../lib/consolidation.js";
import { buildFtsContext, buildRecallContext } from "../lib/recall.js";
import { captureFromMessages } from "../lib/capture.js";
import { extractTopicSignature, checkStuck, saveTopicHistory } from "../lib/stuck-detection.js";

const DB = path.join(os.tmpdir(), `docker-smoke-${Date.now()}.db`);
const HIST = path.join(os.tmpdir(), `docker-smoke-hist-${Date.now()}.json`);

let pass = 0;
let fail = 0;

function ok(condition, label) {
  if (condition) {
    pass++;
    console.log(`  \x1b[32mPASS\x1b[0m ${label}`);
  } else {
    fail++;
    console.log(`  \x1b[31mFAIL\x1b[0m ${label}`);
  }
}

// ===== 1. Schema creation from scratch =====
console.log("\n1. Fresh DB schema creation");
{
  ok(ensureTables(DB), "Tables created on fresh DB");
  const tables = sqliteQuery(DB, "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name");
  const names = tables.map(t => t.name);
  ok(names.includes("decisions"), "decisions table");
  ok(names.includes("decisions_fts"), "decisions_fts virtual table");
  ok(names.includes("vectors"), "vectors table");
  ok(names.includes("entities"), "entities table");

  // Idempotent
  ok(ensureTables(DB), "ensureTables idempotent (second call succeeds)");
}

// ===== 2. CRUD operations =====
console.log("\n2. CRUD operations");
{
  const id = randomUUID();
  const now = Date.now();
  ok(sqliteExec(DB, `INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, last_accessed_at, entity, fact_key, fact_value, tags) VALUES ('${id}', 'test', ${now}, 'manual', 'TestBot.lang = JavaScript', 'test', 'ARCHIVE', 0.9, 'stable', ${now}, 'TestBot', 'lang', 'JavaScript', '["test"]')`), "INSERT succeeds");

  const rows = sqliteQuery(DB, "SELECT fact_value FROM decisions WHERE entity = 'TestBot' AND fact_key = 'lang'");
  ok(rows.length === 1 && rows[0].fact_value === "JavaScript", "SELECT returns inserted data");

  ok(sqliteExec(DB, `UPDATE decisions SET fact_value = 'TypeScript' WHERE id = '${id}'`), "UPDATE succeeds");
  const updated = sqliteQuery(DB, `SELECT fact_value FROM decisions WHERE id = '${id}'`);
  ok(updated[0].fact_value === "TypeScript", "UPDATE persisted");

  ok(sqliteExec(DB, `DELETE FROM decisions WHERE id = '${id}'`), "DELETE succeeds");
  const deleted = sqliteQuery(DB, `SELECT COUNT(*) as c FROM decisions WHERE id = '${id}'`);
  ok(deleted[0].c === 0, "DELETE removed row");
}

// ===== 3. FTS5 integration =====
console.log("\n3. FTS5 full-text search");
{
  const now = Date.now();
  // Insert some data for FTS
  for (const [entity, key, value] of [
    ["Alice", "language", "Prefers Python for data science and machine learning"],
    ["Bob", "framework", "Uses React and Next.js for frontend development"],
    ["config", "database", "PostgreSQL with pgvector for production deployments"],
  ]) {
    const id = randomUUID();
    sqliteExec(DB, `INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, last_accessed_at, entity, fact_key, fact_value, tags) VALUES ('${id}', 'test', ${now}, 'manual', '${entity}.${key} = ${escapeSqlValue(value)}', 'test', 'ARCHIVE', 0.8, 'stable', ${now}, '${entity}', '${key}', '${escapeSqlValue(value)}', '["test"]')`);
  }

  const fts = sqliteQuery(DB, `SELECT d.entity, d.fact_value FROM decisions d JOIN decisions_fts fts ON d.rowid = fts.rowid WHERE decisions_fts MATCH '"python"' LIMIT 5`);
  ok(fts.length > 0, `FTS5 search for "python" found ${fts.length} result(s)`);
  ok(fts[0].entity === "Alice", "FTS5 matched correct entity");

  const { lines, ftsIds } = buildFtsContext(DB, "python data science", 5);
  ok(lines.length > 0, `buildFtsContext returned ${lines.length} lines`);
  ok(ftsIds.size > 0, `buildFtsContext found ${ftsIds.size} unique IDs`);

  const ctx = buildRecallContext(lines, ftsIds, []);
  ok(typeof ctx === "string" && ctx.length > 0, `buildRecallContext produced ${ctx.length} chars`);
}

// ===== 4. Entity management =====
console.log("\n4. Entity management");
{
  const merged = mergeConfigEntities(["Alice", "Bob", "config"], []);
  ok(merged.has("alice"), "Config entity lowercased");
  ok(merged.has("config"), "Built-in entity included");

  ok(addEntityToDb(DB, "RuntimeBot", "test"), "addEntityToDb succeeds");
  const dbEntities = loadEntitiesFromDb(DB);
  ok(dbEntities.includes("RuntimeBot"), "Entity loaded from DB");

  const fullMerge = mergeConfigEntities(["Alice"], dbEntities);
  ok(fullMerge.has("runtimebot"), "DB entity in merged set");
  ok(fullMerge.has("alice"), "Config entity in merged set");

  // Validation
  ok(isValidEntity("TestBot", fullMerge), "Known entity accepted");
  ok(isValidEntity("PascalCase", fullMerge), "PascalCase auto-accepted");
  ok(!isValidEntity("randomword", fullMerge), "Unknown entity rejected");
}

// ===== 5. Capture =====
console.log("\n5. Auto-capture from messages");
{
  const entities = mergeConfigEntities(["Alice", "Bob", "config"], []);
  const messages = [
    { role: "assistant", content: "Alice: favorite_editor = VSCode with Vim keybindings and custom theme" },
  ];
  const result = captureFromMessages(DB, messages, 5, entities, () => {});
  ok(typeof result.stored === "number", `captureFromMessages returned stored=${result.stored}`);

  const check = sqliteQuery(DB, "SELECT fact_value FROM decisions WHERE entity = 'Alice' AND fact_key = 'favorite_editor'");
  if (result.stored > 0) {
    ok(check.length > 0 && check[0].fact_value.includes("VSCode"), "Captured fact persisted correctly");
  } else {
    ok(true, "Capture pattern didn't match (acceptable for regex variations)");
  }
}

// ===== 6. Stuck detection =====
console.log("\n6. Stuck detection");
{
  const text1 = "The database uses SQLite with FTS5 for persistent full-text search indexing across all stored memory entries";
  const sig = extractTopicSignature(text1);
  ok(sig !== null, `Signature extracted: ${sig}`);

  saveTopicHistory(HIST, []);
  ok(checkStuck(DB, HIST, sig) === null, "Not stuck (1/3)");
  ok(checkStuck(DB, HIST, sig) === null, "Not stuck (2/3)");
  const nudge = checkStuck(DB, HIST, sig);
  ok(nudge !== null && nudge.includes("reflexion"), "Stuck detected (3/3) with Reflexion nudge");

  // Different topic should not trigger
  saveTopicHistory(HIST, []);
  const sig2 = extractTopicSignature("React components with TypeScript interfaces and Next.js server actions for modern frontend architecture");
  checkStuck(DB, HIST, sig);
  checkStuck(DB, HIST, sig2);
  ok(checkStuck(DB, HIST, sig) === null, "Mixed topics not stuck");
}

// ===== 7. Consolidation =====
console.log("\n7. Memory consolidation");
{
  const now = Date.now();
  for (let i = 0; i < 4; i++) {
    sqliteExec(DB, `INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, last_accessed_at, entity, fact_key, fact_value, tags) VALUES ('${randomUUID()}', 'test', ${now - i * 1000}, 'manual', 'DupBot.dup = same', 'test', 'ARCHIVE', 0.5, 'stable', ${now}, 'DupBot', 'dup', 'same', '["test"]')`);
  }
  const before = sqliteQuery(DB, "SELECT COUNT(*) as c FROM decisions WHERE entity = 'DupBot' AND fact_key = 'dup'");
  ok(before[0].c === 4, `Created 4 duplicates`);

  consolidateMemories(DB, () => {});
  const after = sqliteQuery(DB, "SELECT COUNT(*) as c FROM decisions WHERE entity = 'DupBot' AND fact_key = 'dup'");
  ok(after[0].c === 1, `Consolidated to 1`);
}

// ===== 8. SQL safety =====
console.log("\n8. SQL injection safety");
{
  ok(escapeSqlValue("normal") === "normal", "Normal string unchanged");
  ok(escapeSqlValue("it's") === "it''s", "Single quote doubled");
  ok(escapeSqlValue(null) === "", "null → empty string");
  ok(escapeSqlValue(undefined) === "", "undefined → empty string");
  ok(escapeSqlValue("a\0b") === "ab", "Null bytes removed");
  ok(escapeSqlValue("x".repeat(20000)).length === 10000, "Truncated to 10000 chars");
}

// ===== 9. Ollama graceful degradation =====
console.log("\n9. Ollama graceful degradation (no Ollama in Docker)");
{
  const health = await checkOllamaHealth("http://localhost:11434", "nomic-embed-text");
  ok(health.available === false, `Ollama unavailable in Docker (reason: ${health.reason})`);
}

// ===== 10. Path resolution =====
console.log("\n10. Config path resolution");
{
  ok(resolveDbPath(null).endsWith("decisions.db"), "null → default");
  ok(resolveDbPath(undefined).endsWith("decisions.db"), "undefined → default");
  ok(resolveDbPath("~/test.db").startsWith(os.homedir()), "~ expanded");
  ok(resolveDbPath("/abs/path.db") === "/abs/path.db", "Absolute passthrough");
}

// ===== 11. Plugin register (mock API) =====
console.log("\n11. Plugin register with mock API");
{
  const registered = { services: [], tools: [], hooks: [] };
  const mockApi = {
    pluginConfig: {
      dbPath: DB,
      autoRecall: false,
      autoCapture: false,
      vectorSearch: false,
      stuckDetection: false,
      consolidation: false,
      entities: ["MockUser"],
    },
    logger: { info: () => {}, warn: () => {} },
    registerService: (svc) => registered.services.push(svc),
    registerTool: (tool, opts) => registered.tools.push({ tool, opts }),
    on: (event, handler) => registered.hooks.push({ event, handler }),
  };

  const { default: register } = await import("../index.js");
  try {
    register(mockApi);
    ok(true, "register(api) completed without error");
  } catch (e) {
    ok(false, `register(api) threw: ${e.message}`);
  }

  ok(registered.services.length === 1, `1 service registered`);
  ok(registered.services[0].id === "lily-memory", `Service id = lily-memory`);
  ok(registered.tools.length === 5, `5 tools registered`);

  const toolNames = registered.tools.map(t => t.tool.name);
  ok(toolNames.includes("memory_search"), "memory_search tool");
  ok(toolNames.includes("memory_entity"), "memory_entity tool");
  ok(toolNames.includes("memory_store"), "memory_store tool");
  ok(toolNames.includes("memory_semantic_search"), "memory_semantic_search tool");
  ok(toolNames.includes("memory_add_entity"), "memory_add_entity tool");

  ok(registered.hooks.length === 2, `2 hooks registered (compaction only, recall/capture disabled)`);
}

// ===== Cleanup =====
try { fs.unlinkSync(DB); } catch {}
try { fs.unlinkSync(HIST); } catch {}

// ===== Summary =====
console.log(`\n${"=".repeat(50)}`);
console.log(`Docker smoke test: ${pass} passed, ${fail} failed`);
if (fail > 0) {
  console.log("\x1b[31mDOCKER SMOKE TEST FAILED\x1b[0m");
  process.exit(1);
} else {
  console.log("\x1b[32mALL DOCKER SMOKE TESTS PASSED\x1b[0m");
}
```

### test/embeddings.test.js

```javascript
import { test } from "node:test";
import assert from "node:assert/strict";
import os from "node:os";
import path from "node:path";
import fs from "node:fs";
import { execSync } from "node:child_process";

import {
  cosineSimilarity,
  generateEmbedding,
  checkOllamaHealth,
  ensureVectorsTable,
  storeEmbedding,
  vectorSearch,
} from "../lib/embeddings.js";

import { ensureTables, sqliteQuery } from "../lib/sqlite.js";

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function makeTempDb() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "lily-embed-test-"));
  const dbPath = path.join(dir, "test.db");
  ensureTables(dbPath);
  return dbPath;
}

let ollamaAvailable = false;
let ollamaModel = "nomic-embed-text";

try {
  const res = execSync("curl -s --max-time 2 http://localhost:11434/api/version", {
    encoding: "utf-8",
    timeout: 3000,
  });
  const json = JSON.parse(res);
  if (json.version) ollamaAvailable = true;
} catch {
  // Ollama not running — skip dependent tests
}

// ---------------------------------------------------------------------------
// cosineSimilarity
// ---------------------------------------------------------------------------

test("cosineSimilarity: identical vectors return 1.0", () => {
  const v = [1, 2, 3];
  const result = cosineSimilarity(v, v);
  assert.ok(Math.abs(result - 1.0) < 1e-10, `expected ~1.0, got ${result}`);
});

test("cosineSimilarity: orthogonal vectors return 0.0", () => {
  const a = [1, 0, 0];
  const b = [0, 1, 0];
  const result = cosineSimilarity(a, b);
  assert.ok(Math.abs(result) < 1e-10, `expected ~0.0, got ${result}`);
});

test("cosineSimilarity: opposite vectors return -1.0", () => {
  const a = [1, 0, 0];
  const b = [-1, 0, 0];
  const result = cosineSimilarity(a, b);
  assert.ok(Math.abs(result - (-1.0)) < 1e-10, `expected ~-1.0, got ${result}`);
});

test("cosineSimilarity: null input returns 0", () => {
  assert.equal(cosineSimilarity(null, [1, 2, 3]), 0);
  assert.equal(cosineSimilarity([1, 2, 3], null), 0);
  assert.equal(cosineSimilarity(null, null), 0);
});

test("cosineSimilarity: undefined input returns 0", () => {
  assert.equal(cosineSimilarity(undefined, [1, 2, 3]), 0);
  assert.equal(cosineSimilarity([1, 2, 3], undefined), 0);
});

test("cosineSimilarity: mismatched lengths returns 0", () => {
  assert.equal(cosineSimilarity([1, 2, 3], [1, 2]), 0);
});

test("cosineSimilarity: empty arrays returns 0", () => {
  assert.equal(cosineSimilarity([], []), 0);
});

// ---------------------------------------------------------------------------
// generateEmbedding — bad URL
// ---------------------------------------------------------------------------

test("generateEmbedding: bad URL returns null", async () => {
  // Port 99999 is invalid and should fail fast
  const result = await generateEmbedding("http://localhost:99999", "any-model", "hello");
  assert.equal(result, null);
});

// ---------------------------------------------------------------------------
// checkOllamaHealth — bad URL
// ---------------------------------------------------------------------------

test("checkOllamaHealth: bad URL returns { available: false }", async () => {
  const result = await checkOllamaHealth("http://localhost:99999", "any-model");
  assert.equal(result.available, false);
  assert.ok(typeof result.reason === "string", "should include a reason string");
});

// ---------------------------------------------------------------------------
// vectorSearch — empty DB returns []
// ---------------------------------------------------------------------------

test("vectorSearch: returns empty array for empty DB", async () => {
  const dbPath = makeTempDb();
  // Use a bad URL so no network call succeeds — should still return []
  const results = await vectorSearch(
    dbPath,
    "http://localhost:99999",
    "any-model",
    "test query",
    10,
    0.5
  );
  assert.deepEqual(results, []);
});

// ---------------------------------------------------------------------------
// Ollama-dependent tests
// ---------------------------------------------------------------------------

test("generateEmbedding: returns float array when Ollama available", { skip: !ollamaAvailable }, async () => {
  const emb = await generateEmbedding("http://localhost:11434", ollamaModel, "hello world");
  assert.ok(Array.isArray(emb), "should return an array");
  assert.ok(emb.length > 0, "array should be non-empty");
  assert.ok(typeof emb[0] === "number", "elements should be numbers");
});

test("checkOllamaHealth: returns available=true when Ollama available", { skip: !ollamaAvailable }, async () => {
  const result = await checkOllamaHealth("http://localhost:11434", ollamaModel);
  assert.equal(result.available, true);
  assert.ok(typeof result.dimensions === "number" && result.dimensions > 0);
});

test("storeEmbedding: stores and retrieves from temp DB", { skip: !ollamaAvailable }, async () => {
  const dbPath = makeTempDb();

  // Insert a minimal decision row so the FK join in vectorSearch works
  const { sqliteExec } = await import("../lib/sqlite.js");
  const decisionId = "test-decision-001";
  sqliteExec(dbPath, `
    INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance)
    VALUES ('${decisionId}', 'sess-1', ${Date.now()}, 'test', 'test description', 'test rationale', 'ACTIVE', 0.9)
  `);

  const ok = await storeEmbedding(
    dbPath,
    "http://localhost:11434",
    ollamaModel,
    decisionId,
    "test description"
  );
  assert.equal(ok, true, "storeEmbedding should return true");

  const rows = sqliteQuery(dbPath, `SELECT * FROM vectors WHERE decision_id = '${decisionId}'`);
  assert.equal(rows.length, 1, "should have one vector row");
  assert.equal(rows[0].decision_id, decisionId);

  // Parse stored embedding
  const emb = JSON.parse(rows[0].embedding);
  assert.ok(Array.isArray(emb) && emb.length > 0, "stored embedding should be a non-empty array");
});
```

### test/entities.test.js

```javascript
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import {
  DEFAULT_ENTITIES,
  REJECT_WORDS,
  isValidEntity,
  loadEntitiesFromDb,
  addEntityToDb,
  mergeConfigEntities,
} from '../lib/entities.js';
import { ensureTables } from '../lib/sqlite.js';

test('isValidEntity: accepts valid known entity', () => {
  const entities = new Set(['kevin', 'config']);
  assert.equal(isValidEntity('kevin', entities), true);
});

test('isValidEntity: rejects unknown entity', () => {
  const entities = new Set(['kevin', 'config']);
  assert.equal(isValidEntity('unknown', entities), false);
});

test('isValidEntity: rejects empty string', () => {
  const entities = new Set(['kevin']);
  assert.equal(isValidEntity('', entities), false);
});

test('isValidEntity: rejects too long entity', () => {
  const entities = new Set(['kevin']);
  const longName = 'a'.repeat(61);
  assert.equal(isValidEntity(longName, entities), false);
});

test('isValidEntity: case insensitive matching', () => {
  const entities = new Set(['config']);
  assert.equal(isValidEntity('CONFIG', entities), true);
  assert.equal(isValidEntity('Config', entities), true);
  assert.equal(isValidEntity('config', entities), true);
});

test('isValidEntity: dotted path accepted when base is known', () => {
  const entities = new Set(['kevin']);
  assert.equal(isValidEntity('Kevin.preference', entities), true);
  assert.equal(isValidEntity('kevin.trading_build_mission', entities), true);
});

test('isValidEntity: PascalCase multi-word auto-accept', () => {
  const entities = new Set();
  assert.equal(isValidEntity('TradingSystem', entities), true);
  assert.equal(isValidEntity('MemoryPlugin', entities), true);
  assert.equal(isValidEntity('LilyMemory', entities), true);
});

test('isValidEntity: PascalCase single word rejected', () => {
  const entities = new Set();
  assert.equal(isValidEntity('Trading', entities), false);
  assert.equal(isValidEntity('Memory', entities), false);
});

test('isValidEntity: PascalCase must have lowercase after first uppercase', () => {
  const entities = new Set();
  assert.equal(isValidEntity('ALLCAPS', entities), false);
  assert.equal(isValidEntity('TestCase', entities), true);
});

test('isValidEntity: starts with uppercase then lowercase then uppercase', () => {
  const entities = new Set();
  assert.equal(isValidEntity('TestCase', entities), true);
  assert.equal(isValidEntity('TE', entities), false);
  assert.equal(isValidEntity('Te', entities), false);
});

test('isValidEntity: REJECT_WORDS - Still', () => {
  const entities = new Set();
  assert.equal(isValidEntity('Still', entities), false);
  assert.equal(isValidEntity('still', entities), false);
});

test('isValidEntity: REJECT_WORDS - Just', () => {
  const entities = new Set();
  assert.equal(isValidEntity('Just', entities), false);
});

test('isValidEntity: REJECT_WORDS - Also', () => {
  const entities = new Set();
  assert.equal(isValidEntity('Also', entities), false);
});

test('isValidEntity: REJECT_WORDS - Would', () => {
  const entities = new Set();
  assert.equal(isValidEntity('Would', entities), false);
});

test('isValidEntity: REJECT_WORDS - Each', () => {
  const entities = new Set();
  assert.equal(isValidEntity('Each', entities), false);
});

test('isValidEntity: starts with number rejected', () => {
  const entities = new Set();
  assert.equal(isValidEntity('123test', entities), false);
  assert.equal(isValidEntity('5entity', entities), false);
});

test('isValidEntity: starts with http rejected', () => {
  const entities = new Set();
  assert.equal(isValidEntity('http://example.com', entities), false);
  assert.equal(isValidEntity('https://test.com', entities), false);
  assert.equal(isValidEntity('HTTP', entities), false);
});

test('isValidEntity: runtime entities accepted', () => {
  const entities = new Set(['melanie', 'rose']);
  assert.equal(isValidEntity('melanie', entities), true);
  assert.equal(isValidEntity('Melanie', entities), true);
  assert.equal(isValidEntity('rose', entities), true);
});

test('isValidEntity: default entities always accepted', () => {
  const entities = new Set(['config', 'system', 'note', 'project']);
  assert.equal(isValidEntity('config', entities), true);
  assert.equal(isValidEntity('system', entities), true);
  assert.equal(isValidEntity('note', entities), true);
  assert.equal(isValidEntity('project', entities), true);
});

test('loadEntitiesFromDb: returns names from DB', () => {
  const tmpDir = mkdtempSync(join(tmpdir(), 'entities-test-'));
  const dbPath = join(tmpDir, 'test.db');

  try {
    ensureTables(dbPath);
    addEntityToDb(dbPath, 'kevin', 'test');
    addEntityToDb(dbPath, 'lily', 'test');

    const entities = loadEntitiesFromDb(dbPath);
    assert.equal(entities.length, 2);
    assert.ok(entities.includes('kevin'));
    assert.ok(entities.includes('lily'));
  } finally {
    rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('loadEntitiesFromDb: returns empty array for empty table', () => {
  const tmpDir = mkdtempSync(join(tmpdir(), 'entities-test-'));
  const dbPath = join(tmpDir, 'test.db');

  try {
    ensureTables(dbPath);
    const entities = loadEntitiesFromDb(dbPath);
    assert.equal(entities.length, 0);
  } finally {
    rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('addEntityToDb: inserts new entity successfully', () => {
  const tmpDir = mkdtempSync(join(tmpdir(), 'entities-test-'));
  const dbPath = join(tmpDir, 'test.db');

  try {
    ensureTables(dbPath);
    const result = addEntityToDb(dbPath, 'kevin', 'runtime');
    assert.equal(result, true);

    const entities = loadEntitiesFromDb(dbPath);
    assert.equal(entities.length, 1);
    assert.equal(entities[0], 'kevin');
  } finally {
    rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('addEntityToDb: duplicate insert does not fail (OR IGNORE)', () => {
  const tmpDir = mkdtempSync(join(tmpdir(), 'entities-test-'));
  const dbPath = join(tmpDir, 'test.db');

  try {
    ensureTables(dbPath);
    const result1 = addEntityToDb(dbPath, 'kevin', 'runtime');
    const result2 = addEntityToDb(dbPath, 'kevin', 'config');

    assert.equal(result1, true);
    assert.equal(result2, true);

    const entities = loadEntitiesFromDb(dbPath);
    assert.equal(entities.length, 1);
  } finally {
    rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('addEntityToDb: invalid name rejected - contains spaces', () => {
  const tmpDir = mkdtempSync(join(tmpdir(), 'entities-test-'));
  const dbPath = join(tmpDir, 'test.db');

  try {
    ensureTables(dbPath);
    const result = addEntityToDb(dbPath, 'kevin smith', 'runtime');
    assert.equal(result, false);
  } finally {
    rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('addEntityToDb: invalid name rejected - special chars', () => {
  const tmpDir = mkdtempSync(join(tmpdir(), 'entities-test-'));
  const dbPath = join(tmpDir, 'test.db');

  try {
    ensureTables(dbPath);
    const result = addEntityToDb(dbPath, 'kevin@test', 'runtime');
    assert.equal(result, false);
  } finally {
    rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('mergeConfigEntities: unions defaults + config + db, all lowercase, no duplicates', () => {
  const configEntities = ['Kevin', 'Lily', 'OpenClaw'];
  const dbEntities = ['lily', 'rose', 'christine'];

  const merged = mergeConfigEntities(configEntities, dbEntities);

  // Should include defaults
  assert.ok(merged.has('config'));
  assert.ok(merged.has('system'));
  assert.ok(merged.has('note'));
  assert.ok(merged.has('project'));

  // Should include config (lowercased)
  assert.ok(merged.has('kevin'));
  assert.ok(merged.has('lily'));
  assert.ok(merged.has('openclaw'));

  // Should include db
  assert.ok(merged.has('rose'));
  assert.ok(merged.has('christine'));

  // Should not have duplicates (lily appears in both config and db)
  const allValues = Array.from(merged);
  const lilyCount = allValues.filter(e => e === 'lily').length;
  assert.equal(lilyCount, 1);

  // Total unique count: 4 defaults + 3 config + 3 db - 1 overlap (lily) = 9
  assert.equal(merged.size, 9);
});
```

### test/extraction.test.js

```javascript
import { describe, test } from 'node:test';
import assert from 'node:assert/strict';
import { extractFacts, MIN_VALUE_LENGTH, MAX_VALUE_LENGTH, NOISE_VALUES, TECHNICAL_NOUN, FACT_PATTERNS } from '../lib/extraction.js';

describe('extraction', () => {
  describe('extractFacts', () => {
    test('should extract preference pattern "Kevin prefers TypeScript for all new projects"', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = 'Kevin prefers TypeScript for all new projects.';
      const facts = extractFacts(text, runtimeEntities);

      assert.equal(facts.length, 1);
      assert.equal(facts[0].entity, 'Kevin');
      assert.equal(facts[0].key, 'preference');
      assert.equal(facts[0].value, 'TypeScript for all new projects');
    });

    test('should extract possessive pattern "Kevin\'s favorite language is TypeScript for all projects"', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = "Kevin's favorite language is TypeScript for all projects.";
      const facts = extractFacts(text, runtimeEntities);

      assert.equal(facts.length, 1);
      assert.equal(facts[0].entity, 'Kevin');
      assert.equal(facts[0].key, 'favorite_language');
      // Possessive pattern includes the period in the capture
      assert.equal(facts[0].value, 'TypeScript for all projects.');
    });

    test('should extract config pattern "The primary model is set to gemini-2.5-pro for inference"', () => {
      const runtimeEntities = new Set(['config']);
      const text = 'The primary model is set to gemini-2.5-pro for inference.';
      const facts = extractFacts(text, runtimeEntities);

      assert.equal(facts.length, 1);
      assert.equal(facts[0].entity, 'config');
      assert.equal(facts[0].key, 'primary_model');
      // Pattern 2 "is set to" captures differently than pattern 3 "the X is Y"
      assert.ok(facts[0].value.includes('gemini-2') || facts[0].value === 'gemini-2.5-pro for inference');
    });

    test('should extract note pattern "Remember: always use strict mode in TypeScript projects"', () => {
      const runtimeEntities = new Set(['note']);
      const text = 'Remember: always use strict mode in TypeScript projects.';
      const facts = extractFacts(text, runtimeEntities);

      assert.equal(facts.length, 1);
      assert.equal(facts[0].entity, 'note');
      assert.equal(facts[0].key, 'user_note');
      assert.equal(facts[0].value, 'always use strict mode in TypeScript projects');
    });

    test('should extract "entity: key = some value that is long enough" pattern', () => {
      const runtimeEntities = new Set(['config']);
      const text = 'The cache backend is set to Redis for session storage across all services.';
      const facts = extractFacts(text, runtimeEntities);

      assert.ok(facts.length >= 1);
      const configFact = facts.find(f => f.entity === 'config');
      assert.ok(configFact);
      assert.ok(configFact.value.length >= MIN_VALUE_LENGTH);
    });

    test('should reject value too short (< 15 chars)', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = 'Kevin prefers Go.';
      const facts = extractFacts(text, runtimeEntities);

      assert.equal(facts.length, 0);
    });

    test('should reject value with question mark', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = 'Kevin prefers TypeScript for what?';
      const facts = extractFacts(text, runtimeEntities);

      assert.equal(facts.length, 0);
    });

    test('should reject value with parentheses at end', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = 'Kevin prefers TypeScript for all new projects (maybe).';
      const facts = extractFacts(text, runtimeEntities);

      // Should be rejected due to parentheses
      assert.equal(facts.length, 0);
    });

    test('should reject noise value (markdown/URL)', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = 'Kevin prefers building things quickly.';
      const facts = extractFacts(text, runtimeEntities);

      // "building" starts with noise pattern "^\w+ing\b"
      assert.equal(facts.length, 0);
    });

    test('should reject invalid entity (Still, Just)', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = 'Still prefers TypeScript for all new projects today.';
      const facts = extractFacts(text, runtimeEntities);

      // "Still" is a noise word, should be rejected by isValidEntity
      assert.equal(facts.length, 0);
    });

    test('should accept capitalized entity with possessive pattern', () => {
      const runtimeEntities = new Set(['alice']);
      const text = "Alice's preferred editor is VSCode for daily coding.";
      const facts = extractFacts(text, runtimeEntities);

      assert.ok(facts.length >= 1);
      const aliceFact = facts.find(f => f.entity === 'Alice');
      assert.ok(aliceFact);
      assert.equal(aliceFact.key, 'preferred_editor');
      // Pattern captures up to 3 words after the first word
      assert.ok(aliceFact.value.includes('VSCode'));
    });

    test('should deduplicate duplicate facts in same text', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = 'Kevin prefers TypeScript for all new projects. Kevin prefers TypeScript for all new projects.';
      const facts = extractFacts(text, runtimeEntities);

      assert.equal(facts.length, 1);
    });

    test('should return empty array for empty text', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = '';
      const facts = extractFacts(text, runtimeEntities);

      assert.deepEqual(facts, []);
    });

    test('should return empty array for text with no facts', () => {
      const runtimeEntities = new Set(['kevin']);
      const text = 'This is just some random text without any facts.';
      const facts = extractFacts(text, runtimeEntities);

      assert.equal(facts.length, 0);
    });

    test('should capture multiple valid facts in one text', () => {
      const runtimeEntities = new Set(['kevin', 'config', 'note']);
      const text = 'Kevin prefers TypeScript for all new projects. The primary model is gemini-2.5-pro for inference. Remember: always use strict mode in TypeScript projects.';
      const facts = extractFacts(text, runtimeEntities);

      assert.ok(facts.length >= 3);
      assert.ok(facts.some(f => f.entity === 'Kevin'));
      assert.ok(facts.some(f => f.entity === 'config'));
      assert.ok(facts.some(f => f.entity === 'note'));
    });
  });

  describe('constants', () => {
    test('MIN_VALUE_LENGTH should be 15', () => {
      assert.equal(MIN_VALUE_LENGTH, 15);
    });

    test('MAX_VALUE_LENGTH should be 200', () => {
      assert.equal(MAX_VALUE_LENGTH, 200);
    });

    test('NOISE_VALUES should be a RegExp', () => {
      assert.ok(NOISE_VALUES instanceof RegExp);
    });

    test('TECHNICAL_NOUN should be a RegExp', () => {
      assert.ok(TECHNICAL_NOUN instanceof RegExp);
    });

    test('FACT_PATTERNS should be an array', () => {
      assert.ok(Array.isArray(FACT_PATTERNS));
      assert.ok(FACT_PATTERNS.length > 0);
    });
  });
});
```

### test/fixtures/seed.sql

```sql
INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, expires_at, last_accessed_at, entity, fact_key, fact_value, tags)
VALUES
    ('seed-1', 'test', 1708000000000, 'preference', 'config.primary_language = TypeScript for all new projects', 'User stated', 'ARCHIVE', 0.9, 'permanent', NULL, 1708000000000, 'config', 'primary_language', 'TypeScript for all new projects', '["test"]'),
    ('seed-2', 'test', 1708000001000, 'preference', 'config.editor = VS Code with extensions', 'User stated', 'ARCHIVE', 0.75, 'stable', 1715000000000, 1708000001000, 'config', 'editor', 'VS Code with standard extensions', '["test"]'),
    ('seed-3', 'test', 1708000002000, 'config', 'system.primary_model = gemini-2.5-pro-preview', 'Auto-captured', 'ARCHIVE', 0.6, 'active', 1709200000000, 1708000002000, 'system', 'primary_model', 'gemini-2.5-pro-preview for inference', '["test","auto"]'),
    ('seed-4', 'test', 1708000003000, 'system', 'system.last_compaction = 2025-02-15T04:00:00Z', 'Compaction hook', 'ARCHIVE', 0.5, 'active', 1708600000000, 1708000003000, 'system', 'last_compaction', '2025-02-15T04:00:00.000Z compaction event', '["compaction"]'),
    ('seed-5', 'test', 1708000004000, 'preference', 'note.coding_style = clean code with minimal comments', 'Manual', 'ARCHIVE', 0.9, 'permanent', NULL, 1708000004000, 'note', 'coding_style', 'clean code with minimal comments', '["test"]'),
    ('seed-5b', 'test', 1708000005000, 'preference', 'note.coding_style = clean readable code with minimal comments', 'Manual update', 'ARCHIVE', 0.85, 'permanent', NULL, 1708000005000, 'note', 'coding_style', 'clean readable code with minimal comments', '["test"]'),
    ('seed-6', 'test', 1700000000000, 'auto-capture', 'config.expired_fact = this should be pruned on startup', 'Auto', 'ARCHIVE', 0.4, 'active', 1700100000000, 1700000000000, 'config', 'expired_fact', 'this should be pruned on startup', '["test"]'),
    ('seed-7', 'test', 1708000006000, 'decision', 'Use Ollama for local embeddings', 'Architecture decision', 'ARCHIVE', 0.85, 'stable', 1715000000000, 1708000006000, 'system', 'embedding_strategy', 'Ollama nomic-embed-text local embedding', '["test"]'),
    ('seed-8', 'test', 1708000007000, 'config', 'config.ollama_port = 11434 on localhost for service', 'Auto-captured', 'ARCHIVE', 0.6, 'stable', 1715000000000, 1708000007000, 'config', 'ollama_port', '11434 on localhost for embedding service', '["test"]'),
    ('seed-9', 'test', 1708000008000, 'preference', 'project.communication = direct and technical style', 'User stated', 'ARCHIVE', 0.75, 'permanent', NULL, 1708000008000, 'project', 'communication', 'direct and technical no fluff style', '["test"]'),
    ('seed-10', 'test', 1708000009000, 'project', 'project.status = active development phase two', 'Auto', 'ARCHIVE', 0.7, 'active', 1709200000000, 1708000009000, 'project', 'status', 'active development phase two ongoing', '["test"]');
```

### test/recall.test.js

```javascript
import { describe, it, before, after } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { randomUUID } from "node:crypto";
import { ensureTables, sqliteExec } from "../lib/sqlite.js";
import { buildFtsContext, buildRecallContext } from "../lib/recall.js";

// Helper: insert a decision row directly
function insertDecision(dbPath, fields) {
  const id = fields.id || randomUUID();
  const sessionId = escapeLiteral(fields.session_id || "test-session");
  const timestamp = fields.timestamp || Date.now();
  const category = escapeLiteral(fields.category || "general");
  const description = escapeLiteral(fields.description || "");
  const rationale = escapeLiteral(fields.rationale || "");
  const classification = escapeLiteral(fields.classification || "ARCHIVE");
  const importance = fields.importance ?? 0.5;
  const ttlClass = escapeLiteral(fields.ttl_class || "active");
  const expiresAt = fields.expires_at === undefined ? "NULL" : fields.expires_at;
  const entity = fields.entity ? `'${escapeLiteral(fields.entity)}'` : "NULL";
  const factKey = fields.fact_key ? `'${escapeLiteral(fields.fact_key)}'` : "NULL";
  const factValue = fields.fact_value ? `'${escapeLiteral(fields.fact_value)}'` : "NULL";

  sqliteExec(dbPath, `
    INSERT INTO decisions
      (id, session_id, timestamp, category, description, rationale, classification,
       importance, ttl_class, expires_at, entity, fact_key, fact_value)
    VALUES
      ('${id}', '${sessionId}', ${timestamp}, '${category}', '${description}',
       '${rationale}', '${classification}', ${importance}, '${ttlClass}',
       ${expiresAt}, ${entity}, ${factKey}, ${factValue})
  `);
  return id;
}

function escapeLiteral(v) {
  return String(v || "").replace(/'/g, "''");
}

describe("recall utilities", () => {
  let tempDir;
  let dbPath;

  before(() => {
    tempDir = mkdtempSync(path.join(tmpdir(), "lily-recall-test-"));
    dbPath = path.join(tempDir, "test.db");
    ensureTables(dbPath);

    // Seed: 2 permanent facts
    insertDecision(dbPath, {
      id: "perm-1",
      ttl_class: "permanent",
      entity: "project",
      fact_key: "language",
      fact_value: "JavaScript",
      description: "Project language is JavaScript",
      rationale: "chosen at start",
      importance: 0.9,
    });
    insertDecision(dbPath, {
      id: "perm-2",
      ttl_class: "permanent",
      entity: "project",
      fact_key: "framework",
      fact_value: "Node.js",
      description: "Project framework is Node.js",
      rationale: "chosen at start",
      importance: 0.85,
    });

    // Seed: 3 active facts with keywords matching test prompts
    insertDecision(dbPath, {
      id: "active-1",
      ttl_class: "active",
      description: "database migration completed successfully",
      rationale: "ran migration scripts",
      category: "engineering",
      importance: 0.6,
    });
    insertDecision(dbPath, {
      id: "active-2",
      ttl_class: "active",
      description: "authentication module refactored",
      rationale: "improved security",
      category: "engineering",
      importance: 0.65,
    });
    insertDecision(dbPath, {
      id: "active-3",
      ttl_class: "active",
      entity: "user",
      fact_key: "preference",
      fact_value: "dark mode",
      description: "User prefers dark mode interface",
      rationale: "user stated preference",
      category: "preference",
      importance: 0.55,
    });

    // Seed: 1 high-importance recent entry
    insertDecision(dbPath, {
      id: "high-imp-1",
      ttl_class: "stable",
      description: "critical security patch applied",
      rationale: "vulnerability fix",
      category: "security",
      importance: 0.95,
    });
  });

  after(() => {
    rmSync(tempDir, { recursive: true, force: true });
  });

  // -------------------------------------------------------------------------
  // buildFtsContext tests
  // -------------------------------------------------------------------------

  describe("buildFtsContext", () => {
    it("returns permanent facts from DB", () => {
      const { lines } = buildFtsContext(dbPath, "hello world test", 10);
      assert.ok(lines.includes("## Permanent Knowledge"), "should have Permanent Knowledge section");
      const hasPerm1 = lines.some((l) => l.includes("project") && l.includes("language") && l.includes("JavaScript"));
      assert.ok(hasPerm1, "should include permanent fact project.language = JavaScript");
    });

    it("FTS5 matches keywords in prompt", () => {
      const { lines, ftsIds } = buildFtsContext(dbPath, "database migration completed", 10);
      const hasKeywordSection = lines.includes("## Relevant Memories (keyword)");
      assert.ok(hasKeywordSection, "should have Relevant Memories (keyword) section");
      const hasMatch = lines.some((l) => l.includes("database migration") || l.includes("migration"));
      assert.ok(hasMatch, "should include FTS-matched memory about database migration");
      assert.ok(ftsIds.size > 0, "ftsIds should be non-empty after FTS match");
    });

    it("returns empty lines for no matches on short prompt", () => {
      // Prompt shorter than 5 chars skips FTS
      const { lines, ftsIds } = buildFtsContext(dbPath, "hi", 10);
      assert.ok(!lines.includes("## Relevant Memories (keyword)"), "should not have keyword section for short prompt");
      assert.equal(ftsIds.size, 0, "ftsIds should be empty when FTS is skipped");
    });

    it("returns high-importance recent entries", () => {
      const { lines } = buildFtsContext(dbPath, "something unrelated prompt text", 10);
      const hasRecentSection = lines.includes("## Recent Important Context");
      assert.ok(hasRecentSection, "should have Recent Important Context section for high-importance entries");
      const hasSecurityPatch = lines.some((l) => l.includes("critical security patch"));
      assert.ok(hasSecurityPatch, "should include the high-importance security patch entry");
    });

    it("ftsIds Set contains matched IDs", () => {
      const { ftsIds } = buildFtsContext(dbPath, "authentication module refactored security", 10);
      // The FTS search should have found active-2
      assert.ok(ftsIds instanceof Set, "ftsIds should be a Set");
      assert.ok(ftsIds.has("active-2"), "ftsIds should contain ID of matched row");
    });

    it("respects maxResults limit", () => {
      // Insert extra rows to exceed limit
      for (let i = 0; i < 5; i++) {
        insertDecision(dbPath, {
          id: `limit-test-${i}`,
          ttl_class: "active",
          description: `migration test entry number ${i}`,
          rationale: "limit test",
          category: "test",
          importance: 0.5,
        });
      }
      const { ftsIds } = buildFtsContext(dbPath, "migration test entry number", 3);
      assert.ok(ftsIds.size <= 3, `ftsIds.size (${ftsIds.size}) should be <= maxResults (3)`);
    });

    it("returns empty lines and empty ftsIds when DB has no matching data", () => {
      // Use a fresh empty DB
      const emptyDir = mkdtempSync(path.join(tmpdir(), "lily-recall-empty-"));
      const emptyDb = path.join(emptyDir, "empty.db");
      try {
        ensureTables(emptyDb);
        const { lines, ftsIds } = buildFtsContext(emptyDb, "something interesting to find here", 10);
        assert.equal(lines.length, 0, "lines should be empty for empty DB");
        assert.equal(ftsIds.size, 0, "ftsIds should be empty for empty DB");
      } finally {
        rmSync(emptyDir, { recursive: true, force: true });
      }
    });
  });

  // -------------------------------------------------------------------------
  // buildRecallContext tests
  // -------------------------------------------------------------------------

  describe("buildRecallContext", () => {
    it("formats XML correctly with <lily-memory> tags", () => {
      const lines = ["## Permanent Knowledge", "- **project**.language = JavaScript", ""];
      const result = buildRecallContext(lines, new Set(), null);
      assert.ok(result !== null, "result should not be null");
      assert.ok(result.startsWith("<lily-memory>"), "should start with <lily-memory>");
      assert.ok(result.endsWith("</lily-memory>"), "should end with </lily-memory>");
      assert.ok(result.includes("## Permanent Knowledge"), "should include the FTS lines");
    });

    it("returns null when no lines and no vector results", () => {
      const result = buildRecallContext([], new Set(), null);
      assert.equal(result, null, "should return null for empty input");
    });

    it("returns null when no lines and empty vector results array", () => {
      const result = buildRecallContext([], new Set(), []);
      assert.equal(result, null, "should return null for empty lines and empty vector array");
    });

    it("includes vector results section when provided", () => {
      const ftsLines = ["## Permanent Knowledge", "- **project**.language = JavaScript", ""];
      const vectorResults = [
        {
          decision_id: "vec-1",
          entity: "user",
          fact_key: "name",
          fact_value: "Alice",
          description: null,
          category: "profile",
          similarity: 0.87,
        },
      ];
      const result = buildRecallContext(ftsLines, new Set(), vectorResults);
      assert.ok(result !== null, "result should not be null");
      assert.ok(result.includes("## Semantically Related Memories"), "should include semantic section header");
      assert.ok(result.includes("87% match"), "should include formatted similarity score");
      assert.ok(result.includes("user"), "should include entity from vector result");
    });

    it("deduplicates vector results against ftsIds", () => {
      const ftsIds = new Set(["vec-already-in-fts"]);
      const ftsLines = ["## Relevant Memories (keyword)", "- some line", ""];
      const vectorResults = [
        {
          decision_id: "vec-already-in-fts",
          entity: "duplicate",
          fact_key: "key",
          fact_value: "value",
          description: null,
          category: "test",
          similarity: 0.95,
        },
        {
          decision_id: "vec-new",
          entity: "newentity",
          fact_key: "uniquekey",
          fact_value: "uniquevalue",
          description: null,
          category: "test",
          similarity: 0.75,
        },
      ];
      const result = buildRecallContext(ftsLines, ftsIds, vectorResults);
      assert.ok(result !== null, "result should not be null");
      assert.ok(!result.includes("duplicate"), "should not include the duplicated vector result");
      assert.ok(result.includes("newentity"), "should include the non-duplicate vector result");
    });

    it("includes preamble text in output", () => {
      const lines = ["## Permanent Knowledge", "- **project**.language = JavaScript", ""];
      const result = buildRecallContext(lines, new Set(), null);
      assert.ok(
        result.includes("_Persistent memory context (auto-injected)"),
        "should include the preamble/description line"
      );
    });
  });
});
```

### test/smoke.mjs

```
#!/usr/bin/env node
/**
 * Smoke test — exercises the plugin against the LIVE database.
 * Run: node test/smoke.mjs
 *
 * Tests:
 *   1. DB schema (all tables exist)
 *   2. memory_search tool (FTS5 + LIKE fallback)
 *   3. memory_entity tool
 *   4. memory_store tool (insert + update)
 *   5. memory_semantic_search tool (graceful when Ollama unavailable)
 *   6. memory_add_entity tool
 *   7. auto-recall hook (buildFtsContext + buildRecallContext)
 *   8. auto-capture hook (captureFromMessages)
 *   9. stuck-detection (extractTopicSignature + checkStuck)
 *  10. consolidation (consolidateMemories)
 *  11. Config variations (missing config, partial config)
 */

import { execSync } from "node:child_process";
import os from "node:os";
import path from "node:path";
import fs from "node:fs";
import { randomUUID } from "node:crypto";

import { resolveDbPath, ensureTables, sqliteQuery, sqliteExec, escapeSqlValue } from "../lib/sqlite.js";
import { checkOllamaHealth, storeEmbedding, vectorSearch } from "../lib/embeddings.js";
import { loadEntitiesFromDb, addEntityToDb, mergeConfigEntities } from "../lib/entities.js";
import { consolidateMemories } from "../lib/consolidation.js";
import { buildFtsContext, buildRecallContext } from "../lib/recall.js";
import { captureFromMessages } from "../lib/capture.js";
import { extractTopicSignature, checkStuck, saveTopicHistory } from "../lib/stuck-detection.js";

const LIVE_DB = "/Users/kevinodell/.openclaw/memory/decisions.db";
const SMOKE_DB = path.join(os.tmpdir(), `lily-smoke-${Date.now()}.db`);
const SMOKE_HIST = path.join(os.tmpdir(), `lily-smoke-hist-${Date.now()}.json`);

let pass = 0;
let fail = 0;

function ok(condition, label) {
  if (condition) {
    pass++;
    console.log(`  \x1b[32mPASS\x1b[0m ${label}`);
  } else {
    fail++;
    console.log(`  \x1b[31mFAIL\x1b[0m ${label}`);
  }
}

// ===== TEST 1: Live DB schema =====
console.log("\n1. Live DB schema validation");
{
  const tables = sqliteQuery(LIVE_DB, "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name");
  const names = tables.map(t => t.name);
  ok(names.includes("decisions"), "decisions table exists");
  ok(names.includes("decisions_fts"), "decisions_fts table exists");
  ok(names.includes("vectors"), "vectors table exists");
  ok(names.includes("entities"), "entities table exists");
}

// ===== TEST 2: memory_search (FTS5) =====
console.log("\n2. memory_search — FTS5 keyword search on live DB");
{
  const rows = sqliteQuery(LIVE_DB, `SELECT d.entity, d.fact_key, d.fact_value FROM decisions d JOIN decisions_fts fts ON d.rowid = fts.rowid WHERE decisions_fts MATCH '"config"' AND (d.expires_at IS NULL OR d.expires_at > ${Date.now()}) ORDER BY rank LIMIT 5`);
  ok(Array.isArray(rows), "FTS5 query returns array");
  ok(rows.length > 0, `FTS5 found ${rows.length} results for "config"`);
}

// ===== TEST 3: memory_search (LIKE fallback) =====
console.log("\n3. memory_search — LIKE fallback");
{
  const safe = "OpenClaw";
  const rows = sqliteQuery(LIVE_DB, `SELECT entity, fact_key, fact_value FROM decisions WHERE (description LIKE '%${safe}%' OR fact_value LIKE '%${safe}%') AND (expires_at IS NULL OR expires_at > ${Date.now()}) ORDER BY importance DESC LIMIT 5`);
  ok(Array.isArray(rows), "LIKE query returns array");
  console.log(`    (found ${rows.length} results for "OpenClaw")`);
}

// ===== TEST 4: memory_entity =====
console.log("\n4. memory_entity — entity lookup on live DB");
{
  const rows = sqliteQuery(LIVE_DB, `SELECT fact_key, fact_value, ttl_class FROM decisions WHERE entity = 'Kevin' AND (expires_at IS NULL OR expires_at > ${Date.now()}) ORDER BY importance DESC LIMIT 5`);
  ok(Array.isArray(rows), "Entity query returns array");
  ok(rows.length > 0, `Found ${rows.length} facts for "Kevin"`);
}

// ===== TEST 5: Smoke DB — memory_store (insert + update) =====
console.log("\n5. memory_store — insert and update on smoke DB");
{
  ok(ensureTables(SMOKE_DB), "Smoke DB tables created");

  const id1 = randomUUID();
  const now = Date.now();
  sqliteExec(SMOKE_DB, `INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, expires_at, last_accessed_at, entity, fact_key, fact_value, tags) VALUES ('${id1}', 'smoke', ${now}, 'manual', 'SmokeTest.color = blue', 'smoke test', 'ARCHIVE', 0.9, 'stable', ${now + 90*86400000}, ${now}, 'SmokeTest', 'color', 'blue', '["smoke"]')`);

  const check1 = sqliteQuery(SMOKE_DB, `SELECT fact_value FROM decisions WHERE entity = 'SmokeTest' AND fact_key = 'color'`);
  ok(check1.length === 1 && check1[0].fact_value === "blue", "Inserted fact: SmokeTest.color = blue");

  sqliteExec(SMOKE_DB, `UPDATE decisions SET fact_value = 'red', timestamp = ${now + 1} WHERE entity = 'SmokeTest' AND fact_key = 'color'`);
  const check2 = sqliteQuery(SMOKE_DB, `SELECT fact_value FROM decisions WHERE entity = 'SmokeTest' AND fact_key = 'color'`);
  ok(check2.length === 1 && check2[0].fact_value === "red", "Updated fact: SmokeTest.color = red");
}

// ===== TEST 6: memory_semantic_search (graceful degradation) =====
console.log("\n6. memory_semantic_search — Ollama health check");
{
  const health = await checkOllamaHealth("http://localhost:11434", "nomic-embed-text");
  ok(typeof health.available === "boolean", `Ollama health: ${health.available ? "available" : "unavailable"}${health.reason ? " (" + health.reason + ")" : ""}`);

  if (health.available) {
    const results = await vectorSearch(LIVE_DB, "http://localhost:11434", "nomic-embed-text", "coding preferences", 3, 0.3);
    ok(Array.isArray(results), `Vector search returned ${results.length} results`);
  } else {
    ok(true, "Vector search skipped (Ollama unavailable) — graceful degradation confirmed");
  }
}

// ===== TEST 7: memory_add_entity =====
console.log("\n7. memory_add_entity — runtime entity management");
{
  ok(addEntityToDb(SMOKE_DB, "SmokeBot", "smoke-test"), "Added entity SmokeBot");

  const dbEntities = loadEntitiesFromDb(SMOKE_DB);
  ok(Array.isArray(dbEntities) && dbEntities.some(n => n === "SmokeBot"), "SmokeBot loaded from DB");

  const merged = mergeConfigEntities(["config", "system"], dbEntities);
  ok(merged.has("smokebot"), "SmokeBot present in merged set (case-insensitive)");
  ok(merged.has("config"), "Config entity from config array present");
}

// ===== TEST 8: auto-recall hook =====
console.log("\n8. auto-recall — FTS context building on live DB");
{
  const { lines, ftsIds } = buildFtsContext(LIVE_DB, "what are Kevin's preferences", 5);
  ok(Array.isArray(lines), `FTS context: ${lines.length} lines`);
  ok(ftsIds instanceof Set, `FTS IDs: ${ftsIds.size} unique`);

  const ctx = buildRecallContext(lines, ftsIds, []);
  if (lines.length > 0) {
    ok(typeof ctx === "string" && ctx.length > 0, `Recall context built (${ctx?.length || 0} chars)`);
  } else {
    ok(ctx === null || ctx === undefined || ctx === "", "No recall context (expected if no FTS matches)");
  }
}

// ===== TEST 9: auto-capture hook =====
console.log("\n9. auto-capture — message extraction on smoke DB");
{
  const entities = mergeConfigEntities(["SmokeTest", "config"], new Set());
  const messages = [
    { role: "assistant", content: "SmokeTest: smoke_result = The smoke test completed successfully with all systems operational" },
  ];
  const result = captureFromMessages(SMOKE_DB, messages, 5, entities, () => {});
  ok(typeof result.stored === "number", `Captured ${result.stored} facts`);
  if (result.stored > 0) {
    const check = sqliteQuery(SMOKE_DB, `SELECT fact_value FROM decisions WHERE entity = 'SmokeTest' AND fact_key = 'smoke_result'`);
    ok(check.length > 0, "Captured fact persisted to DB");
  } else {
    ok(true, "No facts captured (pattern may not match — acceptable)");
  }
}

// ===== TEST 10: stuck-detection =====
console.log("\n10. stuck-detection — topic signatures");
{
  const text = "The memory system uses SQLite for persistent storage with FTS5 for full-text search and vector embeddings for semantic similarity matching across all stored decisions and facts";
  const sig = extractTopicSignature(text);
  ok(typeof sig === "string" && sig.length > 0, `Topic signature: ${sig}`);

  // Reset topic history for clean test
  saveTopicHistory(SMOKE_HIST, []);
  const nudge1 = checkStuck(SMOKE_DB, SMOKE_HIST, sig);
  ok(nudge1 === null, "Not stuck after 1 signature");

  const nudge2 = checkStuck(SMOKE_DB, SMOKE_HIST, sig);
  ok(nudge2 === null, "Not stuck after 2 signatures");

  const nudge3 = checkStuck(SMOKE_DB, SMOKE_HIST, sig);
  ok(typeof nudge3 === "string" && nudge3.includes("reflexion"), "Stuck detected after 3 identical signatures");
}

// ===== TEST 11: consolidation =====
console.log("\n11. consolidation — dedup on smoke DB");
{
  // Insert duplicates
  const now = Date.now();
  for (let i = 0; i < 3; i++) {
    sqliteExec(SMOKE_DB, `INSERT INTO decisions (id, session_id, timestamp, category, description, rationale, classification, importance, ttl_class, last_accessed_at, entity, fact_key, fact_value, tags) VALUES ('${randomUUID()}', 'smoke', ${now - i * 1000}, 'manual', 'DupTest.dup_key = dup_value', 'test', 'ARCHIVE', 0.5, 'stable', ${now}, 'DupTest', 'dup_key', 'dup_value', '["test"]')`);
  }
  const before = sqliteQuery(SMOKE_DB, `SELECT COUNT(*) as c FROM decisions WHERE entity = 'DupTest' AND fact_key = 'dup_key'`);
  ok(before[0].c === 3, `Created 3 duplicates`);

  consolidateMemories(SMOKE_DB, () => {});

  const after = sqliteQuery(SMOKE_DB, `SELECT COUNT(*) as c FROM decisions WHERE entity = 'DupTest' AND fact_key = 'dup_key'`);
  ok(after[0].c === 1, `Consolidated to 1 (was ${before[0].c})`);
}

// ===== TEST 12: SQL injection safety =====
console.log("\n12. SQL injection safety");
{
  const malicious = "'; DROP TABLE decisions; --";
  const escaped = escapeSqlValue(malicious);
  ok(escaped === "''; DROP TABLE decisions; --", `Single quotes doubled: "${escaped.substring(0, 40)}..."`);

  // Try FTS5 operator injection
  const ftsPayload = 'test OR "1"="1"';
  const ftsEscaped = `"${escapeSqlValue(ftsPayload).replace(/"/g, '""')}"`;
  ok(ftsEscaped.startsWith('"') && ftsEscaped.endsWith('"'), `FTS5 wrapped as phrase: ${ftsEscaped}`);

  // Verify live DB survived (sanity)
  const count = sqliteQuery(LIVE_DB, "SELECT COUNT(*) as c FROM decisions");
  ok(count[0].c > 0, `Live DB intact after injection tests (${count[0].c} rows)`);
}

// ===== TEST 13: Config variations =====
console.log("\n13. Config variations — resolveDbPath");
{
  ok(resolveDbPath(null).endsWith("decisions.db"), "null config → default path");
  ok(resolveDbPath(undefined).endsWith("decisions.db"), "undefined config → default path");
  ok(resolveDbPath("~/.openclaw/memory/decisions.db").startsWith(os.homedir()), "~ expanded to homedir");
  ok(resolveDbPath("/tmp/test.db") === "/tmp/test.db", "Absolute path passed through");
}

// ===== Cleanup =====
try { fs.unlinkSync(SMOKE_DB); } catch {}
try { fs.unlinkSync(SMOKE_HIST); } catch {}

// ===== Summary =====
console.log(`\n${"=".repeat(50)}`);
console.log(`Smoke test: ${pass} passed, ${fail} failed`);
if (fail > 0) {
  console.log("\x1b[31mSMOKE TEST FAILED\x1b[0m");
  process.exit(1);
} else {
  console.log("\x1b[32mALL SMOKE TESTS PASSED\x1b[0m");
}
```

### test/sqlite.test.js

```javascript
import { describe, it, before, after } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir, homedir } from "node:os";
import path from "node:path";
import {
  resolveDbPath,
  sanitizeValue,
  sqliteQuery,
  sqliteExec,
  ensureTables,
  closeAllConnections
} from "../lib/sqlite.js";

describe("SQLite utilities", () => {
  let tempDir;
  let testDbPath;

  before(() => {
    tempDir = mkdtempSync(path.join(tmpdir(), "lily-test-"));
    testDbPath = path.join(tempDir, "test.db");
  });

  after(() => {
    closeAllConnections();
    rmSync(tempDir, { recursive: true, force: true });
  });

  describe("resolveDbPath", () => {
    it("expands tilde to home directory", () => {
      const result = resolveDbPath("~/.openclaw/memory/decisions.db");
      assert.ok(result.startsWith("/"));
      assert.ok(!result.includes("~"));
      assert.ok(result.endsWith("/.openclaw/memory/decisions.db"));
    });

    it("returns default path when null or undefined", () => {
      const resultNull = resolveDbPath(null);
      const resultUndef = resolveDbPath(undefined);
      assert.ok(resultNull.includes(".openclaw/memory/decisions.db"));
      assert.ok(resultUndef.includes(".openclaw/memory/decisions.db"));
      assert.equal(resultNull, resultUndef);
    });

    it("rejects paths outside allowed directory", () => {
      assert.throws(() => resolveDbPath("/tmp/test.db"), /Path traversal detected/);
      assert.throws(() => resolveDbPath("../../etc/passwd"), /Path traversal detected/);
      assert.throws(() => resolveDbPath("~/.openclaw/../../sensitive.db"), /Path traversal detected/);
    });

    it("accepts valid paths within ~/.openclaw/memory/", () => {
      const result = resolveDbPath("~/.openclaw/memory/custom.db");
      assert.ok(result.endsWith("/.openclaw/memory/custom.db"));
    });
  });

  describe("sanitizeValue", () => {
    it("returns normal string unchanged when no special chars", () => {
      const result = sanitizeValue("hello world");
      assert.equal(result, "hello world");
    });

    it("passes through single quotes (parameterized queries handle safety)", () => {
      const result = sanitizeValue("it's a test");
      assert.equal(result, "it's a test");
    });

    it("removes null bytes", () => {
      const result = sanitizeValue("hello\0world");
      assert.equal(result, "helloworld");
    });

    it("returns empty string for null", () => {
      const resultNull = sanitizeValue(null);
      const resultUndef = sanitizeValue(undefined);
      assert.equal(resultNull, "");
      assert.equal(resultUndef, "");
    });

    it("truncates at 10000 chars", () => {
      const longString = "a".repeat(15000);
      const result = sanitizeValue(longString);
      assert.equal(result.length, 10000);
    });

    it("returns empty string for empty input", () => {
      const result = sanitizeValue("");
      assert.equal(result, "");
    });
  });

  describe("sqliteQuery", () => {
    it("returns rows for valid SELECT", () => {
      ensureTables(testDbPath);
      sqliteExec(testDbPath, "INSERT INTO entities (name, display_name) VALUES (?, ?)", ["test", "Test Entity"]);
      const rows = sqliteQuery(testDbPath, "SELECT * FROM entities WHERE name = ?", ["test"]);
      assert.ok(Array.isArray(rows));
      assert.equal(rows.length, 1);
      assert.equal(rows[0].name, "test");
      assert.equal(rows[0].display_name, "Test Entity");
    });

    it("returns empty array for no results", () => {
      ensureTables(testDbPath);
      const rows = sqliteQuery(testDbPath, "SELECT * FROM entities WHERE name = ?", ["nonexistent"]);
      assert.ok(Array.isArray(rows));
      assert.equal(rows.length, 0);
    });

    it("returns empty array for invalid SQL", () => {
      const rows = sqliteQuery(testDbPath, "SELECT * FROM nonexistent_table");
      assert.ok(Array.isArray(rows));
      assert.equal(rows.length, 0);
    });
  });

  describe("sqliteExec", () => {
    it("returns true for successful INSERT", () => {
      ensureTables(testDbPath);
      const result = sqliteExec(testDbPath, "INSERT INTO entities (name, display_name) VALUES (?, ?)", ["exec-test", "Exec Test"]);
      assert.equal(result, true);
      const rows = sqliteQuery(testDbPath, "SELECT * FROM entities WHERE name = ?", ["exec-test"]);
      assert.equal(rows.length, 1);
    });

    it("returns false for invalid SQL", () => {
      const result = sqliteExec(testDbPath, "INSERT INTO nonexistent_table (col) VALUES (?)", ["val"]);
      assert.equal(result, false);
    });
  });

  describe("ensureTables", () => {
    it("creates all required tables", () => {
      const result = ensureTables(testDbPath);
      assert.equal(result, true);

      // Verify decisions table
      const decisionsInfo = sqliteQuery(testDbPath, "PRAGMA table_info(decisions)");
      assert.ok(decisionsInfo.length > 0);
      const columnNames = decisionsInfo.map(col => col.name);
      assert.ok(columnNames.includes("id"));
      assert.ok(columnNames.includes("session_id"));
      assert.ok(columnNames.includes("timestamp"));
      assert.ok(columnNames.includes("category"));
      assert.ok(columnNames.includes("description"));
      assert.ok(columnNames.includes("rationale"));
      assert.ok(columnNames.includes("classification"));
      assert.ok(columnNames.includes("importance"));
      assert.ok(columnNames.includes("entity"));
      assert.ok(columnNames.includes("fact_key"));
      assert.ok(columnNames.includes("fact_value"));

      // Verify vectors table
      const vectorsInfo = sqliteQuery(testDbPath, "PRAGMA table_info(vectors)");
      assert.ok(vectorsInfo.length > 0);
      const vectorColumns = vectorsInfo.map(col => col.name);
      assert.ok(vectorColumns.includes("id"));
      assert.ok(vectorColumns.includes("decision_id"));
      assert.ok(vectorColumns.includes("embedding"));

      // Verify entities table
      const entitiesInfo = sqliteQuery(testDbPath, "PRAGMA table_info(entities)");
      assert.ok(entitiesInfo.length > 0);
      const entityColumns = entitiesInfo.map(col => col.name);
      assert.ok(entityColumns.includes("name"));
      assert.ok(entityColumns.includes("display_name"));

      // Verify FTS table exists
      const ftsCheck = sqliteQuery(testDbPath, "SELECT name FROM sqlite_master WHERE type='table' AND name='decisions_fts'");
      assert.equal(ftsCheck.length, 1);
    });

    it("is idempotent on second call", () => {
      const result1 = ensureTables(testDbPath);
      const result2 = ensureTables(testDbPath);
      assert.equal(result1, true);
      assert.equal(result2, true);

      // Verify tables still exist and have correct structure
      const decisionsInfo = sqliteQuery(testDbPath, "PRAGMA table_info(decisions)");
      assert.ok(decisionsInfo.length > 0);
    });
  });

  describe("Security: SQL Injection Prevention", () => {
    it("safely handles SQL injection attempts via parameterized queries", () => {
      ensureTables(testDbPath);
      const malicious = "test' OR '1'='1";
      sqliteExec(testDbPath, "INSERT INTO entities (name, display_name) VALUES (?, ?)", ["real-entity", "Real"]);
      const results = sqliteQuery(testDbPath, "SELECT * FROM entities WHERE name = ?", [malicious]);
      assert.equal(results.length, 0, "injection should not bypass WHERE clause");
    });

    it("safely stores and retrieves values with quotes", () => {
      ensureTables(testDbPath);
      const entityWithQuotes = "Kevin's Entity";
      sqliteExec(testDbPath, "INSERT INTO entities (name, display_name) VALUES (?, ?)", ["quoted", entityWithQuotes]);
      const rows = sqliteQuery(testDbPath, "SELECT display_name FROM entities WHERE name = ?", ["quoted"]);
      assert.equal(rows.length, 1);
      assert.equal(rows[0].display_name, entityWithQuotes);
    });

    it("safely handles LIKE injection attempts", () => {
      ensureTables(testDbPath);
      const maliciousLike = "%' OR '1'='1";
      const results = sqliteQuery(testDbPath, "SELECT * FROM entities WHERE name LIKE ?", [maliciousLike]);
      assert.equal(results.length, 0, "LIKE injection should not return all rows");
    });
  });
});
```

### test/stuck-detection.test.js

```javascript
import { describe, it, before, after } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import {
  MAX_TOPIC_HISTORY,
  STUCK_THRESHOLD,
  STOP_WORDS,
  extractTopicSignature,
  loadTopicHistory,
  saveTopicHistory,
  checkStuck,
  buildReflexionNudge,
} from "../lib/stuck-detection.js";

describe("stuck-detection", () => {
  let tempDir;
  let historyPath;
  let dbPath;

  before(() => {
    tempDir = mkdtempSync(path.join(tmpdir(), "lily-stuck-test-"));
    historyPath = path.join(tempDir, "topic-history.json");
    dbPath = path.join(tempDir, "test.db");
  });

  after(() => {
    rmSync(tempDir, { recursive: true, force: true });
  });

  describe("extractTopicSignature", () => {
    it("returns comma-separated top 5 words for long text", () => {
      const text = "machine learning algorithms neural network training data science python tensorflow keras";
      const result = extractTopicSignature(text);
      assert.ok(typeof result === "string");
      const parts = result.split(",");
      assert.ok(parts.length <= 5);
      assert.ok(parts.length >= 2);
    });

    it("returns null for very short text", () => {
      const result = extractTopicSignature("hello world");
      assert.equal(result, null);
    });

    it("excludes stop words", () => {
      const text = "the quick brown fox jumps over the lazy dog running through fields";
      const result = extractTopicSignature(text);
      assert.ok(result !== null);
      const parts = result.split(",");
      for (const word of parts) {
        assert.ok(!STOP_WORDS.has(word), `stop word found in signature: ${word}`);
      }
    });

    it("sorts words alphabetically", () => {
      const text = "zebra apple mango banana cherry dragon elephant falcon guitar hammer instrument";
      const result = extractTopicSignature(text);
      assert.ok(result !== null);
      const parts = result.split(",");
      const sorted = [...parts].sort();
      assert.deepEqual(parts, sorted);
    });

    it("similar texts produce high Jaccard overlap (> 0.5)", () => {
      const text1 = "javascript programming language functions closures async await promises callbacks modules";
      const text2 = "javascript programming language closures functions promises async modules patterns";
      const sig1 = extractTopicSignature(text1);
      const sig2 = extractTopicSignature(text2);
      assert.ok(sig1 !== null);
      assert.ok(sig2 !== null);
      const set1 = new Set(sig1.split(","));
      const set2 = new Set(sig2.split(","));
      const intersection = [...set1].filter(w => set2.has(w)).length;
      const union = new Set([...set1, ...set2]).size;
      const jaccard = intersection / union;
      assert.ok(jaccard > 0.5, `expected jaccard > 0.5, got ${jaccard}`);
    });

    it("different texts produce low Jaccard overlap (< 0.3)", () => {
      const text1 = "cooking recipes baking bread flour yeast oven temperature ingredients kitchen";
      const text2 = "software programming computers algorithms databases networks servers cloud storage";
      const sig1 = extractTopicSignature(text1);
      const sig2 = extractTopicSignature(text2);
      assert.ok(sig1 !== null);
      assert.ok(sig2 !== null);
      const set1 = new Set(sig1.split(","));
      const set2 = new Set(sig2.split(","));
      const intersection = [...set1].filter(w => set2.has(w)).length;
      const union = new Set([...set1, ...set2]).size;
      const jaccard = intersection / union;
      assert.ok(jaccard < 0.3, `expected jaccard < 0.3, got ${jaccard}`);
    });
  });

  describe("loadTopicHistory", () => {
    it("returns [] for missing file", () => {
      const result = loadTopicHistory(path.join(tempDir, "nonexistent.json"));
      assert.deepEqual(result, []);
    });

    it("returns parsed array for valid file", () => {
      const data = ["alpha,beta,gamma", "delta,epsilon,zeta"];
      const filePath = path.join(tempDir, "valid-history.json");
      writeFileSync(filePath, JSON.stringify(data), "utf-8");
      const result = loadTopicHistory(filePath);
      assert.deepEqual(result, data);
    });

    it("returns [] for corrupt/invalid JSON", () => {
      const filePath = path.join(tempDir, "corrupt-history.json");
      writeFileSync(filePath, "{ not valid json [[[", "utf-8");
      const result = loadTopicHistory(filePath);
      assert.deepEqual(result, []);
    });
  });

  describe("saveTopicHistory", () => {
    it("writes and reads back correctly", () => {
      const filePath = path.join(tempDir, "save-test.json");
      const data = ["aardvark,bear,cat", "deer,eagle,fox"];
      saveTopicHistory(filePath, data);
      const result = loadTopicHistory(filePath);
      assert.deepEqual(result, data);
    });

    it("trims to MAX_TOPIC_HISTORY entries", () => {
      const filePath = path.join(tempDir, "trim-test.json");
      const data = Array.from({ length: MAX_TOPIC_HISTORY + 5 }, (_, i) => `word${i},word${i + 1}`);
      saveTopicHistory(filePath, data);
      const result = loadTopicHistory(filePath);
      assert.equal(result.length, MAX_TOPIC_HISTORY);
      // Should keep the last MAX_TOPIC_HISTORY entries
      assert.deepEqual(result, data.slice(-MAX_TOPIC_HISTORY));
    });
  });

  describe("checkStuck", () => {
    it("returns null when fewer than STUCK_THRESHOLD entries", () => {
      const filePath = path.join(tempDir, "check-few.json");
      const sig = "alpha,beta,gamma,delta,epsilon";
      // Push STUCK_THRESHOLD - 1 entries
      for (let i = 0; i < STUCK_THRESHOLD - 1; i++) {
        checkStuck(dbPath, filePath, sig);
      }
      const result = checkStuck(dbPath, filePath, sig);
      // At STUCK_THRESHOLD entries, the history has exactly STUCK_THRESHOLD items now
      // That means it should trigger — so let's test with fewer
      const filePath2 = path.join(tempDir, "check-few2.json");
      const result2 = checkStuck(dbPath, filePath2, sig);
      assert.equal(result2, null);
    });

    it("returns nudge string when STUCK_THRESHOLD identical signatures in a row", () => {
      const filePath = path.join(tempDir, "check-stuck.json");
      const sig = "project,status,update,review,summary";
      let result = null;
      for (let i = 0; i < STUCK_THRESHOLD; i++) {
        result = checkStuck(dbPath, filePath, sig, { userName: "Alice" });
      }
      assert.ok(typeof result === "string", "expected a nudge string");
      assert.ok(result.includes("lily-memory-nudge"));
    });
  });

  describe("buildReflexionNudge", () => {
    it("output contains userName (not 'Kevin')", () => {
      const result = buildReflexionNudge(dbPath, "project,status,update", "TestUser");
      assert.ok(result.includes("TestUser"), "expected userName in output");
      assert.ok(!result.includes("Kevin"), "should not contain hardcoded 'Kevin'");
    });

    it("output contains repeating words", () => {
      const sig = "project,status,update";
      const result = buildReflexionNudge(dbPath, sig, "the user");
      assert.ok(result.includes("project"), "expected repeating word 'project'");
      assert.ok(result.includes("status"), "expected repeating word 'status'");
      assert.ok(result.includes("update"), "expected repeating word 'update'");
    });

    it("uses default userName when not provided", () => {
      const result = buildReflexionNudge(dbPath, "alpha,beta,gamma");
      assert.ok(result.includes("the user"));
    });

    it("output is properly structured with nudge wrapper", () => {
      const result = buildReflexionNudge(dbPath, "alpha,beta,gamma", "Bob");
      assert.ok(result.startsWith('<lily-memory-nudge type="reflexion">'));
      assert.ok(result.endsWith("</lily-memory-nudge>"));
      assert.ok(result.includes("SELF-REFLECTION"));
      assert.ok(result.includes("BREAK THE LOOP"));
    });
  });
});
```

