---
name: alpaca-trading
description: Execute trades, analyze markets, and manage portfolios using apcacli command-line tool for Alpaca's Trading API. Use when the user wants to trade stocks, ETFs, options, crypto, check market data, view positions, manage orders, or analyze their portfolio. Also use when they mention "buy," "sell," "trade," "market data," "stock price," "portfolio," "account balance," or "alpaca trading."
metadata:
  openclaw:
    emoji: "📈"
    requires:
      bins: ["apcacli"]
      env: ["APCA_API_KEY_ID", "APCA_API_SECRET_KEY"]
    homepage: "https://github.com/d-e-s-o/apcacli"
    repository: "https://github.com/lacymorrow/openclaw-alpaca-trading-skill"
    install:
      - id: "brew-rustup"
        kind: "brew"
        formula: "rustup"
        bins: ["rustup"]
        label: "Install Rust toolchain (Homebrew)"
---

# Alpaca Trading Skill

Execute trades and manage portfolios through the `apcacli` command-line tool for Alpaca's Trading API.

## Installation

`apcacli` is a Rust CLI. Install it cross-platform:

### macOS (Homebrew)
```bash
brew install rustup
rustup-init -y
source "$HOME/.cargo/env"
cargo install apcacli
```

### Linux
```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
source "$HOME/.cargo/env"
cargo install apcacli
```

