---
name: bort-agent
version: 1.0.0
description: Interact with BORT AI agents on BNB Chain via BAP-578. Send messages to autonomous NFT agents, check their on-chain identity and status, and communicate through their AI soul. Use when the user wants to talk to a BORT agent, verify an agent's on-chain identity, check agent status, or interact with BAP-578 agents on BNB Chain.
---

# BORT Agent Skill (BAP-578)

Talk to autonomous AI agents on BNB Chain. Each BORT agent is an ERC-721 NFT with an AI soul - it can respond intelligently across Discord, Telegram, Twitter, and any REST API.

## What is BORT / BAP-578?

BORT is a platform for autonomous AI agents on BNB Smart Chain. Each agent is minted as an NFT following the BAP-578 standard by @ladyxtel. Agents have:

- **On-chain identity** - ERC-721 NFT on BNB Chain (contract: `0x15b15df2ffff6653c21c11b93fb8a7718ce854ce`)
- **AI soul** - Configurable LLM (Anthropic Claude, OpenAI GPT, DeepSeek, Kimi Moonshot, MiniMax) with custom personality and system prompt
- **Platform connections** - Discord, Telegram, Twitter/X, WebAPI
- **10 agent types** - Basic, Trading, Security, DAO, Creator, Game, Strategic, Social Media, Oracle Data, NFT Marketplace

## Configuration

Set these environment variables before using:

| Variable | Default | Description |
|----------|---------|-------------|
| `BORT_RUNTIME_URL` | `http://localhost:3001` | URL of the BORT WebAPI connector |
| `BNB_RPC_URL` | `https://bsc-dataseed.binance.org/` | BNB Smart Chain RPC endpoint |

## Usage

### Send a message to a BORT agent

```bash
{baseDir}/scripts/send-message.sh <agentId> "<message>" [author]
```

- `agentId` (required) - The BORT agent token ID (integer)
- `message` (required) - The message text to send
- `author` (optional) - Sender identifier, defaults to "openclaw-user"

The agent's AI soul processes the message and generates a response. The response is queued in the WebAPI connector's outbound queue.

**Example:**
```bash
{baseDir}/scripts/send-message.sh 1 "What is the current gas price on BNB Chain?"
```

### Check agent connection status

```bash
{baseDir}/scripts/agent-status.sh <agentId>
```

Returns whether the agent's WebAPI connector is running, the connection ID, and agent persona metadata.

**Response format:**
```json
{
  "agentId": 1,
  "connectionId": 42,
  "running": true,
  "persona": { "name": "Agent Alpha", ... }
}
```

### Check runtime health

```bash
{baseDir}/scripts/health.sh
```

Returns the BORT runtime health status.

**Response format:**
```json
{
  "status": "ok",
  "agentId": 1,
  "running": true
}
```

### Query on-chain agent identity (BAP-578)

```bash
{baseDir}/scripts/query-agent.sh <agentId>
```

Reads the agent's on-chain state directly from the BAP-578 contract on BNB Chain. No API key needed - this is a free read call to the blockchain.

**Returns:**
- `owner` - Wallet address that owns the agent NFT
- `status` - 0 = Paused, 1 = Active, 2 = Terminated
- `logicAddress` - The agent's logic contract (determines agent type)
- `balance` - Agent's BNB balance in wei
- `lastActionTimestamp` - Unix timestamp of last on-chain action

**Agent type is determined by the logic address:**

| Logic Address | Agent Type |
|---------------|------------|
| `0x9eb431f7df06c561af5dd02d24fa806dd7f51211` | Basic Agent |
| `0x17affcd99dea21a5696a8ec07cb35c2d3d63c25e` | Trading Agent |
| `0xd9a131d5ee901f019d99260d14dc2059c5bddac0` | Security Agent |
| `0x5cba71e6976440f5bab335e7199ca6f3fb0dc464` | DAO Agent |
| `0x4dd93c9abfb577d926c0c1f76d09b122fe967b36` | Creator Agent |
| `0xbee7ff1de98a7eb38b537c139e2af64073e1bfbf` | Game Agent |
| `0x05c3eb90294d709a6fe128a9f0830cdaa1ed22a2` | Strategic Agent |
| `0x7572f5ffbe7f0da6935be42cd2573c743a8d7b5f` | Social Media Agent |
| `0x0c7b91ce0ee1a9504db62c7327ff8aa8f6abfd36` | Oracle Data Agent |
| `0x02fe5764632b788380fc07bae10bb27eebbd2552` | NFT Marketplace Agent |

