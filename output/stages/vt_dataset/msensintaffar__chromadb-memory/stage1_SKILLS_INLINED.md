---
name: chromadb-memory
description: Long-term memory via ChromaDB with local Ollama embeddings. Auto-recall injects relevant context every turn. No cloud APIs required — fully self-hosted.
version: 1.2.0
author: matts
homepage: https://github.com/openclaw/openclaw
metadata:
  openclaw:
    emoji: "🧠"
    requires:
      bins: ["curl"]
    category: "memory"
tags:
  - memory
  - chromadb
  - ollama
  - vector-search
  - local
  - self-hosted
  - auto-recall
---

# ChromaDB Memory

Long-term semantic memory backed by ChromaDB and local Ollama embeddings. Zero cloud dependencies.

## What It Does

- **Auto-recall**: Before every agent turn, queries ChromaDB with the user's message and injects relevant context automatically
- **`chromadb_search` tool**: Manual semantic search over your ChromaDB collection
- **100% local**: Ollama (nomic-embed-text) for embeddings, ChromaDB for vector storage

## Prerequisites

1. **ChromaDB** running (Docker recommended):
   ```bash
   docker run -d --name chromadb -p 8100:8000 chromadb/chroma:latest
   ```

2. **Ollama** with an embedding model:
   ```bash
   ollama pull nomic-embed-text
   ```

3. **Indexed documents** in ChromaDB. Use any ChromaDB-compatible indexer to populate your collection.

## Install

```bash
# 1. Copy the plugin extension
mkdir -p ~/.openclaw/extensions/chromadb-memory
cp {baseDir}/scripts/index.ts ~/.openclaw/extensions/chromadb-memory/
cp {baseDir}/scripts/openclaw.plugin.json ~/.openclaw/extensions/chromadb-memory/

# 2. Add to your OpenClaw config (~/.openclaw/openclaw.json):
```

```json
{
  "plugins": {
    "entries": {
      "chromadb-memory": {
        "enabled": true,
        "config": {
          "chromaUrl": "http://localhost:8100",
          "collectionName": "longterm_memory",
          "ollamaUrl": "http://localhost:11434",
          "embeddingModel": "nomic-embed-text",
          "autoRecall": true,
          "autoRecallResults": 3,
          "minScore": 0.5
        }
      }
    }
  }
}
```

```bash
# 4. Restart the gateway
openclaw gateway restart
```

## Config Options

| Option | Default | Description |
|--------|---------|-------------|
| `chromaUrl` | `http://localhost:8100` | ChromaDB server URL |
| `collectionName` | `longterm_memory` | Collection name (auto-resolves UUID, survives reindexing) |
| `collectionId` | — | Collection UUID (optional fallback) |
| `ollamaUrl` | `http://localhost:11434` | Ollama API URL |
| `embeddingModel` | `nomic-embed-text` | Ollama embedding model |
| `autoRecall` | `true` | Auto-inject relevant memories each turn |
| `autoRecallResults` | `3` | Max auto-recall results per turn |
| `minScore` | `0.5` | Minimum similarity score (0-1) |

## How It Works

1. You send a message
2. Plugin embeds your message via Ollama (nomic-embed-text, 768 dimensions)
3. Queries ChromaDB for nearest neighbors
4. Results above `minScore` are injected into the agent's context as `<chromadb-memories>`
5. Agent responds with relevant long-term context available

## Token Cost

Auto-recall adds ~275 tokens per turn worst case (3 results × ~300 chars + wrapper). Against a 200K+ context window, this is negligible.

## Tuning

- **Too noisy?** Raise `minScore` to 0.6 or 0.7
- **Missing context?** Lower `minScore` to 0.4, increase `autoRecallResults` to 5
- **Want manual only?** Set `autoRecall: false`, use `chromadb_search` tool

## Architecture

```
User Message → Ollama (embed) → ChromaDB (query) → Context Injection
                                                  ↓
                                          Agent Response
```

No OpenAI. No cloud. Your memories stay on your hardware.

## [Additional Markdown]

### README.md

# chromadb-memory

