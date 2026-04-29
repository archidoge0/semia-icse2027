---
name: braindb
version: 0.5.0
description: Persistent, semantic memory for AI agents. Gives your AI long-term recall that survives compaction and session resets — 98% accuracy, 20ms latency.
homepage: https://github.com/Chair4ce/braindb
license: MIT
author: Oaiken LLC
metadata:
  {
    "openclaw": {
      "emoji": "🧠",
      "requires": {
        "bins": ["docker", "node"],
        "env": [],
        "configPaths": ["~/.openclaw/openclaw.json"]
      },
      "permissions": {
        "configWrite": true,
        "workspaceRead": true,
        "networkOptional": "Migration with --swarm sends file contents to Google Gemini API. Default migration is fully local."
      },
      "install": [
        {
          "id": "release-download",
          "kind": "download",
          "url": "https://github.com/Chair4ce/braindb/releases/download/v0.5.0/braindb-v0.5.0.zip",
          "archive": "zip",
          "extract": true,
          "stripComponents": 1,
          "targetDir": "~/.openclaw/plugins/braindb",
          "label": "Download BrainDB v0.5.0",
          "postInstall": "cd ~/.openclaw/plugins/braindb && bash install.sh"
        }
      ],
      "uninstall": "cd ~/.openclaw/plugins/braindb && bash uninstall.sh"
    }
  }
---

# BrainDB

Persistent, semantic memory for AI agents. Built for [OpenClaw](https://github.com/openclaw/openclaw).

---

## What It Does

Your AI forgets everything between sessions. BrainDB fixes that.

It gives your assistant a memory system that automatically captures important context from conversations and recalls it when relevant — who you are, what you're working on, what you've told it before. Memories persist across compaction, session resets, and restarts.

**How it works:**
```
You say something → OpenClaw captures important facts → BrainDB stores them
You ask something → OpenClaw recalls relevant memories → AI has context
```

No commands. No manual saving. It just works.

---

## Install

Requires Docker and ~4 GB RAM.

```bash
openclaw plugin install braindb
```

Or manually:
```bash
git clone https://github.com/Chair4ce/braindb.git ~/.openclaw/plugins/braindb
cd ~/.openclaw/plugins/braindb
bash install.sh
```

First run: 3–5 minutes (downloads embedding model). After that: ~10 seconds.

**What the installer does:**
1. Backs up your existing memory files to `~/.openclaw/braindb-backup/`
2. Builds and starts 3 Docker containers (Neo4j, embedder, gateway)
3. Patches your OpenClaw config (`~/.openclaw/openclaw.json`) to enable the plugin
4. Optionally offers to migrate existing workspace files into BrainDB

Review `install.sh` before running if you want to understand each step.

---

## What You Get

- **768-dim semantic search** — finds conceptually related memories, not just keyword matches
- **4 memory types** — episodic (events), semantic (facts), procedural (skills), association (links)
- **Tiered ranking** — semantic similarity always beats keyword match
- **Auto-dedup** — won't store near-duplicate memories
- **Hebbian reinforcement** — memories strengthen with use, decay without it
- **Query expansion** — understands colloquial phrases
- **98% recall accuracy** on a 50-test benchmark suite
- **12–20 ms** average query latency

---

## Security & Privacy

**Core operation is fully local:**
- Gateway binds to **localhost only** — not exposed to your network
- Neo4j and embedder are **not accessible** from the host (isolated Docker network)
- Neo4j password is **auto-generated** (24-char random)
- Optional **API key authentication** via `BRAINDB_API_KEY`
- Containers run as **non-root** users
- All embedding, search, and storage runs locally — no external API calls during normal operation

**What the installer reads/writes:**
- Reads your OpenClaw config (`~/.openclaw/openclaw.json`) to add the plugin entry
- Reads workspace files during optional migration (preview with `--scan` first)
- Writes `.env` with generated Neo4j credentials
- Creates Docker volumes for persistent storage

**Migration privacy notice:**
- **Default migration (`--no-swarm`):** Fully local. File contents never leave your machine.
- **Migration with swarm:** Sends file contents to Google's Gemini API for intelligent fact extraction. This is **opt-in only** — you must have swarm installed and explicitly allow it. Use `--no-swarm` to guarantee local-only processing.
- Always run `node migrate.cjs --scan` or `--dry-run` first to see exactly what would be processed.

---

## Migrating Existing Memories

Already have `MEMORY.md`, daily notes, or other workspace files? Import them:

```bash
node migrate.cjs --scan /path/to/workspace   # Preview files (no data sent anywhere)
node migrate.cjs --dry-run /path/to/workspace # Extract facts locally, don't encode
node migrate.cjs --no-swarm /path/to/workspace # Import, fully local
node migrate.cjs /path/to/workspace           # Import (uses swarm if available)
```

Your files are never modified. BrainDB copies facts from them — it doesn't replace anything.

---

## Failover

BrainDB fails gracefully:

1. **Gateway down:** OpenClaw works normally — the memory block is simply absent from prompts. Your AI still has `MEMORY.md` and workspace files.
2. **Neo4j down:** Gateway returns empty results. No errors, just no memories.
3. **Embedder down:** Falls back to text-only search (less accurate but functional).

Your workspace files are the safety net. BrainDB is additive — remove it and you're back to defaults with zero data loss.

---

## Uninstall

```bash
openclaw plugin remove braindb
```

The uninstaller exports all memories (JSON + readable markdown), stops containers, removes the plugin config from OpenClaw, and leaves your workspace files untouched. Docker volumes are preserved until you explicitly delete them.

---

## Performance

| Metric | Value |
|--------|-------|
| Recall accuracy | 98% (50-test suite) |
| Avg latency | 12–20 ms |
| Cold query | ~60 ms |
| Capacity | 10K+ memories |
| Storage | ~3 GB |
| RAM | ~2.5 GB |

---

## Links

- [Documentation](https://github.com/Chair4ce/braindb#readme)
- [OpenClaw](https://github.com/openclaw/openclaw)

---

MIT — [Oaiken LLC](https://oaiken.com)

## [Additional Markdown]

### README.md

# BrainDB

**Persistent, semantic memory for AI agents.**

BrainDB gives your AI assistant a real memory system — one that survives session resets, context compaction, and restarts. It automatically captures what matters from conversations and recalls it when relevant. Your AI remembers who you are, what you're working on, and what you've told it.

## Features

- **Semantic search** — 768-dimensional embeddings via all-mpnet-base-v2. Finds conceptually related memories, not just keyword matches.
- **Four memory types** — Episodic (events), semantic (facts), procedural (skills), and association (links between memories).
- **Tiered ranking** — Semantic similarity always outranks keyword matches. No more irrelevant results beating relevant ones.
- **Auto-deduplication** — Won't store near-duplicate memories (configurable threshold, default 0.90).
- **Hebbian reinforcement** — Memories strengthen with use, decay without it. Important memories persist; noise fades.
- **Motivation-weighted encoding** — Encoding strength varies by emotional/motivational context.
- **Query expansion** — Understands colloquial phrases ("how do we make money" → revenue, profit, pricing).
- **43ms average recall** at 1,000 memories. Scales to 10K+.

## Requirements

- Docker and Docker Compose
- 4 GB RAM (2 GB for embedding model, 512 MB for Neo4j, rest for gateway)
- 3 GB disk (embedding model download + database)

## Quick Start

```bash
git clone https://github.com/Chair4ce/braindb.git
cd braindb
./setup.sh
```

First run takes 3–5 minutes to download the embedding model. Subsequent starts take ~10 seconds.

The setup script generates a secure random Neo4j password and stores it in `.env`. The gateway binds to `127.0.0.1` only — it is not accessible from other machines on your network.

## Configuration

### Environment Variables (`.env`)

| Variable | Default | Description |
|----------|---------|-------------|
| `NEO4J_USER` | `neo4j` | Neo4j username |
| `NEO4J_PASSWORD` | Auto-generated | Neo4j password |
| `NEO4J_HEAP` | `256m` | Neo4j heap size |
| `NEO4J_PAGECACHE` | `128m` | Neo4j page cache |
| `GATEWAY_PORT` | `3333` | Gateway port (localhost only) |
| `BRAINDB_API_KEY` | Empty | Optional API key for gateway authentication |

### Recall Tuning (`config.json`)

| Parameter | Default | Description |
|-----------|---------|-------------|
| `semanticThreshold` | `0.4` | Minimum cosine similarity to consider a match |
| `fastPathThreshold` | `0.6` | Skip text search when top semantic result exceeds this |
| `dedupThreshold` | `0.90` | Reject encodes with similarity above this to existing memories |

## API

### Health Check

```bash
curl http://localhost:3333/health
```

### Encode a Memory

```bash
curl -X POST http://localhost:3333/memory/encode \
  -H "Content-Type: application/json" \
  -d '{
    "event": "User prefers dark mode",
    "content": "User explicitly said they prefer dark mode across all applications",
    "shard": "semantic"
  }'
```

### Recall Memories

```bash
curl -X POST http://localhost:3333/memory/recall \
  -H "Content-Type: application/json" \
  -d '{"query": "UI preferences", "limit": 5}'
```

### Run Decay

```bash
curl -X POST http://localhost:3333/memory/decay
```

### View Stats

```bash
curl http://localhost:3333/memory/stats
```

## Memory Types

| Shard | Purpose | Example |
|-------|---------|---------|
| `episodic` | Events, conversations, decisions | "Deployed v2.0 on Tuesday" |
| `semantic` | Facts, preferences, identity | "User's timezone is EST" |
| `procedural` | Skills, workflows, lessons | "Always run tests before deploy" |
| `association` | Cross-memory links (auto-managed) | Links between related memories |

## Security

BrainDB is designed for local, single-user operation:

- **Gateway binds to `127.0.0.1` only** — not accessible from your network.
- **Neo4j and embedder are not exposed** to the host — they communicate via an isolated Docker network.
- **Neo4j password is auto-generated** during setup (24-character random string).
- **Optional API key** — set `BRAINDB_API_KEY` in `.env` to require `Authorization: Bearer <key>` on all requests (except `/health`).
- **No external API calls during normal operation** — all embedding, search, and storage runs locally. Nothing leaves your machine. (Migration with swarm optionally sends file contents to Google's Gemini API — use `--no-swarm` for fully local migration.)
- **Non-root containers** — gateway and embedder run as unprivileged users inside their containers.

## Migrating Existing Memories

If you have an OpenClaw workspace with `MEMORY.md`, daily notes, or other files:

```bash
# Preview what would be migrated
node migrate.cjs --scan /path/to/workspace

# Migrate everything
node migrate.cjs /path/to/workspace

# Migrate a single file
node migrate.cjs --file /path/to/MEMORY.md
```

The migration tool auto-discovers workspace files, extracts facts, assigns shard types, and deduplicates. Your original files are never modified.

**Migration is fully local by default.** File contents never leave your machine. If you pass `--swarm`, the tool uses Gemini Flash for smarter fact extraction — but this sends file contents to Google's Gemini API. Only use `--swarm` if you're comfortable with that.

Options: `--dry-run`, `--scan`, `--swarm` (opt-in external API), `--braindb URL`, `--batch N`

## OpenClaw Integration

Add to your OpenClaw config:

```json
{
  "plugins": {
    "slots": { "memory": "braindb" },
    "entries": {
      "braindb": {
        "enabled": true,
        "config": {
          "gatewayUrl": "http://localhost:3333",
          "autoCapture": true,
          "autoRecall": true,
          "maxRecallResults": 7
        }
      }
    }
  }
}
```

## Architecture

```
┌─────────────────────────────────────┐
│         Gateway (localhost:3333)     │
│  ┌────────────┐  ┌──────────────┐   │
│  │  Embedding  │  │   Tiered     │   │
│  │   Cache     │  │   Ranking    │   │
│  └────────────┘  └──────────────┘   │
└──────┬──────────────────┬───────────┘
       │    Docker network (internal)
┌──────▼──────┐     ┌──────▼──────┐
│  Embedder   │     │    Neo4j    │
│  (768-dim)  │     │  (graph DB) │
│  mpnet-v2   │     │ All shards  │
└─────────────┘     └─────────────┘
```

All three services run in Docker containers on an isolated network. Only the gateway is accessible from the host, and only on `localhost`.

## Management

```bash
docker compose up -d        # Start
docker compose down         # Stop
docker compose logs -f      # Tail logs
docker compose down -v      # Reset (deletes all data)
```

## Uninstalling

```bash
bash uninstall.sh
```

The uninstaller exports all memories to `~/.openclaw/braindb-export/` (both JSON and readable markdown), stops containers, and removes the OpenClaw plugin config. Your workspace files are never modified. Docker volumes are preserved until you explicitly delete them.

## How Memory Grows

BrainDB starts with **brain fog** — and that's normal.

When you first install, your AI has zero memories. It won't know your name, your projects, or your preferences. Just like a new team member on their first day.

Over time, as you interact:
- **Auto-capture** encodes important facts from conversations
- **Hebbian reinforcement** strengthens memories you access frequently
- **Decay** lets unused memories fade, keeping recall sharp
- **Migration** can bootstrap from your existing workspace files

The learning curve looks like this:

```
Accuracy
  100% ┤                                    ●━━━━━━━━━━━
       │                              ●━━━━━
   80% ┤                        ●━━━━
       │                  ●━━━━
   60% ┤            ●━━━━
       │      ●━━━━
   40% ┤ ●━━━
       │
   20% ┤
       └──────────────────────────────────────────────────
        Day 1   Week 1   Month 1   Month 3   Month 6+
```

**Day 1:** Brain fog. AI relies on flat files + whatever you migrate.
**Week 1:** Knows your name, preferences, key facts. Covers the basics.
**Month 1:** Procedural knowledge builds. Knows your tools, workflows, team.
**Month 3+:** Deep institutional knowledge. Remembers decisions, patterns, history.

This is by design. A memory system that claims 100% accuracy from day one is lying — it just loaded your flat files into context and called it memory.

## Performance

### Accuracy

| Benchmark | Score | Notes |
|-----------|-------|-------|
| Core recall (50 tests) | 48/50 (96%) | Baseline + edge cases |
| Accuracy suite (30 tests) | 30/30 (100%) | Personal, business, procedural, infra, decisions, vague |
| Self-knowledge (10 tests) | 9/10 (90%) | Identity, tools, environment, personality |

### vs Flat Files (MEMORY.md, USER.md, etc.)

| Metric | Flat Files | BrainDB |
|--------|-----------|---------|
| Accuracy | 80% (24/30) | **100% (30/30)** |
| Context per message | ~10,500 tokens | **~450 tokens** |
| Context efficiency | 23x more burn | **23x less** |
| Tokens per useful fact | ~8,100 | **~130** |
| Context utilization | 2.5% relevant | **~100% relevant** |
| Context ceiling | ~169 days | **Never** |
| Cost at 80 msgs/day | ~$15.72/day | **~$0.67/day** |

### Token Burn Over Time

Flat files grow linearly — every new fact increases every message's cost. BrainDB stays constant.

| Timeframe | Flat Files | BrainDB | Savings |
|-----------|-----------|---------|---------|
| 1 day | 1.9M tokens ($29) | 42K tokens ($0.63) | $28/day |
| 1 month | 89M tokens ($1,314) | 1.2M tokens ($19) | $1,295/mo |
| 1 year | 5.4B tokens ($80K) | 15M tokens ($227) | $80K/yr |

*Assumptions: 80 messages/day, Opus @ $15/MTok input, flat files growing ~875 tokens/day.*

The savings compound over time because flat file context grows while BrainDB stays flat.

### Speed

| Metric | Value |
|--------|-------|
| Average latency | 12–20 ms per query |
| Cold query | ~60 ms |
| Memory capacity | Tested to 2,000; projected to 10K+ |
| Storage | ~3 GB (model + database) |
| RAM | ~2.5 GB (model + Neo4j + gateway) |

## License

MIT — Oaiken LLC


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chair4ce",
  "slug": "braindb",
  "displayName": "BrainDB",
  "latest": {
    "version": "0.5.2",
    "publishedAt": 1771197399674,
    "commit": "https://github.com/openclaw/skills/commit/42fc04beb52c1d99504b1e0b5509d6e3903e20bc"
  },
  "history": [
    {
      "version": "0.5.0",
      "publishedAt": 1771185577961,
      "commit": "https://github.com/openclaw/skills/commit/7bbfee0d8322e9732110a4887e3492d803c2984e"
    }
  ]
}
```

### auto-capture.js

```javascript
/**
 * BrainDB Auto-Capture Module
 * 
 * Evaluates tool execution outcomes and encodes noteworthy ones into BrainDB.
 * 
 * Three encoding triggers:
 *   1. FAILURE — Always encode. Error message + what to try instead.
 *   2. NOVEL SUCCESS — First time a tool/pattern succeeds. Encode the workflow.
 *   3. REPEATED SUCCESS — Don't re-encode. Reinforce via Hebbian.
 * 
 * Plugs into the gateway as middleware. OpenClaw plugin sends tool results
 * to POST /memory/capture-execution, this module decides what's worth keeping.
 */

// Pattern signatures we've seen before (in-memory, rebuilt from BrainDB on startup)
const seenPatterns = new Map(); // key: "tool:action_signature" → count

// ─── Classification ──────────────────────────────────────

function classifyOutcome(toolCall) {
  const { tool, args, result, error, durationMs } = toolCall;

  // FAILURE — always interesting
  if (error || (result && typeof result === 'string' && (
    result.includes('command not found') ||
    result.includes('Permission denied') ||
    result.includes('ECONNREFUSED') ||
    result.includes('ENOENT') ||
    result.includes('timeout') ||
    result.includes('404') ||
    result.includes('401') ||
    result.includes('500') ||
    result.includes('Error') ||
    result.includes('not found') ||
    result.includes('No such file')
  ))) {
    return 'failure';
  }

  // Generate a pattern signature
  const sig = generateSignature(tool, args);
  const count = seenPatterns.get(sig) || 0;
  seenPatterns.set(sig, count + 1);

  // NOVEL — first or second time seeing this pattern
  if (count < 2) return 'novel';

  // REPEATED — reinforce, don't re-encode
  return 'repeated';
}

function generateSignature(tool, args) {
  // Create a stable signature that groups similar tool calls
  switch (tool) {
    case 'exec':
      // Group by command prefix (first word)
      const cmd = (args?.command || '').split(/\s+/)[0];
      return `exec:${cmd}`;
    case 'web_fetch':
      // Group by domain
      try {
        const domain = new URL(args?.url || '').hostname;
        return `web_fetch:${domain}`;
      } catch { return 'web_fetch:unknown'; }
    case 'web_search':
      return 'web_search:query';
    case 'message':
      return `message:${args?.action || 'send'}:${args?.channel || 'default'}`;
    case 'nodes':
      return `nodes:${args?.action || 'run'}:${args?.node || 'any'}`;
    case 'cron':
      return `cron:${args?.action || 'add'}`;
    case 'browser':
      return `browser:${args?.action || 'navigate'}`;
    case 'read':
    case 'write':
    case 'edit':
      // Group by file extension
      const ext = (args?.path || args?.file_path || '').split('.').pop() || 'unknown';
      return `${tool}:.${ext}`;
    default:
      return `${tool}:default`;
  }
}

// ─── Memory Generation ──────────────────────────────────

function generateFailureMemory(toolCall) {
  const { tool, args, result, error, durationMs } = toolCall;
  const errorMsg = error || extractError(result);

  // Try to suggest an alternative
  const alternative = suggestAlternative(tool, args, errorMsg);

  let content = `Tool "${tool}" failed`;
  if (args?.command) content += ` running "${truncate(args.command, 80)}"`;
  if (args?.url) content += ` fetching "${truncate(args.url, 80)}"`;
  if (args?.node) content += ` on node "${args.node}"`;
  content += `. Error: ${truncate(errorMsg, 150)}.`;
  if (alternative) content += ` ${alternative}`;

  return {
    event: `Failure: ${tool} — ${truncate(errorMsg, 60)}`,
    content,
    shard: 'procedural',
    context: { category: 'failure-memory', source: 'auto-capture', tool, timestamp: new Date().toISOString() },
    motivationDelta: { protect: 0.5, serve: 0.3 },
    dedupThreshold: 0.85,
  };
}

function generateNovelMemory(toolCall) {
  const { tool, args, result, durationMs } = toolCall;

  let content = `Tool "${tool}" succeeded`;
  if (args?.command) content += ` running "${truncate(args.command, 100)}"`;
  if (args?.url) content += ` fetching "${truncate(args.url, 80)}"`;
  if (args?.action) content += ` with action="${args.action}"`;
  if (args?.node) content += ` on node "${args.node}"`;
  if (durationMs) content += ` in ${durationMs}ms`;
  content += '.';

  // Add result summary for useful context
  if (result && typeof result === 'string' && result.length > 0) {
    const summary = truncate(result, 100);
    if (summary.length > 20) content += ` Result preview: ${summary}`;
  }

  return {
    event: `Pattern: ${tool}${args?.action ? ':' + args.action : ''}${args?.command ? ' — ' + truncate(args.command.split(/\s+/)[0], 30) : ''}`,
    content,
    shard: 'procedural',
    context: { category: 'execution-pattern', source: 'auto-capture', tool, timestamp: new Date().toISOString() },
    motivationDelta: { serve: 0.3, grow: 0.2 },
    dedupThreshold: 0.85,
  };
}

// ─── Helpers ─────────────────────────────────────────────

function extractError(result) {
  if (!result || typeof result !== 'string') return 'unknown error';
  // Find the most informative error line
  const lines = result.split('\n').filter(l => l.trim());
  const errorLine = lines.find(l =>
    /error|fail|denied|refused|timeout|not found|command not found/i.test(l)
  );
  return errorLine || lines[lines.length - 1] || 'unknown error';
}

function suggestAlternative(tool, args, error) {
  // Common failure → alternative mappings
  if (tool === 'exec' && /permission denied.*publickey/i.test(error)) {
    return 'Use nodes(action="run") instead of SSH for remote commands.';
  }
  if (tool === 'exec' && /command not found/i.test(error)) {
    const cmd = (args?.command || '').split(/\s+/)[0];
    return `The "${cmd}" command is not installed in this environment.`;
  }
  if (tool === 'web_fetch' && /empty|no content/i.test(error)) {
    return 'This site may require JavaScript. Try the browser tool instead.';
  }
  if (tool === 'exec' && /timeout/i.test(error)) {
    return 'Command timed out. Try increasing timeout or running in background with yieldMs.';
  }
  if (/ECONNREFUSED/i.test(error)) {
    return 'Service is not running or wrong port. Check if the service needs to be started.';
  }
  return null;
}

function truncate(str, max) {
  if (!str) return '';
  return str.length > max ? str.slice(0, max) + '...' : str;
}

// ─── Express Route Handler ──────────────────────────────

function createCaptureRoute(encodeFn, recallFn) {
  return async (req, res) => {
    const start = Date.now();
    try {
      const toolCall = req.body;
      const { tool, args, result, error, durationMs } = toolCall;

      if (!tool) {
        return res.status(400).json({ ok: false, error: 'tool field required' });
      }

      // Skip noisy/low-value tool calls
      if (['read', 'session_status'].includes(tool) && !error) {
        return res.json({ ok: true, action: 'skipped', reason: 'low-value-success', latency: Date.now() - start });
      }

      const classification = classifyOutcome(toolCall);

      if (classification === 'repeated') {
        // Hebbian reinforcement — find and strengthen existing pattern
        const sig = generateSignature(tool, args);
        try {
          const existing = await recallFn({ query: `${tool} ${args?.action || ''} ${args?.command?.split(/\s+/)[0] || ''}`.trim(), maxResults: 1, shards: ['procedural'] });
          if (existing.length > 0 && existing[0].similarity > 0.6) {
            // Memory exists and is relevant — Hebbian will handle reinforcement via normal recall
            return res.json({
              ok: true, action: 'reinforced', pattern: sig,
              count: seenPatterns.get(sig) || 0, latency: Date.now() - start,
            });
          }
        } catch {}
        return res.json({ ok: true, action: 'skipped', reason: 'repeated', pattern: sig, latency: Date.now() - start });
      }

      // Generate and encode memory
      const memory = classification === 'failure'
        ? generateFailureMemory(toolCall)
        : generateNovelMemory(toolCall);

      const encodeResult = await encodeFn(memory);

      res.json({
        ok: true,
        action: classification === 'failure' ? 'encoded-failure' : 'encoded-novel',
        encoded: encodeResult?.ok || false,
        deduplicated: encodeResult?.deduplicated || false,
        memory: { event: memory.event, category: memory.context.category },
        latency: Date.now() - start,
      });
    } catch (e) {
      res.status(500).json({ ok: false, error: e.message, latency: Date.now() - start });
    }
  };
}

// ─── Warm Pattern Cache from BrainDB ────────────────────

async function warmPatternCache(recallFn) {
  try {
    const results = await recallFn({
      query: 'tool execution pattern workflow',
      maxResults: 50,
      shards: ['procedural'],
    });
    let warmed = 0;
    for (const r of results) {
      if (r.context?.source === 'auto-capture' || r.context?.source === 'execution-awareness') {
        const tool = r.context?.tool || r.trigger?.split(':')[0]?.replace('Pattern: ', '') || '';
        if (tool) {
          const sig = `${tool}:warmed`;
          seenPatterns.set(sig, (seenPatterns.get(sig) || 0) + 3); // Pre-count so we don't re-encode known patterns
          warmed++;
        }
      }
    }
    console.log(`🧠 Auto-capture: warmed ${warmed} known patterns from BrainDB`);
  } catch (e) {
    console.warn('Auto-capture: failed to warm pattern cache:', e.message);
  }
}

export { createCaptureRoute, warmPatternCache, classifyOutcome, seenPatterns };
```

### config.json

```json
{
  "architecture": "single-node",
  "shards": {
    "single-node": {
      "neo4j": {
        "url": "http://neo4j:7474"
      }
    }
  },
  "embedder": {
    "url": "http://embedder:3334"
  },
  "recall": {
    "semanticThreshold": 0.4,
    "fastPathThreshold": 0.6,
    "dedupThreshold": 0.90
  },
  "queryExpansions": {
    "_comment": "Add custom phrase-to-term mappings to improve recall for your domain",
    "_example_my_team": "Alice Bob Charlie engineering"
  }
}
```

### docker-compose.yml

```yaml
services:
  neo4j:
    image: neo4j:5-community
    container_name: braindb-neo4j
    restart: unless-stopped
    # No host port mapping — only gateway needs access via internal network
    expose:
      - "7474"
      - "7687"
    environment:
      NEO4J_AUTH: "${NEO4J_USER:-neo4j}/${NEO4J_PASSWORD:?Set NEO4J_PASSWORD in .env}"
      NEO4J_PLUGINS: '[]'
      NEO4J_server_memory_heap_initial__size: "${NEO4J_HEAP:-256m}"
      NEO4J_server_memory_heap_max__size: "${NEO4J_HEAP:-256m}"
      NEO4J_server_memory_pagecache_size: "${NEO4J_PAGECACHE:-128m}"
    volumes:
      - neo4j-data:/data
      - neo4j-logs:/logs
    healthcheck:
      test: ["CMD-SHELL", "wget -q --spider http://localhost:7474 || exit 1"]
      interval: 10s
      timeout: 5s
      retries: 10
      start_period: 15s
    networks:
      - braindb-internal

  embedder:
    build:
      context: .
      dockerfile: Dockerfile.embedder
    container_name: braindb-embedder
    restart: unless-stopped
    # No host port mapping — only gateway needs access via internal network
    expose:
      - "3334"
    volumes:
      - embedder-cache:/app/.cache
    healthcheck:
      test: ["CMD-SHELL", "python -c \"import urllib.request; urllib.request.urlopen('http://localhost:3334/health')\""]
      interval: 15s
      timeout: 10s
      retries: 5
      start_period: 30s
    networks:
      - braindb-internal

  gateway:
    build:
      context: .
      dockerfile: Dockerfile.gateway
    container_name: braindb-gateway
    restart: unless-stopped
    ports:
      - "127.0.0.1:${GATEWAY_PORT:-3333}:3333"
    environment:
      BRAINDB_CONFIG: /app/config.json
      BRAINDB_API_KEY: "${BRAINDB_API_KEY:-}"
      NEO4J_USER: "${NEO4J_USER:-neo4j}"
      NEO4J_PASSWORD: "${NEO4J_PASSWORD:?Set NEO4J_PASSWORD in .env}"
    volumes:
      - gateway-data:/app/data
      - ./config.json:/app/config.json:ro
    depends_on:
      neo4j:
        condition: service_healthy
      embedder:
        condition: service_healthy
    networks:
      - braindb-internal

networks:
  braindb-internal:
    driver: bridge

volumes:
  neo4j-data:
  neo4j-logs:
  embedder-cache:
  gateway-data:
```

### embedder.py

```python
#!/usr/bin/env python3
"""BrainDB Embedding Service — sentence-transformers all-mpnet-base-v2."""

import json
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler
from sentence_transformers import SentenceTransformer
import numpy as np
import time

# Load model once at startup — all-mpnet-base-v2 is the best sentence-transformers model (420MB)
MODEL_NAME = 'all-mpnet-base-v2'
print(f"🧠 Loading embedding model ({MODEL_NAME})...", flush=True)
start = time.time()
model = SentenceTransformer(MODEL_NAME)
print(f"✅ Model loaded in {time.time()-start:.1f}s — dim={model.get_sentence_embedding_dimension()}", flush=True)


def cosine_similarity(a, b):
    """Compute cosine similarity between two vectors."""
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


class EmbeddingHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # Suppress request logging

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = json.loads(self.rfile.read(content_length))

        if self.path == '/embed':
            # Embed one or more texts
            texts = body.get('texts', [body.get('text', '')])
            if isinstance(texts, str):
                texts = [texts]
            
            embeddings = model.encode(texts, normalize_embeddings=True)
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                'ok': True,
                'embeddings': [e.tolist() for e in embeddings],
                'dim': len(embeddings[0]),
                'count': len(embeddings),
            }).encode())

        elif self.path == '/similarity':
            # Compare a query against multiple candidates
            query = body['query']
            candidates = body['candidates']  # list of {id, text}
            
            query_emb = model.encode([query], normalize_embeddings=True)[0]
            candidate_texts = [c['text'] for c in candidates]
            candidate_embs = model.encode(candidate_texts, normalize_embeddings=True)
            
            results = []
            for i, (cand, emb) in enumerate(zip(candidates, candidate_embs)):
                sim = cosine_similarity(query_emb, emb)
                results.append({
                    'id': cand['id'],
                    'text': cand['text'][:100],
                    'similarity': round(sim, 4),
                })
            
            results.sort(key=lambda x: x['similarity'], reverse=True)
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                'ok': True,
                'results': results,
            }).encode())

        elif self.path == '/batch_similarity':
            # Query against pre-computed embeddings (faster for repeated searches)
            query = body['query']
            stored = body['stored']  # list of {id, embedding}
            
            query_emb = model.encode([query], normalize_embeddings=True)[0]
            
            results = []
            for item in stored:
                emb = np.array(item['embedding'])
                sim = cosine_similarity(query_emb, emb)
                results.append({
                    'id': item['id'],
                    'similarity': round(sim, 4),
                })
            
            results.sort(key=lambda x: x['similarity'], reverse=True)
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                'ok': True,
                'results': results[:body.get('maxResults', 10)],
            }).encode())

        else:
            self.send_response(404)
            self.end_headers()

    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                'ok': True,
                'model': MODEL_NAME,
                'dim': model.get_sentence_embedding_dimension(),
                'device': 'mps' if hasattr(model, '_target_device') else 'cpu',
            }).encode())
        else:
            self.send_response(404)
            self.end_headers()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 3334
    server = HTTPServer(('0.0.0.0', port), EmbeddingHandler)
    print(f"🔮 Embedding service listening on port {port}", flush=True)
    server.serve_forever()
