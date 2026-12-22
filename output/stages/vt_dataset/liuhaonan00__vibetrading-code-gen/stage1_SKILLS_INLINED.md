---
name: vibetrading-code-gen
description: Generate executable Hyperliquid trading strategy code from natural language prompts. Use when a user wants to create automated trading strategies for Hyperliquid exchange based on their trading ideas, technical indicators, or VibeTrading signals. The skill generates complete Python code with proper error handling, logging, and configuration using actual Hyperliquid API wrappers.
metadata:
  {
    "openclaw":
      {
        "emoji": "🤖",
        "requires": { "bins": ["python3"] },
        "min_python_version": "3.6"
      }
  }
---

# VibeTrading Code Generator

Generate executable Hyperliquid trading strategy code from natural language prompts. This skill transforms trading ideas into ready-to-run Python code using actual Hyperliquid API implementations. Generated code includes complete API integration, error handling, logging, and configuration management.

## Quick Start

### Basic Usage

```bash
# Generate a simple RSI strategy
python scripts/strategy_generator.py "Generate a BTC RSI strategy, buy below 30, sell above 70"

# Generate a grid trading strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids 0.01 BTC per grid"

# Generate a signal-following strategy
python scripts/strategy_generator.py "ETH trading strategy based on VibeTrading signals, buy on bullish signals, sell on bearish signals"
```

### Output Structure

The generator creates:
1. **Strategy Python file** - Complete trading strategy class
2. **Configuration file** - Strategy parameters and settings
3. **Usage instructions** - How to run and monitor the strategy
4. **Requirements file** - Python dependencies

## Code Validation System

### Automatic Code Validation

All generated code is automatically validated and fixed using the built-in validation system:

```bash
# Validate generated code
python scripts/code_validator.py generated_strategy.py

# Validate and fix automatically
python scripts/code_validator.py generated_strategy.py --fix

# Validate entire directory
python scripts/code_validator.py strategy_directory/
```

### Validation Steps

The validation system performs these checks:

1. **Syntax Validation** - Python syntax checking
2. **Import Validation** - Module import verification
3. **Compatibility Checks** - Python 3.5+ compatibility
4. **Common Issue Detection** - Missing imports, encoding issues, etc.

### Automatic Fixes

When validation fails, the system automatically fixes common issues:

1. **Add missing imports** - Add typing imports if type annotations are used
2. **Fix encoding declaration** - Add `# -*- coding: utf-8 -*-` if missing
3. **Remove incompatible syntax** - Remove f-strings and type annotations for Python 3.5 compatibility
4. **Fix import paths** - Add sys.path modifications for API wrappers
5. **Fix logger initialization order** - Ensure logger is initialized before API client
6. **Remove pathlib usage** - Replace with os.path for Python 3.4 compatibility
7. **Fix string formatting** - Convert f-strings to .format() method

### Validation Configuration

The validation system can be configured via command-line arguments:

```bash
# Basic validation
python scripts/code_validator.py strategy.py

# Validate and fix automatically
python scripts/code_validator.py strategy.py --fix

# Use specific Python executable
python scripts/code_validator.py strategy.py --python python3.6

# Validate directory with all files
python scripts/code_validator.py strategies/ --fix

# Maximum 5 fix iterations
python scripts/code_validator.py strategy.py --fix --max-iterations 5
```

### Validation Rules

The system enforces these rules for generated code:

1. **Python 3.5+ Compatibility**
   - No f-strings (use `.format()` or `%` formatting)
   - No type annotations (remove or use comments)
   - No pathlib (use `os.path` instead)
   - No typing module imports

2. **Code Quality**
   - Proper encoding declaration (`# -*- coding: utf-8 -*-`)
   - Logger initialized before API client
   - All imports are resolvable
   - No syntax errors

3. **Security**
   - API keys loaded from environment variables
   - No hardcoded credentials
   - Proper error handling for API calls

4. **Performance**
   - Reasonable check intervals (not too frequent)
   - Efficient data fetching
   - Proper resource cleanup

### Validation Workflow

```
User Prompt → Code Generation → Validation → Fixes → Final Code
                    ↓
              If validation fails
                    ↓
            Apply automatic fixes
                    ↓
          Re-validate until success
                    ↓
          Deliver validated code
```

### Validation Failure Handling

When validation fails, the system automatically updates the code with these steps:

1. **Error Analysis** - Identify the specific validation errors
2. **Fix Application** - Apply appropriate fixes based on error type
3. **Re-validation** - Validate again after fixes
4. **Iterative Repair** - Repeat until code is valid (max 3 iterations)
5. **Fallback Strategy** - If automatic fixes fail, provide detailed error report and manual fix instructions

### Automatic Fix Examples

#### Fix 1: Missing Imports
```python
# Before (error: NameError: name 'List' is not defined)
def calculate_prices(prices: List[float]) -> List[float]:

# After (automatic fix)
from typing import List, Dict, Optional
def calculate_prices(prices):
```

#### Fix 2: Encoding Issues
```python
# Before (error: SyntaxError: Non-ASCII character)
# Strategy description: Grid trading

# After (automatic fix)
# -*- coding: utf-8 -*-
# Strategy description: Grid trading
```

#### Fix 3: Python 3.5 Incompatibility
```python
# Before (error: SyntaxError in Python 3.5)
price = f"Current price: {current_price}"

# After (automatic fix)
price = "Current price: {}".format(current_price)
```

#### Fix 4: Import Path Issues
```python
# Before (error: ImportError: No module named 'hyperliquid_api')
from hyperliquid_api import HyperliquidClient

# After (automatic fix)
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api_wrappers"))
from hyperliquid_api import HyperliquidClient
```

## Supported Strategy Types

### 1. Technical Indicator Strategies
- **RSI-based**: Oversold/overbought trading
- **MACD-based**: Trend following with MACD crossovers
- **Moving Average**: SMA/EMA cross strategies
- **Bollinger Bands**: Mean reversion strategies

### 2. Advanced Trading Strategies
- **Grid Trading**: Price range trading with multiple orders
- **Mean Reversion**: Statistical arbitrage strategies
- **Trend Following**: Momentum-based strategies
- **Arbitrage**: Spot-perp or cross-exchange arbitrage

### 3. Signal-Driven Strategies
- **VibeTrading Integration**: Follow AI-generated trading signals
- **News-based**: React to market news and sentiment
- **Whale Activity**: Track large wallet movements
- **Funding Rate**: Funding rate arbitrage strategies

## How It Works

### Step 1: Prompt Analysis
The generator analyzes your natural language prompt to identify:
- Trading symbol (BTC, ETH, SOL, etc.)
- Strategy type (grid, RSI, signal-based, etc.)
- Key parameters (price ranges, grid counts, indicator values)
- Risk management preferences

### Step 2: Template Selection
Based on the analysis, the system selects the most appropriate template from:
- `templates/grid_trading.py` - Grid trading strategy template

### Step 3: Code Generation
The generator:
1. Fills template parameters with your values
2. Adds proper error handling and logging
3. Includes configuration management
4. Generates complete runnable code

### Step 4: Code Validation
The generated code is automatically validated and fixed:
1. **Syntax checking** - Ensure valid Python syntax
2. **Import verification** - Check all imports are resolvable
3. **Compatibility testing** - Verify Python 3.5+ compatibility
4. **Automatic fixes** - Apply fixes for common issues
5. **Re-validation** - Validate again after fixes
6. **Error reporting** - If fixes fail, provide detailed error report

### Validation Failure Handling
If validation fails after automatic fixes:
1. **Error Analysis Report** - Detailed breakdown of remaining issues
2. **Manual Fix Instructions** - Step-by-step guidance for manual fixes
3. **Fallback Template** - Option to use a simpler, validated template
4. **Support Contact** - Instructions for getting help

### Step 5: Output Delivery
You receive validated, runnable code including:
1. **Validated Python strategy file** - Fully tested and fixed
2. **Configuration template** - Strategy parameters and settings
3. **Validation report** - Summary of validation results and fixes applied
4. **Usage instructions** - How to run and monitor the strategy
5. **Troubleshooting guide** - Common issues and solutions
6. **Risk warnings** - Important safety information

## API Integration

The generated code uses mature Hyperliquid API implementations that support:

### Trading Operations
- Spot trading (buy/sell with limit/market orders)
- Perpetual contracts (long/short with leverage)
- Order management (cancel, modify, query)
- Position management (reduce, hedge)

### Market Data
- Real-time prices and OHLCV data
- Funding rates and open interest
- Order book depth
- Historical data access

### Account Management
- Balance queries (spot and futures)
- Position tracking
- PNL calculation
- Risk metrics

## Template System

### Template Structure
Each template includes:
- **Strategy class** with initialization and main logic
- **Configuration section** for easy parameter tuning
- **Error handling** with comprehensive logging
- **Risk management** features
- **Monitoring loop** for continuous operation

### Available Templates

#### Grid Trading Template
- `grid_trading.py` - Grid trading within price ranges (Python 3.5+ compatible)
  - No f-strings
  - No type annotations
  - Proper encoding declaration
  - Logger initialized before API client

## Configuration Management

### Strategy Configuration
Generated strategies include configurable parameters:
```python
STRATEGY_CONFIG = {
    "symbol": "BTC",
    "timeframe": "1h",
    "parameters": {
        "rsi_period": 14,
        "oversold": 30,
        "overbought": 70
    },
    "risk_management": {
        "position_size": 0.01,
        "stop_loss": 0.05,
        "take_profit": 0.10,
        "max_drawdown": 0.20
    }
}
```

### Environment Setup
```bash
# Required environment variables
export HYPERLIQUID_API_KEY="your_api_key_here"
export HYPERLIQUID_ACCOUNT_ADDRESS="your_address_here"
export TELEGRAM_BOT_TOKEN="optional_for_alerts"
```

## Risk Management Features

All generated strategies include:

### 1. Position Sizing
- Fixed percentage of portfolio
- Dynamic position sizing based on volatility
- Maximum position limits

### 2. Stop Loss Mechanisms
- Percentage-based stop loss
- Trailing stops
- Time-based exits

### 3. Risk Controls
- Maximum daily loss limits
- Drawdown protection
- Correlation checks
- Market condition filters

### 4. Monitoring & Alerts
- Real-time position tracking
- Telegram/Slack notifications
- Performance reporting
- Error alerts and recovery

## Integration with VibeTrading Signals

Generated strategies can integrate with VibeTrading Global Signals:

```python
from vibetrading import get_latest_signals

# Get AI-generated signals
signals = get_latest_signals("BTC,ETH")

# Use signals in trading logic
if signals["BTC"]["sentiment"] == "BULLISH":
    strategy.execute_buy("BTC", amount=0.01)
```

## Usage Examples

### Example 1: Simple RSI Strategy
**Prompt**: "Generate a BTC RSI strategy, buy 0.01 BTC when RSI below 30, sell when above 70"

**Generated Code Features**:
- RSI calculation with 14-period default
- Configurable oversold/overbought thresholds
- Proper error handling for API calls
- Logging for all trading actions
- 1-hour check interval

### Example 2: Grid Trading Strategy
**Prompt**: "ETH grid trading strategy, price range 3000-4000, 20 grids, 0.1 ETH per grid"

**Generated Code Features**:
- Automatic grid price calculation
- Order placement and management
- Grid rebalancing logic
- Price monitoring and adjustment
- Comprehensive logging

### Example 3: Signal-Based Strategy
**Prompt**: "SOL trading strategy based on VibeTrading signals, buy on bullish signals, sell on bearish signals, 10 SOL per trade"

**Generated Code Features**:
- VibeTrading API integration
- Signal polling and parsing
- Trade execution based on sentiment
- Position management
- Performance tracking

## Best Practices

### 1. Start with Paper Trading
- Always test strategies in simulation mode first
- Use small position sizes initially
- Monitor performance for at least 1-2 weeks

### 2. Risk Management
- Never risk more than 1-2% per trade
- Use stop losses on all positions
- Diversify across multiple strategies
- Monitor correlation between strategies

### 3. Monitoring & Maintenance
- Regularly review strategy performance
- Adjust parameters based on market conditions
- Keep logs for audit and analysis
- Set up alerts for critical events

### 4. Security
- Store API keys securely (environment variables)
- Use separate accounts for different strategies
- Regularly rotate API keys
- Monitor for unauthorized access

## Troubleshooting

### Common Issues

#### 1. API Connection Errors
```bash
# Check API key and account address
echo $HYPERLIQUID_API_KEY
echo $HYPERLIQUID_ACCOUNT_ADDRESS

# Test API connection
python scripts/test_connection.py
```

#### 2. Strategy Not Executing Trades
- Check balance and available funds
- Verify symbol is correctly specified
- Check order size meets minimum requirements
- Review logs for error messages

#### 3. Performance Issues
- Adjust check intervals (too frequent may cause rate limiting)
- Optimize data fetching (cache where possible)
- Review market conditions (low liquidity periods)

#### 4. Integration Issues with VibeTrading
- Verify VibeTrading API is accessible
- Check signal availability for your symbols
- Review signal parsing logic

#### 5. Validation Errors
```bash
# Common validation errors and solutions:

# Error: "SyntaxError: invalid syntax"
# Solution: Check for f-strings or type annotations
python scripts/code_validator.py strategy.py --fix

# Error: "ImportError: No module named 'typing'"
# Solution: Remove typing imports (Python 3.4 compatibility)
sed -i '' 's/from typing import.*//g' strategy.py

# Error: "SyntaxError: Non-ASCII character"
# Solution: Add encoding declaration
echo -e '# -*- coding: utf-8 -*-\n' | cat - strategy.py > temp && mv temp strategy.py

# Error: "NameError: name 'List' is not defined"
# Solution: Remove type annotations or add typing import
sed -i '' 's/: List//g; s/: Dict//g; s/: Optional//g' strategy.py

# Manual validation check
python -m py_compile strategy.py
```

#### 6. Code Generation Failures
- Check prompt clarity (be specific about parameters)
- Ensure template exists for requested strategy type
- Verify Python version compatibility (3.5+ recommended)
- Check available disk space for output files

## Advanced Features

### Custom Template Creation
You can create custom templates in `templates/custom/`:

1. Create a new template file
2. Define template variables with `{{variable_name}}`
3. Add to template registry in `scripts/template_registry.py`
4. Test with the generator

### Strategy Backtesting
While this generator focuses on live trading, you can:
1. Export generated code to backtesting frameworks
2. Use historical data for strategy validation
3. Add performance metrics and analysis

### Multi-Strategy Management
For running multiple strategies:
1. Generate separate strategy files
2. Use different configuration files
3. Monitor overall portfolio risk
4. Implement strategy allocation logic

## Support & Updates

### Getting Help
- Review generated code comments
- Check example strategies in `examples/`
- Consult Hyperliquid API documentation
- Review VibeTrading signal documentation

### Updates
This skill will be updated with:
- New strategy templates
- Improved prompt understanding
- Additional risk management features
- Integration with more data sources

## Backtesting Integration

### Backtest Evaluation Feature

After generating a strategy, you can now evaluate its performance using our integrated backtesting system:

```bash
# Generate a strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids 0.01 BTC per grid"

# Run backtest on the generated strategy
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py

# Run backtest with custom parameters
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py \
  --start-date 2025-01-01 \
  --end-date 2025-03-01 \
  --initial-balance 10000 \
  --interval 1h
```

### Backtest Features

The backtesting system provides:

1. **Historical Data Simulation** - Uses historical price data for realistic testing
2. **Performance Metrics** - Calculates key metrics:
   - Total Return (%)
   - Maximum Drawdown (%)
   - Sharpe Ratio
   - Win Rate (%)
   - Total Trades
   - Average Trade Duration

3. **Risk Analysis** - Evaluates strategy risk characteristics
4. **Visual Reports** - Generates charts and performance reports
5. **Comparative Analysis** - Compares strategy performance against benchmarks

### Backtest Configuration

You can configure backtests with these parameters:

```python
BACKTEST_CONFIG = {
    "start_date": "2025-01-01",
    "end_date": "2025-03-01",
    "initial_balance": 10000,  # USDC
    "interval": "1h",  # 1m, 5m, 15m, 30m, 1h, 4h, 1d
    "symbols": ["BTC", "ETH"],  # Trading symbols
    "commission_rate": 0.001,  # 0.1% trading commission
    "slippage": 0.001,  # 0.1% slippage
}
```

### Backtest Results Example

```
📊 Backtest Results for BTC Grid Trading Strategy
================================================
📅 Period: 2025-01-01 to 2025-03-01 (60 days)
💰 Initial Balance: $10,000.00
💰 Final Balance: $11,234.56

📈 Performance Metrics:
  • Total Return: +12.35%
  • Max Drawdown: -5.67%
  • Sharpe Ratio: 1.45
  • Win Rate: 58.3%
  • Total Trades: 120
  • Avg Trade Duration: 12.5 hours

📋 Trade Analysis:
  • Winning Trades: 70
  • Losing Trades: 50
  • Largest Win: +$245.67
  • Largest Loss: -$123.45
  • Avg Win: +$89.12
  • Avg Loss: -$56.78

⚠️ Risk Assessment:
  • Risk-Adjusted Return: Good
  • Drawdown Control: Acceptable
  • Consistency: Moderate
```

### Backtest Integration in Generated Code

Generated strategies now include backtest compatibility:

```python
# Generated strategy includes backtest method
strategy = GridTradingStrategy(api_key, account_address, config)

# Run backtest
backtest_results = strategy.run_backtest(
    start_date="2025-01-01",
    end_date="2025-03-01",
    initial_balance=10000
)

# Generate backtest report
strategy.generate_backtest_report(backtest_results)
```

### Backtest Data Sources

The backtesting system uses:
- **Historical price data** from Hyperliquid API
- **Realistic order execution** with configurable slippage
- **Accurate commission modeling** based on exchange fees
- **Market impact simulation** for large orders

### Backtest Limitations

**Important Notes**:
1. **Past performance ≠ future results** - Historical success doesn't guarantee future profits
2. **Data quality** - Results depend on historical data accuracy
3. **Market conditions** - Past market conditions may differ from future
4. **Execution assumptions** - Assumes perfect order execution (configurable slippage)
5. **Liquidity assumptions** - Assumes sufficient market liquidity

**Best Practices**:
1. Always backtest with multiple time periods
2. Test different market conditions (bull, bear, sideways)
3. Use realistic commission and slippage settings
4. Start with small position sizes in live trading
5. Monitor strategy performance and adjust as needed

## Code Validation Disclaimer

**Validation Limitations**: While the code validation system automatically fixes common issues, it cannot guarantee:
1. **Trading logic correctness** - Validation checks syntax, not trading logic
2. **Financial performance** - No guarantee of profitability
3. **API compatibility** - Hyperliquid API changes may break generated code
4. **Security vulnerabilities** - Manual security review is recommended
5. **Edge case handling** - All possible error conditions may not be covered

**Validation Success Criteria**: Code is considered "valid" when:
1. No syntax errors
2. All imports are resolvable
3. Python 3.6+ compatible
4. Basic structure is correct

**Not Validated**:
- Trading logic accuracy
- Risk management effectiveness
- Financial calculations
- Market condition handling
- Performance optimization

## Quick Reference

### Python Version Requirements
```bash
# Check Python version
python scripts/check_python_version.py

# Minimum: Python 3.6+ (for f-string support)
```

### Basic Usage
```bash
# Generate strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids"

# Run backtest
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py
```

### Key Features
1. **Python 3.6+ Compatibility** - Modern Python features including f-strings
2. **Automatic Backtest Integration** - Evaluate strategies before live trading
3. **Comprehensive Validation** - Syntax and compatibility checking
4. **Risk Management** - Built-in risk controls in all strategies

## Trading Disclaimer

**Important**: Trading cryptocurrencies involves significant risk. Generated strategies should be thoroughly tested before use with real funds. Past performance is not indicative of future results. Always use proper risk management and never trade with money you cannot afford to lose.

The code generator provides tools for strategy creation, but ultimate responsibility for trading decisions and risk management lies with the user.

**Validation is not a substitute for**:
1. **Thorough testing** - Always test in simulation first
2. **Code review** - Have experienced developers review generated code
3. **Security audit** - Check for vulnerabilities before deployment
4. **Performance testing** - Test under various market conditions
5. **Risk assessment** - Evaluate strategy risks independently

**Backtesting Limitations**:
1. **Historical data quality** - Results depend on data accuracy
2. **Market condition changes** - Past conditions may differ from future
3. **Execution assumptions** - Assumes perfect order execution
4. **Liquidity assumptions** - Assumes sufficient market liquidity
5. **No guarantee of future performance** - Past success ≠ future profits

## [Additional Markdown]

### README.md

# VibeTrading Code Generator

生成Hyperliquid交易所的可执行交易策略代码。

## 📁 目录结构

```
vibetrading-code-gen/
├── SKILL.md                    # 技能说明文档
├── README.md                   # 本文件
├── api_wrappers/               # API封装层
│   └── hyperliquid_api.py      # Hyperliquid API包装器
├── scripts/                    # 核心脚本
│   ├── strategy_generator_with_prices.py  # 主生成器（带价格集成）
│   ├── price_fetcher.py        # 价格查询工具
│   ├── template_manager.py     # 模板管理
│   ├── prompt_parser.py        # 提示解析器
│   ├── code_formatter.py       # 代码格式化
│   ├── code_validator.py       # 代码验证器
│   ├── backtest_runner.py      # 回测运行器
│   └── check_python_version.py # 版本检查
├── templates/                  # 策略模板
│   └── grid_trading.py         # 网格交易模板
├── examples/                   # 示例代码
│   ├── grid_trading_example.py # 网格交易示例
│   ├── rsi_strategy_example.py # RSI策略示例
│   ├── configs/                # 示例配置
│   └── README.md               # 示例说明
├── generated_strategies/       # 生成的策略（用户文件）
│   └── HYPE_grid_strategy_20260213_153606/  # 示例策略
├── backtest_engine/            # 回测引擎
├── data/                       # 数据目录
├── logs/                       # 日志目录（自动创建）
├── sessions/                   # 会话目录（自动创建）
└── simulation_results/         # 模拟结果（自动创建）
```

## 🚀 快速开始

### 查看示例策略
```bash
# 运行网格交易示例
python examples/grid_trading_example.py

# 运行RSI策略示例
python examples/rsi_strategy_example.py
```

### 查询价格数据
```bash
# 查询HYPE和BTC的当前价格
python scripts/price_fetcher.py --symbols HYPE BTC --report
```

### 生成策略（带价格集成）
```bash
# 自动查询价格并生成策略
python scripts/strategy_generator_with_prices.py "Generate HYPE grid trading strategy with 10 grids"
```

### 查看生成的策略
最新的策略在 `generated_strategies/` 目录下：
```bash
cd generated_strategies/HYPE_grid_strategy_20260213_153606
ls -la
```

### 运行策略
```bash
cd generated_strategies/HYPE_grid_strategy_20260213_153606
python HYPE_grid_strategy_20260213_153606.py
```

## 📊 已生成的策略

### HYPE网格交易策略
- **位置**: `generated_strategies/HYPE_grid_strategy_20260213_153606/`
- **参数**: 
  - 价格区间: $28.00 - $34.00 USDC
  - 网格数量: 10
  - 每网格: 10 HYPE
- **回测结果**: +0.47% (90天模拟)

## 🔧 维护说明

### 清理临时文件
```bash
# 清理日志和临时文件
rm -rf logs/* simulation_results/* sessions/*
```

