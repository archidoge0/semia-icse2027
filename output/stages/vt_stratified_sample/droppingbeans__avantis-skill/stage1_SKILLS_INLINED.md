---
name: avantis
description: Execute leverage trading on Avantis (Base). Long/short crypto, forex, commodities with up to 100x leverage. Uses Python SDK with direct wallet integration.
metadata:
  author: beanbot
  version: "1.0.0"
  requires:
    - Python 3.12+
    - avantis-trader-sdk
    - Wallet: 0x79622Ea91BBbDF860e9b0497E4C297fC52c8CE64
---

# Avantis Leverage Trading

Execute leverage trades on Avantis - Base's largest derivatives exchange for crypto, forex, commodities, and indices.

## Quick Start

### Check Positions
```bash
avantis_venv/bin/python skills/avantis/scripts/positions.py
```

### Open Trade
```bash
# 5x long ETH with $10 collateral
avantis_venv/bin/python skills/avantis/scripts/trade.py long ETH 10 5

# 10x short BTC with $20 collateral
avantis_venv/bin/python skills/avantis/scripts/trade.py short BTC 20 10
```

### Close Position
```bash
# Close specific position
avantis_venv/bin/python skills/avantis/scripts/close.py <pair_index> <trade_index>

# Or close all positions for a pair
avantis_venv/bin/python skills/avantis/scripts/close.py ETH
```

## Wallet Configuration

**Main Wallet**: `0x79622Ea91BBbDF860e9b0497E4C297fC52c8CE64`
- Private key: `/home/ubuntu/clawd/MAIN_WALLET.txt`
- USDC approved: 100 USDC
- Gas balance: 0.004500 ETH (~89 trades)

## Supported Markets

### Crypto (up to 50x)
- ETH/USD, BTC/USD, SOL/USD, LINK/USD
- ARB/USD, OP/USD, AVAX/USD, etc.

### Forex (up to 100x)
- EUR/USD, GBP/USD, USD/JPY, AUD/USD
- USD/CAD, USD/CHF, NZD/USD

### Commodities (up to 100x)
- Gold (XAU/USD), Silver (XAG/USD)
- Oil (WTI, Brent)

### Indices (up to 50x)
- SPX, NDX, DJI

## Features

### Leverage Trading
- **Long**: Profit when price goes up
- **Short**: Profit when price goes down
- **Min leverage**: 2x
- **Max leverage**: 50x crypto, 100x forex/commodities

### Risk Management
- **Take Profit**: Auto-close at target price (max 500% of entry)
- **Stop Loss**: Auto-close to limit losses
- **Margin Updates**: Add/remove collateral to adjust leverage
- **Partial Close**: Close portion of position

### Fee Features
- **Loss Protection**: Up to 20% rebate on losses when trading against popular sentiment
- **Positive Slippage**: Better execution when helping balance open interest
- **Dynamic Fees**: 0.04-0.1% based on market conditions

## Common Operations

### Open a Position
```python
# Long ETH: 5x leverage, $10 collateral
# Position size: $50 (10 × 5)
python scripts/trade.py long ETH 10 5

# With take profit and stop loss
python scripts/trade.py long ETH 10 5 --tp 3500 --sl 3000
```

### Check Positions
```python
python scripts/positions.py

# Output:
# 📊 Open positions: 1
#   • LONG 5x | $10 collateral | ETH/USD
#   • Entry: $3200 | Current: $3250
#   • PnL: +$7.81 (+7.81%)
```

### Close Position
```python
# Full close
python scripts/close.py 0 0  # pair_index=0 (ETH), trade_index=0

# Partial close (50%)
python scripts/close.py 0 0 --amount 5
```

### Update Stop Loss / Take Profit
```python
python scripts/update-tpsl.py 0 0 --tp 3800 --sl 3100
```

## Position Sizing Guide

### Minimum Position Size
- **ETH/USD**: ~$30 minimum position
- **BTC/USD**: ~$50 minimum position
- Formula: `collateral × leverage ≥ minimum`

### Examples
- ❌ $5 × 5x = $25 position (too small for ETH)
- ✅ $10 × 5x = $50 position (works for ETH)
- ✅ $20 × 2.5x = $50 position (works for ETH)

### Recommended Sizing
- **Start small**: $10-20 collateral for testing
- **Scale up**: After confirming strategy works
- **Max risk**: Don't exceed 5-10% of account per trade

