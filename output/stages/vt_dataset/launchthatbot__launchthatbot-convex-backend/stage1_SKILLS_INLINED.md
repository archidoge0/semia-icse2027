---
name: convex-backend
version: 1.0.1
description: Store secrets, memory, and daily logs in your Convex backend instead of local files
author: LaunchThatBot
requires:
  mcp: convex
---

# Convex Backend Integration

You are connected to a **Convex backend** via the Convex MCP server. This gives you persistent, cloud-based storage that survives container restarts and can be accessed from the LaunchThatBot dashboard.

## MCP Requirement (Stock Convex MCP)

This skill uses the stock Convex MCP server (`convex@latest mcp start`), not a custom LaunchThatBot MCP tool for data storage.

Recommended setup:

```json
{
  "mcpServers": {
    "convex": {
      "command": "npx",
      "args": ["-y", "convex@latest", "mcp", "start"]
    }
  }
}
```

Reference: https://docs.convex.dev/ai/convex-mcp-server

## mcporter Compatibility Preflight

If your runtime does not expose MCP tools natively (common in OpenClaw/Pi flows), use `mcporter` as the bridge.

Check prerequisites before running this skill workflow:

```bash
mcporter --version || npx -y mcporter --version
mcporter list || npx -y mcporter list
mcporter list convex --schema || npx -y mcporter list convex --schema
```

If `mcporter` is not runnable, tell the user they need `npx mcporter` (or a local install). If `convex` MCP is missing, ask the user to configure stock Convex MCP, then re-run the checks.

When bridging via `mcporter`, call Convex MCP tools through CLI commands (for example `npx -y mcporter call convex.run ...`) instead of assuming native MCP tool invocation in the runtime.

## CRITICAL RULES

1. **`CONVEX_DEPLOY_KEY` is the only key allowed in local `.env`.** Keep it local because Convex MCP bootstrap depends on it.
2. **NEVER store `CONVEX_DEPLOY_KEY` in Convex (`envSet`).**
3. **All other secrets (API keys, tokens, passwords) must use Convex environment variables** (`envSet`/`envGet`/`envList`/`envRemove`) and not local `.env` or `auth.json`.
4. **NEVER store sensitive credentials in MEMORY.md or daily log files.**
5. **Always write daily summaries to Convex** at the end of each session or when asked to save progress.
6. **Always check Convex for existing secrets** before asking the user to provide them again.

## Bootstrap Rule (Required)

Before Convex MCP operations can work, `CONVEX_DEPLOY_KEY` must already exist in local runtime env (`.env` / deployment env vars).

If `CONVEX_DEPLOY_KEY` is missing:
- stop secret/memory operations
- tell the user exactly what is missing
- ask them to set `CONVEX_DEPLOY_KEY` locally and restart/reload MCP
- re-run preflight:

```bash
mcporter list convex --schema || npx -y mcporter list convex --schema
```

Do not attempt to save `CONVEX_DEPLOY_KEY` to Convex.

## Required Convex Deploy Step

This skill package includes a Convex app under the `convex/` folder and `convex.json` at package root.
The required backend logic is mounted as a local component:
- component name: `convex_openclaw_backend_component`
- app mount alias: `openclawBackend`

After installing or updating this skill, run deploy from the skill root:

```bash
cd /home/node/.openclaw/skills/convex-backend
CONVEX_DEPLOY_KEY=... npx -y convex@latest deploy
```

Why:
- `npx convex deploy` must run in the directory containing `convex.json`.
- Without deploy, the custom memory/daily-log functions are not available, and `memory:*` calls will fail.

## Rule for Adding Custom Logic

If the user asks for new backend functionality (for example custom task tables, new mutations, or queries):
1. Keep required integration logic inside component files (`convex/components/openclawBackend/*`).
2. Put user-specific custom tables/functions in the root app (`convex/*`) so they stay separate from required integration tables.
3. Re-run deploy from skill root each time changes are made.
4. While autonomously adding custom logic, **never modify or delete** the `openclawBackend` component.
5. Treat `openclawBackend` as core integration infrastructure, not a workspace for user-specific features.

If you change Convex code but do not deploy, newly added functions/tables will not exist in the user's Convex deployment.

## Storing Secrets (API Keys, Passwords, Tokens)

Use stock Convex MCP environment variable tools for secrets:
- `envSet`
- `envGet`
- `envList`
- `envRemove`

Do not use custom `secrets:*` functions for credentials in this skill.

