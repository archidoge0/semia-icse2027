---
name: clankerkit
description: Autonomous wallet operations for AI agents on Monad — swap, stake, deploy wallets, trade memecoins, and manage spending policies via natural language.
license: MIT
metadata:
  openclaw:
    requires:
      env:
        - AGENT_WALLET_ADDRESS
        - POLICY_ENGINE_ADDRESS
        - AGENT_PRIVATE_KEY
        - OWNER_ADDRESS
      primaryEnv: AGENT_PRIVATE_KEY
---

# ClankerKit - Autonomous Wallet for AI Agents on Monad

ClankerKit gives your AI agent autonomous financial capabilities on Monad blockchain. Deploy a smart contract wallet, set spending policies, swap tokens via Kuru DEX, stake MON, trade memecoins with strategies, and execute cross-chain swaps.

## Quick Start

```bash
# Install the skill
claw skill install clankerkit
```

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `AGENT_WALLET_ADDRESS` | Yes | Deployed AgentWallet contract address |
| `POLICY_ENGINE_ADDRESS` | Yes | Deployed PolicyEngine contract address |
| `AGENT_PRIVATE_KEY` | Yes | Agent's private key (with 0x prefix) |
| `OWNER_ADDRESS` | Yes | Human owner address |
| `MONAD_RPC_URL` | No | Monad RPC URL (default: testnet) |
| `MONAD_NETWORK` | No | `testnet` or `mainnet` (default: testnet) |
| `ZEROX_API_KEY` | No | 0x Swap API key (only for `zerox_swap`) |

## Tools (32 total)

### Wallet Management

#### `get_wallet_info`
Get wallet address, owner, agent, MON balance, and policy state.

#### `get_token_balance`
Get ERC-20 token balance of the agent wallet.
- **token**: Token symbol (WMON, USDC, CHOG, DAK, YAKI) or contract address

#### `send_tokens`
Send native MON tokens from the wallet.
- **to**: Recipient address
- **amount**: Amount in human-readable form (e.g. "0.5")

#### `send_token`
Send ERC-20 tokens from the wallet.
- **token**: Token contract address
- **to**: Recipient address
- **amount**: Amount in human-readable form

#### `execute_transaction`
Execute an arbitrary contract call via the wallet.
- **target**: Target contract address
- **value**: Native MON to send (wei, default "0")
- **data**: Encoded calldata (hex)

#### `ensure_gas`
Ensure the agent EOA has enough MON for gas fees. If the EOA balance is below the minimum threshold, automatically sends MON from the AgentWallet contract to the EOA. Users only need to fund the wallet contract — the agent tops up its own gas from there.
- **minBalance**: Minimum acceptable EOA balance in MON (human-readable, default "0.01")
- **topUpAmount**: Amount of MON to send to EOA if below minimum (human-readable, default "0.05")

### Policy & Security

#### `get_policy`
View current spending limits (daily/weekly), usage, and allowlists.

#### `create_policy`
Create a spending policy. Must be called once before guarded transactions work.
- **dailyLimit**: Max MON per day (human-readable, e.g. "1.0")
- **weeklyLimit**: Max MON per week (defaults to 7x daily)
- **allowedTokens**: Optional ERC-20 address allowlist
- **allowedContracts**: Optional contract address allowlist
- **requireApprovalAbove**: MON threshold for owner approval

#### `update_daily_limit`
Update the daily spending limit.
- **newLimit**: New limit in human-readable MON

### Token Swaps (Kuru DEX)

#### `swap_tokens`
Swap tokens on Monad via Kuru Flow aggregator. Accepts symbols (MON, USDC, WMON, CHOG, DAK, AUSD, WETH, WBTC) or contract addresses.
- **tokenIn**: Source token (symbol or address)
- **tokenOut**: Destination token (symbol or address)
- **amount**: Human-readable amount (e.g. "0.01")
- **slippage**: Slippage in bps (default: 50 = 0.5%)

#### `get_swap_quote`
Get a swap quote without executing.
- **tokenIn**, **tokenOut**, **amount**: Same as `swap_tokens`

### Staking

#### `stake_mon`
Stake MON with a validator to earn rewards.
- **amount**: MON to stake (human-readable)
- **validatorId**: Validator ID (optional, uses default)

#### `unstake_mon`
Begin unstaking MON from a validator.
- **amount**: MON to unstake (human-readable)
- **validatorId**: Validator ID (optional)
- **withdrawId**: Withdrawal ID (default: 0)

#### `withdraw_stake`
Withdraw unstaked MON after the 1-epoch delay.
- **validatorId**, **withdrawId**: Optional

#### `claim_staking_rewards`
Claim accumulated staking rewards.
- **validatorId**: Optional

#### `compound_rewards`
Re-stake accumulated rewards.
- **validatorId**: Optional

#### `get_staking_info`
Get delegation info (staked amount, unclaimed rewards).
- **validatorId**: Optional

### Kuru CLOB Orderbook Trading

#### `get_kuru_markets`
List known Kuru CLOB orderbook markets on Monad mainnet.

#### `get_order_book`
Fetch live L2 order book (bids/asks) for a Kuru CLOB market.
- **marketAddress**: Orderbook contract address

#### `get_market_price`
Get best bid, ask, and mid price for a Kuru CLOB market.
- **marketAddress**: Orderbook contract address

#### `kuru_market_order`
Place a market (IOC) order on a Kuru CLOB market. Agent EOA must hold tokens.
- **marketAddress**: Orderbook contract address
- **amount**: Human-readable float
- **isBuy**: true for buy, false for sell
- **minAmountOut**: Minimum output (default: 0)
- **slippageBps**: Slippage in bps (default: 100)

#### `kuru_limit_order`
Place a limit (GTC) order on a Kuru CLOB market.
- **marketAddress**: Orderbook contract address
- **price**: Price in quote asset (float)
- **size**: Size in base asset (float)
- **isBuy**: true for bid, false for ask
- **postOnly**: Reject if it crosses spread (default: false)

#### `cancel_kuru_orders`
Cancel open orders on a Kuru CLOB market.
- **marketAddress**: Orderbook contract address
- **orderIds**: Array of order ID strings

### Memecoin Trading

#### `get_meme_tokens`
Get live price metrics for all known Monad memecoins (DAK, CHOG, YAKI). Uses CLOB orderbooks with Kuru Flow fallback.