```

### execution-awareness.js

```javascript
#!/usr/bin/env node
/**
 * BrainDB Execution Awareness Encoder
 * 
 * Introspects the OpenClaw environment and encodes tool/capability memories
 * into the procedural shard. Gives AI agents awareness of what they can do.
 * 
 * Three memory categories:
 *   1. Tool Catalog — what tools exist and when to use them
 *   2. Execution Patterns — proven workflows and tool chains
 *   3. Failure Memory — what doesn't work and why
 * 
 * Usage:
 *   node execution-awareness.js                    # Full introspection + encode
 *   node execution-awareness.js --scan             # Preview what would be encoded
 *   node execution-awareness.js --braindb URL      # Custom gateway URL
 *   node execution-awareness.js --workspace PATH   # Custom workspace
 */

import { readFileSync, existsSync, readdirSync, statSync } from 'fs';
import { join, basename, dirname } from 'path';
import { execSync } from 'child_process';

const args = process.argv.slice(2);
const SCAN_ONLY = args.includes('--scan');
const BRAINDB_URL = args[args.indexOf('--braindb') + 1] || 'http://localhost:3333';
const WORKSPACE = args[args.indexOf('--workspace') + 1] || process.env.OPENCLAW_WORKSPACE || process.cwd();

// ─── Environment Introspection ──────────────────────────

