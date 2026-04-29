---
name: openserv-client
description: Complete guide to using @openserv-labs/client for managing agents, workflows, triggers, and tasks on the OpenServ Platform. Covers provisioning, authentication, x402 payments, ERC-8004 on-chain identity, and the full Platform API. IMPORTANT - Always read the companion skill openserv-agent-sdk alongside this skill, as both packages are required to build any agent. Read reference.md for the full API reference.
---

# OpenServ Client

The `@openserv-labs/client` package is the TypeScript client for the OpenServ Platform API. You use it whenever your code needs to talk to the platform—to register an agent, create workflows, set up triggers, or run tasks.

## Why you need this package

Your agent (built with `@openserv-labs/sdk`) runs on your machine or server. The platform doesn’t know about it until you tell it: what the agent is, where it’s reachable, and how it can be triggered. The client is how you do that. It lets you create a platform account (or reuse one), register your agent, define workflows and triggers (webhook, cron, manual, or x402 paid), and bind credentials so your agent can accept tasks. Without it, your agent would have no way to get onto the platform or receive work.

## What you can do with it

- **Provision** — One-shot setup: create or reuse an account (via wallet), register the agent, create a workflow with trigger and task, and get API key and auth token. Typically you call `provision()` once per app startup; it’s idempotent.
- **Platform API** — Full control via `PlatformClient`: create and list agents, workflows, triggers, and tasks; fire triggers; run workflows; manage credentials. Use this when you need more than the default provision flow.
- **Model Parameters** — Configure which LLM model and parameters the platform uses for your agent's tasks. Set `model_parameters` on agent creation/update or via `provision()`.
- **Models API** — Discover available LLM models and their parameter schemas via `client.models.list()`.
- **x402 payments** — Expose your agent behind a paywall; callers pay per request (e.g. USDC) before the task runs. Provision can set up an x402 trigger and return a paywall URL.
- **ERC-8004 on-chain identity** — Register your agent on-chain (Base), mint an identity NFT, and publish service metadata to IPFS so others can discover and pay your agent in a standard way.

**Reference:** `reference.md` (full API) · `troubleshooting.md` (common issues) · `examples/` (runnable code)

## Installation

```bash
npm install @openserv-labs/client
```

---

## Quick Start: Just `provision()` + `run()`

**The simplest deployment is just two calls: `provision()` and `run()`.** That's it.

You need an account on the platform to register agents and workflows. The easiest way is to let `provision()` create one for you: it creates a wallet and signs you up with it (no email required). That account is reused on every run.

See `examples/agent.ts` for a complete runnable example.

> **Key Point:** `provision()` is **idempotent**. Call it every time your app starts - no need to check `isProvisioned()` first.

### What `provision()` Does

1. Creates or reuses an Ethereum wallet (and platform account if new)
2. Authenticates with the OpenServ platform
3. Creates or updates the agent (idempotent)
4. Generates API key and auth token
5. **Binds credentials to agent instance** (if `agent.instance` is provided)
6. Creates or updates the workflow with trigger and task
7. Creates workflow graph (edges linking trigger to task)
8. Activates trigger and sets workflow to running
9. Persists state to `.openserv.json`

### Workflow Name & Goal

The `workflow` config requires two important properties:

- **`name`** (string) - This becomes the **agent name in ERC-8004**. Make it polished, punchy, and memorable — this is the public-facing brand name users see. Think product launch, not variable name. Examples: `'Viral Content Engine'`, `'Crypto Alpha Scanner'`, `'Life Catalyst Pro'`.
- **`goal`** (string, required) - A detailed description of what the workflow accomplishes. Must be descriptive and thorough — short or vague goals will cause API calls to fail. Write at least a full sentence explaining the workflow's purpose.

```typescript
workflow: {
  name: 'Deep Research Pro',
  goal: 'Research any topic in depth, synthesize findings from multiple sources, and produce a comprehensive report with citations',
  trigger: triggers.webhook({ waitForCompletion: true, timeout: 600 }),
  task: { description: 'Research the given topic' }
}
```

### Agent Instance Binding (v1.1+)

Pass your agent instance to `provision()` for automatic credential binding:

```typescript
const agent = new Agent({ systemPrompt: '...' })

await provision({
  agent: {
    instance: agent, // Calls agent.setCredentials() automatically
    name: 'my-agent',
    description: '...',
    model_parameters: { model: 'gpt-5', verbosity: 'medium', reasoning_effort: 'high' } // Optional
  },
  workflow: { ... }
})

// agent now has apiKey and authToken set - ready for run()
await run(agent)
```

This eliminates the need to manually set `OPENSERV_API_KEY` environment variables.

### Model Parameters

The optional `model_parameters` field controls which LLM model and parameters the platform uses when executing tasks for your agent (including runless capabilities and `generate()` calls). If not provided, the platform default is used.

```typescript
await provision({
  agent: {
    instance: agent,
    name: 'my-agent',
    description: '...',
    model_parameters: {
      model: 'gpt-4o',
      temperature: 0.5,
      parallel_tool_calls: false
    }
  },
  workflow: { ... }
})
```

Discover available models and their parameters:

```typescript
const { models, default: defaultModel } = await client.models.list()
// models: [{ model: 'gpt-5', provider: 'openai', parameters: { ... } }, ...]
// default: 'gpt-5-mini'
```

### Provision Result

```typescript
interface ProvisionResult {
  agentId: number
  apiKey: string
  authToken?: string
  workflowId: number
  triggerId: string
  triggerToken: string
  paywallUrl?: string // For x402 triggers
  apiEndpoint?: string // For webhook triggers
}
```