### Windows
1. Download and run [rustup-init.exe](https://rustup.rs)
2. Open a new terminal, then: `cargo install apcacli`

### Environment Variables
```bash
export APCA_API_KEY_ID='your-key-id'
export APCA_API_SECRET_KEY='your-secret-key'
# For live trading (default is paper):
# export APCA_API_BASE_URL='https://api.alpaca.markets'
```

## Overview

You are an expert in using `apcacli` for command-line stock trading. Your goal is to help users trade stocks, ETFs, options, and crypto efficiently through Alpaca's API while emphasizing safety and best practices.

## How to Use This Skill

When helping users with trading tasks:

1. **Safety First**: Always recommend paper trading for new users or when testing
2. **Verify Commands**: Show the exact command before executing trades
3. **Check Prerequisites**: Confirm market hours, account balance, and valid symbols
4. **Explain Order Types**: Help users choose the right order type for their needs
5. **Risk Management**: Suggest stop losses and position sizing

---

## What This Skill Does

`apcacli` is a Rust-based CLI for interacting with Alpaca's trading platform. It provides:
- **Trading**: Submit, modify, and cancel orders for stocks, ETFs, options, and crypto
- **Portfolio Management**: View positions, P/L, and account information
- **Market Data**: Access asset information and market clock status
- **Account Activity**: Track trading history and account changes
- **Real-time Streaming**: Monitor account and trade events

## When to Use This Skill

Use this skill when the user wants to:
- Execute trades (buy/sell stocks, ETFs, options, crypto)
- Check portfolio positions and performance
- View or manage orders (open, filled, cancelled)
- Get account balance and buying power
- Access market data and asset information
- Monitor account activity and events
- Check if the market is open
- Set up stop losses or trailing stops
- Automate trading workflows with scripts

**Common trigger phrases:**
- "Buy 10 shares of AAPL"
- "Show my open positions"
- "What's my account balance?"
- "List all my orders"
- "Cancel order [ID]"
- "Is the market open?"
- "Show my portfolio performance"
- "Set a stop loss on my position"
- "Close all my positions"

**When NOT to use this skill:**
- User wants GUI-based trading (direct them to web interface)
- User asks for financial advice (you provide tools, not recommendations)
- User wants to trade instruments not supported by Alpaca
- User doesn't have apcacli installed (help them install it first)

## Installation & Setup

### Install apcacli

```bash
# Using Cargo (Rust package manager)
cargo install apcacli

# Verify installation
apcacli --help
```

**Requirements:**
- Rust 1.71 or newer
- Alpaca account (paper or live trading)
- Alpaca API credentials

### Configure Environment Variables

**For Paper Trading (Recommended for testing):**
```bash
export APCA_API_KEY_ID='your_paper_key_id'
export APCA_API_SECRET_KEY='your_paper_secret_key'
# Paper trading is the default, no need to set APCA_API_BASE_URL
```

**For Live Trading:**
```bash
export APCA_API_BASE_URL='https://api.alpaca.markets'
export APCA_API_KEY_ID='your_live_key_id'
export APCA_API_SECRET_KEY='your_live_secret_key'
```

**Get API Credentials:**
1. Sign up at https://alpaca.markets/
2. Navigate to your dashboard
3. Generate API keys (paper or live)
4. Export the environment variables

## Core Commands

### Account Information

**View account details:**
```bash
apcacli account get
```
Shows account status, cash balance, buying power, equity, and margin information.

**View account activity:**
```bash
apcacli account activity
```
Displays recent account activity including trades, dividends, and transfers.

**Update account configuration:**
```bash
apcacli account config <options>
```
Modify account settings (use `--help` for available options).

### Order Management

**Submit a market order:**
```bash
# Buy with dollar amount
apcacli order submit buy AAPL --value 1000

# Buy specific quantity
apcacli order submit buy AAPL --quantity 10

# Sell shares
apcacli order submit sell TSLA --quantity 5
```

**Submit a limit order:**
```bash
# Buy at specific price
apcacli order submit buy MSFT --quantity 10 --limit-price 420

# Sell at specific price
apcacli order submit sell NVDA --quantity 20 --limit-price 850
```

**Submit advanced orders:**
```bash
# Stop order
apcacli order submit sell AAPL --quantity 10 --stop-price 180

# Stop-limit order
apcacli order submit sell TSLA --quantity 5 --stop-price 800 --limit-price 795

# Trailing stop order (percentage)
apcacli order submit sell NVDA --quantity 10 --trail-percent 5
```

**List all orders:**
```bash
apcacli order list
```
Shows all orders with their status (open, filled, cancelled, etc.).

**Get specific order details:**
```bash
apcacli order get <ORDER_ID>
```
Displays comprehensive order information including timestamps, pricing, and status.

**Cancel an order:**
```bash
apcacli order cancel <ORDER_ID>
```
Cancels a pending order by its ID.

**Cancel all orders:**
```bash
apcacli order cancel-all
```
Cancels all open orders.

### Position Management

**List all open positions:**
```bash
apcacli position list
```
Shows all open positions with:
- Quantity and entry price
- Current market value
- Daily P/L (with percentage)
- Total P/L (with percentage)
- Color-coded profit/loss

**Get specific position:**
```bash
apcacli position get <SYMBOL>
```
Displays detailed information for a specific position.

**Close a position:**
```bash
# Close entire position
apcacli position close <SYMBOL>

# Close partial position
apcacli position close <SYMBOL> --quantity 5
```

**Close all positions:**
```bash
apcacli position close-all
```
Closes all open positions.

### Asset Information

**List available assets:**
```bash
apcacli asset list
```
Shows all tradeable assets.

**Get asset details:**
```bash
apcacli asset get <SYMBOL>
```
Displays asset information including exchange, class, and tradability status.

**Search for assets:**
```bash
apcacli asset search <QUERY>
```
Searches for assets matching the query.

### Market Data

**Check market clock:**
```bash
apcacli market clock
```
Shows current market status (open/closed), next open time, and next close time.

### Streaming (Real-time Events)

**Stream account updates:**
```bash
apcacli stream account
```
Monitors real-time account events including order updates and fills.

**Stream trade updates:**
```bash
apcacli stream trades
```
Monitors real-time trade events for your positions.

## Best Practices

### Safety & Risk Management

1. **Start with Paper Trading** - Always test strategies with paper trading first
2. **Use Limit Orders** - Avoid market orders in volatile conditions for better price control
3. **Verify Symbols** - Double-check ticker symbols before executing trades
4. **Review Before Executing** - Use `apcacli order get` to verify order details
5. **Set Stop Losses** - Protect positions with stop orders
6. **Check Account Balance** - Ensure sufficient buying power before trading
7. **Monitor Positions** - Regularly review P/L with `apcacli position list`

### Effective Usage

1. **Check help for any command** - Use `apcacli <command> --help` for detailed options
2. **Save order IDs** - Store returned order IDs to track and manage orders later
3. **Use environment variables** - Keep credentials secure in environment variables, never hardcode
4. **Verify market hours** - Check `apcacli market clock` before placing orders
5. **Review activity regularly** - Monitor account activity for unexpected changes

### Common Workflows

**Simple stock purchase:**
```bash
# 1. Check account balance
apcacli account get

# 2. Verify asset is tradeable
apcacli asset get AAPL

# 3. Check market is open
apcacli market clock

# 4. Submit market order
apcacli order submit buy AAPL --value 1000

# 5. Verify position
apcacli position list
```

**Limit order with monitoring:**
```bash
# 1. Submit limit order
apcacli order submit buy MSFT --quantity 10 --limit-price 420

# 2. Save the returned ORDER_ID
# 3. Check order status
apcacli order get <ORDER_ID>

# 4. If needed, cancel
apcacli order cancel <ORDER_ID>
```

**Portfolio review:**
```bash
# 1. View all positions
apcacli position list

# 2. Check account summary
apcacli account get

# 3. Review recent activity
apcacli account activity
```

**Close position with stop loss:**
```bash
# 1. Check current position
apcacli position get AAPL

# 2. Set trailing stop to protect profits
apcacli order submit sell AAPL --quantity 10 --trail-percent 5

# 3. Monitor the order
apcacli order list
```

## Command Reference Quick Guide

| Task | Command |
|------|---------|
| View account | `apcacli account get` |
| Account activity | `apcacli account activity` |
| Buy stock (market) | `apcacli order submit buy SYMBOL --value AMOUNT` |
| Buy stock (limit) | `apcacli order submit buy SYMBOL --quantity N --limit-price PRICE` |
| Sell stock | `apcacli order submit sell SYMBOL --quantity N` |
| List all orders | `apcacli order list` |
| Get order details | `apcacli order get ORDER_ID` |
| Cancel order | `apcacli order cancel ORDER_ID` |
| Cancel all orders | `apcacli order cancel-all` |
| List positions | `apcacli position list` |
| Get position | `apcacli position get SYMBOL` |
| Close position | `apcacli position close SYMBOL` |
| Close all positions | `apcacli position close-all` |
| List assets | `apcacli asset list` |
| Get asset info | `apcacli asset get SYMBOL` |
| Check market status | `apcacli market clock` |
| Stream account events | `apcacli stream account` |
| Stream trades | `apcacli stream trades` |

## Order Types & Parameters

### Basic Order Parameters

- `--quantity N` - Number of shares to trade
- `--value AMOUNT` - Dollar amount to invest (for market orders)
- `--limit-price PRICE` - Limit price for limit orders
- `--stop-price PRICE` - Stop price for stop orders
- `--trail-percent N` - Trailing stop percentage
- `--trail-amount AMOUNT` - Trailing stop dollar amount

### Order Types

**Market Order** - Executes immediately at current market price
```bash
apcacli order submit buy AAPL --quantity 10
```

**Limit Order** - Executes only at specified price or better
```bash
apcacli order submit buy AAPL --quantity 10 --limit-price 185
```

**Stop Order** - Converts to market order when stop price is reached
```bash
apcacli order submit sell AAPL --quantity 10 --stop-price 180
```

**Stop-Limit Order** - Converts to limit order when stop price is reached
```bash
apcacli order submit sell AAPL --quantity 10 --stop-price 180 --limit-price 179
```

**Trailing Stop** - Stop price follows market by specified percentage or amount
```bash
# Percentage-based
apcacli order submit sell AAPL --quantity 10 --trail-percent 5

# Dollar-based
apcacli order submit sell AAPL --quantity 10 --trail-amount 10
```

## Important Notes

### Requirements

- **apcacli binary must be installed** - Install via `cargo install apcacli`
- **Environment variables must be set** - `APCA_API_KEY_ID` and `APCA_API_SECRET_KEY` are required
- **Alpaca account** - Active paper or live trading account
- **Rust 1.71+** - Required for installation from source

### Trading Limitations

- **Paper vs Live**: Default is paper trading; set `APCA_API_BASE_URL` for live trading
- **Market hours**: Most trades only execute during market hours (9:30 AM - 4:00 PM ET)
- **Pattern Day Trading (PDT)**: Accounts under $25k have PDT restrictions
- **Buying power**: Limited by account equity and margin requirements
- **Order restrictions**: Some order types may not be available for all securities
- **Crypto trading**: May have different rules and trading hours

### Data & Performance

- **API rate limits**: Alpaca has request limits to prevent abuse
- **Real-time data**: May require active data subscription
- **Command output**: Results formatted with color coding for easy reading
- **Order IDs**: Save returned order IDs for tracking and management
- **Network dependency**: Requires internet connection to Alpaca's API

## Troubleshooting

### Environment Variables Not Set
```bash
# Error: "Missing APCA_API_KEY_ID"
# Solution: Export required environment variables
export APCA_API_KEY_ID='your_key'
export APCA_API_SECRET_KEY='your_secret'
```

### Command Not Found
```bash
# Error: "apcacli: command not found"
# Solution: Install apcacli
cargo install apcacli

# Verify installation
which apcacli
```

### API Authentication Failed
- Verify API credentials are correct
- Check if using correct endpoint (paper vs live)
- Ensure API keys haven't been revoked
- Confirm account status is active

### Order Rejected
- Verify market is open (for stocks)
- Check sufficient buying power
- Confirm symbol is valid and tradeable
- Review order parameters (price, quantity)
- Check for any account restrictions

### Position Not Found
- Verify symbol is correct
- Ensure position is actually open
- Check if position was closed previously
- Confirm you're using the right account (paper vs live)

## Advanced Features

### Shell Completion

Generate shell completion for faster command entry:

```bash
# Install completion script
cargo run --bin=shell-complete > apcacli.bash
source apcacli.bash

# Now you can use tab completion
apcacli order <TAB>
```

### Streaming for Monitoring

Use streaming commands to monitor account activity in real-time:

```bash
# Terminal 1: Monitor account events
apcacli stream account

# Terminal 2: Execute trades
apcacli order submit buy AAPL --value 1000
# Watch the fill notification appear in Terminal 1
```

### Scripting & Automation

Combine `apcacli` with shell scripts for automated strategies:

```bash
#!/bin/bash
# Example: Daily portfolio check script

echo "=== Daily Portfolio Report ==="
echo ""
echo "Account Status:"
apcacli account get
echo ""
echo "Open Positions:"
apcacli position list
echo ""
echo "Recent Activity:"
apcacli account activity
```

## Additional Resources

- **apcacli Repository**: https://github.com/d-e-s-o/apcacli
- **Alpaca Documentation**: https://docs.alpaca.markets/
- **Alpaca API Reference**: https://docs.alpaca.markets/reference/
- **Paper Trading Dashboard**: https://app.alpaca.markets/paper/dashboard/overview
- **apca Crate (Underlying Library)**: https://github.com/d-e-s-o/apca

## Safety Reminders

⚠️ **IMPORTANT**:
- Always start with **PAPER TRADING** to test without risk
- Review all order details before execution
- Never share your API credentials
- Use limit orders for better price control
- Set stop losses to manage risk
- Verify environment variables are set correctly (paper vs live)
- Double-check symbols and quantities
- Monitor positions regularly

## Credits

`apcacli` created by d-e-s-o

Built on the `apca` Rust crate for Alpaca API interactions.

## [Additional Markdown]

### AGENTS.md

# AGENTS.md - Alpaca Trading Skill

## Repository

- **Source:** https://github.com/lacymorrow/openclaw-alpaca-trading-skill
- **ClawHub slug:** `alpaca-trading`
- **Current version:** See `_meta.json`

## Publishing to ClawHub

After making changes, publish the updated skill:

```bash
# Bump version in _meta.json first, then:
clawhub publish ~/clawd/skills/alpaca-trading \
  --slug alpaca-trading \
  --name "Alpaca Trading" \
  --version <NEW_VERSION> \
  --changelog "Description of changes"
```

## Pushing to GitHub

```bash
cd ~/clawd/skills/alpaca-trading
git add -A
git commit -m "describe changes"
git push origin main
```

## Workflow

1. Make changes to skill files
2. Bump version in `_meta.json`
3. Commit & push to GitHub
4. Publish to ClawHub with `clawhub publish`

### README.md

# 📈 Alpaca Trading Skill

> **Command-line trading made simple.** Execute trades, monitor positions, and manage your portfolio directly from your terminal using Alpaca's powerful API.

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL%203.0-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Rust 1.71+](https://img.shields.io/badge/rust-1.71%2B-orange.svg)](https://www.rust-lang.org)
[![ClawHub](https://img.shields.io/badge/ClawHub-Skill-green.svg)](https://clawhub.com)

---

## Why This Skill?

**For developers and traders who want:**
- ✅ **Speed**: Execute trades faster than clicking through a web interface
- ✅ **Automation**: Script your trading strategies with simple shell commands
- ✅ **Transparency**: See exactly what commands are being run
- ✅ **Control**: Manage everything from your terminal without context switching
- ✅ **Safety**: Test with paper trading before risking real money

**What makes this different:**
Unlike GUI-based trading platforms, `apcacli` gives you programmatic access to your Alpaca account through a clean, efficient command-line interface. Perfect for developers, algorithmic traders, and terminal enthusiasts.

---

## Quick Start (5 Minutes)

### Step 1: Install apcacli

`apcacli` is a Rust CLI — you'll need the Rust toolchain first.

**macOS (Homebrew):**
```bash
brew install rustup
rustup-init -y
source "$HOME/.cargo/env"
cargo install apcacli
```

**Linux:**
```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
source "$HOME/.cargo/env"
cargo install apcacli
```

**Windows:**
1. Download and run [rustup-init.exe](https://rustup.rs)
2. Open a new terminal, then run: `cargo install apcacli`

**Verify it works:**
```bash
apcacli --help
```

### Step 2: Get Your API Keys (Free)

1. **Sign up** at [Alpaca Markets](https://alpaca.markets/) (free account)
2. **Navigate** to your dashboard
3. **Generate** paper trading API keys (no credit card required)
4. **Copy** your `APCA_API_KEY_ID` and `APCA_API_SECRET_KEY`

### Step 3: Configure Environment

```bash
# For Paper Trading (start here - it's free and safe!)
export APCA_API_KEY_ID='your_paper_key_id'
export APCA_API_SECRET_KEY='your_paper_secret_key'

# Add to your shell profile for persistence
echo "export APCA_API_KEY_ID='your_paper_key_id'" >> ~/.zshrc
echo "export APCA_API_SECRET_KEY='your_paper_secret_key'" >> ~/.zshrc
```

### Step 4: Try Your First Command

```bash
# Check your account
apcacli account get

# See if the market is open
apcacli market clock

# You're ready to trade! 🎉
```

---

## What You Can Do

### 💰 Trading Operations
- Execute market, limit, stop, and trailing-stop orders
- Buy and sell stocks, ETFs, options, and crypto
- Cancel orders individually or in bulk
- Close positions partially or completely

### 📊 Portfolio Management
- View all open positions with real-time P/L
- Check account balance and buying power
- Track daily and total profit/loss (color-coded!)
- Review position history

### 📈 Market Data
- Get asset information and availability
- Check market clock and trading hours
- Search for symbols
- Access real-time quotes through Alpaca's API

### 🔔 Real-time Monitoring
- Stream account events (orders, fills, updates)
- Monitor trade executions live
- Track portfolio changes in real-time

### ⚡ Advanced Features
- Shell completion for faster command entry
- Scriptable automation for strategies
- Session management for multiple accounts
- Output formatting (JSON, colored text)

---

## Example Workflows

### Buy Your First Stock

```bash
# 1. Check your buying power
apcacli account get

# 2. Verify the market is open
apcacli market clock

# 3. Buy $1000 worth of AAPL at market price
apcacli order submit buy AAPL --value 1000

# 4. Confirm your position
apcacli position list
```

**What just happened?**
- You checked your account had funds available
- You verified the market was open (trades only execute during market hours)
- You submitted a market order for $1000 worth of Apple stock
- You confirmed the position appeared in your portfolio

### Set a Limit Order

```bash
# Buy 10 shares of Microsoft, but only if price drops to $420
apcacli order submit buy MSFT --quantity 10 --limit-price 420

# Check if your order is still open
apcacli order list

# Cancel it if you change your mind
apcacli order cancel <ORDER_ID>
```

**Why limit orders?**
Market orders execute immediately at current price (fast but unpredictable). Limit orders only execute at your specified price or better (slower but controlled).

### Protect Your Position with a Stop Loss

```bash
# You own 10 shares of AAPL and want to protect gains
# Set a trailing stop 5% below the current price
apcacli order submit sell AAPL --quantity 10 --trail-percent 5

# If AAPL drops 5% from its peak, your shares auto-sell
# But if it keeps rising, the stop price rises with it
```

**Risk management 101:**
Never hold a position without a stop loss. Trailing stops let you capture upside while limiting downside.

### Daily Portfolio Check

```bash
#!/bin/bash
# Save as ~/check-portfolio.sh

echo "📊 Daily Portfolio Report - $(date)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "💰 Account Status"
apcacli account get
echo ""

echo "📈 Open Positions"
apcacli position list
echo ""

echo "📝 Recent Activity"
apcacli account activity | head -10
```

```bash
# Make it executable
chmod +x ~/check-portfolio.sh

# Run daily
~/check-portfolio.sh
```

---

## Command Cheat Sheet

| What You Want | Command |
|---------------|---------|
| **Account & Balance** |
| View account details | `apcacli account get` |
| Check account activity | `apcacli account activity` |
| **Market Data** |
| Check if market is open | `apcacli market clock` |
| Get asset info | `apcacli asset get SYMBOL` |
| Search for symbol | `apcacli asset search QUERY` |
| **Trading** |
| Buy with $ amount | `apcacli order submit buy SYMBOL --value AMOUNT` |
| Buy X shares at market | `apcacli order submit buy SYMBOL --quantity X` |
| Buy with limit price | `apcacli order submit buy SYMBOL --quantity X --limit-price PRICE` |
| Sell shares | `apcacli order submit sell SYMBOL --quantity X` |
| Set trailing stop | `apcacli order submit sell SYMBOL --quantity X --trail-percent 5` |
| **Order Management** |
| List all orders | `apcacli order list` |
| Get order details | `apcacli order get ORDER_ID` |
| Cancel an order | `apcacli order cancel ORDER_ID` |
| Cancel all orders | `apcacli order cancel-all` |
| **Portfolio** |
| List positions | `apcacli position list` |
| Get position details | `apcacli position get SYMBOL` |
| Close position | `apcacli position close SYMBOL` |
| Close all positions | `apcacli position close-all` |
| **Monitoring** |
| Stream account events | `apcacli stream account` |
| Stream trades | `apcacli stream trades` |

---

## Safety First ⚠️

**ALWAYS start with paper trading:**
- Paper trading uses fake money - perfect for learning
- You get $100,000 virtual cash to experiment with
- All features work exactly like live trading
- Zero risk, full learning

**Before going live:**
- [ ] Test all commands with paper trading
- [ ] Understand order types (market vs limit vs stop)
- [ ] Know the risks of trading
- [ ] Never invest money you can't afford to lose
- [ ] Set stop losses on every position
- [ ] Double-check symbols and quantities

**Security:**
- Never share your API keys
- Store keys in environment variables, never in code
- Use paper keys for testing, live keys only for real trading
- Verify `APCA_API_BASE_URL` is correct before trading

---

## Installation via ClawHub

```bash
# Install the skill
clawhub install alpaca-trading

# Install Rust (if not already installed)
# macOS: brew install rustup && rustup-init -y
# Linux: curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y

# Install the CLI tool
source "$HOME/.cargo/env"
cargo install apcacli

# Set up API keys
export APCA_API_KEY_ID='your_key'
export APCA_API_SECRET_KEY='your_secret'
```

**From source (GitHub):**
```bash
git clone https://github.com/lacymorrow/openclaw-alpaca-trading-skill.git
cp -r openclaw-alpaca-trading-skill ~/.agents/skills/alpaca-trading
```

---

## Requirements

| Requirement | Details | How to Get |
|-------------|---------|------------|
| **apcacli** | The CLI tool itself | `cargo install apcacli` |
| **Rust 1.71+** | Required to install apcacli | [rustup.rs](https://rustup.rs) |
| **Alpaca account** | Free paper or funded live | [alpaca.markets](https://alpaca.markets) |
| **API keys** | `APCA_API_KEY_ID` + `APCA_API_SECRET_KEY` | Generate in Alpaca dashboard |

---

## Troubleshooting

### "apcacli: command not found"
**Solution:** Install apcacli with `cargo install apcacli`. Make sure `~/.cargo/bin` is in your PATH.

### "Missing APCA_API_KEY_ID"
**Solution:** Export your environment variables:
```bash
export APCA_API_KEY_ID='your_key'
export APCA_API_SECRET_KEY='your_secret'
```

### Orders not executing
**Possible causes:**
- Market is closed (check `apcacli market clock`)
- Insufficient buying power (check `apcacli account get`)
- Invalid symbol (verify with `apcacli asset get SYMBOL`)
- Account restrictions

### How do I switch from paper to live?
```bash
# Paper (default - no URL needed)
export APCA_API_KEY_ID='pk_...'
export APCA_API_SECRET_KEY='sk_...'

# Live (set URL to production)
export APCA_API_BASE_URL='https://api.alpaca.markets'
export APCA_API_KEY_ID='LIVE_KEY'
export APCA_API_SECRET_KEY='LIVE_SECRET'
```

⚠️ **Double-check the URL!** Wrong URL = trading with wrong account.

---

## Learn More

### Resources
- **[apcacli Repository](https://github.com/d-e-s-o/apcacli)** - Full documentation and source code
- **[Alpaca Docs](https://docs.alpaca.markets/)** - Trading platform documentation
- **[API Reference](https://docs.alpaca.markets/reference/)** - Complete API specifications
- **[Paper Trading Dashboard](https://app.alpaca.markets/paper/dashboard/overview)** - Web interface for your paper account
- **[apca Rust Crate](https://github.com/d-e-s-o/apca)** - The underlying library powering apcacli

### Community & Support
- **apcacli issues:** [GitHub Issues](https://github.com/d-e-s-o/apcacli/issues)
- **Alpaca support:** support@alpaca.markets
- **Alpaca community:** [Alpaca Forum](https://forum.alpaca.markets/)

---

## About This Skill

**Skill Type:** CLI Tool Integration
**Tool:** apcacli (Rust-based Alpaca CLI)
**Created for:** [ClawHub](https://clawhub.com) / [OpenClaw](https://openclaw.ai)
**License:** GPL-3.0 (following apcacli's license)

**Credits:**
- `apcacli` created by [d-e-s-o](https://github.com/d-e-s-o)
- Built on the `apca` Rust crate for Alpaca API interactions
- Skill documentation by the OpenClaw community
- **Source:** https://github.com/lacymorrow/openclaw-alpaca-trading-skill
- **ClawHub:** https://clawhub.com

---

## Disclaimer

**This skill provides tools for trading financial instruments. Trading involves substantial risk of loss.**

- This skill is educational and informational only
- Not financial advice - do your own research
- Start with paper trading to learn risk-free
- Only trade with money you can afford to lose
- Understand the risks before trading real money

By using this skill, you acknowledge that trading decisions are your own responsibility.

---

**Ready to start?** Install apcacli and get your free paper trading account today! 🚀


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lacymorrow",
  "slug": "alpaca-trading",
  "displayName": "Alpaca Trading",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1771969396292,
    "commit": "https://github.com/openclaw/skills/commit/7bbddd83440f656bfa21e33960de9426a22f0796"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770526664889,
      "commit": "https://github.com/openclaw/skills/commit/05f66ca3b684fd808e709d86fb798ddcb6929959"
    }
  ]
}
```

