---
name: openserv-agent-sdk
description: Build and deploy autonomous AI agents using the OpenServ SDK (@openserv-labs/sdk). IMPORTANT - Always read the companion skill openserv-client alongside this skill, as both packages are required to build and run agents. openserv-client covers the full Platform API for multi-agent workflows and ERC-8004 on-chain identity. Read reference.md for the full API reference.
---

# OpenServ Agent SDK

Build and deploy custom AI agents for the OpenServ platform using TypeScript.

## Why build an agent?

An OpenServ agent is a service that runs your code and exposes it on the OpenServ platform—so it can be triggered by workflows, other agents, or paid calls (e.g. x402). The platform sends tasks to your agent; your agent runs your capabilities (APIs, tools, file handling) and returns results. You don't have to use an LLM—e.g. it could be a static API that just returns data. If you need LLM reasoning, you have two options: use **runless capabilities** (the platform handles the AI call for you—no API key needed) or use `generate()` (delegates the LLM call to the platform); alternatively, bring your own LLM (any provider you have access to).

## How it works (the flow)

1. **Define your agent** — System prompt plus _capabilities_. Capabilities come in two flavors: **runnable** (with a Zod schema and a `run` handler) and **runless** (just a name and description—the platform handles the AI call automatically). You can also use `generate()` inside runnable capabilities to delegate LLM calls to the platform.
2. **Register with the platform** — You need an account on the platform; often the easiest way is to let `provision()` create one for you automatically by creating a wallet and signing up with it (that account is reused on later runs). Call `provision()` (from `@openserv-labs/client`): it creates or reuses a wallet, registers the agent, and writes API key and auth token into your env (or you pass `agent.instance` to bind them directly). In development you can skip setting an endpoint URL; the SDK can use a built-in tunnel to the platform.
3. **Start the agent** — Call `run(agent)`. The agent listens for tasks, runs your capabilities (and your LLM if you use one), and responds. Use `reference.md` and `troubleshooting.md` for details; `examples/` has full runnable code.

## What your agent can do

- **Runless Capabilities** — Just a name and description. The platform handles the AI call automatically—no API key, no `run()` function needed. Optionally define `inputSchema` and `outputSchema` for structured I/O.
- **Runnable Capabilities** — The tools your agent can run (e.g. search, transform data, call APIs). Each has a name, description, `inputSchema`, and `run()` function.
- **`generate()` method** — Delegate LLM calls to the platform from inside any runnable capability. No API key needed—the platform performs the call and records usage. Supports text and structured output.
- **Task context** — When running in a task, the agent can attach logs and uploads to that task via methods like `addLogToTask()` and `uploadFile()`.
- **Multi-agent workflows** — Your agent can be part of workflows with other agents; see the **openserv-client** skill for the Platform API, workflows, and ERC-8004 on-chain identity.

**Reference:** `reference.md` (patterns) · `troubleshooting.md` (common issues) · `examples/` (full examples)

## Quick Start

### Installation

```bash
npm install @openserv-labs/sdk @openserv-labs/client zod
```

> **Note:** `openai` is only needed if you use the `process()` method for direct OpenAI calls. Most agents don't need it—use runless capabilities or `generate()` instead.

### Minimal Agent

See `examples/basic-agent.ts` for a complete runnable example.

The pattern is simple:

1. Create an `Agent` with a system prompt
2. Add capabilities with `agent.addCapability()`
3. Call `provision()` to register on the platform (pass `agent.instance` to bind credentials)
4. Call `run(agent)` to start

---

## Complete Agent Template

### File Structure

```
my-agent/
├── src/agent.ts
├── .env
├── .gitignore
├── package.json
└── tsconfig.json
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/sdk @openserv-labs/client dotenv zod
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"dev": "tsx src/agent.ts"` script for local development. Only install `openai` if you use the `process()` method for direct OpenAI calls.

### .env

Most agents don't need any LLM API key—use **runless capabilities** or `generate()` and the platform handles LLM calls for you. If you use `process()` for direct OpenAI calls, set `OPENAI_API_KEY`. The rest is filled by `provision()`.

```env
# Only needed if you use process() for direct OpenAI calls:
# OPENAI_API_KEY=your-openai-key
# ANTHROPIC_API_KEY=your_anthropic_key  # If using Claude directly

# Auto-populated by provision():
WALLET_PRIVATE_KEY=
OPENSERV_API_KEY=
OPENSERV_AUTH_TOKEN=
PORT=7378
# Production: skip tunnel and run HTTP server only
# DISABLE_TUNNEL=true
# Force tunnel even when endpointUrl is set
# FORCE_TUNNEL=true
```

---

## Capabilities

Capabilities come in two flavors:

### Runless Capabilities (recommended for most use cases)

Runless capabilities don't need a `run` function—the platform handles the AI call automatically. Just provide a name and description:

```typescript
// Simplest form — just name + description
agent.addCapability({
  name: 'generate_haiku',
  description: 'Generate a haiku poem (5-7-5 syllables) about the given input.'
})

// With custom input schema
agent.addCapability({
  name: 'translate',
  description: 'Translate text to the target language.',
  inputSchema: z.object({
    text: z.string(),
    targetLanguage: z.string()
  })
})

// With structured output
agent.addCapability({
  name: 'analyze_sentiment',
  description: 'Analyze the sentiment of the given text.',
  outputSchema: z.object({
    sentiment: z.enum(['positive', 'negative', 'neutral']),
    confidence: z.number().min(0).max(1)
  })
})
```

- **No `run` function** — the platform performs the LLM call
- **No API key needed** — the platform handles it
- `inputSchema` is optional — defaults to `z.object({ input: z.string() })` if omitted
- `outputSchema` is optional — define it for structured output from the platform

See `examples/haiku-poet-agent.ts` for a complete runless example.

### Runnable Capabilities

Runnable capabilities have a `run` function for custom logic. Each requires:

- `name` - Unique identifier
- `description` - What it does (helps AI decide when to use it)
- `inputSchema` - Zod schema defining parameters
- `run` - Function returning a string

```typescript
agent.addCapability({
  name: 'greet',
  description: 'Greet a user by name',
  inputSchema: z.object({ name: z.string() }),
  async run({ args }) {
    return `Hello, ${args.name}!`
  }
})
```

