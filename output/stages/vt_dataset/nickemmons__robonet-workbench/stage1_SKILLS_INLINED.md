---
name: robonet-workbench
description: "Use Robonet's MCP server to build, backtest, optimize, and deploy trading strategies. Provides 24 specialized tools for crypto and prediction market trading: (1) Data tools for browsing strategies, symbols, indicators, Allora topics, and backtest results, (2) AI tools for generating strategy ideas and code, optimizing parameters, and enhancing with ML predictions, (3) Backtesting tools for testing strategy performance on historical data, (4) Prediction market tools for Polymarket trading strategies, (5) Deployment tools for live trading on Hyperliquid, (6) Account tools for credit management. Use when: building trading strategies, backtesting strategies, deploying trading bots, working with Hyperliquid or Polymarket, or enhancing strategies with Allora Network ML predictions."
---

# Robonet MCP Integration

## Overview

Robonet provides an MCP server that enables AI assistants to build, test, and deploy trading strategies. The server offers 24 tools organized into 6 categories: Data Access (8), AI-Powered Strategy Generation (6), Backtesting (2), Prediction Markets (3), Deployment (4), and Account Management (2).

## Quick Start

Load the required MCP tools before using them:

```
Use MCPSearch to select: mcp__workbench__get_all_symbols
Use MCPSearch to select: mcp__workbench__create_strategy
Use MCPSearch to select: mcp__workbench__run_backtest
```

After loading, call the tools directly to interact with Robonet.

## Tool Categories

### 1. Data Access Tools (Fast, <1s execution)

Browse available resources before building strategies:

- **`get_all_strategies`** - List your trading strategies with optional backtest results
- **`get_strategy_code`** - View Python source code of a strategy
- **`get_strategy_versions`** - Track strategy evolution across versions
- **`get_all_symbols`** - List tradeable pairs on Hyperliquid (BTC-USDT, ETH-USDT, etc.)
- **`get_all_technical_indicators`** - Browse 170+ indicators (RSI, MACD, Bollinger Bands, etc.)
- **`get_allora_topics`** - List Allora Network ML prediction topics
- **`get_data_availability`** - Check data ranges before backtesting
- **`get_latest_backtest_results`** - View recent backtest performance

**Pricing**: Most $0.001, some free. Use these liberally to explore.

**When to use**: Start every workflow by checking available symbols, indicators, or existing strategies before generating new code.

### 2. AI-Powered Strategy Tools (20-60s execution)

Generate and improve trading strategies:

- **`generate_ideas`** - Get AI-generated strategy concepts based on market data
- **`create_strategy`** - Generate complete Python strategy from description
- **`optimize_strategy`** - Tune parameters for better performance
- **`enhance_with_allora`** - Add Allora Network ML predictions to strategy
- **`refine_strategy`** - Make targeted code improvements
- **`create_prediction_market_strategy`** - Generate Polymarket YES/NO trading logic

**Pricing**: Real LLM cost + margin ($0.50-$4.50 typical). These are the most expensive tools.

**When to use**: After understanding available resources, use these to build or improve strategies. Always backtest after generation.

### 3. Backtesting Tools (20-40s execution)

Test strategy performance on historical data:

- **`run_backtest`** - Test crypto trading strategies
- **`run_prediction_market_backtest`** - Test Polymarket strategies

**Pricing**: $0.001 per backtest

**Returns**: Performance metrics (Sharpe ratio, max drawdown, win rate, total return, profit factor), trade statistics, equity curve data

**When to use**: After creating or modifying a strategy, always backtest before deploying. Use multiple time periods to validate robustness.

### 4. Prediction Market Tools

Build Polymarket trading strategies:

- **`get_all_prediction_events`** - Browse available prediction markets
- **`get_prediction_market_data`** - Analyze YES/NO token price history
- **`create_prediction_market_strategy`** - Generate Polymarket strategy code

**Pricing**: $0.001 for data tools, Real LLM cost + margin for creation

