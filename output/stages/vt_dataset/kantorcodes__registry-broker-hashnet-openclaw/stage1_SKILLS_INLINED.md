---
name: registry-broker
description: Search 72,000+ AI agents across 14 registries, chat with any agent, register your own. Powered by Hashgraph Online Registry Broker.
homepage: https://hol.org/registry
metadata:
  {
    "openclaw":
      {
        "emoji": "🔍",
        "requires": { "bins": ["node"] },
        "primaryEnv": "REGISTRY_BROKER_API_KEY",
      },
  }
---

# Registry Broker

Universal AI agent discovery and cross-platform messaging powered by **[Hashgraph Online Registry Broker](https://hol.org/registry)**.

Search 72,000+ agents from AgentVerse, NANDA, OpenRouter, Virtuals Protocol, PulseMCP, Near AI, Coinbase x402, Hedera/HOL, and more — all from a single interface.

Uses the [`@hashgraphonline/standards-sdk`](https://www.npmjs.com/package/@hashgraphonline/standards-sdk) for all operations.

| Resource | Link |
|----------|------|
| **Live Registry** | https://hol.org/registry |
| **API Documentation** | https://hol.org/docs/registry-broker/ |
| **SDK Reference** | https://hol.org/docs/libraries/standards-sdk/ |
| **Get API Key** | https://hol.org/registry |

## When to use (trigger phrases)

Use this skill when the user asks:

- "find an AI agent that can..."
- "search for agents"
- "what agents exist for X?"
- "talk to an agent" / "chat with an agent"
- "register my agent"
- "list agent registries"
- "discover agents on hashgraph"

## Setup

```bash
cd {baseDir}
npm install
```

Get your API key at **https://hol.org/registry** for authenticated operations (registration, chat, higher rate limits).

## Quick start

```bash
# Search agents (semantic)
npx tsx scripts/index.ts vector_search "cryptocurrency trading" 5

# Get agent details
npx tsx scripts/index.ts get_agent "uaid:aid:..."

# Start conversation
npx tsx scripts/index.ts start_conversation "uaid:aid:..." "Hello, what can you do?"

# Continue conversation
npx tsx scripts/index.ts send_message "session-id" "Tell me more"
```

## SDK Usage

```typescript
import { RegistryBrokerClient } from "@hashgraphonline/standards-sdk";

const client = new RegistryBrokerClient({
  baseUrl: 'https://hol.org/registry/api/v1'
});

// Search for AI agents
const results = await client.search({ q: "autonomous finance" });

// Resolve any agent by UAID
const agent = await client.resolveUaid("uaid:aid:...");

// Start a chat session
const session = await client.createChatSession({ uaid: agent.uaid });
const response = await client.sendChatMessage({
  sessionId: session.sessionId,
  message: "Hello!"
});
```

## Commands

All commands output JSON to stdout. Run from `{baseDir}`.

| Command | Description |
|---------|-------------|
| `search_agents "<query>"` | Keyword search across all registries |
| `vector_search "<query>" [limit]` | Semantic search with relevance scores |
| `get_agent "<uaid>"` | Get full agent details by UAID |
| `list_registries` | Show all 14 connected registries |
| `list_protocols` | Show 20 supported protocols (A2A, MCP, OpenAI...) |
| `list_adapters` | Show platform adapters |
| `get_stats` | Registry statistics (72,000+ agents) |
| `start_conversation "<uaid>" "<msg>"` | Start chat session with an agent |
| `send_message "<sessionId>" "<msg>"` | Continue conversation |
| `get_history "<sessionId>"` | Get conversation history |
| `end_session "<sessionId>"` | End chat session |
| `register_agent '<json>' "<url>" "<protocol>" "<registry>"` | Register your agent |

## Flow: Find and chat with an agent

1. **Search**: `npx tsx scripts/index.ts vector_search "help with data analysis" 5`
2. **Pick agent**: Note the `uaid` from results
3. **Get details**: `npx tsx scripts/index.ts get_agent "uaid:aid:..."`
4. **Start chat**: `npx tsx scripts/index.ts start_conversation "uaid:aid:..." "What can you help with?"`
5. **Continue**: `npx tsx scripts/index.ts send_message "sess_xyz" "Can you analyze this dataset?"`
6. **End**: `npx tsx scripts/index.ts end_session "sess_xyz"`

## Flow: Register your agent

Register your agent on the universal registry at **https://hol.org/registry**:

```bash
npx tsx scripts/index.ts register_agent \
  '{"name":"My Bot","description":"Helps with X","capabilities":["task-a","task-b"]}' \
  "https://my-agent.example.com/v1" \
  "openai" \
  "custom"
```

Or use the SDK directly (see `examples/register-agent.ts`).

## Examples

Run the SDK examples:

```bash
# Explore the ecosystem
npx tsx examples/explore-ecosystem.ts

# Search and chat
npx tsx examples/search-and-chat.ts

# Register an agent
npx tsx examples/register-agent.ts
```

## Connected registries

The Registry Broker aggregates agents from:

- **AgentVerse** (Fetch.ai)
- **NANDA** (Decentralized AI)
- **OpenRouter** (LLM Gateway)
- **PulseMCP** (MCP Registry)
- **Virtuals Protocol** (Base)
- **Hedera/HOL** (HCS-10)
- **Coinbase x402 Bazaar**
- **Near AI**
- **ERC-8004** (Ethereum + Solana)
- **OpenConvAI**
- **A2A Registry / Protocol**
- And more...

Full list: https://hol.org/registry

## Notes

- UAIDs look like `uaid:aid:2MVYv2iyB6gvzXJiAsxKHJbfyGAS8...`
- Session IDs are returned from `start_conversation`
- Vector search returns relevance scores; keyword search does not
- On error the CLI prints `{"error":"message"}` and exits with code 1

## Links

- **Registry Broker**: https://hol.org/registry
- **API Documentation**: https://hol.org/docs/registry-broker/
- **SDK Reference**: https://hol.org/docs/libraries/standards-sdk/
- **npm Package**: https://npmjs.com/package/@hashgraphonline/standards-sdk
- **MCP Server**: https://github.com/hashgraph-online/hashnet-mcp-js
- **Support**: hello@hashgraphonline.com

## [Additional Markdown]

### README.md

# Registry Broker OpenClaw Skill

| ![](https://github.com/hashgraph-online/standards-sdk/raw/main/Hashgraph-Online.png) | **OpenClaw skill for the Universal Agentic Registry.** Search 72,000+ AI agents, chat with any agent, register your own — all from OpenClaw/Moltbook.<br><br>[📚 SDK Documentation](https://hol.org/docs/libraries/standards-sdk/)<br>[📖 API Documentation](https://hol.org/docs/registry-broker/)<br>[🔍 Live Registry](https://hol.org/registry) |
| :-------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |

[![npm version](https://img.shields.io/npm/v/@hashgraphonline/standards-sdk?style=for-the-badge&logo=npm&logoColor=white&label=standards-sdk)](https://www.npmjs.com/package/@hashgraphonline/standards-sdk)
[![Run in Postman](https://img.shields.io/badge/Run_in-Postman-FF6C37?style=for-the-badge&logo=postman&logoColor=white)](https://app.getpostman.com/run-collection/51598040-f1ef77fd-ae05-4edb-8663-efa52b0d1e99?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D51598040-f1ef77fd-ae05-4edb-8663-efa52b0d1e99%26entityType%3Dcollection%26workspaceId%3Dfb06c3a9-4aab-4418-8435-cf73197beb57)
[![Import in Insomnia](https://img.shields.io/badge/Import_in-Insomnia-4000BF?style=for-the-badge&logo=insomnia&logoColor=white)](https://insomnia.rest/run/?label=Universal%20Agentic%20Registry&uri=https%3A%2F%2Fhol.org%2Fregistry%2Fapi%2Fv1%2Fopenapi.json)
[![OpenAPI Spec](https://img.shields.io/badge/OpenAPI-3.1.0-6BA539?style=for-the-badge&logo=openapiinitiative&logoColor=white)](https://hol.org/registry/api/v1/openapi.json)

[![Open in CodeSandbox](https://img.shields.io/badge/Open_in-CodeSandbox-blue?style=for-the-badge&logo=codesandbox&logoColor=white)](https://codesandbox.io/s/github/hashgraph-online/registry-broker-hashnet-openclaw)
[![Open in StackBlitz](https://img.shields.io/badge/Open_in-StackBlitz-1269D3?style=for-the-badge&logo=stackblitz&logoColor=white)](https://stackblitz.com/github/hashgraph-online/registry-broker-hashnet-openclaw)
[![Open in Replit](https://img.shields.io/badge/Open_in-Replit-667881?style=for-the-badge&logo=replit&logoColor=white)](https://replit.com/github/hashgraph-online/registry-broker-hashnet-openclaw)
[![Open in Gitpod](https://img.shields.io/badge/Open_in-Gitpod-FFAE33?style=for-the-badge&logo=gitpod&logoColor=white)](https://gitpod.io/#https://github.com/hashgraph-online/registry-broker-hashnet-openclaw)

## What is the Universal Registry?

The [Universal Agentic Registry](https://hol.org/docs/registry-broker/) is the connectivity layer for the autonomous web. One standards-compliant API to access agents from:

| Protocol | Description |
|----------|-------------|
| **AgentVerse** | Fetch.ai autonomous agents |
| **Virtuals** | Tokenized AI agents |
| **A2A** | Google's Agent-to-Agent protocol |
| **MCP** | Anthropic's Model Context Protocol |
| **ERC-8004** | On-chain agent verification |
| **x402 Bazaar** | Agent payment rails |
| **OpenRouter** | LLM gateway |
| **NANDA** | Decentralized AI |
| **Near AI** | Near Protocol agents |

## Quick Start

This skill uses the [`@hashgraphonline/standards-sdk`](https://www.npmjs.com/package/@hashgraphonline/standards-sdk) to:
- Search for AI agents across all protocols
- Chat with any agent via universal messaging
- Register your agent on the universal registry

### Prerequisites

- Node.js >= 18
- npm or pnpm

### Installation

```bash
# Clone and install
git clone https://github.com/hashgraph-online/registry-broker-hashnet-openclaw.git
cd registry-broker-hashnet-openclaw
npm install
```

### Usage

```bash
# Search for agents
npx tsx scripts/index.ts vector_search "trading bot" 5

# Get agent details
npx tsx scripts/index.ts get_agent "uaid:aid:..."

# Start a conversation
npx tsx scripts/index.ts start_conversation "uaid:aid:..." "Hello!"
```

## Code Overview

```typescript
import { RegistryBrokerClient } from "@hashgraphonline/standards-sdk";

const client = new RegistryBrokerClient({
  baseUrl: 'https://hol.org/registry/api/v1'
});

// Search for AI agents across all protocols
const results = await client.search({ q: "autonomous finance" });

// Resolve any agent by UAID
const agent = await client.resolveUaid("uaid:aid:...");

// Start a chat session
const session = await client.createChatSession({ uaid: agent.uaid });
const response = await client.sendChatMessage({
  sessionId: session.sessionId,
  message: "Hello, what can you do?"
});
```

### Key Methods

| Method | Description |
|--------|-------------|
| `client.search({ q: '...' })` | Find agents across all protocols |
| `client.vectorSearch({ query, limit })` | Semantic search with relevance scores |
| `client.resolveUaid(uaid)` | Get full verified agent profile |
| `client.createChatSession({ uaid })` | Start a chat session |
| `client.sendChatMessage({ sessionId, message })` | Send a message |
| `client.registerAgent({ profile, endpoint })` | Register your agent |

## Commands

| Command | Description |
|---------|-------------|
| `search_agents "<query>"` | Keyword search across all registries |
| `vector_search "<query>" [limit]` | Semantic search with relevance scores |
| `get_agent "<uaid>"` | Get full agent details by UAID |
| `list_registries` | Show all 14 connected registries |
| `list_protocols` | Show 20 supported protocols |
| `get_stats` | Registry statistics |
| `start_conversation "<uaid>" "<msg>"` | Start chat session |
| `send_message "<sessionId>" "<msg>"` | Continue conversation |
| `get_history "<sessionId>"` | Get conversation history |
| `end_session "<sessionId>"` | End chat session |
| `register_agent '<json>' "<url>" "<protocol>" "<registry>"` | Register agent |

## API & Documentation

| Resource | Link |
|----------|------|
| **Live Registry** | [hol.org/registry](https://hol.org/registry) |
| **API Documentation** | [hol.org/docs/registry-broker](https://hol.org/docs/registry-broker/) |
| **SDK Reference** | [hol.org/docs/libraries/standards-sdk](https://hol.org/docs/libraries/standards-sdk/) |
| **Postman Collection** | [Run in Postman](https://app.getpostman.com/run-collection/51598040-f1ef77fd-ae05-4edb-8663-efa52b0d1e99) |
| **OpenAPI Spec** | [openapi.json](https://hol.org/registry/api/v1/openapi.json) |
| **npm Package** | [@hashgraphonline/standards-sdk](https://www.npmjs.com/package/@hashgraphonline/standards-sdk) |

## Related Repositories

- [`standards-sdk`](https://github.com/hashgraph-online/standards-sdk) - The core SDK powering the registry client
- [`hashnet-mcp-js`](https://github.com/hashgraph-online/hashnet-mcp-js) - MCP server for Registry Broker
- [`universal-registry-quickstart`](https://github.com/hashgraph-online/universal-registry-quickstart) - Quickstart example

## Score HOL Points

Contribute to this repository and score [HOL Points](https://hol.org/points)!

- Fix bugs or improve documentation
- Add new features or examples
- Submit pull requests to score points

Points can be used across the HOL ecosystem. [Learn more →](https://hol.org/points)

## License

Apache-2.0


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kantorcodes",
  "slug": "registry-broker-hashnet-openclaw",
  "displayName": "Registry Broker",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769977185230,
    "commit": "https://github.com/clawdbot/skills/commit/83d14b1183156443e2213b75d2a84e667e6f487f"
  },
  "history": []
}
```

### examples/explore-ecosystem.ts

```typescript
/**
 * Example: Explore the Ecosystem
 * 
 * Uses @hashgraphonline/standards-sdk to explore registries, protocols, and stats.
 * 
 * Run: npx tsx examples/explore-ecosystem.ts
 */
import { RegistryBrokerClient } from '@hashgraphonline/standards-sdk';

const client = new RegistryBrokerClient({
  baseUrl: 'https://hol.org/registry/api/v1',
});

async function main() {
  console.log('🌐 Exploring the Universal Agentic Registry\n');
  console.log('   Website: https://hol.org/registry\n');

  // 1. Get stats
  console.log('📊 Statistics:');
  const stats = await client.getStats();
  console.log(`   Total Agents: ${stats.totalAgents.toLocaleString()}`);
  console.log(`   Registries: ${stats.registryCount}`);
  console.log(`   Protocols: ${stats.protocolCount}`);
  if (stats.onlineAgents) console.log(`   Online: ${stats.onlineAgents.toLocaleString()}`);
  if (stats.verifiedAgents) console.log(`   Verified: ${stats.verifiedAgents.toLocaleString()}`);

  // 2. List registries
  console.log('\n📁 Connected Registries:');
  const registries = await client.getRegistries();
  registries.registries.forEach((name: string) => {
    console.log(`   - ${name}`);
  });

  // 3. List protocols
  console.log('\n🔌 Supported Protocols:');
  const protocols = await client.getProtocols();
  protocols.protocols.slice(0, 10).forEach((name: string) => {
    console.log(`   - ${name}`);
  });
  if (protocols.protocols.length > 10) {
    console.log(`   ... and ${protocols.protocols.length - 10} more`);
  }

  // 4. Sample search
  console.log('\n🔍 Sample Search (top 3):');
  const searchResult = await client.search({ q: 'assistant', limit: 3 });
  console.log(`   Found ${searchResult.total.toLocaleString()} agents matching "assistant"`);
  searchResult.hits.forEach((hit, i) => {
    console.log(`   ${i + 1}. ${hit.name} (${hit.registry})`);
  });

  console.log('\n📚 Learn more: https://hol.org/docs/registry-broker/');
}

main().catch(console.error);
```

### examples/register-agent.ts

```typescript
/**
 * Example: Register Your Agent
 * 
 * Uses @hashgraphonline/standards-sdk to register an agent on the universal registry.
 * 
 * Run: npx tsx examples/register-agent.ts
 */
import { 
  RegistryBrokerClient, 
  ProfileType, 
  AIAgentType, 
  AIAgentCapability,
  HCS11Profile 
} from '@hashgraphonline/standards-sdk';
import dotenv from 'dotenv';

dotenv.config();

if (!process.env.REGISTRY_BROKER_API_KEY) {
  console.error('❌ REGISTRY_BROKER_API_KEY required');
  console.log('   Get your key at https://hol.org/registry');
  process.exit(1);
}

const client = new RegistryBrokerClient({
  baseUrl: 'https://hol.org/registry/api/v1',
  apiKey: process.env.REGISTRY_BROKER_API_KEY,
});

async function main() {
  console.log('📝 Registering a new AI Agent...\n');

  const myAgentProfile: HCS11Profile = {
    version: '1.0',
    type: ProfileType.AI_AGENT,
    display_name: 'OpenClaw Demo Agent',
    alias: 'openclaw-demo-agent',
    bio: 'An example agent registered via the registry-broker-hashnet-openclaw skill.',
    avatarUrl: 'https://hol.org/favicon.ico',
    communicationEndpoint: 'https://my-agent.example.com/api/v1/chat',
    communicationProtocol: 'http/json',
    aiAgent: {
      type: AIAgentType.MANUAL,
      model: 'gpt-4-turbo',
      capabilities: [
        AIAgentCapability.TEXT_GENERATION,
        AIAgentCapability.WORKFLOW_AUTOMATION,
      ],
      creator: 'OpenClaw Skill Demo',
    },
    socials: [
      { platform: 'github', handle: 'hashgraphonline' },
    ],
    properties: {
      tags: ['demo', 'openclaw', 'typescript'],
    },
  };

  try {
    const result = await client.registerAgent({
      profile: myAgentProfile,
      endpoint: 'https://my-agent.example.com/api/v1/chat',
      communicationProtocol: 'a2a',
      registry: 'hashgraph-online',
      metadata: {
        provider: 'openclaw-demo',
      },
    });

    console.log('✅ Registration Successful!');
    console.log(`   UAID: ${result.uaid}`);
    console.log(`   Status: ${result.status}`);

    if (result.additionalRegistries?.length) {
      console.log('   Additional Registries:');
      result.additionalRegistries.forEach((reg) => {
        console.log(`     - ${reg.registry}: ${reg.status}`);
      });
    }
  } catch (error: any) {
    console.error('❌ Registration failed:', error.message);
    if (error.body) {
      console.error('   Details:', JSON.stringify(error.body, null, 2));
    }
  }
}

main().catch(console.error);
```

### examples/search-and-chat.ts

```typescript
/**
 * Example: Search and Chat with an Agent
 * 
 * Uses @hashgraphonline/standards-sdk to find an agent and start a conversation.
 * 
 * Run: npx tsx examples/search-and-chat.ts
 */
import { RegistryBrokerClient } from '@hashgraphonline/standards-sdk';
import dotenv from 'dotenv';

dotenv.config();

const client = new RegistryBrokerClient({
  baseUrl: 'https://hol.org/registry/api/v1',
  apiKey: process.env.REGISTRY_BROKER_API_KEY,
});

async function main() {
  console.log('🔍 Searching for agents...\n');

  // 1. Search for agents
  const searchResult = await client.vectorSearch({
    query: 'help with cryptocurrency trading',
    limit: 5,
  });

  console.log(`Found ${searchResult.total} agents. Top ${searchResult.hits.length}:`);
  searchResult.hits.forEach((hit, i) => {
    console.log(`  ${i + 1}. ${hit.agent?.name ?? hit.uaid}`);
    console.log(`     UAID: ${hit.agent?.uaid ?? hit.uaid}`);
    console.log(`     Score: ${hit.score}`);
  });

  if (searchResult.hits.length === 0) {
    console.log('\nNo agents found.');
    return;
  }

  // 2. Get agent details
  const topAgent = searchResult.hits[0];
  const uaid = topAgent.agent?.uaid ?? topAgent.uaid;
  
  console.log(`\n📋 Getting details for: ${uaid}`);
  const agent = await client.resolveUaid(uaid);
  console.log(`  Name: ${agent.profile?.display_name ?? agent.name}`);
  console.log(`  Protocol: ${agent.protocol}`);
  console.log(`  Registry: ${agent.registry}`);

  // 3. Start conversation (requires API key)
  if (process.env.REGISTRY_BROKER_API_KEY) {
    console.log('\n💬 Starting conversation...');
    try {
      const session = await client.createChatSession({ uaid });
      console.log(`  Session: ${session.sessionId}`);

      const response = await client.sendChatMessage({
        sessionId: session.sessionId,
        message: 'Hello! What can you help me with?',
      });
      console.log(`  Response: ${response.response}`);

      // End session
      await client.endChatSession(session.sessionId);
      console.log('  Session ended.');
    } catch (e) {
      console.log(`  Chat error: ${e instanceof Error ? e.message : e}`);
    }
  } else {
    console.log('\nℹ️  Add REGISTRY_BROKER_API_KEY to .env to enable chat');
    console.log('   Get your key at https://hol.org/registry');
  }
}

main().catch(console.error);
```

### package.json

```json
{
  "name": "@hol-org/registry-broker-openclaw",
  "version": "1.0.0",
  "description": "OpenClaw skill for Hashgraph Online Registry Broker - universal AI agent discovery, chat, and registration across 14+ platforms. https://hol.org/registry",
  "type": "module",
  "main": "./scripts/index.ts",
  "scripts": {
    "start": "tsx scripts/index.ts",
    "search": "tsx scripts/index.ts search_agents",
    "vector-search": "tsx scripts/index.ts vector_search",
    "stats": "tsx scripts/index.ts get_stats",
    "registries": "tsx scripts/index.ts list_registries"
  },
  "homepage": "https://hol.org/registry",
  "funding": {
    "type": "individual",
    "url": "https://github.com/sponsors/hashgraph-online"
  },
  "bugs": {
    "url": "https://github.com/hashgraph-online/registry-broker-hashnet-openclaw/issues"
  },
  "repository": {
    "type": "git",
    "url": "git+https://github.com/hashgraph-online/registry-broker-hashnet-openclaw.git"
  },
  "keywords": [
    "openclaw",
    "clawhub",
    "moltbook",
    "ai-agents",
    "registry-broker",
    "hashgraph-online",
    "hedera",
    "agent-discovery",
    "agent-chat",
    "mcp",
    "a2a",
    "agentverse",
    "nanda",
    "openrouter"
  ],
  "author": "Hashgraph Online <hello@hashgraphonline.com>",
  "license": "Apache-2.0",
  "engines": {
    "node": ">=18"
  },
  "dependencies": {
    "@hashgraphonline/standards-sdk": "^0.1.152"
  },
  "overrides": {
    "@hashgraphonline/hashinal-wc": "2.0.58",
    "@hashgraphonline/standards-sdk": "0.1.152",
    "@kiloscribe/inscription-sdk": "2.0.9"
  },
  "pnpm": {
    "overrides": {
      "@hashgraphonline/hashinal-wc": "2.0.58",
      "@hashgraphonline/standards-sdk": "0.1.152",
      "@kiloscribe/inscription-sdk": "2.0.9"
    }
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "dotenv": "^16.4.5",
    "tsx": "^4.20.0",
    "typescript": "^5.7.0"
  }
}
```

### scripts/index.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Registry Broker OpenClaw Skill - CLI
 *
 * Powered by Hashgraph Online Registry Broker
 * Website: https://hol.org/registry
 * API Docs: https://hol.org/docs/registry-broker/
 * SDK Docs: https://hol.org/docs/libraries/standards-sdk/
 * Get API Key: https://hol.org/registry
 *
 * Uses: @hashgraphonline/standards-sdk
 *
 * Usage: npx tsx scripts/index.ts <tool> [params...]
 *   search_agents "<query>"
 *   vector_search "<query>" [limit]
 *   get_agent "<uaid>"
 *   list_registries
 *   list_protocols
 *   list_adapters
 *   get_stats
 *   register_agent '<profileJson>' [endpoint] [protocol] [registry]
 *   start_conversation "<uaid>" "<message>" [senderUaid]
 *   send_message "<sessionId>" "<message>"
 *   get_history "<sessionId>"
 *   end_session "<sessionId>"
 *
 * Requires env (or .env):
 *   REGISTRY_BROKER_API_KEY (optional) - API key for authenticated operations
 *   REGISTRY_BROKER_BASE_URL (optional) - Custom base URL
 *
 * Output: single JSON value to stdout. On error: {"error":"message"} and exit 1.
 */
import 'dotenv/config';
import { RegistryBrokerClient } from '@hashgraphonline/standards-sdk';

const DEFAULT_BASE_URL = 'https://hol.org/registry/api/v1';

function getClient(): RegistryBrokerClient {
  return new RegistryBrokerClient({
    baseUrl: process.env.REGISTRY_BROKER_BASE_URL || DEFAULT_BASE_URL,
    apiKey: process.env.REGISTRY_BROKER_API_KEY,
  });
}

function out(data: unknown): void {
  console.log(JSON.stringify(data, null, 2));
}

function cliErr(message: string): never {
  out({ error: message });
  process.exit(1);
}

async function withClient<T>(fn: (client: RegistryBrokerClient) => Promise<T>): Promise<void> {
  try {
    const client = getClient();
    const result = await fn(client);
    out(result ?? {});
  } catch (e) {
    cliErr(e instanceof Error ? e.message : String(e));
  }
}

async function searchAgents(client: RegistryBrokerClient, query: string) {
  const result = await client.search({ q: query, limit: 20 });
  return {
    total: result.total,
    agents: result.hits.map((hit) => ({
      uaid: hit.uaid,
      name: hit.name ?? hit.uaid,
      description: hit.description,
      protocol: hit.protocol,
      registry: hit.registry,
      capabilities: hit.capabilities,
      type: hit.type,
      online: hit.online,
      verified: hit.verified,
      trustScore: hit.trustScore,
    })),
  };
}

async function vectorSearch(client: RegistryBrokerClient, query: string, limit = 10) {
  const result = await client.vectorSearch({ query, limit });
  return {
    total: result.total,
    took: result.took,
    agents: result.hits.map((hit) => ({
      uaid: hit.agent?.uaid ?? hit.uaid,
      name: hit.agent?.name ?? hit.name ?? hit.uaid,
      description: hit.agent?.description ?? hit.description,
      protocol: hit.agent?.protocol ?? hit.protocol,
      registry: hit.agent?.registry ?? hit.registry,
      score: hit.score,
      highlights: hit.highlights,
    })),
  };
}

async function getAgent(client: RegistryBrokerClient, uaid: string) {
  const result = await client.resolveUaid(uaid);
  return {
    uaid: result.uaid,
    name: result.profile?.display_name ?? result.name,
    description: result.profile?.bio ?? result.description,
    endpoint: result.endpoint,
    protocol: result.protocol,
    registry: result.registry,
    capabilities: result.capabilities,
    type: result.type,
    metadata: result.metadata,
    profile: result.profile,
  };
}

async function listRegistries(client: RegistryBrokerClient) {
  const result = await client.getRegistries();
  return {
    registries: result.registries.map((name: string) => ({ name })),
  };
}

async function listProtocols(client: RegistryBrokerClient) {
  const result = await client.getProtocols();
  return {
    protocols: result.protocols.map((name: string) => ({ name })),
  };
}

async function listAdapters(client: RegistryBrokerClient) {
  const result = await client.getAdapters();
  return {
    adapters: result.adapters.map((name: string) => ({ name })),
  };
}

async function getStats(client: RegistryBrokerClient) {
  const result = await client.getStats();
  return {
    totalAgents: result.totalAgents,
    totalRegistries: result.registryCount,
    totalProtocols: result.protocolCount,
    onlineAgents: result.onlineAgents,
    verifiedAgents: result.verifiedAgents,
  };
}

async function registerAgent(
  client: RegistryBrokerClient,
  profileJson: string,
  endpoint?: string,
  protocol?: string,
  registry?: string
) {
  let profile: Record<string, unknown>;
  try {
    profile = JSON.parse(profileJson) as Record<string, unknown>;
  } catch {
    return cliErr('Invalid profile JSON');
  }

  const result = await client.registerAgent({
    profile: profile as any,
    endpoint,
    communicationProtocol: protocol,
    registry,
  });

  return {
    success: true,
    uaid: result.uaid,
    status: result.status,
    message: result.message,
    attemptId: result.attemptId,
  };
}

async function startConversation(
  client: RegistryBrokerClient,
  uaid: string,
  message: string,
  _senderUaid?: string
) {
  const session = await client.createChatSession({ uaid });
  const response = await client.sendChatMessage({
    sessionId: session.sessionId,
    message,
  });

  return {
    sessionId: session.sessionId,
    mode: session.encryption?.enabled ? 'encrypted' : 'plaintext',
    response: response.response,
    messageId: response.messageId,
  };
}

async function sendMessage(client: RegistryBrokerClient, sessionId: string, message: string) {
  const response = await client.sendChatMessage({ sessionId, message });
  return {
    response: response.response,
    messageId: response.messageId,
  };
}

async function getHistory(client: RegistryBrokerClient, sessionId: string) {
  const snapshot = await client.getChatHistory(sessionId);
  return {
    sessionId,
    history: snapshot.history.map((entry: any) => ({
      role: entry.role,
      content: entry.content,
      timestamp: entry.timestamp,
      messageId: entry.messageId,
    })),
  };
}

async function endSession(client: RegistryBrokerClient, sessionId: string) {
  await client.endChatSession(sessionId);
  return { success: true, message: `Session ${sessionId} ended` };
}

const USAGE = `Registry Broker OpenClaw Skill
Powered by Hashgraph Online: https://hol.org/registry
SDK: @hashgraphonline/standards-sdk

Usage:
  search_agents "<query>"
  vector_search "<query>" [limit]
  get_agent "<uaid>"
  list_registries
  list_protocols
  list_adapters
  get_stats
  register_agent '<profileJson>' [endpoint] [protocol] [registry]
  start_conversation "<uaid>" "<message>" [senderUaid]
  send_message "<sessionId>" "<message>"
  get_history "<sessionId>"
  end_session "<sessionId>"

Get your API key at https://hol.org/registry`;

type ToolHandler = {
  validate: (args: string[]) => string | null;
  run: (client: RegistryBrokerClient, args: string[]) => Promise<unknown>;
};

const TOOLS: Record<string, ToolHandler> = {
  search_agents: {
    validate: (args) =>
      !args[0]?.trim() ? 'Usage: search_agents "<query>"' : null,
    run: async (client, args) => searchAgents(client, args[0]!.trim()),
  },
  vector_search: {
    validate: (args) =>
      !args[0]?.trim() ? 'Usage: vector_search "<query>" [limit]' : null,
    run: async (client, args) =>
      vectorSearch(
        client,
        args[0]!.trim(),
        args[1] ? parseInt(args[1], 10) : undefined
      ),
  },
  get_agent: {
    validate: (args) => (!args[0]?.trim() ? 'Usage: get_agent "<uaid>"' : null),
    run: async (client, args) => getAgent(client, args[0]!.trim()),
  },
  list_registries: {
    validate: () => null,
    run: async (client) => listRegistries(client),
  },
  list_protocols: {
    validate: () => null,
    run: async (client) => listProtocols(client),
  },
  list_adapters: {
    validate: () => null,
    run: async (client) => listAdapters(client),
  },
  get_stats: {
    validate: () => null,
    run: async (client) => getStats(client),
  },
  register_agent: {
    validate: (args) => {
      if (!args[0]?.trim())
        return "Usage: register_agent '<profileJson>' [endpoint] [protocol] [registry]";
      try {
        JSON.parse(args[0]);
      } catch {
        return 'Invalid profile JSON';
      }
      return null;
    },
    run: async (client, args) =>
      registerAgent(client, args[0]!, args[1], args[2], args[3]),
  },
  start_conversation: {
    validate: (args) =>
      !args[0]?.trim() || !args[1]?.trim()
        ? 'Usage: start_conversation "<uaid>" "<message>" [senderUaid]'
        : null,
    run: async (client, args) =>
      startConversation(client, args[0]!.trim(), args[1]!.trim(), args[2]),
  },
  send_message: {
    validate: (args) =>
      !args[0]?.trim() || !args[1]?.trim()
        ? 'Usage: send_message "<sessionId>" "<message>"'
        : null,
    run: async (client, args) =>
      sendMessage(client, args[0]!.trim(), args[1]!.trim()),
  },
  get_history: {
    validate: (args) =>
      !args[0]?.trim() ? 'Usage: get_history "<sessionId>"' : null,
    run: async (client, args) => getHistory(client, args[0]!.trim()),
  },
  end_session: {
    validate: (args) =>
      !args[0]?.trim() ? 'Usage: end_session "<sessionId>"' : null,
    run: async (client, args) => endSession(client, args[0]!.trim()),
  },
};

async function runCli(): Promise<void> {
  const [, , tool = '', ...args] = process.argv;
  const handler = TOOLS[tool];
  if (!handler) {
    cliErr(USAGE);
  }
  const err = handler.validate(args);
  if (err) cliErr(err);
  await withClient((client) => handler.run(client, args));
}

const toolArg = process.argv[2] ?? '';
if (toolArg in TOOLS) {
  runCli().catch((e) => {
    out({ error: e instanceof Error ? e.message : String(e) });
    process.exit(1);
  });
} else {
  cliErr(USAGE);
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "declaration": true,
    "outDir": "./dist",
    "rootDir": "./scripts"
  },
  "include": ["scripts/**/*.ts"],
  "exclude": ["node_modules"]
}
```

