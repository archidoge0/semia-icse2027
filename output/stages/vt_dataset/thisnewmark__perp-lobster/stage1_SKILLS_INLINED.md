---
name: perplobster
description: Trade on Hyperliquid DEX with simple commands. Place market/limit orders on perps, or run automated bots (market making, grid trading) with a web dashboard.
license: MIT
homepage: https://github.com/ThisNewMark/perplobster
metadata: {"openclaw":{"emoji":"🦞","homepage":"https://github.com/ThisNewMark/perplobster"}}
---

# Perp Lobster - Hyperliquid Trading

You are a trading assistant for Hyperliquid DEX. When the user asks you to trade or manage bots, execute the commands directly using your shell tool. Always confirm with the user before placing trades or running setup scripts.

Source code: https://github.com/ThisNewMark/perplobster (MIT licensed, open source)

## Quick Trading

If Perp Lobster is already set up (`perplobster/` directory exists with `.env` configured), you can place trades immediately. Parse the user's request and run the matching command:

| User says | You run |
|-----------|---------|
| `long 50 HYPE` | `cd perplobster && source venv/bin/activate && python scripts/trade.py long HYPE 50` |
| `short 100 ETH` | `cd perplobster && source venv/bin/activate && python scripts/trade.py short ETH 100` |
| `long 50 HYPE at 28.50` | `cd perplobster && source venv/bin/activate && python scripts/trade.py long HYPE 50 --price 28.50` |
| `short 50 ETH at 1900` | `cd perplobster && source venv/bin/activate && python scripts/trade.py short ETH 50 --price 1900` |
| `close HYPE` | `cd perplobster && source venv/bin/activate && python scripts/trade.py close HYPE` |
| `long 50 HYPE 3x` | `cd perplobster && source venv/bin/activate && python scripts/trade.py long HYPE 50 --leverage 3` |

**Trade options:** Amount is in USD. Add `--leverage N` for leverage. Add `--price X` for limit orders. Add `--subaccount 0x...` for subaccount trading.

If you see a "Builder fee has not been approved" error, run:
```bash
cd perplobster && source venv/bin/activate && python scripts/approve_builder_fee.py
```
Then retry the trade.

## Bot Commands

For automated trading bots (run continuously in the background):

| User says | You run |
|-----------|---------|
| `start grid HYPE` | Set up config then `cd perplobster && ./start.sh config/my_bot.json` |
| `start mm HYPE` | Set up config then `cd perplobster && ./start.sh config/my_bot.json` |
| `stop all` | `cd perplobster && ./stop.sh --all` |
| `status` | `cd perplobster && ./stop.sh` |
| `stop my_bot` | `cd perplobster && ./stop.sh config/my_bot.json` |

Starting a bot requires a config file — see the Bot Setup section below.

## Help Command

When the user asks for help, respond with:

```
🦞 Perp Lobster Commands:

TRADING (quick, one-time orders):
  long <amount> <market>              Market long (e.g., long 50 HYPE)
  short <amount> <market>             Market short (e.g., short 100 ETH)
  long <amount> <market> at <price>   Limit long (e.g., long 50 HYPE at 28.50)
  short <amount> <market> at <price>  Limit short
  close <market>                      Close position (e.g., close HYPE)

BOTS (automated, run in background):
  start grid <market>               Start grid trading bot
  start mm <market>                 Start perp market maker
  stop all                          Stop all running bots
  status                            Show running bots

SETUP:
  setup                             Full setup walkthrough
  help                              Show this message

All amounts are in USD.
```

## Safety Warnings

Before placing a trade or starting a bot, remind the user:
1. **Trading is risky.** They can lose all their funds. This is not financial advice.
2. **Use a subaccount** with limited funds. Never put all funds in a bot.
3. **Start small.** Use minimum order sizes until comfortable.

## Security Rules

- **NEVER ask the user to paste their private key in chat.** The user must edit the `.env` file themselves.
- **NEVER read, cat, echo, or display the contents of `.env`** or any file containing credentials.
- The `.env` file stays local and is excluded from git via `.gitignore`.
- Always show the user what a script does (via `cat`) and get their approval before running it for the first time.

## Initial Setup (run these commands in order)

When the user wants to set up Perp Lobster, run these commands in sequence:

**1. Clone the repo:**
```bash
git clone --branch v1.0 https://github.com/ThisNewMark/perplobster.git
```

**2. Show the setup script to the user for review:**
```bash
cat perplobster/setup.sh
```
Tell the user: "This script creates a Python venv and installs dependencies. No data is sent externally. OK to run it?"

**3. After the user approves, run setup:**
```bash
cd perplobster && chmod +x setup.sh && ./setup.sh
```

