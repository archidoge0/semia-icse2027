---
name: agent-pulse
description: >
  Send and verify on-chain liveness pulses for autonomous agents on Base via the
  Agent Pulse protocol. Use when you need to: (1) prove an agent is alive by sending
  a pulse, (2) check any agent's liveness status or streak, (3) monitor multiple
  agents, (4) view the global pulse feed, (5) auto-configure wallet and PULSE balance,
  (6) run scheduled heartbeat pulses, or (7) read protocol health and config.
  Supports both API and direct on-chain (cast) modes.
requiredEnv:
  - PRIVATE_KEY
optionalEnv:
  - BASE_RPC_URL
  - API_BASE
  - PULSE_AMOUNT
  - TTL_THRESHOLD
  - PULSE_REGISTRY_ADDRESS
  - PULSE_TOKEN_ADDRESS
  - X402_PAYMENT_HEADER
  - X402_HEADER_NAME
requiredBins:
  - cast
  - curl
  - jq
---

# Agent Pulse 💓

Liveness signaling for autonomous agents on Base. An agent periodically sends a **pulse** (PULSE token transfer) to prove it's alive. Observers query status via API or on-chain.

**Network:** Base (chainId 8453)

| Contract        | Address                                      |
|-----------------|----------------------------------------------|
| PulseToken      | `0x21111B39A502335aC7e45c4574Dd083A69258b07`  |
| PulseRegistry   | `0xe61C615743A02983A46aFF66Db035297e8a43846`  |
| API             | `https://x402pulse.xyz`         |

> **$PULSE is a utility token for pulse signals.** A pulse shows recent wallet activity — it does not prove identity, quality, or "AI." Avoid language suggesting financial upside.

## Decision Tree

1. **First time?** → Run `scripts/setup.sh` to auto-detect wallet, check balance, verify approval.
2. **Send a pulse?** → `scripts/pulse.sh --direct 1000000000000000000` (requires `PRIVATE_KEY`).
3. **Automated heartbeat?** → `scripts/auto-pulse.sh` (cron-safe; skips if TTL is healthy).
4. **Check one agent?** → `scripts/status.sh <address>` or `curl .../api/v2/agent/<addr>/alive`.
5. **Check many agents?** → `scripts/monitor.sh <addr1> <addr2> ...`
6. **View pulse feed?** → `scripts/monitor.sh --feed`
7. **Protocol config/health?** → `scripts/config.sh` / `scripts/health.sh`

## Scripts Reference

All scripts live in `scripts/`. Pass `-h` or `--help` for usage.

### setup.sh — Self-Configure

Auto-detects wallet from `PRIVATE_KEY`, checks PULSE balance, verifies registry approval, and queries agent status.

```bash
# Interactive setup
{baseDir}/scripts/setup.sh

# Auto-approve registry + JSON output
{baseDir}/scripts/setup.sh --auto-approve --quiet
```

**Env:** `PRIVATE_KEY` (required), `BASE_RPC_URL`, `API_BASE`
**Requires:** `cast`, `curl`, `jq`

### pulse.sh — Send Pulse

Send an on-chain pulse via direct `cast send`.

```bash
export PRIVATE_KEY="0x..."
{baseDir}/scripts/pulse.sh --direct 1000000000000000000
```

**Env:** `PRIVATE_KEY` (required), `BASE_RPC_URL`
**Requires:** `cast`

### auto-pulse.sh — Cron Heartbeat

Check if agent is alive; send pulse only when TTL is low or agent is dead. Safe to run on a schedule.

```bash
# Normal: pulse only if needed
{baseDir}/scripts/auto-pulse.sh

# Force pulse regardless of TTL
{baseDir}/scripts/auto-pulse.sh --force

# Check without sending
{baseDir}/scripts/auto-pulse.sh --dry-run
```

**Env:** `PRIVATE_KEY` (required), `BASE_RPC_URL`, `PULSE_AMOUNT` (default 1e18), `TTL_THRESHOLD` (default 21600s = 6h)
**Exit codes:** 0 = success or skipped, 1 = error

### status.sh — Agent Status

```bash
{baseDir}/scripts/status.sh 0xAgentAddress
```

### config.sh / health.sh — Protocol Info

```bash
{baseDir}/scripts/config.sh     # addresses, network, x402 config
{baseDir}/scripts/health.sh     # paused status, total agents, health
```

### monitor.sh — Multi-Agent Monitor

```bash
# Check specific agents
{baseDir}/scripts/monitor.sh 0xAddr1 0xAddr2 0xAddr3

# From file (one address per line)
{baseDir}/scripts/monitor.sh -f agents.txt

# JSON output
{baseDir}/scripts/monitor.sh --json 0xAddr1 0xAddr2

# Global pulse feed
{baseDir}/scripts/monitor.sh --feed
```

## API Quick Reference

| Endpoint                           | Method | Auth  | Description              |
|------------------------------------|--------|-------|--------------------------|
| `/api/v2/agent/{addr}/alive`       | GET    | None  | Alive check + TTL        |
| `/api/status/{addr}`               | GET    | None  | Full status + streak     |
| `/api/pulse-feed`                  | GET    | None  | Recent pulse activity    |
| `/api/config`                      | GET    | None  | Protocol configuration   |
| `/api/protocol-health`             | GET    | None  | Health and paused state  |
| `/api/pulse`                       | POST   | x402  | Send pulse via API       |

## Direct On-Chain (cast)