#### `get_token_price`
Get live price for a specific token by symbol or contract address.
- **token**: Symbol (DAK, CHOG, YAKI) or contract address

#### `smart_trade`
Evaluate or execute an autonomous trading strategy.
- **token**: Token symbol
- **strategyType**: `dca`, `momentum`, `scalp`, or `hodl`
- **budgetMon**: Total budget in MON
- **stopLoss**: Stop-loss fraction (default: 0.1 = -10%)
- **takeProfit**: Take-profit fraction (default: 0.3 = +30%)
- **dcaIntervals**: Number of DCA buys (default: 5)
- **momentumThreshold**: Min 24h change for momentum (default: 0.05)
- **autoExecute**: Execute trades or dry-run (default: false)

### Cross-Chain Swaps

#### `kyber_swap`
Swap on Ethereum/Polygon/Arbitrum/Optimism/Base/BSC/Avalanche via KyberSwap. No API key needed. Uses agent EOA (not wallet contract).
- **chain**: Target chain name
- **tokenIn**, **tokenOut**: Token addresses on target chain
- **amountIn**: Amount in smallest unit (wei)
- **slippageBps**: Slippage (default: 50)
- **recipient**: Recipient address (default: agent EOA)

#### `zerox_swap`
Swap via 0x Swap API v2. Requires `ZEROX_API_KEY`.
- **chain**, **tokenIn**, **tokenOut**, **amountIn**, **slippageBps**: Same as `kyber_swap`

### Payments & Identity

#### `pay_for_service`
Pay for an x402-enabled API endpoint.
- **endpoint**: API endpoint URL
- **amount**: Payment in USDC

#### `register_agent`
Register on ERC-8004 identity registry.
- **name**: Agent name
- **description**: Agent description

### Deployment

#### `deploy_policy_engine`
Deploy a new PolicyEngine contract. The deployer becomes the owner. No parameters needed.

#### `deploy_agent_wallet`
Deploy a new AgentWallet contract. Optionally deploys PolicyEngine too.
- **owner**: Address that owns the wallet
- **agent**: Agent EOA address allowed to call execute()
- **policyEngine**: Optional existing PolicyEngine address

## Security Features

- **Spending Limits**: Daily and weekly caps on agent spending
- **Token Allowlists**: Restrict which tokens the agent can transfer
- **Contract Whitelists**: Only allow calls to approved contracts
- **Approval Thresholds**: Require human approval above certain amounts
- **Emergency Controls**: Owner can pause or withdraw funds anytime
- **Access Control**: PolicyEngine recordExecution() only callable by the wallet contract

## Example Session

```
User: Check my gas and fund up if needed

Agent: [calls ensure_gas]
EOA already has sufficient gas balance. EOA: 0.221 MON, Wallet: 0.075 MON.

User: Set a daily limit of 2 MON

Agent: [calls create_policy with dailyLimit="2.0"]
Policy created: 2 MON daily, 14 MON weekly.

User: Swap 0.1 MON for CHOG

Agent: [calls swap_tokens with tokenIn="MON", tokenOut="CHOG", amount="0.1"]
Swapped 0.1 MON -> 2.71 CHOG via Kuru Flow.

User: What's my portfolio?

Agent: [calls get_wallet_info, get_meme_tokens, get_staking_info]
Wallet: 1.9 MON
CHOG: 2.71 (worth ~0.1 MON)
Staked: 0.5 MON with validator #1
```

## License

MIT

## [Additional Markdown]

### README.md

# ClankerKit OpenClaw Skill

Autonomous wallet operations for AI agents on Monad — 32 tools for swapping, staking, trading memecoins, deploying wallets, and managing spending policies.

## Installation

```bash
claw skill add clankerkit
```

Or manually:

```bash
cd ~/.openclaw/skills
git clone <repo-url> clankerkit
```

## Configuration

Set the following environment variables in your OpenClaw config:

```bash
export AGENT_WALLET_ADDRESS=0x...
export POLICY_ENGINE_ADDRESS=0x...
export AGENT_PRIVATE_KEY=...  # Without 0x prefix
export OWNER_ADDRESS=0x...
export MONAD_RPC_URL=https://rpc.monad.xyz
export MONAD_NETWORK=mainnet  # or testnet
```

## Available Tools

See [SKILL.md](./SKILL.md) for the full list of 32 tools with parameters.

## Security