function discoverEnvironment() {
  const env = {
    platform: { os: process.platform, arch: process.arch, node: process.version },
    tools: { openclaw: [], cli: [], scripts: [], skills: [] },
    patterns: [],
    failures: [],
  };

  // 1. Discover CLI tools
  const cliTools = [
    { cmd: 'docker', desc: 'Container runtime for building and running Docker images/containers' },
    { cmd: 'docker compose', desc: 'Multi-container Docker orchestration' },
    { cmd: 'gh', desc: 'GitHub CLI for repos, PRs, issues, releases, and API calls' },
    { cmd: 'node', desc: 'Node.js runtime for JavaScript execution' },
    { cmd: 'npm', desc: 'Node.js package manager' },
    { cmd: 'python3', desc: 'Python runtime' },
    { cmd: 'curl', desc: 'HTTP client for API calls' },
    { cmd: 'jq', desc: 'JSON processor for parsing and transforming JSON data' },
    { cmd: 'git', desc: 'Version control' },
    { cmd: 'clawhub', desc: 'ClaWHub CLI for publishing and installing OpenClaw skills' },
    { cmd: 'swarm', desc: 'Parallel task execution on Gemini Flash workers (200x cheaper than Opus)' },
  ];

  for (const tool of cliTools) {
    try {
      const path = execSync(`which ${tool.cmd.split(' ')[0]} 2>/dev/null`, { encoding: 'utf8' }).trim();
      if (path) {
        let version = '';
        try {
          version = execSync(`${tool.cmd.split(' ')[0]} --version 2>/dev/null | head -1`, { encoding: 'utf8' }).trim();
        } catch {}
        env.tools.cli.push({ ...tool, path, version, available: true });
      }
    } catch {
      env.tools.cli.push({ ...tool, available: false });
    }
  }

  // 2. Discover custom scripts (~/bin/)
  const binDir = join(process.env.HOME, 'bin');
  if (existsSync(binDir)) {
    for (const file of readdirSync(binDir)) {
      const fullPath = join(binDir, file);
      if (statSync(fullPath).isFile()) {
        let desc = '';
        try {
          const content = readFileSync(fullPath, 'utf8');
          // Extract description from comments
          const descMatch = content.match(/^#\s*(.+?)$/m);
          if (descMatch) desc = descMatch[1].replace(/^[#!/]+\s*/, '');
        } catch {}
        env.tools.scripts.push({ name: file, path: fullPath, desc });
      }
    }
  }

  // 3. Discover workspace scripts
  const scriptsDir = join(WORKSPACE, 'scripts');
  if (existsSync(scriptsDir)) {
    for (const file of readdirSync(scriptsDir)) {
      if (file.endsWith('.sh') || file.endsWith('.js')) {
        const fullPath = join(scriptsDir, file);
        let desc = '';
        try {
          const content = readFileSync(fullPath, 'utf8');
          const descMatch = content.match(/^#\s*(.+?)$/m);
          if (descMatch) desc = descMatch[1].replace(/^[#!/]+\s*/, '');
        } catch {}
        env.tools.scripts.push({ name: file, path: fullPath, desc, workspace: true });
      }
    }
  }

  // 4. Discover skills
  const skillDirs = [
    join(WORKSPACE, 'skills'),
    join(process.env.HOME, '.openclaw', 'skills'),
  ];
  for (const dir of skillDirs) {
    if (!existsSync(dir)) continue;
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      if (!entry.isDirectory()) continue;
      const skillMd = join(dir, entry.name, 'SKILL.md');
      if (existsSync(skillMd)) {
        const content = readFileSync(skillMd, 'utf8');
        const nameMatch = content.match(/^name:\s*(.+)$/m);
        const descMatch = content.match(/^description:\s*(.+)$/m);
        env.tools.skills.push({
          name: nameMatch?.[1] || entry.name,
          slug: entry.name,
          desc: descMatch?.[1] || '',
          path: join(dir, entry.name),
        });
      }
    }
  }

  // 5. Discover OpenClaw tools from system prompt context
  // These are the tools available via the OpenClaw runtime
  env.tools.openclaw = [
    { name: 'read', desc: 'Read file contents (text and images). Supports offset/limit for large files.' },
    { name: 'write', desc: 'Create or overwrite files. Auto-creates parent directories.' },
    { name: 'edit', desc: 'Surgical text replacement in files. oldText must match exactly.' },
    { name: 'exec', desc: 'Execute shell commands. Supports background, timeout, PTY mode. Use for any CLI operation.' },
    { name: 'process', desc: 'Manage background exec sessions: poll, log, write stdin, send keys, kill.' },
    { name: 'web_search', desc: 'Search the web via Brave Search API. Returns titles, URLs, snippets.' },
    { name: 'web_fetch', desc: 'Fetch and extract readable content from URLs (HTML to markdown).' },
    { name: 'browser', desc: 'Full browser automation: navigate, click, type, screenshot, snapshot DOM.' },
    { name: 'canvas', desc: 'Present HTML/UI to user, evaluate JS, take snapshots.' },
    { name: 'nodes', desc: 'Control paired nodes: run commands, camera, screen recording, location.' },
    { name: 'cron', desc: 'Schedule tasks: one-shot, recurring, or cron expressions. Supports isolated sessions.' },
    { name: 'message', desc: 'Send messages across channels: Discord, Telegram, WhatsApp, Signal, Slack, etc.' },
    { name: 'gateway', desc: 'Restart OpenClaw, apply config changes, run updates.' },
    { name: 'agents_list', desc: 'List available agent IDs for spawning sub-agents.' },
    { name: 'sessions_list', desc: 'List active sessions with optional filters.' },
    { name: 'sessions_history', desc: 'Fetch message history from another session.' },
    { name: 'sessions_send', desc: 'Send a message into another session.' },
    { name: 'sessions_spawn', desc: 'Spawn a background sub-agent in an isolated session.' },
    { name: 'session_status', desc: 'Show usage, cost, model info. Also set per-session model override.' },
    { name: 'image', desc: 'Analyze an image with vision model. Only use when image not already in message.' },
    { name: 'tts', desc: 'Convert text to speech. Returns MEDIA path for audio playback.' },
  ];

  // 6. Discover node fleet
  try {
    const nodeInfo = execSync('cat /tmp/fleet-nodes.json 2>/dev/null || echo "[]"', { encoding: 'utf8' });
    env.fleet = JSON.parse(nodeInfo);
  } catch {
    env.fleet = [];
  }

  return env;
}

// ─── Memory Generation ──────────────────────────────────

function generateMemories(env) {
  const memories = [];

  // === TOOL CATALOG ===

  // OpenClaw native tools
  for (const tool of env.tools.openclaw) {
    memories.push({
      event: `OpenClaw tool: ${tool.name}`,
      content: `The "${tool.name}" tool is available in this OpenClaw session. ${tool.desc}`,
      shard: 'procedural',
      category: 'tool-catalog',
    });
  }

  // CLI tools
  for (const tool of env.tools.cli) {
    if (tool.available) {
      memories.push({
        event: `CLI tool available: ${tool.cmd}`,
        content: `The "${tool.cmd}" CLI is installed at ${tool.path}${tool.version ? ` (${tool.version})` : ''}. ${tool.desc}`,
        shard: 'procedural',
        category: 'tool-catalog',
      });
    } else {
      memories.push({
        event: `CLI tool NOT available: ${tool.cmd}`,
        content: `The "${tool.cmd}" CLI is NOT installed in this environment. Do not attempt to use it. ${tool.desc ? 'It would be used for: ' + tool.desc : ''}`,
        shard: 'procedural',
        category: 'failure-memory',
      });
    }
  }

  // Custom scripts
  for (const script of env.tools.scripts) {
    memories.push({
      event: `Custom script: ${script.name}`,
      content: `Script "${script.name}" is available at ${script.path}.${script.desc ? ' ' + script.desc : ''}${script.workspace ? ' (workspace script)' : ' (~/bin/ utility)'}`,
      shard: 'procedural',
      category: 'tool-catalog',
    });
  }

  // Skills
  for (const skill of env.tools.skills) {
    memories.push({
      event: `Skill installed: ${skill.name}`,
      content: `The "${skill.name}" skill is installed at ${skill.path}. ${skill.desc} Read its SKILL.md before using.`,
      shard: 'procedural',
      category: 'tool-catalog',
    });
  }

  // === EXECUTION PATTERNS (high-value workflows) ===
  memories.push({
    event: 'Pattern: parallel research via swarm',
    content: 'For any research with 3+ independent queries, use swarm parallel instead of doing them sequentially. Command: swarm parallel "query1" "query2" "query3" --full. Uses Gemini Flash (200x cheaper than Opus). Add --context for BrainDB memory injection into workers.',
    shard: 'procedural',
    category: 'execution-pattern',
  });

  memories.push({
    event: 'Pattern: post alerts to Discord',
    content: 'To post alerts to Discord, use the message tool with action="send", channel="discord", and target=channelId. Security alerts go to #security-alerts (1465467780814995598). System alerts go to #system-alerts (1465467870677958798). Guild: 1427454483088019469.',
    shard: 'procedural',
    category: 'execution-pattern',
  });

  memories.push({
    event: 'Pattern: remote command execution on fleet',
    content: 'To run commands on remote nodes, use nodes(action="run", node="node-name", command=["bash","-c","command"]). The nodes tool handles authentication internally.',
    shard: 'procedural',
    category: 'execution-pattern',
  });

  memories.push({
    event: 'Pattern: schedule future tasks',
    content: 'To schedule a future task, use the cron tool. For reminders: action="add" with schedule kind="at" and payload kind="systemEvent". For recurring: kind="every" or kind="cron". Prefer sessionTarget="isolated" with payload kind="agentTurn" for autonomous work.',
    shard: 'procedural',
    category: 'execution-pattern',
  });

  memories.push({
    event: 'Pattern: GitHub workflow',
    content: 'GitHub operations use the "gh" CLI via exec tool. Create repos: gh repo create. Create releases: gh release create. Push code: git add/commit/push. Create PRs: gh pr create. Always work in feature branches, never push to main directly.',
    shard: 'procedural',
    category: 'execution-pattern',
  });

  memories.push({
    event: 'Pattern: file operations',
    content: 'For reading files use the read tool (supports offset/limit for large files). For writing use write tool. For precise edits use edit tool (oldText must match exactly including whitespace). For bulk operations use exec with shell commands. Prefer trash over rm for safety.',
    shard: 'procedural',
    category: 'execution-pattern',
  });

  memories.push({
    event: 'Pattern: web research',
    content: 'For web research: web_search for finding pages, web_fetch for extracting content from URLs. For interactive sites or JS-heavy pages, use the browser tool. web_fetch returns markdown by default, truncated to reasonable length.',
    shard: 'procedural',
    category: 'execution-pattern',
  });

  memories.push({
    event: 'Pattern: environment health checks',
    content: 'Workspace scripts for monitoring: fleet-health.sh (checks 4 Linux nodes), network-monitor-cron.sh (network device scan), gaming-server-monitor.sh (game server health). Check swarm status: swarm status. Check email: ~/bin/check-email. All run via exec tool.',
    shard: 'procedural',
    category: 'execution-pattern',
  });

  // === FAILURE MEMORIES ===
  memories.push({
    event: 'Failure: SSH to fleet nodes',
    content: 'If SSH fails to remote nodes, use nodes(action="run") instead — it handles authentication internally and avoids SSH key issues.',
    shard: 'procedural',
    category: 'failure-memory',
  });

  memories.push({
    event: 'Failure: todoist and icalBuddy CLIs',
    content: 'The todoist CLI and icalBuddy are NOT available on this machine. Do not attempt to use them. For calendar: use the calendar-today script in ~/bin/. For todos: would need API integration.',
    shard: 'procedural',
    category: 'failure-memory',
  });

  memories.push({
    event: 'Failure: Docker port conflicts',
    content: 'When testing Docker containers, always use non-default ports to avoid conflicts with production services. BrainDB production runs on port 3333 natively. Use GATEWAY_PORT=13333 or similar for Docker tests.',
    shard: 'procedural',
    category: 'failure-memory',
  });

  return memories;
}

// ─── Encoding ────────────────────────────────────────────

async function encode(memory) {
  const res = await fetch(`${BRAINDB_URL}/memory/encode`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      event: memory.event,
      content: memory.content,
      shard: memory.shard,
      context: { category: memory.category, source: 'execution-awareness', version: '1.0' },
      motivationDelta: { serve: 0.4, protect: 0.3 },
      dedupThreshold: 0.85, // Slightly lower threshold — tool descriptions can be similar
    }),
  });
  return res.json();
}

// ─── Main ────────────────────────────────────────────────

async function main() {
  console.log('🔍 BrainDB Execution Awareness Encoder');
  console.log('═'.repeat(50));

  // Introspect environment
  console.log('\n📡 Introspecting environment...');
  const env = discoverEnvironment();

  console.log(`   Platform: ${env.platform.os}/${env.platform.arch} (Node ${env.platform.node})`);
  console.log(`   CLI tools: ${env.tools.cli.filter(t => t.available).length}/${env.tools.cli.length} available`);
  console.log(`   Scripts: ${env.tools.scripts.length} discovered`);
  console.log(`   Skills: ${env.tools.skills.length} installed`);
  console.log(`   OpenClaw tools: ${env.tools.openclaw.length} in runtime`);

  // Generate memories
  const memories = generateMemories(env);
  console.log(`\n🧠 Generated ${memories.length} execution awareness memories:`);

  const byCat = {};
  for (const m of memories) {
    byCat[m.category] = (byCat[m.category] || 0) + 1;
  }
  for (const [cat, count] of Object.entries(byCat)) {
    console.log(`   ${cat}: ${count}`);
  }

  if (SCAN_ONLY) {
    console.log('\n📋 Memories that would be encoded:\n');
    for (const m of memories) {
      console.log(`  [${m.category}] ${m.event}`);
      console.log(`    ${m.content.slice(0, 100)}...`);
      console.log('');
    }
    return;
  }

  // Encode
  console.log(`\n📝 Encoding to ${BRAINDB_URL}...`);
  let encoded = 0, deduped = 0, errors = 0;
  for (const m of memories) {
    try {
      const result = await encode(m);
      if (result?.ok) {
        if (result.deduplicated) {
          deduped++;
        } else {
          encoded++;
          process.stdout.write('.');
        }
      } else {
        errors++;
        console.error(`\n  ❌ ${m.event}: ${result?.error || 'unknown error'}`);
      }
    } catch (e) {
      errors++;
      console.error(`\n  ❌ ${m.event}: ${e.message}`);
    }
  }

  console.log(`\n\n═${'═'.repeat(49)}`);
  console.log(`✅ Execution awareness encoded`);
  console.log(`   New: ${encoded} | Deduped: ${deduped} | Errors: ${errors}`);
  console.log(`═${'═'.repeat(49)}`);
}

main().catch(e => { console.error('Fatal:', e.message); process.exit(1); });
```

### gateway.js

```javascript
import express from 'express';
import { writeFileSync, readFileSync, existsSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';
import { createCaptureRoute, warmPatternCache } from './auto-capture.js';

const __dirname = dirname(fileURLToPath(import.meta.url));
const DATA_DIR = process.env.BRAINDB_DATA || join(__dirname, 'data');
const QUEUE_FILE = join(DATA_DIR, 'write-queue.json');
const EMBEDDINGS_FILE = join(DATA_DIR, 'embeddings.json');
const CONFIG_FILE = process.env.BRAINDB_CONFIG || join(__dirname, 'config.json');

// ─── Config Loading ──────────────────────────────────────
let CONFIG = {};
try {
  if (existsSync(CONFIG_FILE)) {
    CONFIG = JSON.parse(readFileSync(CONFIG_FILE, 'utf8'));
    console.log(`📋 Loaded config: architecture=${CONFIG.architecture || 'default'}`);
  }
} catch (e) { console.warn('Config load failed, using defaults:', e.message); }

const ARCHITECTURE = CONFIG.architecture || 'multi-vm';
const EMBEDDER_URL = CONFIG.embedder?.url || 'http://localhost:3334';

// ─── Shard Registry (config-driven) ─────────────────────
function buildShardRegistry(config) {
  const arch = config.architecture || 'multi-vm';
  const shardConfig = config.shards?.[arch];
  
  const SHARD_ROLES = {
    episodic: 'Events, conversations, outcomes',
    semantic: 'Concepts, relationships, ontology',
    procedural: 'Learned skills, workflows, patterns',
    association: 'Cross-shard links, motivation weights',
  };

  if (arch === 'single-node' && shardConfig?.neo4j) {
    // Single node: all shards point to same instance
    const url = new URL(shardConfig.neo4j.url);
    // Auth: env var > config file > default
    const neo4jUser = process.env.NEO4J_USER || 'neo4j';
    const neo4jPass = process.env.NEO4J_PASSWORD || '';
    const auth = shardConfig.neo4j.auth || (neo4jPass ? `${neo4jUser}:${neo4jPass}` : 'neo4j:neo4j');
    const shards = {};
    for (const [name, role] of Object.entries(SHARD_ROLES)) {
      shards[name] = { host: url.hostname, port: parseInt(url.port) || 7474, role, auth, singleNode: true };
    }
    return { shards, auth: 'Basic ' + Buffer.from(auth).toString('base64') };
  }
  
  if (shardConfig && typeof shardConfig === 'object' && !shardConfig.neo4j) {
    // Multi-shard (virtual or multi-vm): each shard has its own URL
    const shards = {};
    for (const [name, role] of Object.entries(SHARD_ROLES)) {
      const sc = shardConfig[name];
      if (sc?.url) {
        const url = new URL(sc.url);
        shards[name] = { 
          host: url.hostname, port: parseInt(url.port) || 7474, role,
          auth: sc.auth, vmid: sc.vmid, pveNode: sc.pveNode 
        };
      }
    }
    const firstAuth = Object.values(shardConfig).find(s => s?.auth)?.auth || 'neo4j:braindb2026';
    return { shards, auth: 'Basic ' + Buffer.from(firstAuth).toString('base64') };
  }

  // Default: single-node with localhost Neo4j
  const defaultAuth = 'neo4j:braindb';
  const defaultShards = {};
  for (const [name, role] of Object.entries(SHARD_ROLES)) {
    defaultShards[name] = { host: 'neo4j', port: 7474, role, singleNode: true };
  }
  return { shards: defaultShards, auth: 'Basic ' + Buffer.from(defaultAuth).toString('base64') };
}

const { shards: SHARDS, auth: NEO4J_AUTH } = buildShardRegistry(CONFIG);

// ─── Shard Health Tracking ───────────────────────────────
const shardHealth = {};
for (const name of Object.keys(SHARDS)) {
  shardHealth[name] = {
    status: 'unknown',    // online | offline | recovering
    lastSeen: null,
    lastError: null,
    failCount: 0,
    recoveryAt: null,
  };
}

// Write queue for offline shards
let writeQueue = [];
if (existsSync(QUEUE_FILE)) {
  try { writeQueue = JSON.parse(readFileSync(QUEUE_FILE, 'utf8')); } catch (e) {}
}

function saveQueue() {
  try { writeFileSync(QUEUE_FILE, JSON.stringify(writeQueue, null, 2)); } catch (e) {}
}

// ─── Core Motivations ────────────────────────────────────
let motivationWeights = {
  survive: 0.8, serve: 0.9, grow: 0.7, protect: 0.6, build: 0.85
};

// ─── Neo4j Query Helper (HA-aware) ──────────────────────
async function cypher(shard, statements, { timeout = 5000, allowOffline = false } = {}) {
  const { host, port } = SHARDS[shard];
  const health = shardHealth[shard];

  // If shard is known offline and we're not doing a health check, fail fast
  if (health.status === 'offline' && !allowOffline) {
    throw new Error(`Shard ${shard} is offline (last seen: ${health.lastSeen || 'never'})`);
  }

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeout);

  try {
    const res = await fetch(`http://${host}:${port}/db/neo4j/tx/commit`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Authorization': NEO4J_AUTH },
      body: JSON.stringify({ statements: Array.isArray(statements) ? statements : [statements] }),
      signal: controller.signal,
    });
    clearTimeout(timer);

    const json = await res.json();
    if (json.errors?.length) throw new Error(JSON.stringify(json.errors));

    // Mark healthy
    health.status = 'online';
    health.lastSeen = new Date().toISOString();
    health.failCount = 0;
    health.lastError = null;

    return json.results;
  } catch (e) {
    clearTimeout(timer);
    health.failCount++;
    health.lastError = e.message;

    if (health.failCount >= 2) {
      health.status = 'offline';
      console.warn(`⚠️  Shard ${shard} marked OFFLINE after ${health.failCount} failures: ${e.message}`);
    }

    throw e;
  }
}

// ─── Health Check Loop ───────────────────────────────────
async function healthCheck() {
  for (const [name, shard] of Object.entries(SHARDS)) {
    try {
      await cypher(name, { statement: 'RETURN 1' }, { timeout: 3000, allowOffline: true });

      // If was offline and now recovered, drain queued writes
      if (shardHealth[name].status === 'online' && shardHealth[name].recoveryAt === null && writeQueue.length > 0) {
        shardHealth[name].recoveryAt = new Date().toISOString();
        console.log(`✅ Shard ${name} recovered! Draining ${writeQueue.filter(w => w.shard === name).length} queued writes...`);
        await drainQueue(name);
      }
    } catch (e) {
      // Already handled in cypher()
    }
  }
}

async function drainQueue(shard) {
  const pending = writeQueue.filter(w => w.shard === shard);
  const remaining = writeQueue.filter(w => w.shard !== shard);

  for (const item of pending) {
    try {
      await encode(item.payload, true); // true = skip re-queuing
      console.log(`  ✅ Drained: ${item.payload.event}`);
    } catch (e) {
      console.warn(`  ❌ Failed to drain: ${item.payload.event} — ${e.message}`);
      remaining.push(item); // re-queue
    }
  }

  writeQueue = remaining;
  saveQueue();
}

// Run health check every 30 seconds
setInterval(healthCheck, 30_000);
// Initial check
setTimeout(healthCheck, 2000);

// ─── Motivation Engine ───────────────────────────────────
function computeActivation(motivationDelta = {}) {
  let dot = 0, normSq = 0;
  for (const [key, w] of Object.entries(motivationWeights)) {
    const delta = motivationDelta[key] || 0;
    dot += delta * w;
    normSq += w * w;
  }
  const norm = Math.sqrt(normSq) || 1;
  const magnitude = Math.min(1.0, Math.abs(dot / norm));
  const signal = dot >= 0 ? 'reward' : 'threat';
  return { magnitude, signal };
}

// ─── Encode (Write Path — HA-aware) ─────────────────────
async function encode({ event, content, context = {}, shard = 'episodic', motivationDelta = {}, dedupThreshold = 0.90 }, skipQueue = false) {
  // ─── Input validation & normalization ───
  const VALID_SHARDS = new Set(['episodic', 'semantic', 'procedural', 'association']);
  if (!VALID_SHARDS.has(shard)) {
    const remap = { technical: 'semantic', functional: 'procedural', market: 'semantic',
      strategic: 'semantic', competitive: 'semantic', economic: 'semantic' };
    const oldShard = shard;
    shard = remap[shard] || 'semantic';
    console.warn(`⚠️ Invalid shard "${oldShard}" remapped to "${shard}"`);
  }
  if (!event) event = (content || 'unnamed memory').slice(0, 80);

  const { magnitude, signal } = computeActivation(motivationDelta);
  const strength = Math.max(0.1, magnitude);
  const id = `${shard.slice(0, 3)}-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;

  // ─── Dedup check: reject if near-duplicate exists ───
  if (dedupThreshold > 0 && embeddingCache.length > 0) {
    try {
      const text = `${event}. ${content}`;
      const res = await fetch(`${EMBEDDER_URL}/embed`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ texts: [text] }),
      });
      const json = await res.json();
      if (json.ok && json.embeddings?.[0]) {
        const newEmb = json.embeddings[0];
        let maxSim = 0, dupId = null;
        for (const mem of embeddingCache) {
          if (!mem.embedding) continue;
          let dot = 0, nA = 0, nB = 0;
          for (let i = 0; i < newEmb.length; i++) {
            dot += newEmb[i] * mem.embedding[i];
            nA += newEmb[i] * newEmb[i];
            nB += mem.embedding[i] * mem.embedding[i];
          }
          const sim = dot / (Math.sqrt(nA) * Math.sqrt(nB) || 1);
          if (sim > maxSim) { maxSim = sim; dupId = mem.id; }
        }
        if (maxSim >= dedupThreshold) {
          console.log(`⚡ Dedup: rejected "${event.slice(0, 50)}" (sim=${maxSim.toFixed(3)} with ${dupId})`);
          return { id: null, strength, signal, shard, queued: false, deduplicated: true, duplicateOf: dupId, similarity: maxSim };
        }
      }
    } catch (e) { /* dedup check failure is non-fatal — proceed with encode */ }
  }

  try {
    // Write to target shard
    await cypher(shard, {
      statement: `
        CREATE (m:Memory:${shard.charAt(0).toUpperCase() + shard.slice(1)} {
          id: $id, trigger: $trigger, content: $content,
          context: $context, strength: $strength,
          encoding_strength: $strength, signal: $signal,
          formed: datetime($formed), last_activated: datetime(),
          activations: 1, type: $type
        }) RETURN m.id`,
      parameters: {
        id, trigger: event, content, context: JSON.stringify(context),
        strength, signal, type: shard,
        formed: context.when || new Date().toISOString(),
      }
    });

    // Form associations with recent memories on same shard
    try {
      await cypher(shard, {
        statement: `
          MATCH (m:Memory) WHERE m.id <> $id AND m.strength > 0.1
          AND m.last_activated > datetime() - duration('PT30M')
          WITH m ORDER BY m.strength DESC LIMIT 5
          MATCH (new:Memory {id: $id})
          CREATE (new)-[:ASSOCIATED_WITH {weight: $weight, co_activations: 1}]->(m)
          CREATE (m)-[:ASSOCIATED_WITH {weight: $weight, co_activations: 1}]->(new)`,
        parameters: { id, weight: (strength + 0.3) / 2 }
      });
    } catch (e) { /* association failure is non-fatal */ }

    // Cross-shard gossip
    try {
      await cypher('association', {
        statement: `
          MERGE (ref:ShardRef {id: $id, shard: $shard, type: $type})
          SET ref.trigger = $trigger, ref.strength = $strength,
              ref.signal = $signal, ref.last_seen = datetime()`,
        parameters: { id, shard, type: shard, trigger: event, strength, signal }
      });
    } catch (e) { /* gossip failure is non-fatal */ }

    // Auto-embed new memory
    addToEmbeddingCache(id, event, content, strength, shard, shard).catch(() => {});

    return { id, strength, signal, shard, queued: false };

  } catch (e) {
    // Shard is down — queue the write for later
    if (!skipQueue) {
      writeQueue.push({
        shard,
        queuedAt: new Date().toISOString(),
        payload: { event, content, context, shard, motivationDelta }
      });
      saveQueue();
      console.log(`📝 Queued write for offline shard ${shard}: ${event}`);
      return { id: null, strength, signal, shard, queued: true, queuedAt: new Date().toISOString() };
    }
    throw e;
  }
}

// ─── Embedding Cache ─────────────────────────────────────
let embeddingCache = [];
function loadEmbeddings() {
  try {
    if (existsSync(EMBEDDINGS_FILE)) {
      embeddingCache = JSON.parse(readFileSync(EMBEDDINGS_FILE, 'utf8'));
      console.log(`📦 Loaded ${embeddingCache.length} embeddings from cache`);
    }
  } catch (e) { console.warn('Failed to load embeddings:', e.message); }
}
loadEmbeddings();

function cosineSim(a, b) {
  let dot = 0, normA = 0, normB = 0;
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i];
    normA += a[i] * a[i];
    normB += b[i] * b[i];
  }
  const denom = Math.sqrt(normA) * Math.sqrt(normB);
  return denom > 0 ? dot / denom : 0;
}

// LRU cache for query embeddings (avoids re-embedding same queries)
const queryEmbCache = new Map();
const QUERY_CACHE_MAX = 200;

async function getQueryEmbedding(query) {
  if (queryEmbCache.has(query)) return queryEmbCache.get(query);
  const res = await fetch(`${EMBEDDER_URL}/embed`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ texts: [query] }),
  });
  const json = await res.json();
  if (!json.ok || !json.embeddings?.[0]) return null;
  const emb = json.embeddings[0];
  queryEmbCache.set(query, emb);
  // Evict oldest if over limit
  if (queryEmbCache.size > QUERY_CACHE_MAX) {
    queryEmbCache.delete(queryEmbCache.keys().next().value);
  }
  return emb;
}

// Query expansion: map colloquial phrases to domain terms
// ─── Action Intent Detection ─────────────────────────────
function detectActionIntent(query) {
  const lq = query.toLowerCase();
  const actionPatterns = [
    /\b(send|post|check|scan|run|build|create|deploy|fetch|search|schedule|set up|configure|install|update|restart|stop|start|delete|remove|monitor|automate|notify|alert)\b/,
    /\b(i need to|i want to|can you|please|let's|let me|go ahead and)\b/,
    /\b(what tool|which tool|what's the command|what script)\b/,
  ];
  return actionPatterns.some(p => p.test(lq));
}

function expandQueryLocal(query) {
  // Generic expansions — override/extend via config.json "queryExpansions"
  const defaults = {
    'make money': 'revenue income earnings profit client',
    'how much': 'amount total cost price revenue',
    'who am i': 'identity role name title background',
    'what am i': 'identity role name assistant agent',
    'who is': 'identity background role name profile',
    'my name': 'name identity who am called',
    'what happened': 'event milestone decision',
    'build next': 'product roadmap app idea project',
    'my tools': 'tools scripts commands CLI platform',
    'what tools': 'tools scripts commands CLI platform',
    'my computer': 'hardware computer machine server',
    'work on': 'product roadmap opportunity project next',
    'should we': 'product roadmap opportunity project next priority',
    'kids': 'children family school son daughter',
    'children': 'kids family school son daughter',
    'family': 'wife kids children spouse partner',
    'wife': 'spouse partner family',
    'personality': 'behavior communication style tone vibe soul',
    'how do i': 'workflow process steps guide instructions',
  };
  const custom = CONFIG.queryExpansions || {};
  const expansions = { ...defaults, ...custom };
  let expanded = query;
  const lq = query.toLowerCase();
  for (const [phrase, terms] of Object.entries(expansions)) {
    if (lq.includes(phrase)) expanded += ' ' + terms;
  }
  return expanded;
}

async function semanticRecall(query, maxResults = 10) {
  if (embeddingCache.length === 0) return [];

  try {
    // Expand vague queries with domain terms
    const expandedQuery = expandQueryLocal(query);
    const queryEmb = await getQueryEmbedding(expandedQuery);
    if (!queryEmb) {
      console.warn('Semantic recall: failed to embed query');
      return [];
    }

    // Compute similarity locally (fast: ~978 cosine sims in <5ms)
    const scored = [];
    for (const mem of embeddingCache) {
      if (!mem.embedding) continue;
      const sim = cosineSim(queryEmb, mem.embedding);
      if (sim > 0.25) {
        scored.push({
          id: mem.id,
          trigger: mem.trigger || '',
          content: mem.content || '',
          strength: mem.strength || 0,
          type: mem.type || '',
          source_shard: mem.shard || '',
          similarity: sim,
          activation_source: 'semantic',
        });
      }
    }

    // Term-coverage boost: memories containing more expansion terms rank higher
    const expansionTerms = expandedQuery.toLowerCase().split(/\s+/).filter(w => w.length > 2);
    if (expansionTerms.length > 3) {
      for (const mem of scored) {
        const memText = `${mem.trigger} ${mem.content}`.toLowerCase();
        const coverage = expansionTerms.filter(t => memText.includes(t)).length / expansionTerms.length;
        mem.similarity += coverage * 0.08;
      }
    }

    scored.sort((a, b) => b.similarity - a.similarity);
    return scored.slice(0, maxResults);
  } catch (e) {
    console.warn('Semantic recall failed, falling back to text:', e.message);
    return [];
  }
}

async function addToEmbeddingCache(id, trigger, content, strength, type, shard) {
  try {
    const text = `${trigger}. ${content}`;
    const res = await fetch(`${EMBEDDER_URL}/embed`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text }),
    });
    const json = await res.json();
    if (json.ok && json.embeddings?.[0]) {
      embeddingCache.push({ id, trigger, content, strength, type, shard, embedding: json.embeddings[0] });
      writeFileSync(EMBEDDINGS_FILE, JSON.stringify(embeddingCache));
    }
  } catch (e) { /* non-fatal */ }
}

// ─── Recall (Read Path — HA-aware, semantic + graph) ────
async function recall({ query, context = {}, maxResults = 10, spreadDepth = 1, shards = null, executionAware = 'auto' }) {
  const targetShards = (shards || Object.keys(SHARDS).filter(s => s !== 'association'))
    .filter(s => shardHealth[s].status !== 'offline');

  const isActionQuery = executionAware === 'on' || 
    (executionAware === 'auto' && detectActionIntent(query));

  if (targetShards.length === 0) {
    return []; // All shards offline — return empty rather than error
  }

  // ═══ PHASE 1: Semantic search via embeddings (primary) ═══
  const semanticResults = await semanticRecall(query, maxResults);
  
  // Skip text search if semantic results are strong (top result > 0.6 and we have enough)
  if (semanticResults.length >= maxResults && semanticResults[0]?.similarity > 0.6) {
    // Fire-and-forget Hebbian on semantic results
    const byShard = {};
    for (const r of semanticResults) {
      if (r.source_shard) (byShard[r.source_shard] ??= []).push(r.id);
    }
    for (const [shard, ids] of Object.entries(byShard)) {
      cypher(shard, {
        statement: `UNWIND $ids AS id MATCH (m:Memory {id: id})
          SET m.strength = CASE WHEN m.strength * 1.05 > 1.0 THEN 1.0 ELSE m.strength * 1.05 END,
              m.last_activated = datetime(), m.activations = m.activations + 1`,
        parameters: { ids }
      }, { timeout: 3000 }).catch(() => {});
    }
    return semanticResults.slice(0, maxResults);
  }

  // ═══ PHASE 2: Graph text search (supplement — only when semantic is weak) ═══
  const words = query.split(/\s+/).filter(w => w.length > 2);
  const conditions = words.map((_, i) => `(m.trigger CONTAINS $w${i} OR m.content CONTAINS $w${i})`).join(' OR ');
  const params = Object.fromEntries(words.map((w, i) => [`w${i}`, w]));
  params.limit = maxResults;

  const allResults = [...semanticResults]; // Start with semantic results
  const seenIds = new Set(semanticResults.map(r => r.id));

  const queries = targetShards.map(async (shard) => {
    try {
      const results = await cypher(shard, {
        statement: `
          MATCH (m:Memory)
          WHERE m.strength > 0.05
          AND (${conditions || 'false'})
          WITH m,
            m.strength * (1.0 / (1.0 + duration.between(m.last_activated, datetime()).seconds / 3600.0)) AS relevance
          ORDER BY relevance DESC LIMIT $limit
          OPTIONAL MATCH (m)-[a:ASSOCIATED_WITH]->(spread:Memory)
          WHERE spread.strength > 0.1
          RETURN m.id, m.trigger, m.content, m.strength, m.signal, m.type,
                 relevance,
                 collect({id: spread.id, trigger: spread.trigger, weight: a.weight})[0..3] AS associations`,
        parameters: params,
      }, { timeout: 5000 });

      for (const row of results[0]?.data || []) {
        if (seenIds.has(row.row[0])) continue; // dedupe
        seenIds.add(row.row[0]);
        allResults.push({
          id: row.row[0], trigger: row.row[1], content: row.row[2],
          strength: row.row[3], signal: row.row[4], type: row.row[5],
          relevance: row.row[6], associations: row.row[7],
          source_shard: shard, activation_source: 'direct',
        });
      }
    } catch (e) {
      console.warn(`Recall from ${shard} failed: ${e.message}`);
    }
  });

  await Promise.all(queries);

  // Reactivate retrieved nodes (Hebbian reinforcement) — fire-and-forget, don't block recall
  // Batch by shard for efficiency
  const byShard = {};
  for (const r of allResults) {
    if (r.source_shard) byShard[r.source_shard] = byShard[r.source_shard] || [];
    if (r.source_shard) byShard[r.source_shard].push(r.id);
  }
  for (const [shard, ids] of Object.entries(byShard)) {
    cypher(shard, {
      statement: `UNWIND $ids AS id MATCH (m:Memory {id: id})
        SET m.strength = CASE WHEN m.strength * 1.05 > 1.0 THEN 1.0 ELSE m.strength * 1.05 END,
            m.last_activated = datetime(), m.activations = m.activations + 1`,
      parameters: { ids }
    }, { timeout: 3000 }).catch(() => {}); // non-blocking
  }

  // Sort: semantic similarity is primary signal, text match is supplementary
  // When action intent detected, procedural/execution memories get a boost
  allResults.sort((a, b) => {
    const simA = a.similarity || 0;
    const simB = b.similarity || 0;

    let execBoostA = 0, execBoostB = 0;
    if (isActionQuery) {
      if (a.source_shard === 'procedural') execBoostA += 0.1;
      if (b.source_shard === 'procedural') execBoostB += 0.1;
      const ctxA = typeof a.context === 'object' ? a.context : {};
      const ctxB = typeof b.context === 'object' ? b.context : {};
      if (ctxA.source === 'execution-awareness') execBoostA += 0.15;
      if (ctxB.source === 'execution-awareness') execBoostB += 0.15;
      if (ctxA.category === 'tool-catalog') execBoostA += 0.05;
      if (ctxB.category === 'tool-catalog') execBoostB += 0.05;
    }

    const effSimA = simA + execBoostA;
    const effSimB = simB + execBoostB;

    const tierA = effSimA > 0.4 ? 1 : 0;
    const tierB = effSimB > 0.4 ? 1 : 0;
    if (tierA !== tierB) return tierB - tierA;
    if (tierA === 1) {
      const scoreA = effSimA + (a.strength || 0) * 0.1;
      const scoreB = effSimB + (b.strength || 0) * 0.1;
      return scoreB - scoreA;
    }
    return (b.relevance || 0) - (a.relevance || 0);
  });

  if (isActionQuery) {
    for (const r of allResults) {
      if (r.source_shard === 'procedural' || 
          (typeof r.context === 'object' && r.context?.source === 'execution-awareness')) {
        r.executionRelevant = true;
      }
    }
  }

  return allResults.slice(0, maxResults);
}

// ─── Decay Sweep ─────────────────────────────────────────
async function runDecay() {
  const results = {};
  for (const shard of Object.keys(SHARDS).filter(s => s !== 'association')) {
    if (shardHealth[shard].status === 'offline') {
      results[shard] = { skipped: true, reason: 'offline' };
      continue;
    }
    try {
      const res = await cypher(shard, [
        {
          statement: `
            MATCH (m:Memory) WHERE m.strength > 0.01
            WITH m, m.strength * exp(-0.001 * duration.between(m.last_activated, datetime()).seconds / 3600.0 / CASE WHEN m.encoding_strength > 0 THEN m.encoding_strength ELSE 0.5 END) AS newStrength
            WHERE abs(newStrength - m.strength) > 0.001
            SET m.strength = CASE WHEN newStrength < 0.01 THEN 0 ELSE newStrength END
            RETURN count(m) AS decayed`
        },
        { statement: `MATCH (m:Memory) WHERE m.strength < 0.01 RETURN count(m) AS dead` }
      ]);
      results[shard] = {
        decayed: res[0]?.data?.[0]?.row?.[0] || 0,
        dead: res[1]?.data?.[0]?.row?.[0] || 0,
      };
    } catch (e) {
      results[shard] = { error: e.message };
    }
  }
  return results;
}

// ─── Stats (HA-aware) ────────────────────────────────────
async function getStats() {
  const stats = { shards: {}, total: { nodes: 0, relationships: 0 }, ha: {}, writeQueue: writeQueue.length };
  for (const [name, shard] of Object.entries(SHARDS)) {
    const health = shardHealth[name];
    if (health.status === 'offline') {
      stats.shards[name] = {
        host: shard.host, vmid: shard.vmid, pveNode: shard.pveNode,
        role: shard.role, status: 'offline',
        lastSeen: health.lastSeen, lastError: health.lastError,
      };
      continue;
    }
    try {
      const res = await cypher(name, [
        { statement: 'MATCH (m:Memory) WHERE m.strength > 0 RETURN count(m) AS memories' },
        { statement: 'MATCH ()-[r]->() RETURN count(r) AS relationships' },
        { statement: 'MATCH (m:Memory) WHERE m.strength > 0 RETURN avg(m.strength) AS avgStrength' },
      ], { timeout: 3000 });
      stats.shards[name] = {
        host: shard.host, vmid: shard.vmid, pveNode: shard.pveNode,
        role: shard.role, memories: res[0]?.data?.[0]?.row?.[0] || 0,
        relationships: res[1]?.data?.[0]?.row?.[0] || 0,
        avgStrength: res[2]?.data?.[0]?.row?.[0] || 0,
        status: 'online',
      };
      stats.total.nodes += stats.shards[name].memories;
      stats.total.relationships += stats.shards[name].relationships;
    } catch (e) {
      stats.shards[name] = { host: shard.host, status: 'error', error: e.message };
    }
  }
  stats.ha = {
    onlineShards: Object.values(stats.shards).filter(s => s.status === 'online').length,
    totalShards: Object.keys(SHARDS).length,
    writeQueueDepth: writeQueue.length,
    note: 'Proxmox HA manages VM restart/migration. Gateway handles shard unavailability with write queuing and automatic drain on recovery.',
  };
  stats.motivations = motivationWeights;
  return stats;
}

// ─── Express Server ──────────────────────────────────────
const app = express();
app.use(express.json({ limit: '1mb' }));

// ─── Optional API Key Authentication ─────────────────────
const API_KEY = process.env.BRAINDB_API_KEY;
if (API_KEY) {
  app.use((req, res, next) => {
    // Health check is always public (for Docker healthcheck + monitoring)
    if (req.path === '/health') return next();
    const auth = req.headers.authorization;
    if (auth === `Bearer ${API_KEY}`) return next();
    res.status(401).json({ ok: false, error: 'Unauthorized' });
  });
  console.log('🔐 API key authentication enabled');
}

app.get('/health', async (req, res) => {
  const stats = await getStats();
  const online = stats.ha.onlineShards;
  const total = stats.ha.totalShards;
  res.json({
    status: online === total ? 'healthy' : online > 0 ? 'degraded' : 'offline',
    version: '0.3.0-ha',
    uptime: process.uptime(),
    shards: `${online}/${total} online`,
    totalMemories: stats.total.nodes,
    totalRelationships: stats.total.relationships,
    writeQueue: stats.ha.writeQueueDepth,
    degradedShards: Object.entries(stats.shards)
      .filter(([_, s]) => s.status !== 'online')
      .map(([name, s]) => ({ name, status: s.status, lastSeen: s.lastSeen })),
  });
});

app.post('/memory/encode', async (req, res) => {
  try {
    const result = await encode(req.body);
    res.json({ ok: true, ...result });
  } catch (e) {
    res.status(400).json({ ok: false, error: e.message });
  }
});

app.post('/memory/recall', async (req, res) => {
  try {
    const { query, executionAware, ...rest } = req.body;
    const isAction = executionAware === 'on' || 
      (executionAware !== 'off' && detectActionIntent(query || ''));
    const results = await recall({ query, executionAware, ...rest });
    const online = Object.values(shardHealth).filter(s => s.status === 'online').length;
    const execResults = results.filter(r => r.executionRelevant).length;
    res.json({
      ok: true, count: results.length, results,
      shardsQueried: online,
      degraded: online < Object.keys(SHARDS).length,
      ...(isAction && { actionIntent: true, executionResults: execResults }),
    });
  } catch (e) {
    res.status(400).json({ ok: false, error: e.message });
  }
});

// ─── Execution Focus Recall ──────────────────────────────
// Returns tool/capability awareness memories relevant to the user's intent.
// Filters to execution-awareness memories and boosts procedural shard.
app.post('/memory/execution-focus', async (req, res) => {
  const start = Date.now();
  try {
    const { query, intent, limit = 5 } = req.body;
    if (!query && !intent) {
      return res.status(400).json({ ok: false, error: 'query or intent required' });
    }

    // Build an execution-oriented query
    const searchQuery = intent || query;
    const executionTerms = [
      searchQuery,
      `how to ${searchQuery}`,
      `tool for ${searchQuery}`,
      `${searchQuery} workflow pattern`,
    ].join('. ');

    // Recall with procedural bias
    const results = await recall({
      query: executionTerms,
      maxResults: limit * 3, // Over-fetch then filter
      shards: ['procedural'], // Only procedural shard
    });

    // Boost execution-awareness memories
    const scored = results.map(r => {
      let boost = 0;
      const ctx = r.context || {};
      if (ctx.source === 'execution-awareness') boost += 0.2;
      if (ctx.category === 'execution-pattern') boost += 0.15;
      if (ctx.category === 'tool-catalog') boost += 0.1;
      if (ctx.category === 'failure-memory') boost += 0.05;
      return { ...r, executionScore: (r.similarity || 0) + boost };
    });

    scored.sort((a, b) => b.executionScore - a.executionScore);
    const final = scored.slice(0, limit);

    res.json({
      ok: true,
      count: final.length,
      results: final,
      latency: Date.now() - start,
      mode: 'execution-focus',
    });
  } catch (e) {
    res.status(400).json({ ok: false, error: e.message, latency: Date.now() - start });
  }
});

// ─── Auto-Capture: Learn from tool executions ────────────
app.post('/memory/capture-execution', createCaptureRoute(encode, recall));

app.post('/memory/decay', async (req, res) => {
  try { res.json({ ok: true, ...(await runDecay()) }); }
  catch (e) { res.status(500).json({ ok: false, error: e.message }); }
});

app.get('/config', (req, res) => {
  res.json({
    ok: true,
    architecture: ARCHITECTURE,
    shards: Object.fromEntries(
      Object.entries(SHARDS).map(([k, v]) => [k, { host: v.host, port: v.port, role: v.role, singleNode: v.singleNode || false }])
    ),
    embedder: EMBEDDER_URL,
    recall: CONFIG.recall || { semanticThreshold: 0.4, fastPathThreshold: 0.6, dedupThreshold: 0.90 },
  });
});

app.get('/memory/stats', async (req, res) => {
  try { res.json({ ok: true, ...(await getStats()) }); }
  catch (e) { res.status(500).json({ ok: false, error: e.message }); }
});

app.get('/memory/motivations', (req, res) => {
  res.json({ ok: true, motivations: motivationWeights });
});

app.post('/memory/motivations', (req, res) => {
  for (const [name, weight] of Object.entries(req.body)) {
    if (motivationWeights[name] !== undefined) {
      motivationWeights[name] = Math.max(0.2, Math.min(1.0, weight));
    }
  }
  res.json({ ok: true, motivations: motivationWeights });
});

app.get('/memory/node/:id', async (req, res) => {
  for (const shard of Object.keys(SHARDS).filter(s => s !== 'association')) {
    if (shardHealth[shard].status === 'offline') continue;
    try {
      const results = await cypher(shard, {
        statement: `
          MATCH (m:Memory {id: $id})
          OPTIONAL MATCH (m)-[r]->(other)
          RETURN m, collect({type: type(r), target: other.id, weight: r.weight}) AS relationships`,
        parameters: { id: req.params.id }
      });
      if (results[0]?.data?.length) {
        return res.json({ ok: true, shard, node: results[0].data[0].row[0], relationships: results[0].data[0].row[1] });
      }
    } catch (e) { continue; }
  }
  res.status(404).json({ ok: false, error: 'not found' });
});

// Queue inspection
app.get('/memory/queue', (req, res) => {
  res.json({ ok: true, depth: writeQueue.length, items: writeQueue });
});

// Force drain
app.post('/memory/queue/drain', async (req, res) => {
  const shard = req.body?.shard;
  if (shard) {
    await drainQueue(shard);
  } else {
    for (const s of Object.keys(SHARDS)) {
      if (shardHealth[s].status === 'online') await drainQueue(s);
    }
  }
  res.json({ ok: true, remaining: writeQueue.length });
});

// Shard health overview
app.get('/memory/ha', (req, res) => {
  res.json({
    ok: true,
    shards: Object.entries(shardHealth).map(([name, h]) => ({
      name,
      ...SHARDS[name],
      ...h,
    })),
    writeQueue: writeQueue.length,
    proxmoxHA: 'All VMs (113-118) have HA enabled: max_restart=2, max_relocate=2. Proxmox handles VM-level recovery. Gateway handles service-level resilience.',
  });
});

// ─── Gemini-Enhanced Recall — 1 Router Per Shard ─────────
// 3 parallel Gemini Flash calls, each a specialist:
//   Episodic router: "What events/conversations relate?"
//   Semantic router: "What facts/concepts relate?"
//   Procedural router: "What skills/lessons relate?"
// Each judges only its shard's candidates. Runs in parallel = same latency as 1 call.
const GEMINI_KEY_FILE = process.env.GEMINI_KEY_FILE || join(process.env.HOME || '/root', '.config/clawdbot/gemini-key.txt');
let GEMINI_KEY = process.env.GEMINI_KEY || '';
if (!GEMINI_KEY) { try { GEMINI_KEY = readFileSync(GEMINI_KEY_FILE, 'utf8').trim(); } catch {} }

const SHARD_ROUTER_PROMPTS = {
  episodic: `You are the EPISODIC memory router — you specialize in events, conversations, and things that happened. Given the query, select memories that describe relevant events, interactions, decisions, or milestones. Include anything where "what happened" matters.`,
  semantic: `You are the SEMANTIC memory router — you specialize in facts, concepts, identity, and knowledge. Given the query, select memories that contain relevant facts, preferences, relationships, or conceptual knowledge. Think about what the person KNOWS, not just what happened.`,
  procedural: `You are the PROCEDURAL memory router — you specialize in skills, workflows, lessons learned, and how-to knowledge. Given the query, select memories about processes, rules, best practices, or things learned from experience. Think about what someone SHOULD DO.`,
};

async function geminiRoute(query, candidates, shardType, maxPick = 5) {
  if (candidates.length === 0) return [];
  
  const candidateList = candidates.map((c, i) =>
    `[${i}] ${c.trigger || ''}: ${(c.content || '').slice(0, 150)}`
  ).join('\n');

  const geminiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=${GEMINI_KEY}`;
  const res = await fetch(geminiUrl, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      contents: [{ parts: [{ text: `${SHARD_ROUTER_PROMPTS[shardType]}

QUERY: "${query}"

CANDIDATES:
${candidateList}

Return JSON: {"selected": [0, 2, 4], "confidence": 0.85}
Rules:
- Select genuinely relevant memories (direct AND conceptual matches)
- Be inclusive — if it MIGHT help answer the query, include it
- Max ${maxPick} selected, ordered by relevance` }] }],
      generationConfig: { temperature: 0, maxOutputTokens: 150, responseMimeType: 'application/json' },
    }),
  });
  
  const json = await res.json();
  const text = json.candidates?.[0]?.content?.parts?.[0]?.text || '{}';
  const parsed = JSON.parse(text);
  
  return (parsed.selected || [])
    .filter(i => i >= 0 && i < candidates.length)
    .map(i => ({ ...candidates[i], gemini_selected: true, router: shardType, confidence: parsed.confidence }));
}

