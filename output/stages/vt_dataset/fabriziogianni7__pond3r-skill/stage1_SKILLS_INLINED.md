---
name: pond3r-skill
description: Query crypto intelligence via Pond3r MCP — curated datasets, SQL queries, protocol metrics, yields, and market analysis. Use when the agent needs DeFi data, stablecoin yields, token opportunities, Polymarket trades, cross-protocol comparisons, or blockchain analytics.
---

# Pond3r Crypto Intelligence Skill

Use this skill when the agent needs to query crypto/DeFi data: yields, protocol metrics, token opportunities, market analysis, or blockchain analytics. Pond3r provides an MCP server with read-only SQL access to curated datasets.

## Prerequisites

- **API key**: Obtain at [makeit.pond3r.xyz/api-keys](https://makeit.pond3r.xyz/api-keys)
- **MCP setup**: Pond3r must be configured as an MCP server in the runtime (Claude Code, Cursor, Claude Desktop, etc.)

## Setup: Where Is the Agent Running?

The agent needs **MCP tools** (`list_datasets`, `get_schema`, `query`) to use Pond3r. Those tools come from the **runtime** that executes the agent — not from the skill or env vars alone.

| Runtime | How to enable Pond3r |
|---------|------------------------|
| **Cursor** | Cursor Settings → MCP Servers → Add server (URL + Authorization header). See [MCP Connection](#mcp-connection) below. |
| **Claude Desktop** | Add Pond3r to `claude_desktop_config.json` under `mcpServers`. Restart Claude. |
| **Claude Code** | Run `claude mcp add pond3r-data ...` (see below). |
| **OpenClaw (Docker/Telegram)** | Use the **CLI scripts** below. They call Pond3r MCP via HTTP. Set `POND3R_API_KEY` in `.env`; the agent runs the scripts and parses JSON output. |

**No extra info for the agent** — the skill is enough. For runtimes with native MCP, add the API key in the MCP server config. For OpenClaw, use the scripts and `POND3R_API_KEY` in env.

## MCP Connection

| Setting | Value |
|---------|-------|
| URL | `https://mcp.pond3r.xyz/mcp` |
| Transport | Streamable HTTP |
| Auth | `Authorization: Bearer <API_KEY>` |

### Cursor

1. Open **Cursor** → **Settings** (⌘+,) → **MCP**
2. Click **Add new MCP server**
3. Configure:
   - **URL**: `https://mcp.pond3r.xyz/mcp`
   - **Headers**: `Authorization: Bearer <YOUR_POND3R_API_KEY>`
     - Replace `<YOUR_POND3R_API_KEY>` with your key from [makeit.pond3r.xyz/api-keys](https://makeit.pond3r.xyz/api-keys)
     - Some clients support `Authorization: Bearer ${POND3R_API_KEY}` if that env var is set
4. Save and **restart Cursor** so tools load
5. Verify: start a new chat and ask for stablecoin yields — the agent should call `list_datasets`, `get_schema`, `query`

### Claude Code

```bash
claude mcp add pond3r-data \
  --transport http \
  https://mcp.pond3r.xyz/mcp \
  --header "Authorization: Bearer <API_KEY>"
```

### Claude Desktop (claude_desktop_config.json)

```json
{
  "mcpServers": {
    "pond3r": {
      "type": "http",
      "url": "https://mcp.pond3r.xyz/mcp",
      "headers": {
        "Authorization": "Bearer <API_KEY>"
      }
    }
  }
}
```

## CLI Scripts (OpenClaw / Any Runtime)

When MCP tools are not available (e.g. OpenClaw/Telegram), use these scripts. They call Pond3r MCP over HTTP. **Requires `POND3R_API_KEY` in env** (e.g. in `.env` loaded by docker-compose).

Scripts live at `/opt/pond3r-skill-scripts/` in the Docker image. When running locally, use `ceo-agent/skills/pond3r-skill/scripts/` or the workspace-relative path.

### 1) List datasets

```bash
node /opt/pond3r-skill-scripts/list-datasets.mjs
```

Output: JSON with all datasets and tables.

### 2) Get schema for a dataset

```bash
node /opt/pond3r-skill-scripts/get-schema.mjs --dataset-id <dataset_id>
```

### 3) Run a SQL query

```bash
node /opt/pond3r-skill-scripts/query.mjs --dataset-id <dataset_id> --sql "SELECT * FROM stablecoin_yields LIMIT 10"
```

Or from file:

```bash
node /opt/pond3r-skill-scripts/query.mjs --sql-file /tmp/query.sql
```

### Script workflow

1. Run `list-datasets.mjs` to discover datasets and table names.
2. Run `get-schema.mjs --dataset-id <id>` to see columns and types.
3. Run `query.mjs --dataset-id <id> --sql "SELECT ..."` with valid SQL (SELECT only, bare table names, LIMIT where appropriate).
4. Parse the JSON output and summarize for the user.

### Failure handling

- `Missing required env var: POND3R_API_KEY` → Add `POND3R_API_KEY` to `.env` and ensure it is loaded (e.g. docker-compose `env_file: .env`).
- `Pond3r MCP HTTP 401` → Invalid or expired API key; rotate key at makeit.pond3r.xyz/api-keys.
- `Pond3r MCP error: ...` → Check SQL syntax, table names, and row limits.

## Available Tools (Native MCP)

| Tool | Purpose |
|------|---------|
| `list_datasets` | List all datasets and their tables |
| `get_schema` | Get column names, types, descriptions for a dataset |
| `query` | Execute read-only SQL against a dataset |

## Query Rules

- **SELECT only** — write operations are not allowed
- **Bare table names** — use `SELECT * FROM stablecoin_yields`, not fully qualified paths
- **Results capped at 10,000 rows** — use `LIMIT` or `WHERE` filters for large datasets
- **Cost estimation** — queries exceeding tier limits are rejected before running

## Use Cases

1. **Protocol Intelligence**
   - Track AI agent launches, token graduations, protocol metrics
   - Daily yield farming reports across Aave, Compound, Convex

2. **Market Opportunity Detection**
   - New tokens on Uniswap with rising liquidity
   - Tokens with <$500K market cap and rising liquidity
   - Polymarket trades with highest volume

3. **Risk-Adjusted Analysis**
   - Multi-dimensional risk scoring (volatility, liquidity, market structure)
   - Liquidation risk monitoring for DeFi positions
   - Whale activity tracking

4. **Cross-Protocol & Cross-Chain**
   - Compare USDC yields across Aave and Compound on Arbitrum
   - Bridge volume analysis, ecosystem health comparison
   - Arbitrage opportunity detection

5. **Structured Data for Decisions**
   - Statistical analysis, trend identification
   - Volume pattern analysis, unusual trading activity
   - Sentiment scoring (Farcaster, influencer activity)

## Example Queries (Natural Language → SQL)

Agent asks in natural language; MCP tools discover schema and execute SQL. Example prompts:

- "What are the top 5 stablecoin yields on Ethereum right now?"
- "Show me Polymarket trades from the last 24 hours with the highest volume."
- "Compare USDC yields across Aave and Compound on Arbitrum."

## Workflow

1. **Discover available data**: Call `list_datasets` to see datasets and tables
2. **Understand schema**: Call `get_schema` for the dataset you need
3. **Write and run**: Use `query` with valid SQL (SELECT, bare table names, LIMIT where appropriate)
4. **Interpret results**: Use returned data for analysis, proposals, or decisions

## Runtime Enforcement (Mandatory)

Before answering with Pond3r-backed data:

1. **Prefer scripts when MCP tools are unavailable**:
   - If `list_datasets`, `get_schema`, `query` are not exposed by the runtime, use the [CLI scripts](#cli-scripts-openclaw--any-runtime) instead.
   - Run `node /opt/pond3r-skill-scripts/list-datasets.mjs` (or workspace path) with `POND3R_API_KEY` in env.
2. **If neither MCP nor scripts work**:
   - Stop and return: `Pond3r unavailable: MCP tools missing and scripts failed (check POND3R_API_KEY in env).`
3. **Do not assume fallback permission**:
   - Do not switch to `web_search`, `web_fetch`, or other sources unless the user explicitly approves fallback.
4. **Return execution evidence**:
   - Include the exact commands run and summarize returned dataset/query output.
   - If a call fails, include the exact error message and next remediation step.

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| "Pond3r MCP not configured" | Add MCP server in your runtime (Cursor/Claude) with URL + Bearer header. Restart. |
| Tools still missing after config | Restart the app (Cursor/Claude). MCP loads at startup. |
| Agent runs in OpenClaw/Telegram | Use the CLI scripts with `POND3R_API_KEY` in .env. See [CLI Scripts](#cli-scripts-openclaw--any-runtime). |
| Auth/401 errors | Check API key is valid, not expired. Rotate if it was ever exposed. |

## Failure Handling

- If MCP tools are unavailable, provide only:
  - missing tool names
  - required server URL (`https://mcp.pond3r.xyz/mcp`)
  - required auth header format (`Authorization: Bearer <API_KEY>`)
- If SQL is rejected (tier/cost/limits), rewrite with tighter `WHERE`/`LIMIT` and retry.
- If access/auth fails, report `authorization/configuration failure` and request key/server verification.

## Report API (Alternative to MCP)

For scheduled reports and structured JSON delivery, use the REST API:

- **Create report**: `POST https://api.pond3r.xyz/v1/api/reports` with `description`, `schedule`, `delivery_format`
- **Get latest**: `GET https://api.pond3r.xyz/v1/api/reports/{reportId}/latest`
- **Headers**: `x-api-key: <API_KEY>`

Report format includes `executiveSummary`, `analysis`, `opportunities`. For full API details and response structure, see [reference.md](reference.md).

## Security

- Never expose API keys in client-side code or public repositories
- Use environment variables for API keys
- MCP tools are read-only; no writes to Pond3r datasets
- Never print secret values in logs, chat, or command output (only report presence/absence)
- If a secret is accidentally exposed, instruct immediate key rotation before continuing

## [Additional Markdown]

### reference.md

# Pond3r Reference

## Report API

### Create Report

```http
POST https://api.pond3r.xyz/v1/api/reports
Content-Type: application/json
x-api-key: <API_KEY>

{
  "description": "Track new tokens on Uniswap with rising liquidity",
  "schedule": "daily",
  "delivery_format": "structured_markdown"
}
```

Returns `reportId`.

### Get Latest Report

```http
GET https://api.pond3r.xyz/v1/api/reports/{reportId}/latest
x-api-key: <API_KEY>
```

### Report Response Structure

```json
{
  "reportId": "report_123456",
  "title": "New Token Opportunities - Daily Report",
  "generatedAt": "2024-03-24T09:00:00Z",
  "executiveSummary": {
    "keyFindings": "3 new tokens identified with 50%+ liquidity growth",
    "topOpportunity": "TOKEN_ABC showing 85% volume increase"
  },
  "analysis": {
    "statisticalInsights": "# Statistical Analysis\n\n...",
    "riskAssessment": "# Risk Assessment\n\n...",
    "actionableInsights": "# Actionable Insights\n\n..."
  },
  "opportunities": [
    {
      "token": "TOKEN_ABC",
      "riskScore": 0.3,
      "opportunitySize": "High",
      "details": "Rising liquidity with institutional backing"
    }
  ]
}
```

## Report Types

| Type | Use |
|------|-----|
| Token Opportunity | New token screening, liquidity growth, graduation success |
| Protocol Intelligence | Yield farming, TVL trends, governance, revenue |
| Market Risk | Liquidation risk, correlation, volatility, whale tracking |
| Cross-Chain | Bridge volume, ecosystem growth, arbitrage |

## Schedule Options

- `daily` — fast-moving opportunities
- `weekly` — trend analysis
- `monthly` — strategic insights

## Web Interface

- Report creation: [makeit.pond3r.xyz](https://makeit.pond3r.xyz)
- API keys: [makeit.pond3r.xyz/api-keys](https://makeit.pond3r.xyz/api-keys)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fabriziogianni7",
  "slug": "pond3r-skill",
  "displayName": "Pond3r Skill - Query Onchain Data",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770997605216,
    "commit": "https://github.com/openclaw/skills/commit/eb18f9565bbfe985af296aa5afbdbe60f99622a1"
  },
  "history": []
}
```

### scripts/client.mjs

```
#!/usr/bin/env node
/**
 * Minimal MCP client for Pond3r Streamable HTTP.
 * Reads POND3R_API_KEY from env. Sends JSON-RPC to https://mcp.pond3r.xyz/mcp
 */

const MCP_URL = "https://mcp.pond3r.xyz/mcp";

function requireEnv(name) {
  const v = process.env[name];
  if (!v || !String(v).trim()) {
    throw new Error(`Missing required env var: ${name}. Add it to .env`);
  }
  return v.trim();
}

let _sessionId = null;

function parseSseBody(text) {
  const lines = text.split(/\r?\n/);
  const messages = [];
  let dataLines = [];

  const flush = () => {
    if (dataLines.length === 0) return;
    const payload = dataLines.join("\n").trim();
    dataLines = [];
    if (!payload) return;
    try {
      messages.push(JSON.parse(payload));
    } catch {
      // Ignore non-JSON frames.
    }
  };

  for (const line of lines) {
    if (line === "") {
      flush();
      continue;
    }
    if (line.startsWith("data:")) {
      dataLines.push(line.slice(5).trimStart());
    }
  }
  flush();

  // Return the last JSON-RPC object from the stream.
  for (let i = messages.length - 1; i >= 0; i--) {
    const msg = messages[i];
    if (msg && (Object.prototype.hasOwnProperty.call(msg, "result") || Object.prototype.hasOwnProperty.call(msg, "error"))) {
      return msg;
    }
  }
  return null;
}

function parseMcpResponse(text, contentType) {
  if (contentType?.includes("text/event-stream")) {
    const sseData = parseSseBody(text);
    if (!sseData) {
      throw new Error(`Pond3r MCP invalid SSE payload: ${text.slice(0, 200)}`);
    }
    return sseData;
  }

  try {
    return JSON.parse(text);
  } catch {
    throw new Error(`Pond3r MCP invalid JSON: ${text.slice(0, 200)}`);
  }
}

/**
 * Send JSON-RPC request to Pond3r MCP.
 */
export async function mcpCall(method, params = {}) {
  const apiKey = requireEnv("POND3R_API_KEY");
  const headers = {
    "Content-Type": "application/json",
    Accept: "application/json, text/event-stream",
    Authorization: `Bearer ${apiKey}`,
  };
  if (_sessionId) {
    headers["Mcp-Session-Id"] = _sessionId;
  }

  const body = {
    jsonrpc: "2.0",
    id: Date.now(),
    method,
    params,
  };

  const res = await fetch(MCP_URL, {
    method: "POST",
    headers,
    body: JSON.stringify(body),
  });

  const sessionId = res.headers.get("Mcp-Session-Id");
  if (sessionId) _sessionId = sessionId;

  const text = await res.text();
  const contentType = res.headers.get("content-type") || "";
  if (!res.ok) {
    throw new Error(`Pond3r MCP HTTP ${res.status}: ${text}`);
  }

  const data = parseMcpResponse(text, contentType);

  if (data.error) {
    throw new Error(`Pond3r MCP error: ${data.error.message || JSON.stringify(data.error)}`);
  }

  return data.result;
}

/**
 * Call a tool by name with arguments
 */
export async function callTool(name, args = {}) {
  const result = await mcpCall("tools/call", { name, arguments: args });
  return result;
}

/**
 * Pond3r often returns structured JSON embedded as text in result.content[0].text.
 * This unwraps that shape when possible for easier downstream consumption.
 */
export function normalizeToolResult(result) {
  const text = result?.content?.[0]?.text;
  if (typeof text !== "string") return result;
  const trimmed = text.trim();
  if (!trimmed.startsWith("{") && !trimmed.startsWith("[")) return result;
  try {
    return JSON.parse(trimmed);
  } catch {
    return result;
  }
}
```

### scripts/get-schema.mjs

```
#!/usr/bin/env node
/**
 * Get schema for a Pond3r dataset.
 * Usage: node get-schema.mjs --dataset-id <id>
 *        node get-schema.mjs --dataset <id>   # alias
 * Env: POND3R_API_KEY (required)
 */

import { callTool, normalizeToolResult } from "./client.mjs";

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === "--dataset-id" && argv[i + 1]) {
      args.datasetId = argv[++i];
    } else if (argv[i] === "--dataset" && argv[i + 1]) {
      // Backward-compatible alias for dataset_id.
      args.datasetId = argv[++i];
    }
  }
  return args;
}

async function main() {
  const { datasetId } = parseArgs(process.argv);
  if (!datasetId) {
    console.error("Usage: node get-schema.mjs --dataset-id <dataset_id>");
    process.exit(1);
  }

  const result = await callTool("get_schema", { dataset_id: datasetId });
  console.log(JSON.stringify(normalizeToolResult(result), null, 2));
}

main().catch((e) => {
  console.error(e.message);
  process.exit(1);
});
```

### scripts/list-datasets.mjs

```
#!/usr/bin/env node
/**
 * List all Pond3r datasets and tables.
 * Usage: node list-datasets.mjs
 * Env: POND3R_API_KEY (required)
 */

import { callTool, normalizeToolResult } from "./client.mjs";

async function main() {
  const result = await callTool("list_datasets", {});
  console.log(JSON.stringify(normalizeToolResult(result), null, 2));
}

main().catch((e) => {
  console.error(e.message);
  process.exit(1);
});
```

### scripts/package.json

```json
{
  "name": "pond3r-skill-scripts",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "description": "CLI scripts to query Pond3r MCP (list_datasets, get_schema, query)"
}
```

### scripts/query.mjs

```
#!/usr/bin/env node
/**
 * Execute a read-only SQL query against Pond3r datasets.
 * Usage: node query.mjs --dataset-id <id> --sql "SELECT * FROM stablecoin_yields LIMIT 10"
 *        node query.mjs --dataset <id> --sql "SELECT ..."
 *        node query.mjs --sql-file /path/to/query.sql
 * Env: POND3R_API_KEY (required)
 *
 * Rules: SELECT only, bare table names, results capped at 10,000 rows.
 */

import { callTool, normalizeToolResult } from "./client.mjs";
import { readFileSync } from "fs";

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === "--dataset-id" && argv[i + 1]) {
      args.datasetId = argv[++i];
    } else if (argv[i] === "--dataset" && argv[i + 1]) {
      // Backward-compatible alias for dataset_id.
      args.datasetId = argv[++i];
    } else if (argv[i] === "--sql" && argv[i + 1]) {
      args.sql = argv[++i];
    } else if (argv[i] === "--sql-file" && argv[i + 1]) {
      args.sqlFile = argv[++i];
    }
  }
  return args;
}

async function main() {
  const { datasetId, sql, sqlFile } = parseArgs(process.argv);

  let querySql = sql;
  if (sqlFile) {
    querySql = readFileSync(sqlFile, "utf8").trim();
  }

  if (!datasetId || !querySql) {
    console.error("Usage: node query.mjs --dataset-id <dataset_id> --sql \"SELECT ...\" | --sql-file <path>");
    process.exit(1);
  }

  const result = await callTool("query", { dataset_id: datasetId, sql: querySql });
  console.log(JSON.stringify(normalizeToolResult(result), null, 2));
}

main().catch((e) => {
  console.error(e.message);
  process.exit(1);
});
```