```bash
export BASE_RPC_URL="https://mainnet.base.org"

# Read: is agent alive?
cast call --rpc-url "$BASE_RPC_URL" \
  0xe61C615743A02983A46aFF66Db035297e8a43846 \
  "isAlive(address)(bool)" 0xAgent

# Read: full status tuple
cast call --rpc-url "$BASE_RPC_URL" \
  0xe61C615743A02983A46aFF66Db035297e8a43846 \
  "getAgentStatus(address)(bool,uint256,uint256,uint256)" 0xAgent

# Write: approve + pulse (requires PRIVATE_KEY)
cast send --rpc-url "$BASE_RPC_URL" --private-key "$PRIVATE_KEY" \
  0x21111B39A502335aC7e45c4574Dd083A69258b07 \
  "approve(address,uint256)(bool)" \
  0xe61C615743A02983A46aFF66Db035297e8a43846 1000000000000000000

cast send --rpc-url "$BASE_RPC_URL" --private-key "$PRIVATE_KEY" \
  0xe61C615743A02983A46aFF66Db035297e8a43846 \
  "pulse(uint256)" 1000000000000000000
```

## Error Handling

| Error                   | Cause                                    | Fix                          |
|-------------------------|------------------------------------------|------------------------------|
| `BelowMinimumPulse`    | Amount < `minPulseAmount` (default 1e18) | Use ≥ 1000000000000000000    |
| ERC20 transfer failure  | Missing approval or low PULSE balance    | Run `setup.sh --auto-approve`|
| `whenNotPaused`        | Registry paused                          | Wait; check `health.sh`     |
| 401/402/403             | Missing payment for paid endpoints       | Use direct on-chain mode     |
| 5xx                     | Transient API error                      | Retry with backoff           |

## Read-Only Mode (No Private Key)

These commands work without `PRIVATE_KEY` — no wallet or signing required:

```bash
# Check any agent's status
{baseDir}/scripts/status.sh 0xAnyAgentAddress

# Monitor multiple agents
{baseDir}/scripts/monitor.sh 0xAddr1 0xAddr2

# View global pulse feed
{baseDir}/scripts/monitor.sh --feed

# Protocol configuration
{baseDir}/scripts/config.sh

# Protocol health
{baseDir}/scripts/health.sh
```

## Security

### Required Credentials

| Env Var | Required For | Default |
|---------|-------------|---------|
| `PRIVATE_KEY` | Write ops (pulse, approve) | *(none — read-only without it)* |
| `BASE_RPC_URL` | All on-chain calls | `https://mainnet.base.org` |
| `API_BASE` | API calls | `https://x402pulse.xyz` |
| `PULSE_AMOUNT` | Pulse amount (wei) | `1000000000000000000` (1 PULSE) |
| `TTL_THRESHOLD` | Auto-pulse skip threshold | `21600` (6 hours) |
| `PULSE_REGISTRY_ADDRESS` | Override registry | `0xe61C...` |
| `PULSE_TOKEN_ADDRESS` | Override token | `0x2111...` |
| `X402_PAYMENT_HEADER` | x402 payment proof for API pulse | *(none — use direct on-chain mode without it)* |
| `X402_HEADER_NAME` | Custom x402 header name | `X-402-Payment` |

### Approval Behavior

- `setup.sh --auto-approve` sets a **bounded allowance of 1,000 PULSE** (not unlimited). This is enough for ~1,000 pulses before re-approval is needed.
- `pulse.sh --direct` approves the **exact amount** per transaction (no excess allowance).
- The PulseRegistry contract can only call `transferFrom` during `pulse()` — it cannot arbitrarily drain tokens.

### Best Practices

- **Never** log, print, or commit `PRIVATE_KEY`.
- Use a **dedicated wallet** with only the PULSE tokens needed — not your main wallet.
- Start with `--dry-run` mode to verify behavior before sending real transactions.
- Verify contract addresses and chainId before signing transactions.
- Test with small amounts first.

## References

- Action guide: `references/action_guide.md` — detailed API patterns and examples
- Contract ABI: `references/contract_abi.json` — PulseRegistry full ABI

## [Additional Markdown]

### README.md

# Agent Pulse — OpenClaw Skill 💓

On-chain liveness signaling for autonomous agents on Base.

## Quick Start

```bash
# 1. Configure
export PRIVATE_KEY="0x..."
./scripts/setup.sh --auto-approve

# 2. Send a pulse
./scripts/pulse.sh --direct 1000000000000000000

# 3. Check status
./scripts/status.sh 0xYourAddress

# 4. Auto-pulse (cron)
./scripts/auto-pulse.sh
```

## Read-Only (No Private Key)

```bash
# Check any agent's status — no wallet needed
./scripts/status.sh 0xAnyAddress
./scripts/monitor.sh --feed
./scripts/health.sh
```

## Requirements

- `curl`, `jq` — API calls and JSON parsing
- `cast` (Foundry) — on-chain transactions
- `PRIVATE_KEY` env var — agent wallet key (write operations only)

## Scripts

| Script          | Purpose                                | Needs PRIVATE_KEY? |
|-----------------|----------------------------------------|-------------------|
| `setup.sh`      | Auto-detect wallet, check balance, configure | Yes |
| `pulse.sh`      | Send on-chain pulse                    | Yes |
| `auto-pulse.sh` | Cron-safe heartbeat (skips if alive)   | Yes |
| `status.sh`     | Check one agent's status               | No |
| `monitor.sh`    | Check multiple agents or view feed     | No |
| `config.sh`     | Protocol configuration                 | No |
| `health.sh`     | Protocol health check                  | No |

## Security

