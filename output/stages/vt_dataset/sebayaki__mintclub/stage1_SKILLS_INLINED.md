# Mint Club V2 — Agent Skill

Interact with Mint Club V2 bonding curve tokens on Base using the `mc` CLI.

## Setup

```bash
npm install -g mint.club-cli
```

Set your private key:
```bash
mc wallet --set-private-key 0x...
# Or export PRIVATE_KEY=0x...
```

## Commands

### Read Operations (no key needed)

```bash
mc info <token>          # Token info (supply, reserve, price, curve)
mc price <token>         # Price in reserve + USD
mc wallet                # Wallet address and balances
```

### Trading

```bash
# Buy/sell via bonding curve (reserve token)
mc buy <token> -a <amount>                    # Buy tokens
mc sell <token> -a <amount>                   # Sell tokens

# Zap: buy/sell with any token (auto-routes via Uniswap)
mc zap-buy <token> -i ETH -a 0.01            # Buy with ETH
mc zap-sell <token> -a 100 -o USDC           # Sell for USDC

# Direct Uniswap swap (any pair, V3 + V4)
mc swap -i ETH -o HUNT -a 0.001              # Swap tokens
mc swap -i HUNT -o USDC -a 100 -s 0.5        # Custom slippage
```

### Create Token

```bash
mc create -n "My Token" -s MYT -r HUNT -x 1000000 \
  --curve exponential --initial-price 0.01 --final-price 100
```

Curve presets: `linear`, `exponential`, `logarithmic`, `flat`

### Transfer

```bash
mc send <address> -a 0.01                     # Send ETH
mc send <address> -a 100 -t HUNT              # Send ERC-20
```

## Token Resolution

Use addresses or known symbols: `ETH`, `WETH`, `USDC`, `HUNT`, `MT`

## Environment

| Variable | Description |
|----------|-------------|
| `PRIVATE_KEY` | Wallet private key (or use `~/.mintclub/.env`) |

## Notes

- All operations are on **Base** (chain 8453)
- Default slippage: 1%
- Default royalty on create: 1% mint + 1% burn
- Token addresses are auto-saved to `~/.mintclub/tokens.json`
- Community: https://onchat.sebayaki.com/mintclub

## [Additional Markdown]

### README.md

# Mint Club V2 — Agent Skills

AI agent skill for interacting with [Mint Club V2](https://mint.club) bonding curve tokens on Base.

## What is this?

This is an agent skill that enables AI agents (OpenClaw, Claude, etc.) to:

- **Query** token info, prices, and wallet balances
- **Trade** bonding curve tokens (buy/sell/zap)
- **Swap** any token pair via Uniswap V3/V4
- **Create** new bonding curve tokens with preset curves
- **Transfer** ETH and ERC-20 tokens

## Installation

### For OpenClaw agents

Copy the `SKILL.md` file to your agent's skills directory, or install via ClawHub:

```bash
clawhub install mintclub
```

### Manual setup

1. Install the CLI globally:
```bash
npm install -g mint.club-cli
```

2. Set up a wallet:
```bash
mc wallet --generate          # Generate new wallet
mc wallet --set-private-key 0x...  # Or import existing
```

3. Fund the wallet with ETH on Base for gas fees.

## Usage

See [SKILL.md](./SKILL.md) for the full command reference.

### Quick examples

```bash
# Check a token's price
mc price 0xDF2B673Ec06d210C8A8Be89441F8de60B5C679c9

# Buy 10 SIGNET with HUNT
mc buy SIGNET -a 10

# Swap ETH for HUNT
mc swap -i ETH -o HUNT -a 0.01

# Get wallet balances
mc wallet
```

## How Agents Use This

An AI agent reads `SKILL.md` to learn available commands, then executes them via shell. The CLI handles:

- Wallet management (`~/.mintclub/.env`)
- Auto swap routing (finds best V3/V4 path)
- ERC-20 approvals (auto-approves when needed)
- Transaction confirmation and error handling

## Links

- [Mint Club V2 Docs](https://docs.mint.club)
- [CLI Package (npm)](https://www.npmjs.com/package/mint.club-cli)
- [Community (OnChat)](https://onchat.sebayaki.com/mintclub)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sebayaki",
  "slug": "mintclub",
  "displayName": "Mint Club V2",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770981477971,
    "commit": "https://github.com/openclaw/skills/commit/6791e0ea86354ed9606236d584d9bf2768b094b3"
  },
  "history": []
}
```

