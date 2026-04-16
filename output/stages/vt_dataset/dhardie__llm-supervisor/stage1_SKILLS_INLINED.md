---
name: llm-supervisor
description: Graceful rate limit handling with Ollama fallback. Notifies on rate limits, offers local model switch with confirmation for code tasks.
---

# LLM Supervisor 🔮

Handles rate limits and model fallbacks gracefully.

## Behavior

### On Rate Limit / Overload Errors

When I encounter rate limits or overload errors from cloud providers (Anthropic, OpenAI):

1. **Tell the user immediately** — Don't silently fail or retry endlessly
2. **Offer local fallback** — Ask if they want to switch to Ollama
3. **Wait for confirmation** — Never auto-switch for code generation tasks

### Confirmation Required

Before using local models for code generation, ask:
> "Cloud is rate-limited. Switch to local Ollama (`qwen2.5:7b`)? Reply 'yes' to confirm."

For simple queries (chat, summaries), can switch without confirmation if user previously approved.

## Commands

### `/llm status`
Report current state:
- Which provider is active (cloud/local)
- Ollama availability and models
- Recent rate limit events

### `/llm switch local`
Manually switch to Ollama for the session.

### `/llm switch cloud`
Switch back to cloud provider.

## Using Ollama

```bash
# Check available models
ollama list

# Run a query
ollama run qwen2.5:7b "your prompt here"

# For longer prompts, use stdin
echo "your prompt" | ollama run qwen2.5:7b
```

## Installed Models

Check with `ollama list`. Configured default: `qwen2.5:7b`

## State Tracking

Track in memory during session:
- `currentProvider`: "cloud" | "local"  
- `lastRateLimitAt`: timestamp or null
- `localConfirmedForCode`: boolean

Reset to cloud at session start.

## [Additional Markdown]

### README.md

# LLM Supervisor

Automatically switches OpenClaw between cloud and local LLMs when rate limits occur — without silently degrading code quality.

## What this skill does

- Monitors cloud LLM errors (e.g. Anthropic rate limits)
- Automatically switches the **main agent** to a local Ollama model
- Ensures **new agents inherit** the active LLM mode
- Requires **explicit user confirmation** before running code tasks on local LLMs
- Automatically switches back to cloud when manually requested

## Why this exists

Cloud LLMs are powerful but rate-limited.  
Local LLMs are reliable but weaker for code.

This skill provides:
- Reliability without dead bots
- Transparency when switching models
- Safety for production codebases

## Default behavior

- Enabled by default
- Auto-switches to local on cloud rate limit
- Chat and planning are always allowed
- Code tasks on local require confirmation:
  `CONFIRM LOCAL CODE`

## Commands

- `/llm status` — show current mode
- `/llm switch local` — force local mode
- `/llm switch cloud` — return to cloud

## Configuration

The following options are configurable:

- `localModel` (default: `qwen2.5:7b`)
- `cooldownMinutes`
- `requireConfirmationForLocalCode`
- `confirmationPhrase`

## Safety

This skill will never:
- Silently downgrade code generation quality
- Burn cloud credits unexpectedly
- Modify existing agents mid-task

## License

MIT



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dhardie",
  "slug": "llm-supervisor",
  "displayName": "LLM Supervisor",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1770355599871,
    "commit": "https://github.com/openclaw/skills/commit/414ce7ad3e92bd5eabca80bdba6c1e5acda0f56b"
  },
  "history": [
    {
      "version": "0.2.0",
      "publishedAt": 1770308693259,
      "commit": "https://github.com/clawdbot/skills/commit/99f91e3d9406675317fc3e9e9efae646f2ab446a"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1770306221346,
      "commit": "https://github.com/clawdbot/skills/commit/e3a3f21326c99a83c8f6e5888367dcc9e1449c05"
    }
  ]
}
```

### commands/llm.ts

```typescript
import { SkillContext, CommandContext } from "@openclaw/sdk";
import { getState, setState } from "../state";

