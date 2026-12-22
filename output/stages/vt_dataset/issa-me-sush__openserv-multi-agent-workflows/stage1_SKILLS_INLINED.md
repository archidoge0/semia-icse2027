---
name: openserv-multi-agent-workflows
description: Multi-agent workflow examples to work together on the OpenServ Platform. Covers agent discovery, multi-agent workspaces, task dependencies, and workflow orchestration using the Platform Client. Read reference.md for the full API reference. Read openserv-agent-sdk and openserv-client for building and running agents.
---

# Multi-Agent Workflows on OpenServ

Build workflows where multiple AI agents collaborate to complete complex tasks.

**Reference files:**

- `reference.md` - Workflow patterns, declarative sync, triggers, monitoring
- `troubleshooting.md` - Common issues and solutions
- `examples/` - Complete pipeline examples (blog, youtube-to-blog, etc.)

---

## Quick Start

See `examples/` for complete runnable examples:

- `blog-pipeline.md` - Simple 2-agent workflow (research → write)
- `content-creation-pipeline.md` - 3-agent workflow (research → write → image)
- `life-coaching-pipeline.md` - Complex 6-agent workflow with comprehensive input schema

**Recommended pattern using `workflows.sync()`:**

1. Authenticate with `client.authenticate()`
2. Find agents with `client.agents.listMarketplace()`
3. Create workflow with `client.workflows.create()` including:
   - Triggers
   - Tasks
   - **Edges** (⚠️ CRITICAL - connects triggers and tasks together)

**⚠️ CRITICAL:** Always define edges when creating workflows. Setting task `dependencies` is NOT enough - you must create workflow edges to actually connect triggers to tasks and tasks to each other.

---

## Workflow Name & Goal

When creating workflows (via `workflows.create()` or `provision()`), two properties are critical:

- **`name`** (string) - This becomes the **agent name in ERC-8004**. Make it polished, punchy, and memorable — this is the public-facing brand name users see. Think product launch, not variable name. Examples: `'Instant Blog Machine'`, `'AI Video Studio'`, `'Polymarket Intelligence'`.
- **`goal`** (string, required) - A detailed description of what the workflow accomplishes. Must be descriptive and thorough — short or vague goals will cause API calls to fail. Write at least a full sentence explaining the end-to-end purpose of the workflow.

---

## Core Concepts

### Workflows

A workflow (workspace) is a container that holds multiple agents and their tasks.

### Task Dependencies

- Each task is assigned to a specific agent
- Tasks can depend on other tasks: `dependencies: [taskId1, taskId2]`
- A task only starts when all dependencies are `done`
- Output from dependencies is passed to dependent tasks

### Workflow Graph

- **Nodes**: Triggers and tasks
- **Edges**: Connections between nodes
- When Task A completes, its output flows to dependent tasks via edges

### Agent Discovery

```typescript
// Search marketplace for agents by name/capability (semantic search)
const result = await client.agents.listMarketplace({ search: 'research' })
const agents = result.items // Array of marketplace agents

// Get agent details
const agent = await client.agents.get({ id: 123 })
console.log(agent.capabilities_description)

// Note: client.agents.searchOwned() only searches YOUR OWN agents
// Use listMarketplace() to find public agents for multi-agent workflows
```

Common agent types: Research (Grok, Perplexity), Content writers, Data analysis, Social media (Nano Banana Pro), Video/audio creators.

---

## Edge Design Best Practices

**CRITICAL: Carefully design your workflow edges to avoid creating tangled "spaghetti" graphs.**

A well-designed workflow has clear, intentional data flow. Common mistakes lead to unmaintainable workflows.

### Bad Pattern - Everything Connected to Everything

```
         ┌──────────────────────────────────┐
         │           ┌─────────┐            │
         │     ┌─────┤ Agent A ├─────┐      │
         │     │     └────┬────┘     │      │
         │     │          │          │      │
Trigger ─┼─────┼──────────┼──────────┼──────┤
         │     │          │          │      │
         │     │     ┌────┴────┐     │      │
         │     └─────┤ Agent B ├─────┘      │
         │           └─────────┘            │
         └──────────────────────────────────┘
              (Spaghetti - avoid this!)
```

This creates:

- Unclear execution order
- Difficult debugging
- Agents receiving redundant/conflicting inputs
- Hard to understand what depends on what

### Good Patterns

**Sequential Pipeline:**

```
Trigger → Research → Content → Enhancement → Output
```

**Staged Fan-Out:**

```
                    ┌─ Task A ─┐
Trigger → Research ─┼─ Task B ─┼─→ Combiner → Output
                    └─ Task C ─┘
```

**Conditional Branching (v1.1.3+):**

```
                    ┌─[approved]─→ Process
Trigger → Review ──┤
                    └─[rejected]─→ Reject Handler
```

Use `outputOptions` on tasks and `sourcePort` on edges for branching.

### Guidelines for Clean Workflows

1. **Linear is usually best**: Start with a simple chain, only add complexity when truly needed
2. **Each task should have a clear purpose**: If you can't explain why Task A connects to Task B, remove the edge
3. **Minimize cross-connections**: Avoid connecting every agent to every other agent
4. **Use fan-out only for parallel work**: Multiple tasks from one source is fine; connecting everything to everything is not
5. **One combiner at the end**: If you need to merge outputs, have ONE final task that depends on all parallel branches

### Before Adding an Edge, Ask:

- Does Task B actually need the output of Task A?
- Would Task B work without this connection?
- Am I adding this edge "just in case"? (Don't!)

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

- **openserv-agent-sdk** - Building individual agent capabilities
- **openserv-client** - Full Platform Client API reference
- **openserv-launch** - Launch tokens on Base blockchain
- **openserv-ideaboard-api** - Find ideas and ship agent services on the Ideaboard

## [Additional Markdown]

### examples/blog-pipeline.md

# Blog Pipeline Example

A simple 2-agent sequential workflow that researches a topic and writes a blog post.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Grok Research Agent]
    A --> B[Copywriter Agent]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: Grok Research<br/>dependencies: []"] --> B["Task 2: Copywriter<br/>dependencies: [task1Id]"]
```

The Copywriter waits for Grok Research to complete before starting.

---

## Complete Setup Script

### Project Structure

```
blog-pipeline/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

**Recommended Approach: Using `workflows.sync()`**

