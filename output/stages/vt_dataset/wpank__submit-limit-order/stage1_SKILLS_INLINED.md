---
description: >-
  Submit a UniswapX Dutch auction limit order. Use when user wants to set a
  limit price, get MEV-protected execution, or submit an order that fills at
  the best available price. No gas cost until filled.
allowed-tools: >-
  Read, Glob, Grep,
  Task(subagent_type:trade-executor),
  mcp__uniswap__get_quote,
  mcp__uniswap__submit_uniswapx_order,
  mcp__uniswap__get_uniswapx_order_status,
  mcp__uniswap__check_safety_status
model: opus
---

# Submit Limit Order

Submit a gasless UniswapX Dutch auction limit order.

## Activation

Use this skill when the user says any of:
- "Set a limit order"
- "Buy X at price Y"
- "Submit a UniswapX order"
- "Limit buy/sell"

## Input Extraction

| Parameter | Required | Default | Source |
|-----------|----------|---------|--------|
| `tokenIn` | Yes | — | Token name/symbol |
| `tokenOut` | Yes | — | Token name/symbol |
| `amount` | Yes | — | Numeric value |
| `chain` | No | ethereum | Chain name |
| `limitPrice` | No | market price | Target price |
| `expiry` | No | 5 minutes | Duration for Dutch auction decay |

## Workflow

1. **Validate inputs**: Check token allowlist, spending limits, and UniswapX support on the target chain.

2. **Get current market price**: Call `get_quote` to establish the baseline price.

3. **Submit order**: Call `submit_uniswapx_order` with:
   - tokenIn, tokenOut, amount, chain
   - orderType: "dutch" (default) or "priority"

4. **Monitor** (optional): Poll `get_uniswapx_order_status` until filled, expired, or cancelled.

5. **Report**:

```
Limit Order Submitted (UniswapX Dutch Auction)

  Input:   1,000 USDC
  Target:  0.310 WETH (limit: 1 WETH = $3,225)
  Decay:   $3,225 → $3,200 over 5 minutes
  Status:  PENDING
  Order:   0xORDER_HASH...

  Gas: $0.00 (gasless until filled)
  Monitoring: Will report when filled or expired.
```

## Error Handling

| Error | User Message | Suggested Action |
|-------|-------------|-----------------|
| `UNISWAPX_NOT_SUPPORTED` | "UniswapX not available on [chain]." | Use supported chain or execute-swap |
| `ORDER_EXPIRED` | "Order expired without fill." | Adjust limit price or increase expiry |
| `SAFETY_TOKEN_NOT_ALLOWED` | "TOKEN is not on allowlist." | Add token to config |

## [Additional Markdown]

### README.md

# Submit Limit Order

Submit a UniswapX Dutch auction limit order with MEV-protected execution and no gas cost until the order is filled.

→ **[SKILL.md](SKILL.md)** — Full skill specification and workflow.

## Installation

Install into Claude Code or Cursor with:

```bash
npx skills add https://github.com/wpank/Agentic-Uniswap/tree/main/.ai/skills/submit-limit-order
```

Or via Clawhub:

```bash
npx clawhub@latest install submit-limit-order
```

## When to use

Use this skill when:

- You want to **set a target price** to buy or sell a token instead of executing immediately.
- You want **MEV-protected execution** via UniswapX fillers.
- You prefer **no upfront gas cost** and are comfortable waiting for fillers to execute your order.

## Example prompts

- "Create a limit order to buy 2 ETH with USDC if the price drops to $2,800."
- "Sell 1,000 UNI for USDC with a minimum price of $8.50 on Ethereum."
- "Place a UniswapX limit order to swap 5 WETH to USDC at a target price of $3,500/ETH."


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wpank",
  "slug": "submit-limit-order",
  "displayName": "Uniswap Submit Limit Order",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770745974656,
    "commit": "https://github.com/openclaw/skills/commit/94a2201d714ef78d8d629f7af632ea6ebecd0d0b"
  },
  "history": []
}
```

