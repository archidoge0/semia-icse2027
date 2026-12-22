---
name: yutori-web-research
description: Use Yutori’s Research API and Browsing API (cloud browser) to research topics, collect sources, and extract structured facts from the web. Use when the user asks to “research X”, “monitor/find papers”, or “navigate to a site and extract info” and you have access to YUTORI dev/prod endpoints via YUTORI_API_BASE and an API key in env (YUTORI_API_KEY or ~/.openclaw/openclaw.json env.YUTORI_API_KEY).
---

# yutori-web-research

Use Yutori’s cloud agents for two things:

1) **Research** (wide/deep web research + citations) via `POST /v1/research/tasks`
2) **Browsing** (web navigation agent on a cloud browser) via `POST /v1/browsing/tasks`

This skill is for **web tasks** where a dedicated web agent is helpful (papers, competitors, product info, extracting lists from a site), and where OpenClaw’s local `web_fetch` or `browser` tool is not ideal.

## Preconditions (auth + endpoint)

- Requires **YUTORI_API_KEY** (preferred: provided by OpenClaw Gateway env; fallback: `~/.openclaw/openclaw.json` at `env.YUTORI_API_KEY`).
- Endpoint defaults to **dev** unless overridden:
  - Set `YUTORI_API_BASE=https://api.dev.yutori.com` (dev)
  - or `YUTORI_API_BASE=https://api.yutori.com` (prod)

If requests return `403 Forbidden`, the key likely lacks access to the requested API product (Research/Browsing).

## Bundled runner scripts

This skill expects a small Node runner script to exist (or be bundled alongside this skill):

- `yutori-research.mjs` — create + poll a research task; prints **pretty text** output.

Recommended: bundle it under `scripts/yutori-research.mjs` in this skill folder.

## Workflow: Research a topic (brief + reading list)

When the user asks for research (example: “RL papers in the last month”):

1) Write a tight query prompt that requests:
   - **1-page brief** (themes + trends)
   - **curated reading list** (10–15 items, each with title, 1–2 sentence summary, why it matters, and link)
   - Prefer primary sources (arXiv + publisher pages)

2) Run the research task using the runner script (example):

```bash
cd /Users/juanpin/.openclaw/workspace
node yutori-research.mjs "Research reinforcement learning papers from the last 30 days. Output (1) a concise 1-page brief of themes/trends and (2) a curated list of 12 papers with title, 2-sentence summary, why it matters, and a link. Prefer arXiv + conference links."
```

3) Return results to the user as **clean bullets** (not raw JSON), and include source URLs.

## Workflow: Browse a site and extract info (e.g., employees list)

Use the Browsing API when the user asks:
- “Navigate to <site> and list …”
- “Fill a form / click through pages / collect items”

Create a browsing task (example curl):

```bash
curl --request POST \
  --url "$YUTORI_API_BASE/v1/browsing/tasks" \
  --header "x-api-key: $YUTORI_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "task": "Give me a list of all employees (names and titles) of Yutori.",
    "start_url": "https://yutori.com",
    "max_steps": 60
  }'
```

Poll until `succeeded`, then return a deduplicated list.

## Output style

- Prefer **pretty text** + bullets.
- Include the key source URLs.
- If the agent output contains HTML (e.g., `<pre>...</pre>`), strip it and return plain text.

## Troubleshooting

- `401 Missing API key header`: ensure you are sending the correct header. Yutori uses `x-api-key` for most APIs.
- `403 Forbidden`: key doesn’t have access to that product in that environment.
- Long-running tasks: share the `view_url` and optionally poll longer.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "juanpin",
  "slug": "yutori-web-research",
  "displayName": "Yutori research",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769929120093,
    "commit": "https://github.com/clawdbot/skills/commit/f0a4b1801c559df58c9883eae80f33a16670edae"
  },
  "history": []
}
```

### scripts/yutori-research.mjs

```
#!/usr/bin/env node

/**
 * Minimal Yutori Research API runner (pretty text output).
 *
 * Usage:
 *   node yutori-research.mjs "your query" --max-wait-sec 600
 *
 * Env:
 *   YUTORI_API_BASE (default: https://api.dev.yutori.com)
 *   YUTORI_API_KEY  (optional if present in ~/.openclaw/openclaw.json env.YUTORI_API_KEY)
 */

import fs from "node:fs";

const API_BASE = process.env.YUTORI_API_BASE ?? "https://api.dev.yutori.com";