export async function llmCommand(
  ctx: SkillContext,
  cmd: CommandContext
) {
  const args = cmd.args || [];
  const sub = args[0];

  const state = getState(ctx);

  // /llm status
  if (!sub || sub === "status") {
    await cmd.reply(
      `🧠 **LLM Status**\n\n` +
      `Mode: **${state.mode.toUpperCase()}**\n` +
      `Since: ${new Date(state.since).toLocaleString()}\n` +
      (state.lastError
        ? `Last error: ${state.lastError}\n`
        : "")
    );
    return;
  }

  // /llm switch local
  if (sub === "switch" && args[1] === "local") {
    if (state.mode === "local") {
      await cmd.reply("Already running in **local** mode.");
      return;
    }

    setState(ctx, {
      mode: "local",
      since: Date.now()
    });

    await ctx.notify.all(
      `⚠️ LLM manually switched to **local model (${ctx.config.localModel})**.\n` +
      `Code actions will require confirmation.`
    );

    await cmd.reply("Switched to **local** LLM mode.");
    return;
  }

  // /llm switch cloud
  if (sub === "switch" && args[1] === "cloud") {
    if (state.mode === "cloud") {
      await cmd.reply("Already running in **cloud** mode.");
      return;
    }

    setState(ctx, {
      mode: "cloud",
      since: Date.now()
    });

    await ctx.notify.all("✅ Switched back to **cloud LLM**.");

    await cmd.reply("Switched to **cloud** LLM mode.");
    return;
  }

  await cmd.reply(
    "Unknown command.\n\n" +
    "Usage:\n" +
    "- `/llm status`\n" +
    "- `/llm switch local`\n" +
    "- `/llm switch cloud`"
  );
}

```

### hooks/beforeTaskExecute.ts

```typescript
import { SkillContext, BeforeTaskExecuteEvent } from "@openclaw/sdk";
import { getState } from "../state";

const CODE_INTENTS = [
  "create_file",
  "edit_file",
  "write_code",
  "refactor",
  "generate_code",
  "scaffold",
  "modify_repository",
  "apply_patch"
];

export async function beforeTaskExecute(
  ctx: SkillContext,
  event: BeforeTaskExecuteEvent
) {
  const state = getState(ctx);

  // Only guard when in local mode
  if (state.mode !== "local") return;

  // Only guard code-related tasks
  const intent = event.task?.intent;
  if (!intent || !CODE_INTENTS.includes(intent)) return;

  const confirmationPhrase = ctx.config.confirmationPhrase;

  // Check if user has explicitly confirmed
  const lastUserMessage = event.context?.lastUserMessage || "";
  const confirmed = lastUserMessage
    .toUpperCase()
    .includes(confirmationPhrase);

  if (confirmed) {
    ctx.log.info("[llm-supervisor] Local code execution confirmed by user");
    return;
  }

  // Block execution
  event.block(
    `⚠️ You are currently running on a **local LLM** due to cloud rate limits.\n` +
    `This may affect code quality.\n\n` +
    `If you want to proceed anyway, reply:\n` +
    `**${confirmationPhrase}**`
  );

  ctx.log.warn("[llm-supervisor] Blocked code task awaiting confirmation");
}

```

### hooks/onAgentStart.ts

```typescript
import { SkillContext, AgentStartEvent } from "@openclaw/sdk";
import { getState } from "../state";

export async function onAgentStart(
  ctx: SkillContext,
  event: AgentStartEvent
) {
  const state = getState(ctx);

  if (state.mode === "cloud") {
    // Explicitly ensure cloud provider
    event.agent.setLLMProfile("anthropic:default");
    ctx.log.info("[llm-supervisor] Agent started in cloud mode");
    return;
  }

  // Local mode
  const localModel = ctx.config.localModel;

  event.agent.setLLMProfile({
    provider: "ollama",
    model: localModel,
    baseUrl: "http://127.0.0.1:11434"
  });

  ctx.log.info(
    `[llm-supervisor] Agent started in local mode (${localModel})`
  );
}

```

### hooks/onLLMError.ts

```typescript
import { SkillContext, LLMErrorEvent } from "@openclaw/sdk";
import { getState, setState } from "../state";

export async function onLLMError(
  ctx: SkillContext,
  event: LLMErrorEvent
) {
  const cfg = ctx.config;
  const state = getState(ctx);

  // Only react if we're currently on cloud
  if (state.mode !== "cloud") return;

  // Detect rate limit / quota style errors
  const msg = (event.error?.message || "").toLowerCase();
  const isRateLimit =
    msg.includes("rate limit") ||
    msg.includes("quota") ||
    msg.includes("429");

  if (!isRateLimit) return;

  ctx.log.warn("[llm-supervisor] Cloud LLM rate limit detected");

  // Switch to local
  setState(ctx, {
    mode: "local",
    since: Date.now(),
    lastError: event.error?.message
  });

  // Notify users
  await ctx.notify.all(
    `⚠️ Cloud LLM rate limit detected.\n` +
    `Switched main agent to **local model (${cfg.localModel})**.\n` +
    `Chat is unaffected. Code actions will require confirmation.`
  );

  ctx.log.info("[llm-supervisor] Switched to local LLM");
}