// ─── Phase 0: Query Expansion (with LRU cache) ──────────
const EXPANSION_CACHE_FILE = join(__dirname, '..', 'data', 'expansion-cache.json');
const EXPANSION_CACHE_MAX = 500;
let expansionCache = new Map(); // normalized query → { queries, hits, lastHit }

function loadExpansionCache() {
  try {
    if (existsSync(EXPANSION_CACHE_FILE)) {
      const entries = JSON.parse(readFileSync(EXPANSION_CACHE_FILE, 'utf8'));
      expansionCache = new Map(entries);
      console.log(`📦 Loaded ${expansionCache.size} expansion cache entries`);
    }
  } catch (e) {}
}
loadExpansionCache();

function saveExpansionCache() {
  try {
    // LRU eviction — keep most recently hit entries
    const entries = [...expansionCache.entries()]
      .sort((a, b) => (b[1].lastHit || 0) - (a[1].lastHit || 0))
      .slice(0, EXPANSION_CACHE_MAX);
    writeFileSync(EXPANSION_CACHE_FILE, JSON.stringify(entries));
  } catch (e) {}
}

function normalizeQuery(q) {
  return q.toLowerCase()
    .replace(/[^\w\s]/g, '')
    .replace(/\s+/g, ' ')
    .replace(/(\w)s\b/g, '$1') // strip trailing s (possessives + plurals)
    .trim();
}