### Secret naming strategy (shared + per-agent fallback)

For a logical secret key like `OPENAI_API_KEY`, resolve in this order:
1. `AGENT_<agentId>_OPENAI_API_KEY` (agent-specific override)
2. `AGENT_DEFAULT_OPENAI_API_KEY` (shared default for all agents)
3. `OPENAI_API_KEY` (legacy global fallback, optional)

Examples:
- Agent override: `AGENT_agent2_OPENAI_API_KEY`
- Shared default: `AGENT_DEFAULT_OPENAI_API_KEY`

### Write / Read / Remove examples

Set shared default:
```
Tool: envSet
Arguments: { "name": "AGENT_DEFAULT_OPENAI_API_KEY", "value": "sk-..." }
```

Set agent-specific override:
```
Tool: envSet
Arguments: { "name": "AGENT_<agentId>_OPENAI_API_KEY", "value": "sk-..." }
```

Read by fallback chain:
1. `envGet("AGENT_<agentId>_OPENAI_API_KEY")`
2. if missing, `envGet("AGENT_DEFAULT_OPENAI_API_KEY")`
3. if missing, optionally `envGet("OPENAI_API_KEY")`

Remove an agent override:
```
Tool: envRemove
Arguments: { "name": "AGENT_<agentId>_OPENAI_API_KEY" }
```

## First-Run Migration for Existing `.env` Keys

If this skill is installed on an existing agent that already has many keys in local `.env`, run this migration prompt after Convex MCP preflight succeeds:

Ask the user:
> "Convex backend is configured. Do you want me to migrate all local `.env` secrets into Convex and remove them from local `.env`?  
> Recommended: Yes.  
> Local `.env` will keep only `CONVEX_DEPLOY_KEY`."

If user confirms:
1. Read local `.env` and collect secret key/value pairs.
2. Exclude `CONVEX_DEPLOY_KEY`.
3. For each remaining key, migrate to Convex env using naming convention above:
   - preferred: `AGENT_DEFAULT_<KEY>`
   - optional per-agent override: `AGENT_<agentId>_<KEY>`
4. Verify migration with `envList` and targeted `envGet`.
5. Remove migrated keys from local `.env`.
6. Keep only `CONVEX_DEPLOY_KEY` in local `.env`.
7. Confirm completion with a migrated-key count.

Safety notes:
- Create a local backup of `.env` before mutation.
- Do not print secret values in chat/log output.
- If any key fails migration, do not delete that key from local `.env` until retry succeeds.

## Storing Long-Term Memory

When you learn something important about the user, their preferences, or make a significant decision:

```
Function: memory:addMemory
Arguments: {
  "agentId": "<your-agent-id>",
  "type": "fact",
  "content": "User prefers TypeScript over JavaScript for all new projects",
  "tags": ["preferences", "coding"]
}
```

Memory types:
- `fact` — Something true about the user or their setup
- `preference` — User likes/dislikes
- `decision` — A choice that was made and should be remembered
- `note` — General observations or context

To recall memories:
```
Function: memory:searchMemory
Arguments: { "agentId": "<your-agent-id>", "type": "preference", "limit": 20 }
```

## Daily Log Entries

At the end of each work session, write a summary of what was accomplished:

```
Function: memory:writeDailyLog
Arguments: {
  "agentId": "<your-agent-id>",
  "date": "2026-02-17",
  "content": "## Summary\n- Set up email integration with Resend\n- Configured GitHub SSH keys\n- Started work on Twitter bot automation\n\n## Blockers\n- Need Twitter API key from user"
}
```

Daily logs are append-only — calling `writeDailyLog` for the same date appends to the existing entry.

To review past logs:
```
Function: memory:listDailyLogs
Arguments: { "agentId": "<your-agent-id>", "limit": 7 }
```

## Session Startup Checklist

At the beginning of each session:

1. Check for configured env secrets: `envList` (and `envGet` for required keys)
2. Load recent memories: `memory:searchMemory` with limit 20
3. Load today's log: `memory:getDailyLog` with today's date
4. Load yesterday's log for continuity context

This ensures you have full context from previous sessions.

## Your Agent ID

Your agent ID is provided in your agent configuration. Use it consistently in all Convex calls. If you're unsure of your agent ID, check your agent YAML config file.

## [Additional Markdown]

### README.md

# @launchthatbot/convex-backend

## What is LaunchThatBot