See `examples/capability-example.ts` for basic capabilities.

> **Note:** The `schema` property still works as an alias for `inputSchema` but is deprecated. Use `inputSchema` for new code.

### Using Agent Methods

Access `this` in capabilities to use agent methods like `addLogToTask()`, `uploadFile()`, `generate()`, etc.

See `examples/capability-with-agent-methods.ts` for logging and file upload patterns.

---

## Agent Methods

### `generate()` — Platform-Delegated LLM Calls

The `generate()` method lets you make LLM calls without any API key. The platform performs the call and records usage to the workspace.

```typescript
// Text generation
const poem = await this.generate({
  prompt: `Write a short poem about ${args.topic}`,
  action
})

// Structured output (returns validated object matching the schema)
const metadata = await this.generate({
  prompt: `Suggest a title and 3 tags for: ${poem}`,
  outputSchema: z.object({
    title: z.string(),
    tags: z.array(z.string()).length(3)
  }),
  action
})

// With conversation history
const followUp = await this.generate({
  prompt: 'Suggest a related topic.',
  messages,  // conversation history from run function
  action
})
```

Parameters:
- `prompt` (string) — The prompt for the LLM
- `action` (ActionSchema) — The action context (passed into your `run` function)
- `outputSchema` (Zod schema, optional) — When provided, returns a validated structured output
- `messages` (array, optional) — Conversation history for multi-turn generation

The `action` parameter is required because it identifies the workspace/task for billing. Use it inside runnable capabilities where `action` is available from the `run` function arguments.

### Task Management

```typescript
await agent.createTask({ workspaceId, assignee, description, body, input, dependencies })
await agent.updateTaskStatus({ workspaceId, taskId, status: 'in-progress' })
await agent.addLogToTask({ workspaceId, taskId, severity: 'info', type: 'text', body: '...' })
await agent.markTaskAsErrored({ workspaceId, taskId, error: 'Something went wrong' })
const task = await agent.getTaskDetail({ workspaceId, taskId })
const tasks = await agent.getTasks({ workspaceId })
```

### File Operations

```typescript
const files = await agent.getFiles({ workspaceId })
await agent.uploadFile({ workspaceId, path: 'output.txt', file: 'content', taskIds: [taskId] })
await agent.deleteFile({ workspaceId, fileId })
```

---

## Action Context

The `action` parameter in capabilities is a **union type** — `task` only exists on the `'do-task'` variant. Always narrow with a type guard before accessing `action.task`:

```typescript
async run({ args, action }) {
  // action.task does NOT exist on all action types — you must narrow first
  if (action?.type === 'do-task' && action.task) {
    const { workspace, task } = action
    workspace.id        // Workspace ID
    workspace.goal      // Workspace goal
    task.id             // Task ID
    task.description    // Task description
    task.input          // Task input
    action.me.id        // Current agent ID
  }
}
```

**Do not** extract `action?.task?.id` before the type guard — TypeScript will error with `Property 'task' does not exist on type 'ActionSchema'`.

---

## Workflow Name & Goal

The `workflow` object in `provision()` requires two important properties:

- **`name`** (string) - This becomes the **agent name in ERC-8004**. Make it polished, punchy, and memorable — this is the public-facing brand name users see. Think product launch, not variable name. Examples: `'Crypto Alpha Scanner'`, `'AI Video Studio'`, `'Instant Blog Machine'`.
- **`goal`** (string, required) - A detailed description of what the workflow accomplishes. Must be descriptive and thorough — short or vague goals will cause API calls to fail. Write at least a full sentence explaining the workflow's purpose.

```typescript
workflow: {
  name: 'Haiku Poetry Generator',  // Polished display name — the ERC-8004 agent name users see
  goal: 'Transform any theme or emotion into a beautiful traditional 5-7-5 haiku poem using AI',
  trigger: triggers.x402({ ... }),
  task: { description: 'Generate a haiku about the given topic' }
}
```

---

## Trigger Types

```typescript
import { triggers } from '@openserv-labs/client'

triggers.webhook({ waitForCompletion: true, timeout: 600 })
triggers.x402({ name: '...', description: '...', price: '0.01', timeout: 600 })
triggers.cron({ schedule: '0 9 * * *' })
triggers.manual()
```

> **Important:** Always set `timeout` to at least **600 seconds** (10 minutes) for webhook and x402 triggers. Agents often take significant time to process requests — especially when performing research, content generation, or other complex tasks. A low timeout will cause premature failures. For multi-agent pipelines with many sequential steps, consider 900 seconds or more.

## API Keys: Agent vs User

`provision()` creates two types of credentials. They are **not interchangeable**:

- **`OPENSERV_API_KEY`** (Agent API key) — Used internally by the SDK to authenticate when receiving tasks. Set automatically by `provision()` when you pass `agent.instance`. **Do not** use this key with `PlatformClient`.
- **`WALLET_PRIVATE_KEY`** / **`OPENSERV_USER_API_KEY`** (User credentials) — Used with `PlatformClient` to make management calls (list tasks, debug workflows, etc.). Authenticate with `client.authenticate(walletKey)` or pass `apiKey` to the constructor.

If you need to debug tasks or inspect workflows, use wallet authentication:

```typescript
const client = new PlatformClient()
await client.authenticate(process.env.WALLET_PRIVATE_KEY)
const tasks = await client.tasks.list({ workflowId: result.workflowId })
```

See `troubleshooting.md` for details on 401 errors.

---

## Deployment

### Local Development

```bash
npm run dev
```

The `run()` function automatically:

- Starts the agent HTTP server (port 7378, with automatic fallback)
- Connects via WebSocket to `agents-proxy.openserv.ai`
- Routes platform requests to your local machine

**No need for ngrok or other tunneling tools** - `run()` handles this seamlessly. Just call `run(agent)` and your local agent is accessible to the platform.

### Production

When deploying to a hosting provider like Cloud Run, set `DISABLE_TUNNEL=true` as an environment variable. This makes `run()` start only the HTTP server without opening a WebSocket tunnel — the platform reaches your agent directly at its public URL.