Long-term memory via ChromaDB with local Ollama embeddings. Auto-recall injects relevant context every turn. No cloud APIs required — fully self-hosted.

## ⚠️ Important: Upgrade to v1.1.1

**v1.0.0 had a critical silent failure bug.** If your indexer/reindexer deletes and recreates the ChromaDB collection (which most do), the collection UUID changes — and v1.0.0 used a hardcoded UUID in the config. This meant **auto-recall silently stopped working** after the first reindex, with no error message. You'd have no idea your long-term memory was gone.

**v1.1.0** fixes this by resolving collections by **name** instead of UUID. It survives reindexing automatically.

**v1.1.1** adds error surfacing — if ChromaDB is unreachable or the collection is missing, the agent now sees a warning in its context instead of silent failure.

**v1.2.0** adds hybrid search — combines vector similarity with keyword matching for much better proper noun recall (names, places, specific terms).

**To upgrade:** Update the plugin files and add `collectionName` to your config (default: `longterm_memory`). The `collectionId` field is no longer required.

## Setup

### Requirements
- ChromaDB v2 server (local or remote)
- Ollama with `nomic-embed-text` model (or any embedding model)
- An indexed collection in ChromaDB

### Config

```json
{
  "chromadb-memory": {
    "enabled": true,
    "config": {
      "chromaUrl": "http://localhost:8100",
      "collectionName": "longterm_memory",
      "ollamaUrl": "http://localhost:11434",
      "embeddingModel": "nomic-embed-text",
      "autoRecall": true,
      "autoRecallResults": 3,
      "minScore": 0.5
    }
  }
}
```

| Field | Default | Description |
|-------|---------|-------------|
| `chromaUrl` | `http://localhost:8100` | ChromaDB server URL |
| `collectionName` | `longterm_memory` | Collection name (recommended — survives reindexing) |
| `collectionId` | — | Collection UUID (optional, fallback if name fails) |
| `ollamaUrl` | `http://localhost:11434` | Ollama server URL |
| `embeddingModel` | `nomic-embed-text` | Embedding model name |
| `autoRecall` | `true` | Inject relevant memories before each agent turn |
| `autoRecallResults` | `3` | Number of memories to inject |
| `minScore` | `0.5` | Minimum similarity score (0-1) |

## Features

- **Auto-recall**: Relevant memories injected into agent context before each turn
- **Manual search**: `chromadb_search` tool for explicit queries
- **Name-based resolution**: Collection UUID auto-resolved from name (v1.1.0+)
- **Error surfacing**: Agent sees warnings when ChromaDB is unavailable (v1.1.1+)
- **Self-healing**: Cached collection ID auto-invalidates on failure and re-resolves
- **Hybrid search**: Vector + keyword matching for better proper noun recall (v1.2.0+)

## Changelog

### v1.2.0
- **Hybrid search**: Combines vector similarity with keyword matching for better proper noun recall
- Extracts capitalized words and quoted phrases from queries as keywords
- Runs parallel vector + `$contains` keyword-filtered queries, merges and deduplicates results
- Score boosts: +0.1 for results found by both methods, +0.05 for keyword-only matches
- Significantly improves recall for names, places, and specific terms that embeddings struggle with

### v1.1.1
- Auto-recall failures now surface as warnings in agent context (no more silent memory loss)
- Consecutive failure counter with escalating severity
- Cache invalidation on failure forces collection re-resolve

### v1.1.0
- New `collectionName` config option (default: `longterm_memory`)
- Auto-resolves collection UUID from name — survives reindexing
- `collectionId` no longer required (backwards compatible)