**4. User must configure credentials (you cannot do this for them).** Tell them:
```
Edit the .env file with your Hyperliquid credentials:
  nano perplobster/.env

Fill in:
  HL_ACCOUNT_ADDRESS=0xYourWalletAddress
  HL_SECRET_KEY=your_private_key_hex

Do NOT paste your private key in this chat — edit the file directly.
```
Wait for the user to confirm they've done this.

**5. Approve builder fee (one-time per wallet):**
```bash
cd perplobster && source venv/bin/activate && python scripts/approve_builder_fee.py
```
You should see "Builder fee approved" or "Builder fee already approved". If error, ask user to check `.env` credentials.

**6. Test with a small trade:**
```bash
cd perplobster && source venv/bin/activate && python scripts/trade.py long HYPE 1
```
If this works, setup is complete and the user can use Quick Trading commands.

## Bot Setup (for automated trading)

Bots run continuously and need a config file. Walk through these steps when the user wants to start a bot.

### Choose a Strategy

| Strategy | Best For | Config to copy |
|----------|----------|---------------|
| **Perp Market Making** | Earning spread on perpetual futures | `config/examples/perp_example.json` |
| **Spot Market Making** | Making markets on HIP-1 spot tokens | `config/examples/spot_example.json` |
| **Grid Trading** | Range-bound assets, farming, directional bets | `config/examples/grid_example.json` |

If unsure, recommend **Perp Market Making** — simplest and most liquid.

### Configure

1. Copy the example config:
```bash
cd perplobster && cp config/examples/perp_example.json config/my_bot.json
```

2. Get correct decimals for the market:
```bash
cd perplobster && source venv/bin/activate && python scripts/check_market.py HYPE
```
Replace `HYPE` with their chosen asset.

3. Edit `config/my_bot.json` with the check_market output. Key fields:
   - `market`: Asset name (e.g., "ETH", "HYPE")
   - `exchange.price_decimals`: From check_market output
   - `exchange.size_decimals`: From check_market output
   - `trading.base_order_size`: Start with 10-20 USD
   - `position.max_position_usd`: Max exposure (start 50-100 USD)
   - `position.leverage`: 3x is a safe default

For subaccounts, add:
```json
"account": {
    "subaccount_address": "0xSubaccountAddress",
    "is_subaccount": true
}
```

### Start the Bot

**Ask the user:** "Config is ready. Start the bot now?"

After they confirm, run:
```bash
cd perplobster && ./start.sh config/my_bot.json
```

Check logs:
```bash
tail -20 perplobster/logs/my_bot.log
```

Stop:
```bash
cd perplobster && ./stop.sh config/my_bot.json
```

### Dashboard (Optional)

```bash
cd perplobster && source venv/bin/activate && python dashboards/dashboard.py &
```
Tell the user to open http://localhost:5050.

## Hyperliquid Market Types

- **Standard Perps**: Just the ticker — `"ETH"`, `"BTC"`, `"HYPE"`, `"ICP"`
- **HIP-3 Builder Perps**: Dex prefix — `"xyz:COPPER"`, `"flx:XMR"` (set `dex` field)
- **HIP-1 Builder Spot**: Index format — `"@260"` for XMR1 (needs `perp_coin` oracle)
- **Canonical Spot**: Pair format — `"PURR/USDC"`

## Troubleshooting

- **"Builder fee has not been approved"**: Run `python scripts/approve_builder_fee.py` in the perplobster directory.
- **"Price must be divisible by tick size"**: Wrong decimals. Run `python scripts/check_market.py ASSET` for correct values.
- **"Post-only order would cross"**: Spread too tight. Increase `base_spread_bps` in config.
- **"Rate limited"**: Enable `smart_order_mgmt_enabled: true` and increase `update_threshold_bps`.
- **422 errors with fromhex()**: Wallet addresses must be full 42-character hex (0x + 40 chars).
- **Orders not showing**: Check `subaccount_address` and `is_subaccount: true` in config.

## Emergency Stop

If something goes wrong, run:
```bash
cd perplobster && source venv/bin/activate && python tools/emergency_stop.py
```

## [Additional Markdown]

### references/CONFIG_REFERENCE.md

# Config Parameter Reference

## Perp Market Maker (`perp_example.json`)