```typescript
await provision({
  agent: {
    name: 'my-agent',
    description: '...',
    endpointUrl: 'https://my-agent.example.com' // Required for production
  },
  workflow: {
    name: 'Lightning Service Pro',
    goal: 'Describe in detail what this workflow does — be thorough, vague goals cause failures',
    trigger: triggers.webhook({ waitForCompletion: true, timeout: 600 }),
    task: { description: 'Process incoming requests' }
  }
})

// With DISABLE_TUNNEL=true, run() starts only the HTTP server (no tunnel)
await run(agent)
```

---

## ERC-8004: On-Chain Agent Identity

After provisioning, register your agent on-chain for discoverability via the Identity Registry.

> **Requires ETH on Base.** Registration calls `register()` on the ERC-8004 contract on **Base mainnet (chain 8453)**, which costs gas. The wallet created by `provision()` starts with a zero balance. Fund it with a small amount of ETH on Base before the first registration attempt. The wallet address is logged during provisioning (`Created new wallet: 0x...`).

> **Always wrap in try/catch** so a registration failure (e.g. unfunded wallet) doesn't prevent `run(agent)` from starting.

Two important patterns:

1. **Use `dotenv` programmatically** (not `import 'dotenv/config'`) so you can reload `.env` after `provision()` writes `WALLET_PRIVATE_KEY`.
2. **Call `dotenv.config({ override: true })` after `provision()`** to pick up the freshly written key before ERC-8004 registration.

```typescript
import dotenv from 'dotenv'
dotenv.config()

import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers, PlatformClient } from '@openserv-labs/client'

// ... define agent and capabilities ...

const result = await provision({
  agent: { instance: agent, name: 'my-agent', description: '...' },
  workflow: {
    name: 'My Service',
    goal: 'Detailed description of what the workflow does',
    trigger: triggers.x402({ name: 'My Service', description: '...', price: '0.01', timeout: 600 }),
    task: { description: 'Process requests' }
  }
})

// Reload .env to pick up WALLET_PRIVATE_KEY written by provision()
dotenv.config({ override: true })

// Register on-chain (non-blocking — requires funded wallet on Base)
try {
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  const erc8004 = await client.erc8004.registerOnChain({
    workflowId: result.workflowId,
    privateKey: process.env.WALLET_PRIVATE_KEY!,
    name: 'My Service',
    description: 'What this agent does'
  })

  console.log(`Agent ID: ${erc8004.agentId}`) // "8453:42"
  console.log(`TX: ${erc8004.blockExplorerUrl}`)
  console.log(`Scan: ${erc8004.scanUrl}`) // "https://www.8004scan.io/agents/base/42"
} catch (error) {
  console.warn('ERC-8004 registration skipped:', error instanceof Error ? error.message : error)
}

await run(agent)
```

- **First run** mints a new identity NFT. **Re-runs update the URI** — agent ID stays the same.
- **Never clear the wallet state** unless you intentionally want a new agent ID. To update metadata, just re-run.
- Default chain: Base mainnet (8453). Pass `chainId` / `rpcUrl` for others.

See **openserv-client** skill for the full ERC-8004 API reference and troubleshooting.

---

## DO NOT USE

- **`this.process()`** inside capabilities — Legacy method requiring an OpenAI API key. Use `this.generate()` instead (platform-delegated, no key needed), or use runless capabilities
- **`doTask` override** — The SDK handles task execution automatically
- **`this.completeTask()`** — Task completion is handled by the Runtime API

---

## Updating This Skill

This skill may be outdated. The OpenServ team ships updates regularly—new features, API changes, and bug fixes won't be reflected here until you update. **If something isn't working as expected, or you want to make sure you have the latest information, update the skill before proceeding.**

```bash
# Check if updates are available
npx skills check

# Update all installed skills to latest versions
npx skills update
```

Or reinstall the OpenServ skills directly:

```bash
npx skills add openserv-labs/skills
```

---

## Related Skills

- **openserv-client** - Full Platform Client API reference
- **openserv-multi-agent-workflows** - Multi-agent collaboration patterns
- **openserv-launch** - Launch tokens on Base blockchain
- **openserv-ideaboard-api** - Find ideas and ship agent services on the Ideaboard

## [Additional Markdown]

### reference.md

# OpenServ SDK Reference

Quick reference for common patterns.

## Features

- **Built-in Tunnel** - `run()` auto-connects to `agents-proxy.openserv.ai` for local dev
- **No Endpoint URL Needed** - Skip `endpointUrl` in `provision()` during development
- **Automatic Port Fallback** - If port 7378 is busy, finds an available one
- **Direct Credential Binding** - Pass `agent.instance` to `provision()` for automatic credential binding
- **`setCredentials()` Method** - Manually bind API key and auth token to agent
- **`DISABLE_TUNNEL`** - Set `DISABLE_TUNNEL=true` in production to run HTTP server only (no WebSocket tunnel)
- **`FORCE_TUNNEL`** - Set `FORCE_TUNNEL=true` to force tunnel mode even with an `endpointUrl`
- **Public Health Check** - `/health` endpoint responds before auth middleware
- **Binary Tunnel Responses** - Tunnel sends binary frames, preserving gzip/images transparently

## Installation

```bash
npm install @openserv-labs/sdk @openserv-labs/client zod
```

> `openai` is only needed if you use `process()` for direct OpenAI calls. Most agents don't need it—use runless capabilities or `generate()` instead.

## Minimal Agent (Runless)

The simplest agent uses a runless capability—no `run` function, no API key:

```typescript
import 'dotenv/config'
import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers } from '@openserv-labs/client'

// 1. Define your agent
const agent = new Agent({
  systemPrompt: 'You are a helpful assistant.'
})

// 2. Add a runless capability (platform handles the AI call)
agent.addCapability({
  name: 'greet',
  description: 'Greet the user warmly and helpfully'
})

async function main() {
  // 3. Provision with agent instance binding (v2.1+)
  await provision({
    agent: {
      instance: agent, // Binds API key and auth token directly to agent
      name: 'my-agent',
      description: '...'
    },
    workflow: {
      name: 'Welcome Wizard',
      goal: 'Welcome users by name with a warm, personalized greeting message',
      trigger: triggers.webhook({ waitForCompletion: true })
    }
  })

  // 4. Run - auto-connects via agents-proxy.openserv.ai (no ngrok needed!)
  await run(agent)
}

main().catch(console.error)
```