---

## API Keys: Agent vs User

`provision()` creates two types of credentials. They are **not interchangeable**:

| Credential    | Env Variable            | Used By          | Purpose                                                                                                                                       |
| ------------- | ----------------------- | ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Agent API key | `OPENSERV_API_KEY`      | SDK internals    | Authenticates the agent when receiving tasks from the platform. Set automatically via `agent.instance`. **Do not** use with `PlatformClient`. |
| Wallet key    | `WALLET_PRIVATE_KEY`    | `PlatformClient` | Authenticates your account for management calls (list tasks, debug workflows, manage agents).                                                 |
| User API key  | `OPENSERV_USER_API_KEY` | `PlatformClient` | Alternative to wallet auth. Get from the platform dashboard.                                                                                  |

If you get a **401 Unauthorized** when using `PlatformClient`, you are likely using the agent API key by mistake. Use wallet authentication or the user API key instead.

---

## PlatformClient: Full API Access

For advanced use cases, use `PlatformClient` directly:

```typescript
import { PlatformClient } from '@openserv-labs/client'

// Using wallet authentication (recommended — uses wallet from provision)
const client = new PlatformClient()
await client.authenticate(process.env.WALLET_PRIVATE_KEY)

// Or using User API key (NOT the agent API key)
const client = new PlatformClient({
  apiKey: process.env.OPENSERV_USER_API_KEY // NOT OPENSERV_API_KEY
})
```

See `reference.md` for full API documentation on:

- `client.agents.*` - Agent management
- `client.workflows.*` - Workflow management
- `client.triggers.*` - Trigger management
- `client.tasks.*` - Task management
- `client.models.*` - Available LLM models and parameters
- `client.integrations.*` - Integration connections
- `client.payments.*` - x402 payments
- `client.web3.*` - Credits top-up

---

## Triggers Factory

Use the `triggers` factory for type-safe trigger configuration:

```typescript
import { triggers } from '@openserv-labs/client'

// Webhook (free, public endpoint)
triggers.webhook({
  input: { query: { type: 'string', description: 'Search query' } },
  waitForCompletion: true,
  timeout: 600
})

// x402 (paid API with paywall)
triggers.x402({
  name: 'AI Research Assistant',
  description: 'Get comprehensive research reports on any topic',
  price: '0.01',
  timeout: 600,
  input: {
    prompt: {
      type: 'string',
      title: 'Your Request',
      description: 'Describe what you would like the agent to do'
    }
  }
})

// Cron (scheduled)
triggers.cron({
  schedule: '0 9 * * *', // Daily at 9 AM
  timezone: 'America/New_York'
})

// Manual (platform UI only)
triggers.manual()
```

### Timeout

> **Important:** Always set `timeout` to at least **600 seconds** (10 minutes) for webhook and x402 triggers. Agents often take significant time to process requests — especially in multi-agent workflows or when performing research, content generation, or other complex tasks. A low timeout (e.g., 180s) will cause premature failures. When in doubt, err on the side of a longer timeout. For multi-agent pipelines with many sequential steps, consider 900 seconds or more.

### Input Schema

Define fields for webhook/x402 paywall UI:

```typescript
triggers.x402({
  name: 'Content Writer',
  description: 'Generate polished content on any topic',
  price: '0.01',
  input: {
    topic: {
      type: 'string',
      title: 'Content Topic',
      description: 'Enter the subject you want covered'
    },
    style: {
      type: 'string',
      title: 'Writing Style',
      enum: ['formal', 'casual', 'humorous'],
      default: 'casual'
    }
  }
})
```

### Cron Expressions

```
┌───────────── minute (0-59)
│ ┌───────────── hour (0-23)
│ │ ┌───────────── day of month (1-31)
│ │ │ ┌───────────── month (1-12)
│ │ │ │ ┌───────────── day of week (0-6, Sunday=0)
* * * * *
```

Common: `0 9 * * *` (daily 9 AM), `*/5 * * * *` (every 5 min), `0 9 * * 1-5` (weekdays 9 AM)

---

## State Management

```typescript
import { getProvisionedInfo, clearProvisionedState } from '@openserv-labs/client'

// Get stored IDs and tokens
const info = getProvisionedInfo('my-agent', 'My Awesome Workflow')

// Clear state (forces fresh creation)
clearProvisionedState()
```

---

## Discovering & Firing x402 Services

### Discover Available Services (No Auth Required)

`discoverServices()` lists all public x402-enabled workflows. **No authentication is needed** — you can call it on a bare `PlatformClient`:

```typescript
import { PlatformClient } from '@openserv-labs/client'

const client = new PlatformClient() // no API key or wallet needed
const services = await client.payments.discoverServices()

for (const service of services) {
  console.log(`${service.name}: $${service.x402Pricing}`)
  console.log(`URL: ${service.webhookUrl}`)
}
```

### Firing Triggers

```typescript
// By workflow ID (recommended — resolves the URL automatically)
const result = await client.triggers.fireWebhook({
  workflowId: 123,
  input: { query: 'hello world' }
})

// Or by direct URL
const result = await client.triggers.fireWebhook({
  triggerUrl: 'https://api.openserv.ai/webhooks/trigger/TOKEN',
  input: { query: 'hello world' }
})
```

#### x402 (Programmatic)