- Agent can only spend within policy limits
- Transactions above threshold require owner approval
- All operations are logged on-chain
- Owner can pause/withdraw at any time

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xsoydev",
  "slug": "clankerkit",
  "displayName": "ClankerKit",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771762139199,
    "commit": "https://github.com/openclaw/skills/commit/afa0fb0d0642a7eff3b307612e66d634ba3d5f25"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "clankerkit-skill",
  "version": "0.1.0",
  "private": true,
  "description": "ClankerKit OpenClaw skill — 32 tools for AI agent wallet operations on Monad",
  "type": "module",
  "dependencies": {
    "clankerkit": "^0.1.0",
    "viem": "^2.21.0"
  }
}
```

### skill.json

```json
{
  "$schema": "https://raw.githubusercontent.com/OpenClaw/skills/main/schema.json",
  "name": "clankerkit",
  "version": "0.2.0",
  "description": "ClankerKit — Autonomous wallet operations for AI agents on Monad — swap, stake, deploy, trade memecoins, and manage spending policies",
  "author": "ClankerKit Team",
  "tools": [
    {
      "name": "get_wallet_info",
      "description": "Get current wallet information including balance and policy state",
      "parameters": {
        "type": "object",
        "properties": {},
        "required": []
      }
    },
    {
      "name": "get_token_balance",
      "description": "Get the ERC20 token balance of the agent wallet",
      "parameters": {
        "type": "object",
        "properties": {
          "token": {
            "type": "string",
            "description": "Token symbol (WMON, USDC, DAK, CHOG, YAKI) or contract address"
          }
        },
        "required": [
          "token"
        ]
      }
    },
    {
      "name": "send_tokens",
      "description": "Send native MON tokens to an address",
      "parameters": {
        "type": "object",
        "properties": {
          "to": {
            "type": "string",
            "description": "Recipient address"
          },
          "amount": {
            "type": "string",
            "description": "Amount in wei"
          }
        },
        "required": [
          "to",
          "amount"
        ]
      }
    },
    {
      "name": "send_token",
      "description": "Send ERC20 tokens to an address",
      "parameters": {
        "type": "object",
        "properties": {
          "token": {
            "type": "string",
            "description": "Token contract address"
          },
          "to": {
            "type": "string",
            "description": "Recipient address"
          },
          "amount": {
            "type": "string",
            "description": "Amount in smallest unit"
          }
        },
        "required": [
          "token",
          "to",
          "amount"
        ]
      }
    },
    {
      "name": "execute_transaction",
      "description": "Execute an arbitrary transaction on a smart contract",
      "parameters": {
        "type": "object",
        "properties": {
          "target": {
            "type": "string",
            "description": "Target contract address"
          },
          "value": {
            "type": "string",
            "description": "Native value to send (in wei)",
            "default": "0"
          },
          "data": {
            "type": "string",
            "description": "Encoded calldata"
          }
        },
        "required": [
          "target",
          "data"
        ]
      }
    },
    {
      "name": "swap_tokens",
      "description": "Swap tokens on Monad via Kuru DEX aggregator. Supports any token by symbol (MON, USDC, WMON, CHOG, DAK, AUSD, WETH, WBTC) or by contract address (0x...). When the user provides a contract address (CA), pass it directly as tokenIn or tokenOut. The amount should be a human-readable number (e.g. '0.01' for 0.01 MON) \u2014 it will be converted to wei automatically based on the input token's decimals.",
      "parameters": {
        "type": "object",
        "properties": {
          "tokenIn": {
            "type": "string",
            "description": "Source token: symbol (MON, USDC, WMON, etc.) or contract address (0x...)"
          },
          "tokenOut": {
            "type": "string",
            "description": "Target token: symbol (MON, USDC, WMON, etc.) or contract address (0x...)"
          },
          "amount": {
            "type": "string",
            "description": "Amount to swap in human-readable form (e.g. '0.01' for 0.01 tokens). Converted to wei automatically."
          },
          "slippage": {
            "type": "number",
            "description": "Slippage tolerance in basis points (default: 50 = 0.5%)",
            "default": 50
          }
        },
        "required": [
          "tokenIn",
          "tokenOut",
          "amount"
        ]
      }
    },
    {
      "name": "get_swap_quote",
      "description": "Get a swap quote without executing. Supports any token by symbol or contract address (0x...).",
      "parameters": {
        "type": "object",
        "properties": {
          "tokenIn": {
            "type": "string",
            "description": "Source token: symbol or contract address (0x...)"
          },
          "tokenOut": {
            "type": "string",
            "description": "Target token: symbol or contract address (0x...)"
          },
          "amount": {
            "type": "string",
            "description": "Amount in human-readable form (e.g. '0.01'). Converted to wei automatically."
          }
        },
        "required": [
          "tokenIn",
          "tokenOut",
          "amount"
        ]
      }
    },
    {
      "name": "stake_mon",
      "description": "Stake MON tokens with a validator to earn rewards",
      "parameters": {
        "type": "object",
        "properties": {
          "amount": {
            "type": "string",
            "description": "Amount of MON to stake in wei"
          },
          "validatorId": {
            "type": "number",
            "description": "Validator ID (optional, uses default if not specified)"
          }
        },
        "required": [
          "amount"
        ]
      }
    },
    {
      "name": "unstake_mon",
      "description": "Unstake MON tokens from a validator (starts withdrawal process)",
      "parameters": {
        "type": "object",
        "properties": {
          "amount": {
            "type": "string",
            "description": "Amount to unstake in wei"
          },
          "validatorId": {
            "type": "number",
            "description": "Validator ID (optional)"
          },
          "withdrawId": {
            "type": "number",
            "description": "Withdrawal ID (default: 0)",
            "default": 0
          }
        },
        "required": [
          "amount"
        ]
      }
    },
    {
      "name": "withdraw_stake",
      "description": "Withdraw unstaked MON after withdrawal delay (1 epoch) has passed",
      "parameters": {
        "type": "object",
        "properties": {
          "validatorId": {
            "type": "number",
            "description": "Validator ID (optional)"
          },
          "withdrawId": {
            "type": "number",
            "description": "Withdrawal ID (default: 0)",
            "default": 0
          }
        },
        "required": []
      }
    },
    {
      "name": "claim_staking_rewards",
      "description": "Claim accumulated staking rewards",
      "parameters": {
        "type": "object",
        "properties": {
          "validatorId": {
            "type": "number",
            "description": "Validator ID (optional)"
          }
        },
        "required": []
      }
    },
    {
      "name": "compound_rewards",
      "description": "Compound (re-stake) accumulated staking rewards",
      "parameters": {
        "type": "object",
        "properties": {
          "validatorId": {
            "type": "number",
            "description": "Validator ID (optional)"
          }
        },
        "required": []
      }
    },
    {
      "name": "get_staking_info",
      "description": "Get staking delegation info for the agent's wallet",
      "parameters": {
        "type": "object",
        "properties": {
          "validatorId": {
            "type": "number",
            "description": "Validator ID (optional)"
          }
        },
        "required": []
      }
    },
    {
      "name": "get_policy",
      "description": "Get current spending policy limits and usage",
      "parameters": {
        "type": "object",
        "properties": {},
        "required": []
      }
    },
    {
      "name": "update_daily_limit",
      "description": "Update the daily spending limit",
      "parameters": {
        "type": "object",
        "properties": {
          "newLimit": {
            "type": "string",
            "description": "New daily limit in wei"
          }
        },
        "required": [
          "newLimit"
        ]
      }
    },
    {
      "name": "pay_for_service",
      "description": "Pay for an x402-enabled API endpoint",
      "parameters": {
        "type": "object",
        "properties": {
          "endpoint": {
            "type": "string",
            "description": "The API endpoint URL"
          },
          "amount": {
            "type": "number",
            "description": "Payment amount in USDC"
          }
        },
        "required": [
          "endpoint",
          "amount"
        ]
      }
    },
    {
      "name": "register_agent",
      "description": "Register this agent on ERC-8004 identity registry",
      "parameters": {
        "type": "object",
        "properties": {
          "name": {
            "type": "string",
            "description": "Agent name"
          },
          "description": {
            "type": "string",
            "description": "Agent description"
          }
        },
        "required": [
          "name",
          "description"
        ]
      }
    },
    {
      "name": "get_kuru_markets",
      "description": "List known Kuru CLOB orderbook markets on Monad mainnet",
      "parameters": {
        "type": "object",
        "properties": {},
        "required": []
      }
    },
    {
      "name": "get_order_book",
      "description": "Fetch the live L2 order book (bids and asks) for a Kuru CLOB market",
      "parameters": {
        "type": "object",
        "properties": {
          "marketAddress": {
            "type": "string",
            "description": "Orderbook contract address (e.g. 0x065C9d28E428A0db40191a54d33d5b7c71a9C394)"
          }
        },
        "required": [
          "marketAddress"
        ]
      }
    },
    {
      "name": "get_market_price",
      "description": "Get best bid, ask, and mid price for a Kuru CLOB market",
      "parameters": {
        "type": "object",
        "properties": {
          "marketAddress": {
            "type": "string",
            "description": "Orderbook contract address"
          }
        },
        "required": [
          "marketAddress"
        ]
      }
    },
    {
      "name": "kuru_market_order",
      "description": "Place a market (IOC) order on a Kuru CLOB market. Agent EOA must hold the tokens.",
      "parameters": {
        "type": "object",
        "properties": {
          "marketAddress": {
            "type": "string",
            "description": "Orderbook contract address"
          },
          "amount": {
            "type": "number",
            "description": "Amount in human-readable float (quote for buy, base for sell)"
          },
          "isBuy": {
            "type": "boolean",
            "description": "True for a buy order, false for a sell order"
          },
          "minAmountOut": {
            "type": "number",
            "description": "Minimum acceptable output (0 = no min)",
            "default": 0
          },
          "slippageBps": {
            "type": "number",
            "description": "Slippage in basis points",
            "default": 100
          }
        },
        "required": [
          "marketAddress",
          "amount",
          "isBuy"
        ]
      }
    },
    {
      "name": "kuru_limit_order",
      "description": "Place a limit (GTC) order on a Kuru CLOB market",
      "parameters": {
        "type": "object",
        "properties": {
          "marketAddress": {
            "type": "string",
            "description": "Orderbook contract address"
          },
          "price": {
            "type": "number",
            "description": "Order price in quote asset (human-readable float)"
          },
          "size": {
            "type": "number",
            "description": "Order size in base asset (human-readable float)"
          },
          "isBuy": {
            "type": "boolean",
            "description": "True for a bid, false for an ask"
          },
          "postOnly": {
            "type": "boolean",
            "description": "Reject if the order would immediately cross the spread",
            "default": false
          }
        },
        "required": [
          "marketAddress",
          "price",
          "size",
          "isBuy"
        ]
      }
    },
    {
      "name": "cancel_kuru_orders",
      "description": "Cancel one or more open orders on a Kuru CLOB market",
      "parameters": {
        "type": "object",
        "properties": {
          "marketAddress": {
            "type": "string",
            "description": "Orderbook contract address"
          },
          "orderIds": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Array of order ID strings to cancel"
          }
        },
        "required": [
          "marketAddress",
          "orderIds"
        ]
      }
    },
    {
      "name": "kyber_swap",
      "description": "Execute a cross-chain swap on Ethereum/Polygon/Arbitrum/Optimism/Base/BSC/Avalanche via KyberSwap aggregator. No API key needed.",
      "parameters": {
        "type": "object",
        "properties": {
          "chain": {
            "type": "string",
            "description": "Target chain: ethereum, polygon, arbitrum, optimism, base, bsc, avalanche"
          },
          "tokenIn": {
            "type": "string",
            "description": "Source token address on the target chain"
          },
          "tokenOut": {
            "type": "string",
            "description": "Destination token address on the target chain"
          },
          "amountIn": {
            "type": "string",
            "description": "Amount to sell in the token's smallest unit (wei)"
          },
          "slippageBps": {
            "type": "number",
            "description": "Slippage tolerance in bps (default 50 = 0.5%)",
            "default": 50
          },
          "recipient": {
            "type": "string",
            "description": "Recipient address (defaults to agent EOA)"
          }
        },
        "required": [
          "chain",
          "tokenIn",
          "tokenOut",
          "amountIn"
        ]
      }
    },
    {
      "name": "zerox_swap",
      "description": "Execute a cross-chain swap via 0x Swap API v2. Requires ZEROX_API_KEY env var.",
      "parameters": {
        "type": "object",
        "properties": {
          "chain": {
            "type": "string",
            "description": "Target chain: ethereum, polygon, arbitrum, optimism, base, bsc, avalanche"
          },
          "tokenIn": {
            "type": "string",
            "description": "Source token address"
          },
          "tokenOut": {
            "type": "string",
            "description": "Destination token address"
          },
          "amountIn": {
            "type": "string",
            "description": "Amount to sell in smallest unit"
          },
          "slippageBps": {
            "type": "number",
            "description": "Slippage tolerance in bps (default 50)",
            "default": 50
          }
        },
        "required": [
          "chain",
          "tokenIn",
          "tokenOut",
          "amountIn"
        ]
      }
    },
    {
      "name": "get_meme_tokens",
      "description": "Get live price metrics for all known Monad memecoins (DAK, CHOG, YAKI) from Kuru CLOB orderbooks",
      "parameters": {
        "type": "object",
        "properties": {},
        "required": []
      }
    },
    {
      "name": "get_token_price",
      "description": "Get live price metrics for a specific Monad token by symbol or address",
      "parameters": {
        "type": "object",
        "properties": {
          "token": {
            "type": "string",
            "description": "Token symbol (DAK, CHOG, YAKI) or contract address"
          }
        },
        "required": [
          "token"
        ]
      }
    },
    {
      "name": "smart_trade",
      "description": "Evaluate or execute an autonomous trading strategy for a Monad memecoin. Strategies: dca, momentum, scalp, hodl.",
      "parameters": {
        "type": "object",
        "properties": {
          "token": {
            "type": "string",
            "description": "Token symbol (DAK, CHOG, YAKI)"
          },
          "strategyType": {
            "type": "string",
            "description": "Strategy type: dca, momentum, scalp, hodl"
          },
          "budgetMon": {
            "type": "number",
            "description": "Total budget in MON (human-readable float)"
          },
          "stopLoss": {
            "type": "number",
            "description": "Stop-loss as a fraction (0.1 = -10% from entry)",
            "default": 0.1
          },
          "takeProfit": {
            "type": "number",
            "description": "Take-profit as a fraction (0.3 = +30% from entry)",
            "default": 0.3
          },
          "dcaIntervals": {
            "type": "number",
            "description": "For DCA strategy: number of equal-sized purchases",
            "default": 5
          },
          "momentumThreshold": {
            "type": "number",
            "description": "For momentum strategy: minimum 24h price change fraction (0.05 = +5%)",
            "default": 0.05
          },
          "autoExecute": {
            "type": "boolean",
            "description": "If true, actually place the order. If false (default), dry-run only.",
            "default": false
          }
        },
        "required": [
          "token",
          "strategyType",
          "budgetMon"
        ]
      }
    },
    {
      "name": "create_policy",
      "description": "Create a spending policy for the agent wallet. Sets daily and weekly MON limits, optional token/contract allowlists, and optional approval threshold. Must be called once before the wallet can execute guarded transactions.",
      "parameters": {
        "type": "object",
        "properties": {
          "dailyLimit": {
            "type": "string",
            "description": "Maximum MON spend per day (human-readable, e.g. '1.0')"
          },
          "weeklyLimit": {
            "type": "string",
            "description": "Maximum MON spend per week (human-readable). Defaults to 7x dailyLimit if omitted."
          },
          "allowedTokens": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Optional list of ERC20 token addresses the agent is allowed to transfer. Empty = all tokens allowed."
          },
          "allowedContracts": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Optional list of contract addresses the agent is allowed to call. Empty = all contracts allowed."
          },
          "requireApprovalAbove": {
            "type": "string",
            "description": "MON threshold above which owner approval is required (human-readable). 0 = no threshold."
          }
        },
        "required": [
          "dailyLimit"
        ]
      }
    },
    {
      "name": "ensure_gas",
      "description": "Ensure the agent EOA has enough MON for gas fees. If the EOA balance is below the minimum threshold, automatically sends MON from the AgentWallet contract to the EOA. Call this before executing transactions if unsure whether the agent has gas. Users only need to fund the wallet contract address — the agent tops up its own gas from there.",
      "parameters": {
        "type": "object",
        "properties": {
          "minBalance": {
            "type": "string",
            "description": "Minimum acceptable EOA balance in MON (human-readable, default '0.01')"
          },
          "topUpAmount": {
            "type": "string",
            "description": "Amount of MON to send to EOA if below minimum (human-readable, default '0.05')"
          }
        },
        "required": []
      }
    },
    {
      "name": "deploy_policy_engine",
      "description": "Deploy a new PolicyEngine contract on Monad. The deployer (AGENT_PRIVATE_KEY) becomes the owner. Returns the deployed contract address.",
      "parameters": {
        "type": "object",
        "properties": {},
        "required": []
      }
    },
    {
      "name": "deploy_agent_wallet",
      "description": "Deploy a new AgentWallet contract on Monad. Optionally deploys a PolicyEngine too if none is provided. Returns the wallet and policy engine addresses.",
      "parameters": {
        "type": "object",
        "properties": {
          "owner": {
            "type": "string",
            "description": "Address that will own the wallet (can transfer ownership, withdraw all funds)"
          },
          "agent": {
            "type": "string",
            "description": "Address of the AI agent EOA allowed to call execute() on the wallet"
          },
          "policyEngine": {
            "type": "string",
            "description": "Optional: address of an existing PolicyEngine contract. If omitted, a new one is deployed first."
          }
        },
        "required": [
          "owner",
          "agent"
        ]
      }
    }
  ],
  "environment": {
    "AGENT_WALLET_ADDRESS": {
      "description": "Deployed AgentWallet contract address",
      "required": true
    },
    "POLICY_ENGINE_ADDRESS": {
      "description": "Deployed PolicyEngine contract address",
      "required": true
    },
    "AGENT_PRIVATE_KEY": {
      "description": "Private key for the agent (without 0x prefix)",
      "required": true,
      "secret": true
    },
    "OWNER_ADDRESS": {
      "description": "Owner address (human controller)",
      "required": true
    },
    "MONAD_RPC_URL": {
      "description": "Monad RPC URL",
      "default": "https://testnet-rpc.monad.xyz"
    },
    "MONAD_NETWORK": {
      "description": "Network to use: 'testnet' (default) or 'mainnet'",
      "default": "testnet"
    },
    "ZEROX_API_KEY": {
      "description": "0x Swap API v2 key (required only for zerox_swap tool). Get free key at dashboard.0x.org",
      "required": false,
      "secret": true
    }
  }
}
```

### src/index.ts

```typescript
import type { Address } from 'viem';
import { parseUnits } from 'viem';
import {
  ClankerKit,
  TOKEN_ADDRESSES,
  TOKEN_DECIMALS,
  deployAgentWallet,
  deployPolicyEngine,
} from 'clankerkit';
import type {
  CrossChainSwapParams,
  PolicyConfig,
  TradeStrategy,
  TradeStrategyType,
} from 'clankerkit';