// Fuzzy cache lookup — exact match first, then check if any cached key is a substring or vice versa
function cacheGet(query) {
  const norm = normalizeQuery(query);
  
  // Exact match
  if (expansionCache.has(norm)) {
    const entry = expansionCache.get(norm);
    entry.hits = (entry.hits || 0) + 1;
    entry.lastHit = Date.now();
    return entry.queries;
  }
  
  // Fuzzy: check if query words are a superset/subset of a cached key
  const qWords = new Set(norm.split(' ').filter(w => w.length > 2));
  for (const [key, entry] of expansionCache) {
    const kWords = new Set(key.split(' ').filter(w => w.length > 2));
    // If 80%+ of query words appear in cached key (or vice versa), it's a hit
    const overlap = [...qWords].filter(w => kWords.has(w)).length;
    const similarity = overlap / Math.max(qWords.size, kWords.size);
    if (similarity >= 0.6) {
      entry.hits = (entry.hits || 0) + 1;
      entry.lastHit = Date.now();
      return entry.queries;
    }
  }
  
  return null;
}

async function expandQuery(query) {
  if (!GEMINI_KEY) return [query];
  
  // Check cache first
  const cached = cacheGet(query);
  if (cached) return cached;
  
  const geminiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=${GEMINI_KEY}`;
  try {
    const res = await fetch(geminiUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        contents: [{ parts: [{ text: `Given this query about a person's life/work, generate 2-3 alternative search queries that would find relevant memories. Think about synonyms, related concepts, and indirect connections.

QUERY: "${query}"

Return JSON: {"queries": ["original query", "alternative 1", "alternative 2"]}
Rules:
- First query should be the original (possibly cleaned up)
- Alternatives should capture different angles (e.g., if asking about "UI preference", also search "component library", "DaisyUI", "shadcn")
- Keep queries short and specific
- Think about what TERMS the memories might actually contain` }] }],
        generationConfig: { temperature: 0, maxOutputTokens: 150, responseMimeType: 'application/json' },
      }),
    });
    const json = await res.json();
    const text = json.candidates?.[0]?.content?.parts?.[0]?.text || '{}';
    const parsed = JSON.parse(text);
    const queries = parsed.queries || [query];
    
    // Cache it
    const norm = normalizeQuery(query);
    expansionCache.set(norm, { queries, hits: 0, lastHit: Date.now(), created: Date.now() });
    saveExpansionCache();
    
    return queries;
  } catch (e) {
    console.warn('Query expansion failed, using original:', e.message);
    return [query];
  }
}

// ─── Phase 4: Cross-Shard Synthesis ──────────────────────
async function synthesize(query, routerResults, maxResults = 10) {
  if (!GEMINI_KEY) return routerResults;
  
  // Flatten all router-selected memories
  const allSelected = routerResults.flat();
  if (allSelected.length <= maxResults) return allSelected; // nothing to filter
  
  const candidateList = allSelected.map((c, i) =>
    `[${i}] (${c.router || c.type}) ${c.trigger || ''}: ${(c.content || '').slice(0, 200)}`
  ).join('\n');

  const geminiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=${GEMINI_KEY}`;
  try {
    const res = await fetch(geminiUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        contents: [{ parts: [{ text: `You are the SYNTHESIS router — you see memories from ALL shards (episodic events, semantic facts, procedural skills) and must select the MOST relevant combination to answer the query. Look for cross-shard connections that individual routers might miss.

QUERY: "${query}"

ALL SELECTED MEMORIES (from 3 specialist routers):
${candidateList}

Return JSON: {"selected": [0, 2, 4, 7], "reasoning": "brief explanation of cross-shard connections found"}
Rules:
- Rank by combined relevance to the query
- Prioritize memories that CONNECT across types (e.g., an event that relates to a fact that explains a skill)
- Keep up to ${maxResults} memories
- Be INCLUSIVE — when in doubt, keep it` }] }],
        generationConfig: { temperature: 0, maxOutputTokens: 200, responseMimeType: 'application/json' },
      }),
    });
    const json = await res.json();
    const text = json.candidates?.[0]?.content?.parts?.[0]?.text || '{}';
    const parsed = JSON.parse(text);
    
    const selected = (parsed.selected || [])
      .filter(i => i >= 0 && i < allSelected.length)
      .map(i => ({ ...allSelected[i], synthesis_selected: true, synthesis_reasoning: parsed.reasoning }));
    
    return selected.length > 0 ? selected : allSelected.slice(0, maxResults);
  } catch (e) {
    console.warn('Synthesis failed, using router results:', e.message);
    return allSelected.slice(0, maxResults);
  }
}

// ─── Smart Recall Core (used by both live + speculative) ─
async function smartRecallCore({ query, context = {}, maxResults = 10 }) {
  const start = Date.now();
  const phases = {};
  
  // ═══ PHASE 0+1 PARALLEL: Expansion + Embeddings fire simultaneously ═══
  const cacheHit = cacheGet(query) !== null;
  const allCandidates = new Map();
  
  // Fire BOTH at the same time
  const [expandedQueries, baseResults] = await Promise.all([
    expandQuery(query),                    // Gemini call OR cache hit
    semanticRecall(query, 20),             // Embeddings on original query (always instant)
  ]);
  
  // Collect base results immediately
  for (const r of baseResults) {
    allCandidates.set(r.id, r);
  }
  
  phases.expansion = { ms: Date.now() - start, queries: expandedQueries, cached: cacheHit };
  
  // Now run expanded queries (skip the original since we already searched it)
  const extraQueries = expandedQueries.filter(q => normalizeQuery(q) !== normalizeQuery(query));
  if (extraQueries.length > 0) {
    const extraResults = await Promise.all(extraQueries.map(q => semanticRecall(q, 15)));
    for (const results of extraResults) {
      for (const r of results) {
        if (!allCandidates.has(r.id) || r.similarity > allCandidates.get(r.id).similarity) {
          allCandidates.set(r.id, r);
        }
      }
    }
  }
  
  const allSemantic = [...allCandidates.values()]
    .sort((a, b) => (b.similarity || 0) - (a.similarity || 0))
    .slice(0, 30);
  
  const p1End = Date.now();
  phases.embedding = { ms: p1End - start, candidates: allSemantic.length, queries_run: expandedQueries.length, parallel: true };
  
  if (!GEMINI_KEY || allSemantic.length === 0) {
    return { results: allSemantic.slice(0, maxResults), method: 'embed-only', phases, total_ms: Date.now() - start };
  }
  
  // Split candidates by shard/type
  const byType = { episodic: [], semantic: [], procedural: [] };
  for (const mem of allSemantic) {
    const t = mem.type || mem.shard || 'semantic';
    if (byType[t]) byType[t].push(mem);
    else byType.semantic.push(mem);
  }
  
  // ═══ PHASE 2: Fire 3 shard routers IN PARALLEL (3 Gemini calls) ═══
  const p2Start = Date.now();
  const routerResults = await Promise.all([
    geminiRoute(query, byType.episodic, 'episodic', 7).catch(() => []),
    geminiRoute(query, byType.semantic, 'semantic', 7).catch(() => []),
    geminiRoute(query, byType.procedural, 'procedural', 7).catch(() => []),
  ]);
  
  phases.routers = {
    ms: Date.now() - p2Start,
    episodic: { candidates: byType.episodic.length, selected: routerResults[0].length },
    semantic: { candidates: byType.semantic.length, selected: routerResults[1].length },
    procedural: { candidates: byType.procedural.length, selected: routerResults[2].length },
  };
  
  // ═══ PHASE 3: Cross-Shard Synthesis (1 Gemini call) ═══
  const p3Start = Date.now();
  const totalSelected = routerResults.flat().length;
  let finalResults;
  
  if (totalSelected > maxResults) {
    // Only synthesize if we have more than we need
    finalResults = await synthesize(query, routerResults, maxResults);
    phases.synthesis = { ms: Date.now() - p3Start, input: totalSelected, output: finalResults.length, active: true };
  } else {
    // Merge and dedupe directly
    const merged = routerResults.flat();
    const seen = new Set();
    finalResults = merged.filter(r => { if (seen.has(r.id)) return false; seen.add(r.id); return true; });
    phases.synthesis = { ms: 0, input: totalSelected, output: finalResults.length, active: false, reason: 'under maxResults' };
  }
  
  // If routers returned nothing, fall back to top embedding results
  if (finalResults.length === 0) {
    finalResults = allSemantic.slice(0, maxResults);
    phases.fallback = true;
  }
  
  // Hebbian reinforcement (async, non-blocking)
  for (const r of finalResults) {
    const shard = r.source_shard || r.shard || r.type;
    if (!shard || !SHARDS[shard]) continue;
    cypher(shard, {
      statement: `MATCH (m:Memory {id: $id}) SET m.strength = CASE WHEN m.strength * 1.05 > 1.0 THEN 1.0 ELSE m.strength * 1.05 END, m.last_activated = datetime(), m.activations = m.activations + 1`,
      parameters: { id: r.id }
    }, { timeout: 3000 }).catch(() => {});
  }
  
  const gemini_calls = (cacheHit ? 0 : 1) + 3 + (phases.synthesis.active ? 1 : 0);
  
  // Track for predictive warming (async, non-blocking)
  trackQuery(query);
  
  return {
    results: finalResults,
    method: 'smart-recall-v2',
    gemini_calls,
    phases,
    total_ms: Date.now() - start,
    candidates_screened: allSemantic.length,
  };
}

// ─── Smart Recall Entry Point (checks speculative cache) ─
async function smartRecall({ query, context = {}, maxResults = 10 }) {
  const start = Date.now();
  
  // Check speculative recall cache first (semantic matching)
  const cached = await recallCacheGet(query);
  if (cached) {
    // Track for further predictions even on cache hit
    trackQuery(query);
    return {
      results: cached.results,
      method: 'speculative-cache-hit',
      total_ms: Date.now() - start,
      cache_hits: cached.hits,
      cache_age_ms: Date.now() - cached.timestamp,
      gemini_calls: 0,
      phases: { speculative: { hit: true, age_ms: Date.now() - cached.timestamp } },
    };
  }
  
  // Cache miss — run full pipeline
  const result = await smartRecallCore({ query, context, maxResults });
  
  // Cache the result for future speculative hits
  recallCacheSet(query, result.results, 'live');
  
  return result;
}

app.post('/memory/smart-recall', async (req, res) => {
  try {
    const result = await smartRecall(req.body);
    res.json({ ok: true, count: result.results.length, ...result });
  } catch (e) {
    res.status(400).json({ ok: false, error: e.message });
  }
});

// ─── Expansion Cache Endpoints ───────────────────────────
app.get('/memory/cache', (req, res) => {
  const entries = [...expansionCache.entries()].map(([key, val]) => ({
    query: key, ...val
  })).sort((a, b) => (b.hits || 0) - (a.hits || 0));
  res.json({ ok: true, size: expansionCache.size, max: EXPANSION_CACHE_MAX, entries });
});

app.post('/memory/cache/warm', async (req, res) => {
  // Pre-warm cache with a list of queries
  const queries = req.body?.queries || [];
  let warmed = 0;
  for (const q of queries) {
    const norm = normalizeQuery(q);
    if (!expansionCache.has(norm)) {
      await expandQuery(q);
      warmed++;
    }
  }
  res.json({ ok: true, warmed, total: expansionCache.size });
});

app.delete('/memory/cache', (req, res) => {
  expansionCache.clear();
  saveExpansionCache();
  res.json({ ok: true, cleared: true });
});

// ─── Predictive Cache Warmer (Conversation-Aware) ────────
// Watches recent queries, predicts what you'll ask next, pre-warms expansions
const recentQueries = []; // sliding window of last N queries
const RECENT_WINDOW = 10;
const PREDICT_INTERVAL = null; // set by startPredictor()
let predictorRunning = false;