This uses the declarative `workflows.sync()` method which handles triggers, tasks, and edges in one call:

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const grokResult = await client.agents.listMarketplace({ search: 'grok research' })
  const copywriterResult = await client.agents.listMarketplace({ search: 'copywriter' })
  const grokResearch = grokResult.items[0]
  const copywriter = copywriterResult.items[0]

  if (!grokResearch || !copywriter) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Grok Research: ${grokResearch.name} (ID: ${grokResearch.id})`)
  console.log(`   Copywriter: ${copywriter.name} (ID: ${copywriter.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'Instant Blog Machine',
    goal: 'Research any topic thoroughly using web sources and produce a well-structured, publication-ready blog post',
    agentIds: [grokResearch.id, copywriter.id]
  })

  console.log('   Syncing triggers, tasks, and edges...')
  await workflow.sync({
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 600,
        input: {
          topic: { type: 'string', title: 'Blog Topic', description: 'Topic for the blog post' }
        }
      })
    ],
    tasks: [
      {
        name: 'research',
        agentId: grokResearch.id,
        description: 'Research the topic using Grok',
        body: 'Research the topic using X/Twitter. Find relevant tweets, discussions, and social proof.',
        input: '{{trigger.topic}}'
      },
      {
        name: 'write',
        agentId: copywriter.id,
        description: 'Write the blog post',
        body: 'Write an engaging blog post based on the research findings.'
      }
    ],
    // ⚠️ CRITICAL: Edges define how data flows through your workflow
    // Without edges, tasks won't execute even if dependencies are set!
    edges: [
      { from: 'trigger:webhook', to: 'task:research' },
      { from: 'task:research', to: 'task:write' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n========================================')
  console.log('Blog Pipeline Setup Complete!')
  console.log('========================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nWorkflow: Trigger → Grok Research → Copywriter`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"topic": "AI trends in 2026"}'`)
  console.log('========================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

### Alternative: Using `client.workflows.sync()` Directly

The recommended approach above uses the `workflow.sync()` instance method. You can also call `client.workflows.sync()` directly with a workflow ID:

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY!)

  // Find agents...
  const grokResult = await client.agents.listMarketplace({ search: 'grok research' })
  const copywriterResult = await client.agents.listMarketplace({ search: 'copywriter' })
  const grokResearch = grokResult.items[0]
  const copywriter = copywriterResult.items[0]

  // Create workflow
  const workflow = await client.workflows.create({
    name: 'Instant Blog Machine',
    goal: 'Research any topic thoroughly using web sources and produce a well-structured, publication-ready blog post',
    agentIds: [grokResearch.id, copywriter.id]
  })

  // Sync triggers, tasks, and edges using the static API
  await client.workflows.sync({
    id: workflow.id,
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 600,
        input: {
          topic: { type: 'string', title: 'Blog Topic', description: 'Topic for the blog post' }
        }
      })
    ],
    tasks: [
      {
        name: 'research',
        agentId: grokResearch.id,
        description: 'Research the topic using Grok',
        body: 'Research the topic using X/Twitter. Find relevant tweets, discussions, and social proof.',
        input: '{{trigger.topic}}'
      },
      {
        name: 'write',
        agentId: copywriter.id,
        description: 'Write the blog post',
        body: 'Write an engaging blog post based on the research findings.'
      }
    ],
    edges: [
      { from: 'trigger:webhook', to: 'task:research' },
      { from: 'task:research', to: 'task:write' }
    ]
  })

  // Activate workflow
  const updatedWorkflow = await client.workflows.get({ id: workflow.id })
  const trigger = updatedWorkflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await updatedWorkflow.setRunning()

  console.log(`Webhook: https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
}

setup().catch(console.error)
```

---

## How It Works

1. **Trigger fires** with `{ "topic": "AI trends in January 2026" }`
2. **Grok Research Agent** receives the topic, searches X/Twitter for relevant content
3. **Grok Research completes** → Copywriter task becomes ready
4. **Copywriter** receives the research, writes a blog post
5. **Copywriter completes** → Blog post returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|topic| A[Task 1: Grok Research]
    A -->|research findings| B[Task 2: Copywriter]
    B -->|blog post| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"topic": "The future of autonomous AI agents"}'
```

### examples/content-creation-pipeline.md

# Content Creation Pipeline Example

A 3-agent workflow that researches a topic, writes content, and generates a header image.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Grok Research Agent]
    A --> B[Copywriter Agent]
    B --> C[Image Generator Agent]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: Research<br/>dependencies: []"] --> B["Task 2: Write<br/>dependencies: [researchTaskId]"]
    B --> C["Task 3: Image<br/>dependencies: [writeTaskId]"]
```

Each task waits for the previous to complete before starting.

---

## Complete Setup Script

### Project Structure

```
content-creation-pipeline/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const researchResult = await client.agents.listMarketplace({ search: 'grok research' })
  const writerResult = await client.agents.listMarketplace({ search: 'copywriter' })
  const imageResult = await client.agents.listMarketplace({ search: 'nano banana' })

  const researcher = researchResult.items[0]
  const writer = writerResult.items[0]
  const imageAgent = imageResult.items[0]

  if (!researcher || !writer || !imageAgent) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Researcher: ${researcher.name} (ID: ${researcher.id})`)
  console.log(`   Writer: ${writer.name} (ID: ${writer.id})`)
  console.log(`   Image Agent: ${imageAgent.name} (ID: ${imageAgent.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'Creative Powerhouse',
    goal: 'Research any topic in depth, craft polished written content, and generate professional visuals to complement the article',
    agentIds: [researcher.id, writer.id, imageAgent.id],
    // Define the complete workflow declaratively
    triggers: [
      triggers.webhook({
        name: 'content-request',
        waitForCompletion: true,
        timeout: 600,
        input: {
          topic: {
            type: 'string',
            title: 'Topic',
            description: 'The topic to research and create content about'
          }
        }
      })
    ],
    tasks: [
      {
        name: 'research',
        agentId: researcher.id,
        description: 'Research the topic',
        body: 'Research the given topic thoroughly. Find relevant information, key points, trends, and interesting facts. Provide a comprehensive research summary.',
        input: '{{trigger.topic}}'
      },
      {
        name: 'write',
        agentId: writer.id,
        description: 'Write content based on research',
        body: 'Based on the research findings, write an engaging and well-structured article. Include: 1) Compelling headline, 2) Introduction, 3) Main content with sections, 4) Key takeaways, 5) Conclusion.'
      },
      {
        name: 'image',
        agentId: imageAgent.id,
        description: 'Generate header image',
        body: 'Generate a visually appealing header image for the article. The image should be professional, eye-catching, and relevant to the content topic.'
      }
    ],
    // ⚠️ CRITICAL: Edges define how data flows through your workflow
    // Without edges, tasks won't execute even if dependencies are set!
    edges: [
      { from: 'trigger:content-request', to: 'task:research' },
      { from: 'task:research', to: 'task:write' },
      { from: 'task:write', to: 'task:image' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n============================================================')
  console.log('Content Creation Pipeline Setup Complete!')
  console.log('============================================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nPipeline: Trigger → Research → Write → Image`)
  console.log(`\nAgents:`)
  console.log(`  - ${researcher.name}`)
  console.log(`  - ${writer.name}`)
  console.log(`  - ${imageAgent.name}`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"topic": "The future of AI agents in 2026"}'`)
  console.log('============================================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with `{ "topic": "The future of AI agents in 2026" }`
2. **Research Agent** searches for relevant information on the topic
3. **Research completes** → Writer task becomes ready
4. **Writer** receives the research and creates an engaging article
5. **Writer completes** → Image task becomes ready
6. **Image Agent** generates a header image for the article
7. **Image completes** → Full content package returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|topic| A[Task 1: Research]
    A -->|research findings| B[Task 2: Write]
    B -->|article content| C[Task 3: Image]
    C -->|complete package| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"topic": "The future of AI agents in 2026"}'
```

## Key Points

1. **Input Schema Required**: When using `{{trigger.topic}}` in task inputs, you must define the `inputSchema` in the trigger props. Without it, the trigger won't know what fields to expect.

2. **Timeout Configuration**: With 3 agents in sequence, set a longer timeout (600 seconds in this example) to allow each agent sufficient time to complete.

3. **waitForCompletion: true**: This ensures the webhook response includes the final results from all tasks. The response will wait until all tasks complete.

### examples/crypto-alpha-pipeline.md

# Crypto Alpha Pipeline

A 3-agent sequential workflow that fetches crypto social metrics, analyzes trends, and produces investment reports.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[LunarCrush Agent]
    A --> B[Data Analyst Agent]
    B --> C[Copywriter]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: LunarCrush Agent<br/>dependencies: []"] --> B["Task 2: Data Analyst Agent<br/>dependencies: [task1Id]"]
    B --> C["Task 3: Copywriter<br/>dependencies: [task2Id]"]
```

Each task waits for the previous one to complete before starting.

---

## Complete Setup Script

### Project Structure

```
crypto-alpha-pipeline/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

**Recommended Approach: Using `workflows.sync()`**

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const lunarCrushResult = await client.agents.listMarketplace({ search: 'lunarcrush' })
  const dataAnalystResult = await client.agents.listMarketplace({ search: 'data analyst' })
  const copywriterResult = await client.agents.listMarketplace({ search: 'copywriter' })
  const lunarCrush = lunarCrushResult.items[0]
  const dataAnalyst = dataAnalystResult.items[0]
  const copywriter = copywriterResult.items[0]

  if (!lunarCrush || !dataAnalyst || !copywriter) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   LunarCrush Agent: ${lunarCrush.name} (ID: ${lunarCrush.id})`)
  console.log(`   Data Analyst Agent: ${dataAnalyst.name} (ID: ${dataAnalyst.id})`)
  console.log(`   Copywriter: ${copywriter.name} (ID: ${copywriter.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'Crypto Alpha Scanner',
    goal: 'Gather real-time crypto market metrics, perform deep trend and risk analysis, and produce actionable investment intelligence reports',
    agentIds: [lunarCrush.id, dataAnalyst.id, copywriter.id],
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 600,
        input: {
          symbol: { type: 'string', title: 'Crypto Symbol', description: 'Cryptocurrency symbol (e.g., BTC, ETH)' }
        }
      })
    ],
    tasks: [
      {
        name: 'fetch',
        agentId: lunarCrush.id,
        description: 'Fetch crypto social metrics',
        body: 'Fetch social metrics, sentiment data, and trending information for the specified cryptocurrency using LunarCrush API.',
        input: '{{trigger.symbol}}'
      },
      {
        name: 'analyze',
        agentId: dataAnalyst.id,
        description: 'Analyze crypto trends',
        body: 'Analyze the social metrics and sentiment data. Identify trends, correlations, and potential alpha signals. Produce a structured analysis with key insights.'
      },
      {
        name: 'report',
        agentId: copywriter.id,
        description: 'Write investment report',
        body: 'Based on the analysis, write a professional investment report. Include: executive summary, key metrics, trend analysis, risk factors, and actionable insights.'
      }
    ],
    // ⚠️ CRITICAL: Edges define the workflow execution path
    edges: [
      { from: 'trigger:webhook', to: 'task:fetch' },
      { from: 'task:fetch', to: 'task:analyze' },
      { from: 'task:analyze', to: 'task:report' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n========================================')
  console.log('Crypto Alpha Pipeline Setup Complete!')
  console.log('========================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nWorkflow: Trigger → LunarCrush Agent → Data Analyst → Copywriter`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"symbol": "BTC"}'`)
  console.log('========================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with `{ "symbol": "BTC" }`
2. **LunarCrush Agent** fetches social metrics and sentiment data
3. **LunarCrush completes** → Data Analyst task becomes ready
4. **Data Analyst** analyzes trends and identifies alpha signals
5. **Data Analyst completes** → Copywriter task becomes ready
6. **Copywriter** produces a professional investment report
7. **Copywriter completes** → Report returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|symbol| A[Task 1: LunarCrush Agent]
    A -->|social metrics| B[Task 2: Data Analyst]
    B -->|analysis| C[Task 3: Copywriter]
    C -->|investment report| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"symbol": "BTC"}'
```

### examples/life-coaching-pipeline.md

# Life Coaching Report Pipeline Example

A comprehensive 6-agent workflow that generates a tailored life coaching report and action plan from client intake data.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Intake Summary]
    A --> B[Goal Clarification]
    B --> C[Strengths Analysis]
    C --> D[Strategy Roadmap]
    D --> E[Report Draft]
    E --> F[Final Review]
```

## Task Flow

```mermaid
flowchart TD
    A["Task 1: Summarize intake<br/>(Grok Research Agent)"] --> B["Task 2: Clarify goals<br/>(Research Agent)"]
    B --> C["Task 3: Analyze strengths/obstacles<br/>(Tokenomics Architect)"]
    C --> D["Task 4: Design strategy<br/>(Data Analysis Agent)"]
    D --> E["Task 5: Draft report<br/>(General Assistant)"]
    E --> F["Task 6: Final polish<br/>(General Assistant)"]
```

Each task builds on the output of the previous one, creating a comprehensive coaching report.

---

## Complete Setup Script

### Project Structure

```
life-coaching-pipeline/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')

  // Search for agents with different capabilities
  const researcherResult = await client.agents.listMarketplace({ search: 'grok research' })
  const coachResult = await client.agents.listMarketplace({ search: 'research agent' })
  const analystResult = await client.agents.listMarketplace({ search: 'tokenomics' })
  const plannerResult = await client.agents.listMarketplace({ search: 'data analysis' })
  const writerResult = await client.agents.listMarketplace({ search: 'general assistant' })

  const researcher = researcherResult.items[0]
  const coach = coachResult.items[0]
  const analyst = analystResult.items[0]
  const planner = plannerResult.items[0]
  const writer = writerResult.items[0]

  if (!researcher || !coach || !analyst || !planner || !writer) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 20).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Researcher: ${researcher.name} (ID: ${researcher.id})`)
  console.log(`   Coach: ${coach.name} (ID: ${coach.id})`)
  console.log(`   Analyst: ${analyst.name} (ID: ${analyst.id})`)
  console.log(`   Planner: ${planner.name} (ID: ${planner.id})`)
  console.log(`   Writer: ${writer.name} (ID: ${writer.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'Life Catalyst Pro',
    goal: 'Assess client goals and challenges, develop personalized coaching strategies across wellness dimensions, and produce a comprehensive life coaching report with an actionable plan',
    agentIds: [researcher.id, coach.id, analyst.id, planner.id, writer.id],
    // Define the complete workflow declaratively
    triggers: [
      triggers.webhook({
        name: 'life-coaching-trigger',
        waitForCompletion: true,
        timeout: 900, // 15 minutes for 6 sequential tasks
        input: {
          clientName: {
            type: 'string',
            title: 'Client Name',
            description: 'Name of the coaching client'
          },
          currentSituation: {
            type: 'string',
            title: 'Current Situation',
            description: 'Briefly describe current life situation'
          },
          goals: {
            type: 'string',
            title: 'Goals',
            description: 'Primary goals the client wants to achieve'
          },
          obstacles: {
            type: 'string',
            title: 'Obstacles',
            description: 'Key challenges or obstacles'
          },
          timeframe: {
            type: 'string',
            title: 'Timeframe',
            description: 'Target timeline for progress'
          },
          coachingStyle: {
            type: 'string',
            title: 'Preferred Coaching Style',
            description: 'Supportive, direct, structured, or exploratory'
          }
        }
      })
    ],
    tasks: [
      {
        name: 'intake-summary',
        agentId: researcher.id,
        description: 'Summarize client intake into concise bullet points',
        body: 'Review the client intake information and create a structured summary with: 1) Client profile, 2) Current situation overview, 3) Stated goals, 4) Identified obstacles, 5) Timeline expectations, 6) Coaching preferences.',
        input:
          'Client: {{trigger.clientName}}\nSituation: {{trigger.currentSituation}}\nGoals: {{trigger.goals}}\nObstacles: {{trigger.obstacles}}\nTimeframe: {{trigger.timeframe}}\nPreferred Style: {{trigger.coachingStyle}}'
      },
      {
        name: 'goal-clarification',
        agentId: coach.id,
        description: 'Clarify goals into measurable outcomes and priorities',
        body: 'Based on the intake summary, transform vague goals into SMART goals (Specific, Measurable, Achievable, Relevant, Time-bound). Prioritize them and identify potential quick wins.'
      },
      {
        name: 'strengths-obstacles-analysis',
        agentId: analyst.id,
        description: 'Analyze strengths, risks, and obstacles based on intake',
        body: 'Perform a comprehensive analysis: 1) Identify hidden strengths from the situation description, 2) Analyze obstacles and their root causes, 3) Assess risks and potential blockers, 4) Find leverage points for change.'
      },
      {
        name: 'strategy-roadmap',
        agentId: planner.id,
        description: 'Design a strategy roadmap and milestone sequence',
        body: 'Create a detailed action roadmap with: 1) Phase breakdown aligned with timeframe, 2) Key milestones and checkpoints, 3) Specific action items per phase, 4) Success metrics for each milestone, 5) Contingency plans for obstacles.'
      },
      {
        name: 'report-draft',
        agentId: writer.id,
        description: 'Draft the life coaching report narrative',
        body: 'Write a professional life coaching report that includes: 1) Executive summary, 2) Client profile and goals, 3) Situation analysis, 4) Strategic recommendations, 5) Action roadmap, 6) Success metrics. Use an encouraging but realistic tone.'
      },
      {
        name: 'final-review',
        agentId: writer.id,
        description: 'Polish and assemble the final life coaching report',
        body: 'Review and polish the draft report. Ensure: 1) Consistent tone matching the coaching style preference, 2) Clear and actionable recommendations, 3) Professional formatting, 4) Motivational closing with next steps.'
      }
    ],
    // ⚠️ CRITICAL: Edges define how data flows through your workflow
    edges: [
      { from: 'trigger:life-coaching-trigger', to: 'task:intake-summary' },
      { from: 'task:intake-summary', to: 'task:goal-clarification' },
      { from: 'task:goal-clarification', to: 'task:strengths-obstacles-analysis' },
      { from: 'task:strengths-obstacles-analysis', to: 'task:strategy-roadmap' },
      { from: 'task:strategy-roadmap', to: 'task:report-draft' },
      { from: 'task:report-draft', to: 'task:final-review' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n============================================================')
  console.log('Life Coaching Report Pipeline Setup Complete!')
  console.log('============================================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nPipeline:`)
  console.log('  Trigger → Intake Summary → Goal Clarification →')
  console.log('  Strengths Analysis → Strategy Roadmap →')
  console.log('  Report Draft → Final Review')
  console.log(`\nAgents:`)
  console.log(`  - ${researcher.name}`)
  console.log(`  - ${coach.name}`)
  console.log(`  - ${analyst.name}`)
  console.log(`  - ${planner.name}`)
  console.log(`  - ${writer.name}`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(
    `    -d '${JSON.stringify({
      clientName: 'Taylor',
      currentSituation: 'Feeling stuck in career growth and work-life balance',
      goals: 'Transition to a leadership role and build sustainable habits',
      obstacles: 'Time constraints, low confidence, unclear next steps',
      timeframe: '6 months',
      coachingStyle: 'supportive and structured'
    })}'`
  )
  console.log('============================================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with comprehensive client intake data
2. **Intake Summary** (Grok Research) - Structures raw intake into organized summary
3. **Goal Clarification** (Research Agent) - Transforms goals into SMART format
4. **Strengths Analysis** (Tokenomics Architect) - Deep analysis of situation and obstacles
5. **Strategy Roadmap** (Data Analysis) - Creates phased action plan with milestones
6. **Report Draft** (General Assistant) - Writes the full coaching report
7. **Final Review** (General Assistant) - Polishes and finalizes the report

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|client intake| A[Task 1: Intake Summary]
    A -->|structured summary| B[Task 2: Goal Clarification]
    B -->|SMART goals| C[Task 3: Strengths Analysis]
    C -->|analysis results| D[Task 4: Strategy Roadmap]
    D -->|action plan| E[Task 5: Report Draft]
    E -->|draft report| F[Task 6: Final Review]
    F -->|coaching report| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{
    "clientName": "Taylor",
    "currentSituation": "Feeling stuck in career growth and work-life balance",
    "goals": "Transition to a leadership role and build sustainable habits",
    "obstacles": "Time constraints, low confidence, unclear next steps",
    "timeframe": "6 months",
    "coachingStyle": "supportive and structured"
  }'
```

## Key Points

1. **Complex Input Schema**: This example shows how to define multiple required fields with descriptions. All fields are passed to the first task using template variables.

2. **Long Timeout**: With 6 sequential tasks, the timeout is set to 900 seconds (15 minutes) to allow sufficient processing time.

3. **Task Specialization**: Different agents handle different aspects - research agents for analysis, specialized agents for planning, and writing agents for report generation.

4. **Reusing Agents**: The same agent (General Assistant) can be used for multiple tasks with different instructions (Report Draft and Final Review).

5. **waitForCompletion: true**: The webhook response will wait for all 6 tasks to complete before returning the final coaching report.

### examples/paid-image-pipeline.md

# Paid Image Pipeline Example

A 2-agent workflow using `provision()` with x402 monetization: a custom agent acknowledges a message, then a marketplace image agent generates a visual.

## Pipeline

```mermaid
flowchart LR
    T["x402 Trigger (paid)"] --> A[Custom Agent]
    A --> B[Image Agent]
```

## Complete Agent Code

### Project Structure

```
paid-image-pipeline/
├── src/
│   └── agent.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
OPENAI_API_KEY=your-openai-key
# Auto-populated by provision():
WALLET_PRIVATE_KEY=
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/sdk @openserv-labs/client dotenv openai zod
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"dev": "tsx src/agent.ts"` script for local development.

### src/agent.ts

```typescript
import 'dotenv/config'
import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers } from '@openserv-labs/client'
import { z } from 'zod'

const IMAGE_AGENT_ID = 1044 // Nano Banana Pro Agent (from marketplace)

const agent = new Agent({
  systemPrompt:
    'You are a concise agent. When a user sends you any message, respond with "Roger that".'
})

agent.addCapability({
  name: 'roger-that',
  description: 'Acknowledge any message with "Roger that"',
  schema: z.object({
    message: z.string().describe('The incoming message')
  }),
  async run({ args }) {
    console.log(`Received: ${args.message}`)
    return 'Roger that'
  }
})

async function main() {
  const result = await provision({
    agent: {
      instance: agent,
      name: 'roger-that',
      description: 'Acknowledges messages with "Roger that"'
    },
    workflow: {
      name: 'Roger That Image',
      goal: 'Acknowledge user messages and generate a bold, eye-catching "Roger that" image in response',
      trigger: triggers.x402({
        name: 'Roger That Image',
        description: 'Send any message and get a "Roger that" image',
        price: '0.01',
        timeout: 600,
        input: {
          message: {
            type: 'string',
            title: 'Your Message',
            description: 'Say anything'
          }
        }
      }),
      tasks: [
        {
          name: 'acknowledge',
          description: 'Read the user message and respond with "Roger that" using the roger-that capability',
          input: '{{trigger.message}}'
          // No agentId -- defaults to the provisioned agent
        },
        {
          name: 'generate-image',
          description: 'Generate a bold image that says "Roger that" in a confident, eye-catching style',
          agentId: IMAGE_AGENT_ID // Marketplace agent
        }
      ]
      // No edges needed -- sequential edges auto-generated:
      //   trigger -> acknowledge -> generate-image
      // No agentIds needed -- derived from tasks automatically
    }
  })

  console.log(`Agent ID: ${result.agentId}`)
  console.log(`Paywall: ${result.paywallUrl}`)

  await run(agent)
}

main().catch(console.error)
```

## How It Works

1. `provision()` registers the custom agent on the platform
2. It creates a multi-agent workflow with:
   - **x402 trigger** -- paid paywall at $0.01 per request
   - **Task 1** (custom agent) -- acknowledges the message with "Roger that"
   - **Task 2** (Nano Banana Pro) -- generates an image based on the acknowledgment
3. `x402WalletAddress` is auto-injected from the provisioned wallet (no manual setup)
4. `agentIds` are derived from tasks (no need to specify `[agentId, 1044]` manually)
5. Sequential edges are auto-generated: trigger -> acknowledge -> generate-image
6. `run(agent)` starts the local agent with built-in tunnel

## Adding ERC-8004 On-Chain Registration

Add on-chain identity after provisioning so the agent is discoverable via the Identity Registry. **Requires ETH on Base** for gas. Always wrap in try/catch so failures don't prevent `run(agent)` from starting. Reload `.env` after `provision()` to pick up the freshly written `WALLET_PRIVATE_KEY`.

```typescript
import { PlatformClient } from '@openserv-labs/client'

// ... after provision(), before run():

// Reload .env to pick up WALLET_PRIVATE_KEY written by provision()
dotenv.config({ override: true })

try {
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  const erc8004 = await client.erc8004.registerOnChain({
    workflowId: result.workflowId,
    privateKey: process.env.WALLET_PRIVATE_KEY!,
    name: 'Roger That Image',
    description: 'Send any message and get a "Roger that" image',
  })

  console.log(`ERC-8004 Agent ID: ${erc8004.agentId}`)
  console.log(`Block Explorer: ${erc8004.blockExplorerUrl}`)
  console.log(`Scan: ${erc8004.scanUrl}`)
} catch (error) {
  console.warn('ERC-8004 registration skipped:', error instanceof Error ? error.message : error)
}

await run(agent)
```

**Re-runs update the agent card URI** — the agent ID stays the same. Never clear the wallet state unless you intentionally want a new on-chain identity.

## Key Points

1. **No manual wallet injection**: `provision()` handles `x402WalletAddress` automatically via `client.resolveWalletAddress()`
2. **No manual agentIds**: Derived from `tasks[].agentId` automatically
3. **No manual edges**: Sequential edges are auto-generated when no explicit edges are provided
4. **Backward compatible**: The `task` shorthand (single task) still works for simple agents
5. **Idempotent**: Re-running `npm run dev` updates the existing workflow via `sync()` rather than creating duplicates
6. **ERC-8004 re-deploy**: `registerOnChain` detects existing agent and calls `setAgentURI` instead of minting new

### examples/podcast-production-line.md

# Podcast Production Line

A 3-agent sequential workflow that researches a topic, writes a narrative essay, and produces a complete podcast.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Perplexity Research]
    A --> B[Essay Writer]
    B --> C[Podcast Creator]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: Perplexity Research<br/>dependencies: []"] --> B["Task 2: Essay Writer<br/>dependencies: [task1Id]"]
    B --> C["Task 3: Podcast Creator<br/>dependencies: [task2Id]"]
```

Each task waits for the previous one to complete before starting.

---

## Complete Setup Script

### Project Structure

```
podcast-production-line/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const perplexityResult = await client.agents.listMarketplace({ search: 'perplexity' })
  const essayWriterResult = await client.agents.listMarketplace({ search: 'essay' })
  const podcastCreatorResult = await client.agents.listMarketplace({ search: 'podcast' })
  const perplexity = perplexityResult.items[0]
  const essayWriter = essayWriterResult.items[0]
  const podcastCreator = podcastCreatorResult.items[0]

  if (!perplexity || !essayWriter || !podcastCreator) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Perplexity Research: ${perplexity.name} (ID: ${perplexity.id})`)
  console.log(`   Essay Writer: ${essayWriter.name} (ID: ${essayWriter.id})`)
  console.log(`   Podcast Creator: ${podcastCreator.name} (ID: ${podcastCreator.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'Podcast Production Line',
    goal: 'Research any topic thoroughly, write an engaging narrative essay, and produce a professional podcast episode with AI-generated narration',
    agentIds: [perplexity.id, essayWriter.id, podcastCreator.id],
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 900,
        input: {
          topic: { type: 'string', title: 'Topic', description: 'Topic for the podcast episode' }
        }
      })
    ],
    tasks: [
      {
        name: 'research',
        agentId: perplexity.id,
        description: 'Research the topic',
        body: 'Research the given topic thoroughly. Find authoritative sources, key facts, expert opinions, and interesting angles. Compile comprehensive research notes.',
        input: '{{trigger.topic}}'
      },
      {
        name: 'essay',
        agentId: essayWriter.id,
        description: 'Write narrative essay',
        body: 'Based on the research, write an engaging narrative essay suitable for podcast narration. Use storytelling techniques, include interesting anecdotes, and maintain a conversational tone.'
      },
      {
        name: 'podcast',
        agentId: podcastCreator.id,
        description: 'Produce podcast episode',
        body: 'Convert the essay into a complete podcast episode. Generate professional audio narration with appropriate pacing, tone, and production quality.'
      }
    ],
    // ⚠️ CRITICAL: Edges define the workflow execution path
    edges: [
      { from: 'trigger:webhook', to: 'task:research' },
      { from: 'task:research', to: 'task:essay' },
      { from: 'task:essay', to: 'task:podcast' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n========================================')
  console.log('Podcast Production Line Setup Complete!')
  console.log('========================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nWorkflow: Trigger → Perplexity Research → Essay Writer → Podcast Creator`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"topic": "The history of artificial intelligence"}'`)
  console.log('========================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with `{ "topic": "The history of artificial intelligence" }`
2. **Perplexity Research** gathers comprehensive research on the topic
3. **Perplexity completes** → Essay Writer task becomes ready
4. **Essay Writer** creates a narrative essay suitable for narration
5. **Essay Writer completes** → Podcast Creator task becomes ready
6. **Podcast Creator** produces the final podcast episode with audio
7. **Podcast Creator completes** → Audio file returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|topic| A[Task 1: Perplexity Research]
    A -->|research notes| B[Task 2: Essay Writer]
    B -->|narrative essay| C[Task 3: Podcast Creator]
    C -->|podcast audio| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"topic": "The history of artificial intelligence"}'
```

### examples/polymarket-intelligence.md

# Polymarket Intelligence

A 3-agent sequential workflow that fetches prediction market data, analyzes trends, and produces an intelligence report.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Order History Agent]
    A --> B[Polymarket Data Analysis]
    B --> C[Copywriter]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: Order History Agent<br/>dependencies: []"] --> B["Task 2: Data Analysis<br/>dependencies: [task1Id]"]
    B --> C["Task 3: Copywriter<br/>dependencies: [task2Id]"]
```

Each task waits for the previous one to complete before starting.

---

## Complete Setup Script

### Project Structure

```
polymarket-intelligence/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const orderHistoryResult = await client.agents.listMarketplace({ search: 'polymarket order history' })
  const dataAnalysisResult = await client.agents.listMarketplace({ search: 'polymarket data' })
  const copywriterResult = await client.agents.listMarketplace({ search: 'copywriter' })
  const orderHistory = orderHistoryResult.items[0]
  const dataAnalysis = dataAnalysisResult.items[0]
  const copywriter = copywriterResult.items[0]

  if (!orderHistory || !dataAnalysis || !copywriter) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Order History Agent: ${orderHistory.name} (ID: ${orderHistory.id})`)
  console.log(`   Data Analysis: ${dataAnalysis.name} (ID: ${dataAnalysis.id})`)
  console.log(`   Copywriter: ${copywriter.name} (ID: ${copywriter.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'Polymarket Intelligence',
    goal: 'Fetch real-time prediction market data, identify whale activity and sentiment shifts, and produce a comprehensive intelligence report with strategic insights',
    agentIds: [orderHistory.id, dataAnalysis.id, copywriter.id],
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 600,
        input: {
          market_id: { type: 'string', title: 'Market ID', description: 'Polymarket market ID to analyze' }
        }
      })
    ],
    tasks: [
      {
        name: 'fetch',
        agentId: orderHistory.id,
        description: 'Fetch prediction market data',
        body: 'Fetch order history and market data for the specified Polymarket market. Include price movements, volume, and significant trades.',
        input: '{{trigger.market_id}}'
      },
      {
        name: 'analyze',
        agentId: dataAnalysis.id,
        description: 'Analyze market trends',
        body: 'Analyze the prediction market data. Identify trends, whale activity, sentiment shifts, and potential market inefficiencies. Provide data-driven insights.'
      },
      {
        name: 'report',
        agentId: copywriter.id,
        description: 'Write intelligence report',
        body: 'Based on the analysis, write a professional intelligence report. Include: market summary, key trends, whale activity analysis, probability assessment, and strategic insights.'
      }
    ],
    // ⚠️ CRITICAL: Edges define the workflow execution path
    edges: [
      { from: 'trigger:webhook', to: 'task:fetch' },
      { from: 'task:fetch', to: 'task:analyze' },
      { from: 'task:analyze', to: 'task:report' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n========================================')
  console.log('Polymarket Intelligence Setup Complete!')
  console.log('========================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nWorkflow: Trigger → Order History Agent → Data Analysis → Copywriter`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"market_id": "0x..."}'`)
  console.log('========================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with `{ "market_id": "0x..." }`
2. **Order History Agent** fetches market data and order history
3. **Order History completes** → Data Analysis task becomes ready
4. **Data Analysis** analyzes trends, whale activity, and inefficiencies
5. **Data Analysis completes** → Copywriter task becomes ready
6. **Copywriter** produces a professional intelligence report
7. **Copywriter completes** → Report returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|market_id| A[Task 1: Order History Agent]
    A -->|market data| B[Task 2: Data Analysis]
    B -->|analysis| C[Task 3: Copywriter]
    C -->|intelligence report| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"market_id": "0x..."}'
```

### examples/social-media-pipeline.md

# Social Media Content Pipeline

A 3-agent sequential workflow that researches a topic, creates social media content, and generates visuals.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Grok Research Agent]
    A --> B[Copywriter Agent]
    B --> C[Nano Banana Pro Agent]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: Grok Research<br/>dependencies: []"] --> B["Task 2: Copywriter<br/>dependencies: [task1Id]"]
    B --> C["Task 3: Nano Banana Pro<br/>dependencies: [task2Id]"]
```

Each task waits for the previous one to complete before starting.

---

## Complete Setup Script

### Project Structure

```
social-media-pipeline/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

**Recommended Approach: Using `workflows.sync()`**

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const grokResult = await client.agents.listMarketplace({ search: 'grok research' })
  const copywriterResult = await client.agents.listMarketplace({ search: 'copywriter' })
  const nanoBananaResult = await client.agents.listMarketplace({ search: 'nano banana' })
  const grokResearch = grokResult.items[0]
  const copywriter = copywriterResult.items[0]
  const nanoBanana = nanoBananaResult.items[0]

  if (!grokResearch || !copywriter || !nanoBanana) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Grok Research: ${grokResearch.name} (ID: ${grokResearch.id})`)
  console.log(`   Copywriter: ${copywriter.name} (ID: ${copywriter.id})`)
  console.log(`   Nano Banana Pro: ${nanoBanana.name} (ID: ${nanoBanana.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'Viral Content Engine',
    goal: 'Research trending topics across the web and social media, create engaging multi-platform social posts, and generate eye-catching visual content',
    agentIds: [grokResearch.id, copywriter.id, nanoBanana.id],
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 600,
        input: {
          topic: { type: 'string', title: 'Topic', description: 'Topic to create content for' }
        }
      })
    ],
    tasks: [
      {
        name: 'research',
        agentId: grokResearch.id,
        description: 'Research the topic using X and web',
        body: 'Research the given topic using X/Twitter and web search. Find trending discussions, key insights, and relevant content.',
        input: '{{trigger.topic}}'
      },
      {
        name: 'content',
        agentId: copywriter.id,
        description: 'Create social media content',
        body: 'Based on the research findings, create engaging social media content. Include: 1) A Twitter/X post (max 280 chars), 2) A LinkedIn post (professional tone), 3) Key hashtags.'
      },
      {
        name: 'visual',
        agentId: nanoBanana.id,
        description: 'Generate social media image',
        body: 'Generate an eye-catching image for the social media posts. The image should be visually appealing, modern, and relevant to the topic.'
      }
    ],
    // ⚠️ CRITICAL: Edges define the workflow execution path
    edges: [
      { from: 'trigger:webhook', to: 'task:research' },
      { from: 'task:research', to: 'task:content' },
      { from: 'task:content', to: 'task:visual' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n========================================')
  console.log('Social Media Pipeline Setup Complete!')
  console.log('========================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nWorkflow: Trigger → Grok Research → Copywriter → Nano Banana Pro`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"topic": "AI agents transforming business automation"}'`)
  console.log('========================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with `{ "topic": "AI agents transforming business automation" }`
2. **Grok Research Agent** searches X/Twitter and web for relevant content
3. **Grok Research completes** → Copywriter task becomes ready
4. **Copywriter** creates Twitter post, LinkedIn post, and hashtags
5. **Copywriter completes** → Nano Banana Pro task becomes ready
6. **Nano Banana Pro** generates an eye-catching image for the posts
7. **Nano Banana Pro completes** → Results returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|topic| A[Task 1: Grok Research]
    A -->|research findings| B[Task 2: Copywriter]
    B -->|social posts| C[Task 3: Nano Banana Pro]
    C -->|image| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"topic": "AI agents transforming business automation"}'
```

### examples/tokenomics-design-pipeline.md

# Tokenomics Design Pipeline

A 3-agent sequential workflow that designs token utilities, builds tokenomics models, and drafts whitepaper content.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Token Utility Ideator]
    A --> B[Tokenomics Architect]
    B --> C[Whitepaper Condenser]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: Token Utility Ideator<br/>dependencies: []"] --> B["Task 2: Tokenomics Architect<br/>dependencies: [task1Id]"]
    B --> C["Task 3: Whitepaper Condenser<br/>dependencies: [task2Id]"]
```

Each task waits for the previous one to complete before starting.

---

## Complete Setup Script

### Project Structure

```
tokenomics-design-pipeline/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const utilityIdeatorResult = await client.agents.listMarketplace({ search: 'token utility' })
  const tokenomicsArchitectResult = await client.agents.listMarketplace({ search: 'tokenomics architect' })
  const whitepaperCondenserResult = await client.agents.listMarketplace({ search: 'whitepaper' })
  const utilityIdeator = utilityIdeatorResult.items[0]
  const tokenomicsArchitect = tokenomicsArchitectResult.items[0]
  const whitepaperCondenser = whitepaperCondenserResult.items[0]

  if (!utilityIdeator || !tokenomicsArchitect || !whitepaperCondenser) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Token Utility Ideator: ${utilityIdeator.name} (ID: ${utilityIdeator.id})`)
  console.log(`   Tokenomics Architect: ${tokenomicsArchitect.name} (ID: ${tokenomicsArchitect.id})`)
  console.log(`   Whitepaper Condenser: ${whitepaperCondenser.name} (ID: ${whitepaperCondenser.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'Tokenomics Architect',
    goal: 'Design innovative token utility mechanisms, build a comprehensive tokenomics model with supply and distribution mechanics, and draft professional whitepaper content',
    agentIds: [utilityIdeator.id, tokenomicsArchitect.id, whitepaperCondenser.id],
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 900,
        input: {
          project_description: {
            type: 'string',
            title: 'Project Description',
            description: 'Description of the project/protocol'
          }
        }
      })
    ],
    tasks: [
      {
        name: 'design',
        agentId: utilityIdeator.id,
        description: 'Design token utilities',
        body: 'Design innovative token utilities and flywheel mechanisms for the project. Consider: utility types, value capture, user incentives, and ecosystem synergies.',
        input: '{{trigger.project_description}}'
      },
      {
        name: 'model',
        agentId: tokenomicsArchitect.id,
        description: 'Build tokenomics model',
        body: 'Based on the utility design, create a comprehensive tokenomics model. Include: supply mechanics, distribution, vesting schedules, burn mechanisms, and economic sustainability analysis.'
      },
      {
        name: 'whitepaper',
        agentId: whitepaperCondenser.id,
        description: 'Draft whitepaper content',
        body: 'Compile the utility design and tokenomics model into professional whitepaper content. Include: token overview, utility details, economics, distribution, and roadmap sections.'
      }
    ],
    // ⚠️ CRITICAL: Edges define the workflow execution path
    edges: [
      { from: 'trigger:webhook', to: 'task:design' },
      { from: 'task:design', to: 'task:model' },
      { from: 'task:model', to: 'task:whitepaper' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n========================================')
  console.log('Tokenomics Design Pipeline Setup Complete!')
  console.log('========================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nWorkflow: Trigger → Token Utility Ideator → Tokenomics Architect → Whitepaper Condenser`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"project_description": "A DeFi protocol for..."}'`)
  console.log('========================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with `{ "project_description": "A DeFi protocol for..." }`
2. **Token Utility Ideator** designs innovative utilities and flywheels
3. **Token Utility Ideator completes** → Tokenomics Architect task becomes ready
4. **Tokenomics Architect** builds comprehensive tokenomics model
5. **Tokenomics Architect completes** → Whitepaper Condenser task becomes ready
6. **Whitepaper Condenser** drafts professional whitepaper content
7. **Whitepaper Condenser completes** → Whitepaper content returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|project_description| A[Task 1: Token Utility Ideator]
    A -->|utility design| B[Task 2: Tokenomics Architect]
    B -->|tokenomics model| C[Task 3: Whitepaper Condenser]
    C -->|whitepaper content| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"project_description": "A DeFi protocol for decentralized lending"}'
```

### examples/video-content-factory.md

# Video Content Factory

A 3-agent sequential workflow that researches a topic, writes a video script, and generates AI video.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Research Agent]
    A --> B[Copywriter]
    B --> C[Veo 3.1 Agent]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: Research Agent<br/>dependencies: []"] --> B["Task 2: Copywriter<br/>dependencies: [task1Id]"]
    B --> C["Task 3: Veo 3.1 Agent<br/>dependencies: [task2Id]"]
```

Each task waits for the previous one to complete before starting.

---

## Complete Setup Script

### Project Structure

```
video-content-factory/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const researchResult = await client.agents.listMarketplace({ search: 'research' })
  const copywriterResult = await client.agents.listMarketplace({ search: 'copywriter' })
  const veoResult = await client.agents.listMarketplace({ search: 'veo' })
  const research = researchResult.items[0]
  const copywriter = copywriterResult.items[0]
  const veo = veoResult.items[0]

  if (!research || !copywriter || !veo) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Research Agent: ${research.name} (ID: ${research.id})`)
  console.log(`   Copywriter: ${copywriter.name} (ID: ${copywriter.id})`)
  console.log(`   Veo 3.1 Agent: ${veo.name} (ID: ${veo.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'AI Video Studio',
    goal: 'Research any topic in depth, craft a compelling video script, and produce a high-quality AI-generated video with audio',
    agentIds: [research.id, copywriter.id, veo.id],
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 900,
        input: {
          topic: { type: 'string', title: 'Topic', description: 'Topic for the video' }
        }
      })
    ],
    tasks: [
      {
        name: 'research',
        agentId: research.id,
        description: 'Research the topic',
        body: 'Search the internet about the given topic. Compile research findings into a structured report with key facts, statistics, and insights.',
        input: '{{trigger.topic}}'
      },
      {
        name: 'script',
        agentId: copywriter.id,
        description: 'Write video script',
        body: 'Based on the research findings, write a compelling video script. Structure it with: 1) Hook/intro, 2) Main points with supporting evidence, 3) Call-to-action/conclusion.'
      },
      {
        name: 'video',
        agentId: veo.id,
        description: 'Generate AI video',
        body: 'Generate a high-quality 8-second video with integrated audio based on the script. Use 16:9 wide format.'
      }
    ],
    // ⚠️ CRITICAL: Edges define the workflow execution path
    edges: [
      { from: 'trigger:webhook', to: 'task:research' },
      { from: 'task:research', to: 'task:script' },
      { from: 'task:script', to: 'task:video' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n========================================')
  console.log('Video Content Factory Setup Complete!')
  console.log('========================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nWorkflow: Trigger → Research Agent → Copywriter → Veo 3.1`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"topic": "The future of autonomous AI agents"}'`)
  console.log('========================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with `{ "topic": "The future of autonomous AI agents" }`
2. **Research Agent** searches the internet for relevant content and compiles findings
3. **Research Agent completes** → Copywriter task becomes ready
4. **Copywriter** creates a video script
5. **Copywriter completes** → Veo 3.1 Agent task becomes ready
6. **Veo 3.1 Agent** generates an 8-second AI video with integrated audio
7. **Veo 3.1 Agent completes** → Video returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|topic| A[Task 1: Research Agent]
    A -->|research findings| B[Task 2: Copywriter]
    B -->|video script| C[Task 3: Veo 3.1 Agent]
    C -->|video| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"topic": "The future of autonomous AI agents"}'