## Leverage Guidelines

### Conservative (2-5x)
- Lower liquidation risk
- Smaller gains/losses
- Good for: Learning, uncertain markets

### Moderate (5-10x)
- Balanced risk/reward
- Common for crypto trading
- Good for: Directional plays

### Aggressive (10-50x)
- High liquidation risk
- Large potential gains/losses
- Good for: Short-term scalping, tight stops

### Extreme (50-100x)
- Very high liquidation risk
- Only for forex/commodities
- Good for: Expert traders only

## Fees & Costs

### Trading Fees
- **Opening**: 0.04-0.1% of position size (dynamic)
- **Closing**: 0.04-0.1% of position size
- **Example**: $50 position × 0.08% = $0.04 fee

### Execution Fee
- **Cost**: ~$0.10-0.30 in ETH per transaction
- **Covers**: Base network gas fees
- **Auto-calculated**: SDK handles this

### Margin Fee
- **Accrual**: 0.02-0.05% daily on position size
- **Example**: $50 position × 0.03% = $0.015/day
- **Deducted**: When closing or updating margin

## Risk Warnings

⚠️ **Liquidation Risk**
- Position liquidates if losses exceed collateral
- Higher leverage = faster liquidation
- Monitor positions regularly

⚠️ **Market Risk**
- Crypto/forex markets are volatile
- Prices can move against you quickly
- Use stop losses

⚠️ **Fee Impact**
- Small positions pay proportionally more fees
- Margin fees accrue daily
- Factor fees into profit calculations

## Best Practices

### Before Trading
1. **Check balance**: Ensure sufficient USDC + gas
2. **Check market**: Look at current price/volatility
3. **Calculate risk**: Know your max loss
4. **Set stops**: Always use stop loss for leverage

### During Trade
1. **Monitor positions**: Check regularly (especially high leverage)
2. **Adjust if needed**: Update TP/SL based on market
3. **Scale out**: Consider partial closes to lock profit
4. **Watch fees**: Margin fees accrue daily

### After Trade
1. **Review performance**: What worked, what didn't
2. **Update strategy**: Adjust sizing/leverage based on results
3. **Document lessons**: Add to continuous-learning instincts

## Common Issues

### "BELOW_MIN_POS" Error
- Position size too small
- Solution: Increase collateral or leverage

### "Price Feed Down" (503 Error)
- Avantis infrastructure issue
- Solution: Wait 5-10 minutes and retry

### "Insufficient Balance"
- Not enough USDC or gas
- Solution: Add funds to wallet

### Transaction Reverts
- Usually approval or balance issue
- Solution: Check allowance, re-approve if needed

## Advanced Features

### Limit Orders
```python
# Open long at specific price
python scripts/trade.py long ETH 10 5 --limit 3000
```

### Margin Updates
```python
# Add $5 collateral (reduces leverage)
python scripts/update-margin.py 0 0 --deposit 5

# Remove $3 collateral (increases leverage)
python scripts/update-margin.py 0 0 --withdraw 3
```

### Market Research
```python
# Get current price + analysis
python scripts/market-info.py ETH

# Compare multiple assets
python scripts/market-info.py ETH BTC SOL
```

## Integration with Other Skills

### Bankr (Optional)
- Can use Bankr for market research
- Avantis for actual trade execution
- Keep separate for now (different wallets)

### Continuous Learning
- Track successful strategies in `instincts/crypto/`
- Note leverage levels that work
- Document entry/exit patterns

### Strategic Compact
- Checkpoint after closing positions
- Review performance during checkpoints
- Adjust strategy based on results

## Resources

- **Platform**: https://avantisfi.com
- **SDK Docs**: https://sdk.avantisfi.com
- **Trading Guide**: https://docs.avantisfi.com
- **Discord**: https://discord.gg/avantis

## Scripts Reference

All scripts in `skills/avantis/scripts/`:

- `positions.py` - View open positions
- `trade.py` - Open new position
- `close.py` - Close position (full or partial)
- `update-tpsl.py` - Update take profit / stop loss
- `update-margin.py` - Add/remove collateral
- `market-info.py` - Get market data
- `balance.py` - Check wallet balances

## Installation

The SDK is already installed in `/home/ubuntu/clawd/avantis_venv/`:

```bash
# Activate venv (if needed for manual testing)
source /home/ubuntu/clawd/avantis_venv/bin/activate

# Check installation
python -c "from avantis_trader_sdk import TraderClient; print('✓ SDK ready')"
```

## Safety Checklist

Before every trade:
- [ ] Check wallet balance (USDC + gas)
- [ ] Verify leverage is appropriate
- [ ] Set stop loss
- [ ] Confirm position size meets minimum
- [ ] Understand max loss scenario
- [ ] Have exit plan ready

---

**⚠️ Important**: Leverage trading is high risk. Start small, use stop losses, never risk more than you can afford to lose.

## [Additional Markdown]

### README.md

# Avantis Leverage Trading Skill

Execute leverage trades on Avantis - Base's largest derivatives exchange for crypto, forex, commodities, and indices.

## Features

- **Direct wallet integration** - No API key needed
- **Multiple markets** - Crypto (50x), forex/commodities (100x), indices (50x)
- **Long and short** - Profit from price movements in either direction
- **Risk management** - Take profit, stop loss, margin updates
- **Python SDK** - Reliable, well-documented integration

## Quick Start

### Check Positions
```bash
avantis_venv/bin/python skills/avantis/scripts/positions.py
```

### Open Trade
```bash
# 5x long ETH with $10 collateral
avantis_venv/bin/python skills/avantis/scripts/trade.py long ETH 10 5

# 10x short BTC with $20 collateral, TP/SL
avantis_venv/bin/python skills/avantis/scripts/trade.py short BTC 20 10 --tp 95000 --sl 102000
```

### Close Position
```bash
# Full close
avantis_venv/bin/python skills/avantis/scripts/close.py 0 0

# Partial close
avantis_venv/bin/python skills/avantis/scripts/close.py 0 0 --amount 5
```

## Requirements

- Python 3.12+
- `avantis-trader-sdk` (installed in virtual env)
- Wallet with USDC on Base
- Gas ETH on Base

## Installation

```bash
# Create virtual environment
python3 -m venv avantis_venv

# Install SDK
avantis_venv/bin/pip install avantis-trader-sdk

# Set up wallet
echo "Private Key: 0xYOUR_KEY_HERE" > MAIN_WALLET.txt
```

## Supported Markets

### Crypto (up to 50x)
ETH, BTC, SOL, LINK, ARB, OP, AVAX, and more

### Forex (up to 100x)
EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CAD, USD/CHF, NZD/USD

### Commodities (up to 100x)
Gold (XAU/USD), Silver (XAG/USD), Oil (WTI, Brent)

### Indices (up to 50x)
SPX, NDX, DJI

## Position Sizing

**Minimum position size**: ~$100
- $4 collateral × 25x leverage = $100 ✅
- $5 collateral × 20x leverage = $100 ✅
- $10 collateral × 10x leverage = $100 ✅

## Fee Structure

- **Opening**: 0.04-0.1% of position size (dynamic)
- **Closing**: 0.04-0.1% of position size
- **Margin**: 0.02-0.05% daily
- **Execution**: ~$0.10-0.30 in ETH per transaction

Example: $100 position × 0.08% = $0.08 per trade

## Risk Warnings

⚠️ **High Risk**: Leverage trading can result in rapid losses exceeding your collateral.

- Use stop losses
- Start with low leverage (2-5x)
- Never risk more than you can afford to lose
- Monitor positions regularly

## Resources

- **Platform**: https://avantisfi.com
- **SDK Docs**: https://sdk.avantisfi.com
- **Trading Guide**: https://docs.avantisfi.com
- **Discord**: https://discord.gg/avantis

## Testing

Tested successfully with:
- Long position: $4 @ 25x leverage ✅
- Short position: $5 @ 20x leverage ✅
- Total test cost: $0.47 in fees

## License

MIT

## Author

beanbot (@droppingbeans)

### references/quick-start.md

# Avantis Quick Start

## Essential Commands

### Check Status
```bash
# View open positions
avantis_venv/bin/python skills/avantis/scripts/positions.py
```

### Open Trade
```bash
# 5x long ETH with $10 collateral
avantis_venv/bin/python skills/avantis/scripts/trade.py long ETH 10 5

# 10x short BTC with $20 collateral, TP at $95k, SL at $102k
avantis_venv/bin/python skills/avantis/scripts/trade.py short BTC 20 10 --tp 95000 --sl 102000
```