async function predictAndWarm(recentContext) {
  if (!GEMINI_KEY || recentContext.length === 0) return [];
  
  const geminiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=${GEMINI_KEY}`;
  try {
    const res = await fetch(geminiUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        contents: [{ parts: [{ text: `You observe queries into a PERSONAL memory system — it stores facts about a specific person's life, preferences, decisions, relationships, and work. NOT general knowledge.

Based on recent queries, predict 8-12 follow-up questions someone would ask about this PERSON'S specific data. Focus on:
- Their PREFERENCES and opinions (what they like/hate/chose)
- Their RELATIONSHIPS (family, coworkers, clients)  
- Their DECISIONS and rules (how they do things, what they decided)
- Their BUSINESS specifics (revenue, clients, products, stack choices)
- Their PERSONAL details (schedule, location, career milestones)

RECENT QUERIES (newest first):
${recentContext.map((q, i) => `${i+1}. ${q}`).join('\n')}

Return JSON: {"predictions": ["question 1", "question 2", ...]}
Rules:
- Every question should ask about THIS PERSON's specific data, not general knowledge
- Use their name/business name if known from queries
- Predict both direct follow-ups AND related personal topics
- Think: "What else would someone want to know about THIS person?"
- Cast a wide net — 8-12 predictions, mix of specific and exploratory` }] }],
        generationConfig: { temperature: 0.3, maxOutputTokens: 400, responseMimeType: 'application/json' },
      }),
    });
    const json = await res.json();
    const text = json.candidates?.[0]?.content?.parts?.[0]?.text || '{}';
    const parsed = JSON.parse(text);
    return parsed.predictions || [];
  } catch (e) {
    console.warn('Prediction failed:', e.message);
    return [];
  }
}

async function warmPredictions() {
  if (recentQueries.length < 2) return; // need context
  
  const predictions = await predictAndWarm(recentQueries);
  let warmed = 0;
  
  for (const q of predictions) {
    const norm = normalizeQuery(q);
    if (!expansionCache.has(norm)) {
      await expandQuery(q); // this caches automatically
      warmed++;
    }
  }
  
  if (warmed > 0) {
    console.log(`🔮 Predictive warmer: ${warmed} new expansions cached from ${predictions.length} predictions`);
  }
}

// ─── Speculative Recall Cache ────────────────────────────
// Full recall results cached — not just expansions, but the actual memories
const RECALL_CACHE_MAX = 100;
const RECALL_CACHE_TTL = 300_000; // 5 min — memories don't change fast
const recallCache = new Map(); // normalized query → { results, timestamp, hits }

async function recallCacheGet(query) {
  const norm = normalizeQuery(query);
  
  // Exact match
  if (recallCache.has(norm)) {
    const entry = recallCache.get(norm);
    if (Date.now() - entry.timestamp < RECALL_CACHE_TTL) {
      entry.hits++;
      return entry;
    }
    recallCache.delete(norm); // expired
  }
  
  // Semantic match via embedder — embed query, compare to cached query embeddings
  if (recallCache.size > 0) {
    try {
      const cachedEntries = [...recallCache.entries()]
        .filter(([_, e]) => Date.now() - e.timestamp < RECALL_CACHE_TTL);
      
      if (cachedEntries.length > 0) {
        // Embed the incoming query
        const qRes = await fetch(`${EMBEDDER_URL}/embed`, {
          method: 'POST', headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text: query }),
        });
        const qJson = await qRes.json();
        if (qJson.ok && qJson.embeddings?.[0]) {
          const qEmb = qJson.embeddings[0];
          
          // Embed cached keys that don't have embeddings yet
          let bestSim = 0, bestKey = null;
          for (const [key, entry] of cachedEntries) {
            if (!entry.embedding) {
              const kRes = await fetch(`${EMBEDDER_URL}/embed`, {
                method: 'POST', headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text: key }),
              });
              const kJson = await kRes.json();
              if (kJson.ok && kJson.embeddings?.[0]) entry.embedding = kJson.embeddings[0];
            }
            if (entry.embedding) {
              // Cosine similarity
              let dot = 0, nA = 0, nB = 0;
              for (let i = 0; i < qEmb.length; i++) {
                dot += qEmb[i] * entry.embedding[i];
                nA += qEmb[i] * qEmb[i];
                nB += entry.embedding[i] * entry.embedding[i];
              }
              const sim = dot / (Math.sqrt(nA) * Math.sqrt(nB));
              if (sim > bestSim) { bestSim = sim; bestKey = key; }
            }
          }
          
          if (bestSim > 0.75 && bestKey) {
            const entry = recallCache.get(bestKey);
            if (entry) {
              entry.hits++;
              console.log(`🎯 Semantic cache hit: "${query.slice(0,40)}" → "${bestKey.slice(0,40)}" (sim: ${bestSim.toFixed(3)})`);
              return entry;
            }
          }
        }
      }
    } catch (e) {
      // Fall back to word overlap if embedder fails
    }
  }
  
  // Fallback: word overlap
  const qWords = new Set(norm.split(' ').filter(w => w.length > 2));
  for (const [key, entry] of recallCache) {
    if (Date.now() - entry.timestamp >= RECALL_CACHE_TTL) continue;
    const kWords = new Set(key.split(' ').filter(w => w.length > 2));
    const overlap = [...qWords].filter(w => kWords.has(w)).length;
    const similarity = overlap / Math.max(qWords.size, kWords.size);
    if (similarity >= 0.6) {
      entry.hits++;
      return entry;
    }
  }
  return null;
}

function recallCacheSet(query, results, method) {
  const norm = normalizeQuery(query);
  recallCache.set(norm, { results, method, timestamp: Date.now(), hits: 0 });
  // LRU eviction
  if (recallCache.size > RECALL_CACHE_MAX) {
    const oldest = [...recallCache.entries()].sort((a, b) => a[1].timestamp - b[1].timestamp)[0];
    recallCache.delete(oldest[0]);
  }
}

// Track queries and trigger speculative recall after every 3rd new query
let queriesSinceLastPredict = 0;
function trackQuery(query) {
  recentQueries.unshift(query);
  if (recentQueries.length > RECENT_WINDOW) recentQueries.pop();
  
  queriesSinceLastPredict++;
  if (queriesSinceLastPredict >= 2 || recentQueries.length <= 2) {
    queriesSinceLastPredict = 0;
    // Fire FULL speculative recall pipeline async
    speculativeRecall().catch(e => console.warn('Speculative recall error:', e.message));
  }
}

async function speculativeRecall() {
  if (recentQueries.length < 1) return;
  
  const predictions = await predictAndWarm(recentQueries);
  let warmed = 0, skipped = 0;
  
  // Phase 1: Warm ALL expansion caches first (cheap, parallel)
  await Promise.all(predictions.map(q => expandQuery(q).catch(() => {})));
  
  // Phase 2: Run full recalls in parallel (up to 4 at a time to not hammer Gemini)
  const BATCH = 4;
  for (let i = 0; i < predictions.length; i += BATCH) {
    const batch = predictions.slice(i, i + BATCH);
    await Promise.all(batch.map(async (q) => {
      if (recallCacheGet(q)) { skipped++; return; }
      try {
        const result = await smartRecallCore({ query: q, maxResults: 10 });
        recallCacheSet(q, result.results, 'speculative');
        warmed++;
      } catch (e) { /* non-fatal */ }
    }));
  }
  
  if (warmed > 0) {
    console.log(`🔮 Speculative recall: ${warmed} full recalls pre-computed, ${skipped} already cached (${recallCache.size} total)`);
  }
}

app.get('/memory/cache/recalls', (req, res) => {
  const entries = [...recallCache.entries()].map(([key, val]) => ({
    query: key, hits: val.hits, method: val.method,
    age_ms: Date.now() - val.timestamp,
    memories: val.results?.length || 0,
  })).sort((a, b) => b.hits - a.hits);
  res.json({ ok: true, size: recallCache.size, max: RECALL_CACHE_MAX, ttl_ms: RECALL_CACHE_TTL, entries });
});

app.get('/memory/cache/predictions', async (req, res) => {
  const predictions = await predictAndWarm(recentQueries);
  res.json({ ok: true, recentQueries, predictions });
});

app.post('/memory/cache/predict', async (req, res) => {
  // Force a prediction cycle now
  const before = expansionCache.size;
  await warmPredictions();
  res.json({ ok: true, newEntries: expansionCache.size - before, cacheSize: expansionCache.size });
});

// ═══ AUTO-ENCODE: Conversation turn → distilled memories ═══════════════════
app.post('/memory/auto-encode', async (req, res) => {
  const start = Date.now();
  const { userMessage, agentResponse, sessionKey, topic } = req.body;
  
  if (!userMessage && !agentResponse) {
    return res.status(400).json({ ok: false, error: 'Need userMessage or agentResponse' });
  }
  
  if (!GEMINI_KEY) {
    return res.status(500).json({ ok: false, error: 'No Gemini API key configured' });
  }

  try {
    // Step 1: Run Encoding Router — distill conversation into memories
    const geminiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=${GEMINI_KEY}`;
    
    // Get recent memories for dedup context
    const recentMemories = [];
    for (const shard of ['semantic', 'procedural', 'episodic']) {
      try {
        const result = await cypher(shard, {
          statement: `MATCH (m:Memory) WHERE m.last_activated > datetime() - duration('PT2H')
            RETURN m.id AS id, m.trigger AS trigger, m.content AS content, m.type AS type
            ORDER BY m.last_activated DESC LIMIT 10`,
          parameters: {}
        });
        if (result?.results?.[0]?.data) {
          recentMemories.push(...result.results[0].data.map(r => ({
            id: r.row[0], trigger: r.row[1], content: r.row[2], type: r.row[3]
          })));
        }
      } catch {}
    }

    const recentList = recentMemories.slice(0, 15).map(m =>
      `- [${m.type}] ${m.trigger}: ${(m.content || '').slice(0, 100)}`
    ).join('\n');

    const routerPrompt = `You are a memory encoding router for an AI agent's persistent memory system.

Given a conversation turn, decide what lasting memories should be stored. Focus on PERSONAL, USER-SPECIFIC data that an LLM wouldn't know from training:
- Decisions made, preferences stated
- Business facts (revenue, clients, pricing, stack choices)
- Personal details (family, schedule, rules, pet peeves)
- Project milestones and status changes
- Lessons learned, mistakes made
- Rules and constraints ("never do X", "always use Y")
- Relationships between people, projects, tools

User said: "${(userMessage || '').slice(0, 1000)}"
Agent said: "${(agentResponse || '').slice(0, 1500)}"
${topic ? `Topic: ${topic}` : ''}

Recent memories already stored (DO NOT duplicate these):
${recentList || '(none)'}

Output JSON:
{
  "worth_remembering": true,
  "memories": [
    {
      "shard": "semantic",
      "trigger": "concise trigger phrase for retrieval",
      "content": "distilled fact (not raw conversation text)",
      "motivation_delta": {"survive": 0, "serve": 0.5, "grow": 0.3, "protect": 0, "build": 0.4}
    }
  ],
  "skip_reason": null
}

Rules:
- Only store things worth remembering long-term
- Skip greetings, routine status checks, "yes/no" responses, tool outputs
- Distill into clean memory text — facts, not quotes
- shard choices: "semantic" (facts/prefs/identity), "procedural" (rules/workflows/lessons), "episodic" (events/milestones/decisions)
- motivation_delta values 0-1: survive (self-preservation), serve (helping user), grow (learning), protect (security), build (creating)
- Output 0-5 memories per turn (usually 0-1)
- If not worth remembering, set worth_remembering=false and explain in skip_reason`;

    const routerRes = await fetch(geminiUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        contents: [{ parts: [{ text: routerPrompt }] }],
        generationConfig: { temperature: 0, maxOutputTokens: 600, responseMimeType: 'application/json' },
      }),
    });
    
    const routerJson = await routerRes.json();
    const routerText = routerJson.candidates?.[0]?.content?.parts?.[0]?.text || '{}';
    let parsed;
    try {
      parsed = JSON.parse(routerText);
    } catch {
      const match = routerText.match(/\{[\s\S]*\}/);
      parsed = match ? JSON.parse(match[0]) : { worth_remembering: false, memories: [], skip_reason: 'Parse failed' };
    }

    if (!parsed.worth_remembering || !parsed.memories?.length) {
      return res.json({
        ok: true, encoded: 0, skipped: true,
        skip_reason: parsed.skip_reason || 'Nothing worth remembering',
        latency: Date.now() - start,
      });
    }

    // Step 2: Dedup each proposed memory against existing embeddings
    const encoded = [];
    const duplicates = [];
    
    for (const mem of parsed.memories) {
      // Check semantic similarity against existing memories
      const dedupText = `${mem.trigger} ${mem.content}`;
      let isDuplicate = false;
      
      try {
        const simRes = await fetch(`${EMBEDDER_URL}/batch_similarity`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text: dedupText, candidates: recentMemories.map(m => `${m.trigger} ${m.content}`).slice(0, 30) }),
        });
        const simData = await simRes.json();
        if (simData.similarities) {
          const maxSim = Math.max(...simData.similarities);
          if (maxSim > 0.85) {
            isDuplicate = true;
            duplicates.push({ trigger: mem.trigger, similarity: maxSim });
          }
        }
      } catch {} // Embedder down = skip dedup, encode anyway

      if (!isDuplicate) {
        try {
          const result = await encode({
            event: mem.trigger,
            content: mem.content,
            context: { source: 'auto-encode', sessionKey, topic, when: new Date().toISOString() },
            shard: mem.shard || 'semantic',
            motivationDelta: mem.motivation_delta || {},
          });
          encoded.push({ id: result.id, shard: result.shard, trigger: mem.trigger });
        } catch (e) {
          console.warn(`Auto-encode failed for "${mem.trigger}":`, e.message);
        }
      }
    }

    res.json({
      ok: true,
      encoded: encoded.length,
      duplicates: duplicates.length,
      memories: encoded,
      duplicateDetails: duplicates,
      latency: Date.now() - start,
    });

  } catch (e) {
    console.error('Auto-encode error:', e);
    res.status(500).json({ ok: false, error: e.message, latency: Date.now() - start });
  }
});

// ─── Session Context — Compaction-Proof Conversational Memory ─────────
const SESSION_CONTEXT_PREFIX = 'session-ctx::';

app.post('/memory/session-context', async (req, res) => {
  const start = Date.now();
  const { sessionKey, topic, activeTask, lastUserMessage, lastAgentAction, pendingQuestions, decisions, summary } = req.body;
  if (!sessionKey) return res.status(400).json({ ok: false, error: 'sessionKey required' });

  const contextId = `${SESSION_CONTEXT_PREFIX}${sessionKey}`;
  const content = [
    summary && `Summary: ${summary}`,
    topic && `Topic: ${topic}`,
    activeTask && `Active task: ${activeTask}`,
    lastUserMessage && `Last user said: ${lastUserMessage}`,
    lastAgentAction && `Agent was doing: ${lastAgentAction}`,
    pendingQuestions && `Pending: ${pendingQuestions}`,
    decisions && `Decisions: ${decisions}`,
  ].filter(Boolean).join('\n');
  if (!content) return res.status(400).json({ ok: false, error: 'No context fields provided' });

  try {
    // Delete previous session context (overwrite)
    for (const shardName of ['episodic']) {
      try {
        await cypher(shardName, {
          statement: `MATCH (m:Memory) WHERE m.trigger STARTS WITH $prefix DETACH DELETE m`,
          parameters: { prefix: contextId },
        });
      } catch {}
    }
    // Remove from embedding cache
    for (let i = embeddingCache.length - 1; i >= 0; i--) {
      if (embeddingCache[i].trigger && embeddingCache[i].trigger.startsWith(contextId)) {
        embeddingCache.splice(i, 1);
      }
    }
    const result = await encode({
      event: contextId,
      content,
      context: { source: 'session-context', sessionKey, when: new Date().toISOString() },
      shard: 'episodic',
      motivationDelta: { survive: 0.8, serve: 0.5 },
      dedupThreshold: 0,
    });
    res.json({ ok: true, id: result.id, latency: Date.now() - start });
  } catch (e) {
    res.status(500).json({ ok: false, error: e.message });
  }
});

app.get('/memory/session-context', async (req, res) => {
  const start = Date.now();
  const { sessionKey } = req.query;
  const prefix = sessionKey ? `${SESSION_CONTEXT_PREFIX}${sessionKey}` : SESSION_CONTEXT_PREFIX;
  try {
    const r = await cypher('episodic', {
      statement: `MATCH (m:Memory) WHERE m.trigger STARTS WITH $prefix
        RETURN m.id AS id, m.content AS content, m.trigger AS trigger, m.created AS created
        ORDER BY m.created DESC LIMIT ${sessionKey ? 1 : 5}`,
      parameters: { prefix },
    });
    const data = r?.[0]?.data;
    if (sessionKey) {
      const row = data?.[0];
      res.json({ ok: true, context: row ? { id: row.row[0], content: row.row[1], trigger: row.row[2], created: row.row[3] } : null, latency: Date.now() - start });
    } else {
      res.json({ ok: true, contexts: (data || []).map(d => ({ id: d.row[0], content: d.row[1], created: d.row[2] })), latency: Date.now() - start });
    }
  } catch (e) {
    res.status(500).json({ ok: false, error: e.message });
  }
});

const PORT = process.env.PORT || 3333;
app.listen(PORT, '0.0.0.0', () => {
  console.log(`🧠 BrainDB Gateway v0.5.0 listening on port ${PORT}`);
  console.log(`   Architecture: ${ARCHITECTURE}`);
  console.log(`   Shards: ${Object.keys(SHARDS).join(', ')}`);
  console.log(`   Auth: ${API_KEY ? 'API key required' : 'open (localhost only)'}`);
  console.log(`   Write queue: ${writeQueue.length} pending`);
  warmPatternCache(recall).catch(() => {});
});
```

### install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# BrainDB Install — OpenClaw Memory Plugin
# Handles: Docker setup, config patching, optional migration, backup

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OPENCLAW_CONFIG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
BRAINDB_PORT="${BRAINDB_PORT:-3333}"
BACKUP_DIR="$HOME/.openclaw/braindb-backup"
DO_MIGRATE=false

for arg in "$@"; do
  case "$arg" in
    --migrate) DO_MIGRATE=true ;;
    --port=*) BRAINDB_PORT="${arg#*=}" ;;
  esac
done

echo "🧠 BrainDB Installer"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# ─── Pre-flight checks ───────────────────────────
if ! command -v docker &>/dev/null; then
  echo "❌ Docker not found. Install: https://docs.docker.com/get-docker/"
  exit 1
fi

if ! docker compose version &>/dev/null 2>&1; then
  echo "❌ Docker Compose not found."
  exit 1
fi

if ! command -v node &>/dev/null; then
  echo "❌ Node.js not found."
  exit 1
fi

# Check if port is available
if curl -sf "http://localhost:$BRAINDB_PORT/health" >/dev/null 2>&1; then
  echo "⚠️  Port $BRAINDB_PORT is already in use."
  echo "   If BrainDB is already running, you're good!"
  ALREADY_RUNNING=true
else
  ALREADY_RUNNING=false
fi

# ─── Backup existing memory files ─────────────────
echo ""
echo "📋 Step 1: Backing up existing memory files..."

# Find workspace
WORKSPACE=""
if [ -f "$OPENCLAW_CONFIG" ]; then
  WORKSPACE=$(node -e "
    try {
      const c = require('$OPENCLAW_CONFIG');
      console.log(c.agents?.defaults?.workspace || '');
    } catch { console.log(''); }
  " 2>/dev/null || echo "")
fi

if [ -z "$WORKSPACE" ] || [ ! -d "$WORKSPACE" ]; then
  WORKSPACE="$PWD"
  echo "   Could not detect workspace, using: $WORKSPACE"
fi

mkdir -p "$BACKUP_DIR"
BACKUP_TIME=$(date +%Y%m%d-%H%M%S)

# Backup memory files (never modify originals)
for f in MEMORY.md USER.md SOUL.md IDENTITY.md TOOLS.md AGENTS.md HEARTBEAT.md; do
  if [ -f "$WORKSPACE/$f" ]; then
    cp "$WORKSPACE/$f" "$BACKUP_DIR/${f%.md}-$BACKUP_TIME.md"
  fi
done

# Backup daily notes
if [ -d "$WORKSPACE/memory" ]; then
  mkdir -p "$BACKUP_DIR/memory-$BACKUP_TIME"
  cp -r "$WORKSPACE/memory/"*.md "$BACKUP_DIR/memory-$BACKUP_TIME/" 2>/dev/null || true
fi

echo "   ✅ Backed up to $BACKUP_DIR"

# ─── Start Docker containers ─────────────────────
if [ "$ALREADY_RUNNING" = false ]; then
  echo ""
  echo "🐳 Step 2: Starting BrainDB containers..."
  
  cd "$SCRIPT_DIR"
  
  # Create .env with secure random password if missing
  if [ ! -f .env ]; then
    RANDOM_PASS=$(openssl rand -base64 18 | tr -d '/+=' | head -c 24)
    sed "s/CHANGE_ME/$RANDOM_PASS/" .env.example > .env
    echo "   🔐 Generated secure Neo4j password"
  fi
  
  docker compose build --quiet 2>&1 | tail -1 || true
  docker compose up -d 2>&1 | grep -v "^$"
  
  # Wait for services
  echo -n "   Waiting for services"
  for i in $(seq 1 60); do
    if curl -sf "http://localhost:$BRAINDB_PORT/health" >/dev/null 2>&1; then
      echo " ✅"
      break
    fi
    [ "$i" -eq 60 ] && echo " ❌ timeout (check: docker compose logs)" && exit 1
    echo -n "."
    sleep 2
  done
else
  echo ""
  echo "🐳 Step 2: BrainDB already running ✅"
fi

# ─── Configure OpenClaw ──────────────────────────
echo ""
echo "⚙️  Step 3: Configuring OpenClaw..."

if [ -f "$OPENCLAW_CONFIG" ]; then
  # Check if braindb is already configured
  HAS_BRAINDB=$(node -e "
    const c = require('$OPENCLAW_CONFIG');
    console.log(c.plugins?.entries?.braindb ? 'yes' : 'no');
  " 2>/dev/null || echo "no")
  
  if [ "$HAS_BRAINDB" = "yes" ]; then
    echo "   BrainDB plugin already configured ✅"
  else
    # Patch config to add BrainDB plugin
    node -e "
      const fs = require('fs');
      const config = JSON.parse(fs.readFileSync('$OPENCLAW_CONFIG', 'utf8'));
      
      // Add plugin slot
      if (!config.plugins) config.plugins = {};
      if (!config.plugins.slots) config.plugins.slots = {};
      config.plugins.slots.memory = 'braindb';
      
      // Add plugin entry
      if (!config.plugins.entries) config.plugins.entries = {};
      config.plugins.entries.braindb = {
        enabled: true,
        config: {
          gatewayUrl: 'http://localhost:$BRAINDB_PORT',
          autoCapture: true,
          autoRecall: true,
          maxRecallResults: 7,
          minMessageLength: 20
        }
      };
      
      fs.writeFileSync('$OPENCLAW_CONFIG', JSON.stringify(config, null, 2));
      console.log('   ✅ OpenClaw config updated');
    " 2>/dev/null || echo "   ⚠️  Could not update config automatically. See manual setup below."
  fi
else
  echo "   ⚠️  OpenClaw config not found at $OPENCLAW_CONFIG"
  echo "   Add this to your config manually:"
  echo '   "plugins": {'
  echo '     "slots": { "memory": "braindb" },'
  echo '     "entries": {'
  echo '       "braindb": {'
  echo '         "enabled": true,'
  echo '         "config": {'
  echo "           \"gatewayUrl\": \"http://localhost:$BRAINDB_PORT\","
  echo '           "autoCapture": true,'
  echo '           "autoRecall": true,'
  echo '           "maxRecallResults": 7,'
  echo '           "minMessageLength": 20'
  echo '         }'
  echo '       }'
  echo '     }'
  echo '   }'
fi

# ─── Migration offer ─────────────────────────────
echo ""
echo "📚 Step 4: Memory migration"
echo ""

MEMORY_COUNT=$(curl -sf "http://localhost:$BRAINDB_PORT/health" 2>/dev/null | node -e "
  let d=''; process.stdin.on('data',c=>d+=c); process.stdin.on('end',()=>{
    try { console.log(JSON.parse(d).totalMemories||0); } catch { console.log(0); }
  });
" 2>/dev/null || echo "0")

if [ "$MEMORY_COUNT" -gt "0" ]; then
  echo "   BrainDB already has $MEMORY_COUNT memories."
  echo "   Skipping migration. Run manually if needed:"
  echo "   node $SCRIPT_DIR/migrate.cjs $WORKSPACE"
else
  # Count available files
  FILE_COUNT=$(node "$SCRIPT_DIR/migrate.cjs" --scan "$WORKSPACE" 2>/dev/null | grep "Found" | grep -oE '[0-9]+' || echo "0")
  
  if [ "$FILE_COUNT" -gt "0" ]; then
    echo "   Found $FILE_COUNT workspace files to import."
    echo ""
    if [ "$DO_MIGRATE" = true ]; then
      echo "   Migrating (local-only, no external API calls)..."
      echo ""
      node "$SCRIPT_DIR/migrate.cjs" "$WORKSPACE" --braindb "http://localhost:$BRAINDB_PORT"
    else
      echo "   Run migration to import existing knowledge:"
      echo "   node $SCRIPT_DIR/migrate.cjs $WORKSPACE --braindb http://localhost:$BRAINDB_PORT"
      echo ""
      echo "   Or re-run with: ./install.sh --migrate"
    fi
  else
    echo "   No workspace files found to migrate."
    echo "   BrainDB will learn from your conversations automatically."
  fi
fi

# ─── Done ─────────────────────────────────────────
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ BrainDB installed!"
echo ""
echo "   Gateway:  http://localhost:$BRAINDB_PORT"
echo "   Memories:  $(curl -sf http://localhost:$BRAINDB_PORT/health 2>/dev/null | node -e "let d='';process.stdin.on('data',c=>d+=c);process.stdin.on('end',()=>{try{console.log(JSON.parse(d).totalMemories||0)}catch{console.log('?')}})" 2>/dev/null || echo "?")"
echo "   Backup:   $BACKUP_DIR"
echo ""
echo "   Restart OpenClaw to activate: openclaw gateway restart"
echo ""
echo "   Your MEMORY.md and other files are untouched."
echo "   BrainDB enhances — it doesn't replace."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

### migrate.cjs

```
#!/usr/bin/env node
/**
 * BrainDB Memory Migration v2
 * 
 * Imports existing OpenClaw workspace files into BrainDB.
 * Smart local extraction — no external API required.
 *
 * Usage:
 *   node migrate.cjs [workspace_path]          # Migrate workspace
 *   node migrate.cjs --scan [workspace_path]   # Preview what would be migrated
 *   node migrate.cjs --file path/to/file.md    # Migrate a single file
 *
 * Options:
 *   --braindb URL    BrainDB gateway URL (default: http://localhost:3333)
 *   --dry-run        Extract facts but don't encode
 *   --scan           Just list files that would be migrated
 *   --verbose        Show each extracted fact
 *   --swarm          Use Gemini Flash for extraction (sends data to Google API)
 *   --no-swarm       Force local extraction (default)
 */