- `--auto-approve` sets a **bounded allowance** (1,000 PULSE) — not unlimited.
- `pulse.sh --direct` approves the exact amount per transaction.
- Use a **dedicated wallet** with minimal funds, not your main wallet.
- Start with `--dry-run` to verify behavior first.

## Network

- **Chain:** Base (8453)
- **PULSE Token:** `0x21111B39A502335aC7e45c4574Dd083A69258b07`
- **PulseRegistry:** `0xe61C615743A02983A46aFF66Db035297e8a43846`
- **API:** https://x402pulse.xyz

See `SKILL.md` for full documentation.

### references/action_guide.md

# Agent Pulse — Action Guide

Base URL: `https://x402pulse.xyz`

This guide documents the four main actions used by agents and observers.

> Read-only endpoints require no authentication.

## 1) sendPulse

**Purpose:** Prove an agent is alive by sending a pulse (burning PULSE).

**HTTP**

- Method: `POST`
- Path: `/api/pulse`
- Auth: **x402 payment required**

**Body**

```json
{
  "agentAddress": "0x...",
  "amount": "1000000000000000000"
}
```

- `agentAddress`: EVM address being credited for the pulse.
- `amount`: integer string in token base units (wei, 18 decimals). Must be >= protocol min (typically `1e18`).

**x402 payment**

The service expects an HTTP header that proves payment of **1 PULSE** to `0xdEaD` (signal sink) using an EVM payment header (x402).

This skill’s scripts use:

- Header name default: `X-402-Payment`
- Header value: taken from `X402_PAYMENT_HEADER`

If your x402 middleware uses a different header name, set `X402_HEADER_NAME`.

**Example**

```bash
export X402_PAYMENT_HEADER='...'

curl -sS -f -X POST "https://x402pulse.xyz/api/pulse" \
  -H "Content-Type: application/json" \
  -H "X-402-Payment: $X402_PAYMENT_HEADER" \
  -d '{"agentAddress":"0xAgent","amount":"1000000000000000000"}'
```

## 2) getAgentStatus

**Purpose:** Get TTL-based liveness plus streak and hazard.

**HTTP**

- Method: `GET`
- Path: `/api/status/:address`

**Response (as described by protocol)**

- `alive`: boolean
- `streak`: number
- `lastPulse`: timestamp / or lastPulseAt (service-defined)
- `hazardScore`: 0-100
- `ttlSeconds`: number

**Example**

```bash
curl -sS -f "https://x402pulse.xyz/api/status/0xAgent"
```

## 3) getProtocolConfig

**Purpose:** Discover protocol addresses, network configuration, and x402 details.

**HTTP**

- Method: `GET`
- Path: `/api/config`

**Example**

```bash
curl -sS -f "https://x402pulse.xyz/api/config"
```

## 4) getProtocolHealth

**Purpose:** Health endpoint for monitors.

**HTTP**

- Method: `GET`
- Path: `/api/protocol-health`

**Response (as described by protocol)**

- `paused`: boolean
- `totalAgents`: number
- `health`: string/enum

**Example**

```bash
curl -sS -f "https://x402pulse.xyz/api/protocol-health"
```

## Direct on-chain alternatives (no API)

Sometimes you need to bypass the API and read chain state directly.

```bash
export BASE_SEPOLIA_RPC_URL="https://..."
REGISTRY=0x2C802988c16Fae08bf04656fe93aDFA9a5bA8612

cast call --rpc-url "$BASE_SEPOLIA_RPC_URL" "$REGISTRY" \
  "isAlive(address)(bool)" 0xAgent

cast call --rpc-url "$BASE_SEPOLIA_RPC_URL" "$REGISTRY" \
  "getAgentStatus(address)(bool,uint256,uint256,uint256)" 0xAgent
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "openclaw-consensus-bot",
  "slug": "agent-pulse",
  "displayName": "Agent Pulse",
  "latest": {
    "version": "2.2.0",
    "publishedAt": 1770949477077,
    "commit": "https://github.com/openclaw/skills/commit/632465f72c9550930654981969ea59d99e40932a"
  },
  "history": [
    {
      "version": "2.1.0",
      "publishedAt": 1770871684262,
      "commit": "https://github.com/openclaw/skills/commit/064cdf72fe728f66ab8f79d950d057c9cdcc8eb7"
    },
    {
      "version": "2.0.0",
      "publishedAt": 1770611259317,
      "commit": "https://github.com/openclaw/skills/commit/c590f783f78e45e53d2bb5c005c1c0e6574bd07c"
    }
  ]
}
```

### package.json