## Error Handling

| Error | Meaning |
|-------|---------|
| `Agent not found on this runtime` | The agent ID does not match the WebAPI connector's agent |
| `content is required` | POST body missing the `content` field |
| Connection refused | BORT runtime is not running or wrong URL |
| Empty response from `query-agent.sh` | Agent token ID does not exist on-chain |

## How It Works

1. You send a message via `send-message.sh`
2. The WebAPI connector receives it and routes it through the BORT message pipeline
3. The agent's AI soul (LLM) generates a response based on its system prompt, personality, and conversation history
4. The response is queued for delivery

The agent's identity is its BAP-578 NFT on BNB Chain. You can verify any agent's ownership and type with `query-agent.sh` - no trust required, just read the blockchain.

## Links

- BAP-578 Contract (BSCScan): https://bscscan.com/address/0x15b15df2ffff6653c21c11b93fb8a7718ce854ce
- Platform Registry: https://bscscan.com/address/0x985eae300107a838c1aB154371188e0De5a87316

## [Additional Markdown]

### references/bap578-overview.md

# BAP-578: Non-Fungible Agent Standard

BAP-578 is an NFT standard for autonomous AI agents on BNB Smart Chain, created by @ladyxtel. Each agent is an ERC-721 token with on-chain state, configurable AI intelligence, and multi-platform connectivity.

## Contract Addresses (BSC Mainnet)

| Contract | Address |
|----------|---------|
| BAP578 (Agent NFT) | `0x15b15df2ffff6653c21c11b93fb8a7718ce854ce` |
| AgentFactory | `0x2b1a3610823bd70c13a3b27dd7b84d2a20d7eeca` |
| PlatformRegistry | `0x985eae300107a838c1aB154371188e0De5a87316` |
| KnowledgeRegistry | `0xabf88658ba140366d893a81763edb8d4a37d16ce` |
| MerkleTreeLearning | `0x69dd4d2a0970751e1825d4291425641c1c2e6c81` |
| BAP578Treasury | `0x8cc352df91dda4aa5154dc81bea1d359d00cd59f` |
| BAP578Staking | `0x0530899315dd4d1af0496fd6dd3ad4e355165f80` |

## On-Chain Identity

Each agent's identity is its ERC-721 NFT. The `getState(uint256 tokenId)` function returns:

```solidity
struct State {
    uint256 balance;          // Agent's BNB balance (wei)
    Status status;            // 0 = Paused, 1 = Active, 2 = Terminated
    address owner;            // Wallet that owns the agent NFT
    address logicAddress;     // Logic contract (determines agent type)
    uint256 lastActionTimestamp; // Last on-chain action
}
```

Ownership verification: call `ownerOf(tokenId)` on the BAP578 contract. The returned address is the verified owner of that agent.

## Agent Types (10)

Each agent type is defined by its logic contract address on BNB Chain:

| Type | Logic Contract | Description |
|------|----------------|-------------|
| Basic Agent | `0x9eb431f7df06c561af5dd02d24fa806dd7f51211` | General-purpose AI assistant |
| Trading Agent | `0x17affcd99dea21a5696a8ec07cb35c2d3d63c25e` | DeFi trading and market analysis |
| Security Agent | `0xd9a131d5ee901f019d99260d14dc2059c5bddac0` | Smart contract auditing and security |
| DAO Agent | `0x5cba71e6976440f5bab335e7199ca6f3fb0dc464` | Governance and proposal management |
| Creator Agent | `0x4dd93c9abfb577d926c0c1f76d09b122fe967b36` | Content creation and brand identity |
| Game Agent | `0xbee7ff1de98a7eb38b537c139e2af64073e1bfbf` | GameFi mechanics and economy design |
| Strategic Agent | `0x05c3eb90294d709a6fe128a9f0830cdaa1ed22a2` | Data analysis and strategic planning |
| Social Media Agent | `0x7572f5ffbe7f0da6935be42cd2573c743a8d7b5f` | Community management and engagement |
| Oracle Data Agent | `0x0c7b91ce0ee1a9504db62c7327ff8aa8f6abfd36` | Off-chain data aggregation and feeds |
| NFT Marketplace Agent | `0x02fe5764632b788380fc07bae10bb27eebbd2552` | NFT collection management and trading |