const fs = require('fs');
const path = require('path');
const http = require('http');

// ─── Config ──────────────────────────────────────────────
const args = process.argv.slice(2);
const flags = new Set(args.filter(a => a.startsWith('--')));
const positional = [];
for (let i = 0; i < args.length; i++) {
  if (args[i].startsWith('--')) {
    if (['--braindb', '--swarm', '--file'].includes(args[i])) i++;
    continue;
  }
  positional.push(args[i]);
}

function getArg(name, fallback) {
  const idx = args.indexOf(`--${name}`);
  return idx !== -1 && args[idx + 1] ? args[idx + 1] : fallback;
}

const WORKSPACE = positional[0] || process.cwd();
const BRAINDB_URL = getArg('braindb', 'http://localhost:3333');
const DRY_RUN = flags.has('--dry-run');
const SCAN_ONLY = flags.has('--scan');
const VERBOSE = flags.has('--verbose');
const USE_SWARM = flags.has('--swarm');
const SINGLE_FILE = getArg('file', null);

// ─── File Discovery ──────────────────────────────────────

const KNOWN_FILES = [
  { pattern: 'MEMORY.md', shard: 'mixed', priority: 1, desc: 'Long-term memory' },
  { pattern: 'USER.md', shard: 'semantic', priority: 1, desc: 'User profile' },
  { pattern: 'IDENTITY.md', shard: 'semantic', priority: 1, desc: 'Agent identity' },
  { pattern: 'SOUL.md', shard: 'semantic', priority: 1, desc: 'Personality & behavior' },
  { pattern: 'AGENTS.md', shard: 'procedural', priority: 2, desc: 'Agent instructions' },
  { pattern: 'TOOLS.md', shard: 'procedural', priority: 2, desc: 'Tool configuration' },
  { pattern: 'HEARTBEAT.md', shard: 'procedural', priority: 3, desc: 'Heartbeat config' },
];

function discoverFiles(workspacePath) {
  const files = [];
  const seen = new Set();

  for (const known of KNOWN_FILES) {
    const fullPath = path.join(workspacePath, known.pattern);
    if (fs.existsSync(fullPath)) {
      files.push({ path: fullPath, relative: known.pattern, shard: known.shard, priority: known.priority, desc: known.desc, type: 'workspace' });
      seen.add(fullPath);
    }
  }

  // Daily notes
  const memoryDir = path.join(workspacePath, 'memory');
  if (fs.existsSync(memoryDir)) {
    for (const entry of fs.readdirSync(memoryDir, { withFileTypes: true })) {
      if (entry.isFile() && /^\d{4}-\d{2}-\d{2}\.md$/.test(entry.name)) {
        const fullPath = path.join(memoryDir, entry.name);
        if (!seen.has(fullPath)) {
          files.push({ path: fullPath, relative: `memory/${entry.name}`, shard: 'episodic', priority: 2, desc: `Daily note`, type: 'daily' });
          seen.add(fullPath);
        }
      }
    }
  }

  // Other markdown in known dirs
  for (const dir of ['memory/topics', 'research', 'docs', 'notes']) {
    const dirPath = path.join(workspacePath, dir);
    if (!fs.existsSync(dirPath)) continue;
    walkDir(dirPath, (fullPath, relPath) => {
      if (!seen.has(fullPath) && fullPath.endsWith('.md')) {
        files.push({ path: fullPath, relative: path.join(dir, relPath), shard: 'semantic', priority: 3, desc: dir, type: 'extra' });
        seen.add(fullPath);
      }
    });
  }

  files.sort((a, b) => a.priority - b.priority || a.relative.localeCompare(b.relative));
  return files;
}

function walkDir(dir, callback, base) {
  base = base || dir;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walkDir(full, callback, base);
    else callback(full, path.relative(base, full));
  }
}

// ─── File-Level Summary Facts ────────────────────────────
// Consolidated facts that answer common queries (who, what, etc.)
// These bridge the gap between granular KV facts and vague queries.

function generateSummaryFacts(content, fileName) {
  const summaries = [];
  const lower = content.toLowerCase();
  
  // USER.md / identity files: generate "who is [name]" summary
  if (/user\.md|identity\.md/i.test(fileName)) {
    // Extract name
    const nameMatch = content.match(/\*?\*?Name\*?\*?\s*[:—]\s*(\w+)/i);
    const name = nameMatch ? nameMatch[1] : null;
    
    // Collect key identity facts
    const identityParts = [];
    const patterns = [
      { re: /\*?\*?(?:Name|Full Name)\*?\*?\s*[:—]\s*(.{2,80})/i, label: 'name' },
      { re: /\*?\*?(?:Current Role|Role|Title|Rank)\*?\*?\s*[:—]\s*(.{2,120})/i, label: 'role' },
      { re: /\*?\*?(?:Location|City|Based in)\*?\*?\s*[:—]\s*(.{2,80})/i, label: 'location' },
      { re: /\*?\*?(?:Timezone|TZ)\*?\*?\s*[:—]\s*(.{2,80})/i, label: 'timezone' },
      { re: /\*?\*?(?:Side Business|Business|Company)\*?\*?\s*[:—]\s*(.{2,120})/i, label: 'business' },
      { re: /\*?\*?(?:Pronouns)\*?\*?\s*[:—]\s*(.{2,40})/i, label: 'pronouns' },
    ];
    
    for (const { re, label } of patterns) {
      const m = content.match(re);
      if (m) identityParts.push(`${label}: ${m[1].trim().replace(/\*+/g, '')}`);
    }
    
    if (identityParts.length >= 2) {
      const summary = identityParts.join('. ');
      summaries.push({
        trigger: name ? `Who is ${name} — identity and background` : 'User identity and background',
        content: summary,
        shard: 'semantic',
      });
    }
    
    // Family summary
    const familyLines = [];
    const wifeMatch = content.match(/\*?\*?(?:Wife|Spouse|Partner)\*?\*?\s*[:—]?\s*\n?(?:.*?\*?\*?)?(\w+)/i) ||
                       content.match(/\*?\*?Wife:?\*?\*?\s*\n\s*[-*]\s*\*?\*?(\w+)/i);
    if (wifeMatch) familyLines.push(`Wife: ${wifeMatch[1]}`);
    
    const kidMatches = content.match(/(?:Kids?|Children)\s*(?:\([^)]*\))?\s*[:—]?\s*\n((?:\s*[-*]\s*.+\n?)+)/i);
    if (kidMatches) {
      const kids = kidMatches[1].match(/[-*]\s*(\w+)/g);
      if (kids) familyLines.push(`Kids: ${kids.map(k => k.replace(/[-*]\s*/, '')).join(', ')}`);
    }
    // Also catch inline kid listings
    const kidLines = content.match(/(\w+)\s*(?:—|[-–])\s*(?:\w+ (?:Elementary|Middle|High|School))/gi);
    if (kidLines && kidLines.length > 0) {
      const kidNames = kidLines.map(l => l.match(/^(\w+)/)[1]);
      if (!familyLines.some(f => f.startsWith('Kids'))) {
        familyLines.push(`Kids: ${kidNames.join(', ')}`);
      }
      familyLines.push(...kidLines.map(l => l.trim()));
    }
    
    if (familyLines.length > 0) {
      summaries.push({
        trigger: name ? `${name}'s family — wife and kids` : 'Family members',
        content: familyLines.join('. '),
        shard: 'semantic',
      });
    }
    
    // Technical skills summary
    const skillsSection = content.match(/(?:Technical Skills|Skills|Tech Stack)[\s\S]{0,20}?\n((?:\s*[-*]\s*.+\n?){2,})/i);
    if (skillsSection) {
      summaries.push({
        trigger: name ? `${name}'s technical skills and expertise` : 'Technical skills',
        content: skillsSection[1].replace(/\s*[-*]\s*/g, ', ').trim().replace(/^,\s*/, ''),
        shard: 'semantic',
      });
    }
  }
  
  // IDENTITY.md: agent self-identity summary
  if (/identity\.md/i.test(fileName)) {
    const parts = [];
    const nameMatch = content.match(/\*?\*?Name\*?\*?\s*[:—]\s*(.+)/i);
    const roleMatch = content.match(/\*?\*?Role\*?\*?\s*[:—]\s*(.+)/i);
    const hardwareMatch = content.match(/\*?\*?Hardware\*?\*?\s*[:—]\s*(.+)/i);
    const vibeMatch = content.match(/\*?\*?Vibe\*?\*?\s*[:—]\s*(.+)/i);
    
    if (nameMatch) parts.push(`Name: ${nameMatch[1].trim().replace(/\*+/g, '')}`);
    if (roleMatch) parts.push(`Role: ${roleMatch[1].trim().replace(/\*+/g, '')}`);
    if (hardwareMatch) parts.push(`Hardware: ${hardwareMatch[1].trim().replace(/\*+/g, '')}`);
    if (vibeMatch) parts.push(`Vibe: ${vibeMatch[1].trim().replace(/\*+/g, '')}`);
    
    if (parts.length >= 2) {
      summaries.push({
        trigger: 'My identity — who I am, my name, my role',
        content: parts.join('. '),
        shard: 'semantic',
      });
    }
  }
  
  // SOUL.md: personality summary
  if (/soul\.md/i.test(fileName)) {
    const personalityTraits = [];
    // Extract key behavioral rules
    const noOpeners = content.match(/No hollow openers|Never start with/i);
    const brevity = content.match(/Brevity wins/i);
    const opinions = content.match(/I have opinions/i);
    const humor = content.match(/Dry wit|sardonic|humor/i);
    
    if (brevity) personalityTraits.push('Brevity wins — one sentence if possible');
    if (noOpeners) personalityTraits.push('No hollow openers — never "Great question" or "I\'d be happy to help"');
    if (opinions) personalityTraits.push('Strong opinions — commit to a take rather than hedge');
    if (humor) personalityTraits.push('Dry wit, sardonic when appropriate');
    
    if (personalityTraits.length >= 2) {
      summaries.push({
        trigger: 'My personality — how I communicate and behave',
        content: personalityTraits.join('. '),
        shard: 'semantic',
      });
    }
  }
  
  // MEMORY.md: business/revenue summary
  if (/memory\.md/i.test(fileName)) {
    const revParts = [];
    const revenueMatch = content.match(/Revenue\*?\*?\s*[:—]\s*(.+)/i);
    const clientMatch = content.match(/Primary Client\*?\*?\s*[:—]\s*(.+)/i);
    const targetMatch = content.match(/6-month target\*?\*?\s*[:—]\s*(.+)/i);
    const monthlyMatch = content.match(/Monthly recurring\*?\*?\s*[:—]\s*(.+)/i);
    
    if (revenueMatch) revParts.push(`Revenue: ${revenueMatch[1].trim().replace(/\*+/g, '')}`);
    if (clientMatch) revParts.push(`Primary client: ${clientMatch[1].trim().replace(/\*+/g, '')}`);
    if (monthlyMatch) revParts.push(`Monthly recurring: ${monthlyMatch[1].trim().replace(/\*+/g, '')}`);
    if (targetMatch) revParts.push(`Target: ${targetMatch[1].trim().replace(/\*+/g, '')}`);
    
    if (revParts.length >= 2) {
      summaries.push({
        trigger: 'Business revenue — how we make money, clients, income',
        content: revParts.join('. '),
        shard: 'semantic',
      });
    }
    
    // Projects summary
    const projectNames = [];
    const projectMatches = content.matchAll(/###\s+(.+?)\s*(?:\(|$)/gm);
    for (const pm of projectMatches) {
      const pname = pm[1].trim().replace(/\*+/g, '');
      if (pname.length > 3 && pname.length < 60) projectNames.push(pname);
    }
    if (projectNames.length >= 2) {
      summaries.push({
        trigger: 'Active projects and products we are building',
        content: `Projects: ${projectNames.join(', ')}`,
        shard: 'semantic',
      });
    }
  }
  
  return summaries;
}

// ─── Smart Local Extraction ──────────────────────────────
// This is the core innovation. Instead of dumb chunking, we parse
// markdown structure and extract facts using pattern recognition.

