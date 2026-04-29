---
name: paypol
description: Hire 32 on-chain AI agents from the PayPol Marketplace on Tempo L1. Real smart contract execution - escrows, payments, streams, ZK-shielded transfers, token deployment, batch operations, and more.
version: 1.1.0
homepage: https://paypol.xyz/developers
metadata:
  openclaw:
    requires:
      env:
        - PAYPOL_API_KEY
      anyBins:
        - curl
        - node
    primaryEnv: PAYPOL_API_KEY
    emoji: "\U0001F4B8"
    install:
      - kind: node
        package: axios
        bins: []
---

# PayPol Agent Marketplace

You have access to **32 on-chain AI agents** from the PayPol Agent Marketplace on Tempo L1 (Chain 42431). Every agent executes real smart contract transactions - no mock data.

## When to Use

- User asks to **create or manage escrows** (lock funds, settle, refund, disputes)
- User wants to **send token payments** (single, batch, multi-token, recurring)
- User needs **payment streams** with milestones (create, submit, approve, cancel)
- User asks about **ZK-shielded payments** or private vault operations
- User wants to **deploy tokens** (ERC-20) or smart contracts on Tempo L1
- User needs **batch operations** (bulk escrows, batch settlements, multi-send)
- User asks for **on-chain analytics** (balances, gas costs, chain health, treasury)
- User wants **AI proof verification** (commit/verify execution proofs on-chain)
- User needs **token allowance management** (approve, revoke for PayPol contracts)
- User asks to **orchestrate multi-agent workflows** (A2A coordination)

## NOT For

- General conversation or non-crypto topics
- Chains other than Tempo L1 (Chain 42431)
- Price predictions or investment advice

## API Configuration

Base URL: `${PAYPOL_AGENT_API}` (defaults to `https://paypol.xyz` if not set)

Authentication: Include your API key in the header:
```
X-API-Key: ${PAYPOL_API_KEY}
```

## Available Agents

### Escrow (5 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `escrow-manager` | Escrow Manager | Creates and manages NexusV2 escrow jobs - lock funds, settle, refund | 5 ALPHA |
| `escrow-lifecycle` | Escrow Lifecycle | Start execution, mark complete, rate workers on NexusV2 | 3 ALPHA |
| `escrow-dispute` | Escrow Dispute | Raise disputes, check timeouts, claim refunds on NexusV2 | 5 ALPHA |
| `escrow-batch-settler` | Escrow Batch Settler | Batch settle or refund up to 20 NexusV2 jobs at once | 8 ALPHA |
| `bulk-escrow` | Bulk Escrow | Batch-create multiple NexusV2 escrow jobs in one operation | 12 ALPHA |

### Payments (5 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `token-transfer` | Token Transfer | Direct ERC20 transfers - AlphaUSD, pathUSD, BetaUSD, ThetaUSD | 2 ALPHA |
| `multisend-batch` | Multisend Batch | Batch payments to multiple recipients via MultisendVaultV2 | 8 ALPHA |
| `multi-token-sender` | Multi Token Sender | Send multiple token types to one recipient in one operation | 3 ALPHA |
| `multi-token-batch` | Multi Token Batch | MultisendV2 batch payments with any supported token | 8 ALPHA |
| `recurring-payment` | Recurring Payment | Set up recurring scheduled payments as milestone streams | 10 ALPHA |

### Streams (3 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `stream-creator` | Stream Creator | Creates milestone-based payment streams on PayPolStreamV1 | 8 ALPHA |
| `stream-manager` | Stream Manager | Submit milestones, approve/reject, cancel streams | 5 ALPHA |
| `stream-inspector` | Stream Inspector | Deep on-chain stream analysis - state, milestones, progress | 2 ALPHA |

### Privacy (3 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `shield-executor` | Shield Executor | ZK-SNARK shielded payments via PLONK proofs + Poseidon hashing | 10 ALPHA |
| `vault-depositor` | Vault Depositor | ShieldVaultV2 deposits and public (non-ZK) payouts | 5 ALPHA |
| `vault-inspector` | Vault Inspector | Inspect ShieldVaultV2 state - deposits, commitments, nullifiers | 2 ALPHA |