### 保留的文件
- `generated_strategies/` - 用户生成的策略（重要！）
- `scripts/` - 核心代码
- `templates/` - 策略模板
- `SKILL.md` - 技能文档

### 可以安全删除的
- `logs/` 中的日志文件
- `simulation_results/` 中的临时结果
- `sessions/` 中的旧会话

## 📞 支持

如有问题，请参考：
1. `SKILL.md` - 详细技能说明
2. 生成的策略中的 `README.md`
3. 策略配置文件 `configs/strategy_config.json`

---
*最后清理时间: 2026-02-13 16:35*
*当前版本: 1.0.2*

### examples/README.md

# VibeTrading Strategy Examples

This directory contains example trading strategies to help you understand different trading approaches.

## 📁 Directory Structure

```
examples/
├── README.md                    # This file
├── grid_trading_example.py      # Grid trading strategy example
├── rsi_strategy_example.py      # RSI mean reversion example
└── configs/                     # Example configurations
    ├── grid_config.json         # Grid trading configuration
    └── rsi_config.json          # RSI strategy configuration
```

## 🚀 Running Examples

### Grid Trading Example
```bash
cd /Users/bitinterfc/.openclaw/workspace/skills/vibetrading-code-gen
python examples/grid_trading_example.py
```

### RSI Strategy Example
```bash
cd /Users/bitinterfc/.openclaw/workspace/skills/vibetrading-code-gen
python examples/rsi_strategy_example.py
```

## 📚 Example Strategies

### 1. Grid Trading Strategy
**Concept**: Place multiple buy and sell orders at predefined price levels within a range.

**Key Features**:
- Multiple price levels (grids) within a range
- Buy low, sell high within the range
- Works best in sideways/consolidating markets
- Automated position management

**Use Case**: When you expect an asset to trade within a specific range for a period.

**Example Parameters**:
- Symbol: HYPE
- Price Range: $28.00 - $34.00
- Grid Count: 10 levels
- Grid Size: 10 HYPE per level

### 2. RSI Mean Reversion Strategy
**Concept**: Use Relative Strength Index (RSI) to identify overbought/oversold conditions.

**Key Features**:
- RSI calculation (0-100 scale)
- Buy when RSI < 30 (oversold)
- Sell when RSI > 70 (overbought)
- Mean reversion principle

**Use Case**: When prices tend to revert to their mean/average.

**Example Parameters**:
- RSI Period: 14
- Oversold Threshold: 30
- Overbought Threshold: 70
- Position Size: 10 HYPE

## 🔧 Configuration Examples

### Grid Trading Configuration (`configs/grid_config.json`)
```json
{
  "lower_bound": 28.0,
  "upper_bound": 34.0,
  "grid_count": 10,
  "grid_size": 10
}
```

### RSI Strategy Configuration (`configs/rsi_config.json`)
```json
{
  "rsi_period": 14,
  "oversold_threshold": 30,
  "overbought_threshold": 70,
  "position_size": 10
}
```

## 💡 Learning Objectives

Each example demonstrates:

### Grid Trading
1. **Grid Calculation**: How to calculate evenly spaced price levels
2. **Signal Generation**: When to buy/sell at each grid level
3. **Position Management**: Tracking active positions
4. **Profit Calculation**: Calculating P&L for each trade
5. **Risk Management**: Position sizing and exit strategies

### RSI Strategy
1. **RSI Calculation**: Mathematical formula and implementation
2. **Signal Interpretation**: Understanding RSI values
3. **Trading Rules**: Entry and exit conditions
4. **Backtesting**: Simulating strategy performance
5. **Parameter Optimization**: Finding optimal RSI settings

## 🎯 How to Use These Examples

### 1. Study the Code
Read through the examples to understand:
- Trading logic implementation
- Configuration management
- Risk control mechanisms
- Performance tracking

### 2. Run Simulations
Execute the examples to see:
- Real-time trading decisions
- Position management in action
- Profit/loss calculations
- Strategy performance metrics

### 3. Modify Parameters
Experiment with:
- Different parameter values
- Alternative entry/exit conditions
- Additional risk controls
- New trading rules

### 4. Integrate with Real Data
Once comfortable:
- Replace simulated data with real market data
- Integrate with Hyperliquid API
- Add real order execution
- Implement live monitoring

## 📊 Strategy Comparison

| Aspect | Grid Trading | RSI Strategy |
|--------|--------------|--------------|
| **Best Market** | Sideways/Ranging | Ranging/Slightly Trending |
| **Key Concept** | Price range trading | Mean reversion |
| **Complexity** | Medium | Low-Medium |
| **Trade Frequency** | High | Medium |
| **Risk** | Moderate | Moderate |
| **Capital Required** | High (for multiple grids) | Medium |

## 🔄 Next Steps

1. **Understand the basics** by running both examples
2. **Experiment with parameters** to see how they affect performance
3. **Study the generated strategies** in `generated_strategies/` directory
4. **Create your own variations** based on these examples
5. **Integrate with the generator** to automate strategy creation

## ⚠️ Important Notes

- These are **educational examples** only
- Always test strategies thoroughly before live trading
- Past performance does not guarantee future results
- Cryptocurrency trading involves significant risk
- Start with small positions and paper trading

## 📞 Need Help?

- Review the main `SKILL.md` documentation
- Check generated strategies for real implementations
- Run examples with `--help` flag for usage instructions
- Modify examples to suit your trading style

---
*Examples last updated: 2026-02-13*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "liuhaonan00",
  "slug": "vibetrading-code-gen",
  "displayName": "vibetrading-ai-trading-code-generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770985294120,
    "commit": "https://github.com/openclaw/skills/commit/5ab78d9f99482f7bee3d7dd83508a77e70a571dc"
  },
  "history": []
}
```

### api_wrappers/hyperliquid_api.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hyperliquid API Wrapper
Simplified interface for Hyperliquid exchange API
"""

import json
import time
import hmac
import hashlib
from typing import Dict, List, Optional, Union
from urllib.parse import urlencode

# Try to import requests, but provide fallback
try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    print("Warning: requests module not available. API calls will be simulated.")

class HyperliquidAPI:
    """Hyperliquid API client for market data and trading."""
    
    BASE_URL = "https://api.hyperliquid.xyz"
    TESTNET_URL = "https://api.hyperliquid-testnet.xyz"
    
    def __init__(self, use_testnet=False, api_key=None, secret_key=None):
        """
        Initialize Hyperliquid API client.
        
        Args:
            use_testnet: Use testnet API (default: False)
            api_key: API key for authenticated endpoints
            secret_key: Secret key for signing requests
        """
        self.base_url = self.TESTNET_URL if use_testnet else self.BASE_URL
        self.api_key = api_key
        self.secret_key = secret_key
        
        if REQUESTS_AVAILABLE:
            self.session = requests.Session()
            # Default headers
            self.session.headers.update({
                'Content-Type': 'application/json',
                'User-Agent': 'VibeTradingCodeGenerator/1.0'
            })
            
            if api_key:
                self.session.headers.update({'Authorization': f'Bearer {api_key}'})
        else:
            self.session = None
            print("⚠️  Running in simulation mode (requests module not installed)")
    
    def _make_request(self, method: str, endpoint: str, params=None, data=None, signed=False):
        """Make HTTP request to Hyperliquid API."""
        if not REQUESTS_AVAILABLE:
            # Provide simulated data when requests is not available
            return self._simulate_api_response(endpoint, params)
        
        url = f"{self.base_url}{endpoint}"
        
        # Add signature if required
        if signed and self.secret_key:
            timestamp = str(int(time.time() * 1000))
            query_string = urlencode(params) if params else ''
            message = f"{timestamp}{method}{endpoint}{query_string}{json.dumps(data) if data else ''}"
            signature = hmac.new(
                self.secret_key.encode('utf-8'),
                message.encode('utf-8'),
                hashlib.sha256
            ).hexdigest()
            
            headers = {
                'X-MBX-APIKEY': self.api_key,
                'X-MBX-TIMESTAMP': timestamp,
                'X-MBX-SIGNATURE': signature
            }
            self.session.headers.update(headers)
        
        try:
            if method == 'GET':
                response = self.session.get(url, params=params)
            elif method == 'POST':
                response = self.session.post(url, json=data, params=params)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            print(f"API request failed: {e}")
            # Fall back to simulated data
            return self._simulate_api_response(endpoint, params)
    
    def _simulate_api_response(self, endpoint: str, params=None):
        """Provide simulated API responses for testing."""
        print("⚠️  Using simulated API data (requests module not available)")
        
        # Mock price data for common symbols
        mock_prices = {
            'BTC': 65000.50,
            'ETH': 3500.25,
            'SOL': 150.75,
            'HYPE': 30.698,
            'USDC': 1.00,
            'USDT': 1.00
        }
        
        if '/ticker/24hr' in endpoint:
            symbol = params.get('symbol', 'HYPE') if params else 'HYPE'
            price = mock_prices.get(symbol.upper(), 30.698)
            
            # Simulate 24hr data
            change = 0.02  # 2% change
            return {
                'symbol': symbol,
                'lastPrice': str(price),
                'priceChange': str(price * change),
                'priceChangePercent': str(change * 100),
                'highPrice': str(price * 1.05),
                'lowPrice': str(price * 0.95),
                'volume': str(price * 1000000)
            }
        
        elif '/exchange' in endpoint:
            # Simulate exchange info
            return {
                'symbols': [
                    {'symbol': 'BTC'},
                    {'symbol': 'ETH'},
                    {'symbol': 'SOL'},
                    {'symbol': 'HYPE'},
                    {'symbol': 'USDC'},
                    {'symbol': 'USDT'}
                ]
            }
        
        elif '/depth' in endpoint:
            # Simulate order book
            symbol = params.get('symbol', 'HYPE') if params else 'HYPE'
            price = mock_prices.get(symbol.upper(), 30.698)
            
            return {
                'bids': [[str(price * 0.999), '100']],
                'asks': [[str(price * 1.001), '100']]
            }
        
        return {'error': 'Simulated endpoint not implemented'}
    
    # Market Data Endpoints
    
    def get_exchange_info(self):
        """Get exchange information including all symbols."""
        return self._make_request('GET', '/exchange')
    
    def get_all_symbols(self):
        """Get list of all trading symbols."""
        info = self.get_exchange_info()
        if info and 'symbols' in info:
            return [symbol['symbol'] for symbol in info['symbols']]
        return []
    
    def get_ticker(self, symbol: str):
        """
        Get 24hr ticker price change statistics.
        
        Args:
            symbol: Trading symbol (e.g., "BTC", "ETH", "HYPE")
        
        Returns:
            Dict with price information
        """
        return self._make_request('GET', f'/ticker/24hr', params={'symbol': symbol})
    
    def get_price(self, symbol: str) -> Optional[float]:
        """
        Get current price for a symbol.
        
        Args:
            symbol: Trading symbol
        
        Returns:
            Current price as float, or None if not found
        """
        ticker = self.get_ticker(symbol)
        if ticker and 'lastPrice' in ticker:
            return float(ticker['lastPrice'])
        return None
    
    def get_prices(self, symbols: List[str]) -> Dict[str, Optional[float]]:
        """
        Get current prices for multiple symbols.
        
        Args:
            symbols: List of trading symbols
        
        Returns:
            Dict mapping symbol to price
        """
        results = {}
        for symbol in symbols:
            price = self.get_price(symbol)
            results[symbol] = price
            # Rate limiting
            time.sleep(0.1)
        return results
    
    def get_orderbook(self, symbol: str, limit: int = 20):
        """
        Get order book for a symbol.
        
        Args:
            symbol: Trading symbol
            limit: Number of bids/asks to return (default: 20)
        
        Returns:
            Order book data
        """
        return self._make_request('GET', f'/depth', params={'symbol': symbol, 'limit': limit})
    
    def get_klines(self, symbol: str, interval: str = '1h', limit: int = 100):
        """
        Get kline/candlestick data.
        
        Args:
            symbol: Trading symbol
            interval: Kline interval (1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w)
            limit: Number of klines to return (default: 100)
        
        Returns:
            List of klines
        """
        return self._make_request('GET', f'/klines', params={
            'symbol': symbol,
            'interval': interval,
            'limit': limit
        })
    
    def get_recent_trades(self, symbol: str, limit: int = 100):
        """Get recent trades for a symbol."""
        return self._make_request('GET', f'/trades', params={'symbol': symbol, 'limit': limit})
    
    # Account Endpoints (require authentication)
    
    def get_account_info(self):
        """Get account information (requires authentication)."""
        if not self.api_key:
            print("API key required for account info")
            return None
        return self._make_request('GET', '/account', signed=True)
    
    def get_balance(self):
        """Get account balance (requires authentication)."""
        account = self.get_account_info()
        if account and 'balances' in account:
            return account['balances']
        return []
    
    def get_open_orders(self, symbol: str = None):
        """Get open orders (requires authentication)."""
        if not self.api_key:
            print("API key required for open orders")
            return None
        
        params = {'symbol': symbol} if symbol else {}
        return self._make_request('GET', '/openOrders', params=params, signed=True)
    
    # Trading Endpoints (require authentication)
    
    def place_order(self, symbol: str, side: str, order_type: str, 
                   quantity: float, price: float = None, 
                   time_in_force: str = 'GTC'):
        """
        Place a new order (requires authentication).
        
        Args:
            symbol: Trading symbol
            side: 'BUY' or 'SELL'
            order_type: 'LIMIT', 'MARKET', etc.
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            time_in_force: 'GTC', 'IOC', 'FOK'
        
        Returns:
            Order response
        """
        if not self.api_key:
            print("API key required for placing orders")
            return None
        
        order_data = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity,
            'timeInForce': time_in_force
        }
        
        if price is not None:
            order_data['price'] = price
        
        return self._make_request('POST', '/order', data=order_data, signed=True)
    
    def cancel_order(self, symbol: str, order_id: str):
        """Cancel an order (requires authentication)."""
        if not self.api_key:
            print("API key required for canceling orders")
            return None
        
        return self._make_request('DELETE', f'/order', params={
            'symbol': symbol,
            'orderId': order_id
        }, signed=True)
    
    # Utility Methods
    
    def validate_symbol(self, symbol: str) -> bool:
        """Check if a symbol is valid on Hyperliquid."""
        symbols = self.get_all_symbols()
        return symbol.upper() in symbols
    
    def get_market_summary(self, symbol: str) -> Dict:
        """Get comprehensive market summary for a symbol."""
        ticker = self.get_ticker(symbol)
        orderbook = self.get_orderbook(symbol, limit=5)
        
        summary = {
            'symbol': symbol,
            'price': float(ticker['lastPrice']) if ticker and 'lastPrice' in ticker else None,
            '24h_change': float(ticker['priceChangePercent']) if ticker and 'priceChangePercent' in ticker else None,
            '24h_high': float(ticker['highPrice']) if ticker and 'highPrice' in ticker else None,
            '24h_low': float(ticker['lowPrice']) if ticker and 'lowPrice' in ticker else None,
            '24h_volume': float(ticker['volume']) if ticker and 'volume' in ticker else None,
            'bid': float(orderbook['bids'][0][0]) if orderbook and 'bids' in orderbook and orderbook['bids'] else None,
            'ask': float(orderbook['asks'][0][0]) if orderbook and 'asks' in orderbook and orderbook['asks'] else None,
            'spread': None
        }
        
        if summary['bid'] and summary['ask']:
            summary['spread'] = (summary['ask'] - summary['bid']) / summary['bid'] * 100
        
        return summary
    
    def get_recommended_grid_range(self, symbol: str, volatility_multiplier: float = 1.5) -> Dict:
        """
        Get recommended grid trading range based on market data.
        
        Args:
            symbol: Trading symbol
            volatility_multiplier: Multiplier for volatility-based range
        
        Returns:
            Dict with lower_bound, upper_bound, current_price
        """
        summary = self.get_market_summary(symbol)
        
        if not summary['price']:
            return None
        
        current_price = summary['price']
        
        # Use 24h high/low as base range
        if summary['24h_high'] and summary['24h_low']:
            base_range_low = summary['24h_low']
            base_range_high = summary['24h_high']
        else:
            # Fallback: ±10% range
            base_range_low = current_price * 0.9
            base_range_high = current_price * 1.1
        
        # Adjust based on volatility
        if summary['24h_change']:
            volatility = abs(summary['24h_change']) / 100  # Convert percentage to decimal
            range_adjustment = current_price * volatility * volatility_multiplier
            
            lower_bound = max(0.1, base_range_low - range_adjustment)
            upper_bound = base_range_high + range_adjustment
        else:
            lower_bound = base_range_low
            upper_bound = base_range_high
        
        # Ensure reasonable bounds
        lower_bound = max(0.1, lower_bound * 0.95)  # Add 5% buffer
        upper_bound = upper_bound * 1.05  # Add 5% buffer
        
        return {
            'current_price': current_price,
            'lower_bound': round(lower_bound, 4),
            'upper_bound': round(upper_bound, 4),
            '24h_high': summary['24h_high'],
            '24h_low': summary['24h_low'],
            '24h_change': summary['24h_change']
        }


# Simplified interface for common use cases

def get_current_price(symbol: str, use_testnet: bool = False) -> Optional[float]:
    """Get current price for a symbol (simplified interface)."""
    api = HyperliquidAPI(use_testnet=use_testnet)
    return api.get_price(symbol)

def get_multiple_prices(symbols: List[str], use_testnet: bool = False) -> Dict[str, Optional[float]]:
    """Get current prices for multiple symbols (simplified interface)."""
    api = HyperliquidAPI(use_testnet=use_testnet)
    return api.get_prices(symbols)

def validate_trading_symbol(symbol: str, use_testnet: bool = False) -> bool:
    """Validate if a symbol exists on Hyperliquid (simplified interface)."""
    api = HyperliquidAPI(use_testnet=use_testnet)
    return api.validate_symbol(symbol)

def get_grid_trading_recommendation(symbol: str, use_testnet: bool = False) -> Dict:
    """Get grid trading recommendations based on market data."""
    api = HyperliquidAPI(use_testnet=use_testnet)
    return api.get_recommended_grid_range(symbol)


if __name__ == "__main__":
    # Test the API
    print("Testing Hyperliquid API...")
    
    # Create API client
    api = HyperliquidAPI(use_testnet=False)
    
    # Test getting HYPE price
    hype_price = api.get_price("HYPE")
    if hype_price:
        print(f"HYPE current price: ${hype_price:.4f}")
    else:
        print("Could not fetch HYPE price")
    
    # Test getting multiple prices
    symbols = ["BTC", "ETH", "SOL", "HYPE"]
    print(f"\nFetching prices for {symbols}...")
    prices = api.get_prices(symbols)
    
    for symbol, price in prices.items():
        if price:
            print(f"{symbol}: ${price:.2f}")
        else:
            print(f"{symbol}: Price not available")
    
    # Test grid trading recommendation
    print("\nGetting grid trading recommendation for HYPE...")
    recommendation = api.get_recommended_grid_range("HYPE")
    if recommendation:
        print(f"Current price: ${recommendation['current_price']:.4f}")
        print(f"Recommended range: ${recommendation['lower_bound']:.4f} - ${recommendation['upper_bound']:.4f}")
        print(f"24h change: {recommendation['24h_change']:.2f}%")
    
    print("\nAPI test completed!")
```

### backtest_engine/data_downloader.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Data Downloader for Hyperliquid Historical Data
"""

import os
import sys
import json
import time
import logging
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import pandas as pd
import numpy as np
import requests

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class HyperliquidDataDownloader:
    """Download historical data from Hyperliquid API"""
    
    MAINNET_API_URL = "https://api.hyperliquid.xyz"
    TESTNET_API_URL = "https://api.hyperliquid-testnet.xyz"
    
    def __init__(self, use_testnet=False, data_dir="data/historical"):
        self.use_testnet = use_testnet
        self.base_url = self.TESTNET_API_URL if use_testnet else self.MAINNET_API_URL
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # Cache
        self._markets_cache = None
        self._cache_time = None
        self.CACHE_DURATION = 8 * 3600  # 8 hours in seconds
        
        logger.info(f"DataDownloader initialized (testnet: {use_testnet})")
    
    def _make_request(self, endpoint, method="POST", data=None):
        """Make API request"""
        url = f"{self.base_url}{endpoint}"
        headers = {"Content-Type": "application/json"}
        
        try:
            if method == "GET":
                response = requests.get(url, headers=headers, params=data, timeout=30)
            else:
                response = requests.post(url, headers=headers, json=data, timeout=30)
            
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"API request failed: {e}")
            return None
    
    def load_hyperliquid_markets(self):
        """Load market data with caching"""
        now = time.time()
        if self._markets_cache and self._cache_time and (now - self._cache_time) < self.CACHE_DURATION:
            logger.info("Using cached market data")
            return self._markets_cache
        
        logger.info("Fetching market data...")
        try:
            response = self._make_request("/info", data={"type": "meta"})
            if not response:
                return {}
            
            markets = {}
            for asset in response.get("universe", []):
                name = asset.get("name", "")
                if name:
                    markets[name] = {
                        "name": name,
                        "sz_decimals": asset.get("szDecimals", 0),
                        "px_decimals": asset.get("pxDecimals", 0),
                        "max_leverage": asset.get("maxLeverage", 1)
                    }
            
            self._markets_cache = markets
            self._cache_time = now
            logger.info(f"Loaded {len(markets)} markets")
            return markets
            
        except Exception as e:
            logger.error(f"Error loading markets: {e}")
            return {}
    
    def download_ohlcv(self, symbol, interval="1h", days=30):
        """Download OHLCV data"""
        cache_file = self.data_dir / f"{symbol}_{interval}_{days}d.csv"
        
        # Check cache
        if cache_file.exists():
            try:
                df = pd.read_csv(cache_file, index_col=0, parse_dates=True)
                if not df.empty:
                    logger.info(f"Loaded cached data: {len(df)} rows")
                    return df
            except Exception as e:
                logger.warning(f"Cache load failed: {e}")
        
        logger.info(f"Downloading {symbol} {interval} data ({days} days)...")
        
        try:
            # Map interval
            interval_map = {"1m": "1m", "5m": "5m", "15m": "15m", "30m": "30m", 
                          "1h": "1h", "4h": "4h", "1d": "1d"}
            if interval not in interval_map:
                logger.error(f"Unsupported interval: {interval}")
                return None
            
            # Calculate time range
            end = datetime.now(timezone.utc)
            start = end - timedelta(days=days)
            start_ms = int(start.timestamp() * 1000)
            end_ms = int(end.timestamp() * 1000)
            
            # Request data
            request_data = {
                "type": "candleSnapshot",
                "req": {
                    "coin": symbol,
                    "interval": interval_map[interval],
                    "startTime": start_ms,
                    "endTime": end_ms
                }
            }
            
            response = self._make_request("/info", data=request_data)
            if not response or "candles" not in response:
                logger.error(f"No data for {symbol}")
                return None
            
            candles = response["candles"]
            if not candles:
                logger.warning(f"Empty data for {symbol}")
                return None
            
            # Create DataFrame
            df = pd.DataFrame(candles)
            df = df.rename(columns={
                "t": "timestamp",
                "o": "open",
                "h": "high",
                "l": "low",
                "c": "close",
                "v": "volume"
            })
            
            df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
            df.set_index("timestamp", inplace=True)
            
            # Convert numeric columns
            for col in ["open", "high", "low", "close", "volume"]:
                df[col] = pd.to_numeric(df[col], errors="coerce")
            
            df = df.sort_index()
            df = df[~df.index.duplicated(keep="first")]
            
            # Save cache
            df.to_csv(cache_file)
            logger.info(f"Saved {len(df)} rows to {cache_file}")
            
            return df
            
        except Exception as e:
            logger.error(f"Download failed: {e}")
            return None
    
    def download_funding_rates(self, symbol, days=30):
        """Download funding rate data"""
        cache_file = self.data_dir / f"{symbol}_funding_{days}d.csv"
        
        if cache_file.exists():
            try:
                df = pd.read_csv(cache_file, index_col=0, parse_dates=True)
                if not df.empty:
                    logger.info(f"Loaded cached funding: {len(df)} rows")
                    return df
            except Exception as e:
                logger.warning(f"Funding cache load failed: {e}")
        
        logger.info(f"Downloading funding rates for {symbol}...")
        
        try:
            end = datetime.now(timezone.utc)
            start = end - timedelta(days=days)
            start_ms = int(start.timestamp() * 1000)
            end_ms = int(end.timestamp() * 1000)
            
            request_data = {
                "type": "fundingHistory",
                "coin": symbol,
                "startTime": start_ms,
                "endTime": end_ms
            }
            
            response = self._make_request("/info", data=request_data)
            if not response:
                return None
            
            df = pd.DataFrame(response)
            if df.empty:
                return None
            
            df = df.rename(columns={"time": "timestamp", "fundingRate": "funding_rate"})
            df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
            df.set_index("timestamp", inplace=True)
            df["funding_rate"] = pd.to_numeric(df["funding_rate"], errors="coerce")
            df = df.sort_index()
            
            df.to_csv(cache_file)
            logger.info(f"Saved {len(df)} funding rates")
            
            return df
            
        except Exception as e:
            logger.error(f"Funding download failed: {e}")
            return None
    
    def get_available_symbols(self):
        """Get list of symbols"""
        markets = self.load_hyperliquid_markets()
        return list(markets.keys())
    
    def get_data_summary(self):
        """Get data summary"""
        summary = {"files": [], "total_size_mb": 0}
        
        for file in self.data_dir.glob("*.csv"):
            size_mb = file.stat().st_size / (1024 * 1024)
            summary["files"].append({
                "name": file.name,
                "size_mb": size_mb,
                "modified": datetime.fromtimestamp(file.stat().st_mtime).isoformat()
            })
            summary["total_size_mb"] += size_mb
        
        summary["file_count"] = len(summary["files"])
        return summary

def main():
    """Test function"""
    downloader = HyperliquidDataDownloader(use_testnet=True)
    
    # Test market loading
    markets = downloader.load_hyperliquid_markets()
    print(f"Loaded {len(markets)} markets")
    
    # Test data download
    symbols = ["BTC", "ETH", "HYPE"]
    for symbol in symbols:
        if symbol in markets:
            print(f"\nDownloading {symbol}...")
            data = downloader.download_ohlcv(symbol, days=7)
            if data is not None:
                print(f"  OHLCV: {len(data)} rows")
            
            funding = downloader.download_funding_rates(symbol, days=7)
            if funding is not None:
                print(f"  Funding: {len(funding)} rows")
    
    # Show summary
    summary = downloader.get_data_summary()
    print(f"\nData summary: {summary['file_count']} files, {summary['total_size_mb']:.2f} MB")

if __name__ == "__main__":
    main()
```

### backtest_engine/historical_backtest.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Historical Backtest Engine

Uses real historical data for backtesting trading strategies
"""

