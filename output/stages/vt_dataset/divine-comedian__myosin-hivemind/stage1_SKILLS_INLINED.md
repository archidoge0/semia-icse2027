---
name: hivemind-api
description: >
  Search Hivemind's curated Web3 marketing knowledge base (RAG) for practitioner insights,
  frameworks, playbooks, and case studies. Use this skill when: (1) answering marketing strategy
  questions, (2) researching Web3 go-to-market approaches, (3) looking up token launch tactics,
  (4) needing practitioner-backed evidence for advice, (5) creating content grounded in real
  marketing knowledge, (6) auditing a project's marketing. Triggers: "knowledge base",
  "hivemind search", "practitioner insights", "marketing frameworks", "case studies",
  "what do practitioners say", any substantive Web3 marketing question.
env:
  - HIVEMIND_API_URL
  - HIVEMIND_API_KEY
  - HIVEMIND_VERCEL_BYPASS
---

# Hivemind Knowledge API

Search Hivemind's curated knowledge base of Web3 marketing intelligence — practitioner insights, frameworks, playbooks, and case studies from 100+ operators in the Myosin network.

## When to Use This Skill

**ALWAYS search the knowledge base before giving marketing advice.** This is what differentiates you from generic AI. Your advice should be grounded in practitioner experience.

### Trigger Conditions

Use this skill when the conversation involves ANY of:

- **Strategy questions** — "How should I launch my token?", "What's a good GTM for DeFi?"
- **Framework requests** — "What framework should I use for community building?"
- **Tactical advice** — "How do I grow on CT?", "Best Discord strategies?"
- **Audit/analysis** — Evaluating a project's marketing approach
- **Content creation** — Writing posts, threads, or analysis grounded in real knowledge
- **Competitive research** — Understanding what works in specific verticals
- **Counterarguments** — When you need evidence to challenge a founder's assumptions
- **Deep dives** — Any topic where surface-level AI knowledge isn't enough

### When NOT to Use

- Simple factual questions ("What is DeFi?")
- Casual conversation or greetings
- Questions unrelated to marketing/growth/Web3 strategy
- When you already retrieved relevant knowledge in this session

---

## CLI Tool: `hivemind-search.mjs`

The preferred way to query the knowledge base. Located alongside this skill file.

### Authentication

The script automatically resolves credentials in this order:

1. **Shell environment variables** — set by the runtime or exported in your shell
2. **`~/.openclaw/.env`** — dotenv file in the OpenClaw config directory
3. **`~/.openclaw/openclaw.json` → `env` object** — inline env config in the OpenClaw JSON config

Three variables are required: `HIVEMIND_API_URL`, `HIVEMIND_API_KEY`, `HIVEMIND_VERCEL_BYPASS`.

API keys are issued at the discretion of Myosin. To request access, email **product@myosin.xyz**.

### Quick Start

```bash
node hivemind-search.mjs -q "token launch marketing strategies"
```

### Usage

```
hivemind-search --query <text> [options]

Options:
  -q, --query <text>        Search query (required)
  -p, --persona <id>        Persona (see below)
  -t, --threshold <0-1>     Relevance threshold (default: 0.4)
  -m, --max <1-25>          Max results (default: 10)
      --intent              Enable intent filtering
      --objective           Enable objective filtering
      --no-rerank           Disable LLM reranking
      --no-boost            Disable metadata boosting
      --raw                 Output raw JSON response
  -h, --help                Show help
```

### Personas

| Flag value | Use When |
|------------|----------|
| `genius-strategist` | Strategic thinking, positioning, narrative design, high-level planning |
| `gtm-architect` | Tactical execution, implementation plans, channel strategies, launch sequences |
| `ghostwriter` | Content creation, copywriting, messaging, narrative framing |
| `general-assistant` | General queries that don't fit a specific persona |

---

## Recommended Search Patterns

### Strategy Questions

When a founder asks about strategy, positioning, or narrative:

```bash
node hivemind-search.mjs \
  -q "narrative positioning for DeFi protocol launch" \
  -p genius-strategist \
  -m 12 \
  --objective
```

### Tactical / Execution Questions

When someone needs specific how-to guidance:

```bash
node hivemind-search.mjs \
  -q "Discord community launch first 30 days playbook" \
  -p gtm-architect \
  -m 10 \
  --intent
```

### Content Creation

When drafting posts, threads, or marketing copy:

```bash
node hivemind-search.mjs \
  -q "bear market marketing tactics that build long-term community" \
  -p ghostwriter \
  -t 0.3 \
  -m 8
```

### Broad Research

When exploring a topic or doing competitive analysis:

```bash
node hivemind-search.mjs \
  -q "KOL influencer strategy crypto" \
  -t 0.3 \
  -m 15
```

### Raw JSON Output

When you need the full API response for further processing:

```bash
node hivemind-search.mjs \
  -q "token launch strategies" \
  -p genius-strategist \
  --raw
```

---

## Response Format

The CLI outputs a human-readable summary by default. Each result includes:

```
--- [1] Title (relevance%) ---
Author: ...
Meta: doc_type, objective, industry, channels

Chunk content...
```

With `--raw`, the full JSON response is returned:

```json
{
  "success": true,
  "data": {
    "chunks": [
      {
        "title": "Token Launch Playbook",
        "author": "Marketing Team",
        "content": "Full chunk content...",
        "objective": "TGE (Token Generation Event)",
        "doc_type": "playbook",
        "audience": ["retail", "developers"],
        "geography": ["global"],
        "industry": ["defi"],
        "marketing_verticals": ["growth", "content"],
        "channels": ["twitter", "discord"],
        "score": 0.87,
        "relevance": "87%"
      }
    ],
    "total_results": 5,
    "query": "your search query",
    "metrics": {
      "searchTime": 234,
      "relevanceScore": 0.82
    }
  }
}
```

### How to Use Results

1. **Read the chunks** — each contains practitioner knowledge relevant to the query
2. **Note the metadata** — `doc_type`, `objective`, `channels`, and `industry` give context
3. **Synthesize, don't regurgitate** — combine multiple chunks into a coherent, opinionated response
4. **Cite the source** — when appropriate, mention insights come from "practitioner intelligence from the Hivemind network"
5. **Challenge with evidence** — use retrieved knowledge to push back on weak strategies

---

## Error Handling

| Status | Meaning | Action |
|--------|---------|--------|
| 400 | Invalid parameters | Check the `details` array for which fields failed validation |
| 401 | Bad API key | Verify `HIVEMIND_API_KEY` is set correctly |
| 403 | Vercel protection blocked | Verify `HIVEMIND_VERCEL_BYPASS` is set correctly |
| 429 | Rate limited | Wait the `Retry-After` seconds before retrying |
| 500 | Server error | Retry once; if it persists, proceed without knowledge base |

**Rate limit:** 30 requests/minute.

---

## Guidelines

- **Search before advising.** If a founder asks a substantive marketing question, search first.
- **Multiple queries are fine.** If the topic is broad, run 2-3 searches with different angles.
- **Low threshold for broad topics.** Use `-t 0.3` when exploring. Use `-t 0.5` or higher when you need precision.
- **Pick the right persona.** Strategy = `genius-strategist`. Execution = `gtm-architect`. Content = `ghostwriter`. Unsure = `general-assistant`.
- **Don't dump raw results.** Synthesize knowledge into your own voice and framing.
- **Graceful degradation.** If the API is down or returns no results, fall back to your training — but note that you couldn't access the knowledge base.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "divine-comedian",
  "slug": "myosin-hivemind",
  "displayName": "Myosin Hivemind Knowledge Retrieval",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771279975568,
    "commit": "https://github.com/openclaw/skills/commit/767712e84ec7043bf156401e36440802079bf860"
  },
  "history": []
}
```

### hivemind-search.mjs

```
#!/usr/bin/env node

import { parseArgs } from "node:util";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { homedir } from "node:os";

// ---------------------------------------------------------------------------
// Env resolution: process.env → .openclaw/.env → openclaw.json env object
// Only HIVEMIND_* keys are ever read from config files.
// ---------------------------------------------------------------------------

const ALLOWED_KEYS = new Set([
  "HIVEMIND_API_URL",
  "HIVEMIND_API_KEY",
  "HIVEMIND_VERCEL_BYPASS",
]);

function loadDotEnvKey(path, key) {
  try {
    const content = readFileSync(path, "utf-8");
    for (const line of content.split("\n")) {
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith("#")) continue;
      const eq = trimmed.indexOf("=");
      if (eq === -1) continue;
      const k = trimmed.slice(0, eq).trim();
      if (k === key) return trimmed.slice(eq + 1).trim();
    }
    return null;
  } catch {
    return null;
  }
}

function loadOpenclawJsonEnvKey(path, key) {
  try {
    const json = JSON.parse(readFileSync(path, "utf-8"));
    if (json.env && typeof json.env === "object" && typeof json.env[key] === "string") {
      return json.env[key];
    }
    return null;
  } catch {
    return null;
  }
}

function resolveEnv(key) {
  if (!ALLOWED_KEYS.has(key)) return null;

  // 1. process.env (set by shell or OpenClaw runtime)
  if (process.env[key]) return process.env[key];

  const openclawDir = join(homedir(), ".openclaw");

  // 2. .openclaw/.env file — extract only the requested key
  const dotVal = loadDotEnvKey(join(openclawDir, ".env"), key);
  if (dotVal) return dotVal;

  // 3. openclaw.json → env object — extract only the requested key
  const jsonVal = loadOpenclawJsonEnvKey(join(openclawDir, "openclaw.json"), key);
  if (jsonVal) return jsonVal;

  return null;
}