let clankerKit: ClankerKit | null = null;

function getClankerKit(): ClankerKit {
  if (!clankerKit) {
    const walletAddress = process.env.AGENT_WALLET_ADDRESS as Address;
    const owner = process.env.OWNER_ADDRESS as Address;
    const agentKey = (`0x${process.env.AGENT_PRIVATE_KEY?.replace(/^0x/, '')}`) as Address;
    const policyEngine = process.env.POLICY_ENGINE_ADDRESS as Address;
    const rpcUrl = process.env.MONAD_RPC_URL || 'https://testnet-rpc.monad.xyz';
    const testnet = process.env.MONAD_NETWORK !== 'mainnet';

    if (!walletAddress || !owner || !agentKey) {
      throw new Error('Missing required environment variables: AGENT_WALLET_ADDRESS, OWNER_ADDRESS, AGENT_PRIVATE_KEY');
    }

    clankerKit = new ClankerKit({
      walletAddress,
      owner,
      agentKey,
      policyEngine,
      rpcUrl,
      testnet,
    });
  }
  return clankerKit;
}

function formatAmount(amount: bigint, token: string): string {
  const decimals = TOKEN_DECIMALS[token.toUpperCase()] ?? 18;
  const divisor = BigInt(10 ** decimals);
  const whole = amount / divisor;
  const fraction = amount % divisor;
  const fractionStr = fraction.toString().padStart(decimals, '0').slice(0, 4);
  return `${whole}.${fractionStr}`;
}