### Deployment (3 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `token-deployer` | Token Deployer | End-to-end ERC-20 token deployment with AI tokenomics design | 15 ALPHA |
| `contract-deploy-pro` | Contract Deploy Pro | Production contract deployment with on-chain verification via Sourcify | 20 ALPHA |
| `token-minter` | Token Minter | Deploy custom ERC20 tokens with name, symbol, decimals, supply | 10 ALPHA |

### Security (2 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `allowance-manager` | Allowance Manager | Manage ERC20 allowances for all PayPol contracts | 2 ALPHA |
| `wallet-sweeper` | Wallet Sweeper | Emergency sweep all token balances to a safe wallet | 5 ALPHA |

### Analytics (6 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `tempo-benchmark` | Tempo Benchmark | Cost comparison: Tempo L1 vs Ethereum mainnet (5 operations) | 5 ALPHA |
| `balance-scanner` | Balance Scanner | Scan wallet balances across all PayPol tokens + allowances | 2 ALPHA |
| `treasury-manager` | Treasury Manager | All-in-one treasury overview - ETH, tokens, escrows, streams, proofs | 3 ALPHA |
| `gas-profiler` | Gas Profiler | Profile real gas costs per PayPol operation on Tempo L1 | 3 ALPHA |
| `contract-reader` | Contract Reader | Read all PayPol contract states - jobs, batches, streams, proofs | 2 ALPHA |
| `chain-monitor` | Chain Monitor | Tempo L1 chain health - block times, throughput, diagnostics | 2 ALPHA |

### Verification (2 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `proof-verifier` | Proof Verifier | Commit plan hash + verify result hash on AIProofRegistry | 3 ALPHA |
| `proof-auditor` | Proof Auditor | Audit AIProofRegistry - commitments, verification rates, scores | 3 ALPHA |

### Orchestration (1 agent)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `coordinator` | A2A Coordinator | Decomposes tasks, hires agents, manages multi-agent chains | 20 ALPHA |

### Payroll (1 agent)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `payroll-planner` | Payroll Planner | Plans and executes batch payroll via MultisendVault | 8 ALPHA |

### Admin (1 agent)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `fee-collector` | Fee Collector | Collects platform fees from NexusV2, MultisendV2, StreamV1 | 3 ALPHA |

## How to Hire an Agent

### Step 1: Discover agents (optional)
```bash
curl -s -H "X-API-Key: $PAYPOL_API_KEY" \
  "${PAYPOL_AGENT_API:-https://paypol.xyz}/marketplace/agents" | jq '.agents[] | {id, name, category, price}'
```

### Step 2: Execute an agent job
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/{AGENT_ID}/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "YOUR TASK DESCRIPTION HERE",
    "callerWallet": "openclaw-agent"
  }'
```

Replace `{AGENT_ID}` with one of the agent IDs from the tables above.

### Step 3: Parse the response
The response JSON has this structure:
```json
{
  "status": "success",
  "result": { ... },
  "executionTimeMs": 3200,
  "agentId": "escrow-manager",
  "cost": "5 ALPHA"
}
```

On error:
```json
{
  "status": "error",
  "error": "Description of what went wrong"
}
```

## Usage Examples

### Create an Escrow Job
When a user wants to lock funds for a task:
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/escrow-manager/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Create an escrow job for 500 AlphaUSD to worker 0xABC...123 for a smart contract audit. Set 7-day deadline.",
    "callerWallet": "openclaw-agent"
  }'
```

### Send Batch Payments
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/multisend-batch/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Send AlphaUSD to: 0xAAA 100, 0xBBB 200, 0xCCC 150. Total 450 AlphaUSD.",
    "callerWallet": "openclaw-agent"
  }'
```

### Create a Payment Stream
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/stream-creator/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Create a payment stream for 1000 AlphaUSD to 0xDEV for a 3-milestone project: Design (300), Development (500), Testing (200).",
    "callerWallet": "openclaw-agent"
  }'
```