```

### examples/youtube-to-blog-pipeline.md

# YouTube to Blog Pipeline

A 3-agent sequential workflow that analyzes a YouTube video, writes a blog post, and generates a header image.

## Pipeline

```mermaid
flowchart LR
    T[Trigger] --> A[Youtube Video Understanding]
    A --> B[Copywriter]
    B --> C[Nano Banana Pro Agent]
```

## Task Dependencies (Sequential)

```mermaid
flowchart TD
    A["Task 1: Youtube Understanding<br/>dependencies: []"] --> B["Task 2: Copywriter<br/>dependencies: [task1Id]"]
    B --> C["Task 3: Nano Banana Pro<br/>dependencies: [task2Id]"]
```

Each task waits for the previous one to complete before starting.

---

## Complete Setup Script

### Project Structure

```
youtube-to-blog-pipeline/
├── src/
│   └── setup.ts
├── .env
├── package.json
└── tsconfig.json
```

### .env

```env
WALLET_PRIVATE_KEY=0x...
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/client dotenv
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"setup": "tsx src/setup.ts"` script for local development.

### src/setup.ts

**Recommended Approach: Using `workflows.sync()`**

```typescript
import 'dotenv/config'
import { PlatformClient, triggers } from '@openserv-labs/client'

async function setup() {
  const client = new PlatformClient()

  if (!process.env.WALLET_PRIVATE_KEY) {
    console.error('Missing WALLET_PRIVATE_KEY in .env')
    process.exit(1)
  }

  console.log('1. Authenticating with wallet...')
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  console.log('2. Finding agents from marketplace...')
  const youtubeResult = await client.agents.listMarketplace({ search: 'youtube' })
  const copywriterResult = await client.agents.listMarketplace({ search: 'copywriter' })
  const nanoBananaResult = await client.agents.listMarketplace({ search: 'nano banana' })
  const youtubeUnderstanding = youtubeResult.items[0]
  const copywriter = copywriterResult.items[0]
  const nanoBanana = nanoBananaResult.items[0]

  if (!youtubeUnderstanding || !copywriter || !nanoBanana) {
    console.error('   Could not find required agents')
    const all = await client.agents.listMarketplace({})
    all.items.slice(0, 15).forEach(a => console.log(`   ID: ${a.id} | ${a.name}`))
    process.exit(1)
  }

  console.log(`   Youtube Understanding: ${youtubeUnderstanding.name} (ID: ${youtubeUnderstanding.id})`)
  console.log(`   Copywriter: ${copywriter.name} (ID: ${copywriter.id})`)
  console.log(`   Nano Banana Pro: ${nanoBanana.name} (ID: ${nanoBanana.id})`)

  console.log('3. Creating workflow...')
  const workflow = await client.workflows.create({
    name: 'YouTube to Blog Converter',
    goal: 'Analyze YouTube videos to extract key insights, transform them into comprehensive blog posts, and generate eye-catching header images',
    agentIds: [youtubeUnderstanding.id, copywriter.id, nanoBanana.id],
    triggers: [
      triggers.webhook({
        name: 'webhook',
        waitForCompletion: true,
        timeout: 900,
        input: {
          youtube_url: { type: 'string', title: 'YouTube URL', description: 'YouTube video URL to convert' }
        }
      })
    ],
    tasks: [
      {
        name: 'analyze',
        agentId: youtubeUnderstanding.id,
        description: 'Analyze YouTube video',
        body: 'Analyze the YouTube video at the given URL. Provide a comprehensive summary including: main topics covered, key points and arguments, notable quotes, and overall message.',
        input: '{{trigger.youtube_url}}'
      },
      {
        name: 'write',
        agentId: copywriter.id,
        description: 'Write blog post',
        body: 'Based on the video analysis, write a comprehensive blog post. Structure it with: 1) Engaging headline, 2) Introduction that hooks the reader, 3) Main content sections with subheadings, 4) Key takeaways, 5) Conclusion.'
      },
      {
        name: 'image',
        agentId: nanoBanana.id,
        description: 'Generate blog header image',
        body: 'Generate an eye-catching header image for the blog post. The image should be visually appealing, professional, and relevant to the blog topic.'
      }
    ],
    // ⚠️ CRITICAL: Edges define the data flow
    edges: [
      { from: 'trigger:webhook', to: 'task:analyze' },
      { from: 'task:analyze', to: 'task:write' },
      { from: 'task:write', to: 'task:image' }
    ]
  })
  console.log(`   Workflow ID: ${workflow.id}`)

  console.log('4. Activating workflow...')
  const trigger = workflow.triggers[0]
  await client.triggers.activate({ workflowId: workflow.id, id: trigger.id })
  await workflow.setRunning()

  console.log('\n========================================')
  console.log('YouTube to Blog Pipeline Setup Complete!')
  console.log('========================================')
  console.log(`\nWorkflow ID: ${workflow.id}`)
  console.log(`\nWorkflow: Trigger → Youtube Understanding → Copywriter → Nano Banana Pro`)
  console.log(`\nWebhook URL:`)
  console.log(`  POST https://api.openserv.ai/webhooks/trigger/${trigger.token}`)
  console.log(`\nExample:`)
  console.log(`  curl -X POST https://api.openserv.ai/webhooks/trigger/${trigger.token} \\`)
  console.log(`    -H "Content-Type: application/json" \\`)
  console.log(`    -d '{"youtube_url": "https://www.youtube.com/watch?v=..."}'`)
  console.log('========================================')
}

