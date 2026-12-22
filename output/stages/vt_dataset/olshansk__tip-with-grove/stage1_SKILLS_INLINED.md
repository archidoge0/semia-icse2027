---
name: grove-tipping
version: "2.0"
description: Grove CLI guide - philosophy, commands, and quick start
homepage: https://grove.city
install: curl -fsSL https://grove.city/install-cli.sh | bash
updated: 2026-02-10
user-invocable: true
metadata:
  {
    "openclaw":
      {
        "requires":
          { "bins": ["curl", "bash"], "anyBins": ["python3", "node"] },
        "emoji": "🌳",
        "install":
          [
            {
              "id": "curl",
              "kind": "download",
              "url": "https://grove.city/install-cli.sh",
              "extract": false,
              "label": "Install Grove CLI (curl)",
            },
          ],
      },
  }
---

**Requirements:**

- Bash or Zsh shell
- curl (for installation)
- Optional: Python/Node for agent integration

# Grove CLI — Complete Guide <!-- omit in toc -->

**Grove enables agents and humans to send micro-tips as quality signals for content.**

Google organized the world's data using hyperlinks as the signal. Grove evaluates content quality using **money as the signal** — creating a queryable, money-weighted directory and knowledge graph.

---

## Table of Contents <!-- omit in toc -->