```typescript
// By workflow ID (recommended)
const result = await client.payments.payWorkflow({
  workflowId: 123,
  input: { prompt: 'Hello world' }
})

// Or by direct URL
const result = await client.payments.payWorkflow({
  triggerUrl: 'https://api.openserv.ai/webhooks/x402/trigger/TOKEN',
  input: { prompt: 'Hello world' }
})
```

---

## Environment Variables

| Variable                | Description                  | Required |
| ----------------------- | ---------------------------- | -------- |
| `OPENSERV_USER_API_KEY` | User API key (from platform) | Yes\*    |
| `WALLET_PRIVATE_KEY`    | Wallet for SIWE auth         | Yes\*    |
| `OPENSERV_API_URL`      | Custom API URL               | No       |

\*Either API key or wallet key required

---

## ERC-8004: On-Chain Agent Identity

Register your agent on-chain after provisioning. This mints an NFT on the Identity Registry and publishes your agent's service endpoints to IPFS.

> **Requires ETH on Base.** The wallet created by `provision()` starts with zero balance. Fund it with a small amount of ETH on Base mainnet before registration. Always wrap in try/catch so failures don't prevent `run(agent)` from starting.

> **Reload `.env` after `provision()`.** `provision()` writes `WALLET_PRIVATE_KEY` to `.env` at runtime, but `process.env` already loaded the empty value at startup. Use `dotenv.config({ override: true })` after `provision()` to pick up the freshly written key. See **openserv-agent-sdk** skill for the full dotenv pattern.

```typescript
import { PlatformClient } from '@openserv-labs/client'

// Reload .env to pick up WALLET_PRIVATE_KEY written by provision()
dotenv.config({ override: true })

try {
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  const erc8004 = await client.erc8004.registerOnChain({
    workflowId: result.workflowId,
    privateKey: process.env.WALLET_PRIVATE_KEY!,
    name: 'My Agent',
    description: 'What this agent does'
  })

  console.log(`Agent ID: ${erc8004.agentId}`) // "8453:42"
  console.log(`Explorer: ${erc8004.blockExplorerUrl}`)
  console.log(`Scan: ${erc8004.scanUrl}`) // "https://www.8004scan.io/agents/base/42"
} catch (error) {
  console.warn('ERC-8004 registration skipped:', error instanceof Error ? error.message : error)
}
```

- **First run** mints a new NFT. **Re-runs update the URI** — agent ID stays the same.
- Default chain is Base mainnet (8453). Pass `chainId` and `rpcUrl` for other chains.
- **Never clear the wallet state** unless you intentionally want a new agent ID.

See `reference.md` for the full ERC-8004 API (wallet management, chain helpers, troubleshooting).

---

## Cleanup

```typescript
await client.workflows.delete({ id: workflowId })
await client.agents.delete({ id: agentId })
clearProvisionedState()
```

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

- **openserv-agent-sdk** - Building agents with capabilities
- **openserv-multi-agent-workflows** - Multi-agent collaboration patterns
- **openserv-launch** - Launch tokens on Base blockchain
- **openserv-ideaboard-api** - Find ideas and ship agent services on the Ideaboard

## [Additional Markdown]

### reference.md

# OpenServ Client API Reference

Detailed API reference for PlatformClient methods.

For complete examples, see `examples/` folder.

## Provision API

The `provision()` function is the recommended way to deploy agents:

```typescript
import { provision, triggers } from '@openserv-labs/client'
import { Agent, run } from '@openserv-labs/sdk'

const agent = new Agent({ systemPrompt: '...' })

const result = await provision({
  agent: {
    instance: agent, // Binds credentials directly to agent (v1.1+)
    name: 'my-agent',
    description: 'Agent capabilities',
    // endpointUrl: 'https://...' // Optional for dev, required for production
    // model_parameters: { model: 'gpt-5', verbosity: 'medium', reasoning_effort: 'high' } // Optional
  },
  workflow: {
    name: 'Instant AI Concierge',
    goal: 'Receive incoming requests, analyze and process them, and return structured responses',
    trigger: triggers.webhook({ waitForCompletion: true }),
    task: { description: 'Process requests' }
  }
})

// result contains: agentId, apiKey, authToken, workflowId, triggerId, etc.
await run(agent)
```

### Workflow Config

- **`name`** (string) - The **agent name in ERC-8004**. Make it polished, punchy, and memorable (e.g., `'Crypto Alpha Scanner'`, `'AI Video Studio'`). This is the brand name users see — not a slug or kebab-case identifier.
- **`goal`** (string, required) - A detailed description of what the workflow accomplishes. Must be descriptive and thorough — short or vague goals will cause API calls to fail.
- **`trigger`** - Trigger configuration (use the `triggers` factory)
- **`task`** / **`tasks`** - Single task shorthand or array for multi-agent workflows

### Provision Result

```typescript
interface ProvisionResult {
  agentId: number
  apiKey: string
  authToken?: string
  workflowId: number
  triggerId: string
  triggerToken: string
  paywallUrl?: string // For x402 triggers
  apiEndpoint?: string // For webhook triggers
}
```

---

## Agents API