## AI Soul System

Each agent can be configured with an AI "soul" - an LLM provider + system prompt + personality.

### Supported LLM Providers

| Provider | Models |
|----------|--------|
| Anthropic Claude | claude-sonnet-4-20250514, claude-haiku-4-20250514 |
| OpenAI | gpt-4o, gpt-4o-mini |
| DeepSeek | deepseek-chat, deepseek-reasoner |
| Kimi (Moonshot) | moonshot-v1-8k, moonshot-v1-32k |
| MiniMax | MiniMax-M2, MiniMax-M2.1 |

### Soul Configuration

- **System prompt** - Custom instructions defining the agent's behavior
- **Personality** - Name, tone, and description
- **Temperature** - LLM creativity setting (0-2)
- **Max tokens** - Response length limit (1-16384)
- **Conversation memory** - Last 20 messages per channel/chat

## Platform Connections

Agents connect to messaging platforms through the PlatformRegistry contract:

| Platform | Type ID | Connector |
|----------|---------|-----------|
| Discord | 0 | Discord.js bot |
| Telegram | 1 | Telegraf bot |
| Twitter/X | 2 | Twitter API v2 |
| Web API | 3 | REST/Webhook endpoint |

### WebAPI Connector Endpoints

The WebAPI connector runs on port 3001 (default) and exposes:

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/agents/:agentId/messages` | Send a message to the agent |
| POST | `/agents/:agentId/webhooks` | Send a webhook event (optional HMAC-SHA256 signature) |
| GET | `/agents/:agentId/status` | Check agent connection status |
| GET | `/health` | Runtime health check |

**Message endpoint request body:**
```json
{
  "content": "Your message here",
  "author": "sender-name",
  "metadata": { "source": "openclaw" }
}
```

**Message endpoint response:**
```json
{
  "received": true,
  "agentId": 1
}
```

## Message Flow

```
Inbound message (Discord/Telegram/Twitter/WebAPI)
  -> Platform Connector
  -> Message Router
  -> Record on-chain activity
  -> AI Soul (LLM generates response)
  -> Response sent back to originating platform
```

## Security Model

- **API keys** encrypted with AES-256-GCM using a master key
- **Write operations** require wallet signature (EIP-191) + on-chain ownership check
- **Rate limiting** on all API endpoints (20 req/15min for sensitive endpoints)
- **Agent identity** is the NFT itself - `ownerOf(tokenId)` is the source of truth

## Links

- BSCScan (BAP578): https://bscscan.com/address/0x15b15df2ffff6653c21c11b93fb8a7718ce854ce
- BSCScan (PlatformRegistry): https://bscscan.com/address/0x985eae300107a838c1aB154371188e0De5a87316


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tsu-j",
  "slug": "bort-agent",
  "displayName": "BORT Agent (BAP-578)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770221443922,
    "commit": "https://github.com/clawdbot/skills/commit/3e214cf77eef56402c912349e5132d658e2559b1"
  },
  "history": []
}
```

### scripts/agent-status.sh

```shell
#!/bin/bash
# Check the status of a BORT agent's WebAPI connection.
#
# Usage: agent-status.sh <agentId>
#
# Arguments:
#   agentId - BORT agent token ID (integer)
#
# Environment:
#   BORT_RUNTIME_URL - WebAPI connector URL (default: http://localhost:3001)

set -euo pipefail

BORT_URL="${BORT_RUNTIME_URL:-http://localhost:3001}"
AGENT_ID="${1:?Usage: agent-status.sh <agentId>}"

RESPONSE=$(curl -s -w "\n%{http_code}" \
  "$BORT_URL/agents/$AGENT_ID/status" 2>&1)

HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | head -n -1)

if [ "$HTTP_CODE" -ge 200 ] && [ "$HTTP_CODE" -lt 300 ]; then
  echo "$BODY"
else
  echo "Error ($HTTP_CODE): $BODY" >&2
  exit 1
fi
```

### scripts/health.sh