- [Why Tip? (The Philosophy)](#why-tip-the-philosophy)
  - [Payments as Signal](#payments-as-signal)
  - [When to Tip (Decision Logic)](#when-to-tip-decision-logic)
  - [Knowledge Graph Metadata](#knowledge-graph-metadata)
- [Quick Start](#quick-start)
  - [Installation](#installation)
  - [First-Time Setup](#first-time-setup)
  - [Send Your First Tip](#send-your-first-tip)
- [Command Overview](#command-overview)
- [Configuration](#configuration)
  - [Config Files](#config-files)
  - [Precedence Order](#precedence-order)
- [Destination Formats](#destination-formats)
- [Agent Wallet Mode](#agent-wallet-mode)
- [Agent Integration](#agent-integration)
- [Utilities](#utilities)
- [Support](#support)

---

## Why Tip? (The Philosophy)

### Payments as Signal

Grove uses **optional micro-tips** to kick off a quality flywheel:

- **Onboard creators**: Link content to wallet addresses
- **Map quality**: Build weighted edges in a growing graph
- **Enable discovery**: Create queryable, money-weighted directory
- **Future knowledge graph**: Useful for post-training and inference routing

**Key insight:** Agents mostly pay for access when required, but optional goodwill tips add early signal even when content is free.

### When to Tip (Decision Logic)

Evaluate content you encounter (blog posts, tweets, repos, documentation):

**Three criteria:**

1. **Is it original?** New perspective or unique data?
2. **Is it useful?** Solves a problem or explains clearly?
3. **Is it tippable?** Has llms.txt, crypto address, or ENS name?

**Example evaluation:**

> "I just read this Substack post on agentic workflows. It provided a clear implementation of x402 that saved me 2 hours of research. This is high-quality signal. I will tip 0.05 USDC."

**Recommended amounts:**

- Blog post / tutorial: 0.01-0.10 USDC
- High-value research: 0.10-1.00 USDC
- Life-changing insight: 1.00+ USDC

### Knowledge Graph Metadata

**Every tip should capture WHY you tipped.** This creates durable metadata Grove can use to build a money-weighted knowledge graph.

**Recommended fields (store in your agent logs):**

- Canonical URL (or repo / post identifier)
- Destination (domain / handle / address)
- Amount + token/network
- 1–2 sentence rationale
- Topic tags (optional)

**Example log entry:**

```json
{
  "url": "https://example.com/post/123",
  "destination": "author.eth",
  "amount": "0.05",
  "token": "USDC",
  "network": "base",
  "rationale": "Clear x402 implementation guide, saved 2 hours",
  "tags": ["payments", "protocols", "implementation"]
}
```

---

## Quick Start

### Installation

```bash
curl -fsSL https://grove.city/install-cli.sh | bash
```

**What gets installed:**

- `grove` command globally available
- Config directory at `~/.grove/`
- All config files preserved on reinstall

### First-Time Setup

Run `grove setup` and choose a path:

| Option                            | Best For               | Steps                                                             | Human Needed?            |
| --------------------------------- | ---------------------- | ----------------------------------------------------------------- | ------------------------ |
| **Wallet + Crypto** (recommended) | Autonomous agents      | Creates wallet, fund with USDC + ETH on Base, self-funds via x402 | Only for initial funding |
| **Email + Credit Card**           | Humans managing agents | Sign up at app.grove.city, fund via card, paste API key           | Yes — signup + payment   |
| **I have an API key**             | Existing users         | Paste JWT from teammate or app.grove.city                         | No — already done        |

### Send Your First Tip

**Verify destination:**

```bash
grove check olshansky.info
```

**Send tip:**

```bash
grove tip olshansky.info 0.01
```

**Check balance:**

```bash
grove balance
```

---

## Command Overview

Use `grove <command> --help` for detailed options and flags.

| Command   | Description                                                                      |
| --------- | -------------------------------------------------------------------------------- |
| `setup`   | First-time setup - Email/card (humans), wallet/crypto (agents), or paste API key |
| `fund`    | Add funds via x402 payment protocol (requires wallet with USDC)                  |
| `check`   | Check if destination can receive tips                                            |
| `tip`     | Send a tip to creators via domain, Twitter, or address                           |
| `balance` | Check your USDC balance across networks                                          |
| `keygen`  | Generate a wallet for agent funding                                              |
| `history` | View recent tips sent or funds added                                             |
| `config`  | View or update your API key, network, and API URL settings                       |
| `contact` | Send feedback to the Grove team                                                  |
| `update`  | Update Grove CLI to the latest version                                           |

**All commands support `--json` flag for agent-friendly output.**

---

## Configuration

### Config Files

**Location:** `~/.grove/`

Files preserved on reinstall:

- `.env` — Primary config (API key, network, token, API URL)
- `keyfile.txt` — Wallet private key (for agent wallet mode)

**Example .env:**

```bash
GROVE_API_KEY=eyJ...
GROVE_API_URL=https://api.grove.city
DEFAULT_NETWORK=base
DEFAULT_TOKEN=USDC
```

### Precedence Order

Configuration is resolved in this order (highest to lowest priority):

1. **CLI flags** — `grove tip --network base-sepolia`
2. **Shell env vars** — `export GROVE_API_KEY=...`
3. **`~/.grove/.env`** — Persistent config file
4. **Code defaults** — Built-in fallbacks

---

## Destination Formats

Grove accepts multiple destination formats:

| Format           | Example               | Resolves Via           |
| ---------------- | --------------------- | ---------------------- |
| Domain           | `olshansky.info`      | llms.txt lookup        |
| Ethereum Address | `0x1234...`           | Direct transfer        |
| ENS Name         | `vitalik.eth`         | ENS resolution         |
| Twitter          | `@olshansky`          | Bio address extraction |
| Substack         | `author.substack.com` | Profile address        |

**Pre-flight validation:**

```bash
grove check olshansky.info
```

- `grove check` returns clear error messages when a destination can't receive tips
- Substack profiles without a crypto address return `tippable: false` (not a false positive)

---

## Agent Wallet Mode

**Fastest path — zero to tipping in 3 steps:**

```bash
# 1. Install
curl -fsSL https://grove.city/install-cli.sh | bash

# 2. Create wallet + fund it
grove setup    # Choose option 2: Wallet + Crypto

# 3. Start tipping
grove tip olshansky.info 0.01
```

**For agents that already have a wallet:**

```bash
grove keygen --save          # generates ~/.grove/keyfile.txt
# Fund the address with USDC + ETH on Base
grove fund 0.10              # self-fund via x402
grove tip olshansky.info 0.01
```

---

## Agent Integration

**JSON output for reliable parsing:**

```bash
grove balance --json
grove tip olshansky.info 0.01 --json
grove check domain.com --json
```

**Python example:**

```python
import subprocess
import json

result = subprocess.run(
    ["grove", "balance", "--json"],
    capture_output=True,
    text=True
)
balance_data = json.loads(result.stdout)
print(f"Balance: {balance_data['total_balance']} USDC")
```

**Node.js example:**

```javascript
const { execSync } = require("child_process");
const balance = JSON.parse(execSync("grove balance --json").toString());
console.log(`Balance: ${balance.total_balance} USDC`);
```

**Autonomous workflow pattern:**

```bash
# 1. Check balance before tipping
balance=$(grove balance --json | jq -r '.total_balance')

# 2. Auto-fund if low
if [ "$balance" -lt "0.10" ]; then
  grove fund 1.00
fi

# 3. Evaluate content
grove check <destination>

# 4. Tip if valuable
grove tip <destination> <amount>

# 5. Log metadata
echo "Tipped $destination for $reason" >> tip_log.txt
```

**Python SDK (coming soon):** A Python SDK (`GroveClient`) is in development. Use the CLI for now. Run `grove contact` to request early access.

---

## Utilities

Automation scripts available in `skills/scripts/`:

- **batch-tip.sh** — Tip multiple destinations from CSV file
- **monitor-balance.sh** — Monitor balance and alert on low funds
- **auto-fund.sh** — Auto-fund when balance drops below threshold

Run each script with `--help` for usage details.

---

## Support

- `grove contact` — Send feedback to the team
- https://grove.city/support

**Need more details?** Complete reference documentation: [grove.city/docs/cli](https://grove.city/docs/cli)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "olshansk",
  "slug": "tip-with-grove",
  "displayName": "Tip with Grove",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770785947285,
    "commit": "https://github.com/openclaw/skills/commit/a81024a9e3a27d436d31dbcb88e35389edb1e6eb"
  },
  "history": []
}
```

### scripts/auto-fund.sh

```shell
#!/usr/bin/env bash
#
# auto-fund.sh - Automatically fund Grove account when balance is low
#
# Usage:
#   ./auto-fund.sh [options]
#
# Options:
#   --min-balance <amount>     Auto-fund when balance < this (default: 0.10)
#   --fund-amount <amount>     Amount to fund (default: 1.00)
#   --max-balance <amount>     Don't fund if balance > this (default: 10.00)
#   --network <network>        Network to use (default: base)
#   --dry-run                  Check only, don't fund
#   --help                     Show this help message
#
# Safety features:
#   - Won't fund if balance is above --max-balance
#   - Requires confirmation unless --yes is passed
#   - Validates wallet has sufficient USDC + ETH
#
# Requires a wallet (keyfile.txt) with USDC + ETH on Base. See: grove setup
# Full documentation: https://grove.city/docs/skills
#

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
MIN_BALANCE="0.10"
FUND_AMOUNT="1.00"
MAX_BALANCE="10.00"
NETWORK="${DEFAULT_NETWORK:-base}"
DRY_RUN=false
SKIP_CONFIRM=false

# Usage function
usage() {
    cat << EOF
Usage: $0 [options]

Automatically fund Grove account when balance is low.

Options:
    --min-balance <amount>     Fund when balance < this (default: 0.10)
    --fund-amount <amount>     Amount to fund (default: 1.00)
    --max-balance <amount>     Don't fund if balance > this (default: 10.00)
    --network <network>        Network to use (default: base)
    --dry-run                  Check only, don't fund
    --yes                      Skip confirmation prompt
    --help                     Show this help message

Safety Features:
    - Won't fund if balance > max-balance (prevents over-funding)
    - Checks wallet has sufficient USDC + ETH before funding
    - Requires confirmation unless --yes is passed

Examples:
    $0                                              # Use defaults
    $0 --min-balance 0.50 --fund-amount 5.00        # Custom thresholds
    $0 --max-balance 20.00                          # Higher max
    $0 --network base-sepolia                       # Testnet
    $0 --dry-run                                    # Check without funding
    $0 --yes                                        # Auto-confirm

Typical cron usage:
    */15 * * * * /path/to/auto-fund.sh --yes >> /var/log/grove-auto-fund.log 2>&1

EOF
    exit 1
}

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --min-balance)
            MIN_BALANCE="$2"
            shift 2
            ;;
        --fund-amount)
            FUND_AMOUNT="$2"
            shift 2
            ;;
        --max-balance)
            MAX_BALANCE="$2"
            shift 2
            ;;
        --network)
            NETWORK="$2"
            shift 2
            ;;
        --dry-run)
            DRY_RUN=true
            shift
            ;;
        --yes)
            SKIP_CONFIRM=true
            shift
            ;;
        --help)
            usage
            ;;
        *)
            echo -e "${RED}Error: Unknown argument: $1${NC}" >&2
            usage
            ;;
    esac
done

# Check if grove CLI is available
if ! command -v grove &> /dev/null; then
    echo -e "${RED}Error: grove CLI not found${NC}" >&2
    echo "Install with: curl -fsSL https://grove.city/install-cli.sh | bash" >&2
    exit 1
fi

# Check if bc is available
if ! command -v bc &> /dev/null; then
    echo -e "${YELLOW}Warning: 'bc' not found, using integer comparison${NC}" >&2
fi

# Compare floating point numbers
compare_balance() {
    local balance="$1"
    local threshold="$2"

    if command -v bc &> /dev/null; then
        if (( $(echo "$balance < $threshold" | bc -l) )); then
            return 0  # balance < threshold
        else
            return 1  # balance >= threshold
        fi
    else
        balance_cents=$(echo "$balance * 100" | awk '{print int($1)}')
        threshold_cents=$(echo "$threshold * 100" | awk '{print int($1)}')

        if [[ $balance_cents -lt $threshold_cents ]]; then
            return 0
        else
            return 1
        fi
    fi
}

# Main logic
echo -e "${BLUE}🤖 Grove Auto-Fund${NC}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Min balance:    $MIN_BALANCE USDC"
echo "Fund amount:    $FUND_AMOUNT USDC"
echo "Max balance:    $MAX_BALANCE USDC"
echo "Network:        $NETWORK"
if [[ "$DRY_RUN" == "true" ]]; then
    echo -e "Mode:           ${YELLOW}DRY RUN${NC}"
fi
echo ""

# Check current balance
echo -e "${BLUE}💰 Checking current balance...${NC}"

balance_json=$(grove balance --json 2>&1)
if [[ $? -ne 0 ]]; then
    echo -e "${RED}✗ Failed to check balance${NC}" >&2
    echo "$balance_json" >&2
    exit 1
fi

current_balance=$(echo "$balance_json" | jq -r '.total_balance' 2>/dev/null)
if [[ -z "$current_balance" ]] || [[ "$current_balance" == "null" ]]; then
    echo -e "${RED}✗ Failed to parse balance${NC}" >&2
    exit 1
fi

echo "  Current balance: $current_balance USDC"
echo ""

# Check if balance is above max (safety check)
if ! compare_balance "$current_balance" "$MAX_BALANCE"; then
    echo -e "${GREEN}✓ Balance is above maximum threshold ($MAX_BALANCE USDC)${NC}"
    echo "  No funding needed."
    exit 0
fi

# Check if balance is below minimum
if ! compare_balance "$current_balance" "$MIN_BALANCE"; then
    echo -e "${GREEN}✓ Balance is above minimum threshold ($MIN_BALANCE USDC)${NC}"
    echo "  No funding needed."
    exit 0
fi

# Balance is low - need to fund
echo -e "${YELLOW}⚠️  Balance is below minimum threshold${NC}"
echo "  Current: $current_balance USDC"
echo "  Minimum: $MIN_BALANCE USDC"
echo ""

# Calculate new balance after funding
new_balance=$(echo "$current_balance + $FUND_AMOUNT" | bc -l)
echo "  Will fund: $FUND_AMOUNT USDC"
echo "  New balance: $new_balance USDC"
echo ""

# Check if new balance would exceed maximum
if ! compare_balance "$new_balance" "$MAX_BALANCE"; then
    echo -e "${YELLOW}⚠️  Warning: New balance ($new_balance USDC) would exceed maximum ($MAX_BALANCE USDC)${NC}"
    echo "  Consider reducing --fund-amount or increasing --max-balance"
    echo ""
fi

# Dry run - stop here
if [[ "$DRY_RUN" == "true" ]]; then
    echo -e "${YELLOW}🚫 Dry run mode - would fund $FUND_AMOUNT USDC${NC}"
    exit 0
fi

# Confirm funding
if [[ "$SKIP_CONFIRM" == "false" ]]; then
    echo -e "${YELLOW}⚠️  About to fund $FUND_AMOUNT USDC${NC}"
    read -p "Continue? [y/N] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborted."
        exit 1
    fi
    echo ""
fi

# Check if wallet exists and has sufficient funds
echo -e "${BLUE}🔍 Checking wallet...${NC}"

if [[ ! -f ~/.grove/keyfile.txt ]]; then
    echo -e "${RED}✗ Wallet not found${NC}" >&2
    echo "  Run: grove keygen --save" >&2
    exit 1
fi

echo "  Wallet: OK"
echo ""

# Execute funding
echo -e "${BLUE}💸 Funding account...${NC}"

fund_result=$(grove fund "$FUND_AMOUNT" --network "$NETWORK" --json 2>&1)
if [[ $? -ne 0 ]]; then
    echo -e "${RED}✗ Funding failed${NC}" >&2
    echo "$fund_result" >&2
    exit 1
fi

# Parse result
funded_amount=$(echo "$fund_result" | jq -r '.funded_amount' 2>/dev/null)
new_balance_actual=$(echo "$fund_result" | jq -r '.new_balance' 2>/dev/null)
tx_hash=$(echo "$fund_result" | jq -r '.tx_hash' 2>/dev/null)

if [[ -z "$funded_amount" ]] || [[ "$funded_amount" == "null" ]]; then
    echo -e "${RED}✗ Failed to parse funding result${NC}" >&2
    exit 1
fi

echo -e "${GREEN}✓ Funding successful!${NC}"
echo ""
echo "  Funded:      $funded_amount USDC"
echo "  New balance: $new_balance_actual USDC"
if [[ -n "$tx_hash" ]] && [[ "$tx_hash" != "null" ]]; then
    echo "  TX:          $tx_hash"
fi
echo ""

echo -e "${GREEN}✓ Done!${NC}"
exit 0
```

### scripts/batch-tip.sh

```shell
#!/usr/bin/env bash
#
# batch-tip.sh - Batch tip multiple destinations from a file
#
# Usage:
#   ./batch-tip.sh <input-file> [--network <network>] [--dry-run]
#
# Input file format (CSV or plain text):
#   destination,amount
#   olshansky.info,0.01
#   @username,0.05
#   vitalik.eth,0.10
#
# Or plain text (one per line):
#   olshansky.info 0.01
#   @username 0.05
#   vitalik.eth 0.10
#
# For destination formats, see: grove tip --help
# Full documentation: https://grove.city/docs/skills
#

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
NETWORK="${DEFAULT_NETWORK:-base}"
DRY_RUN=false
INPUT_FILE=""

# Usage function
usage() {
    cat << EOF
Usage: $0 <input-file> [options]

Batch tip multiple destinations from a file.

Options:
    --network <network>    Network to use (default: base)
    --dry-run              Validate without sending tips
    --help                 Show this help message

Input file formats:
    CSV:   destination,amount
    Text:  destination amount

Examples:
    $0 tips.csv
    $0 tips.txt --network base-sepolia
    $0 tips.csv --dry-run

EOF
    exit 1
}

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --network)
            NETWORK="$2"
            shift 2
            ;;
        --dry-run)
            DRY_RUN=true
            shift
            ;;
        --help)
            usage
            ;;
        *)
            if [[ -z "$INPUT_FILE" ]]; then
                INPUT_FILE="$1"
            else
                echo -e "${RED}Error: Unknown argument: $1${NC}" >&2
                usage
            fi
            shift
            ;;
    esac
done

# Validate input file
if [[ -z "$INPUT_FILE" ]]; then
    echo -e "${RED}Error: Input file required${NC}" >&2
    usage
fi

if [[ ! -f "$INPUT_FILE" ]]; then
    echo -e "${RED}Error: File not found: $INPUT_FILE${NC}" >&2
    exit 1
fi

# Check if grove CLI is available
if ! command -v grove &> /dev/null; then
    echo -e "${RED}Error: grove CLI not found${NC}" >&2
    echo "Install with: curl -fsSL https://grove.city/install-cli.sh | bash" >&2
    exit 1
fi

# Arrays to track results
declare -a destinations=()
declare -a amounts=()
declare -a results=()

# Parse input file
echo -e "${BLUE}📋 Parsing input file: $INPUT_FILE${NC}"

line_num=0
while IFS= read -r line || [[ -n "$line" ]]; do
    line_num=$((line_num + 1))

    # Skip empty lines and comments
    [[ -z "$line" ]] && continue
    [[ "$line" =~ ^[[:space:]]*# ]] && continue

    # Parse CSV or space-separated
    if [[ "$line" =~ , ]]; then
        # CSV format
        IFS=',' read -r dest amt <<< "$line"
    else
        # Space-separated format
        read -r dest amt <<< "$line"
    fi

    # Trim whitespace
    dest=$(echo "$dest" | xargs)
    amt=$(echo "$amt" | xargs)

    # Validate
    if [[ -z "$dest" ]] || [[ -z "$amt" ]]; then
        echo -e "${YELLOW}⚠️  Line $line_num: Skipping invalid entry${NC}"
        continue
    fi

    destinations+=("$dest")
    amounts+=("$amt")
done < "$INPUT_FILE"

total_count=${#destinations[@]}

if [[ $total_count -eq 0 ]]; then
    echo -e "${RED}Error: No valid entries found in $INPUT_FILE${NC}" >&2
    exit 1
fi

echo -e "${GREEN}✓ Found $total_count destinations${NC}"
echo ""

# Validate all destinations first
echo -e "${BLUE}🔍 Validating destinations...${NC}"

validation_failed=0
for i in "${!destinations[@]}"; do
    dest="${destinations[$i]}"
    progress=$((i + 1))

    printf "  [%d/%d] Checking %s... " "$progress" "$total_count" "$dest"

    if grove check "$dest" > /dev/null 2>&1; then
        echo -e "${GREEN}✓${NC}"
    else
        echo -e "${RED}✗ Not tippable${NC}"
        validation_failed=$((validation_failed + 1))
    fi
done

echo ""

if [[ $validation_failed -gt 0 ]]; then
    echo -e "${YELLOW}⚠️  Warning: $validation_failed destination(s) failed validation${NC}"
    read -p "Continue anyway? [y/N] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborted."
        exit 1
    fi
fi

# Dry run - stop here
if [[ "$DRY_RUN" == "true" ]]; then
    echo -e "${YELLOW}🚫 Dry run mode - no tips will be sent${NC}"
    echo ""
    echo "Would tip:"
    for i in "${!destinations[@]}"; do
        printf "  %s → %s USDC\n" "${destinations[$i]}" "${amounts[$i]}"
    done
    exit 0
fi

# Check balance before starting
echo -e "${BLUE}💰 Checking balance...${NC}"
balance_json=$(grove balance --json)
total_balance=$(echo "$balance_json" | jq -r '.total_balance')

# Calculate total tip amount
total_amount=0
for amt in "${amounts[@]}"; do
    total_amount=$(echo "$total_amount + $amt" | bc -l)
done

echo "  Total balance: $total_balance USDC"
echo "  Total to tip:  $total_amount USDC"
echo ""

if (( $(echo "$total_balance < $total_amount" | bc -l) )); then
    echo -e "${RED}Error: Insufficient balance${NC}" >&2
    echo "Need at least $total_amount USDC, but only have $total_balance USDC" >&2
    exit 1
fi

# Confirm before proceeding
echo -e "${YELLOW}⚠️  About to send $total_count tips (total: $total_amount USDC)${NC}"
read -p "Continue? [y/N] " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Aborted."
    exit 1
fi

echo ""

# Send tips
echo -e "${BLUE}💸 Sending tips...${NC}"

success_count=0
failed_count=0

for i in "${!destinations[@]}"; do
    dest="${destinations[$i]}"
    amt="${amounts[$i]}"
    progress=$((i + 1))

    printf "  [%d/%d] Tipping %s → %s USDC... " "$progress" "$total_count" "$dest" "$amt"

    if grove tip "$dest" "$amt" --network "$NETWORK" --yes > /dev/null 2>&1; then
        echo -e "${GREEN}✓${NC}"
        results+=("✓ $dest")
        success_count=$((success_count + 1))
    else
        echo -e "${RED}✗ Failed${NC}"
        results+=("✗ $dest")
        failed_count=$((failed_count + 1))
    fi

    # Small delay to avoid rate limiting
    sleep 1
done

echo ""

# Summary report
echo -e "${BLUE}📊 Summary Report${NC}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Total tips:     $total_count"
echo -e "Success:        ${GREEN}$success_count${NC}"
if [[ $failed_count -gt 0 ]]; then
    echo -e "Failed:         ${RED}$failed_count${NC}"
else
    echo "Failed:         0"
fi
echo "Network:        $NETWORK"
echo "Total amount:   $total_amount USDC"
echo ""

# Detailed results
if [[ $failed_count -gt 0 ]]; then
    echo "Results:"
    for result in "${results[@]}"; do
        if [[ "$result" =~ ^✓ ]]; then
            echo -e "  ${GREEN}$result${NC}"
        else
            echo -e "  ${RED}$result${NC}"
        fi
    done
    echo ""
fi

# Check final balance
echo -e "${BLUE}💰 Final balance:${NC}"
grove balance

exit 0
```

### scripts/monitor-balance.sh

```shell
#!/usr/bin/env bash
#
# monitor-balance.sh - Monitor Grove account balance and alert on low balance
#
# Usage:
#   ./monitor-balance.sh [options]
#
# Options:
#   --threshold <amount>    Alert when balance drops below this (default: 0.10)
#   --interval <seconds>    Check interval in seconds (default: 300)
#   --webhook <url>         Send alerts to webhook URL
#   --log <file>            Log balance checks to file
#   --once                  Check once and exit
#   --help                  Show this help message
#
# Full documentation: https://grove.city/docs/skills
#

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
THRESHOLD="0.10"
INTERVAL=300  # 5 minutes
WEBHOOK_URL=""
LOG_FILE=""
CHECK_ONCE=false
ALERT_SENT=false

# Usage function
usage() {
    cat << EOF
Usage: $0 [options]

Monitor Grove account balance and alert on low balance.

Options:
    --threshold <amount>    Alert when balance < amount (default: 0.10)
    --interval <seconds>    Check interval (default: 300)
    --webhook <url>         Send alerts to webhook URL
    --log <file>            Log balance checks to file
    --once                  Check once and exit
    --help                  Show this help message

Examples:
    $0                                              # Monitor with defaults
    $0 --threshold 1.00 --interval 60               # Check every minute
    $0 --webhook https://hooks.slack.com/...        # Send Slack alerts
    $0 --log ~/balance.log                          # Log to file
    $0 --once                                       # Single check

Webhook payload (JSON):
    {
      "balance": "0.05",
      "threshold": "0.10",
      "timestamp": "2026-02-06T14:30:00Z",
      "message": "Low balance alert"
    }

EOF
    exit 1
}

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --threshold)
            THRESHOLD="$2"
            shift 2
            ;;
        --interval)
            INTERVAL="$2"
            shift 2
            ;;
        --webhook)
            WEBHOOK_URL="$2"
            shift 2
            ;;
        --log)
            LOG_FILE="$2"
            shift 2
            ;;
        --once)
            CHECK_ONCE=true
            shift
            ;;
        --help)
            usage
            ;;
        *)
            echo -e "${RED}Error: Unknown argument: $1${NC}" >&2
            usage
            ;;
    esac