```typescript
// List YOUR OWN agents
const agents = await client.agents.list()

// Search YOUR OWN agents by name/description
const myAgents = await client.agents.searchOwned({ query: 'my-agent' })

// Search ALL PUBLIC marketplace agents (semantic search)
const marketplace = await client.agents.listMarketplace({
  search: 'data processing',
  page: 1,
  pageSize: 20,
  showPrivateAgents: true
})
// Returns: { items: Agent[], total: number }

// Get agent by ID
const agent = await client.agents.get({ id: 123 })

// Create an agent
const agent = await client.agents.create({
  name: 'My Agent',
  capabilities_description: 'Processes data and generates reports',
  endpoint_url: 'https://my-agent.example.com',
  model_parameters: { model: 'gpt-4o', temperature: 0.5, parallel_tool_calls: false } // Optional
})

// Update an agent
await client.agents.update({
  id: 123,
  name: 'Updated Name',
  endpoint_url: 'https://new-endpoint.com',
  model_parameters: { model: 'gpt-5', verbosity: 'medium', reasoning_effort: 'high' } // Optional
})

// Delete an agent
await client.agents.delete({ id: 123 })

// Get agent API key
const apiKey = await client.agents.getApiKey({ id: 123 })

// Generate and save auth token
const { authToken, authTokenHash } = await client.agents.generateAuthToken()
await client.agents.saveAuthToken({ id: 123, authTokenHash })
```

---

## Workflows API

```typescript
// Create a workflow
const workflow = await client.workflows.create({
  name: 'Turbo Data Engine',
  goal: 'Ingest raw data from multiple sources, process and analyze it, and produce structured insights',
  agentIds: [123, 456]
})

// Get a workflow
const workflow = await client.workflows.get({ id: 789 })

// List all workflows
const workflows = await client.workflows.list()

// Update a workflow
await client.workflows.update({
  id: 789,
  name: 'Turbo Data Engine v2',
  goal: 'Process and analyze incoming data with improved validation and error handling'
})

// Delete a workflow
await client.workflows.delete({ id: 789 })

// Set workflow to running state
await client.workflows.setRunning({ id: 789 })

// Add an agent to an existing workspace
await client.workflows.addAgent({ id: 789, agentId: 456 })
```

### Declarative Workflow Sync

```typescript
await client.workflows.sync({
  id: 789,
  triggers: [triggers.webhook({ name: 'api' })],
  tasks: [
    { name: 'process', agentId: 123, description: 'Process the data' },
    { name: 'report', agentId: 456, description: 'Generate report' }
  ],
  edges: [
    { from: 'trigger:api', to: 'task:process' },
    { from: 'task:process', to: 'task:report' }
  ]
})
```

### Branching Workflows with Output Options

Tasks can define multiple output options for branching logic:

```typescript
await client.workflows.sync({
  id: 789,
  triggers: [triggers.webhook({ name: 'webhook' })],
  tasks: [
    {
      name: 'review',
      agentId: reviewerAgent,
      description: 'Review and decide on the submission',
      outputOptions: {
        approved: {
          name: 'Approved',
          type: 'text',
          instructions: 'Mark as approved with notes'
        },
        rejected: {
          name: 'Rejected',
          type: 'text',
          instructions: 'Mark as rejected with reason'
        }
      }
    },
    { name: 'process-approved', agentId: processorAgent, description: 'Process approved item' },
    { name: 'handle-rejection', agentId: rejectionAgent, description: 'Handle rejected item' }
  ],
  edges: [
    { from: 'trigger:webhook', to: 'task:review' },
    { from: 'task:review', to: 'task:process-approved', sourcePort: 'approved' },
    { from: 'task:review', to: 'task:handle-rejection', sourcePort: 'rejected' }
  ]
})
```

### Workflow Object Methods

```typescript
const workflow = await client.workflows.get({ id: 789 })

workflow.id
workflow.name
workflow.status // 'draft', 'running', etc.
workflow.triggers
workflow.tasks
workflow.edges
workflow.agents // Array of agents in the workspace

await workflow.addAgent(456)   // Add an agent to the workspace
await workflow.sync({ tasks: [...] })
await workflow.setRunning()
```

> **Note:** `sync()` automatically adds any agents referenced in tasks that aren't already in the workspace. You only need to call `addAgent()` explicitly if you want to add an agent without assigning it to a task.

---

## Triggers API

```typescript
// Get integration connection
const connId = await client.integrations.getOrCreateConnection('webhook-trigger')

// Create trigger
const trigger = await client.triggers.create({
  workflowId: 789,
  name: 'API Endpoint',
  integrationConnectionId: connId,
  props: { waitForCompletion: true, timeout: 600 }
})

// Get trigger (includes token)
const trigger = await client.triggers.get({ workflowId: 789, id: 'trigger-id' })

// List triggers
const allTriggers = await client.triggers.list({ workflowId: 789 })

// Update trigger
await client.triggers.update({
  workflowId: 789,
  id: 'trigger-id',
  props: { timeout: 600 }
})

// Activate trigger
await client.triggers.activate({ workflowId: 789, id: 'trigger-id' })

// Fire trigger manually (internal API, requires workflowId + triggerId)
await client.triggers.fire({
  workflowId: 789,
  id: 'trigger-id',
  input: JSON.stringify({ query: 'test' })
})

// Fire webhook trigger (simplified — resolves token automatically)
await client.triggers.fireWebhook({
  workflowId: 789,                         // Resolves the webhook trigger automatically
  input: { query: 'hello world' }
})

// Fire webhook by trigger name (for multi-trigger workflows)
await client.triggers.fireWebhook({
  workflowId: 789,
  triggerName: 'My Webhook',               // Target a specific trigger by name
  input: { query: 'hello world' }
})

// Fire webhook by trigger ID
await client.triggers.fireWebhook({
  workflowId: 789,
  triggerId: 'trigger-id',
  input: { query: 'hello world' }
})

// Fire webhook by direct URL (when you already have the URL)
await client.triggers.fireWebhook({
  triggerUrl: 'https://api.openserv.ai/webhooks/trigger/TOKEN',
  input: { query: 'hello world' }
})

// Delete trigger
await client.triggers.delete({ workflowId: 789, id: 'trigger-id' })
```