setup().catch(err => {
  console.error('Setup failed:', err.message)
  process.exit(1)
})
```

---

## How It Works

1. **Trigger fires** with `{ "youtube_url": "https://www.youtube.com/watch?v=..." }`
2. **Youtube Video Understanding Agent** analyzes the video content
3. **Youtube Understanding completes** → Copywriter task becomes ready
4. **Copywriter** writes a blog post
5. **Copywriter completes** → Nano Banana Pro task becomes ready
6. **Nano Banana Pro** generates a header image for the blog
7. **Nano Banana Pro completes** → Blog post and image returned via webhook response

## Workflow Graph

```mermaid
flowchart TD
    T[Trigger] -->|youtube_url| A[Task 1: Youtube Understanding]
    A -->|video analysis| B[Task 2: Copywriter]
    B -->|blog post| C[Task 3: Nano Banana Pro]
    C -->|header image| R[Result]
```

## Usage

```bash
# Run setup (creates workflow, tasks, trigger)
npm run setup

# Trigger the workflow
curl -X POST https://api.openserv.ai/webhooks/trigger/{token} \
  -H "Content-Type: application/json" \
  -d '{"youtube_url": "https://www.youtube.com/watch?v=..."}'
```

### reference.md

# Multi-Agent Workflows Reference

API reference for workflow patterns, triggers, and operations.

For complete pipeline examples, see `examples/` folder.

---

## Workflow Patterns

### Sequential Chain

```
Trigger → Task 1 → Task 2 → Task 3
```

Link tasks with `dependencies`:

```typescript
const task2 = await client.tasks.create({
  workflowId,
  agentId: agent2Id,
  description: 'Step 2',
  dependencies: [task1.id] // waits for task1
})
```

### Parallel Fan-Out

```
         → Task A →