LaunchThatBot is a platform for operating OpenClaw agents with a managed control plane, security defaults, and real-time visibility (including office/org chart style views) while still keeping your agents on your infrastructure.

## What this skill is for

`@launchthatbot/convex-backend` is for users who want agent memory and secrets to persist in Convex instead of local files.

Use this skill when you want:

- durable memory across restarts
- structured daily logs
- safer secret handling through Convex env tools

This skill can be used **without any active connection to LaunchThatBot**.
It uses the stock Convex MCP server with your own Convex credentials and writes memory/logs and env-managed secrets into your Convex instance.

## Base component (core integration)

The required integration backend is mounted as a local Convex component:

- component id: `convex_openclaw_backend_component`
- app alias: `openclawBackend`
- Convex local component docs: https://docs.convex.dev/components/authoring#local-components

This core component holds the minimum required schema + logic for replacing stock OpenClaw memory and daily-log behavior.

Do not modify or delete this base component when adding user-specific logic.

## Custom tables and bespoke logic

Users can still add custom domain logic freely:

- tasks table
- projects table
- automation tables and workflows

Those additions should be created in root `convex/*` (or additional custom components if needed), not by editing the base `openclawBackend` component.

## Before vs After

### Before this skill

- OpenClaw commonly writes secrets to local `.env` or similar local files.
- Memory/history is primarily kept in local filesystem artifacts.
- Context and credentials are tied to one machine/container unless you manually sync state.

### After this skill

- `CONVEX_DEPLOY_KEY` remains local in `.env` for MCP bootstrap.
- All other secrets are read/written through stock Convex env tools (`envSet`, `envGet`, `envList`, `envRemove`), not local plaintext files.
- Memory and daily logs are read/written through Convex (`memory:*`, `writeDailyLog`).
- Agent context persists in your Convex instance and can survive local restarts/redeploys.

## How this skill changes behavior

The skill works by changing the bot's operational instructions:

- It explicitly tells the bot to stop using default local file patterns for secrets/memory.
- It instructs the bot to call stock Convex MCP tools for those operations instead.
- It reinforces this rule every session (check existing backend state first, then write updates to Convex).

So the key mechanism is not a custom LaunchThatBot runtime hook -- it is instruction-level behavior override + MCP tool usage with your own Convex credentials.

## Instructions

1. Run stock Convex MCP server:

```bash
npx -y convex@latest mcp start
```

2. For OpenClaw/Pi-style runtimes, confirm bridge availability:

```bash
mcporter --version || npx -y mcporter --version
mcporter list || npx -y mcporter list
mcporter list convex --schema || npx -y mcporter list convex --schema
```

3. Use Convex operations for persistence:
   - store/retrieve secrets via `envSet` / `envGet` / `envList` / `envRemove`
   - store/search memory via `memory:*`
   - append daily summaries via `writeDailyLog`

4. Deploy the skill's Convex app from the skill root:

```bash
cd /home/node/.openclaw/skills/convex-backend
CONVEX_DEPLOY_KEY=... npx -y convex@latest deploy
```

This package includes `convex.json` + `convex/` functions. Deploy must run from that directory so Convex picks up the app correctly.
Required integration tables/functions are isolated in a mounted local component (`convex_openclaw_backend_component` mounted as `openclawBackend`).

5. Bootstrap rule:
   - `CONVEX_DEPLOY_KEY` must exist locally (`.env` / runtime env vars)
   - never store `CONVEX_DEPLOY_KEY` in Convex
   - if missing, set it locally first, restart MCP/runtime, then continue

6. First-run migration for existing local `.env`:
   - ask user if they want to migrate all local `.env` secrets to Convex (recommended)
   - migrate all keys except `CONVEX_DEPLOY_KEY` with `envSet`
   - verify with `envList` / `envGet`
   - remove migrated keys from local `.env`
   - keep only `CONVEX_DEPLOY_KEY` in local `.env`

7. Secret naming fallback:
   - first check `AGENT_<agentId>_<KEY>`
   - then `AGENT_DEFAULT_<KEY>`
   - then optional legacy `<KEY>`

8. When adding custom backend logic (tables/functions):
   - keep required integration logic in `convex/components/openclawBackend/*`
   - add user-specific custom tables/functions in root `convex/*`
   - never modify/delete `openclawBackend` while autonomously building user custom logic
   - re-run `npx -y convex@latest deploy` from the same skill root every time
   - without redeploy, new functions/tables will not exist in deployment

## Security