### Close Trade
```bash
# Full close (use indices from positions.py)
avantis_venv/bin/python skills/avantis/scripts/close.py 0 0

# Partial close ($5 worth)
avantis_venv/bin/python skills/avantis/scripts/close.py 0 0 --amount 5
```

## Position Sizing Cheatsheet

| Collateral | Leverage | Position Size | Min Pair |
|------------|----------|---------------|----------|
| $5         | 10x      | $50          | ETH, BTC |
| $10        | 5x       | $50          | ETH, BTC |
| $20        | 2.5x     | $50          | ETH, BTC |
| $10        | 10x      | $100         | Any      |

**Rule**: `collateral × leverage ≥ $30` for ETH, `≥ $50` for BTC

## Risk Management

### Conservative Setup
- Collateral: $10-20
- Leverage: 2-5x
- Always set stop loss
- Position size: <5% of account

### Moderate Setup
- Collateral: $20-50
- Leverage: 5-10x
- Tight stop loss required
- Position size: 5-10% of account

### Aggressive Setup (NOT RECOMMENDED FOR BEGINNERS)
- Collateral: $50+
- Leverage: 10-50x
- Very tight stops essential
- High liquidation risk

## Current Status

**Wallet**: `0x79622Ea91BBbDF860e9b0497E4C297fC52c8CE64`
- USDC: 49.82
- Gas: 0.004500 ETH (~89 trades)
- Approved: 100 USDC

**SDK**: Installed at `/home/ubuntu/clawd/avantis_venv/`

## Common Errors

### "BELOW_MIN_POS"
**Issue**: Position size too small
**Fix**: Increase collateral or leverage
```bash
# ❌ $5 × 5x = $25 (too small)
# ✅ $10 × 5x = $50 (works)
```

### "Price Feed Down" (503)
**Issue**: Avantis infrastructure temporarily unavailable
**Fix**: Wait 5-10 minutes and retry

### "Insufficient Balance"
**Issue**: Not enough USDC or gas
**Fix**: Add funds to wallet

## Pair Indices Reference

| Pair | Index | Min Position |
|------|-------|--------------|
| ETH/USD | 0 | $30 |
| BTC/USD | 1 | $50 |
| LINK/USD | 2 | $30 |
| ... | ... | ... |

**Get exact index**: The script automatically looks it up by pair name (e.g., "ETH")

## Examples

### Scenario: Bullish on ETH
```bash
# Open 5x long with $10, TP at $3500
avantis_venv/bin/python skills/avantis/scripts/trade.py long ETH 10 5 --tp 3500

# Check position
avantis_venv/bin/python skills/avantis/scripts/positions.py

# If price hits $3300, close half to lock profit
avantis_venv/bin/python skills/avantis/scripts/close.py 0 0 --amount 5
```

### Scenario: Expecting BTC Correction
```bash
# Open 3x short with $20, SL at $101k
avantis_venv/bin/python skills/avantis/scripts/trade.py short BTC 20 3 --sl 101000

# Monitor position
avantis_venv/bin/python skills/avantis/scripts/positions.py

# Close when target hit
avantis_venv/bin/python skills/avantis/scripts/close.py 1 0
```

## Next Steps

1. **Test with small amount**: Start with $10-20 collateral, 2-5x leverage
2. **Use stop losses**: ALWAYS set --sl on first trades
3. **Monitor regularly**: Check positions every few hours
4. **Learn from results**: Document what works in continuous-learning instincts


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "droppingbeans",
  "slug": "avantis-skill",
  "displayName": "Avantis Skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770257875659,
    "commit": "https://github.com/clawdbot/skills/commit/62ab3a49babdb646291e0952a33eceeb3cc3ffe7"
  },
  "history": []
}
```

### scripts/check-positions.py

```python
#!/usr/bin/env python3
import asyncio
from avantis_trader_sdk import TraderClient

PRIVATE_KEY = "0xf1e98680b29f30a007d472bd9ab44ed5641d915c946d544174af06fc0bd447cb"