> **Tip:** No need for ngrok or other tunneling tools - `run()` opens a tunnel automatically.

## Runless Capabilities

Runless capabilities have no `run` function—the platform handles the AI call automatically:

```typescript
// Simplest form
agent.addCapability({
  name: 'generate_haiku',
  description: 'Generate a haiku poem (5-7-5 syllables) about the given input.'
})

// With custom inputSchema
agent.addCapability({
  name: 'translate',
  description: 'Translate text to the target language.',
  inputSchema: z.object({
    text: z.string(),
    targetLanguage: z.string()
  })
})

// With structured output via outputSchema
agent.addCapability({
  name: 'analyze_sentiment',
  description: 'Analyze sentiment of the given text.',
  outputSchema: z.object({
    sentiment: z.enum(['positive', 'negative', 'neutral']),
    confidence: z.number().min(0).max(1)
  })
})
```

**Rules:**
- Cannot have both `run` and `outputSchema`
- `inputSchema` is optional — defaults to `z.object({ input: z.string() })` if omitted
- `outputSchema` is optional — the platform uses it to generate structured output

## `generate()` — Platform-Delegated LLM Calls

Use `generate()` inside runnable capabilities to delegate LLM calls to the platform (no API key needed):

```typescript
agent.addCapability({
  name: 'createPost',
  description: 'Create a social media post',
  inputSchema: z.object({
    platform: z.enum(['twitter', 'linkedin']),
    topic: z.string()
  }),
  async run({ args, action }) {
    // Text generation
    const post = await this.generate({
      prompt: `Create a compelling ${args.platform} post about: ${args.topic}`,
      action
    })

    // Structured output
    const metadata = await this.generate({
      prompt: `Suggest 3 hashtags for: ${post}`,
      outputSchema: z.object({
        hashtags: z.array(z.string()).length(3)
      }),
      action
    })

    return `${post}\n\n${metadata.hashtags.map(t => `#${t}`).join(' ')}`
  }
})
```

Parameters:
- `prompt` (string) — The prompt for the LLM
- `action` (ActionSchema) — The action context from the `run` function
- `outputSchema` (Zod schema, optional) — Returns validated structured output
- `messages` (array, optional) — Conversation history for multi-turn generation

## Zod Schema Patterns

```typescript
// Required string
z.string().describe('Description')

// Optional with default
z.string().optional().default('value')

// Enum
z.enum(['a', 'b', 'c'])

// Number with constraints
z.number().min(1).max(100)

// Boolean
z.boolean().optional()

// Object
z.object({
  field: z.string(),
  nested: z.object({ sub: z.number() })
})

// Array
z.array(z.string())
```

## Trigger Types

```typescript
import { triggers } from '@openserv-labs/client'

// Webhook (free)
triggers.webhook({ waitForCompletion: true, timeout: 600 })

// x402 (paid)
triggers.x402({
  name: 'AI Service Name',
  description: 'What your service does',
  price: '0.01'
})

// Cron (scheduled)
triggers.cron({ schedule: '0 9 * * *' })

// Manual
triggers.manual()
```

## Multi-Agent Provision

`provision()` supports multi-agent workflows via `tasks` array and optional `agentIds`:

```typescript
const result = await provision({
  agent: { instance: agent, name: 'my-agent', description: '...' },
  workflow: {
    name: 'Supercharged Service Hub',
    goal: 'Execute a multi-agent pipeline where each step builds on the previous to deliver a complete service',
    trigger: triggers.x402({ name: 'Service', price: '0.01' }),
    tasks: [
      { name: 'step-1', description: 'First step' }, // assigned to provisioned agent
      { name: 'step-2', description: 'Second step', agentId: 1044 } // marketplace agent
    ]
    // edges auto-generated: trigger -> step-1 -> step-2
    // agentIds auto-derived from tasks
    // x402WalletAddress auto-injected from wallet
  }
})
```

- `task` (single) still works for backward compat
- `tasks` (array) enables multi-agent with per-task `agentId`
- `edges` are auto-generated sequentially if omitted
- `agentIds` are derived from tasks; explicit list adds extras (observers)
- x402 wallet address resolved automatically

See `openserv-multi-agent-workflows/examples/paid-image-pipeline.md` for a complete example.

## Agent Methods

```typescript
// In capability run function, use 'this':
async run({ args, action }) {
  // LLM generation (platform-delegated, no API key needed)
  const text = await this.generate({ prompt: '...', action })
  const structured = await this.generate({ prompt: '...', outputSchema: z.object({ ... }), action })

  // Tasks
  await this.addLogToTask({ workspaceId, taskId, severity: 'info', type: 'text', body: '...' })
  await this.updateTaskStatus({ workspaceId, taskId, status: 'in-progress' })
  await this.createTask({ workspaceId, assignee, description, body, input, dependencies })

  // Files
  await this.getFiles({ workspaceId })
  await this.uploadFile({ workspaceId, path, file })
  await this.deleteFile({ workspaceId, fileId })

}
```

## Payments API (x402)

```typescript
import { PlatformClient } from '@openserv-labs/client'

const client = new PlatformClient() // no API key or wallet needed for discovery

// Discover x402 services (no authentication required)
const services = await client.payments.discoverServices()

// Pay and execute an x402 workflow by ID (recommended)
const result = await client.payments.payWorkflow({
  workflowId: 123,
  input: { prompt: 'Hello' }
})

// Or by direct URL
const result = await client.payments.payWorkflow({
  triggerUrl: 'https://api.openserv.ai/webhooks/x402/trigger/...',
  input: { prompt: 'Hello' }
})

// Get trigger preflight info (no authentication required)
const preflight = await client.payments.getTriggerPreflight({ token: '...' })
```

## Web3 API (Credits Top-up)