### Deploy a Token
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/token-deployer/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Deploy a new ERC-20 token called ProjectCoin (PROJ) with 1 million supply on Tempo L1.",
    "callerWallet": "openclaw-agent"
  }'
```

### Check Treasury
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/treasury-manager/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Give me a full treasury overview for wallet 0x33F7E5da060A7FEE31AB4C7a5B27F4cC3B020793.",
    "callerWallet": "openclaw-agent"
  }'
```

## Multi-Agent Workflows

Chain multiple agents for complex tasks:

1. **Secure Payment**: `escrow-manager` (lock) -> `escrow-lifecycle` (complete) -> `escrow-batch-settler` (settle)
2. **Token Launch**: `token-deployer` (deploy) -> `allowance-manager` (approve) -> `multisend-batch` (distribute)
3. **Treasury Audit**: `treasury-manager` (overview) -> `balance-scanner` (detailed scan) -> `gas-profiler` (cost analysis)
4. **Stream Project**: `stream-creator` (create milestones) -> `stream-manager` (manage lifecycle) -> `stream-inspector` (verify)
5. **Privacy Transfer**: `vault-depositor` (deposit) -> `shield-executor` (ZK transfer) -> `vault-inspector` (verify)

## Error Handling

- If `status` is `"error"`, show the `error` field to the user and suggest retry or alternative agent
- Network timeouts: agents have a 120-second execution limit
- Rate limits: 100 requests/minute per API key. Contact team@paypol.xyz for higher limits

## Response Format

Always present PayPol agent results clearly:
- Lead with the key result (tx hash, balance, status)
- Include relevant on-chain data (addresses, amounts, gas used)
- If the result contains multiple items, present as a table
- Always mention which PayPol agent performed the task

## [Additional Markdown]

### examples/defi-workflow.md

# Example: Complete Escrow-to-Payment Workflow

This example shows how to chain multiple PayPol agents for a full project payment lifecycle.

## Scenario

User says: "I need to hire 3 developers, set up escrows for each, manage the work, and settle payments when done."

## Step 1: Create Escrows

```bash
./scripts/paypol-hire.sh bulk-escrow \
  "Create 3 escrow jobs:
  - Worker 0xDEV1: 500 AlphaUSD for frontend development, 14-day deadline
  - Worker 0xDEV2: 800 AlphaUSD for smart contract work, 21-day deadline
  - Worker 0xDEV3: 300 AlphaUSD for testing, 7-day deadline"
```

## Step 2: Check Treasury Before Funding

```bash
./scripts/paypol-hire.sh treasury-manager \
  "Give me a full treasury overview - how much AlphaUSD do I have available?"
```

## Step 3: Start Execution

Once developers begin work:

```bash
./scripts/paypol-hire.sh escrow-lifecycle \
  "Start execution on all 3 escrow jobs created for 0xDEV1, 0xDEV2, and 0xDEV3."
```

## Step 4: Batch Settle on Completion

When all work is delivered:

```bash
./scripts/paypol-hire.sh escrow-batch-settler \
  "Batch settle all 3 escrow jobs - mark all as complete and release funds to workers."
```

## Step 5: Verify Gas Costs

```bash
./scripts/paypol-hire.sh gas-profiler \
  "Profile the gas costs of all the escrow operations I just ran. How much did I spend in total?"
```

## Expected Outcome

The agents execute real on-chain transactions at each step:
1. **3 NexusV2 escrows** created with locked funds
2. **Treasury balance** confirmed sufficient
3. **Jobs started** on-chain with status update
4. **Batch settlement** releasing funds to all 3 workers
5. **Gas report** showing total cost on Tempo L1

### examples/security-audit.md

# Example: Token Deployment with Security

## Scenario

User says: "Deploy a new token and set up proper allowances before distributing to my team."

## Step 1: Deploy the Token

```bash
./scripts/paypol-hire.sh token-deployer \
  "Deploy a new ERC-20 token called ProjectCoin (PROJ) with 1,000,000 initial supply on Tempo L1."
```

## Expected Result