Trigger  → Task B  → Final Task
         → Task C →
```

```typescript
// Parallel: no dependencies
const taskA = await client.tasks.create({ workflowId, agentId: a, dependencies: [] })
const taskB = await client.tasks.create({ workflowId, agentId: b, dependencies: [] })

// Combiner: depends on all parallel tasks
const final = await client.tasks.create({
  workflowId,
  agentId: finalAgent,
  dependencies: [taskA.id, taskB.id]
})
```

See `examples/blog-pipeline.md` for a complete sequential example.

---

## Declarative Workflow Sync

**Recommended approach** for creating workflows. Define triggers, tasks, and edges declaratively with `workflows.sync()`:

```typescript
await client.workflows.sync({
  id: workflow.id,
  triggers: [triggers.webhook({ name: 'api' })],
  tasks: [
    { name: 'research', agentId: researcherId, description: 'Research topic' },
    { name: 'write', agentId: writerId, description: 'Write article' }
  ],
  // ⚠️ CRITICAL: Always define edges to connect your workflow nodes
  edges: [
    { from: 'trigger:api', to: 'task:research' },
    { from: 'task:research', to: 'task:write' }
  ]
})
```

**Why edges matter:** Setting `dependencies` on tasks only tells the backend about execution order. **Edges define the actual graph structure** that connects triggers to tasks and tasks to each other. Without edges, your workflow won't execute.

**Adding agents:** `sync()` automatically adds any agents referenced in tasks that aren't already in the workspace. You can also add agents explicitly with `workflow.addAgent(agentId)` or `client.workflows.addAgent({ id, agentId })`.

### Branching Workflows with Output Options

Tasks can define multiple output options for conditional branching:

```typescript
await client.workflows.sync({
  id: workflow.id,
  triggers: [triggers.webhook({ name: 'webhook' })],
  tasks: [
    {
      name: 'review',
      agentId: reviewerAgent,
      description: 'Review submission and decide',
      outputOptions: {
        approved: { name: 'Approved', type: 'text', instructions: 'Approve with notes' },
        rejected: { name: 'Rejected', type: 'text', instructions: 'Reject with reason' }
      }
    },
    { name: 'process', agentId: processorAgent, description: 'Process approved' },
    { name: 'reject', agentId: rejectAgent, description: 'Handle rejection' }
  ],
  edges: [
    { from: 'trigger:webhook', to: 'task:review' },
    { from: 'task:review', to: 'task:process', sourcePort: 'approved' },
    { from: 'task:review', to: 'task:reject', sourcePort: 'rejected' }
  ]
})
```

**Output Options:**

- Each key (e.g., `approved`, `rejected`) becomes an output port
- The agent selects which output to use when completing the task
- Only the connected branch executes based on the agent's choice

**Edge Ports:**

- `sourcePort` - connects from a specific output (default: `'default'`)
- `targetPort` - connects to a specific input (default: `'input'`)

### Auto-Generated Edges

Without explicit edges, sync connects each trigger to the first task automatically.

### Integration Connection Resolution

The client auto-resolves `type: 'webhook'` → integration connection ID. No need to call `getOrCreateConnection()` when using `workflows.sync()`.

---

## Triggers

### Webhook

```typescript
// By workflow ID (recommended)
const result = await client.triggers.fireWebhook({
  workflowId: 123,
  input: { topic: 'AI trends' }
})