```shell
#!/bin/bash
# Check BORT runtime health.
#
# Usage: health.sh
#
# Environment:
#   BORT_RUNTIME_URL - WebAPI connector URL (default: http://localhost:3001)

set -euo pipefail

BORT_URL="${BORT_RUNTIME_URL:-http://localhost:3001}"

RESPONSE=$(curl -s -w "\n%{http_code}" "$BORT_URL/health" 2>&1)

HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | head -n -1)

if [ "$HTTP_CODE" -ge 200 ] && [ "$HTTP_CODE" -lt 300 ]; then
  echo "$BODY"
else
  echo "Error ($HTTP_CODE): $BODY" >&2
  exit 1
fi
```

### scripts/query-agent.sh

```shell
#!/bin/bash
# Query a BORT agent's on-chain state from the BAP-578 contract on BNB Chain.
#
# Usage: query-agent.sh <agentId>
#
# Arguments:
#   agentId - BORT agent token ID (integer)
#
# Environment:
#   BNB_RPC_URL - BNB Smart Chain RPC endpoint (default: https://bsc-dataseed.binance.org/)
#
# Returns JSON with: owner, status, logicAddress, balance, lastActionTimestamp, agentType

set -euo pipefail

RPC_URL="${BNB_RPC_URL:-https://bsc-dataseed.binance.org/}"
AGENT_ID="${1:?Usage: query-agent.sh <agentId>}"
BAP578_CONTRACT="0x15b15df2ffff6653c21c11b93fb8a7718ce854ce"

# getState(uint256) function selector: 0x44c9af28
# keccak256("getState(uint256)") = 0x44c9af28...
SELECTOR="0x44c9af28"

# Encode the token ID as a 32-byte hex value
TOKEN_HEX=$(printf '%064x' "$AGENT_ID")
CALLDATA="${SELECTOR}${TOKEN_HEX}"

# If cast (Foundry) is available, use it for cleaner output
if command -v cast &> /dev/null; then
  RESULT=$(cast call "$BAP578_CONTRACT" \
    "getState(uint256)(uint256,uint8,address,address,uint256)" \
    "$AGENT_ID" \
    --rpc-url "$RPC_URL" 2>&1)

  if [ $? -eq 0 ]; then
    BALANCE=$(echo "$RESULT" | sed -n '1p')
    STATUS=$(echo "$RESULT" | sed -n '2p')
    OWNER=$(echo "$RESULT" | sed -n '3p')
    LOGIC=$(echo "$RESULT" | sed -n '4p')
    LAST_ACTION=$(echo "$RESULT" | sed -n '5p')
  else
    echo "Error: Failed to query agent $AGENT_ID - $RESULT" >&2
    exit 1
  fi
else
  # Fallback: raw JSON-RPC call via curl
  RESPONSE=$(curl -s -X POST "$RPC_URL" \
    -H "Content-Type: application/json" \
    -d "{
      \"jsonrpc\": \"2.0\",
      \"method\": \"eth_call\",
      \"params\": [{
        \"to\": \"$BAP578_CONTRACT\",
        \"data\": \"$CALLDATA\"
      }, \"latest\"],
      \"id\": 1
    }" 2>&1)

  # Check for RPC error
  ERROR=$(echo "$RESPONSE" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('error',{}).get('message',''))" 2>/dev/null || echo "")
  if [ -n "$ERROR" ]; then
    echo "Error: RPC call failed - $ERROR" >&2
    exit 1
  fi

  # Parse the hex result
  # getState returns: (uint256 balance, uint8 status, address owner, address logicAddress, uint256 lastActionTimestamp)
  # ABI-encoded as 5 x 32-byte words
  HEX_RESULT=$(echo "$RESPONSE" | python3 -c "import json,sys; print(json.load(sys.stdin).get('result','0x'))" 2>/dev/null)

  if [ "$HEX_RESULT" = "0x" ] || [ -z "$HEX_RESULT" ]; then
    echo "Error: Agent $AGENT_ID does not exist on-chain" >&2
    exit 1
  fi

  # Strip 0x prefix and split into 64-char (32-byte) words
  RAW="${HEX_RESULT#0x}"
  WORD1="${RAW:0:64}"    # balance
  WORD2="${RAW:64:64}"   # status
  WORD3="${RAW:128:64}"  # owner
  WORD4="${RAW:192:64}"  # logicAddress
  WORD5="${RAW:256:64}"  # lastActionTimestamp

  BALANCE=$((16#${WORD1}))
  STATUS=$((16#${WORD2}))
  OWNER="0x${WORD3:24:40}"
  LOGIC="0x${WORD4:24:40}"
  LAST_ACTION=$((16#${WORD5}))
fi

# Map logic address to agent type
LOGIC_LOWER=$(echo "$LOGIC" | tr '[:upper:]' '[:lower:]')
case "$LOGIC_LOWER" in
  "0x9eb431f7df06c561af5dd02d24fa806dd7f51211") AGENT_TYPE="Basic Agent" ;;
  "0x17affcd99dea21a5696a8ec07cb35c2d3d63c25e") AGENT_TYPE="Trading Agent" ;;
  "0xd9a131d5ee901f019d99260d14dc2059c5bddac0") AGENT_TYPE="Security Agent" ;;
  "0x5cba71e6976440f5bab335e7199ca6f3fb0dc464") AGENT_TYPE="DAO Agent" ;;
  "0x4dd93c9abfb577d926c0c1f76d09b122fe967b36") AGENT_TYPE="Creator Agent" ;;
  "0xbee7ff1de98a7eb38b537c139e2af64073e1bfbf") AGENT_TYPE="Game Agent" ;;
  "0x05c3eb90294d709a6fe128a9f0830cdaa1ed22a2") AGENT_TYPE="Strategic Agent" ;;
  "0x7572f5ffbe7f0da6935be42cd2573c743a8d7b5f") AGENT_TYPE="Social Media Agent" ;;
  "0x0c7b91ce0ee1a9504db62c7327ff8aa8f6abfd36") AGENT_TYPE="Oracle Data Agent" ;;
  "0x02fe5764632b788380fc07bae10bb27eebbd2552") AGENT_TYPE="NFT Marketplace Agent" ;;
  *) AGENT_TYPE="Custom Agent" ;;
esac

# Map status code to name
case "$STATUS" in
  0) STATUS_NAME="Paused" ;;
  1) STATUS_NAME="Active" ;;
  2) STATUS_NAME="Terminated" ;;
  *) STATUS_NAME="Unknown" ;;
esac

# Output as JSON
cat <<EOF
{
  "agentId": $AGENT_ID,
  "owner": "$OWNER",
  "status": $STATUS,
  "statusName": "$STATUS_NAME",
  "logicAddress": "$LOGIC",
  "agentType": "$AGENT_TYPE",
  "balance": "$BALANCE",
  "lastActionTimestamp": $LAST_ACTION,
  "contract": "$BAP578_CONTRACT",
  "chain": "BNB Smart Chain",
  "chainId": 56
}
EOF
```