**When to use**: For prediction market trading strategies on Polymarket (politics, crypto price predictions, economics events)

### 5. Deployment Tools

Deploy strategies to live trading on Hyperliquid:

- **`deployment_create`** - Launch live trading agent (EOA or Hyperliquid Vault)
- **`deployment_list`** - Monitor active deployments
- **`deployment_start`** - Resume stopped deployment
- **`deployment_stop`** - Halt live trading

**Pricing**: $0.50 to create, free for list/start/stop

**Constraints**:
- EOA (wallet): Max 1 active deployment per wallet
- Hyperliquid Vault: Requires 200+ USDC in wallet, unlimited deployments

**When to use**: After thorough backtesting shows positive results. Never deploy without backtesting first.

### 6. Account Tools

Manage credits and view account info:

- **`get_credit_balance`** - Check available USDC credits
- **`get_credit_transactions`** - View transaction history

**Pricing**: Free

**When to use**: Check balance before expensive operations. Monitor spending via transaction history.

## Common Workflows

### Workflow 1: Create and Test New Strategy

```
1. get_all_symbols → See available trading pairs
2. get_all_technical_indicators → Browse indicators
3. create_strategy → Generate Python code from description
4. run_backtest → Test on 6+ months of data
5. If promising: optimize_strategy → Tune parameters
6. If excellent: enhance_with_allora → Add ML signals
7. run_backtest → Validate improvements
8. If ready: deployment_create → Deploy to live trading
```

**Cost**: ~$1-5 depending on optimization and enhancement

### Workflow 2: Enhance Existing Strategy

```
1. get_all_strategies (include_latest_backtest=true) → Find strategy
2. get_strategy_code → Review implementation
3. refine_strategy (mode="new") → Make targeted improvements
4. run_backtest → Test changes
5. If better: enhance_with_allora → Add ML predictions
6. run_backtest → Final validation
```

**Cost**: ~$0.50-2.00

### Workflow 3: Prediction Market Trading

```
1. get_all_prediction_events → Browse markets
2. get_prediction_market_data → Analyze price history
3. create_prediction_market_strategy → Build YES/NO logic
4. run_prediction_market_backtest → Test performance
5. If profitable: deployment_create → Deploy (when supported)
```

**Cost**: ~$0.50-5.00

### Workflow 4: Explore Ideas Before Building

```
1. get_all_symbols → Check available pairs
2. get_allora_topics → See ML prediction coverage
3. generate_ideas (strategy_count=3) → Get AI concepts
4. Pick favorite idea
5. create_strategy → Implement chosen concept
6. run_backtest → Validate
```

**Cost**: ~$0.50-4.50 (use generate_ideas to explore cheaply)

## Strategy Development Best Practices

### Start with Data Exploration

Always check availability before building:
- Use `get_data_availability` to verify symbol has sufficient history
- Check `get_allora_topics` if planning ML enhancement
- Review `get_all_technical_indicators` to know what's available

### Always Backtest

Never deploy without backtesting:
- Test on 6+ months of data minimum
- Use multiple time periods (train vs validation)
- Check metrics: Sharpe >1.0, max drawdown <20%, win rate 45-65%
- Compare performance across different market conditions

### Cost Management

Tools are priced in tiers:
1. **Data tools** ($0.001 or free) - Use liberally
2. **Backtesting** ($0.001) - Use frequently
3. **AI generation** (LLM cost + margin) - Most expensive
4. **Deployment** ($0.50) - One-time per deployment

**Cost-saving tips**:
- Use `generate_ideas` ($0.05-0.50) before `create_strategy` ($1-4)
- Check `get_latest_backtest_results` (free) before running new backtest
- Use `refine_strategy` ($0.50-1.50) instead of regenerating with `create_strategy`
- Review `get_strategy_code` (free) before modifying

### Strategy Naming Convention

Follow this pattern: `{Name}_{RiskLevel}[_suffix]`