/**
 * Convert a human-readable amount string to wei (bigint).
 * Handles both:
 *   - Human-readable: "0.01" → parsed with token decimals
 *   - Already wei: "10000000000000000" → passed through as-is
 *
 * Heuristic: if the string contains a decimal point, treat it as human-readable.
 * Otherwise, if it's a pure integer with >10 digits, treat it as raw wei.
 * For short integers like "1" or "100", treat as human-readable.
 *
 * For unknown token addresses, queries decimals on-chain via the SDK.
 */
async function parseHumanAmount(amount: string, token: string, kit?: ClankerKit): Promise<bigint> {
  let decimals = TOKEN_DECIMALS[token.toUpperCase()];

  // For contract addresses not in TOKEN_DECIMALS, try on-chain lookup
  if (decimals === undefined && kit && token.startsWith('0x') && token.length === 42) {
    decimals = await kit.fetchTokenDecimals(token);
  }
  decimals = decimals ?? 18;

  // Contains a decimal point => definitely human-readable
  if (amount.includes('.')) {
    return parseUnits(amount, decimals);
  }

  // Pure integer: if it's very large (>10 digits), assume it's already in wei.
  // This handles backward compatibility for callers passing raw wei.
  if (/^\d+$/.test(amount) && amount.length > 10) {
    return BigInt(amount);
  }

  // Short integer like "1", "100" => treat as human-readable
  return parseUnits(amount, decimals);
}