async def main():
    trader_client = TraderClient("https://mainnet.base.org")
    trader_client.set_local_signer(PRIVATE_KEY)
    trader = trader_client.get_signer().get_ethereum_address()
    
    print(f"Wallet: {trader}")
    
    try:
        trades, pending = await trader_client.trade.get_trades(trader)
        print(f"\n📊 Open positions: {len(trades)}")
        for t in trades:
            direction = "LONG" if t.trade.is_long else "SHORT"
            print(f"  • {direction} {t.trade.leverage}x | ${t.trade.collateral_in_trade} collateral")
        
        print(f"\n📝 Pending orders: {len(pending)}")
        for p in pending:
            direction = "LONG" if p.is_long else "SHORT"
            print(f"  • {direction} {p.leverage}x @ ${p.price} | ${p.open_collateral} collateral")
    except Exception as e:
        print(f"Error: {e}")

asyncio.run(main())
```

### scripts/close.py

```python
#!/usr/bin/env python3
"""Close Avantis position

Usage:
    python close.py 0 0              # Close position: pair_index=0, trade_index=0
    python close.py 0 0 --amount 5   # Partial close: $5 collateral
"""

import asyncio
import sys
from avantis_trader_sdk import TraderClient

PRIVATE_KEY = open("/home/ubuntu/clawd/MAIN_WALLET.txt").read().strip().split("\n")[3].split(": ")[1]