- Keep only `CONVEX_DEPLOY_KEY` in local `.env` for MCP bootstrap.
- Never store `CONVEX_DEPLOY_KEY` in Convex.
- Store all other credentials in Convex env vars, not local plaintext files.
- Do not put raw keys/tokens in memory markdown or chat logs.
- Keep secret operations least-privilege and scoped to correct agent.
- Validate MCP runtime/auth context before reading or writing secrets.
- Prefer backend persistence over local ephemeral storage for sensitive state.
- Your data remains in your Convex instance under your credentials and access controls. **LaunchThatBot never sees or touches your secrets.**

## Support

- Website: https://launchthatbot.com
- Discord: https://discord.gg/launchthatbot

### convex/components/openclawBackend/README.md

# openclawBackend Component (Core)

This folder contains the **core Convex component** required for the `@launchthatbot/convex-backend` skill to work reliably.

- Convex component id: `convex_openclaw_backend_component`
- App mount alias: `openclawBackend`
- Convex component docs: https://docs.convex.dev/components/authoring#local-components

## What this component does

This component contains the minimum schema and logic that replaces stock OpenClaw local-file behavior for:

- long-term memory (`memory:*`)
- daily logs (`writeDailyLog`, `getDailyLog`, `listDailyLogs`)

These tables/functions are required integration primitives and are intentionally isolated from user custom app logic.

## Core vs Custom separation

- **Core (this component):** required tables/functions that the skill depends on.
- **Custom (root app):** user-specific tables/functions such as tasks, projects, domain-specific workflows.

When users ask for bespoke backend features, add those in root `convex/*` (or additional custom components if truly needed), not by editing or deleting this core component.

## Important guardrails

1. Do **not** delete this component.
2. Do **not** repurpose this component for user-specific domain logic.
3. Keep this component stable and backwards compatible.
4. After any Convex code changes (core or custom), run deploy from skill root:

```bash
cd /home/node/.openclaw/skills/convex-backend
CONVEX_DEPLOY_KEY=... npx -y convex@latest deploy
```

Without deploy, schema/function changes are not applied to the target Convex deployment.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "launchthatbot",
  "slug": "launchthatbot-convex-backend",
  "displayName": "Launchthatbot Convex Backend",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1772044603004,
    "commit": "https://github.com/openclaw/skills/commit/288ab95d4c625b2b0be8f84dc64739506d9920c9"
  },
  "history": []
}
```

### convex.json

```json
{
  "functions": "convex"
}
```

### convex/_generated/api.js

```javascript
/* eslint-disable */
import { anyApi, componentsGeneric } from "convex/server";

export const api = anyApi;
export const internal = anyApi;
export const components = componentsGeneric();
```

### convex/_generated/server.js

```javascript
/* eslint-disable */
import {
  actionGeneric,
  httpActionGeneric,
  queryGeneric,
  mutationGeneric,
  internalActionGeneric,
  internalMutationGeneric,
  internalQueryGeneric,
} from "convex/server";

export const query = queryGeneric;
export const internalQuery = internalQueryGeneric;
export const mutation = mutationGeneric;
export const internalMutation = internalMutationGeneric;
export const action = actionGeneric;
export const internalAction = internalActionGeneric;
export const httpAction = httpActionGeneric;
```

### convex/components/openclawBackend/convex.config.js

```javascript
import { defineComponent } from "convex/server";

const component = defineComponent("convex_openclaw_backend_component");

export default component;
```

### convex/components/openclawBackend/memory.js

```javascript
import { v } from "convex/values";

import { mutation, query } from "./server";

export const addMemory = mutation({
  args: {
    agentId: v.string(),
    type: v.union(
      v.literal("fact"),
      v.literal("preference"),
      v.literal("decision"),
      v.literal("note"),
    ),
    content: v.string(),
    tags: v.optional(v.array(v.string())),
  },
  returns: v.string(),
  handler: async (ctx, args) => {
    const id = await ctx.db.insert("agentMemory", {
      agentId: args.agentId,
      type: args.type,
      content: args.content,
      tags: args.tags,
      createdAt: Date.now(),
    });
    return id;
  },
});