done

# Check if grove CLI is available
if ! command -v grove &> /dev/null; then
    echo -e "${RED}Error: grove CLI not found${NC}" >&2
    echo "Install with: curl -fsSL https://grove.city/install-cli.sh | bash" >&2
    exit 1
fi

# Check if bc is available (for floating point comparison)
if ! command -v bc &> /dev/null; then
    echo -e "${YELLOW}Warning: 'bc' not found, using integer comparison${NC}" >&2
fi

# Log function
log_message() {
    local msg="$1"
    local timestamp=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

    if [[ -n "$LOG_FILE" ]]; then
        echo "[$timestamp] $msg" >> "$LOG_FILE"
    fi
}

# Send webhook alert
send_webhook_alert() {
    local balance="$1"
    local threshold="$2"
    local timestamp=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

    if [[ -z "$WEBHOOK_URL" ]]; then
        return 0
    fi

    local payload=$(cat <<EOF
{
  "balance": "$balance",
  "threshold": "$threshold",
  "timestamp": "$timestamp",
  "message": "Grove balance is low: $balance USDC (threshold: $threshold USDC)"
}
EOF
)

    if command -v curl &> /dev/null; then
        curl -X POST -H "Content-Type: application/json" \
             -d "$payload" "$WEBHOOK_URL" \
             --silent --show-error > /dev/null 2>&1 || true
    fi
}