function loadKeyFromOpenClawConfig() {
  try {
    const p = `${process.env.HOME}/.openclaw/openclaw.json`;
    const raw = fs.readFileSync(p, "utf8");
    const cfg = JSON.parse(raw);
    const k = cfg?.env?.YUTORI_API_KEY;
    return typeof k === "string" && k.trim() ? k.trim() : undefined;
  } catch {
    return undefined;
  }
}

const API_KEY = process.env.YUTORI_API_KEY ?? loadKeyFromOpenClawConfig();

if (!API_KEY) {
  console.error(
    "Missing YUTORI_API_KEY. Set it in the environment or add env.YUTORI_API_KEY to ~/.openclaw/openclaw.json.",
  );
  process.exit(1);
}

const args = process.argv.slice(2);
const query = args.find((a) => !a.startsWith("--"));

function getFlag(name) {
  const idx = args.indexOf(`--${name}`);
  if (idx === -1) return undefined;
  return args[idx + 1];
}

const user_timezone = getFlag("timezone") ?? "America/Los_Angeles";
const user_location = getFlag("location") ?? "San Francisco, CA, US";
const maxWaitSec = Number(getFlag("max-wait-sec") ?? "180");

if (!query) {
  console.error(
    "Usage: node yutori-research.mjs \"your query\" [--timezone TZ] [--location \"City, Region, Country\"] [--max-wait-sec N]",
  );
  process.exit(1);
}

async function yutoriFetch(path, init) {
  const res = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers: {
      "x-api-key": API_KEY,
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
  });
  const text = await res.text();
  let json;
  try {
    json = text ? JSON.parse(text) : null;
  } catch {
    json = { raw: text };
  }
  if (!res.ok) {
    const msg = typeof json === "object" ? JSON.stringify(json, null, 2) : String(json);
    throw new Error(`Yutori API error ${res.status}: ${msg}`);
  }
  return json;
}

async function sleep(ms) {
  await new Promise((r) => setTimeout(r, ms));
}

const created = await yutoriFetch("/v1/research/tasks", {
  method: "POST",
  body: JSON.stringify({ query, user_timezone, user_location }),
});

console.error(`Created task: ${created.task_id}`);
console.error(`View: ${created.view_url}`);

const deadline = Date.now() + maxWaitSec * 1000;
let lastStatus;

while (Date.now() < deadline) {
  const status = await yutoriFetch(`/v1/research/tasks/${created.task_id}`, {
    method: "GET",
    headers: { "Content-Type": "application/json" },
  });

  if (status.status !== lastStatus) {
    console.error(`Status: ${status.status}`);
    lastStatus = status.status;
  }

  if (status.status === "succeeded") {
    if (status.structured_result && Object.keys(status.structured_result).length) {
      const sr = status.structured_result;
      if (Array.isArray(sr)) {
        for (const item of sr) {
          if (item && typeof item === "object") {
            const title = item.title ?? item.name ?? "(untitled)";
            const summary = item.summary ?? item.description ?? "";
            const url = item.source_url ?? item.url ?? "";
            process.stdout.write(
              `- ${title}${url ? `\n  ${url}` : ""}${summary ? `\n  ${summary}` : ""}\n`,
            );
          } else {
            process.stdout.write(`- ${String(item)}\n`);
          }
        }
      } else {
        process.stdout.write(String(sr) + "\n");
      }
      process.exit(0);
    }

    if (typeof status.result === "string" && status.result.trim()) {
      process.stdout.write(status.result.trim() + "\n");
      process.exit(0);
    }

    if (Array.isArray(status.updates) && status.updates.length) {
      for (const u of status.updates) {
        if (u?.content) process.stdout.write(`\n---\n${u.content}\n`);
        if (Array.isArray(u?.citations) && u.citations.length) {
          for (const c of u.citations) {
            if (c?.url) process.stdout.write(`- ${c.url}\n`);
          }
        }
      }
      process.stdout.write("\n");
      process.exit(0);
    }

    process.stdout.write(JSON.stringify(status, null, 2) + "\n");
    process.exit(0);
  }

  if (status.status === "failed") {
    process.stdout.write(JSON.stringify(status, null, 2) + "\n");
    process.exit(2);
  }

  await sleep(2000);
}

console.error(
  `Timed out after ${maxWaitSec}s. You can poll the task id later: ${created.task_id}`,
);
process.exit(3);
```