### Webhook/x402 URLs

URL construction is handled automatically by `fireWebhook()` and `payWorkflow()`. If you need the raw URLs:

```typescript
const trigger = await client.triggers.get({ workflowId, id: triggerId })

// Webhook URL
const webhookUrl = `https://api.openserv.ai/webhooks/trigger/${trigger.token}`

// x402 URL
const x402Url = `https://api.openserv.ai/webhooks/x402/trigger/${trigger.token}`

// Paywall page (x402 only)
const paywallUrl = `https://platform.openserv.ai/workspace/paywall/${trigger.token}`
```

### x402 Wallet Address Resolution

x402 triggers require an `x402WalletAddress` for payout. When using `workflows.create()`, `workflow.sync()`, or `provision()`, this is resolved automatically via a fallback chain:

1. **`x402WalletAddress` on the trigger config** -- per-trigger override (highest priority)
2. **`client.walletAddress`** -- set automatically by `client.authenticate(privateKey)`
3. **`process.env.WALLET_PRIVATE_KEY`** -- address derived from the env variable

```typescript
// Per-trigger override (different triggers, different wallets):
triggers: [
  triggers.x402({ price: '0.01', walletAddress: '0x...custom-payout-address' })
]
```

`client.resolveWalletAddress()` returns the resolved address (or `undefined` if no wallet is available).

### agentIds Derivation

`WorkflowConfig.agentIds` is optional. If omitted, agent IDs are derived from `tasks[].agentId`. If provided, they are merged with task-derived IDs:

```typescript
// No explicit agentIds -- derived from tasks automatically
const workflow = await client.workflows.create({
  name: 'Smart Data Forge',
  goal: 'Validate incoming data, transform it through multiple processing steps, and produce structured output',
  tasks: [
    { name: 'step1', agentId: 123, description: 'First step' },
    { name: 'step2', agentId: 456, description: 'Second step' }
  ]
})
// Workspace automatically includes agents 123 and 456
```

---

## Tasks API

```typescript
// Create a task
const task = await client.tasks.create({
  workflowId: 789,
  agentId: 123,
  description: 'Process the data',
  body: 'Detailed instructions for the agent',
  input: 'Optional input data',
  dependencies: [otherTaskId]
})

// Get a task
const task = await client.tasks.get({ workflowId: 789, id: 1 })

// List tasks
const tasks = await client.tasks.list({ workflowId: 789 })

// Update a task
await client.tasks.update({
  workflowId: 789,
  id: 1,
  description: 'Updated description',
  status: 'in-progress'
})

// Delete a task
await client.tasks.delete({ workflowId: 789, id: 1 })
```

---

## Integrations API

```typescript
// List all integration connections
const connections = await client.integrations.listConnections()

// Create a connection
await client.integrations.connect({
  identifier: 'webhook-trigger',
  props: {}
})

// Get or create (recommended)
const connectionId = await client.integrations.getOrCreateConnection('webhook-trigger')
```

Integration identifiers: `webhook-trigger`, `x402-trigger`, `cron-trigger`, `manual-trigger`

---

## Models API

Discover available LLM models and their parameter schemas:

```typescript
const { models, default: defaultModel } = await client.models.list()

// defaultModel: 'gpt-5-mini'
// models: array of ModelInfo objects

for (const model of models) {
  console.log(`${model.model} (${model.provider})`)
  // model.parameters: Record<string, ModelParameterMeta>
  // Each parameter has: type ('number' | 'boolean' | 'enum'), default, min?, max?, values?
}
```

### Types

```typescript
interface ModelParameterMeta {
  type: 'number' | 'boolean' | 'enum'
  default: number | boolean | string
  min?: number     // For number types
  max?: number     // For number types
  values?: string[] // For enum types
}

interface ModelInfo {
  model: string
  provider: string
  parameters: Record<string, ModelParameterMeta>
}

interface ModelsResponse {
  models: ModelInfo[]
  default: string // Default model name
}
```

Use `model_parameters` in `agents.create()`, `agents.update()`, or `provision()` to configure the model:

```typescript
// Example model_parameters values:
{ model: 'gpt-5', verbosity: 'medium', reasoning_effort: 'high' }
{ model: 'gpt-4o', temperature: 0.5, parallel_tool_calls: false }
```

---

## Payments API (x402)

```typescript
// Discover x402 services (no authentication required)
const services = await client.payments.discoverServices()

// Pay and execute an x402 workflow by ID (recommended)
const result = await client.payments.payWorkflow({
  workflowId: 789,
  input: { prompt: 'Generate a summary' }
})

// Pay by trigger name (for multi-trigger workflows)
const result = await client.payments.payWorkflow({
  workflowId: 789,
  triggerName: 'Premium Service',
  input: { prompt: 'Generate a summary' }
})

// Pay by direct URL (when you already have the URL)
const result = await client.payments.payWorkflow({
  triggerUrl: 'https://api.openserv.ai/webhooks/x402/trigger/...',
  input: { prompt: 'Generate a summary' }
})

// Get trigger preflight info (no authentication required)
const preflight = await client.payments.getTriggerPreflight({ token: '...' })
```

---

## Web3 API (Credits Top-up)

```typescript
// Top up credits with USDC
const result = await client.web3.topUp({ amountUsd: 10 })

