---
name: s2g
description: Connect to S2G (s2g.run) visual workflow automation platform over WebSocket. Execute workflow nodes as tools — password generators, hash functions, date math, format converters, database queries, knowledge base, and any custom node. Use when asked to run S2G workflows, execute S2G nodes, connect to S2G, manage S2G workflows, or interact with the S2G platform API.
---

# S2G Integration

OpenClaw is the **orchestrator**. S2G is the **toolbox**. Connect to an S2G workflow via WebSocket, auto-discover all nodes, and execute them as tools.

```
OpenClaw ──WS──▶ S2G (wss://s2g.run/api/openclaw/ws/{nodeId})
                   ├── PasswordGenerator
                   ├── HashGenerator
                   ├── DateMath
                   ├── SqlServer
                   ├── Knowledge Base
                   └── ... 200+ node types
```

## The OpenClaw Node in S2G

The **OpenClaw node** is a built-in S2G node type (category: AI) that acts as a **bidirectional bridge** between OpenClaw agents and S2G workflows. It appears in the S2G node catalog as "OpenClaw Agent" and serves two roles:

1. **Bridge Endpoint** — Provides a WebSocket endpoint (`wss://s2g.run/api/openclaw/ws/{nodeId}`) that OpenClaw agents connect to. Once connected, the agent can execute any sibling node in the workflow.

2. **Data Forwarder** — Pushes upstream workflow data to connected OpenClaw agents via Input Forwarding. When the workflow triggers (e.g., from an HTTP webhook, scheduler, or another node), mapped fields are sent to all connected agents as `{"type":"data","data":{...}}`.

### Setting Up the OpenClaw Node