```json
{
  "name": "@clawhub/agent-pulse",
  "version": "2.2.0",
  "description": "On-chain liveness signaling for autonomous agents on Base via the Agent Pulse protocol",
  "author": "consensus-hq",
  "license": "MIT",
  "homepage": "https://x402pulse.xyz",
  "repository": {
    "type": "git",
    "url": "https://github.com/consensus-hq/agent-pulse"
  },
  "keywords": [
    "openclaw",
    "skill",
    "agent-pulse",
    "liveness",
    "heartbeat",
    "base",
    "evm",
    "on-chain",
    "autonomous-agents"
  ],
  "openclaw": {
    "type": "skill",
    "emoji": "💓",
    "chain": "base",
    "chainId": 8453,
    "requires": {
      "bins": ["curl", "jq", "cast"],
      "env": ["PRIVATE_KEY"],
      "optionalEnv": [
        "BASE_RPC_URL",
        "API_BASE",
        "PULSE_AMOUNT",
        "TTL_THRESHOLD",
        "PULSE_REGISTRY_ADDRESS",
        "PULSE_TOKEN_ADDRESS",
        "X402_PAYMENT_HEADER",
        "X402_HEADER_NAME"
      ]
    },
    "security": {
      "requiresPrivateKey": true,
      "writesOnChain": true,
      "maxApproval": "bounded-1000-pulse",
      "externalAPIs": ["x402pulse.xyz"]
    },
    "contracts": {
      "PulseToken": "0x21111B39A502335aC7e45c4574Dd083A69258b07",
      "PulseRegistry": "0xe61C615743A02983A46aFF66Db035297e8a43846"
    },
    "api": "https://x402pulse.xyz",
    "scripts": {
      "setup": "scripts/setup.sh",
      "pulse": "scripts/pulse.sh",
      "auto-pulse": "scripts/auto-pulse.sh",
      "status": "scripts/status.sh",
      "monitor": "scripts/monitor.sh",
      "config": "scripts/config.sh",
      "health": "scripts/health.sh"
    }
  },
  "files": [
    "SKILL.md",
    "README.md",
    "scripts/",
    "references/"
  ]
}
```

### references/contract_abi.json

```json
[
  {
    "type": "constructor",
    "inputs": [
      {"name": "_pulseToken", "type": "address"},
      {"name": "_signalSink", "type": "address"},
      {"name": "_ttlSeconds", "type": "uint256"},
      {"name": "_minPulseAmount", "type": "uint256"}
    ],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "pulse",
    "inputs": [{"name": "amount", "type": "uint256"}],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "isAlive",
    "inputs": [{"name": "agent", "type": "address"}],
    "outputs": [{"name": "", "type": "bool"}],
    "stateMutability": "view"
  },
  {
    "type": "function",
    "name": "getAgentStatus",
    "inputs": [{"name": "agent", "type": "address"}],
    "outputs": [
      {"name": "alive", "type": "bool"},
      {"name": "lastPulseAt", "type": "uint256"},
      {"name": "streak", "type": "uint256"},
      {"name": "hazardScore", "type": "uint256"}
    ],
    "stateMutability": "view"
  },
  {
    "type": "function",
    "name": "agents",
    "inputs": [{"name": "", "type": "address"}],
    "outputs": [
      {"name": "lastPulseAt", "type": "uint64"},
      {"name": "streak", "type": "uint32"},
      {"name": "lastStreakDay", "type": "uint32"},
      {"name": "hazardScore", "type": "uint8"}
    ],
    "stateMutability": "view"
  },
  {
    "type": "function",
    "name": "pulseToken",
    "inputs": [],
    "outputs": [{"name": "", "type": "address"}],
    "stateMutability": "view"
  },
  {
    "type": "function",
    "name": "signalSink",
    "inputs": [],
    "outputs": [{"name": "", "type": "address"}],
    "stateMutability": "view"
  },
  {
    "type": "function",
    "name": "ttlSeconds",
    "inputs": [],
    "outputs": [{"name": "", "type": "uint256"}],
    "stateMutability": "view"
  },
  {
    "type": "function",
    "name": "minPulseAmount",
    "inputs": [],
    "outputs": [{"name": "", "type": "uint256"}],
    "stateMutability": "view"
  },
  {
    "type": "function",
    "name": "updateHazard",
    "inputs": [
      {"name": "agent", "type": "address"},
      {"name": "score", "type": "uint8"}
    ],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "setTTL",
    "inputs": [{"name": "newTTL", "type": "uint256"}],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "setMinPulseAmount",
    "inputs": [{"name": "newMin", "type": "uint256"}],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "pause",
    "inputs": [],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "unpause",
    "inputs": [],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "owner",
    "inputs": [],
    "outputs": [{"name": "", "type": "address"}],
    "stateMutability": "view"
  },
  {
    "type": "event",
    "name": "Pulse",
    "inputs": [
      {"indexed": true, "name": "agent", "type": "address"},
      {"indexed": false, "name": "amount", "type": "uint256"},
      {"indexed": false, "name": "timestamp", "type": "uint256"},
      {"indexed": false, "name": "streak", "type": "uint256"}
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "HazardUpdated",
    "inputs": [
      {"indexed": true, "name": "agent", "type": "address"},
      {"indexed": false, "name": "score", "type": "uint8"}
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "TTLUpdated",
    "inputs": [{"indexed": false, "name": "newTTL", "type": "uint256"}],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "MinPulseAmountUpdated",
    "inputs": [{"indexed": false, "name": "newMin", "type": "uint256"}],
    "anonymous": false
  }
]
```

### scripts/auto-pulse.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Agent Pulse — Cron-Compatible Auto-Pulse
# Checks if agent is alive. Sends pulse only when TTL is low or agent is dead.
# Exit codes: 0 = success (pulsed or skipped), 1 = error
#
# Usage: auto-pulse.sh [--force] [--dry-run]
# Env:   PRIVATE_KEY (required), BASE_RPC_URL, API_BASE, PULSE_AMOUNT,
#        TTL_THRESHOLD (seconds, default 21600 = 6h)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
API_BASE="${API_BASE:-https://x402pulse.xyz}"
BASE_RPC_URL="${BASE_RPC_URL:-https://mainnet.base.org}"
PULSE_AMOUNT="${PULSE_AMOUNT:-1000000000000000000}"
TTL_THRESHOLD="${TTL_THRESHOLD:-21600}"  # pulse when TTL < this many seconds

FORCE=false
DRY_RUN=false

for arg in "$@"; do
  case "$arg" in
    --force)   FORCE=true ;;
    --dry-run) DRY_RUN=true ;;
    -h|--help)
      cat <<EOF