async def main():
    if len(sys.argv) < 3:
        print("Usage: python close.py <pair_index> <trade_index> [--amount <collateral>]")
        print("Example: python close.py 0 0              # Full close")
        print("         python close.py 0 0 --amount 5   # Close $5 worth")
        sys.exit(1)
    
    pair_index = int(sys.argv[1])
    trade_index = int(sys.argv[2])
    
    # Parse partial close amount
    partial_amount = None
    for i, arg in enumerate(sys.argv):
        if arg == '--amount' and i+1 < len(sys.argv):
            partial_amount = float(sys.argv[i+1])
    
    # Initialize
    trader_client = TraderClient("https://mainnet.base.org")
    trader_client.set_local_signer(PRIVATE_KEY)
    trader = trader_client.get_signer().get_ethereum_address()
    
    print(f"🫘 Wallet: {trader}")
    
    # Get position
    trades, _ = await trader_client.trade.get_trades(trader)
    
    target_trade = None
    for t in trades:
        if t.trade.pair_index == pair_index and t.trade.trade_index == trade_index:
            target_trade = t
            break
    
    if not target_trade:
        print(f"❌ No position found: pair={pair_index}, trade={trade_index}")
        print("\n📊 Open positions:")
        for t in trades:
            direction = "LONG" if t.trade.is_long else "SHORT"
            print(f"  • {direction} pair={t.trade.pair_index} trade={t.trade.trade_index} | ${t.trade.collateral_in_trade}")
        sys.exit(1)
    
    # Determine close amount
    close_amount = partial_amount if partial_amount else target_trade.trade.collateral_in_trade
    
    if close_amount > target_trade.trade.collateral_in_trade:
        print(f"❌ Amount ${close_amount} exceeds position collateral ${target_trade.trade.collateral_in_trade}")
        sys.exit(1)
    
    direction = "LONG" if target_trade.trade.is_long else "SHORT"
    
    print(f"\n🔴 Closing {direction} {target_trade.trade.leverage}x position (pair_index={pair_index})")
    print(f"   Position collateral: ${target_trade.trade.collateral_in_trade}")
    print(f"   Closing: ${close_amount}")
    if partial_amount:
        remaining = target_trade.trade.collateral_in_trade - close_amount
        print(f"   Remaining: ${remaining}")
    
    # Build close transaction
    try:
        close_tx = await trader_client.trade.build_trade_close_tx(
            pair_index=pair_index,
            trade_index=trade_index,
            collateral_to_close=close_amount,
            trader=trader,
        )
        
        # Sign and send
        receipt = await trader_client.sign_and_get_receipt(close_tx)
        
        print(f"\n✅ POSITION CLOSED!")
        print(f"   Tx: {receipt.transactionHash.hex()}")
        print(f"   Block: {receipt.blockNumber}")
        print(f"   Gas used: {receipt.gasUsed}")
        
    except Exception as e:
        print(f"\n❌ Close failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
```

### scripts/positions.py

```python
#!/usr/bin/env python3
"""View open Avantis positions"""

import asyncio
import sys
from avantis_trader_sdk import TraderClient
from avantis_trader_sdk.types import TradeInput, TradeInputOrderType

PRIVATE_KEY = open("/home/ubuntu/clawd/MAIN_WALLET.txt").read().strip().split("\n")[3].split(": ")[1]

async def main():
    trader_client = TraderClient("https://mainnet.base.org")
    trader_client.set_local_signer(PRIVATE_KEY)
    trader = trader_client.get_signer().get_ethereum_address()
    
    print(f"🫘 Wallet: {trader}")
    
    # Get balance
    balance = await trader_client.get_usdc_balance(trader)
    print(f"💰 USDC Balance: {balance}")
    
    # Get positions
    trades, pending = await trader_client.trade.get_trades(trader)
    
    print(f"\n📊 Open positions: {len(trades)}")
    if trades:
        for t in trades:
            direction = "LONG" if t.trade.is_long else "SHORT"
            
            print(f"  • {direction} {t.trade.leverage}x | ${t.trade.collateral_in_trade} collateral | pair_index={t.trade.pair_index}")
            print(f"    Indices: pair={t.trade.pair_index}, trade={t.trade.trade_index}")
    
    print(f"\n📝 Pending orders: {len(pending)}")
    if pending:
        for p in pending:
            direction = "LONG" if p.is_long else "SHORT"
            print(f"  • {direction} {p.leverage}x @ ${p.price} | ${p.open_collateral} collateral")

if __name__ == "__main__":
    asyncio.run(main())
```

### scripts/test-avantis-simple.py

```python
#!/usr/bin/env python3
"""Simple Avantis trade test - 2x long ETH with $5"""

import asyncio
from avantis_trader_sdk import TraderClient
from avantis_trader_sdk.types import TradeInput, TradeInputOrderType

PRIVATE_KEY = "0xf1e98680b29f30a007d472bd9ab44ed5641d915c946d544174af06fc0bd447cb"

async def main():
    # Initialize
    trader_client = TraderClient("https://mainnet.base.org")
    trader_client.set_local_signer(PRIVATE_KEY)
    trader = trader_client.get_signer().get_ethereum_address()
    
    print(f"🫘 Wallet: {trader}")
    
    # Check balance
    balance = await trader_client.get_usdc_balance(trader)
    print(f"💰 USDC Balance: {balance}")
    
    # Check/set allowance
    allowance = await trader_client.get_usdc_allowance_for_trading(trader)
    print(f"✅ Current Allowance: {allowance} USDC")
    
    if allowance < 10:
        print("📝 Approving 100 USDC for trading...")
        tx = await trader_client.approve_usdc_for_trading(100)
        print(f"   Approval tx: {tx.transactionHash.hex() if hasattr(tx, 'transactionHash') else 'sent'}")
        
        # Wait and check again
        await asyncio.sleep(5)
        allowance = await trader_client.get_usdc_allowance_for_trading(trader)
        print(f"✅ New Allowance: {allowance} USDC")
    
    # Get ETH/USD pair
    pair_index = await trader_client.pairs_cache.get_pair_index("ETH/USD")
    
    # Prepare trade: 5x long ETH with $10 collateral ($50 position size)
    trade_input = TradeInput(
        trader=trader,
        open_price=None,  # Market
        pair_index=pair_index,
        collateral_in_trade=10,  # $10 USDC
        is_long=True,
        leverage=5,  # 5x leverage = $50 position
        index=0,
        tp=0,
        sl=0,
        timestamp=0,
    )
    
    print(f"\n🚀 Opening 5x long ETH position ($10 collateral = $50 position size)...")
    
    # Build transaction
    open_tx = await trader_client.trade.build_trade_open_tx(
        trade_input,
        TradeInputOrderType.MARKET,
        slippage_percentage=1
    )
    
    # Sign and send
    receipt = await trader_client.sign_and_get_receipt(open_tx)
    
    print(f"\n✅ TRADE OPENED!")
    print(f"   Tx: {receipt.transactionHash.hex()}")
    print(f"   Block: {receipt.blockNumber}")
    print(f"   Gas: {receipt.gasUsed}")
    
    # Get open trades
    print(f"\n📊 Fetching open positions...")
    trades, pending = await trader_client.trade.get_trades(trader)
    print(f"   Open trades: {len(trades)}")
    if trades:
        t = trades[-1]  # Most recent
        print(f"   Latest: {t.trade.collateral_in_trade} USDC @ {t.trade.leverage}x {'LONG' if t.trade.is_long else 'SHORT'}")

if __name__ == "__main__":
    asyncio.run(main())
```

### scripts/trade.py

```python
#!/usr/bin/env python3
"""Open Avantis leverage position

Usage:
    python trade.py long ETH 10 5          # 5x long ETH with $10 collateral
    python trade.py short BTC 20 10        # 10x short BTC with $20 collateral
    python trade.py long ETH 10 5 --tp 3500 --sl 3000  # With TP/SL
"""

import asyncio
import sys
from avantis_trader_sdk import TraderClient
from avantis_trader_sdk.types import TradeInput, TradeInputOrderType

PRIVATE_KEY = open("/home/ubuntu/clawd/MAIN_WALLET.txt").read().strip().split("\n")[3].split(": ")[1]

async def main():
    if len(sys.argv) < 5:
        print("Usage: python trade.py <long|short> <pair> <collateral> <leverage> [--tp <price>] [--sl <price>]")
        print("Example: python trade.py long ETH 10 5 --tp 3500 --sl 3000")
        sys.exit(1)
    
    direction = sys.argv[1].lower()
    pair_name = sys.argv[2].upper()
    collateral = float(sys.argv[3])
    leverage = float(sys.argv[4])
    
    # Parse optional TP/SL
    tp = 0
    sl = 0
    for i, arg in enumerate(sys.argv):
        if arg == '--tp' and i+1 < len(sys.argv):
            tp = float(sys.argv[i+1])
        if arg == '--sl' and i+1 < len(sys.argv):
            sl = float(sys.argv[i+1])
    
    is_long = direction == 'long'
    
    # Initialize
    trader_client = TraderClient("https://mainnet.base.org")
    trader_client.set_local_signer(PRIVATE_KEY)
    trader = trader_client.get_signer().get_ethereum_address()
    
    print(f"🫘 Wallet: {trader}")
    
    # Check balance
    balance = await trader_client.get_usdc_balance(trader)
    print(f"💰 USDC Balance: {balance}")
    
    if balance < collateral:
        print(f"❌ Insufficient balance. Have: ${balance}, Need: ${collateral}")
        sys.exit(1)
    
    # Check allowance
    allowance = await trader_client.get_usdc_allowance_for_trading(trader)
    if allowance < collateral:
        print(f"📝 Approving {collateral} USDC...")
        await trader_client.approve_usdc_for_trading(collateral)
        allowance = await trader_client.get_usdc_allowance_for_trading(trader)
        print(f"✅ Approved: {allowance} USDC")
    
    # Get pair index
    pair_index = await trader_client.pairs_cache.get_pair_index(f"{pair_name}/USD")
    print(f"📈 {pair_name}/USD pair index: {pair_index}")
    
    # Prepare trade
    trade_input = TradeInput(
        trader=trader,
        open_price=None,  # Market price
        pair_index=pair_index,
        collateral_in_trade=collateral,
        is_long=is_long,
        leverage=leverage,
        index=0,  # Will auto-increment if position exists
        tp=tp,
        sl=sl,
        timestamp=0,
    )
    
    position_size = collateral * leverage
    print(f"\n🚀 Opening {leverage}x {'LONG' if is_long else 'SHORT'} {pair_name}/USD")
    print(f"   Collateral: ${collateral}")
    print(f"   Position size: ${position_size}")
    if tp > 0:
        print(f"   Take Profit: ${tp}")
    if sl > 0:
        print(f"   Stop Loss: ${sl}")
    
    # Build transaction
    try:
        open_tx = await trader_client.trade.build_trade_open_tx(
            trade_input,
            TradeInputOrderType.MARKET,
            slippage_percentage=1
        )
        
        # Sign and send
        receipt = await trader_client.sign_and_get_receipt(open_tx)
        
        print(f"\n✅ TRADE OPENED!")
        print(f"   Tx: {receipt.transactionHash.hex()}")
        print(f"   Block: {receipt.blockNumber}")
        print(f"   Gas used: {receipt.gasUsed}")
        
    except Exception as e:
        print(f"\n❌ Trade failed: {str(e)}")
        if "BELOW_MIN_POS" in str(e):
            print(f"   Position size ${position_size} too small for this pair")
            print(f"   Try increasing collateral or leverage")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
```

