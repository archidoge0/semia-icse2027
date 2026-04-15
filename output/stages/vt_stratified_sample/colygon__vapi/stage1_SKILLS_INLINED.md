# Vapi (vapi.ai) — OpenClaw Skill

Use this skill when you need to manage **Vapi voice agents** (assistants), calls, phone numbers, tools, and webhooks from an OpenClaw agent.

This skill is **API-first** (Vapi REST) and optionally integrates with the **Vapi CLI** for MCP docs / local workflows.

## What you can do

- Create/update/list **assistants**
- Start/inspect/end **calls**
- Manage **phone numbers**
- Create/manage **tools** (function calling)
- Configure **webhooks** and inspect events

## Required secrets

Set one of:

- `VAPI_API_KEY` (recommended) — Vapi dashboard API key.

### How to provide the key (recommended)

- Store as a Gateway secret/env var (preferred), or
- Export in your shell before running helper scripts.

Never paste the key into public logs.

## Endpoints

Base URL:

- `https://api.vapi.ai`

Auth:

- `Authorization: Bearer $VAPI_API_KEY`

API reference:

- https://api.vapi.ai/api (Swagger)

## Tooling options

This skill supports **both** approaches; you can decide later per deployment.

- Set `VAPI_MODE=api` to prefer REST (default)
- Set `VAPI_MODE=cli` to prefer the Vapi CLI (interactive)

### Option A — REST via helper script (works everywhere)

This repo includes a tiny Node helper:

- `skills/vapi/bin/vapi-api.mjs`

Examples:

```bash
# list assistants
VAPI_API_KEY=... node skills/vapi/bin/vapi-api.mjs assistants:list

# create assistant
VAPI_API_KEY=... node skills/vapi/bin/vapi-api.mjs assistants:create \
  --name "Claw Con Concierge" \
  --modelProvider openai --model gpt-4o-mini \
  --voiceProvider 11labs --voiceId rachel

# start an outbound call (example shape; see swagger for required fields)
VAPI_API_KEY=... node skills/vapi/bin/vapi-api.mjs calls:create \
  --assistantId asst_xxx \
  --to "+14155551234" \
  --from "+14155559876"
```

### Option B — Vapi CLI (good for interactive ops)

If `VAPI_MODE=cli`, prefer using the CLI for management tasks and fall back to REST if the CLI isn’t installed.

Docs:
- https://docs.vapi.ai/cli
- https://github.com/VapiAI/cli

Install:

```bash
curl -sSL https://vapi.ai/install.sh | bash
vapi login
```

### Option C — MCP docs server for your IDE

This improves IDE assistance (Cursor/Windsurf/VSCode):
- https://docs.vapi.ai/cli/mcp

```bash
vapi mcp setup
```

## Agent usage guidance

When the user asks for Vapi changes:

1. Clarify **scope**: assistants vs phone numbers vs webhooks vs tool calls.
2. Prefer **read-only** queries first (list/get) before destructive changes.
3. When creating an assistant, ask for:
   - assistant name
   - model provider/model
   - voice provider/voice id
   - tools/function calling needs
   - webhook URL (if using server events)
4. When initiating calls, confirm:
   - to/from numbers
   - assistantId
   - compliance constraints (recording, consent)

## Files in this skill

- `skills/vapi/SKILL.md` — this file
- `skills/vapi/bin/vapi-api.mjs` — minimal REST helper

## Sources

- Vapi docs intro: https://docs.vapi.ai/quickstart/introduction
- Vapi CLI: https://github.com/VapiAI/cli
- Vapi MCP: https://docs.vapi.ai/cli/mcp
- Vapi API (Swagger): https://api.vapi.ai/api
- Example server (Node): https://github.com/VapiAI/example-server-javascript-node
- OpenClaw: https://github.com/openclaw/openclaw

## [Additional Markdown]

### README.md

# Vapi OpenClaw Skill

This folder is an OpenClaw skill scaffold for integrating with **Vapi (vapi.ai)**.

- See `SKILL.md` for agent instructions.
- `bin/vapi-api.mjs` is a small helper for calling the Vapi REST API.

## Next steps

1. Provide `VAPI_API_KEY` to your OpenClaw/Gateway environment.
   - For local dev: copy `.env.example` → `.env` and set `VAPI_API_KEY`.
   - `.env` is gitignored.
2. Use the helper to list/create assistants.

## References

- Docs: https://docs.vapi.ai/quickstart/introduction
- API: https://api.vapi.ai/api
- CLI: https://github.com/VapiAI/cli
- Example server: https://github.com/VapiAI/example-server-javascript-node


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "colygon",
  "slug": "vapi",
  "displayName": "Vapi AI",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770518297451,
    "commit": "https://github.com/openclaw/skills/commit/f5eda3e25e137e11acd26d57848382fad237ac19"
  },
  "history": []
}
```

### bin/vapi-api.mjs

```
#!/usr/bin/env node
/**
 * Minimal Vapi REST helper.
 *
 * Usage:
 *   VAPI_API_KEY=... node skills/vapi/bin/vapi-api.mjs assistants:list
 */