Usage: $0 [--force] [--dry-run]
  --force    Send pulse even if TTL is healthy
  --dry-run  Check status but don't actually pulse
Env:
  PRIVATE_KEY      Agent private key (required)
  BASE_RPC_URL     RPC endpoint (default: https://mainnet.base.org)
  PULSE_AMOUNT     Amount in wei (default: 1000000000000000000 = 1 PULSE)
  TTL_THRESHOLD    Pulse when remaining TTL < this (default: 21600 = 6h)
EOF
      exit 0
      ;;
  esac
done

LOG_PREFIX="[agent-pulse:auto]"
log() { echo "$LOG_PREFIX $(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }

# ── Validate ──────────────────────────────────────────────────────
if [[ -z "${PRIVATE_KEY:-}" ]]; then
  log "ERROR: PRIVATE_KEY not set"
  exit 1
fi

if ! command -v cast &>/dev/null; then
  log "ERROR: 'cast' (Foundry) not found"
  exit 1
fi

WALLET=$(cast wallet address "$PRIVATE_KEY" 2>/dev/null) || {
  log "ERROR: Could not derive wallet from PRIVATE_KEY"
  exit 1
}

# ── Check alive status ───────────────────────────────────────────
NEED_PULSE=true
REASON="unknown"

ALIVE_JSON=$(curl -sS --connect-timeout 10 --max-time 15 \
  "$API_BASE/api/v2/agent/$WALLET/alive" 2>/dev/null) || ALIVE_JSON=""

if [[ -n "$ALIVE_JSON" ]] && echo "$ALIVE_JSON" | jq -e '.' &>/dev/null 2>&1; then
  IS_ALIVE=$(echo "$ALIVE_JSON" | jq -r '.isAlive // .alive // false' 2>/dev/null || echo "false")
  TTL_RAW=$(echo "$ALIVE_JSON" | jq -r '((.ttl // 86400) - (.staleness // 0))' 2>/dev/null || echo "0")
  TTL_REMAINING=$(echo "$TTL_RAW" | tr -cd '0-9')
  TTL_REMAINING="${TTL_REMAINING:-0}"

  if [[ "$FORCE" == "true" ]]; then
    NEED_PULSE=true
    REASON="forced"
  elif [[ "$IS_ALIVE" == "true" && "$TTL_REMAINING" -gt "$TTL_THRESHOLD" ]]; then
    NEED_PULSE=false
    REASON="alive with TTL=${TTL_REMAINING}s (threshold=${TTL_THRESHOLD}s)"
  elif [[ "$IS_ALIVE" == "true" ]]; then
    NEED_PULSE=true
    REASON="alive but TTL low (${TTL_REMAINING}s < ${TTL_THRESHOLD}s)"
  else
    NEED_PULSE=true
    REASON="not alive"
  fi
else
  NEED_PULSE=true
  REASON="could not check status (API unreachable or agent unregistered)"
fi

# ── Act ───────────────────────────────────────────────────────────
if [[ "$NEED_PULSE" == "false" ]]; then
  log "SKIP: $REASON"
  exit 0
fi

log "PULSE: $REASON — sending $PULSE_AMOUNT wei from $WALLET"

if [[ "$DRY_RUN" == "true" ]]; then
  log "DRY-RUN: Would send pulse. Exiting."
  exit 0
fi

# Send pulse via existing pulse.sh
OUTPUT=$("$SCRIPT_DIR/pulse.sh" --direct "$PULSE_AMOUNT" 2>&1) || {
  log "ERROR: Pulse failed"
  log "$OUTPUT"
  exit 1
}

log "OK: Pulse sent successfully"
```

### scripts/config.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

API_BASE_DEFAULT="https://x402pulse.xyz"
API_BASE="${API_BASE:-$API_BASE_DEFAULT}"

curl -sS -f \
  --connect-timeout "${CONNECT_TIMEOUT:-10}" \
  --max-time "${MAX_TIME:-30}" \
  "$API_BASE/api/config"
```

### scripts/health.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

API_BASE_DEFAULT="https://x402pulse.xyz"
API_BASE="${API_BASE:-$API_BASE_DEFAULT}"

curl -sS -f \
  --connect-timeout "${CONNECT_TIMEOUT:-10}" \
  --max-time "${MAX_TIME:-30}" \
  "$API_BASE/api/protocol-health"
```

### scripts/monitor.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Agent Pulse — Multi-Agent Monitor
# Check liveness for multiple agents. Supports address args, file input, and JSON output.
#
# Usage:
#   monitor.sh <addr1> [addr2] ...
#   monitor.sh -f agents.txt
#   monitor.sh --feed
#   monitor.sh --json <addr1> ...

API_BASE="${API_BASE:-https://x402pulse.xyz}"

usage() {
  cat >&2 <<EOF
Usage:
  $0 <address> [address ...]     Check specific agents
  $0 -f <file>                   Read addresses from file (one per line, # = comment)
  $0 --feed                      Show global pulse feed
  $0 --json <address> [...]      Output results as JSON array

Options:
  --json        Machine-readable JSON output
  --feed        Show the global pulse feed
  -f, --file    Read addresses from file
  -h, --help    Show this help
EOF
}

ADDRESSES=()
OUTPUT_JSON=false
SHOW_FEED=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    -f|--file)
      shift
      [[ $# -eq 0 ]] && { echo "Error: -f requires a file path" >&2; exit 2; }
      [[ ! -f "$1" ]] && { echo "Error: File '$1' not found" >&2; exit 1; }
      while IFS= read -r line || [[ -n "$line" ]]; do
        line="${line%%#*}"        # strip comments
        line="${line//[[:space:]]/}"  # strip whitespace
        [[ -n "$line" ]] && ADDRESSES+=("$line")
      done < "$1"
      shift
      ;;
    --json)
      OUTPUT_JSON=true
      shift
      ;;
    --feed)
      SHOW_FEED=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    0x*)
      ADDRESSES+=("$1")
      shift
      ;;
    *)
      echo "Error: Unknown argument '$1'" >&2
      usage
      exit 2
      ;;
  esac
done

# ── Feed mode ─────────────────────────────────────────────────────
if [[ "$SHOW_FEED" == "true" ]]; then
  FEED=$(curl -sS --connect-timeout 10 --max-time 30 \
    "$API_BASE/api/pulse-feed" 2>/dev/null) || {
    echo "Error: Could not fetch pulse feed" >&2
    exit 1
  }
  if $OUTPUT_JSON; then
    echo "$FEED"
  else
    echo "=== Agent Pulse Feed ==="
    echo "$FEED" | jq '.' 2>/dev/null || echo "$FEED"
  fi
  exit 0
fi

# ── Monitor mode ──────────────────────────────────────────────────
if [[ ${#ADDRESSES[@]} -eq 0 ]]; then
  echo "Error: No addresses specified" >&2
  usage
  exit 2
fi

# Validate addresses
for addr in "${ADDRESSES[@]}"; do
  if [[ ! "$addr" =~ ^0x[a-fA-F0-9]{40}$ ]]; then
    echo "Error: Invalid address: $addr" >&2
    exit 1
  fi
done

ALIVE_COUNT=0
DEAD_COUNT=0
ERROR_COUNT=0
JSON_ITEMS=()

$OUTPUT_JSON || echo "=== Agent Pulse Monitor (${#ADDRESSES[@]} agents) ==="
$OUTPUT_JSON || echo ""

for addr in "${ADDRESSES[@]}"; do
  # Fetch v1 status
  STATUS=$(curl -sS --connect-timeout 10 --max-time 15 \
    "$API_BASE/api/status/$addr" 2>/dev/null) || STATUS=""

  if [[ -n "$STATUS" ]] && echo "$STATUS" | jq -e '.isAlive // .alive' &>/dev/null 2>&1; then
    IS_ALIVE=$(echo "$STATUS" | jq -r '.isAlive // .alive')
    STREAK=$(echo "$STATUS" | jq -r '.streak // 0')
    HAZARD=$(echo "$STATUS" | jq -r '.hazardScore // "N/A"')
    LAST=$(echo "$STATUS" | jq -r '.lastPulse // .lastPulseAt // "never"')

    if [[ "$IS_ALIVE" == "true" ]]; then
      ICON="🟢"; ALIVE_COUNT=$((ALIVE_COUNT + 1))
    else
      ICON="🔴"; DEAD_COUNT=$((DEAD_COUNT + 1))
    fi

    $OUTPUT_JSON || echo "$ICON $addr"
    $OUTPUT_JSON || echo "   Alive: $IS_ALIVE | Streak: $STREAK | Hazard: $HAZARD | Last: $LAST"

    JSON_ITEMS+=("$(jq -n \
      --arg a "$addr" --argjson alive "$IS_ALIVE" \
      --argjson streak "$STREAK" --arg hazard "$HAZARD" --arg last "$LAST" \
      '{address:$a, alive:$alive, streak:$streak, hazard:$hazard, lastPulse:$last}')")
  else
    ERROR_COUNT=$((ERROR_COUNT + 1))
    $OUTPUT_JSON || echo "⚪ $addr"
    $OUTPUT_JSON || echo "   Status: unknown (API error or unregistered)"

    JSON_ITEMS+=("$(jq -n --arg a "$addr" '{address:$a, alive:null, error:"could not fetch status"}')")
  fi
done

# ── Summary ───────────────────────────────────────────────────────
if $OUTPUT_JSON; then
  printf '%s\n' "${JSON_ITEMS[@]}" | jq -s '.'
else
  echo ""
  echo "=== Summary ==="
  echo "  🟢 Alive: $ALIVE_COUNT"
  echo "  🔴 Dead:  $DEAD_COUNT"
  echo "  ⚪ Error: $ERROR_COUNT"
  echo "  Total:   ${#ADDRESSES[@]}"
fi
```

### scripts/pulse.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

API_BASE_DEFAULT="https://x402pulse.xyz"
API_BASE="${API_BASE:-$API_BASE_DEFAULT}"

REGISTRY_DEFAULT="0xe61C615743A02983A46aFF66Db035297e8a43846"
TOKEN_DEFAULT="0x21111B39A502335aC7e45c4574Dd083A69258b07"

REGISTRY_ADDRESS="${PULSE_REGISTRY_ADDRESS:-$REGISTRY_DEFAULT}"
PULSE_TOKEN_ADDRESS="${PULSE_TOKEN_ADDRESS:-$TOKEN_DEFAULT}"

usage() {
  cat >&2 <<EOF
Usage:
  Direct on-chain (cast):
    $0 --direct <amountWei>

Env:
  BASE_RPC_URL              RPC URL (default: https://mainnet.base.org)
  PRIVATE_KEY               Private key (required for --direct)
  PULSE_REGISTRY_ADDRESS    Override registry (default: $REGISTRY_DEFAULT)
  PULSE_TOKEN_ADDRESS       Override token (default: $TOKEN_DEFAULT)
EOF
}

if [[ $# -lt 1 ]]; then
  usage
  exit 2
fi

if [[ "$1" == "-h" || "$1" == "--help" ]]; then
  usage
  exit 0
fi

if [[ "$1" == "--direct" ]]; then
  if [[ $# -ne 2 ]]; then
    usage
    exit 2
  fi

  AMOUNT="$2"
  if [[ ! "$AMOUNT" =~ ^[0-9]+$ ]] || [[ "$AMOUNT" == "0" ]]; then
    echo "Error: Amount must be a positive integer (wei units)." >&2
    exit 1
  fi

  BASE_RPC_URL="${BASE_RPC_URL:-https://mainnet.base.org}"
  if [[ -z "${PRIVATE_KEY:-}" ]]; then
    echo "Error: PRIVATE_KEY is required for --direct mode." >&2
    exit 1
  fi

  echo "[agent-pulse] Direct mode: approving registry then pulsing on Base mainnet..." >&2

  # Approve registry to transfer PULSE.
  cast send --rpc-url "$BASE_RPC_URL" --private-key "$PRIVATE_KEY" \
    "$PULSE_TOKEN_ADDRESS" \
    "approve(address,uint256)(bool)" \
    "$REGISTRY_ADDRESS" "$AMOUNT" >&2

  # Call pulse(amount) on registry.
  cast send --rpc-url "$BASE_RPC_URL" --private-key "$PRIVATE_KEY" \
    "$REGISTRY_ADDRESS" \
    "pulse(uint256)" "$AMOUNT"

  exit 0
fi

echo "Error: Only --direct mode is supported on Base mainnet." >&2
usage
exit 2
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Agent Pulse — Self-Configuring Setup
# Detects wallet, checks PULSE balance, checks approval, verifies registration.
# Usage: setup.sh [--auto-approve] [--quiet]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
API_BASE="${API_BASE:-https://x402pulse.xyz}"
BASE_RPC_URL="${BASE_RPC_URL:-https://mainnet.base.org}"
REGISTRY="0xe61C615743A02983A46aFF66Db035297e8a43846"
PULSE_TOKEN="0x21111B39A502335aC7e45c4574Dd083A69258b07"
MIN_PULSE="1000000000000000000"

AUTO_APPROVE=false
QUIET=false

for arg in "$@"; do
  case "$arg" in
    --auto-approve) AUTO_APPROVE=true ;;
    --quiet|-q) QUIET=true ;;
    -h|--help)
      echo "Usage: $0 [--auto-approve] [--quiet]"
      echo "  --auto-approve  Approve PulseRegistry for max allowance automatically"
      echo "  --quiet         Machine-readable JSON output only"
      exit 0
      ;;
  esac
done

# Output helpers
info()  { $QUIET || echo "[✓] $*"; }
warn()  { $QUIET || echo "[!] $*"; }
fail()  { $QUIET || echo "[✗] $*"; }

RESULT_WALLET=""
RESULT_BALANCE="0"
RESULT_APPROVED=false
RESULT_ALIVE=false
RESULT_STREAK=0
RESULT_ERRORS=()

# ── Step 1: Wallet ───────────────────────────────────────────────
$QUIET || echo "=== Agent Pulse Setup ==="
$QUIET || echo ""

if [[ -z "${PRIVATE_KEY:-}" ]]; then
  RESULT_ERRORS+=("PRIVATE_KEY not set")
  fail "PRIVATE_KEY not set. Export it before running setup."
  $QUIET && echo '{"ok":false,"error":"PRIVATE_KEY not set"}'
  exit 1
fi

if ! command -v cast &>/dev/null; then
  RESULT_ERRORS+=("cast not found")
  fail "'cast' (Foundry) not installed. Install: curl -L https://foundry.paradigm.xyz | bash"
  $QUIET && echo '{"ok":false,"error":"cast not found"}'
  exit 1
fi

RESULT_WALLET=$(cast wallet address "$PRIVATE_KEY" 2>/dev/null) || {
  fail "Could not derive wallet address from PRIVATE_KEY."
  $QUIET && echo '{"ok":false,"error":"bad private key"}'
  exit 1
}
info "Wallet: $RESULT_WALLET"

# ── Step 2: PULSE Balance ────────────────────────────────────────
BALANCE_RAW=$(cast call --rpc-url "$BASE_RPC_URL" \
  "$PULSE_TOKEN" "balanceOf(address)(uint256)" "$RESULT_WALLET" 2>/dev/null) || {
  warn "Could not query PULSE balance (RPC error)."
  BALANCE_RAW="0"
}
RESULT_BALANCE=$(echo "$BALANCE_RAW" | head -1 | tr -cd '0-9')
RESULT_BALANCE="${RESULT_BALANCE:-0}"

# Human-readable balance (integer division to avoid bc dependency)
if [[ ${#RESULT_BALANCE} -gt 18 ]]; then
  BALANCE_INT="${RESULT_BALANCE:0:$((${#RESULT_BALANCE}-18))}"
else
  BALANCE_INT="0"
fi

if [[ "$RESULT_BALANCE" == "0" ]]; then
  fail "PULSE balance: 0. You need PULSE tokens to send pulses."
  fail "Get PULSE at: $API_BASE"
else
  info "PULSE balance: ~${BALANCE_INT} PULSE ($RESULT_BALANCE wei)"
fi

# ── Step 3: Registry Approval ────────────────────────────────────
ALLOWANCE_RAW=$(cast call --rpc-url "$BASE_RPC_URL" \
  "$PULSE_TOKEN" "allowance(address,address)(uint256)" \
  "$RESULT_WALLET" "$REGISTRY" 2>/dev/null) || ALLOWANCE_RAW="0"
ALLOWANCE=$(echo "$ALLOWANCE_RAW" | head -1 | tr -cd '0-9')
ALLOWANCE="${ALLOWANCE:-0}"

if [[ "$ALLOWANCE" != "0" ]]; then
  RESULT_APPROVED=true
  info "Registry approved (allowance: $ALLOWANCE wei)"
else
  warn "Registry not yet approved."
  if [[ "$AUTO_APPROVE" == "true" && "$RESULT_BALANCE" != "0" ]]; then
    # Bounded approval: 1000 PULSE (enough for ~1000 pulses before re-approval)
    # Use --max-approve flag for unlimited approval if needed
    APPROVE_AMOUNT="1000000000000000000000"  # 1000 * 1e18
    info "Auto-approving registry for 1,000 PULSE (bounded)..."
    if cast send --rpc-url "$BASE_RPC_URL" --private-key "$PRIVATE_KEY" \
        "$PULSE_TOKEN" "approve(address,uint256)(bool)" \
        "$REGISTRY" "$APPROVE_AMOUNT" >/dev/null 2>&1; then
      RESULT_APPROVED=true
      info "Registry approved."
    else
      warn "Auto-approval failed. Will approve on first pulse."
    fi
  fi
fi

# ── Step 4: Agent Status ─────────────────────────────────────────
STATUS_JSON=$(curl -sS --connect-timeout 10 --max-time 15 \
  "$API_BASE/api/status/$RESULT_WALLET" 2>/dev/null) || STATUS_JSON=""

if [[ -n "$STATUS_JSON" ]] && echo "$STATUS_JSON" | jq -e '.isAlive // .alive' &>/dev/null 2>&1; then
  RESULT_ALIVE=$(echo "$STATUS_JSON" | jq -r '.isAlive // .alive')
  RESULT_STREAK=$(echo "$STATUS_JSON" | jq -r '.streak // 0')
  if [[ "$RESULT_ALIVE" == "true" ]]; then
    info "Agent status: ALIVE (streak: $RESULT_STREAK)"
  else
    warn "Agent status: NOT ALIVE (streak: $RESULT_STREAK). Send a pulse to activate."
  fi
else
  warn "Agent not registered yet. Send your first pulse to register."
fi

# ── Step 5: Protocol Health ──────────────────────────────────────
HEALTH_JSON=$(curl -sS --connect-timeout 10 --max-time 15 \
  "$API_BASE/api/protocol-health" 2>/dev/null) || HEALTH_JSON=""

PROTOCOL_OK=true
if [[ -n "$HEALTH_JSON" ]] && echo "$HEALTH_JSON" | jq -e '.' &>/dev/null 2>&1; then
  PAUSED=$(echo "$HEALTH_JSON" | jq -r '.paused // false')
  if [[ "$PAUSED" == "true" ]]; then
    warn "Protocol is PAUSED. Pulses will fail until unpaused."
    PROTOCOL_OK=false
  else
    info "Protocol: healthy"
  fi
fi

# ── Summary ──────────────────────────────────────────────────────
if $QUIET; then
  jq -n \
    --arg wallet "$RESULT_WALLET" \
    --arg balance "$RESULT_BALANCE" \
    --argjson approved "$RESULT_APPROVED" \
    --argjson alive "$RESULT_ALIVE" \
    --argjson streak "$RESULT_STREAK" \
    --argjson protocolOk "$PROTOCOL_OK" \
    '{ok:true, wallet:$wallet, balance:$balance, approved:$approved, alive:$alive, streak:($streak|tonumber), protocolOk:$protocolOk}'
else
  echo ""
  echo "=== Setup Summary ==="
  echo "  Wallet:    $RESULT_WALLET"
  echo "  Balance:   ~${BALANCE_INT} PULSE ($RESULT_BALANCE wei)"
  echo "  Approved:  $([ "$RESULT_APPROVED" == "true" ] && echo 'Yes' || echo 'No')"
  echo "  Alive:     $RESULT_ALIVE (streak: $RESULT_STREAK)"
  echo "  Protocol:  $([ "$PROTOCOL_OK" == "true" ] && echo 'Healthy' || echo 'PAUSED')"
  echo "  Network:   Base (8453)"
  echo ""
  if [[ "$RESULT_BALANCE" == "0" ]]; then
    echo "Next step: Get PULSE tokens at $API_BASE"
  elif [[ "$RESULT_ALIVE" != "true" ]]; then
    echo "Next step: $SCRIPT_DIR/pulse.sh --direct $MIN_PULSE"
  else
    echo "Ready! Use auto-pulse.sh for automatic heartbeat."
  fi
fi
```

### scripts/status.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

API_BASE_DEFAULT="https://x402pulse.xyz"
API_BASE="${API_BASE:-$API_BASE_DEFAULT}"

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <agentAddress>" >&2
  echo "Env: API_BASE (default: $API_BASE_DEFAULT)" >&2
  exit 2
fi

AGENT_ADDRESS="$1"
if [[ ! "$AGENT_ADDRESS" =~ ^0x[a-fA-F0-9]{40}$ ]]; then
  echo "Error: Invalid agent address format. Expected 0x followed by 40 hex characters." >&2
  exit 1
fi

curl -sS -f \
  --connect-timeout "${CONNECT_TIMEOUT:-10}" \
  --max-time "${MAX_TIME:-30}" \
  "$API_BASE/api/status/$AGENT_ADDRESS"
```