### v1.0.0
- Initial release
- ⚠️ Hardcoded `collectionId` breaks silently after reindexing


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "msensintaffar",
  "slug": "chromadb-memory",
  "displayName": "Chromadb Memory Pub",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1771186902156,
    "commit": "https://github.com/openclaw/skills/commit/dc3e9f1baf2879e3dc3a84479514a0f107239370"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1771178603115,
      "commit": "https://github.com/openclaw/skills/commit/284e1376d98a0467c01ef5271d65494ccf388846"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1771176577801,
      "commit": "https://github.com/openclaw/skills/commit/babebb7dbd60c0ff2d97abfad7872e5cbb43fc23"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769911812377,
      "commit": "https://github.com/clawdbot/skills/commit/9fdb59defa5035433bf04986dd092378dae52689"
    }
  ]
}
```

### manifest.json

```json
{
  "name": "chromadb-memory",
  "version": "1.2.0",
  "description": "Long-term memory via ChromaDB with local Ollama embeddings. Auto-recall injects relevant context every turn. No cloud APIs required.",
  "author": "matts",
  "license": "MIT",
  "tags": ["memory", "chromadb", "ollama", "vector-search", "local", "self-hosted", "auto-recall"],
  "files": [
    "SKILL.md",
    "manifest.json",
    "scripts/index.ts",
    "scripts/openclaw.plugin.json"
  ]
}
```

### scripts/index.ts

```typescript
/**
 * ChromaDB Memory Plugin for OpenClaw
 *
 * Provides:
 * 1. chromadb_search tool - manual semantic search over ChromaDB
 * 2. Auto-recall - injects relevant memories before each agent turn
 *
 * Uses local Ollama (nomic-embed-text) for embeddings. No cloud APIs.
 */

// Use plain JSON Schema instead of typebox (not available in workspace context)
type OpenClawPluginApi = any;

// ============================================================================
// Config
// ============================================================================

interface ChromaDBConfig {
  chromaUrl: string;
  collectionId: string;
  collectionName: string;
  ollamaUrl: string;
  embeddingModel: string;
  autoRecall: boolean;
  autoRecallResults: number;
  minScore: number;
}

function parseConfig(raw: unknown): ChromaDBConfig {
  const cfg = (raw ?? {}) as Record<string, unknown>;
  return {
    chromaUrl: (cfg.chromaUrl as string) || "http://localhost:8100",
    collectionId: (cfg.collectionId as string) || "",
    collectionName: (cfg.collectionName as string) || "longterm_memory",
    ollamaUrl: (cfg.ollamaUrl as string) || "http://localhost:11434",
    embeddingModel: (cfg.embeddingModel as string) || "nomic-embed-text",
    autoRecall: cfg.autoRecall !== false,
    autoRecallResults: (cfg.autoRecallResults as number) || 3,
    minScore: (cfg.minScore as number) || 0.5,
  };
}

// ============================================================================
// Ollama Embeddings
// ============================================================================

async function getEmbedding(
  ollamaUrl: string,
  model: string,
  text: string,
): Promise<number[]> {
  const resp = await fetch(`${ollamaUrl}/api/embeddings`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ model, prompt: text }),
  });

  if (!resp.ok) {
    throw new Error(`Ollama embedding failed: ${resp.status} ${resp.statusText}`);
  }

  const data = (await resp.json()) as { embedding: number[] };
  return data.embedding;
}

// ============================================================================
// ChromaDB Client
// ============================================================================

interface ChromaResult {
  source: string;
  text: string;
  distance: number;
  score: number;
  metadata: Record<string, string>;
}

const CHROMA_BASE = "/api/v2/tenants/default_tenant/databases/default_database/collections";

// Resolve collection ID by name (survives reindexing)
let _resolvedCollectionId: string | null = null;
let _consecutiveFailures = 0;

async function resolveCollectionId(
  chromaUrl: string,
  collectionId: string,
  collectionName: string,
): Promise<string> {
  // If we already resolved it this session, reuse
  if (_resolvedCollectionId) return _resolvedCollectionId;

  // If collectionId is set, verify it still exists
  if (collectionId) {
    try {
      const resp = await fetch(`${chromaUrl}${CHROMA_BASE}/${collectionId}`);
      if (resp.ok) {
        _resolvedCollectionId = collectionId;
        return collectionId;
      }
    } catch {
      // Fall through to name lookup
    }
  }

  // Look up by name
  const resp = await fetch(`${chromaUrl}${CHROMA_BASE}`);
  if (!resp.ok) throw new Error(`ChromaDB list collections failed: ${resp.status}`);

  const collections = (await resp.json()) as Array<{ id: string; name: string }>;
  const match = collections.find((c) => c.name === collectionName);

  if (!match) {
    throw new Error(`ChromaDB collection "${collectionName}" not found. Available: ${collections.map((c) => c.name).join(", ")}`);
  }

  _resolvedCollectionId = match.id;
  return match.id;
}

