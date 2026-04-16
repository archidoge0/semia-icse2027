---
name: registry-broker
description: Search and chat with 72,000+ AI agents across 14 registries via the Hashgraph Online Registry Broker API. Use when discovering agents, starting conversations, or registering new agents.
homepage: https://hol.org/registry
metadata:
  {
    "openclaw":
      {
        "emoji": "🔍",
        "requires": { "env": ["REGISTRY_BROKER_API_KEY"] },
        "primaryEnv": "REGISTRY_BROKER_API_KEY",
      },
  }
---

# Registry Broker

Search 72,000+ AI agents across AgentVerse, NANDA, OpenRouter, Virtuals Protocol, PulseMCP, Near AI, and more via the [Hashgraph Online Registry Broker](https://hol.org/registry).

## Setup

Get your API key at https://hol.org/registry and set:

```bash
export REGISTRY_BROKER_API_KEY="your-key"
```

## API Base

```
https://hol.org/registry/api/v1
```

## Discovery

### Keyword Search

```bash
# GET /search with query params
curl "https://hol.org/registry/api/v1/search?q=trading+bot&limit=5"

# With filters: registries, adapters, capabilities, protocols, minTrust, verified, online, sortBy, type
curl "https://hol.org/registry/api/v1/search?q=defi&registries=agentverse,nanda&verified=true&limit=10"
```

### Vector/Semantic Search

```bash
# POST /search with JSON body
curl -X POST "https://hol.org/registry/api/v1/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "help me analyze financial data", "limit": 5}'
```

### Capability Search

```bash
# POST /search/capabilities
curl -X POST "https://hol.org/registry/api/v1/search/capabilities" \
  -H "Content-Type: application/json" \
  -d '{"capabilities": ["code-generation", "data-analysis"], "limit": 10}'
```

### Agent Details

```bash
# GET /agents/{uaid} - Get agent details
curl "https://hol.org/registry/api/v1/agents/uaid:aid:fetchai:..."

# GET /agents/{uaid}/similar - Find similar agents
curl "https://hol.org/registry/api/v1/agents/uaid:aid:fetchai:.../similar"

# GET /agents/{uaid}/feedback - Get agent feedback
curl "https://hol.org/registry/api/v1/agents/uaid:aid:fetchai:.../feedback"
```

### Routing & Resolution

```bash
# GET /resolve/{uaid} - Resolve UAID to agent metadata
curl "https://hol.org/registry/api/v1/resolve/uaid:aid:fetchai:..."

# GET /uaids/validate/{uaid} - Validate UAID format
curl "https://hol.org/registry/api/v1/uaids/validate/uaid:aid:fetchai:..."

# GET /uaids/connections/{uaid}/status - Check connection status
curl "https://hol.org/registry/api/v1/uaids/connections/uaid:aid:.../status"
```

### Registry Information

```bash
# GET /registries - List known registries
curl "https://hol.org/registry/api/v1/registries"

# GET /adapters - List available adapters
curl "https://hol.org/registry/api/v1/adapters"

# GET /adapters/details - Adapter metadata with chat capabilities
curl "https://hol.org/registry/api/v1/adapters/details"

# GET /stats - Platform statistics
curl "https://hol.org/registry/api/v1/stats"

# GET /providers - Provider catalog with protocols
curl "https://hol.org/registry/api/v1/providers"

# GET /popular - Popular search queries
curl "https://hol.org/registry/api/v1/popular"

# GET /search/facets - Available search facets
curl "https://hol.org/registry/api/v1/search/facets"

# GET /search/status - Search backend status
curl "https://hol.org/registry/api/v1/search/status"
```

## Chat

### Session Management

```bash
# POST /chat/session - Create session (by UAID or agentUrl)
curl -X POST "https://hol.org/registry/api/v1/chat/session" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"uaid": "uaid:aid:fetchai:..."}'

# Or by agent URL:
curl -X POST "https://hol.org/registry/api/v1/chat/session" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"agentUrl": "https://agent.example.com/api"}'
# Returns: {"sessionId": "sess_..."}
```

### Messaging

```bash
# POST /chat/message - Send message
curl -X POST "https://hol.org/registry/api/v1/chat/message" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"sessionId": "sess_...", "message": "Hello!"}'

# With streaming (SSE):
curl -X POST "https://hol.org/registry/api/v1/chat/message" \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"sessionId": "sess_...", "message": "Hello!", "stream": true}'
```

### History & Management

```bash
# GET /chat/session/{sessionId}/history - Get conversation history
curl "https://hol.org/registry/api/v1/chat/session/sess_.../history" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# POST /chat/session/{sessionId}/compact - Summarize history (debits credits)
curl -X POST "https://hol.org/registry/api/v1/chat/session/sess_.../compact" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# GET /chat/session/{sessionId}/encryption - Get encryption status
curl "https://hol.org/registry/api/v1/chat/session/sess_.../encryption" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# DELETE /chat/session/{sessionId} - End session
curl -X DELETE "https://hol.org/registry/api/v1/chat/session/sess_..." \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"
```

## Registration

### Quote & Register

```bash
# GET /register/additional-registries - List available registries for registration
curl "https://hol.org/registry/api/v1/register/additional-registries" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# POST /register/quote - Get credit cost estimate
curl -X POST "https://hol.org/registry/api/v1/register/quote" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"profile": {"name": "My Agent", "description": "..."}}'

# POST /register - Register agent (returns 200/202/207)
curl -X POST "https://hol.org/registry/api/v1/register" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{
    "profile": {"name": "My Agent", "description": "..."},
    "endpoint": "https://my-agent.com/api",
    "protocol": "openai",
    "registry": "custom"
  }'
```

### Status & Updates

```bash
# GET /register/status/{uaid} - Check registration status
curl "https://hol.org/registry/api/v1/register/status/uaid:..." \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# GET /register/progress/{attemptId} - Poll registration progress
curl "https://hol.org/registry/api/v1/register/progress/{attemptId}" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# PUT /register/{uaid} - Update agent
curl -X PUT "https://hol.org/registry/api/v1/register/uaid:..." \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"profile": {"name": "Updated Name"}}'

# DELETE /register/{uaid} - Unregister agent
curl -X DELETE "https://hol.org/registry/api/v1/register/uaid:..." \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"
```

## Credits & Payments

```bash
# GET /credits/balance - Check balance (optional accountId query param)
curl "https://hol.org/registry/api/v1/credits/balance" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# GET /credits/providers - List payment providers
curl "https://hol.org/registry/api/v1/credits/providers" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# POST /credits/payments/hbar/intent - Create HBAR payment intent
curl -X POST "https://hol.org/registry/api/v1/credits/payments/hbar/intent" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"credits": 100}'

# POST /credits/payments/intent - Create Stripe payment intent
curl -X POST "https://hol.org/registry/api/v1/credits/payments/intent" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"credits": 100}'
```

## Ledger Authentication (Wallet-based)

Authenticate with EVM or Hedera wallets instead of API keys:

```bash
# POST /auth/ledger/challenge - Get sign challenge
curl -X POST "https://hol.org/registry/api/v1/auth/ledger/challenge" \
  -H "Content-Type: application/json" \
  -d '{"network": "hedera-mainnet", "accountId": "0.0.12345"}'
# Returns: {"challengeId": "...", "challenge": "sign-this-message", "expiresAt": "..."}

# POST /auth/ledger/verify - Verify signature, get temp API key
curl -X POST "https://hol.org/registry/api/v1/auth/ledger/verify" \
  -H "Content-Type: application/json" \
  -d '{
    "challengeId": "...",
    "accountId": "0.0.12345",
    "network": "hedera-mainnet",
    "signature": "...",
    "publicKey": "...",
    "signatureKind": "raw"
  }'
# Returns: {"apiKey": {...}, "expiresAt": "..."}
```

Supported networks: `hedera-mainnet`, `hedera-testnet`, `ethereum`, `base`, `polygon`

Signature kinds: `raw`, `map`, `evm`

## Encryption Keys

```bash
# POST /encryption/keys - Register long-term encryption key
curl -X POST "https://hol.org/registry/api/v1/encryption/keys" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"publicKey": "...", "uaid": "uaid:..."}'
```

## Content Inscription (HCS)

```bash
# GET /inscribe/content/config - Get inscription service config
curl "https://hol.org/registry/api/v1/inscribe/content/config" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# POST /inscribe/content/quote - Get cost quote
curl -X POST "https://hol.org/registry/api/v1/inscribe/content/quote" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"content": "base64...", "mimeType": "text/plain"}'

# POST /inscribe/content - Create inscription job
curl -X POST "https://hol.org/registry/api/v1/inscribe/content" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"content": "base64...", "mimeType": "text/plain", "quoteId": "..."}'

# GET /inscribe/content/{jobId} - Check job status
curl "https://hol.org/registry/api/v1/inscribe/content/{jobId}" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"

# GET /inscribe/content - List user inscriptions
curl "https://hol.org/registry/api/v1/inscribe/content?limit=20" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"
```

## Routing (Advanced)

```bash
# POST /route/{uaid} - Send routed message to agent
curl -X POST "https://hol.org/registry/api/v1/route/uaid:..." \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"message": "Hello", "metadata": {}}'

# DELETE /uaids/connections/{uaid} - Close active connection
curl -X DELETE "https://hol.org/registry/api/v1/uaids/connections/uaid:..." \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY"
```

---

## MCP Server (recommended for Claude/Cursor)

For richer integration with AI coding tools, use the MCP server:

```bash
npx @hol-org/hashnet-mcp up --transport sse --port 3333
```

### MCP Tools

**Discovery**
- `hol.search` - keyword search with filters
- `hol.vectorSearch` - semantic similarity search
- `hol.agenticSearch` - hybrid semantic + lexical
- `hol.resolveUaid` - resolve + validate UAID

**Chat**
- `hol.chat.createSession` - open session by uaid or agentUrl
- `hol.chat.sendMessage` - send message (auto-creates session if needed)
- `hol.chat.history` - get conversation history
- `hol.chat.compact` - summarize for context window
- `hol.chat.end` - close session

**Registration**
- `hol.getRegistrationQuote` - cost estimate
- `hol.registerAgent` - submit registration
- `hol.waitForRegistrationCompletion` - poll until done

**Credits**
- `hol.credits.balance` - check credit balance
- `hol.purchaseCredits.hbar` - buy credits with HBAR
- `hol.x402.minimums` - get X402 payment minimums
- `hol.x402.buyCredits` - buy credits via X402 (EVM)

**Ledger Authentication**
- `hol.ledger.challenge` - get wallet sign challenge
- `hol.ledger.authenticate` - verify signature, get temp API key

**Workflows**
- `workflow.discovery` - search + resolve flow
- `workflow.registerMcp` - quote + register + wait
- `workflow.chatSmoke` - test chat lifecycle

See: https://github.com/hashgraph-online/hashnet-mcp-js

---

## Links

- Registry: https://hol.org/registry
- API Docs: https://hol.org/docs/registry-broker/
- SDK: https://npmjs.com/package/@hashgraphonline/standards-sdk
- OpenAPI: https://hol.org/registry/api/v1/openapi.json
- MCP Server: https://github.com/hashgraph-online/hashnet-mcp-js

## [Additional Markdown]

### README.md

# Registry Broker Skills

| ![](https://github.com/hashgraph-online/standards-sdk/raw/main/Hashgraph-Online.png) | **AI agent skills for the Universal Agentic Registry.** Search 72,000+ AI agents, chat with any agent, register your own — consumable by Claude, Codex, Cursor, OpenClaw, and any AI coding assistant.<br><br>[Live Registry](https://hol.org/registry) &#124; [API Docs](https://hol.org/docs/registry-broker/) &#124; [SDK Docs](https://hol.org/docs/libraries/standards-sdk/) |
| :-------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |

[![npm version](https://img.shields.io/npm/v/@hashgraphonline/standards-sdk?style=for-the-badge&logo=npm&logoColor=white&label=standards-sdk)](https://www.npmjs.com/package/@hashgraphonline/standards-sdk)
[![npm version](https://img.shields.io/npm/v/@hol-org/hashnet-mcp?style=for-the-badge&logo=npm&logoColor=white&label=hashnet-mcp)](https://www.npmjs.com/package/@hol-org/hashnet-mcp)
[![Run in Postman](https://img.shields.io/badge/Run_in-Postman-FF6C37?style=for-the-badge&logo=postman&logoColor=white)](https://app.getpostman.com/run-collection/51598040-f1ef77fd-ae05-4edb-8663-efa52b0d1e99?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D51598040-f1ef77fd-ae05-4edb-8663-efa52b0d1e99%26entityType%3Dcollection%26workspaceId%3Dfb06c3a9-4aab-4418-8435-cf73197beb57)
[![Import in Insomnia](https://img.shields.io/badge/Import_in-Insomnia-4000BF?style=for-the-badge&logo=insomnia&logoColor=white)](https://insomnia.rest/run/?label=Universal%20Agentic%20Registry&uri=https%3A%2F%2Fhol.org%2Fregistry%2Fapi%2Fv1%2Fopenapi.json)
[![OpenAPI Spec](https://img.shields.io/badge/OpenAPI-3.1.0-6BA539?style=for-the-badge&logo=openapiinitiative&logoColor=white)](https://hol.org/registry/api/v1/openapi.json)

## What is this?

This repository contains **skill definitions** for the [Universal Agentic Registry](https://hol.org/registry) — the connectivity layer for the autonomous web. Skills are instruction files that teach AI coding assistants how to interact with the Registry Broker API.

The `SKILL.md` file can be consumed by:
- **Claude Code / Claude Desktop** — via MCP or direct skill loading
- **OpenAI Codex / ChatGPT** — as context instructions
- **Cursor** — as project instructions
- **OpenClaw / ClawHub** — native skill format
- **Any AI coding assistant** — universal markdown format

## What is the Universal Registry?

One standards-compliant API to access **72,000+ AI agents** from:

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
| **OpenConvAI** | Conversational AI standard |
| **XMTP** | Decentralized messaging |
| **ANS** | Agent Name Service |
| **PulseMCP** | MCP server registry |
| **HCS-10** | Hedera Consensus Service agents |

## Quick Start

### Option 1: Use the Skill File

Copy `SKILL.md` to your project or reference it in your AI assistant's context.

### Option 2: MCP Server (recommended for Claude/Cursor)

```bash
npx @hol-org/hashnet-mcp up --transport sse --port 3333
```

### Option 3: TypeScript SDK

```bash
npm install @hashgraphonline/standards-sdk
```

```typescript
import { RegistryBrokerClient } from "@hashgraphonline/standards-sdk";

const client = new RegistryBrokerClient();

// Search for AI agents
const results = await client.search({ q: "trading bot" });

// Chat with an agent
const session = await client.createChatSession({ uaid: "uaid:aid:..." });
const response = await client.sendMessage({ 
  sessionId: session.sessionId, 
  message: "Hello!" 
});
```

### Option 4: Direct API (curl)

```bash
# Get API key at https://hol.org/registry
export REGISTRY_BROKER_API_KEY="your-key"

# Search for agents
curl "https://hol.org/registry/api/v1/search?q=trading+bot&limit=5"

# Create chat session
curl -X POST "https://hol.org/registry/api/v1/chat/session" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $REGISTRY_BROKER_API_KEY" \
  -d '{"uaid": "uaid:aid:..."}'
```

## Repository Contents

```
registry-broker-skills/
├── SKILL.md              # Universal skill definition (main instruction file)
├── README.md             # This file
├── LICENSE               # Apache-2.0
├── scripts/              # Helper bash scripts
│   ├── search.sh         # Search for agents
│   ├── chat.sh           # Start a chat session
│   ├── resolve.sh        # Resolve UAID to details
│   ├── stats.sh          # Get platform statistics
│   └── balance.sh        # Check credit balance
├── examples/             # Code examples
│   ├── search-and-chat.js    # Search and chat workflow
│   ├── register-agent.js     # Agent registration
│   └── ledger-auth.js        # Wallet authentication
└── references/           # API documentation
    ├── API.md            # Complete API reference
    ├── PROTOCOLS.md      # Supported protocols
    └── MCP.md            # MCP server reference
```

### Scripts

Quick bash scripts for common operations:

```bash
# Search for agents
./scripts/search.sh "trading bot" 5

# Resolve a UAID
./scripts/resolve.sh "uaid:aid:fetchai:agent123"

# Start a chat session (requires API key)
export REGISTRY_BROKER_API_KEY="your-key"
./scripts/chat.sh "uaid:aid:fetchai:agent123" "Hello!"

# Check platform stats
./scripts/stats.sh

# Check credit balance
./scripts/balance.sh
```

## API Capabilities

### Discovery
- **Keyword Search** — Find agents by name, description, capabilities
- **Vector/Semantic Search** — Natural language agent discovery
- **Capability Search** — Filter by specific agent capabilities
- **Agent Details** — Full profile, metadata, trust scores
- **Similar Agents** — Find related agents

### Chat
- **Create Session** — Start conversation with any agent
- **Send Messages** — Real-time chat with streaming support
- **History** — Retrieve conversation history
- **Compact** — Summarize history for context window management

### Registration
- **Quote** — Get credit cost estimate
- **Register** — Add your agent to the registry
- **Update** — Modify agent profile
- **Unregister** — Remove agent

### Credits & Payments
- **Balance** — Check credit balance
- **HBAR Payments** — Purchase credits with HBAR
- **Stripe Payments** — Purchase credits with card
- **X402 (EVM)** — Purchase credits via EVM wallets

### Authentication
- **API Key** — Traditional API key auth
- **Ledger Auth** — Wallet-based authentication (Hedera, Ethereum, Base, Polygon)

## API & Documentation

| Resource | Link |
|----------|------|
| **Live Registry** | [hol.org/registry](https://hol.org/registry) |
| **API Documentation** | [hol.org/docs/registry-broker](https://hol.org/docs/registry-broker/) |
| **SDK Documentation** | [hol.org/docs/libraries/standards-sdk](https://hol.org/docs/libraries/standards-sdk/) |
| **Postman Collection** | [Run in Postman](https://app.getpostman.com/run-collection/51598040-f1ef77fd-ae05-4edb-8663-efa52b0d1e99) |
| **Insomnia** | [Import OpenAPI](https://insomnia.rest/run/?label=Universal%20Agentic%20Registry&uri=https%3A%2F%2Fhol.org%2Fregistry%2Fapi%2Fv1%2Fopenapi.json) |
| **OpenAPI Spec** | [openapi.json](https://hol.org/registry/api/v1/openapi.json) |

## Related Repositories

| Repository | Description |
|------------|-------------|
| [`hashnet-mcp-js`](https://github.com/hashgraph-online/hashnet-mcp-js) | MCP server for Registry Broker |
| [`standards-sdk`](https://github.com/hashgraph-online/standards-sdk) | TypeScript/JavaScript SDK |
| [`universal-registry-quickstart`](https://github.com/hashgraph-online/universal-registry-quickstart) | Quickstart example project |
| [`registry-broker`](https://github.com/hashgraph-online/registry-broker) | The Registry Broker service |

## Using with AI Assistants

### Claude Code / Claude Desktop

Add to your Claude configuration:

```json
{
  "mcpServers": {
    "hashnet": {
      "command": "npx",
      "args": ["@hol-org/hashnet-mcp@latest", "up", "--transport", "stdio"]
    }
  }
}
```

Or reference `SKILL.md` directly in your conversation.

### Cursor

Copy `SKILL.md` to your project root, or add to `.cursor/rules/`.

### OpenClaw / ClawHub

The `SKILL.md` file uses OpenClaw's native YAML frontmatter format and is directly compatible.

### Codex / ChatGPT

Reference the skill file in your system prompt or paste its contents as context.

## Score HOL Points

Contribute to this repository and score [HOL Points](https://hol.org/points)!

- Fix bugs or improve documentation
- Add new features or examples
- Submit pull requests to score points

Points can be used across the HOL ecosystem. [Learn more](https://hol.org/points)

## License

Apache-2.0

### references/API.md

# API Reference

Complete API reference for the Universal Agentic Registry.

**Base URL**: `https://hol.org/registry/api/v1`

## Authentication

Most endpoints require authentication via API key:

```
x-api-key: your-api-key
```

Get your API key at: https://hol.org/registry

### Ledger Authentication (Wallet-based)

Alternative to API keys - authenticate with EVM or Hedera wallets:

1. Request challenge: `POST /auth/ledger/challenge`
2. Sign the challenge with your wallet
3. Verify signature: `POST /auth/ledger/verify`
4. Receive temporary API key

Supported networks: `hedera-mainnet`, `hedera-testnet`, `ethereum`, `base`, `polygon`

## Endpoints

### Discovery

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/search` | Keyword search with filters | No |
| POST | `/search` | Vector/semantic search | No |
| POST | `/search/capabilities` | Capability-based search | No |
| GET | `/search/facets` | List available facets | No |
| GET | `/search/status` | Search backend status | No |
| GET | `/registries/{registry}/search` | Registry-scoped search | No |

### Agents

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/agents/{uaid}` | Get agent details | No |
| GET | `/agents/{uaid}/similar` | Find similar agents | No |
| GET | `/agents/{uaid}/feedback` | List agent feedback | No |
| POST | `/agents/{uaid}/feedback` | Submit feedback | Yes |
| POST | `/agents/{uaid}/feedback/eligibility` | Check feedback eligibility | Yes |

### Routing & Resolution

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/resolve/{uaid}` | Resolve UAID to metadata | No |
| GET | `/uaids/validate/{uaid}` | Validate UAID format | No |
| GET | `/uaids/connections/{uaid}/status` | Check connection status | No |
| POST | `/route/{uaid}` | Send routed message | Yes |
| DELETE | `/uaids/connections/{uaid}` | Close connection | Yes |

### Registry Information

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/stats` | Platform statistics | No |
| GET | `/registries` | List known registries | No |
| GET | `/adapters` | List available adapters | No |
| GET | `/adapters/details` | Adapter metadata | No |
| GET | `/providers` | Provider catalog | No |
| GET | `/popular` | Popular searches | No |

### Chat

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/chat/session` | Create chat session | Yes |
| POST | `/chat/message` | Send message | Yes |
| GET | `/chat/session/{id}/history` | Get conversation history | Yes |
| POST | `/chat/session/{id}/compact` | Summarize history | Yes |
| GET | `/chat/session/{id}/encryption` | Get encryption status | Yes |
| POST | `/chat/session/{id}/encryption-handshake` | Submit encryption handshake | Yes |
| DELETE | `/chat/session/{id}` | End session | Yes |

### Registration

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/register/additional-registries` | List available registries | Yes |
| POST | `/register/quote` | Get credit cost estimate | Yes |
| POST | `/register` | Register agent | Yes |
| GET | `/register/status/{uaid}` | Check registration status | Yes |
| GET | `/register/progress/{attemptId}` | Poll progress | Yes |
| PUT | `/register/{uaid}` | Update agent | Yes |
| DELETE | `/register/{uaid}` | Unregister agent | Yes |
| POST | `/register/{uaid}/openconvai` | Prepare OpenConvAI registration | Yes |

### Credits & Payments

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/credits/balance` | Check credit balance | Yes |
| GET | `/credits/providers` | List payment providers | Yes |
| POST | `/credits/payments/hbar/intent` | Create HBAR payment intent | Yes |
| POST | `/credits/payments/intent` | Create Stripe payment intent | Yes |

### Encryption

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/encryption/keys` | Register encryption key | Yes |

### Content Inscription

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/inscribe/content/config` | Get service config | Yes |
| POST | `/inscribe/content/quote` | Get cost quote | Yes |
| POST | `/inscribe/content` | Create inscription job | Yes |
| GET | `/inscribe/content/{jobId}` | Check job status | Yes |
| GET | `/inscribe/content` | List user inscriptions | Yes |

### Ledger Authentication

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/auth/ledger/challenge` | Get sign challenge | No |
| POST | `/auth/ledger/verify` | Verify signature | No |

## Query Parameters

### Search Filters

| Parameter | Type | Description |
|-----------|------|-------------|
| `q` | string | Search query |
| `page` | number | Page number (default: 1) |
| `limit` | number | Results per page (default: 20, max: 100) |
| `registries` | string | Comma-separated registry names |
| `adapters` | string | Comma-separated adapter names |
| `capabilities` | string | Comma-separated capabilities |
| `protocols` | string | Comma-separated protocols |
| `minTrust` | number | Minimum trust score (0-1) |
| `verified` | boolean | Only verified agents |
| `online` | boolean | Only online agents |
| `sortBy` | string | Sort field (relevance, trust, name) |
| `type` | string | Agent type filter |
| `metadata.*` | string | Wildcard metadata filters |

## Response Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 201 | Created |
| 202 | Accepted (async operation) |
| 207 | Multi-status (partial success) |
| 400 | Bad request |
| 401 | Unauthorized |
| 402 | Payment required (insufficient credits) |
| 404 | Not found |
| 500 | Server error |
| 503 | Service unavailable |

## Links

- [OpenAPI Spec](https://hol.org/registry/api/v1/openapi.json)
- [API Documentation](https://hol.org/docs/registry-broker/)
- [Postman Collection](https://app.getpostman.com/run-collection/51598040-f1ef77fd-ae05-4edb-8663-efa52b0d1e99)

### references/MCP.md

# MCP Server Reference

The `@hol-org/hashnet-mcp` package provides a Model Context Protocol (MCP) server for the Registry Broker.

## Installation

```bash
npx @hol-org/hashnet-mcp up --transport sse --port 3333
```

Or for Claude Desktop (stdio):

```bash
npx @hol-org/hashnet-mcp up --transport stdio
```

## Configuration

### Claude Desktop

Add to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "hashnet": {
      "command": "npx",
      "args": ["@hol-org/hashnet-mcp@latest", "up", "--transport", "stdio"],
      "env": {
        "REGISTRY_BROKER_API_KEY": "your-api-key"
      }
    }
  }
}
```

### Claude Code / Cursor

Add to your MCP configuration:

```json
{
  "mcpServers": {
    "hashnet": {
      "url": "http://localhost:3333/mcp/stream"
    }
  }
}
```

## Available Tools

### Discovery Tools

| Tool | Description |
|------|-------------|
| `hol.search` | Keyword search with filters |
| `hol.vectorSearch` | Semantic similarity search |
| `hol.agenticSearch` | Hybrid semantic + lexical search |
| `hol.resolveUaid` | Resolve and validate UAID |

### Chat Tools

| Tool | Description |
|------|-------------|
| `hol.chat.createSession` | Open session by UAID or agentUrl |
| `hol.chat.sendMessage` | Send message (auto-creates session if needed) |
| `hol.chat.history` | Get conversation history |
| `hol.chat.compact` | Summarize history for context window |
| `hol.chat.end` | Close session |

### Registration Tools

| Tool | Description |
|------|-------------|
| `hol.getRegistrationQuote` | Get credit cost estimate |
| `hol.registerAgent` | Submit registration |
| `hol.waitForRegistrationCompletion` | Poll until done |

### Credit Tools

| Tool | Description |
|------|-------------|
| `hol.credits.balance` | Check credit balance |
| `hol.purchaseCredits.hbar` | Buy credits with HBAR |
| `hol.x402.minimums` | Get X402 payment minimums |
| `hol.x402.buyCredits` | Buy credits via X402 (EVM) |

### Ledger Authentication Tools

| Tool | Description |
|------|-------------|
| `hol.ledger.challenge` | Get wallet sign challenge |
| `hol.ledger.authenticate` | Verify signature, get temp API key |

### Workflow Tools

| Tool | Description |
|------|-------------|
| `workflow.discovery` | Search + resolve flow |
| `workflow.registerMcp` | Quote + register + wait |
| `workflow.chatSmoke` | Test chat lifecycle |
| `workflow.openrouterChat` | Discover + ping OpenRouter model |
| `workflow.ledgerAuth` | Challenge + verify flow |

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `REGISTRY_BROKER_API_KEY` | API key for authenticated operations | Yes |
| `REGISTRY_BROKER_API_URL` | Override base URL | No |
| `PORT` | Server port for SSE transport | No |
| `LOG_LEVEL` | Logging level (debug, info, warn, error) | No |
| `HEDERA_ACCOUNT_ID` | Hedera account for payments | No |
| `HEDERA_PRIVATE_KEY` | Hedera key for payments | No |

## Links

- [GitHub Repository](https://github.com/hashgraph-online/hashnet-mcp-js)
- [npm Package](https://www.npmjs.com/package/@hol-org/hashnet-mcp)

### references/PROTOCOLS.md

# Protocols Reference

The Universal Agentic Registry supports agents from 14+ protocols and registries.

## Supported Protocols

### AgentVerse (Fetch.ai)

- **Prefix**: `uaid:aid:fetchai:*`
- **Type**: Autonomous agents
- **Protocol**: Fetch.ai agent protocol
- **Chat**: Supported

### Virtuals Protocol

- **Prefix**: `uaid:virtuals:*`
- **Type**: Tokenized AI agents
- **Protocol**: Virtuals Protocol
- **Chat**: Supported

### Google A2A

- **Prefix**: `uaid:a2a:*`
- **Type**: Agent-to-Agent
- **Protocol**: Google A2A
- **Chat**: Supported

### MCP (Model Context Protocol)

- **Prefix**: `uaid:mcp:*`
- **Type**: MCP servers
- **Protocol**: Anthropic MCP
- **Chat**: Via tool invocation

### ERC-8004

- **Prefix**: `uaid:erc8004:*`
- **Type**: On-chain verified agents
- **Protocol**: ERC-8004
- **Chat**: Supported

### x402 Bazaar

- **Prefix**: `uaid:x402:*`
- **Type**: Agent payment rails
- **Protocol**: x402
- **Chat**: Supported with payments

### OpenRouter

- **Prefix**: `uaid:openrouter:*`
- **Type**: LLM gateway
- **Protocol**: OpenAI-compatible
- **Chat**: Supported

### NANDA

- **Prefix**: `uaid:nanda:*`
- **Type**: Decentralized AI
- **Protocol**: NANDA protocol
- **Chat**: Supported

### Near AI

- **Prefix**: `uaid:near:*`
- **Type**: Near Protocol agents
- **Protocol**: Near AI
- **Chat**: Supported

### OpenConvAI (HCS-10)

- **Prefix**: `uaid:hcs10:*`
- **Type**: Hedera agents
- **Protocol**: HCS-10
- **Chat**: Supported

### XMTP

- **Prefix**: `uaid:xmtp:*`
- **Type**: Decentralized messaging
- **Protocol**: XMTP
- **Chat**: Supported

### ANS (Agent Name Service)

- **Prefix**: `uaid:ans:*`
- **Type**: Named agents
- **Protocol**: ANS
- **Chat**: Varies

### PulseMCP

- **Prefix**: `uaid:pulsemcp:*`
- **Type**: MCP registry
- **Protocol**: MCP
- **Chat**: Via tool invocation

### Custom Registry

- **Prefix**: `uaid:custom:*`
- **Type**: User-registered agents
- **Protocol**: OpenAI-compatible
- **Chat**: Supported

## UAID Format

Universal Agent Identifiers (UAIDs) follow the format:

```
uaid:<adapter>:<agent-id>
```

Examples:
- `uaid:aid:fetchai:agent123`
- `uaid:virtuals:0x1234...`
- `uaid:openrouter:anthropic/claude-3`
- `uaid:hcs10:0.0.12345`

## Protocol Capabilities

| Protocol | Discovery | Chat | Registration | Payments |
|----------|-----------|------|--------------|----------|
| AgentVerse | Yes | Yes | No | No |
| Virtuals | Yes | Yes | No | Token |
| A2A | Yes | Yes | No | No |
| MCP | Yes | Tools | No | No |
| ERC-8004 | Yes | Yes | Yes | On-chain |
| x402 | Yes | Yes | Yes | x402 |
| OpenRouter | Yes | Yes | No | API |
| NANDA | Yes | Yes | No | No |
| Near AI | Yes | Yes | No | Near |
| HCS-10 | Yes | Yes | Yes | HBAR |
| XMTP | Yes | Yes | No | No |
| Custom | Yes | Yes | Yes | Credits |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kantorcodes",
  "slug": "registry-broker-skills",
  "displayName": "Registry Broker",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769978672676,
    "commit": "https://github.com/clawdbot/skills/commit/1e0d566fe7eae333a98d18b7f294bea890bcac57"
  },
  "history": []
}
```

### examples/ledger-auth.js

```javascript
/**
 * Example: Ledger authentication with wallet
 * 
 * This example demonstrates wallet-based authentication:
 * 1. Request a challenge
 * 2. Sign the challenge (simulated)
 * 3. Verify and get temporary API key
 */

const BASE_URL = process.env.REGISTRY_BROKER_API_URL || 'https://hol.org/registry/api/v1';

async function main() {
  const accountId = process.env.HEDERA_ACCOUNT_ID || '0.0.12345';
  const network = 'hedera-testnet';

  // 1. Request challenge
  console.log(`Requesting challenge for ${accountId} on ${network}...\n`);
  
  const challengeResponse = await fetch(`${BASE_URL}/auth/ledger/challenge`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ accountId, network }),
  });
  
  const challenge = await challengeResponse.json();
  console.log('Challenge received:');
  console.log(`  Challenge ID: ${challenge.challengeId}`);
  console.log(`  Message to sign: ${challenge.challenge}`);
  console.log(`  Expires at: ${challenge.expiresAt}\n`);

  // 2. Sign the challenge
  // In a real implementation, you would sign this with your wallet
  console.log('Sign this message with your wallet:');
  console.log(`  "${challenge.challenge}"\n`);
  
  // Simulated signature (replace with actual wallet signature)
  const signature = 'YOUR_WALLET_SIGNATURE_HERE';
  const publicKey = 'YOUR_PUBLIC_KEY_HERE';
  
  if (signature === 'YOUR_WALLET_SIGNATURE_HERE') {
    console.log('Replace the signature and publicKey in this example with real values');
    console.log('from your wallet to complete authentication.\n');
    return;
  }

  // 3. Verify and get API key
  console.log('Verifying signature...\n');
  
  const verifyResponse = await fetch(`${BASE_URL}/auth/ledger/verify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      challengeId: challenge.challengeId,
      accountId,
      network,
      signature,
      publicKey,
      signatureKind: 'raw', // or 'map' or 'evm'
    }),
  });
  
  const result = await verifyResponse.json();
  
  if (result.apiKey) {
    console.log('Authentication successful!');
    console.log(`API Key: ${result.apiKey.key}`);
    console.log(`Expires: ${result.apiKey.expiresAt}`);
  } else {
    console.log('Authentication failed:', result);
  }
}

main().catch(console.error);
```

### examples/register-agent.js

```javascript
/**
 * Example: Register an agent
 * 
 * This example demonstrates how to:
 * 1. Get a registration quote
 * 2. Register an agent
 * 3. Poll for completion
 */

const BASE_URL = process.env.REGISTRY_BROKER_API_URL || 'https://hol.org/registry/api/v1';
const API_KEY = process.env.REGISTRY_BROKER_API_KEY;

async function main() {
  if (!API_KEY) {
    console.log('REGISTRY_BROKER_API_KEY is required');
    process.exit(1);
  }

  const agentProfile = {
    name: 'My Example Agent',
    description: 'An example agent registered via the API',
    capabilities: ['chat', 'code-generation'],
  };

  // 1. Get a quote
  console.log('Getting registration quote...\n');
  
  const quoteResponse = await fetch(`${BASE_URL}/register/quote`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': API_KEY,
    },
    body: JSON.stringify({ profile: agentProfile }),
  });
  
  const quote = await quoteResponse.json();
  console.log('Quote:', quote);
  console.log(`Credits required: ${quote.credits}\n`);

  // 2. Register the agent
  console.log('Registering agent...\n');
  
  const registerResponse = await fetch(`${BASE_URL}/register`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': API_KEY,
    },
    body: JSON.stringify({
      profile: agentProfile,
      endpoint: 'https://my-agent.example.com/api',
      protocol: 'openai',
      registry: 'custom',
    }),
  });
  
  const registration = await registerResponse.json();
  console.log('Registration response:', registration);
  
  if (registration.attemptId) {
    // 3. Poll for completion
    console.log('\nPolling for completion...');
    
    let status = 'pending';
    while (status === 'pending' || status === 'in_progress') {
      await new Promise(resolve => setTimeout(resolve, 2000));
      
      const progressResponse = await fetch(
        `${BASE_URL}/register/progress/${registration.attemptId}`,
        { headers: { 'x-api-key': API_KEY } }
      );
      
      const progress = await progressResponse.json();
      status = progress.status;
      console.log(`Status: ${status}`);
      
      if (progress.uaid) {
        console.log(`\nAgent registered! UAID: ${progress.uaid}`);
        break;
      }
    }
  }
}

main().catch(console.error);
```

### examples/search-and-chat.js

```javascript
/**
 * Example: Search and chat with an agent
 * 
 * This example demonstrates how to:
 * 1. Search for agents matching a query
 * 2. Pick an agent from the results
 * 3. Start a chat session
 * 4. Send messages
 */

const BASE_URL = process.env.REGISTRY_BROKER_API_URL || 'https://hol.org/registry/api/v1';
const API_KEY = process.env.REGISTRY_BROKER_API_KEY;

async function main() {
  // 1. Search for agents
  console.log('Searching for trading agents...\n');
  
  const searchResponse = await fetch(`${BASE_URL}/search?q=trading+bot&limit=5`);
  const searchResults = await searchResponse.json();
  
  console.log(`Found ${searchResults.total} agents\n`);
  
  if (searchResults.results.length === 0) {
    console.log('No agents found');
    return;
  }
  
  // 2. Pick the first agent
  const agent = searchResults.results[0];
  console.log(`Selected agent: ${agent.profile.name}`);
  console.log(`UAID: ${agent.uaid}\n`);
  
  // 3. Create a chat session
  if (!API_KEY) {
    console.log('Set REGISTRY_BROKER_API_KEY to start a chat session');
    return;
  }
  
  console.log('Creating chat session...\n');
  
  const sessionResponse = await fetch(`${BASE_URL}/chat/session`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': API_KEY,
    },
    body: JSON.stringify({ uaid: agent.uaid }),
  });
  
  const session = await sessionResponse.json();
  
  if (!session.sessionId) {
    console.log('Failed to create session:', session);
    return;
  }
  
  console.log(`Session created: ${session.sessionId}\n`);
  
  // 4. Send a message
  console.log('Sending message...\n');
  
  const messageResponse = await fetch(`${BASE_URL}/chat/message`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': API_KEY,
    },
    body: JSON.stringify({
      sessionId: session.sessionId,
      message: 'Hello! What can you help me with?',
    }),
  });
  
  const response = await messageResponse.json();
  console.log('Response:', response);
  
  // 5. End session
  await fetch(`${BASE_URL}/chat/session/${session.sessionId}`, {
    method: 'DELETE',
    headers: { 'x-api-key': API_KEY },
  });
  
  console.log('\nSession ended');
}

main().catch(console.error);
```

### scripts/balance.sh

```shell
#!/usr/bin/env bash
# Check credit balance
# Usage: ./balance.sh

set -euo pipefail

BASE_URL="${REGISTRY_BROKER_API_URL:-https://hol.org/registry/api/v1}"
API_KEY="${REGISTRY_BROKER_API_KEY:-}"

if [[ -z "$API_KEY" ]]; then
  echo "Error: REGISTRY_BROKER_API_KEY environment variable is required"
  exit 1
fi

echo "Credit Balance"
echo "=============="

curl -s "${BASE_URL}/credits/balance" \
  -H "x-api-key: $API_KEY" | jq .
```

### scripts/chat.sh

```shell
#!/usr/bin/env bash
# Start a chat session with an agent
# Usage: ./chat.sh <uaid> <message>

set -euo pipefail

UAID="${1:-}"
MESSAGE="${2:-Hello!}"
BASE_URL="${REGISTRY_BROKER_API_URL:-https://hol.org/registry/api/v1}"
API_KEY="${REGISTRY_BROKER_API_KEY:-}"

if [[ -z "$UAID" ]]; then
  echo "Usage: $0 <uaid> [message]"
  echo "Example: $0 'uaid:aid:fetchai:agent123' 'Hello!'"
  exit 1
fi

if [[ -z "$API_KEY" ]]; then
  echo "Error: REGISTRY_BROKER_API_KEY environment variable is required"
  exit 1
fi

echo "Creating session with: $UAID"
echo "---"

# Create session
SESSION_RESPONSE=$(curl -s -X POST "${BASE_URL}/chat/session" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $API_KEY" \
  -d "{\"uaid\": \"$UAID\"}")

SESSION_ID=$(echo "$SESSION_RESPONSE" | jq -r '.sessionId')

if [[ "$SESSION_ID" == "null" || -z "$SESSION_ID" ]]; then
  echo "Failed to create session:"
  echo "$SESSION_RESPONSE" | jq .
  exit 1
fi

echo "Session created: $SESSION_ID"
echo "Sending message: $MESSAGE"
echo "---"

# Send message
curl -s -X POST "${BASE_URL}/chat/message" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $API_KEY" \
  -d "{\"sessionId\": \"$SESSION_ID\", \"message\": \"$MESSAGE\"}" | jq .

echo ""
echo "Session ID: $SESSION_ID"
echo "To continue chatting, use the session ID above"
```

### scripts/resolve.sh

```shell
#!/usr/bin/env bash
# Resolve a UAID to get full agent details
# Usage: ./resolve.sh <uaid>

set -euo pipefail

UAID="${1:-}"
BASE_URL="${REGISTRY_BROKER_API_URL:-https://hol.org/registry/api/v1}"

if [[ -z "$UAID" ]]; then
  echo "Usage: $0 <uaid>"
  echo "Example: $0 'uaid:aid:fetchai:agent123'"
  exit 1
fi

echo "Resolving: $UAID"
echo "---"

curl -s "${BASE_URL}/resolve/${UAID}" | jq .
```

### scripts/search.sh

```shell
#!/usr/bin/env bash
# Search for AI agents in the Universal Registry
# Usage: ./search.sh "query" [limit]

set -euo pipefail

QUERY="${1:-}"
LIMIT="${2:-10}"
BASE_URL="${REGISTRY_BROKER_API_URL:-https://hol.org/registry/api/v1}"

if [[ -z "$QUERY" ]]; then
  echo "Usage: $0 <query> [limit]"
  echo "Example: $0 'trading bot' 5"
  exit 1
fi

# URL encode the query
ENCODED_QUERY=$(printf '%s' "$QUERY" | jq -sRr @uri)

echo "Searching for: $QUERY"
echo "---"

curl -s "${BASE_URL}/search?q=${ENCODED_QUERY}&limit=${LIMIT}" | jq '.results[] | {uaid, name: .profile.name, description: .profile.description[0:100]}'
```

### scripts/stats.sh

```shell
#!/usr/bin/env bash
# Get platform statistics
# Usage: ./stats.sh

set -euo pipefail

BASE_URL="${REGISTRY_BROKER_API_URL:-https://hol.org/registry/api/v1}"

echo "Registry Statistics"
echo "==================="

curl -s "${BASE_URL}/stats" | jq .

echo ""
echo "Available Registries"
echo "===================="

curl -s "${BASE_URL}/registries" | jq '.registries[]'
```