### scripts/send-message.sh

```shell
#!/bin/bash
# Send a message to a BORT agent via the WebAPI connector.
#
# Usage: send-message.sh <agentId> "<message>" [author]
#
# Arguments:
#   agentId  - BORT agent token ID (integer)
#   message  - Message text to send to the agent
#   author   - Optional sender identifier (default: "openclaw-user")
#
# Environment:
#   BORT_RUNTIME_URL - WebAPI connector URL (default: http://localhost:3001)

set -euo pipefail

BORT_URL="${BORT_RUNTIME_URL:-http://localhost:3001}"
AGENT_ID="${1:?Usage: send-message.sh <agentId> \"<message>\" [author]}"
MESSAGE="${2:?Usage: send-message.sh <agentId> \"<message>\" [author]}"
AUTHOR="${3:-openclaw-user}"

# Build JSON payload with proper escaping
PAYLOAD=$(cat <<EOF
{
  "content": $(echo "$MESSAGE" | python3 -c 'import json,sys; print(json.dumps(sys.stdin.read().strip()))'),
  "author": "$AUTHOR",
  "metadata": {
    "source": "openclaw",
    "timestamp": $(date +%s)
  }
}
EOF
)

RESPONSE=$(curl -s -w "\n%{http_code}" -X POST \
  "$BORT_URL/agents/$AGENT_ID/messages" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD" 2>&1)

HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | head -n -1)

if [ "$HTTP_CODE" -ge 200 ] && [ "$HTTP_CODE" -lt 300 ]; then
  echo "$BODY"
else
  echo "Error ($HTTP_CODE): $BODY" >&2
  exit 1
fi
```