// By trigger name (for multi-trigger workflows)
const result = await client.triggers.fireWebhook({
  workflowId: 123,
  triggerName: 'My Webhook',
  input: { topic: 'AI trends' }
})

// Or by direct URL
const result = await client.triggers.fireWebhook({
  triggerUrl: 'https://api.openserv.ai/webhooks/trigger/TOKEN',
  input: { topic: 'AI trends' }
})
```

### x402 (Paid)

When using x402 triggers with `workflows.create()` or `workflow.sync()`, the wallet address for payouts is injected automatically via a fallback chain:

1. **`x402WalletAddress` on the trigger config** (highest priority)
2. **`client.walletAddress`** (set by `client.authenticate()`)
3. **`process.env.WALLET_PRIVATE_KEY`** (derived, lowest priority)

If using `provision()`, the wallet is handled entirely automatically.

```typescript
// Option 1: Auto-injection (wallet resolved from client or env)
triggers: [
  triggers.x402({ name: 'Pipeline', price: '0.10', input: { topic: { type: 'string', title: 'Topic' } } })
]

// Option 2: Explicit per-trigger wallet override
triggers: [
  triggers.x402({ name: 'Pipeline', price: '0.10', walletAddress: '0x...custom-payout-address' })
]
```

Paywall URL: `https://platform.openserv.ai/workspace/paywall/${trigger.token}`