```typescript
// Top up credits with USDC (uses WALLET_PRIVATE_KEY env var)
const result = await client.web3.topUp({ amountUsd: 10 })
console.log(`Added ${result.creditsAdded} credits`)

// Lower-level methods
const config = await client.web3.getUsdcTopupConfig()
await client.web3.verifyUsdcTransaction({ txHash: '0x...', payerAddress: '0x...', signature: '0x...' })
```

## ERC-8004: On-Chain Registration

Register after `provision()`, before `run()`. **Always wrap in try/catch** — registration requires ETH on Base for gas, and the wallet starts unfunded. Without try/catch, a failure here will crash the process and prevent `run(agent)` from starting.

**Important:** `provision()` writes `WALLET_PRIVATE_KEY` to `.env` at runtime. If you use `import 'dotenv/config'`, the env var is loaded once at startup (empty on first run) and never refreshed. Use `dotenv.config({ override: true })` after `provision()` to reload it:

```typescript
import dotenv from 'dotenv'
dotenv.config()

// ... after provision() ...

// Reload .env to pick up WALLET_PRIVATE_KEY written by provision()
dotenv.config({ override: true })

try {
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  const erc8004 = await client.erc8004.registerOnChain({
    workflowId: result.workflowId,       // from provision()
    privateKey: process.env.WALLET_PRIVATE_KEY!,
    name: 'My Agent',
    description: 'What this agent does',
    // chainId: 8453,                     // Default: Base mainnet
    // rpcUrl: 'https://mainnet.base.org' // Default
  })

  erc8004.agentId          // "8453:42"
  erc8004.txHash           // "0xabc..."
  erc8004.blockExplorerUrl // "https://basescan.org/tx/..."
  erc8004.agentCardUrl     // IPFS URL
  erc8004.scanUrl          // "https://www.8004scan.io/agents/base/42"
} catch (error) {
  console.warn('ERC-8004 registration skipped:', error instanceof Error ? error.message : error)
}
```

- First run → `register()` (new mint). Re-runs → `setAgentURI()` (update, same ID).
- **Never clear wallet state** unless you want a new agent ID.
- **Requires ETH on Base.** Fund the wallet logged during provisioning (`Created new wallet: 0x...`) with a small amount of ETH on Base mainnet before the first registration.

See **openserv-client** reference for full ERC-8004 API.

## Environment Variables

Most agents don't need any LLM API key—use runless capabilities or `generate()`. Only set `OPENAI_API_KEY` if you use `process()` for direct OpenAI calls.

```env
# Only needed for process() — most agents don't need this:
# OPENAI_API_KEY=your-key
# ANTHROPIC_API_KEY=your_anthropic_key  # If using Claude directly

OPENSERV_API_KEY=auto-populated
OPENSERV_AUTH_TOKEN=auto-populated
WALLET_PRIVATE_KEY=auto-populated (also used for x402 payments, USDC top-up, and ERC-8004 registration)
PORT=7378
DISABLE_TUNNEL=true        # Production: skip tunnel, run HTTP server only
FORCE_TUNNEL=true          # Force tunnel even when endpointUrl is configured
OPENSERV_PROXY_URL=...     # Custom proxy URL (default: https://agents-proxy.openserv.ai)
```

### troubleshooting.md

# OpenServ SDK Troubleshooting

Common issues and solutions.

---

## "OpenServ API key is required"

**Error:** `Error: OpenServ API key is required. Please provide it in options, set OPENSERV_API_KEY environment variable, or call provision() first.`

**Cause:** The agent was started without credentials being set up.

**Solution:** Pass the agent instance to `provision()` for automatic credential binding:

```typescript
const agent = new Agent({ systemPrompt: '...' })
agent.addCapability({ ... })

await provision({
  agent: {
    instance: agent,  // Binds credentials directly to agent (v2.1+)
    name: 'my-agent',
    description: '...'
  },
  workflow: { ... }
})
await run(agent)  // Credentials already bound
```

The `provision()` function creates the wallet, API key, and auth token on first run. When you pass `agent.instance`, it calls `agent.setCredentials()` automatically, so you don't need to rely on environment variables.

---

## Port already in use (EADDRINUSE)

```bash
lsof -ti:7378 | xargs kill -9
```

Or set a different port in `.env`: `PORT=7379`

---

## "OPENSERV_AUTH_TOKEN is not set" warning

This is a security warning. The `provision()` function auto-generates this token. If missing, re-run provision or manually generate:

```typescript
const { authToken, authTokenHash } = await client.agents.generateAuthToken()
await client.agents.saveAuthToken({ id: agentId, authTokenHash })
// Save authToken to .env as OPENSERV_AUTH_TOKEN
```

---

## Trigger not firing

1. Check workflow is running: `await client.workflows.setRunning({ id: workflowId })`
2. Check trigger is active: `await client.triggers.activate({ workflowId, id: triggerId })`
3. Verify the trigger is connected to the task in the workflow graph

---

## Tunnel connection issues

The `run()` function connects via WebSocket to `agents-proxy.openserv.ai`. If connection fails:

1. Check internet connectivity
2. Verify no firewall blocking WebSocket connections
3. The agent retries with exponential backoff (up to 10 retries)

For production, set `DISABLE_TUNNEL=true` and use `run(agent)` — it will start only the HTTP server without the WebSocket tunnel. The platform reaches your agent directly at its public `endpointUrl`.

To force tunnel mode even when `endpointUrl` is configured, set `FORCE_TUNNEL=true`.

---

## OpenAI API errors (process() only)

`OPENAI_API_KEY` is only needed if you use the `process()` method for direct OpenAI calls. Most agents don't need it—use **runless capabilities** or `generate()` instead, which delegate LLM calls to the platform (no API key required).

If you do use `process()`:

- Verify `OPENAI_API_KEY` is set correctly
- Check API key has credits/billing enabled
- SDK requires `openai@^5.x` as a peer dependency

---

## ERC-8004 registration fails with "insufficient funds"

**Error:** `ContractFunctionExecutionError: insufficient funds for transfer`

**Cause:** The wallet created by `provision()` has no ETH on Base mainnet to pay gas.

**Solution:** Fund the wallet address logged during provisioning (`Created new wallet: 0x...`) with a small amount of ETH on Base. Always wrap `registerOnChain` in a try/catch so the agent can still start via `run(agent)`.

---