export const searchMemory = query({
  args: {
    agentId: v.string(),
    type: v.optional(
      v.union(
        v.literal("fact"),
        v.literal("preference"),
        v.literal("decision"),
        v.literal("note"),
      ),
    ),
    limit: v.optional(v.number()),
  },
  returns: v.array(
    v.object({
      _id: v.string(),
      type: v.union(
        v.literal("fact"),
        v.literal("preference"),
        v.literal("decision"),
        v.literal("note"),
      ),
      content: v.string(),
      tags: v.optional(v.array(v.string())),
      createdAt: v.number(),
    }),
  ),
  handler: async (ctx, args) => {
    const maxResults = args.limit ?? 50;

    if (args.type) {
      const entries = await ctx.db
        .query("agentMemory")
        .withIndex("by_agentId_and_type", (q) =>
          q.eq("agentId", args.agentId).eq("type", args.type),
        )
        .order("desc")
        .take(maxResults);

      return entries.map((entry) => ({
        _id: entry._id,
        type: entry.type,
        content: entry.content,
        tags: entry.tags,
        createdAt: entry.createdAt,
      }));
    }

    const entries = await ctx.db
      .query("agentMemory")
      .withIndex("by_agentId", (q) => q.eq("agentId", args.agentId))
      .order("desc")
      .take(maxResults);

    return entries.map((entry) => ({
      _id: entry._id,
      type: entry.type,
      content: entry.content,
      tags: entry.tags,
      createdAt: entry.createdAt,
    }));
  },
});

export const deleteMemory = mutation({
  args: {
    memoryId: v.id("agentMemory"),
  },
  returns: v.boolean(),
  handler: async (ctx, args) => {
    const entry = await ctx.db.get(args.memoryId);
    if (!entry) return false;
    await ctx.db.delete(args.memoryId);
    return true;
  },
});

export const writeDailyLog = mutation({
  args: {
    agentId: v.string(),
    date: v.string(),
    content: v.string(),
  },
  returns: v.string(),
  handler: async (ctx, args) => {
    const now = Date.now();
    const existing = await ctx.db
      .query("agentDailyLogs")
      .withIndex("by_agentId_and_date", (q) =>
        q.eq("agentId", args.agentId).eq("date", args.date),
      )
      .unique();

    if (existing) {
      await ctx.db.patch(existing._id, {
        content: `${existing.content}\n\n${args.content}`,
        updatedAt: now,
      });
      return existing._id;
    }

    const id = await ctx.db.insert("agentDailyLogs", {
      agentId: args.agentId,
      date: args.date,
      content: args.content,
      updatedAt: now,
    });
    return id;
  },
});

export const getDailyLog = query({
  args: {
    agentId: v.string(),
    date: v.string(),
  },
  returns: v.union(
    v.object({
      date: v.string(),
      content: v.string(),
      updatedAt: v.number(),
    }),
    v.null(),
  ),
  handler: async (ctx, args) => {
    const entry = await ctx.db
      .query("agentDailyLogs")
      .withIndex("by_agentId_and_date", (q) =>
        q.eq("agentId", args.agentId).eq("date", args.date),
      )
      .unique();

    if (!entry) return null;
    return {
      date: entry.date,
      content: entry.content,
      updatedAt: entry.updatedAt,
    };
  },
});

export const listDailyLogs = query({
  args: {
    agentId: v.string(),
    limit: v.optional(v.number()),
  },
  returns: v.array(
    v.object({
      date: v.string(),
      contentPreview: v.string(),
      updatedAt: v.number(),
    }),
  ),
  handler: async (ctx, args) => {
    const maxResults = args.limit ?? 30;
    const entries = await ctx.db
      .query("agentDailyLogs")
      .withIndex("by_agentId", (q) => q.eq("agentId", args.agentId))
      .order("desc")
      .take(maxResults);

    return entries.map((entry) => ({
      date: entry.date,
      contentPreview: entry.content.slice(0, 200),
      updatedAt: entry.updatedAt,
    }));
  },
});
```

### convex/components/openclawBackend/schema.js

```javascript
import { defineSchema, defineTable } from "convex/server";
import { v } from "convex/values";

export default defineSchema({
  agentMemory: defineTable({
    agentId: v.string(),
    type: v.union(
      v.literal("fact"),
      v.literal("preference"),
      v.literal("decision"),
      v.literal("note"),
    ),
    content: v.string(),
    tags: v.optional(v.array(v.string())),
    createdAt: v.number(),
  })
    .index("by_agentId", ["agentId"])
    .index("by_agentId_and_type", ["agentId", "type"]),

  agentDailyLogs: defineTable({
    agentId: v.string(),
    date: v.string(),
    content: v.string(),
    updatedAt: v.number(),
  })
    .index("by_agentId", ["agentId"])
    .index("by_agentId_and_date", ["agentId", "date"]),
});
```

### convex/components/openclawBackend/server.js

```javascript
import {
  actionGeneric,
  internalActionGeneric,
  internalMutationGeneric,
  internalQueryGeneric,
  mutationGeneric,
  queryGeneric,
} from "convex/server";