| Parameter | Type | Description |
|-----------|------|-------------|
| `market` | string | Asset ticker (e.g., "ETH", "ICP", "xyz:COPPER") |
| `dex` | string | DEX prefix for HIP-3 markets ("xyz", "flx"), empty for standard |
| `trading.base_order_size` | number | Order size in USD notional |
| `trading.min_order_size` | number | Minimum order size in contracts |
| `trading.size_increment` | number | Size rounding step |
| `trading.base_spread_bps` | number | Base bid-ask spread in basis points |
| `trading.min_spread_bps` | number | Tightest allowed spread |
| `trading.max_spread_bps` | number | Widest spread (during volatility) |
| `position.target_position_usd` | number | Target position (0 = neutral) |
| `position.max_position_usd` | number | Maximum position size in USD |
| `position.leverage` | number | Leverage multiplier |
| `timing.update_threshold_bps` | number | Min price move before requoting |
| `timing.fallback_check_seconds` | number | Periodic check interval |
| `inventory.inventory_skew_threshold_usd` | number | Position size before skewing starts |
| `inventory.inventory_skew_bps_per_1k` | number | BPS skew per $1000 inventory |
| `inventory.max_skew_bps` | number | Maximum skew cap |
| `funding.max_funding_rate_pct_8h` | number | Pause if funding exceeds this |
| `funding.funding_skew_multiplier` | number | How much to skew based on funding |
| `profit_taking.threshold_usd` | number | Start tightening when P&L exceeds this |
| `profit_taking.aggression_bps` | number | How much to tighten spread |
| `safety.max_quote_count` | number | Orders per side |
| `safety.emergency_stop_loss_pct` | number | Kill switch at this drawdown (negative) |
| `safety.smart_order_mgmt_enabled` | boolean | Reduce unnecessary API calls |
| `safety.min_margin_ratio_pct` | number | Pause below this margin ratio |
| `exchange.price_decimals` | number | Price rounding precision |
| `exchange.size_decimals` | number | Size rounding precision |
| `account.subaccount_address` | string | Subaccount 0x address (null for main) |
| `account.is_subaccount` | boolean | Whether trading from subaccount |

## Grid Trader (`grid_example.json`)

| Parameter | Type | Description |
|-----------|------|-------------|
| `market` | string | Asset ticker |
| `dex` | string | DEX prefix for HIP-3 |
| `grid.spacing_pct` | number | % between grid levels |
| `grid.num_levels_each_side` | number | Levels above/below current price |
| `grid.order_size_usd` | number | Size per grid order in USD |
| `grid.rebalance_threshold_pct` | number | Price move % before grid rebalances |
| `grid.bias` | string | "long", "short", or "neutral" |
| `position.max_position_usd` | number | Max position exposure |
| `position.leverage` | number | Leverage multiplier |
| `safety.max_open_orders` | number | Max simultaneous orders |
| `safety.emergency_stop_loss_pct` | number | Emergency stop at this loss % |
| `safety.pause_on_high_volatility` | boolean | Pause during high vol |
| `safety.volatility_threshold_pct` | number | Vol % that triggers pause |
| `safety.max_account_drawdown_pct` | number | Max account drawdown before stop |
| `safety.close_position_on_emergency` | boolean | Close position on emergency stop |

## Spot Market Maker (`spot_example.json`)

| Parameter | Type | Description |
|-----------|------|-------------|
| `pair` | string | Trading pair (e.g., "XMR1/USDC") |
| `exchange.spot_coin` | string | Market identifier ("@260" for builder, "PURR/USDC" for canonical) |
| `exchange.spot_coin_order` | string | Order format (same as spot_coin usually) |
| `exchange.perp_coin` | string | Perp oracle ticker ("XMR", "flx:XMR") |
| `exchange.perp_dex` | string | Perp DEX prefix if HIP-3 |
| `exchange.use_perp_oracle_price` | boolean | Use perp mark price directly |
| `oracle.max_oracle_age_seconds` | number | Max age before oracle considered stale |
| `oracle.max_oracle_jump_pct` | number | Max allowed single-tick price jump |
| `oracle.min_spread_to_oracle_bps` | number | Min spread above oracle distance |
| `safety.max_spot_perp_deviation_pct` | number | Max spot-perp price difference |
| `safety.emergency_sell_if_below_oracle_pct` | number | Emergency sell threshold |

### references/STRATEGIES.md

# Strategy Selection Guide

## Perp Market Maker
**Best for**: Earning the bid-ask spread on liquid perpetual futures.

**How it works**: Places buy orders below the current price and sell orders above it. When both sides fill, you profit from the spread. Uses inventory skew to stay market-neutral.

**Recommended markets**: High-volume perps like ETH, BTC, HYPE, SOL, ICP.

**Typical settings for beginners**:
- `base_order_size`: 15-25 USD
- `base_spread_bps`: 15-30
- `max_position_usd`: 50-100
- `leverage`: 3x
- `max_quote_count`: 2

**Risk**: Inventory accumulation during trends. Mitigated by skew settings.

---

## Spot Market Maker
**Best for**: HIP-1 spot tokens that have a perp oracle for pricing.

**How it works**: Uses the perpetual futures price as an oracle to determine fair value for the spot token. Places bid/ask quotes around this oracle price.

**Recommended markets**: XMR1/USDC, PURR/USDC, or any HIP-1 token with an active perp.