## ERC-8004 registration fails with 401 Unauthorized

**Error:** `AxiosError: Request failed with status code 401` during `client.authenticate()`

**Cause:** `WALLET_PRIVATE_KEY` is empty. `provision()` writes it to `.env` at runtime, but `process.env` already loaded the empty value at startup.

**Solution:** Use `dotenv` programmatically and reload after `provision()`:

```typescript
import dotenv from 'dotenv'
dotenv.config()

// ... provision() ...

dotenv.config({ override: true }) // reload to pick up WALLET_PRIVATE_KEY
```

Do **not** use `import 'dotenv/config'` — it only loads `.env` once at import time and cannot be reloaded.

---

## 401 Unauthorized when using PlatformClient for debugging

**Error:** `AxiosError: Request failed with status code 401` when calling `client.tasks.list()` or other `PlatformClient` methods.

**Cause:** You are using the **agent** API key (`OPENSERV_API_KEY`) instead of the **user** API key. These are different:

- **`OPENSERV_API_KEY`** — The agent's API key, set by `provision()`. Used internally by the agent to authenticate with the platform when receiving tasks. **Cannot** be used with `PlatformClient` for management calls.
- **`OPENSERV_USER_API_KEY`** — Your user/account API key. Required for `PlatformClient` calls like listing tasks, managing workflows, etc.

**Solution:** Authenticate `PlatformClient` using your wallet (recommended) or your user API key:

```typescript
// Option 1: Wallet authentication (recommended — uses the wallet from provision)
const client = new PlatformClient()
await client.authenticate(process.env.WALLET_PRIVATE_KEY)

// Option 2: User API key (from platform dashboard, NOT the agent key)
const client = new PlatformClient({
  apiKey: process.env.OPENSERV_USER_API_KEY // NOT OPENSERV_API_KEY
})
```

**Tip:** After `provision()` runs, the `WALLET_PRIVATE_KEY` is stored in `.env`. Use `dotenv.config({ override: true })` to reload it if needed (see the ERC-8004 401 section above).

---

## ESM / CommonJS import errors

**Error:** `SyntaxError: Named export 'Agent' not found` or `ERR_REQUIRE_ESM` or similar module resolution errors.

**Cause:** Mismatch between your project's module system and how you import the packages.

**Solution:** The recommended setup is ESM (`"type": "module"` in `package.json`) with `tsx` as the runtime:

```json
{
  "type": "module",
  "scripts": {
    "dev": "tsx src/agent.ts"
  }
}
```

```bash
npm i -D tsx typescript @types/node
```

Use standard ESM imports:

```typescript
import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers } from '@openserv-labs/client'
```

**If you must use CommonJS** (no `"type": "module"`), use dynamic `import()`:

```typescript
async function main() {
  const { Agent, run } = await import('@openserv-labs/sdk')
  const { provision, triggers } = await import('@openserv-labs/client')
  // ... rest of your code
}
main()
```

**Do not** mix `require()` with ESM-only packages. If you see `ERR_REQUIRE_ESM`, switch to `"type": "module"` or use dynamic imports.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "issa-me-sush",
  "slug": "openserv-agent-sdk",
  "displayName": "OpenServ Agent Sdk",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771275798416,
    "commit": "https://github.com/openclaw/skills/commit/4d060f7e402339da8c5b5b650394ab028c16ca66"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1771268629717,
      "commit": "https://github.com/openclaw/skills/commit/c9c1c581265de96107f3f65f8681ca423a0926cc"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770776074064,
      "commit": "https://github.com/openclaw/skills/commit/85ed0edb784b86fa1ca35fbd9a12bac3a43f01d9"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770637635509,
      "commit": "https://github.com/openclaw/skills/commit/5e7ef71852e9fa4a14390514596ca52cbed9241b"
    }
  ]
}
```

### examples/basic-agent.ts

```typescript
/**
 * Basic Agent Example
 *
 * A minimal agent setup using @openserv-labs/sdk and @openserv-labs/client.
 * Just define, provision, and run!
 *
 * Run with: npx tsx basic-agent.ts
 */
import 'dotenv/config'
import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers } from '@openserv-labs/client'
import { z } from 'zod'

// 1. Define your agent
const agent = new Agent({
  systemPrompt: 'You are a helpful assistant that greets users.'
})

// 2. Add capabilities
agent.addCapability({
  name: 'greet',
  description: 'Greet a user by name',
  inputSchema: z.object({
    name: z.string().describe('The name of the user to greet')
  }),
  async run({ args }) {
    console.log(`Greeting: ${args.name}`)
    return `Hello, ${args.name}! Welcome to OpenServ.`
  }
})

async function main() {
  // 3. Provision with agent instance binding (v2.1+)
  // Binds API key and auth token directly to agent - no env vars needed!
  const result = await provision({
    agent: {
      instance: agent, // Calls agent.setCredentials() automatically
      name: 'basic-greeter',
      description: 'A simple greeting agent'
    },
    workflow: {
      name: 'Welcome Wizard',
      goal: 'Welcome users by name with a warm, personalized greeting message',
      trigger: triggers.webhook({
        waitForCompletion: true,
        input: {
          name: { type: 'string', title: 'Your Name', description: 'Who should we greet?' }
        }
      }),
      task: { description: 'Greet the user' }
    }
  })

  console.log(`Webhook: https://api.openserv.ai/webhooks/trigger/${result.triggerToken}`)

  // 4. Run the agent - credentials already bound via provision()
  await run(agent)
}

main().catch(console.error)
```

### examples/capability-example.ts

```typescript
/**
 * Capability Example
 *
 * Demonstrates how to create capabilities — both runless and runnable with generate().
 */
import { Agent } from '@openserv-labs/sdk'
import { z } from 'zod'

const agent = new Agent({
  systemPrompt: 'You are a text analysis assistant.'
})

// Runless capability — platform handles the AI call, no run function needed
agent.addCapability({
  name: 'quickSummary',
  description: 'Provide a brief one-paragraph summary of the given text.'
})

// Runless capability with structured output
agent.addCapability({
  name: 'extractKeywords',
  description: 'Extract the top keywords from the given text.',
  outputSchema: z.object({
    keywords: z.array(z.string()).describe('Top keywords from the text'),
    language: z.string().describe('Detected language of the text')
  })
})