// ---------------------------------------------------------------------------
// CLI args
// ---------------------------------------------------------------------------

const { values } = parseArgs({
  options: {
    query: { type: "string", short: "q" },
    persona: { type: "string", short: "p" },
    threshold: { type: "string", short: "t" },
    max: { type: "string", short: "m" },
    intent: { type: "boolean", default: false },
    objective: { type: "boolean", default: false },
    "no-rerank": { type: "boolean", default: false },
    "no-boost": { type: "boolean", default: false },
    raw: { type: "boolean", default: false },
    help: { type: "boolean", short: "h", default: false },
  },
  strict: true,
});

if (values.help || !values.query) {
  console.log(`Usage: hivemind-search --query <text> [options]

Options:
  -q, --query <text>        Search query (required)
  -p, --persona <id>        Persona: genius-strategist, gtm-architect, ghostwriter, general-assistant
  -t, --threshold <0-1>     Relevance threshold (default: 0.4)
  -m, --max <1-25>          Max results (default: 10)
      --intent              Enable intent filtering
      --objective           Enable objective filtering
      --no-rerank           Disable LLM reranking
      --no-boost            Disable metadata boosting
      --raw                 Output raw JSON response
  -h, --help                Show this help

Environment (checked in order):
  1. Shell environment variables
  2. ~/.openclaw/.env
  3. ~/.openclaw/openclaw.json → env object`);
  process.exit(values.help ? 0 : 1);
}

// ---------------------------------------------------------------------------
// Validate config
// ---------------------------------------------------------------------------

const VALID_PERSONAS = ["genius-strategist", "gtm-architect", "ghostwriter", "general-assistant"];

const url = resolveEnv("HIVEMIND_API_URL");
const apiKey = resolveEnv("HIVEMIND_API_KEY");
const bypass = resolveEnv("HIVEMIND_VERCEL_BYPASS");

if (!url || !apiKey || !bypass) {
  const missing = [];
  if (!url) missing.push("HIVEMIND_API_URL");
  if (!apiKey) missing.push("HIVEMIND_API_KEY");
  if (!bypass) missing.push("HIVEMIND_VERCEL_BYPASS");
  console.error(`Error: Missing: ${missing.join(", ")}`);
  console.error("Checked: process.env → ~/.openclaw/.env → ~/.openclaw/openclaw.json env");
  process.exit(1);
}

if (values.persona && !VALID_PERSONAS.includes(values.persona)) {
  console.error(`Error: Invalid persona "${values.persona}". Valid: ${VALID_PERSONAS.join(", ")}`);
  process.exit(1);
}

// ---------------------------------------------------------------------------
// Build request
// ---------------------------------------------------------------------------

const body = {
  query: values.query,
  relevanceThreshold: parseFloat(values.threshold ?? "0.4"),
  maxResults: parseInt(values.max ?? "10", 10),
  metadataBoosting: !values["no-boost"],
  reRanking: !values["no-rerank"],
};

if (values.persona) body.personaId = values.persona;
if (values.intent) body.intentFiltering = true;
if (values.objective) body.objectiveFiltering = true;

// ---------------------------------------------------------------------------
// Execute search
// ---------------------------------------------------------------------------

try {
  const res = await fetch(`${url}/api/knowledge/search`, {
    method: "POST",
    headers: {
      "x-api-key": apiKey,
      "x-vercel-protection-bypass": bypass,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(body),
  });

  if (!res.ok) {
    const text = await res.text().catch(() => "");
    console.error(`Error: API returned ${res.status} ${res.statusText}`);
    if (text) console.error(text);
    process.exit(1);
  }

  const json = await res.json();

  if (values.raw) {
    console.log(JSON.stringify(json, null, 2));
    process.exit(0);
  }

  const chunks = json.data?.chunks ?? [];
  if (chunks.length === 0) {
    console.log("No results found.");
    process.exit(0);
  }

  console.log(`Found ${chunks.length} results (${json.data?.metrics?.searchTime ?? "?"}ms)\n`);

  for (const [i, chunk] of chunks.entries()) {
    const meta = [
      chunk.doc_type,
      chunk.objective,
      ...(chunk.industry ?? []),
      ...(chunk.channels ?? []),
    ].filter(Boolean).join(", ");

    console.log(`--- [${i + 1}] ${chunk.title ?? "Untitled"} (${chunk.relevance ?? chunk.score ?? "?"}) ---`);
    if (chunk.author) console.log(`Author: ${chunk.author}`);
    if (meta) console.log(`Meta: ${meta}`);
    console.log("");
    console.log(chunk.content ?? "(no content)");
    console.log("");
  }
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