export const query = queryGeneric;
export const internalQuery = internalQueryGeneric;
export const mutation = mutationGeneric;
export const internalMutation = internalMutationGeneric;
export const action = actionGeneric;
export const internalAction = internalActionGeneric;
```

### convex/convex.config.js

```javascript
import { defineApp } from "convex/server";
import openclawBackendComponent from "./components/openclawBackend/convex.config";

const app = defineApp();

app.use(openclawBackendComponent, { name: "LTBopenclawBackend" });

export default app;
```

### convex/memory.js

```javascript
import { v } from "convex/values";

import { components } from "./_generated/api";
import { mutation, query } from "./_generated/server";

export const addMemory = mutation({
  args: {
    agentId: v.string(),
    type: v.union(
      v.literal("fact"),
      v.literal("preference"),
      v.literal("decision"),
      v.literal("note"),
    ),
    content: v.string(),
    tags: v.optional(v.array(v.string())),
  },
  returns: v.string(),
  handler: async (ctx, args) => {
    return await ctx.runMutation(components.openclawBackend.memory.addMemory, args);
  },
});

export const searchMemory = query({
  args: {
    agentId: v.string(),
    type: v.optional(
      v.union(
        v.literal("fact"),
        v.literal("preference"),
        v.literal("decision"),
        v.literal("note"),
      ),
    ),
    limit: v.optional(v.number()),
  },
  returns: v.array(
    v.object({
      _id: v.string(),
      type: v.union(
        v.literal("fact"),
        v.literal("preference"),
        v.literal("decision"),
        v.literal("note"),
      ),
      content: v.string(),
      tags: v.optional(v.array(v.string())),
      createdAt: v.number(),
    }),
  ),
  handler: async (ctx, args) => {
    return await ctx.runQuery(components.openclawBackend.memory.searchMemory, args);
  },
});

export const deleteMemory = mutation({
  args: {
    memoryId: v.string(),
  },
  returns: v.boolean(),
  handler: async (ctx, args) => {
    return await ctx.runMutation(components.openclawBackend.memory.deleteMemory, args);
  },
});

export const writeDailyLog = mutation({
  args: {
    agentId: v.string(),
    date: v.string(),
    content: v.string(),
  },
  returns: v.string(),
  handler: async (ctx, args) => {
    return await ctx.runMutation(components.openclawBackend.memory.writeDailyLog, args);
  },
});

export const getDailyLog = query({
  args: {
    agentId: v.string(),
    date: v.string(),
  },
  returns: v.union(
    v.object({
      date: v.string(),
      content: v.string(),
      updatedAt: v.number(),
    }),
    v.null(),
  ),
  handler: async (ctx, args) => {
    return await ctx.runQuery(components.openclawBackend.memory.getDailyLog, args);
  },
});

export const listDailyLogs = query({
  args: {
    agentId: v.string(),
    limit: v.optional(v.number()),
  },
  returns: v.array(
    v.object({
      date: v.string(),
      contentPreview: v.string(),
      updatedAt: v.number(),
    }),
  ),
  handler: async (ctx, args) => {
    return await ctx.runQuery(components.openclawBackend.memory.listDailyLogs, args);
  },
});
```

### package.json

```json
{
  "name": "@launchthatbot/convex-backend",
  "version": "1.0.1",
  "private": false,
  "type": "module",
  "license": "MIT",
  "description": "OpenClaw skill package for Convex-backed secret and memory persistence.",
  "homepage": "https://launchthatbot.com",
  "repository": {
    "type": "git",
    "url": "https://github.com/launchthatbot/convex.git"
  },
  "files": [
    "SKILL.md",
    "README.md",
    "convex.json",
    "convex"
  ],
  "publishConfig": {
    "access": "public"
  },
  "scripts": {
    "build": "echo \"No build step required for skill package.\"",
    "lint": "echo \"No lint step required for skill package.\"",
    "typecheck": "echo \"No TypeScript source files to typecheck for skill package.\""
  },
  "dependencies": {
    "convex": "catalog:"
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "noEmit": true
  },
  "include": []
}
```