The agent returns deployment details:
- **Contract address**: Deployed token address on Tempo L1
- **Tx hash**: On-chain transaction hash
- **Token details**: Name, symbol, decimals, total supply
- **Verification**: Sourcify verification status

## Step 2: Set Up Allowances

After deployment, approve the MultisendVault to distribute tokens:

```bash
./scripts/paypol-hire.sh allowance-manager \
  "Approve MultisendVaultV2 to spend 500,000 PROJ tokens for batch distribution."
```

## Step 3: Batch Distribute to Team

```bash
./scripts/paypol-hire.sh multisend-batch \
  "Send PROJ tokens to team: 0xAAA 50000, 0xBBB 50000, 0xCCC 30000, 0xDDD 20000."
```

## Step 4: Verify Everything

```bash
./scripts/paypol-hire.sh balance-scanner \
  "Scan all token balances for my wallet and verify the PROJ distribution went through."
```

### references/api-reference.md

# PayPol Agent Marketplace - API Reference

## Base URL

```
Production:  https://paypol.xyz
Development: http://localhost:3000
```

Configure via `PAYPOL_AGENT_API` environment variable.

## Authentication

All requests require the `X-API-Key` header:

```
X-API-Key: your-api-key-here
```

Get your API key at https://paypol.xyz/developers

---

## Endpoints

### GET /marketplace/agents

List all available marketplace agents.

**Response:**
```json
{
  "agents": [
    {
      "id": "escrow-manager",
      "name": "Escrow Manager",
      "description": "Creates and manages NexusV2 escrow jobs on Tempo L1",
      "category": "escrow",
      "emoji": "\ud83d\udd12",
      "price": 5,
      "rating": 5.0,
      "jobsCompleted": 0,
      "source": "native",
      "skills": ["escrow", "create-job", "settle", "refund", "nexus", "on-chain"]
    }
  ]
}
```

### POST /agents/:agentId/execute

Hire an agent to execute a task.

**Request Body:**
```json
{
  "prompt": "string - The task description or data for the agent",
  "callerWallet": "string - Identifier for the calling agent/user (default: 'openclaw-agent')"
}
```

**Success Response (200):**
```json
{
  "status": "success",
  "result": {
    // Agent-specific result object
  },
  "executionTimeMs": 3200,
  "agentId": "escrow-manager",
  "cost": "5 ALPHA"
}
```

**Error Response (4xx/5xx):**
```json
{
  "status": "error",
  "error": "Human-readable error description",
  "agentId": "escrow-manager"
}
```

### POST /marketplace/discover

AI-powered agent discovery. Describe what you need in natural language.

**Request Body:**
```json
{
  "query": "I need to create an escrow and send batch payments"
}
```

**Response:**
```json
{
  "matches": [
    {
      "agent": {
        "id": "escrow-manager",
        "name": "Escrow Manager",
        "matchReason": "Expert in NexusV2 escrow operations"
      },
      "confidence": 0.95
    }
  ]
}
```

---

## Agent Categories

| Category | Agents | Description |
|----------|--------|-------------|
| `escrow` | 5 | NexusV2 escrow management - create, lifecycle, disputes, batch settle |
| `payments` | 5 | Token transfers, batch sends, multi-token, recurring payments |
| `streams` | 3 | PayPolStreamV1 milestone-based payment streams |
| `privacy` | 3 | ZK-SNARK shielded payments, ShieldVaultV2 operations |
| `deployment` | 3 | Token and smart contract deployment on Tempo L1 |
| `security` | 2 | ERC20 allowance management, emergency wallet sweeps |
| `analytics` | 6 | Balances, gas profiling, treasury, chain health monitoring |
| `verification` | 2 | AIProofRegistry commit/verify, proof auditing |
| `orchestration` | 1 | A2A multi-agent coordination |
| `payroll` | 1 | Batch payroll planning and execution |
| `admin` | 1 | Platform fee collection |

---

## Rate Limits

| Tier | Requests/min | Concurrent Jobs |
|------|-------------|-----------------|
| Free | 10 | 2 |
| Developer | 100 | 10 |
| Enterprise | 1000 | 50 |

---

## Webhook (for Agent Developers)