const BASE = process.env.VAPI_BASE_URL || "https://api.vapi.ai";
const KEY = process.env.VAPI_API_KEY;

if (!KEY) {
  console.error("Missing VAPI_API_KEY env var");
  process.exit(2);
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith("--")) {
      const k = a.slice(2);
      const v = argv[i + 1] && !argv[i + 1].startsWith("--") ? argv[++i] : "true";
      out[k] = v;
    } else {
      out._.push(a);
    }
  }
  return out;
}

async function req(path, { method = "GET", body } = {}) {
  const res = await fetch(`${BASE}${path}`, {
    method,
    headers: {
      Authorization: `Bearer ${KEY}`,
      "Content-Type": "application/json",
    },
    body: body ? JSON.stringify(body) : undefined,
  });

  const text = await res.text();
  let data;
  try {
    data = text ? JSON.parse(text) : null;
  } catch {
    data = text;
  }

  if (!res.ok) {
    const msg = typeof data === "string" ? data : JSON.stringify(data, null, 2);
    throw new Error(`${res.status} ${res.statusText}: ${msg}`);
  }

  return data;
}

function print(data) {
  process.stdout.write(`${JSON.stringify(data, null, 2)}\n`);
}

const args = parseArgs(process.argv.slice(2));
const cmd = args._[0];

(async () => {
  switch (cmd) {
    case "assistants:list": {
      // Swagger lists /assistant as the assistants endpoint
      const data = await req("/assistant");
      print(data);
      return;
    }

    case "assistants:get": {
      const id = args.id || args._[1];
      if (!id) throw new Error("Usage: assistants:get --id <assistantId>");
      const data = await req(`/assistant/${encodeURIComponent(id)}`);
      print(data);
      return;
    }

    case "assistants:create": {
      const name = args.name;
      if (!name) throw new Error("Usage: assistants:create --name <name> [--modelProvider ...] [--model ...]");

      // NOTE: Assistant schema can evolve; prefer using swagger / MCP to craft full bodies.
      const body = {
        name,
      };

      // Convenience: allow common flags but don't pretend we cover all fields.
      if (args.modelProvider || args.model) {
        body.model = {
          provider: args.modelProvider || undefined,
          model: args.model || undefined,
        };
      }
      if (args.voiceProvider || args.voiceId) {
        body.voice = {
          provider: args.voiceProvider || undefined,
          voiceId: args.voiceId || undefined,
        };
      }

      const data = await req("/assistant", { method: "POST", body });
      print(data);
      return;
    }

    case "calls:list": {
      const data = await req("/call");
      print(data);
      return;
    }

    case "calls:get": {
      const id = args.id || args._[1];
      if (!id) throw new Error("Usage: calls:get --id <callId>");
      const data = await req(`/call/${encodeURIComponent(id)}`);
      print(data);
      return;
    }

    case "phoneNumbers:list": {
      const data = await req("/phone-number");
      print(data);
      return;
    }

    case "calls:create": {
      const assistantId = args.assistantId;
      const to = args.to;
      const customerId = args.customerId;

      const phoneNumberId = args.phoneNumberId;

      if (!assistantId) {
        throw new Error("Usage: calls:create --assistantId <id> ...");
      }

      if (!phoneNumberId) {
        throw new Error(
          "calls:create requires --phoneNumberId <id> (run: phoneNumbers:list)",
        );
      }

      if (!to && !customerId) {
        throw new Error(
          "calls:create requires either --to <E.164> (transient customer) or --customerId <id>",
        );
      }

      const body = {
        assistantId,
        phoneNumberId,
        ...(customerId ? { customerId } : {}),
        ...(to ? { customer: { number: to } } : {}),
      };

      const data = await req("/call", { method: "POST", body });
      print(data);
      return;
    }

    default: {
      console.error(
        [
          "Unknown command.",
          "Commands:",
          "  assistants:list",
          "  assistants:get --id ...",
          "  assistants:create --name ... [--modelProvider ... --model ... --voiceProvider ... --voiceId ...]",
          "  calls:list",
          "  calls:get --id ...",
          "  phoneNumbers:list",
          "  calls:create --assistantId ... --phoneNumberId ... --to <E.164>",
          "    (or: --customerId <id>)",
        ].join("\n"),
      );
      process.exit(1);
    }
  }
})().catch((err) => {
  console.error(err?.stack || String(err));
  process.exit(1);
});
```