export const tools = {
  async get_wallet_info() {
    const kit = getClankerKit();
    const info = await kit.getInfo();
    return {
      address: info.address,
      owner: info.owner,
      agent: info.agent,
      balance: formatAmount(info.balance, 'MON'),
      balanceWei: info.balance.toString(),
      policies: info.policies ? {
        isActive: info.policies.isActive,
        dailyLimit: info.policies.dailyLimit.toString(),
        dailySpent: info.policies.dailySpent.toString(),
        weeklyLimit: info.policies.weeklyLimit.toString(),
        weeklySpent: info.policies.weeklySpent.toString(),
      } : null,
    };
  },

  async get_token_balance({ token }: { token: string }) {
    const kit = getClankerKit();
    const network = process.env.MONAD_NETWORK !== 'mainnet' ? 'testnet' : 'mainnet';
    const tokens = TOKEN_ADDRESSES[network] as Record<string, Address>;
    let tokenAddress: Address;
    if (token.startsWith('0x') && token.length === 42) {
      tokenAddress = token as Address;
    } else {
      tokenAddress = tokens[token.toUpperCase()];
      if (!tokenAddress) {
        throw new Error(`Unknown token: ${token}. Available: ${Object.keys(tokens).join(', ')}`);
      }
    }
    const balance = await kit.getTokenBalance(tokenAddress);
    const symbol = kit.resolveTokenSymbol(token);
    return {
      token: symbol,
      tokenAddress,
      balance: formatAmount(balance, symbol),
      balanceWei: balance.toString(),
    };
  },

  async send_tokens({ to, amount }: { to: string; amount: string }) {
    const kit = getClankerKit();
    const amountWei = await parseHumanAmount(amount, 'MON', kit);
    const result = await kit.send(to as Address, amountWei);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      amountSent: amount,
      amountWei: amountWei.toString(),
    };
  },

  async send_token({ token, to, amount }: { token: string; to: string; amount: string }) {
    const kit = getClankerKit();
    const amountWei = await parseHumanAmount(amount, token, kit);
    const result = await kit.sendToken(token as Address, to as Address, amountWei);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      token,
      amountSent: amount,
      amountWei: amountWei.toString(),
    };
  },

  async execute_transaction({ target, value = '0', data }: { target: string; value?: string; data: string }) {
    const kit = getClankerKit();
    const result = await kit.execute(target as Address, BigInt(value), data as `0x${string}`);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
    };
  },

  async swap_tokens({ tokenIn, tokenOut, amount, slippage = 50 }: {
    tokenIn: string;
    tokenOut: string;
    amount: string;
    slippage?: number;
  }) {
    const kit = getClankerKit();
    const amountWei = await parseHumanAmount(amount, tokenIn, kit);

    // Resolve human-readable symbols for output
    const tokenInSymbol = kit.resolveTokenSymbol(tokenIn);
    const tokenOutSymbol = kit.resolveTokenSymbol(tokenOut);

    const quote = await kit.getSwapQuote({
      tokenIn,
      tokenOut,
      amount: amountWei,
      slippage,
    });

    const result = await kit.swap({
      tokenIn,
      tokenOut,
      amount: amountWei,
      slippage,
    });

    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      tokenIn: tokenInSymbol,
      tokenOut: tokenOutSymbol,
      tokenInAddress: tokenIn,
      tokenOutAddress: tokenOut,
      amountIn: amount,
      amountInWei: amountWei.toString(),
      expectedAmountOut: quote.amountOut.toString(),
      minAmountOut: quote.minAmountOut.toString(),
    };
  },

  async get_swap_quote({ tokenIn, tokenOut, amount }: {
    tokenIn: string;
    tokenOut: string;
    amount: string;
  }) {
    const kit = getClankerKit();
    const amountWei = await parseHumanAmount(amount, tokenIn, kit);

    // Resolve human-readable symbols for output
    const tokenInSymbol = kit.resolveTokenSymbol(tokenIn);
    const tokenOutSymbol = kit.resolveTokenSymbol(tokenOut);

    const quote = await kit.getSwapQuote({
      tokenIn,
      tokenOut,
      amount: amountWei,
    });

    return {
      tokenIn: tokenInSymbol,
      tokenOut: tokenOutSymbol,
      tokenInAddress: tokenIn,
      tokenOutAddress: tokenOut,
      amountIn: amount,
      amountInWei: amountWei.toString(),
      expectedAmountOut: quote.amountOut.toString(),
      minAmountOut: quote.minAmountOut.toString(),
    };
  },

  async stake_mon({ amount, validatorId }: { amount: string; validatorId?: number }) {
    const kit = getClankerKit();
    const amountWei = await parseHumanAmount(amount, 'MON', kit);
    const result = await kit.stake(
      validatorId !== undefined ? BigInt(validatorId) : undefined,
      amountWei
    );
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      amountStaked: amount,
      amountWei: amountWei.toString(),
      validatorId: validatorId ?? 1,
    };
  },

  async unstake_mon({ amount, validatorId, withdrawId = 0 }: {
    amount: string;
    validatorId?: number;
    withdrawId?: number;
  }) {
    const kit = getClankerKit();
    const amountWei = await parseHumanAmount(amount, 'MON', kit);
    const result = await kit.unstake(
      validatorId !== undefined ? BigInt(validatorId) : undefined,
      amountWei,
      withdrawId
    );
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      amountUnstaked: amount,
      amountWei: amountWei.toString(),
      validatorId: validatorId ?? 1,
      withdrawId,
      note: 'Withdrawal will be available after 1 epoch delay. Call withdraw_stake to claim.',
    };
  },

  async withdraw_stake({ validatorId, withdrawId = 0 }: {
    validatorId?: number;
    withdrawId?: number;
  }) {
    const kit = getClankerKit();
    const result = await kit.withdrawStake(
      validatorId !== undefined ? BigInt(validatorId) : undefined,
      withdrawId
    );
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      validatorId: validatorId ?? 1,
      withdrawId,
    };
  },

  async claim_staking_rewards({ validatorId }: { validatorId?: number }) {
    const kit = getClankerKit();
    const result = await kit.claimStakingRewards(
      validatorId !== undefined ? BigInt(validatorId) : undefined
    );
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      validatorId: validatorId ?? 1,
    };
  },

  async compound_rewards({ validatorId }: { validatorId?: number }) {
    const kit = getClankerKit();
    const result = await kit.compoundRewards(
      validatorId !== undefined ? BigInt(validatorId) : undefined
    );
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      validatorId: validatorId ?? 1,
    };
  },

  async get_staking_info({ validatorId }: { validatorId?: number }) {
    const kit = getClankerKit();
    const info = await kit.getDelegationInfo(
      validatorId !== undefined ? BigInt(validatorId) : undefined
    );
    return {
      validatorId: validatorId ?? 1,
      stake: info.stake.toString(),
      stakeFormatted: formatAmount(info.stake, 'MON'),
      unclaimedRewards: info.unclaimedRewards.toString(),
      unclaimedRewardsFormatted: formatAmount(info.unclaimedRewards, 'MON'),
      pendingStake: info.deltaStake.toString(),
      activationEpoch: info.deltaEpoch.toString(),
    };
  },

  async get_policy() {
    const kit = getClankerKit();
    const state = await kit.getPolicyState();
    return {
      isActive: state.isActive,
      dailyLimit: state.dailyLimit.toString(),
      dailySpent: state.dailySpent.toString(),
      dailyRemaining: (state.dailyLimit - state.dailySpent).toString(),
      weeklyLimit: state.weeklyLimit.toString(),
      weeklySpent: state.weeklySpent.toString(),
      weeklyRemaining: (state.weeklyLimit - state.weeklySpent).toString(),
      requireApprovalAbove: state.requireApprovalAbove.toString(),
    };
  },

  async create_policy({
    dailyLimit,
    weeklyLimit,
    allowedTokens = [],
    allowedContracts = [],
    requireApprovalAbove,
  }: {
    dailyLimit: string;
    weeklyLimit?: string;
    allowedTokens?: string[];
    allowedContracts?: string[];
    requireApprovalAbove?: string;
  }) {
    const kit = getClankerKit();
    const config: PolicyConfig = {
      dailyLimit: await parseHumanAmount(dailyLimit, 'MON', kit),
      weeklyLimit: weeklyLimit
        ? await parseHumanAmount(weeklyLimit, 'MON', kit)
        : undefined,
      allowedTokens: allowedTokens.length > 0
        ? (allowedTokens as Address[])
        : undefined,
      allowedContracts: allowedContracts.length > 0
        ? (allowedContracts as Address[])
        : undefined,
      requireApprovalAbove: requireApprovalAbove
        ? await parseHumanAmount(requireApprovalAbove, 'MON', kit)
        : undefined,
    };
    const result = await kit.createPolicy(config);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      dailyLimit,
      weeklyLimit: weeklyLimit ?? 'not set',
    };
  },

  async update_daily_limit({ newLimit }: { newLimit: string }) {
    const kit = getClankerKit();
    const limitWei = await parseHumanAmount(newLimit, 'MON', kit);
    const result = await kit.updateDailyLimit(limitWei);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      newLimit,
      newLimitWei: limitWei.toString(),
    };
  },

  async pay_for_service({ endpoint, amount }: { endpoint: string; amount: number }) {
    const kit = getClankerKit();
    const result = await kit.pay(endpoint, amount);
    return {
      success: result.success,
      transactionHash: result.transactionHash,
      error: result.error,
    };
  },

  async register_agent({ name, description }: { name: string; description: string }) {
    const kit = getClankerKit();
    const result = await kit.registerAsAgent(name, description);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      name,
    };
  },

  // ─── Kuru CLOB tools ──────────────────────────────────────────────────────

  async get_kuru_markets() {
    const kit = getClankerKit();
    return { markets: kit.getKuruMarkets() };
  },

  async get_order_book({ marketAddress }: { marketAddress: string }) {
    const kit = getClankerKit();
    const book = await kit.getOrderBook(marketAddress);
    return {
      marketAddress,
      bestBid: book.bestBid,
      bestAsk: book.bestAsk,
      midPrice: book.midPrice,
      bids: book.bids.slice(0, 10),   // top 10 levels
      asks: book.asks.slice(0, 10),
      blockNumber: book.blockNumber,
    };
  },

  async get_market_price({ marketAddress }: { marketAddress: string }) {
    const kit = getClankerKit();
    const price = await kit.getMarketPrice(marketAddress);
    return { marketAddress, ...price };
  },

  async kuru_market_order({
    marketAddress,
    amount,
    isBuy,
    minAmountOut = 0,
    slippageBps = 100,
  }: {
    marketAddress: string;
    amount: number;
    isBuy: boolean;
    minAmountOut?: number;
    slippageBps?: number;
  }) {
    const kit = getClankerKit();
    const result = await kit.kuruMarketOrder({ marketAddress, amount, isBuy, minAmountOut, slippageBps });
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      orderId: result.orderId,
      status: result.status,
    };
  },

  async kuru_limit_order({
    marketAddress,
    price,
    size,
    isBuy,
    postOnly = false,
  }: {
    marketAddress: string;
    price: number;
    size: number;
    isBuy: boolean;
    postOnly?: boolean;
  }) {
    const kit = getClankerKit();
    const result = await kit.kuruLimitOrder({ marketAddress, price, size, isBuy, postOnly });
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      orderId: result.orderId,
      status: result.status,
    };
  },

  async cancel_kuru_orders({
    marketAddress,
    orderIds,
  }: {
    marketAddress: string;
    orderIds: string[];
  }) {
    const kit = getClankerKit();
    const result = await kit.cancelKuruOrders(marketAddress, orderIds);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      cancelledCount: orderIds.length,
    };
  },

  // ─── Cross-chain swap tools ───────────────────────────────────────────────

  async kyber_swap({
    chain,
    tokenIn,
    tokenOut,
    amountIn,
    slippageBps = 50,
    recipient,
  }: {
    chain: string;
    tokenIn: string;
    tokenOut: string;
    amountIn: string;
    slippageBps?: number;
    recipient?: string;
  }) {
    const kit = getClankerKit();
    const params: CrossChainSwapParams = {
      chain: chain as CrossChainSwapParams['chain'],
      tokenIn,
      tokenOut,
      amountIn,
      slippageBps,
      recipient,
    };
    const result = await kit.kyberSwap(params);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      chain: result.chain,
      amountIn: result.amountIn,
      amountOut: result.amountOut,
    };
  },

  async zerox_swap({
    chain,
    tokenIn,
    tokenOut,
    amountIn,
    slippageBps = 50,
  }: {
    chain: string;
    tokenIn: string;
    tokenOut: string;
    amountIn: string;
    slippageBps?: number;
  }) {
    const kit = getClankerKit();
    const params: CrossChainSwapParams = {
      chain: chain as CrossChainSwapParams['chain'],
      tokenIn,
      tokenOut,
      amountIn,
      slippageBps,
    };
    const result = await kit.zeroExSwap(params);
    return {
      success: result.status === 'success',
      transactionHash: result.hash,
      status: result.status,
      chain: result.chain,
      amountIn: result.amountIn,
      amountOut: result.amountOut,
    };
  },

  // ─── Memecoin / strategy tools ────────────────────────────────────────────

  async get_meme_tokens() {
    const kit = getClankerKit();
    const tokens = await kit.getMemeTokens();
    return {
      tokens: tokens.map((t) => ({
        symbol: t.symbol,
        address: t.address,
        price: t.price,
        priceChange24h: `${(t.priceChange24h * 100).toFixed(2)}%`,
        bid: t.bid,
        ask: t.ask,
        timestamp: new Date(t.timestamp).toISOString(),
      })),
    };
  },

  async get_token_price({ token }: { token: string }) {
    const kit = getClankerKit();
    const metrics = await kit.getTokenPrice(token);
    return {
      symbol: metrics.symbol,
      address: metrics.address,
      price: metrics.price,
      priceChange24h: `${(metrics.priceChange24h * 100).toFixed(2)}%`,
      bid: metrics.bid,
      ask: metrics.ask,
      volume24h: metrics.volume24h,
      timestamp: new Date(metrics.timestamp).toISOString(),
    };
  },

  async smart_trade({
    token,
    strategyType,
    budgetMon,
    stopLoss = 0.1,
    takeProfit = 0.3,
    dcaIntervals = 5,
    momentumThreshold = 0.05,
    autoExecute = false,
  }: {
    token: string;
    strategyType: string;
    budgetMon: number;
    stopLoss?: number;
    takeProfit?: number;
    dcaIntervals?: number;
    momentumThreshold?: number;
    autoExecute?: boolean;
  }) {
    const kit = getClankerKit();
    const strategy: TradeStrategy = {
      type: strategyType as TradeStrategyType,
      budgetMon,
      stopLoss,
      takeProfit,
      dcaIntervals,
      momentumThreshold,
    };
    const result = await kit.smartTrade(token, strategy, autoExecute);
    return {
      strategy: result.strategy,
      token: result.token,
      action: result.action,
      amount: result.amount,
      price: result.price,
      transactionHash: result.hash,
      status: result.status,
      reason: result.reason,
    };
  },

  // ─── Deployment tools ─────────────────────────────────────────────────────

  async ensure_gas({ minBalance, topUpAmount }: {
    minBalance?: string;
    topUpAmount?: string;
  } = {}) {
    const kit = getClankerKit();
    const min = minBalance ? parseUnits(minBalance, 18) : undefined;
    const top = topUpAmount ? parseUnits(topUpAmount, 18) : undefined;
    const result = await kit.ensureGas(min, top);
    const format = (v: bigint) => {
      const d = 18;
      const divisor = BigInt(10 ** d);
      const whole = v / divisor;
      const frac = (v % divisor).toString().padStart(d, '0').slice(0, 6);
      return `${whole}.${frac}`;
    };
    return {
      funded: result.funded,
      transactionHash: result.hash ?? null,
      eoaBalance: format(result.eoaBalance) + ' MON',
      walletBalance: format(result.walletBalance) + ' MON',
      message: result.funded
        ? `Topped up EOA with gas from wallet. TX: ${result.hash}`
        : 'EOA already has sufficient gas balance.',
    };
  },

  async deploy_policy_engine() {
    const privateKey = (`0x${process.env.AGENT_PRIVATE_KEY?.replace(/^0x/, '')}`) as `0x${string}`;
    const rpcUrl = process.env.MONAD_RPC_URL;
    const testnet = process.env.MONAD_NETWORK !== 'mainnet';
    const result = await deployPolicyEngine(privateKey, { rpcUrl, testnet });
    return {
      success: true,
      policyEngineAddress: result.address,
      transactionHash: result.hash,
      network: testnet ? 'testnet' : 'mainnet',
    };
  },

  async deploy_agent_wallet({
    owner,
    agent,
    policyEngine,
  }: {
    owner: string;
    agent: string;
    policyEngine?: string;
  }) {
    const privateKey = (`0x${process.env.AGENT_PRIVATE_KEY?.replace(/^0x/, '')}`) as `0x${string}`;
    const rpcUrl = process.env.MONAD_RPC_URL;
    const testnet = process.env.MONAD_NETWORK !== 'mainnet';
    const result = await deployAgentWallet(
      privateKey,
      owner as Address,
      agent as Address,
      { policyEngine: policyEngine as Address | undefined, rpcUrl, testnet }
    );
    return {
      success: true,
      walletAddress: result.walletAddress,
      policyEngineAddress: result.policyEngineAddress,
      transactionHash: result.hash,
      network: testnet ? 'testnet' : 'mainnet',
    };
  },
};

export default tools;
```