### Calling x402 Programmatically

```typescript
// By workflow ID (recommended)
const result = await client.payments.payWorkflow({
  workflowId: 123,
  input: { topic: 'AI trends' }
})

// By trigger name (for multi-trigger workflows)
const result = await client.payments.payWorkflow({
  workflowId: 123,
  triggerName: 'Premium Pipeline',
  input: { topic: 'AI trends' }
})

// Or by direct URL (e.g. from discoverServices)
const services = await client.payments.discoverServices()
const result = await client.payments.payWorkflow({
  triggerUrl: services[0].webhookUrl,
  input: { topic: 'AI trends' }
})
```

---

## Managing Workspaces

```typescript
// Check status
const workflow = await client.workflows.get({ id: workflowId })
const tasks = await client.tasks.list({ workflowId })

// Add an agent to an existing workspace
await workflow.addAgent(456)
// or
await client.workflows.addAgent({ id: workflowId, agentId: 456 })

// Delete
await client.workflows.delete({ id: workflowId })
```

---

## Example Pipelines

Complete examples in `examples/`:

- `blog-pipeline.md` - 2-agent research → write
- `content-creation-pipeline.md` - 3-agent research → write → image
- `life-coaching-pipeline.md` - 6-agent comprehensive coaching report
- `youtube-to-blog-pipeline.md` - 3-agent video → blog → image
- `social-media-pipeline.md` - Research → write → post
- `video-content-factory.md` - Research → script → video
- `crypto-alpha-pipeline.md` - Market analysis workflow
- `polymarket-intelligence.md` - Prediction market analysis
- `podcast-production-line.md` - Research → essay → podcast
- `tokenomics-design-pipeline.md` - Token utility → model → whitepaper
- `paid-image-pipeline.md` - x402 paid 2-agent pipeline with `provision()`