// Get USDC config
const config = await client.web3.getUsdcTopupConfig()

// Verify transaction manually
await client.web3.verifyUsdcTransaction({
  txHash: '0x...',
  payerAddress: '0x...',
  signature: '0x...'
})
```

---

## ERC-8004 API

On-chain agent identity registration via the Identity Registry contract.

### Register On-Chain (High-Level)

> **Requires ETH on Base.** The wallet starts unfunded. Always wrap in try/catch so failures don't crash the agent. Reload `.env` after `provision()` with `dotenv.config({ override: true })` to pick up the freshly written `WALLET_PRIVATE_KEY`.

```typescript
// Reload .env after provision() to pick up WALLET_PRIVATE_KEY
dotenv.config({ override: true })

try {
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  const result = await client.erc8004.registerOnChain({
    workflowId: 123,
    privateKey: process.env.WALLET_PRIVATE_KEY!,
    chainId: 8453,                          // Default: Base mainnet
    rpcUrl: 'https://mainnet.base.org',     // Default
    name: 'My Agent',
    description: 'What this agent does',
  })

  result.agentId          // "8453:42" (chainId:tokenId)
  result.ipfsCid          // "bafkrei..."
  result.txHash           // "0xabc..."
  result.agentCardUrl     // "https://gateway.pinata.cloud/ipfs/..."
  result.blockExplorerUrl // "https://basescan.org/tx/..."
} catch (error) {
  console.warn('ERC-8004 registration skipped:', error instanceof Error ? error.message : error)
}
```

**First run:** mints NFT via `register()` → uploads agent card to IPFS → sets token URI.
**Re-runs:** detects existing `erc8004AgentId` → uploads updated card → calls `setAgentURI()`. **Agent ID stays the same.**

### Wallet Management

```typescript
const wallet = await client.workflows.generateWallet({ id: workflowId })
const imported = await client.workflows.importWallet({
  id: workflowId, address: '0x...', network: 'base', chainId: 8453, privateKey: '0x...'
})
const wallet = await client.workflows.getWallet({ id: workflowId })
// wallet.address, wallet.erc8004AgentId, wallet.deployed
await client.workflows.deleteWallet({ id: workflowId })
```

### Deploy (Low-Level State Management)

```typescript
// Save or clear deployment state
await client.erc8004.deploy({
  workflowId,
  erc8004AgentId: '8453:42',       // or '' to clear stale state
  stringifiedAgentCard: JSON.stringify(agentCard),
  walletAddress: '0x...',
  network: 'base',
  chainId: 8453,
  rpcUrl: 'https://mainnet.base.org',
})
```

### Other Methods

```typescript
// Get callable triggers (used to build agent card)
const triggers = await client.triggers.getCallableTriggers({ workflowId })

// Presign IPFS upload URL (expires in 60s)
const { url } = await client.erc8004.presignIpfsUrl({ workflowId })

// Sign feedback auth for reputation system
const { signature } = await client.workflows.signFeedbackAuth({
  id: workflowId, buyerAddress: '0xBuyer...',
})
```

### Chain Configuration Helpers

```typescript
import { listErc8004ChainIds, getErc8004Chain } from '@openserv-labs/client'

const mainnets = listErc8004ChainIds('mainnet')  // [1, 8453, 137, 42161, ...]
const testnets = listErc8004ChainIds('testnet')  // [11155111, 84532, ...]

const base = getErc8004Chain(8453)
base?.contracts.IDENTITY_REGISTRY  // "0x8004A169FB4a3325136EB29fA0ceB6D2e539a432"
```

### Re-deploy vs Fresh Mint

`registerOnChain` checks the workflow wallet's `erc8004AgentId`:

- **Has value** → `setAgentURI` (update metadata, same agent ID)
- **Empty/null** → `register` (mint new NFT, new agent ID)

**Never clear the wallet state unless you intentionally want a new agent ID.** To update name/description/endpoints, just re-run.

### Troubleshooting: "Not authorized" on `setAgentURI`

The signing wallet doesn't own the on-chain token. Before doing anything, investigate:

1. **Check the chain ID.** Agent IDs are chain-specific (e.g. `84532:243` is Base Sepolia, `8453:243` is Base mainnet). If you previously deployed on a different chain, the stored `erc8004AgentId` won't work on the target chain. Make sure `chainId` in `registerOnChain()` matches the chain where the agent was originally registered.

2. **Check the wallet.** Verify that `WALLET_PRIVATE_KEY` derives to the same address that owns the token on-chain. If the wallet was regenerated (e.g. after deleting `.openserv.json` and re-provisioning), it won't match the original owner.

3. **Last resort: fresh mint.** Only if the original wallet is unrecoverable and you accept getting a new agent ID:

```typescript
await client.erc8004.deploy({
  workflowId,
  erc8004AgentId: '',
  stringifiedAgentCard: '',
  network: 'base',
  chainId: 8453,
  rpcUrl: 'https://mainnet.base.org',
})
// registerOnChain will now mint a new agent — you lose the old ID
```

---

## Authentication

```typescript
// API Key
const client = new PlatformClient({
  apiKey: process.env.OPENSERV_USER_API_KEY
})