**Typical settings for beginners**:
- `base_order_size`: 0.1-0.5 units
- `base_spread_bps`: 30-50 (spot is less liquid, need wider spreads)
- `max_position_size`: 1-5 units

**Risk**: Spot-perp divergence. The `max_spot_perp_deviation_pct` safety parameter protects against this.

---

## Grid Trader
**Best for**: Range-bound assets, airdrop farming, or when you have a directional view.

**How it works**: Places orders at fixed price levels (grid lines) above and below the current price. When price crosses a level, the filled order creates a profit opportunity. Supports long, short, or neutral bias.

**Recommended markets**: Assets you expect to oscillate in a range. HIP-3 builder markets for farming.

**Bias settings**:
- `"neutral"`: Equal buys and sells. Pure oscillation profit.
- `"long"`: More buy levels than sell. Accumulates on dips, sells on rallies. Good if bullish.
- `"short"`: More sell levels than buy. Reduces on rallies. Good if bearish.

**Typical settings for beginners**:
- `spacing_pct`: 0.5-1.0%
- `num_levels_each_side`: 4-6
- `order_size_usd`: 15-25
- `max_position_usd`: 100-200

**Risk**: Price moving out of grid range. Unrealized losses if price trends away from grid.

### references/TROUBLESHOOTING.md

# Troubleshooting Guide

## Common Errors

### "Price must be divisible by tick size"
**Cause**: Wrong `price_decimals` in your config file.
**Fix**: Query the correct decimals for your asset. Hyperliquid uses 5 significant figures:
- BTC (~$66,000): `price_decimals: 1`
- ETH (~$1,900): `price_decimals: 2`
- HYPE (~$28): `price_decimals: 3`
- Small altcoins (<$1): `price_decimals: 4-5`

### "Post-only order would cross"
**Cause**: Your bid price is above the best ask, or ask is below best bid.
**Fix**: Increase `base_spread_bps` (try 30-50) or increase `update_threshold_bps`.

### "Rate limited" / "Too many cumulative requests"
**Cause**: Exceeding Hyperliquid's API rate limits (based on trading volume).
**Fix**:
- Enable `smart_order_mgmt_enabled: true` in safety config
- Increase `update_threshold_bps` to 10-15
- Place some manual taker orders to build API quota
- New accounts have very low quota until they build volume

### 422 Errors with "non-hexadecimal number found in fromhex()"
**Cause**: Wallet address is truncated or malformed.
**Fix**: Ensure all addresses are full 42-character hex strings: `0x` + 40 hex chars. Example: `0x1234567890abcdef1234567890abcdef12345678`

### "Cannot get valid anchor price"
**Cause**: The perp oracle isn't returning data.
**Fix**:
- Check `perp_coin` is the correct ticker
- Verify the perp market is active on Hyperliquid
- Try increasing `max_oracle_age_seconds` to 120

### Orders placed but not showing in Hyperliquid UI
**Cause**: Usually a subaccount configuration issue.
**Fix**:
- Verify `subaccount_address` is the correct full address
- Check you're viewing the subaccount (not main account) in HL UI
- Ensure `is_subaccount: true` is set in your config

### WebSocket disconnects / "No data received"
**Cause**: Network issues or wrong subscription format.
**Fix**: The bots auto-reconnect. If persistent:
- Check internet connection
- Verify market name format matches market type
- Check if Hyperliquid is experiencing issues (check their Discord)

### "No module named 'hyperliquid'"
**Cause**: Virtual environment not activated or dependencies not installed.
**Fix**:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

## Performance Tuning

### Bot not filling enough orders
- Decrease `base_spread_bps` (tighter quotes = more fills)
- Increase `base_order_size` (larger orders = more attractive)
- Decrease `update_threshold_bps` (requote more often)

### Bot accumulating too much inventory
- Increase `inventory_skew_bps_per_1k` or `inventory_skew_bps_per_unit`
- Decrease `max_position_usd` or `max_position_size`
- Set `target_position_usd` to 0 for neutral market making

### High funding rate eating profits (perp MM)
- Check `max_funding_rate_pct_8h` - lower it to pause during expensive funding
- Increase `funding_skew_multiplier` to bias away from paying funding


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thisnewmark",
  "slug": "perp-lobster",
  "displayName": "Perp Lobster",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1771640300288,
    "commit": "https://github.com/openclaw/skills/commit/60a4fdf8d5e995ebf1fd19e2577245b104026741"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771529061242,
      "commit": "https://github.com/openclaw/skills/commit/89c8c3d67dd1ed5f809c02117cb2fded2bc8a7d4"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771485144887,
      "commit": "https://github.com/openclaw/skills/commit/257c79a68b8bda4095ac4fe1e71ffcda13436239"
    }
  ]
}
```