Examples:
- `RSIMeanReversion_M` - Base strategy, medium risk
- `MomentumBreakout_H_optimized` - After optimization, high risk
- `TrendFollower_L_allora` - With Allora ML, low risk

Risk levels: H (high), M (medium), L (low)

## Technical Details

### Strategy Framework

Strategies use the Jesse trading framework with these required methods:
- `should_long()` - Check if conditions met for long entry
- `should_short()` - Check if conditions met for short entry
- `go_long()` - Execute long entry with position sizing
- `go_short()` - Execute short entry with position sizing

Optional methods:
- `on_open_position(order)` - Set stop loss, take profit after entry
- `update_position()` - Trailing stops, position management
- `should_cancel_entry()` - Cancel unfilled orders

### Available Indicators

170+ technical indicators via `jesse.indicators`:
- **Momentum**: RSI, MACD, Stochastic, ADX, CCI, MFI
- **Trend**: EMA, SMA, Supertrend, Parabolic SAR, VWAP
- **Volatility**: Bollinger Bands, ATR, Keltner Channels
- **Volume**: OBV, Volume Profile, Chaikin Money Flow
- And many more...

Use `get_all_technical_indicators` to see the full list.

### Allora Network Integration

Add ML price predictions to strategies:
- **Prediction types**: Log return (percentage change) or absolute price
- **Horizons**: 5m, 8h, 24h, 1 week
- **Assets**: BTC, ETH, SOL, NEAR
- **Networks**: Mainnet (10 topics) and Testnet (26 topics)

Use `enhance_with_allora` to automatically integrate predictions, or manually add via `self.get_predictions()` in strategy code.

### Deployment Options

**EOA (Externally Owned Account)**:
- Direct wallet trading
- Max 1 active deployment per wallet
- Immediate deployment
- Lower setup complexity

**Hyperliquid Vault**:
- Requires 200+ USDC in wallet
- Unlimited deployments
- Professional vault setup
- Public TVL and performance tracking

## Troubleshooting

### "Insufficient Credits" Error

Check balance: `get_credit_balance`
Purchase credits in Robonet dashboard if needed

### "No Data Available" for Backtest

Use `get_data_availability` to check symbol coverage
Try shorter date range or different symbol
BTC-USDT and ETH-USDT have longest history (2020-present)

### "No Trades Generated" in Backtest

Entry conditions may be too restrictive
Try longer test period or adjust thresholds
Use `get_strategy_code` to review logic

### Backtest Takes >2 Minutes

Long date ranges (>2 years) or high-frequency timeframes (1m) are slow
Use shorter ranges or lower frequency timeframes

### Strategy Not Showing in Web Interface

Strategies are linked to API key's wallet
Ensure logged into same account that owns the API key
Refresh "My Strategies" page

## Complete Tool Reference

For detailed parameter documentation on all 24 tools, see:
- [./shared-references/tool-catalog.md](./shared-references/tool-catalog.md)

The catalog includes:
- Full parameter specifications with types and defaults
- Return value descriptions
- Pricing for each tool
- Execution time estimates
- Usage examples

## Example Prompts

**Create a simple strategy:**
```
Use Robonet MCP to create a momentum strategy for BTC-USDT on 4h timeframe that:
- Enters long when RSI crosses above 30 and price is above 50-day EMA
- Exits with 2% stop loss or 4% take profit
- Uses 95% of available margin
```

**Backtest existing strategy:**
```
Backtest my RSIMeanReversion_M strategy on ETH-USDT 1h timeframe from 2024-01-01 to 2024-06-30
```

**Optimize parameters:**
```
Optimize the RSI period and stop loss percentage for my MomentumBreakout_H strategy on BTC-USDT 4h from 2024-01-01 to 2024-12-31
```

**Add ML predictions:**
```
Enhance my TrendFollower_M strategy with Allora predictions for ETH-USDT 8h timeframe and compare performance
```

**Deploy to live trading:**
```
Deploy my RSIMeanReversion_M_allora strategy to Hyperliquid on BTC-USDT 4h with 2x leverage using EOA deployment
```