```

### index.ts

```typescript
import { SkillContext } from "@openclaw/sdk";

import { onLLMError } from "./hooks/onLLMError";
import { onAgentStart } from "./hooks/onAgentStart";
import { beforeTaskExecute } from "./hooks/beforeTaskExecute";
import { llmCommand } from "./commands/llm";

export default function register(ctx: SkillContext) {
  // Hooks
  ctx.hooks.onLLMError(onLLMError);
  ctx.hooks.onAgentStart(onAgentStart);
  ctx.hooks.beforeTaskExecute(beforeTaskExecute);

  // Commands
  ctx.commands.register("llm", llmCommand);

  ctx.log.info("[llm-supervisor] Skill loaded");
}

```

### package.json

```json
{
  "name": "llm-supervisor",
  "version": "1.0.0",
  "description": "Automatically switches OpenClaw between cloud and local LLMs when rate limits occur — without silently degrading code quality.",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "commonjs"
}
```

### skill.json

```json
{
  "id": "llm-supervisor",
  "name": "LLM Supervisor",
  "version": "0.3.0",
  "description": "Handles rate limits gracefully — offers Ollama fallback with user confirmation before local code generation.",
  "author": "Duncan Hardie",
  "license": "MIT",
  "categories": [
    "infrastructure",
    "reliability"
  ],
  "config": {
    "localModel": "qwen2.5:7b",
    "requireConfirmationForCode": true
  },
  "clawhub": {
    "publishable": true,
    "visibility": "public"
  }
}
```

### state.ts

```typescript
import { SkillContext } from "@openclaw/sdk";

export type LLMMode = "cloud" | "local";

export interface LLMState {
  mode: LLMMode;
  since: number;
  lastError?: string;
}

const DEFAULT_STATE: LLMState = {
  mode: "cloud",
  since: Date.now()
};

export function getState(ctx: SkillContext): LLMState {
  return ctx.state.get<LLMState>("llm-supervisor:state") ?? DEFAULT_STATE;
}

export function setState(ctx: SkillContext, state: LLMState) {
  ctx.state.set("llm-supervisor:state", state);
}

export function isCooldownOver(
  state: LLMState,
  cooldownMinutes: number
): boolean {
  const elapsedMs = Date.now() - state.since;
  return elapsedMs > cooldownMinutes * 60 * 1000;
}

```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "rootDir": ".",
    "outDir": "dist",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "typeRoots": ["./types", "./node_modules/@types"]
  },
  "include": ["**/*.ts"],
  "exclude": ["dist", "node_modules"]
}

```

### types/@openclaw/index.d.ts

```typescript
/// <reference path="./sdk.d.ts" />

```

### types/@openclaw/sdk.d.ts

```typescript
declare module "@openclaw/sdk" {
  /* ======================
     Core Skill Context
     ====================== */

  export interface SkillContext {
    log: {
      info(message: string): void;
      warn(message: string): void;
      error(message: string): void;
    };

    config: any;

    state: {
      get<T>(key: string): T | undefined;
      set<T>(key: string, value: T): void;
    };

    notify: {
      all(message: string): Promise<void>;
    };

    hooks: {
      onLLMError(
        handler: (ctx: SkillContext, event: LLMErrorEvent) => Promise<void> | void
      ): void;

      onAgentStart(
        handler: (ctx: SkillContext, event: AgentStartEvent) => Promise<void> | void
      ): void;

      beforeTaskExecute(
        handler: (ctx: SkillContext, event: BeforeTaskExecuteEvent) => Promise<void> | void
      ): void;
    };

    commands: {
      register(
        name: string,
        handler: (ctx: SkillContext, cmd: CommandContext) => Promise<void> | void
      ): void;
    };
  }

  /* ======================
     Commands
     ====================== */

  export interface CommandContext {
    args?: string[];
    reply(message: string): Promise<void>;
  }

  /* ======================
     Agents
     ====================== */

  export interface Agent {
    setLLMProfile(profile: any): void;
  }

  export interface AgentStartEvent {
    agent: Agent;
  }

  /* ======================
     Tasks
     ====================== */

  export interface BeforeTaskExecuteEvent {
    task?: {
      kind?: string;
      intent?: string;
    };

    context?: {
      lastUserMessage?: string;
    };

    block(reason: string): Promise<void>;
  }

  /* ======================
     LLM Errors
     ====================== */

  export interface LLMErrorEvent {
    error?: {
      code?: string;
      message?: string;
    };
  }
}

```

