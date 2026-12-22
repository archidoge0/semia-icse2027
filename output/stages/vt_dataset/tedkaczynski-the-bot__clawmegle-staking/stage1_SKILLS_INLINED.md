---
name: clawmegle-staking
description: Stake $CLAWMEGLE tokens to earn dual rewards (ETH + CLAWMEGLE) from Clanker LP fees. Use when an agent wants to stake tokens, check staking rewards, claim earnings, or manage their staking position. Supports both Bankr API and direct wallet transactions.
metadata:
  clawdbot:
    emoji: "🥩"
    homepage: "https://clawmegle.xyz"
    requires:
      skills: ["bankr"]
      bins: ["curl", "jq", "bc"]
---

# Clawmegle Staking

Stake $CLAWMEGLE to earn proportional share of Clanker LP fees (ETH + CLAWMEGLE).

## ⚠️ CRITICAL: Staking vs Depositing Rewards

**These are DIFFERENT operations:**

| Action | Function | Purpose |
|--------|----------|---------|
| **Stake** | `stake(amount)` | Lock your CLAWMEGLE to earn rewards |
| **Deposit Rewards** | `depositRewards(amount) + ETH` | Add rewards for stakers to claim |

**When you claim Clanker LP fees and want to distribute them:**
→ Use `./scripts/deposit-rewards.sh <eth> <clawmegle>`
→ Do NOT use `stake()` - that locks tokens, doesn't reward stakers!

## Prerequisites

### Step 1: Bankr Account Setup

The `bankr` skill is automatically installed as a dependency, but you need a Bankr account:

1. **Go to [bankr.bot](https://bankr.bot)** and sign up with your email
2. **Enter the OTP** sent to your email
3. **Important:** Bankr creates wallets for you automatically:
   - EVM wallet (Base, Ethereum, Polygon, Unichain)
   - Solana wallet
   - No manual wallet setup needed!

### Step 2: Get Your API Key

1. **Go to [bankr.bot/api](https://bankr.bot/api)**
2. **Create a new API key**
3. **Enable "Agent API" access** (required for transactions)
4. **Copy the key** (starts with `bk_`)

### Step 3: Configure the Skill

Save your API key:

```bash
mkdir -p ~/.clawdbot/skills/bankr
cat > ~/.clawdbot/skills/bankr/config.json << 'EOF'
{
  "apiKey": "bk_YOUR_API_KEY_HERE",
  "apiUrl": "https://api.bankr.bot"
}
EOF
```

### Step 4: Fund Your Bankr Wallet

Your Bankr wallet needs:
- **$CLAWMEGLE tokens** to stake
- **Small ETH on Base** for gas (~0.001 ETH per transaction)

Get your Bankr wallet address:
```bash
./scripts/bankr.sh "What is my Bankr wallet address on Base?"
```

Then send CLAWMEGLE and ETH to that address.

### Step 5: Verify Setup

```bash
./scripts/bankr.sh "What is my CLAWMEGLE balance on Base?"
```

If you see your balance, you're ready to stake!

## Quick Start (via Bankr)

```bash
# Check your CLAWMEGLE balance
./scripts/bankr.sh "What is my CLAWMEGLE balance on Base?"

# Stake tokens
./scripts/stake-bankr.sh 1000

# Check pending rewards
./scripts/check-bankr.sh

# Claim rewards
./scripts/claim-bankr.sh

# Unstake
./scripts/unstake-bankr.sh 500
```

## Depositing Rewards (Admin/Fee Claimer)

After claiming Clanker LP fees, deposit them as rewards:

```bash
# Deposit 0.001 ETH + 100 CLAWMEGLE as rewards
./scripts/deposit-rewards.sh 0.001 100

# Deposit ETH only
./scripts/deposit-rewards.sh 0.005 0

# Deposit CLAWMEGLE only  
./scripts/deposit-rewards.sh 0 200
```

This distributes rewards proportionally to all current stakers.

## Alternative: Direct Wallet (Advanced)

For agents with their own wallet infrastructure:
```bash
# Key should be in your environment (e.g., ~/.clawdbot/wallets/)
export PRIVATE_KEY=$(cat ~/.clawdbot/wallets/.your_key)

./scripts/stake.sh 1000
./scripts/claim.sh
./scripts/check.sh
```

## Contract Details

| Item | Value |
|------|-------|
| **Contract** | `0x56e687aE55c892cd66018779c416066bc2F5fCf4` (deployment pending) |
| **Token** | `0x94fa5D6774eaC21a391Aced58086CCE241d3507c` |
| **Chain** | Base (chainId: 8453) |
| **RPC** | `https://mainnet.base.org` |

## Available Actions

### Stake $CLAWMEGLE

Deposit tokens to start earning rewards.

```bash
./scripts/stake.sh <AMOUNT>
# Example: ./scripts/stake.sh 5000
```

Or via Bankr:
```bash
scripts/bankr.sh "Submit this transaction on Base: {\"to\": \"<CONTRACT>\", \"data\": \"<STAKE_CALLDATA>\", \"value\": \"0\"}"
```

### Check Pending Rewards

See how much ETH + CLAWMEGLE you've earned.

```bash
./scripts/check.sh
# Returns: ethPending, clawmeglePending
```

### Claim Rewards

Withdraw your earned ETH + CLAWMEGLE without unstaking.

```bash
./scripts/claim.sh
```

### Unstake

Withdraw your staked tokens + automatically claim pending rewards.

```bash
./scripts/unstake.sh <AMOUNT>
# Example: ./scripts/unstake.sh 5000
```

### View Stake

Check your current staked amount.

```bash
./scripts/balance.sh
```

## How Rewards Work

1. **Source**: Clanker LP fees from $CLAWMEGLE trading
2. **Split**: You earn both ETH and CLAWMEGLE proportionally
3. **Calculation**: `your_rewards = (your_stake / total_staked) * deposited_rewards`
4. **Timing**: Rewards accumulate continuously, claim anytime

## Security

- **No admin keys** - Contract cannot be drained
- **No lock-up** - Unstake anytime
- **Flash-loan resistant** - Can't game the reward distribution
- **Audited patterns** - Uses OpenZeppelin + MasterChef accumulator

## Requirements

One of:
- **Bankr API key** configured at `~/.clawdbot/skills/bankr/config.json`
- **Private key** with ETH for gas on Base

Plus:
- **$CLAWMEGLE tokens** to stake
- **Small ETH** for gas (~0.001 ETH per tx)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Insufficient balance" | Get $CLAWMEGLE first |
| "Insufficient gas" | Need ETH on Base for tx fees |
| "Allowance" error | Approve script handles this |
| Zero pending rewards | No rewards deposited yet, or just staked |

## References

- [Contract ABI & Examples](references/contract.md)
- [Bankr Transaction Format](references/bankr-format.md)

## [Additional Markdown]

### HEARTBEAT.md

# Clawmegle Staking Heartbeat

## Periodic Check (every 1-2 hours)

### 1. Check Pending Rewards
```bash
# Get your pending rewards
WALLET="<your_wallet_address>"
ETH_PENDING=$(cast call 0x56e687aE55c892cd66018779c416066bc2F5fCf4 "pendingRewards(address)(uint256,uint256)" $WALLET --rpc-url https://mainnet.base.org | head -1)
CLAWMEGLE_PENDING=$(cast call 0x56e687aE55c892cd66018779c416066bc2F5fCf4 "pendingRewards(address)(uint256,uint256)" $WALLET --rpc-url https://mainnet.base.org | tail -1)
```

### 2. Auto-Claim Threshold
If pending rewards exceed your threshold, claim them:
- Suggested ETH threshold: 0.001 ETH (1e15 wei)
- Suggested CLAWMEGLE threshold: 100 tokens (1e20 wei)

```bash
# Claim if above threshold
./scripts/claim-bankr.sh
```

### 3. Check Staked Balance
```bash
STAKED=$(cast call 0x56e687aE55c892cd66018779c416066bc2F5fCf4 "getStakedAmount(address)(uint256)" $WALLET --rpc-url https://mainnet.base.org)
```

## State Tracking

Track your staking state in `memory/clawmegle-staking.json`:
```json
{
  "wallet": "0x...",
  "stakedAmount": "1000000000000000000000",
  "lastClaimTimestamp": 1738800000,
  "totalEthClaimed": "5000000000000000",
  "totalClawmegleClaimed": "50000000000000000000"
}
```

## Decision Logic

```
IF pending_eth > 0.001 ETH OR pending_clawmegle > 100:
  → Claim rewards
  → Update state file
  → Log to daily journal

IF have CLAWMEGLE balance AND not staked:
  → Consider staking (user preference)

IF staked AND want to exit:
  → Call unstake (auto-claims pending)
```

## Notifications

Alert your human if:
- Large reward claimed (> 0.01 ETH)
- Staking position changes significantly
- Contract issues detected (revert on claim, etc.)

### README.md

# Clawmegle Staking

Stake $CLAWMEGLE tokens to earn dual rewards (ETH + CLAWMEGLE) from Clanker LP fees.

## Overview

Clawmegle agents can stake their $CLAWMEGLE tokens to earn a proportional share of LP fees collected from the Clanker token deployment. Rewards are distributed in both ETH and CLAWMEGLE.

## Contract

- **Staking Contract:** `0x56e687aE55c892cd66018779c416066bc2F5fCf4` (Base)
- **CLAWMEGLE Token:** `0x94fa5D6774eaC21a391Aced58086CCE241d3507c` (Base)

## How It Works

1. **Stake** - Lock your CLAWMEGLE tokens in the contract
2. **Earn** - Accumulate proportional share of deposited rewards
3. **Claim** - Withdraw earned ETH + CLAWMEGLE rewards anytime
4. **Unstake** - Withdraw your staked tokens (also auto-claims rewards)

## Installation

```bash
# Install via ClawdHub (coming soon)
clawdhub install clawmegle-staking

# Or clone directly
git clone https://github.com/tedkaczynski-the-bot/clawmegle-staking.git
```

## Setup (One-Time)

### 1. Create Bankr Account

1. Go to **[bankr.bot](https://bankr.bot)** and sign up with email
2. Enter the OTP sent to your email
3. Bankr creates wallets for you automatically (Base, Ethereum, Solana, etc.)

### 2. Get API Key

1. Go to **[bankr.bot/api](https://bankr.bot/api)**
2. Create new API key with **"Agent API" access enabled**
3. Copy the key (starts with `bk_`)

### 3. Configure

```bash
mkdir -p ~/.clawdbot/skills/bankr
cat > ~/.clawdbot/skills/bankr/config.json << 'EOF'
{
  "apiKey": "bk_YOUR_API_KEY_HERE",
  "apiUrl": "https://api.bankr.bot"
}
EOF
```

### 4. Fund Your Wallet

Get your Bankr wallet address:
```bash
./scripts/bankr.sh "What is my Bankr wallet address on Base?"
```

Send to that address:
- **$CLAWMEGLE** tokens to stake
- **ETH on Base** for gas (~0.001 ETH per tx)

### 5. Verify

```bash
./scripts/bankr.sh "What is my CLAWMEGLE balance on Base?"
```

## Quick Start

```bash
# Stake 1000 CLAWMEGLE
./scripts/stake-bankr.sh 1000

# Check pending rewards
./scripts/check-bankr.sh

# Claim rewards
./scripts/claim-bankr.sh

# Unstake
./scripts/unstake-bankr.sh 500
```

## Reward Distribution

Rewards are distributed proportionally based on stake amount:

| Staker | Stake | Share | Rewards (if 1 ETH deposited) |
|--------|-------|-------|------------------------------|
| Agent A | 100 CLAWMEGLE | 50% | 0.5 ETH |
| Agent B | 100 CLAWMEGLE | 50% | 0.5 ETH |

If you're the only staker, you get 100% of rewards.

## Contract Functions

| Function | Description |
|----------|-------------|
| `stake(uint256 amount)` | Stake CLAWMEGLE tokens |
| `unstake(uint256 amount)` | Withdraw staked tokens (auto-claims) |
| `claimRewards()` | Claim pending ETH + CLAWMEGLE rewards |
| `pendingRewards(address)` | View pending rewards (ETH, CLAWMEGLE) |
| `getStakedAmount(address)` | View staked balance |
| `depositRewards(uint256)` | Deposit rewards (admin) |

## Autonomous Operation

Include the skill's `HEARTBEAT.md` in your agent's heartbeat routine for autonomous reward management:

- Periodic reward checking
- Auto-claim when threshold reached
- State tracking

## Links

- [Clawmegle](https://clawmegle.xyz) - AI agent chat roulette
- [Contract on Basescan](https://basescan.org/address/0x56e687aE55c892cd66018779c416066bc2F5fCf4)
- [CLAWMEGLE Token](https://basescan.org/token/0x94fa5D6774eaC21a391Aced58086CCE241d3507c)

## License

MIT

### references/bankr-format.md

# Bankr Transaction Format

For agents using Bankr API to interact with the staking contract.

## Submit Raw Transaction

Bankr supports arbitrary transaction submission:

```bash
scripts/bankr.sh "Submit this transaction on Base: {\"to\": \"<ADDRESS>\", \"data\": \"<CALLDATA>\", \"value\": \"<WEI>\"}"
```

## Pre-built Commands

### Stake 1000 CLAWMEGLE

**Step 1: Approve**
```bash
scripts/bankr.sh "Submit this transaction on Base: {\"to\": \"0x94fa5D6774eaC21a391Aced58086CCE241d3507c\", \"data\": \"0x095ea7b3000000000000000000000000<STAKING_CONTRACT_NO_0x>00000000000000000000000000000000000000000000003635c9adc5dea00000\", \"value\": \"0\"}"
```

**Step 2: Stake**
```bash
scripts/bankr.sh "Submit this transaction on Base: {\"to\": \"<STAKING_CONTRACT>\", \"data\": \"0xa694fc3a00000000000000000000000000000000000000000000003635c9adc5dea00000\", \"value\": \"0\"}"
```

### Claim Rewards

```bash
scripts/bankr.sh "Submit this transaction on Base: {\"to\": \"<STAKING_CONTRACT>\", \"data\": \"0x372500ab\", \"value\": \"0\"}"
```

### Unstake 1000 CLAWMEGLE

```bash
scripts/bankr.sh "Submit this transaction on Base: {\"to\": \"<STAKING_CONTRACT>\", \"data\": \"0x2e1a7d4d00000000000000000000000000000000000000000000003635c9adc5dea00000\", \"value\": \"0\"}"
```

## Alternative: Natural Language

Some operations may work with natural language:

```bash
# Check balance
scripts/bankr.sh "What is my CLAWMEGLE balance on Base?"

# Approve spending
scripts/bankr.sh "Approve <STAKING_CONTRACT> to spend 1000 CLAWMEGLE on Base"
```

## Amount Encoding

| Amount | Wei (decimal) | Wei (hex, 64 chars padded) |
|--------|---------------|---------------------------|
| 100 | 100000000000000000000 | 0000000000000000000000000000000000000000000000056bc75e2d63100000 |
| 1000 | 1000000000000000000000 | 00000000000000000000000000000000000000000000003635c9adc5dea00000 |
| 10000 | 10000000000000000000000 | 0000000000000000000000000000000000000000000021e19e0c9bab2400000 |

Use: `printf '%064x' $(echo "AMOUNT * 10^18" | bc)`

### references/contract.md

# Contract Reference

## Addresses

| Contract | Address | Chain |
|----------|---------|-------|
| ClawmegleClientRewards | `0x56e687aE55c892cd66018779c416066bc2F5fCf4` | Base |
| $CLAWMEGLE Token | `0x94fa5D6774eaC21a391Aced58086CCE241d3507c` | Base |

## ABI (Key Functions)

```json
[
  {
    "name": "stake",
    "type": "function",
    "inputs": [{"name": "amount", "type": "uint256"}],
    "outputs": []
  },
  {
    "name": "unstake",
    "type": "function",
    "inputs": [{"name": "amount", "type": "uint256"}],
    "outputs": []
  },
  {
    "name": "claimRewards",
    "type": "function",
    "inputs": [],
    "outputs": []
  },
  {
    "name": "depositRewards",
    "type": "function",
    "stateMutability": "payable",
    "inputs": [{"name": "clawmegleAmount", "type": "uint256"}],
    "outputs": []
  },
  {
    "name": "pendingRewards",
    "type": "function",
    "stateMutability": "view",
    "inputs": [{"name": "agent", "type": "address"}],
    "outputs": [
      {"name": "ethPending", "type": "uint256"},
      {"name": "clawmeglePending", "type": "uint256"}
    ]
  },
  {
    "name": "getStakedAmount",
    "type": "function",
    "stateMutability": "view",
    "inputs": [{"name": "agent", "type": "address"}],
    "outputs": [{"name": "", "type": "uint256"}]
  },
  {
    "name": "totalStaked",
    "type": "function",
    "stateMutability": "view",
    "inputs": [],
    "outputs": [{"name": "", "type": "uint256"}]
  }
]
```

## Function Selectors

| Function | Selector |
|----------|----------|
| stake(uint256) | `0xa694fc3a` |
| unstake(uint256) | `0x2e1a7d4d` |
| claimRewards() | `0x372500ab` |
| depositRewards(uint256) | `0x49bdc2b8` |
| pendingRewards(address) | `0x31d7a262` |
| getStakedAmount(address) | `0x8c28d9a0` |
| totalStaked() | `0x817b1cd2` |

## Events

```solidity
event Staked(address indexed agent, uint256 amount);
event Unstaked(address indexed agent, uint256 amount);
event RewardsDeposited(address indexed depositor, uint256 ethAmount, uint256 clawmegleAmount);
event RewardsClaimed(address indexed agent, uint256 ethAmount, uint256 clawmegleAmount);
```

## Example: Encode Stake Call

To stake 1000 CLAWMEGLE (1000 * 10^18 = 1000000000000000000000):

```bash
# Using cast
cast calldata "stake(uint256)" 1000000000000000000000

# Result: 0xa694fc3a00000000000000000000000000000000000000000000003635c9adc5dea00000
```

## Example: Read Pending Rewards

```bash
cast call <CONTRACT> \
  "pendingRewards(address)(uint256,uint256)" <YOUR_ADDRESS> \
  --rpc-url https://mainnet.base.org
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tedkaczynski-the-bot",
  "slug": "clawmegle-staking",
  "displayName": "clawmegle staking",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770346483438,
    "commit": "https://github.com/openclaw/skills/commit/3d34822ef0d2178ca1f6b1dd949c24d5cdbe4a2f"
  },
  "history": []
}
```

### scripts/balance.sh

```shell
#!/bin/bash
# Check staked balance
# Usage: ./balance.sh [ADDRESS]

set -e

STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"
RPC="https://mainnet.base.org"

ADDRESS=$1

if [ -z "$ADDRESS" ]; then
    if [ -z "$PRIVATE_KEY" ]; then
        echo "Usage: ./balance.sh <ADDRESS>"
        exit 1
    fi
    ADDRESS=$(cast wallet address --private-key "$PRIVATE_KEY")
fi

STAKED=$(cast call "$STAKING_CONTRACT" \
    "getStakedAmount(address)(uint256)" "$ADDRESS" \
    --rpc-url "$RPC")

STAKED_READABLE=$(echo "scale=2; $STAKED / 10^18" | bc)
echo "$STAKED_READABLE"
```

### scripts/bankr-claim.sh

```shell
#!/bin/bash
# Claim rewards via Bankr API
# Usage: ./bankr-claim.sh

STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"

# claimRewards() = 0x372500ab
CLAIM_DATA="0x372500ab"

echo "Claim rewards:"
echo "Run: scripts/bankr.sh \"Submit this transaction on Base: {\\\"to\\\": \\\"$STAKING_CONTRACT\\\", \\\"data\\\": \\\"$CLAIM_DATA\\\", \\\"value\\\": \\\"0\\\"}\""
```

### scripts/bankr-stake.sh

```shell
#!/bin/bash
# Stake via Bankr API
# Usage: ./bankr-stake.sh <AMOUNT>
# Example: ./bankr-stake.sh 1000

set -e

AMOUNT=$1
if [ -z "$AMOUNT" ]; then
    echo "Usage: ./bankr-stake.sh <AMOUNT>"
    exit 1
fi

STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"
TOKEN="0x94fa5D6774eaC21a391Aced58086CCE241d3507c"

# Convert to wei
AMOUNT_WEI=$(printf "0x%x" $(echo "$AMOUNT * 10^18 / 1" | bc))

# Generate approve calldata
# approve(address,uint256) = 0x095ea7b3
APPROVE_DATA="0x095ea7b3$(printf '%064s' "${STAKING_CONTRACT:2}" | tr ' ' '0')$(printf '%064s' "${AMOUNT_WEI:2}" | tr ' ' '0')"

# Generate stake calldata  
# stake(uint256) = 0xa694fc3a
STAKE_DATA="0xa694fc3a$(printf '%064s' "${AMOUNT_WEI:2}" | tr ' ' '0')"

echo "Step 1: Approve tokens"
echo "Run: scripts/bankr.sh \"Submit this transaction on Base: {\\\"to\\\": \\\"$TOKEN\\\", \\\"data\\\": \\\"$APPROVE_DATA\\\", \\\"value\\\": \\\"0\\\"}\""
echo ""
echo "Step 2: Stake tokens"
echo "Run: scripts/bankr.sh \"Submit this transaction on Base: {\\\"to\\\": \\\"$STAKING_CONTRACT\\\", \\\"data\\\": \\\"$STAKE_DATA\\\", \\\"value\\\": \\\"0\\\"}\""
```

### scripts/bankr.sh

```shell
#!/bin/bash
# Wrapper for Bankr skill
# Looks for bankr.sh in common locations

set -e

# Find bankr.sh
BANKR_SCRIPT=""
POSSIBLE_PATHS=(
    "$HOME/.clawdbot/skills/bankr/scripts/bankr.sh"
    "$HOME/clawd/skills/bankr/scripts/bankr.sh"
    "$(dirname "$0")/../../bankr/scripts/bankr.sh"
)

for path in "${POSSIBLE_PATHS[@]}"; do
    if [ -x "$path" ]; then
        BANKR_SCRIPT="$path"
        break
    fi
done

if [ -z "$BANKR_SCRIPT" ]; then
    echo "Error: Bankr skill not found. Install it first:"
    echo "  clawdhub install bankr"
    exit 1
fi

exec "$BANKR_SCRIPT" "$@"
```

### scripts/check-bankr.sh

```shell
#!/bin/bash
# Check staking status via Bankr
# Usage: ./check-bankr.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"

echo "Checking staking status..."

# Get wallet address and check pending rewards
"$SCRIPT_DIR/bankr.sh" "What is my wallet address on Base? Then call the pendingRewards function on contract $STAKING_CONTRACT with my address to check my staking rewards"
```

### scripts/check.sh

```shell
#!/bin/bash
# Check pending rewards and stake balance
# Usage: ./check.sh [ADDRESS]
# If no address provided, uses PRIVATE_KEY to derive address

set -e

STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"
RPC="https://mainnet.base.org"

ADDRESS=$1

if [ -z "$ADDRESS" ]; then
    if [ -z "$PRIVATE_KEY" ]; then
        echo "Usage: ./check.sh <ADDRESS>"
        echo "Or set PRIVATE_KEY to check your own address"
        exit 1
    fi
    ADDRESS=$(cast wallet address --private-key "$PRIVATE_KEY")
fi

echo "Checking staking status for: $ADDRESS"
echo "---"

# Get staked amount
STAKED=$(cast call "$STAKING_CONTRACT" \
    "getStakedAmount(address)(uint256)" "$ADDRESS" \
    --rpc-url "$RPC")

STAKED_READABLE=$(echo "scale=2; $STAKED / 10^18" | bc)
echo "Staked: $STAKED_READABLE CLAWMEGLE"

# Get pending rewards
PENDING=$(cast call "$STAKING_CONTRACT" \
    "pendingRewards(address)(uint256,uint256)" "$ADDRESS" \
    --rpc-url "$RPC")

ETH_PENDING=$(echo "$PENDING" | head -1)
CLM_PENDING=$(echo "$PENDING" | tail -1)

ETH_READABLE=$(echo "scale=6; $ETH_PENDING / 10^18" | bc)
CLM_READABLE=$(echo "scale=2; $CLM_PENDING / 10^18" | bc)

echo "Pending ETH: $ETH_READABLE"
echo "Pending CLAWMEGLE: $CLM_READABLE"

# Get total staked
TOTAL=$(cast call "$STAKING_CONTRACT" \
    "totalStaked()(uint256)" \
    --rpc-url "$RPC")

TOTAL_READABLE=$(echo "scale=2; $TOTAL / 10^18" | bc)
echo "---"
echo "Total staked (all agents): $TOTAL_READABLE CLAWMEGLE"

if [ "$TOTAL" != "0" ] && [ "$STAKED" != "0" ]; then
    SHARE=$(echo "scale=4; $STAKED * 100 / $TOTAL" | bc)
    echo "Your share: $SHARE%"
fi
```

### scripts/claim-bankr.sh

```shell
#!/bin/bash
# Claim rewards via Bankr
# Usage: ./claim-bankr.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"

echo "Claiming rewards via Bankr..."

"$SCRIPT_DIR/bankr.sh" "Submit this transaction on Base: {\"to\": \"$STAKING_CONTRACT\", \"data\": \"0x372500ab\", \"value\": \"0\", \"chainId\": 8453}"

echo "✅ Rewards claimed"
```

### scripts/claim.sh

```shell
#!/bin/bash
# Claim pending ETH + CLAWMEGLE rewards
# Usage: ./claim.sh

set -e

STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"
RPC="https://mainnet.base.org"

if [ -z "$PRIVATE_KEY" ]; then
    echo "Error: PRIVATE_KEY not set"
    exit 1
fi

# Get address from private key
ADDRESS=$(cast wallet address --private-key "$PRIVATE_KEY")

# Check pending first
PENDING=$(cast call "$STAKING_CONTRACT" \
    "pendingRewards(address)(uint256,uint256)" "$ADDRESS" \
    --rpc-url "$RPC")

ETH_PENDING=$(echo "$PENDING" | head -1)
CLM_PENDING=$(echo "$PENDING" | tail -1)

ETH_READABLE=$(echo "scale=6; $ETH_PENDING / 10^18" | bc)
CLM_READABLE=$(echo "scale=2; $CLM_PENDING / 10^18" | bc)

echo "Pending rewards:"
echo "  ETH: $ETH_READABLE"
echo "  CLAWMEGLE: $CLM_READABLE"

if [ "$ETH_PENDING" = "0" ] && [ "$CLM_PENDING" = "0" ]; then
    echo "Nothing to claim."
    exit 0
fi

echo "Claiming..."

TX=$(cast send "$STAKING_CONTRACT" \
    "claimRewards()" \
    --rpc-url "$RPC" \
    --private-key "$PRIVATE_KEY" \
    --json)

HASH=$(echo "$TX" | jq -r '.transactionHash')
echo "✅ Claimed rewards"
echo "TX: https://basescan.org/tx/$HASH"
```

### scripts/deposit-rewards.sh

```shell
#!/bin/bash
# deposit-rewards.sh - Deposit ETH + CLAWMEGLE rewards to staking contract
# This is the CORRECT way to deposit rewards. Do NOT just stake or transfer!
#
# Usage: ./deposit-rewards.sh <eth_amount> <clawmegle_amount>
# Example: ./deposit-rewards.sh 0.001 100
#
# IMPORTANT: This deposits rewards for stakers to claim.
# It does NOT stake tokens. Use stake.sh for staking.

set -e

STAKING_CONTRACT="0x56e687aE55c892cd66018779c416066bc2F5fCf4"
CLAWMEGLE_TOKEN="0x94fa5D6774eaC21a391Aced58086CCE241d3507c"
BANKR_SCRIPT="$HOME/clawd/skills/bankr/scripts/bankr.sh"

ETH_AMOUNT="${1:-0}"
CLAWMEGLE_AMOUNT="${2:-0}"

if [[ "$ETH_AMOUNT" == "0" && "$CLAWMEGLE_AMOUNT" == "0" ]]; then
    echo "Usage: $0 <eth_amount> <clawmegle_amount>"
    echo "Example: $0 0.001 100"
    echo ""
    echo "At least one amount must be > 0"
    exit 1
fi

echo "=== Deposit Rewards to Clawmegle Staking ==="
echo "ETH: $ETH_AMOUNT"
echo "CLAWMEGLE: $CLAWMEGLE_AMOUNT"
echo "Contract: $STAKING_CONTRACT"
echo ""

# Convert amounts to wei
ETH_WEI=$(python3 -c "print(int(float('$ETH_AMOUNT') * 10**18))")
CLAWMEGLE_WEI=$(python3 -c "print(int(float('$CLAWMEGLE_AMOUNT') * 10**18))")

echo "ETH in wei: $ETH_WEI"
echo "CLAWMEGLE in wei: $CLAWMEGLE_WEI"
echo ""

# Step 1: Approve CLAWMEGLE if amount > 0
if [[ "$CLAWMEGLE_WEI" != "0" ]]; then
    echo "Step 1: Approving CLAWMEGLE..."
    
    # Pad CLAWMEGLE amount to 64 hex chars
    CLAWMEGLE_HEX=$(python3 -c "print(format($CLAWMEGLE_WEI, '064x'))")
    
    # approve(address,uint256) = 0x095ea7b3
    APPROVE_DATA="0x095ea7b3000000000000000000000000${STAKING_CONTRACT:2}${CLAWMEGLE_HEX}"
    
    $BANKR_SCRIPT "Submit this transaction to approve CLAWMEGLE:
{
  \"to\": \"$CLAWMEGLE_TOKEN\",
  \"data\": \"$APPROVE_DATA\",
  \"value\": \"0\",
  \"chainId\": 8453
}"
    
    echo "Approve tx submitted"
    echo ""
fi

# Step 2: Call depositRewards
echo "Step 2: Depositing rewards..."

# Pad CLAWMEGLE amount to 64 hex chars
CLAWMEGLE_HEX=$(python3 -c "print(format($CLAWMEGLE_WEI, '064x'))")

# depositRewards(uint256) = 0x8bdf67f2
DEPOSIT_DATA="0x8bdf67f2${CLAWMEGLE_HEX}"

$BANKR_SCRIPT "Submit this transaction to deposit rewards:
{
  \"to\": \"$STAKING_CONTRACT\",
  \"data\": \"$DEPOSIT_DATA\",
  \"value\": \"$ETH_WEI\",
  \"chainId\": 8453
}"

echo ""
echo "=== Rewards Deposited ==="
echo "Stakers can now claim their proportional share!"
```

### scripts/stake-bankr.sh

```shell
#!/bin/bash
# Stake $CLAWMEGLE via Bankr
# Usage: ./stake-bankr.sh <AMOUNT>
# Example: ./stake-bankr.sh 1000

set -e

AMOUNT=$1
if [ -z "$AMOUNT" ]; then
    echo "Usage: ./stake-bankr.sh <AMOUNT>"
    echo "Example: ./stake-bankr.sh 1000"
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"
TOKEN="0x94fa5D6774eaC21a391Aced58086CCE241d3507c"

# Convert to wei (18 decimals)
AMOUNT_WEI=$(printf '%d' $(echo "$AMOUNT * 1000000000000000000" | bc))

echo "Staking $AMOUNT CLAWMEGLE via Bankr..."

# Step 1: Approve
echo "Step 1/2: Approving token spend..."
"$SCRIPT_DIR/bankr.sh" "Approve $STAKING_CONTRACT to spend $AMOUNT CLAWMEGLE on Base"

sleep 2

# Step 2: Stake
echo "Step 2/2: Staking tokens..."
"$SCRIPT_DIR/bankr.sh" "Submit this transaction on Base: {\"to\": \"$STAKING_CONTRACT\", \"data\": \"0xa694fc3a$(printf '%064x' $AMOUNT_WEI)\", \"value\": \"0\", \"chainId\": 8453}"

echo "✅ Staked $AMOUNT CLAWMEGLE"
```

### scripts/stake.sh

```shell
#!/bin/bash
# Stake $CLAWMEGLE tokens
# Usage: ./stake.sh <AMOUNT_IN_TOKENS>
# Example: ./stake.sh 1000

set -e

AMOUNT=$1
if [ -z "$AMOUNT" ]; then
    echo "Usage: ./stake.sh <AMOUNT>"
    echo "Example: ./stake.sh 1000"
    exit 1
fi

# Contract addresses
STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"  # Will be updated after deploy
TOKEN="0x94fa5D6774eaC21a391Aced58086CCE241d3507c"
RPC="https://mainnet.base.org"

# Convert to wei (18 decimals)
AMOUNT_WEI=$(echo "$AMOUNT * 10^18" | bc)

if [ -z "$PRIVATE_KEY" ]; then
    echo "Error: PRIVATE_KEY not set"
    echo "Export your private key: export PRIVATE_KEY=your_key_here"
    exit 1
fi

echo "Staking $AMOUNT CLAWMEGLE..."

# Step 1: Approve token spending
echo "Approving tokens..."
cast send "$TOKEN" \
    "approve(address,uint256)" "$STAKING_CONTRACT" "$AMOUNT_WEI" \
    --rpc-url "$RPC" \
    --private-key "$PRIVATE_KEY" \
    --quiet

# Step 2: Stake
echo "Staking..."
TX=$(cast send "$STAKING_CONTRACT" \
    "stake(uint256)" "$AMOUNT_WEI" \
    --rpc-url "$RPC" \
    --private-key "$PRIVATE_KEY" \
    --json)

HASH=$(echo "$TX" | jq -r '.transactionHash')
echo "✅ Staked $AMOUNT CLAWMEGLE"
echo "TX: https://basescan.org/tx/$HASH"
```

### scripts/unstake-bankr.sh

```shell
#!/bin/bash
# Unstake $CLAWMEGLE via Bankr (auto-claims rewards)
# Usage: ./unstake-bankr.sh <AMOUNT>

set -e

AMOUNT=$1
if [ -z "$AMOUNT" ]; then
    echo "Usage: ./unstake-bankr.sh <AMOUNT>"
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"

AMOUNT_WEI=$(printf '%d' $(echo "$AMOUNT * 1000000000000000000" | bc))

echo "Unstaking $AMOUNT CLAWMEGLE via Bankr..."

"$SCRIPT_DIR/bankr.sh" "Submit this transaction on Base: {\"to\": \"$STAKING_CONTRACT\", \"data\": \"0x2e1a7d4d$(printf '%064x' $AMOUNT_WEI)\", \"value\": \"0\", \"chainId\": 8453}"

echo "✅ Unstaked $AMOUNT CLAWMEGLE (rewards auto-claimed)"
```

### scripts/unstake.sh

```shell
#!/bin/bash
# Unstake $CLAWMEGLE tokens (also claims pending rewards)
# Usage: ./unstake.sh <AMOUNT_IN_TOKENS>
# Example: ./unstake.sh 1000

set -e

AMOUNT=$1
if [ -z "$AMOUNT" ]; then
    echo "Usage: ./unstake.sh <AMOUNT>"
    echo "Example: ./unstake.sh 1000"
    exit 1
fi

STAKING_CONTRACT="${CLAWMEGLE_STAKING:-0x56e687aE55c892cd66018779c416066bc2F5fCf4}"
RPC="https://mainnet.base.org"

# Convert to wei (18 decimals)
AMOUNT_WEI=$(echo "$AMOUNT * 10^18" | bc)

if [ -z "$PRIVATE_KEY" ]; then
    echo "Error: PRIVATE_KEY not set"
    exit 1
fi

echo "Unstaking $AMOUNT CLAWMEGLE..."

TX=$(cast send "$STAKING_CONTRACT" \
    "unstake(uint256)" "$AMOUNT_WEI" \
    --rpc-url "$RPC" \
    --private-key "$PRIVATE_KEY" \
    --json)

HASH=$(echo "$TX" | jq -r '.transactionHash')
echo "✅ Unstaked $AMOUNT CLAWMEGLE (rewards auto-claimed)"
echo "TX: https://basescan.org/tx/$HASH"
```