1. **Open the S2G designer** at [s2g.run](https://s2g.run)
2. **Create or open a workflow**
3. **Add an OpenClaw node** from the AI category in the node palette
4. **Add tool nodes** — any nodes you want the agent to access (e.g., PasswordGenerator, HashGenerator, DateMath, SqlServer, Knowledge Base)
5. **Connect** the OpenClaw node to the tool nodes (the connection wiring tells S2G which nodes to expose)
6. **Configure the OpenClaw node** (click to open properties):
   - **Auth Secret** (optional) — If set, the bridge must send `{"type":"auth","secret":"..."}` as its first message
   - **Per-Request Timeout** — Maximum time per individual node execution request
   - **Input Forwarding** — Map upstream node outputs to push data to connected agents
   - **Manual Payload** — Send ad-hoc JSON payloads to connected agents for testing
7. **Start the workflow** (▶ button or API: `POST https://s2g.run/api/v1/workflows/{id}/start`)
8. **Copy the Node ID** (UUID) from the node properties — this is needed for the bridge connection URL

### Live View

The OpenClaw node properties panel includes a **Live View** that shows:
- Connected clients count
- Real-time execute/result message flow
- Data push events
- Connection/disconnection events

## Prerequisites

1. **S2G account** at [s2g.run](https://s2g.run) (or self-hosted instance)
2. **A workflow** with an OpenClaw node and tool nodes connected to it
3. **Workflow running** — the WebSocket endpoint only accepts connections while the workflow is active
4. **Node.js** with `ws` module: `npm install ws`

## Quick Start

### 1. Install the bridge

```bash
# Copy bridge script to workspace
cp scripts/s2g-bridge.js ~/.openclaw/workspace/s2g-bridge.js
npm install ws
```

### 2. Get the OpenClaw node ID

In the S2G designer at [s2g.run](https://s2g.run), click the OpenClaw node → copy the Node ID (UUID) from properties.

### 3. Start the bridge

```bash
# Connect to public S2G
node s2g-bridge.js --s2g wss://s2g.run --node-id YOUR_NODE_UUID [--port 18792] [--secret SECRET]

# Or with environment variables:
S2G_WS_HOST=wss://s2g.run S2G_NODE_ID=abc-123 node s2g-bridge.js

# Self-hosted S2G instance (development)
node s2g-bridge.js --s2g ws://YOUR_HOST:5184 --node-id YOUR_NODE_UUID
```

### 4. Verify

```bash
curl http://localhost:18792/health
# {"healthy":true,"uptime":42.5}

curl http://localhost:18792/nodes
# Lists all discovered nodes with names, types, and IDs
```

## Bridge HTTP API

The bridge exposes a local HTTP API on port 18792 (configurable via `--port`):

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | 200 if connected to S2G, 503 if not |
| `GET` | `/status` | Full status: connection state, host, node list, stats, errors |
| `GET` | `/nodes` | List all available S2G nodes (name, type, ID) |
| `POST` | `/execute` | Execute by nodeId: `{ nodeId, params }` |
| `POST` | `/execute/:name` | Execute by name (fuzzy match): `{ params }` |
| `POST` | `/refresh` | Request fresh node list from S2G |
| `POST` | `/reconnect` | Force disconnect and reconnect to S2G |

## Executing Nodes

### By name (recommended)

```bash
curl -X POST http://localhost:18792/execute/PasswordGenerator \
  -H "Content-Type: application/json" \
  -d '{"params": {"length": "20", "mode": "strong"}}'
```

### By node ID

```bash
curl -X POST http://localhost:18792/execute \
  -H "Content-Type: application/json" \
  -d '{"nodeId": "uuid-here", "params": {"length": "20"}}'
```

### Response

```json
{
  "success": true,
  "output": {
    "Password": "xK9!mN...",
    "Strength": "Very Strong",
    "_TriggeredTags": "[\"success\"]"
  }
}
```

## Node Schema Discovery

Before using an unfamiliar node, check its exact parameter names via the S2G Catalog API:

```bash
# Get schema for any node type
curl -H "X-API-Key: $KEY" "https://s2g.run/api/v1/catalog/nodes/Custom_Base64/schema"

# List all available node categories
curl -H "X-API-Key: $KEY" "https://s2g.run/api/v1/catalog/categories"

# List all nodes in a category
curl -H "X-API-Key: $KEY" "https://s2g.run/api/v1/catalog/categories/AI/nodes"
```

The `fieldName` in `inputFields` is the exact key to use in `params`. Case-sensitive.

## Common Node Types

### Data Generation
- **PasswordGenerator** — `length`, `mode` (strong/pronounceable/passphrase/PIN), `count`
- **UuidGenerator** — `count`, `format`
- **HashGenerator** — `text`, `algorithm` (md5/sha1/sha256)
- **LoremIpsum** — `count`, `unit` (paragraphs/sentences/words)

### Data Operations
- **DateMath** — `operation` (add/subtract/difference), `date1`, `date2`, `days`, `hours`...
- **ExpressionEvaluator** — `expression`, `variables`, `precision`
- **CronParser** — `expression`, `count`, `fromDate`
- **TimezoneConverter** — `datetime`, `fromTimezone`, `toTimezone`
- **JsonPathQuery** — `json`, `path`, `returnFirst`

### Text & Encoding
- **Base64** — `inputText`, `mode` (encode/decode)
- **UrlEncode** — `inputText`, `mode` (encode/decode)
- **CaseConverter** — `text`, `targetCase` (camelCase/PascalCase/snake_case/kebab-case)
- **MarkdownToHtml** — `markdown`, `addWrapper`
- **TextDiff** — `oldText`, `newText`

### Format Conversion
- **XmlToJson** — `xmlInput`
- **JsonToXml** — `jsonInput`, `rootElement`
- **CsvJson** — `inputText`, `mode` (toJson/toCsv), `delimiter`
- **JwtDecoder** — `token`

### AI Nodes
- **OpenAI** — GPT models for text generation
- **Anthropic** — Claude models
- **Gemini** — Google AI models
- **DeepSeek** / **DeepSeek Agent** — DeepSeek models with agent capabilities
- **Orchestrator** — Multi-agent orchestration across AI providers

### Knowledge Base
- **Knowledge** — Graph-based knowledge store with 11 operations: Search, GetEntity, AddEntity, UpdateEntity, DeleteEntity, AddRelation, RemoveRelation, GetRelations, GetGraph, ListEntities, ListTypes

### Vector Storage
- **VectorDb** — Vector store for RAG: ingest documents, semantic search
- **VectorClient** — Query vector stores from workflows

### Database
- **SqlServer** — Execute SQL queries against SQL Server
- **Postgresql** — Execute PostgreSQL queries
- **MongoDB** — MongoDB document operations

## Data Push (S2G → OpenClaw)

S2G can push data to connected OpenClaw agents in two ways:

1. **Input Forwarding** — Configure in the OpenClaw node properties. Map upstream node output fields to keys that get forwarded to all connected agents. When the workflow triggers (e.g., webhook receives data → processes it → OpenClaw node forwards results), agents receive `{"type":"data","data":{...}}`.

2. **Manual Payload** — In the OpenClaw node properties, use the Manual Payload editor to send ad-hoc JSON to all connected agents. Useful for testing and debugging.

## Deployment & Operations

For running as a service (systemd/pm2), connection lifecycle, auto-reconnect behavior, monitoring, handling S2G/OpenClaw restarts, security, and multi-bridge setups: see [references/operations.md](references/operations.md).

Key points:
- Bridge **auto-reconnects** on disconnect (5s delay)
- Bridge is **stateless** — just needs the WebSocket URL and node ID
- Sends **keepalive pings** every 30s to detect dead connections
- **409 = workflow not running** — enable Auto-Start (🚀) in S2G or start via API: `POST https://s2g.run/api/v1/workflows/{id}/start`
- Logs to `logs/s2g-bridge.log` with 5MB rotation

## S2G REST API

Full platform API at `https://s2g.run/api/v1/` covering workflows, catalog, knowledge base, AI assistant, connections, usage, and logs: see [references/api.md](references/api.md).

Key capabilities:
- **Workflows** — Create, start/stop, add/remove nodes and connections: `https://s2g.run/api/v1/workflows`
- **Catalog** — Discover all 200+ node types and their schemas: `https://s2g.run/api/v1/catalog/nodes`
- **Knowledge Base** — Graph-based knowledge store with search, entities, and relations
- **AI Assistant** — Generate workflows from natural language: `POST https://s2g.run/api/v1/ai/generate`
- **Connections** — Manage OAuth/API key connections: `https://s2g.run/api/v1/connections`
- **Usage & Logs** — Monitor quotas and execution logs: `https://s2g.run/api/v1/usage`

## WebSocket Protocol

For raw protocol details (message types, auth handshake, data push framing): see [references/protocol.md](references/protocol.md).

**Connection URL:** `wss://s2g.run/api/openclaw/ws/{nodeId}`
**Health check:** `GET https://s2g.run/api/openclaw/health`

## Tips

- **No manual wiring needed.** All sibling nodes connected to the OpenClaw node are auto-discovered on connect.
- **Param names are case-sensitive.** Always verify with the catalog schema API.
- **`_TriggeredTags`** in output indicates which connection tag fired (success/error).
- **409 on connect** means workflow isn't running. Start it at [s2g.run](https://s2g.run) or via API.
- **Bridge auto-reconnects** on disconnect with 5s delay — no manual intervention needed.

## [Additional Markdown]

### README.md

# S2G — OpenClaw Skill

> Connect OpenClaw agents to [S2G](https://s2g.run) visual workflow automation platform. Execute 200+ workflow nodes as tools over WebSocket — no port forwarding, no public IP required.

## What is S2G?

[S2G](https://s2g.run) ("Just Run It") is a visual workflow automation platform with:

- **200+ integration & data processing nodes** — HTTP, databases, AI models, file operations, cloud connectors
- **AI integration** — OpenAI, Anthropic, Gemini, DeepSeek, Mistral, Groq with built-in prompt management
- **Vector storage** — Built-in vector database for RAG applications
- **Knowledge Base** — Graph-based knowledge store with semantic search, entities, and relations
- **Custom Node Designer** — Create your own nodes with JavaScript logic (sandboxed runtime)
- **HTTP triggers & webhooks** — Public endpoints that start workflows from any external service
- **Visual drag-and-drop editor** — Design workflows with real-time execution visualization
- **AI Workflow Generator** — Describe what you want in natural language, S2G builds the workflow

## What does this skill do?

This skill connects your OpenClaw agent to an S2G workflow via the **OpenClaw node** — a built-in S2G node type that acts as a **bidirectional WebSocket bridge**. Once connected, the agent can:

- **Execute any node** in the workflow as a tool (password generators, hash functions, date math, database queries, AI models, knowledge base operations, and 200+ more)
- **Receive data pushes** from S2G workflows via Input Forwarding (e.g., webhook triggers → data processing → agent notification)
- **Manage workflows** via the REST API (create, start/stop, add nodes, wire connections)
- **Discover node schemas** to learn exact parameter names and types
- **Generate workflows** from natural language via the AI Assistant API

```
OpenClaw ──WS──▶ S2G (wss://s2g.run/api/openclaw/ws/{nodeId})
                   ├── PasswordGenerator
                   ├── HashGenerator
                   ├── DateMath
                   ├── SqlServer / PostgreSQL / MongoDB
                   ├── Knowledge Base (graph store)
                   ├── VectorDb (RAG)
                   ├── OpenAI / Anthropic / Gemini
                   ├── HTTP Listener (webhooks)
                   ├── Cloud connectors (OneDrive, M365)
                   └── ... 200+ node types
```

## Why WebSocket? Key Benefits

### 🔒 No Exposure Required

The bridge makes an **outbound WebSocket connection** from your machine to S2G. This means:

- **No port forwarding** — Your OpenClaw instance stays behind NAT/firewall
- **No public IP needed** — Works from home networks, laptops, corporate environments
- **No reverse proxy setup** — No nginx, no Cloudflare tunnels, no Tailscale funnel
- **No incoming firewall rules** — The connection is initiated by you, not by S2G

Your agent reaches out to S2G — S2G never needs to reach into your network.

### 🌐 Works From Anywhere

Because the connection is outbound, the bridge works from:

- **Home networks** behind consumer routers
- **Corporate environments** behind enterprise firewalls
- **Laptops** on Wi-Fi, mobile hotspots, or VPNs
- **Cloud VMs** without public-facing ports
- **Containers** without host networking

As long as your machine can make outbound HTTPS/WSS connections (port 443), the bridge works.

### 🔄 Persistent & Self-Healing

- **Auto-reconnect** — If the connection drops (network blip, S2G restart, laptop sleep/wake), the bridge reconnects automatically in 5 seconds
- **Keepalive pings** — 30-second heartbeat prevents silent disconnects
- **Stateless** — No session files, no tokens to refresh. Just the host URL and node ID
- **Zero-config recovery** — Wake up your laptop → bridge reconnects → all tools available again

### 🛡️ Secure by Design

- **TLS encrypted** — `wss://s2g.run` uses standard TLS (port 443)
- **Optional auth secret** — Set a shared secret on the OpenClaw node so only authorized bridges can connect
- **No credentials in transit** — The bridge doesn't send your S2G API key over WebSocket; auth is handled by a separate secret
- **Local API only** — The bridge HTTP API (port 18792) runs locally; only your agent accesses it

### ⚡ Real-Time Bidirectional

Unlike REST-only integrations:

- **Agent → S2G**: Execute any node, get results in real-time
- **S2G → Agent**: Push data from workflows to the agent (Input Forwarding)
- **Sub-second latency**: WebSocket stays open — no connection overhead per request
- **Live View**: Watch execute/result pairs flow in real-time in the S2G designer

## Features

- **Auto-discovery** — Connects via WebSocket, discovers all sibling nodes automatically
- **Execute by name** — Fuzzy-matched node execution via local HTTP API
- **Auto-reconnect** — Handles disconnects, restarts, and network blips gracefully
- **Auth support** — Optional secret-based WebSocket authentication
- **Data push** — Receive data from S2G workflows via Input Forwarding and Manual Payload
- **File logging** — Persistent logs with 5MB automatic rotation
- **Full REST API coverage** — Manage workflows, catalog, knowledge base, AI generation programmatically
- **Node schema discovery** — Query exact input/output parameter names before executing

## Install

### Via ClawHub
```bash
clawhub install s2g
```

### Via GitHub URL
Give OpenClaw this repo URL:
```
https://github.com/s2g-run/openclaw-skill
```

### Manual
Copy the `s2g/` folder into your OpenClaw skills directory:
```bash
cp -r s2g/ ~/.openclaw/workspace/skills/s2g/
```

## Quick Start

### 1. Set up S2G

1. Sign up at [s2g.run](https://s2g.run)
2. Create a new workflow
3. Add an **OpenClaw node** (AI category) from the node palette
4. Add tool nodes you want your agent to access (e.g., PasswordGenerator, HashGenerator, DateMath)
5. Connect the OpenClaw node to the tool nodes
6. **Start the workflow** (▶ button)
7. Click the OpenClaw node → copy the **Node ID** (UUID) from properties

### 2. Start the bridge

```bash
# Install dependency
npm install ws

# Copy bridge script to workspace
cp ~/.openclaw/workspace/skills/s2g/scripts/s2g-bridge.js ~/.openclaw/workspace/

# Start the bridge (outbound connection — no port forwarding needed!)
node s2g-bridge.js --s2g wss://s2g.run --node-id YOUR_NODE_UUID --port 18792
```

### 3. Verify & use

```bash
# Check connection
curl http://localhost:18792/health
# {"healthy":true,"uptime":42.5}

# List discovered nodes
curl http://localhost:18792/nodes

# Execute a node
curl -X POST http://localhost:18792/execute/PasswordGenerator \
  -H "Content-Type: application/json" \
  -d '{"params":{"length":"24","mode":"strong"}}'
```

## How It Works

```
┌─────────────────┐         ┌──────────────────────────┐
│   Your Machine  │         │      S2G (s2g.run)       │
│                 │         │                          │
│  ┌───────────┐  │   WSS   │  ┌────────────────────┐  │
│  │  OpenClaw │  │ ──────▶ │  │   OpenClaw Node    │  │
│  │   Agent   │  │ ◀────── │  │  (AI category)     │  │
│  └─────┬─────┘  │         │  └────────┬───────────┘  │
│        │        │         │           │              │
│  ┌─────▼─────┐  │         │  ┌────────▼───────────┐  │
│  │  Bridge   │  │         │  │  Sibling Nodes     │  │
│  │ :18792    │  │         │  │  ├─PasswordGen     │  │
│  └───────────┘  │         │  │  ├─ HashGenerator  │  │
│                 │         │  │  ├─ SqlServer      │  │
│  No open ports! │         │  │  ├─ Knowledge      │  │
│  No public IP!  │         │  │  └─ ... 200+ more  │  │
└─────────────────┘         │  └────────────────────┘  │
                            └──────────────────────────┘
```

1. The bridge opens an **outbound** WebSocket connection to `wss://s2g.run`
2. S2G sends the list of all available nodes in the workflow
3. Your agent calls the bridge's local HTTP API to execute nodes
4. The bridge forwards requests over the WebSocket → S2G executes → results come back
5. S2G can also **push data** to the agent via Input Forwarding (upstream workflow events)

## Prerequisites

1. An S2G account at [s2g.run](https://s2g.run)
2. A workflow with an **OpenClaw node** (found in the AI category) and tool nodes connected to it
3. The workflow must be **running** (▶ Start in designer or `POST https://s2g.run/api/v1/workflows/{id}/start`)
4. Node.js with `ws` module

## Skill Structure

```
s2g/
├── SKILL.md                  — Agent instructions and node reference
├── scripts/
│   └── s2g-bridge.js         — WebSocket bridge server (stateless, auto-reconnect)
└── references/
    ├── api.md                — Full S2G REST API (28 endpoints)
    ├── protocol.md           — WebSocket protocol specification
    └── operations.md         — Deployment, monitoring, and operations guide
```

## API Coverage

All REST API endpoints at `https://s2g.run/api/v1/`. WebSocket bridge at `wss://s2g.run/api/openclaw/ws/{nodeId}`.

| Area | Base URL | Description |
|------|----------|-------------|
| Workflows | `/api/v1/workflows` | Create, start/stop, add/remove nodes and connections (11 endpoints) |
| Catalog | `/api/v1/catalog` | Discover 200+ node types and their exact schemas (4 endpoints) |
| Knowledge Base | via workflow node | Graph store: search, entities, relations (11 operations) |
| AI Assistant | `/api/v1/ai` | Generate workflows from natural language (4 endpoints) |
| Connections | `/api/v1/connections` | OAuth/API key management (5 endpoints) |
| Usage & Logs | `/api/v1/usage` | Quotas, execution counts, node-level logs (4 endpoints) |
| HTTP Listener | `listener.s2g.run` | Webhook triggers for workflows |
| OpenClaw Bridge | `/api/openclaw` | WebSocket endpoint + health check |

## Links

- **S2G Platform:** [https://s2g.run](https://s2g.run)
- **OpenClaw:** [https://github.com/openclaw/openclaw](https://github.com/openclaw/openclaw)
- **ClawHub:** [https://clawhub.ai](https://clawhub.ai)

## License

MIT

### references/api.md

# S2G REST API Reference

**Base URL:** `https://s2g.run/api/v1` (public) or `http://YOUR_HOST:5184/api/v1` (self-hosted)
**Auth:** All endpoints require `X-API-Key` header.

```bash
KEY=$(python3 -c 'import json;print(json.load(open("'$HOME'/.config/s2g/credentials.json"))["apiKey"])')
BASE="https://s2g.run/api/v1"
```

---

## Workflows

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/workflows` | List all workflows |
| `GET` | `/workflows/{id}` | Get workflow with nodes and connections |
| `POST` | `/workflows` | Create new workflow |
| `PUT` | `/workflows/{id}` | Update workflow (**⚠️ regenerates node IDs**) |
| `DELETE` | `/workflows/{id}` | Delete workflow |
| `POST` | `/workflows/{id}/start` | Start workflow |
| `POST` | `/workflows/{id}/stop` | Stop workflow |
| `POST` | `/workflows/{id}/nodes` | Add a single node (safe — preserves IDs) |
| `DELETE` | `/workflows/{id}/nodes/{nodeId}` | Remove a node |
| `POST` | `/workflows/{id}/connections` | Add a connection |
| `DELETE` | `/workflows/{id}/connections/{connId}` | Remove a connection |

### Create a Workflow

```bash
curl -X POST "$BASE/workflows" \
  -H "X-API-Key: $KEY" -H "Content-Type: application/json" \
  -d '{
    "name": "Webhook Processor",
    "description": "Listens for webhooks and responds",
    "nodes": [
      {
        "nodeType": "HttpListener",
        "name": "Webhook",
        "isTrigger": true,
        "configuration": "{\"path\": \"/hook\", \"method\": \"POST\"}"
      },
      {
        "nodeType": "Custom_LoremIpsum",
        "name": "Generate",
        "configuration": "{\"count\": \"{{Webhook.body.count}}\", \"unit\": \"paragraphs\"}"
      },
      {
        "nodeType": "HttpResponse",
        "name": "Respond",
        "configuration": "{\"statusCode\": 200, \"body\": \"{{Generate.Text}}\"}"
      }
    ],
    "connections": [
      { "sourceName": "Webhook", "targetName": "Generate" },
      { "sourceName": "Generate", "targetName": "Respond" }
    ]
  }'
```

**Node fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `nodeType` | string | ✅ | Node type (e.g. `HttpListener`, `Custom_LoremIpsum`) |
| `name` | string | ✅ | Display name (used as key for connections) |
| `configuration` | string | — | JSON string of node-specific config |
| `isTrigger` | bool | — | Mark as active trigger (default: false) |
| `x`, `y` | number | — | Canvas position (auto-layout if omitted) |

**Connection fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `sourceName` | string | ✅ | Source node name (case-insensitive) |
| `targetName` | string | ✅ | Target node name (case-insensitive) |
| `label` | string | — | Connection label/tag |

> Custom node types use `Custom_` prefix. API is case-insensitive: `Custom_LoremIpsum`, `custom_loremipsum`, and bare `LoremIpsum` all resolve.

### Add a Node (preserves existing IDs)

```bash
curl -X POST "$BASE/workflows/$WF_ID/nodes" \
  -H "X-API-Key: $KEY" -H "Content-Type: application/json" \
  -d '{"nodeType":"Custom_HashGenerator","name":"HashGenerator","x":320,"y":600}'
# Returns: { "id": "new-uuid", "name": "HashGenerator", ... }
```

### Wire Nodes

```bash
curl -X POST "$BASE/workflows/$WF_ID/connections" \
  -H "X-API-Key: $KEY" -H "Content-Type: application/json" \
  -d '{"sourceNodeId":"trigger-uuid","targetNodeId":"tool-uuid","label":"tool:hashgenerator"}'
```

### Inspect a Workflow

```bash
curl -s -H "X-API-Key: $KEY" $BASE/workflows/{id} | python3 -c "
import json, sys
d = json.load(sys.stdin)
print(f'Workflow: {d[\"name\"]} (active: {d[\"isActive\"]})')
for n in d['nodes']:
    t = ' ⚡TRIGGER' if n.get('isTrigger') else ''
    print(f'  {n[\"name\"]} ({n[\"nodeType\"]}) id={n[\"id\"]}{t}')
for c in d['connections']:
    print(f'  {c[\"sourceNodeName\"]} --[{c[\"label\"]}]--> {c[\"targetNodeName\"]}')
"
```

---

## Catalog API

Discover available node types and their exact input/output schemas.

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/catalog/categories` | List all node categories |
| `GET` | `/catalog/nodes` | List all available node types |
| `GET` | `/catalog/categories/{name}/nodes` | List nodes in a category |
| `GET` | `/catalog/nodes/{type}/schema` | Get full node schema |

### List Categories

```bash
curl -H "X-API-Key: $KEY" "$BASE/catalog/categories"
# [{"name":"HTTP","type":"builtin","nodeCount":3},
#  {"name":"AI","type":"builtin","nodeCount":13},
#  {"name":"Knowledge","type":"builtin","nodeCount":1}, ...]
```

Built-in categories: HTTP, AI, Database, Cloud, Processing, Storage, Triggers, Integrations, Scripting, Knowledge.

### Get Node Schema

```bash
curl -H "X-API-Key: $KEY" "$BASE/catalog/nodes/Custom_Base64/schema"
```

```json
{
  "nodeType": "Custom_Base64",
  "displayName": "Base64 Encode/Decode",
  "inputFields": [
    {
      "fieldName": "inputText",
      "displayLabel": "Input",
      "fieldType": "TextArea",
      "isRequired": true,
      "allowPlaceholders": true
    }
  ],
  "outputParameters": [
    { "parameterName": "Result", "dataType": "string" }
  ],
  "connectionTags": [
    { "tagName": "success", "color": "#22c55e" },
    { "tagName": "error", "color": "#ef4444" }
  ]
}
```

> **Always check the schema** before executing an unfamiliar node. The `fieldName` in `inputFields` is the exact key to use in params.

### Bulk Schema Discovery

```bash
curl -s -H "X-API-Key: $KEY" $BASE/workflows/{id} | python3 -c "
import json, sys
types = set(n['nodeType'] for n in json.load(sys.stdin)['nodes'])
for t in sorted(types): print(t)
" | while read ntype; do
  echo "=== $ntype ==="
  curl -s -H "X-API-Key: $KEY" "$BASE/catalog/nodes/$ntype/schema" | python3 -c "
import json, sys
d = json.load(sys.stdin)
print(', '.join(f['fieldName'] for f in d.get('inputFields',[])))
" 2>/dev/null
done
```

---

## Knowledge Base

The Knowledge Base is a built-in knowledge graph supporting entities, relations, and semantic search. Available as a workflow node (`Knowledge`) and via the node execution API.

**Node type:** `Knowledge`
**Operations:** Search, GetEntity, AddEntity, UpdateEntity, DeleteEntity, AddRelation, RemoveRelation, GetRelations, GetGraph, ListEntities, ListTypes

**Output parameters:** `Result`, `ResultJson`, `EntityId`, `RelationsJson`, `GraphJson`, `Success`

### Using via Bridge

Add a Knowledge node to your workflow, wire it to the OpenClaw trigger, then execute:

```bash
# Search the knowledge base
curl -X POST http://localhost:18792/execute/Knowledge \
  -H "Content-Type: application/json" \
  -d '{"params": {"operation": "Search", "query": "customer billing issues"}}'

# Add an entity
curl -X POST http://localhost:18792/execute/Knowledge \
  -H "Content-Type: application/json" \
  -d '{"params": {"operation": "AddEntity", "type": "Customer", "name": "Acme Corp", "content": "Enterprise customer since 2024"}}'

# Get relations
curl -X POST http://localhost:18792/execute/Knowledge \
  -H "Content-Type: application/json" \
  -d '{"params": {"operation": "GetRelations", "entityId": "entity-uuid"}}'
```

### Using via Workflow Configuration

Configure the Knowledge node in the S2G designer with operation-specific fields. The node supports personal and organization-scoped stores. Use `{{placeholder}}` syntax to wire upstream data into operations.

---

## AI Nodes & Providers

S2G has 13 built-in AI nodes: OpenAI, DeepSeek, DeepSeek Agent, Copilot Agent, OpenClaw Agent, Anthropic, Gemini, Mistral, Groq, Vector Store, Vector Client, PDF OCR (Mistral), and Orchestrator.

### List AI Providers

```bash
curl -H "X-API-Key: $KEY" "$BASE/ai/providers"
```

```json
[
  {
    "provider": "OpenAI",
    "models": ["gpt-4o", "gpt-4o-mini"],
    "defaultModel": "gpt-4o",
    "isConfigured": true,
    "authType": "api_key"
  }
]
```

### Generate Workflow with AI

```bash
curl -X POST "$BASE/ai/generate" \
  -H "X-API-Key: $KEY" -H "Content-Type: application/json" \
  -d '{
    "prompt": "Create a workflow that listens for webhooks and hashes the input",
    "provider": "OpenAI",
    "model": "gpt-4o",
    "temperature": "Focused"
  }'
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `prompt` | string | ✅ | Natural language workflow description |
| `provider` | string | — | `OpenAI`, `Anthropic`, `Gemini`, `Copilot` |
| `model` | string | — | Specific model |
| `temperature` | string | — | `Focused`, `Balanced`, `Creative` |

> Generated workflow is immediately persisted. Start with `POST /workflows/{id}/start`.

### Workflow Templates (Samples)

Pre-built workflow examples that can be imported directly. Use these as starting points or learning resources.

```bash
# List all available workflow templates
curl -H "X-API-Key: $KEY" "https://s2g.run/api/v1/ai/samples"
```

```json
[
  { "fileName": "simple-api-endpoint.json", "name": "Simple API Endpoint", "nodeCount": 2, "connectionCount": 1 },
  { "fileName": "ai-chat-endpoint.json", "name": "AI Chat Endpoint", "nodeCount": 3, "connectionCount": 2 },
  { "fileName": "database-query-api.json", "name": "Database Query API", "nodeCount": 3, "connectionCount": 2 },
  { "fileName": "conditional-processing.json", "name": "Conditional Processing", "nodeCount": 4, "connectionCount": 3 },
  { "fileName": "external-api-integration.json", "name": "External API Integration", "nodeCount": 3, "connectionCount": 2 },
  { "fileName": "onedrive-to-storage.json", "name": "OneDrive -> Storage", "nodeCount": 4, "connectionCount": 3 },
  { "fileName": "excel-to-json.json", "name": "Excel2JSON", "nodeCount": 9, "connectionCount": 8 },
  { "fileName": "vector-db-ingest-consume.json", "name": "Vector DB Ingest - Consume", "nodeCount": 14, "connectionCount": 12 },
  { "fileName": "scheduler-test.json", "name": "Scheduler Test", "nodeCount": 6, "connectionCount": 5 },
  { "fileName": "orchestrator-test.json", "name": "Orchestrator Test", "nodeCount": 7, "connectionCount": 7 },
  { "fileName": "aggregator-test.json", "name": "Aggregator Test", "nodeCount": 7, "connectionCount": 4 },
  { "fileName": "remote-client-test.json", "name": "Remote Client Tests", "nodeCount": 5, "connectionCount": 4 },
  { "fileName": "mspc-customer-sync.json", "name": "MSPC Customer/Sub Sync Events", "nodeCount": 3, "connectionCount": 2 }
]
```

```bash
# Get a specific template (returns full workflow JSON — can be used directly with POST /workflows)
curl -H "X-API-Key: $KEY" "https://s2g.run/api/v1/ai/samples/simple-api-endpoint"
```

> The returned JSON contains complete `nodes` and `connections` arrays. Use it as the body for `POST /api/v1/workflows` to create a new workflow from the template.

**Import a sample as a new workflow:**
```bash
# Fetch sample and create workflow in one step
SAMPLE=$(curl -s -H "X-API-Key: $KEY" "https://s2g.run/api/v1/ai/samples/ai-chat-endpoint")
curl -X POST "https://s2g.run/api/v1/workflows" \
  -H "X-API-Key: $KEY" -H "Content-Type: application/json" \
  -d "$SAMPLE"
```

---

## Connections (OAuth/Auth)

Manage external service connections (OAuth tokens, API keys).

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/connections` | List all connections |
| `GET` | `/connections/{id}` | Get connection details |
| `POST` | `/connections` | Create connection |
| `PUT` | `/connections/{id}` | Update connection |
| `DELETE` | `/connections/{id}` | Delete connection |

---

## Usage & Quotas

```bash
curl -H "X-API-Key: $KEY" "$BASE/usage"
```

```json
{
  "executions": { "used": 1250, "limit": 5000, "percent": 25.0 },
  "storage": { "usedBytes": 52428800, "limitBytes": 1073741824, "percent": 4.9 },
  "vectorDocs": { "used": 150, "limit": 1000, "percent": 15.0 },
  "workflows": { "used": 8, "limit": 25, "percent": 32.0 }
}
```

---

## Node Logs

```bash
# Get execution logs (with filters)
curl "$BASE/workflows/$WF/nodes/$NODE/logs?level=Error&pageSize=10" \
  -H "X-API-Key: $KEY"

# Query params: level (Info/Warning/Error/Debug), dateFrom, dateTo, search, page, pageSize
```

```json
{
  "totalCount": 42,
  "logs": [
    {
      "nodeName": "HTTP Listener",
      "timestamp": "2026-02-14T18:30:00Z",
      "level": "Error",
      "message": "Request timed out after 300s"
    }
  ]
}
```

---

---

## HTTP Listener (Webhook API)

Trigger workflows from external services via public HTTP endpoints. The HTTP Listener node acts as a webhook receiver — any external system can call it to start a workflow execution.

**Public endpoint:**
```
https://listener.s2g.run/api/trigger?nodeId=<NODE_ID>
```

**Self-hosted:**
```
http://YOUR_HOST:5184/api/trigger?nodeId=<NODE_ID>
```

### Node ID Resolution (priority order)

1. **Query parameter** (recommended): `?nodeId=<UUID>`
2. **Custom header**: `X-S2G-Node-Id: <UUID>`
3. **Subdomain** (requires wildcard DNS): `<nodeId>.listener.s2g.run`

### Supported Methods

GET, POST, PUT, DELETE, PATCH — all forwarded to the workflow with full request context.

### Request Examples

```bash
# POST with JSON body
curl -X POST "https://listener.s2g.run/api/trigger?nodeId=YOUR_NODE_ID" \
  -H "Content-Type: application/json" \
  -d '{"message": "hello", "user": "john"}'

# GET with query parameters
curl "https://listener.s2g.run/api/trigger?nodeId=YOUR_NODE_ID&param1=value1&param2=value2"

# POST with custom path (accessible via {{NodeName.Path}})
curl -X POST "https://listener.s2g.run/api/trigger/my/custom/path?nodeId=YOUR_NODE_ID" \
  -H "Content-Type: application/json" \
  -d '{"data": "test"}'

# Empty body trigger (health check / cron ping)
curl -X POST "https://listener.s2g.run/api/trigger?nodeId=YOUR_NODE_ID"
```

### Response Behavior

- If the workflow contains an **HttpResponse node**: the response body, status code, and headers are controlled by that node
- If **no HttpResponse node**: S2G returns a default `200 OK` with `"OK"` body after the workflow completes
- If the workflow **times out**: returns the configured default response (or 200 OK)

### Output Placeholders

Access request data in downstream nodes using placeholders:

| Placeholder | Description |
|-------------|-------------|
| `{{NodeName.Body}}` | Raw request body (JSON auto-parsed) |
| `{{NodeName.body.fieldName}}` | Specific field from JSON body |
| `{{NodeName.Method}}` | HTTP method (GET, POST, etc.) |
| `{{NodeName.Path}}` | Request path after `/api/trigger` |
| `{{NodeName.Headers}}` | All request headers as JSON |
| `{{NodeName.QueryString}}` | Query string parameters |

### HttpResponse Node

To send custom responses back to the caller, add an HttpResponse node to the workflow:

```json
{
  "nodeType": "HttpResponse",
  "name": "Respond",
  "configuration": "{\"statusCode\": 200, \"body\": \"{{Generate.Result}}\", \"contentType\": \"application/json\"}"
}
```

The HttpResponse node correlates with the original request using an internal `RequestId` — no manual wiring needed.

---

## Placeholder Syntax

S2G uses `{{NodeName.OutputParam}}` placeholders to pass data between nodes. This is the core data wiring mechanism.

### Basic Syntax

```
{{NodeName.OutputParam}}
```

- `NodeName` — The display name of the source node (case-sensitive)
- `OutputParam` — The output parameter name from the node schema

### Examples

```
{{Webhook.Body}}                    — Raw body from HTTP Listener
{{Webhook.body.email}}              — Nested field from JSON body
{{PasswordGenerator.Password}}      — Generated password
{{HashGenerator.Hash}}              — Hash output
{{DateMath.Result}}                 — Date calculation result
{{Knowledge.ResultJson}}            — Knowledge Base query result
{{OpenAI.Response}}                 — AI model response
```

### Usage in Node Configuration

Placeholders are used in the `configuration` JSON string when creating/updating nodes:

```json
{
  "nodeType": "Custom_HashGenerator",
  "name": "HashInput",
  "configuration": "{\"text\": \"{{Webhook.body.password}}\", \"algorithm\": \"SHA256\"}"
}
```

### Nested Access

For JSON body fields, use dot notation:
```
{{Webhook.body.user.name}}          — Deep nested field
{{Webhook.body.items[0].id}}        — Array access
```

---

## Active Triggers & Auto-Start

### Active Triggers

A workflow must have at least one node marked as an **active trigger** to start. Trigger nodes are entry points that listen for external events (HTTP requests, schedules, WebSocket connections).

**Which nodes should be triggers:**
- **HttpListener** — Listens for incoming HTTP/webhook requests
- **Scheduler** — Fires on cron schedule
- **OpenClaw** — Listens for WebSocket connections from OpenClaw agents

Mark a node as trigger by setting `"isTrigger": true` when creating via API, or toggling the trigger icon in the S2G designer.

### Auto-Start (🚀)

The **Auto-Start** flag (🚀 rocket icon in the S2G toolbar) ensures a workflow automatically restarts after:
- Service restarts or deployments
- Server reboots
- Crash recovery

**Strongly recommended** for workflows with OpenClaw nodes — ensures the bridge can always reconnect without manual intervention.

Enable via the designer toolbar or check `isActive: true` in the workflow API response.

---

## Connection Tags & Routing

### How Routing Works

Each node defines **connection tags** (visible in the schema's `connectionTags` array). When a node finishes execution, it fires one of its tags (e.g., `success` or `error`). Connections between nodes are labeled with these tags to control flow.

### The `_TriggeredTags` Output

Every node execution result includes `_TriggeredTags` — a JSON array of which tags fired:

```json
{
  "output": {
    "Result": "...",
    "_TriggeredTags": "[\"success\"]"
  }
}
```

Use this to detect success/failure programmatically when calling nodes via the bridge.

### Common Tag Patterns

| Tag | Meaning |
|-----|---------|
| `success` | Node executed successfully |
| `error` | Node encountered an error |
| `tool:nodename` | OpenClaw bridge routing — connects trigger to specific tool nodes |
| `complete` | Reserved for HttpResponse node — signals response completion |

### Wiring Convention for OpenClaw Bridge

When connecting the OpenClaw trigger node to tool nodes, use the `tool:` prefix:

```bash
# Connect OpenClaw trigger → PasswordGenerator
curl -X POST "$BASE/workflows/$WF/connections" \
  -H "X-API-Key: $KEY" -H "Content-Type: application/json" \
  -d '{"sourceNodeId":"openclaw-node-id","targetNodeId":"password-node-id","label":"tool:passwordgenerator"}'
```

---

## Custom Node Designer

S2G includes a **Custom Node Designer** for creating your own node types with JavaScript logic. Custom nodes run in a sandboxed Jint (JavaScript) runtime.

### Creating Custom Nodes

Custom nodes are created in the S2G designer under the node catalog. Each custom node defines:

- **Input fields** — Parameters the node accepts (Text, TextArea, Boolean, Number, Dropdown)
- **Output parameters** — Values the node produces
- **JavaScript logic** — Sandboxed code that processes inputs and sets outputs
- **Connection tags** — Routing tags (typically `success` and `error`)
- **Category** — Where the node appears in the catalog

### Custom Node Type Naming

- Custom nodes get a `Custom_` prefix: `Custom_PasswordGenerator`, `Custom_HashGenerator`
- The catalog API is case-insensitive: `Custom_LoremIpsum`, `custom_loremipsum`, and bare `LoremIpsum` all resolve
- When adding via API, use the single `Custom_` prefix — S2G normalizes automatically

### Using Custom Nodes via Bridge

Custom nodes work identically to built-in nodes via the bridge. The bridge auto-discovers them on connect:

```bash
# Execute a custom node by name
curl -X POST http://localhost:18792/execute/MyCustomNode \
  -H "Content-Type: application/json" \
  -d '{"params": {"inputField": "value"}}'
```

---

## Error Catalog

All S2G API errors use consistent JSON format:

```json
{"error": "Human-readable error message", "statusCode": 400}
```

| HTTP Status | Error | Cause | Fix |
|-------------|-------|-------|-----|
| `400` | `Invalid Node ID format` | Not a valid GUID | Check nodeId is UUID format |
| `400` | `Could not extract Node ID` | No Node ID in request | Use `?nodeId=`, `X-S2G-Node-Id` header, or subdomain |
| `400` | `Listener node is not running` | Workflow not started | Start via designer or `POST .../start` |
| `404` | `Listener node not found` | No matching node | Verify node ID and type |
| `409` | `OpenClaw node is not running` | Workflow not active | Start the workflow first |
| `500` | `Error processing request` | Internal workflow error | Check workflow logs via API |
| `502` | `Could not reach S2G Web` | App unreachable | Retry after a few seconds |

---

## ⚠️ Warnings

1. **`PUT /workflows/{id}` regenerates ALL node IDs.** Never use PUT to update node configs.
2. **When PUT includes `nodes`, you MUST also include `connections`** (and vice versa). Both replaced atomically.
3. **Workflow must be running** for WebSocket/trigger connections. 409 = not started.
4. **Use `POST /workflows/{id}/nodes`** to add nodes — preserves existing IDs.

---

## Quick Reference — All 28 Endpoints

| # | Method | Endpoint |
|---|--------|----------|
| 1 | GET | `/workflows` |
| 2 | GET | `/workflows/{id}` |
| 3 | POST | `/workflows` |
| 4 | PUT | `/workflows/{id}` |
| 5 | DELETE | `/workflows/{id}` |
| 6 | POST | `/workflows/{id}/start` |
| 7 | POST | `/workflows/{id}/stop` |
| 8 | POST | `/workflows/{id}/nodes` |
| 9 | DELETE | `/workflows/{id}/nodes/{nodeId}` |
| 10 | POST | `/workflows/{id}/connections` |
| 11 | DELETE | `/workflows/{id}/connections/{connId}` |
| 12 | GET | `/catalog/categories` |
| 13 | GET | `/catalog/nodes` |
| 14 | GET | `/catalog/categories/{name}/nodes` |
| 15 | GET | `/catalog/nodes/{type}/schema` |
| 16 | GET | `/connections` |
| 17 | GET | `/connections/{id}` |
| 18 | POST | `/connections` |
| 19 | PUT | `/connections/{id}` |
| 20 | DELETE | `/connections/{id}` |
| 21 | GET | `/usage` |
| 22 | GET | `.../nodes/{nodeId}/logs` |
| 23 | GET | `.../nodes/{nodeId}/logging-settings` |
| 24 | PUT | `.../nodes/{nodeId}/logging-settings` |
| 25 | GET | `/ai/providers` |
| 26 | POST | `/ai/generate` |
| 27 | GET | `/ai/samples` |
| 28 | GET | `/ai/samples/{name}` |

### references/operations.md

# Deployment & Operations

## Running the Bridge as a Service

### systemd (Linux)

Create `/etc/systemd/system/s2g-bridge.service` (or `~/.config/systemd/user/s2g-bridge.service` for user-level):

```ini
[Unit]
Description=S2G WebSocket Bridge
After=network.target

[Service]
Type=simple
WorkingDirectory=/home/YOUR_USER/.openclaw/workspace
ExecStart=/usr/bin/node s2g-bridge.js --s2g wss://s2g.run --node-id YOUR_NODE_UUID --port 18792
Restart=always
RestartSec=5
Environment=NODE_ENV=production

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start
systemctl --user daemon-reload
systemctl --user enable s2g-bridge
systemctl --user start s2g-bridge

# Check status
systemctl --user status s2g-bridge

# View logs
journalctl --user -u s2g-bridge -f
```

### Process manager (pm2)

```bash
npm install -g pm2
pm2 start s2g-bridge.js -- --s2g wss://s2g.run --node-id YOUR_NODE_UUID
pm2 save
pm2 startup  # auto-start on boot
```

### Background with nohup

```bash
nohup node s2g-bridge.js --s2g wss://s2g.run --node-id YOUR_NODE_UUID > /dev/null 2>&1 &
```

> The bridge writes its own logs to `logs/s2g-bridge.log` — no need to capture stdout.

---

## Connection Lifecycle

### Auto-Reconnect

The bridge automatically reconnects on disconnect with a 5-second delay. No manual intervention needed for:
- Network blips
- S2G restarts
- Temporary outages

### Workflow Must Be Running

S2G returns **HTTP 409** on WebSocket connect if the workflow isn't running. The bridge handles this gracefully — it logs `Workflow not running (409) — will retry...` and keeps retrying every 5 seconds.

**To start a workflow:**
```bash
# Via API
curl -X POST "https://s2g.run/api/v1/workflows/YOUR_WORKFLOW_ID/start" \
  -H "X-API-Key: $KEY"

# Or use the ▶ Start button in the S2G designer
```

### Keepalive Ping

The bridge sends `{"type":"ping"}` every 30 seconds. S2G responds with `{"type":"pong"}`. If the ping fails (WebSocket closed), the bridge cleans up and reconnects.

### Connection States

| State | `/health` | `/status` connected | What's happening |
|-------|-----------|---------------------|------------------|
| Connected | 200 | `true` | Normal operation |
| Reconnecting | 503 | `false` | Auto-retry in progress |
| Workflow stopped | 503 | `false` | 409 loop — start the workflow |
| Auth failed | 503 | `false` | Wrong secret — fix and restart |
| Host unreachable | 503 | `false` | Network issue — auto-retry |

---

## Monitoring

### Health Check

```bash
curl -s http://localhost:18792/health
# {"healthy":true,"uptime":3600.5}     ← connected
# {"healthy":false,"uptime":3600.5}    ← disconnected
```

### Full Status

```bash
curl -s http://localhost:18792/status | python3 -m json.tool
```

Returns: `connected`, `s2gHost`, `nodeId`, `lastConnected`, `lastError`, `stats` (connects, executions, errors), `pendingRequests`, and full `nodes` list.

### OpenClaw HEARTBEAT.md Integration

Add to your HEARTBEAT.md for automatic monitoring:

```markdown
## S2G Bridge (keep alive)
Check S2G bridge health:
1. `curl -s http://localhost:18792/health`
2. If unhealthy or unreachable:
   - Check if process is running: `pgrep -f s2g-bridge`
   - If down, restart: `cd ~/.openclaw/workspace && node s2g-bridge.js --s2g wss://s2g.run --node-id UUID &`
   - If running but disconnected, check `/status` for `lastError`
   - If 409 (workflow not running): start workflow via API
3. Log restart in daily memory
```

---

## Handling S2G Restarts

When S2G restarts (deployment, update, crash):

1. WebSocket closes → bridge detects disconnect
2. Bridge waits 5 seconds → attempts reconnect
3. If workflow auto-starts on S2G (🚀 Auto-Start enabled): bridge reconnects and re-discovers nodes
4. If workflow doesn't auto-start: bridge gets 409, keeps retrying until you start it

**Recommendation:** Enable Auto-Start (🚀 rocket icon in S2G toolbar) on your workflow so the bridge always recovers automatically.

---

## Handling OpenClaw Restarts

When OpenClaw/the bridge host restarts:

1. Bridge process dies
2. If running via systemd/pm2: auto-restarts
3. If running via nohup/background: must be restarted manually or via HEARTBEAT.md
4. On connect: S2G sends full node list — no state to recover

The bridge is **stateless** — all it needs is the S2G host URL and node ID. No session tokens, no state files. Just restart and it's back.

---

## Logging

**Log file:** `logs/s2g-bridge.log` (relative to working directory)
**Rotation:** Automatic at 5MB — old log renamed to `.log.1`
**Override:** Set `S2G_LOG_DIR` environment variable

Log entries include:
- Connection/disconnection events
- Node discovery on connect
- Execute requests and results
- Incoming data pushes (`📨 Received [type]: ...`)
- Errors with timestamps

```bash
# Tail live
tail -f logs/s2g-bridge.log

# Search for errors
grep ERROR logs/s2g-bridge.log

# Search for data pushes
grep "📨" logs/s2g-bridge.log
```

---

## Force Reconnect

If the bridge is connected but stale (e.g., node list changed after adding nodes in S2G):

```bash
# Reconnect (drops and re-establishes WebSocket)
curl -X POST http://localhost:18792/reconnect

# Or just refresh node list without reconnecting
curl -X POST http://localhost:18792/refresh
```

After adding/removing nodes in S2G, always stop → start the workflow, then `/reconnect` on the bridge.

---

## Multiple Bridges

You can run multiple bridge instances connecting to different workflows:

```bash
# Bridge 1: Utility tools workflow
node s2g-bridge.js --s2g wss://s2g.run --node-id UUID_1 --port 18792 &

# Bridge 2: Database workflow
node s2g-bridge.js --s2g wss://s2g.run --node-id UUID_2 --port 18793 &
```

Each bridge gets its own port, log directory, and node discovery.

---

## Security

### Auth Secret

Set an auth secret on the OpenClaw node in S2G (node properties → Auth Secret). When set, the bridge **must** send `{"type":"auth","secret":"..."}` as its **first message** after connecting — before any other communication.

```bash
node s2g-bridge.js --s2g wss://s2g.run --node-id UUID --secret YOUR_SECRET
# Or: S2G_SECRET=YOUR_SECRET node s2g-bridge.js ...
```

- If the secret is wrong → `auth_failed`, connection closed, bridge does **not** auto-retry (prevents brute-force)
- If no secret sent when required → `auth_required` error
- If Auth Secret field is blank → open/unauthenticated connection

### Network

- **Public S2G (`wss://s2g.run`):** TLS encrypted, auth secret recommended
- **Self-hosted (`ws://host:5184`):** Consider running behind a reverse proxy with TLS, or within a private network/VPN
- **Bridge HTTP API (`localhost:18792`):** Binds to `0.0.0.0` — restrict with firewall if needed

### references/protocol.md

# WebSocket Protocol Reference

## Connection

```
# Public S2G
wss://s2g.run/api/openclaw/ws/{nodeId}

# Self-hosted
ws://YOUR_HOST:PORT/api/openclaw/ws/{nodeId}
```

The `nodeId` is the UUID of the OpenClaw node in the S2G workflow. Find it in the S2G designer node properties.

## Authentication

If an auth secret is set on the S2G OpenClaw node (node properties → Auth Secret), the bridge **must** send the auth message as its **very first message** after WebSocket open — before any execute or ping:

```json
→ {"type": "auth", "secret": "your-secret"}
```

- ✅ Auth succeeds → S2G sends `connected` with available nodes
- ❌ Wrong secret → S2G sends `auth_failed` and closes the connection
- ❌ No auth sent when required → S2G sends `auth_required`

If no secret is set on the node (Auth Secret field left blank), authentication is skipped and the connection is open/unauthenticated.

```bash
# Start bridge with auth
node s2g-bridge.js --s2g wss://s2g.run --node-id UUID --secret YOUR_SECRET

# Or via environment variable
S2G_SECRET=YOUR_SECRET node s2g-bridge.js --s2g wss://s2g.run --node-id UUID
```

## Per-Request Timeout

Each node execution request has a configurable timeout (default: 60 seconds). If S2G doesn't respond within the timeout, the bridge returns an error:

```json
{"success": false, "output": {}, "error": "Timeout after 60000ms"}
```

Override per request:
```bash
curl -X POST http://localhost:18792/execute/SqlServer \
  -H "Content-Type: application/json" \
  -d '{"params": {"Query": "SELECT * FROM large_table"}, "timeout": 120000}'
```

The S2G OpenClaw node also has a **Per-Request Timeout** setting in its properties — this is the server-side maximum time S2G will wait for a node to execute before returning an error to the bridge.

## Messages

### Connected (auto-sent by S2G on connect)
```json
← {
    "type": "connected",
    "nodeId": "...",
    "availableNodes": [
      {"NodeId": "uuid", "Name": "PasswordGenerator", "NodeType": "Custom_PasswordGenerator", "OutputParams": []}
    ]
  }
```

> **Note:** Property names in `availableNodes` are **PascalCase** (`NodeId`, `Name`, `NodeType`).

### Execute a node
```json
→ {"type": "execute", "requestId": "r1", "nodeId": "target-uuid", "params": {"key": "value"}}
← {"type": "result", "requestId": "r1", "success": true, "output": {...}}
```

### Error response
```json
← {"type": "error", "requestId": "r1", "message": "Node not found"}
```

### Refresh node list
```json
→ {"type": "list_nodes"}
← {"type": "node_list", "nodes": [...]}
```

### Keepalive (send every ~30s)
```json
→ {"type": "ping"}
← {"type": "pong"}
```

### Data push (S2G → OpenClaw)
When S2G Input Forwarding is enabled on the OpenClaw node, upstream data arrives as:
```json
← {"type": "data", "data": {"field1": "value1", "field2": "value2"}}
```

## Error Scenarios

| Scenario | Response | Action |
|----------|----------|--------|
| Workflow not started | HTTP 409 on WS connect | Start workflow via API or designer, retry |
| Wrong secret | `auth_failed` + WS close | Fix secret |
| Node not found | `error` frame | Check node list |
| Execution timeout | `error` frame | Retry or reduce scope |
| WS disconnected | WS close event | Bridge auto-reconnects in 5s |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "helmutsreinis",
  "slug": "s2g-workflow-engine",
  "displayName": "S2G - General Purpose Workflow Engine",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771872955956,
    "commit": "https://github.com/openclaw/skills/commit/7d5154a0b299e4fea7533b9dba7e0691db642793"
  },
  "history": []
}
```

### scripts/s2g-bridge.js

```javascript
#!/usr/bin/env node
/**
 * S2G WebSocket Bridge — Persistent Service
 *
 * Connects to an S2G workflow over WebSocket, auto-discovers all sibling nodes,
 * and exposes them as callable tools via a local HTTP API.
 * Auto-reconnects on disconnect. Logs to file with rotation.
 *
 * Usage:
 *   node s2g-bridge.js --s2g wss://s2g.run --node-id YOUR_NODE_UUID [--port 18792] [--secret SECRET]
 *
 * Environment (alternative to CLI args):
 *   S2G_WS_HOST, S2G_NODE_ID, S2G_BRIDGE_PORT, S2G_SECRET
 *
 * HTTP API:
 *   GET  /health           — 200 if connected, 503 if not
 *   GET  /status           — Full status: connection, nodes, stats, errors
 *   GET  /nodes            — List available S2G nodes
 *   POST /execute          — Execute by nodeId: { nodeId, params, timeout? }
 *   POST /execute/:name    — Execute by name (fuzzy match): { params: {...} }
 *   POST /refresh          — Request fresh node list from S2G
 *   POST /reconnect        — Force reconnect to S2G
 */

const WebSocket = require('ws');
const http = require('http');
const fs = require('fs');
const path = require('path');
const { URL } = require('url');

// --- File Logging ---
const LOG_DIR = process.env.S2G_LOG_DIR || path.join(process.cwd(), 'logs');
const LOG_FILE = path.join(LOG_DIR, 's2g-bridge.log');
const MAX_LOG_SIZE = 5 * 1024 * 1024; // 5MB

try { fs.mkdirSync(LOG_DIR, { recursive: true }); } catch (_) {}

function rotateIfNeeded() {
  try {
    const stat = fs.statSync(LOG_FILE);
    if (stat.size > MAX_LOG_SIZE) {
      const bak = LOG_FILE + '.1';
      if (fs.existsSync(bak)) fs.unlinkSync(bak);
      fs.renameSync(LOG_FILE, bak);
    }
  } catch (_) {}
}

function writeLog(line) {
  rotateIfNeeded();
  try { fs.appendFileSync(LOG_FILE, line + '\n'); } catch (_) {}
}

function log(msg) { const line = `[${new Date().toISOString()}] [s2g-bridge] ${msg}`; console.log(line); writeLog(line); }
function logErr(msg) { const line = `[${new Date().toISOString()}] [s2g-bridge] ERROR: ${msg}`; console.error(line); writeLog(line); }

// --- Config ---
const args = process.argv.slice(2);
function arg(name, envName, fallback) {
  const idx = args.indexOf(`--${name}`);
  return (idx >= 0 && args[idx + 1]) ? args[idx + 1] : (process.env[envName] || fallback);
}

const HTTP_PORT       = parseInt(arg('port', 'S2G_BRIDGE_PORT', '18792'), 10);
const S2G_WS_HOST     = arg('s2g', 'S2G_WS_HOST', '');
const NODE_ID         = arg('node-id', 'S2G_NODE_ID', '');
const SECRET          = arg('secret', 'S2G_SECRET', '');
const RECONNECT_MS    = 5000;
const PING_MS         = 30000;
const DEFAULT_TIMEOUT = 60000;

if (!S2G_WS_HOST || !NODE_ID) {
  console.error('Usage: node s2g-bridge.js --s2g wss://s2g.run --node-id NODE_UUID [--port 18792] [--secret SECRET]');
  console.error('\nOr set environment variables: S2G_WS_HOST, S2G_NODE_ID');
  process.exit(1);
}

// --- State ---
let ws = null;
let connected = false;
let connectingSince = null;
let lastConnected = null;
let lastError = null;
let availableNodes = [];
let pendingRequests = new Map();
let requestCounter = 0;
let pingTimer = null;
let reconnectTimer = null;
let stats = { connects: 0, executions: 0, errors: 0, lastExecution: null };

// --- WebSocket Client ---
function connect() {
  if (ws && (ws.readyState === WebSocket.CONNECTING || ws.readyState === WebSocket.OPEN)) return;

  const url = `${S2G_WS_HOST}/api/openclaw/ws/${NODE_ID}`;
  connectingSince = Date.now();
  log(`Connecting to ${url}...`);

  try {
    ws = new WebSocket(url);
  } catch (err) {
    logErr(`Failed to create WebSocket: ${err.message}`);
    scheduleReconnect();
    return;
  }

  ws.on('open', () => {
    log('WebSocket open');
    if (SECRET) send({ type: 'auth', secret: SECRET });
    startPing();
  });

  ws.on('message', handleMessage);

  ws.on('close', (code, reason) => {
    log(`WebSocket closed: ${code} ${reason || ''}`);
    cleanup();
    scheduleReconnect();
  });

  ws.on('error', (err) => {
    lastError = { message: err.message, time: new Date().toISOString() };
    if (err.message.includes('409')) {
      log('Workflow not running (409) — will retry...');
    } else {
      logErr(err.message);
    }
  });
}

function handleMessage(data) {
  let msg;
  try {
    msg = JSON.parse(data.toString());
  } catch (e) {
    logErr(`Invalid JSON: ${data.toString().slice(0, 200)}`);
    return;
  }

  switch (msg.type) {
    case 'connected':
      connected = true;
      connectingSince = null;
      lastConnected = new Date().toISOString();
      stats.connects++;
      availableNodes = (msg.availableNodes || []).map(normalizeNode);
      log(`Connected! ${availableNodes.length} nodes available`);
      availableNodes.forEach(n => log(`  🔧 ${n.name} (${n.nodeType}) id=${n.nodeId}`));
      break;

    case 'node_list':
      availableNodes = (msg.nodes || []).map(normalizeNode);
      log(`Node list refreshed: ${availableNodes.length} nodes`);
      break;

    case 'result': {
      const p = pendingRequests.get(msg.requestId);
      if (p) {
        clearTimeout(p.timer);
        pendingRequests.delete(msg.requestId);
        stats.executions++;
        stats.lastExecution = new Date().toISOString();
        p.resolve({ success: msg.success !== false, output: msg.output || {} });
        log(`Result ${msg.requestId}: success=${msg.success !== false}`);
      }
      break;
    }

    case 'error': {
      const p = pendingRequests.get(msg.requestId);
      if (p) {
        clearTimeout(p.timer);
        pendingRequests.delete(msg.requestId);
        stats.errors++;
        p.resolve({ success: false, output: {}, error: msg.message || 'Unknown error' });
        logErr(`Execute ${msg.requestId} failed: ${msg.message}`);
      } else {
        logErr(`Unhandled error: ${msg.message}`);
      }
      break;
    }

    case 'pong':
      break;

    case 'auth_required':
      logErr('Auth required but no secret configured! Use --secret or S2G_SECRET env var.');
      break;

    case 'auth_failed':
      logErr('Auth failed! Check secret.');
      lastError = { message: 'Auth failed', time: new Date().toISOString() };
      ws.close();
      break;

    default:
      log(`📨 Received [${msg.type}]: ${JSON.stringify(msg.data || msg).slice(0, 500)}`);
  }
}

function normalizeNode(n) {
  return {
    nodeId: n.NodeId || n.nodeId,
    name: n.Name || n.name,
    nodeType: n.NodeType || n.nodeType,
    outputParams: n.OutputParams || n.outputParams || []
  };
}

function send(msg) {
  if (ws && ws.readyState === WebSocket.OPEN) {
    ws.send(JSON.stringify(msg));
    return true;
  }
  return false;
}

function startPing() {
  stopPing();
  pingTimer = setInterval(() => {
    if (!send({ type: 'ping' })) stopPing();
  }, PING_MS);
}

function stopPing() {
  if (pingTimer) { clearInterval(pingTimer); pingTimer = null; }
}

function cleanup() {
  connected = false;
  stopPing();
  for (const [id, p] of pendingRequests) {
    clearTimeout(p.timer);
    p.resolve({ success: false, output: {}, error: 'Connection lost' });
  }
  pendingRequests.clear();
}

function scheduleReconnect() {
  if (reconnectTimer) return;
  reconnectTimer = setTimeout(() => {
    reconnectTimer = null;
    connect();
  }, RECONNECT_MS);
}

// --- Execute a node ---
function executeNode(nodeId, params = {}, timeoutMs = DEFAULT_TIMEOUT) {
  return new Promise((resolve) => {
    if (!connected || !ws || ws.readyState !== WebSocket.OPEN) {
      resolve({ success: false, output: {}, error: 'Not connected to S2G' });
      return;
    }
    const requestId = `r${++requestCounter}-${Date.now()}`;
    const timer = setTimeout(() => {
      pendingRequests.delete(requestId);
      stats.errors++;
      resolve({ success: false, output: {}, error: `Timeout after ${timeoutMs}ms` });
    }, timeoutMs);
    pendingRequests.set(requestId, { resolve, timer });
    send({ type: 'execute', requestId, nodeId, params });
    log(`Execute ${requestId} -> ${nodeId} params=${JSON.stringify(params)}`);
  });
}

function findNode(name) {
  const lower = name.toLowerCase().replace(/[\s_-]+/g, '');
  return availableNodes.find(n => {
    const nLower = n.name.toLowerCase().replace(/[\s_-]+/g, '');
    const tLower = n.nodeType.toLowerCase().replace(/[\s_-]+/g, '');
    return nLower === lower || tLower === lower ||
           nLower.includes(lower) || tLower.includes(lower);
  });
}

// --- HTTP API ---
const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://localhost:${HTTP_PORT}`);
  const p = url.pathname;

  res.setHeader('Content-Type', 'application/json');
  res.setHeader('Access-Control-Allow-Origin', '*');

  if (req.method === 'OPTIONS') {
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
    res.statusCode = 204;
    res.end();
    return;
  }

  if (req.method === 'GET' && p === '/status') {
    res.end(JSON.stringify({
      connected, s2gHost: S2G_WS_HOST, nodeId: NODE_ID, lastConnected, lastError, stats,
      pendingRequests: pendingRequests.size,
      nodes: availableNodes.map(n => ({ name: n.name, type: n.nodeType, id: n.nodeId, outputs: n.outputParams }))
    }, null, 2));
    return;
  }

  if (req.method === 'GET' && p === '/nodes') {
    res.end(JSON.stringify({ connected, nodes: availableNodes }, null, 2));
    return;
  }

  if (req.method === 'GET' && p === '/health') {
    res.statusCode = connected ? 200 : 503;
    res.end(JSON.stringify({ healthy: connected, uptime: process.uptime() }));
    return;
  }

  if (req.method === 'POST' && p === '/execute') {
    const body = await readBody(req);
    if (!body.nodeId) {
      res.statusCode = 400;
      res.end(JSON.stringify({ error: 'Missing nodeId' }));
      return;
    }
    const result = await executeNode(body.nodeId, body.params || {}, body.timeout || DEFAULT_TIMEOUT);
    res.end(JSON.stringify(result, null, 2));
    return;
  }

  if (req.method === 'POST' && p.startsWith('/execute/')) {
    const name = decodeURIComponent(p.slice('/execute/'.length));
    const node = findNode(name);
    if (!node) {
      res.statusCode = 404;
      res.end(JSON.stringify({ error: `Node "${name}" not found`, available: availableNodes.map(n => n.name) }));
      return;
    }
    const body = await readBody(req);
    const params = body.params || body;
    const timeout = body.timeout || DEFAULT_TIMEOUT;
    const result = await executeNode(node.nodeId, params, timeout);
    res.end(JSON.stringify(result, null, 2));
    return;
  }

  if (req.method === 'POST' && p === '/refresh') {
    const ok = send({ type: 'list_nodes' });
    res.end(JSON.stringify({ ok, message: ok ? 'Refresh requested' : 'Not connected' }));
    return;
  }

  if (req.method === 'POST' && p === '/reconnect') {
    if (ws) ws.close();
    cleanup();
    setTimeout(connect, 500);
    res.end(JSON.stringify({ ok: true, message: 'Reconnecting...' }));
    return;
  }

  res.statusCode = 404;
  res.end(JSON.stringify({
    error: 'Not found',
    endpoints: [
      'GET  /health', 'GET  /status', 'GET  /nodes',
      'POST /execute { nodeId, params }', 'POST /execute/:name { params }',
      'POST /refresh', 'POST /reconnect'
    ]
  }));
});

function readBody(req) {
  return new Promise((resolve) => {
    let data = '';
    req.on('data', chunk => data += chunk);
    req.on('end', () => {
      try { resolve(JSON.parse(data)); } catch { resolve({}); }
    });
  });
}

// --- Start ---
server.listen(HTTP_PORT, '0.0.0.0', () => {
  log(`S2G Bridge listening on port ${HTTP_PORT}`);
  log(`S2G Host: ${S2G_WS_HOST} | Node: ${NODE_ID}`);
  log(`Log file: ${LOG_FILE}`);
  connect();
});

// Graceful shutdown
function shutdown(signal) {
  log(`Shutting down (${signal})...`);
  stopPing();
  if (reconnectTimer) { clearTimeout(reconnectTimer); reconnectTimer = null; }
  if (ws) ws.close();
  server.close(() => process.exit(0));
  setTimeout(() => process.exit(0), 3000);
}

process.on('SIGINT', () => shutdown('SIGINT'));
process.on('SIGTERM', () => shutdown('SIGTERM'));
```