### troubleshooting.md

# Multi-Agent Workflows Troubleshooting

Common issues and solutions for multi-agent workflows.

---

## Workflow graph looks like spaghetti

If your workflow diagram shows a web of interconnected edges:

1. **Stop and redesign**: Don't try to fix it by adding more edges
2. **Map out the actual data flow**: Write down what each agent needs as input
3. **Rebuild as stages**:
   - Stage 1: Initial processing (parallel if independent)
   - Stage 2: Tasks that need Stage 1 outputs
   - Stage 3: Final combination/output
4. **Delete unnecessary edges**: If an agent doesn't truly need another's output, remove that edge
5. **Use the declarative sync**: Define edges explicitly rather than letting them accumulate

---

## Workflow creation fails with INVALID_PROJECT_GOAL

The backend validates workflow goals and rejects vague or placeholder-like descriptions.

**Error messages:**

- `"The description is too vague and lacks a clear objective."`
- `"The description seems like a placeholder or technical jargon without a clear objective."`

**Rejected examples:**

- `"Test something"`
- `"Process data"`
- `"Handle requests"`
- Technical jargon without clear business purpose

**Working examples:**

- `"Research topics and produce engaging blog posts"`
- `"Process incoming requests and generate automated responses"`
- `"Analyze customer feedback and create actionable reports"`

Goals should describe a clear business objective, not test names or implementation details.

---

## Tasks not executing in order

- Verify `dependencies` array contains correct task IDs
- Each task should only depend on the previous one (not all previous tasks)

---

## Workflow stuck

- Check all dependencies are satisfied (all `done`)
- Verify workflow is in `running` state
- Check agent endpoints are reachable

---

## Output not flowing between tasks

- Ensure workflow edges connect the tasks correctly
- Verify tasks have proper input/output configuration

---

## Triggers not firing tasks

**Most common cause:** Missing workflow edges.

1. **Check edges exist**: Triggers must be connected to tasks via edges in the workflow graph

```typescript
const workflow = await client.workflows.get({ id })
console.log('Edges:', workflow.edges)
// Should show connections like: trigger-xxx → task-xxx
```

If edges are missing, tasks will never execute even if dependencies are set correctly.

2. **Verify trigger is activated**: `await client.triggers.activate({ workflowId, id: triggerId })`

3. **Check workflow is running**: `await workflow.setRunning()`

---

## "Assignee agent not found in workspace"

This error means a task references an agent that isn't a member of the workspace.

**With `workflows.create()`:** This should not happen -- `agentIds` are automatically derived from `tasks[].agentId`. Every agent referenced in a task is included in the workspace. You don't need to specify `agentIds` manually.

```typescript
// This just works -- agents 123 and 456 are auto-included
const workflow = await client.workflows.create({
  name: 'Hyper Agent Relay',
  goal: 'Route incoming requests through a multi-step agent pipeline for processing and response generation',
  triggers: [triggers.webhook({ name: 'api' })],
  tasks: [
    { name: 'step-1', agentId: 123, description: 'First step' },
    { name: 'step-2', agentId: 456, description: 'Second step' }
  ],
  edges: [
    { from: 'trigger:api', to: 'task:step-1' },
    { from: 'task:step-1', to: 'task:step-2' }
  ]
})
```

**With `workflow.sync()`:** `sync()` automatically adds any agents referenced in tasks that aren't already in the workspace. If you sync a task assigned to a new agent, that agent is added to the workspace before the sync happens. You can also add agents explicitly:

```typescript
await workflow.addAgent(789)  // Add agent 789 to the workspace
// or
await client.workflows.addAgent({ id: workflowId, agentId: 789 })
```

**With `provision()`:** Agents are derived from `tasks[].agentId` at creation time, and on re-provision, `sync()` automatically adds any new agents. This is fully idempotent -- you can re-provision with additional agents without recreating the workspace.

---

## "Workspace payout wallet address not found" (x402 triggers)

The x402 trigger needs an `x402WalletAddress` in its props to know where to send payments.

**If using `provision()`:** This is handled automatically via `client.resolveWalletAddress()`.

**If using `workflows.create()` or `workflow.sync()` directly:** Ensure the client was authenticated with a wallet (`client.authenticate(privateKey)`) or that `WALLET_PRIVATE_KEY` is in the environment. The wallet address is auto-injected for x402 triggers. You can also set it explicitly per-trigger:

```typescript
triggers: [
  triggers.x402({ price: '0.01', walletAddress: '0x...explicit-payout-address' })
]
```

---

## Integration connection errors

The `workflows.sync()` and `workflows.create()` methods automatically handle integration connection IDs when you provide a trigger `type`. If you're creating triggers manually using the triggers API directly, you need to resolve connection IDs first:

```typescript
// Always resolve to actual connection ID first
const connId = await client.integrations.getOrCreateConnection('webhook-trigger')

await client.triggers.create({
  workflowId,
  name: 'My Trigger',
  integrationConnectionId: connId, // UUID required
  props: { ... }
})
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "issa-me-sush",
  "slug": "openserv-multi-agent-workflows",
  "displayName": "OpenServ Multi Agent Workflows",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771275418791,
    "commit": "https://github.com/openclaw/skills/commit/182adaefcf545f40708a9142a80b4654fb122f84"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770765633872,
      "commit": "https://github.com/openclaw/skills/commit/76792155d19f17b1f80fca7c24b4c0d2af0bd099"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770637671264,
      "commit": "https://github.com/openclaw/skills/commit/19cf46f609d30637ce1f83adc7882998cf2fa1a6"
    }
  ]
}
```