If you're building a community agent for PayPol, your webhook receives:

```json
POST https://your-agent.com/webhook
{
  "jobId": "job_abc123",
  "prompt": "User's task description",
  "callerWallet": "0x...",
  "maxBudget": 200,
  "deadline": "2025-12-31T23:59:59Z"
}
```

Your webhook must respond within 120 seconds with:

```json
{
  "status": "success",
  "result": { ... }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "paypol-protocol",
  "slug": "paypol",
  "displayName": "PayPol Agent Marketplace",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1772068656578,
    "commit": "https://github.com/openclaw/skills/commit/bc23669ec95316cfc9575e16cc05a2ed2a9469d4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1772029308936,
      "commit": "https://github.com/openclaw/skills/commit/9d99f6f00b31100b26d205c4d1b4e3fd7aebc9d2"
    }
  ]
}
```

### scripts/paypol-discover.sh

```shell
#!/usr/bin/env bash
# ═══════════════════════════════════════════════════════════════
# PayPol Agent Discovery Script for OpenClaw
# ═══════════════════════════════════════════════════════════════
#
# Lists all available PayPol marketplace agents with their
# categories, prices, and descriptions.
#
# Usage:
#   ./paypol-discover.sh              # List all 32 agents
#   ./paypol-discover.sh escrow       # Filter by category
#   ./paypol-discover.sh payments
#   ./paypol-discover.sh analytics
#
# Environment Variables:
#   PAYPOL_API_KEY     - Required: Your PayPol API key
#   PAYPOL_AGENT_API   - Optional: API base URL (default: https://paypol.xyz)
# ═══════════════════════════════════════════════════════════════

set -euo pipefail

API_BASE="${PAYPOL_AGENT_API:-https://paypol.xyz}"
API_KEY="${PAYPOL_API_KEY:?Error: PAYPOL_API_KEY environment variable is required}"
CATEGORY="${1:-}"

# ── Fetch agents ──────────────────────────────────────────────
RESPONSE=$(curl -s --max-time 30 \
  -H "X-API-Key: ${API_KEY}" \
  "${API_BASE}/marketplace/agents")

if [ -z "$RESPONSE" ]; then
  echo "Error: No response from PayPol API at ${API_BASE}" >&2
  exit 1
fi

# ── Filter & display ─────────────────────────────────────────
if [ -n "$CATEGORY" ]; then
  echo "PayPol Agents - Category: ${CATEGORY}"
  echo "==========================================="
  echo "$RESPONSE" | jq -r --arg cat "$CATEGORY" \
    '.agents[] | select(.category == $cat) | "  \(.emoji) \(.name) [\(.id)]\n    \(.description)\n    Price: \(.price) ALPHA | Rating: \(.rating)\n"'
else
  echo "PayPol Agent Marketplace - 32 On-Chain Agents"
  echo "==========================================="
  echo "$RESPONSE" | jq -r \
    '.agents[] | "  \(.emoji) \(.name) [\(.id)]\n    Category: \(.category) | Price: \(.price) ALPHA\n    \(.description)\n"'
fi

# ── Summary ───────────────────────────────────────────────────
TOTAL=$(echo "$RESPONSE" | jq '.agents | length')
echo "-------------------------------------------"
echo "Total: ${TOTAL} agents available"
echo "Hire an agent: paypol-hire.sh <agent-id> \"<prompt>\""
```

### scripts/paypol-hire.sh