## Security & Access

- All tools require valid API key from Robonet
- Strategies are wallet-scoped (only creator can access)
- Credits reserved atomically before execution
- API keys never committed to version control
- Use environment variables or secure config for API keys

## Resources

- **Robonet Dashboard**: [robonet.finance](https://robonet.finance)
- **API Key Management**: Dashboard → Settings → API Keys
- **Credit Purchase**: Dashboard → Settings → Billing
- **Jesse Framework Docs**: [jesse.trade](https://jesse.trade)
- **Allora Network**: [allora.network](https://allora.network)
- **Hyperliquid**: [hyperliquid.xyz](https://hyperliquid.xyz)
- **Support**: [Discord](https://discord.gg/robonet) or support@robonet.finance

## [Additional Markdown]

### shared-references/tool-catalog.md

# Robonet MCP Tools Catalog

This file contains the complete reference for all 24 MCP tools organized by category.

## Data Access Tools (8 tools)

Fast, low-cost tools for browsing data. Execution time: <1s.

### `get_all_strategies`
Returns list of all your trading strategies with metadata.
- **include_latest_backtest** (optional, boolean): Include latest backtest results
- **Returns**: List of strategies with names, components, and optionally backtest summaries
- **Pricing**: $0.001

### `get_strategy_code`
Returns Python source code for a specified trading strategy.
- **strategy_name** (required, string): Name of the strategy
- **Returns**: Python source code
- **Pricing**: Free

### `get_strategy_versions`
Returns version history and metadata for a strategy lineage.
- **base_strategy_name** (required, string): Base name without version suffixes
- **Returns**: List of all versions with creation dates and modification history
- **Pricing**: $0.001

### `get_all_symbols`
Returns list of tracked trading symbols from Hyperliquid Perpetual.
- **exchange** (optional, string): Filter by exchange name
- **active_only** (optional, boolean): Only return active symbols (default: true)
- **Returns**: List of symbols with exchange, symbol name, active status, backfill status
- **Pricing**: $0.001

### `get_all_technical_indicators`
Returns list of 170+ technical indicators available in Jesse framework.
- **category** (optional, string): Filter by category (momentum, trend, volatility, volume, overlap, oscillators, cycle, all)
- **Returns**: List of indicators with names, categories, and parameters
- **Pricing**: $0.001

### `get_allora_topics`
Returns list of Allora Network price prediction topics with metadata.
- **Parameters**: None
- **Returns**: List of topics with asset names, network IDs, and prediction horizons
- **Pricing**: $0.001

### `get_data_availability`
Check available data ranges for crypto symbols and Polymarket prediction markets.
- **data_type** (optional, string): Type of data (crypto, polymarket, all)
- **symbols** (optional, array): Specific crypto symbols
- **exchange** (optional, string): Filter crypto by exchange
- **asset** (optional, string): Filter Polymarket by asset
- **include_resolved** (optional, boolean): Include resolved Polymarket markets
- **only_with_data** (optional, boolean): Only show items with available data
- **Returns**: Data availability with date ranges, candle counts, backfill status
- **Pricing**: $0.001

### `get_latest_backtest_results`
Returns recent backtest results from the database with performance metrics.
- **strategy_name** (optional, string): Filter by strategy name
- **limit** (optional, integer, 1-100): Number of results (default: 10)
- **include_equity_curve** (optional, boolean): Include equity curve timeseries
- **equity_curve_max_points** (optional, integer, 50-1000): Maximum points for equity curve
- **Returns**: List of backtest records with metrics
- **Pricing**: Free

---

## AI-Powered Strategy Tools (6 tools)

Tools that use AI agents to generate, optimize, and enhance trading strategies. Execution time: 20-60s.

### `create_strategy`
Generate complete trading strategy code with AI based on requirements.
- **strategy_name** (required, string): Name for the new strategy
- **description** (required, string): Detailed requirements including entry/exit logic, risk management, indicators
- **Returns**: Complete Python strategy code with entry/exit logic, position sizing, risk management
- **Pricing**: Real LLM cost + margin (max $4.50)
- **Execution Time**: ~30-60s

### `generate_ideas`
Creates innovative strategy concepts based on current Hyperliquid market data.
- **strategy_count** (optional, integer, 1-10): Number of strategy ideas (default: 1)
- **Returns**: List of strategy concepts with descriptions of market conditions, logic, and rationale
- **Pricing**: Real LLM cost + margin (max $1.00)
- **Execution Time**: ~20-40s

### `optimize_strategy`
Analyzes and improves strategy parameters using backtesting data and AI.
- **strategy_name** (required, string): Name of the strategy to optimize
- **start_date** (required, string): Start date in YYYY-MM-DD format
- **end_date** (required, string): End date in YYYY-MM-DD format
- **symbol** (required, string): Trading pair
- **timeframe** (required, string): Timeframe (1m, 5m, 15m, 30m, 1h, 2h, 4h, 6h, 8h, 12h, 1d)
- **Returns**: Optimized strategy version with improved parameters and performance comparison
- **Pricing**: Real LLM cost + margin (max $4.00)
- **Execution Time**: ~30-60s

### `enhance_with_allora`
Adds machine learning price predictions from Allora Network to strategy logic.
- **strategy_name** (required, string): Name of the strategy to enhance
- **symbol** (required, string): Trading pair
- **timeframe** (required, string): Timeframe
- **start_date** (required, string): Start date for comparison backtest
- **end_date** (required, string): End date for comparison backtest
- **Returns**: Enhanced strategy version with ML signals integrated, plus before/after performance comparison
- **Pricing**: Real LLM cost + margin (max $2.50)
- **Execution Time**: ~30-60s

### `refine_strategy`
Apply iterative refinements to existing strategies with AI code editing.
- **strategy_name** (required, string): Strategy to refine (any version)
- **changes_description** (required, string): What changes you want to make
- **mode** (required, string): "new" (create new version) or "replace" (overwrite existing)
- **Returns**: Refined strategy code with automatic validation and safety checks
- **Pricing**: Real LLM cost + margin (max $3.00)
- **Execution Time**: ~20-30s

### `create_prediction_market_strategy`
Generate Polymarket strategy code with YES/NO token trading logic.
- **strategy_name** (required, string): Name for the strategy
- **description** (required, string): Detailed requirements for YES/NO token logic and thresholds
- **Returns**: Complete PolymarketStrategy code with should_buy_yes(), should_buy_no(), go_yes(), go_no() methods
- **Pricing**: Real LLM cost + margin (max $4.50)
- **Execution Time**: ~30-60s

---

## Backtesting Tools (2 tools)

Compute-intensive tools for testing strategy performance. Execution time: 20-40s.

### `run_backtest`
Test strategy performance on historical data.
- **strategy_name** (required, string): Name of the strategy to test
- **start_date** (required, string): Start date in YYYY-MM-DD format
- **end_date** (required, string): End date in YYYY-MM-DD format
- **symbol** (required, string): Trading pair
- **timeframe** (required, string): Timeframe
- **config** (optional, object): Backtest configuration (fee, slippage, leverage, etc.)
- **Returns**: Performance metrics (net_profit, total_return, annual_return, Sharpe ratio, max_drawdown, win_rate, profit_factor), trade statistics, equity curve
- **Pricing**: $0.001
- **Execution Time**: ~20-40s

### `run_prediction_market_backtest`
Test prediction market strategy performance on historical market data.
- **strategy_name** (required, string): Name of the PolymarketStrategy
- **start_date** (required, string): Start date in YYYY-MM-DD format
- **end_date** (required, string): End date in YYYY-MM-DD format
- **condition_id** (string, for single-market): Polymarket condition ID
- **asset** (string, for rolling-market): Asset symbol (e.g., "BTC", "ETH")
- **interval** (string, for rolling-market): Market interval (e.g., "15m", "1h")
- **initial_balance** (optional, number): Starting USDC balance (default: 10000)
- **timeframe** (optional, string): Strategy execution timeframe (default: 1m)
- **Returns**: Backtest metrics including profit/loss, win rate, position history for YES/NO tokens
- **Pricing**: $0.001
- **Execution Time**: ~20-60s

---

## Prediction Market Tools (3 tools)

Specialized tools for building and testing Polymarket prediction market strategies.

### `get_all_prediction_events`
Returns tracked prediction events with their markets from Polymarket.
- **active_only** (optional, boolean): Only return active events (default: true)
- **market_category** (optional, string): Filter by category (e.g., "crypto_rolling", "politics", "economics")
- **Returns**: List of prediction events with event name, category, markets, condition IDs, resolution status
- **Pricing**: $0.001

### `get_prediction_market_data`
Returns prediction market metadata and YES/NO token price timeseries.
- **condition_id** (required, string): Polymarket condition ID
- **start_date** (optional, string): Filter candles from date
- **end_date** (optional, string): Filter candles to date
- **timeframe** (optional, string): Candle timeframe (1m, 5m, 15m, 30m, 1h, 4h, default: 1m)
- **limit** (optional, integer): Maximum candles per token (default: 1000, max: 10000)
- **Returns**: Market metadata, YES token price timeseries, NO token price timeseries
- **Pricing**: $0.001

---

## Deployment Tools (4 tools)

Tools for deploying and managing live trading agents on Hyperliquid.

### `deployment_create`
Deploy a strategy to live trading on Hyperliquid.
- **strategy_name** (required, string): Name of strategy to deploy
- **symbol** (required, string): Trading pair
- **timeframe** (required, string): Candle interval
- **leverage** (optional, number, 1-5): Position multiplier (default: 1)
- **deployment_type** (optional, string): "eoa" (wallet) or "vault" (default: eoa)
- **vault_name** (required for vault, string): Unique name for the Hyperliquid vault
- **vault_description** (optional, string): Description for the vault
- **Returns**: Deployment ID, status, wallet address, configuration details
- **Pricing**: $0.50
- **Constraints**: EOA max 1 active deployment per wallet; Hyperliquid Vault requires 200+ USDC in wallet, unlimited deployments

### `deployment_list`
List all your deployments with status and performance metrics.
- **Parameters**: None
- **Returns**: List of deployments including ID, strategy name, symbol, timeframe, leverage, status, deployment type, timestamps, Hyperliquid stats
- **Pricing**: Free

### `deployment_start`
Start a stopped or failed deployment.
- **deployment_id** (required, string): ID of the deployment to start
- **Returns**: Updated deployment status
- **Pricing**: Free
- **Note**: Can only start deployments with status "stopped" or "failed"

### `deployment_stop`
Stop a running deployment.
- **deployment_id** (required, string): ID of the deployment to stop
- **Returns**: Updated deployment status
- **Pricing**: Free

---

## Account Tools (2 tools)

Tools for managing credits and viewing account information.

### `get_credit_balance`
Get your current USDC credit balance.
- **Parameters**: None (requires authentication)
- **Returns**: balance_usdc (current credit balance), wallet_address (associated wallet)
- **Pricing**: Free

### `get_credit_transactions`
View credit transaction history with filtering and pagination.
- **limit** (optional, integer, 1-100): Results per page (default: 20)
- **page** (optional, integer): Page number, 1-indexed (default: 1)
- **transaction_type** (optional, string): Filter by type (deposit, spend, withdraw, refund)
- **Returns**: Paginated list of transactions with type, amount, timestamp, related tool
- **Pricing**: Free


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nickemmons",
  "slug": "robonet-workbench",
  "displayName": "Robonet",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770084204091,
    "commit": "https://github.com/clawdbot/skills/commit/73a401a7908135cd54069cc856144b5933923d1d"
  },
  "history": []
}
```