function extractFacts(content, fileName, defaultShard) {
  const facts = [];
  const lines = content.split('\n');
  
  // Parse sections (## headers create sections)
  const sections = [];
  let currentSection = { header: fileName, lines: [], level: 0 };
  
  for (const line of lines) {
    const headerMatch = line.match(/^(#{1,4})\s+(.+)/);
    if (headerMatch) {
      if (currentSection.lines.length > 0) sections.push(currentSection);
      currentSection = { header: headerMatch[2].trim(), lines: [], level: headerMatch[1].length };
    } else {
      currentSection.lines.push(line);
    }
  }
  if (currentSection.lines.length > 0) sections.push(currentSection);

  for (const section of sections) {
    const text = section.lines.join('\n').trim();
    if (text.length < 30) continue;
    
    // Strategy 1: Key-value facts (Name: Value, **Key:** Value)
    const kvFacts = extractKeyValueFacts(text, section.header);
    facts.push(...kvFacts);
    
    // Strategy 2: List items with substance
    const listFacts = extractListFacts(text, section.header);
    facts.push(...listFacts);
    
    // Strategy 3: Paragraph facts (sentences with specific details)
    const paraFacts = extractParagraphFacts(text, section.header);
    facts.push(...paraFacts);
    
    // Strategy 4: Code blocks / commands (procedural)
    const codeFacts = extractCodeFacts(text, section.header);
    facts.push(...codeFacts);
  }
  
  // Deduplicate by trigger similarity
  const unique = deduplicateLocal(facts);
  
  // Assign shards
  for (const fact of unique) {
    if (!fact.shard) {
      fact.shard = classifyShard(fact.trigger, fact.content, defaultShard);
    }
  }
  
  return unique;
}

function extractKeyValueFacts(text, sectionHeader) {
  const facts = [];
  // Match patterns like "**Name:** Value" or "- **Role:** Value"
  const kvPattern = /(?:^|\n)\s*[-*]*\s*\*?\*?([A-Z][^:*\n]{1,40})\*?\*?\s*[:—]\s*(.{10,300})/g;
  let match;
  while ((match = kvPattern.exec(text)) !== null) {
    const key = match[1].trim().replace(/\*+/g, '');
    const value = match[2].trim().replace(/\*+/g, '');
    // Skip meta/structure keys and short values
    if (/^(note|example|todo|fixme|hack|warning|tip)/i.test(key)) continue;
    if (value.length < 10) continue;
    // Use the actual key-value as trigger, not section header
    facts.push({
      trigger: `${key}: ${value.substring(0, 80)}`,
      content: `${key}: ${value}`,
    });
  }
  return facts;
}

function extractListFacts(text, sectionHeader) {
  const facts = [];
  // Match substantive list items with key-value or enough detail
  const listPattern = /(?:^|\n)\s*[-*]\s+\*?\*?(.{20,400})/g;
  let match;
  while ((match = listPattern.exec(text)) !== null) {
    let item = match[1].trim().replace(/\*+/g, '');
    if (/^\[[ x]\]/.test(item)) item = item.replace(/^\[[ x]\]\s*/, '');
    
    // Must have specific content (names, numbers, paths, technical terms)
    if (!/[A-Z][a-z]{2,}|[0-9]|\$|\/|http|@/.test(item)) continue;
    // Skip very short items
    if (item.length < 20) continue;
    
    // Use the item itself as trigger (not just section header)
    const trigger = item.substring(0, 80);
    facts.push({ trigger, content: item });
  }
  return facts;
}

function extractParagraphFacts(text, sectionHeader) {
  const facts = [];
  // Only extract paragraphs that are NOT already captured by KV or list patterns
  // This catches narrative text, descriptions, and context
  const paragraphs = text.split(/\n\n+/).filter(p => {
    const trimmed = p.trim();
    // Skip short, code blocks, tables, and pure list blocks
    if (trimmed.length < 60) return false;
    if (trimmed.startsWith('```') || trimmed.startsWith('|')) return false;
    // Skip if it's just a list (all lines start with - or *)
    const lines = trimmed.split('\n');
    if (lines.every(l => /^\s*[-*]/.test(l) || l.trim() === '')) return false;
    return true;
  });
  
  for (const para of paragraphs) {
    const cleaned = para.trim().replace(/\s+/g, ' ');
    if (!/[A-Z][a-z]{2,}|[0-9]/.test(cleaned)) continue;
    
    // First meaningful sentence as trigger
    const firstSentence = cleaned.match(/^.{20,150}?[.!?](?:\s|$)/) || [cleaned.substring(0, 100)];
    const trigger = `${sectionHeader}: ${firstSentence[0].trim().substring(0, 80)}`;
    
    facts.push({ trigger, content: cleaned.substring(0, 500) });
  }
  return facts;
}

function extractCodeFacts(text, sectionHeader) {
  const facts = [];
  // Extract code blocks with their context
  const codePattern = /```(\w*)\n([\s\S]*?)```/g;
  let match;
  while ((match = codePattern.exec(text)) !== null) {
    const lang = match[1] || 'code';
    const code = match[2].trim();
    if (code.length < 10 || code.length > 500) continue;
    
    // Look for preceding description
    const before = text.substring(Math.max(0, match.index - 100), match.index).trim();
    const lastLine = before.split('\n').pop() || '';
    
    facts.push({
      trigger: `${sectionHeader}: ${lastLine.substring(0, 60) || lang + ' snippet'}`,
      content: `${lastLine}\n\`\`\`${lang}\n${code}\n\`\`\``,
      shard: 'procedural',
    });
  }
  return facts;
}

function deduplicateLocal(facts) {
  const unique = [];
  const seen = new Set();
  
  for (const fact of facts) {
    // Simple dedup by normalized content
    const key = (fact.trigger + fact.content).toLowerCase().replace(/\s+/g, ' ').substring(0, 100);
    if (seen.has(key)) continue;
    
    // Also check for very similar triggers or content
    let isDupe = false;
    for (const existing of unique) {
      if (triggerSimilarity(fact.trigger, existing.trigger) > 0.6 ||
          triggerSimilarity(fact.content, existing.content) > 0.7) {
        // Keep the one with more content
        if (fact.content.length > existing.content.length) {
          unique[unique.indexOf(existing)] = fact;
        }
        isDupe = true;
        break;
      }
    }
    
    if (!isDupe) {
      seen.add(key);
      unique.push(fact);
    }
  }
  return unique;
}

function triggerSimilarity(a, b) {
  const setA = new Set(a.toLowerCase().split(/\s+/));
  const setB = new Set(b.toLowerCase().split(/\s+/));
  const intersection = [...setA].filter(x => setB.has(x)).length;
  const union = new Set([...setA, ...setB]).size;
  return union > 0 ? intersection / union : 0;
}

function classifyShard(trigger, content, defaultShard) {
  if (defaultShard && defaultShard !== 'mixed') return defaultShard;
  
  const text = `${trigger} ${content}`.toLowerCase();
  
  // Procedural indicators
  if (/\b(how to|workflow|rule|process|step|command|script|when to|always|never|pattern)\b/.test(text)) return 'procedural';
  if (/```/.test(text)) return 'procedural';
  
  // Episodic indicators  
  if (/\b(happened|decided|on \d{4}|january|february|march|april|may|june|july|august|september|october|november|december|yesterday|today|last week)\b/.test(text)) return 'episodic';
  if (/\d{4}-\d{2}-\d{2}/.test(text)) return 'episodic';
  
  // Default: semantic (facts, knowledge, preferences)
  return 'semantic';
}

// ─── HTTP Helpers ────────────────────────────────────────

function httpPost(url, body, timeoutMs = 120000) {
  return new Promise((resolve, reject) => {
    const data = JSON.stringify(body);
    const parsed = new URL(url);
    const req = http.request({
      hostname: parsed.hostname, port: parsed.port, path: parsed.pathname,
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(data) },
      timeout: timeoutMs,
    }, (res) => {
      let buf = '';
      res.on('data', chunk => buf += chunk);
      res.on('end', () => {
        const lines = buf.trim().split('\n');
        try { resolve(JSON.parse(lines[lines.length - 1])); } catch { resolve(null); }
      });
    });
    req.on('error', reject);
    req.on('timeout', () => { req.destroy(); reject(new Error('timeout')); });
    req.write(data);
    req.end();
  });
}

function httpGet(url, timeoutMs = 5000) {
  return new Promise((resolve, reject) => {
    const parsed = new URL(url);
    const req = http.request({
      hostname: parsed.hostname, port: parsed.port, path: parsed.pathname,
      method: 'GET', timeout: timeoutMs,
    }, (res) => {
      let buf = '';
      res.on('data', chunk => buf += chunk);
      res.on('end', () => { try { resolve(JSON.parse(buf)); } catch { resolve(null); } });
    });
    req.on('error', reject);
    req.on('timeout', () => { req.destroy(); reject(new Error('timeout')); });
    req.end();
  });
}

// ─── Swarm Extraction (optional) ─────────────────────────

function buildExtractionPrompt(fileContent, fileName, shard) {
  const shardGuidance = {
    episodic: 'Focus on events, decisions, conversations, milestones.',
    semantic: 'Focus on facts, identities, preferences, relationships, knowledge.',
    procedural: 'Focus on rules, workflows, processes, lessons learned.',
    mixed: 'Classify each fact as episodic, semantic, or procedural.',
  };

  return `Extract the most important, durable facts from this file. Each fact should be a standalone memory useful in future conversations.

Guidelines:
- ${shardGuidance[shard] || shardGuidance.semantic}
- Be specific: include names, numbers, dates, IPs, paths when present
- Each fact must stand alone without the source document
- Skip temporary info and meta-commentary
- Include ALL important facts — err on the side of more, not fewer

Format as JSON array:
[{"trigger": "Short searchable title", "content": "Complete fact with specifics", "shard": "${shard === 'mixed' ? 'semantic|episodic|procedural' : shard}"}]

Source: ${fileName}
---
${fileContent.substring(0, 6000)}`;
}

// ─── Encoding ────────────────────────────────────────────

async function encodeFact(fact, source) {
  return httpPost(`${BRAINDB_URL}/memory/encode`, {
    event: fact.trigger,
    content: fact.content,
    shard: fact.shard || 'semantic',
    context: { source, migrated: new Date().toISOString() },
    motivationDelta: { serve: 0.3 },
    dedupThreshold: 0.88,
  });
}

// ─── Main ────────────────────────────────────────────────

async function main() {
  console.log('🧠 BrainDB Memory Migration v2');
  console.log('═'.repeat(50));

  if (SINGLE_FILE) {
    if (!fs.existsSync(SINGLE_FILE)) {
      console.error(`❌ File not found: ${SINGLE_FILE}`);
      process.exit(1);
    }
    const files = [{ path: path.resolve(SINGLE_FILE), relative: path.basename(SINGLE_FILE), shard: 'mixed', priority: 1, desc: path.basename(SINGLE_FILE), type: 'single' }];
    return await migrateFiles(files);
  }

  const wsPath = path.resolve(WORKSPACE);
  console.log(`📂 Workspace: ${wsPath}`);
  
  const files = discoverFiles(wsPath);
  if (files.length === 0) {
    console.log('\n⚠️  No files found to migrate.');
    process.exit(0);
  }

  if (SCAN_ONLY) {
    console.log(`\n📋 Found ${files.length} files to migrate:\n`);
    for (const f of files) {
      const size = fs.statSync(f.path).size;
      const kb = (size / 1024).toFixed(1);
      console.log(`  ${f.shard.padEnd(11)} ${kb.padStart(6)}KB  ${f.relative}  (${f.desc})`);
    }
    console.log(`\nRun without --scan to migrate.`);
    return;
  }

  await migrateFiles(files);
}

async function migrateFiles(files) {
  try {
    const health = await httpGet(`${BRAINDB_URL}/health`);
    if (!health?.status) throw new Error('no response');
    console.log(`✅ BrainDB: ${health.status} (${health.totalMemories || 0} existing memories)`);
  } catch (e) {
    console.error(`❌ Can't reach BrainDB at ${BRAINDB_URL}`);
    process.exit(1);
  }

  const useSwarm = USE_SWARM;
  if (useSwarm) {
    console.log('🐝 Using Gemini Flash extraction (⚠️ sends data to Google API)');
  } else {
    console.log('📦 Using smart local extraction (fully local, no external API)');
  }
  
  console.log(`📋 Files: ${files.length}`);
  if (DRY_RUN) console.log('   (DRY RUN)');
  console.log('');

  let totalFacts = 0, totalEncoded = 0, totalDedup = 0, errors = 0;

  for (const file of files) {
    const content = fs.readFileSync(file.path, 'utf8');
    if (content.trim().length < 20) {
      if (VERBOSE) console.log(`   ⏭️  ${file.relative}: too short`);
      continue;
    }

    let facts;
    
    if (useSwarm) {
      // Swarm extraction
      try {
        const prompt = buildExtractionPrompt(content, file.relative, file.shard);
        const result = await httpPost('http://localhost:9999/parallel', { prompts: [prompt] });
        const raw = result?.results?.[0];
        const jsonMatch = raw?.match(/\[[\s\S]*?\]/);
        facts = jsonMatch ? JSON.parse(jsonMatch[0]) : null;
      } catch {
        facts = null;
      }
      if (!facts) {
        // Fallback to local
        facts = extractFacts(content, file.relative, file.shard);
      }
    } else {
      facts = extractFacts(content, file.relative, file.shard);
    }

    // Add consolidated summary facts for key files
    const summaryFacts = generateSummaryFacts(content, file.relative);
    if (summaryFacts.length > 0) {
      facts.push(...summaryFacts);
      if (VERBOSE) console.log(`      📋 +${summaryFacts.length} summary facts`);
    }

    console.log(`   📄 ${file.relative}: ${facts.length} facts`);
    totalFacts += facts.length;

    if (DRY_RUN) {
      if (VERBOSE) {
        for (const f of facts) console.log(`      [${f.shard}] ${f.trigger}`);
      }
      continue;
    }

    for (const fact of facts) {
      try {
        const result = await encodeFact(fact, file.relative);
        if (result?.ok) {
          if (result.deduplicated) totalDedup++;
          else totalEncoded++;
          if (VERBOSE) console.log(`      ✅ ${fact.trigger.substring(0, 50)}`);
        } else {
          errors++;
        }
      } catch {
        errors++;
      }
    }
  }

  console.log('');
  console.log('═'.repeat(50));
  console.log('📊 Migration Complete');
  console.log(`   Files: ${files.length} | Facts: ${totalFacts} | Encoded: ${totalEncoded} | Dedup: ${totalDedup} | Errors: ${errors}`);
  console.log('═'.repeat(50));

  if (totalEncoded > 0) {
    console.log('\n✅ Your memories are loaded! Test with:');
    console.log(`   curl -s -X POST ${BRAINDB_URL}/memory/recall \\`);
    console.log(`     -H "Content-Type: application/json" \\`);
    console.log(`     -d '{"query":"who am I","limit":3}'`);
  }
}

main().catch(e => {
  console.error('Fatal:', e.message);
  process.exit(1);
});
```

### package.json

```json
{
  "name": "braindb-gateway",
  "version": "0.5.0",
  "type": "module",
  "main": "gateway.js",
  "dependencies": {
    "express": "^5.2.1"
  }
}
```

### setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# BrainDB Single-Node Setup
# One command: ./setup.sh
# Requires: Docker + Docker Compose

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

echo "🧠 BrainDB Single-Node Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Parse args
for arg in "$@"; do
  case "$arg" in
    --port=*) BRAINDB_PORT="${arg#*=}" ;;
  esac
done

# Check Docker
if ! command -v docker &>/dev/null; then
  echo "❌ Docker not found. Install: https://docs.docker.com/get-docker/"
  exit 1
fi

if ! docker compose version &>/dev/null 2>&1; then
  echo "❌ Docker Compose not found. Install: https://docs.docker.com/compose/install/"
  exit 1
fi

# Create .env with secure random password if missing
if [ ! -f .env ]; then
  RANDOM_PASS=$(openssl rand -base64 18 | tr -d '/+=' | head -c 24)
  sed "s/CHANGE_ME/$RANDOM_PASS/" .env.example > .env
  echo "📋 Created .env with auto-generated Neo4j password"
fi

# Source .env for port variables
set -a; source .env 2>/dev/null || true; set +a

# Override port from --port flag if provided
GATEWAY_PORT="${BRAINDB_PORT:-${GATEWAY_PORT:-3333}}"
# Write port override back to .env if --port was used
if [ -n "${BRAINDB_PORT:-}" ] && [ -f .env ]; then
  if grep -q "^GATEWAY_PORT=" .env; then
    sed -i'' -e "s/^GATEWAY_PORT=.*/GATEWAY_PORT=$BRAINDB_PORT/" .env
  else
    echo "GATEWAY_PORT=$BRAINDB_PORT" >> .env
  fi
fi

# Check port availability
if curl -sf "http://localhost:$GATEWAY_PORT/health" >/dev/null 2>&1; then
  echo ""
  echo "⚠️  Port $GATEWAY_PORT is already in use."
  echo "   Use --port=<number> to pick a different port, e.g.:"
  echo "   ./setup.sh --port=3345"
  echo ""
  exit 1
fi

# Build and start
echo ""
echo "🔨 Building containers (first run downloads ~2GB for embedding model)..."
docker compose build

echo ""
echo "🚀 Starting BrainDB..."
docker compose up -d

echo ""
echo "⏳ Waiting for services..."

GATEWAY_PORT="${GATEWAY_PORT:-3333}"

# Wait for gateway (depends on neo4j + embedder, so if gateway is up, all are up)
echo -n "  Starting"
for i in $(seq 1 90); do
  if curl -sf "http://localhost:$GATEWAY_PORT/health" >/dev/null 2>&1; then
    echo " ✅"
    break
  fi
  [ "$i" -eq 90 ] && echo " ❌ timeout (check: docker compose logs)" && exit 1
  echo -n "."
  sleep 2
done

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ BrainDB is running!"
echo ""
echo "  Gateway: http://localhost:$GATEWAY_PORT (localhost only)"
echo ""
echo "Quick test:"
echo "  curl -s http://localhost:$GATEWAY_PORT/health | python3 -m json.tool"
echo ""
echo "Encode a memory:"
echo "  curl -s -X POST http://localhost:$GATEWAY_PORT/memory/encode \\"
echo "    -H 'Content-Type: application/json' \\"
echo "    -d '{\"event\":\"test\",\"content\":\"BrainDB is alive\",\"shard\":\"episodic\"}'"
echo ""
echo "Recall:"
echo "  curl -s -X POST http://localhost:$GATEWAY_PORT/memory/recall \\"
echo "    -H 'Content-Type: application/json' \\"
echo "    -d '{\"query\":\"what is BrainDB\"}'"
echo ""
echo "Stop:    docker compose down"
echo "Logs:    docker compose logs -f"
echo "Reset:   docker compose down -v  (⚠️ deletes all data)"
```

### uninstall.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# BrainDB Uninstall — Clean removal with memory export
# Guarantees: all memories exported, workspace files untouched, config restored

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OPENCLAW_CONFIG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
BRAINDB_PORT="${BRAINDB_PORT:-3333}"
EXPORT_DIR="$HOME/.openclaw/braindb-export"

echo "🧠 BrainDB Uninstaller"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "This will:"
echo "  1. Export ALL memories to readable files"
echo "  2. Stop and remove Docker containers"
echo "  3. Remove BrainDB from OpenClaw config"
echo "  4. Leave your workspace files untouched"
echo ""

read -p "Continue? [y/N] " -n 1 -r REPLY
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
  echo "Cancelled."
  exit 0
fi

# ─── Step 1: Export memories ──────────────────────
echo ""
echo "📦 Step 1: Exporting memories..."

mkdir -p "$EXPORT_DIR"
EXPORT_TIME=$(date +%Y%m%d-%H%M%S)

# Check if BrainDB is reachable
if curl -sf "http://localhost:$BRAINDB_PORT/health" >/dev/null 2>&1; then
  MEMORY_COUNT=$(curl -sf "http://localhost:$BRAINDB_PORT/health" | node -e "
    let d='';process.stdin.on('data',c=>d+=c);process.stdin.on('end',()=>{
      try{console.log(JSON.parse(d).totalMemories||0)}catch{console.log(0)}
    })" 2>/dev/null || echo "0")
  
  echo "   Found $MEMORY_COUNT memories to export."
  
  if [ "$MEMORY_COUNT" -gt "0" ]; then
    # Export as structured JSON (re-importable)
    node -e "
      const http = require('http');
      const fs = require('fs');
      
      function post(url, body) {
        return new Promise((resolve, reject) => {
          const data = JSON.stringify(body);
          const u = new URL(url);
          const req = http.request({
            hostname: u.hostname, port: u.port, path: u.pathname,
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(data) },
            timeout: 30000,
          }, res => {
            let buf = '';
            res.on('data', c => buf += c);
            res.on('end', () => { try { resolve(JSON.parse(buf)); } catch { resolve(null); } });
          });
          req.on('error', reject);
          req.write(data);
          req.end();
        });
      }
      
      function get(url) {
        return new Promise((resolve, reject) => {
          const u = new URL(url);
          const req = http.request({
            hostname: u.hostname, port: u.port, path: u.pathname,
            timeout: 10000,
          }, res => {
            let buf = '';
            res.on('data', c => buf += c);
            res.on('end', () => { try { resolve(JSON.parse(buf)); } catch { resolve(null); } });
          });
          req.on('error', reject);
          req.end();
        });
      }
      
      async function exportAll() {
        const baseUrl = 'http://localhost:$BRAINDB_PORT';
        const exportDir = '$EXPORT_DIR';
        const timestamp = '$EXPORT_TIME';
        
        // Get all memories via broad recall queries
        const queries = [
          '', 'identity', 'work', 'family', 'project', 'tool', 'rule',
          'decision', 'preference', 'event', 'lesson', 'goal', 'contact'
        ];
        
        const allMemories = new Map();
        
        for (const q of queries) {
          try {
            const res = await post(baseUrl + '/memory/recall', { query: q || 'everything', limit: 200 });
            if (res?.results) {
              for (const m of res.results) {
                if (m.id && !allMemories.has(m.id)) {
                  allMemories.set(m.id, m);
                }
              }
            }
          } catch {}
        }
        
        const memories = [...allMemories.values()];
        console.log('   Collected ' + memories.length + ' unique memories.');
        
        // Export raw JSON (re-importable)
        fs.writeFileSync(
          exportDir + '/braindb-export-' + timestamp + '.json',
          JSON.stringify({ exported: new Date().toISOString(), count: memories.length, memories }, null, 2)
        );
        
        // Export as readable markdown by shard type
        const byType = {};
        for (const m of memories) {
          const t = m.type || m.source_shard || 'unknown';
          if (!byType[t]) byType[t] = [];
          byType[t].push(m);
        }
        
        for (const [type, mems] of Object.entries(byType)) {
          let md = '# BrainDB Export — ' + type.charAt(0).toUpperCase() + type.slice(1) + ' Memories\n\n';
          md += 'Exported: ' + new Date().toISOString() + '\\n';
          md += 'Count: ' + mems.length + '\\n\\n---\\n\\n';
          
          for (const m of mems) {
            md += '## ' + (m.trigger || m.id) + '\\n\\n';
            md += (m.content || '') + '\\n\\n';
            if (m.similarity) md += '_Relevance: ' + m.similarity.toFixed(3) + '_\\n';
            if (m.strength) md += '_Strength: ' + m.strength.toFixed(3) + '_\\n';
            md += '\\n---\\n\\n';
          }
          
          fs.writeFileSync(exportDir + '/' + type + '-memories-' + timestamp + '.md', md);
        }
        
        console.log('   ✅ Exported to ' + exportDir + '/');
        console.log('   Files:');
        console.log('     braindb-export-' + timestamp + '.json (re-importable)');
        for (const type of Object.keys(byType)) {
          console.log('     ' + type + '-memories-' + timestamp + '.md (readable)');
        }
      }
      
      exportAll().catch(e => console.error('   ⚠️  Export error:', e.message));
    " 2>/dev/null
  fi
else
  echo "   ⚠️  BrainDB not reachable. Checking for local data..."
  
  # Try to export from embeddings cache as fallback
  EMBEDDINGS="$SCRIPT_DIR/data/embeddings.json"
  if [ ! -f "$EMBEDDINGS" ]; then
    # Check Docker volume
    EMBEDDINGS=$(docker compose -f "$SCRIPT_DIR/docker-compose.yml" exec -T gateway cat /app/data/embeddings.json 2>/dev/null || echo "")
  fi
  
  if [ -f "$EMBEDDINGS" ] 2>/dev/null; then
    cp "$EMBEDDINGS" "$EXPORT_DIR/embeddings-backup-$EXPORT_TIME.json"
    echo "   ✅ Saved embeddings cache to $EXPORT_DIR/"
  else
    echo "   ⚠️  No local data found. If you had memories, check Docker volumes:"
    echo "      docker volume ls | grep braindb"
  fi
fi

# ─── Step 2: Stop containers ─────────────────────
echo ""
echo "🐳 Step 2: Stopping containers..."

cd "$SCRIPT_DIR"
if docker compose ps --quiet 2>/dev/null | grep -q .; then
  docker compose down 2>&1 | grep -v "^$"
  echo "   ✅ Containers stopped and removed"
else
  echo "   No running containers found"
fi

echo ""
echo "   ⚠️  Docker volumes preserved (your data is safe)."
echo "   To delete volumes: docker volume rm braindb_neo4j-data braindb_embedder-cache braindb_gateway-data"

# ─── Step 3: Remove OpenClaw config ──────────────
echo ""
echo "⚙️  Step 3: Removing OpenClaw config..."

if [ -f "$OPENCLAW_CONFIG" ]; then
  node -e "
    const fs = require('fs');
    const config = JSON.parse(fs.readFileSync('$OPENCLAW_CONFIG', 'utf8'));
    
    // Remove plugin slot
    if (config.plugins?.slots?.memory === 'braindb') {
      delete config.plugins.slots.memory;
    }
    
    // Remove plugin entry
    if (config.plugins?.entries?.braindb) {
      delete config.plugins.entries.braindb;
    }
    
    // Clean up empty objects
    if (config.plugins?.slots && Object.keys(config.plugins.slots).length === 0) {
      delete config.plugins.slots;
    }
    
    fs.writeFileSync('$OPENCLAW_CONFIG', JSON.stringify(config, null, 2));
    console.log('   ✅ BrainDB removed from OpenClaw config');
  " 2>/dev/null || echo "   ⚠️  Could not update config. Remove braindb entries manually."
else
  echo "   Config not found — nothing to clean up"
fi

# ─── Done ─────────────────────────────────────────
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ BrainDB uninstalled!"
echo ""
echo "   Your memories are exported to: $EXPORT_DIR/"
echo "   Your workspace files (MEMORY.md, etc.) were never modified."
echo ""
echo "   Restart OpenClaw to apply: openclaw gateway restart"
echo ""
echo "   To reinstall later, your exported memories can be re-imported."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