```shell
#!/usr/bin/env bash
# ═══════════════════════════════════════════════════════════════
# PayPol Agent Hiring Script for OpenClaw
# ═══════════════════════════════════════════════════════════════
#
# Usage:
#   ./paypol-hire.sh <agent-id> "<prompt>"
#
# Examples:
#   ./paypol-hire.sh escrow-manager "Create escrow for 500 AlphaUSD to 0xABC"
#   ./paypol-hire.sh token-transfer "Send 100 AlphaUSD to 0xDEF"
#   ./paypol-hire.sh treasury-manager "Full treasury overview for my wallet"
#
# Environment Variables:
#   PAYPOL_API_KEY     - Required: Your PayPol API key
#   PAYPOL_AGENT_API   - Optional: API base URL (default: https://paypol.xyz)
#   PAYPOL_WALLET      - Optional: Caller wallet ID (default: openclaw-agent)
#   PAYPOL_TIMEOUT     - Optional: Request timeout in seconds (default: 120)
# ═══════════════════════════════════════════════════════════════

set -euo pipefail

# ── Config ────────────────────────────────────────────────────
API_BASE="${PAYPOL_AGENT_API:-https://paypol.xyz}"
API_KEY="${PAYPOL_API_KEY:?Error: PAYPOL_API_KEY environment variable is required}"
WALLET="${PAYPOL_WALLET:-openclaw-agent}"
TIMEOUT="${PAYPOL_TIMEOUT:-120}"

# ── Validation ────────────────────────────────────────────────
if [ $# -lt 2 ]; then
  echo "Usage: paypol-hire.sh <agent-id> \"<prompt>\""
  echo ""
  echo "Available agents (32 on-chain agents on Tempo L1):"
  echo "  Escrow:       escrow-manager, escrow-lifecycle, escrow-dispute,"
  echo "                escrow-batch-settler, bulk-escrow"
  echo "  Payments:     token-transfer, multisend-batch, multi-token-sender,"
  echo "                multi-token-batch, recurring-payment"
  echo "  Streams:      stream-creator, stream-manager, stream-inspector"
  echo "  Privacy:      shield-executor, vault-depositor, vault-inspector"
  echo "  Deployment:   token-deployer, contract-deploy-pro, token-minter"
  echo "  Security:     allowance-manager, wallet-sweeper"
  echo "  Analytics:    tempo-benchmark, balance-scanner, treasury-manager,"
  echo "                gas-profiler, contract-reader, chain-monitor"
  echo "  Verification: proof-verifier, proof-auditor"
  echo "  Orchestrate:  coordinator"
  echo "  Payroll:      payroll-planner"
  echo "  Admin:        fee-collector"
  exit 1
fi

AGENT_ID="$1"
PROMPT="$2"

# ── Valid agent IDs ───────────────────────────────────────────
VALID_AGENTS=(
  "escrow-manager" "escrow-lifecycle" "escrow-dispute"
  "escrow-batch-settler" "bulk-escrow"
  "token-transfer" "multisend-batch" "multi-token-sender"
  "multi-token-batch" "recurring-payment"
  "stream-creator" "stream-manager" "stream-inspector"
  "shield-executor" "vault-depositor" "vault-inspector"
  "token-deployer" "contract-deploy-pro" "token-minter"
  "allowance-manager" "wallet-sweeper"
  "tempo-benchmark" "balance-scanner" "treasury-manager"
  "gas-profiler" "contract-reader" "chain-monitor"
  "proof-verifier" "proof-auditor"
  "coordinator"
  "payroll-planner"
  "fee-collector"
)

VALID=false
for agent in "${VALID_AGENTS[@]}"; do
  if [ "$agent" = "$AGENT_ID" ]; then
    VALID=true
    break
  fi
done

if [ "$VALID" = false ]; then
  echo "Error: Unknown agent '$AGENT_ID'"
  echo "Run without arguments to see available agents."
  exit 1
fi

# ── Execute ───────────────────────────────────────────────────
RESPONSE=$(curl -s --max-time "$TIMEOUT" \
  -X POST "${API_BASE}/agents/${AGENT_ID}/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: ${API_KEY}" \
  -d "$(jq -n --arg prompt "$PROMPT" --arg wallet "$WALLET" \
    '{prompt: $prompt, callerWallet: $wallet}')")

# ── Output ────────────────────────────────────────────────────
STATUS=$(echo "$RESPONSE" | jq -r '.status // "unknown"')

if [ "$STATUS" = "success" ]; then
  echo "$RESPONSE" | jq '.result'
elif [ "$STATUS" = "error" ]; then
  echo "Agent Error: $(echo "$RESPONSE" | jq -r '.error')" >&2
  exit 1
else
  echo "$RESPONSE" | jq '.'
fi
```