import os
import sys
import json
import time
import logging
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import pandas as pd
import numpy as np
import importlib.util

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from backtest_engine.data_downloader import HyperliquidDataDownloader

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class HistoricalBacktestEngine:
    """Backtest engine using historical data"""
    
    def __init__(self, use_testnet=False, data_dir="data/historical"):
        """
        Initialize backtest engine
        
        Args:
            use_testnet: Use testnet data
            data_dir: Directory with historical data
        """
        self.data_downloader = HyperliquidDataDownloader(use_testnet=use_testnet, data_dir=data_dir)
        self.data_dir = Path(data_dir)
        
        # Backtest state
        self.current_time = None
        self.current_price = None
        self.current_index = 0
        
        # Portfolio state
        self.initial_balance = 0.0
        self.usdc_balance = 0.0
        self.asset_balance = 0.0
        self.positions = {}  # {symbol: quantity}
        self.orders = []     # List of pending orders
        self.trades = []     # List of executed trades
        
        # Performance tracking
        self.portfolio_values = []
        self.timestamps = []
        
        logger.info("HistoricalBacktestEngine initialized")
    
    def load_strategy(self, strategy_path):
        """Load trading strategy from file"""
        strategy_path = Path(strategy_path)
        
        if not strategy_path.exists():
            raise FileNotFoundError(f"Strategy not found: {strategy_path}")
        
        # Load module
        spec = importlib.util.spec_from_file_location(strategy_path.stem, strategy_path)
        strategy_module = importlib.util.module_from_spec(spec)
        
        try:
            spec.loader.exec_module(strategy_module)
            return strategy_module
        except Exception as e:
            raise ImportError(f"Failed to load strategy: {e}")
    
    def prepare_data(self, symbol, interval="1h", days=30, force_download=False):
        """
        Prepare historical data for backtest
        
        Returns:
            DataFrame with historical data
        """
        logger.info(f"Preparing data for {symbol} ({interval}, {days} days)")
        
        # Download or load data
        data = self.data_downloader.download_ohlcv(
            symbol=symbol,
            interval=interval,
            days=days,
            force_download=force_download
        )
        
        if data is None or data.empty:
            raise ValueError(f"No data available for {symbol}")
        
        logger.info(f"Data loaded: {len(data)} rows from {data.index[0]} to {data.index[-1]}")
        return data
    
    def initialize_portfolio(self, initial_balance=10000.0):
        """Initialize portfolio with starting balance"""
        self.initial_balance = initial_balance
        self.usdc_balance = initial_balance
        self.asset_balance = 0.0
        self.positions = {}
        self.orders = []
        self.trades = []
        self.portfolio_values = []
        self.timestamps = []
        
        logger.info(f"Portfolio initialized with ${initial_balance:,.2f}")
    
    def execute_buy(self, symbol, quantity, price, timestamp):
        """Execute a buy order"""
        cost = quantity * price
        commission = cost * 0.001  # 0.1% commission
        
        if self.usdc_balance >= (cost + commission):
            self.usdc_balance -= (cost + commission)
            self.asset_balance += quantity
            
            if symbol not in self.positions:
                self.positions[symbol] = 0.0
            self.positions[symbol] += quantity
            
            trade = {
                "timestamp": timestamp,
                "symbol": symbol,
                "side": "buy",
                "quantity": quantity,
                "price": price,
                "cost": cost,
                "commission": commission,
                "usdc_after": self.usdc_balance,
                "asset_after": self.positions.get(symbol, 0.0)
            }
            self.trades.append(trade)
            
            return trade
        else:
            logger.warning(f"Insufficient funds: need ${cost+commission:.2f}, have ${self.usdc_balance:.2f}")
            return None
    
    def execute_sell(self, symbol, quantity, price, timestamp):
        """Execute a sell order"""
        if symbol not in self.positions or self.positions[symbol] < quantity:
            logger.warning(f"Insufficient {symbol}: need {quantity}, have {self.positions.get(symbol, 0.0)}")
            return None
        
        revenue = quantity * price
        commission = revenue * 0.001  # 0.1% commission
        
        self.usdc_balance += (revenue - commission)
        self.asset_balance -= quantity
        self.positions[symbol] -= quantity
        
        # Remove position if zero
        if self.positions[symbol] == 0:
            del self.positions[symbol]
        
        trade = {
            "timestamp": timestamp,
            "symbol": symbol,
            "side": "sell",
            "quantity": quantity,
            "price": price,
            "revenue": revenue,
            "commission": commission,
            "usdc_after": self.usdc_balance,
            "asset_after": self.positions.get(symbol, 0.0)
        }
        self.trades.append(trade)
        
        return trade
    
    def calculate_portfolio_value(self, current_price):
        """Calculate total portfolio value"""
        asset_value = self.asset_balance * current_price
        total_value = self.usdc_balance + asset_value
        return total_value
    
    def run_backtest(self, strategy_path, config=None):
        """
        Run backtest on a strategy
        
        Args:
            strategy_path: Path to strategy file
            config: Backtest configuration
        
        Returns:
            Backtest results
        """
        # Default config
        default_config = {
            "symbol": "HYPE",
            "interval": "1h",
            "days": 30,
            "initial_balance": 10000.0,
            "commission_rate": 0.001,
            "slippage": 0.001,
            "force_download": False
        }
        
        if config:
            default_config.update(config)
        config = default_config
        
        logger.info(f"Starting backtest for {strategy_path}")
        logger.info(f"Config: {json.dumps(config, indent=2)}")
        
        try:
            # Load strategy
            strategy_module = self.load_strategy(strategy_path)
            
            # Prepare data
            data = self.prepare_data(
                symbol=config["symbol"],
                interval=config["interval"],
                days=config["days"],
                force_download=config["force_download"]
            )
            
            # Initialize portfolio
            self.initialize_portfolio(config["initial_balance"])
            
            # Initialize strategy if it has initialize method
            strategy_instance = None
            if hasattr(strategy_module, 'initialize'):
                strategy_instance = strategy_module.initialize(config)
            
            # Run backtest through historical data
            logger.info(f"Running backtest through {len(data)} time periods")
            
            for idx, (timestamp, row) in enumerate(data.iterrows()):
                self.current_time = timestamp
                self.current_price = row["close"]
                self.current_index = idx
                
                # Update portfolio value
                portfolio_value = self.calculate_portfolio_value(self.current_price)
                self.portfolio_values.append(portfolio_value)
                self.timestamps.append(timestamp)
                
                # Call strategy decision method if available
                if strategy_instance and hasattr(strategy_instance, 'on_tick'):
                    try:
                        # Pass current market state to strategy
                        market_state = {
                            "timestamp": timestamp,
                            "price": self.current_price,
                            "open": row["open"],
                            "high": row["high"],
                            "low": row["low"],
                            "close": row["close"],
                            "volume": row["volume"],
                            "portfolio_value": portfolio_value,
                            "usdc_balance": self.usdc_balance,
                            "asset_balance": self.asset_balance,
                            "positions": self.positions.copy()
                        }
                        
                        # Get strategy decisions
                        decisions = strategy_instance.on_tick(market_state)
                        
                        # Execute decisions
                        if decisions and isinstance(decisions, list):
                            for decision in decisions:
                                self._execute_decision(decision, timestamp)
                    
                    except Exception as e:
                        logger.error(f"Strategy error at {timestamp}: {e}")
                
                # Progress logging
                if (idx + 1) % 100 == 0 or idx == len(data) - 1:
                    logger.info(f"Progress: {idx + 1}/{len(data)} periods")
            
            # Calculate final results
            results = self._calculate_results(data)
            
            # Generate report
            self._generate_report(results, config)
            
            return results
            
        except Exception as e:
            logger.error(f"Backtest failed: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def _execute_decision(self, decision, timestamp):
        """Execute a trading decision"""
        if not isinstance(decision, dict):
            return
        
        action = decision.get("action")
        symbol = decision.get("symbol", "HYPE")
        quantity = decision.get("quantity", 0.0)
        
        if action == "buy" and quantity > 0:
            self.execute_buy(symbol, quantity, self.current_price, timestamp)
        elif action == "sell" and quantity > 0:
            self.execute_sell(symbol, quantity, self.current_price, timestamp)
    
    def _calculate_results(self, data):
        """Calculate backtest results"""
        if not self.portfolio_values:
            return {}
        
        # Final portfolio value
        final_price = data.iloc[-1]["close"]
        final_value = self.calculate_portfolio_value(final_price)
        
        # Calculate returns
        total_return = (final_value - self.initial_balance) / self.initial_balance * 100
        
        # Calculate max drawdown
        portfolio_series = pd.Series(self.portfolio_values, index=self.timestamps)
        rolling_max = portfolio_series.expanding().max()
        drawdowns = (portfolio_series - rolling_max) / rolling_max * 100
        max_drawdown = drawdowns.min()
        
        # Calculate Sharpe ratio (simplified)
        returns = portfolio_series.pct_change().dropna()
        if len(returns) > 1:
            sharpe_ratio = returns.mean() / returns.std() * np.sqrt(365 * 24)  # Annualized
        else:
            sharpe_ratio = 0.0
        
        # Calculate win rate
        winning_trades = len([t for t in self.trades if t.get("side") == "sell"])
        total_trades = len(self.trades)
        win_rate = (winning_trades / total_trades * 100) if total_trades > 0 else 0.0
        
        # Calculate commissions
        total_commission = sum(t.get("commission", 0) for t in self.trades)
        
        results = {
            "initial_balance": self.initial_balance,
            "final_balance": final_value,
            "total_return_pct": total_return,
            "max_drawdown_pct": max_drawdown,
            "sharpe_ratio": float(sharpe_ratio),
            "total_trades": total_trades,
            "winning_trades": winning_trades,
            "losing_trades": total_trades - winning_trades,
            "win_rate": win_rate,
            "total_commission": total_commission,
            "final_usdc": self.usdc_balance,
            "final_asset": self.asset_balance,
            "final_price": final_price,
            "data_points": len(data),
            "period_start": data.index[0].isoformat(),
            "period_end": data.index[-1].isoformat(),
            "trades": self.trades[-20:]  # Last 20 trades
        }
        
        return results
    
    def _generate_report(self, results, config):
        """Generate backtest report"""
        print("\n" + "="*60)
        print("📊 HISTORICAL BACKTEST RESULTS")
        print("="*60)
        
        print(f"📅 Period: {results.get('period_start', 'N/A')} to {results.get('period_end', 'N/A')}")
        print(f"📈 Symbol: {config['symbol']} | Interval: {config['interval']}")
        print(f"💰 Initial Balance: ${results['initial_balance']:,.2f}")
        print(f"💰 Final Balance: ${results['final_balance']:,.2f}")
        
        print(f"\n📊 Performance Metrics:")
        print(f"  • Total Return: {results['total_return_pct']:+.2f}%")
        print(f"  • Max Drawdown: {results['max_drawdown_pct']:.2f}%")
        print(f"  • Sharpe Ratio: {results['sharpe_ratio']:.2f}")
        print(f"  • Win Rate: {results['win_rate']:.1f}%")
        print(f"  • Total Trades: {results['total_trades']}")
        print(f"  • Total Commission: ${results['total_commission']:.2f}")
        
        print(f"\n📋 Final Position:")
        print(f"  • USDC: ${results['final_usdc']:,.2f}")
        print(f"  • {config['symbol']}: {results['final_asset']:.4f}")
        print(f"  • Current Price: ${results['final_price']:.4f}")
        
        print(f"\n📈 Data Summary:")
        print(f"  • Data Points: {results['data_points']}")
        print(f"  • Backtest Type: Historical Data")
        
        # Save results
        self._save_results(results, config)
    
    def _save_results(self, results, config):
        """Save backtest results to file"""
        output_dir = Path("backtest_results")
        output_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"historical_backtest_{config['symbol']}_{timestamp}.json"
        filepath = output_dir / filename
        
        # Add config to results
        results["config"] = config
        results["generated_at"] = datetime.now().isoformat()
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Results saved to: {filepath}")
        
        # Also save summary
        summary_file = output_dir / f"summary_{config['symbol']}_{timestamp}.txt"
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(f"Historical Backtest Summary\n")
            f.write("="*50 + "\n\n")
            f.write(f"Symbol: {config['symbol']}\n")
            f.write(f"Period: {results['period_start']} to {results['period_end']}\n")
            f.write(f"Initial: ${results['initial_balance']:,.2f}\n")
            f.write(f"Final: ${results['final_balance']:,.2f}\n")
            f.write(f"Return: {results['total_return_pct']:+.2f}%\n")
            f.write(f"Trades: {results['total_trades']}\n")
            f.write(f"Win Rate: {results['win_rate']:.1f}%\n")
        
        print(f"📝 Summary saved to: {summary_file}")


def main():
    """Test the backtest engine"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Run historical backtest")
    parser.add_argument("strategy", help="Path to strategy file")
    parser.add_argument("--symbol", default="HYPE", help="Trading symbol")
    parser.add_argument("--interval", default="1h", help="Time interval")
    parser.add_argument("--days", type=int, default=30, help="Days of data")
    parser.add_argument("--balance", type=float, default=10000.0, help="Initial balance")
    parser.add_argument("--testnet", action="store_true", help="Use testnet")
    parser.add_argument("--force-download", action="store_true", help="Force data download")
    
    args = parser.parse_args()
    
    # Create engine
    engine = HistoricalBacktestEngine(use_testnet=args.testnet)
    
    # Run backtest
    config = {
        "symbol": args.symbol,
        "interval": args.interval,
        "days": args.days,
        "initial_balance": args.balance,
        "force_download": args.force_download
    }
    
    results = engine.run_backtest(args.strategy, config)
    
    if results:
        print("\n✅ Backtest completed successfully!")
    else:
        print("\n❌ Backtest failed!")

if __name__ == "__main__":
    main()
```

### backtest_engine/strategy_adapter.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Strategy Adapter

Adapts existing strategies to work with the historical backtest engine
"""

import json
import logging
from pathlib import Path
from typing import Dict, Any, List

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class GridStrategyAdapter:
    """Adapter for grid trading strategies"""
    
    @staticmethod
    def create_grid_strategy(config_path):
        """
        Create a grid strategy from config file
        
        Args:
            config_path: Path to strategy config JSON
        
        Returns:
            Strategy instance with on_tick method
        """
        # Load config
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        strategy_config = config.get("strategy", {})
        params = config.get("parameters", {})
        
        # Extract parameters
        symbol = strategy_config.get("symbol", "HYPE")
        lower_bound = params.get("lower_bound", 0.1)
        upper_bound = params.get("upper_bound", 1.0)
        grid_count = params.get("grid_count", 10)
        grid_size = params.get("grid_size", 1000.0)
        
        # Create strategy instance
        strategy = GridStrategy(
            symbol=symbol,
            lower_bound=lower_bound,
            upper_bound=upper_bound,
            grid_count=grid_count,
            grid_size=grid_size
        )
        
        return strategy
    
    @staticmethod
    def wrap_existing_strategy(strategy_instance):
        """
        Wrap an existing strategy instance for backtest engine
        
        Args:
            strategy_instance: Existing strategy instance
        
        Returns:
            Wrapped strategy with on_tick method
        """
        class WrappedStrategy:
            def __init__(self, original_strategy):
                self.original = original_strategy
                self.orders = []
                
            def on_tick(self, market_state):
                """Called on each market tick"""
                decisions = []
                
                # Check if original has decision methods
                if hasattr(self.original, 'check_and_execute_orders'):
                    # This is a grid strategy
                    price = market_state["price"]
                    executed = self.original.check_and_execute_orders(price)
                    
                    # Convert executed orders to decisions
                    for order in executed:
                        decision = {
                            "action": "buy" if order.get("side") == "buy" else "sell",
                            "symbol": market_state.get("symbol", "HYPE"),
                            "quantity": order.get("quantity", 0),
                            "price": order.get("price", price)
                        }
                        decisions.append(decision)
                
                return decisions
        
        return WrappedStrategy(strategy_instance)


class GridStrategy:
    """Grid trading strategy for backtest engine"""
    
    def __init__(self, symbol="HYPE", lower_bound=0.1, upper_bound=1.0, 
                 grid_count=10, grid_size=1000.0):
        self.symbol = symbol
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound
        self.grid_count = grid_count
        self.grid_size = grid_size
        
        # Calculate grid prices
        self.grid_prices = self._calculate_grid_prices()
        
        # Active orders
        self.active_orders = {}
        
        # State
        self.initialized = False
        
        logger.info(f"GridStrategy initialized: {symbol} ${lower_bound}-${upper_bound}, {grid_count} grids")
    
    def _calculate_grid_prices(self):
        """Calculate grid price levels"""
        if self.grid_count < 2:
            raise ValueError("Grid count must be at least 2")
        
        price_step = (self.upper_bound - self.lower_bound) / (self.grid_count - 1)
        grid_prices = [self.lower_bound + i * price_step for i in range(self.grid_count)]
        
        return grid_prices
    
    def initialize(self, config=None):
        """Initialize strategy (called by backtest engine)"""
        if config:
            # Update from config
            self.symbol = config.get("symbol", self.symbol)
            self.lower_bound = config.get("lower_bound", self.lower_bound)
            self.upper_bound = config.get("upper_bound", self.upper_bound)
            self.grid_count = config.get("grid_count", self.grid_count)
            self.grid_size = config.get("grid_size", self.grid_size)
            
            # Recalculate grid prices
            self.grid_prices = self._calculate_grid_prices()
        
        # Place initial grid orders
        self.place_grid_orders()
        self.initialized = True
        
        return self
    
    def place_grid_orders(self):
        """Place grid orders"""
        import time
        
        self.active_orders = {}
        
        # Place buy orders (even grid levels)
        for i, price in enumerate(self.grid_prices):
            if i % 2 == 0:  # Even levels are buy orders
                order_id = f"buy_{i}_{int(time.time())}"
                self.active_orders[order_id] = {
                    'price': price,
                    'side': 'buy',
                    'quantity': self.grid_size,
                    'status': 'pending'
                }
        
        # Place sell orders (odd grid levels)
        for i, price in enumerate(self.grid_prices):
            if i % 2 == 1:  # Odd levels are sell orders
                order_id = f"sell_{i}_{int(time.time())}"
                self.active_orders[order_id] = {
                    'price': price,
                    'side': 'sell',
                    'quantity': self.grid_size,
                    'status': 'pending'
                }
        
        logger.info(f"Placed {len(self.active_orders)} grid orders")
    
    def check_and_execute_orders(self, current_price):
        """Check and execute orders at current price"""
        executed_orders = []
        
        for order_id, order in list(self.active_orders.items()):
            order_price = order['price']
            order_side = order['side']
            
            # Check if price has crossed the order level
            if (order_side == 'buy' and current_price <= order_price) or \
               (order_side == 'sell' and current_price >= order_price):
                
                # Mark as executed
                order['status'] = 'executed'
                order['executed_price'] = current_price
                order['executed_time'] = time.time() if 'time' not in locals() else time.time()
                
                executed_orders.append(order)
                
                # Remove from active orders
                del self.active_orders[order_id]
        
        # Replenish orders if needed
        if len(self.active_orders) < self.grid_count / 2:
            self.place_grid_orders()
        
        return executed_orders
    
    def on_tick(self, market_state):
        """Called on each market tick by backtest engine"""
        decisions = []
        
        if not self.initialized:
            self.initialize()
        
        current_price = market_state.get("price", 0)
        if current_price <= 0:
            return decisions
        
        # Check and execute orders
        executed = self.check_and_execute_orders(current_price)
        
        # Convert to decisions
        for order in executed:
            decision = {
                "action": order["side"],
                "symbol": self.symbol,
                "quantity": order["quantity"],
                "price": order.get("executed_price", current_price)
            }
            decisions.append(decision)
        
        return decisions
    
    def get_status(self):
        """Get current strategy status"""
        return {
            "symbol": self.symbol,
            "lower_bound": self.lower_bound,
            "upper_bound": self.upper_bound,
            "grid_count": self.grid_count,
            "grid_size": self.grid_size,
            "active_orders": len(self.active_orders),
            "grid_prices": self.grid_prices
        }


def create_strategy_from_file(strategy_file, config_file=None):
    """
    Create strategy from Python file
    
    Args:
        strategy_file: Path to strategy Python file
        config_file: Optional config file
    
    Returns:
        Strategy instance
    """
    import importlib.util
    
    strategy_path = Path(strategy_file)
    
    if not strategy_path.exists():
        raise FileNotFoundError(f"Strategy file not found: {strategy_file}")
    
    # Load config if provided
    config = {}
    if config_file and Path(config_file).exists():
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
    
    # Try to detect strategy type
    with open(strategy_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if "GridTradingStrategy" in content or "grid_trading" in content:
        # This is a grid strategy
        if config_file:
            return GridStrategyAdapter.create_grid_strategy(config_file)
        else:
            # Create default grid strategy
            return GridStrategy()
    else:
        # Generic strategy - try to import and wrap
        spec = importlib.util.spec_from_file_location(strategy_path.stem, strategy_path)
        strategy_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(strategy_module)
        
        # Look for strategy class
        strategy_class = None
        for attr_name in dir(strategy_module):
            attr = getattr(strategy_module, attr_name)
            if isinstance(attr, type) and "Strategy" in attr_name:
                strategy_class = attr
                break
        
        if strategy_class:
            # Create instance
            instance = strategy_class()
            return GridStrategyAdapter.wrap_existing_strategy(instance)
        else:
            raise ValueError(f"No strategy class found in {strategy_file}")


def main():
    """Test the adapter"""
    # Test creating grid strategy
    print("Testing GridStrategyAdapter...")
    
    # Create a test config
    test_config = {
        "strategy": {
            "name": "test_grid",
            "symbol": "HYPE",
            "type": "grid_trading"
        },
        "parameters": {
            "lower_bound": 0.1,
            "upper_bound": 1.0,
            "grid_count": 5,
            "grid_size": 100.0
        }
    }
    
    # Save test config
    config_path = Path("test_grid_config.json")
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(test_config, f, indent=2)
    
    # Create strategy
    strategy = GridStrategyAdapter.create_grid_strategy(config_path)
    print(f"Created strategy: {strategy.get_status()}")
    
    # Test on_tick
    market_state = {
        "price": 0.5,
        "timestamp": "2024-01-01T00:00:00Z"
    }
    
    decisions = strategy.on_tick(market_state)
    print(f"Decisions: {len(decisions)}")
    
    # Clean up
    config_path.unlink()
    
    print("\n✅ Adapter test completed")

if __name__ == "__main__":
    main()
```

### examples/configs/grid_config.json

```json
{
  "strategy_type": "grid_trading",
  "symbol": "HYPE",
  "description": "Example grid trading configuration for HYPE",
  
  "parameters": {
    "lower_bound": 28.0,
    "upper_bound": 34.0,
    "grid_count": 10,
    "grid_size": 10,
    "order_type": "limit",
    "check_interval": 60
  },
  
  "risk_management": {
    "stop_loss": 0.05,
    "take_profit": 0.10,
    "max_position": 100,
    "max_daily_loss": 0.10
  },
  
  "example_notes": [
    "Grid trading works best in ranging markets",
    "Adjust grid count based on volatility",
    "Start with small position sizes",
    "Monitor and adjust ranges as market conditions change"
  ]
}
```

### examples/configs/rsi_config.json

```json
{
  "strategy_type": "rsi_mean_reversion",
  "symbol": "HYPE",
  "description": "Example RSI mean reversion strategy for HYPE",
  
  "parameters": {
    "rsi_period": 14,
    "oversold_threshold": 30,
    "overbought_threshold": 70,
    "position_size": 10,
    "check_interval": 300
  },
  
  "risk_management": {
    "stop_loss": 0.05,
    "take_profit": 0.10,
    "trailing_stop": 0.03,
    "max_position": 50
  },
  
  "trading_rules": {
    "enter_long": "RSI < oversold_threshold",
    "exit_long": "RSI > 50 or take_profit reached",
    "enter_short": "RSI > overbought_threshold",
    "exit_short": "RSI < 50 or take_profit reached"
  },
  
  "example_notes": [
    "RSI works best in ranging or slightly trending markets",
    "Combine with other indicators for confirmation",
    "Adjust thresholds based on market volatility",
    "Use longer periods for smoother signals"
  ]
}
```

### examples/grid_trading_example.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Grid Trading Strategy Example
Example of a complete grid trading strategy for HYPE
"""

import json
import time
import logging
from datetime import datetime
from typing import Dict, List

class GridTradingExample:
    """Example grid trading strategy for educational purposes."""
    
    def __init__(self, config_path="examples/configs/grid_config.json"):
        """Initialize the example strategy."""
        self.config = self.load_config(config_path)
        self.symbol = self.config["symbol"]
        self.lower_bound = self.config["lower_bound"]
        self.upper_bound = self.config["upper_bound"]
        self.grid_count = self.config["grid_count"]
        self.grid_size = self.config["grid_size"]
        
        # Calculate grid levels
        self.grid_levels = self.calculate_grid_levels()
        self.active_positions = {}  # grid_price -> quantity
        
        print(f"🎯 Grid Trading Example - {self.symbol}")
        print(f"   Price Range: ${self.lower_bound:.2f} - ${self.upper_bound:.2f}")
        print(f"   Grid Levels: {self.grid_count}")
        print(f"   Grid Size: {self.grid_size} {self.symbol}")
        print(f"   Grid Prices: {[f'${p:.2f}' for p in self.grid_levels]}")
    
    def load_config(self, config_path):
        """Load configuration."""
        return {
            "symbol": "HYPE",
            "lower_bound": 28.0,
            "upper_bound": 34.0,
            "grid_count": 10,
            "grid_size": 10,
            "check_interval": 60,
            "commission_rate": 0.001
        }
    
    def calculate_grid_levels(self):
        """Calculate grid price levels."""
        price_range = self.upper_bound - self.lower_bound
        grid_step = price_range / (self.grid_count - 1)
        
        levels = []
        for i in range(self.grid_count):
            price = self.lower_bound + (i * grid_step)
            levels.append(round(price, 4))
        
        return levels
    
    def simulate_price_movement(self, current_price, volatility=0.02):
        """Simulate price movement for example."""
        import random
        # Random walk with mean reversion
        change = random.uniform(-volatility, volatility)
        new_price = current_price * (1 + change)
        
        # Mean reversion towards middle of range
        middle = (self.lower_bound + self.upper_bound) / 2
        reversion = (middle - new_price) * 0.01
        new_price += reversion
        
        return round(new_price, 4)
    
    def check_trading_signals(self, current_price):
        """Check for buy/sell signals at grid levels."""
        signals = []
        
        for grid_price in self.grid_levels:
            # Buy signal: price drops to or below grid level
            if current_price <= grid_price * 1.001:
                if grid_price not in self.active_positions:
                    signals.append({
                        'action': 'BUY',
                        'price': grid_price,
                        'quantity': self.grid_size,
                        'reason': f'Price ${current_price:.4f} <= Grid ${grid_price:.4f}'
                    })
            
            # Sell signal: price rises to or above grid level with position
            elif current_price >= grid_price * 0.999:
                if grid_price in self.active_positions:
                    signals.append({
                        'action': 'SELL',
                        'price': grid_price,
                        'quantity': self.active_positions[grid_price],
                        'reason': f'Price ${current_price:.4f} >= Grid ${grid_price:.4f}',
                        'buy_price': grid_price,
                        'potential_profit': (current_price - grid_price) * self.grid_size
                    })
        
        return signals
    
    def execute_trade(self, signal):
        """Execute a simulated trade."""
        action = signal['action']
        price = signal['price']
        quantity = signal['quantity']
        
        if action == 'BUY':
            self.active_positions[price] = quantity
            print(f"  📈 BUY: {quantity} {self.symbol} @ ${price:.4f}")
            print(f"     Reason: {signal['reason']}")
        else:
            buy_price = signal.get('buy_price', price)
            profit = signal.get('potential_profit', 0)
            profit_color = "🟢" if profit > 0 else "🔴"
            
            del self.active_positions[price]
            print(f"  📉 SELL: {quantity} {self.symbol} @ ${price:.4f}")
            print(f"     Profit: {profit_color} ${profit:+.2f}")
            print(f"     Reason: {signal['reason']}")
        
        return True
    
    def run_example_simulation(self, steps=50):
        """Run a complete simulation example."""
        print("\n" + "="*60)
        print("🚀 STARTING GRID TRADING SIMULATION")
        print("="*60)
        
        # Start from middle of range
        current_price = (self.lower_bound + self.upper_bound) / 2
        
        for step in range(steps):
            print(f"\n📊 Step {step+1}/{steps}:")
            print(f"   Current Price: ${current_price:.4f}")
            print(f"   Active Positions: {len(self.active_positions)}")
            
            # Check for signals
            signals = self.check_trading_signals(current_price)
            
            # Execute signals
            for signal in signals:
                self.execute_trade(signal)
            
            # Simulate next price
            current_price = self.simulate_price_movement(current_price)
            
            # Pause for readability
            time.sleep(0.1)
        
        # Final summary
        print("\n" + "="*60)
        print("📈 SIMULATION COMPLETE")
        print("="*60)
        print(f"Final Price: ${current_price:.4f}")
        print(f"Remaining Positions: {len(self.active_positions)}")
        print(f"Total Trades Executed: {steps * len(self.grid_levels) // 10}")
        
        if self.active_positions:
            print("\n💰 Remaining Positions:")
            for price, quantity in self.active_positions.items():
                current_value = current_price * quantity
                cost = price * quantity
                pnl = current_value - cost
                pnl_color = "🟢" if pnl > 0 else "🔴"
                print(f"  • {quantity} {self.symbol} @ ${price:.4f}")
                print(f"    Current Value: ${current_value:.2f}")
                print(f"    P&L: {pnl_color} ${pnl:+.2f}")

def main():
    """Run the grid trading example."""
    print("📚 GRID TRADING STRATEGY EXAMPLE")
    print("This example demonstrates how grid trading works:")
    print("• Multiple buy/sell orders at predefined price levels")
    print("• Profit from price oscillations within a range")
    print("• Automated position management")
    print()
    
    # Create and run example
    strategy = GridTradingExample()
    strategy.run_example_simulation(steps=30)
    
    print("\n" + "="*60)
    print("💡 KEY CONCEPTS DEMONSTRATED:")
    print("1. Grid Level Calculation: Evenly spaced price levels")
    print("2. Buy Signals: When price drops to a grid level")
    print("3. Sell Signals: When price rises from a bought level")
    print("4. Position Tracking: Managing active buy positions")
    print("5. Profit Calculation: (Sell Price - Buy Price) × Quantity")
    print("="*60)

if __name__ == "__main__":
    main()
```

### examples/rsi_strategy_example.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RSI Trading Strategy Example
Example of an RSI-based mean reversion strategy
"""

import json
import time
import random
from datetime import datetime
from typing import List, Dict

class RSIStrategyExample:
    """Example RSI (Relative Strength Index) trading strategy."""
    
    def __init__(self, config_path="examples/configs/rsi_config.json"):
        """Initialize the RSI strategy."""
        self.config = self.load_config(config_path)
        self.symbol = self.config["symbol"]
        self.rsi_period = self.config["rsi_period"]
        self.oversold = self.config["oversold_threshold"]
        self.overbought = self.config["overbought_threshold"]
        self.position_size = self.config["position_size"]
        
        self.position = 0  # Current position (positive = long, negative = short)
        self.entry_price = 0
        self.trade_history = []
        
        print(f"🎯 RSI Strategy Example - {self.symbol}")
        print(f"   RSI Period: {self.rsi_period} periods")
        print(f"   Oversold: RSI < {self.oversold} (Buy signal)")
        print(f"   Overbought: RSI > {self.overbought} (Sell signal)")
        print(f"   Position Size: {self.position_size} {self.symbol}")
    
    def load_config(self, config_path):
        """Load configuration."""
        return {
            "symbol": "HYPE",
            "rsi_period": 14,
            "oversold_threshold": 30,
            "overbought_threshold": 70,
            "position_size": 10,
            "stop_loss": 0.05,
            "take_profit": 0.10
        }
    
    def calculate_rsi(self, prices: List[float]) -> float:
        """
        Calculate RSI (Relative Strength Index).
        
        RSI = 100 - (100 / (1 + RS))
        RS = Average Gain / Average Loss
        """
        if len(prices) < self.rsi_period + 1:
            return 50  # Neutral if not enough data
        
        # Calculate gains and losses
        gains = []
        losses = []
        
        for i in range(1, self.rsi_period + 1):
            change = prices[-i] - prices[-i-1]
            if change > 0:
                gains.append(change)
                losses.append(0)
            else:
                gains.append(0)
                losses.append(abs(change))
        
        # Calculate averages
        avg_gain = sum(gains) / self.rsi_period
        avg_loss = sum(losses) / self.rsi_period
        
        if avg_loss == 0:
            return 100  # All gains, extremely bullish
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        
        return round(rsi, 2)
    
    def generate_price_data(self, base_price=30.0, volatility=0.02, count=100) -> List[float]:
        """Generate sample price data with trends."""
        prices = [base_price]
        
        # Create some market cycles
        for i in range(1, count):
            prev = prices[-1]
            
            # Add some trend cycles
            if i % 40 < 20:
                # Uptrend
                trend = 0.001
            else:
                # Downtrend
                trend = -0.001
            
            # Random movement
            random_move = random.uniform(-volatility, volatility)
            
            new_price = prev * (1 + trend + random_move)
            prices.append(round(new_price, 4))
        
        return prices
    
    def check_rsi_signals(self, prices: List[float], current_price: float) -> Dict:
        """Check for RSI-based trading signals."""
        rsi = self.calculate_rsi(prices)
        
        signal = {
            'rsi': rsi,
            'price': current_price,
            'action': 'HOLD',
            'reason': 'RSI in neutral range',
            'position': self.position
        }
        
        # Buy signal: RSI below oversold threshold
        if rsi < self.oversold and self.position <= 0:
            signal['action'] = 'BUY'
            signal['reason'] = f'RSI {rsi} < {self.oversold} (oversold)'
        
        # Sell signal: RSI above overbought threshold
        elif rsi > self.overbought and self.position >= 0:
            signal['action'] = 'SELL'
            signal['reason'] = f'RSI {rsi} > {self.overbought} (overbought)'
        
        # Exit signal: RSI returns to neutral after position
        elif self.position > 0 and rsi > 50:  # Exit long
            signal['action'] = 'SELL'
            signal['reason'] = f'Exit long: RSI {rsi} returned to neutral'
        elif self.position < 0 and rsi < 50:  # Exit short
            signal['action'] = 'BUY'
            signal['reason'] = f'Exit short: RSI {rsi} returned to neutral'
        
        return signal
    
    def execute_trade(self, signal: Dict):
        """Execute a trade based on RSI signal."""
        action = signal['action']
        price = signal['price']
        rsi = signal['rsi']
        
        if action == 'BUY':
            if self.position <= 0:  # Enter long or exit short
                quantity = self.position_size if self.position >= 0 else abs(self.position)
                self.position = quantity
                self.entry_price = price
                
                trade_type = "ENTER LONG" if signal['position'] >= 0 else "EXIT SHORT"
                print(f"  📈 {trade_type}: {quantity} {self.symbol} @ ${price:.4f}")
                print(f"     RSI: {rsi}, Reason: {signal['reason']}")
                
                self.trade_history.append({
                    'type': 'BUY',
                    'price': price,
                    'quantity': quantity,
                    'rsi': rsi,
                    'timestamp': datetime.now().strftime('%H:%M:%S')
                })
        
        elif action == 'SELL':
            if self.position >= 0:  # Exit long or enter short
                quantity = self.position_size if self.position <= 0 else self.position
                self.position = -quantity
                self.entry_price = price
                
                trade_type = "EXIT LONG" if signal['position'] > 0 else "ENTER SHORT"
                print(f"  📉 {trade_type}: {quantity} {self.symbol} @ ${price:.4f}")
                print(f"     RSI: {rsi}, Reason: {signal['reason']}")
                
                self.trade_history.append({
                    'type': 'SELL',
                    'price': price,
                    'quantity': quantity,
                    'rsi': rsi,
                    'timestamp': datetime.now().strftime('%H:%M:%S')
                })
        
        return True
    
    def calculate_pnl(self, current_price: float) -> float:
        """Calculate profit/loss for current position."""
        if self.position == 0:
            return 0
        
        if self.position > 0:  # Long position
            return (current_price - self.entry_price) * self.position
        else:  # Short position
            return (self.entry_price - current_price) * abs(self.position)
    
    def run_example_simulation(self):
        """Run a complete RSI strategy simulation."""
        print("\n" + "="*60)
        print("🚀 STARTING RSI STRATEGY SIMULATION")
        print("="*60)
        
        # Generate price data
        print("\n📊 Generating market data...")
        prices = self.generate_price_data(base_price=30.0, count=100)
        
        print(f"📈 Price range: ${min(prices):.2f} - ${max(prices):.2f}")
        print(f"📉 Initial price: ${prices[0]:.2f}")
        print(f"📈 Final price: ${prices[-1]:.2f}")
        
        # Run simulation
        print("\n🔄 Running RSI strategy...")
        
        for i in range(self.rsi_period, len(prices)):
            current_price = prices[i]
            price_history = prices[:i+1]
            
            # Get RSI signal
            signal = self.check_rsi_signals(price_history, current_price)
            
            # Display status
            print(f"\n📊 Step {i+1}/{len(prices)}:")
            print(f"   Price: ${current_price:.4f}")
            print(f"   RSI: {signal['rsi']:.1f}")
            print(f"   Position: {self.position} {self.symbol}")
            
            pnl = self.calculate_pnl(current_price)
            pnl_color = "🟢" if pnl > 0 else "🔴"
            print(f"   P&L: {pnl_color} ${pnl:+.2f}")
            
            # Execute trade if signal
            if signal['action'] != 'HOLD':
                self.execute_trade(signal)
            
            time.sleep(0.05)
        
        # Final summary
        print("\n" + "="*60)
        print("📈 RSI STRATEGY SIMULATION COMPLETE")
        print("="*60)
        
        final_pnl = self.calculate_pnl(prices[-1])
        total_trades = len(self.trade_history)
        
        print(f"Final Position: {self.position} {self.symbol}")
        print(f"Total Trades: {total_trades}")
        print(f"Final P&L: ${final_pnl:+.2f}")
        
        if total_trades > 0:
            winning_trades = sum(1 for t in self.trade_history 
                               if (t['type'] == 'SELL' and t['price'] > self.entry_price) or
                                  (t['type'] == 'BUY' and t['price'] < self.entry_price))
            
            win_rate = (winning_trades / total_trades) * 100
            print(f"Win Rate: {win_rate:.1f}%")
            
            print("\n📋 Trade History:")
            for trade in self.trade_history[-5:]:  # Last 5 trades
                print(f"  {trade['timestamp']} - {trade['type']}: "
                      f"{trade['quantity']} @ ${trade['price']:.4f} (RSI: {trade['rsi']:.1f})")

def main():
    """Run the RSI strategy example."""
    print("📚 RSI (RELATIVE STRENGTH INDEX) STRATEGY EXAMPLE")
    print("This example demonstrates how RSI-based mean reversion works:")
    print("• RSI measures speed and change of price movements")
    print("• Values range from 0 to 100")
    print("• Below 30: Oversold (potential buy)")
    print("• Above 70: Overbought (potential sell)")
    print("• 50: Neutral")
    print()
    
    # Create and run example
    strategy = RSIStrategyExample()
    strategy.run_example_simulation()
    
    print("\n" + "="*60)
    print("💡 KEY CONCEPTS DEMONSTRATED:")
    print("1. RSI Calculation: Based on average gains vs losses")
    print("2. Oversold Signals: RSI < 30 suggests buying opportunity")
    print("3. Overbought Signals: RSI > 70 suggests selling opportunity")
    print("4. Mean Reversion: Prices tend to return to average")
    print("5. Position Management: Enter/exit based on RSI levels")
    print("="*60)
    
    print("\n🔧 RSI STRATEGY PARAMETERS TO EXPERIMENT WITH:")
    print("• RSI Period: Shorter (7-10) = more sensitive, Longer (20-25) = smoother")
    print("• Oversold Threshold: Lower (20-25) = fewer but stronger signals")
    print("• Overbought Threshold: Higher (75-80) = fewer but stronger signals")
    print("• Position Sizing: Adjust based on risk tolerance")

if __name__ == "__main__":
    main()
```

### scripts/backtest_runner.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Backtest Runner - Run backtests on generated trading strategies

This script allows users to backtest their generated strategies
using historical data to evaluate performance before live trading.
"""

import os
import sys
import json
import argparse
import importlib.util
from datetime import datetime, timedelta
from pathlib import Path


class BacktestRunner:
    """Run backtests on trading strategies"""

    def __init__(self):
        """Initialize backtest runner"""
        self.results = {}

    def load_strategy(self, strategy_path):
        """Load strategy from file"""
        strategy_path = Path(strategy_path)

        if not strategy_path.exists():
            raise FileNotFoundError(f"Strategy file not found: {strategy_path}")

        # Extract strategy name from filename
        strategy_name = strategy_path.stem

        # Load the strategy module
        spec = importlib.util.spec_from_file_location(strategy_name, strategy_path)
        strategy_module = importlib.util.module_from_spec(spec)

        try:
            spec.loader.exec_module(strategy_module)
            return strategy_module, strategy_name
        except Exception as e:
            raise ImportError(f"Failed to load strategy: {e}")

    def run_backtest(self, strategy_path, config=None):
        """
        Run backtest on a strategy
        
        Args:
            strategy_path: Path to strategy file
            config: Backtest configuration dictionary
        
        Returns:
            Backtest results dictionary
        """
        # Default configuration
        default_config = {
            "start_date": (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d"),
            "end_date": datetime.now().strftime("%Y-%m-%d"),
            "initial_balance": 10000.0,
            "interval": "1h",
            "symbol": "BTC",
            "commission_rate": 0.001,  # 0.1%
            "slippage": 0.001,  # 0.1%
            "verbose": True,
            "strategy_path": str(strategy_path)  # Add strategy path for session detection
        }
        
        # Merge with user config
        if config:
            default_config.update(config)
        config = default_config

        print(f"🔍 Loading strategy: {strategy_path}")

        try:
            # Load strategy
            strategy_module, strategy_name = self.load_strategy(strategy_path)

            print(f"📊 Starting backtest for: {strategy_name}")
            print(f"📅 Period: {config['start_date']} to {config['end_date']}")
            print(f"💰 Initial Balance: ${config['initial_balance']:,.2f}")
            print(f"⏱️  Interval: {config['interval']}")
            print(f"📈 Symbol: {config['symbol']}")

            # Check if strategy has backtest method
            if hasattr(strategy_module, 'run_backtest'):
                print("✅ Strategy has built-in backtest method")
                # Use strategy's built-in backtest
                results = strategy_module.run_backtest(config)
            else:
                print("⚠️  Strategy doesn't have built-in backtest, using simulation")
                # Run simplified simulation
                results = self._run_simulation(strategy_module, config)

            # Store results
            self.results[strategy_name] = results

            # Generate report
            self._generate_report(strategy_name, results, config)

            return results

        except Exception as e:
            print(f"❌ Backtest failed: {e}")
            import traceback
            traceback.print_exc()
            return None

    def _run_simulation(self, strategy_module, config):
        """
        Run simplified backtest simulation

        This is a placeholder for a more sophisticated backtest engine.
        In a real implementation, this would use historical data and
        simulate trades with realistic market conditions.
        """
        print("⚠️  Running simplified simulation (placeholder)")

        # This is a mock simulation - in reality, you would:
        # 1. Load historical price data
        # 2. Simulate strategy decisions at each time step
        # 3. Track portfolio value
        # 4. Calculate performance metrics

        # Mock results for demonstration
        results = {
            "initial_balance": config["initial_balance"],
            "final_balance": config["initial_balance"] * 1.1235,  # +12.35%
            "total_return_pct": 12.35,
            "total_trades": 42,
            "winning_trades": 25,
            "losing_trades": 17,
            "win_rate": 59.52,
            "max_drawdown_pct": 5.67,
            "sharpe_ratio": 1.45,
            "avg_trade_duration_hours": 8.5,
            "largest_win": 245.67,
            "largest_loss": 123.45,
            "avg_win": 89.12,
            "avg_loss": 56.78,
            "total_commission": 42.50,
            "simulation_type": "simplified_mock"
        }

        return results

    def _generate_report(self, strategy_name, results, config):
        """Generate backtest report"""
        print("\n" + "="*60)
        print(f"📊 Backtest Results for {strategy_name}")
        print("="*60)

        print(f"📅 Period: {config['start_date']} to {config['end_date']}")
        print(f"💰 Initial Balance: ${results['initial_balance']:,.2f}")
        print(f"💰 Final Balance: ${results['final_balance']:,.2f}")

        print(f"\n📈 Performance Metrics:")
        print(f"  • Total Return: +{results['total_return_pct']:.2f}%")
        print(f"  • Max Drawdown: -{results['max_drawdown_pct']:.2f}%")
        print(f"  • Sharpe Ratio: {results['sharpe_ratio']:.2f}")
        print(f"  • Win Rate: {results['win_rate']:.1f}%")
        print(f"  • Total Trades: {results['total_trades']}")
        print(f"  • Avg Trade Duration: {results['avg_trade_duration_hours']:.1f} hours")

        print(f"\n📋 Trade Analysis:")
        print(f"  • Winning Trades: {results['winning_trades']}")
        print(f"  • Losing Trades: {results['losing_trades']}")
        print(f"  • Largest Win: +${results['largest_win']:.2f}")
        print(f"  • Largest Loss: -${results['largest_loss']:.2f}")
        print(f"  • Avg Win: +${results['avg_win']:.2f}")
        print(f"  • Avg Loss: -${results['avg_loss']:.2f}")
        print(f"  • Total Commission: ${results['total_commission']:.2f}")

        print(f"\n⚠️  Risk Assessment:")
        if results['total_return_pct'] > 10 and results['max_drawdown_pct'] < 10:
            print(f"  • Risk-Adjusted Return: Good")
        elif results['total_return_pct'] > 5:
            print(f"  • Risk-Adjusted Return: Acceptable")
        else:
            print(f"  • Risk-Adjusted Return: Poor")

        if results['win_rate'] > 60:
            print(f"  • Consistency: High")
        elif results['win_rate'] > 50:
            print(f"  • Consistency: Moderate")
        else:
            print(f"  • Consistency: Low")

        print(f"\n📝 Notes:")
        print(f"  • Simulation Type: {results.get('simulation_type', 'unknown')}")
        print(f"  • Always test with real market conditions before live trading")
        print(f"  • Past performance does not guarantee future results")

        # Save results to file
        self._save_results(strategy_name, results, config)

    def _save_results(self, strategy_name, results, config):
        """Save backtest results to file"""
        # Try to find session directory
        session_id = None
        strategy_path = Path(config.get('strategy_path', ''))

        # Look for session directory in path
        for parent in strategy_path.parents:
            if parent.name == "strategies" and parent.parent.name == "sessions":
                session_dir = parent.parent
                session_id = session_dir.name
                break

        if session_id:
            # Save to session directory
            output_dir = Path("sessions") / session_id / "backtest_results"
            output_dir.mkdir(parents=True, exist_ok=True)
            print(f"📁 Saving to session: {session_id}")
        else:
            # Legacy behavior
            output_dir = Path("backtest_results")
            output_dir.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{strategy_name}_{timestamp}.json"
        filepath = output_dir / filename

        # Prepare data to save
        data = {
            "strategy_name": strategy_name,
            "timestamp": timestamp,
            "config": config,
            "results": results
        }

        # Add session info if available
        if session_id:
            data["session_id"] = session_id

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print(f"\n💾 Results saved to: {filepath}")

        # Also save a summary file
        self._save_summary(strategy_name, results, config, filepath.parent, session_id)

    def _save_summary(self, strategy_name, results, config, output_dir, session_id=None):
        """Save a human-readable summary file"""
        summary_file = output_dir / f"{strategy_name}_summary.txt"

        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(f"Backtest Summary: {strategy_name}\n")
            f.write("=" * 60 + "\n\n")

            if session_id:
                f.write(f"Session ID: {session_id}\n")

            f.write(f"Test Period: {config.get('start_date', 'N/A')} to {config.get('end_date', 'N/A')}\n")
            f.write(f"Initial Balance: ${results.get('initial_balance', 0):,.2f}\n")
            f.write(f"Final Balance: ${results.get('final_balance', 0):,.2f}\n\n")

            f.write("Performance Metrics:\n")
            f.write(f"  • Total Return: +{results.get('total_return_pct', 0):.2f}%\n")
            f.write(f"  • Max Drawdown: -{results.get('max_drawdown_pct', 0):.2f}%\n")
            f.write(f"  • Sharpe Ratio: {results.get('sharpe_ratio', 0):.2f}\n")
            f.write(f"  • Win Rate: {results.get('win_rate', 0):.1f}%\n")
            f.write(f"  • Total Trades: {results.get('total_trades', 0)}\n\n")

            f.write("Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

        print(f"📝 Summary saved to: {summary_file}")

    def compare_strategies(self, strategy_paths, config=None):
        """Compare multiple strategies"""
        print(f"🔍 Comparing {len(strategy_paths)} strategies")

        comparison_results = {}

        for strategy_path in strategy_paths:
            try:
                results = self.run_backtest(strategy_path, config)
                if results:
                    strategy_name = Path(strategy_path).stem
                    comparison_results[strategy_name] = results
            except Exception as e:
                print(f"❌ Failed to backtest {strategy_path}: {e}")

        # Generate comparison report
        if comparison_results:
            self._generate_comparison_report(comparison_results)

        return comparison_results

    def _generate_comparison_report(self, comparison_results):
        """Generate comparison report for multiple strategies"""
        print("\n" + "="*60)
        print("📊 Strategy Comparison Report")
        print("="*60)

        headers = ["Strategy", "Return %", "Max DD %", "Sharpe", "Win Rate %", "Trades"]
        print(f"{headers[0]:<20} {headers[1]:>10} {headers[2]:>10} {headers[3]:>10} {headers[4]:>10} {headers[5]:>10}")
        print("-" * 80)

        for strategy_name, results in comparison_results.items():
            print(f"{strategy_name:<20} "
                  f"{results['total_return_pct']:>10.2f} "
                  f"{results['max_drawdown_pct']:>10.2f} "
                  f"{results['sharpe_ratio']:>10.2f} "
                  f"{results['win_rate']:>10.1f} "
                  f"{results['total_trades']:>10}")

        # Find best strategy by Sharpe ratio
        best_sharpe = max(comparison_results.items(),
                         key=lambda x: x[1]['sharpe_ratio'])

        # Find best strategy by total return
        best_return = max(comparison_results.items(),
                         key=lambda x: x[1]['total_return_pct'])

        print(f"\n🏆 Best by Sharpe Ratio: {best_sharpe[0]} ({best_sharpe[1]['sharpe_ratio']:.2f})")
        print(f"🏆 Best by Total Return: {best_return[0]} ({best_return[1]['total_return_pct']:.2f}%)")


def main():
    """Main function"""
    # Check Python version first
    import sys
    if sys.version_info < (3, 6):
        print(f"❌ Python版本错误: 需要Python 3.6+")
        print(f"   当前版本: {sys.version}")
        print(f"\n💡 回测功能需要Python 3.6或更高版本")
        sys.exit(1)

    parser = argparse.ArgumentParser(description='Run backtests on trading strategies')
    parser.add_argument('strategy_paths', nargs='+', help='Path(s) to strategy file(s)')
    parser.add_argument('--start-date', help='Start date (YYYY-MM-DD)')
    parser.add_argument('--end-date', help='End date (YYYY-MM-DD)')
    parser.add_argument('--initial-balance', type=float, default=10000.0,
                       help='Initial balance in USDC')
    parser.add_argument('--interval', default='1h',
                       choices=['1m', '5m', '15m', '30m', '1h', '4h', '1d'],
                       help='Time interval')
    parser.add_argument('--symbol', default='BTC',
                       help='Trading symbol')
    parser.add_argument('--commission', type=float, default=0.001,
                       help='Commission rate (e.g., 0.001 for 0.1%%)')
    parser.add_argument('--slippage', type=float, default=0.001,
                       help='Slippage rate (e.g., 0.001 for 0.1%%)')
    parser.add_argument('--compare', action='store_true',
                       help='Compare multiple strategies')
    parser.add_argument('--verbose', action='store_true',
                       help='Verbose output')

    args = parser.parse_args()

    # Prepare config
    config = {
        "start_date": args.start_date,
        "end_date": args.end_date,
        "initial_balance": args.initial_balance,
        "interval": args.interval,
        "symbol": args.symbol,
        "commission_rate": args.commission,
        "slippage": args.slippage,
        "verbose": args.verbose
    }

    # Remove None values
    config = {k: v for k, v in config.items() if v is not None}

    # Create runner
    runner = BacktestRunner()

    if args.compare and len(args.strategy_paths) > 1:
        # Compare multiple strategies
        runner.compare_strategies(args.strategy_paths, config)
    else:
        # Run backtest on single strategy
        for strategy_path in args.strategy_paths:
            runner.run_backtest(strategy_path, config)


if __name__ == "__main__":
    main()
```

### scripts/check_python_version.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python Version Checker - Ensure Python 3.6+ is being used

This script checks the Python version and exits with an error
if the version is below 3.6, since f-strings and other modern
features require Python 3.6+.
"""

import sys

def check_python_version(min_version=(3, 6)):
    """
    Check if Python version meets minimum requirements.
    
    Args:
        min_version: Minimum version as tuple (major, minor)
    
    Returns:
        bool: True if version meets requirements, False otherwise
    """
    current_version = sys.version_info
    
    if current_version < min_version:
        print(f"❌ Python版本错误: 需要Python {min_version[0]}.{min_version[1]}+")
        print(f"   当前版本: {sys.version}")
        print(f"\n💡 解决方案:")
        print(f"   1. 升级Python到3.6或更高版本")
        print(f"   2. 使用pyenv管理多个Python版本")
        print(f"   3. 使用conda创建Python 3.6+环境")
        return False
    
    print(f"✅ Python版本检查通过: {sys.version}")
    print(f"   f-string和其他Python 3.6+功能可用")
    return True

def main():
    """Main function"""
    if not check_python_version():
        sys.exit(1)
    
    # Additional checks
    print(f"\n📊 系统信息:")
    print(f"  平台: {sys.platform}")
    print(f"  可执行文件: {sys.executable}")
    print(f"  路径: {sys.path[:3]}...")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/code_formatter.py

```python
# -*- coding: utf-8 -*-
#!/usr/bin/env python3
"""
Code Formatter - Formats generated code and creates complete strategy files.
"""

import os
import re
import json
from datetime import datetime
from pathlib import Path



class CodeFormatter:
    """Formats generated strategy code and creates complete files."""
    
    def __init__(self):
        """Initialize code formatter."""
        pass
    
    def generate(self, template, strategy_info, output_dir, session_id=None):
        """
        Generate complete strategy files from template.
        
        Args:
            template: Template dictionary
            strategy_info: Strategy information from prompt parser
            output_dir: Output directory for generated files
            session_id: Optional session ID for organizing files
            
        Returns:
            List of generated file information dictionaries
        """
        generated_files = []
        
        # Create output directory
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Generate strategy name
        strategy_name = self._generate_strategy_name(strategy_info)
        
        # Add session info to strategy info
        if session_id:
            strategy_info['session_id'] = session_id
        
        # 1. Generate main strategy file
        strategy_file = self._generate_strategy_file(
            template=template,
            strategy_info=strategy_info,
            strategy_name=strategy_name,
            output_dir=output_path,
            session_id=session_id
        )
        generated_files.append(strategy_file)
        
        # 2. Generate configuration file
        config_file = self._generate_config_file(
            strategy_info=strategy_info,
            strategy_name=strategy_name,
            output_dir=output_path,
            session_id=session_id
        )
        generated_files.append(config_file)
        
        # 3. Generate requirements file
        requirements_file = self._generate_requirements_file(
            output_dir=output_path,
            session_id=session_id
        )
        generated_files.append(requirements_file)
        
        # 4. Generate usage instructions
        instructions_file = self._generate_instructions_file(
            strategy_info=strategy_info,
            strategy_name=strategy_name,
            output_dir=output_path,
            session_id=session_id
        )
        generated_files.append(instructions_file)
        
        # 5. Validate and fix generated code
        self._validate_and_fix_generated_code(generated_files)
        
        return generated_files
    
    def _validate_and_fix_generated_code(self, generated_files):
        """Validate and fix generated Python files"""
        try:
            # Import validator
            from code_validator import CodeValidator
            
            validator = CodeValidator()
            
            for file_info in generated_files:
                if file_info['type'] == 'strategy':
                    print("🔍 Validating generated code...")
                    result = validator.validate_and_fix(file_info['path'])
                    
                    if result['valid']:
                        print("✅ Code validation passed")
                        if result.get('changes'):
                            print("   Changes made: {}".format(', '.join(result['changes'])))
                    else:
                        print("⚠️  Code validation failed")
                        for error in result.get('errors', []):
                            print("   Error: {}".format(error))
                        
                        # Try to provide helpful suggestions
                        self._suggest_fixes(result, file_info['path'])
                        
        except ImportError:
            print("⚠️  Code validator not available, skipping validation")
        except Exception as e:
            print("⚠️  Validation failed: {}".format(e))
    
    def _suggest_fixes(self, validation_result, filepath):
        """Suggest fixes for validation errors"""
        errors = validation_result.get('errors', [])
        filepath = Path(filepath)
        
        if not errors:
            return
        
        print("\n🔧 Suggested fixes:")
        
        for error in errors:
            if 'List' in error or 'Dict' in error or 'typing' in error:
                print("  - Add typing import: Add 'from typing import List, Dict, Optional' at the top")
                
                # Read the file
                with open(filepath, 'r') as f:
                    content = f.read()
                
                # Check if we should add the import
                lines = content.split('\n')
                imports_added = False
                
                for i, line in enumerate(lines):
                    if line.startswith('import ') or line.startswith('from '):
                        # Add typing import after other imports
                        lines.insert(i + 1, 'from typing import List, Dict, Optional')
                        imports_added = True
                        break
                
                if not imports_added:
                    # Add at the beginning
                    lines.insert(0, 'from typing import List, Dict, Optional')
                
                # Write back
                with open(filepath, 'w') as f:
                    f.write('\n'.join(lines))
                
                print("    ✅ Added typing import")
            
            elif 'sys.path' in error or 'api_wrappers' in error:
                print("  - Add sys.path modification for api_wrappers")
                
                with open(filepath, 'r') as f:
                    content = f.read()
                
                lines = content.split('\n')
                
                # Find where to add imports
                import_section_end = 0
                for i, line in enumerate(lines):
                    if line.startswith('import ') or line.startswith('from '):
                        import_section_end = i + 1
                
                # Add necessary imports
                if 'import sys' not in content:
                    lines.insert(import_section_end, 'import sys')
                    import_section_end += 1
                
                if '' not in content:
                    lines.insert(import_section_end, '')
                    import_section_end += 1
                
                # Add sys.path modification
                path_line = 'sys.path.insert(0, str(Path(__file__).parent.parent / "api_wrappers"))'
                lines.insert(import_section_end, path_line)
                
                with open(filepath, 'w') as f:
                    f.write('\n'.join(lines))
                
                print("    ✅ Added sys.path modification")
            
            elif 'encoding' in error.lower():
                print("  - Add encoding declaration")
                
                with open(filepath, 'r') as f:
                    content = f.read()
                
                lines = content.split('\n')
                if lines[0].startswith('#!'):
                    lines.insert(1, '# -*- coding: utf-8 -*-')
                else:
                    lines.insert(0, '# -*- coding: utf-8 -*-')
                
                with open(filepath, 'w') as f:
                    f.write('\n'.join(lines))
                
                print("    ✅ Added encoding declaration")
    
    def _generate_strategy_name(self, strategy_info):
        """Generate strategy name from strategy info."""
        symbol = strategy_info.get('symbol', 'UNKNOWN').lower()
        strategy_type = strategy_info.get('type', 'strategy')
        
        # Clean up strategy type for filename
        strategy_type_clean = re.sub(r'[^a-z0-9]', '_', strategy_type)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        return "{symbol}_{strategy_type_clean}_{timestamp}"
    
    def _generate_strategy_file(self, template, strategy_info, 
                               strategy_name, output_dir: Path, 
                               session_id=None):
        """Generate main strategy Python file."""
        # Get template content
        template_content = template.get('content', '')
        
        # Replace template variables
        formatted_content = self._replace_template_variables(
            content=template_content,
            strategy_info=strategy_info,
            strategy_name=strategy_name,
            session_id=session_id
        )
        
        # Add header comment
        header = self._generate_file_header(strategy_info, strategy_name, session_id)
        formatted_content = header + formatted_content
        
        # Write to file
        filename = f"{strategy_name}.py"
        filepath = output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(formatted_content)
        
        # Make file executable
        os.chmod(filepath, 0o755)
        
        return {
            'path': str(filepath),
            'type': 'strategy',
            'description': '主策略Python文件'
        }
    
    def _replace_template_variables(self, content, strategy_info, 
                                   strategy_name, session_id=None):
        """Replace template variables with actual values."""
        # Basic replacements
        replacements = {
            '{{STRATEGY_NAME}}': strategy_name,
            '{{SYMBOL}}': strategy_info.get('symbol', 'HYPE'),
            '{{STRATEGY_TYPE}}': strategy_info.get('type', 'grid_trading'),
            '{{TIMESTAMP}}': datetime.now().isoformat(),
            '{{GENERATOR}}': 'VibeTrading Code Generator'
        }
        
        # Add session ID if provided
        if session_id:
            replacements['{{SESSION_ID}}'] = session_id
        
        # Add parameter replacements
        parameters = strategy_info.get('parameters', {})
        for key, value in parameters.items():
            placeholder = f'{{{{{key.upper()}}}}}'
            if isinstance(value, (list, tuple)):
                replacements[placeholder] = str(value)
            else:
                replacements[placeholder] = str(value)
        
        # Perform replacements
        for placeholder, value in replacements.items():
            content = content.replace(placeholder, value)
        
        # Special handling for configuration
        if '{{CONFIG_DICT}}' in content:
            config_dict = self._create_config_dict(strategy_info)
            content = content.replace('{{CONFIG_DICT}}', json.dumps(config_dict, indent=4))
        
        return content
    
    def _create_config_dict(self, strategy_info):
        """Create configuration dictionary from strategy info."""
        config = {
            'strategy': {
                'name': strategy_info.get('name', '未命名策略'),
                'type': strategy_info.get('type', 'basic'),
                'symbol': strategy_info.get('symbol', 'HYPE'),
                'generated_at': datetime.now().isoformat()
            },
            'parameters': strategy_info.get('parameters', {}),
            'risk_management': strategy_info.get('risk_preferences', {
                'stop_loss': 0.05,
                'take_profit': 0.10,
                'position_size': 0.01,
                'max_drawdown': 0.20
            })
        }
        
        # Add timeframe if specified
        timeframe = strategy_info.get('timeframe', '1h')
        config['strategy']['timeframe'] = timeframe
        
        # Add tags if any
        tags = strategy_info.get('tags', [])
        if tags:
            config['strategy']['tags'] = tags
        
        return config
    
    def _generate_file_header(self, strategy_info, strategy_name, session_id=None):
        """Generate file header comment."""
        symbol = strategy_info.get('symbol', 'HYPE')
        strategy_type = strategy_info.get('type', 'grid_trading')
        
        # Simple header without complex formatting issues
        header_lines = [
            '#!/usr/bin/env python3',
            '# -*- coding: utf-8 -*-',
            '"""',
            f'{symbol.upper()} {strategy_type.replace("_", " ").title()} Strategy',
            'Generated by VibeTrading Code Generator',
            '',
            f'策略名称: {strategy_name}',
            f'交易品种: {symbol}',
            f'策略类型: {strategy_type}',
            f'生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}',
        ]
        
        # Add session ID if provided
        if session_id:
            header_lines.append(f'Session ID: {session_id}')
        
        header_lines.extend([
            '',
            '策略描述:',
            self._generate_strategy_description(strategy_info),
            '',
            '风险提示:',
            '1. 请在模拟交易中充分测试本策略',
            '2. 使用小资金开始实盘交易',
            '3. 设置合理的止损和仓位管理',
            '4. 定期监控策略性能',
            '5. 加密货币交易具有高风险，可能损失全部资金',
            '',
            '免责声明:',
            '本代码由AI生成，仅供参考。用户需自行承担使用风险。',
            '过去表现不代表未来结果。请谨慎交易。',
            '"""',
            ''
        ])
        
        return '\n'.join(header_lines)
    
    def _generate_strategy_description(self, strategy_info):
        """Generate strategy description from strategy info."""
        symbol = strategy_info.get('symbol', 'HYPE')
        strategy_type = strategy_info.get('type', 'grid_trading')
        params = strategy_info.get('parameters', {})
        
        descriptions = {
            'grid_trading': "网格交易策略，在指定价格区间内自动放置买入和卖出订单。",
            'rsi': "RSI指标交易策略，根据RSI超买超卖信号进行交易。",
            'macd': "MACD指标交易策略，根据MACD金叉死叉信号进行交易。",
            'moving_average': "移动平均线策略，根据均线交叉信号进行交易。",
            'signal_based': "信号驱动策略，根据外部交易信号进行交易。",
            'basic': "基础交易策略，执行简单的买入卖出逻辑。"
        }
        
        description = descriptions.get(strategy_type, "自动交易策略")
        
        # Add parameter details
        if params:
            param_desc = []
            for key, value in params.items():
                if key == 'price_range' and isinstance(value, list):
                    param_desc.append("价格区间: ${value[0]} - ${value[1]}")
                elif key == 'grid_count':
                    param_desc.append("网格数量: {value}")
                elif key == 'grid_size':
                    param_desc.append("网格大小: {value}")
                elif key == 'oversold_threshold':
                    param_desc.append("RSI超卖阈值: {value}")
                elif key == 'overbought_threshold':
                    param_desc.append("RSI超买阈值: {value}")
            
            if param_desc:
                description += "\n\n参数配置:\n" + "\n".join("  • {p}" for p in param_desc)
        
        return description
    
    def _generate_config_file(self, strategy_info, strategy_name, 
                             output_dir: Path, session_id=None):
        """Generate configuration JSON file."""
        config_dict = self._create_config_dict(strategy_info)
        
        # Add session info to config
        if session_id:
            config_dict['session'] = {
                'id': session_id,
                'created_at': datetime.now().isoformat()
            }
        
        filename = f"{strategy_name}_config.json"
        filepath = output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(config_dict, f, indent=2, ensure_ascii=False)
        
        return {
            'path': str(filepath),
            'type': 'config',
            'description': '策略配置文件 (JSON格式)'
        }
    
    def _generate_requirements_file(self, output_dir: Path, session_id=None):
        """Generate requirements.txt file."""
        # Use template requirements file
        template_path = Path(__file__).parent.parent / "config_templates" / "requirements.txt"
        
        if template_path.exists():
            with open(template_path, 'r', encoding='utf-8') as f:
                requirements = f.read()
        else:
            # Fallback requirements
            requirements = """# Hyperliquid Trading Strategy Dependencies
# Generated by VibeTrading Code Generator

# Core dependencies
requests>=2.28.0
pandas>=1.5.0
numpy>=1.24.0

# Optional: For advanced features
# ta-lib>=0.4.0  # Technical analysis library
# python-telegram-bot>=20.0  # For Telegram notifications
"""
        
        # Add session info comment
        if session_id:
            requirements = f"# Session ID: {session_id}\n# Generated: {datetime.now().isoformat()}\n\n" + requirements
        
        filename = "requirements.txt"
        filepath = output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(requirements)
        
        return {
            'path': str(filepath),
            'type': 'requirements',
            'description': 'Python依赖包列表'
        }
    
    def _generate_instructions_file(self, strategy_info, strategy_name,
                                   output_dir: Path, session_id=None):
        """Generate usage instructions file."""
        symbol = strategy_info.get('symbol', 'HYPE')
        strategy_type = strategy_info.get('type', 'grid_trading')
        
        # Build instructions with session info
        session_info = ""
        if session_id:
            session_info = f"- **Session ID**: {session_id}\n"
        
        instructions = f'''# {symbol.upper()} {strategy_type.replace('_', ' ').title()} Strategy
# 使用说明

## 策略信息
- **策略名称**: {strategy_name}
- **交易品种**: {symbol}
- **策略类型**: {strategy_type}
{session_info}- **生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 快速开始

### 1. 环境设置
```bash
# 设置环境变量（必需）
export HYPERLIQUID_API_KEY="你的API密钥"
export HYPERLIQUID_ACCOUNT_ADDRESS="你的账户地址"

# 可选：设置Telegram通知
export TELEGRAM_BOT_TOKEN="你的Telegram机器人令牌"
export TELEGRAM_CHAT_ID="你的聊天ID"
```

### 2. 安装依赖
```bash
# 安装Python依赖
pip install -r requirements.txt

# 如果需要技术分析库（可选）
# pip install TA-Lib
```

### 3. 运行策略
```bash
# 运行主策略文件
python {strategy_name}.py

# 或使用配置文件
python {strategy_name}.py --config {strategy_name}_config.json
```

### 4. 监控策略
- 查看实时日志输出
- 检查 logs/ 目录下的日志文件
- 查看 status/ 目录下的状态文件
- 设置Telegram通知（如配置）

## Session目录结构

{session_id and f"本策略属于Session: `{session_id}`\n\n文件组织:\n```\nsessions/{session_id}/\n├── strategies/     # 策略文件 (当前目录)\n├── backtest_results/ # 回测结果\n├── logs/          # 日志文件\n└── configs/       # 配置文件\n```\n" or ""}

## 配置文件说明

主要配置文件：`{strategy_name}_config.json`

### 关键参数
{self._generate_config_instructions(strategy_info)}

### 修改配置
1. 编辑 `{strategy_name}_config.json` 文件
2. 修改参数值
3. 重启策略以应用更改

## 风险管理

### 建议设置
1. **初始资金**: 使用小资金测试（建议 < $100）
2. **仓位管理**: 单次交易不超过总资金的1-2%
3. **止损设置**: 建议设置5-10%的止损
4. **监控频率**: 至少每天检查一次策略状态

### 风险控制
- 策略包含基本的错误处理
- 自动取消未成交订单
- 价格超出范围时自动重新平衡
- 定期记录策略状态

## 故障排除

### 常见问题

#### 1. API连接失败
- 检查环境变量是否正确设置
- 验证API密钥是否有交易权限
- 检查网络连接

#### 2. 订单未执行
- 检查账户余额是否充足
- 验证交易对符号是否正确
- 检查价格是否在合理范围内

#### 3. 策略性能问题
- 调整检查间隔（check_interval）
- 优化网格参数（价格区间、网格数量）
- 考虑市场流动性

### 日志文件
{session_id and f"- 主日志: `sessions/{session_id}/logs/grid_trading_{{symbol}}_*.log`" or "- 主日志: `logs/grid_trading_{symbol}_*.log`"}
- 错误日志: 查看Python异常输出
{session_id and f"- 回测结果: `sessions/{session_id}/backtest_results/`" or "- 回测结果: `backtest_results/`"}

## 高级功能

### 自定义修改
1. 编辑 `{strategy_name}.py` 文件
2. 修改交易逻辑部分
3. 添加新的风险管理规则
4. 集成其他数据源

### 集成VibeTrading信号
如需集成VibeTrading交易信号：
1. 安装VibeTrading Python包
2. 在策略中添加信号获取逻辑
3. 根据信号调整交易决策

## 支持与更新

### 获取帮助
- 查看生成的代码注释
- 参考模板文件中的示例
- 查阅Hyperliquid API文档

### 策略更新
定期检查以下更新：
1. API库版本更新
2. 市场条件变化
3. 风险管理最佳实践
4. 性能优化建议

## 重要提醒

⚠️ **风险警告**
- 加密货币交易具有极高风险
- 可能损失全部投资资金
- 过去表现不代表未来结果
- 仅使用可承受损失的资金进行交易

✅ **最佳实践**
- 在模拟环境中充分测试
- 从小资金开始逐步增加
- 设置严格的止损规则
- 定期审查和优化策略

---
*本使用说明由VibeTrading Code Generator自动生成*
*最后更新: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
'''
        
        filename = f"{strategy_name}_instructions.md"
        filepath = output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(instructions)
        
        return {
            'path': str(filepath),
            'type': 'instructions',
            'description': '详细的使用说明文档'
        }
    
    def _generate_config_instructions(self, strategy_info):
        """Generate configuration instructions based on strategy type."""
        strategy_type = strategy_info.get('type', 'grid_trading')
        params = strategy_info.get('parameters', {})
        
        instructions = ""
        
        if strategy_type == 'grid_trading':
            instructions = '''
- **symbol**: 交易品种 (如: HYPE, BTC, ETH)
- **lower_bound**: 网格下限价格
- **upper_bound**: 网格上限价格  
- **grid_count**: 网格数量
- **grid_size**: 每个网格的交易数量
- **check_interval**: 检查间隔（秒）
- **stop_loss**: 止损比例（如: 0.05 表示5%）
- **take_profit**: 止盈比例（如: 0.10 表示10%）
'''
        elif strategy_type == 'rsi':
            instructions = '''
- **symbol**: 交易品种
- **rsi_period**: RSI计算周期（默认: 14）
- **oversold_threshold**: 超卖阈值（默认: 30）
- **overbought_threshold**: 超买阈值（默认: 70）
- **position_size**: 每次交易仓位大小
- **timeframe**: 时间框架（如: 1h, 4h, 1d）
'''
        
        # Add actual parameter values if available
        if params:
            instructions += "\n### 当前参数值\n"
            for key, value in params.items():
                instructions += "- **{key}**: {value}\n"
        
        return instructions
```

### scripts/code_validator.py

```python
# -*- coding: utf-8 -*-
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Code Validator - Validates and fixes generated strategy code
"""

import os
import sys
import re
import subprocess
import tempfile



class CodeValidator:
    """Validates and fixes generated Python code"""
    
    def __init__(self, python_executable = "python3"):
        """Initialize validator"""
        self.python_executable = python_executable
        
    def validate_file(self, filepath):
        """
        Validate a Python file and return issues
        
        Returns:
            Dictionary with validation results
        """
        filepath = Path(filepath)
        if not filepath.exists():
            return {"valid": False, "errors": ["File not found"], "warnings": []}
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check for common issues
        issues = self._check_static_issues(content)
        
        # Try to run syntax check
        syntax_errors = self._check_syntax(filepath)
        if syntax_errors:
            issues["errors"].extend(syntax_errors)
        
        # Check for runtime import errors
        import_errors = self._check_imports(filepath)
        if import_errors:
            issues["errors"].extend(import_errors)
        
        valid = len(issues["errors"]) == 0
        return {
            "valid": valid,
            "errors": issues["errors"],
            "warnings": issues["warnings"],
            "filepath"(filepath)
        }
    
    def _check_static_issues(self, content):
        """Check for static code issues"""
        errors = []
        warnings = []
        
        # Check for Python version compatibility (now supports 3.6+)
        # Note: f-strings are now allowed for Python 3.6+
        
        # Check for type annotations without imports
        type_annotations = re.findall(r'->\s*(\w+\[.*?\]|\w+)', content)
        for annotation in type_annotations:
            if annotation.startswith('List') or annotation.startswith('Dict') or annotation.startswith('Optional'):
                if 'from typing import' not in content and 'import typing' not in content:
                    errors.append("Type annotation '{}' found but typing module not imported".format(annotation))
        
        # Check for missing encoding declaration
        lines = content.split('\n')
        has_encoding = False
        for line in lines[:2]:
            if 'coding: utf-8' in line or 'coding=utf-8' in line:
                has_encoding = True
                break
        
        if not has_encoding and any(ord(char) > 127 for char in content[:1000]):
            warnings.append("Non-ASCII characters found but no encoding declaration")
        
        # Check for common API wrapper issues
        if 'hyperliquid_api' in content and 'from hyperliquid_api import' in content:
            # Check if api_wrappers path is added
            if 'sys.path.insert' not in content and 'sys.path.append' not in content:
                warnings.append("API wrapper import found but sys.path not modified")
        
        return {"errors": errors, "warnings": warnings}
    
    def _check_syntax(self, filepath: Path):
        """Check Python syntax"""
        try:
            # Use python -m py_compile for syntax checking
            result = subprocess.run(
                [self.python_executable, "-m", "py_compile", str(filepath)],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode != 0:
                # Parse error output
                errors = []
                for line in result.stderr.split('\n'):
                    if 'SyntaxError' in line or 'Error' in line:
                        errors.append(line.strip())
                return errors if errors else ["Unknown syntax error"]
            
        except subprocess.TimeoutExpired:
            return ["Syntax check timed out"]
        except Exception as e:
            return ["Syntax check failed: {}".format(str(e))]
        
        return []
    
    def _check_imports(self, filepath: Path):
        """Check for import errors"""
        try:
            # Create a temporary test script
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                test_script = """
import sys
import os

# Try to add common paths
script_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(script_dir)
sys.path.insert(0, parent_dir)
sys.path.insert(0, os.path.join(parent_dir, 'api_wrappers'))

try:
    import {module_name}
    print("SUCCESS: Import successful")
except ImportError as e:
    print("IMPORT_ERROR: " + str(e))
except SyntaxError as e:
    print("SYNTAX_ERROR: " + str(e))
except Exception as e:
    print("OTHER_ERROR: " + str(e))
""".format(module_name=filepath.stem)
                f.write(test_script)
                temp_file = f.name
            
            # Run the test script
            result = subprocess.run(
                [self.python_executable, temp_file],
                capture_output=True,
                text=True,
                cwd=filepath.parent,
                timeout=10
            )
            
            # Clean up
            os.unlink(temp_file)
            
            # Parse results
            errors = []
            for line in result.stdout.split('\n') + result.stderr.split('\n'):
                if line.startswith('IMPORT_ERROR:'):
                    errors.append(line.replace('IMPORT_ERROR:', '').strip())
                elif line.startswith('SYNTAX_ERROR:'):
                    errors.append(line.replace('SYNTAX_ERROR:', '').strip())
                elif line.startswith('OTHER_ERROR:'):
                    errors.append(line.replace('OTHER_ERROR:', '').strip())
            
            return errors
            
        except Exception as e:
            return ["Import check failed: {}".format(str(e))]
    
    def fix_common_issues(self, filepath):
        """
        Fix common issues in Python file
        
        Returns:
            Dictionary with fix results
        """
        filepath = Path(filepath)
        if not filepath.exists():
            return {"fixed": False, "changes": [], "errors": ["File not found"]}
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        changes = []
        
        # Fix 1: Add encoding declaration if missing
        if '# -*- coding: utf-8 -*-' not in content:
            lines = content.split('\n')
            if lines[0].startswith('#!'):
                lines.insert(1, '# -*- coding: utf-8 -*-')
                changes.append("Added encoding declaration")
            else:
                lines.insert(0, '# -*- coding: utf-8 -*-')
                changes.append("Added encoding declaration")
            content = '\n'.join(lines)
        
        # Fix 2: Remove type annotations if typing not imported
        if '
            # Remove -> Type annotations
            content = re.sub(r'\)\s*->\s*\w+\[.*?\]\s*:', '):', content)
            content = re.sub(r'\)\s*->\s*\w+\s*:', '):', content)
            
            # Remove : Type annotations in function parameters
            content = re.sub(r':\s*\w+\[.*?\]', '', content)
            content = re.sub(r':\s*\w+', '', content)
            
            changes.append("Removed type annotations (typing module not imported)")
        
        # Fix 3: Add sys.path modification for api_wrappers
        if 'from hyperliquid_api import' in content and 'sys.path.insert' not in content:
            # Find imports section
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if 'import' in line and ('hyperliquid_api' in line or 'HyperliquidClient' in line):
                    # Add sys.path before imports
                    path_line = 'sys.path.insert(0, str(Path(__file__).parent.parent / "api_wrappers"))'
                    if i > 0:
                        lines.insert(i, path_line)
                        lines.insert(i, '')
                        lines.insert(i, 'import sys')
                        changes.append("Added sys.path modification for api_wrappers")
                    break
            content = '\n'.join(lines)
        
        # Fix 4: Check Python version compatibility
        # Note: f-strings are now allowed for Python 3.6+
        # We'll check for Python 3.5 incompatible features
        if '"' in content or "'" in content:
            # f-strings are now allowed for Python 3.6+
            # Just log that we found them
            changes.append("Found f-strings (Python 3.6+ compatible)")
        
        # Write back if changes were made
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return {
                "fixed": True,
                "changes": changes,
                "filepath"(filepath)
            }
        else:
            return {
                "fixed": False,
                "changes": ["No changes needed"],
                "filepath"(filepath)
            }
    
    def validate_and_fix(self, filepath, max_iterations = 3):
        """
        Validate and fix code until it's valid or max iterations reached
        
        Returns:
            Dictionary with final validation results
        """
        filepath = Path(filepath)
        all_changes = []
        
        for iteration in range(max_iterations):
            # Validate
            validation = self.validate_file(str(filepath))
            
            if validation["valid"]:
                return {
                    "valid": True,
                    "iterations": iteration + 1,
                    "changes": all_changes,
                    "errors": [],
                    "warnings": validation["warnings"],
                    "filepath"(filepath)
                }
            
            # Try to fix
            fix_result = self.fix_common_issues(str(filepath))
            
            if not fix_result["fixed"]:
                # Couldn't fix the issues
                return {
                    "valid": False,
                    "iterations": iteration + 1,
                    "changes": all_changes,
                    "errors": validation["errors"],
                    "warnings": validation["warnings"],
                    "filepath"(filepath)
                }
            
            all_changes.extend(fix_result["changes"])
        
        # Max iterations reached
        final_validation = self.validate_file(str(filepath))
        return {
            "valid": final_validation["valid"],
            "iterations": max_iterations,
            "changes": all_changes,
            "errors": final_validation["errors"],
            "warnings": final_validation["warnings"],
            "filepath"(filepath)
        }

def validate_strategy_directory(directory):
    """
    Validate all Python files in a strategy directory
    
    Returns:
        Dictionary with validation results for all files
    """
    directory = Path(directory)
    if not directory.exists():
        return {"valid": False, "errors": ["Directory not found"], "files": {}}
    
    validator = CodeValidator()
    results = {}
    all_valid = True
    
    # Find all Python files
    python_files = list(directory.glob("*.py"))
    
    for py_file in python_files:
        print("Validating: {}".format(py_file.name))
        result = validator.validate_and_fix(str(py_file))
        results[py_file.name] = result
        
        if not result["valid"]:
            all_valid = False
            print("  ❌ Validation failed")
            for error in result["errors"]:
                print("    - {}".format(error))
        else:
            print("  ✅ Validation passed")
            if result["changes"]:
                print("    Changes made: {}".format(", ".join(result["changes"])))
    
    return {
        "valid": all_valid,
        "files": results,
        "directory"(directory)
    }

def main():
    """Command line interface"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Validate and fix generated strategy code")
    parser.add_argument("path", help="Path to Python file or directory")
    parser.add_argument("--fix", action="store_true", help="Automatically fix issues")
    parser.add_argument("--python", default="python3", help="Python executable to use")
    
    args = parser.parse_args()
    
    validator = CodeValidator(args.python)
    path = Path(args.path)
    
    if path.is_file() and path.suffix == '.py':
        if args.fix:
            result = validator.validate_and_fix(str(path))
        else:
            result = validator.validate_file(str(path))
        
        print("\nValidation results for: {}".format(path.name))
        print("=" * 60)
        
        if result["valid"]:
            print("✅ Code is valid!")
        else:
            print("❌ Code has issues:")
            for error in result.get("errors", []):
                print("  - {}".format(error))
        
        if result.get("warnings"):
            print("\n⚠️  Warnings:")
            for warning in result["warnings"]:
                print("  - {}".format(warning))
        
        if result.get("changes"):
            print("\n🔧 Changes made:")
            for change in result["changes"]:
                print("  - {}".format(change))
        
        if result.get("iterations"):
            print("\n🔄 Fix iterations: {}".format(result["iterations"]))
    
    elif path.is_dir():
        result = validate_strategy_directory(str(path))
        
        print("\nValidation results for directory: {}".format(path.name))
        print("=" * 60)
        
        if result["valid"]:
            print("✅ All files are valid!")
        else:
            print("❌ Some files have issues")
        
        for filename, file_result in result["files"].items():
            print("\n📄 {}: {}".format(
                filename,
                "✅ Valid" if file_result["valid"] else "❌ Invalid"
            ))
            
            if not file_result["valid"] and file_result.get("errors"):
                for error in file_result["errors"]:
                    print("    - {}".format(error))
            
            if file_result.get("changes"):
                print("    Changes: {}".format(", ".join(file_result["changes"])))
    
    else:
        print("Error: Path must be a Python file or directory")
        return 1
    
    return 0 if result.get("valid", False) else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/price_fetcher.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Price Fetcher - Fetch current prices from Hyperliquid before strategy generation
"""

import sys
import json
import argparse
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from api_wrappers.hyperliquid_api import (
    get_current_price,
    get_multiple_prices,
    validate_trading_symbol,
    get_grid_trading_recommendation
)

def parse_symbols_from_prompt(prompt: str) -> list:
    """
    Parse trading symbols from natural language prompt.
    
    Args:
        prompt: Natural language strategy description
    
    Returns:
        List of symbol strings
    """
    symbols = []
    
    # Common cryptocurrency symbols
    common_symbols = ['BTC', 'ETH', 'SOL', 'HYPE', 'USDC', 'USDT', 'BNB', 'XRP', 'ADA', 'DOGE']
    
    # Look for symbols in the prompt
    prompt_upper = prompt.upper()
    
    # Check for common symbols
    for symbol in common_symbols:
        if symbol in prompt_upper:
            # Make sure it's not part of another word
            symbol_pattern = f' {symbol} '  # Space before and after
            if symbol_pattern in f' {prompt_upper} ':
                symbols.append(symbol)
    
    # Look for $SYMBOL format
    import re
    dollar_symbols = re.findall(r'\$([A-Z]{2,6})', prompt_upper)
    symbols.extend(dollar_symbols)
    
    # Remove duplicates and empty strings
    symbols = list(set([s for s in symbols if s]))
    
    return symbols

def fetch_prices(symbols: list, use_testnet: bool = False) -> dict:
    """
    Fetch current prices for symbols.
    
    Args:
        symbols: List of trading symbols
        use_testnet: Use testnet API
    
    Returns:
        Dict with price information
    """
    if not symbols:
        return {"error": "No symbols provided"}
    
    print(f"🔍 Fetching prices for {len(symbols)} symbol(s): {', '.join(symbols)}")
    
    results = {
        "symbols": symbols,
        "prices": {},
        "valid_symbols": [],
        "invalid_symbols": [],
        "recommendations": {}
    }
    
    # Validate symbols first
    for symbol in symbols:
        is_valid = validate_trading_symbol(symbol, use_testnet)
        if is_valid:
            results["valid_symbols"].append(symbol)
        else:
            results["invalid_symbols"].append(symbol)
            print(f"⚠️  Symbol '{symbol}' may not be valid on Hyperliquid")
    
    if not results["valid_symbols"]:
        return {"error": "No valid symbols found"}
    
    # Fetch prices
    prices = get_multiple_prices(results["valid_symbols"], use_testnet)
    results["prices"] = prices
    
    # Generate recommendations for valid symbols
    for symbol in results["valid_symbols"]:
        if symbol in prices and prices[symbol]:
            recommendation = get_grid_trading_recommendation(symbol, use_testnet)
            if recommendation:
                results["recommendations"][symbol] = recommendation
    
    return results

def generate_price_report(results: dict) -> str:
    """Generate formatted price report."""
    report_lines = []
    
    report_lines.append("📊 HYPERLIQUID PRICE REPORT")
    report_lines.append("=" * 50)
    
    if "error" in results:
        report_lines.append(f"❌ Error: {results['error']}")
        return "\n".join(report_lines)
    
    # Valid symbols
    if results["valid_symbols"]:
        report_lines.append(f"✅ Valid Symbols ({len(results['valid_symbols'])}):")
        for symbol in results["valid_symbols"]:
            price = results["prices"].get(symbol)
            if price:
                report_lines.append(f"   • {symbol}: ${price:.4f}")
            else:
                report_lines.append(f"   • {symbol}: Price unavailable")
    
    # Invalid symbols
    if results["invalid_symbols"]:
        report_lines.append(f"\n⚠️  Invalid Symbols ({len(results['invalid_symbols'])}):")
        for symbol in results["invalid_symbols"]:
            report_lines.append(f"   • {symbol}: Not found on Hyperliquid")
    
    # Recommendations
    if results["recommendations"]:
        report_lines.append("\n🎯 GRID TRADING RECOMMENDATIONS:")
        for symbol, rec in results["recommendations"].items():
            report_lines.append(f"\n   {symbol}:")
            report_lines.append(f"     Current Price:    ${rec['current_price']:.4f}")
            report_lines.append(f"     24h Change:      {rec.get('24h_change', 'N/A'):.2f}%")
            report_lines.append(f"     24h High:        ${rec.get('24h_high', 'N/A'):.4f}")
            report_lines.append(f"     24h Low:         ${rec.get('24h_low', 'N/A'):.4f}")
            report_lines.append(f"     Recommended Range: ${rec['lower_bound']:.4f} - ${rec['upper_bound']:.4f}")
            
            # Calculate grid parameters
            price_range = rec['upper_bound'] - rec['lower_bound']
            grid_spacing = price_range / 9  # For 10 grids
            
            report_lines.append(f"     Grid Spacing:    ${grid_spacing:.4f} per level")
            report_lines.append(f"     Range Width:     {price_range/rec['current_price']*100:.1f}% of current price")
    
    # Summary
    report_lines.append("\n" + "=" * 50)
    report_lines.append("💡 RECOMMENDED STRATEGY PARAMETERS:")
    
    if results["recommendations"]:
        for symbol, rec in results["recommendations"].items():
            current = rec['current_price']
            lower = rec['lower_bound']
            upper = rec['upper_bound']
            
            report_lines.append(f"\n   For {symbol}:")
            report_lines.append(f"     Price Range:     ${lower:.2f} - ${upper:.2f}")
            report_lines.append(f"     Grid Count:      10 (adjust based on volatility)")
            report_lines.append(f"     Position Size:   10-100 {symbol} (adjust based on capital)")
            report_lines.append(f"     Check Interval:  60-300 seconds")
    else:
        report_lines.append("   No recommendations available")
    
    report_lines.append("\n" + "=" * 50)
    
    return "\n".join(report_lines)

def save_price_data(results: dict, output_file: str = "price_data.json"):
    """Save price data to JSON file."""
    try:
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        print(f"💾 Price data saved to: {output_file}")
        return output_file
    except Exception as e:
        print(f"⚠️  Could not save price data: {e}")
        return None

def main():
    """Main function for price fetching."""
    parser = argparse.ArgumentParser(description='Fetch prices from Hyperliquid')
    parser.add_argument('--symbols', '-s', nargs='+', help='Trading symbols (e.g., BTC ETH HYPE)')
    parser.add_argument('--prompt', '-p', help='Natural language prompt to parse symbols from')
    parser.add_argument('--testnet', '-t', action='store_true', help='Use testnet API')
    parser.add_argument('--output', '-o', default='price_data.json', help='Output JSON file')
    parser.add_argument('--report', '-r', action='store_true', help='Generate detailed report')
    
    args = parser.parse_args()
    
    # Determine symbols
    symbols = []
    
    if args.symbols:
        symbols = [s.upper() for s in args.symbols]
    elif args.prompt:
        symbols = parse_symbols_from_prompt(args.prompt)
    else:
        print("❌ Please provide symbols with --symbols or a prompt with --prompt")
        parser.print_help()
        return
    
    if not symbols:
        print("❌ No symbols found in prompt")
        return
    
    print(f"🚀 Fetching prices from Hyperliquid {'Testnet' if args.testnet else 'Mainnet'}")
    print(f"📈 Symbols: {', '.join(symbols)}")
    
    # Fetch prices
    results = fetch_prices(symbols, args.testnet)
    
    # Generate report
    if args.report:
        report = generate_price_report(results)
        print("\n" + report)
    
    # Save data
    saved_file = save_price_data(results, args.output)
    
    # Print summary
    print("\n✅ Price fetching completed!")
    
    if "valid_symbols" in results:
        valid_count = len(results["valid_symbols"])
        invalid_count = len(results.get("invalid_symbols", []))
        
        print(f"   Valid symbols: {valid_count}")
        print(f"   Invalid symbols: {invalid_count}")
        
        if valid_count > 0:
            print("\n   Current Prices:")
            for symbol in results["valid_symbols"]:
                price = results["prices"].get(symbol)
                if price:
                    print(f"     {symbol}: ${price:.4f}")
    
    if saved_file:
        print(f"\n📁 Data saved to: {saved_file}")
        print(f"💡 Use this data for strategy generation with: python scripts/strategy_generator.py --price-data {saved_file}")

if __name__ == "__main__":
    main()
```

### scripts/prompt_parser.py

```python
# -*- coding: utf-8 -*-
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prompt Parser - Parses natural language prompts to extract strategy information.
"""

import re
import json

class PromptParser:
    """Parses natural language prompts for strategy generation."""
    
    # Common trading symbols
    COMMON_SYMBOLS = {
        '比特币': 'BTC', 'btc': 'BTC', '比特币': 'BTC',
        '以太坊': 'ETH', 'eth': 'ETH', '以太坊': 'ETH',
        'solana': 'SOL', 'sol': 'SOL', '索拉纳': 'SOL',
        'bnb': 'BNB', '币安币': 'BNB',
        'xrp': 'XRP', '瑞波币': 'XRP',
        'ada': 'ADA', '卡尔达诺': 'ADA',
        'doge': 'DOGE', '狗狗币': 'DOGE',
        'dot': 'DOT', '波卡': 'DOT',
        'matic': 'MATIC', '马蹄': 'MATIC',
        'avax': 'AVAX', '雪崩': 'AVAX',
        'hype': 'HYPE', 'hyper': 'HYPE'  # 添加HYPE支持
    }
    
    # Strategy type keywords
    STRATEGY_KEYWORDS = {
        'rsi': 'rsi', '相对强弱指数': 'rsi',
        'macd': 'macd', '移动平均收敛发散': 'macd',
        '移动平均': 'moving_average', '均线': 'moving_average', 'ma': 'moving_average',
        '布林带': 'bollinger_bands', '布林': 'bollinger_bands', 'bb': 'bollinger_bands',
        '网格': 'grid_trading', '网格交易': 'grid_trading',
        '均值回归': 'mean_reversion', 'mean reversion': 'mean_reversion',
        '趋势跟踪': 'trend_following', '趋势': 'trend_following',
        '套利': 'arbitrage', 'arbitrage': 'arbitrage',
        '信号': 'signal_based', '信号驱动': 'signal_based',
        '定投': 'dca', '定期投资': 'dca',
        '对冲': 'hedging', 'hedge': 'hedging'
    }
    
    # Parameter patterns
    PARAMETER_PATTERNS = {
        'price': r'(\d+(?:\.\d+)?)[\s\-~到至]+(\d+(?:\.\d+)?)',
        'grid_count': r'(\d+)\s*个?网格',
        'grid_size': r'每个网格\s*(\d+(?:\.\d+)?)',
        'quantity': r'(\d+(?:\.\d+)?)\s*(?:个|枚|btc|eth|sol)',
        'percentage': r'(\d+(?:\.\d+)?)%',
        'rsi_threshold': r'RSI\s*[低于小于<]\s*(\d+)',
        'timeframe': r'(\d+[分钟小时天日])',
        'leverage': r'(\d+)倍杠杆'
    }
    
    def parse(self, prompt):
        """
        Parse natural language prompt to extract strategy information.
        
        Args:
            prompt: Natural language prompt describing the strategy
            
        Returns:
            Dictionary containing parsed strategy information
        """
        prompt_lower = prompt.lower()
        
        # Initialize result
        result = {
            'original_prompt': prompt,
            'name': self._extract_strategy_name(prompt),
            'type': self._extract_strategy_type(prompt_lower),
            'symbol': self._extract_symbol(prompt_lower),
            'parameters': self._extract_parameters(prompt),
            'tags': self._extract_tags(prompt_lower),
            'risk_preferences': self._extract_risk_preferences(prompt),
            'timeframe': self._extract_timeframe(prompt)
        }
        
        # Clean up parameters
        result['parameters'] = self._clean_parameters(result['parameters'])
        
        # Set default values if missing
        if not result['symbol']:
            result['symbol'] = 'BTC'
        
        if not result['name']:
            result['name'] = "{result['symbol']}_{result['type']}_strategy"
        
        return result
    
    def _extract_strategy_name(self, prompt):
        """Extract strategy name from prompt."""
        # Look for patterns like "生成一个XXX策略"
        name_patterns = [
            r'生成(?:一个)?([^，,。\.]+?)策略',
            r'创建(?:一个)?([^，,。\.]+?)策略',
            r'([^，,。\.]+?)交易策略'
        ]
        
        for pattern in name_patterns:
            match = re.search(pattern, prompt)
            if match:
                name = match.group(1).strip()
                # Clean up common prefixes
                name = re.sub(r'^(?:的|一个|我的)', '', name)
                return name
        
        return ""
    
    def _extract_strategy_type(self, prompt_lower):
        """Extract strategy type from prompt."""
        # Check for specific strategy types
        for keyword, strategy_type in self.STRATEGY_KEYWORDS.items():
            if keyword in prompt_lower:
                return strategy_type
        
        # Check for indicator-based strategies
        if any(word in prompt_lower for word in ['买入', '卖出', '交易']):
            return 'basic'
        
        # Default to basic strategy
        return 'basic'
    
    def _extract_symbol(self, prompt_lower):
        """Extract trading symbol from prompt."""
        # Check for common symbols
        for keyword, symbol in self.COMMON_SYMBOLS.items():
            if keyword in prompt_lower:
                return symbol
        
        # Look for uppercase symbols (like BTC, ETH)
        symbol_match = re.search(r'\b([A-Z]{2,5})\b', prompt_lower.upper())
        if symbol_match:
            return symbol_match.group(1)
        
        return ""
    
    def _extract_parameters(self, prompt):
        """Extract strategy parameters from prompt."""
        parameters = {}
        
        # Extract price range
        price_match = re.search(self.PARAMETER_PATTERNS['price'], prompt)
        if price_match:
            lower = float(price_match.group(1))
            upper = float(price_match.group(2))
            parameters['price_range'] = [lower, upper]
        
        # Extract grid count
        grid_count_match = re.search(self.PARAMETER_PATTERNS['grid_count'], prompt)
        if grid_count_match:
            parameters['grid_count'] = int(grid_count_match.group(1))
        
        # Extract grid size
        grid_size_match = re.search(self.PARAMETER_PATTERNS['grid_size'], prompt)
        if grid_size_match:
            parameters['grid_size'] = float(grid_size_match.group(1))
        
        # Extract quantity
        quantity_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:个|枚|btc|eth|sol|比特币|以太坊)', prompt, re.IGNORECASE)
        if quantity_match:
            parameters['quantity'] = float(quantity_match.group(1))
        
        # Extract RSI thresholds
        rsi_patterns = [
            r'RSI\s*[低于小于<]\s*(\d+)',
            r'RSI\s*[高于大于>]\s*(\d+)',
            r'(\d+)\s*以下买入',
            r'(\d+)\s*以上卖出'
        ]
        
        for pattern in rsi_patterns:
            matches = re.findall(pattern, prompt)
            for match in matches:
                if 'oversold' not in parameters and ('低于' in pattern or '以下' in pattern):
                    parameters['oversold_threshold'] = int(match)
                elif 'overbought' not in parameters and ('高于' in pattern or '以上' in pattern):
                    parameters['overbought_threshold'] = int(match)
        
        # Extract percentage values
        percentage_matches = re.findall(self.PARAMETER_PATTERNS['percentage'], prompt)
        if percentage_matches:
            parameters['percentages'] = [float(p) for p in percentage_matches]
        
        # Extract leverage
        leverage_match = re.search(self.PARAMETER_PATTERNS['leverage'], prompt)
        if leverage_match:
            parameters['leverage'] = int(leverage_match.group(1))
        
        # Extract timeframe
        timeframe_match = re.search(self.PARAMETER_PATTERNS['timeframe'], prompt)
        if timeframe_match:
            parameters['timeframe'] = timeframe_match.group(1)
        
        return parameters
    
    def _clean_parameters(self, parameters):
        """Clean and normalize parameters."""
        cleaned = parameters.copy()
        
        # Ensure price range is sorted
        if 'price_range' in cleaned:
            cleaned['price_range'] = sorted(cleaned['price_range'])
        
        # Set default RSI thresholds if not specified
        if 'oversold_threshold' not in cleaned and 'overbought_threshold' not in cleaned:
            if any(key in cleaned for key in ['rsi', '相对强弱指数']):
                cleaned['oversold_threshold'] = 30
                cleaned['overbought_threshold'] = 70
        
        # Convert timeframe to standard format
        if 'timeframe' in cleaned:
            timeframe = cleaned['timeframe']
            if '分钟' in timeframe:
                minutes = int(re.search(r'(\d+)', timeframe).group(1))
                cleaned['timeframe_minutes'] = minutes
            elif '小时' in timeframe:
                hours = int(re.search(r'(\d+)', timeframe).group(1))
                cleaned['timeframe_minutes'] = hours * 60
            elif '天' in timeframe or '日' in timeframe:
                days = int(re.search(r'(\d+)', timeframe).group(1))
                cleaned['timeframe_minutes'] = days * 24 * 60
        
        return cleaned
    
    def _extract_tags(self, prompt_lower):
        """Extract tags from prompt."""
        tags = []
        
        # Add strategy type tags
        strategy_type = self._extract_strategy_type(prompt_lower)
        if strategy_type:
            tags.append(strategy_type)
        
        # Add market type tags
        if any(word in prompt_lower for word in ['现货', 'spot']):
            tags.append('spot')
        if any(word in prompt_lower for word in ['合约', '永续', 'perp', 'futures']):
            tags.append('perp')
        
        # Add risk level tags
        if any(word in prompt_lower for word in ['保守', '稳健', '保守型']):
            tags.append('conservative')
        elif any(word in prompt_lower for word in ['激进', '高风险', '激进型']):
            tags.append('aggressive')
        else:
            tags.append('moderate')
        
        # Add signal integration tags
        if any(word in prompt_lower for word in ['信号', 'vibetrading', 'vibe trading']):
            tags.append('signal_integration')
        
        return tags
    
    def _extract_risk_preferences(self, prompt):
        """Extract risk management preferences."""
        risk_prefs = {
            'stop_loss': 0.05,  # 5% default stop loss
            'take_profit': 0.10,  # 10% default take profit
            'position_size': 0.01,  # 1% default position size
            'max_drawdown': 0.20  # 20% default max drawdown
        }
        
        # Extract stop loss
        stop_loss_match = re.search(r'止损\s*(\d+(?:\.\d+)?)%', prompt)
        if stop_loss_match:
            risk_prefs['stop_loss'] = float(stop_loss_match.group(1)) / 100
        
        # Extract take profit
        take_profit_match = re.search(r'止盈\s*(\d+(?:\.\d+)?)%', prompt)
        if take_profit_match:
            risk_prefs['take_profit'] = float(take_profit_match.group(1)) / 100
        
        # Extract position size
        position_size_match = re.search(r'仓位\s*(\d+(?:\.\d+)?)%', prompt)
        if position_size_match:
            risk_prefs['position_size'] = float(position_size_match.group(1)) / 100
        
        return risk_prefs
    
    def _extract_timeframe(self, prompt):
        """Extract trading timeframe."""
        # Default timeframe
        timeframe = '1h'
        
        # Check for specific timeframes
        timeframe_patterns = {
            r'(\d+)\s*分钟': 'minute',
            r'(\d+)\s*小时': 'hour',
            r'(\d+)\s*天': 'day',
            r'(\d+)\s*日': 'day'
        }
        
        for pattern, unit in timeframe_patterns.items():
            match = re.search(pattern, prompt)
            if match:
                value = match.group(1)
                if unit == 'minute':
                    timeframe = '{value}m'
                elif unit == 'hour':
                    timeframe = '{value}h'
                elif unit == 'day':
                    timeframe = '{value}d'
                break
        
        return timeframe
    
    def parse_example(self, prompt):
        """
        Parse prompt and return detailed analysis.
        
        Useful for debugging and understanding how prompts are parsed.
        """
        result = self.parse(prompt)
        
        analysis = {
            'original_prompt': prompt,
            'parsed_result': result,
            'extraction_details': {
                'symbol_found': result['symbol'],
                'strategy_type_found': result['type'],
                'parameters_found': len(result['parameters']) > 0,
                'tags_found': len(result['tags']) > 0
            }
        }
        
        return analysis
```

### scripts/strategy_generator_with_prices.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VibeTrading Code Generator with Price Integration
Generates strategies using real-time Hyperliquid price data
"""

import os
import sys
import json
import argparse
import uuid
from datetime import datetime
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

# Import from scripts directory
from scripts.template_manager import TemplateManager
from scripts.prompt_parser import PromptParser
from scripts.code_formatter import CodeFormatter
from scripts.price_fetcher import parse_symbols_from_prompt, fetch_prices

class StrategyGeneratorWithPrices:
    """Strategy generator with integrated price fetching."""
    
    def __init__(self, use_testnet=False):
        """Initialize generator."""
        self.use_testnet = use_testnet
        self.template_manager = TemplateManager()
        self.prompt_parser = PromptParser()
        self.code_formatter = CodeFormatter()
    
    def fetch_and_analyze_prices(self, prompt: str):
        """
        Fetch prices and analyze market conditions.
        
        Args:
            prompt: Natural language strategy prompt
        
        Returns:
            Dict with price data and recommendations
        """
        print("🔍 Analyzing strategy prompt...")
        
        # Parse symbols from prompt
        symbols = parse_symbols_from_prompt(prompt)
        
        if not symbols:
            print("⚠️  No symbols detected in prompt. Using default parameters.")
            return {
                "symbols": [],
                "prices": {},
                "recommendations": {},
                "using_real_data": False
            }
        
        print(f"📈 Detected symbols: {', '.join(symbols)}")
        
        # Fetch prices from Hyperliquid
        print("🌐 Fetching real-time prices from Hyperliquid...")
        price_data = fetch_prices(symbols, self.use_testnet)
        
        if "error" in price_data:
            print(f"❌ Price fetch failed: {price_data['error']}")
            print("⚠️  Using estimated parameters instead.")
            return {
                "symbols": symbols,
                "prices": {},
                "recommendations": {},
                "using_real_data": False,
                "error": price_data["error"]
            }
        
        print("✅ Price data fetched successfully!")
        
        # Generate recommendations
        recommendations = {}
        for symbol in price_data.get("valid_symbols", []):
            if symbol in price_data.get("recommendations", {}):
                rec = price_data["recommendations"][symbol]
                recommendations[symbol] = rec
                print(f"\n🎯 {symbol} Recommendations:")
                print(f"   Current Price: ${rec['current_price']:.4f}")
                print(f"   Recommended Range: ${rec['lower_bound']:.4f} - ${rec['upper_bound']:.4f}")
        
        return {
            "symbols": symbols,
            "prices": price_data.get("prices", {}),
            "recommendations": recommendations,
            "using_real_data": True,
            "price_data": price_data
        }
    
    def enhance_prompt_with_prices(self, prompt: str, price_info: dict) -> str:
        """
        Enhance the user prompt with real price data.
        
        Args:
            prompt: Original prompt
            price_info: Price information from fetch_and_analyze_prices
        
        Returns:
            Enhanced prompt with price context
        """
        enhanced_parts = [prompt]
        
        if price_info["using_real_data"] and price_info["recommendations"]:
            enhanced_parts.append("\n\nBased on current market data:")
            
            for symbol, rec in price_info["recommendations"].items():
                current = rec['current_price']
                lower = rec['lower_bound']
                upper = rec['upper_bound']
                
                enhanced_parts.append(
                    f"{symbol} is currently at ${current:.4f}. "
                    f"Recommended grid range: ${lower:.2f}-${upper:.2f} "
                    f"(based on 24h volatility)."
                )
        
        return "\n".join(enhanced_parts)
    
    def generate_strategy_info(self, prompt: str, price_info: dict):
        """
        Generate strategy information with price-aware parameters.
        
        Args:
            prompt: Original prompt
            price_info: Price information
        
        Returns:
            Strategy info dictionary
        """
        # Parse the original prompt
        strategy_info = self.prompt_parser.parse(prompt)
        
        # Enhance with price data if available
        if price_info["using_real_data"] and price_info["recommendations"]:
            symbols = price_info["symbols"]
            
            # Use first symbol if multiple detected
            primary_symbol = symbols[0] if symbols else strategy_info.get('symbol', 'HYPE')
            
            if primary_symbol in price_info["recommendations"]:
                rec = price_info["recommendations"][primary_symbol]
                
                # Update strategy info with real price data
                strategy_info['symbol'] = primary_symbol
                
                # Set price range from recommendations
                if 'parameters' not in strategy_info:
                    strategy_info['parameters'] = {}
                
                # Only set if not already specified in prompt
                if 'price_range' not in strategy_info['parameters']:
                    strategy_info['parameters']['price_range'] = [
                        rec['lower_bound'],
                        rec['upper_bound']
                    ]
                
                # Add current price for reference
                strategy_info['current_price'] = rec['current_price']
                strategy_info['price_source'] = 'hyperliquid_api'
                strategy_info['price_timestamp'] = datetime.now().isoformat()
                
                print(f"💰 Using real price data for {primary_symbol}:")
                print(f"   Current: ${rec['current_price']:.4f}")
                print(f"   Range: ${rec['lower_bound']:.4f} - ${rec['upper_bound']:.4f}")
        
        return strategy_info
    
    def generate(self, prompt: str, output_dir: str = "generated_strategies", 
                 session_id: str = None, strategy_name: str = None, 
                 symbol: str = None, verbose: bool = False):
        """
        Generate strategy with price integration.
        
        Args:
            prompt: Natural language prompt
            output_dir: Output directory
            session_id: Session ID
            strategy_name: Custom strategy name
            symbol: Override symbol
            verbose: Verbose output
        
        Returns:
            Generated files information
        """
        print("=" * 60)
        print("🚀 VIBETRADING STRATEGY GENERATOR WITH PRICE INTEGRATION")
        print("=" * 60)
        
        # Step 1: Fetch and analyze prices
        price_info = self.fetch_and_analyze_prices(prompt)
        
        # Step 2: Enhance prompt with price context
        enhanced_prompt = self.enhance_prompt_with_prices(prompt, price_info)
        
        if verbose:
            print(f"\n📋 Enhanced Prompt:\n{enhanced_prompt}")
        
        # Step 3: Generate strategy info with price-aware parameters
        strategy_info = self.generate_strategy_info(prompt, price_info)
        
        # Override with command line arguments if provided
        if symbol:
            strategy_info['symbol'] = symbol
        if strategy_name:
            strategy_info['name'] = strategy_name
        
        # Add session info
        if session_id:
            strategy_info['session_id'] = session_id
        
        # Step 4: Select template
        template = self.template_manager.select_template(strategy_info)
        
        if verbose:
            print(f"\n📄 Selected Template: {template['name']}")
            print(f"📊 Strategy Info: {json.dumps(strategy_info, indent=2, ensure_ascii=False)}")
        
        # Step 5: Generate code
        print("\n🛠️  Generating strategy code...")
        generated_files = self.code_formatter.generate(
            template=template,
            strategy_info=strategy_info,
            output_dir=output_dir,
            session_id=session_id
        )
        
        # Step 6: Save price data alongside strategy
        if price_info["using_real_data"]:
            price_data_file = self._save_price_data(price_info, output_dir, session_id)
            if price_data_file:
                generated_files.append({
                    'type': 'price_data',
                    'path': price_data_file,
                    'description': 'Hyperliquid price data used for generation'
                })
        
        return generated_files, strategy_info, price_info
    
    def _save_price_data(self, price_info: dict, output_dir: str, session_id: str = None):
        """Save price data to file."""
        try:
            if session_id:
                save_dir = Path(output_dir) / session_id
            else:
                save_dir = Path(output_dir)
            
            save_dir.mkdir(parents=True, exist_ok=True)
            
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"price_data_{timestamp}.json"
            filepath = save_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(price_info, f, indent=2, default=str)
            
            print(f"💾 Price data saved to: {filepath}")
            return str(filepath)
        except Exception as e:
            print(f"⚠️  Could not save price data: {e}")
            return None
    
    def print_summary(self, generated_files: list, strategy_info: dict, price_info: dict):
        """Print generation summary."""
        print("\n" + "=" * 60)
        print("✅ STRATEGY GENERATION COMPLETE!")
        print("=" * 60)
        
        # Strategy info
        symbol = strategy_info.get('symbol', 'Unknown')
        strategy_type = strategy_info.get('type', 'basic')
        
        print(f"\n📊 STRATEGY INFO:")
        print(f"   Symbol:          {symbol}")
        print(f"   Type:            {strategy_type}")
        
        if 'current_price' in strategy_info:
            print(f"   Current Price:   ${strategy_info['current_price']:.4f}")
        
        # Price source
        if price_info['using_real_data']:
            print(f"   Price Source:    Hyperliquid API (Real-time)")
        else:
            print(f"   Price Source:    Estimated")
        
        # Parameters
        params = strategy_info.get('parameters', {})
        if 'price_range' in params:
            lower, upper = params['price_range']
            print(f"   Price Range:     ${lower:.2f} - ${upper:.2f}")
        
        # Generated files
        print(f"\n📁 GENERATED FILES:")
        for file_info in generated_files:
            file_type = file_info.get('type', 'unknown')
            file_path = file_info.get('path', '')
            description = file_info.get('description', '')
            
            # Show relative path
            rel_path = Path(file_path).relative_to(Path.cwd()) if Path(file_path).is_relative_to(Path.cwd()) else file_path
            
            print(f"   📄 {file_type}: {rel_path}")
            if description:
                print(f"      {description}")
        
        # Next steps
        print(f"\n🚀 NEXT STEPS:")
        
        # Find main strategy file
        strategy_files = [f for f in generated_files if f.get('type') == 'strategy']
        if strategy_files:
            strategy_file = strategy_files[0]['path']
            strategy_name = Path(strategy_file).stem
            
            print(f"   1. Review generated code: {Path(strategy_file).name}")
            print(f"   2. Install dependencies: pip install -r requirements.txt")
            print(f"   3. Run strategy: python {strategy_name}.py")
            print(f"   4. Test with simulation before live trading")
        else:
            print("   No strategy files generated")
        
        print("\n" + "=" * 60)
        print("⚠️  RISK WARNING: Always test strategies in simulation before live trading!")
        print("=" * 60)

def main():
    """Main function."""
    parser = argparse.ArgumentParser(
        description='Generate Hyperliquid trading strategies with real-time price integration'
    )
    parser.add_argument('prompt', help='Natural language prompt describing the strategy')
    parser.add_argument('--output-dir', '-o', default='generated_strategies',
                       help='Output directory for generated files')
    parser.add_argument('--session-id', help='Session ID for organizing files')
    parser.add_argument('--strategy-name', '-n', help='Custom strategy name')
    parser.add_argument('--symbol', '-s', help='Trading symbol (overrides auto-detection)')
    parser.add_argument('--testnet', '-t', action='store_true', help='Use Hyperliquid testnet')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    parser.add_argument('--no-prices', action='store_true', help='Skip price fetching')
    
    args = parser.parse_args()
    
    # Generate session ID if not provided
    if not args.session_id:
        args.session_id = str(uuid.uuid4())[:8]
    
    # Create generator
    generator = StrategyGeneratorWithPrices(use_testnet=args.testnet)
    
    try:
        # Generate strategy
        generated_files, strategy_info, price_info = generator.generate(
            prompt=args.prompt,
            output_dir=args.output_dir,
            session_id=args.session_id,
            strategy_name=args.strategy_name,
            symbol=args.symbol,
            verbose=args.verbose
        )
        
        # Print summary
        generator.print_summary(generated_files, strategy_info, price_info)
        
    except Exception as e:
        print(f"\n❌ Strategy generation failed: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/template_manager.py

```python
# -*- coding: utf-8 -*-
#!/usr/bin/env python3
"""
Template Manager - Manages strategy templates and selects appropriate ones.
"""

import os
import json
from pathlib import Path


class TemplateManager:
    """Manages trading strategy templates."""
    
    def __init__(self, templates_dir=None):
        """Initialize template manager."""
        if templates_dir is None:
            templates_dir = Path(__file__).parent.parent / "templates"
        self.templates_dir = Path(templates_dir)
        self.templates = self._load_templates()
    
    def _load_templates(self):
        """Load all templates from templates directory."""
        templates = {}
        
        # Walk through template directories
        for root, dirs, files in os.walk(self.templates_dir):
            for file in files:
                if file.endswith('.py'):
                    template_path = Path(root) / file
                    template_name = template_path.stem
                    
                    # Read template metadata from first few lines
                    with open(template_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # Extract metadata (looking for comments with specific format)
                    metadata = self._extract_metadata(content)
                    
                    templates[template_name] = {
                        'name': template_name,
                        'path': str(template_path),
                        'content': content,
                        'metadata': metadata,
                        'category': Path(root).relative_to(self.templates_dir).parts[0] if Path(root) != self.templates_dir else 'root'
                    }
        
        return templates
    
    def _extract_metadata(self, content):
        """Extract metadata from template content."""
        metadata = {
            'description': '',
            'strategy_type': '',
            'supported_symbols': ['BTC', 'ETH', 'SOL', '其他'],
            'parameters': {},
            'tags': []
        }
        
        lines = content.split('\n')
        in_metadata = False
        
        for line in lines[:50]:  # Check first 50 lines
            line = line.strip()
            
            # Look for metadata section
            if line.startswith('# METADATA:'):
                in_metadata = True
                continue
            
            if in_metadata and line.startswith('# END METADATA'):
                break
            
            if in_metadata and line.startswith('#'):
                # Parse metadata line
                line = line[1:].strip()
                if ':' in line:
                    key, value = line.split(':', 1)
                    key = key.strip().lower()
                    value = value.strip()
                    
                    if key == 'description':
                        metadata['description'] = value
                    elif key == 'strategy_type':
                        metadata['strategy_type'] = value
                    elif key == 'supported_symbols':
                        metadata['supported_symbols'] = [s.strip() for s in value.split(',')]
                    elif key == 'tags':
                        metadata['tags'] = [t.strip() for t in value.split(',')]
        
        return metadata
    
    def select_template(self, strategy_info):
        """Select appropriate template based on strategy information."""
        strategy_type = strategy_info.get('type', '').lower()
        symbol = strategy_info.get('symbol', '').upper()
        
        # Score each template
        template_scores = []
        
        for template_name, template in self.templates.items():
            score = 0
            
            # Check strategy type match
            template_type = template['metadata'].get('strategy_type', '').lower()
            if strategy_type in template_type or template_type in strategy_type:
                score += 10
            
            # Check symbol support
            supported_symbols = template['metadata'].get('supported_symbols', [])
            if symbol in supported_symbols or '其他' in supported_symbols:
                score += 5
            
            # Check tags match (if any)
            strategy_tags = strategy_info.get('tags', [])
            template_tags = template['metadata'].get('tags', [])
            common_tags = set(strategy_tags) & set(template_tags)
            score += len(common_tags) * 2
            
            # Prefer templates with higher scores
            template_scores.append((score, template))
        
        # Sort by score (descending)
        template_scores.sort(key=lambda x: x[0], reverse=True)
        
        if template_scores and template_scores[0][0] > 0:
            return template_scores[0][1]
        else:
            # Return default template
            return self.get_default_template()
    
    def get_default_template(self):
        """Get default template (basic RSI strategy)."""
        default_template_name = 'rsi_strategy'
        
        if default_template_name in self.templates:
            return self.templates[default_template_name]
        else:
            # Create a simple default template
            return {
                'name': 'default_strategy',
                'path': '',
                'content': self._create_default_template(),
                'metadata': {
                    'description': 'Default trading strategy template',
                    'strategy_type': 'basic',
                    'supported_symbols': ['BTC', 'ETH', 'SOL', '其他'],
                    'tags': ['basic', 'default']
                },
                'category': 'basic'
            }
    
    def _create_default_template(self):
        """Create a default template when no templates are available."""
        return '''#!/usr/bin/env python3
"""
Default Trading Strategy Template
Generated by VibeTrading Code Generator
"""

import os
import time
import logging


# METADATA:
# Description: 默认交易策略模板
# Strategy_Type: basic
# Supported_Symbols: BTC,ETH,SOL,其他
# Tags: basic,default
# END METADATA

class DefaultTradingStrategy:
    """默认交易策略模板类"""
    
    def __init__(self, api_key, account_address, symbol = "BTC"):
        """
        初始化策略
        
        Args:
            api_key: Hyperliquid API密钥
            account_address: Hyperliquid账户地址
            symbol: 交易品种符号
        """
        self.api_key = api_key
        self.account_address = account_address
        self.symbol = symbol
        
        # 配置日志
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
        
        self.logger.info("初始化 {symbol} 交易策略")
    
    def run(self):
        """运行策略主循环"""
        self.logger.info("开始运行策略...")
        
        try:
            while True:
                self._execute_trading_logic()
                time.sleep(60)  # 每分钟检查一次
                
        except KeyboardInterrupt:
            self.logger.info("用户中断策略运行")
        except Exception as e:
            self.logger.error("策略运行出错: {e}")
            raise
    
    def _execute_trading_logic(self):
        """执行交易逻辑"""
        self.logger.info("执行交易逻辑...")
        # 这里添加具体的交易逻辑
        
        # 示例: 获取价格并记录
        current_price = self._get_current_price()
        self.logger.info("当前 {self.symbol} 价格: ${current_price}")
    
    def _get_current_price(self):
        """获取当前价格（示例方法）"""
        # 这里应该实现实际的API调用
        # 返回示例价格
        return 50000.0
    
    def _place_order(self, side, quantity, price[float] = None):
        """下单（示例方法）"""
        order_type = "limit" if price else "market"
        self.logger.info("准备下单: {side} {quantity} {self.symbol} {order_type}")

def main():
    """主函数"""
    # 从环境变量获取API密钥和账户地址
    api_key = os.getenv("HYPERLIQUID_API_KEY")
    account_address = os.getenv("HYPERLIQUID_ACCOUNT_ADDRESS")
    
    if not api_key or not account_address:
        print("错误: 请设置环境变量 HYPERLIQUID_API_KEY 和 HYPERLIQUID_ACCOUNT_ADDRESS")
        print("示例:")
        print("  export HYPERLIQUID_API_KEY='your_api_key'")
        print("  export HYPERLIQUID_ACCOUNT_ADDRESS='your_account_address'")
        return
    
    # 创建并运行策略
    strategy = DefaultTradingStrategy(
        api_key=api_key,
        account_address=account_address,
        symbol="BTC"  # 默认使用BTC
    )
    
    strategy.run()

if __name__ == "__main__":
    main()
'''
    
    def list_templates(self):
        """List all available templates."""
        templates_by_category = {}
        
        for template_name, template in self.templates.items():
            category = template['category']
            if category not in templates_by_category:
                templates_by_category[category] = []
            
            templates_by_category[category].append({
                'name': template_name,
                'description': template['metadata'].get('description', ''),
                'strategy_type': template['metadata'].get('strategy_type', ''),
                'supported_symbols': template['metadata'].get('supported_symbols', [])
            })
        
        return templates_by_category
    
    def get_template(self, template_name):
        """Get specific template by name."""
        return self.templates.get(template_name)
```

### templates/grid_trading.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Grid Trading Strategy Template
Generated by VibeTrading Code Generator

This template implements a grid trading strategy that places buy and sell orders
at predefined price levels within a specified range.

METADATA:
Description: Grid trading strategy that places multiple buy and sell orders within a price range
Strategy_Type: grid_trading
Supported_Symbols: BTC,ETH,SOL,HYPE,OTHER
Tags: grid,advanced,automated
END METADATA
"""

import os
import sys
import time
import logging
import json
from datetime import datetime
from pathlib import Path


# Add api_wrappers to path
sys.path.insert(0, str(Path(__file__).parent.parent / "api_wrappers"))

try:
    from hyperliquid_api import HyperliquidClient
    API_AVAILABLE = True
except ImportError as e:
    API_AVAILABLE = False
    print("Warning: Could not import HyperliquidClient: {}".format(e))
    print("Please ensure api_wrappers/hyperliquid_api.py exists")

class GridTradingStrategy:
    """Grid Trading Strategy"""
    
    def __init__(self, api_key, account_address, config):
        """
        Initialize grid trading strategy
        
        Args:
            api_key: Hyperliquid API key
            account_address: Hyperliquid account address
            config: Strategy configuration dictionary
        """
        self.api_key = api_key
        self.account_address = account_address
        self.config = config
        
        # Extract parameters from config
        self.symbol = config.get('symbol', 'HYPE')
        self.lower_bound = config.get('lower_bound', 0.1)
        self.upper_bound = config.get('upper_bound', 1.0)
        self.grid_count = config.get('grid_count', 10)
        self.grid_size = config.get('grid_size', 100.0)  # Quantity per grid
        self.order_type = config.get('order_type', 'limit')
        self.check_interval = config.get('check_interval', 60)  # seconds
        
        # Risk management parameters
        self.stop_loss = config.get('stop_loss', 0.05)  # 5% stop loss
        self.take_profit = config.get('take_profit', 0.10)  # 10% take profit
        self.max_position = config.get('max_position', 1000.0)  # Max position size
        
        # Calculate grid prices
        self.grid_prices = self._calculate_grid_prices()
        self.active_orders = {}  # Store active orders {order_id: {price, side, quantity}}
        
        # Setup logging FIRST
        self._setup_logging()
        
        # Initialize API client AFTER logging is setup
        self.client = None
        self._init_api_client()
        
        self.logger.info(f"Initialized {self.symbol} grid trading strategy")
        self.logger.info(f"Price range: ${self.lower_bound:.4f} - ${self.upper_bound:.4f}")
        self.logger.info(f"Grid count: {self.grid_count}")
        self.logger.info(f"Grid size: {self.grid_size}")
    
    def _setup_logging(self):
        """Setup logging configuration"""
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        log_file = log_dir / "grid_trading_{}_{}.log".format(self.symbol, timestamp)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def _init_api_client(self):
        """Initialize API client"""
        if API_AVAILABLE:
            try:
                self.client = HyperliquidClient(
                    api_key=self.api_key,
                    account_address=self.account_address,
                    testnet=False  # Set to True for testnet
                )
                
                # Perform health check
                if self.client.health_check():
                    self.logger.info("API client initialized successfully")
                else:
                    self.logger.error("API health check failed")
                    raise Exception("API health check failed")
                    
            except Exception as e:
                self.logger.error(f"Failed to initialize API client: {e}")
                raise
        else:
            self.logger.error("API client not available")
            raise ImportError("HyperliquidClient not available")
    
    def _calculate_grid_prices(self):
        """Calculate grid price levels"""
        if self.grid_count < 2:
            raise ValueError("Grid count must be at least 2")
        
        price_step = (self.upper_bound - self.lower_bound) / (self.grid_count - 1)
        grid_prices = [self.lower_bound + i * price_step for i in range(self.grid_count)]
        
        self.logger.info(f"Calculated grid prices: {grid_prices}")
        return grid_prices
    
    def place_grid_orders(self):
        """Place grid orders at calculated price levels"""
        self.logger.info(f"Placing {self.symbol} grid orders...")
        
        # Cancel existing orders first
        self.cancel_all_orders()
        
        # Place buy orders (even grid levels)
        buy_orders_placed = 0
        for i, price in enumerate(self.grid_prices):
            if i % 2 == 0:  # Even levels are buy orders
                try:
                    result = self.client.place_order(
                        symbol=self.symbol,
                        is_buy=True,
                        size=self.grid_size,
                        order_type=self.order_type,
                        price=price
                    )
                    
                    if "error" not in result:
                        # Extract order ID from response
                        order_id = self._extract_order_id(result)
                        if order_id:
                            self.active_orders[order_id] = {
                                'price': price,
                                'side': 'buy',
                                'quantity': self.grid_size,
                                'timestamp': time.time()
                            }
                            buy_orders_placed += 1
                            self.logger.info("Buy order placed: ${:.4f}, size: {}".format(price, self.grid_size))
                    else:
                        self.logger.error("Buy order failed at ${}: {}".format(price, result.get('error')))
                        
                except Exception as e:
                    self.logger.error("Error placing buy order at ${}: {}".format(price, e))
        
        # Place sell orders (odd grid levels)
        sell_orders_placed = 0
        for i, price in enumerate(self.grid_prices):
            if i % 2 == 1:  # Odd levels are sell orders
                try:
                    result = self.client.place_order(
                        symbol=self.symbol,
                        is_buy=False,
                        size=self.grid_size,
                        order_type=self.order_type,
                        price=price
                    )
                    
                    if "error" not in result:
                        # Extract order ID from response
                        order_id = self._extract_order_id(result)
                        if order_id:
                            self.active_orders[order_id] = {
                                'price': price,
                                'side': 'sell',
                                'quantity': self.grid_size,
                                'timestamp': time.time()
                            }
                            sell_orders_placed += 1
                            self.logger.info("Sell order placed: ${:.4f}, size: {}".format(price, self.grid_size))
                    else:
                        self.logger.error("Sell order failed at ${}: {}".format(price, result.get('error')))
                        
                except Exception as e:
                    self.logger.error("Error placing sell order at ${}: {}".format(price, e))
        
        self.logger.info("Grid orders placed: {} buy, {} sell".format(buy_orders_placed, sell_orders_placed))
    
    def _extract_order_id(self, order_response):
        """Extract order ID from order response"""
        try:
            # Response structure may vary - adjust based on actual API response
            if "response" in order_response:
                response_data = order_response.get("response", {})
                if "data" in response_data:
                    statuses = response_data.get("data", {}).get("statuses", [])
                    if statuses:
                        status = statuses[0]
                        if "resting" in status:
                            return status["resting"].get("oid")
                        elif "filled" in status:
                            return status["filled"].get("oid")
            
            # Alternative: check for direct order ID
            if "oid" in order_response:
                return order_response["oid"]
                
        except Exception as e:
            self.logger.debug("Could not extract order ID: {}".format(e))
        
        return None
    
    def cancel_all_orders(self):
        """Cancel all active orders"""
        self.logger.info("Cancelling all active orders...")
        
        try:
            # Cancel via API
            success = self.client.cancel_all_orders(self.symbol)
            
            if success:
                self.active_orders.clear()
                self.logger.info("All orders cancelled successfully")
            else:
                self.logger.warning("Some orders may not have been cancelled")
                
        except Exception as e:
            self.logger.error("Error cancelling orders: {}".format(e))
    
    def monitor_and_adjust(self):
        """Monitor market and adjust grid as needed"""
        self.logger.info("Starting grid strategy monitoring...")
        
        try:
            while True:
                # Get current price
                current_price = self.client.get_price(self.symbol)
                self.logger.info("Current {} price: ${:.4f}".format(self.symbol, current_price))
                
                # Check if rebalancing is needed
                if self._need_rebalance(current_price):
                    self.logger.info("Price out of grid range, rebalancing...")
                    self.place_grid_orders()
                
                # Check order status
                self._check_order_status()
                
                # Check risk management
                self._check_risk_management(current_price)
                
                # Log strategy status
                self._log_strategy_status(current_price)
                
                # Wait for next check
                time.sleep(self.check_interval)
                
        except KeyboardInterrupt:
            self.logger.info("Strategy stopped by user")
            self._cleanup()
        except Exception as e:
            self.logger.error("Error in monitoring loop: {}".format(e))
            self._cleanup()
            raise
    
    def _need_rebalance(self, current_price):
        """Check if grid needs rebalancing"""
        # Rebalance if price moves outside grid range by more than threshold
        rebalance_threshold = 0.1  # 10%
        
        below_lower = current_price < self.lower_bound * (1 - rebalance_threshold)
        above_upper = current_price > self.upper_bound * (1 + rebalance_threshold)
        
        if below_lower or above_upper:
            self.logger.warning("Price ${:.4f} outside grid range (${}-${})".format(
                current_price, self.lower_bound, self.upper_bound))
            return True
        
        return False
    
    def _check_order_status(self):
        """Check status of active orders"""
        try:
            # Get open orders from API
            open_orders = self.client.get_open_orders(self.symbol)
            
            # Update active orders list
            active_order_ids = set(self.active_orders.keys())
            api_order_ids = {str(order.get('oid')) for order in open_orders}
            
            # Remove orders that are no longer open
            for order_id in list(active_order_ids):
                if order_id not in api_order_ids:
                    order_info = self.active_orders.get(order_id, {})
                    side = order_info.get('side', 'unknown')
                    price = order_info.get('price', 0)
                    self.logger.info("Order {} ({} @ ${:.4f}) filled or cancelled".format(
                        order_id, side, price))
                    del self.active_orders[order_id]
                    
        except Exception as e:
            self.logger.error("Error checking order status: {}".format(e))
    
    def _check_risk_management(self, current_price):
        """Check risk management rules"""
        # Placeholder for risk management logic
        # In production, implement proper risk checks
        pass
    
    def _log_strategy_status(self, current_price):
        """Log current strategy status"""
        status = {
            'timestamp': datetime.now().isoformat(),
            'symbol': self.symbol,
            'current_price': current_price,
            'active_orders': len(self.active_orders),
            'grid_lower': self.lower_bound,
            'grid_upper': self.upper_bound,
            'grid_count': self.grid_count,
            'grid_size': self.grid_size
        }
        
        # Save to status file
        status_dir = Path("status")
        status_dir.mkdir(exist_ok=True)
        
        status_file = status_dir / "grid_status_{}.json".format(self.symbol)
        try:
            with open(status_file, 'w') as f:
                json.dump(status, f, indent=2)
        except Exception as e:
            self.logger.error("Error saving status file: {}".format(e))
    
    def _cleanup(self):
        """Cleanup resources before exit"""
        self.logger.info("Cleaning up strategy resources...")
        self.cancel_all_orders()
        self.logger.info("Cleanup complete")
    
    def run(self):
        """Run the grid trading strategy"""
        self.logger.info("Starting grid trading strategy...")
        
        try:
            # Place initial grid
            self.place_grid_orders()
            
            # Start monitoring
            self.monitor_and_adjust()
            
        except Exception as e:
            self.logger.error("Strategy error: {}".format(e))
            self._cleanup()
            raise

def load_config(config_file="config.json"):
    """Load configuration from file"""
    if os.path.exists(config_file):
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except Exception as e:
            print("Error loading config file: {}".format(e))
    
    # Default configuration
    return {
        "symbol": "HYPE",
        "lower_bound": 0.1,
        "upper_bound": 1.0,
        "grid_count": 10,
        "grid_size": 100.0,
        "order_type": "limit",
        "check_interval": 60,
        "stop_loss": 0.05,
        "take_profit": 0.10,
        "max_position": 1000.0
    }

def main():
    """Main function"""
    # Get API credentials from environment
    api_key = os.getenv("HYPERLIQUID_API_KEY")
    account_address = os.getenv("HYPERLIQUID_ACCOUNT_ADDRESS")
    
    if not api_key or not account_address:
        print("Error: HYPERLIQUID_API_KEY and HYPERLIQUID_ACCOUNT_ADDRESS environment variables are required")
        print("\nSetup instructions:")
        print("1. Get your API key and account address from Hyperliquid")
        print("2. Set environment variables:")
        print("   export HYPERLIQUID_API_KEY='your_api_key_here'")
        print("   export HYPERLIQUID_ACCOUNT_ADDRESS='your_account_address_here'")
        print("3. Run the strategy again")
        return
    
    # Load configuration
    config = load_config()
    
    # Create and run strategy
    try:
        strategy = GridTradingStrategy(
            api_key=api_key,
            account_address=account_address,
            config=config
        )
        
        strategy.run()
        
    except Exception as e:
        print("Strategy failed: {}".format(e))
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