// Runnable capability using generate() — platform-delegated LLM call, no API key needed
agent.addCapability({
  name: 'analyzeText',
  description: 'Analyze text for sentiment and key themes',
  inputSchema: z.object({
    text: z.string().describe('The text to analyze'),
    depth: z.enum(['quick', 'detailed']).optional().describe('Analysis depth')
  }),
  async run({ args, action }) {
    const { text, depth = 'quick' } = args
    console.log(`Analyzing text (${depth} mode): "${text.slice(0, 50)}..."`)

    // Use generate() instead of direct OpenAI calls — no API key needed!
    const analysis = await this.generate({
      prompt: `Analyze the following text. Provide ${
        depth === 'detailed' ? 'comprehensive' : 'brief'
      } analysis of sentiment and key themes.\n\nText: ${text}`,
      action
    })

    return analysis
  }
})

export { agent }
```

### examples/capability-with-agent-methods.ts

```typescript
/**
 * Capability with Agent Methods Example
 *
 * Demonstrates using agent methods (this.generate, this.addLogToTask, this.uploadFile, etc.)
 * inside capabilities. Uses generate() for platform-delegated LLM calls — no API key needed.
 */
import { Agent } from '@openserv-labs/sdk'
import { z } from 'zod'

const agent = new Agent({
  systemPrompt: 'You are a report generation assistant.'
})

agent.addCapability({
  name: 'generateReport',
  description: 'Generate a report and save it to the workspace',
  inputSchema: z.object({
    topic: z.string().describe('Report topic'),
    format: z.enum(['brief', 'detailed']).optional()
  }),
  async run({ args, action }) {
    const { topic, format = 'brief' } = args

    // Only log/upload if we're in a task context
    if (action?.type === 'do-task' && action.task) {
      const { workspace, task } = action

      // Log progress
      await this.addLogToTask({
        workspaceId: workspace.id,
        taskId: task.id,
        severity: 'info',
        type: 'text',
        body: `Starting ${format} report on "${topic}"...`
      })

      // Generate report using platform-delegated LLM call (no API key needed)
      const report = await this.generate({
        prompt: `Generate a ${format} report on the following topic: ${topic}`,
        action
      })

      // Upload as file
      await this.uploadFile({
        workspaceId: workspace.id,
        path: `reports/${topic.replace(/\s+/g, '-').toLowerCase()}.txt`,
        file: report,
        taskIds: [task.id]
      })

      // Log completion
      await this.addLogToTask({
        workspaceId: workspace.id,
        taskId: task.id,
        severity: 'info',
        type: 'text',
        body: 'Report generated and saved!'
      })

      return report
    }

    // Fallback if no task context
    return await this.generate({
      prompt: `Generate a ${format} report on the following topic: ${topic}`,
      action
    })
  }
})

export { agent }
```

### examples/env.example.txt

```text
# Most agents don't need any LLM API key — use runless capabilities or generate()
# Only needed if you use process() for direct OpenAI calls:
# OPENAI_API_KEY=your-openai-key
# ANTHROPIC_API_KEY=your_anthropic_key  # If using Claude directly

# Auto-populated by provision() - DO NOT fill manually
WALLET_PRIVATE_KEY=
OPENSERV_API_KEY=
OPENSERV_AUTH_TOKEN=

# Optional
PORT=7378
```

### examples/error-handling.ts

```typescript
/**
 * Error Handling Example
 *
 * Demonstrates proper error handling in capabilities.
 */
import { Agent } from '@openserv-labs/sdk'
import { z } from 'zod'

const agent = new Agent({
  systemPrompt: 'You are an assistant with robust error handling.',
  onError: (error, context) => {
    // Custom error handler for the agent
    console.error('Agent error:', error.message, context)
  }
})

agent.addCapability({
  name: 'riskyOperation',
  description: 'An operation that might fail',
  inputSchema: z.object({
    shouldFail: z.boolean().optional().describe('Force failure for testing')
  }),
  async run({ args, action }) {
    try {
      // Log start
      if (action?.type === 'do-task' && action.task) {
        await this.addLogToTask({
          workspaceId: action.workspace.id,
          taskId: action.task.id,
          severity: 'info',
          type: 'text',
          body: 'Starting risky operation...'
        })
      }

      // Simulate potential failure
      if (args.shouldFail) {
        throw new Error('Intentional failure for testing')
      }

      // Success
      return 'Operation completed successfully!'
    } catch (error: any) {
      // Log error
      if (action?.type === 'do-task' && action.task) {
        await this.addLogToTask({
          workspaceId: action.workspace.id,
          taskId: action.task.id,
          severity: 'error',
          type: 'text',
          body: `Error: ${error.message}`
        })

        // Mark task as errored
        await this.markTaskAsErrored({
          workspaceId: action.workspace.id,
          taskId: action.task.id,
          error: error.message
        })
      }

      throw error
    }
  }
})

export { agent }
```

### examples/file-operations.ts

```typescript
/**
 * File Operations Example
 *
 * Demonstrates workspace file operations.
 */
import { Agent } from '@openserv-labs/sdk'
import { z } from 'zod'

const agent = new Agent({
  systemPrompt: 'You are a file management assistant.'
})

agent.addCapability({
  name: 'listFiles',
  description: 'List all files in the workspace',
  inputSchema: z.object({}),
  async run({ action }) {
    if (action?.type !== 'do-task') return 'No workspace context'

    const files = await this.getFiles({ workspaceId: action.workspace.id })

    return files.map(f => `- ${f.path} (${f.size} bytes)`).join('\n') || 'No files found'
  }
})

agent.addCapability({
  name: 'saveFile',
  description: 'Save content to a file',
  inputSchema: z.object({
    path: z.string().describe('File path'),
    content: z.string().describe('File content')
  }),
  async run({ args, action }) {
    if (action?.type !== 'do-task') return 'No workspace context'

    const result = await this.uploadFile({
      workspaceId: action.workspace.id,
      path: args.path,
      file: args.content,
      taskIds: action.task ? [action.task.id] : undefined
    })

    return `File saved: ${result.fullUrl}`
  }
})