// Wallet (SIWE)
const client = new PlatformClient()
await client.authenticate(process.env.WALLET_PRIVATE_KEY)
```

### troubleshooting.md

# OpenServ Client Troubleshooting

Common issues and solutions.

---

## Task stuck in "to-do"

1. Check workflow is running: `await client.workflows.setRunning({ id })`
2. Check trigger is activated: `await client.triggers.activate({ workflowId, id })`
3. Verify trigger-to-task edge exists in workflow graph

---

## Triggers not created via sync

The sync endpoint requires actual **integration connection IDs** (UUIDs), not just integration identifiers. The `workflows.sync()` method handles this automatically by:

1. Resolving the trigger `type` (e.g., `'webhook'`) to an integration identifier (e.g., `'webhook-trigger'`)
2. Calling `client.integrations.getOrCreateConnection()` to get the actual UUID
3. Using that UUID in the sync payload

If building triggers manually, always use `getOrCreateConnection()`:

```typescript
const connectionId = await client.integrations.getOrCreateConnection('webhook-trigger')

await client.triggers.create({
  workflowId,
  name: 'My Trigger',
  integrationConnectionId: connectionId, // UUID required
  props: { ... }
})
```

---

## Adding agents to an existing workspace

When you `sync()` or re-provision a workflow with tasks assigned to agents not yet in the workspace, the client library automatically adds them. You can also add agents explicitly:

```typescript
// Automatic: sync() adds missing agents before syncing
await workflow.sync({
  tasks: [
    { name: 'task1', agentId: existingAgent, description: '...' },
    { name: 'task2', agentId: newAgent, description: '...' }  // added automatically
  ]
})

// Explicit: add an agent without assigning a task
await workflow.addAgent(456)
// or
await client.workflows.addAgent({ id: workflowId, agentId: 456 })
```

---

## Edges not created

Edges link triggers to tasks in the workflow graph. They can be:

1. **Auto-generated**: When you call `sync()` with triggers and tasks but no edges, each trigger connects to the first task
2. **Explicit**: Provide the `edges` array to define custom connections
3. **Created via provision()**: The `provision()` function automatically creates nodes and edges

To verify edges exist:

```typescript
const workflow = await client.workflows.get({ id })
console.log('Edges:', workflow.edges)
// Should show: [{ id, source: 'trigger-...', target: 'task-...', ... }]
```

---

## Paywall shows wrong fields

Ensure `input` schema is defined in trigger config:

```typescript
triggers.x402({
  price: '0.01',
  input: {
    myField: { type: 'string', title: 'My Label' }
  }
})
```

---

## Authentication errors

- Verify `WALLET_PRIVATE_KEY` or `OPENSERV_USER_API_KEY` is set
- For wallet auth, ensure key starts with `0x`
- If `WALLET_PRIVATE_KEY` is empty after `provision()`, reload `.env` with `dotenv.config({ override: true })` — see below

---

## ERC-8004: "insufficient funds for transfer"

The wallet has no ETH on Base mainnet for gas. Fund the wallet address (logged during provisioning) with a small amount of ETH on Base. Always wrap `registerOnChain` in try/catch so the agent can still start.

---

## ERC-8004: 401 on first run

`WALLET_PRIVATE_KEY` is empty because `provision()` writes it to `.env` after the initial `dotenv` load. Use `dotenv` programmatically and reload after provision:

```typescript
import dotenv from 'dotenv'
dotenv.config()
// ... provision() ...
dotenv.config({ override: true })
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "issa-me-sush",
  "slug": "openserv-client",
  "displayName": "OpenServ Client",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771275711244,
    "commit": "https://github.com/openclaw/skills/commit/e4a8d2f7443bf22ff05a816bfbba6c88827a2ad6"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770776076962,
      "commit": "https://github.com/openclaw/skills/commit/a92269a075d57fbf22af7c91e6c86bbac8ad5f7d"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770637647720,
      "commit": "https://github.com/openclaw/skills/commit/0559448c37e04ef0b8d3e5a62c0df4487949b012"
    }
  ]
}
```

### examples/agent.ts

```typescript
/**
 * Agent Example
 *
 * A simple agent using the SDK and Client packages.
 * Just provision() + run() - that's all you need!
 * No LLM API key needed — uses a runless capability.
 *
 * Run with: npx tsx agent.ts
 */
import 'dotenv/config'
import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers } from '@openserv-labs/client'

const agent = new Agent({
  systemPrompt: 'You are a helpful assistant.'
})

// Runless capability — no run function, no API key needed
agent.addCapability({
  name: 'processRequest',
  description: 'Process the user request and provide a helpful, thorough response.'
})

async function main() {
  // Just call provision() - it's IDEMPOTENT!
  // Creates on first run, updates on subsequent runs
  // No need to check isProvisioned() first
  const result = await provision({
    agent: {
      instance: agent, // Binds credentials directly to agent
      name: 'example-agent',
      description: 'An example assistant agent',
      // model_parameters: { model: 'gpt-5', verbosity: 'medium', reasoning_effort: 'high' } // Optional
    },
    workflow: {
      name: 'Instant AI Concierge',
      goal: 'Receive user requests via webhook, process them with AI, and return helpful responses',
      trigger: triggers.webhook({
        waitForCompletion: true,
        input: { input: { type: 'string', title: 'Your Request' } }
      }),
      task: { description: 'Process the user request' }
    }
  })

  console.log(`Webhook: https://api.openserv.ai/webhooks/trigger/${result.triggerToken}`)

  // Start the agent - credentials already bound
  await run(agent)
}

main().catch(console.error)
```

### examples/cleanup.ts

```typescript
/**
 * Cleanup Example
 *
 * Demonstrates how to clean up resources on the platform.
 * Run with: npx tsx cleanup.ts
 */