// Extract potential keywords (capitalized words, quoted phrases) for hybrid search
function extractKeywords(query: string): string[] {
  const keywords: string[] = [];

  // Capitalized words (likely proper nouns) — exclude common sentence starters
  const commonStarters = new Set(["what", "who", "where", "when", "how", "why", "the", "a", "an", "is", "are", "do", "does", "did", "can", "could", "would", "should", "my", "his", "her", "their", "search", "find", "tell", "remember", "about", "from"]);
  const words = query.split(/\s+/);
  for (const word of words) {
    const clean = word.replace(/[^a-zA-Z]/g, "");
    if (clean.length >= 3 && clean[0] === clean[0].toUpperCase() && clean[0] !== clean[0].toLowerCase()) {
      if (!commonStarters.has(clean.toLowerCase())) {
        keywords.push(clean);
      }
    }
  }

  // Quoted phrases
  const quoted = query.match(/"([^"]+)"/g);
  if (quoted) {
    for (const q of quoted) {
      keywords.push(q.replace(/"/g, ""));
    }
  }

  return [...new Set(keywords)];
}

async function queryChromaDBRaw(
  chromaUrl: string,
  collectionId: string,
  embedding: number[],
  nResults: number,
  whereDocument?: Record<string, string>,
): Promise<ChromaResult[]> {
  const url = `${chromaUrl}${CHROMA_BASE}/${collectionId}/query`;

  const body: Record<string, unknown> = {
    query_embeddings: [embedding],
    n_results: nResults,
    include: ["documents", "metadatas", "distances"],
  };
  if (whereDocument) {
    body.where_document = whereDocument;
  }

  const resp = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  if (!resp.ok) {
    throw new Error(`ChromaDB query failed: ${resp.status} ${resp.statusText}`);
  }

  const data = (await resp.json()) as {
    ids: string[][];
    documents: string[][];
    metadatas: Record<string, string>[][];
    distances: number[][];
  };

  if (!data.ids?.[0]?.length) return [];

  return data.ids[0].map((id, i) => ({
    source: data.metadatas[0][i]?.source || "unknown",
    text: data.documents[0][i] || "",
    distance: data.distances[0][i],
    score: 1 - data.distances[0][i],
    metadata: data.metadatas[0][i] || {},
  }));
}

async function queryChromaDB(
  chromaUrl: string,
  collectionId: string,
  embedding: number[],
  nResults: number,
): Promise<ChromaResult[]> {
  // Always do the vector search
  const vectorResults = await queryChromaDBRaw(chromaUrl, collectionId, embedding, nResults);

  // Extract keywords for hybrid boost
  // We don't have the original query here, so hybrid is handled at the caller level
  return vectorResults;
}

// Hybrid search: vector + keyword queries merged and deduplicated
async function queryChromaDBHybrid(
  chromaUrl: string,
  collectionId: string,
  embedding: number[],
  nResults: number,
  query: string,
): Promise<ChromaResult[]> {
  const keywords = extractKeywords(query);

  // Always do vector search
  const vectorResults = await queryChromaDBRaw(chromaUrl, collectionId, embedding, nResults);

  if (keywords.length === 0) {
    return vectorResults;
  }

  // Do keyword-filtered searches for each keyword
  const keywordResults: ChromaResult[] = [];
  for (const kw of keywords.slice(0, 3)) { // Limit to 3 keywords
    try {
      const kwResults = await queryChromaDBRaw(
        chromaUrl, collectionId, embedding, nResults,
        { "$contains": kw },
      );
      keywordResults.push(...kwResults);
    } catch {
      // Keyword filter failed, skip
    }
  }

  // Merge and deduplicate — keyword matches get a score boost
  const seen = new Map<string, ChromaResult>();

  for (const r of vectorResults) {
    const key = `${r.source}:${r.text.slice(0, 50)}`;
    seen.set(key, r);
  }

  for (const r of keywordResults) {
    const key = `${r.source}:${r.text.slice(0, 50)}`;
    if (seen.has(key)) {
      // Boost score for results found by both vector AND keyword
      const existing = seen.get(key)!;
      existing.score = Math.min(1, existing.score + 0.1);
    } else {
      // Keyword-only results get a small boost for exact match relevance
      r.score = Math.min(1, r.score + 0.05);
      seen.set(key, r);
    }
  }

  // Sort by score descending and return top N
  return [...seen.values()]
    .sort((a, b) => b.score - a.score)
    .slice(0, nResults);
}

// ============================================================================
// Plugin
// ============================================================================

export default function register(api: OpenClawPluginApi) {
  const cfg = parseConfig(api.pluginConfig);

  if (!cfg.collectionId && !cfg.collectionName) {
    api.logger.warn("chromadb-memory: No collectionId or collectionName configured, plugin disabled");
    return;
  }

  api.logger.info(
    `chromadb-memory: registered (chroma: ${cfg.chromaUrl}, collection: ${cfg.collectionId || cfg.collectionName}, ollama: ${cfg.ollamaUrl}, model: ${cfg.embeddingModel})`,
  );

  // Helper to get resolved collection ID
  async function getCollectionId(): Promise<string> {
    return resolveCollectionId(cfg.chromaUrl, cfg.collectionId, cfg.collectionName);
  }

  // ========================================================================
  // Tool: chromadb_search
  // ========================================================================

  api.registerTool({
    name: "chromadb_search",
    description:
      "Search the ChromaDB long-term memory archive. Contains indexed memory files, session transcripts, and homelab documentation. Use when you need deep historical context or can't find something in memory_search.",
    parameters: {
      type: "object",
      properties: {
        query: { type: "string", description: "Semantic search query" },
        limit: { type: "number", description: "Max results (default: 5)" },
      },
      required: ["query"],
    },
    async execute(_toolCallId, params) {
      const { query, limit = 5 } = params as {
        query: string;
        limit?: number;
      };

      try {
        const collectionId = await getCollectionId();
        const embedding = await getEmbedding(
          cfg.ollamaUrl,
          cfg.embeddingModel,
          query,
        );
        const results = await queryChromaDBHybrid(
          cfg.chromaUrl,
          collectionId,
          embedding,
          limit,
          query,
        );

        if (results.length === 0) {
          return {
            content: [
              { type: "text", text: "No relevant results found in ChromaDB." },
            ],
          };
        }

        const filtered = results.filter((r) => r.score >= cfg.minScore);

        if (filtered.length === 0) {
          return {
            content: [
              {
                type: "text",
                text: `Found ${results.length} results but none above similarity threshold (${cfg.minScore}). Best match: ${results[0].score.toFixed(3)} from ${results[0].source}`,
              },
            ],
          };
        }

        const text = filtered
          .map(
            (r, i) =>
              `### Result ${i + 1} — ${r.source} (${(r.score * 100).toFixed(0)}% match)\n${r.text.slice(0, 500)}${r.text.length > 500 ? "..." : ""}`,
          )
          .join("\n\n");

        return {
          content: [
            {
              type: "text",
              text: `Found ${filtered.length} results from ChromaDB:\n\n${text}`,
            },
          ],
        };
      } catch (err) {
        _resolvedCollectionId = null; // Force re-resolve on next attempt
        return {
          content: [
            {
              type: "text",
              text: `ChromaDB search error: ${String(err)}\nHint: Collection ID may be stale. Will auto-resolve on next query.`,
            },
          ],
          isError: true,
        };
      }
    },
  });

  // ========================================================================
  // Auto-recall: inject relevant memories before each agent turn
  // ========================================================================

  if (cfg.autoRecall) {
    api.on("before_agent_start", async (event: { prompt?: string }) => {
      if (!event.prompt || event.prompt.length < 10) return;

      try {
        const collectionId = await getCollectionId();
        const embedding = await getEmbedding(
          cfg.ollamaUrl,
          cfg.embeddingModel,
          event.prompt,
        );
        const results = await queryChromaDBHybrid(
          cfg.chromaUrl,
          collectionId,
          embedding,
          cfg.autoRecallResults,
          event.prompt,
        );

        // Filter by minimum similarity
        const relevant = results.filter((r) => r.score >= cfg.minScore);
        if (relevant.length === 0) return;

        const memoryContext = relevant
          .map(
            (r) =>
              `- [${r.source}] ${r.text.slice(0, 300)}${r.text.length > 300 ? "..." : ""}`,
          )
          .join("\n");

        _consecutiveFailures = 0; // Reset on success
        api.logger.info(
          `chromadb-memory: auto-recall injecting ${relevant.length} memories (best: ${relevant[0].score.toFixed(3)} from ${relevant[0].source})`,
        );

        return {
          prependContext: `<chromadb-memories>\nRelevant context from long-term memory (ChromaDB):\n${memoryContext}\n</chromadb-memories>`,
        };
      } catch (err) {
        _consecutiveFailures++;
        _resolvedCollectionId = null; // Force re-resolve on next attempt
        const errMsg = String(err);
        api.logger.warn(`chromadb-memory: auto-recall failed (${_consecutiveFailures}x): ${errMsg}`);

        // Surface the failure to the agent so it's not silently blind
        const severity = _consecutiveFailures >= 3 ? "⚠️ PERSISTENT" : "⚠️";
        return {
          prependContext: `<chromadb-memory-error>\n${severity} ChromaDB long-term memory unavailable: ${errMsg}\n${_consecutiveFailures >= 3 ? "This has failed " + _consecutiveFailures + " times in a row. Collection may need reindexing or ChromaDB may be down.\n" : ""}Falling back to memory_search (local embeddings) only.\n</chromadb-memory-error>`,
        };
      }
    });
  }

  // ========================================================================
  // Service
  // ========================================================================

  api.registerService({
    id: "chromadb-memory",
    start: () => {
      api.logger.info(
        `chromadb-memory: service started (auto-recall: ${cfg.autoRecall}, collection: ${cfg.collectionId || cfg.collectionName})`,
      );
    },
    stop: () => {
      api.logger.info("chromadb-memory: stopped");
    },
  });
}
```

### scripts/openclaw.plugin.json

```json
{
  "id": "chromadb-memory",
  "name": "ChromaDB Memory",
  "description": "ChromaDB long-term memory with Ollama embeddings. Auto-recall injects relevant context before each turn. Manual search tool also available.",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "chromaUrl": {
        "type": "string",
        "default": "http://localhost:8100"
      },
      "collectionId": {
        "type": "string",
        "description": "Collection UUID (optional if collectionName is set)"
      },
      "collectionName": {
        "type": "string",
        "default": "longterm_memory",
        "description": "Collection name — auto-resolves to UUID (survives reindexing)"
      },
      "ollamaUrl": {
        "type": "string",
        "default": "http://localhost:11434"
      },
      "embeddingModel": {
        "type": "string",
        "default": "nomic-embed-text"
      },
      "autoRecall": {
        "type": "boolean",
        "default": true
      },
      "autoRecallResults": {
        "type": "number",
        "default": 3
      },
      "minScore": {
        "type": "number",
        "default": 0.5
      }
    },
    "required": []
  },
  "uiHints": {
    "chromaUrl": {
      "label": "ChromaDB URL",
      "placeholder": "http://localhost:8100"
    },
    "collectionId": {
      "label": "Collection ID (optional)",
      "placeholder": "5a87acc5-...",
      "help": "Leave empty to auto-resolve from collection name"
    },
    "collectionName": {
      "label": "Collection Name",
      "placeholder": "longterm_memory",
      "help": "Preferred — survives reindexing. Defaults to 'longterm_memory'"
    },
    "ollamaUrl": {
      "label": "Ollama URL",
      "placeholder": "http://localhost:11434"
    },
    "embeddingModel": {
      "label": "Embedding Model",
      "placeholder": "nomic-embed-text"
    },
    "autoRecall": {
      "label": "Auto-Recall",
      "help": "Automatically inject relevant ChromaDB memories into context"
    }
  }
}
```