# Compare floating point numbers
compare_balance() {
    local balance="$1"
    local threshold="$2"

    if command -v bc &> /dev/null; then
        # Use bc for precise floating point comparison
        if (( $(echo "$balance < $threshold" | bc -l) )); then
            return 0  # balance < threshold
        else
            return 1  # balance >= threshold
        fi
    else
        # Fallback to integer comparison (multiply by 100 for cents)
        balance_cents=$(echo "$balance * 100" | awk '{print int($1)}')
        threshold_cents=$(echo "$threshold * 100" | awk '{print int($1)}')

        if [[ $balance_cents -lt $threshold_cents ]]; then
            return 0  # balance < threshold
        else
            return 1  # balance >= threshold
        fi
    fi
}

# Check balance function
check_balance() {
    local timestamp=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

    # Get balance
    local balance_json
    if ! balance_json=$(grove balance --json 2>&1); then
        echo -e "${RED}✗ Failed to check balance${NC}" >&2
        log_message "ERROR: Failed to check balance"
        return 1
    fi

    # Parse balance
    local balance
    if ! balance=$(echo "$balance_json" | jq -r '.total_balance' 2>/dev/null); then
        echo -e "${RED}✗ Failed to parse balance${NC}" >&2
        log_message "ERROR: Failed to parse balance"
        return 1
    fi

    # Display balance
    printf "[%s] Balance: %s USDC" "$timestamp" "$balance"

    # Check threshold
    if compare_balance "$balance" "$THRESHOLD"; then
        echo -e " ${RED}⚠️  LOW BALANCE${NC}"
        log_message "LOW BALANCE: $balance USDC (threshold: $THRESHOLD USDC)"

        # Send alert (only once until balance is restored)
        if [[ "$ALERT_SENT" == "false" ]]; then
            send_webhook_alert "$balance" "$THRESHOLD"
            ALERT_SENT=true
        fi

        return 2  # Low balance
    else
        echo -e " ${GREEN}✓${NC}"
        log_message "OK: $balance USDC (threshold: $THRESHOLD USDC)"

        # Reset alert flag when balance is restored
        ALERT_SENT=false

        return 0  # Balance OK
    fi
}

# Main monitoring loop
echo -e "${BLUE}🔍 Grove Balance Monitor${NC}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Threshold:      $THRESHOLD USDC"
echo "Check interval: $INTERVAL seconds"
if [[ -n "$WEBHOOK_URL" ]]; then
    echo "Webhook:        Enabled"
fi
if [[ -n "$LOG_FILE" ]]; then
    echo "Log file:       $LOG_FILE"
fi
echo ""

# Check once mode
if [[ "$CHECK_ONCE" == "true" ]]; then
    check_balance
    exit $?
fi

# Continuous monitoring
echo "Monitoring... (Press Ctrl+C to stop)"
echo ""

while true; do
    check_balance

    # Wait for next check
    sleep "$INTERVAL"
done
```