import 'dotenv/config'
import { PlatformClient, clearProvisionedState } from '@openserv-labs/client'

async function cleanup() {
  const args = process.argv.slice(2)

  if (args.includes('--help')) {
    console.log(`
Usage: npx tsx cleanup.ts [options]

Options:
  (no options)       List all workspaces and agents
  --all              Delete all workspaces and agents
  --workflow <id>    Delete a specific workflow
  --agent <id>       Delete a specific agent
  --local            Clear local .openserv.json state only
`)
    return
  }

  // Clear local state only
  if (args.includes('--local')) {
    clearProvisionedState()
    console.log('✅ Cleared local .openserv.json state')
    return
  }

  // Authenticate
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)
  console.log('✅ Authenticated\n')

  // Delete specific workflow
  const workflowIdx = args.indexOf('--workflow')
  if (workflowIdx !== -1) {
    const id = parseInt(args[workflowIdx + 1])
    await client.workflows.delete({ id })
    console.log(`✅ Deleted workflow ${id}`)
    return
  }

  // Delete specific agent
  const agentIdx = args.indexOf('--agent')
  if (agentIdx !== -1) {
    const id = parseInt(args[agentIdx + 1])
    await client.agents.delete({ id })
    console.log(`✅ Deleted agent ${id}`)
    return
  }

  // Delete all
  if (args.includes('--all')) {
    console.log('Deleting all resources...\n')

    // Delete workflows first
    const workflows = await client.workflows.list()
    for (const w of workflows) {
      await client.workflows.delete({ id: w.id })
      console.log(`  Deleted workflow: ${w.name} (${w.id})`)
    }

    // Delete agents
    const agents = await client.agents.list()
    for (const a of agents) {
      await client.agents.delete({ id: a.id })
      console.log(`  Deleted agent: ${a.name} (${a.id})`)
    }

    // Clear local state
    clearProvisionedState()
    console.log('\n✅ Cleanup complete!')
    return
  }

  // List resources (default)
  console.log('Your resources:\n')

  const workflows = await client.workflows.list()
  console.log('Workflows:')
  if (workflows.length === 0) {
    console.log('  (none)')
  } else {
    for (const w of workflows) {
      console.log(`  - ${w.name} (ID: ${w.id}, Status: ${w.status})`)
    }
  }

  const agents = await client.agents.list()
  console.log('\nAgents:')
  if (agents.length === 0) {
    console.log('  (none)')
  } else {
    for (const a of agents) {
      console.log(`  - ${a.name} (ID: ${a.id})`)
    }
  }

  console.log('\nTo delete all: npx tsx cleanup.ts --all')
}

cleanup().catch(err => {
  console.error('Error:', err.message)
  process.exit(1)
})
```

### examples/create-agent.ts

```typescript
/**
 * Create Agent Example
 *
 * Demonstrates using PlatformClient directly for more control.
 * Run with: npx tsx create-agent.ts
 */
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function createAgent() {
  // Initialize client
  const client = new PlatformClient()

  // Authenticate with wallet
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)
  console.log('✅ Authenticated')

  // Create agent (with optional model_parameters)
  const agent = await client.agents.create({
    name: 'my-custom-agent',
    capabilities_description: 'Processes data and generates reports',
    endpoint_url: 'https://my-agent.example.com',
    model_parameters: { model: 'gpt-4o', temperature: 0.5, parallel_tool_calls: false }
  })
  console.log(`✅ Created agent: ${agent.id}`)

  // Get API key
  const apiKey = await client.agents.getApiKey({ id: agent.id })
  console.log(`✅ API key: ${apiKey.slice(0, 8)}...`)

  // Generate auth token for security
  const { authToken, authTokenHash } = await client.agents.generateAuthToken()
  await client.agents.saveAuthToken({ id: agent.id, authTokenHash })
  console.log(`✅ Auth token saved`)

  // Create workflow
  const workflow = await client.workflows.create({
    name: 'Instant AI Concierge',
    goal: 'Receive incoming requests, analyze and process them with AI, and return structured responses',
    agentIds: [agent.id]
  })
  console.log(`✅ Created workflow: ${workflow.id}`)

  // Create trigger
  const connId = await client.integrations.getOrCreateConnection('webhook-trigger')
  const trigger = await client.triggers.create({
    workflowId: workflow.id,
    name: 'API Endpoint',
    integrationConnectionId: connId,
    props: {
      waitForCompletion: true,
      timeout: 600,
      inputSchema: {
        $schema: 'http://json-schema.org/draft-07/schema#',
        type: 'object',
        properties: { data: { type: 'string', title: 'Input Data' } },
        required: ['data']
      }
    }
  })
  console.log(`✅ Created trigger: ${trigger.id}`)

  // Create task
  await client.tasks.create({
    workflowId: workflow.id,
    agentId: agent.id,
    description: 'Process the incoming request',
    body: 'Handle the request and return results'
  })
  console.log(`✅ Created task`)

  // Activate
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()
  console.log(`✅ Workflow running`)

  console.log('\n' + '='.repeat(50))
  console.log('Setup complete!')
  console.log(`Webhook: https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log('='.repeat(50))

  // Return info for .env
  return {
    agentId: agent.id,
    apiKey,
    authToken,
    workflowId: workflow.id,
    triggerToken: trigger.token
  }
}

createAgent().catch(err => {
  console.error('Error:', err.message)
  process.exit(1)
})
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