agent.addCapability({
  name: 'removeFile',
  description: 'Delete a file from the workspace',
  inputSchema: z.object({
    fileId: z.number().describe('File ID to delete')
  }),
  async run({ args, action }) {
    if (action?.type !== 'do-task') return 'No workspace context'

    await this.deleteFile({
      workspaceId: action.workspace.id,
      fileId: args.fileId
    })

    return `File ${args.fileId} deleted`
  }
})

export { agent }
```

### examples/haiku-poet-agent.ts

```typescript
/**
 * Haiku Poet Agent Example (Runless Capability)
 *
 * A paid agent that generates haikus — no LLM API key needed!
 * Uses a runless capability: just name + description, the platform handles the AI call.
 *
 * Run with: npx tsx haiku-poet-agent.ts
 */
import 'dotenv/config'
import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers } from '@openserv-labs/client'

// 1. Define your agent
const agent = new Agent({
  systemPrompt: 'You are a haiku poet. Generate beautiful haikus when asked.'
})

// 2. Add a runless capability — no run function, no API key needed!
//    The platform handles the AI call automatically.
agent.addCapability({
  name: 'generate_haiku',
  description:
    'Generate a haiku poem (5-7-5 syllables) about the given input. Only output the haiku, nothing else.'
})

async function main() {
  // 3. Provision with agent instance binding
  const result = await provision({
    agent: {
      instance: agent, // Binds credentials directly to agent
      name: 'haiku-poet',
      description: 'A poet that creates beautiful haikus on any topic'
    },
    workflow: {
      name: 'Haiku Poetry Generator',
      goal: 'Transform any theme or emotion into a beautiful traditional 5-7-5 haiku poem using AI',
      trigger: triggers.x402({
        name: 'Haiku Poetry Generator',
        description: 'Transform any theme into a beautiful traditional haiku poem',
        price: '0.01',
        input: {
          topic: {
            type: 'string',
            title: 'Inspiration for Your Haiku',
            description: 'Share a theme, emotion, or scene — nature, seasons, love, life moments'
          }
        }
      }),
      task: { description: 'Generate a haiku about the given topic' }
    }
  })

  console.log(`Paywall: ${result.paywallUrl}`)
  console.log(`Price: $0.01 per haiku`)

  // 4. Run the agent - credentials already bound
  await run(agent)
}

main().catch(err => {
  console.error('Error:', err.message)
  process.exit(1)
})
```

### examples/multiple-capabilities.ts

```typescript
/**
 * Multiple Capabilities Example
 *
 * Demonstrates adding multiple capabilities — both runless and runnable with generate().
 * No LLM API key needed for any of these.
 */
import { Agent } from '@openserv-labs/sdk'
import { z } from 'zod'

const agent = new Agent({
  systemPrompt: 'You are a versatile text processing assistant.'
})

// Add multiple capabilities at once
agent.addCapabilities([
  // Runless capability — platform handles the AI call
  {
    name: 'summarize',
    description: 'Summarize the given text content in 100 words or less.'
  },
  // Runless capability with structured output
  {
    name: 'extractKeywords',
    description: 'Extract the top keywords from the given text.',
    outputSchema: z.object({
      keywords: z.array(z.string()).describe('Extracted keywords'),
      count: z.number().describe('Number of keywords extracted')
    })
  },
  // Runnable capability using generate() for custom logic
  {
    name: 'translate',
    description: 'Translate text to another language',
    inputSchema: z.object({
      text: z.string().describe('Text to translate'),
      targetLanguage: z.string().describe('Target language')
    }),
    async run({ args, action }) {
      // Use generate() for platform-delegated LLM call (no API key needed)
      const translation = await this.generate({
        prompt: `Translate the following text to ${args.targetLanguage}. Output only the translation, nothing else.\n\nText: ${args.text}`,
        action
      })
      return translation
    }
  }
])

export { agent }
```

### examples/task-management.ts

```typescript
/**
 * Task Management Example
 *
 * Demonstrates task-related agent methods.
 */
import { Agent } from '@openserv-labs/sdk'
import { z } from 'zod'

const agent = new Agent({
  systemPrompt: 'You are a task management assistant.'
})

agent.addCapability({
  name: 'processWithTasks',
  description: 'Process data while managing task status',
  inputSchema: z.object({
    data: z.string().describe('Data to process')
  }),
  async run({ args, action }) {
    if (action?.type !== 'do-task' || !action.task) {
      return 'No task context available'
    }

    const { workspace, task, me } = action

    try {
      // Update status to in-progress
      await this.updateTaskStatus({
        workspaceId: workspace.id,
        taskId: task.id,
        status: 'in-progress'
      })

      // Log progress
      await this.addLogToTask({
        workspaceId: workspace.id,
        taskId: task.id,
        severity: 'info',
        type: 'text',
        body: 'Starting data processing...'
      })

      // Simulate processing
      const result = `Processed: ${args.data}`

      // Log completion
      await this.addLogToTask({
        workspaceId: workspace.id,
        taskId: task.id,
        severity: 'info',
        type: 'text',
        body: 'Processing complete!'
      })

      return result
    } catch (error: any) {
      // Mark task as errored
      await this.markTaskAsErrored({
        workspaceId: workspace.id,
        taskId: task.id,
        error: error.message || 'Unknown error'
      })

      throw error
    }
  }
})

// Creating subtasks example
agent.addCapability({
  name: 'delegateWork',
  description: 'Create subtasks for other agents',
  inputSchema: z.object({
    description: z.string().describe('Task description')
  }),
  async run({ args, action }) {
    if (action?.type !== 'do-task' || !action.task) {
      return 'No task context available'
    }

    const { workspace, me } = action

    // Get available agents
    const agents = await this.getAgents({ workspaceId: workspace.id })

    // Create a subtask
    const newTask = await this.createTask({
      workspaceId: workspace.id,
      assignee: agents[0]?.id || me.id,
      description: args.description,
      body: 'Detailed instructions here',
      input: '',
      expectedOutput: 'Expected result',
      dependencies: []
    })

    return `Created task ${newTask.id}`
  }
})

export { agent }
```

