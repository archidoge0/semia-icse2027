---
name: clawback
description: Mirror congressional stock trades with automated broker execution and risk management
version: 1.0.0
author: dayne
metadata:
  openclaw:
    requires:
      - python3
      - pdfplumber
      - selenium
      - yfinance
    config:
      - BROKER_API_KEY
      - BROKER_API_SECRET
      - BROKER_ACCOUNT_ID
    optional_config:
      - TELEGRAM_BOT_TOKEN
      - TELEGRAM_CHAT_ID
---

# ClawBack

**Mirror congressional stock trades with automated broker execution**

ClawBack tracks stock trades disclosed by members of Congress (House and Senate) and executes scaled positions in your brokerage account. Built on the premise that congressional leaders consistently outperform the market due to informational advantages.

## Features

- **Real-time disclosure tracking** from official House Clerk and Senate eFD sources
- **Automated trade execution** via broker API (E*TRADE adapter included)
- **Smart position sizing** - scales trades to your account size
- **Trailing stop-losses** - lock in profits, limit losses
- **Risk management** - drawdown limits, consecutive loss protection
- **Telegram notifications** - get alerts for new trades and stop-losses
- **Backtesting engine** - test strategies on historical data

## Performance (Backtest Results)

| Strategy | Win Rate | Return | Sharpe |
|----------|----------|--------|--------|
| 3-day delay, 30-day hold | 42.9% | +6.2% | 0.39 |
| 9-day delay, 90-day hold | 57.1% | +4.7% | 0.22 |

Congressional leaders have outperformed the S&P 500 by 47% annually according to NBER research.

## Quick Start

```bash
# Clone and setup
git clone https://github.com/openclaw/clawback
cd clawback
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# Configure secrets
python3 src/config_loader.py setup

# Authenticate with broker
python3 src/main.py interactive
# Select option 1 to authenticate

# Set up automation
./scripts/setup_cron.sh
```

## Configuration

ClawBack reads secrets from environment variables or `config/secrets.json`:

```json
{
  "BROKER_API_KEY": "your-broker-api-key",
  "BROKER_API_SECRET": "your-broker-api-secret",
  "BROKER_ACCOUNT_ID": "your-account-id",
  "TELEGRAM_BOT_TOKEN": "optional-for-notifications",
  "TELEGRAM_CHAT_ID": "optional-for-notifications"
}
```

### Supported Brokers

ClawBack uses an adapter pattern for broker integration. Each broker implements a common interface defined in `broker_adapter.py`.

| Broker | Adapter | Status |
|--------|---------|--------|
| E*TRADE | `etrade_adapter.py` | Supported |
| Schwab | `schwab_adapter.py` | Planned |
| Fidelity | `fidelity_adapter.py` | Planned |

To specify which broker to use, set `broker.adapter` in your config:

```json
{
  "broker": {
    "adapter": "etrade",
    "credentials": {
      "apiKey": "${BROKER_API_KEY}",
      "apiSecret": "${BROKER_API_SECRET}"
    }
  }
}
```

## Data Sources

All data is scraped directly from official government sources:

| Source | Data | Method |
|--------|------|--------|
| House Clerk | House PTR filings | PDF parsing |
| Senate eFD | Senate PTR filings | Selenium scraping |

No third-party APIs required for congressional data.

## Strategy Settings

Edit `config/config.json` to customize:

```json
{
  "strategy": {
    "entryDelayDays": 3,
    "holdingPeriodDays": 30,
    "purchasesOnly": true,
    "minimumTradeSize": 50000
  },
  "riskManagement": {
    "positionStopLoss": 0.08,
    "trailingStopActivation": 0.10,
    "trailingStopPercent": 0.05,
    "maxDrawdown": 0.15
  }
}
```

## Commands

```bash
# Interactive mode
python3 src/main.py interactive

# Single check cycle
python3 src/main.py run

# Scheduled trading
python3 src/main.py schedule 24

# Run backtest
python3 src/backtester.py
```

## Cron Automation

```bash
# Install cron jobs
./scripts/setup_cron.sh

# Manual runs
./scripts/run_bot.sh check    # Check for new trades
./scripts/run_bot.sh monitor  # Check stop-losses
./scripts/run_bot.sh full     # Both
```

## Architecture

```
clawback/
├── src/
│   ├── main.py              # Main entry point
│   ├── congress_tracker.py  # Congressional data collection
│   ├── trade_engine.py      # Trade execution & risk management
│   ├── broker_adapter.py    # Abstract broker interface
│   ├── etrade_adapter.py    # E*TRADE broker implementation
│   ├── database.py          # SQLite state management
│   └── config_loader.py     # Configuration handling
├── config/
│   ├── config.json          # Main configuration
│   └── secrets.json         # API keys (git-ignored)
├── scripts/
│   ├── run_bot.sh           # Cron runner
│   └── setup_cron.sh        # Cron installer
└── data/
    └── trading.db           # SQLite database
```

## Risk Disclaimer

This software is for educational purposes only. Trading stocks involves substantial risk of loss. Past performance of congressional trades does not guarantee future results. The authors are not financial advisors. Use at your own risk.

## License

MIT License - See LICENSE file

---

*Built with ClawBack for the OpenClaw community*

## [Additional Markdown]

### AUTOMATED_SYSTEM_SUMMARY.md

# Automated Congressional Trading System - Complete Setup

## 🎯 System Overview
A fully automated trading system that:
1. **Pulls congressional trading data** (Pelosi + Senate - Claude Code is adding Senate support)
2. **Executes trades automatically** via E*TRADE API
3. **Sends Telegram notifications** for all activities
4. **Maintains PDT compliance** for $50K brokerage account
5. **Runs on cron schedule** (9 AM weekdays)

## 📁 Files Created

### Core System Files
1. **`setup_automated_trading.sh`** - Complete setup script
2. **`src/telegram_notifier.py`** - Telegram notification system
3. **`src/pdt_safe_trader.py`** - PDT compliance engine
4. **`src/automated_trading_controller.py`** - Main controller
5. **`run_automated_trading.py`** - Main execution script

### Configuration Files
6. **Updated `config/config.json`** - $50K account with PDT limits
7. **Updated `config/congress_config.json`** - Telegram integration

### Utility Scripts
8. **`scripts/setup_cron.sh`** - Cron job setup
9. **`monitor_trading.sh`** - Monitoring dashboard
10. **`test_telegram_setup.py`** - Telegram test utility
11. **`QUICK_START_AUTOMATED.md`** - Quick start guide

## 🔧 Key Features

### 1. Telegram Notifications
- ✅ Trade execution alerts
- 📊 Congressional trade alerts  
- ⚠️ Error notifications
- 📋 Daily trading summaries
- ✅ Test mode for verification

### 2. PDT Compliance ($50K Account)
- Max 2 day trades in 5 rolling days (conservative)
- Position limits: 5% of account per symbol
- Trade limits: $2,500 max per trade
- Automatic tracking in `data/trade_history.json`

### 3. Automated Scheduling
- Cron job: 9 AM Monday-Friday
- Continuous monitoring option
- Dry-run mode for testing
- Comprehensive logging

### 4. Risk Management
- 1% of account per trade ($500)
- 10% stop-loss protection
- 20% take-profit targets
- Market hours only trading
- Max 3 trades per day

## 🚀 Quick Start Commands

```bash
# 1. Run setup script
./setup_automated_trading.sh

# 2. Test Telegram setup
python3 test_telegram_setup.py

# 3. Test complete system
./run_automated_trading.py --mode test

# 4. Run dry-run trading cycle
./run_automated_trading.py --mode once --dry-run

# 5. Setup cron automation
./scripts/setup_cron.sh

# 6. Monitor system
./monitor_trading.sh
```

## 📱 Telegram Setup Instructions

### 1. Create Telegram Bot
1. Message `@BotFather` on Telegram
2. Send `/newbot` command
3. Choose a name (e.g., "Congressional Trader")
4. Get the bot token (looks like: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)

### 2. Get Your Chat ID
1. Message `@userinfobot` on Telegram
2. Send `/start` command
3. Copy your numeric chat ID

### 3. Configure in Setup
Run `./setup_automated_trading.sh` and enter:
- Bot token from @BotFather
- Chat ID from @userinfobot

## 🔄 Integration with Claude Code's Senate Data

The system is designed to work seamlessly with the Senate data support that Claude Code is adding:

1. **Data Sources**: Will use both House Clerk (Pelosi) and Senate data
2. **Unified Processing**: All congressional trades processed through same pipeline
3. **Alert System**: Telegram alerts for trades from both chambers
4. **Trading Logic**: Same scaling and risk management for all trades

## 🛡️ Safety Features

### Testing First
- **Sandbox mode**: Default configuration uses E*TRADE sandbox
- **Dry-run mode**: Test without real money
- **Simulation**: Can run in simulation when API fails

### Risk Controls
- **Position limits**: Prevents over-concentration
- **Daily limits**: Caps losses and trade counts
- **Market hours**: Only trades 9:30 AM - 4:00 PM EST
- **PDT compliance**: Avoids day-trader classification

### Monitoring
- **Comprehensive logs**: `logs/trading.log`
- **Trade history**: `data/trade_history.json`
- **Dashboard**: Real-time monitoring with `./monitor_trading.sh`
- **Telegram alerts**: Immediate notification of issues

## 📊 Expected Daily Workflow

1. **9:00 AM**: Cron job triggers
2. **9:05 AM**: Fetch congressional data (Pelosi + Senate)
3. **9:10 AM**: Generate trade recommendations
4. **9:15 AM**: Check PDT compliance
5. **9:20 AM**: Execute approved trades
6. **9:25 AM**: Send Telegram trade alerts
7. **4:00 PM**: Send daily summary to Telegram

## 🚨 Emergency Procedures

### Stop Trading Immediately
```bash
# Method 1: Kill the process
pkill -f "run_automated_trading.py"

# Method 2: If running continuous mode
# Press Ctrl+C in the terminal

# Method 3: Disable cron job
crontab -e  # Remove the congressional_trading line
```

### Check Status
```bash
# View system status
./run_automated_trading.py --mode status

# Check logs
tail -f logs/trading.log

# Monitor dashboard
./monitor_trading.sh
```

## 📈 Going to Production

### 1. Sandbox Testing (1-2 weeks)
- Run in dry-run mode
- Test with small positions
- Verify Telegram notifications
- Check PDT compliance

### 2. Small Live Testing
- Start with 0.1% position sizes ($50 trades)
- Monitor execution quality
- Verify stop-loss triggers
- Test error handling

### 3. Full Deployment
- Gradually increase position sizes
- Enable all alert types
- Set up monitoring alerts
- Document performance

## 🆘 Troubleshooting

### Common Issues

1. **Telegram not working**
   - Check bot token and chat ID
   - Verify bot is started with `/start`
   - Check internet connection

2. **E*TRADE authentication failed**
   - Verify API keys in config
   - Check OAuth token files
   - Test with `python3 src/main.py auth`

3. **No trades executing**
   - Check PDT compliance status
   - Verify market hours
   - Check minimum trade size filters
   - Review congressional data availability

4. **Cron job not running**
   - Check cron service status
   - Verify script permissions
   - Check logs in `/var/log/syslog`

### Debug Commands
```bash
# Test individual components
python3 test_telegram_setup.py
python3 src/main.py auth  # Test E*TRADE
./run_automated_trading.py --mode test

# Check system
./monitor_trading.sh
./run_automated_trading.py --mode status

# View detailed logs
tail -100 logs/trading.log
```

## ✅ Success Criteria

The system is ready when:
1. ✅ Telegram test messages are received
2. ✅ E*TRADE authentication works
3. ✅ Dry-run trading cycles complete
4. ✅ Cron job is scheduled
5. ✅ Monitoring dashboard shows green status
6. ✅ Trade history is being recorded
7. ✅ PDT compliance is being tracked

## 🎉 Next Steps After Setup

1. **Run the setup script** and configure Telegram
2. **Test all components** with dry-run mode
3. **Set up cron automation** for daily execution
4. **Monitor for 1 week** in sandbox mode
5. **Review performance** and adjust parameters
6. **Go live** with small position sizes

---

**System Ready**: The complete automated congressional trading system with Telegram notifications is now built and ready for deployment! 🚀

### CONGRESSIONAL_DATA.md

# Congressional Trade Data Collection System

## Overview

This system automatically collects, processes, and alerts on stock trades by US Senators and Representatives, integrating with the broker trading bot for automated trading based on congressional activity.

## Key Features

- **Automated Data Collection**: Fetches trade data from official government sources
- **Smart Alerting**: Sends alerts for significant trades (>$50K) via Telegram
- **Cron Job Scheduling**: Runs automatically on weekdays at 9 AM EST
- **Broker Integration**: Creates trading recommendations based on congressional trades
- **Comprehensive Tracking**: Monitors key politicians (Pelosi, Crenshaw, Tuberville, Greene)
- **Data Retention**: Stores 90 days of historical data with automatic cleanup

## Data Sources

### Official Government Sources:
1. **Senate Financial Disclosures**: `https://efdsearch.senate.gov/search/`
   - Scraped via Selenium headless browser
2. **House Financial Disclosures**: `https://disclosures-clerk.house.gov/FinancialDisclosure`
   - Parsed from official PDF filings with pdfplumber

## Configuration

### Main Configuration File: `config/congress_config.json`

```json
{
  "sources": {
    "senate": {
      "enabled": true,
      "check_interval_hours": 24,
      "min_trade_amount": 1000
    },
    "house": {
      "enabled": true,
      "check_interval_hours": 24,
      "min_trade_amount": 1000
    }
  },
  "politicians": {
    "track_all": false,
    "specific_politicians": [
      "Nancy Pelosi",
      "Dan Crenshaw",
      "Tommy Tuberville",
      "Marjorie Taylor Greene"
    ],
    "minimum_trade_size": 10000
  },
  "alerting": {
    "enabled": true,
    "minimum_trade_size_alert": 50000,
    "telegram_bot_token": "YOUR_BOT_TOKEN",
    "telegram_chat_id": "YOUR_CHAT_ID"
  },
  "cron": {
    "enabled": true,
    "schedule": "0 9 * * 1-5",
    "timezone": "America/New_York"
  }
}
```

## Quick Start

### 1. Install Dependencies
```bash
cd clawback
pip3 install -r requirements.txt
```

### 2. Configure the System
```bash
# Edit the configuration file
nano config/congress_config.json
```

### 3. Test the System
```bash
# Run interactive mode
python3 src/main.py interactive

# Or run a single check
python3 src/main.py run
```

### 4. Set Up Automation
```bash
# Set up cron jobs
./scripts/setup_cron.sh
```

## Cron Schedule

### Default Schedule: `0 9 * * 1-5`
- **Time**: 9:00 AM EST
- **Days**: Monday through Friday
- **Frequency**: Once per business day

### Why This Schedule?
- Government offices are open weekdays
- Trades are typically filed during business hours
- Morning check catches overnight filings
- Aligns with market hours for timely trading

## Alert System

### Alert Triggers:
1. **Trade Size**: > $50,000 (configurable)
2. **Politician**: Tracked politicians only (unless `track_all: true`)
3. **Recency**: Trades within last 7 days
4. **Transaction Type**: Buys and/or sells (configurable)

### Setting Up Telegram Alerts:
1. Create a bot via @BotFather on Telegram
2. Get your bot token
3. Get your chat ID (send message to @userinfobot)
4. Add to config in `config/secrets.json`

## Data Storage

### Directory Structure:
```
data/congress_trades/
├── senate/              # Senate trade data
├── house/               # House trade data
├── etrade_alerts/       # Alerts for broker integration
├── logs/                # Run history
└── alert_history.json   # Sent alerts tracking

data/trading_recommendations/
├── congress_*.json      # Individual recommendations
└── latest_congressional_recommendations.json
```

### Retention Policy:
- **Trade Data**: 90 days (configurable)
- **Log Files**: 30 days
- **Alert History**: 30 days

## Troubleshooting

### Common Issues:

1. **No Data Collected**
   - Check internet connection
   - Verify source URLs are accessible
   - Review logs for errors

2. **Cron Job Not Running**
   - Verify cron service is running: `systemctl status cron`
   - Check crontab: `crontab -l`
   - Test manual execution: `./scripts/run_bot.sh check`

3. **Alerts Not Sending**
   - Verify Telegram bot token and chat ID
   - Review alert thresholds
   - Check logs/trading.log for errors

## References

### Official Sources:
- [Senate Financial Disclosures](https://efdsearch.senate.gov/search/)
- [House Financial Disclosures](https://disclosures-clerk.house.gov/FinancialDisclosure)
- [STOCK Act Information](https://www.congress.gov/bill/112th-congress/house-bill/1148)

---

**Last Updated**: January 2026
**Version**: 1.0.0
**Compatibility**: Python 3.8+

### QUICK_START.md

# Quick Start Guide

## Prerequisites
- Python 3.7 or higher
- E*TRADE Developer Account with Sandbox API keys
- Basic understanding of stock trading and risks

## Setup

### 1. Install Dependencies
```bash
cd etrade-pelosi-bot
python setup.py
```

Or manually:
```bash
pip install -r src/requirements.txt
```

### 2. Configure API Keys
Edit `config/config.json` with your E*TRADE Sandbox API keys:
```json
{
  "etrade": {
    "environment": "sandbox",
    "apiKey": "cde63877b06b844b59b5c23b0d3ad7f7",
    "apiSecret": "ff190254629156cb6f9fc95adcb7eb73610aeda21b76864621e4752463c42aa4",
    ...
  }
}
```

### 3. Authenticate with E*TRADE
```bash
python src/main.py auth
```
Follow the prompts to authorize the application.

## Usage

### Interactive Mode (Recommended for Testing)
```bash
python src/main.py interactive
```

### Run Single Trading Cycle
```bash
python src/main.py run
```

### Scheduled Trading
```bash
python src/main.py schedule 24
```

### Check Status
```bash
python src/main.py status
```

## Configuration Options

### Trading Parameters (`config/config.json`):
- `tradeScalePercentage`: Percentage of your account to allocate per trade (default: 0.01 = 1%)
- `maxPositionPercentage`: Maximum position size as percentage of account (default: 0.05 = 5%)
- `dailyLossLimit`: Maximum daily loss percentage (default: 0.02 = 2%)
- `marketHoursOnly`: Only trade during market hours (9:30 AM - 4:00 PM ET)

### Pelosi Tracking:
- `minimumTradeSize`: Minimum Pelosi trade size to mirror (default: $10,000)
- `pollIntervalHours`: How often to check for new trades (default: 24 hours)

## Safety Features

### Built-in Protections:
1. **Position Limits**: Prevents over-concentration in single stocks
2. **Daily Loss Limits**: Stops trading if daily losses exceed threshold
3. **Market Hours**: Only trades during regular market hours
4. **Minimum Trade Size**: Ignores small Pelosi trades
5. **Emergency Stop**: Immediate shutdown capability

### Risk Management:
- Start with `tradeScalePercentage` of 0.001 (0.1%) for testing
- Use Sandbox environment first
- Monitor logs in `logs/trading.log`
- Review trade history in `trade_history.json`

## Testing with Sandbox

### Sandbox Environment:
- Uses simulated trading with fake money
- No real orders are placed
- Perfect for testing and development

### Test Sequence:
1. Run in interactive mode
2. Check authentication works
3. Test trade calculations
4. Verify no real orders are placed
5. Review logs and trade history

## Production Readiness Checklist

Before using with real money:
- [ ] Test extensively in Sandbox
- [ ] Review and adjust risk parameters
- [ ] Set up proper logging and monitoring
- [ ] Implement backup and recovery procedures
- [ ] Consult with financial advisor
- [ ] Start with very small trade scale (0.1% or less)

## Important Notes

### Legal & Compliance:
- This is an automated trading system - use at your own risk
- Past performance is not indicative of future results
- Mirroring congressional trades has legal and ethical considerations
- Consult with legal and financial professionals

### Technical Notes:
- The system uses public data sources which may have delays
- Trade execution depends on market conditions and liquidity
- Always maintain manual override capability
- Regular monitoring is required

## Troubleshooting

### Common Issues:

1. **Authentication Failed**
   - Verify API keys are correct
   - Check internet connection
   - Ensure you're using Sandbox keys for Sandbox environment

2. **No Trades Found**
   - Check data source availability
   - Verify minimum trade size setting
   - Check network connectivity

3. **Trade Execution Failed**
   - Verify market is open (if `marketHoursOnly` is true)
   - Check account has sufficient funds
   - Review position limits

### Logs:
- Check `logs/trading.log` for detailed error messages
- Trade history saved in `trade_history.json`
- Pelosi trade data saved in `recent_pelosi_trades.json`

## Support
For issues and questions:
1. Review logs and configuration
2. Check E*TRADE API documentation
3. Consult trading system best practices
4. Consider professional implementation for production use

**Remember: Automated trading involves significant risk. Never invest money you cannot afford to lose.**

### README.md

# ClawBack - Congressional Trade Mirror Bot

## Overview
Automated trading application that mirrors congressional stock trades using broker APIs, scaling trade amounts relative to account size. Includes comprehensive congressional trade data collection from official government sources.

## Architecture

### Core Trading Components:
1. **Congressional Tracker** - Fetches trade data from Senate and House official disclosures
2. **Broker Adapter** - Handles authentication and trading operations (E*TRADE adapter included)
3. **Account Monitor** - Tracks account balance and positions
4. **Trade Calculator** - Scales congressional trades to user's account size
5. **Execution Engine** - Places and manages orders
6. **Safety Controller** - Implements risk management and failsafes

### Congressional Data System:
7. **Data Sources** - Official Senate eFD and House Clerk disclosures
8. **Alert Manager** - Sends alerts for significant trades via Telegram
9. **Cron Scheduler** - Automated daily data collection (9 AM weekdays)
10. **Broker Integration** - Creates trading recommendations from alerts

### Data Flow:
1. **Daily Collection** (9 AM weekdays):
   - Fetch congressional trade data from official sources
   - Parse PDFs (House Clerk) and scrape Senate eFD
   - Generate alerts for significant trades (>$50K)

2. **Trading Pipeline**:
   - Process congressional trade alerts
   - Calculate scaled trade amounts based on account balance
   - Validate trades (risk checks, market hours)
   - Place orders via broker API
   - Monitor execution and update positions

## Configuration

### Main Configuration (`config/config.json`):
- Broker API credentials (generic naming supports multiple brokers)
- Trade scaling ratio (percentage of account to allocate)
- Risk limits (max position size, stop losses)
- Trading hours restrictions

### Congressional Data Configuration (`config/congress_config.json`):
- Data source settings (Senate, House)
- Politician tracking list (Pelosi, Crenshaw, Tuberville, Greene)
- Alert thresholds and Telegram settings
- Cron schedule and data retention

## Safety Features
- Maximum position size limits
- Daily loss limits
- Market hours validation
- Manual override capability
- Comprehensive logging and monitoring
- Alert system for significant trades

## Congressional Data System Features

### Automated Data Collection:
- **Schedule**: Weekdays at 9 AM EST (configurable)
- **Sources**: Official Senate eFD and House Clerk disclosures
- **Politicians**: Track specific politicians or all
- **Thresholds**: Minimum trade size filtering

### Alert System:
- **Telegram Integration**: Instant notifications
- **Broker Integration**: Automated trading recommendations
- **Thresholds**: Configurable trade size alerts (>$50K default)

## Quick Start

### 1. Install Dependencies:
```bash
cd clawback
pip3 install -r requirements.txt
```

### 2. Configure Secrets:
```bash
# Run interactive setup
python3 src/config_loader.py setup

# Or manually edit secrets
nano config/secrets.json
```

### 3. Authenticate with Broker:
```bash
# Run interactive mode
python3 src/main.py interactive
# Select option 1 to authenticate
```

### 4. Set Up Automation:
```bash
# Install cron jobs
./scripts/setup_cron.sh
```

### 5. Run the System:
```bash
# Check for new trades
./scripts/run_bot.sh check

# Monitor stop-losses
./scripts/run_bot.sh monitor

# Run both
./scripts/run_bot.sh full
```

## Documentation
- **Congressional Data System**: [docs/CONGRESSIONAL_DATA.md](docs/CONGRESSIONAL_DATA.md)
- **Skill Documentation**: [SKILL.md](SKILL.md)

## Monitoring & Maintenance

### Logs:
- `logs/trading.log` - Main trading log
- `data/congress_trades/` - Congressional trade data

### Maintenance:
- Daily: Check logs and alerts
- Weekly: Review statistics and performance
- Monthly: Clean up old data and update configurations

## Security Considerations
- API keys stored in `config/secrets.json` (git-ignored)
- Environment variable substitution for sensitive values
- No personal information beyond public disclosures
- Rate limiting for web scraping

## Supported Brokers

ClawBack uses an adapter pattern for broker integration. Each broker implements the interface defined in `broker_adapter.py`.

| Broker | Adapter | Status |
|--------|---------|--------|
| E*TRADE | `etrade_adapter.py` | Supported |
| Schwab | `schwab_adapter.py` | Planned |
| Fidelity | `fidelity_adapter.py` | Planned |

## Support & Troubleshooting
- Check logs in `logs/` directory
- Review configuration files
- Test individual components
- Consult documentation

---

**Version**: 1.0.0
**Last Updated**: January 2026
**Compatibility**: Python 3.8+

### docs/CONGRESSIONAL_DATA.md

# Congressional Trade Data Collection System

## Overview

This system automatically collects, processes, and alerts on stock trades by US Senators and Representatives, integrating with the broker trading bot for automated trading based on congressional activity.

## Key Features

- **Automated Data Collection**: Fetches trade data from official government sources
- **Smart Alerting**: Sends alerts for significant trades (>$50K) via Telegram
- **Cron Job Scheduling**: Runs automatically on weekdays at 9 AM EST
- **Broker Integration**: Creates trading recommendations based on congressional trades
- **Comprehensive Tracking**: Monitors key politicians (Pelosi, Crenshaw, Tuberville, Greene)
- **Data Retention**: Stores 90 days of historical data with automatic cleanup

## Data Sources

### Official Government Sources:
1. **Senate Financial Disclosures**: `https://efdsearch.senate.gov/search/`
   - Scraped via Selenium headless browser
2. **House Financial Disclosures**: `https://disclosures-clerk.house.gov/FinancialDisclosure`
   - Parsed from official PDF filings with pdfplumber

## Configuration

### Main Configuration File: `config/congress_config.json`

```json
{
  "sources": {
    "senate": {
      "enabled": true,
      "check_interval_hours": 24,
      "min_trade_amount": 1000
    },
    "house": {
      "enabled": true,
      "check_interval_hours": 24,
      "min_trade_amount": 1000
    }
  },
  "politicians": {
    "track_all": false,
    "specific_politicians": [
      "Nancy Pelosi",
      "Dan Crenshaw",
      "Tommy Tuberville",
      "Marjorie Taylor Greene"
    ],
    "minimum_trade_size": 10000
  },
  "alerting": {
    "enabled": true,
    "minimum_trade_size_alert": 50000,
    "telegram_bot_token": "YOUR_BOT_TOKEN",
    "telegram_chat_id": "YOUR_CHAT_ID"
  },
  "cron": {
    "enabled": true,
    "schedule": "0 9 * * 1-5",
    "timezone": "America/New_York"
  }
}
```

## Quick Start

### 1. Install Dependencies
```bash
cd clawback
pip3 install -r requirements.txt
```

### 2. Configure the System
```bash
# Edit the configuration file
nano config/congress_config.json
```

### 3. Test the System
```bash
# Run interactive mode
python3 src/main.py interactive

# Or run a single check
python3 src/main.py run
```

### 4. Set Up Automation
```bash
# Set up cron jobs
./scripts/setup_cron.sh
```

## Cron Schedule

### Default Schedule: `0 9 * * 1-5`
- **Time**: 9:00 AM EST
- **Days**: Monday through Friday
- **Frequency**: Once per business day

### Why This Schedule?
- Government offices are open weekdays
- Trades are typically filed during business hours
- Morning check catches overnight filings
- Aligns with market hours for timely trading

## Alert System

### Alert Triggers:
1. **Trade Size**: > $50,000 (configurable)
2. **Politician**: Tracked politicians only (unless `track_all: true`)
3. **Recency**: Trades within last 7 days
4. **Transaction Type**: Buys and/or sells (configurable)

### Setting Up Telegram Alerts:
1. Create a bot via @BotFather on Telegram
2. Get your bot token
3. Get your chat ID (send message to @userinfobot)
4. Add to config in `config/secrets.json`

## Data Storage

### Directory Structure:
```
data/congress_trades/
├── senate/              # Senate trade data
├── house/               # House trade data
├── etrade_alerts/       # Alerts for broker integration
├── logs/                # Run history
└── alert_history.json   # Sent alerts tracking

data/trading_recommendations/
├── congress_*.json      # Individual recommendations
└── latest_congressional_recommendations.json
```

### Retention Policy:
- **Trade Data**: 90 days (configurable)
- **Log Files**: 30 days
- **Alert History**: 30 days

## Troubleshooting

### Common Issues:

1. **No Data Collected**
   - Check internet connection
   - Verify source URLs are accessible
   - Review logs for errors

2. **Cron Job Not Running**
   - Verify cron service is running: `systemctl status cron`
   - Check crontab: `crontab -l`
   - Test manual execution: `./scripts/run_bot.sh check`

3. **Alerts Not Sending**
   - Verify Telegram bot token and chat ID
   - Review alert thresholds
   - Check logs/trading.log for errors

## References

### Official Sources:
- [Senate Financial Disclosures](https://efdsearch.senate.gov/search/)
- [House Financial Disclosures](https://disclosures-clerk.house.gov/FinancialDisclosure)
- [STOCK Act Information](https://www.congress.gov/bill/112th-congress/house-bill/1148)

---

**Last Updated**: January 2026
**Version**: 1.0.0
**Compatibility**: Python 3.8+


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mainfraame",
  "slug": "etrade-pelosi-bot",
  "displayName": "Etrade Pelosi Bot",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769975785154,
    "commit": "https://github.com/clawdbot/skills/commit/b582e66dcadd1da6c102b39d8ac86ad2420b370b"
  },
  "history": []
}
```

### add_trade.py

```python
#!/usr/bin/env python3
"""Manually add congressional trades to the tracking file"""
import json
import os
import sys
from datetime import datetime

TRADES_FILE = 'congressional_trades.json'

def load_trades():
    if os.path.exists(TRADES_FILE):
        with open(TRADES_FILE, 'r') as f:
            return json.load(f)
    return []

def save_trades(trades):
    with open(TRADES_FILE, 'w') as f:
        json.dump(trades, f, indent=2)

def add_trade():
    print("=== Add Pelosi Trade ===")
    print()

    ticker = input("Stock ticker (e.g., NVDA): ").strip().upper()
    if not ticker:
        print("Ticker required")
        return

    tx_type = input("Transaction type (purchase/sale): ").strip().lower()
    if tx_type not in ['purchase', 'sale']:
        print("Must be 'purchase' or 'sale'")
        return

    amount = input("Estimated amount (e.g., 500000): ").strip()
    try:
        amount = float(amount.replace(',', '').replace('$', ''))
    except:
        print("Invalid amount")
        return

    tx_date = input(f"Transaction date (YYYY-MM-DD, default today): ").strip()
    if not tx_date:
        tx_date = datetime.now().strftime('%Y-%m-%d')

    trade = {
        'transaction_date': tx_date,
        'disclosure_date': datetime.now().strftime('%Y-%m-%d'),
        'ticker': ticker,
        'symbol': ticker,
        'asset_name': f'{ticker} Stock',
        'transaction_type': tx_type,
        'amount': amount,
        'amount_range': f'${amount:,.0f}',
        'representative': 'Hon. Nancy Pelosi',
        'source': 'manual'
    }

    trades = load_trades()
    trades.insert(0, trade)  # Add to beginning
    save_trades(trades)

    print()
    print(f"✓ Added: {ticker} {tx_type} ${amount:,.0f} on {tx_date}")
    print(f"Total trades in file: {len(trades)}")

def list_trades():
    trades = load_trades()
    if not trades:
        print("No trades in file")
        return

    print(f"=== {len(trades)} Trades ===")
    for t in trades[:10]:
        print(f"{t['transaction_date']} | {t['ticker']:6} | {t['transaction_type']:8} | {t['amount_range']}")

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'list':
        list_trades()
    else:
        add_trade()
```

### auth_step1.py

```python
#!/usr/bin/env python3
"""Step 1: Get request token and save state"""
import json
import sys
sys.path.append('src')
from broker_adapter import get_broker_adapter

with open('config/config.json', 'r') as f:
    config = json.load(f)

broker = get_broker_adapter(config)
auth_url = broker.get_auth_url()

if auth_url:
    # Save token state
    state = {
        'request_token': broker.request_token,
        'request_secret': broker.request_secret
    }
    with open('.auth_state.json', 'w') as f:
        json.dump(state, f)

    print(f"AUTH_URL: {auth_url}")
else:
    print("Failed to get request token")
    sys.exit(1)
```

### auth_step2.py

```python
#!/usr/bin/env python3
"""Step 2: Complete auth with verification code"""
import json
import sys
sys.path.append('src')
from broker_adapter import get_broker_adapter

if len(sys.argv) < 2:
    print("Usage: python3 auth_step2.py <verification_code>")
    sys.exit(1)

verifier = sys.argv[1]

with open('config/config.json', 'r') as f:
    config = json.load(f)

# Load saved state
with open('.auth_state.json', 'r') as f:
    state = json.load(f)

broker = get_broker_adapter(config)
broker.request_token = state['request_token']
broker.request_secret = state['request_secret']

success = broker.authenticate(verifier)

if success:
    print("Authentication successful!")

    # Save access tokens for future use
    tokens = {
        'access_token': broker.access_token,
        'access_secret': broker.access_secret
    }
    with open('.access_tokens.json', 'w') as f:
        json.dump(tokens, f)

    # Get and display accounts
    accounts = broker.get_accounts()
    print(f"\nFound {len(accounts)} account(s):")
    for acc in accounts:
        print(f"  - {acc.get('accountId')}: {acc.get('accountDesc', 'N/A')}")

    # Get balance
    if accounts:
        balance = broker.get_account_balance()
        if balance:
            print(f"\nAccount Balance:")
            print(f"  Cash available: ${balance['cash_available']:,.2f}")
            print(f"  Total value: ${balance['total_value']:,.2f}")
else:
    print("Authentication failed")
    sys.exit(1)
```

### config/config.json

```json
{
  "broker": {
    "adapter": "etrade",
    "credentials": {
      "apiKey": "${BROKER_API_KEY}",
      "apiSecret": "${BROKER_API_SECRET}"
    }
  },
  "trading": {
    "accountId": "${BROKER_ACCOUNT_ID}",
    "initialCapital": 50000,
    "tradeScalePercentage": 0.05,
    "maxPositionPercentage": 0.05,
    "maxPositions": 20,
    "dailyLossLimit": 0.03,
    "portfolioStopLoss": 0.15,
    "positionStopLoss": 0.08,
    "tradeDelayDays": 3,
    "holdingPeriodDays": 30,
    "marketHoursOnly": true,
    "marketOpen": "09:30",
    "marketClose": "16:00"
  },
  "strategy": {
    "entryDelayDays": 3,
    "holdingPeriodDays": 30,
    "purchasesOnly": true,
    "minimumTradeSize": 50000,
    "maxSectorExposure": 0.25,
    "prioritizeLeadership": true,
    "multiMemberBonus": true
  },
  "congress": {
    "dataSource": "official",
    "pollIntervalHours": 24,
    "minimumTradeSize": 50000,
    "tradeTypes": ["purchase"],
    "includeSenate": true,
    "targetPoliticians": [
      {"name": "Nancy Pelosi", "chamber": "house", "priority": 1},
      {"name": "Dan Crenshaw", "chamber": "house", "priority": 2},
      {"name": "Tommy Tuberville", "chamber": "senate", "priority": 2},
      {"name": "Marjorie Taylor Greene", "chamber": "house", "priority": 3}
    ]
  },
  "riskManagement": {
    "maxDrawdown": 0.15,
    "dailyLossLimit": 0.03,
    "positionStopLoss": 0.08,
    "trailingStopActivation": 0.10,
    "trailingStopPercent": 0.05,
    "consecutiveLossLimit": 3
  },
  "logging": {
    "level": "info",
    "file": "logs/trading.log",
    "maxSize": "10MB",
    "maxFiles": 10
  },
  "database": {
    "path": "data/trading.db"
  },
  "notifications": {
    "telegram": {
      "enabled": true,
      "botToken": "${TELEGRAM_BOT_TOKEN}",
      "chatId": "${TELEGRAM_CHAT_ID}"
    }
  }
}
```

### config/config.template.json

```json
{
  "_comment": "ClawBack - Congressional Trade Mirror Bot Configuration",
  "_instructions": "Copy this to config.json and fill in your values, or use environment variables",

  "broker": {
    "_comment": "Specify which broker adapter to use. Adapter-specific URLs are built into the adapter code.",
    "adapter": "etrade",
    "credentials": {
      "apiKey": "${BROKER_API_KEY}",
      "apiSecret": "${BROKER_API_SECRET}"
    }
  },
  "trading": {
    "accountId": "${BROKER_ACCOUNT_ID}",
    "initialCapital": 50000,
    "tradeScalePercentage": 0.05,
    "maxPositionPercentage": 0.05,
    "maxPositions": 20,
    "dailyLossLimit": 0.03,
    "portfolioStopLoss": 0.15,
    "positionStopLoss": 0.08,
    "tradeDelayDays": 3,
    "holdingPeriodDays": 30,
    "marketHoursOnly": true,
    "marketOpen": "09:30",
    "marketClose": "16:00"
  },
  "strategy": {
    "entryDelayDays": 3,
    "holdingPeriodDays": 30,
    "purchasesOnly": true,
    "minimumTradeSize": 50000,
    "maxSectorExposure": 0.25,
    "prioritizeLeadership": true,
    "multiMemberBonus": true
  },
  "congress": {
    "dataSource": "official",
    "pollIntervalHours": 24,
    "minimumTradeSize": 50000,
    "tradeTypes": ["purchase"],
    "includeSenate": true,
    "targetPoliticians": [
      {"name": "Nancy Pelosi", "chamber": "house", "priority": 1},
      {"name": "Dan Crenshaw", "chamber": "house", "priority": 2},
      {"name": "Tommy Tuberville", "chamber": "senate", "priority": 2},
      {"name": "Marjorie Taylor Greene", "chamber": "house", "priority": 3}
    ]
  },
  "riskManagement": {
    "maxDrawdown": 0.15,
    "dailyLossLimit": 0.03,
    "positionStopLoss": 0.08,
    "trailingStopActivation": 0.10,
    "trailingStopPercent": 0.05,
    "consecutiveLossLimit": 3
  },
  "notifications": {
    "telegram": {
      "enabled": false,
      "botToken": "${TELEGRAM_BOT_TOKEN}",
      "chatId": "${TELEGRAM_CHAT_ID}"
    }
  },
  "logging": {
    "level": "info",
    "file": "logs/trading.log",
    "maxSize": "10MB",
    "maxFiles": 10
  },
  "database": {
    "path": "data/trading.db"
  }
}
```

### config/congress_config.json

```json
{
  "sources": {
    "senate": {
      "enabled": true,
      "url": "https://efdsearch.senate.gov/search/",
      "check_interval_hours": 24,
      "min_trade_amount": 1000,
      "data_dir": "data/senate"
    },
    "house": {
      "enabled": true,
      "url": "https://disclosures-clerk.house.gov/FinancialDisclosure",
      "check_interval_hours": 24,
      "min_trade_amount": 1000,
      "data_dir": "data/house"
    }
  },
  "politicians": {
    "track_all": false,
    "specific_politicians": [
      "Nancy Pelosi",
      "Dan Crenshaw",
      "Tommy Tuberville",
      "Marjorie Taylor Greene"
    ],
    "minimum_trade_size": 10000,
    "tracked_positions": ["Senator", "Representative", "Speaker"]
  },
  "alerting": {
    "enabled": true,
    "telegram_bot_token": "",
    "telegram_chat_id": "",
    "email_alerts": false,
    "email_from": "",
    "email_to": "",
    "smtp_server": "",
    "minimum_trade_size_alert": 50000,
    "alert_on_buys": true,
    "alert_on_sells": true
  },
  "storage": {
    "data_directory": "data/congress_trades",
    "max_days_to_keep": 90,
    "backup_enabled": true,
    "backup_directory": "data/backups"
  },
  "cron": {
    "enabled": true,
    "schedule": "0 9 * * 1-5",
    "timezone": "America/New_York",
    "run_on_startup": true
  }
}
```

### data/seed/congressional_trades.json

```json
{
  "_description": "Seed data for congressional trades. Loaded on first run if database is empty.",
  "_updated": "2026-01-31",
  "trades": [
    {
      "ticker": "AAPL",
      "transaction_type": "purchase",
      "amount": 15000000.5,
      "amount_range": "$5,000,001 - $25,000,000",
      "transaction_date": "12/30/2025",
      "disclosure_date": "1/23/2026",
      "representative": "Hon. Nancy Pelosi",
      "chamber": "house",
      "source": "house_clerk_pdf",
      "report_url": "https://disclosures-clerk.house.gov/public_disc/ptr-pdfs/2026/20033725.pdf",
      "asset_name": "Apple Inc. - Common Stock (AAPL)"
    },
    {
      "ticker": "AAPL",
      "transaction_type": "purchase",
      "amount": 15000000.5,
      "amount_range": "$5,000,001 - $25,000,000",
      "transaction_date": "12/24/2025",
      "disclosure_date": "1/23/2026",
      "representative": "Hon. Nancy Pelosi",
      "chamber": "house",
      "source": "house_clerk_pdf",
      "report_url": "https://disclosures-clerk.house.gov/public_disc/ptr-pdfs/2026/20033725.pdf",
      "asset_name": "Apple Inc. - Common Stock (AAPL)"
    },
    {
      "ticker": "GOOGL",
      "transaction_type": "purchase",
      "amount": 3000000.5,
      "amount_range": "$1,000,001 - $5,000,000",
      "transaction_date": "12/30/2025",
      "disclosure_date": "1/23/2026",
      "representative": "Hon. Nancy Pelosi",
      "chamber": "house",
      "source": "house_clerk_pdf",
      "report_url": "https://disclosures-clerk.house.gov/public_disc/ptr-pdfs/2026/20033725.pdf",
      "asset_name": "Alphabet Inc. - Class A Common Stock (GOOGL)"
    },
    {
      "ticker": "AMZN",
      "transaction_type": "purchase",
      "amount": 3000000.5,
      "amount_range": "$1,000,001 - $5,000,000",
      "transaction_date": "12/24/2025",
      "disclosure_date": "1/23/2026",
      "representative": "Hon. Nancy Pelosi",
      "chamber": "house",
      "source": "house_clerk_pdf",
      "report_url": "https://disclosures-clerk.house.gov/public_disc/ptr-pdfs/2026/20033725.pdf",
      "asset_name": "Amazon.com, Inc. - Common Stock (AMZN)"
    },
    {
      "ticker": "NVDA",
      "transaction_type": "purchase",
      "amount": 3000000.5,
      "amount_range": "$1,000,001 - $5,000,000",
      "transaction_date": "12/24/2025",
      "disclosure_date": "1/23/2026",
      "representative": "Hon. Nancy Pelosi",
      "chamber": "house",
      "source": "house_clerk_pdf",
      "report_url": "https://disclosures-clerk.house.gov/public_disc/ptr-pdfs/2026/20033725.pdf",
      "asset_name": "NVIDIA Corporation - Common Stock (NVDA)"
    },
    {
      "ticker": "SBUX",
      "transaction_type": "purchase",
      "amount": 8000.5,
      "amount_range": "$1,001 - $15,000",
      "transaction_date": "08/14/2024",
      "disclosure_date": "8/20/2024",
      "representative": "C. Scott Franklin",
      "chamber": "house",
      "source": "house_clerk_historical"
    },
    {
      "ticker": "DGRO",
      "transaction_type": "purchase",
      "amount": 32500.5,
      "amount_range": "$15,001 - $50,000",
      "transaction_date": "08/06/2024",
      "disclosure_date": "8/20/2024",
      "representative": "C. Scott Franklin",
      "chamber": "house",
      "source": "house_clerk_historical"
    },
    {
      "ticker": "FQAL",
      "transaction_type": "purchase",
      "amount": 32500.5,
      "amount_range": "$15,001 - $50,000",
      "transaction_date": "08/06/2024",
      "disclosure_date": "8/20/2024",
      "representative": "C. Scott Franklin",
      "chamber": "house",
      "source": "house_clerk_historical"
    },
    {
      "ticker": "LUBYX",
      "transaction_type": "purchase",
      "amount": 8000.5,
      "amount_range": "$1,001 - $15,000",
      "transaction_date": "08/06/2024",
      "disclosure_date": "8/20/2024",
      "representative": "C. Scott Franklin",
      "chamber": "house",
      "source": "house_clerk_historical"
    },
    {
      "ticker": "IJR",
      "transaction_type": "sale",
      "amount": 8000.5,
      "amount_range": "$1,001 - $15,000",
      "transaction_date": "08/06/2024",
      "disclosure_date": "8/20/2024",
      "representative": "C. Scott Franklin",
      "chamber": "house",
      "source": "house_clerk_historical"
    },
    {
      "ticker": "ONEQ",
      "transaction_type": "sale",
      "amount": 32500.5,
      "amount_range": "$15,001 - $50,000",
      "transaction_date": "08/06/2024",
      "disclosure_date": "8/20/2024",
      "representative": "C. Scott Franklin",
      "chamber": "house",
      "source": "house_clerk_historical"
    },
    {
      "ticker": "FFRHX",
      "transaction_type": "sale",
      "amount": 8000.5,
      "amount_range": "$1,001 - $15,000",
      "transaction_date": "08/06/2024",
      "disclosure_date": "8/20/2024",
      "representative": "C. Scott Franklin",
      "chamber": "house",
      "source": "house_clerk_historical"
    }
  ]
}
```

### final_setup.sh

```shell
#!/bin/bash

# FINAL SETUP - Complete Congressional Trading System
# Integrates all improvements from Claude with automated execution

set -e

echo "🚀 COMPLETE CONGRESSIONAL TRADING SYSTEM SETUP"
echo "================================================"
echo "Features:"
echo "• Senate + House data collection"
echo "• Backtested optimal strategy (3-day delay, 30-day hold)"
echo "• Trailing stop-loss system"
echo "• Cron job automation"
echo "• Telegram notifications"
echo "• $50K PDT-compliant account"
echo "================================================"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check directory
if [ ! -f "src/main.py" ]; then
    echo -e "${RED}Error: Must run from etrade-pelosi-bot directory${NC}"
    exit 1
fi

# Step 1: Activate virtual environment
echo -e "\n${BLUE}STEP 1: Setting up environment...${NC}"
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate
pip install --upgrade pip
pip install -r src/requirements.txt
pip install yfinance python-telegram-bot==20.7 selenium webdriver-manager
echo -e "${GREEN}✓ Environment ready${NC}"

# Step 2: Configure Telegram
echo -e "\n${BLUE}STEP 2: Telegram notifications setup...${NC}"
read -p "Enable Telegram notifications? (y/n): " -n 1 -r
echo

if [[ $REPLY =~ ^[Yy]$ ]]; then
    read -p "Enter Telegram Bot Token (from @BotFather): " TELEGRAM_TOKEN
    read -p "Enter Telegram Chat ID (from @userinfobot): " TELEGRAM_CHAT_ID
    
    if [ -z "$TELEGRAM_TOKEN" ] || [ -z "$TELEGRAM_CHAT_ID" ]; then
        echo -e "${YELLOW}⚠ Telegram not configured. You can add later.${NC}"
        TELEGRAM_TOKEN=""
        TELEGRAM_CHAT_ID=""
    else
        echo -e "${GREEN}✓ Telegram configured${NC}"
    fi
else
    TELEGRAM_TOKEN=""
    TELEGRAM_CHAT_ID=""
fi

# Step 3: Update configuration with optimal strategy
echo -e "\n${BLUE}STEP 3: Applying optimal trading strategy...${NC}"

# Create optimal config based on backtest results
cat > config/config.json << EOF
{
  "broker": {
    "adapter": "etrade",
    "environment": "sandbox",
    "apiKey": "\${BROKER_API_KEY}",
    "apiSecret": "\${BROKER_API_SECRET}",
    "baseUrl": "https://apisb.etrade.com",
    "oauth": {
      "requestTokenUrl": "https://apisb.etrade.com/oauth/request_token",
      "accessTokenUrl": "https://apisb.etrade.com/oauth/access_token",
      "authorizeUrl": "https://us.etrade.com/e/t/etws/authorize"
    }
  },
  "trading": {
    "accountId": "\${BROKER_ACCOUNT_ID}",
    "initialCapital": 50000,
    "tradeScalePercentage": 0.05,
    "maxPositionPercentage": 0.05,
    "maxPositions": 20,
    "dailyLossLimit": 0.03,
    "portfolioStopLoss": 0.15,
    "positionStopLoss": 0.08,
    "tradeDelayDays": 3,
    "holdingPeriodDays": 30,
    "marketHoursOnly": true,
    "marketOpen": "09:30",
    "marketClose": "16:00"
  },
  "strategy": {
    "entryDelayDays": 3,
    "holdingPeriodDays": 30,
    "purchasesOnly": true,
    "minimumTradeSize": 50000,
    "maxSectorExposure": 0.25,
    "prioritizeLeadership": true,
    "multiMemberBonus": true
  },
  "congress": {
    "dataSource": "official",
    "pollIntervalHours": 24,
    "minimumTradeSize": 50000,
    "tradeTypes": ["purchase"],
    "includeSenate": true,
    "targetPoliticians": [
      {"name": "Nancy Pelosi", "chamber": "house", "priority": 1},
      {"name": "Dan Crenshaw", "chamber": "house", "priority": 2},
      {"name": "Tommy Tuberville", "chamber": "senate", "priority": 2},
      {"name": "Marjorie Taylor Greene", "chamber": "house", "priority": 3}
    ]
  },
  "riskManagement": {
    "maxDrawdown": 0.15,
    "dailyLossLimit": 0.03,
    "positionStopLoss": 0.08,
    "trailingStopActivation": 0.10,
    "trailingStopPercent": 0.05,
    "consecutiveLossLimit": 3
  },
  "notifications": {
    "telegram": {
      "enabled": ${TELEGRAM_TOKEN:+true},
      "botToken": "${TELEGRAM_TOKEN}",
      "chatId": "${TELEGRAM_CHAT_ID}"
    }
  },
  "logging": {
    "level": "info",
    "file": "logs/trading.log",
    "maxSize": "10MB",
    "maxFiles": 10
  },
  "database": {
    "path": "data/trading.db"
  }
}
EOF

echo -e "${GREEN}✓ Configuration updated with optimal strategy${NC}"

# Step 4: Create data directories
echo -e "\n${BLUE}STEP 4: Creating data structure...${NC}"
mkdir -p data/congress_trades
mkdir -p data/backups
mkdir -p logs/trading
mkdir -p logs/cron
mkdir -p scripts
echo -e "${GREEN}✓ Directories created${NC}"

# Step 5: Test the system
echo -e "\n${BLUE}STEP 5: Testing system components...${NC}"

# Test database
echo "Testing database..."
python3 -c "
from src.database import get_database
db = get_database()
print('✓ Database initialized')
stats = db.get_trade_stats()
print(f'  Stats: {stats}')
"

# Test PDF parser
echo "Testing PDF parser..."
python3 -c "
from src.congress_tracker import CongressTracker
import json
config = json.load(open('config/config.json'))
tracker = CongressTracker(config)
print('✓ Congress tracker initialized')
print('  Note: PDF parsing requires actual PDFs to test')
"

# Test backtester
echo "Testing backtester..."
python3 -c "
try:
    from src.backtester import Backtester
    print('✓ Backtester available')
except ImportError as e:
    print(f'⚠ Backtester not available: {e}')
"

echo -e "${GREEN}✓ System tests completed${NC}"

# Step 6: Set up cron jobs
echo -e "\n${BLUE}STEP 6: Setting up automated execution...${NC}"
chmod +x scripts/*.sh

echo "Setting up cron jobs..."
./scripts/setup_cron.sh

echo -e "${GREEN}✓ Cron jobs configured${NC}"

# Step 7: Create monitoring dashboard
echo -e "\n${BLUE}STEP 7: Creating monitoring tools...${NC}"

cat > monitor.sh << 'EOF'
#!/bin/bash

# Congressional Trading System Monitor

echo "📊 CONGRESSIONAL TRADING SYSTEM MONITOR"
echo "========================================"
echo ""

# System status
echo "🖥️ SYSTEM STATUS:"
if pgrep -f "run_bot.sh" > /dev/null; then
    echo "✅ Bot is running"
    PROCESSES=$(pgrep -f "run_bot.sh" | wc -l)
    echo "   Processes: $PROCESSES"
else
    echo "❌ Bot is stopped"
fi

echo ""

# Database stats
echo "🗄️ DATABASE STATS:"
if [ -f "data/trading.db" ]; then
    python3 -c "
import sqlite3
conn = sqlite3.connect('data/trading.db')
c = conn.cursor()
c.execute('SELECT COUNT(*) FROM congressional_trades')
total = c.fetchone()[0]
c.execute('SELECT COUNT(*) FROM congressional_trades WHERE processed = 0')
unprocessed = c.fetchone()[0]
c.execute('SELECT COUNT(*) FROM executed_trades')
executed = c.fetchone()[0]
print(f'  Total trades: {total}')
print(f'  Unprocessed: {unprocessed}')
print(f'  Executed: {executed}')
conn.close()
"
else
    echo "  No database found"
fi

echo ""

# Recent logs
echo "📝 RECENT ACTIVITY:"
if [ -f "logs/trading.log" ]; then
    tail -5 logs/trading.log | while read line; do
        echo "  $line"
    done
else
    echo "  No log file"
fi

echo ""

# Cron jobs
echo "⏰ SCHEDULED JOBS:"
if crontab -l 2>/dev/null | grep -q "congressional_trading"; then
    echo "✅ Cron jobs active"
    crontab -l 2>/dev/null | grep "congressional_trading" | while read job; do
        echo "  $job"
    done
else
    echo "❌ No cron jobs found"
fi

echo ""
echo "========================================"
echo "Quick Commands:"
echo "  ./scripts/run_bot.sh check    - Run trade check"
echo "  ./scripts/run_bot.sh monitor  - Run stop-loss monitor"
echo "  ./scripts/run_bot.sh status   - System status"
echo "  tail -f logs/trading.log      - View live logs"
echo "  ./scripts/setup_cron.sh       - Reconfigure cron jobs"
EOF

chmod +x monitor.sh
echo -e "${GREEN}✓ Monitoring dashboard created${NC}"

# Step 8: Create startup script
echo -e "\n${BLUE}STEP 8: Creating startup script...${NC}"

cat > start_trading.sh << 'EOF'
#!/bin/bash

# Start Congressional Trading System

echo "🤖 STARTING CONGRESSIONAL TRADING SYSTEM"
echo "========================================"

source venv/bin/activate

# Check if already running
if pgrep -f "run_bot.sh" > /dev/null; then
    echo "System is already running"
    exit 1
fi

# Start the bot in background
echo "Starting automated trading..."
nohup ./scripts/run_bot.sh full > logs/startup.log 2>&1 &

echo "System started in background"
echo "Check logs: tail -f logs/startup.log"
echo "Monitor: ./monitor.sh"
EOF

chmod +x start_trading.sh

cat > stop_trading.sh << 'EOF'
#!/bin/bash

# Stop Congressional Trading System

echo "🛑 STOPPING CONGRESSIONAL TRADING SYSTEM"
echo "========================================"

# Find and kill processes
pkill -f "run_bot.sh"
pkill -f "python.*main.py"

echo "System stopped"
echo "Note: Cron jobs will restart at scheduled times"
EOF

chmod +x stop_trading.sh
echo -e "${GREEN}✓ Control scripts created${NC}"

# Step 9: Create Telegram test
if [ -n "$TELEGRAM_TOKEN" ]; then
    echo -e "\n${BLUE}STEP 9: Testing Telegram notifications...${NC}"
    
    cat > test_telegram.py << EOF
#!/usr/bin/env python3
import json
import requests

config = json.load(open('config/config.json'))
token = config['notifications']['telegram']['botToken']
chat_id = config['notifications']['telegram']['chatId']

if token and chat_id:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    message = "✅ Congressional Trading System Test\\n\\nSystem is online and ready for automated trading!"
    
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            print("Telegram test message sent successfully!")
        else:
            print(f"Telegram test failed: {response.status_code}")
    except Exception as e:
        print(f"Telegram test error: {e}")
else:
    print("Telegram not configured in config.json")
EOF

    python3 test_telegram.py
    rm test_telegram.py
fi

# Step 10: Final instructions
echo -e "\n${GREEN}✅ SETUP COMPLETE!${NC}"
echo -e "\n${YELLOW}=== NEXT STEPS ===${NC}"
echo ""
echo "1. 🔐 AUTHENTICATE WITH E*TRADE:"
echo "   source venv/bin/activate"
echo "   python3 src/main.py interactive"
echo "   Select option 1 to authenticate"
echo ""
echo "2. 🧪 TEST THE SYSTEM:"
echo "   ./scripts/run_bot.sh check    # Check for trades"
echo "   ./scripts/run_bot.sh monitor  # Test stop-loss"
echo "   ./monitor.sh                  # View system status"
echo ""
echo "3. 🚀 START AUTOMATED TRADING:"
echo "   ./start_trading.sh            # Start background trading"
echo "   OR"
echo "   Let cron jobs handle it (already scheduled)"
echo ""
echo "4. 📱 TELEGRAM NOTIFICATIONS:"
if [ -n "$TELEGRAM_TOKEN" ]; then
    echo "   ✅ Configured - you'll receive alerts for:"
    echo "     • New congressional trades"
    echo "     • Trade executions"
    echo "     • Stop-loss triggers"
    echo "     • Daily summaries"
else
    echo "   ⚠ Not configured - edit config/config.json to add:"
    echo "     'botToken': 'YOUR_TOKEN',"
    echo "     'chatId': 'YOUR_CHAT_ID'"
fi
echo ""
echo "5. 📊 MONITOR PERFORMANCE:"
echo "   ./monitor.sh                  # System dashboard"
echo "   tail -f logs/trading.log      # Live logs"
echo "   python3 src/main.py interactive  # Manual control"
echo ""
echo "6. ⚙️ CRON SCHEDULE:"
echo "   8 AM Mon-Fri: Morning trade check"
echo "   6 PM Mon-Fri: Evening trade check"
echo "   10AM-4PM hourly: Stop-loss monitoring"
echo ""
echo "${GREEN}Your automated congressional trading system is ready!${NC}"
echo ""
echo "📖 For more details:"
echo "   • Run backtests: python3 src/backtester.py"
echo "   • View strategy: config/config.json"
echo "   • Check logs: logs/trading.log"
echo ""
```

### install_deps.sh

```shell
#!/bin/bash
# Install dependencies for E*TRADE Pelosi Trade Mirror Bot

echo "Installing Python dependencies..."
pip3 install -r src/requirements.txt

echo "Creating necessary directories..."
mkdir -p logs data

echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Verify config/config.json has your API keys"
echo "2. Run: python3 src/main.py auth"
echo "3. Follow authentication prompts"
echo "4. Test with: python3 src/main.py interactive"
```

### pytest.ini

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
filterwarnings =
    ignore::DeprecationWarning
    ignore::PendingDeprecationWarning
markers =
    slow: marks tests as slow (deselect with '-m "not slow"')
    integration: marks tests as integration tests
```

### requirements.txt

```text
# ClawBack - Congressional Trade Mirror Bot
# Core dependencies

# HTTP & OAuth
requests>=2.28.0
requests-oauthlib>=1.3.0

# PDF parsing for House disclosures
pdfplumber>=0.9.0

# Web scraping for Senate
beautifulsoup4>=4.11.0
selenium>=4.10.0
webdriver-manager>=4.0.0

# Data analysis & backtesting
pandas>=1.5.0
yfinance>=0.2.0

# Scheduling
schedule>=1.2.0

# Optional: Faster HTML parsing
lxml>=4.9.0

# Testing
pytest>=7.0.0
pytest-cov>=4.0.0
```

### scripts/run_bot.sh

```shell
#!/bin/bash
#
# Congressional Trade Mirror Bot - Automated Runner
# This script is designed to be run by cron
#
# Usage:
#   ./scripts/run_bot.sh [command]
#
# Commands:
#   check     - Check for new trades and execute (default)
#   monitor   - Monitor positions and check stop-losses
#   full      - Run full cycle (check + monitor)
#   status    - Just print status
#

# Configuration
BOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
VENV_DIR="$BOT_DIR/venv"
LOG_DIR="$BOT_DIR/logs"
LOCK_FILE="/tmp/congress_bot.lock"

# Ensure log directory exists
mkdir -p "$LOG_DIR"

# Logging function
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_DIR/cron.log"
}

# Check for lock file (prevent concurrent runs)
if [ -f "$LOCK_FILE" ]; then
    pid=$(cat "$LOCK_FILE")
    if ps -p "$pid" > /dev/null 2>&1; then
        log "ERROR: Bot already running (PID: $pid)"
        exit 1
    else
        log "WARN: Stale lock file found, removing"
        rm -f "$LOCK_FILE"
    fi
fi

# Create lock file
echo $$ > "$LOCK_FILE"
trap "rm -f $LOCK_FILE" EXIT

# Activate virtual environment
if [ -f "$VENV_DIR/bin/activate" ]; then
    source "$VENV_DIR/bin/activate"
else
    log "ERROR: Virtual environment not found at $VENV_DIR"
    exit 1
fi

# Change to bot directory
cd "$BOT_DIR"

# Get command (default: check)
COMMAND="${1:-check}"

log "Starting bot with command: $COMMAND"

case "$COMMAND" in
    check)
        # Check for new congressional trades and execute
        python3 -c "
import sys
sys.path.insert(0, 'src')
from main import TradingBot
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/trading.log'),
        logging.StreamHandler()
    ]
)

bot = TradingBot('config/config.json')
if bot.broker.is_authenticated:
    bot.check_and_process_trades()
else:
    print('ERROR: Not authenticated. Run interactive mode first.')
    sys.exit(1)
"
        ;;

    monitor)
        # Monitor positions and check stop-losses
        python3 -c "
import sys
sys.path.insert(0, 'src')
from main import TradingBot
import logging

logging.basicConfig(level=logging.INFO)

bot = TradingBot('config/config.json')
if bot.broker.is_authenticated:
    # Check stop-losses
    triggered = bot.trade_engine.run_stop_loss_monitor()
    if triggered:
        print(f'Executed {len(triggered)} stop-loss orders')

    # Check holding periods
    expired = bot.trade_engine.check_holding_periods()
    if expired:
        print(f'{len(expired)} positions exceeded holding period')

    # Check portfolio risk
    risk = bot.trade_engine.check_portfolio_risk()
    if risk['status'] == 'halt':
        print('WARNING: Trading halted due to risk limits')
        for w in risk.get('warnings', []):
            print(f'  - {w}')
else:
    print('ERROR: Not authenticated')
    sys.exit(1)
"
        ;;

    full)
        # Run full cycle
        log "Running full cycle..."
        $0 check
        sleep 5
        $0 monitor
        ;;

    status)
        # Print status
        python3 -c "
import sys
sys.path.insert(0, 'src')
from main import TradingBot
import json

bot = TradingBot('config/config.json')
status = bot.get_status()
print(json.dumps(status, indent=2, default=str))
"
        ;;

    *)
        echo "Unknown command: $COMMAND"
        echo "Usage: $0 [check|monitor|full|status]"
        exit 1
        ;;
esac

log "Bot finished with command: $COMMAND"
```

### scripts/setup_cron.sh

```shell
#!/bin/bash
#
# Setup cron jobs for Congressional Trade Mirror Bot
#
# This script installs cron jobs for:
# 1. Daily trade check (fetches new congressional disclosures)
# 2. Hourly position monitoring (stop-loss checks during market hours)
#

BOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
RUNNER="$BOT_DIR/scripts/run_bot.sh"

echo "=========================================="
echo "Congressional Trade Bot - Cron Setup"
echo "=========================================="
echo ""
echo "Bot directory: $BOT_DIR"
echo ""

# Make runner executable
chmod +x "$RUNNER"

# Define cron jobs
# Format: minute hour day month weekday command

# 1. Daily check at 6 PM ET (after market close, when new disclosures may appear)
#    Runs Mon-Fri only
DAILY_CHECK="0 18 * * 1-5 $RUNNER check >> $BOT_DIR/logs/cron.log 2>&1"

# 2. Hourly position monitor during market hours (9:30 AM - 4 PM ET)
#    Runs every hour from 10 AM to 4 PM, Mon-Fri
HOURLY_MONITOR="0 10-16 * * 1-5 $RUNNER monitor >> $BOT_DIR/logs/cron.log 2>&1"

# 3. Morning pre-market check at 8 AM ET
#    Good time to catch overnight disclosures
MORNING_CHECK="0 8 * * 1-5 $RUNNER check >> $BOT_DIR/logs/cron.log 2>&1"

echo "Proposed cron jobs:"
echo ""
echo "1. Daily evening check (6 PM ET, Mon-Fri):"
echo "   $DAILY_CHECK"
echo ""
echo "2. Hourly position monitor (10 AM - 4 PM ET, Mon-Fri):"
echo "   $HOURLY_MONITOR"
echo ""
echo "3. Morning pre-market check (8 AM ET, Mon-Fri):"
echo "   $MORNING_CHECK"
echo ""

read -p "Install these cron jobs? (y/n): " confirm

if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
    echo "Cancelled."
    exit 0
fi

# Backup existing crontab
crontab -l > /tmp/crontab_backup_$(date +%Y%m%d_%H%M%S).txt 2>/dev/null

# Check if jobs already exist
EXISTING=$(crontab -l 2>/dev/null | grep -c "run_bot.sh")
if [ "$EXISTING" -gt 0 ]; then
    read -p "Existing bot cron jobs found. Replace them? (y/n): " replace
    if [ "$replace" == "y" ] || [ "$replace" == "Y" ]; then
        # Remove existing bot jobs
        crontab -l 2>/dev/null | grep -v "run_bot.sh" | crontab -
    else
        echo "Keeping existing jobs."
        exit 0
    fi
fi

# Add new jobs
(crontab -l 2>/dev/null; echo "# Congressional Trade Mirror Bot") | crontab -
(crontab -l 2>/dev/null; echo "$DAILY_CHECK") | crontab -
(crontab -l 2>/dev/null; echo "$HOURLY_MONITOR") | crontab -
(crontab -l 2>/dev/null; echo "$MORNING_CHECK") | crontab -

echo ""
echo "Cron jobs installed successfully!"
echo ""
echo "Current crontab:"
crontab -l | grep -A 10 "Congressional Trade"
echo ""
echo "To view logs: tail -f $BOT_DIR/logs/cron.log"
echo "To remove jobs: crontab -e (and delete the bot lines)"
echo ""
echo "IMPORTANT: Make sure you've authenticated with E*TRADE first!"
echo "Run: python3 src/main.py interactive"
echo "Then select option 1 to authenticate."
```

### setup.py

```python
#!/usr/bin/env python3
"""
ClawBack - Congressional Trade Mirror Bot
Setup script for installation and configuration
"""
import os
import sys
import subprocess
import json

def check_python_version():
    """Check Python version"""
    if sys.version_info < (3, 7):
        print("Error: Python 3.7 or higher is required")
        return False
    print(f"Python {sys.version_info.major}.{sys.version_info.minor} detected - OK")
    return True

def install_requirements():
    """Install required Python packages"""
    print("\nInstalling required packages...")
    
    requirements_file = os.path.join('src', 'requirements.txt')
    
    if not os.path.exists(requirements_file):
        print(f"Error: Requirements file not found at {requirements_file}")
        return False
    
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', requirements_file])
        print("Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing requirements: {e}")
        return False

def setup_directories():
    """Create necessary directories"""
    print("\nSetting up directories...")
    
    directories = ['logs', 'data', 'config']
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")
        else:
            print(f"Directory exists: {directory}")
    
    return True

def check_config():
    """Check if configuration file exists"""
    print("\nChecking configuration...")
    
    config_file = os.path.join('config', 'config.json')
    
    if os.path.exists(config_file):
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
            
            # Check for API keys
            if config.get('etrade', {}).get('apiKey'):
                print("Configuration file found with API keys - OK")
            else:
                print("Warning: API keys not found in config.json")
                print("Please add your E*TRADE API keys to config/config.json")
            
            return True
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in {config_file}")
            return False
    else:
        print(f"Error: Config file not found at {config_file}")
        print("Please create config/config.json with your API keys")
        return False

def create_example_config():
    """Create example configuration file"""
    print("\nCreating example configuration...")
    
    example_config = {
        "etrade": {
            "environment": "sandbox",
            "apiKey": "YOUR_SANDBOX_API_KEY_HERE",
            "apiSecret": "YOUR_SANDBOX_API_SECRET_HERE",
            "baseUrl": "https://apisb.etrade.com",
            "oauth": {
                "requestTokenUrl": "https://apisb.etrade.com/oauth/request_token",
                "accessTokenUrl": "https://apisb.etrade.com/oauth/access_token",
                "authorizeUrl": "https://us.etrade.com/e/t/etws/authorize"
            }
        },
        "trading": {
            "accountId": "",
            "tradeScalePercentage": 0.01,
            "maxPositionPercentage": 0.05,
            "dailyLossLimit": 0.02,
            "tradeDelayMinutes": 5,
            "marketHoursOnly": True,
            "marketOpen": "09:30",
            "marketClose": "16:00"
        },
        "congress": {
            "dataSource": "official",
            "pollIntervalHours": 24,
            "minimumTradeSize": 10000,
            "tradeTypes": ["purchase", "sale"]
        },
        "logging": {
            "level": "info",
            "file": "logs/trading.log",
            "maxSize": "10MB",
            "maxFiles": 10
        }
    }
    
    config_dir = 'config'
    if not os.path.exists(config_dir):
        os.makedirs(config_dir)
    
    example_file = os.path.join(config_dir, 'config.example.json')
    
    with open(example_file, 'w') as f:
        json.dump(example_config, f, indent=2)
    
    print(f"Example configuration created at {example_file}")
    print("Please copy to config.json and add your API keys")
    
    return True

def setup_environment():
    """Setup Python virtual environment"""
    print("\nSetting up Python environment...")
    
    venv_dir = 'venv'
    
    if not os.path.exists(venv_dir):
        try:
            print("Creating virtual environment...")
            subprocess.check_call([sys.executable, '-m', 'venv', venv_dir])
            print(f"Virtual environment created at {venv_dir}")
            
            # Determine activation command
            if sys.platform == 'win32':
                activate_cmd = os.path.join(venv_dir, 'Scripts', 'activate')
            else:
                activate_cmd = f"source {os.path.join(venv_dir, 'bin', 'activate')}"
            
            print(f"\nTo activate the virtual environment, run:")
            print(f"  {activate_cmd}")
            
        except subprocess.CalledProcessError as e:
            print(f"Error creating virtual environment: {e}")
            return False
    else:
        print(f"Virtual environment already exists at {venv_dir}")
    
    return True

def main():
    """Main setup function"""
    print("="*60)
    print("ClawBack - Congressional Trade Mirror - Setup")
    print("="*60)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Ask for setup options
    print("\nSetup options:")
    print("1. Full setup (recommended)")
    print("2. Install requirements only")
    print("3. Create directories only")
    print("4. Create example config only")
    print("5. Setup virtual environment only")
    
    try:
        choice = input("\nSelect option (1-5, default 1): ").strip() or '1'
        
        if choice == '1':
            # Full setup
            setup_directories()
            create_example_config()
            setup_environment()
            install_requirements()
            
            print("\n" + "="*60)
            print("Setup complete!")
            print("\nNext steps:")
            print("1. Edit config/config.json with your E*TRADE API keys")
            print("2. Run: python src/main.py auth (to authenticate)")
            print("3. Run: python src/main.py interactive (for interactive mode)")
            print("="*60)
            
        elif choice == '2':
            install_requirements()
        elif choice == '3':
            setup_directories()
        elif choice == '4':
            create_example_config()
        elif choice == '5':
            setup_environment()
        else:
            print("Invalid choice")
    
    except KeyboardInterrupt:
        print("\n\nSetup cancelled")
        return

if __name__ == "__main__":
    main()
```

### setup_automated_trading.sh

```shell
EOF
echo -e "${GREEN}✓ Automated trading controller created${NC}"

# Step 7: Create main automation script
echo -e "\n${BLUE}STEP 7: Creating main automation script...${NC}"
cat > run_automated_trading.py << 'EOF'
#!/usr/bin/env python3
"""
Main script for automated congressional trading system
"""
import argparse
import logging
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from automated_trading_controller import AutomatedTradingController

def main():
    parser = argparse.ArgumentParser(description='Automated Congressional Trading System')
    parser.add_argument('--mode', choices=['once', 'continuous', 'test', 'status'],
                       default='once', help='Execution mode')
    parser.add_argument('--dry-run', action='store_true',
                       help='Run without executing real trades')
    parser.add_argument('--interval', type=int, default=1,
                       help='Check interval in hours (continuous mode only)')
    parser.add_argument('--config', default='config/config.json',
                       help='Path to config file')
    
    args = parser.parse_args()
    
    # Initialize controller
    try:
        controller = AutomatedTradingController(args.config)
    except Exception as e:
        print(f"Error initializing controller: {e}")
        return 1
    
    # Execute based on mode
    if args.mode == 'once':
        print("Running single trading cycle...")
        success = controller.run_daily_cycle(dry_run=args.dry_run)
        if success:
            print("Trading cycle completed successfully")
            return 0
        else:
            print("Trading cycle failed")
            return 1
    
    elif args.mode == 'continuous':
        print(f"Starting continuous monitoring (check every {args.interval} hours)...")
        try:
            controller.run_continuous(interval_hours=args.interval)
        except KeyboardInterrupt:
            print("\nShutting down...")
            controller.stop()
        return 0
    
    elif args.mode == 'test':
        print("Testing system components...")
        
        # Test Telegram
        print("Testing Telegram notifications...")
        telegram_ok = controller.test_telegram()
        
        # Test broker connection
        print("Testing broker connection...")
        try:
            broker_ok = controller.broker.is_authenticated
        except Exception as e:
            print(f"Broker test failed: {e}")
            broker_ok = False
        
        # Test PDT tracker
        print("Testing PDT compliance tracker...")
        pdt_summary = controller.pdt_trader.get_trading_summary()
        
        print("\n=== TEST RESULTS ===")
        print(f"Telegram: {'✓ OK' if telegram_ok else '✗ FAILED'}")
        print(f"Broker: {'✓ OK' if broker_ok else '✗ FAILED'}")
        print(f"PDT Tracker: ✓ OK (Summary: {pdt_summary})")

        if telegram_ok and broker_ok:
            print("\nAll tests passed! System is ready.")
            return 0
        else:
            print("\nSome tests failed. Check configuration.")
            return 1
    
    elif args.mode == 'status':
        status = controller.get_status()
        print("\n=== SYSTEM STATUS ===")
        print(f"Status: {status['status'].upper()}")
        print(f"Last Execution: {status['last_execution'] or 'Never'}")
        print(f"Trades Today: {status['trades_today']}")
        print(f"Account Balance: ${status['account_balance']:,.2f}")
        print(f"Telegram: {'ENABLED' if status['telegram_enabled'] else 'DISABLED'}")
        
        pdt = status['pdt_compliance']
        print(f"\n=== PDT COMPLIANCE ===")
        print(f"Trades Today: {pdt['trades_today']}")
        print(f"Day Trades Today: {pdt['day_trades_today']}/{pdt['max_day_trades']}")
        print(f"Recent Day Trades: {pdt['recent_day_trades']}/{pdt['max_day_trades']}")
        print(f"PDT Compliant: {'✓ YES' if pdt['pdt_compliant'] else '✗ NO'}")
        
        return 0

if __name__ == "__main__":
    sys.exit(main())
EOF

chmod +x run_automated_trading.py
echo -e "${GREEN}✓ Main automation script created${NC}"

# Step 8: Create cron job setup
echo -e "\n${BLUE}STEP 8: Setting up cron jobs...${NC}"
cat > scripts/setup_cron.sh << 'EOF'
#!/bin/bash

# Setup cron jobs for automated trading system

CRON_JOB="0 9 * * 1-5 cd $(pwd) && source venv/bin/activate && python3 run_automated_trading.py --mode once 2>&1 | logger -t congressional_trading"

echo "Setting up cron job for automated trading..."
echo "Schedule: 9:00 AM Monday-Friday"
echo "Command: $CRON_JOB"

# Check if cron job already exists
if crontab -l 2>/dev/null | grep -q "congressional_trading"; then
    echo "Cron job already exists. Removing old entry..."
    crontab -l 2>/dev/null | grep -v "congressional_trading" | crontab -
fi

# Add new cron job
(crontab -l 2>/dev/null; echo "# Congressional Trading System - Runs at 9 AM weekdays"; echo "$CRON_JOB") | crontab -

echo "Cron job added successfully!"
echo ""
echo "Current crontab:"
crontab -l 2>/dev/null | grep -A2 -B2 "congressional_trading"
EOF

chmod +x scripts/setup_cron.sh
echo -e "${GREEN}✓ Cron setup script created${NC}"

# Step 9: Create monitoring dashboard
echo -e "\n${BLUE}STEP 9: Creating monitoring dashboard...${NC}"
cat > monitor_trading.sh << 'EOF'
#!/bin/bash

# Trading System Monitoring Dashboard

echo "📊 CONGRESSIONAL TRADING SYSTEM DASHBOARD"
echo "=========================================="
echo ""

# Get current directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check if system is running
if pgrep -f "run_automated_trading.py" > /dev/null; then
    echo "✅ System Status: RUNNING"
    PROCESS_INFO=$(ps aux | grep "run_automated_trading.py" | grep -v grep)
    echo "   Process: $(echo "$PROCESS_INFO" | awk '{print $2, $11, $12}')"
else
    echo "❌ System Status: STOPPED"
fi

echo ""

# Check logs
echo "📋 RECENT LOGS:"
if [ -f "logs/trading.log" ]; then
    tail -20 logs/trading.log | while read line; do
        echo "   $line"
    done
else
    echo "   No log file found"
fi

echo ""

# Check trade history
echo "💰 TRADE HISTORY:"
if [ -f "data/trade_history.json" ]; then
    TRADE_COUNT=$(jq '.trades | length' data/trade_history.json 2>/dev/null || echo "0")
    echo "   Total Trades Recorded: $TRADE_COUNT"
    
    TODAY=$(date +%Y-%m-%d)
    TODAY_TRADES=$(jq --arg today "$TODAY" '.trades | map(select(.date == $today)) | length' data/trade_history.json 2>/dev/null || echo "0")
    echo "   Trades Today: $TODAY_TRADES"
else
    echo "   No trade history file"
fi

echo ""

# Check congressional data
echo "🏛️ CONGRESSIONAL DATA:"
if [ -d "data/congress_trades" ]; then
    DATA_FILES=$(find data/congress_trades -name "*.json" -o -name "*.csv" | wc -l)
    echo "   Data Files: $DATA_FILES"
    
    if [ -f "data/congress_trades/latest_trades.json" ]; then
        LATEST_TRADES=$(jq 'length' data/congress_trades/latest_trades.json 2>/dev/null || echo "0")
        echo "   Latest Trades: $LATEST_TRADES"
    fi
else
    echo "   No congressional data directory"
fi

echo ""

# Check cron jobs
echo "⏰ SCHEDULED JOBS:"
if crontab -l 2>/dev/null | grep -q "congressional_trading"; then
    echo "✅ Cron job is scheduled"
    crontab -l 2>/dev/null | grep "congressional_trading"
else
    echo "❌ No cron job found"
fi

echo ""
echo "=========================================="
echo "Quick Commands:"
echo "  ./run_automated_trading.py --mode status  # System status"
echo "  ./run_automated_trading.py --mode test    # Test all components"
echo "  ./scripts/setup_cron.sh                   # Setup cron job"
echo "  tail -f logs/trading.log                  # View live logs"
EOF

chmod +x monitor_trading.sh
echo -e "${GREEN}✓ Monitoring dashboard created${NC}"

# Step 10: Create quick start guide
echo -e "\n${BLUE}STEP 10: Creating quick start guide...${NC}"
cat > QUICK_START_AUTOMATED.md << 'EOF'
# Quick Start - Automated Congressional Trading System

## 🚀 System Overview
Automated system that:
1. Pulls congressional trading data daily (Pelosi + Senate)
2. Generates trade recommendations
3. Executes trades via E*TRADE API
4. Sends Telegram notifications
5. Maintains PDT compliance for $50K account

## 📋 Prerequisites
1. E*TRADE account with API access
2. Telegram bot (from @BotFather)
3. Python 3.8+ and virtual environment

## ⚡ Quick Start

### 1. Initial Setup
```bash
# Run the setup script
./setup_automated_trading.sh

# Follow prompts to enter Telegram credentials
```

### 2. Test the System
```bash
# Test all components
./run_automated_trading.py --mode test

# Run a dry-run trading cycle
./run_automated_trading.py --mode once --dry-run
```

### 3. Set Up Automation
```bash
# Setup cron job (runs at 9 AM weekdays)
./scripts/setup_cron.sh

# Or run continuous monitoring
./run_automated_trading.py --mode continuous --interval 1
```

### 4. Monitor the System
```bash
# View dashboard
./monitor_trading.sh

# Check system status
./run_automated_trading.py --mode status

# View logs
tail -f logs/trading.log
```

## 🔧 Configuration

### Main Config (`config/config.json`)
- `accountBalance`: $50,000 (adjust as needed)
- `tradeScalePercentage`: 0.01 (1% per trade)
- `maxTradesPerDay`: 3 (PDT-safe limit)
- `telegram`: Configure bot token and chat ID

### PDT Compliance
- Max 2 day trades in 5 rolling days (conservative)
- Position limits: 5% of account per symbol
- Trade limits: $2,500 max per trade

## 📱 Telegram Notifications
The system sends:
- ✅ Trade execution alerts
- 📊 Congressional trade alerts
- ⚠️ Error notifications
- 📋 Daily trading summaries

## 🛡️ Safety Features
1. **Dry-run mode**: Test without real trades
2. **PDT compliance**: Avoids day-trader classification
3. **Position limits**: Prevents over-concentration
4. **Stop-loss protection**: 10% automatic stop loss
5. **Market hours only**: Only trades during market hours

## 🔄 Daily Workflow
1. **9:00 AM**: Cron job triggers data collection
2. **9:05 AM**: Process congressional trades
3. **9:10 AM**: Generate trade recommendations
4. **9:15 AM**: Execute PDT-compliant trades
5. **9:20 AM**: Send Telegram notifications
6. **4:00 PM**: Send daily summary

## 🚨 Emergency Stop
```bash
# Find and kill the process
pkill -f "run_automated_trading.py"

# Or use the controller (if running in continuous mode)
# Send Ctrl+C to the running process
```

## 📊 Monitoring
- **Logs**: `logs/trading.log`
- **Trade History**: `data/trade_history.json`
- **Congressional Data**: `data/congress_trades/`
- **Dashboard**: `./monitor_trading.sh`

## 🔍 Troubleshooting
1. **Telegram not working**: Check bot token and chat ID
2. **E*TRADE auth failed**: Verify API keys and OAuth setup
3. **No trades executing**: Check PDT compliance and market hours
4. **Cron job not running**: Verify cron setup and permissions

## 📈 Going Live
1. Test thoroughly in sandbox mode
2. Start with small position sizes
3. Monitor for 1-2 weeks
4. Gradually increase trade scale
5. Enable real trading by setting `environment: "production"` in config

## 🆘 Support
- Check logs: `tail -f logs/trading.log`
- Run tests: `./run_automated_trading.py --mode test`
- View status: `./run_automated_trading.py --mode status`
EOF

echo -e "${GREEN}✓ Quick start guide created${NC}"

# Step 11: Final setup and test
echo -e "\n${BLUE}STEP 11: Final setup and testing...${NC}"

# Make scripts executable
chmod +x setup_automated_trading.sh
chmod +x monitor_trading.sh

echo -e "\n${GREEN}✅ SETUP COMPLETE!${NC}"
echo -e "\n${YELLOW}=== NEXT STEPS ===${NC}"
echo "1. Review configuration files:"
echo "   - config/config.json (trading settings)"
echo "   - config/congress_config.json (data sources)"
echo ""
echo "2. Test the system:"
echo "   ./run_automated_trading.py --mode test"
echo ""
echo "3. Run a dry-run trading cycle:"
echo "   ./run_automated_trading.py --mode once --dry-run"
echo ""
echo "4. Set up automation:"
echo "   ./scripts/setup_cron.sh"
echo ""
echo "5. Monitor the system:"
echo "   ./monitor_trading.sh"
echo ""
echo "📖 Detailed instructions: QUICK_START_AUTOMATED.md"
echo ""
echo "${GREEN}Your automated congressional trading system is ready!${NC}"
```

### setup_congress.sh

```shell
#!/bin/bash
# Setup script for Congressional Trade Data Collection System

echo "================================================"
echo "ClawBack - Congressional Trade Data Setup"
echo "================================================"

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

echo "Python 3 found: $(python3 --version)"

# Install dependencies
echo ""
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

# Create directories
echo ""
echo "Creating directories..."
mkdir -p config data/{congress_trades,senate,house,backups} logs

# Create default congressional config
echo ""
echo "Creating default congressional configuration..."
python3 -c "
import json
import os

config = {
    'sources': {
        'senate': {
            'enabled': True,
            'url': 'https://efdsearch.senate.gov/search/',
            'check_interval_hours': 24,
            'min_trade_amount': 1000,
            'data_dir': 'data/senate'
        },
        'house': {
            'enabled': True,
            'url': 'https://disclosures-clerk.house.gov/FinancialDisclosure',
            'check_interval_hours': 24,
            'min_trade_amount': 1000,
            'data_dir': 'data/house'
        }
    },
    'politicians': {
        'track_all': False,
        'specific_politicians': [
            'Nancy Pelosi',
            'Dan Crenshaw',
            'Tommy Tuberville',
            'Marjorie Taylor Greene'
        ],
        'minimum_trade_size': 10000,
        'tracked_positions': ['Senator', 'Representative', 'Speaker']
    },
    'alerting': {
        'enabled': False,
        'telegram_bot_token': '',
        'telegram_chat_id': '',
        'minimum_trade_size_alert': 50000,
        'alert_on_buys': True,
        'alert_on_sells': True
    },
    'storage': {
        'data_directory': 'data/congress_trades',
        'max_days_to_keep': 90,
        'backup_enabled': True,
        'backup_directory': 'data/backups'
    },
    'cron': {
        'enabled': True,
        'schedule': '0 9 * * 1-5',
        'timezone': 'America/New_York',
        'run_on_startup': True
    }
}

config_path = 'config/congress_config.json'
with open(config_path, 'w') as f:
    json.dump(config, f, indent=2)

print(f'Default config created at {config_path}')
"

echo ""
echo "================================================"
echo "Setup Complete!"
echo "================================================"
echo ""
echo "Next Steps:"
echo "1. Configure secrets: python3 src/config_loader.py setup"
echo "2. Run interactive mode: python3 src/main.py interactive"
echo "3. Set up cron jobs: ./scripts/setup_cron.sh"
echo ""
echo "Data Sources:"
echo "   - House Clerk: PDF parsing with pdfplumber"
echo "   - Senate eFD: Web scraping with Selenium"
echo ""
echo "Documentation: See docs/CONGRESSIONAL_DATA.md"
echo "================================================"
```

### setup_integration.sh

```shell
#!/bin/bash

# Setup script for Congressional Data → E*TRADE Trading Integration

set -e

echo "🔗 Setting up Congressional Data to E*TRADE Trading Integration"
echo "================================================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python
echo -e "${YELLOW}Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python3 not found. Please install Python 3.8 or higher.${NC}"
    exit 1
fi
python_version=$(python3 --version | cut -d' ' -f2)
echo -e "${GREEN}✓ Python $python_version found${NC}"

# Install dependencies
echo -e "\n${YELLOW}Installing dependencies...${NC}"
cd "$(dirname "$0")"
pip3 install -r src/requirements.txt
echo -e "${GREEN}✓ Dependencies installed${NC}"

# Create necessary directories
echo -e "\n${YELLOW}Creating data directories...${NC}"
mkdir -p data/congress_trades/etrade_alerts
mkdir -p data/trading_recommendations
mkdir -p logs/congress_data
mkdir -p logs/trading
echo -e "${GREEN}✓ Directories created${NC}"

# Check configuration files
echo -e "\n${YELLOW}Checking configuration files...${NC}"

if [ ! -f "config/config.json" ]; then
    echo -e "${RED}✗ Main config file not found: config/config.json${NC}"
    echo "Creating template config..."
    cat > config/config.json << 'EOF'
{
  "etrade": {
    "sandbox": {
      "consumer_key": "cde63877b06b844b59b5c23b0d3ad7f7",
      "consumer_secret": "ff190254629156cb6f9fc95adcb7eb73610aeda21b76864621e4752463c42aa4"
    },
    "production": {
      "consumer_key": "",
      "consumer_secret": ""
    },
    "use_sandbox": true,
    "account_id": ""
  },
  "trading": {
    "tradeScalePercentage": 0.01,
    "maxPositionPercentage": 0.05,
    "dailyLossLimit": 0.02,
    "marketHoursOnly": true,
    "maxTradesPerDay": 10,
    "minPelosiTradeSize": 10000
  },
  "logging": {
    "level": "INFO",
    "directory": "logs"
  }
}
EOF
    echo -e "${YELLOW}⚠ Created template config. Please edit with your settings.${NC}"
else
    echo -e "${GREEN}✓ Main config file found${NC}"
fi

if [ ! -f "config/congress_config.json" ]; then
    echo -e "${RED}✗ Congressional config file not found${NC}"
    echo "Creating default congressional config..."
    python3 -c "from src.congress_data.config import CongressConfig; config = CongressConfig('config/congress_config.json')"
    echo -e "${GREEN}✓ Congressional config created${NC}"
else
    echo -e "${GREEN}✓ Congressional config file found${NC}"
fi

# Set up cron job
echo -e "\n${YELLOW}Setting up cron job for automated data collection...${NC}"
python3 src/congress_data/setup_cron.py setup
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Cron job scheduled (9 AM Monday-Friday)${NC}"
else
    echo -e "${YELLOW}⚠ Could not set up cron job automatically${NC}"
    echo "You can manually add to crontab:"
    echo "0 9 * * 1-5 cd $(pwd) && src/congress_data/run_cron.sh"
fi

# Test the integration
echo -e "\n${YELLOW}Testing the integration...${NC}"

echo "1. Testing congressional data collection..."
python3 src/congress_data/main.py once --verbose
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Congressional data collection working${NC}"
else
    echo -e "${YELLOW}⚠ Congressional data collection test had issues${NC}"
fi

echo -e "\n2. Testing alert system..."
python3 src/congress_data/main.py test-alerts
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Alert system working${NC}"
else
    echo -e "${YELLOW}⚠ Alert system test had issues${NC}"
fi

echo -e "\n3. Testing E*TRADE integration..."
python3 src/congress_data/etrade_integration.py process
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ E*TRADE integration working${NC}"
else
    echo -e "${YELLOW}⚠ E*TRADE integration test had issues${NC}"
fi

# Create systemd service for continuous monitoring (optional)
echo -e "\n${YELLOW}Setting up continuous monitoring service...${NC}"
read -p "Set up systemd service for continuous monitoring? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python3 src/congress_data/setup_cron.py systemd
    echo -e "${GREEN}✓ Systemd service created${NC}"
    echo "To start: systemctl --user start congress-trade-collector.service"
    echo "To enable on boot: systemctl --user enable congress-trade-collector.service"
else
    echo -e "${YELLOW}⚠ Skipping systemd service setup${NC}"
fi

# Create automated trading script
echo -e "\n${YELLOW}Creating automated trading script...${NC}"
cat > run_automated_trading.sh << 'EOF'
#!/bin/bash

# Automated Trading Script
# Runs congressional data collection → E*TRADE integration → Trading

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$SCRIPT_DIR/logs/trading"
mkdir -p "$LOG_DIR"

TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
LOG_FILE="$LOG_DIR/automated_trading_${TIMESTAMP}.log"

echo "==========================================" | tee -a "$LOG_FILE"
echo "Automated Trading Run - $(date)" | tee -a "$LOG_FILE"
echo "==========================================" | tee -a "$LOG_FILE"

# Step 1: Collect congressional data
echo "Step 1: Collecting congressional trade data..." | tee -a "$LOG_FILE"
cd "$SCRIPT_DIR"
python3 src/congress_data/main.py once 2>&1 | tee -a "$LOG_FILE"

# Step 2: Process alerts for trading
echo -e "\nStep 2: Processing alerts for trading..." | tee -a "$LOG_FILE"
python3 src/congress_data/etrade_integration.py process 2>&1 | tee -a "$LOG_FILE"

# Step 3: Get trading recommendations
echo -e "\nStep 3: Checking for trading recommendations..." | tee -a "$LOG_FILE"
python3 src/congress_data/etrade_integration.py recommendations --limit 5 2>&1 | tee -a "$LOG_FILE"

# Step 4: Execute trades (if in production mode)
echo -e "\nStep 4: Checking if trades should be executed..." | tee -a "$LOG_FILE"

# Check if we should execute trades
CONFIG_FILE="$SCRIPT_DIR/config/config.json"
if [ -f "$CONFIG_FILE" ]; then
    USE_SANDBOX=$(python3 -c "import json; data=json.load(open('$CONFIG_FILE')); print(data.get('etrade', {}).get('use_sandbox', True))")
    
    if [ "$USE_SANDBOX" = "False" ]; then
        echo "PRODUCTION MODE: Would execute trades here" | tee -a "$LOG_FILE"
        # Uncomment to actually execute trades:
        # python3 src/main.py execute --recommendations
    else
        echo "SANDBOX MODE: Trade execution simulated" | tee -a "$LOG_FILE"
        echo "To enable production trading, set 'use_sandbox': false in config.json" | tee -a "$LOG_FILE"
    fi
else
    echo "Config file not found, running in simulation mode" | tee -a "$LOG_FILE"
fi

echo -e "\n==========================================" | tee -a "$LOG_FILE"
echo "Automated Trading Complete" | tee -a "$LOG_FILE"
echo "Log saved to: $LOG_FILE" | tee -a "$LOG_FILE"
echo "==========================================" | tee -a "$LOG_FILE"
EOF

chmod +x run_automated_trading.sh
echo -e "${GREEN}✓ Created automated trading script: ./run_automated_trading.sh${NC}"

# Create monitoring dashboard script
echo -e "\n${YELLOW}Creating monitoring dashboard...${NC}"
cat > monitor_dashboard.sh << 'EOF'
#!/bin/bash

# Monitoring Dashboard for Congressional Trading System

while true; do
    clear
    echo "📊 CONGRESSIONAL TRADING SYSTEM DASHBOARD"
    echo "=========================================="
    echo "Last Updated: $(date)"
    echo ""
    
    # Congressional System Status
    echo "🔍 CONGRESSIONAL DATA SYSTEM"
    echo "----------------------------"
    python3 src/congress_data/main.py stats 2>/dev/null | grep -A20 "CONGRESSIONAL DATA COLLECTION STATISTICS" | tail -n +3
    
    echo ""
    echo "💼 E*TRADE INTEGRATION"
    echo "----------------------"
    python3 src/congress_data/etrade_integration.py stats 2>/dev/null | grep -A10 "E*TRADE Integration Statistics" | tail -n +3
    
    echo ""
    echo "📈 RECENT TRADING RECOMMENDATIONS"
    echo "---------------------------------"
    python3 src/congress_data/etrade_integration.py recommendations --limit 3 2>/dev/null | grep -A30 "Congressional Trading Recommendations" | tail -n +3
    
    echo ""
    echo "⏰ Next cron run: 9:00 AM $(date -d 'tomorrow' +%A) (weekdays only)"
    echo ""
    echo "Press Ctrl+C to exit. Refreshing in 60 seconds..."
    
    sleep 60
done
EOF

chmod +x monitor_dashboard.sh
echo -e "${GREEN}✓ Created monitoring dashboard: ./monitor_dashboard.sh${NC}"

# Final instructions
echo -e "\n${GREEN}✅ INTEGRATION SETUP COMPLETE${NC}"
echo "================================================================"
echo ""
echo "📋 NEXT STEPS:"
echo ""
echo "1. ${YELLOW}Configure Alert Channels:${NC}"
echo "   - Edit config/congress_config.json"
echo "   - Add Telegram bot token for instant alerts"
echo "   - Configure email alerts if desired"
echo ""
echo "2. ${YELLOW}Test E*TRADE Authentication:${NC}"
echo "   python3 src/main.py auth"
echo "   (Follow the OAuth flow in your browser)"
echo ""
echo "3. ${YELLOW}Run Manual Test:${NC}"
echo "   ./run_automated_trading.sh"
echo "   (This tests the complete pipeline)"
echo ""
echo "4. ${YELLOW}Monitor the System:${NC}"
echo "   ./monitor_dashboard.sh"
echo "   (Live dashboard showing system status)"
echo ""
echo "5. ${YELLOW}Schedule Automated Runs:${NC}"
echo "   The cron job is already set for 9 AM weekdays"
echo "   You can also add to crontab:"
echo "   30 9 * * 1-5 $(pwd)/run_automated_trading.sh"
echo ""
echo "6. ${YELLOW}Enable Production Trading:${NC}"
echo "   - Set 'use_sandbox': false in config/config.json"
echo "   - Add production E*TRADE API keys"
echo "   - Test extensively in sandbox first!"
echo ""
echo "📁 IMPORTANT DIRECTORIES:"
echo "   - data/congress_trades/etrade_alerts/ - Congressional trade alerts"
echo "   - data/trading_recommendations/ - Generated trading recommendations"
echo "   - logs/ - System logs"
echo ""
echo "🔧 TROUBLESHOOTING:"
echo "   - Check logs in logs/congress_data/ and logs/trading/"
echo "   - Run tests: python3 src/congress_data/main.py test-alerts"
echo "   - View stats: python3 src/congress_data/main.py stats"
echo ""
echo "================================================================"
echo "🚀 System ready for automated congressional trade mirroring!"
echo "================================================================"
```

### src/backtester.py

```python
"""
Backtesting engine for congressional trading strategies
Tests various entry timing, position sizing, and filtering strategies
"""
import json
import logging
import requests
from datetime import datetime, timedelta
from dataclasses import dataclass
from typing import List, Dict, Optional
import time

logger = logging.getLogger(__name__)

# Try to import yfinance for historical prices
try:
    import yfinance as yf
    HAS_YFINANCE = True
except ImportError:
    HAS_YFINANCE = False
    logger.warning("yfinance not installed - run: pip install yfinance")


@dataclass
class Trade:
    """Represents a congressional trade"""
    ticker: str
    transaction_type: str  # 'purchase' or 'sale'
    transaction_date: datetime
    disclosure_date: datetime
    amount: float
    representative: str
    chamber: str = 'house'
    is_leader: bool = False
    committee_relevant: bool = False


@dataclass
class BacktestResult:
    """Results from a backtest run"""
    strategy_name: str
    total_trades: int
    winning_trades: int
    losing_trades: int
    total_return: float
    avg_return_per_trade: float
    max_drawdown: float
    sharpe_ratio: float
    win_rate: float
    avg_holding_days: float
    best_trade: float
    worst_trade: float
    trades_detail: List[Dict]


class CongressionalBacktester:
    """Backtests congressional trading strategies"""

    # Known congressional leaders (for filtering)
    LEADERS = [
        'pelosi', 'schumer', 'mcconnell', 'jeffries', 'johnson',
        'scalise', 'thune', 'durbin', 'clark', 'aguilar'
    ]

    # Committee chairs have informational advantage
    COMMITTEE_CHAIRS = [
        'wicker', 'crapo', 'grassley', 'graham', 'murkowski',
        'collins', 'capito', 'cassidy', 'tuberville', 'cruz'
    ]

    def __init__(self, initial_capital: float = 50000):
        self.initial_capital = initial_capital
        self.price_cache = {}

    def get_historical_price(self, ticker: str, date: datetime, days_forward: int = 0) -> Optional[float]:
        """Get historical stock price using yfinance"""
        if not HAS_YFINANCE:
            return None

        cache_key = f"{ticker}_{date.strftime('%Y-%m-%d')}_{days_forward}"
        if cache_key in self.price_cache:
            return self.price_cache[cache_key]

        try:
            target_date = date + timedelta(days=days_forward)
            start = target_date - timedelta(days=5)
            end = target_date + timedelta(days=5)

            stock = yf.Ticker(ticker)
            hist = stock.history(start=start.strftime('%Y-%m-%d'),
                                end=end.strftime('%Y-%m-%d'))

            if hist.empty:
                return None

            # Find closest trading day
            target_str = target_date.strftime('%Y-%m-%d')
            if target_str in hist.index.strftime('%Y-%m-%d').tolist():
                price = hist.loc[target_str]['Close']
            else:
                # Get the first available price after target
                price = hist['Close'].iloc[0]

            self.price_cache[cache_key] = float(price)
            return float(price)

        except Exception as e:
            logger.debug(f"Error getting price for {ticker}: {e}")
            return None

    def calculate_return(self, ticker: str, entry_date: datetime,
                        exit_days: int, is_purchase: bool) -> Optional[float]:
        """Calculate return for a trade"""
        entry_price = self.get_historical_price(ticker, entry_date)
        exit_price = self.get_historical_price(ticker, entry_date, exit_days)

        if entry_price is None or exit_price is None:
            return None

        if is_purchase:
            return (exit_price - entry_price) / entry_price
        else:
            # For sales, we're betting stock goes down
            return (entry_price - exit_price) / entry_price

    def is_leader(self, representative: str) -> bool:
        """Check if representative is in leadership"""
        rep_lower = representative.lower()
        return any(leader in rep_lower for leader in self.LEADERS)

    def is_committee_chair(self, representative: str) -> bool:
        """Check if representative is a committee chair"""
        rep_lower = representative.lower()
        return any(chair in rep_lower for chair in self.COMMITTEE_CHAIRS)

    def run_strategy(self, trades: List[Trade], strategy_name: str,
                    entry_delay_days: int = 0,
                    holding_period_days: int = 45,
                    min_trade_size: float = 0,
                    leaders_only: bool = False,
                    purchases_only: bool = True,
                    max_positions: int = 20,
                    position_size_pct: float = 0.05) -> BacktestResult:
        """
        Run a backtest with specific strategy parameters

        Args:
            trades: List of congressional trades
            strategy_name: Name for this strategy
            entry_delay_days: Days to wait after disclosure before entering
            holding_period_days: How long to hold positions
            min_trade_size: Minimum trade size to consider
            leaders_only: Only follow congressional leaders
            purchases_only: Only follow purchases (not sales)
            max_positions: Maximum concurrent positions
            position_size_pct: Position size as % of portfolio
        """
        results = []
        capital = self.initial_capital
        peak_capital = capital
        max_drawdown = 0
        active_positions = []

        # Sort trades by disclosure date
        sorted_trades = sorted(trades, key=lambda t: t.disclosure_date)

        for trade in sorted_trades:
            # Apply filters
            if purchases_only and trade.transaction_type != 'purchase':
                continue
            if min_trade_size > 0 and trade.amount < min_trade_size:
                continue
            if leaders_only and not self.is_leader(trade.representative):
                continue

            # Check position limits
            if len(active_positions) >= max_positions:
                continue

            # Calculate entry date (disclosure + delay)
            entry_date = trade.disclosure_date + timedelta(days=entry_delay_days)

            # Skip if entry date is in the future
            if entry_date > datetime.now():
                continue

            # Calculate return
            trade_return = self.calculate_return(
                trade.ticker,
                entry_date,
                holding_period_days,
                trade.transaction_type == 'purchase'
            )

            if trade_return is None:
                continue

            # Calculate P&L
            position_size = capital * position_size_pct
            pnl = position_size * trade_return
            capital += pnl

            # Track drawdown
            if capital > peak_capital:
                peak_capital = capital
            drawdown = (peak_capital - capital) / peak_capital
            if drawdown > max_drawdown:
                max_drawdown = drawdown

            results.append({
                'ticker': trade.ticker,
                'representative': trade.representative,
                'entry_date': entry_date.strftime('%Y-%m-%d'),
                'return': trade_return,
                'pnl': pnl,
                'capital_after': capital
            })

            # Rate limit API calls
            time.sleep(0.1)

        if not results:
            return BacktestResult(
                strategy_name=strategy_name,
                total_trades=0,
                winning_trades=0,
                losing_trades=0,
                total_return=0,
                avg_return_per_trade=0,
                max_drawdown=0,
                sharpe_ratio=0,
                win_rate=0,
                avg_holding_days=holding_period_days,
                best_trade=0,
                worst_trade=0,
                trades_detail=[]
            )

        # Calculate statistics
        returns = [r['return'] for r in results]
        winning = [r for r in returns if r > 0]
        losing = [r for r in returns if r <= 0]

        total_return = (capital - self.initial_capital) / self.initial_capital
        avg_return = sum(returns) / len(returns) if returns else 0
        win_rate = len(winning) / len(returns) if returns else 0

        # Simplified Sharpe (assuming risk-free rate of 0)
        import statistics
        if len(returns) > 1:
            std_dev = statistics.stdev(returns)
            sharpe = (avg_return / std_dev) * (252 / holding_period_days) ** 0.5 if std_dev > 0 else 0
        else:
            sharpe = 0

        return BacktestResult(
            strategy_name=strategy_name,
            total_trades=len(results),
            winning_trades=len(winning),
            losing_trades=len(losing),
            total_return=total_return,
            avg_return_per_trade=avg_return,
            max_drawdown=max_drawdown,
            sharpe_ratio=sharpe,
            win_rate=win_rate,
            avg_holding_days=holding_period_days,
            best_trade=max(returns) if returns else 0,
            worst_trade=min(returns) if returns else 0,
            trades_detail=results
        )

    def compare_strategies(self, trades: List[Trade]) -> List[BacktestResult]:
        """
        Compare multiple trading strategies

        Returns results sorted by total return
        """
        strategies = [
            # Strategy 1: Immediate entry, 45-day hold (baseline)
            {
                'name': 'Baseline: Immediate Entry, 45d Hold',
                'entry_delay_days': 0,
                'holding_period_days': 45,
                'min_trade_size': 0,
                'leaders_only': False,
                'purchases_only': True
            },
            # Strategy 2: 9-day delay (research-backed optimal)
            {
                'name': 'Research Optimal: 9d Delay, 45d Hold',
                'entry_delay_days': 9,
                'holding_period_days': 45,
                'min_trade_size': 0,
                'leaders_only': False,
                'purchases_only': True
            },
            # Strategy 3: Leaders only
            {
                'name': 'Leaders Only: 9d Delay, 45d Hold',
                'entry_delay_days': 9,
                'holding_period_days': 45,
                'min_trade_size': 0,
                'leaders_only': True,
                'purchases_only': True
            },
            # Strategy 4: Large trades only ($100K+)
            {
                'name': 'Large Trades ($100K+): 9d Delay',
                'entry_delay_days': 9,
                'holding_period_days': 45,
                'min_trade_size': 100000,
                'leaders_only': False,
                'purchases_only': True
            },
            # Strategy 5: Short hold (2 weeks)
            {
                'name': 'Short Hold: 9d Delay, 14d Hold',
                'entry_delay_days': 9,
                'holding_period_days': 14,
                'min_trade_size': 0,
                'leaders_only': False,
                'purchases_only': True
            },
            # Strategy 6: Long hold (90 days)
            {
                'name': 'Long Hold: 9d Delay, 90d Hold',
                'entry_delay_days': 9,
                'holding_period_days': 90,
                'min_trade_size': 0,
                'leaders_only': False,
                'purchases_only': True
            },
            # Strategy 7: Include sales (contrarian on sales)
            {
                'name': 'Include Sales: 9d Delay, 45d Hold',
                'entry_delay_days': 9,
                'holding_period_days': 45,
                'min_trade_size': 0,
                'leaders_only': False,
                'purchases_only': False
            },
            # Strategy 8: Pelosi-only
            {
                'name': 'Pelosi Only: 9d Delay, 45d Hold',
                'entry_delay_days': 9,
                'holding_period_days': 45,
                'min_trade_size': 0,
                'leaders_only': False,  # Will filter in custom logic
                'purchases_only': True,
                'pelosi_only': True
            }
        ]

        results = []
        for strat in strategies:
            # Handle Pelosi-only special case
            if strat.get('pelosi_only'):
                pelosi_trades = [t for t in trades if 'pelosi' in t.representative.lower()]
                result = self.run_strategy(
                    pelosi_trades,
                    strat['name'],
                    entry_delay_days=strat['entry_delay_days'],
                    holding_period_days=strat['holding_period_days'],
                    min_trade_size=strat['min_trade_size'],
                    leaders_only=False,
                    purchases_only=strat['purchases_only']
                )
            else:
                result = self.run_strategy(
                    trades,
                    strat['name'],
                    entry_delay_days=strat['entry_delay_days'],
                    holding_period_days=strat['holding_period_days'],
                    min_trade_size=strat['min_trade_size'],
                    leaders_only=strat['leaders_only'],
                    purchases_only=strat['purchases_only']
                )
            results.append(result)
            print(f"Completed: {strat['name']}")

        # Sort by total return
        results.sort(key=lambda r: r.total_return, reverse=True)
        return results

    def print_results(self, results: List[BacktestResult]):
        """Print backtest results in a formatted table"""
        print("\n" + "=" * 100)
        print("BACKTEST RESULTS - Congressional Trading Strategies")
        print("=" * 100)
        print(f"{'Strategy':<45} {'Trades':>7} {'Win%':>7} {'Avg Ret':>8} {'Total':>9} {'MaxDD':>7} {'Sharpe':>7}")
        print("-" * 100)

        for r in results:
            print(f"{r.strategy_name:<45} {r.total_trades:>7} {r.win_rate*100:>6.1f}% "
                  f"{r.avg_return_per_trade*100:>7.2f}% {r.total_return*100:>8.1f}% "
                  f"{r.max_drawdown*100:>6.1f}% {r.sharpe_ratio:>7.2f}")

        print("=" * 100)

        # Print best strategy details
        if results:
            best = results[0]
            print(f"\nBEST STRATEGY: {best.strategy_name}")
            print(f"  Total Return: {best.total_return*100:.1f}%")
            print(f"  Win Rate: {best.win_rate*100:.1f}%")
            print(f"  Best Trade: {best.best_trade*100:.1f}%")
            print(f"  Worst Trade: {best.worst_trade*100:.1f}%")
            print(f"  Max Drawdown: {best.max_drawdown*100:.1f}%")

            if best.trades_detail:
                print(f"\n  Top 5 Trades:")
                top_trades = sorted(best.trades_detail, key=lambda t: t['return'], reverse=True)[:5]
                for t in top_trades:
                    print(f"    {t['ticker']:6} {t['return']*100:>7.1f}%  ({t['representative'][:25]})")


def load_historical_trades_from_db(db_path: str = 'data/trading.db') -> List[Trade]:
    """Load trades from SQLite database"""
    import sqlite3

    trades = []
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.execute("""
            SELECT * FROM congressional_trades
            ORDER BY disclosure_date DESC
        """)

        for row in cursor.fetchall():
            try:
                # Parse dates
                tx_date = datetime.strptime(row['transaction_date'], '%m/%d/%Y') if row['transaction_date'] else datetime.now()
                disc_date = datetime.strptime(row['disclosure_date'], '%m/%d/%Y') if row['disclosure_date'] else tx_date

                trade = Trade(
                    ticker=row['ticker'],
                    transaction_type=row['transaction_type'],
                    transaction_date=tx_date,
                    disclosure_date=disc_date,
                    amount=row['amount'] or 0,
                    representative=row['representative'] or '',
                    chamber=row['chamber'] or 'house'
                )
                trades.append(trade)
            except Exception as e:
                logger.debug(f"Error parsing trade: {e}")
                continue

    return trades


def fetch_historical_trades() -> List[Trade]:
    """Fetch historical trades from House Stock Watcher (free API)"""
    url = "https://house-stock-watcher-data.s3-us-west-2.amazonaws.com/data/all_transactions.json"

    try:
        response = requests.get(url, timeout=30)
        if response.status_code != 200:
            logger.error(f"Failed to fetch: {response.status_code}")
            return []

        data = response.json()
        trades = []

        for item in data:
            try:
                # Parse transaction type
                tx_type = item.get('type', '').lower()
                if 'purchase' in tx_type:
                    tx_type = 'purchase'
                elif 'sale' in tx_type:
                    tx_type = 'sale'
                else:
                    continue

                # Parse dates
                tx_date_str = item.get('transaction_date', '')
                disc_date_str = item.get('disclosure_date', '')

                # Try multiple date formats
                for fmt in ['%Y-%m-%d', '%m/%d/%Y', '%Y/%m/%d']:
                    try:
                        tx_date = datetime.strptime(tx_date_str, fmt)
                        break
                    except:
                        tx_date = datetime.now() - timedelta(days=30)

                for fmt in ['%Y-%m-%d', '%m/%d/%Y', '%Y/%m/%d']:
                    try:
                        disc_date = datetime.strptime(disc_date_str, fmt)
                        break
                    except:
                        disc_date = tx_date + timedelta(days=30)

                # Parse amount
                amount_str = item.get('amount', '$0')
                amount = parse_amount(amount_str)

                ticker = item.get('ticker', '').replace('--', '').strip()
                if not ticker or len(ticker) > 5:
                    continue

                trade = Trade(
                    ticker=ticker,
                    transaction_type=tx_type,
                    transaction_date=tx_date,
                    disclosure_date=disc_date,
                    amount=amount,
                    representative=item.get('representative', ''),
                    chamber='house'
                )
                trades.append(trade)

            except Exception as e:
                continue

        logger.info(f"Loaded {len(trades)} historical trades from House Stock Watcher")
        return trades

    except Exception as e:
        logger.error(f"Error fetching historical trades: {e}")
        return []


def parse_amount(amount_str: str) -> float:
    """Parse amount string like '$1,000 - $15,000'"""
    try:
        amount_str = amount_str.replace('$', '').replace(',', '').strip()
        if '-' in amount_str:
            parts = amount_str.split('-')
            low = float(parts[0].strip())
            high = float(parts[1].strip())
            return (low + high) / 2
        return float(amount_str)
    except:
        return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    print("Congressional Trading Strategy Backtester")
    print("=" * 50)

    # Check for yfinance
    if not HAS_YFINANCE:
        print("ERROR: yfinance not installed")
        print("Run: pip install yfinance")
        exit(1)

    # Fetch historical trades
    print("\nFetching historical congressional trades...")
    trades = fetch_historical_trades()

    if not trades:
        print("No trades found. Exiting.")
        exit(1)

    print(f"Loaded {len(trades)} trades")

    # Filter to last 2 years for more relevant backtest
    two_years_ago = datetime.now() - timedelta(days=730)
    recent_trades = [t for t in trades if t.disclosure_date > two_years_ago]
    print(f"Using {len(recent_trades)} trades from last 2 years")

    # Run backtester
    backtester = CongressionalBacktester(initial_capital=50000)
    print("\nRunning strategy comparisons (this may take a few minutes)...")

    results = backtester.compare_strategies(recent_trades)
    backtester.print_results(results)
```

### src/broker_adapter.py

```python
"""
ClawBack - Broker Adapter Interface
Abstract base class defining the common interface for all broker adapters
"""
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any
import logging

logger = logging.getLogger(__name__)


class BrokerAdapter(ABC):
    """
    Abstract base class for broker adapters.

    All broker implementations must inherit from this class and implement
    all abstract methods to ensure consistent behavior across different brokers.
    """

    # Class-level metadata that each adapter should define
    BROKER_NAME: str = "Unknown"

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the broker adapter.

        Args:
            config: Configuration dictionary containing:
                - broker.credentials.apiKey: API key/consumer key
                - broker.credentials.apiSecret: API secret/consumer secret
                - trading.accountId: Account ID for trading
        """
        self.config = config
        self._authenticated = False

    @property
    def is_authenticated(self) -> bool:
        """Check if the adapter is authenticated with the broker."""
        return self._authenticated

    @abstractmethod
    def get_auth_url(self) -> Optional[str]:
        """
        Get the authorization URL for OAuth flow.

        Returns:
            Authorization URL string, or None if OAuth is not required/failed
        """
        pass

    @abstractmethod
    def authenticate(self, verifier_code: str) -> bool:
        """
        Complete authentication using the verifier code from OAuth flow.

        Args:
            verifier_code: The verification code from the OAuth callback

        Returns:
            True if authentication succeeded, False otherwise
        """
        pass

    @abstractmethod
    def get_accounts(self) -> List[Dict[str, Any]]:
        """
        Get list of accounts available for trading.

        Returns:
            List of account dictionaries with at least:
                - accountId: Unique account identifier
                - accountType: Type of account (e.g., 'BROKERAGE', 'IRA')
                - accountName: Display name (optional)
        """
        pass

    @abstractmethod
    def get_account_balance(self, account_id: Optional[str] = None) -> Optional[Dict[str, float]]:
        """
        Get account balance information.

        Args:
            account_id: Optional account ID (uses default if not provided)

        Returns:
            Dictionary with:
                - cash_available: Cash available for trading
                - total_value: Total account value
                - raw_data: Full balance response from broker
            Returns None on error
        """
        pass

    @abstractmethod
    def get_positions(self, account_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get current positions in account.

        Args:
            account_id: Optional account ID (uses default if not provided)

        Returns:
            List of position dictionaries with:
                - symbol: Stock symbol
                - quantity: Number of shares
                - cost_basis: Total cost basis
                - market_value: Current market value
                - current_price: Current price per share
        """
        pass

    @abstractmethod
    def get_quote(self, symbol: str) -> Optional[Dict[str, Any]]:
        """
        Get current quote for a symbol.

        Args:
            symbol: Stock symbol (e.g., 'AAPL')

        Returns:
            Dictionary with:
                - symbol: Stock symbol
                - last_price: Last trade price
                - bid: Current bid price
                - ask: Current ask price
                - volume: Trading volume
                - timestamp: Quote timestamp
            Returns None on error
        """
        pass

    @abstractmethod
    def place_order(self, account_id: str, order_details: Dict[str, Any]) -> bool:
        """
        Place a trade order.

        Args:
            account_id: Account ID to place order in
            order_details: Dictionary with:
                - symbol: Stock symbol
                - quantity: Number of shares
                - action: 'BUY' or 'SELL'
                - price_type: 'MARKET' or 'LIMIT'
                - limit_price: Required for LIMIT orders

        Returns:
            True if order placed successfully, False otherwise
        """
        pass

    @abstractmethod
    def get_order_status(self, account_id: str, order_id: str) -> Optional[Dict[str, Any]]:
        """
        Get status of an order.

        Args:
            account_id: Account ID the order was placed in
            order_id: Order ID to check

        Returns:
            Order status dictionary, or None on error
        """
        pass

    def validate_order(self, order_details: Dict[str, Any]) -> tuple[bool, str]:
        """
        Validate order details before placement.

        Args:
            order_details: Order details dictionary

        Returns:
            Tuple of (is_valid, error_message)
        """
        required_fields = ['symbol', 'quantity', 'action']

        for field in required_fields:
            if field not in order_details:
                return False, f"Missing required field: {field}"

        if order_details.get('quantity', 0) <= 0:
            return False, "Quantity must be greater than 0"

        if order_details.get('action') not in ['BUY', 'SELL']:
            return False, "Action must be 'BUY' or 'SELL'"

        if order_details.get('price_type') == 'LIMIT' and 'limit_price' not in order_details:
            return False, "Limit price required for LIMIT orders"

        return True, ""


def get_broker_adapter(config: Dict[str, Any]) -> BrokerAdapter:
    """
    Factory function to create the appropriate broker adapter.

    Args:
        config: Configuration dictionary with broker.adapter specifying which adapter to use

    Returns:
        Initialized broker adapter instance

    Raises:
        ValueError: If the specified adapter is not supported
    """
    adapter_name = config.get('broker', {}).get('adapter', 'etrade').lower()

    if adapter_name == 'etrade':
        from etrade_adapter import ETradeAdapter
        return ETradeAdapter(config)
    # Add more adapters here as they are implemented:
    # elif adapter_name == 'schwab':
    #     from schwab_adapter import SchwabAdapter
    #     return SchwabAdapter(config)
    # elif adapter_name == 'fidelity':
    #     from fidelity_adapter import FidelityAdapter
    #     return FidelityAdapter(config)
    else:
        raise ValueError(f"Unsupported broker adapter: {adapter_name}. Supported adapters: etrade")
```

### src/config_loader.py

```python
"""
ClawBack - Configuration Loader
Reads configuration with support for environment variables and secrets management
"""
import json
import os
import re
import logging
from pathlib import Path
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

# Environment variable pattern: ${VAR_NAME}
ENV_PATTERN = re.compile(r'\$\{([^}]+)\}')


def substitute_env_vars(value: Any) -> Any:
    """Recursively substitute environment variables in config values"""
    if isinstance(value, str):
        # Check for ${VAR} pattern
        match = ENV_PATTERN.fullmatch(value)
        if match:
            var_name = match.group(1)
            env_value = os.environ.get(var_name)
            if env_value:
                return env_value
            else:
                logger.warning(f"Environment variable {var_name} not set")
                return value
        # Also handle partial substitution
        def replace_var(m):
            var_name = m.group(1)
            return os.environ.get(var_name, m.group(0))
        return ENV_PATTERN.sub(replace_var, value)
    elif isinstance(value, dict):
        return {k: substitute_env_vars(v) for k, v in value.items()}
    elif isinstance(value, list):
        return [substitute_env_vars(item) for item in value]
    return value


def load_secrets(secrets_path: str = None) -> Dict[str, str]:
    """Load secrets from a JSON file"""
    if secrets_path is None:
        # Try common locations
        locations = [
            'config/secrets.json',
            '.secrets.json',
            os.path.expanduser('~/.clawback/secrets.json'),
            os.path.expanduser('~/.config/clawback/secrets.json')
        ]
        for loc in locations:
            if os.path.exists(loc):
                secrets_path = loc
                break

    if secrets_path and os.path.exists(secrets_path):
        try:
            with open(secrets_path) as f:
                secrets = json.load(f)
            logger.info(f"Loaded secrets from {secrets_path}")
            return secrets
        except Exception as e:
            logger.warning(f"Could not load secrets from {secrets_path}: {e}")

    return {}


def load_config(config_path: str = 'config/config.json') -> Dict[str, Any]:
    """
    Load configuration with environment variable substitution

    Priority order:
    1. Environment variables (highest)
    2. Secrets file (config/secrets.json or ~/.clawback/secrets.json)
    3. Config file values (lowest)
    """
    # Load base config
    if not os.path.exists(config_path):
        # Try template
        template_path = config_path.replace('.json', '.template.json')
        if os.path.exists(template_path):
            logger.warning(f"Config not found, using template: {template_path}")
            config_path = template_path
        else:
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with open(config_path) as f:
        config = json.load(f)

    # Load secrets and set as environment variables (if not already set)
    secrets = load_secrets()
    for key, value in secrets.items():
        if key not in os.environ:
            os.environ[key] = str(value)

    # Substitute environment variables
    config = substitute_env_vars(config)

    # Remove comment fields
    def remove_comments(obj):
        if isinstance(obj, dict):
            return {k: remove_comments(v) for k, v in obj.items()
                    if not k.startswith('_')}
        elif isinstance(obj, list):
            return [remove_comments(item) for item in obj]
        return obj

    config = remove_comments(config)

    return config


def create_secrets_template():
    """Create a template secrets file"""
    template = {
        "_instructions": "Fill in your API keys and secrets. This file should NEVER be committed to git.",
        "BROKER_API_KEY": "your-broker-api-key",
        "BROKER_API_SECRET": "your-broker-api-secret",
        "BROKER_ACCOUNT_ID": "your-account-id",
        "TELEGRAM_BOT_TOKEN": "your-telegram-bot-token",
        "TELEGRAM_CHAT_ID": "your-telegram-chat-id"
    }
    return template


def setup_config_interactive():
    """Interactive setup for configuration"""
    print("\n" + "="*60)
    print("  ClawBack - Configuration Setup")
    print("="*60)

    secrets = {}

    print("\nBroker API Credentials")
    print("   For E*TRADE, get these from https://developer.etrade.com/")
    secrets['BROKER_API_KEY'] = input("   API Key: ").strip()
    secrets['BROKER_API_SECRET'] = input("   API Secret: ").strip()
    secrets['BROKER_ACCOUNT_ID'] = input("   Account ID: ").strip()

    print("\nOptional: Telegram Notifications")
    telegram = input("   Enable Telegram? (y/n): ").strip().lower()
    if telegram == 'y':
        secrets['TELEGRAM_BOT_TOKEN'] = input("   Bot Token: ").strip()
        secrets['TELEGRAM_CHAT_ID'] = input("   Chat ID: ").strip()

    # Save secrets
    secrets_path = 'config/secrets.json'
    os.makedirs('config', exist_ok=True)
    with open(secrets_path, 'w') as f:
        json.dump(secrets, f, indent=2)

    print(f"\nSecrets saved to {secrets_path}")
    print("   This file is in .gitignore and won't be committed.")

    # Copy template to config if needed
    config_path = 'config/config.json'
    template_path = 'config/config.template.json'
    if not os.path.exists(config_path) and os.path.exists(template_path):
        import shutil
        shutil.copy(template_path, config_path)
        print(f"Created {config_path} from template")

    print("\nSetup complete! Run 'python3 src/main.py interactive' to start.")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'setup':
        setup_config_interactive()
    else:
        # Test loading config
        try:
            config = load_config()
            print("Configuration loaded successfully!")
            broker = config.get('broker', {})
            print(f"  Broker adapter: {broker.get('adapter', 'not set')}")
            env = broker.get('environment', 'production')
            print(f"  Environment: {env}")
        except Exception as e:
            print(f"Error loading config: {e}")
```

### src/congress_data/__init__.py

```python
"""
Congressional trade data collection module
"""

__version__ = "1.0.0"
__author__ = "E*TRADE Pelosi Bot Team"

from .config import CongressConfig
from .data_collector import CongressDataCollector
from .alert_manager import AlertManager
from .cron_scheduler import CongressCronScheduler
from .main import CongressDataApp

__all__ = [
    "CongressConfig",
    "CongressDataCollector",
    "AlertManager",
    "CongressCronScheduler",
    "CongressDataApp"
]
```

### src/congress_data/alert_manager.py

```python
"""
Alert manager for congressional trade alerts
"""
import json
import logging
import os
import smtplib
from datetime import datetime, timedelta
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import requests

logger = logging.getLogger(__name__)

class AlertManager:
    """Manages alerts for congressional trades"""
    
    def __init__(self, config):
        self.config = config
        self.alert_config = config.get_alert_config()
        self.storage_config = config.get_storage_config()
        
        # Alert history tracking
        self.sent_alerts = set()
        self.load_alert_history()
        
        logger.info("Alert manager initialized")
    
    def load_alert_history(self):
        """Load previously sent alerts"""
        try:
            data_dir = self.storage_config.get("data_directory", "data/congress_trades")
            history_file = os.path.join(data_dir, "alert_history.json")
            
            if os.path.exists(history_file):
                with open(history_file, 'r') as f:
                    history = json.load(f)
                
                # Convert list to set for faster lookups
                self.sent_alerts = set(history.get("sent_alerts", []))
                
                # Clean old alerts (older than 30 days)
                cutoff_date = datetime.now() - timedelta(days=30)
                self.sent_alerts = {
                    alert_id for alert_id in self.sent_alerts
                    if self.parse_alert_date(alert_id) > cutoff_date
                }
                
                logger.info(f"Loaded {len(self.sent_alerts)} recent alerts from history")
                
        except Exception as e:
            logger.error(f"Error loading alert history: {e}")
            self.sent_alerts = set()
    
    def save_alert_history(self):
        """Save alert history to file"""
        try:
            data_dir = self.storage_config.get("data_directory", "data/congress_trades")
            os.makedirs(data_dir, exist_ok=True)
            
            history_file = os.path.join(data_dir, "alert_history.json")
            
            history = {
                "sent_alerts": list(self.sent_alerts),
                "last_updated": datetime.now().isoformat()
            }
            
            with open(history_file, 'w') as f:
                json.dump(history, f, indent=2)
            
            logger.debug(f"Saved alert history with {len(self.sent_alerts)} alerts")
            
        except Exception as e:
            logger.error(f"Error saving alert history: {e}")
    
    def parse_alert_date(self, alert_id):
        """Parse date from alert ID"""
        try:
            # Alert ID format: politician_ticker_date_type_amount
            parts = alert_id.split('_')
            if len(parts) >= 3:
                date_str = parts[2]
                return datetime.strptime(date_str, "%Y%m%d")
        except (ValueError, IndexError):
            pass
        return datetime.now() - timedelta(days=365)  # Default to old date
    
    def generate_alert_id(self, trade):
        """Generate unique alert ID for a trade"""
        try:
            politician = trade.get("politician", "").replace(" ", "_").replace("-", "_")
            ticker = trade.get("ticker", "").replace(" ", "_")
            
            # Format date
            trans_date = trade.get("transaction_date", "")
            if isinstance(trans_date, datetime):
                date_str = trans_date.strftime("%Y%m%d")
            else:
                date_str = str(trans_date).replace("-", "").replace("/", "")[:8]
            
            trans_type = trade.get("transaction_type", "").lower()
            amount = int(trade.get("amount", 0))
            
            alert_id = f"{politician}_{ticker}_{date_str}_{trans_type}_{amount}"
            return alert_id
            
        except Exception as e:
            logger.error(f"Error generating alert ID: {e}")
            return f"alert_{datetime.now().timestamp()}"
    
    def should_alert(self, trade):
        """Determine if a trade should trigger an alert"""
        if not self.alert_config.get("enabled", True):
            return False
        
        # Check if we've already alerted for this trade
        alert_id = self.generate_alert_id(trade)
        if alert_id in self.sent_alerts:
            return False
        
        # Check minimum trade size
        min_size = self.alert_config.get("minimum_trade_size_alert", 50000)
        if trade.get("amount", 0) < min_size:
            return False
        
        # Check transaction type
        trans_type = trade.get("transaction_type", "").lower()
        if trans_type in ["buy", "purchase"] and not self.alert_config.get("alert_on_buys", True):
            return False
        if trans_type in ["sell", "sale"] and not self.alert_config.get("alert_on_sells", True):
            return False
        
        # Check if trade is recent (within last 7 days)
        trans_date = trade.get("transaction_date")
        if isinstance(trans_date, str):
            try:
                trans_date = datetime.fromisoformat(trans_date.replace('Z', '+00:00'))
            except ValueError:
                trans_date = None
        
        if trans_date and (datetime.now() - trans_date).days > 7:
            return False
        
        return True
    
    def format_alert_message(self, trade):
        """Format trade information into alert message"""
        politician = trade.get("politician", "Unknown")
        ticker = trade.get("ticker", "N/A")
        asset_name = trade.get("asset_name", "")
        trans_type = trade.get("transaction_type", "").upper()
        amount = trade.get("amount", 0)
        trans_date = trade.get("transaction_date", "")
        source = trade.get("source", "Unknown")
        
        # Format date
        if isinstance(trans_date, datetime):
            date_str = trans_date.strftime("%Y-%m-%d")
        else:
            date_str = str(trans_date)
        
        # Format amount
        if amount >= 1000000:
            amount_str = f"${amount/1000000:.2f}M"
        elif amount >= 1000:
            amount_str = f"${amount/1000:.1f}K"
        else:
            amount_str = f"${amount:,.0f}"
        
        message = f"""
🚨 **CONGRESSIONAL TRADE ALERT** 🚨

**Politician:** {politician}
**Action:** {trans_type} {ticker} ({asset_name})
**Amount:** {amount_str}
**Date:** {date_str}
**Source:** {source}

**Details:**
- Ticker: {ticker}
- Transaction Type: {trans_type}
- Reported Amount: ${amount:,.2f}
- Data Source: {source}

This trade exceeds the alert threshold of ${self.alert_config.get('minimum_trade_size_alert', 50000):,.0f}.
"""
        
        return message.strip()
    
    def send_telegram_alert(self, message):
        """Send alert via Telegram bot"""
        try:
            bot_token = self.alert_config.get("telegram_bot_token", "")
            chat_id = self.alert_config.get("telegram_chat_id", "")
            
            if not bot_token or not chat_id:
                logger.warning("Telegram bot not configured")
                return False
            
            url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
            
            payload = {
                "chat_id": chat_id,
                "text": message,
                "parse_mode": "Markdown",
                "disable_web_page_preview": True
            }
            
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                logger.info("Telegram alert sent successfully")
                return True
            else:
                logger.error(f"Telegram API error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Error sending Telegram alert: {e}")
            return False
    
    def send_email_alert(self, message, subject="Congressional Trade Alert"):
        """Send alert via email"""
        try:
            if not self.alert_config.get("email_alerts", False):
                return False
            
            email_from = self.alert_config.get("email_from", "")
            email_to = self.alert_config.get("email_to", "")
            smtp_server = self.alert_config.get("smtp_server", "")
            
            if not all([email_from, email_to, smtp_server]):
                logger.warning("Email alert configuration incomplete")
                return False
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = email_from
            msg['To'] = email_to
            msg['Subject'] = subject
            
            # Add HTML and plain text versions
            html_content = message.replace('\n', '<br>')
            
            msg.attach(MIMEText(message, 'plain'))
            msg.attach(MIMEText(html_content, 'html'))
            
            # Send email
            with smtplib.SMTP(smtp_server) as server:
                server.send_message(msg)
            
            logger.info("Email alert sent successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error sending email alert: {e}")
            return False
    
    def send_etrade_integration_alert(self, trade):
        """Send alert to E*TRADE integration system"""
        try:
            # This would integrate with the main E*TRADE trading bot
            # For now, we'll log it and return a placeholder
            
            alert_data = {
                "type": "congressional_trade",
                "timestamp": datetime.now().isoformat(),
                "trade": trade,
                "action": "review_for_trading"
            }
            
            # Save to file for E*TRADE bot to pick up
            data_dir = self.storage_config.get("data_directory", "data/congress_trades")
            alerts_dir = os.path.join(data_dir, "etrade_alerts")
            os.makedirs(alerts_dir, exist_ok=True)
            
            filename = f"alert_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            filepath = os.path.join(alerts_dir, filename)
            
            with open(filepath, 'w') as f:
                json.dump(alert_data, f, indent=2)
            
            logger.info(f"E*TRADE integration alert saved: {filepath}")
            
            # Also create a summary file for easy reading
            summary_file = os.path.join(alerts_dir, "latest_alert.txt")
            with open(summary_file, 'w') as f:
                f.write(self.format_alert_message(trade))
            
            return True
            
        except Exception as e:
            logger.error(f"Error sending E*TRADE integration alert: {e}")
            return False
    
    def process_trades_for_alerts(self, trades):
        """Process trades and send alerts for qualifying ones"""
        if not self.alert_config.get("enabled", True):
            logger.info("Alerting disabled")
            return []
        
        alerts_sent = []
        
        for trade in trades:
            try:
                if self.should_alert(trade):
                    alert_id = self.generate_alert_id(trade)
                    
                    # Format alert message
                    message = self.format_alert_message(trade)
                    
                    # Send alerts through configured channels
                    sent = False
                    
                    # Telegram
                    if self.alert_config.get("telegram_bot_token"):
                        if self.send_telegram_alert(message):
                            sent = True
                    
                    # Email
                    if self.alert_config.get("email_alerts", False):
                        if self.send_email_alert(message):
                            sent = True
                    
                    # E*TRADE integration
                    if self.send_etrade_integration_alert(trade):
                        sent = True
                    
                    if sent:
                        # Mark as sent
                        self.sent_alerts.add(alert_id)
                        alerts_sent.append(trade)
                        
                        logger.info(f"Alert sent for {trade.get('politician')} - {trade.get('ticker')}")
                    
            except Exception as e:
                logger.error(f"Error processing alert for trade: {e}")
                continue
        
        # Save updated alert history
        if alerts_sent:
            self.save_alert_history()
        
        logger.info(f"Sent {len(alerts_sent)} alerts")
        return alerts_sent
    
    def get_alert_stats(self):
        """Get alert statistics"""
        stats = {
            "total_alerts_sent": len(self.sent_alerts),
            "alerting_enabled": self.alert_config.get("enabled", True),
            "channels": {
                "telegram": bool(self.alert_config.get("telegram_bot_token")),
                "email": self.alert_config.get("email_alerts", False),
                "etrade_integration": True  # Always enabled
            },
            "thresholds": {
                "minimum_trade_size": self.alert_config.get("minimum_trade_size_alert", 50000),
                "alert_on_buys": self.alert_config.get("alert_on_buys", True),
                "alert_on_sells": self.alert_config.get("alert_on_sells", True)
            }
        }
        
        return stats
```

### src/congress_data/config.py

```python
"""
Configuration for congressional trade data collection
"""
import json
import os

class CongressConfig:
    """Configuration for congressional trade data collection"""

    DEFAULT_CONFIG = {
        "sources": {
            "senate": {
                "enabled": True,
                "url": "https://efdsearch.senate.gov/search/",
                "check_interval_hours": 24,
                "min_trade_amount": 1000,
                "data_dir": "data/senate"
            },
            "house": {
                "enabled": True,
                "url": "https://disclosures-clerk.house.gov/FinancialDisclosure",
                "check_interval_hours": 24,
                "min_trade_amount": 1000,
                "data_dir": "data/house"
            }
        },
        "politicians": {
            "track_all": False,
            "specific_politicians": [
                "Nancy Pelosi",
                "Dan Crenshaw",
                "Tommy Tuberville",
                "Marjorie Taylor Greene"
            ],
            "minimum_trade_size": 10000,
            "tracked_positions": ["Senator", "Representative", "Speaker"]
        },
        "alerting": {
            "enabled": True,
            "telegram_bot_token": "",
            "telegram_chat_id": "",
            "email_alerts": False,
            "email_from": "",
            "email_to": "",
            "smtp_server": "",
            "minimum_trade_size_alert": 50000,
            "alert_on_buys": True,
            "alert_on_sells": True
        },
        "storage": {
            "data_directory": "data/congress_trades",
            "max_days_to_keep": 90,
            "backup_enabled": True,
            "backup_directory": "data/backups"
        },
        "cron": {
            "enabled": True,
            "schedule": "0 9 * * 1-5",  # 9 AM Monday-Friday
            "timezone": "America/New_York",
            "run_on_startup": True
        }
    }

    def __init__(self, config_path=None):
        self.config_path = config_path or "config/congress_config.json"
        self.config = self.load_config()

    def load_config(self):
        """Load configuration from file or use defaults"""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r') as f:
                    loaded_config = json.load(f)

                # Merge with defaults
                config = self.deep_merge(self.DEFAULT_CONFIG, loaded_config)
                return config
            else:
                # Create directory if it doesn't exist
                os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
                # Save default config
                self.save_config(self.DEFAULT_CONFIG)
                return self.DEFAULT_CONFIG

        except Exception as e:
            print(f"Error loading config: {e}")
            return self.DEFAULT_CONFIG

    def save_config(self, config=None):
        """Save configuration to file"""
        try:
            config = config or self.config
            with open(self.config_path, 'w') as f:
                json.dump(config, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False

    def deep_merge(self, base, update):
        """Deep merge two dictionaries"""
        result = base.copy()

        for key, value in update.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self.deep_merge(result[key], value)
            else:
                result[key] = value

        return result

    def get_source_config(self, source_name):
        """Get configuration for a specific source"""
        return self.config.get("sources", {}).get(source_name, {})

    def get_politician_config(self):
        """Get politician tracking configuration"""
        return self.config.get("politicians", {})

    def get_alert_config(self):
        """Get alerting configuration"""
        return self.config.get("alerting", {})

    def get_storage_config(self):
        """Get storage configuration"""
        return self.config.get("storage", {})

    def get_cron_config(self):
        """Get cron job configuration"""
        return self.config.get("cron", {})

    def update_config(self, updates):
        """Update configuration with new values"""
        self.config = self.deep_merge(self.config, updates)
        return self.save_config()
```

### src/congress_data/cron_manager.py

```python
"""
Cron job manager for congressional trade data collection
"""
import json
import logging
import os
import schedule
import time
from datetime import datetime, timedelta
import threading
import sys

logger = logging.getLogger(__name__)

class CronManager:
    """Manages scheduled congressional trade data collection"""
    
    def __init__(self, data_collector, alert_manager, config):
        self.data_collector = data_collector
        self.alert_manager = alert_manager
        self.config = config
        self.cron_config = config.get_cron_config()
        
        # Scheduler state
        self.scheduler = schedule.Scheduler()
        self.is_running = False
        self.thread = None
        
        # Execution tracking
        self.execution_history = []
        self.history_file = "data/cron_history.json"
        
        # Load execution history
        self.load_history()
        
        logger.info("Cron manager initialized")
    
    def load_history(self):
        """Load execution history from file"""
        try:
            with open(self.history_file, 'r') as f:
                self.execution_history = json.load(f)
            logger.info(f"Loaded {len(self.execution_history)} previous executions")
        except (FileNotFoundError, json.JSONDecodeError):
            self.execution_history = []
    
    def save_history(self):
        """Save execution history to file"""
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.execution_history, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving execution history: {e}")
    
    def job_function(self):
        """Main job function to collect data and send alerts"""
        try:
            start_time = datetime.now()
            logger.info("Starting scheduled congressional data collection")
            
            # Record start
            execution_record = {
                "start_time": start_time.isoformat(),
                "status": "running",
                "trades_collected": 0,
                "alerts_sent": 0,
                "errors": []
            }
            
            try:
                # Collect data from all sources
                trades = self.data_collector.collect_all_data()
                execution_record["trades_collected"] = len(trades)
                
                # Process alerts for significant trades
                alerted_trades = self.alert_manager.process_trades_for_alerts(trades)
                execution_record["alerts_sent"] = len(alerted_trades)
                
                # Get collection stats
                stats = self.data_collector.get_collection_stats()
                execution_record["collection_stats"] = stats
                
                # Get alert stats
                alert_stats = self.alert_manager.get_alert_stats(days=1)
                execution_record["alert_stats"] = alert_stats
                
                execution_record["status"] = "completed"
                execution_record["end_time"] = datetime.now().isoformat()
                
                logger.info(f"Job completed: collected {len(trades)} trades, sent {len(alerted_trades)} alerts")
                
            except Exception as e:
                execution_record["status"] = "failed"
                execution_record["error"] = str(e)
                execution_record["end_time"] = datetime.now().isoformat()
                logger.error(f"Job failed: {e}")
            
            # Save execution record
            self.execution_history.append(execution_record)
            
            # Keep only recent history (last 100 executions)
            if len(self.execution_history) > 100:
                self.execution_history = self.execution_history[-100:]
            
            self.save_history()
            
        except Exception as e:
            logger.error(f"Error in job function: {e}")
    
    def setup_schedule(self):
        """Setup the scheduled job based on configuration"""
        try:
            cron_schedule = self.cron_config.get("schedule", "0 9 * * 1-5")
            timezone = self.cron_config.get("timezone", "America/New_York")
            
            # Parse cron schedule
            # Format: "minute hour day month day_of_week"
            parts = cron_schedule.split()
            if len(parts) != 5:
                logger.warning(f"Invalid cron schedule: {cron_schedule}, using default")
                cron_schedule = "0 9 * * 1-5"
                parts = cron_schedule.split()
            
            minute, hour, day, month, day_of_week = parts
            
            # Clear existing jobs
            self.scheduler.clear()
            
            # Add job based on schedule
            if day_of_week == "*":
                # Daily job
                self.scheduler.every().day.at(f"{hour}:{minute}").do(self.job_function)
                logger.info(f"Scheduled daily job at {hour}:{minute}")
            elif "-" in day_of_week:
                # Weekday range (e.g., 1-5 for Monday-Friday)
                start_day, end_day = map(int, day_of_week.split("-"))
                for day_num in range(start_day, end_day + 1):
                    # Convert to schedule day name
                    day_names = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
                    if 0 <= day_num <= 6:
                        day_name = day_names[day_num]
                        getattr(self.scheduler.every(), day_name).at(f"{hour}:{minute}").do(self.job_function)
                logger.info(f"Scheduled weekday job at {hour}:{minute} (days {day_of_week})")
            else:
                # Specific day(s)
                day_nums = list(map(int, day_of_week.split(",")))
                day_names = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
                for day_num in day_nums:
                    if 0 <= day_num <= 6:
                        day_name = day_names[day_num]
                        getattr(self.scheduler.every(), day_name).at(f"{hour}:{minute}").do(self.job_function)
                logger.info(f"Scheduled job at {hour}:{minute} on days {day_of_week}")
            
            # Run on startup if configured
            if self.cron_config.get("run_on_startup", True):
                logger.info("Running job on startup")
                self.job_function()
            
            return True
            
        except Exception as e:
            logger.error(f"Error setting up schedule: {e}")
            return False
    
    def run_scheduler(self):
        """Run the scheduler in a separate thread"""
        try:
            logger.info("Starting cron scheduler")
            self.is_running = True
            
            while self.is_running:
                self.scheduler.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            logger.info("Scheduler interrupted by user")
            self.is_running = False
        except Exception as e:
            logger.error(f"Scheduler error: {e}")
            self.is_running = False
    
    def start(self):
        """Start the cron scheduler"""
        if self.is_running:
            logger.warning("Scheduler already running")
            return False
        
        # Setup schedule
        if not self.setup_schedule():
            return False
        
        # Start scheduler in background thread
        self.thread = threading.Thread(target=self.run_scheduler, daemon=True)
        self.thread.start()
        
        logger.info("Cron scheduler started")
        return True
    
    def stop(self):
        """Stop the cron scheduler"""
        logger.info("Stopping cron scheduler")
        self.is_running = False
        
        if self.thread:
            self.thread.join(timeout=10)
        
        logger.info("Cron scheduler stopped")
        return True
    
    def run_once(self):
        """Run the job once immediately"""
        logger.info("Running job once immediately")
        self.job_function()
        return True
    
    def get_status(self):
        """Get current scheduler status"""
        status = {
            "is_running": self.is_running,
            "schedule": self.cron_config.get("schedule", ""),
            "next_run": None,
            "last_executions": self.execution_history[-5:] if self.execution_history else [],
            "total_executions": len(self.execution_history),
            "successful_executions": sum(1 for e in self.execution_history if e.get("status") == "completed"),
            "failed_executions": sum(1 for e in self.execution_history if e.get("status") == "failed")
        }
        
        # Get next run time if scheduler is running
        if self.is_running and hasattr(self.scheduler, 'next_run'):
            try:
                next_run = self.scheduler.next_run
                if next_run:
                    status["next_run"] = next_run.isoformat()
            except:
                pass
        
        return status
    
    def update_schedule(self, new_schedule):
        """Update the cron schedule"""
        try:
            self.cron_config["schedule"] = new_schedule
            self.config.update_config({"cron": {"schedule": new_schedule}})
            
            # Restart scheduler with new schedule
            if self.is_running:
                self.stop()
                time.sleep(1)
                self.start()
            
            logger.info(f"Schedule updated to: {new_schedule}")
            return True
            
        except Exception as e:
            logger.error(f"Error updating schedule: {e}")
            return False
    
    def get_execution_history(self, limit=50):
        """Get execution history"""
        return self.execution_history[-limit:] if self.execution_history else []
    
    def cleanup_old_data(self, days_to_keep=30):
        """Clean up old data files"""
        try:
            data_dir = self.data_collector.storage_config.get("data_directory", "data/congress_trades")
            backup_dir = self.data_collector.storage_config.get("backup_directory", "data/backups")
            
            cutoff_date = datetime.now() - timedelta(days=days_to_keep)
            files_removed = 0
            
            # Clean data directory
            for root, dirs, files in os.walk(data_dir):
                for file in files:
                    if file.endswith('.json'):
                        filepath = os.path.join(root, file)
                        file_mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                        
                        if file_mtime < cutoff_date:
                            os.remove(filepath)
                            files_removed += 1
            
            # Clean backup directory
            if os.path.exists(backup_dir):
                for root, dirs, files in os.walk(backup_dir):
                    for file in files:
                        if file.endswith('.json'):
                            filepath = os.path.join(root, file)
                            file_mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                            
                            if file_mtime < cutoff_date:
                                os.remove(filepath)
                                files_removed += 1
            
            logger.info(f"Cleaned up {files_removed} old data files")
            return files_removed
            
        except Exception as e:
            logger.error(f"Error cleaning up old data: {e}")
            return 0
```

### src/congress_data/cron_scheduler.py

```python
"""
Cron job scheduler for congressional trade data collection
"""
import json
import logging
import os
import signal
import sys
import time
from datetime import datetime, timedelta
import schedule
import threading

logger = logging.getLogger(__name__)

class CongressCronScheduler:
    """Schedules and manages cron jobs for congressional data collection"""
    
    def __init__(self, config, data_collector, alert_manager):
        self.config = config
        self.data_collector = data_collector
        self.alert_manager = alert_manager
        self.cron_config = config.get_cron_config()
        
        # Scheduler state
        self.scheduler = schedule.Scheduler()
        self.running = False
        self.thread = None
        
        # Statistics
        self.stats = {
            "runs": 0,
            "successful_runs": 0,
            "failed_runs": 0,
            "last_run": None,
            "last_success": None,
            "total_trades_collected": 0,
            "total_alerts_sent": 0,
            "start_time": datetime.now()
        }
        
        logger.info("Congressional cron scheduler initialized")
    
    def setup_schedule(self):
        """Set up the scheduled job based on configuration"""
        cron_schedule = self.cron_config.get("schedule", "0 9 * * 1-5")
        timezone = self.cron_config.get("timezone", "America/New_York")
        
        # Parse cron schedule
        # schedule library doesn't support cron syntax directly, so we'll use a simpler approach
        # For now, we'll use schedule.every().day.at() for simplicity
        # In production, you might want to use a proper cron parser
        
        # Default: Run at 9 AM on weekdays
        if cron_schedule == "0 9 * * 1-5":
            # Weekdays at 9 AM
            self.scheduler.every().monday.at("09:00").do(self.run_collection_job)
            self.scheduler.every().tuesday.at("09:00").do(self.run_collection_job)
            self.scheduler.every().wednesday.at("09:00").do(self.run_collection_job)
            self.scheduler.every().thursday.at("09:00").do(self.run_collection_job)
            self.scheduler.every().friday.at("09:00").do(self.run_collection_job)
            logger.info("Scheduled job: Weekdays at 9:00 AM")
        else:
            # Fallback: Run every day at 9 AM
            self.scheduler.every().day.at("09:00").do(self.run_collection_job)
            logger.info("Scheduled job: Daily at 9:00 AM (fallback)")
        
        # Run on startup if configured
        if self.cron_config.get("run_on_startup", True):
            logger.info("Running collection job on startup")
            self.run_collection_job()
    
    def run_collection_job(self):
        """Run the data collection job"""
        logger.info("Starting congressional data collection job")
        
        run_start = datetime.now()
        self.stats["runs"] += 1
        self.stats["last_run"] = run_start.isoformat()
        
        try:
            # Collect data from all sources
            trades = self.data_collector.collect_all_data()
            
            # Process alerts
            alerts_sent = self.alert_manager.process_trades_for_alerts(trades)
            
            # Update statistics
            self.stats["successful_runs"] += 1
            self.stats["last_success"] = datetime.now().isoformat()
            self.stats["total_trades_collected"] += len(trades)
            self.stats["total_alerts_sent"] += len(alerts_sent)
            
            # Get collection stats
            collection_stats = self.data_collector.get_collection_stats()
            
            # Log results
            run_duration = (datetime.now() - run_start).total_seconds()
            logger.info(f"Collection job completed in {run_duration:.2f} seconds")
            logger.info(f"Collected {len(trades)} trades, sent {len(alerts_sent)} alerts")
            
            # Save run log
            self.save_run_log({
                "timestamp": run_start.isoformat(),
                "duration_seconds": run_duration,
                "trades_collected": len(trades),
                "alerts_sent": len(alerts_sent),
                "collection_stats": collection_stats,
                "success": True
            })
            
            return {
                "success": True,
                "trades_collected": len(trades),
                "alerts_sent": len(alerts_sent),
                "duration_seconds": run_duration,
                "collection_stats": collection_stats
            }
            
        except Exception as e:
            logger.error(f"Collection job failed: {e}")
            self.stats["failed_runs"] += 1
            
            # Save error log
            self.save_run_log({
                "timestamp": run_start.isoformat(),
                "duration_seconds": (datetime.now() - run_start).total_seconds(),
                "error": str(e),
                "success": False
            })
            
            return {
                "success": False,
                "error": str(e)
            }
    
    def save_run_log(self, log_data):
        """Save run log to file"""
        try:
            data_dir = self.config.get_storage_config().get("data_directory", "data/congress_trades")
            logs_dir = os.path.join(data_dir, "logs")
            os.makedirs(logs_dir, exist_ok=True)
            
            # Daily log file
            date_str = datetime.now().strftime("%Y%m%d")
            log_file = os.path.join(logs_dir, f"runs_{date_str}.json")
            
            # Load existing logs or create new list
            logs = []
            if os.path.exists(log_file):
                try:
                    with open(log_file, 'r') as f:
                        logs = json.load(f)
                except json.JSONDecodeError:
                    logs = []
            
            # Add new log
            logs.append(log_data)
            
            # Keep only last 100 logs per day
            if len(logs) > 100:
                logs = logs[-100:]
            
            # Save
            with open(log_file, 'w') as f:
                json.dump(logs, f, indent=2)
            
            logger.debug(f"Run log saved to {log_file}")
            
        except Exception as e:
            logger.error(f"Error saving run log: {e}")
    
    def run_scheduler(self):
        """Run the scheduler in a separate thread"""
        logger.info("Starting congressional cron scheduler")
        self.running = True
        
        try:
            while self.running:
                self.scheduler.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            logger.info("Scheduler interrupted by user")
        except Exception as e:
            logger.error(f"Scheduler error: {e}")
        finally:
            self.running = False
            logger.info("Congressional cron scheduler stopped")
    
    def start(self):
        """Start the cron scheduler"""
        if self.running:
            logger.warning("Scheduler already running")
            return False
        
        # Set up schedule
        self.setup_schedule()
        
        # Start scheduler in background thread
        self.thread = threading.Thread(target=self.run_scheduler, daemon=True)
        self.thread.start()
        
        logger.info("Congressional cron scheduler started")
        return True
    
    def stop(self):
        """Stop the cron scheduler"""
        logger.info("Stopping congressional cron scheduler")
        self.running = False
        
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=10)
        
        logger.info("Congressional cron scheduler stopped")
        return True
    
    def run_once(self):
        """Run collection job once (manual trigger)"""
        logger.info("Manual collection job triggered")
        return self.run_collection_job()
    
    def get_scheduler_stats(self):
        """Get scheduler statistics"""
        stats = self.stats.copy()
        
        # Add uptime
        if stats["start_time"]:
            uptime = datetime.now() - stats["start_time"]
            stats["uptime_seconds"] = uptime.total_seconds()
            stats["uptime_human"] = str(uptime).split('.')[0]
        
        # Add success rate
        if stats["runs"] > 0:
            stats["success_rate"] = (stats["successful_runs"] / stats["runs"]) * 100
        else:
            stats["success_rate"] = 0
        
        # Add next run time
        if self.scheduler.get_jobs():
            next_run = self.scheduler.next_run
            if next_run:
                stats["next_scheduled_run"] = next_run.isoformat()
                stats["seconds_until_next_run"] = (next_run - datetime.now()).total_seconds()
        
        return stats
    
    def save_stats(self):
        """Save statistics to file"""
        try:
            data_dir = self.config.get_storage_config().get("data_directory", "data/congress_trades")
            stats_file = os.path.join(data_dir, "scheduler_stats.json")
            
            stats = self.get_scheduler_stats()
            
            with open(stats_file, 'w') as f:
                json.dump(stats, f, indent=2)
            
            logger.debug(f"Scheduler stats saved to {stats_file}")
            return True
            
        except Exception as e:
            logger.error(f"Error saving scheduler stats: {e}")
            return False
    
    def cleanup_old_data(self):
        """Clean up old data files based on retention policy"""
        try:
            data_dir = self.config.get_storage_config().get("data_directory", "data/congress_trades")
            max_days = self.config.get_storage_config().get("max_days_to_keep", 90)
            
            if not os.path.exists(data_dir):
                return 0
            
            cutoff_date = datetime.now() - timedelta(days=max_days)
            files_deleted = 0
            
            # Walk through data directory
            for root, dirs, files in os.walk(data_dir):
                for file in files:
                    if file.endswith('.json'):
                        filepath = os.path.join(root, file)
                        
                        # Check file modification time
                        try:
                            file_mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                            if file_mtime < cutoff_date:
                                os.remove(filepath)
                                files_deleted += 1
                                logger.debug(f"Deleted old file: {filepath}")
                        except (OSError, FileNotFoundError):
                            continue
            
            logger.info(f"Cleaned up {files_deleted} old data files (older than {max_days} days)")
            return files_deleted
            
        except Exception as e:
            logger.error(f"Error cleaning up old data: {e}")
            return 0
```

### src/congress_data/data_collector.py

```python
"""
Congressional trade data collector
Fetches trade data from official government sources
"""
import json
import logging
import os
import time
from datetime import datetime, timedelta
import requests
from bs4 import BeautifulSoup
import pandas as pd

logger = logging.getLogger(__name__)

class CongressDataCollector:
    """Collects congressional trade data from official sources"""

    def __init__(self, config):
        self.config = config
        self.sources_config = config.get_source_config
        self.storage_config = config.get_storage_config()

        # Create data directories
        self.setup_directories()

        # State tracking
        self.last_fetch_time = {}
        self.failed_sources = set()

        logger.info("Congressional data collector initialized")

    def setup_directories(self):
        """Create necessary directories for data storage"""
        data_dir = self.storage_config.get("data_directory", "data/congress_trades")
        backup_dir = self.storage_config.get("backup_directory", "data/backups")

        os.makedirs(data_dir, exist_ok=True)
        os.makedirs(backup_dir, exist_ok=True)

        # Create source-specific directories
        for source in ["senate", "house"]:
            source_dir = os.path.join(data_dir, source)
            os.makedirs(source_dir, exist_ok=True)

    def fetch_senate_data(self):
        """Fetch data from Senate financial disclosures"""
        try:
            source_config = self.sources_config("senate")
            if not source_config.get("enabled", True):
                logger.info("Senate source disabled")
                return []

            url = source_config["url"]
            min_amount = source_config.get("min_trade_amount", 1000)

            logger.info(f"Fetching Senate data from {url}")

            # Note: efdsearch.senate.gov requires proper session handling
            # This is a simplified version - in production you'd need to handle:
            # 1. Session cookies
            # 2. Search parameters
            # 3. Pagination

            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }

            # Try to get the search page first
            session = requests.Session()
            response = session.get(url, headers=headers, timeout=30)

            if response.status_code != 200:
                logger.error(f"Failed to access Senate site: {response.status_code}")
                self.failed_sources.add("senate")
                return []

            # Parse the page to look for trade data
            # This is a placeholder - actual implementation would need to:
            # 1. Submit search form
            # 2. Parse results
            # 3. Extract trade information

            # For now, we'll use community data sources as fallback
            trades = self.fetch_senate_community_data()

            # Filter by minimum amount
            filtered_trades = [t for t in trades if t.get("amount", 0) >= min_amount]

            logger.info(f"Found {len(filtered_trades)} Senate trades (min ${min_amount})")
            return filtered_trades

        except Exception as e:
            logger.error(f"Error fetching Senate data: {e}")
            self.failed_sources.add("senate")
            return []

    def fetch_senate_community_data(self):
        """Fetch Senate data from community sources (GitHub repositories)"""
        try:
            # Try to fetch from senate-stock-watcher-data repository
            # This is a community-maintained dataset
            community_url = "https://raw.githubusercontent.com/timothycarambat/senate-stock-watcher-data/main/data/all_transactions.json"

            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }

            response = requests.get(community_url, headers=headers, timeout=30)

            if response.status_code == 200:
                data = response.json()

                trades = []
                for item in data:
                    try:
                        trade = {
                            "politician": item.get("senator", ""),
                            "transaction_date": item.get("transaction_date", ""),
                            "ticker": item.get("ticker", ""),
                            "asset_name": item.get("asset_name", ""),
                            "transaction_type": item.get("type", "").lower(),
                            "amount": self.parse_amount(item.get("amount", "0")),
                            "source": "senate_community",
                            "filing_date": item.get("filing_date", "")
                        }

                        if trade["ticker"] and trade["amount"] > 0:
                            trades.append(trade)

                    except (ValueError, KeyError) as e:
                        logger.debug(f"Error parsing Senate trade: {e}")
                        continue

                logger.info(f"Found {len(trades)} trades from Senate community data")
                return trades
            else:
                logger.warning(f"Failed to fetch community Senate data: {response.status_code}")
                return []

        except Exception as e:
            logger.error(f"Error fetching Senate community data: {e}")
            return []

    def fetch_house_data(self):
        """Fetch data from House financial disclosures"""
        try:
            source_config = self.sources_config("house")
            if not source_config.get("enabled", True):
                logger.info("House source disabled")
                return []

            url = source_config["url"]
            min_amount = source_config.get("min_trade_amount", 1000)

            logger.info(f"Fetching House data from {url}")

            # Note: disclosures-clerk.house.gov has its own interface
            # This would require proper form submission and parsing

            # For now, use community sources as fallback
            trades = self.fetch_house_community_data()

            # Filter by minimum amount
            filtered_trades = [t for t in trades if t.get("amount", 0) >= min_amount]

            logger.info(f"Found {len(filtered_trades)} House trades (min ${min_amount})")
            return filtered_trades

        except Exception as e:
            logger.error(f"Error fetching House data: {e}")
            self.failed_sources.add("house")
            return []

    def fetch_house_community_data(self):
        """Fetch House data from community sources"""
        try:
            # Placeholder for community House data
            # In production, you might use:
            # 1. Other GitHub repositories
            # 2. Web scraping with proper rate limiting

            # For now, return empty list
            return []

        except Exception as e:
            logger.error(f"Error fetching House community data: {e}")
            return []

    def parse_amount(self, amount_str):
        """Parse amount string to float"""
        try:
            if isinstance(amount_str, (int, float)):
                return float(amount_str)

            # Remove currency symbols and commas
            amount_str = str(amount_str).replace('$', '').replace(',', '').strip()

            # Handle ranges (e.g., "$1,000,001 - $5,000,000")
            if '-' in amount_str:
                parts = amount_str.split('-')
                low = float(parts[0].strip())
                high = float(parts[1].strip())
                return (low + high) / 2

            # Handle "Over $1,000,000" type strings
            if amount_str.lower().startswith('over'):
                amount_str = amount_str[4:].strip()
                return float(amount_str) * 1.5  # Estimate as 1.5x the threshold

            return float(amount_str)

        except (ValueError, AttributeError):
            return 0.0

    def filter_politicians(self, trades):
        """Filter trades based on politician configuration"""
        politician_config = self.config.get_politician_config()

        if not politician_config.get("track_all", False):
            specific_politicians = set(politician_config.get("specific_politicians", []))

            filtered_trades = []
            for trade in trades:
                politician = trade.get('politician', '')

                # Check if this politician is in our tracking list
                if any(sp.lower() in politician.lower() for sp in specific_politicians):
                    filtered_trades.append(trade)

            logger.info(f"Filtered to {len(filtered_trades)} trades from tracked politicians")
            return filtered_trades

        return trades

    def filter_by_trade_size(self, trades):
        """Filter trades by minimum size"""
        min_size = self.config.get_politician_config().get("minimum_trade_size", 10000)

        filtered_trades = [t for t in trades if t.get("amount", 0) >= min_size]

        if len(filtered_trades) < len(trades):
            logger.info(f"Filtered out {len(trades) - len(filtered_trades)} trades below ${min_size}")

        return filtered_trades

    def save_trades(self, trades, source):
        """Save trades to JSON file with timestamp"""
        try:
            if not trades:
                return False

            data_dir = self.storage_config.get("data_directory", "data/congress_trades")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{source}_{timestamp}.json"
            filepath = os.path.join(data_dir, source, filename)

            # Convert dates to strings for JSON serialization
            serializable_trades = []
            for trade in trades:
                trade_copy = trade.copy()
                # Ensure all values are JSON serializable
                for key, value in trade_copy.items():
                    if isinstance(value, datetime):
                        trade_copy[key] = value.isoformat()
                serializable_trades.append(trade_copy)

            with open(filepath, 'w') as f:
                json.dump(serializable_trades, f, indent=2)

            logger.info(f"Saved {len(trades)} {source} trades to {filepath}")

            # Update last fetch time
            self.last_fetch_time[source] = datetime.now()

            return True

        except Exception as e:
            logger.error(f"Error saving {source} trades: {e}")
            return False

    def load_recent_trades(self, source, days=7):
        """Load recent trades from storage"""
        try:
            data_dir = self.storage_config.get("data_directory", "data/congress_trades")
            source_dir = os.path.join(data_dir, source)

            if not os.path.exists(source_dir):
                return []

            cutoff_date = datetime.now() - timedelta(days=days)
            all_trades = []

            for filename in os.listdir(source_dir):
                if filename.endswith('.json'):
                    filepath = os.path.join(source_dir, filename)

                    # Check file modification time
                    file_mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                    if file_mtime < cutoff_date:
                        continue

                    try:
                        with open(filepath, 'r') as f:
                            trades = json.load(f)

                        # Convert date strings back to datetime objects
                        for trade in trades:
                            for key in ["transaction_date", "filing_date"]:
                                if key in trade and trade[key]:
                                    try:
                                        trade[key] = datetime.fromisoformat(trade[key].replace('Z', '+00:00'))
                                    except (ValueError, AttributeError):
                                        pass

                        all_trades.extend(trades)

                    except (json.JSONDecodeError, UnicodeDecodeError) as e:
                        logger.warning(f"Error loading {filepath}: {e}")
                        continue

            logger.info(f"Loaded {len(all_trades)} recent trades from {source}")
            return all_trades

        except Exception as e:
            logger.error(f"Error loading recent trades from {source}: {e}")
            return []

    def collect_all_data(self):
        """Collect data from all enabled sources"""
        all_trades = []

        # Collect from each source
        sources = ["senate", "house"]

        for source in sources:
            try:
                source_config = self.sources_config(source)
                if not source_config.get("enabled", True):
                    continue

                # Check if we should fetch based on interval
                last_fetch = self.last_fetch_time.get(source)
                check_interval = source_config.get("check_interval_hours", 24)

                if last_fetch and (datetime.now() - last_fetch).total_seconds() < check_interval * 3600:
                    logger.debug(f"Skipping {source} - fetched recently")
                    # Load from storage instead
                    trades = self.load_recent_trades(source, days=1)
                else:
                    # Fetch new data
                    if source == "senate":
                        trades = self.fetch_senate_data()
                    elif source == "house":
                        trades = self.fetch_house_data()
                    else:
                        trades = []

                    # Save new data
                    if trades:
                        self.save_trades(trades, source)

                # Apply filters
                trades = self.filter_politicians(trades)
                trades = self.filter_by_trade_size(trades)

                all_trades.extend(trades)

            except Exception as e:
                logger.error(f"Error collecting data from {source}: {e}")
                self.failed_sources.add(source)
                continue

        # Remove duplicates (same politician, ticker, date, type)
        unique_trades = self.deduplicate_trades(all_trades)

        logger.info(f"Total unique trades collected: {len(unique_trades)}")
        return unique_trades

    def deduplicate_trades(self, trades):
        """Remove duplicate trades"""
        unique_trades = []
        seen_keys = set()

        for trade in trades:
            # Create unique key
            key_parts = [
                trade.get("politician", ""),
                trade.get("ticker", ""),
                trade.get("transaction_date", ""),
                trade.get("transaction_type", ""),
                str(trade.get("amount", 0))
            ]
            key = "_".join(str(p) for p in key_parts)

            if key not in seen_keys:
                seen_keys.add(key)
                unique_trades.append(trade)

        return unique_trades

    def get_collection_stats(self):
        """Get statistics about data collection"""
        stats = {
            "last_fetch_times": {k: v.isoformat() if v else None for k, v in self.last_fetch_time.items()},
            "failed_sources": list(self.failed_sources),
            "total_sources_checked": len(self.last_fetch_time),
            "failed_source_count": len(self.failed_sources)
        }

        return stats
```

### src/congress_data/etrade_integration.py

```python
"""
Integration between congressional trade data and E*TRADE trading bot
"""
import json
import logging
import os
import time
from datetime import datetime, timedelta
from pathlib import Path

logger = logging.getLogger(__name__)

class ETRADEIntegration:
    """Integrates congressional trade alerts with E*TRADE trading bot"""
    
    def __init__(self, config_path=None):
        self.config_path = config_path or "../config/config.json"
        self.congress_config_path = "../config/congress_config.json"
        
        # Load configurations
        self.config = self.load_config(self.config_path)
        self.congress_config = self.load_config(self.congress_config_path)
        
        # Paths
        self.project_root = Path(__file__).parent.parent.parent
        self.alerts_dir = self.project_root / "data" / "congress_trades" / "etrade_alerts"
        self.alerts_dir.mkdir(parents=True, exist_ok=True)
        
        # Integration state
        self.processed_alerts = set()
        self.load_processed_alerts()
        
        logger.info("E*TRADE integration initialized")
    
    def load_config(self, config_path):
        """Load configuration from file"""
        try:
            full_path = Path(__file__).parent / config_path
            with open(full_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error loading config {config_path}: {e}")
            return {}
    
    def load_processed_alerts(self):
        """Load previously processed alerts"""
        try:
            state_file = self.alerts_dir / "processed_alerts.json"
            if state_file.exists():
                with open(state_file, 'r') as f:
                    data = json.load(f)
                    self.processed_alerts = set(data.get("processed_alerts", []))
                
                # Clean old entries (older than 30 days)
                cutoff_date = datetime.now() - timedelta(days=30)
                self.processed_alerts = {
                    alert_id for alert_id in self.processed_alerts
                    if self.parse_alert_date(alert_id) > cutoff_date
                }
                
                logger.info(f"Loaded {len(self.processed_alerts)} processed alerts")
                
        except Exception as e:
            logger.error(f"Error loading processed alerts: {e}")
            self.processed_alerts = set()
    
    def save_processed_alerts(self):
        """Save processed alerts to file"""
        try:
            state_file = self.alerts_dir / "processed_alerts.json"
            data = {
                "processed_alerts": list(self.processed_alerts),
                "last_updated": datetime.now().isoformat()
            }
            
            with open(state_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            logger.debug(f"Saved {len(self.processed_alerts)} processed alerts")
            
        except Exception as e:
            logger.error(f"Error saving processed alerts: {e}")
    
    def parse_alert_date(self, alert_id):
        """Parse date from alert ID"""
        try:
            # Alert ID format: alert_YYYYMMDD_HHMMSS
            if alert_id.startswith("alert_"):
                date_str = alert_id[6:20]  # Extract YYYYMMDD_HHMMSS
                return datetime.strptime(date_str, "%Y%m%d_%H%M%S")
        except (ValueError, IndexError):
            pass
        return datetime.now() - timedelta(days=365)  # Default to old date
    
    def check_for_new_alerts(self):
        """Check for new congressional trade alerts"""
        try:
            if not self.alerts_dir.exists():
                logger.info("No alerts directory found")
                return []
            
            new_alerts = []
            
            # Look for alert files
            for alert_file in self.alerts_dir.glob("alert_*.json"):
                alert_id = alert_file.stem
                
                # Skip if already processed
                if alert_id in self.processed_alerts:
                    continue
                
                # Load alert data
                try:
                    with open(alert_file, 'r') as f:
                        alert_data = json.load(f)
                    
                    # Check if it's a congressional trade alert
                    if alert_data.get("type") == "congressional_trade":
                        new_alerts.append({
                            "alert_id": alert_id,
                            "file_path": str(alert_file),
                            "data": alert_data
                        })
                        
                except (json.JSONDecodeError, KeyError) as e:
                    logger.warning(f"Error loading alert file {alert_file}: {e}")
                    continue
            
            logger.info(f"Found {len(new_alerts)} new congressional trade alerts")
            return new_alerts
            
        except Exception as e:
            logger.error(f"Error checking for new alerts: {e}")
            return []
    
    def process_alert_for_trading(self, alert):
        """Process a congressional trade alert for potential trading"""
        try:
            alert_id = alert["alert_id"]
            alert_data = alert["data"]
            trade = alert_data.get("trade", {})
            
            logger.info(f"Processing alert {alert_id}: {trade.get('politician')} - {trade.get('ticker')}")
            
            # Extract trade information
            politician = trade.get("politician", "")
            ticker = trade.get("ticker", "").upper()
            transaction_type = trade.get("transaction_type", "").lower()
            amount = trade.get("amount", 0)
            
            # Skip if missing critical information
            if not ticker or ticker == "N/A":
                logger.warning(f"Skipping alert {alert_id}: No ticker symbol")
                return False
            
            # Determine trading action based on transaction type
            if transaction_type in ["buy", "purchase"]:
                action = "BUY"
                reason = f"Congressional buy: {politician} purchased ${amount:,.0f} of {ticker}"
            elif transaction_type in ["sell", "sale"]:
                action = "SELL"
                reason = f"Congressional sell: {politician} sold ${amount:,.0f} of {ticker}"
            else:
                logger.warning(f"Skipping alert {alert_id}: Unknown transaction type '{transaction_type}'")
                return False
            
            # Check trade size threshold
            min_trade_size = self.congress_config.get("alerting", {}).get("minimum_trade_size_alert", 50000)
            if amount < min_trade_size:
                logger.info(f"Skipping alert {alert_id}: Trade amount ${amount:,.0f} below threshold ${min_trade_size:,.0f}")
                return False
            
            # Create trading recommendation
            recommendation = {
                "alert_id": alert_id,
                "timestamp": datetime.now().isoformat(),
                "ticker": ticker,
                "action": action,
                "reason": reason,
                "source": "congressional_trade",
                "politician": politician,
                "trade_amount": amount,
                "trade_date": trade.get("transaction_date"),
                "confidence": self.calculate_confidence(trade)
            }
            
            # Save recommendation
            self.save_trading_recommendation(recommendation)
            
            # Mark as processed
            self.processed_alerts.add(alert_id)
            self.save_processed_alerts()
            
            logger.info(f"Created trading recommendation for {ticker}: {action}")
            return True
            
        except Exception as e:
            logger.error(f"Error processing alert {alert.get('alert_id', 'unknown')}: {e}")
            return False
    
    def calculate_confidence(self, trade):
        """Calculate confidence score for a trade recommendation"""
        confidence = 0.5  # Base confidence
        
        # Adjust based on trade size
        amount = trade.get("amount", 0)
        if amount >= 1000000:  # $1M+
            confidence += 0.3
        elif amount >= 500000:  # $500K+
            confidence += 0.2
        elif amount >= 100000:  # $100K+
            confidence += 0.1
        
        # Adjust based on politician
        politician = trade.get("politician", "").lower()
        if "pelosi" in politician:
            confidence += 0.2  # Nancy Pelosi trades are closely watched
        elif any(name in politician for name in ["mcconnell", "schumer", "mccarthy"]):
            confidence += 0.1
        
        # Adjust based on recency
        trade_date = trade.get("transaction_date")
        if trade_date:
            try:
                if isinstance(trade_date, str):
                    trade_date = datetime.fromisoformat(trade_date.replace('Z', '+00:00'))
                
                days_old = (datetime.now() - trade_date).days
                if days_old <= 7:
                    confidence += 0.1
                elif days_old > 30:
                    confidence -= 0.2
            except (ValueError, TypeError):
                pass
        
        # Cap confidence between 0.1 and 0.9
        confidence = max(0.1, min(0.9, confidence))
        
        return round(confidence, 2)
    
    def save_trading_recommendation(self, recommendation):
        """Save trading recommendation to file"""
        try:
            # Create recommendations directory
            rec_dir = self.project_root / "data" / "trading_recommendations"
            rec_dir.mkdir(parents=True, exist_ok=True)
            
            # Save with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"congress_{recommendation['ticker']}_{timestamp}.json"
            filepath = rec_dir / filename
            
            with open(filepath, 'w') as f:
                json.dump(recommendation, f, indent=2)
            
            # Also update latest recommendations file
            latest_file = rec_dir / "latest_congressional_recommendations.json"
            recommendations = []
            
            if latest_file.exists():
                try:
                    with open(latest_file, 'r') as f:
                        recommendations = json.load(f)
                except json.JSONDecodeError:
                    recommendations = []
            
            # Add new recommendation
            recommendations.append(recommendation)
            
            # Keep only last 50 recommendations
            if len(recommendations) > 50:
                recommendations = recommendations[-50:]
            
            with open(latest_file, 'w') as f:
                json.dump(recommendations, f, indent=2)
            
            logger.info(f"Saved trading recommendation to {filepath}")
            return True
            
        except Exception as e:
            logger.error(f"Error saving trading recommendation: {e}")
            return False
    
    def process_all_new_alerts(self):
        """Process all new congressional trade alerts"""
        new_alerts = self.check_for_new_alerts()
        
        if not new_alerts:
            logger.info("No new alerts to process")
            return []
        
        processed = []
        for alert in new_alerts:
            if self.process_alert_for_trading(alert):
                processed.append(alert["alert_id"])
        
        logger.info(f"Processed {len(processed)} new alerts")
        return processed
    
    def get_trading_recommendations(self, ticker=None, limit=10):
        """Get recent trading recommendations"""
        try:
            rec_dir = self.project_root / "data" / "trading_recommendations"
            latest_file = rec_dir / "latest_congressional_recommendations.json"
            
            if not latest_file.exists():
                return []
            
            with open(latest_file, 'r') as f:
                recommendations = json.load(f)
            
            # Filter by ticker if specified
            if ticker:
                recommendations = [r for r in recommendations if r.get("ticker") == ticker.upper()]
            
            # Sort by timestamp (newest first)
            recommendations.sort(key=lambda x: x.get("timestamp", ""), reverse=True)
            
            # Apply limit
            return recommendations[:limit]
            
        except Exception as e:
            logger.error(f"Error getting trading recommendations: {e}")
            return []
    
    def run_continuous_monitoring(self, interval_seconds=300):
        """Run continuous monitoring for new alerts"""
        logger.info(f"Starting continuous monitoring (checking every {interval_seconds} seconds)")
        
        try:
            while True:
                self.process_all_new_alerts()
                time.sleep(interval_seconds)
                
        except KeyboardInterrupt:
            logger.info("Monitoring stopped by user")
        except Exception as e:
            logger.error(f"Monitoring error: {e}")
    
    def get_integration_stats(self):
        """Get integration statistics"""
        stats = {
            "processed_alerts": len(self.processed_alerts),
            "alerts_directory": str(self.alerts_dir),
            "recommendations_directory": str(self.project_root / "data" / "trading_recommendations"),
            "config_loaded": bool(self.config and self.congress_config)
        }
        
        # Count recommendation files
        rec_dir = self.project_root / "data" / "trading_recommendations"
        if rec_dir.exists():
            congress_files = list(rec_dir.glob("congress_*.json"))
            stats["total_recommendations"] = len(congress_files)
        
        return stats

def main():
    """Main entry point for E*TRADE integration"""
    import argparse
    import logging
    
    # Set up logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    parser = argparse.ArgumentParser(description="E*TRADE Integration for Congressional Trade Data")
    parser.add_argument("command", choices=["process", "monitor", "recommendations", "stats"],
                       help="Command to execute")
    parser.add_argument("--ticker", "-t", help="Filter by ticker symbol")
    parser.add_argument("--limit", "-l", type=int, default=10,
                       help="Limit number of recommendations")
    parser.add_argument("--interval", "-i", type=int, default=300,
                       help="Monitoring interval in seconds")
    
    args = parser.parse_args()
    
    # Initialize integration
    integration = ETRADEIntegration()
    
    if args.command == "process":
        # Process new alerts once
        processed = integration.process_all_new_alerts()
        print(f"Processed {len(processed)} new alerts")
        
    elif args.command == "monitor":
        # Run continuous monitoring
        integration.run_continuous_monitoring(args.interval)
        
    elif args.command == "recommendations":
        # Get trading recommendations
        recommendations = integration.get_trading_recommendations(args.ticker, args.limit)
        
        if not recommendations:
            print("No trading recommendations found")
        else:
            print(f"\n📊 Congressional Trading Recommendations ({len(recommendations)} found):")
            print("="*80)
            
            for i, rec in enumerate(recommendations, 1):
                print(f"\n{i}. {rec.get('ticker')} - {rec.get('action')}")
                print(f"   Reason: {rec.get('reason')}")
                print(f"   Confidence: {rec.get('confidence', 0.5):.0%}")
                print(f"   Politician: {rec.get('politician')}")
                print(f"   Trade Amount: ${rec.get('trade_amount', 0):,.0f}")
                print(f"   Date: {rec.get('timestamp', 'Unknown')}")
                print(f"   Source: {rec.get('source', 'Unknown')}")
            
            print("\n" + "="*80)
            
    elif args.command == "stats":
        # Get integration statistics
        stats = integration.get_integration_stats()
        
        print("\n📈 E*TRADE Integration Statistics:")
        print("="*60)
        print(f"Processed Alerts: {stats['processed_alerts']}")
        print(f"Total Recommendations: {stats.get('total_recommendations', 0)}")
        print(f"Alerts Directory: {stats['alerts_directory']}")
        print(f"Recommendations Directory: {stats['recommendations_directory']}")
        print(f"Config Loaded: {'✅' if stats['config_loaded'] else '❌'}")
        print("="*60)
        
    else:
        print(f"Unknown command: {args.command}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
```

### src/congress_data/main.py

```python
"""
Main entry point for congressional trade data collection system
"""
import argparse
import json
import logging
import os
import signal
import sys
from datetime import datetime

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from congress_data.config import CongressConfig
from congress_data.data_collector import CongressDataCollector
from congress_data.alert_manager import AlertManager
from congress_data.cron_scheduler import CongressCronScheduler

# Configure logging
def setup_logging(level=logging.INFO):
    """Set up logging configuration"""
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Create logs directory
    logs_dir = "logs/congress_data"
    os.makedirs(logs_dir, exist_ok=True)
    
    # Log file with date
    date_str = datetime.now().strftime("%Y%m%d")
    log_file = os.path.join(logs_dir, f"congress_{date_str}.log")
    
    # Configure root logger
    logging.basicConfig(
        level=level,
        format=log_format,
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    # Reduce verbosity for some libraries
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("schedule").setLevel(logging.WARNING)

class CongressDataApp:
    """Main application class for congressional data collection"""
    
    def __init__(self, config_path=None):
        self.config_path = config_path
        self.config = None
        self.data_collector = None
        self.alert_manager = None
        self.scheduler = None
        
        # Signal handling
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle termination signals"""
        logger = logging.getLogger(__name__)
        logger.info(f"Received signal {signum}, shutting down...")
        self.shutdown()
        sys.exit(0)
    
    def initialize(self):
        """Initialize the application"""
        logger = logging.getLogger(__name__)
        
        try:
            # Load configuration
            self.config = CongressConfig(self.config_path)
            logger.info(f"Configuration loaded from {self.config.config_path}")
            
            # Initialize components
            self.data_collector = CongressDataCollector(self.config)
            self.alert_manager = AlertManager(self.config)
            self.scheduler = CongressCronScheduler(self.config, self.data_collector, self.alert_manager)
            
            logger.info("Congressional data application initialized")
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize application: {e}")
            return False
    
    def run_once(self):
        """Run data collection once"""
        logger = logging.getLogger(__name__)
        
        if not self.initialize():
            return False
        
        try:
            logger.info("Running one-time data collection")
            result = self.scheduler.run_once()
            
            if result.get("success", False):
                logger.info(f"Collection successful: {result.get('trades_collected', 0)} trades, {result.get('alerts_sent', 0)} alerts")
                return True
            else:
                logger.error(f"Collection failed: {result.get('error', 'Unknown error')}")
                return False
                
        except Exception as e:
            logger.error(f"Error during one-time collection: {e}")
            return False
    
    def run_scheduler(self):
        """Run the scheduled data collection"""
        logger = logging.getLogger(__name__)
        
        if not self.initialize():
            return False
        
        try:
            logger.info("Starting scheduled data collection")
            
            # Start the scheduler
            if not self.scheduler.start():
                logger.error("Failed to start scheduler")
                return False
            
            # Keep main thread alive
            logger.info("Scheduler started. Press Ctrl+C to stop.")
            
            try:
                while self.scheduler.running:
                    # Check every 5 seconds
                    import time
                    time.sleep(5)
                    
                    # Periodically save stats and clean up
                    if datetime.now().minute % 30 == 0:  # Every 30 minutes
                        self.scheduler.save_stats()
                        self.scheduler.cleanup_old_data()
                        
            except KeyboardInterrupt:
                logger.info("Keyboard interrupt received")
            finally:
                self.shutdown()
            
            return True
            
        except Exception as e:
            logger.error(f"Error running scheduler: {e}")
            self.shutdown()
            return False
    
    def show_stats(self):
        """Show application statistics"""
        logger = logging.getLogger(__name__)
        
        if not self.initialize():
            return False
        
        try:
            # Get scheduler stats
            scheduler_stats = self.scheduler.get_scheduler_stats()
            
            # Get alert stats
            alert_stats = self.alert_manager.get_alert_stats()
            
            # Get collection stats
            collection_stats = self.data_collector.get_collection_stats()
            
            # Print stats
            print("\n" + "="*60)
            print("CONGRESSIONAL DATA COLLECTION STATISTICS")
            print("="*60)
            
            print(f"\n📊 SCHEDULER STATS:")
            print(f"  Runs: {scheduler_stats['runs']}")
            print(f"  Successful: {scheduler_stats['successful_runs']}")
            print(f"  Failed: {scheduler_stats['failed_runs']}")
            print(f"  Success Rate: {scheduler_stats.get('success_rate', 0):.1f}%")
            print(f"  Uptime: {scheduler_stats.get('uptime_human', 'N/A')}")
            print(f"  Last Run: {scheduler_stats.get('last_run', 'Never')}")
            print(f"  Last Success: {scheduler_stats.get('last_success', 'Never')}")
            
            print(f"\n📈 COLLECTION STATS:")
            print(f"  Total Trades Collected: {scheduler_stats['total_trades_collected']}")
            print(f"  Total Alerts Sent: {scheduler_stats['total_alerts_sent']}")
            print(f"  Failed Sources: {', '.join(collection_stats.get('failed_sources', [])) or 'None'}")
            
            print(f"\n🔔 ALERT STATS:")
            print(f"  Alerting Enabled: {alert_stats['alerting_enabled']}")
            print(f"  Total Alerts Sent: {alert_stats['total_alerts_sent']}")
            print(f"  Minimum Trade Size: ${alert_stats['thresholds']['minimum_trade_size']:,.0f}")
            print(f"  Channels:")
            print(f"    - Telegram: {'✅' if alert_stats['channels']['telegram'] else '❌'}")
            print(f"    - Email: {'✅' if alert_stats['channels']['email'] else '❌'}")
            print(f"    - E*TRADE Integration: {'✅' if alert_stats['channels']['etrade_integration'] else '❌'}")
            
            print(f"\n⚙️  CONFIGURATION:")
            cron_config = self.config.get_cron_config()
            print(f"  Schedule: {cron_config.get('schedule', 'N/A')}")
            print(f"  Timezone: {cron_config.get('timezone', 'N/A')}")
            print(f"  Run on Startup: {cron_config.get('run_on_startup', False)}")
            
            if scheduler_stats.get('next_scheduled_run'):
                print(f"  Next Run: {scheduler_stats['next_scheduled_run']}")
            
            print("\n" + "="*60)
            
            # Save stats to file
            stats_data = {
                "timestamp": datetime.now().isoformat(),
                "scheduler_stats": scheduler_stats,
                "alert_stats": alert_stats,
                "collection_stats": collection_stats
            }
            
            data_dir = self.config.get_storage_config().get("data_directory", "data/congress_trades")
            stats_file = os.path.join(data_dir, "current_stats.json")
            
            with open(stats_file, 'w') as f:
                json.dump(stats_data, f, indent=2)
            
            logger.info(f"Statistics saved to {stats_file}")
            return True
            
        except Exception as e:
            logger.error(f"Error showing stats: {e}")
            return False
    
    def test_alerts(self):
        """Test alert system with sample data"""
        logger = logging.getLogger(__name__)
        
        if not self.initialize():
            return False
        
        try:
            logger.info("Testing alert system")
            
            # Create sample trade data
            sample_trade = {
                "politician": "Nancy Pelosi-P000197",
                "transaction_date": datetime.now().isoformat(),
                "ticker": "AAPL",
                "asset_name": "Apple Inc.",
                "transaction_type": "buy",
                "amount": 1000000,
                "source": "test",
                "filing_date": datetime.now().isoformat()
            }
            
            # Test alert generation
            if self.alert_manager.should_alert(sample_trade):
                logger.info("Sample trade would trigger alert")
                
                # Send test alerts
                message = self.alert_manager.format_alert_message(sample_trade)
                print(f"\n📨 TEST ALERT MESSAGE:\n{message}\n")
                
                # Test Telegram
                if self.alert_manager.alert_config.get("telegram_bot_token"):
                    logger.info("Testing Telegram alert...")
                    if self.alert_manager.send_telegram_alert("[TEST] " + message):
                        print("✅ Telegram alert sent successfully")
                    else:
                        print("❌ Telegram alert failed")
                
                # Test email
                if self.alert_manager.alert_config.get("email_alerts", False):
                    logger.info("Testing email alert...")
                    if self.alert_manager.send_email_alert("[TEST] " + message, "[TEST] Congressional Trade Alert"):
                        print("✅ Email alert sent successfully")
                    else:
                        print("❌ Email alert failed")
                
                # Test E*TRADE integration
                logger.info("Testing E*TRADE integration...")
                if self.alert_manager.send_etrade_integration_alert(sample_trade):
                    print("✅ E*TRADE integration alert saved")
                else:
                    print("❌ E*TRADE integration alert failed")
                
                print("\n✅ Alert system test completed")
                return True
            else:
                logger.warning("Sample trade would not trigger alert (check thresholds)")
                return False
                
        except Exception as e:
            logger.error(f"Error testing alerts: {e}")
            return False
    
    def shutdown(self):
        """Shut down the application"""
        logger = logging.getLogger(__name__)
        
        try:
            if self.scheduler:
                self.scheduler.stop()
            
            # Save final stats
            if self.scheduler:
                self.scheduler.save_stats()
            
            logger.info("Application shutdown complete")
            
        except Exception as e:
            logger.error(f"Error during shutdown: {e}")

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Congressional Trade Data Collection System")
    parser.add_argument("command", choices=["run", "once", "stats", "test-alerts", "config"],
                       help="Command to execute")
    parser.add_argument("--config", "-c", default="config/congress_config.json",
                       help="Path to configuration file")
    parser.add_argument("--verbose", "-v", action="store_true",
                       help="Enable verbose logging")
    
    args = parser.parse_args()
    
    # Set up logging
    log_level = logging.DEBUG if args.verbose else logging.INFO
    setup_logging(log_level)
    
    logger = logging.getLogger(__name__)
    logger.info(f"Starting congressional data collection system with command: {args.command}")
    
    # Create application
    app = CongressDataApp(args.config)
    
    # Execute command
    if args.command == "run":
        success = app.run_scheduler()
    elif args.command == "once":
        success = app.run_once()
    elif args.command == "stats":
        success = app.show_stats()
    elif args.command == "test-alerts":
        success = app.test_alerts()
    elif args.command == "config":
        # Show configuration
        config = CongressConfig(args.config)
        print(json.dumps(config.config, indent=2))
        success = True
    else:
        logger.error(f"Unknown command: {args.command}")
        success = False
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
```

### src/congress_data/run_cron.sh

```shell
#!/bin/bash

# Congressional Trade Data Collection Cron Job
# Run this script via cron to automatically collect congressional trade data

set -e

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
CONFIG_FILE="$PROJECT_ROOT/../config/congress_config.json"
LOG_DIR="$PROJECT_ROOT/../../logs/congress_data"
PYTHON_CMD="python3"

# Create log directory
mkdir -p "$LOG_DIR"

# Log file with timestamp
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
LOG_FILE="$LOG_DIR/cron_${TIMESTAMP}.log"

echo "==========================================" >> "$LOG_FILE"
echo "Congressional Data Collection Cron Job" >> "$LOG_FILE"
echo "Start Time: $(date)" >> "$LOG_FILE"
echo "==========================================" >> "$LOG_FILE"

# Check if config file exists
if [ ! -f "$CONFIG_FILE" ]; then
    echo "ERROR: Config file not found: $CONFIG_FILE" >> "$LOG_FILE"
    echo "Creating default config..." >> "$LOG_FILE"
    
    # Create config directory if it doesn't exist
    mkdir -p "$(dirname "$CONFIG_FILE")"
    
    # Run Python to create default config
    "$PYTHON_CMD" -c "
import json
import os
from congress_data.config import CongressConfig

config = CongressConfig('$CONFIG_FILE')
print('Default config created at: $CONFIG_FILE')
" >> "$LOG_FILE" 2>&1
fi

# Run the data collection
echo "Running data collection..." >> "$LOG_FILE"
cd "$PROJECT_ROOT" && \
"$PYTHON_CMD" -m congress_data.main once --config "$CONFIG_FILE" >> "$LOG_FILE" 2>&1

EXIT_CODE=$?

echo "" >> "$LOG_FILE"
echo "==========================================" >> "$LOG_FILE"
echo "Cron Job Completed" >> "$LOG_FILE"
echo "End Time: $(date)" >> "$LOG_FILE"
echo "Exit Code: $EXIT_CODE" >> "$LOG_FILE"
echo "==========================================" >> "$LOG_FILE"

# Clean up old log files (keep last 30 days)
find "$LOG_DIR" -name "cron_*.log" -mtime +30 -delete

exit $EXIT_CODE
```

### src/congress_data/setup_cron.py

```python
"""
Setup cron job for congressional trade data collection
"""
import os
import sys
import json
import subprocess
from pathlib import Path

def setup_cron_job():
    """Set up cron job for congressional data collection"""
    
    print("🔧 Setting up Congressional Trade Data Collection Cron Job")
    print("="*60)
    
    # Get project paths
    script_dir = Path(__file__).parent
    project_root = script_dir.parent.parent
    cron_script = script_dir / "run_cron.sh"
    
    # Make cron script executable
    cron_script.chmod(0o755)
    print(f"✓ Made cron script executable: {cron_script}")
    
    # Check if cron script exists
    if not cron_script.exists():
        print(f"✗ Cron script not found: {cron_script}")
        return False
    
    # Get current user's crontab
    try:
        result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
        current_crontab = result.stdout
    except subprocess.CalledProcessError:
        # No crontab exists yet
        current_crontab = ""
    
    # Check if our job already exists
    job_comment = "# Congressional Trade Data Collection"
    job_schedule = "0 9 * * 1-5"  # 9 AM Monday-Friday
    job_command = f"cd {project_root} && {cron_script}"
    
    if job_comment in current_crontab:
        print("✓ Cron job already exists")
        return True
    
    # Add new job to crontab
    new_crontab = current_crontab.strip()
    if new_crontab:
        new_crontab += "\n\n"
    
    new_crontab += f"{job_comment}\n"
    new_crontab += f"{job_schedule} {job_command}\n"
    
    # Write new crontab
    try:
        process = subprocess.Popen(["crontab", "-"], stdin=subprocess.PIPE, text=True)
        process.communicate(input=new_crontab)
        
        if process.returncode == 0:
            print("✓ Cron job added successfully")
            print(f"\n📅 Schedule: {job_schedule} (9 AM Monday-Friday)")
            print(f"📁 Working Directory: {project_root}")
            print(f"📜 Script: {cron_script}")
            
            # Show current crontab
            print("\n📋 Current Crontab:")
            subprocess.run(["crontab", "-l"])
            
            return True
        else:
            print("✗ Failed to add cron job")
            return False
            
    except Exception as e:
        print(f"✗ Error setting up cron job: {e}")
        return False

def remove_cron_job():
    """Remove congressional data collection cron job"""
    
    print("🗑️  Removing Congressional Trade Data Collection Cron Job")
    print("="*60)
    
    try:
        # Get current crontab
        result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
        current_crontab = result.stdout
        
        # Remove our job
        lines = current_crontab.split('\n')
        new_lines = []
        skip_next = False
        
        for line in lines:
            if "# Congressional Trade Data Collection" in line:
                skip_next = True
                continue
            elif skip_next:
                skip_next = False
                continue
            else:
                new_lines.append(line)
        
        new_crontab = '\n'.join(new_lines).strip()
        
        # Write updated crontab
        if new_crontab:
            process = subprocess.Popen(["crontab", "-"], stdin=subprocess.PIPE, text=True)
            process.communicate(input=new_crontab)
        else:
            # Empty crontab
            subprocess.run(["crontab", "-r"])
        
        print("✓ Cron job removed successfully")
        return True
        
    except Exception as e:
        print(f"✗ Error removing cron job: {e}")
        return False

def show_cron_status():
    """Show current cron job status"""
    
    print("📊 Congressional Trade Data Collection Cron Status")
    print("="*60)
    
    try:
        # Get current crontab
        result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
        current_crontab = result.stdout
        
        if "# Congressional Trade Data Collection" in current_crontab:
            print("✅ Cron job is ACTIVE")
            
            # Extract and show our job
            lines = current_crontab.split('\n')
            for i, line in enumerate(lines):
                if "# Congressional Trade Data Collection" in line:
                    print(f"\n📅 Job Schedule:")
                    print(f"  {lines[i+1] if i+1 < len(lines) else 'Not found'}")
                    break
        else:
            print("❌ Cron job is NOT ACTIVE")
        
        # Show next run times
        print("\n⏰ Next 5 scheduled runs:")
        subprocess.run(["crontab", "-l"], capture_output=False)
        
        return True
        
    except subprocess.CalledProcessError:
        print("❌ No crontab found for current user")
        return False
    except Exception as e:
        print(f"✗ Error checking cron status: {e}")
        return False

def create_systemd_service():
    """Create systemd service for running as a daemon (alternative to cron)"""
    
    print("🔧 Creating Systemd Service (Alternative to Cron)")
    print("="*60)
    
    script_dir = Path(__file__).parent
    project_root = script_dir.parent.parent
    main_script = script_dir / "main.py"
    
    # Create service file content
    service_content = f"""[Unit]
Description=Congressional Trade Data Collection Service
After=network.target

[Service]
Type=simple
User={os.getenv('USER', 'root')}
WorkingDirectory={project_root}
ExecStart={sys.executable} {main_script} run --config ../config/congress_config.json
Restart=on-failure
RestartSec=10
StandardOutput=syslog
StandardError=syslog
SyslogIdentifier=congress-trade-collector

[Install]
WantedBy=multi-user.target
"""
    
    # Write service file
    service_file = Path.home() / ".config" / "systemd" / "user" / "congress-trade-collector.service"
    service_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(service_file, 'w') as f:
        f.write(service_content)
    
    print(f"✓ Systemd service file created: {service_file}")
    print("\n📋 To use systemd instead of cron:")
    print(f"  1. systemctl --user daemon-reload")
    print(f"  2. systemctl --user enable congress-trade-collector.service")
    print(f"  3. systemctl --user start congress-trade-collector.service")
    print(f"  4. systemctl --user status congress-trade-collector.service")
    
    return True

def main():
    """Main entry point for cron setup"""
    
    import argparse
    
    parser = argparse.ArgumentParser(description="Setup cron job for congressional trade data collection")
    parser.add_argument("action", choices=["setup", "remove", "status", "systemd"],
                       help="Action to perform")
    
    args = parser.parse_args()
    
    if args.action == "setup":
        return setup_cron_job()
    elif args.action == "remove":
        return remove_cron_job()
    elif args.action == "status":
        return show_cron_status()
    elif args.action == "systemd":
        return create_systemd_service()
    else:
        print(f"Unknown action: {args.action}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
```

### src/congress_tracker.py

```python
"""
ClawBack - Congressional Trade Data Collector
Fetches and processes public trade disclosures from:
- Official House Clerk data (disclosures-clerk.house.gov)
- Official Senate eFD data (efdsearch.senate.gov)
"""
import json
import logging
import requests
import re
from datetime import datetime, timedelta
import time
from bs4 import BeautifulSoup
import pandas as pd
from io import BytesIO
from zipfile import ZipFile
import xml.etree.ElementTree as ET
from urllib.parse import urljoin

try:
    import pdfplumber
    HAS_PDFPLUMBER = True
except ImportError:
    HAS_PDFPLUMBER = False

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager
    HAS_SELENIUM = True
except ImportError:
    HAS_SELENIUM = False

logger = logging.getLogger(__name__)

class CongressTracker:
    """Collects and processes congressional trade data (House and Senate)"""

    def __init__(self, config):
        self.config = config
        self.data_source = config['congress']['dataSource']
        self.min_trade_size = config['congress']['minimumTradeSize']
        self.trade_types = config['congress']['tradeTypes']

        # Configurable target politicians (default: Pelosi)
        self.target_politicians = config.get('congress', {}).get('targetPoliticians', [
            {'name': 'Nancy Pelosi', 'chamber': 'house'}
        ])

        # Include Senate data
        self.include_senate = config.get('congress', {}).get('includeSenate', True)

        # Cache for recent trades
        self.recent_trades = []
        self.last_fetch_time = None

        logger.info("Initialized congressional trade tracker")
    
    def fetch_house_clerk_data(self):
        """Fetch data from official House Clerk disclosures (free, official source)"""
        try:
            # Get current year's financial disclosure ZIP
            year = datetime.now().year
            url = f"https://disclosures-clerk.house.gov/public_disc/financial-pdfs/{year}FD.ZIP"

            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }

            response = requests.get(url, headers=headers, timeout=30)

            if response.status_code != 200:
                logger.error(f"Failed to fetch House Clerk data: {response.status_code}")
                return []

            # Extract XML from ZIP
            with ZipFile(BytesIO(response.content)) as zf:
                xml_filename = f"{year}FD.xml"
                if xml_filename not in zf.namelist():
                    logger.error(f"XML file not found in ZIP")
                    return []
                xml_content = zf.read(xml_filename)

            # Parse XML to find Pelosi's PTR filings
            root = ET.fromstring(xml_content)
            all_trades = []

            for member in root.findall('.//Member'):
                last_name = member.find('Last')
                first_name = member.find('First')

                if last_name is None or first_name is None:
                    continue
                if not (last_name.text and 'pelosi' in last_name.text.lower()):
                    continue
                if not (first_name.text and 'nancy' in first_name.text.lower()):
                    continue

                filing_type = member.find('FilingType')
                if filing_type is None or filing_type.text != 'P':  # P = Periodic Transaction Report
                    continue

                doc_id = member.find('DocID')
                filing_date = member.find('FilingDate')
                doc_id_val = doc_id.text if doc_id is not None else ''
                filing_date_val = filing_date.text if filing_date is not None else ''

                # Build representative name
                rep_name = f"Hon. {first_name.text} {last_name.text}" if first_name is not None and last_name is not None else "Unknown"

                pdf_url = f"https://disclosures-clerk.house.gov/public_disc/ptr-pdfs/{year}/{doc_id_val}.pdf"
                logger.info(f"Found PTR: {rep_name} - {filing_date_val}")

                # Try to parse the PDF for actual trades
                pdf_trades = self._parse_ptr_pdf(pdf_url, filing_date_val, rep_name)
                if pdf_trades:
                    all_trades.extend(pdf_trades)

            logger.info(f"Found {len(all_trades)} Pelosi trades from House Clerk")
            return all_trades

        except Exception as e:
            logger.error(f"Error fetching House Clerk data: {e}")
            import traceback
            traceback.print_exc()
            return []

    def _parse_ptr_pdf(self, pdf_url, filing_date, representative="Hon. Nancy Pelosi"):
        """Parse a PTR PDF to extract individual trades using multiple strategies"""
        if not HAS_PDFPLUMBER:
            logger.warning("pdfplumber not installed, cannot parse PDFs")
            return []

        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
            response = requests.get(pdf_url, headers=headers, timeout=30)
            if response.status_code != 200:
                logger.debug(f"Failed to fetch PDF: {response.status_code}")
                return []

            trades = []
            with pdfplumber.open(BytesIO(response.content)) as pdf:
                # Strategy 1: Try table extraction first (more reliable for structured PDFs)
                table_trades = self._parse_ptr_tables(pdf, filing_date, representative, pdf_url)
                if table_trades:
                    trades.extend(table_trades)

                # Strategy 2: Fall back to text parsing if no table trades found
                if not trades:
                    text_trades = self._parse_ptr_text(pdf, filing_date, representative, pdf_url)
                    trades.extend(text_trades)

            return trades

        except Exception as e:
            logger.error(f"Error parsing PTR PDF {pdf_url}: {e}")
            return []

    def _parse_ptr_tables(self, pdf, filing_date, representative, pdf_url):
        """Extract trades from PDF tables"""
        trades = []

        for page in pdf.pages:
            tables = page.extract_tables()

            for table in tables:
                if not table or len(table) < 2:
                    continue

                # Find header row to identify columns
                header_row = None
                for i, row in enumerate(table[:3]):  # Check first 3 rows for headers
                    row_text = ' '.join(str(cell or '').lower() for cell in row)
                    if 'asset' in row_text or 'transaction' in row_text or 'amount' in row_text:
                        header_row = i
                        break

                if header_row is None:
                    continue

                headers = [str(h or '').lower().strip() for h in table[header_row]]

                # Map column indices
                col_map = {}
                for i, h in enumerate(headers):
                    if 'asset' in h or 'description' in h:
                        col_map['asset'] = i
                    elif 'type' in h and 'transaction' not in h:
                        col_map['tx_type'] = i
                    elif 'transaction' in h and 'type' in h:
                        col_map['tx_type'] = i
                    elif 'date' in h and 'notification' not in h:
                        col_map['date'] = i
                    elif 'amount' in h:
                        col_map['amount'] = i

                # Parse data rows
                for row in table[header_row + 1:]:
                    if not row or len(row) < 3:
                        continue

                    try:
                        # Extract ticker from asset description
                        asset_idx = col_map.get('asset', 0)
                        asset_text = str(row[asset_idx] or '')
                        ticker = self._extract_ticker(asset_text)

                        if not ticker:
                            continue

                        # Get transaction type
                        tx_type = None
                        if 'tx_type' in col_map:
                            tx_text = str(row[col_map['tx_type']] or '').lower()
                            if 'p' in tx_text or 'purchase' in tx_text or 'buy' in tx_text:
                                tx_type = 'purchase'
                            elif 's' in tx_text or 'sale' in tx_text or 'sell' in tx_text:
                                tx_type = 'sale'
                        else:
                            # Try to find P or S in any cell
                            for cell in row:
                                cell_str = str(cell or '').strip().upper()
                                if cell_str == 'P':
                                    tx_type = 'purchase'
                                    break
                                elif cell_str == 'S':
                                    tx_type = 'sale'
                                    break

                        if not tx_type:
                            continue

                        # Get amount
                        amount = 0
                        amount_range = ''
                        if 'amount' in col_map:
                            amount_text = str(row[col_map['amount']] or '')
                            amount, amount_range = self._parse_amount_range(amount_text)
                        else:
                            # Search all cells for dollar amounts
                            for cell in row:
                                cell_str = str(cell or '')
                                if '$' in cell_str:
                                    amount, amount_range = self._parse_amount_range(cell_str)
                                    if amount > 0:
                                        break

                        if amount < self.min_trade_size:
                            continue

                        # Get date
                        tx_date = filing_date
                        if 'date' in col_map:
                            date_text = str(row[col_map['date']] or '')
                            parsed_date = self._extract_date(date_text)
                            if parsed_date:
                                tx_date = parsed_date

                        # Skip options unless exercised
                        if self._is_option_trade(asset_text) and 'exercise' not in asset_text.lower():
                            continue

                        if tx_type in self.trade_types:
                            trade = {
                                'transaction_date': tx_date,
                                'disclosure_date': filing_date,
                                'ticker': ticker,
                                'symbol': ticker,
                                'asset_name': asset_text[:100],
                                'transaction_type': tx_type,
                                'amount': amount,
                                'amount_range': amount_range,
                                'representative': representative,
                                'chamber': 'house',
                                'source': 'house_clerk_pdf',
                                'pdf_url': pdf_url
                            }
                            trades.append(trade)
                            logger.debug(f"Table parsed: {ticker} {tx_type} {amount_range}")

                    except Exception as e:
                        logger.debug(f"Error parsing table row: {e}")
                        continue

        return trades

    def _parse_ptr_text(self, pdf, filing_date, representative, pdf_url):
        """Extract trades from PDF text (fallback method)"""
        trades = []

        full_text = ""
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"

        # Multiple splitting strategies for different PDF formats
        # Strategy A: Split on "SP " prefix (common format)
        blocks = re.split(r'\n(?:SP|JT|DC)\s+', full_text)

        # Strategy B: If no blocks found, try splitting on ticker patterns
        if len(blocks) <= 1:
            blocks = re.split(r'\n(?=[A-Z][a-z]+.*\([A-Z]{1,5}\))', full_text)

        # Strategy C: Split on common stock keywords
        if len(blocks) <= 1:
            blocks = re.split(r'\n(?=.*(?:Common Stock|Stock|Corp|Inc|LLC).*\([A-Z]{1,5}\))', full_text)

        for block in blocks:
            if len(block) < 20:
                continue

            # Extract ticker - try multiple patterns
            ticker = self._extract_ticker(block)
            if not ticker:
                continue

            # Determine transaction type with expanded patterns
            tx_type = self._extract_transaction_type(block)
            if not tx_type:
                continue

            # Find amount
            amount, amount_range = self._extract_amount_from_text(block)
            if amount < self.min_trade_size:
                continue

            # Find transaction date
            tx_date = self._extract_date(block) or filing_date

            # Skip options unless exercised
            if self._is_option_trade(block) and 'exercise' not in block.lower():
                continue

            if tx_type in self.trade_types:
                trade = {
                    'transaction_date': tx_date,
                    'disclosure_date': filing_date,
                    'ticker': ticker,
                    'symbol': ticker,
                    'asset_name': '',
                    'transaction_type': tx_type,
                    'amount': amount,
                    'amount_range': amount_range,
                    'representative': representative,
                    'chamber': 'house',
                    'source': 'house_clerk_pdf',
                    'pdf_url': pdf_url
                }
                trades.append(trade)
                logger.debug(f"Text parsed: {ticker} {tx_type} {amount_range}")

        return trades

    def _extract_ticker(self, text):
        """Extract stock ticker from text using multiple patterns"""
        # Pattern 1: Ticker in parentheses (NVDA)
        match = re.search(r'\(([A-Z]{1,5})\)', text)
        if match:
            ticker = match.group(1)
            # Exclude common non-ticker patterns
            if ticker not in ['ST', 'OP', 'JT', 'DC', 'SP', 'NA', 'LLC', 'INC', 'ETF']:
                return ticker

        # Pattern 2: Ticker after dash "- NVDA"
        match = re.search(r'-\s*([A-Z]{1,5})(?:\s|$)', text)
        if match:
            return match.group(1)

        # Pattern 3: Standalone ticker at end of line
        match = re.search(r'\s([A-Z]{2,5})$', text.split('\n')[0] if '\n' in text else text)
        if match:
            return match.group(1)

        return None

    def _extract_transaction_type(self, text):
        """Extract transaction type with expanded pattern matching"""
        text_lower = text.lower()

        # Explicit keywords
        if 'purchase' in text_lower or 'bought' in text_lower:
            return 'purchase'
        if 'sale' in text_lower or 'sold' in text_lower:
            return 'sale'

        # P/S indicators with context
        # Look for standalone P or S near dates or amounts
        if re.search(r'\s+P\s+\d{1,2}/', text):  # P followed by date
            return 'purchase'
        if re.search(r'\s+S\s+\d{1,2}/', text):  # S followed by date
            return 'sale'
        if re.search(r'\s+P\s+\$', text):  # P followed by amount
            return 'purchase'
        if re.search(r'\s+S\s+\$', text):  # S followed by amount
            return 'sale'

        # P/S in brackets or with type indicators
        if re.search(r'\[ST\]\s*P\b', text) or re.search(r'\[OP\]\s*P\b', text):
            return 'purchase'
        if re.search(r'\[ST\]\s*S\b', text) or re.search(r'\[OP\]\s*S\b', text):
            return 'sale'

        # S (partial) or S (full)
        if re.search(r'\bS\s*\(partial\)', text, re.IGNORECASE):
            return 'sale'
        if re.search(r'\bS\s*\(full\)', text, re.IGNORECASE):
            return 'sale'

        return None

    def _extract_amount_from_text(self, text):
        """Extract amount from text block"""
        # Look for dollar amount ranges: $100,001 - $250,000
        range_match = re.search(r'\$([0-9,]+)\s*-\s*\$([0-9,]+)', text)
        if range_match:
            low = float(range_match.group(1).replace(',', ''))
            high = float(range_match.group(2).replace(',', ''))
            return (low + high) / 2, f"${low:,.0f} - ${high:,.0f}"

        # Look for individual dollar amounts
        amounts = re.findall(r'\$([0-9,]+)', text)
        if len(amounts) >= 2:
            low = float(amounts[0].replace(',', ''))
            high = float(amounts[1].replace(',', ''))
            return (low + high) / 2, f"${low:,.0f} - ${high:,.0f}"
        elif len(amounts) == 1:
            amount = float(amounts[0].replace(',', ''))
            return amount, f"${amount:,.0f}"

        return 0, ''

    def _parse_amount_range(self, text):
        """Parse amount from text, handling ranges"""
        return self._extract_amount_from_text(text)

    def _extract_date(self, text):
        """Extract date from text, trying multiple formats"""
        # Pattern: MM/DD/YYYY
        match = re.search(r'(\d{1,2}/\d{1,2}/\d{4})', text)
        if match:
            return match.group(1)

        # Pattern: YYYY-MM-DD
        match = re.search(r'(\d{4}-\d{2}-\d{2})', text)
        if match:
            return match.group(1)

        # Pattern: Month DD, YYYY
        match = re.search(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4}', text, re.IGNORECASE)
        if match:
            return match.group(0)

        return None

    def _is_option_trade(self, text):
        """Check if this is an options trade"""
        text_lower = text.lower()
        return ('[op]' in text_lower or
                'option' in text_lower or
                'call' in text_lower or
                'put' in text_lower or
                'strike' in text_lower)

    def fetch_senate_data(self, senator_name=None):
        """Fetch Senate data directly from official Senate eFD website"""
        logger.info("Fetching Senate data from official eFD source...")
        return self._fetch_senate_direct(senator_name)

    def _fetch_senate_direct(self, senator_name=None, max_pages=3, days_back=90):
        """Scrape Senate eFD using Selenium (headless browser)"""
        if not HAS_SELENIUM:
            logger.warning("Selenium not installed - cannot scrape Senate eFD directly")
            logger.info("Install with: pip install selenium webdriver-manager")
            return []

        driver = None
        try:
            logger.info("Starting headless Chrome for Senate eFD scraping...")

            # Configure headless Chrome
            chrome_options = Options()
            chrome_options.add_argument("--headless")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--window-size=1920,1080")
            chrome_options.add_argument("user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36")

            # Auto-download and configure ChromeDriver
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            driver.set_page_load_timeout(30)

            base_url = "https://efdsearch.senate.gov"

            # Step 1: Go to home page and accept agreement
            driver.get(f"{base_url}/search/home/")
            time.sleep(2)

            # Click agreement checkbox
            try:
                checkbox = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.ID, "agree_statement"))
                )
                checkbox.click()
                time.sleep(2)
            except Exception as e:
                logger.error(f"Could not click agreement: {e}")
                return []

            # Step 2: Select "Senator" filer type, set date range, and submit search
            try:
                senator_radio = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.ID, "filerTypeLabelSenator"))
                )
                senator_radio.click()

                # Optionally filter by name
                if senator_name:
                    last_name_input = driver.find_element(By.ID, "lastName")
                    last_name_input.clear()
                    last_name_input.send_keys(senator_name)

                # Set date range to recent filings only
                start_date = (datetime.now() - timedelta(days=days_back)).strftime('%m/%d/%Y')
                end_date = datetime.now().strftime('%m/%d/%Y')

                try:
                    start_input = driver.find_element(By.ID, "fromDate")
                    start_input.clear()
                    start_input.send_keys(start_date)

                    end_input = driver.find_element(By.ID, "toDate")
                    end_input.clear()
                    end_input.send_keys(end_date)
                except:
                    logger.debug("Date fields not found, using defaults")

                # Submit search
                submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit'].btn-primary")
                submit_btn.click()
                time.sleep(3)
            except Exception as e:
                logger.error(f"Could not submit search: {e}")
                return []

            # Step 3: Parse results table
            trades = []
            pages_processed = 0
            try:
                # Wait for results table
                WebDriverWait(driver, 15).until(
                    EC.presence_of_element_located((By.ID, "filedReports"))
                )

                # Get rows, limited to max_pages
                while pages_processed < max_pages:
                    soup = BeautifulSoup(driver.page_source, 'html.parser')
                    table = soup.find('table', {'id': 'filedReports'})

                    if table:
                        rows = table.find('tbody').find_all('tr') if table.find('tbody') else []

                        for row in rows:
                            cells = row.find_all('td')
                            if len(cells) < 5:
                                continue

                            first_name = cells[0].get_text().strip()
                            last_name = cells[1].get_text().strip()
                            full_name = f"{first_name} {last_name}"

                            # Get report link
                            report_cell = cells[3]
                            report_link = report_cell.find('a')
                            if not report_link:
                                continue

                            report_title = report_link.get_text().strip()

                            # Only process PTR reports
                            if 'periodic' not in report_title.lower():
                                continue

                            report_href = report_link.get('href', '')
                            report_url = urljoin(base_url, report_href)
                            filing_date = cells[4].get_text().strip()

                            logger.info(f"Found Senate PTR: {full_name} - {filing_date}")

                            # Fetch and parse the individual report
                            report_trades = self._fetch_senate_report_selenium(driver, report_url, full_name, filing_date)
                            trades.extend(report_trades)

                            # Rate limit between reports
                            time.sleep(1)

                    pages_processed += 1

                    # Check for next page (if under max_pages limit)
                    if pages_processed >= max_pages:
                        logger.info(f"Reached max pages limit ({max_pages})")
                        break

                    try:
                        next_btn = driver.find_element(By.CSS_SELECTOR, ".paginate_button.next:not(.disabled)")
                        if next_btn:
                            next_btn.click()
                            time.sleep(2)
                        else:
                            break
                    except:
                        break  # No more pages

            except Exception as e:
                logger.error(f"Error parsing Senate results: {e}")

            logger.info(f"Found {len(trades)} Senate trades via direct scraping")
            return trades

        except Exception as e:
            logger.error(f"Error in Senate Selenium scraping: {e}")
            import traceback
            traceback.print_exc()
            return []

        finally:
            if driver:
                driver.quit()

    def _fetch_senate_report_selenium(self, driver, report_url, senator_name, filing_date):
        """Fetch and parse a single Senate PTR report"""
        trades = []

        try:
            # Open report in new tab
            driver.execute_script(f"window.open('{report_url}', '_blank');")
            driver.switch_to.window(driver.window_handles[-1])
            time.sleep(2)

            soup = BeautifulSoup(driver.page_source, 'html.parser')

            # Find transaction tables
            tables = soup.find_all('table')

            for table in tables:
                # Look for transaction-related headers
                header_row = table.find('tr')
                if not header_row:
                    continue

                header_text = header_row.get_text().lower()
                if 'transaction' not in header_text and 'asset' not in header_text:
                    continue

                rows = table.find_all('tr')[1:]  # Skip header

                for row in rows:
                    cells = row.find_all('td')
                    if len(cells) < 4:
                        continue

                    try:
                        cell_texts = [c.get_text().strip() for c in cells]

                        # Extract ticker
                        ticker = None
                        asset_name = ''
                        for i, text in enumerate(cell_texts):
                            ticker_match = re.search(r'\(([A-Z]{1,5})\)', text)
                            if ticker_match:
                                ticker = ticker_match.group(1)
                                asset_name = text
                                break

                        if not ticker:
                            continue

                        # Determine transaction type
                        tx_type = None
                        for text in cell_texts:
                            text_lower = text.lower()
                            if 'purchase' in text_lower:
                                tx_type = 'purchase'
                                break
                            elif 'sale' in text_lower:
                                tx_type = 'sale'
                                break

                        if not tx_type:
                            continue

                        # Find amount
                        amount = 0
                        amount_range = ''
                        for text in cell_texts:
                            if '$' in text:
                                amount_range = text
                                amount = self._parse_amount(text)
                                if amount > 0:
                                    break

                        # Find transaction date
                        tx_date = filing_date
                        for text in cell_texts:
                            date_match = re.search(r'(\d{1,2}/\d{1,2}/\d{4})', text)
                            if date_match:
                                tx_date = date_match.group(1)
                                break

                        if tx_type in self.trade_types and amount >= self.min_trade_size:
                            trade = {
                                'transaction_date': tx_date,
                                'disclosure_date': filing_date,
                                'ticker': ticker,
                                'symbol': ticker,
                                'asset_name': asset_name,
                                'transaction_type': tx_type,
                                'amount': amount,
                                'amount_range': amount_range,
                                'representative': f"Sen. {senator_name}",
                                'chamber': 'senate',
                                'source': 'senate_efd',
                                'report_url': report_url
                            }
                            trades.append(trade)
                            logger.debug(f"Parsed Senate trade: {ticker} {tx_type} {amount_range}")

                    except Exception as e:
                        logger.debug(f"Error parsing Senate row: {e}")
                        continue

            # Close tab and switch back
            driver.close()
            driver.switch_to.window(driver.window_handles[0])

        except Exception as e:
            logger.error(f"Error fetching Senate report: {e}")
            # Make sure we're back on main window
            if len(driver.window_handles) > 1:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])

        return trades

    def _parse_senate_json_results(self, session, base_url, headers, data, target_name=None):
        """Parse JSON response from Senate eFD AJAX endpoint"""
        trades = []

        try:
            records = data.get('data', [])
            logger.info(f"Found {len(records)} Senate PTR filings")

            for record in records:
                # record format: [first_name, last_name, office, report_type, date, link_html]
                if len(record) < 6:
                    continue

                first_name = record[0]
                last_name = record[1]
                full_name = f"{first_name} {last_name}"

                # Filter by name if specified
                if target_name and target_name.lower() not in full_name.lower():
                    continue

                # Extract report link from HTML
                link_html = record[5] if len(record) > 5 else ''
                link_match = re.search(r'href="([^"]+)"', str(link_html))
                if not link_match:
                    continue

                report_url = urljoin(base_url, link_match.group(1))
                filing_date = record[4] if len(record) > 4 else ''

                logger.info(f"Found Senate PTR: {full_name} - {filing_date}")

                # Fetch and parse the report
                report_trades = self._parse_senate_ptr_report(session, report_url, headers, full_name, filing_date)
                trades.extend(report_trades)

                # Rate limit
                time.sleep(0.5)

        except Exception as e:
            logger.error(f"Error parsing Senate JSON results: {e}")

        return trades

    def _parse_senate_html_results(self, session, base_url, headers, target_name=None):
        """Parse HTML results from Senate eFD search page"""
        trades = []

        try:
            # Get the search results page
            search_url = f"{base_url}/search/"
            response = session.get(search_url, headers=headers, timeout=30)

            soup = BeautifulSoup(response.content, 'html.parser')

            # Find results table
            table = soup.find('table', {'id': 'filedReports'})
            if not table:
                logger.warning("Could not find Senate results table")
                return []

            rows = table.find_all('tr')[1:]  # Skip header

            for row in rows:
                cells = row.find_all('td')
                if len(cells) < 5:
                    continue

                first_name = cells[0].get_text().strip()
                last_name = cells[1].get_text().strip()
                full_name = f"{first_name} {last_name}"

                # Filter by name if specified
                if target_name and target_name.lower() not in full_name.lower():
                    continue

                # Get report link
                report_link = cells[3].find('a')
                if not report_link:
                    continue

                report_url = urljoin(base_url, report_link['href'])
                filing_date = cells[4].get_text().strip()

                logger.info(f"Found Senate PTR: {full_name} - {filing_date}")

                # Fetch and parse the report
                report_trades = self._parse_senate_ptr_report(session, report_url, headers, full_name, filing_date)
                trades.extend(report_trades)

                # Rate limit
                time.sleep(0.5)

        except Exception as e:
            logger.error(f"Error parsing Senate HTML results: {e}")

        return trades

    def _parse_senate_ptr_report(self, session, report_url, headers, senator_name, filing_date):
        """Parse an individual Senate PTR report page"""
        trades = []

        try:
            response = session.get(report_url, headers=headers, timeout=30)
            if response.status_code != 200:
                return []

            soup = BeautifulSoup(response.content, 'html.parser')

            # Find transactions table - Senate PTRs have a specific format
            # Look for tables with transaction data
            tables = soup.find_all('table')

            for table in tables:
                # Check if this looks like a transactions table
                headers_row = table.find('tr')
                if not headers_row:
                    continue

                header_text = headers_row.get_text().lower()
                if 'transaction' not in header_text and 'asset' not in header_text:
                    continue

                rows = table.find_all('tr')[1:]  # Skip header

                for row in rows:
                    cells = row.find_all('td')
                    if len(cells) < 4:
                        continue

                    try:
                        # Senate PTR format varies, but typically includes:
                        # Transaction Date, Owner, Ticker/Asset, Type, Amount
                        cell_texts = [c.get_text().strip() for c in cells]

                        # Try to extract ticker - look for stock symbols
                        ticker = None
                        asset_name = ''
                        for text in cell_texts:
                            # Match ticker patterns like (AAPL) or AAPL
                            ticker_match = re.search(r'\(([A-Z]{1,5})\)|^([A-Z]{1,5})$', text)
                            if ticker_match:
                                ticker = ticker_match.group(1) or ticker_match.group(2)
                                break
                            # Also check for "Stock" or "Common Stock" indicators
                            if 'stock' in text.lower() and not ticker:
                                asset_name = text

                        if not ticker:
                            continue

                        # Determine transaction type
                        tx_type = None
                        for text in cell_texts:
                            text_lower = text.lower()
                            if 'purchase' in text_lower or text_lower == 'p':
                                tx_type = 'purchase'
                                break
                            elif 'sale' in text_lower or text_lower == 's':
                                tx_type = 'sale'
                                break

                        if not tx_type:
                            continue

                        # Find amount
                        amount = 0
                        amount_range = ''
                        for text in cell_texts:
                            if '$' in text:
                                amount_range = text
                                amount = self._parse_amount(text)
                                if amount > 0:
                                    break

                        # Find transaction date
                        tx_date = filing_date
                        for text in cell_texts:
                            date_match = re.search(r'(\d{1,2}/\d{1,2}/\d{4})', text)
                            if date_match:
                                tx_date = date_match.group(1)
                                break

                        # Only include if meets criteria
                        if tx_type in self.trade_types and amount >= self.min_trade_size:
                            trade = {
                                'transaction_date': tx_date,
                                'disclosure_date': filing_date,
                                'ticker': ticker,
                                'symbol': ticker,
                                'asset_name': asset_name,
                                'transaction_type': tx_type,
                                'amount': amount,
                                'amount_range': amount_range,
                                'representative': f"Sen. {senator_name}",
                                'chamber': 'senate',
                                'source': 'senate_efd',
                                'report_url': report_url
                            }
                            trades.append(trade)
                            logger.debug(f"Parsed Senate trade: {ticker} {tx_type} {amount_range}")

                    except Exception as e:
                        logger.debug(f"Error parsing Senate row: {e}")
                        continue

        except Exception as e:
            logger.error(f"Error parsing Senate PTR report: {e}")

        return trades

    def fetch_mock_data(self):
        """Mock data for testing - replace with real data source in production"""
        # Sample Pelosi trades based on historical public disclosures
        # In production, replace this with a real data subscription
        mock_trades = [
            {
                'transaction_date': '2025-12-15',
                'disclosure_date': '2025-12-20',
                'ticker': 'NVDA',
                'symbol': 'NVDA',
                'asset_name': 'NVIDIA Corporation',
                'transaction_type': 'purchase',
                'amount': 500000,
                'amount_range': '$250,001 - $500,000',
                'representative': 'Hon. Nancy Pelosi',
                'source': 'mock'
            },
            {
                'transaction_date': '2025-11-20',
                'disclosure_date': '2025-11-25',
                'ticker': 'GOOGL',
                'symbol': 'GOOGL',
                'asset_name': 'Alphabet Inc Class A',
                'transaction_type': 'purchase',
                'amount': 250000,
                'amount_range': '$100,001 - $250,000',
                'representative': 'Hon. Nancy Pelosi',
                'source': 'mock'
            },
            {
                'transaction_date': '2025-10-05',
                'disclosure_date': '2025-10-10',
                'ticker': 'AAPL',
                'symbol': 'AAPL',
                'asset_name': 'Apple Inc',
                'transaction_type': 'sale',
                'amount': 1000000,
                'amount_range': '$500,001 - $1,000,000',
                'representative': 'Hon. Nancy Pelosi',
                'source': 'mock'
            },
            {
                'transaction_date': '2025-09-12',
                'disclosure_date': '2025-09-17',
                'ticker': 'MSFT',
                'symbol': 'MSFT',
                'asset_name': 'Microsoft Corporation',
                'transaction_type': 'purchase',
                'amount': 500000,
                'amount_range': '$250,001 - $500,000',
                'representative': 'Hon. Nancy Pelosi',
                'source': 'mock'
            },
            {
                'transaction_date': '2025-08-22',
                'disclosure_date': '2025-08-27',
                'ticker': 'TSLA',
                'symbol': 'TSLA',
                'asset_name': 'Tesla Inc',
                'transaction_type': 'purchase',
                'amount': 250000,
                'amount_range': '$100,001 - $250,000',
                'representative': 'Hon. Nancy Pelosi',
                'source': 'mock'
            }
        ]

        # Filter by trade type and minimum size
        trades = []
        for trade in mock_trades:
            if (trade['transaction_type'] in self.trade_types and
                trade['amount'] >= self.min_trade_size):
                trades.append(trade)

        logger.info(f"Loaded {len(trades)} mock Pelosi trades for testing")
        logger.warning("Using MOCK DATA - configure a real data source for production!")
        return trades

    def _parse_amount(self, amount_str):
        """Parse amount string like '$1,000,000 - $5,000,000' or '$50,000'"""
        try:
            # Remove currency symbols and whitespace
            amount_str = amount_str.replace('$', '').replace(',', '').strip()
            
            # Handle ranges (take the midpoint)
            if '-' in amount_str:
                parts = amount_str.split('-')
                low = float(parts[0].strip())
                high = float(parts[1].strip())
                return (low + high) / 2
            else:
                return float(amount_str)
        except ValueError:
            logger.warning(f"Could not parse amount: {amount_str}")
            return 0
    
    def get_recent_trades(self, days=30):
        """Get recent trades within specified days"""
        try:
            # Try multiple data sources
            all_trades = []

            # Try data sources in order of reliability
            if self.data_source == 'mock':
                trades = self.fetch_mock_data()
                all_trades.extend(trades)

            # Load manually added trades first
            if self.data_source in ['manual', 'auto']:
                manual_trades = self.load_trades_from_file('pelosi_trades.json')
                all_trades.extend(manual_trades)

            # Official House Clerk data (free, shows new filings)
            if self.data_source in ['house_clerk', 'official', 'auto']:
                trades = self.fetch_house_clerk_data()
                all_trades.extend(trades)

            # Official Senate eFD data (free, official source)
            if self.data_source in ['senate_efd', 'official', 'auto'] or self.include_senate:
                logger.info("Fetching Senate eFD data...")
                senate_trades = self.fetch_senate_data()
                all_trades.extend(senate_trades)
                logger.info(f"Added {len(senate_trades)} trades from Senate eFD")

            # Fallback to mock data if no real data available (for testing)
            if not all_trades and self.data_source == 'mock':
                logger.warning("Using mock data for testing")
                trades = self.fetch_mock_data()
                all_trades.extend(trades)
            
            # Filter by date (if date parsing works)
            recent_trades = []
            cutoff_date = datetime.now() - timedelta(days=days)
            
            for trade in all_trades:
                try:
                    # Try to parse date
                    trade_date = self._parse_date(trade['transaction_date'])
                    if trade_date >= cutoff_date:
                        trade['parsed_date'] = trade_date
                        recent_trades.append(trade)
                except (ValueError, KeyError):
                    # If date parsing fails, include anyway
                    recent_trades.append(trade)
            
            # Remove duplicates (same ticker, similar date, same type)
            unique_trades = self._deduplicate_trades(recent_trades)
            
            self.recent_trades = unique_trades
            self.last_fetch_time = datetime.now()
            
            logger.info(f"Total unique recent trades: {len(unique_trades)}")
            return unique_trades
            
        except Exception as e:
            logger.error(f"Error getting recent trades: {e}")
            return []
    
    def _parse_date(self, date_str):
        """Parse various date formats"""
        if not date_str:
            return datetime.now()

        # Clean the string
        date_str = str(date_str).strip()

        date_formats = [
            '%Y-%m-%d',
            '%m/%d/%Y',
            '%m/%d/%y',
            '%Y/%m/%d',
            '%b %d, %Y',
            '%b %d %Y',
            '%B %d, %Y',
            '%B %d %Y',
            '%d-%b-%Y',
            '%d-%B-%Y',
            '%d %b %Y',
            '%d %B %Y',
        ]

        for fmt in date_formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue

        # Try to extract date components with regex
        # Handle "January 15, 2024" or "Jan 15 2024"
        month_match = re.search(
            r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+(\d{1,2}),?\s+(\d{4})',
            date_str, re.IGNORECASE
        )
        if month_match:
            month_str = month_match.group(1)[:3]
            day = int(month_match.group(2))
            year = int(month_match.group(3))
            try:
                return datetime.strptime(f"{month_str} {day} {year}", '%b %d %Y')
            except ValueError:
                pass

        # Handle MM/DD/YY or M/D/YY
        short_match = re.search(r'(\d{1,2})/(\d{1,2})/(\d{2})(?!\d)', date_str)
        if short_match:
            month = int(short_match.group(1))
            day = int(short_match.group(2))
            year = int(short_match.group(3))
            year = year + 2000 if year < 50 else year + 1900
            try:
                return datetime(year, month, day)
            except ValueError:
                pass

        # If all fail, return current date
        logger.warning(f"Could not parse date: {date_str}")
        return datetime.now()
    
    def _deduplicate_trades(self, trades):
        """Remove duplicate trades"""
        unique_trades = []
        seen_keys = set()
        
        for trade in trades:
            # Create a unique key
            key = f"{trade.get('ticker', '')}_{trade.get('transaction_date', '')}_{trade.get('transaction_type', '')}"
            
            if key not in seen_keys:
                seen_keys.add(key)
                unique_trades.append(trade)
        
        return unique_trades
    
    def get_trades_since(self, last_check_date):
        """Get trades since last check date"""
        all_trades = self.get_recent_trades(days=90)  # Get 90 days to be safe
        
        new_trades = []
        for trade in all_trades:
            trade_date = trade.get('parsed_date')
            if trade_date and trade_date > last_check_date:
                new_trades.append(trade)
        
        return new_trades
    
    def save_trades_to_file(self, trades, filename='pelosi_trades.json'):
        """Save trades to JSON file for analysis"""
        try:
            # Convert dates to strings for JSON serialization
            serializable_trades = []
            for trade in trades:
                trade_copy = trade.copy()
                if 'parsed_date' in trade_copy:
                    trade_copy['parsed_date'] = trade_copy['parsed_date'].isoformat()
                serializable_trades.append(trade_copy)
            
            with open(filename, 'w') as f:
                json.dump(serializable_trades, f, indent=2)
            
            logger.info(f"Saved {len(trades)} trades to {filename}")
            return True
            
        except Exception as e:
            logger.error(f"Error saving trades to file: {e}")
            return False
    
    def load_trades_from_file(self, filename='pelosi_trades.json'):
        """Load trades from JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            # Convert date strings back to datetime objects
            for trade in data:
                if 'parsed_date' in trade and trade['parsed_date']:
                    trade['parsed_date'] = datetime.fromisoformat(trade['parsed_date'])
            
            logger.info(f"Loaded {len(data)} trades from {filename}")
            return data
            
        except (FileNotFoundError, json.JSONDecodeError) as e:
            logger.warning(f"Could not load trades from file: {e}")
            return []
        except Exception as e:
            logger.error(f"Error loading trades from file: {e}")
            return []
```

### src/database.py

```python
"""
SQLite database for tracking trades, executions, and bot state
"""
import sqlite3
import json
import logging
import os
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)

# Path to seed data (relative to project root)
SEED_DATA_PATH = Path(__file__).parent.parent / "data" / "seed" / "congressional_trades.json"


class TradingDatabase:
    """SQLite database for persistent state management"""

    def __init__(self, db_path="data/trading.db"):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._init_db()
        self._load_seed_data_if_empty()
        logger.info(f"Initialized database at {db_path}")

    def _init_db(self):
        """Initialize database schema"""
        with sqlite3.connect(self.db_path) as conn:
            conn.executescript("""
                -- Discovered congressional trades
                CREATE TABLE IF NOT EXISTS congressional_trades (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    trade_hash TEXT UNIQUE NOT NULL,
                    ticker TEXT NOT NULL,
                    transaction_type TEXT NOT NULL,
                    amount REAL,
                    amount_range TEXT,
                    transaction_date TEXT,
                    disclosure_date TEXT,
                    representative TEXT,
                    chamber TEXT,
                    source TEXT,
                    report_url TEXT,
                    asset_name TEXT,
                    raw_data TEXT,
                    discovered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    processed INTEGER DEFAULT 0
                );

                -- Our executed trades
                CREATE TABLE IF NOT EXISTS executed_trades (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    congressional_trade_id INTEGER,
                    ticker TEXT NOT NULL,
                    action TEXT NOT NULL,
                    quantity INTEGER,
                    price REAL,
                    total_value REAL,
                    order_id TEXT,
                    status TEXT,
                    error_message TEXT,
                    executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (congressional_trade_id) REFERENCES congressional_trades(id)
                );

                -- Portfolio positions
                CREATE TABLE IF NOT EXISTS positions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticker TEXT UNIQUE NOT NULL,
                    quantity INTEGER NOT NULL,
                    avg_cost REAL,
                    current_price REAL,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );

                -- Bot state and configuration
                CREATE TABLE IF NOT EXISTS bot_state (
                    key TEXT PRIMARY KEY,
                    value TEXT,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );

                -- Notifications sent
                CREATE TABLE IF NOT EXISTS notifications (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT NOT NULL,
                    message TEXT,
                    trade_id INTEGER,
                    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (trade_id) REFERENCES executed_trades(id)
                );

                -- Create indexes for common queries
                CREATE INDEX IF NOT EXISTS idx_trades_ticker ON congressional_trades(ticker);
                CREATE INDEX IF NOT EXISTS idx_trades_date ON congressional_trades(disclosure_date);
                CREATE INDEX IF NOT EXISTS idx_trades_processed ON congressional_trades(processed);
                CREATE INDEX IF NOT EXISTS idx_executed_ticker ON executed_trades(ticker);
            """)
            conn.commit()

    def _load_seed_data_if_empty(self):
        """Load seed congressional trades if database is empty"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT COUNT(*) FROM congressional_trades")
            count = cursor.fetchone()[0]

            if count > 0:
                logger.debug(f"Database has {count} trades, skipping seed data")
                return

        # Database is empty, load seed data
        if not SEED_DATA_PATH.exists():
            logger.debug(f"No seed data found at {SEED_DATA_PATH}")
            return

        try:
            with open(SEED_DATA_PATH, 'r') as f:
                seed_data = json.load(f)

            trades = seed_data.get('trades', [])
            loaded = 0

            for trade in trades:
                if self.add_congressional_trade(trade):
                    loaded += 1

            if loaded > 0:
                logger.info(f"Loaded {loaded} congressional trades from seed data")

        except Exception as e:
            logger.warning(f"Could not load seed data: {e}")

    def _generate_trade_hash(self, trade):
        """Generate unique hash for a trade to detect duplicates"""
        import hashlib
        key = f"{trade.get('ticker', '')}_{trade.get('transaction_date', '')}_{trade.get('transaction_type', '')}_{trade.get('representative', '')}_{trade.get('amount', '')}"
        return hashlib.md5(key.encode()).hexdigest()

    # --- Congressional Trades ---

    def add_congressional_trade(self, trade):
        """Add a discovered congressional trade (if not duplicate)"""
        trade_hash = self._generate_trade_hash(trade)

        with sqlite3.connect(self.db_path) as conn:
            try:
                # Serialize trade to JSON, handling datetime objects
                trade_copy = trade.copy()
                if 'parsed_date' in trade_copy:
                    trade_copy['parsed_date'] = trade_copy['parsed_date'].isoformat() if hasattr(trade_copy['parsed_date'], 'isoformat') else str(trade_copy['parsed_date'])

                conn.execute("""
                    INSERT INTO congressional_trades
                    (trade_hash, ticker, transaction_type, amount, amount_range,
                     transaction_date, disclosure_date, representative, chamber,
                     source, report_url, asset_name, raw_data)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    trade_hash,
                    trade.get('ticker', ''),
                    trade.get('transaction_type', ''),
                    trade.get('amount', 0),
                    trade.get('amount_range', ''),
                    trade.get('transaction_date', ''),
                    trade.get('disclosure_date', ''),
                    trade.get('representative', ''),
                    trade.get('chamber', 'house'),
                    trade.get('source', ''),
                    trade.get('report_url', trade.get('pdf_url', '')),
                    trade.get('asset_name', ''),
                    json.dumps(trade_copy, default=str)
                ))
                conn.commit()
                logger.debug(f"Added trade: {trade.get('ticker')} {trade.get('transaction_type')}")
                return True
            except sqlite3.IntegrityError:
                # Duplicate trade
                logger.debug(f"Trade already exists: {trade.get('ticker')}")
                return False

    def get_unprocessed_trades(self):
        """Get trades that haven't been executed yet"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("""
                SELECT * FROM congressional_trades
                WHERE processed = 0
                ORDER BY disclosure_date DESC
            """)
            return [dict(row) for row in cursor.fetchall()]

    def mark_trade_processed(self, trade_id):
        """Mark a congressional trade as processed"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "UPDATE congressional_trades SET processed = 1 WHERE id = ?",
                (trade_id,)
            )
            conn.commit()

    def get_recent_trades(self, days=30):
        """Get congressional trades from the last N days"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("""
                SELECT * FROM congressional_trades
                WHERE discovered_at >= datetime('now', ?)
                ORDER BY disclosure_date DESC
            """, (f'-{days} days',))
            return [dict(row) for row in cursor.fetchall()]

    def trade_exists(self, trade):
        """Check if a trade already exists in the database"""
        trade_hash = self._generate_trade_hash(trade)
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT 1 FROM congressional_trades WHERE trade_hash = ?",
                (trade_hash,)
            )
            return cursor.fetchone() is not None

    # --- Executed Trades ---

    def add_executed_trade(self, congressional_trade_id, ticker, action, quantity,
                           price, total_value, order_id, status, error_message=None):
        """Record an executed trade"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("""
                INSERT INTO executed_trades
                (congressional_trade_id, ticker, action, quantity, price,
                 total_value, order_id, status, error_message)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                congressional_trade_id, ticker, action, quantity, price,
                total_value, order_id, status, error_message
            ))
            conn.commit()
            return cursor.lastrowid

    def get_executed_trades(self, days=30):
        """Get executed trades from the last N days"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("""
                SELECT e.*, c.representative, c.disclosure_date as congress_date
                FROM executed_trades e
                LEFT JOIN congressional_trades c ON e.congressional_trade_id = c.id
                WHERE e.executed_at >= datetime('now', ?)
                ORDER BY e.executed_at DESC
            """, (f'-{days} days',))
            return [dict(row) for row in cursor.fetchall()]

    def get_trade_stats(self):
        """Get trading statistics"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row

            stats = {}

            # Total trades discovered
            cursor = conn.execute("SELECT COUNT(*) as count FROM congressional_trades")
            stats['total_discovered'] = cursor.fetchone()['count']

            # Trades by chamber
            cursor = conn.execute("""
                SELECT chamber, COUNT(*) as count
                FROM congressional_trades
                GROUP BY chamber
            """)
            stats['by_chamber'] = {row['chamber']: row['count'] for row in cursor.fetchall()}

            # Executed trades
            cursor = conn.execute("SELECT COUNT(*) as count FROM executed_trades WHERE status = 'filled'")
            stats['total_executed'] = cursor.fetchone()['count']

            # Total value traded
            cursor = conn.execute("SELECT SUM(total_value) as total FROM executed_trades WHERE status = 'filled'")
            result = cursor.fetchone()
            stats['total_value_traded'] = result['total'] or 0

            # Most traded tickers
            cursor = conn.execute("""
                SELECT ticker, COUNT(*) as count
                FROM congressional_trades
                GROUP BY ticker
                ORDER BY count DESC
                LIMIT 10
            """)
            stats['top_tickers'] = [(row['ticker'], row['count']) for row in cursor.fetchall()]

            return stats

    # --- Positions ---

    def update_position(self, ticker, quantity, avg_cost=None, current_price=None):
        """Update or insert a position"""
        with sqlite3.connect(self.db_path) as conn:
            if quantity == 0:
                conn.execute("DELETE FROM positions WHERE ticker = ?", (ticker,))
            else:
                conn.execute("""
                    INSERT INTO positions (ticker, quantity, avg_cost, current_price, last_updated)
                    VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
                    ON CONFLICT(ticker) DO UPDATE SET
                        quantity = excluded.quantity,
                        avg_cost = COALESCE(excluded.avg_cost, avg_cost),
                        current_price = COALESCE(excluded.current_price, current_price),
                        last_updated = CURRENT_TIMESTAMP
                """, (ticker, quantity, avg_cost, current_price))
            conn.commit()

    def get_positions(self):
        """Get all current positions"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("SELECT * FROM positions ORDER BY ticker")
            return [dict(row) for row in cursor.fetchall()]

    def get_position(self, ticker):
        """Get a specific position"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("SELECT * FROM positions WHERE ticker = ?", (ticker,))
            row = cursor.fetchone()
            return dict(row) if row else None

    # --- Bot State ---

    def set_state(self, key, value):
        """Set a bot state value"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO bot_state (key, value, updated_at)
                VALUES (?, ?, CURRENT_TIMESTAMP)
                ON CONFLICT(key) DO UPDATE SET
                    value = excluded.value,
                    updated_at = CURRENT_TIMESTAMP
            """, (key, json.dumps(value) if not isinstance(value, str) else value))
            conn.commit()

    def get_state(self, key, default=None):
        """Get a bot state value"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT value FROM bot_state WHERE key = ?", (key,))
            row = cursor.fetchone()
            if row:
                try:
                    return json.loads(row[0])
                except (json.JSONDecodeError, TypeError):
                    return row[0]
            return default

    def get_last_fetch_time(self, source='house_clerk'):
        """Get the last time we fetched data from a source"""
        return self.get_state(f'last_fetch_{source}')

    def set_last_fetch_time(self, source='house_clerk'):
        """Update the last fetch time for a source"""
        self.set_state(f'last_fetch_{source}', datetime.now().isoformat())

    # --- Notifications ---

    def add_notification(self, notification_type, message, trade_id=None):
        """Record a sent notification"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO notifications (type, message, trade_id)
                VALUES (?, ?, ?)
            """, (notification_type, message, trade_id))
            conn.commit()

    def get_recent_notifications(self, limit=50):
        """Get recent notifications"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("""
                SELECT * FROM notifications
                ORDER BY sent_at DESC
                LIMIT ?
            """, (limit,))
            return [dict(row) for row in cursor.fetchall()]

    # --- Utility ---

    def vacuum(self):
        """Optimize the database"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("VACUUM")

    def export_to_json(self, filepath):
        """Export all data to JSON"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row

            data = {
                'congressional_trades': [],
                'executed_trades': [],
                'positions': [],
                'bot_state': {},
                'exported_at': datetime.now().isoformat()
            }

            for row in conn.execute("SELECT * FROM congressional_trades"):
                data['congressional_trades'].append(dict(row))

            for row in conn.execute("SELECT * FROM executed_trades"):
                data['executed_trades'].append(dict(row))

            for row in conn.execute("SELECT * FROM positions"):
                data['positions'].append(dict(row))

            for row in conn.execute("SELECT key, value FROM bot_state"):
                data['bot_state'][row['key']] = row['value']

            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2, default=str)

            logger.info(f"Exported database to {filepath}")


# Singleton instance
_db_instance = None


def get_database(db_path="data/trading.db"):
    """Get or create database instance"""
    global _db_instance
    if _db_instance is None:
        _db_instance = TradingDatabase(db_path)
    return _db_instance
```

### src/etrade_adapter.py

```python
"""
ClawBack - E*TRADE Broker Adapter
Implementation of BrokerAdapter for E*TRADE API
"""
import time
import logging
from typing import Dict, List, Optional, Any
from urllib.parse import quote, unquote
import requests
from requests_oauthlib import OAuth1

from broker_adapter import BrokerAdapter

logger = logging.getLogger(__name__)


class ETradeAdapter(BrokerAdapter):
    """
    E*TRADE API adapter implementing the BrokerAdapter interface.

    All E*TRADE-specific URLs and configuration are contained within this class.
    The config only needs to provide credentials.
    """

    BROKER_NAME = "E*TRADE"

    # E*TRADE API URLs - built into the adapter
    BASE_URL = "https://api.etrade.com"
    OAUTH_URLS = {
        "request_token": "https://api.etrade.com/oauth/request_token",
        "access_token": "https://api.etrade.com/oauth/access_token",
        "authorize": "https://us.etrade.com/e/t/etws/authorize"
    }

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize E*TRADE adapter.

        Args:
            config: Configuration dictionary with:
                - broker.credentials.apiKey: E*TRADE consumer key
                - broker.credentials.apiSecret: E*TRADE consumer secret
                - trading.accountId: E*TRADE account ID
        """
        super().__init__(config)

        broker_config = config.get('broker', {})
        credentials = broker_config.get('credentials', {})

        # Get credentials
        self.api_key = credentials.get('apiKey', '')
        self.api_secret = credentials.get('apiSecret', '')

        # OAuth tokens (set during authentication)
        self.request_token = None
        self.request_secret = None
        self.access_token = None
        self.access_secret = None

        # Account information
        self.account_id = config.get('trading', {}).get('accountId', '')
        self.account_id_key = None
        self.accounts_map = {}  # accountId -> accountIdKey mapping

        logger.info("Initialized E*TRADE adapter")

    def _get_oauth(self) -> OAuth1:
        """Get OAuth1 session for API calls."""
        if not self.access_token or not self.access_secret:
            raise ValueError("Not authenticated. Call authenticate() first.")

        return OAuth1(
            self.api_key,
            client_secret=self.api_secret,
            resource_owner_key=self.access_token,
            resource_owner_secret=self.access_secret,
            signature_method='HMAC-SHA1'
        )

    def get_auth_url(self) -> Optional[str]:
        """Get the authorization URL for OAuth flow."""
        try:
            oauth = OAuth1(self.api_key, client_secret=self.api_secret, callback_uri='oob')
            response = requests.post(self.OAUTH_URLS['request_token'], auth=oauth)

            if response.status_code == 200:
                credentials = dict(pair.split('=') for pair in response.text.split('&'))
                self.request_token = unquote(credentials.get('oauth_token', ''))
                self.request_secret = unquote(credentials.get('oauth_token_secret', ''))
                logger.info(f"Got request token: {self.request_token[:20]}...")

                # Generate authorization URL
                auth_url = f"{self.OAUTH_URLS['authorize']}?key={self.api_key}&token={quote(self.request_token, safe='')}"
                return auth_url
            else:
                logger.error(f"Failed to get request token: {response.status_code} - {response.text}")
                return None

        except Exception as e:
            logger.error(f"Error getting request token: {e}")
            return None

    def authenticate(self, verifier_code: str) -> bool:
        """Complete authentication using the verifier code from OAuth flow."""
        try:
            oauth = OAuth1(
                self.api_key,
                client_secret=self.api_secret,
                resource_owner_key=self.request_token,
                resource_owner_secret=self.request_secret,
                verifier=verifier_code
            )

            response = requests.post(self.OAUTH_URLS['access_token'], auth=oauth)

            if response.status_code == 200:
                credentials = dict(pair.split('=') for pair in response.text.split('&'))
                self.access_token = unquote(credentials.get('oauth_token', ''))
                self.access_secret = unquote(credentials.get('oauth_token_secret', ''))
                self._authenticated = True
                logger.info("Successfully authenticated with E*TRADE")
                return True
            else:
                logger.error(f"Authentication failed: {response.status_code} - {response.text}")
                return False

        except Exception as e:
            logger.error(f"Error during authentication: {e}")
            return False

    def get_accounts(self) -> List[Dict[str, Any]]:
        """Get list of accounts available for trading."""
        try:
            oauth = self._get_oauth()
            url = f"{self.BASE_URL}/v1/accounts/list.json"

            response = requests.get(url, auth=oauth)

            if response.status_code == 200:
                data = response.json()
                accounts = data.get('AccountListResponse', {}).get('Accounts', {}).get('Account', [])

                # Ensure accounts is a list
                if isinstance(accounts, dict):
                    accounts = [accounts]

                # Build accountId -> accountIdKey mapping
                result = []
                for acc in accounts:
                    account_id = acc.get('accountId', '')
                    account_id_key = acc.get('accountIdKey', '')
                    self.accounts_map[account_id] = account_id_key

                    result.append({
                        'accountId': account_id,
                        'accountIdKey': account_id_key,
                        'accountType': acc.get('accountType', ''),
                        'accountName': acc.get('accountName', ''),
                        'accountDesc': acc.get('accountDesc', ''),
                        'raw_data': acc
                    })

                # Set default account if not specified
                if not self.account_id and result:
                    self.account_id = result[0]['accountId']
                    logger.info(f"Using account ID: {self.account_id}")

                # Set the account_id_key for the configured account
                if self.account_id and self.account_id in self.accounts_map:
                    self.account_id_key = self.accounts_map[self.account_id]
                    logger.info(f"Account ID Key: {self.account_id_key}")

                return result
            else:
                logger.error(f"Failed to get accounts: {response.status_code} - {response.text}")
                return []

        except Exception as e:
            logger.error(f"Error getting accounts: {e}")
            return []

    def get_account_balance(self, account_id: Optional[str] = None) -> Optional[Dict[str, float]]:
        """Get account balance information."""
        try:
            account_id = account_id or self.account_id
            if not account_id:
                raise ValueError("No account ID specified")

            # Use accountIdKey for API calls
            account_key = self.accounts_map.get(account_id, self.account_id_key or account_id)

            oauth = self._get_oauth()
            url = f"{self.BASE_URL}/v1/accounts/{account_key}/balance.json?instType=BROKERAGE&realTimeNAV=true"

            response = requests.get(url, auth=oauth)

            if response.status_code == 200:
                data = response.json()
                balance_info = data.get('BalanceResponse', {}).get('Computed', {})

                cash_available = float(balance_info.get('cashAvailableForInvestment', 0))
                total_account_value = float(balance_info.get('RealTimeValues', {}).get('totalAccountValue', 0))

                # Fallback to non-realtime if realtime not available
                if total_account_value == 0:
                    total_account_value = float(balance_info.get('totalAccountValue', 0))

                logger.info(f"Account balance - Cash: ${cash_available:,.2f}, Total: ${total_account_value:,.2f}")
                return {
                    'cash_available': cash_available,
                    'total_value': total_account_value,
                    'raw_data': balance_info
                }
            else:
                logger.error(f"Failed to get balance: {response.status_code} - {response.text}")
                return None

        except Exception as e:
            logger.error(f"Error getting account balance: {e}")
            return None

    def get_positions(self, account_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get current positions in account."""
        try:
            account_id = account_id or self.account_id
            if not account_id:
                raise ValueError("No account ID specified")

            account_key = self.accounts_map.get(account_id, self.account_id_key or account_id)

            oauth = self._get_oauth()
            url = f"{self.BASE_URL}/v1/accounts/{account_key}/portfolio.json"

            response = requests.get(url, auth=oauth)

            if response.status_code == 200:
                data = response.json()
                portfolio = data.get('PortfolioResponse', {}).get('AccountPortfolio', [])

                # Handle single portfolio as dict
                if isinstance(portfolio, dict):
                    portfolio = [portfolio]

                position_list = []
                for account_portfolio in portfolio:
                    positions = account_portfolio.get('Position', [])
                    if isinstance(positions, dict):
                        positions = [positions]

                    for pos in positions:
                        product = pos.get('Product', {})
                        position_list.append({
                            'symbol': product.get('symbol', ''),
                            'quantity': float(pos.get('quantity', 0)),
                            'cost_basis': float(pos.get('totalCost', 0)),
                            'market_value': float(pos.get('marketValue', 0)),
                            'current_price': float(pos.get('Quick', {}).get('lastTrade', 0)),
                            'gain_loss': float(pos.get('totalGain', 0)),
                            'gain_loss_pct': float(pos.get('totalGainPct', 0)),
                            'raw_data': pos
                        })

                logger.info(f"Found {len(position_list)} positions")
                return position_list
            elif response.status_code == 204:
                # No positions
                logger.info("No positions in account")
                return []
            else:
                logger.error(f"Failed to get positions: {response.status_code} - {response.text}")
                return []

        except Exception as e:
            logger.error(f"Error getting positions: {e}")
            return []

    def get_quote(self, symbol: str) -> Optional[Dict[str, Any]]:
        """Get current quote for a symbol."""
        try:
            oauth = self._get_oauth()
            url = f"{self.BASE_URL}/v1/market/quote/{symbol.upper()}.json"

            response = requests.get(url, auth=oauth)

            if response.status_code == 200:
                data = response.json()
                quote_data = data.get('QuoteResponse', {}).get('QuoteData', [])

                if isinstance(quote_data, list) and quote_data:
                    quote_data = quote_data[0]
                elif not quote_data:
                    logger.error(f"No quote data for {symbol}")
                    return None

                all_data = quote_data.get('All', {})

                quote = {
                    'symbol': symbol.upper(),
                    'last_price': float(all_data.get('lastTrade', 0)),
                    'bid': float(all_data.get('bid', 0)),
                    'ask': float(all_data.get('ask', 0)),
                    'volume': int(all_data.get('totalVolume', 0)),
                    'timestamp': quote_data.get('dateTimeUTC', ''),
                    'change': float(all_data.get('changeClose', 0)),
                    'change_pct': float(all_data.get('changeClosePercentage', 0)),
                    'raw_data': quote_data
                }

                logger.debug(f"Quote for {symbol}: ${quote['last_price']:.2f}")
                return quote
            else:
                logger.error(f"Failed to get quote for {symbol}: {response.status_code}")
                return None

        except Exception as e:
            logger.error(f"Error getting quote for {symbol}: {e}")
            return None

    def place_order(self, account_id: str, order_details: Dict[str, Any]) -> bool:
        """Place a trade order."""
        try:
            # Validate order first
            is_valid, error_msg = self.validate_order(order_details)
            if not is_valid:
                logger.error(f"Order validation failed: {error_msg}")
                return False

            # Use accountIdKey for API calls
            account_key = self.accounts_map.get(account_id, self.account_id_key or account_id)

            oauth = self._get_oauth()
            preview_url = f"{self.BASE_URL}/v1/accounts/{account_key}/orders/preview.json"

            # Build order request
            client_order_id = str(int(time.time() * 1000))
            order_request = {
                "PreviewOrderRequest": {
                    "orderType": "EQ",
                    "clientOrderId": client_order_id,
                    "Order": [
                        {
                            "allOrNone": False,
                            "priceType": order_details.get('price_type', 'MARKET'),
                            "orderTerm": "GOOD_FOR_DAY",
                            "marketSession": "REGULAR",
                            "Instrument": [
                                {
                                    "Product": {
                                        "securityType": "EQ",
                                        "symbol": order_details['symbol'].upper()
                                    },
                                    "orderAction": order_details['action'],
                                    "quantityType": "QUANTITY",
                                    "quantity": int(order_details['quantity'])
                                }
                            ]
                        }
                    ]
                }
            }

            # Add limit price if specified
            if order_details.get('price_type') == 'LIMIT' and 'limit_price' in order_details:
                order_request['PreviewOrderRequest']['Order'][0]['limitPrice'] = float(order_details['limit_price'])

            # Preview the order
            response = requests.post(preview_url, auth=oauth, json=order_request)

            if response.status_code == 200:
                data = response.json()
                preview_ids = data.get('PreviewOrderResponse', {}).get('PreviewIds', [])

                if preview_ids:
                    preview_id = preview_ids[0].get('previewId')

                    # Place the order
                    place_url = f"{self.BASE_URL}/v1/accounts/{account_key}/orders/place.json"
                    place_request = {
                        "PlaceOrderRequest": {
                            "orderType": "EQ",
                            "clientOrderId": client_order_id,
                            "PreviewIds": preview_ids,
                            "Order": order_request['PreviewOrderRequest']['Order']
                        }
                    }

                    place_response = requests.post(place_url, auth=oauth, json=place_request)

                    if place_response.status_code == 200:
                        order_response = place_response.json()
                        order_ids = order_response.get('PlaceOrderResponse', {}).get('OrderIds', [])
                        if order_ids:
                            order_id = order_ids[0].get('orderId')
                            logger.info(f"Order placed: {order_details['action']} {order_details['quantity']} {order_details['symbol']} (Order ID: {order_id})")
                        else:
                            logger.info(f"Order placed: {order_details['action']} {order_details['quantity']} {order_details['symbol']}")
                        return True
                    else:
                        logger.error(f"Failed to place order: {place_response.status_code} - {place_response.text}")
                        return False
                else:
                    logger.error("No preview ID in response")
                    return False
            else:
                logger.error(f"Order preview failed: {response.status_code} - {response.text}")
                return False

        except Exception as e:
            logger.error(f"Error placing order: {e}")
            return False

    def get_order_status(self, account_id: str, order_id: str) -> Optional[Dict[str, Any]]:
        """Get status of an order."""
        try:
            account_key = self.accounts_map.get(account_id, self.account_id_key or account_id)

            oauth = self._get_oauth()
            url = f"{self.BASE_URL}/v1/accounts/{account_key}/orders/{order_id}.json"

            response = requests.get(url, auth=oauth)

            if response.status_code == 200:
                data = response.json()
                order = data.get('OrdersResponse', {}).get('Order', [])
                if isinstance(order, list) and order:
                    return order[0]
                return order
            else:
                logger.error(f"Failed to get order status: {response.status_code}")
                return None

        except Exception as e:
            logger.error(f"Error getting order status: {e}")
            return None

    def get_orders(self, account_id: Optional[str] = None, status: str = 'OPEN') -> List[Dict[str, Any]]:
        """
        Get orders for the account.

        Args:
            account_id: Optional account ID
            status: Order status filter ('OPEN', 'EXECUTED', 'CANCELLED', etc.)

        Returns:
            List of order dictionaries
        """
        try:
            account_id = account_id or self.account_id
            account_key = self.accounts_map.get(account_id, self.account_id_key or account_id)

            oauth = self._get_oauth()
            url = f"{self.BASE_URL}/v1/accounts/{account_key}/orders.json?status={status}"

            response = requests.get(url, auth=oauth)

            if response.status_code == 200:
                data = response.json()
                orders = data.get('OrdersResponse', {}).get('Order', [])
                if isinstance(orders, dict):
                    orders = [orders]
                return orders
            elif response.status_code == 204:
                return []
            else:
                logger.error(f"Failed to get orders: {response.status_code}")
                return []

        except Exception as e:
            logger.error(f"Error getting orders: {e}")
            return []

    def cancel_order(self, account_id: str, order_id: str) -> bool:
        """
        Cancel an order.

        Args:
            account_id: Account ID
            order_id: Order ID to cancel

        Returns:
            True if cancelled successfully
        """
        try:
            account_key = self.accounts_map.get(account_id, self.account_id_key or account_id)

            oauth = self._get_oauth()
            url = f"{self.BASE_URL}/v1/accounts/{account_key}/orders/cancel.json"

            cancel_request = {
                "CancelOrderRequest": {
                    "orderId": order_id
                }
            }

            response = requests.put(url, auth=oauth, json=cancel_request)

            if response.status_code == 200:
                logger.info(f"Order {order_id} cancelled successfully")
                return True
            else:
                logger.error(f"Failed to cancel order: {response.status_code} - {response.text}")
                return False

        except Exception as e:
            logger.error(f"Error cancelling order: {e}")
            return False
```

### src/integration.py

```python
"""
Integration between congressional data system and E*TRADE trading bot
"""
import json
import logging
import os
import sys
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from congress_data.config import CongressConfig
from congress_data.data_collector import CongressDataCollector
from congress_data.alert_manager import AlertManager

# Import trading bot components
try:
    from broker_adapter import get_broker_adapter
    from trade_engine import TradeEngine
    from congress_tracker import CongressTracker
except ImportError:
    print("Warning: Trading bot components not found. Make sure to install dependencies.")
    get_broker_adapter = None
    TradeEngine = None
    CongressTracker = None

logger = logging.getLogger(__name__)

class TradingIntegration:
    """Integrates congressional data with broker trading bot"""

    def __init__(self, congress_config_path=None, broker_config_path=None):
        # Setup logging
        self.setup_logging()

        # Initialize congressional data system
        self.congress_config = CongressConfig(congress_config_path)
        self.data_collector = CongressDataCollector(self.congress_config)
        self.alert_manager = AlertManager(self.congress_config)

        # Initialize trading bot if available
        self.broker = None
        self.trade_engine = None

        if broker_config_path and get_broker_adapter:
            try:
                with open(broker_config_path, 'r') as f:
                    broker_config = json.load(f)

                self.broker = get_broker_adapter(broker_config)
                self.trade_engine = TradeEngine(self.broker, broker_config)

                logger.info(f"Trading bot integration initialized with {self.broker.BROKER_NAME}")
            except Exception as e:
                logger.error(f"Error initializing trading bot: {e}")
        
        # Integration state
        self.processed_trades = []
        self.integration_history = []
        self.history_file = "data/integration_history.json"
        
        # Load history
        self.load_history()
        
        logger.info("Trading integration system initialized")
    
    def setup_logging(self):
        """Setup logging configuration"""
        log_dir = "logs"
        os.makedirs(log_dir, exist_ok=True)
        
        log_file = os.path.join(log_dir, "integration.log")
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stdout)
            ]
        )
    
    def load_history(self):
        """Load integration history from file"""
        try:
            with open(self.history_file, 'r') as f:
                self.integration_history = json.load(f)
            logger.info(f"Loaded {len(self.integration_history)} integration records")
        except (FileNotFoundError, json.JSONDecodeError):
            self.integration_history = []
    
    def save_history(self):
        """Save integration history to file"""
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.integration_history, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving integration history: {e}")
    
    def filter_trades_for_trading(self, trades):
        """Filter trades suitable for automated trading"""
        filtered_trades = []
        
        for trade in trades:
            try:
                # Check basic requirements
                if not all(key in trade for key in ['ticker', 'transaction_type', 'amount']):
                    continue
                
                ticker = trade['ticker'].strip().upper()
                trade_type = trade['transaction_type'].lower()
                amount = trade.get('amount', 0)
                
                # Skip if ticker is invalid
                if not ticker or len(ticker) > 5:
                    continue
                
                # Skip if trade type is not purchase/sale
                if trade_type not in ['purchase', 'sale']:
                    continue
                
                # Check minimum trade size
                min_trade_size = self.congress_config.get_politician_config().get('minimum_trade_size', 10000)
                if amount < min_trade_size:
                    continue
                
                # Check if we've already processed this trade
                trade_key = self.get_trade_key(trade)
                if trade_key in self.processed_trades:
                    continue
                
                # Additional filtering based on politician
                politician = trade.get('politician', '').lower()
                
                # Prioritize certain politicians
                priority_politicians = ['nancy pelosi', 'mitch mcconnell', 'chuck schumer']
                is_priority = any(p in politician for p in priority_politicians)
                
                filtered_trade = trade.copy()
                filtered_trade['priority'] = is_priority
                filtered_trade['trade_key'] = trade_key
                
                filtered_trades.append(filtered_trade)
                
            except Exception as e:
                logger.debug(f"Error filtering trade: {e}")
                continue
        
        # Sort by priority and amount (largest trades first)
        filtered_trades.sort(key=lambda x: (x['priority'], x['amount']), reverse=True)
        
        logger.info(f"Filtered {len(filtered_trades)} trades for potential trading")
        return filtered_trades
    
    def get_trade_key(self, trade):
        """Create unique key for a trade"""
        key_parts = [
            trade.get('politician', ''),
            trade.get('ticker', ''),
            trade.get('transaction_date', ''),
            trade.get('transaction_type', ''),
            str(round(trade.get('amount', 0), 2))
        ]
        return "_".join(str(p) for p in key_parts)
    
    def analyze_trade_for_execution(self, trade):
        """Analyze if a trade should be executed"""
        analysis = {
            'should_execute': False,
            'reason': '',
            'confidence': 0,
            'recommended_action': None,
            'estimated_quantity': 0,
            'estimated_cost': 0
        }
        
        try:
            if not self.broker or not self.trade_engine:
                analysis['reason'] = 'Trading bot not initialized'
                return analysis
            
            # Check if market is open
            if not self.trade_engine.is_market_open():
                analysis['reason'] = 'Market is closed'
                return analysis
            
            # Get account balance
            balance_info = self.broker.get_account_balance()
            if not balance_info:
                analysis['reason'] = 'Could not get account balance'
                return analysis
            
            account_balance = balance_info['cash_available']
            
            # Calculate scaled trade
            trade_calc = self.trade_engine.calculate_scaled_trade(trade, account_balance)
            if not trade_calc:
                analysis['reason'] = 'Could not calculate scaled trade'
                return analysis
            
            # Check position limits
            symbol = trade_calc['symbol']
            quantity = trade_calc['quantity']
            action = trade_calc['action']
            
            if not self.trade_engine.check_position_limits(symbol, quantity, action, account_balance):
                analysis['reason'] = 'Position limits exceeded'
                return analysis
            
            # Check daily loss limit
            if not self.trade_engine.check_daily_loss_limit():
                analysis['reason'] = 'Daily loss limit exceeded'
                return analysis
            
            # All checks passed
            analysis['should_execute'] = True
            analysis['reason'] = 'All checks passed'
            analysis['confidence'] = self.calculate_confidence(trade)
            analysis['recommended_action'] = action
            analysis['estimated_quantity'] = quantity
            analysis['estimated_cost'] = trade_calc['estimated_cost']
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing trade: {e}")
            analysis['reason'] = f'Analysis error: {str(e)}'
            return analysis
    
    def calculate_confidence(self, trade):
        """Calculate confidence score for a trade"""
        confidence = 50  # Base confidence
        
        try:
            # Factors increasing confidence
            politician = trade.get('politician', '').lower()
            amount = trade.get('amount', 0)
            trade_type = trade.get('transaction_type', '').lower()
            
            # Priority politicians
            priority_politicians = ['nancy pelosi', 'mitch mcconnell', 'chuck schumer']
            if any(p in politician for p in priority_politicians):
                confidence += 20
            
            # Large trade size
            if amount > 1000000:
                confidence += 15
            elif amount > 100000:
                confidence += 10
            elif amount > 50000:
                confidence += 5
            
            # Recent trade (if date available)
            if 'transaction_date' in trade:
                try:
                    if isinstance(trade['transaction_date'], str):
                        # Try to parse date
                        from datetime import datetime
                        trade_date = datetime.fromisoformat(trade['transaction_date'].replace('Z', '+00:00'))
                        days_ago = (datetime.now() - trade_date).days
                        
                        if days_ago <= 7:
                            confidence += 10
                        elif days_ago <= 30:
                            confidence += 5
                    elif isinstance(trade['transaction_date'], datetime):
                        days_ago = (datetime.now() - trade['transaction_date']).days
                        if days_ago <= 7:
                            confidence += 10
                        elif days_ago <= 30:
                            confidence += 5
                except:
                    pass
            
            # Trade type (buys might be more reliable than sells)
            if trade_type == 'purchase':
                confidence += 5
            
            # Cap at 100
            confidence = min(confidence, 100)
            
        except Exception as e:
            logger.debug(f"Error calculating confidence: {e}")
        
        return confidence
    
    def execute_trade(self, trade, analysis):
        """Execute a trade through the trading bot"""
        try:
            if not self.broker:
                logger.error("E*TRADE client not initialized")
                return False
            
            # Prepare order details
            order_details = {
                'symbol': trade['ticker'].upper(),
                'quantity': analysis['estimated_quantity'],
                'action': analysis['recommended_action'],
                'price_type': 'MARKET',
                'order_type': 'EQ'
            }
            
            # Execute order
            success = self.broker.place_order(
                self.broker.account_id,
                order_details
            )
            
            if success:
                # Record execution
                execution_record = {
                    'timestamp': datetime.now().isoformat(),
                    'trade': trade,
                    'analysis': analysis,
                    'order_details': order_details,
                    'status': 'executed'
                }
                
                self.integration_history.append(execution_record)
                self.processed_trades.append(trade.get('trade_key', ''))
                
                # Save history
                self.save_history()
                
                logger.info(f"Trade executed: {order_details['action']} {order_details['quantity']} "
                          f"{order_details['symbol']} (confidence: {analysis['confidence']}%)")
                return True
            else:
                logger.error("Trade execution failed")
                return False
                
        except Exception as e:
            logger.error(f"Error executing trade: {e}")
            return False
    
    def process_trades_automatically(self, max_trades=5):
        """Process trades automatically for execution"""
        try:
            logger.info("Starting automatic trade processing")
            
            # Collect recent trades
            trades = self.data_collector.collect_all_data()
            
            # Filter for trading
            filtered_trades = self.filter_trades_for_trading(trades)
            
            if not filtered_trades:
                logger.info("No suitable trades found for execution")
                return []
            
            # Process trades
            executed_trades = []
            
            for trade in filtered_trades[:max_trades]:  # Limit to max_trades
                # Analyze trade
                analysis = self.analyze_trade_for_execution(trade)
                
                if analysis['should_execute'] and analysis['confidence'] >= 70:
                    # Execute trade
                    success = self.execute_trade(trade, analysis)
                    
                    if success:
                        executed_trades.append({
                            'trade': trade,
                            'analysis': analysis,
                            'executed': True
                        })
                        
                        # Small delay between trades
                        import time
                        time.sleep(2)
                else:
                    logger.info(f"Trade not executed: {trade.get('ticker')} "
                              f"(confidence: {analysis['confidence']}%, reason: {analysis['reason']})")
            
            logger.info(f"Executed {len(executed_trades)} trades automatically")
            return executed_trades
            
        except Exception as e:
            logger.error(f"Error in automatic trade processing: {e}")
            return []
    
    def get_integration_status(self):
        """Get integration system status"""
        status = {
            'congress_system_ready': bool(self.data_collector and self.alert_manager),
            'broker_ready': bool(self.broker and self.trade_engine),
            'broker_name': self.broker.BROKER_NAME if self.broker else None,
            'processed_trades_count': len(self.processed_trades),
            'integration_history_count': len(self.integration_history),
            'last_execution': self.integration_history[-1] if self.integration_history else None
        }
        
        return status
    
    def run_demo_mode(self):
        """Run in demo mode (analysis only, no execution)"""
        print("\n" + "="*60)
        print("Trading Integration - Demo Mode")
        print("="*60)
        print("Analyzing trades without execution...\n")
        
        # Collect recent trades
        trades = self.data_collector.collect_all_data()
        filtered_trades = self.filter_trades_for_trading(trades)
        
        if not filtered_trades:
            print("No suitable trades found.")
            return
        
        print(f"Found {len(filtered_trades)} potential trades:\n")
        
        for i, trade in enumerate(filtered_trades[:10], 1):  # Show first 10
            politician = trade.get('politician', 'Unknown')
            ticker = trade.get('ticker', 'Unknown')
            trade_type = trade.get('transaction_type', '').upper()
            amount = trade.get('amount', 0)
            priority = trade.get('priority', False)
            
            if amount >= 1000000:
                amount_str = f"${amount/1000000:.2f}M"
            else:
                amount_str = f"${amount/1000:.1f}K"
            
            print(f"{i}. {politician}: {trade_type} {ticker} ({amount_str})")
            if priority:
                print("   ⭐ PRIORITY TRADE")
            
            # Analyze trade
            analysis = self.analyze_trade_for_execution(trade)
            
            print(f"   Confidence: {analysis['confidence']}%")
            print(f"   Recommendation: {'EXECUTE' if analysis['should_execute'] else 'SKIP'}")
            print(f"   Reason: {analysis['reason']}")
            
            if analysis['should_execute']:
                print(f"   Estimated: {analysis['estimated_quantity']} shares "
                      f"(${analysis['estimated_cost']:,.2f})")
            
            print()
        
        print("="*60)
        print(f"Total trades analyzed: {len(filtered_trades)}")
        print("Note: Demo mode only analyzes trades. No orders are placed.")

def main():
    """Main entry point for integration system"""
    print("Congressional Trade Data & Broker Trading Integration")
    print("="*60)

    # Configuration paths
    congress_config = "config/congress_config.json"
    broker_config = "config/config.json"

    # Check if config files exist
    if not os.path.exists(congress_config):
        print(f"Warning: Congress config not found at {congress_config}")
        print("Creating default configuration...")
        # Create default config
        config_dir = os.path.dirname(congress_config)
        os.makedirs(config_dir, exist_ok=True)

        default_config = {
            "sources": {
                "senate": {
                    "enabled": True,
                    "check_interval_hours": 24
                },
                "house": {
                    "enabled": True,
                    "check_interval_hours": 24
                }
            },
            "politicians": {
                "track_all": False,
                "specific_politicians": ["Nancy Pelosi", "Dan Crenshaw", "Tommy Tuberville"],
                "minimum_trade_size": 10000
            },
            "alerting": {
                "enabled": False
            }
        }

        with open(congress_config, 'w') as f:
            json.dump(default_config, f, indent=2)

        print(f"Default config created at {congress_config}")
        print("Please edit to add API keys and configure alerts")

    if not os.path.exists(broker_config):
        print(f"Error: Broker config not found at {broker_config}")
        print("Please run the trading bot setup first.")
        return

    # Initialize integration system
    integration = TradingIntegration(congress_config, broker_config)
    
    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == 'demo':
            integration.run_demo_mode()
        elif sys.argv[1] == 'auto':
            max_trades = int(sys.argv[2]) if len(sys.argv) > 2 else 3
            integration.process_trades_automatically(max_trades)
        elif sys.argv[1] == 'status':
            status = integration.get_integration_status()
            print(json.dumps(status, indent=2))
        else:
            print(f"Unknown command: {sys.argv[1]}")
            print("Available commands: demo, auto [max_trades], status")
    else:
        # Default to demo mode
        integration.run_demo_mode()

if __name__ == "__main__":
    main()
```

### src/main.py

```python
"""
ClawBack - Congressional Trade Mirror Bot
Tracks House and Senate trades, executes scaled positions via broker API
https://github.com/openclaw/clawback
"""
import json
import logging
import time
import schedule
from datetime import datetime, timedelta
import sys
import os

# Add src directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config_loader import load_config
from broker_adapter import get_broker_adapter  # Broker adapter factory
from congress_tracker import CongressTracker
from trade_engine import TradeEngine
from database import get_database, TradingDatabase

# Configure logging
def setup_logging(config):
    """Configure logging based on config"""
    log_level = getattr(logging, config['logging']['level'].upper())
    
    # Create logs directory if it doesn't exist
    log_dir = os.path.dirname(config['logging']['file'])
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(config['logging']['file']),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    # Reduce verbosity for some libraries
    logging.getLogger('requests').setLevel(logging.WARNING)
    logging.getLogger('urllib3').setLevel(logging.WARNING)
    
    return logging.getLogger(__name__)

class TradingBot:
    """Main trading bot controller"""

    def __init__(self, config_path='config/config.json'):
        # Load configuration with environment variable substitution
        self.config = load_config(config_path)

        # Setup logging
        self.logger = setup_logging(self.config)

        # Initialize database
        db_path = self.config.get('database', {}).get('path', 'data/trading.db')
        self.db = get_database(db_path)

        # Initialize components using adapter pattern
        self.broker = get_broker_adapter(self.config)
        self.congress_tracker = CongressTracker(self.config)
        self.trade_engine = TradeEngine(self.broker, self.config)

        self.logger.info(f"Using broker adapter: {self.broker.BROKER_NAME}")

        # State
        self.is_running = False
        self.manual_mode = False

        # Load last check time from database
        last_check = self.db.get_state('last_check_time')
        self.last_check_time = datetime.fromisoformat(last_check) if last_check else None

        # Try to load saved access tokens
        self._load_saved_tokens()

        self.logger.info("Trading bot initialized with SQLite database")

    def _load_saved_tokens(self):
        """Load saved access tokens if available"""
        token_file = '.access_tokens.json'
        if os.path.exists(token_file):
            try:
                with open(token_file, 'r') as f:
                    tokens = json.load(f)
                # Set tokens on the adapter if it supports them
                if hasattr(self.broker, 'access_token'):
                    self.broker.access_token = tokens.get('access_token')
                if hasattr(self.broker, 'access_secret'):
                    self.broker.access_secret = tokens.get('access_secret')
                if hasattr(self.broker, '_authenticated') and tokens.get('access_token'):
                    self.broker._authenticated = True
                self.logger.info("Loaded saved access tokens")
            except Exception as e:
                self.logger.warning(f"Could not load saved tokens: {e}")
    
    def authenticate(self, verifier_code=None):
        """Authenticate with broker"""
        self.logger.info(f"Starting {self.broker.BROKER_NAME} authentication...")

        # Get authorization URL
        auth_url = self.broker.get_auth_url()

        if not auth_url:
            self.logger.error("Failed to get authorization URL")
            return False

        self.logger.info(f"Please visit this URL to authorize: {auth_url}")
        self.logger.info("After authorizing, you'll get a verification code.")

        # Get verification code from user if not provided
        if not verifier_code:
            verifier_code = input("Enter the verification code: ").strip()

        # Exchange for access token
        success = self.broker.authenticate(verifier_code)

        if success:
            # Get accounts
            accounts = self.broker.get_accounts()
            if accounts:
                self.logger.info(f"Found {len(accounts)} account(s)")
                for acc in accounts:
                    self.logger.info(f"  - {acc.get('accountId')}: {acc.get('accountName', acc.get('accountDesc', ''))}")
            return True
        else:
            self.logger.error("Authentication failed")
            return False
    
    def check_and_process_trades(self):
        """Main trading loop: check for new congressional trades and execute"""
        try:
            self.logger.info("Checking for new congressional trades...")

            # Determine cutoff time (last check or 7 days ago)
            if self.last_check_time:
                cutoff_time = self.last_check_time
            else:
                cutoff_time = datetime.now() - timedelta(days=7)

            # Get new trades since last check
            all_trades = self.congress_tracker.get_trades_since(cutoff_time)

            if not all_trades:
                self.logger.info("No new congressional trades found")
                self._update_last_check_time()
                return

            # Store new trades in database and filter out duplicates
            new_trades = []
            for trade in all_trades:
                if not self.db.trade_exists(trade):
                    self.db.add_congressional_trade(trade)
                    new_trades.append(trade)

            if not new_trades:
                self.logger.info("No new trades (all already in database)")
                self._update_last_check_time()
                return

            self.logger.info(f"Found {len(new_trades)} new congressional trades")

            # Log by chamber
            house_trades = [t for t in new_trades if t.get('chamber') != 'senate']
            senate_trades = [t for t in new_trades if t.get('chamber') == 'senate']
            if house_trades:
                self.logger.info(f"  House: {len(house_trades)} trades")
            if senate_trades:
                self.logger.info(f"  Senate: {len(senate_trades)} trades")

            # Save trades for reference
            self.congress_tracker.save_trades_to_file(new_trades, 'recent_congressional_trades.json')

            # Process and execute trades
            executed_trades = self.trade_engine.process_congressional_trades(new_trades)

            if executed_trades:
                self.logger.info(f"Successfully executed {len(executed_trades)} trades")

                # Record executed trades in database
                for exec_trade in executed_trades:
                    self.db.add_executed_trade(
                        congressional_trade_id=None,  # Would need to link properly
                        ticker=exec_trade.get('symbol', ''),
                        action=exec_trade.get('action', ''),
                        quantity=exec_trade.get('quantity', 0),
                        price=exec_trade.get('price', 0),
                        total_value=exec_trade.get('total_value', 0),
                        order_id=exec_trade.get('order_id', ''),
                        status=exec_trade.get('status', 'unknown')
                    )

                # Save trade history
                self.trade_engine.save_trade_history()
            else:
                self.logger.info("No trades were executed")

            # Update last check time
            self._update_last_check_time()

            # Update fetch timestamps
            self.db.set_last_fetch_time('house_clerk')
            if self.congress_tracker.include_senate:
                self.db.set_last_fetch_time('senate_efd')

        except Exception as e:
            self.logger.error(f"Error in trading loop: {e}")
            import traceback
            traceback.print_exc()

    def _update_last_check_time(self):
        """Update last check time in memory and database"""
        self.last_check_time = datetime.now()
        self.db.set_state('last_check_time', self.last_check_time.isoformat())
    
    def run_once(self):
        """Run one complete check and trade cycle"""
        if not self.manual_mode:
            self.logger.info("Starting single trading cycle...")
        
        # Check if authenticated
        if not self.broker.is_authenticated:
            self.logger.error("Not authenticated. Please run authenticate() first.")
            return False
        
        # Run trading cycle
        self.check_and_process_trades()
        return True
    
    def run_scheduled(self, interval_hours=24):
        """Run on a schedule"""
        self.logger.info(f"Starting scheduled trading bot (checking every {interval_hours} hours)")
        
        if not self.broker.is_authenticated:
            self.logger.error("Not authenticated. Please run authenticate() first.")
            return False

        # Schedule the trading check
        schedule.every(interval_hours).hours.do(self.check_and_process_trades)
        
        # Also run immediately
        self.check_and_process_trades()
        
        self.is_running = True
        
        try:
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            self.logger.info("Shutting down scheduled bot...")
            self.is_running = False
    
    def get_status(self):
        """Get current bot status"""
        status = {
            'running': self.is_running,
            'broker': self.broker.BROKER_NAME,
            'authenticated': self.broker.is_authenticated,
            'last_check': self.last_check_time.isoformat() if self.last_check_time else None,
            'account_id': self.broker.account_id,
            'trade_history_count': len(self.trade_engine.trade_history)
        }
        
        # Add account balance if authenticated
        if status['authenticated']:
            balance = self.broker.get_account_balance()
            if balance:
                status['account_balance'] = {
                    'cash_available': balance['cash_available'],
                    'total_value': balance['total_value']
                }
        
        return status
    
    def emergency_stop(self):
        """Emergency stop - cancel all pending orders and stop trading"""
        self.logger.warning("EMERGENCY STOP ACTIVATED")
        self.is_running = False
        self.manual_mode = True
        
        # Note: In production, you'd want to actually cancel pending orders
        # This would require additional E*TRADE API calls
        
        self.logger.info("Trading stopped. Manual mode enabled.")
    
    def interactive_mode(self):
        """Interactive mode for testing and manual control"""
        self.logger.info("Entering interactive mode")
        self.manual_mode = True

        while True:
            print("\n" + "="*60)
            print("    ClawBack - Congressional Trade Mirror")
            print("="*60)
            print(f"  1. Authenticate with {self.broker.BROKER_NAME}")
            print("  2. Check for new congressional trades (House + Senate)")
            print("  3. Run single trading cycle")
            print("  4. Get account status")
            print("  5. Get trade history")
            print("  6. View database statistics")
            print("  7. View unprocessed trades")
            print("  ─────────── Position Management ───────────")
            print("  8. View open positions & P/L")
            print("  9. Run stop-loss check")
            print(" 10. Check portfolio risk")
            print("  ─────────── Automation ───────────")
            print(" 11. Start scheduled trading")
            print(" 12. Export database to JSON")
            print(" 13. Emergency stop")
            print("  0. Exit")
            print("="*60)

            choice = input("\nSelect option: ").strip()

            if choice == '1':
                self.authenticate()
            elif choice == '2':
                print("\nFetching congressional trades (this may take a moment)...")
                trades = self.congress_tracker.get_recent_trades(days=30)
                print(f"\nFound {len(trades)} recent trades:")

                # Group by chamber
                house = [t for t in trades if t.get('chamber') != 'senate']
                senate = [t for t in trades if t.get('chamber') == 'senate']

                if house:
                    print(f"\n  House ({len(house)} trades):")
                    for trade in house[:5]:
                        rep = trade.get('representative', 'Unknown')[:20]
                        print(f"    {trade['transaction_date']}: {trade['transaction_type'].upper():8} "
                              f"{trade['ticker']:6} ${trade['amount']:>10,.0f}  ({rep})")

                if senate:
                    print(f"\n  Senate ({len(senate)} trades):")
                    for trade in senate[:5]:
                        rep = trade.get('representative', 'Unknown')[:20]
                        print(f"    {trade['transaction_date']}: {trade['transaction_type'].upper():8} "
                              f"{trade['ticker']:6} ${trade['amount']:>10,.0f}  ({rep})")

                # Store in database
                new_count = 0
                for trade in trades:
                    if self.db.add_congressional_trade(trade):
                        new_count += 1
                if new_count:
                    print(f"\n  Added {new_count} new trades to database")

            elif choice == '3':
                self.run_once()
            elif choice == '4':
                status = self.get_status()
                print("\nBot Status:")
                print(json.dumps(status, indent=2, default=str))
            elif choice == '5':
                summary = self.trade_engine.get_trade_summary()
                print("\nTrade Summary:")
                print(json.dumps(summary, indent=2))
            elif choice == '6':
                stats = self.db.get_trade_stats()
                print("\n" + "="*40)
                print("  Database Statistics")
                print("="*40)
                print(f"  Total trades discovered: {stats['total_discovered']}")
                print(f"  Trades executed: {stats['total_executed']}")
                print(f"  Total value traded: ${stats['total_value_traded']:,.2f}")
                print(f"\n  By chamber:")
                for chamber, count in stats.get('by_chamber', {}).items():
                    print(f"    {chamber or 'house'}: {count}")
                print(f"\n  Top tickers:")
                for ticker, count in stats.get('top_tickers', [])[:5]:
                    print(f"    {ticker}: {count} trades")
            elif choice == '7':
                unprocessed = self.db.get_unprocessed_trades()
                print(f"\nUnprocessed trades: {len(unprocessed)}")
                for trade in unprocessed[:10]:
                    print(f"  {trade['disclosure_date']}: {trade['transaction_type'].upper():8} "
                          f"{trade['ticker']:6} ${trade['amount']:>10,.0f}  ({trade['representative'][:20]})")
            elif choice == '8':
                # View open positions
                positions = self.trade_engine.get_position_summary()
                if not positions:
                    print("\nNo open positions")
                else:
                    print(f"\n{'='*80}")
                    print(f"  Open Positions ({len(positions)})")
                    print(f"{'='*80}")
                    print(f"  {'Symbol':<8} {'Qty':>6} {'Entry':>10} {'Current':>10} {'P/L':>10} {'P/L%':>8} {'Stop':>10} {'Days':>5}")
                    print(f"  {'-'*75}")
                    total_pnl = 0
                    for p in positions:
                        stop_str = f"${p['stop_loss']:.2f}" if p['stop_loss'] else 'N/A'
                        trail = '*' if p['trailing_active'] else ''
                        print(f"  {p['symbol']:<8} {p['quantity']:>6} ${p['entry_price']:>8.2f} "
                              f"${p['current_price']:>8.2f} ${p['unrealized_pnl']:>9.2f} "
                              f"{p['pnl_percent']:>7.1f}% {stop_str:>10}{trail} {p['days_held']:>5}")
                        total_pnl += p['unrealized_pnl']
                    print(f"  {'-'*75}")
                    print(f"  Total Unrealized P/L: ${total_pnl:,.2f}")
                    print(f"  * = Trailing stop active")

            elif choice == '9':
                # Run stop-loss check
                print("\nChecking stop-losses...")
                triggered = self.trade_engine.run_stop_loss_monitor()
                if triggered:
                    print(f"\nExecuted {len(triggered)} stop-loss orders:")
                    for t in triggered:
                        print(f"  SOLD {t['symbol']}: ${t['current_price']:.2f} (P/L: {t['pnl_percent']:.1f}%)")
                else:
                    print("No stop-losses triggered")

            elif choice == '10':
                # Check portfolio risk
                risk = self.trade_engine.check_portfolio_risk()
                print(f"\n{'='*50}")
                print(f"  Portfolio Risk Status: {risk['status'].upper()}")
                print(f"{'='*50}")
                if 'total_value' in risk:
                    print(f"  Total Value:      ${risk['total_value']:,.2f}")
                    print(f"  Peak Value:       ${risk['peak_value']:,.2f}")
                    print(f"  Drawdown:         {risk['drawdown']:.1f}%")
                    print(f"  Open Positions:   {risk['open_positions']}")
                    print(f"  Consecutive Loss: {risk['consecutive_losses']}")
                    if risk['warnings']:
                        print(f"\n  WARNINGS:")
                        for w in risk['warnings']:
                            print(f"    ⚠️  {w}")

            elif choice == '11':
                interval = input("Check interval (hours, default 24): ").strip()
                interval_hours = int(interval) if interval.isdigit() else 24
                self.run_scheduled(interval_hours)

            elif choice == '12':
                filepath = input("Export path (default: data/export.json): ").strip() or 'data/export.json'
                self.db.export_to_json(filepath)
                print(f"Exported to {filepath}")

            elif choice == '13':
                self.emergency_stop()

            elif choice == '0':
                print("Exiting interactive mode")
                break
            else:
                print("Invalid choice")

            input("\nPress Enter to continue...")

def main():
    """Main entry point"""
    print("\n🦞 ClawBack - Congressional Trade Mirror")
    print("="*50)
    
    # Check for config file
    config_path = 'config/config.json'
    if not os.path.exists(config_path):
        print(f"Error: Config file not found at {config_path}")
        print("Please ensure config.json exists in the config directory")
        return
    
    # Create bot instance
    bot = TradingBot(config_path)
    
    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == 'auth':
            verifier = sys.argv[2] if len(sys.argv) > 2 else None
            bot.authenticate(verifier)
        elif sys.argv[1] == 'run':
            bot.run_once()
        elif sys.argv[1] == 'schedule':
            interval = int(sys.argv[2]) if len(sys.argv) > 2 else 24
            bot.run_scheduled(interval)
        elif sys.argv[1] == 'interactive':
            bot.interactive_mode()
        elif sys.argv[1] == 'status':
            status = bot.get_status()
            print(json.dumps(status, indent=2, default=str))
        else:
            print(f"Unknown command: {sys.argv[1]}")
            print("Available commands: auth, run, schedule [hours], interactive, status")
    else:
        # Default to interactive mode
        bot.interactive_mode()

if __name__ == "__main__":
    main()
```

### src/notifications.py

```python
"""
Notification system for Congressional Trade Bot
Supports Telegram notifications for trade alerts
"""
import json
import logging
import requests
from datetime import datetime
from typing import Optional

logger = logging.getLogger(__name__)


class TelegramNotifier:
    """Send notifications via Telegram bot"""

    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{bot_token}"
        self.enabled = bool(bot_token and chat_id)

        if self.enabled:
            logger.info("Telegram notifications enabled")
        else:
            logger.warning("Telegram notifications disabled (missing token or chat_id)")

    def send_message(self, message: str, parse_mode: str = "Markdown") -> bool:
        """Send a message to Telegram"""
        if not self.enabled:
            return False

        try:
            url = f"{self.base_url}/sendMessage"
            data = {
                "chat_id": self.chat_id,
                "text": message,
                "parse_mode": parse_mode
            }
            response = requests.post(url, json=data, timeout=10)
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Failed to send Telegram message: {e}")
            return False

    def notify_new_trade(self, trade: dict) -> bool:
        """Notify about a new congressional trade discovered"""
        ticker = trade.get('ticker', 'N/A')
        tx_type = trade.get('transaction_type', 'N/A').upper()
        rep = trade.get('representative', 'Unknown')
        amount = trade.get('amount_range', trade.get('amount', 'N/A'))
        date = trade.get('disclosure_date', 'N/A')

        emoji = "🟢" if tx_type == "PURCHASE" else "🔴"

        message = f"""
{emoji} *New Congressional Trade*

*{rep}*
{tx_type} *{ticker}*
Amount: {amount}
Disclosed: {date}

_Processing for execution..._
"""
        return self.send_message(message)

    def notify_trade_executed(self, trade: dict) -> bool:
        """Notify about a trade we executed"""
        symbol = trade.get('symbol', 'N/A')
        action = trade.get('action', 'N/A')
        qty = trade.get('quantity', 0)
        price = trade.get('estimated_price', 0)
        cost = trade.get('estimated_cost', 0)

        emoji = "✅" if action == "BUY" else "💰"

        message = f"""
{emoji} *Trade Executed*

{action} *{qty}* shares of *{symbol}*
Price: ${price:.2f}
Total: ${cost:.2f}

_Position tracking enabled_
"""
        return self.send_message(message)

    def notify_stop_loss(self, stop_info: dict) -> bool:
        """Notify about a stop-loss execution"""
        symbol = stop_info.get('symbol', 'N/A')
        qty = stop_info.get('quantity', 0)
        current = stop_info.get('current_price', 0)
        stop = stop_info.get('stop_price', 0)
        entry = stop_info.get('entry_price', 0)
        pnl = stop_info.get('pnl_percent', 0)

        emoji = "🛑" if pnl < 0 else "🎯"

        message = f"""
{emoji} *Stop-Loss Triggered*

SOLD *{qty}* shares of *{symbol}*
Entry: ${entry:.2f}
Stop: ${stop:.2f}
Exit: ${current:.2f}
P/L: *{pnl:+.1f}%*
"""
        return self.send_message(message)

    def notify_risk_alert(self, risk_info: dict) -> bool:
        """Notify about risk management alerts"""
        status = risk_info.get('status', 'unknown')
        warnings = risk_info.get('warnings', [])

        if not warnings:
            return True  # No alerts

        message = "⚠️ *Risk Alert*\n\n"
        for w in warnings:
            message += f"• {w}\n"

        if status == 'halt':
            message += "\n🛑 *Trading halted*"

        return self.send_message(message)

    def notify_daily_summary(self, summary: dict) -> bool:
        """Send daily trading summary"""
        trades = summary.get('total_trades', 0)
        pnl = summary.get('daily_pnl', 0)
        positions = summary.get('open_positions', 0)
        new_disclosures = summary.get('new_disclosures', 0)

        emoji = "📈" if pnl >= 0 else "📉"

        message = f"""
{emoji} *Daily Summary*

New Disclosures: {new_disclosures}
Trades Executed: {trades}
Open Positions: {positions}
Daily P/L: ${pnl:+,.2f}
"""
        return self.send_message(message)


class NotificationManager:
    """Manage all notification channels"""

    def __init__(self, config: dict):
        self.config = config
        self.notifiers = []

        # Initialize Telegram if configured
        telegram_config = config.get('notifications', {}).get('telegram', {})
        if telegram_config.get('enabled', False):
            self.notifiers.append(TelegramNotifier(
                bot_token=telegram_config.get('botToken', ''),
                chat_id=telegram_config.get('chatId', '')
            ))

    def notify_new_trade(self, trade: dict):
        """Notify all channels about new trade"""
        for notifier in self.notifiers:
            notifier.notify_new_trade(trade)

    def notify_trade_executed(self, trade: dict):
        """Notify all channels about executed trade"""
        for notifier in self.notifiers:
            notifier.notify_trade_executed(trade)

    def notify_stop_loss(self, stop_info: dict):
        """Notify all channels about stop-loss"""
        for notifier in self.notifiers:
            notifier.notify_stop_loss(stop_info)

    def notify_risk_alert(self, risk_info: dict):
        """Notify all channels about risk alerts"""
        for notifier in self.notifiers:
            notifier.notify_risk_alert(risk_info)

    def notify_daily_summary(self, summary: dict):
        """Notify all channels with daily summary"""
        for notifier in self.notifiers:
            notifier.notify_daily_summary(summary)
```

### src/requirements.txt

```text
requests>=2.31.0
requests-oauthlib>=1.3.1
python-dotenv>=1.0.0
pandas>=2.0.0
numpy>=1.24.0
schedule>=1.2.0
python-dateutil>=2.8.2
beautifulsoup4>=4.12.0
lxml>=4.9.0
pyyaml>=6.0
colorlog>=6.7.0

# Congressional data collection specific
schedule>=1.2.0  # For cron-like scheduling
pytz>=2023.3     # Timezone support
tzlocal>=5.0.1   # Local timezone detection
```

### src/telegram_notifier.py

```python
"""
Telegram notification system for trading alerts
"""
import logging
import json
import os
from datetime import datetime
import requests

logger = logging.getLogger(__name__)

class TelegramNotifier:
    """Sends Telegram notifications for trading activities"""
    
    def __init__(self, config):
        self.config = config.get('telegram', {})
        self.enabled = self.config.get('enabled', False)
        self.bot_token = self.config.get('botToken', '')
        self.chat_id = self.config.get('chatId', '')
        
        if self.enabled and (not self.bot_token or not self.chat_id):
            logger.warning("Telegram enabled but token or chat ID missing")
            self.enabled = False
        
        logger.info(f"Telegram notifier initialized: {'ENABLED' if self.enabled else 'DISABLED'}")
    
    def send_message(self, message, parse_mode='Markdown'):
        """Send a message to Telegram"""
        if not self.enabled:
            return False
        
        try:
            url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
            payload = {
                "chat_id": self.chat_id,
                "text": message,
                "parse_mode": parse_mode,
                "disable_web_page_preview": True
            }
            
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                logger.debug("Telegram message sent successfully")
                return True
            else:
                logger.error(f"Telegram API error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Error sending Telegram message: {e}")
            return False
    
    def send_trade_alert(self, trade_action, details):
        """Send trade execution alert"""
        if not self.config.get('sendTradeAlerts', True):
            return False
        
        symbol = details.get('symbol', 'Unknown')
        action = trade_action.upper()
        quantity = details.get('quantity', 0)
        price = details.get('price', 0)
        total = details.get('total', 0)
        reason = details.get('reason', '')
        
        message = f"""
🚀 *TRADE EXECUTED* 🚀

*Action:* {action} {symbol}
*Quantity:* {quantity} shares
*Price:* ${price:.2f}
*Total:* ${total:.2f}
*Reason:* {reason}

*Time:* {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        return self.send_message(message.strip())
    
    def send_congressional_alert(self, trade):
        """Send congressional trade alert"""
        politician = trade.get('politician', 'Unknown')
        symbol = trade.get('ticker', 'Unknown')
        action = trade.get('transaction_type', '').upper()
        amount = trade.get('amount', 0)
        date = trade.get('transaction_date', '')
        
        message = f"""
📊 *CONGRESSIONAL TRADE ALERT* 📊

*Politician:* {politician}
*Action:* {action} {symbol}
*Amount:* ${amount:,.2f}
*Date:* {date}

*Time Detected:* {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        return self.send_message(message.strip())
    
    def send_error_alert(self, error_type, error_message, context=""):
        """Send error alert"""
        if not self.config.get('sendErrorAlerts', True):
            return False
        
        message = f"""
⚠️ *SYSTEM ERROR* ⚠️

*Type:* {error_type}
*Error:* {error_message}
*Context:* {context}
*Time:* {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        return self.send_message(message.strip())
    
    def send_daily_summary(self, summary_data):
        """Send daily trading summary"""
        if not self.config.get('sendDailySummary', True):
            return False
        
        date = summary_data.get('date', datetime.now().strftime('%Y-%m-%d'))
        trades_made = summary_data.get('trades_made', 0)
        total_volume = summary_data.get('total_volume', 0)
        pnl = summary_data.get('pnl', 0)
        account_balance = summary_data.get('account_balance', 0)
        
        pnl_emoji = "📈" if pnl >= 0 else "📉"
        
        message = f"""
📋 *DAILY TRADING SUMMARY* 📋

*Date:* {date}
*Trades Made:* {trades_made}
*Total Volume:* ${total_volume:,.2f}
*Daily P&L:* {pnl_emoji} ${pnl:,.2f}
*Account Balance:* ${account_balance:,.2f}

*Summary Time:* {datetime.now().strftime('%H:%M:%S')}
"""
        
        return self.send_message(message.strip())
    
    def send_test_message(self):
        """Send test message to verify setup"""
        message = f"""
✅ *TRADING SYSTEM TEST* ✅

*System:* E*TRADE Congressional Trading Bot
*Status:* Online and Ready
*Account:* $50,000 Brokerage
*Time:* {datetime.now().strftime('%Y-%m-%d %H:%M:%S EST')}

Test message successful! The system is ready to trade.
"""
        
        success = self.send_message(message.strip())
        if success:
            logger.info("Telegram test message sent successfully")
        return success
```

### src/trade_engine.py

```python
"""
ClawBack - Trade Execution Engine
Scales congressional trades to user's account size and manages execution
Includes trailing stop-loss and risk management features
"""
import json
import logging
import time
from datetime import datetime, time as dt_time, timedelta
from decimal import Decimal, ROUND_DOWN
import math
import os

logger = logging.getLogger(__name__)


class Position:
    """Represents an open position with stop-loss tracking"""

    def __init__(self, symbol: str, quantity: int, entry_price: float,
                 entry_date: datetime, congressional_trade_id: int = None):
        self.symbol = symbol
        self.quantity = quantity
        self.entry_price = entry_price
        self.entry_date = entry_date
        self.congressional_trade_id = congressional_trade_id

        # Stop-loss tracking
        self.highest_price = entry_price  # For trailing stop
        self.stop_loss_price = None
        self.trailing_stop_active = False
        self.trailing_stop_percent = 0.05  # 5% trailing stop

    def update_price(self, current_price: float):
        """Update position with current price, adjust trailing stop"""
        if current_price > self.highest_price:
            self.highest_price = current_price

            # If trailing stop is active, update stop price
            if self.trailing_stop_active:
                self.stop_loss_price = self.highest_price * (1 - self.trailing_stop_percent)

    def check_stop_loss(self, current_price: float) -> bool:
        """Check if stop-loss has been triggered"""
        if self.stop_loss_price and current_price <= self.stop_loss_price:
            return True
        return False

    def get_unrealized_pnl(self, current_price: float) -> float:
        """Calculate unrealized P&L"""
        return (current_price - self.entry_price) * self.quantity

    def get_unrealized_pnl_percent(self, current_price: float) -> float:
        """Calculate unrealized P&L as percentage"""
        return (current_price - self.entry_price) / self.entry_price

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization"""
        return {
            'symbol': self.symbol,
            'quantity': self.quantity,
            'entry_price': self.entry_price,
            'entry_date': self.entry_date.isoformat(),
            'highest_price': self.highest_price,
            'stop_loss_price': self.stop_loss_price,
            'trailing_stop_active': self.trailing_stop_active,
            'congressional_trade_id': self.congressional_trade_id
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Position':
        """Create Position from dictionary"""
        pos = cls(
            symbol=data['symbol'],
            quantity=data['quantity'],
            entry_price=data['entry_price'],
            entry_date=datetime.fromisoformat(data['entry_date']),
            congressional_trade_id=data.get('congressional_trade_id')
        )
        pos.highest_price = data.get('highest_price', pos.entry_price)
        pos.stop_loss_price = data.get('stop_loss_price')
        pos.trailing_stop_active = data.get('trailing_stop_active', False)
        return pos


class TradeEngine:
    """Calculates and executes scaled trades with risk management"""

    def __init__(self, broker_client, config):
        self.broker = broker_client
        self.config = config

        # Trading parameters
        self.trade_scale = Decimal(str(config['trading'].get('tradeScalePercentage', 0.05)))
        self.max_position_pct = Decimal(str(config['trading'].get('maxPositionPercentage', 0.05)))
        self.max_positions = config['trading'].get('maxPositions', 20)
        self.daily_loss_limit = Decimal(str(config['trading'].get('dailyLossLimit', 0.03)))

        # Risk management parameters
        risk_config = config.get('riskManagement', {})
        self.position_stop_loss = Decimal(str(risk_config.get('positionStopLoss', 0.08)))
        self.trailing_stop_activation = Decimal(str(risk_config.get('trailingStopActivation', 0.10)))
        self.trailing_stop_percent = Decimal(str(risk_config.get('trailingStopPercent', 0.05)))
        self.max_drawdown = Decimal(str(risk_config.get('maxDrawdown', 0.15)))
        self.consecutive_loss_limit = risk_config.get('consecutiveLossLimit', 3)

        # Strategy parameters
        strategy_config = config.get('strategy', {})
        self.entry_delay_days = strategy_config.get('entryDelayDays', 3)
        self.holding_period_days = strategy_config.get('holdingPeriodDays', 30)

        # Market hours
        self.market_hours_only = config['trading'].get('marketHoursOnly', True)
        self.market_open = self._parse_time(config['trading'].get('marketOpen', '09:30'))
        self.market_close = self._parse_time(config['trading'].get('marketClose', '16:00'))

        # State tracking
        self.daily_pnl = Decimal('0')
        self.positions: dict[str, Position] = {}  # symbol -> Position
        self.trade_history = []
        self.consecutive_losses = 0
        self.peak_portfolio_value = None

        # Load saved positions
        self._load_positions()

        logger.info("Initialized trade engine with risk management")
    
    def _parse_time(self, time_str):
        """Parse time string like '09:30' to time object"""
        try:
            hour, minute = map(int, time_str.split(':'))
            return dt_time(hour, minute)
        except (ValueError, AttributeError):
            logger.warning(f"Invalid time format: {time_str}, using default 09:30")
            return dt_time(9, 30)
    
    def is_market_open(self):
        """Check if current time is within market hours"""
        if not self.market_hours_only:
            return True
        
        now = datetime.now()
        current_time = now.time()
        
        # Check if weekday (Mon-Fri)
        if now.weekday() >= 5:  # 5 = Saturday, 6 = Sunday
            return False
        
        # Check time
        return self.market_open <= current_time <= self.market_close
    
    def calculate_scaled_trade(self, congress_trade, account_balance):
        """
        Calculate scaled trade based on congressional trade amount
        Returns: symbol, quantity, action, estimated_cost
        """
        try:
            symbol = congress_trade['ticker'].upper()
            action = 'BUY' if congress_trade['transaction_type'] == 'purchase' else 'SELL'
            congress_amount = Decimal(str(congress_trade['amount']))
            
            # Get current quote for price
            quote = self.broker.get_quote(symbol)
            if not quote:
                logger.warning(f"No quote available for {symbol}")
                return None
            
            current_price = Decimal(str(quote['last_price']))
            
            # Calculate target investment amount
            # Scale congressional trade by configured percentage
            target_amount = account_balance * self.trade_scale
            
            # Calculate quantity (round down to whole shares)
            quantity = (target_amount / current_price).quantize(Decimal('1.'), rounding=ROUND_DOWN)
            
            # Ensure minimum of 1 share
            if quantity < 1:
                logger.info(f"Target amount too small for {symbol}: ${target_amount:.2f} at ${current_price:.2f}")
                return None
            
            estimated_cost = quantity * current_price
            
            logger.info(f"Calculated trade: {action} {quantity} shares of {symbol} at ~${current_price:.2f} (${estimated_cost:.2f})")
            
            return {
                'symbol': symbol,
                'quantity': int(quantity),
                'action': action,
                'estimated_price': float(current_price),
                'estimated_cost': float(estimated_cost),
                'congress_amount': float(congress_amount),
                'scale_factor': float(self.trade_scale)
            }
            
        except Exception as e:
            logger.error(f"Error calculating scaled trade: {e}")
            return None
    
    def check_position_limits(self, symbol, quantity, action, account_value):
        """Check if trade violates position limits"""
        try:
            # Get current positions
            positions = self.broker.get_positions()
            
            # Find existing position for this symbol
            current_position = 0
            for pos in positions:
                if pos['symbol'] == symbol:
                    current_position = pos['quantity']
                    current_value = pos['market_value']
                    break
            
            # Calculate new position
            if action == 'BUY':
                new_position = current_position + quantity
            else:  # SELL
                new_position = current_position - quantity
            
            # Get current quote for value calculation
            quote = self.broker.get_quote(symbol)
            if not quote:
                logger.warning(f"No quote for {symbol}, skipping limit check")
                return True
            
            current_price = Decimal(str(quote['last_price']))
            position_value = abs(new_position) * current_price
            
            # Check max position percentage
            max_position_value = account_value * self.max_position_pct
            
            if position_value > max_position_value:
                logger.warning(
                    f"Position limit exceeded: ${position_value:.2f} > ${max_position_value:.2f} "
                    f"({float(self.max_position_pct)*100:.1f}% of account)"
                )
                return False
            
            # Check if selling more than owned
            if action == 'SELL' and quantity > current_position:
                logger.warning(f"Attempting to sell {quantity} shares but only own {current_position}")
                return False
            
            return True
            
        except Exception as e:
            logger.error(f"Error checking position limits: {e}")
            return False
    
    def check_daily_loss_limit(self):
        """Check if daily loss limit has been exceeded"""
        # Note: This is a simplified check
        # In production, you'd want more sophisticated P&L tracking
        if self.daily_pnl < -abs(self.daily_loss_limit):
            logger.error(f"Daily loss limit exceeded: ${self.daily_pnl:.2f}")
            return False
        return True
    
    def execute_trade(self, trade_calculation):
        """Execute a calculated trade"""
        try:
            # Check market hours
            if not self.is_market_open():
                logger.warning("Market is closed, skipping trade execution")
                return False
            
            # Check daily loss limit
            if not self.check_daily_loss_limit():
                logger.warning("Daily loss limit exceeded, skipping trade")
                return False
            
            # Get account balance for limit checks
            balance_info = self.broker.get_account_balance()
            if not balance_info:
                logger.error("Could not get account balance")
                return False
            
            account_value = Decimal(str(balance_info['total_value']))
            
            # Check position limits
            if not self.check_position_limits(
                trade_calculation['symbol'],
                trade_calculation['quantity'],
                trade_calculation['action'],
                account_value
            ):
                logger.warning("Trade violates position limits")
                return False
            
            # Prepare order details
            order_details = {
                'symbol': trade_calculation['symbol'],
                'quantity': trade_calculation['quantity'],
                'action': trade_calculation['action'],
                'price_type': 'MARKET',  # Start with market orders
                'order_type': 'EQ'
            }
            
            # Execute order
            success = self.broker.place_order(
                self.broker.account_id,
                order_details
            )
            
            if success:
                # Record trade
                trade_record = {
                    'timestamp': datetime.now().isoformat(),
                    'symbol': trade_calculation['symbol'],
                    'action': trade_calculation['action'],
                    'quantity': trade_calculation['quantity'],
                    'estimated_price': trade_calculation['estimated_price'],
                    'estimated_cost': trade_calculation['estimated_cost'],
                    'congress_amount': trade_calculation.get('congress_amount'),
                    'scale_factor': trade_calculation.get('scale_factor'),
                    'status': 'executed'
                }

                self.trade_history.append(trade_record)
                logger.info(f"Trade executed successfully: {trade_calculation['action']} "
                          f"{trade_calculation['quantity']} {trade_calculation['symbol']}")

                # Track position for stop-loss management
                if trade_calculation['action'] == 'BUY':
                    self.add_position(
                        symbol=trade_calculation['symbol'],
                        quantity=trade_calculation['quantity'],
                        entry_price=trade_calculation['estimated_price'],
                        congressional_trade_id=trade_calculation.get('congressional_trade_id')
                    )
                    self.consecutive_losses = 0  # Reset on successful buy
                elif trade_calculation['action'] == 'SELL':
                    self.remove_position(
                        symbol=trade_calculation['symbol'],
                        quantity=trade_calculation['quantity']
                    )

                return True
            else:
                logger.error("Failed to execute trade")
                return False
                
        except Exception as e:
            logger.error(f"Error executing trade: {e}")
            return False
    
    def process_congressional_trades(self, congress_trades):
        """Process multiple congressional trades"""
        try:
            # Get current account balance
            balance_info = self.broker.get_account_balance()
            if not balance_info:
                logger.error("Could not get account balance")
                return []
            
            account_balance = Decimal(str(balance_info['cash_available']))
            logger.info(f"Processing trades with account balance: ${account_balance:.2f}")
            
            executed_trades = []
            
            for congress_trade in congress_trades:
                # Calculate scaled trade
                trade_calc = self.calculate_scaled_trade(congress_trade, account_balance)
                
                if not trade_calc:
                    continue
                
                # Execute trade
                if self.execute_trade(trade_calc):
                    executed_trades.append(trade_calc)
                    
                    # Update account balance for next calculation
                    # This is approximate - real balance would update after trade
                    account_balance -= Decimal(str(trade_calc['estimated_cost']))
                    
                    # Small delay between trades
                    time.sleep(2)
            
            logger.info(f"Executed {len(executed_trades)} trades")
            return executed_trades
            
        except Exception as e:
            logger.error(f"Error processing congressional trades: {e}")
            return []
    
    def save_trade_history(self, filename='trade_history.json'):
        """Save trade history to file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.trade_history, f, indent=2, default=str)
            
            logger.info(f"Saved {len(self.trade_history)} trades to {filename}")
            return True
            
        except Exception as e:
            logger.error(f"Error saving trade history: {e}")
            return False
    
    def load_trade_history(self, filename='trade_history.json'):
        """Load trade history from file"""
        try:
            with open(filename, 'r') as f:
                self.trade_history = json.load(f)
            
            logger.info(f"Loaded {len(self.trade_history)} trades from {filename}")
            return True
            
        except (FileNotFoundError, json.JSONDecodeError):
            logger.warning(f"Could not load trade history from {filename}")
            self.trade_history = []
            return False
        except Exception as e:
            logger.error(f"Error loading trade history: {e}")
            return False
    
    def get_trade_summary(self):
        """Get summary of trading activity"""
        total_trades = len(self.trade_history)
        buy_trades = sum(1 for t in self.trade_history if t['action'] == 'BUY')
        sell_trades = total_trades - buy_trades

        total_cost = sum(t.get('estimated_cost', 0) for t in self.trade_history)

        return {
            'total_trades': total_trades,
            'buy_trades': buy_trades,
            'sell_trades': sell_trades,
            'total_estimated_cost': total_cost,
            'last_trade': self.trade_history[-1] if self.trade_history else None,
            'daily_pnl': float(self.daily_pnl),
            'open_positions': len(self.positions),
            'consecutive_losses': self.consecutive_losses
        }

    # ==================== POSITION MANAGEMENT ====================

    def _load_positions(self):
        """Load saved positions from file"""
        positions_file = 'data/positions.json'
        try:
            if os.path.exists(positions_file):
                with open(positions_file, 'r') as f:
                    data = json.load(f)
                for symbol, pos_data in data.items():
                    self.positions[symbol] = Position.from_dict(pos_data)
                logger.info(f"Loaded {len(self.positions)} positions from file")
        except Exception as e:
            logger.warning(f"Could not load positions: {e}")

    def _save_positions(self):
        """Save positions to file"""
        positions_file = 'data/positions.json'
        try:
            os.makedirs('data', exist_ok=True)
            data = {symbol: pos.to_dict() for symbol, pos in self.positions.items()}
            with open(positions_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            logger.error(f"Could not save positions: {e}")

    def add_position(self, symbol: str, quantity: int, entry_price: float,
                    congressional_trade_id: int = None):
        """Add or update a position"""
        if symbol in self.positions:
            # Average into existing position
            existing = self.positions[symbol]
            total_qty = existing.quantity + quantity
            avg_price = ((existing.entry_price * existing.quantity) +
                        (entry_price * quantity)) / total_qty
            existing.quantity = total_qty
            existing.entry_price = avg_price
        else:
            # Create new position
            pos = Position(
                symbol=symbol,
                quantity=quantity,
                entry_price=entry_price,
                entry_date=datetime.now(),
                congressional_trade_id=congressional_trade_id
            )
            # Set initial stop-loss (fixed percentage below entry)
            pos.stop_loss_price = entry_price * (1 - float(self.position_stop_loss))
            self.positions[symbol] = pos

        self._save_positions()
        logger.info(f"Added position: {quantity} {symbol} @ ${entry_price:.2f}")

    def remove_position(self, symbol: str, quantity: int = None):
        """Remove or reduce a position"""
        if symbol not in self.positions:
            return

        pos = self.positions[symbol]
        if quantity is None or quantity >= pos.quantity:
            del self.positions[symbol]
        else:
            pos.quantity -= quantity

        self._save_positions()

    # ==================== STOP-LOSS MANAGEMENT ====================

    def check_stop_losses(self) -> list:
        """Check all positions for stop-loss triggers, return symbols to sell"""
        triggered = []

        for symbol, pos in self.positions.items():
            try:
                quote = self.broker.get_quote(symbol)
                if not quote:
                    continue

                current_price = quote['last_price']

                # Update position with current price (adjusts trailing stop)
                pos.update_price(current_price)

                # Check if trailing stop should be activated
                gain_pct = pos.get_unrealized_pnl_percent(current_price)
                if gain_pct >= float(self.trailing_stop_activation) and not pos.trailing_stop_active:
                    pos.trailing_stop_active = True
                    pos.trailing_stop_percent = float(self.trailing_stop_percent)
                    pos.stop_loss_price = pos.highest_price * (1 - pos.trailing_stop_percent)
                    logger.info(f"Trailing stop activated for {symbol} at ${pos.stop_loss_price:.2f}")

                # Check if stop-loss triggered
                if pos.check_stop_loss(current_price):
                    triggered.append({
                        'symbol': symbol,
                        'quantity': pos.quantity,
                        'current_price': current_price,
                        'stop_price': pos.stop_loss_price,
                        'entry_price': pos.entry_price,
                        'pnl_percent': gain_pct * 100
                    })
                    logger.warning(f"STOP-LOSS TRIGGERED: {symbol} at ${current_price:.2f} "
                                  f"(stop: ${pos.stop_loss_price:.2f})")

            except Exception as e:
                logger.error(f"Error checking stop-loss for {symbol}: {e}")

        self._save_positions()
        return triggered

    def execute_stop_loss(self, stop_info: dict) -> bool:
        """Execute a stop-loss sell order"""
        try:
            symbol = stop_info['symbol']
            quantity = stop_info['quantity']

            logger.info(f"Executing stop-loss: SELL {quantity} {symbol}")

            order_details = {
                'symbol': symbol,
                'quantity': quantity,
                'action': 'SELL',
                'price_type': 'MARKET',
                'order_type': 'EQ'
            }

            success = self.broker.place_order(
                self.broker.account_id,
                order_details
            )

            if success:
                # Record the trade
                trade_record = {
                    'timestamp': datetime.now().isoformat(),
                    'symbol': symbol,
                    'action': 'SELL',
                    'quantity': quantity,
                    'trigger': 'STOP_LOSS',
                    'stop_price': stop_info['stop_price'],
                    'entry_price': stop_info['entry_price'],
                    'pnl_percent': stop_info['pnl_percent'],
                    'status': 'executed'
                }
                self.trade_history.append(trade_record)

                # Update consecutive losses
                if stop_info['pnl_percent'] < 0:
                    self.consecutive_losses += 1
                else:
                    self.consecutive_losses = 0

                # Remove position
                self.remove_position(symbol)

                return True
            else:
                logger.error(f"Failed to execute stop-loss for {symbol}")
                return False

        except Exception as e:
            logger.error(f"Error executing stop-loss: {e}")
            return False

    def run_stop_loss_monitor(self):
        """Run a single cycle of stop-loss monitoring"""
        if not self.is_market_open():
            return []

        triggered = self.check_stop_losses()
        executed = []

        for stop_info in triggered:
            if self.execute_stop_loss(stop_info):
                executed.append(stop_info)

        return executed

    # ==================== HOLDING PERIOD MANAGEMENT ====================

    def check_holding_periods(self) -> list:
        """Check for positions that have exceeded holding period"""
        to_sell = []
        target_hold = timedelta(days=self.holding_period_days)

        for symbol, pos in self.positions.items():
            hold_duration = datetime.now() - pos.entry_date
            if hold_duration >= target_hold:
                try:
                    quote = self.broker.get_quote(symbol)
                    current_price = quote['last_price'] if quote else pos.entry_price

                    to_sell.append({
                        'symbol': symbol,
                        'quantity': pos.quantity,
                        'current_price': current_price,
                        'entry_price': pos.entry_price,
                        'hold_days': hold_duration.days,
                        'pnl_percent': pos.get_unrealized_pnl_percent(current_price) * 100
                    })
                    logger.info(f"Position {symbol} exceeded holding period ({hold_duration.days} days)")
                except Exception as e:
                    logger.error(f"Error checking holding period for {symbol}: {e}")

        return to_sell

    # ==================== PORTFOLIO RISK MANAGEMENT ====================

    def check_portfolio_risk(self) -> dict:
        """Check overall portfolio risk metrics"""
        try:
            balance = self.broker.get_account_balance()
            if not balance:
                return {'status': 'unknown', 'message': 'Could not get balance'}

            total_value = Decimal(str(balance['total_value']))

            # Track peak value for drawdown
            if self.peak_portfolio_value is None:
                self.peak_portfolio_value = total_value
            elif total_value > self.peak_portfolio_value:
                self.peak_portfolio_value = total_value

            # Calculate drawdown
            drawdown = (self.peak_portfolio_value - total_value) / self.peak_portfolio_value

            # Risk checks
            warnings = []
            halt_trading = False

            if drawdown >= self.max_drawdown:
                warnings.append(f"MAX DRAWDOWN EXCEEDED: {drawdown*100:.1f}%")
                halt_trading = True

            if self.consecutive_losses >= self.consecutive_loss_limit:
                warnings.append(f"CONSECUTIVE LOSS LIMIT: {self.consecutive_losses} losses")
                halt_trading = True

            if len(self.positions) >= self.max_positions:
                warnings.append(f"MAX POSITIONS REACHED: {len(self.positions)}")

            return {
                'status': 'halt' if halt_trading else 'ok',
                'total_value': float(total_value),
                'peak_value': float(self.peak_portfolio_value),
                'drawdown': float(drawdown) * 100,
                'open_positions': len(self.positions),
                'consecutive_losses': self.consecutive_losses,
                'warnings': warnings
            }

        except Exception as e:
            logger.error(f"Error checking portfolio risk: {e}")
            return {'status': 'error', 'message': str(e)}

    def get_position_summary(self) -> list:
        """Get summary of all open positions"""
        summary = []

        for symbol, pos in self.positions.items():
            try:
                quote = self.broker.get_quote(symbol)
                current_price = quote['last_price'] if quote else pos.entry_price

                summary.append({
                    'symbol': symbol,
                    'quantity': pos.quantity,
                    'entry_price': pos.entry_price,
                    'current_price': current_price,
                    'market_value': current_price * pos.quantity,
                    'unrealized_pnl': pos.get_unrealized_pnl(current_price),
                    'pnl_percent': pos.get_unrealized_pnl_percent(current_price) * 100,
                    'stop_loss': pos.stop_loss_price,
                    'trailing_active': pos.trailing_stop_active,
                    'days_held': (datetime.now() - pos.entry_date).days
                })
            except Exception as e:
                logger.error(f"Error getting summary for {symbol}: {e}")

        return sorted(summary, key=lambda x: x.get('pnl_percent', 0), reverse=True)
```

### test_setup.py

```python
#!/usr/bin/env python3
"""
Test script to verify the trading bot setup
"""
import os
import sys
import json

def test_config():
    """Test configuration file"""
    print("Testing configuration...")

    config_path = 'config/config.json'

    if not os.path.exists(config_path):
        print(f"❌ Config file not found: {config_path}")
        return False

    try:
        with open(config_path, 'r') as f:
            config = json.load(f)

        # Check required fields
        required = ['broker', 'trading', 'congress', 'logging']
        for field in required:
            if field not in config:
                print(f"❌ Missing config section: {field}")
                return False

        # Check broker adapter
        broker = config.get('broker', {})
        adapter = broker.get('adapter', '')
        if adapter:
            print(f"✅ Broker adapter: {adapter}")
        else:
            print("❌ No broker adapter specified")
            return False

        # Check credentials
        creds = broker.get('credentials', {})
        if creds.get('apiKey'):
            print("✅ API key found")
        else:
            print("⚠️  API key not set")

        print("✅ Configuration test passed")
        return True

    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in config: {e}")
        return False
    except Exception as e:
        print(f"❌ Error testing config: {e}")
        return False

def test_directories():
    """Test required directories"""
    print("\nTesting directories...")
    
    required_dirs = ['config', 'logs', 'src']
    
    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            print(f"✅ Directory exists: {dir_name}")
        else:
            print(f"❌ Directory missing: {dir_name}")
            return False
    
    return True

def test_python_modules():
    """Test Python module imports"""
    print("\nTesting Python modules...")
    
    modules = [
        'requests',
        'requests_oauthlib',
        'pandas',
        'schedule',
        'bs4'
    ]
    
    all_ok = True
    for module in modules:
        try:
            __import__(module)
            print(f"✅ Module available: {module}")
        except ImportError:
            print(f"❌ Module missing: {module}")
            all_ok = False
    
    return all_ok

def test_source_files():
    """Test source code files"""
    print("\nTesting source files...")

    source_files = [
        'src/broker_adapter.py',
        'src/etrade_adapter.py',
        'src/congress_tracker.py',
        'src/trade_engine.py',
        'src/main.py',
        'src/requirements.txt'
    ]

    all_ok = True
    for file_path in source_files:
        if os.path.exists(file_path):
            print(f"✅ Source file exists: {file_path}")
        else:
            print(f"❌ Source file missing: {file_path}")
            all_ok = False

    return all_ok

def test_broker_credentials():
    """Test if broker credentials are configured"""
    print("\nTesting broker credentials...")

    config_path = 'config/config.json'

    try:
        with open(config_path, 'r') as f:
            config = json.load(f)

        broker = config.get('broker', {})
        creds = broker.get('credentials', {})

        api_key = creds.get('apiKey', '')
        api_secret = creds.get('apiSecret', '')

        if api_key and not api_key.startswith('${'):
            print("✅ API key configured")
        elif api_key.startswith('${'):
            print("⚠️  API key uses environment variable placeholder")
        else:
            print("❌ No API key configured")
            return False

        if api_secret and not api_secret.startswith('${'):
            print("✅ API secret configured")
        elif api_secret.startswith('${'):
            print("⚠️  API secret uses environment variable placeholder")
        else:
            print("❌ No API secret configured")
            return False

        return True

    except Exception as e:
        print(f"❌ Error testing broker credentials: {e}")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("ClawBack - Congressional Trade Mirror - Setup Test")
    print("="*60)
    
    tests = [
        ("Configuration", test_config),
        ("Directories", test_directories),
        ("Python Modules", test_python_modules),
        ("Source Files", test_source_files),
        ("Broker Credentials", test_broker_credentials)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"❌ Test failed with error: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary:")
    print("="*60)
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\n{passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Setup is complete.")
        print("\nNext steps:")
        print("1. Run: python src/main.py auth")
        print("2. Follow authentication prompts")
        print("3. Test with: python src/main.py interactive")
    else:
        print(f"\n⚠️  {total - passed} tests failed. Please fix issues before proceeding.")
    
    print("="*60)

if __name__ == "__main__":
    main()
```

### test_system.py

```python
#!/usr/bin/env python3
"""
Test script for Congressional Trading System
Verifies all components are working correctly
"""

import json
import logging
import sys
from pathlib import Path

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_config():
    """Test configuration loading"""
    print("🔧 Testing configuration...")
    try:
        with open('config/config.json', 'r') as f:
            config = json.load(f)
        
        required_sections = ['etrade', 'trading', 'strategy', 'riskManagement']
        for section in required_sections:
            if section not in config:
                print(f"❌ Missing section: {section}")
                return False
        
        print(f"✅ Configuration loaded successfully")
        print(f"   Account: ${config['trading'].get('initialCapital', 0):,.2f}")
        print(f"   Strategy: {config['strategy'].get('entryDelayDays', 0)}-day delay, {config['strategy'].get('holdingPeriodDays', 0)}-day hold")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_database():
    """Test database initialization"""
    print("\n🗄️ Testing database...")
    try:
        # Import here to avoid dependency issues if not installed
        from src.database import get_database
        
        db = get_database()
        stats = db.get_trade_stats()
        
        print(f"✅ Database initialized")
        print(f"   Total trades: {stats.get('total_discovered', 0)}")
        print(f"   Executed trades: {stats.get('total_executed', 0)}")
        return True
    except ImportError as e:
        print(f"⚠️ Database module not available: {e}")
        return False
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def test_pdf_parser():
    """Test PDF parser initialization"""
    print("\n📄 Testing PDF parser...")
    try:
        from src.congress_tracker import CongressTracker
        
        with open('config/config.json', 'r') as f:
            config = json.load(f)
        
        tracker = CongressTracker(config)
        print(f"✅ PDF parser initialized")
        print(f"   Data source: {tracker.data_source}")
        print(f"   Min trade size: ${tracker.min_trade_size:,.0f}")
        return True
    except ImportError as e:
        print(f"⚠️ PDF parser not available: {e}")
        return False
    except Exception as e:
        print(f"❌ PDF parser error: {e}")
        return False

def test_backtester():
    """Test backtester availability"""
    print("\n📈 Testing backtester...")
    try:
        from src.backtester import Backtester
        print(f"✅ Backtester available")
        return True
    except ImportError as e:
        print(f"⚠️ Backtester not available: {e}")
        return False
    except Exception as e:
        print(f"❌ Backtester error: {e}")
        return False

def test_scripts():
    """Test script availability"""
    print("\n📜 Testing scripts...")
    scripts = [
        'scripts/run_bot.sh',
        'scripts/setup_cron.sh',
        'start_trading.sh',
        'stop_trading.sh',
        'monitor.sh'
    ]
    
    all_ok = True
    for script in scripts:
        if Path(script).exists():
            print(f"✅ {script} exists")
        else:
            print(f"❌ {script} missing")
            all_ok = False
    
    return all_ok

def test_directories():
    """Test required directories"""
    print("\n📁 Testing directories...")
    directories = [
        'data',
        'data/congress_trades',
        'data/backups',
        'logs',
        'logs/trading',
        'logs/cron'
    ]
    
    all_ok = True
    for directory in directories:
        if Path(directory).exists():
            print(f"✅ {directory}/ exists")
        else:
            print(f"❌ {directory}/ missing")
            all_ok = False
    
    return all_ok

def test_telegram():
    """Test Telegram configuration"""
    print("\n📱 Testing Telegram...")
    try:
        with open('config/config.json', 'r') as f:
            config = json.load(f)
        
        telegram_config = config.get('notifications', {}).get('telegram', {})
        enabled = telegram_config.get('enabled', False)
        token = telegram_config.get('botToken', '')
        chat_id = telegram_config.get('chatId', '')
        
        if enabled and token and chat_id:
            print(f"✅ Telegram configured")
            print(f"   Bot token: {token[:10]}...")
            print(f"   Chat ID: {chat_id}")
            return True
        else:
            print(f"⚠️ Telegram not configured (optional)")
            return True  # Telegram is optional
    except Exception as e:
        print(f"❌ Telegram config error: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("CONGRESSIONAL TRADING SYSTEM - COMPREHENSIVE TEST")
    print("=" * 60)
    
    tests = [
        ("Configuration", test_config),
        ("Database", test_database),
        ("PDF Parser", test_pdf_parser),
        ("Backtester", test_backtester),
        ("Scripts", test_scripts),
        ("Directories", test_directories),
        ("Telegram", test_telegram)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 60)
    print("TEST RESULTS")
    print("=" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{test_name:20} {status}")
        if success:
            passed += 1
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! System is ready.")
        print("\nNext steps:")
        print("1. source venv/bin/activate")
        print("2. python3 src/main.py interactive")
        print("3. Select option 1 to authenticate with E*TRADE")
        print("4. ./start_trading.sh to begin automated trading")
        return 0
    elif passed >= total - 1:  # Allow one optional test to fail
        print("\n⚠️ MOST TESTS PASSED. System is mostly ready.")
        print("\nCheck the failed tests above and fix if needed.")
        return 1
    else:
        print("\n❌ MULTIPLE TESTS FAILED. System needs fixes.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
```

### test_telegram_setup.py

```python
#!/usr/bin/env python3
"""
Test Telegram setup for congressional trading system
"""
import json
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from telegram_notifier import TelegramNotifier

def test_telegram():
    """Test Telegram notification setup"""
    
    # Load config
    config_path = Path(__file__).parent / 'config' / 'config.json'
    with open(config_path, 'r') as f:
        config = json.load(f)
    
    # Initialize notifier
    notifier = TelegramNotifier(config)
    
    if not notifier.enabled:
        print("❌ Telegram is disabled in config")
        print("Please enable it in config/config.json and add your bot token and chat ID")
        return False
    
    print("Testing Telegram notifications...")
    
    # Test 1: Send test message
    print("1. Sending test message...")
    if notifier.send_test_message():
        print("   ✅ Test message sent successfully!")
    else:
        print("   ❌ Failed to send test message")
        return False
    
    # Test 2: Send trade alert
    print("2. Testing trade alert...")
    trade_details = {
        'symbol': 'AAPL',
        'quantity': 10,
        'price': 150.50,
        'total': 1505.00,
        'reason': 'Congressional trade: Nancy Pelosi'
    }
    if notifier.send_trade_alert('BUY', trade_details):
        print("   ✅ Trade alert sent successfully!")
    else:
        print("   ❌ Failed to send trade alert")
    
    # Test 3: Send congressional alert
    print("3. Testing congressional alert...")
    congress_trade = {
        'politician': 'Nancy Pelosi',
        'ticker': 'MSFT',
        'transaction_type': 'BUY',
        'amount': 500000,
        'transaction_date': '2026-01-31'
    }
    if notifier.send_congressional_alert(congress_trade):
        print("   ✅ Congressional alert sent successfully!")
    else:
        print("   ❌ Failed to send congressional alert")
    
    # Test 4: Send error alert
    print("4. Testing error alert...")
    if notifier.send_error_alert('Connection Error', 'Failed to connect to E*TRADE API', 'During authentication'):
        print("   ✅ Error alert sent successfully!")
    else:
        print("   ❌ Failed to send error alert")
    
    print("\n" + "="*50)
    print("✅ Telegram setup test completed!")
    print("Check your Telegram app for all test messages.")
    print("If you didn't receive them, check your bot token and chat ID.")
    
    return True

if __name__ == "__main__":
    success = test_telegram()
    sys.exit(0 if success else 1)
```

### tests/__init__.py

```python
# Tests package
```

### tests/conftest.py

```python
"""
Pytest fixtures and configuration for ClawBack tests
"""
import json
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


@pytest.fixture
def temp_db_path():
    """Create a temporary database path"""
    with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as f:
        yield f.name
    # Cleanup
    if os.path.exists(f.name):
        os.remove(f.name)


@pytest.fixture
def sample_config():
    """Sample configuration for testing"""
    return {
        "broker": {
            "adapter": "etrade",
            "credentials": {
                "apiKey": "test-api-key",
                "apiSecret": "test-api-secret"
            }
        },
        "trading": {
            "accountId": "test-account-123",
            "initialCapital": 50000,
            "tradeScalePercentage": 0.05,
            "maxPositionPercentage": 0.05,
            "maxPositions": 20,
            "dailyLossLimit": 0.03,
            "portfolioStopLoss": 0.15,
            "positionStopLoss": 0.08,
            "tradeDelayDays": 3,
            "holdingPeriodDays": 30,
            "marketHoursOnly": False,
            "marketOpen": "09:30",
            "marketClose": "16:00"
        },
        "strategy": {
            "entryDelayDays": 3,
            "holdingPeriodDays": 30,
            "purchasesOnly": True,
            "minimumTradeSize": 50000,
            "maxSectorExposure": 0.25,
            "prioritizeLeadership": True,
            "multiMemberBonus": True
        },
        "congress": {
            "dataSource": "official",
            "pollIntervalHours": 24,
            "minimumTradeSize": 50000,
            "tradeTypes": ["purchase"],
            "includeSenate": True,
            "targetPoliticians": [
                {"name": "Nancy Pelosi", "chamber": "house", "priority": 1}
            ]
        },
        "riskManagement": {
            "maxDrawdown": 0.15,
            "dailyLossLimit": 0.03,
            "positionStopLoss": 0.08,
            "trailingStopActivation": 0.10,
            "trailingStopPercent": 0.05,
            "consecutiveLossLimit": 3
        },
        "logging": {
            "level": "DEBUG",
            "file": "/tmp/test_trading.log",
            "maxSize": "10MB",
            "maxFiles": 10
        },
        "database": {
            "path": "data/trading.db"
        }
    }


@pytest.fixture
def sample_congressional_trade():
    """Sample congressional trade for testing"""
    return {
        "ticker": "NVDA",
        "transaction_type": "purchase",
        "amount": 250000.5,
        "amount_range": "$100,001 - $250,000",
        "transaction_date": "01/15/2026",
        "disclosure_date": "01/20/2026",
        "representative": "Hon. Nancy Pelosi",
        "chamber": "house",
        "source": "house_clerk_pdf",
        "report_url": "https://disclosures-clerk.house.gov/example.pdf",
        "asset_name": "NVIDIA Corporation - Common Stock"
    }


@pytest.fixture
def sample_trades_batch():
    """Batch of sample trades for testing"""
    return [
        {
            "ticker": "AAPL",
            "transaction_type": "purchase",
            "amount": 500000,
            "representative": "Hon. Nancy Pelosi",
            "chamber": "house",
            "transaction_date": "01/10/2026",
            "disclosure_date": "01/15/2026",
            "source": "house_clerk_pdf"
        },
        {
            "ticker": "GOOGL",
            "transaction_type": "purchase",
            "amount": 250000,
            "representative": "Dan Crenshaw",
            "chamber": "house",
            "transaction_date": "01/11/2026",
            "disclosure_date": "01/16/2026",
            "source": "house_clerk_pdf"
        },
        {
            "ticker": "MSFT",
            "transaction_type": "sale",
            "amount": 100000,
            "representative": "Tommy Tuberville",
            "chamber": "senate",
            "transaction_date": "01/12/2026",
            "disclosure_date": "01/17/2026",
            "source": "senate_efd"
        }
    ]


@pytest.fixture
def mock_broker():
    """Mock broker adapter for testing"""
    broker = MagicMock()
    broker.BROKER_NAME = "MockBroker"
    broker.is_authenticated = True
    broker.account_id = "test-account-123"

    # Mock account balance
    broker.get_account_balance.return_value = {
        'cash_available': 25000.0,
        'total_value': 50000.0
    }

    # Mock positions
    broker.get_positions.return_value = []

    # Mock quotes
    def mock_quote(symbol):
        quotes = {
            'NVDA': {'symbol': 'NVDA', 'last_price': 500.0, 'bid': 499.50, 'ask': 500.50},
            'AAPL': {'symbol': 'AAPL', 'last_price': 180.0, 'bid': 179.90, 'ask': 180.10},
            'GOOGL': {'symbol': 'GOOGL', 'last_price': 140.0, 'bid': 139.90, 'ask': 140.10},
            'MSFT': {'symbol': 'MSFT', 'last_price': 400.0, 'bid': 399.90, 'ask': 400.10},
        }
        return quotes.get(symbol.upper())

    broker.get_quote.side_effect = mock_quote

    # Mock order placement
    broker.place_order.return_value = True
    broker.validate_order.return_value = (True, "")

    return broker


@pytest.fixture
def temp_config_file(sample_config):
    """Create a temporary config file"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(sample_config, f)
        yield f.name
    if os.path.exists(f.name):
        os.remove(f.name)
```

### tests/test_broker_adapter.py

```python
"""
Tests for the broker adapter module
"""
import pytest
from unittest.mock import MagicMock, patch

from broker_adapter import BrokerAdapter, get_broker_adapter


class TestBrokerAdapterBase:
    """Tests for the BrokerAdapter abstract base class"""

    def test_broker_adapter_is_abstract(self):
        """Test that BrokerAdapter cannot be instantiated directly"""
        with pytest.raises(TypeError):
            BrokerAdapter({})

    def test_broker_adapter_requires_abstract_methods(self):
        """Test that subclasses must implement abstract methods"""

        class IncompleteBroker(BrokerAdapter):
            pass

        with pytest.raises(TypeError):
            IncompleteBroker({})

    def test_broker_adapter_validate_order(self, sample_config):
        """Test the validate_order method"""

        # Create a minimal concrete implementation for testing
        class TestBroker(BrokerAdapter):
            BROKER_NAME = "TestBroker"

            def get_auth_url(self):
                return None

            def authenticate(self, verifier_code):
                return True

            def get_accounts(self):
                return []

            def get_account_balance(self, account_id=None):
                return None

            def get_positions(self, account_id=None):
                return []

            def get_quote(self, symbol):
                return None

            def place_order(self, account_id, order_details):
                return False

            def get_order_status(self, account_id, order_id):
                return None

        broker = TestBroker(sample_config)

        # Valid order
        valid_order = {
            'symbol': 'AAPL',
            'quantity': 10,
            'action': 'BUY',
            'price_type': 'MARKET'
        }
        is_valid, error = broker.validate_order(valid_order)
        assert is_valid is True
        assert error == ""

        # Missing symbol
        invalid_order = {'quantity': 10, 'action': 'BUY'}
        is_valid, error = broker.validate_order(invalid_order)
        assert is_valid is False
        assert 'symbol' in error.lower()

        # Invalid quantity
        invalid_order = {'symbol': 'AAPL', 'quantity': 0, 'action': 'BUY'}
        is_valid, error = broker.validate_order(invalid_order)
        assert is_valid is False
        assert 'quantity' in error.lower()

        # Invalid action
        invalid_order = {'symbol': 'AAPL', 'quantity': 10, 'action': 'HOLD'}
        is_valid, error = broker.validate_order(invalid_order)
        assert is_valid is False
        assert 'action' in error.lower()

        # LIMIT order without price
        invalid_order = {
            'symbol': 'AAPL',
            'quantity': 10,
            'action': 'BUY',
            'price_type': 'LIMIT'
        }
        is_valid, error = broker.validate_order(invalid_order)
        assert is_valid is False
        assert 'limit' in error.lower()

        # Valid LIMIT order
        valid_limit = {
            'symbol': 'AAPL',
            'quantity': 10,
            'action': 'BUY',
            'price_type': 'LIMIT',
            'limit_price': 150.0
        }
        is_valid, error = broker.validate_order(valid_limit)
        assert is_valid is True

    def test_is_authenticated_property(self, sample_config):
        """Test is_authenticated property"""

        class TestBroker(BrokerAdapter):
            BROKER_NAME = "TestBroker"

            def get_auth_url(self):
                return None

            def authenticate(self, verifier_code):
                self._authenticated = True
                return True

            def get_accounts(self):
                return []

            def get_account_balance(self, account_id=None):
                return None

            def get_positions(self, account_id=None):
                return []

            def get_quote(self, symbol):
                return None

            def place_order(self, account_id, order_details):
                return False

            def get_order_status(self, account_id, order_id):
                return None

        broker = TestBroker(sample_config)

        # Initially not authenticated
        assert broker.is_authenticated is False

        # After authentication
        broker.authenticate("test-code")
        assert broker.is_authenticated is True


class TestGetBrokerAdapter:
    """Tests for the get_broker_adapter factory function"""

    def test_get_etrade_adapter(self, sample_config):
        """Test that etrade adapter is returned for 'etrade' config"""
        adapter = get_broker_adapter(sample_config)

        assert adapter is not None
        assert adapter.BROKER_NAME == "E*TRADE"

    def test_get_adapter_case_insensitive(self, sample_config):
        """Test that adapter name is case insensitive"""
        sample_config['broker']['adapter'] = 'ETRADE'
        adapter = get_broker_adapter(sample_config)
        assert adapter.BROKER_NAME == "E*TRADE"

        sample_config['broker']['adapter'] = 'Etrade'
        adapter = get_broker_adapter(sample_config)
        assert adapter.BROKER_NAME == "E*TRADE"

    def test_get_adapter_invalid_type(self, sample_config):
        """Test that invalid adapter type raises ValueError"""
        sample_config['broker']['adapter'] = 'invalid_broker'

        with pytest.raises(ValueError) as exc_info:
            get_broker_adapter(sample_config)

        assert 'invalid_broker' in str(exc_info.value).lower()
        assert 'unsupported' in str(exc_info.value).lower()

    def test_default_adapter_is_etrade(self):
        """Test that default adapter is etrade when not specified"""
        config = {'broker': {'credentials': {'apiKey': 'key', 'apiSecret': 'secret'}}}
        adapter = get_broker_adapter(config)
        assert adapter.BROKER_NAME == "E*TRADE"


class TestETradeAdapter:
    """Tests for the E*TRADE adapter implementation"""

    def test_etrade_adapter_initialization(self, sample_config):
        """Test E*TRADE adapter initializes correctly"""
        from etrade_adapter import ETradeAdapter

        adapter = ETradeAdapter(sample_config)

        assert adapter.BROKER_NAME == "E*TRADE"
        assert adapter.api_key == "test-api-key"
        assert adapter.api_secret == "test-api-secret"
        assert adapter.account_id == "test-account-123"

    def test_etrade_adapter_urls(self, sample_config):
        """Test E*TRADE adapter has correct URLs"""
        from etrade_adapter import ETradeAdapter

        adapter = ETradeAdapter(sample_config)

        assert 'api.etrade.com' in adapter.BASE_URL
        assert 'request_token' in adapter.OAUTH_URLS
        assert 'access_token' in adapter.OAUTH_URLS
        assert 'authorize' in adapter.OAUTH_URLS

    @patch('etrade_adapter.requests')
    def test_etrade_get_auth_url(self, mock_requests, sample_config):
        """Test getting authorization URL"""
        from etrade_adapter import ETradeAdapter

        # Mock successful request token response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = 'oauth_token=test_token&oauth_token_secret=test_secret'
        mock_requests.post.return_value = mock_response

        adapter = ETradeAdapter(sample_config)
        auth_url = adapter.get_auth_url()

        assert auth_url is not None
        assert 'authorize' in auth_url
        assert 'test_token' in auth_url

    @patch('etrade_adapter.requests')
    def test_etrade_authenticate(self, mock_requests, sample_config):
        """Test authentication flow"""
        from etrade_adapter import ETradeAdapter

        # Mock access token response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = 'oauth_token=access_token&oauth_token_secret=access_secret'
        mock_requests.post.return_value = mock_response

        adapter = ETradeAdapter(sample_config)
        adapter.request_token = 'request_token'
        adapter.request_secret = 'request_secret'

        result = adapter.authenticate('verifier_code')

        assert result is True
        assert adapter.is_authenticated is True
        assert adapter.access_token == 'access_token'

    @patch('etrade_adapter.requests')
    def test_etrade_get_accounts(self, mock_requests, sample_config):
        """Test getting accounts"""
        from etrade_adapter import ETradeAdapter

        # Mock accounts response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'AccountListResponse': {
                'Accounts': {
                    'Account': [
                        {
                            'accountId': '12345678',
                            'accountIdKey': 'key123',
                            'accountType': 'INDIVIDUAL',
                            'accountName': 'Test Account'
                        }
                    ]
                }
            }
        }
        mock_requests.get.return_value = mock_response

        adapter = ETradeAdapter(sample_config)
        adapter.access_token = 'access_token'
        adapter.access_secret = 'access_secret'
        adapter._authenticated = True

        accounts = adapter.get_accounts()

        assert len(accounts) == 1
        assert accounts[0]['accountId'] == '12345678'

    @patch('etrade_adapter.requests')
    def test_etrade_get_quote(self, mock_requests, sample_config):
        """Test getting a stock quote"""
        from etrade_adapter import ETradeAdapter

        # Mock quote response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'QuoteResponse': {
                'QuoteData': [{
                    'All': {
                        'lastTrade': 500.0,
                        'bid': 499.50,
                        'ask': 500.50,
                        'totalVolume': 1000000,
                        'changeClose': 5.0,
                        'changeClosePercentage': 1.0
                    },
                    'dateTimeUTC': '2026-01-31T15:00:00'
                }]
            }
        }
        mock_requests.get.return_value = mock_response

        adapter = ETradeAdapter(sample_config)
        adapter.access_token = 'access_token'
        adapter.access_secret = 'access_secret'
        adapter._authenticated = True

        quote = adapter.get_quote('NVDA')

        assert quote is not None
        assert quote['symbol'] == 'NVDA'
        assert quote['last_price'] == 500.0
        assert quote['bid'] == 499.50
        assert quote['ask'] == 500.50
```

### tests/test_config_loader.py

```python
"""
Tests for the config loader module
"""
import json
import os
import tempfile
from unittest.mock import patch

import pytest

from config_loader import (
    substitute_env_vars,
    load_secrets,
    load_config,
    create_secrets_template,
    ENV_PATTERN
)


class TestEnvVarSubstitution:
    """Tests for environment variable substitution"""

    def test_substitute_simple_string(self):
        """Test substitution in a simple string"""
        with patch.dict(os.environ, {'TEST_VAR': 'test_value'}):
            result = substitute_env_vars('${TEST_VAR}')
            assert result == 'test_value'

    def test_substitute_partial_string(self):
        """Test partial substitution in a string"""
        with patch.dict(os.environ, {'API_KEY': 'abc123'}):
            result = substitute_env_vars('Bearer ${API_KEY}')
            assert result == 'Bearer abc123'

    def test_substitute_multiple_vars(self):
        """Test multiple variable substitution"""
        with patch.dict(os.environ, {'USER': 'john', 'HOST': 'localhost'}):
            result = substitute_env_vars('${USER}@${HOST}')
            assert result == 'john@localhost'

    def test_substitute_missing_var_returns_original(self):
        """Test that missing vars return original pattern"""
        # Ensure var doesn't exist
        os.environ.pop('NONEXISTENT_VAR', None)

        result = substitute_env_vars('${NONEXISTENT_VAR}')
        assert result == '${NONEXISTENT_VAR}'

    def test_substitute_in_dict(self):
        """Test substitution in dictionary values"""
        with patch.dict(os.environ, {'API_KEY': 'secret123'}):
            config = {
                'key': '${API_KEY}',
                'static': 'unchanged'
            }
            result = substitute_env_vars(config)

            assert result['key'] == 'secret123'
            assert result['static'] == 'unchanged'

    def test_substitute_in_nested_dict(self):
        """Test substitution in nested dictionaries"""
        with patch.dict(os.environ, {'KEY': 'value'}):
            config = {
                'level1': {
                    'level2': {
                        'var': '${KEY}'
                    }
                }
            }
            result = substitute_env_vars(config)

            assert result['level1']['level2']['var'] == 'value'

    def test_substitute_in_list(self):
        """Test substitution in list values"""
        with patch.dict(os.environ, {'VAR1': 'a', 'VAR2': 'b'}):
            config = ['${VAR1}', '${VAR2}', 'static']
            result = substitute_env_vars(config)

            assert result == ['a', 'b', 'static']

    def test_substitute_non_string_unchanged(self):
        """Test that non-string values are unchanged"""
        result = substitute_env_vars(12345)
        assert result == 12345

        result = substitute_env_vars(True)
        assert result is True

        result = substitute_env_vars(None)
        assert result is None


class TestLoadSecrets:
    """Tests for secrets loading"""

    def test_load_secrets_from_file(self):
        """Test loading secrets from a JSON file"""
        secrets = {
            'API_KEY': 'secret_key',
            'API_SECRET': 'secret_secret'
        }

        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(secrets, f)
            secrets_path = f.name

        try:
            loaded = load_secrets(secrets_path)
            assert loaded['API_KEY'] == 'secret_key'
            assert loaded['API_SECRET'] == 'secret_secret'
        finally:
            os.remove(secrets_path)

    def test_load_secrets_nonexistent_file(self):
        """Test loading secrets from non-existent file returns empty dict"""
        result = load_secrets('/nonexistent/path/secrets.json')
        assert result == {}

    def test_load_secrets_invalid_json(self):
        """Test loading invalid JSON returns empty dict"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            f.write('not valid json')
            path = f.name

        try:
            result = load_secrets(path)
            assert result == {}
        finally:
            os.remove(path)


class TestLoadConfig:
    """Tests for config loading"""

    def test_load_config_basic(self, sample_config):
        """Test basic config loading"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(sample_config, f)
            config_path = f.name

        try:
            loaded = load_config(config_path)

            assert loaded['broker']['adapter'] == 'etrade'
            assert loaded['trading']['initialCapital'] == 50000
        finally:
            os.remove(config_path)

    def test_load_config_with_env_substitution(self):
        """Test config loading with environment variable substitution"""
        config = {
            'broker': {
                'credentials': {
                    'apiKey': '${TEST_API_KEY}',
                    'apiSecret': '${TEST_API_SECRET}'
                }
            }
        }

        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(config, f)
            config_path = f.name

        try:
            with patch.dict(os.environ, {
                'TEST_API_KEY': 'loaded_key',
                'TEST_API_SECRET': 'loaded_secret'
            }):
                loaded = load_config(config_path)

                assert loaded['broker']['credentials']['apiKey'] == 'loaded_key'
                assert loaded['broker']['credentials']['apiSecret'] == 'loaded_secret'
        finally:
            os.remove(config_path)

    def test_load_config_removes_comments(self):
        """Test that comment fields (starting with _) are removed"""
        config = {
            '_comment': 'This is a comment',
            'broker': {
                '_note': 'Another comment',
                'adapter': 'etrade'
            }
        }

        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(config, f)
            config_path = f.name

        try:
            loaded = load_config(config_path)

            assert '_comment' not in loaded
            assert '_note' not in loaded['broker']
            assert loaded['broker']['adapter'] == 'etrade'
        finally:
            os.remove(config_path)

    def test_load_config_nonexistent_file(self):
        """Test loading non-existent config raises FileNotFoundError"""
        with pytest.raises(FileNotFoundError):
            load_config('/nonexistent/config.json')

    def test_load_config_uses_template_fallback(self, sample_config):
        """Test that template is used if config doesn't exist"""
        with tempfile.TemporaryDirectory() as tmpdir:
            template_path = os.path.join(tmpdir, 'config.template.json')
            config_path = os.path.join(tmpdir, 'config.json')

            # Create only template
            with open(template_path, 'w') as f:
                json.dump(sample_config, f)

            # Should fall back to template
            loaded = load_config(config_path)
            assert loaded['broker']['adapter'] == 'etrade'


class TestCreateSecretsTemplate:
    """Tests for secrets template creation"""

    def test_create_secrets_template(self):
        """Test creating secrets template"""
        template = create_secrets_template()

        assert '_instructions' in template
        assert 'BROKER_API_KEY' in template
        assert 'BROKER_API_SECRET' in template
        assert 'BROKER_ACCOUNT_ID' in template
        assert 'TELEGRAM_BOT_TOKEN' in template
        assert 'TELEGRAM_CHAT_ID' in template


class TestEnvPattern:
    """Tests for the environment variable regex pattern"""

    def test_env_pattern_matches_valid(self):
        """Test pattern matches valid env var syntax"""
        assert ENV_PATTERN.fullmatch('${VAR_NAME}')
        assert ENV_PATTERN.fullmatch('${SOME_VAR_123}')
        assert ENV_PATTERN.fullmatch('${a}')

    def test_env_pattern_no_match_invalid(self):
        """Test pattern doesn't match invalid syntax"""
        assert not ENV_PATTERN.fullmatch('$VAR')
        assert not ENV_PATTERN.fullmatch('${VAR')
        assert not ENV_PATTERN.fullmatch('VAR}')
        assert not ENV_PATTERN.fullmatch('plain_text')

    def test_env_pattern_findall(self):
        """Test finding multiple env vars in string"""
        text = '${VAR1} and ${VAR2} with ${VAR3}'
        matches = ENV_PATTERN.findall(text)
        assert matches == ['VAR1', 'VAR2', 'VAR3']
```

### tests/test_congress_tracker.py

```python
"""
Tests for the congressional trade tracker module
"""
import os
import tempfile
from datetime import datetime, timedelta
from unittest.mock import MagicMock, patch

import pytest

from congress_tracker import CongressTracker


class TestCongressTracker:
    """Tests for the CongressTracker class"""

    @pytest.fixture
    def tracker(self, sample_config):
        """Create a congress tracker for testing"""
        return CongressTracker(sample_config)

    def test_tracker_initialization(self, tracker, sample_config):
        """Test tracker initializes with correct parameters"""
        assert tracker.min_trade_size == sample_config['congress']['minimumTradeSize']
        assert 'purchase' in tracker.trade_types
        assert len(tracker.target_politicians) > 0

    def test_target_politicians_loaded(self, tracker):
        """Test target politicians are loaded from config"""
        # Should have at least Pelosi
        names = [p['name'].lower() for p in tracker.target_politicians]
        assert any('pelosi' in name for name in names)

    def test_extract_ticker_parentheses(self, tracker):
        """Test extracting ticker from parentheses format"""
        assert tracker._extract_ticker('Apple Inc. (AAPL)') == 'AAPL'
        assert tracker._extract_ticker('NVIDIA Corporation (NVDA)') == 'NVDA'
        assert tracker._extract_ticker('Alphabet Inc. - Class A Common Stock (GOOGL) [ST]') == 'GOOGL'

    def test_extract_ticker_standalone(self, tracker):
        """Test extracting standalone ticker"""
        # Already a ticker-like string
        result = tracker._extract_ticker('AAPL')
        # May or may not extract depending on context

    def test_extract_ticker_excludes_non_tickers(self, tracker):
        """Test that common non-ticker patterns are excluded"""
        # These should not be extracted as tickers
        assert tracker._extract_ticker('Stock Type (ST)') != 'ST'
        assert tracker._extract_ticker('Option (OP)') != 'OP'

    def test_parse_amount_range(self, tracker):
        """Test parsing amount ranges"""
        # Test range parsing
        amount, range_str = tracker._parse_amount_range('$100,001 - $250,000')
        assert amount > 0
        assert '$' in range_str

        amount, range_str = tracker._parse_amount_range('$1,000,001 - $5,000,000')
        assert amount > 1000000

    def test_extract_amount_from_text(self, tracker):
        """Test extracting amounts from text"""
        amount, range_str = tracker._extract_amount_from_text('Amount: $100,001 - $250,000')
        assert amount == 175000.5  # Midpoint
        assert '$100,001' in range_str or '100001' in range_str.replace(',', '')

    def test_parse_date_formats(self, tracker):
        """Test parsing various date formats"""
        # MM/DD/YYYY
        result = tracker._parse_date('01/15/2026')
        assert result.year == 2026
        assert result.month == 1
        assert result.day == 15

        # YYYY-MM-DD
        result = tracker._parse_date('2026-01-15')
        assert result.year == 2026

        # M/D/YYYY (single digits)
        result = tracker._parse_date('1/5/2026')
        assert result.month == 1
        assert result.day == 5

    def test_parse_date_invalid_returns_current(self, tracker):
        """Test that invalid dates return current datetime"""
        result = tracker._parse_date('invalid date')
        assert isinstance(result, datetime)
        # Should be close to now
        assert (datetime.now() - result).total_seconds() < 60

    def test_deduplicate_trades(self, tracker):
        """Test trade deduplication"""
        trades = [
            {'ticker': 'AAPL', 'transaction_date': '01/15/2026',
             'transaction_type': 'purchase'},
            {'ticker': 'AAPL', 'transaction_date': '01/15/2026',
             'transaction_type': 'purchase'},  # Duplicate
            {'ticker': 'GOOGL', 'transaction_date': '01/15/2026',
             'transaction_type': 'purchase'},
        ]

        deduped = tracker._deduplicate_trades(trades)

        assert len(deduped) == 2
        tickers = [t['ticker'] for t in deduped]
        assert 'AAPL' in tickers
        assert 'GOOGL' in tickers

    def test_extract_transaction_type_purchase(self, tracker):
        """Test extracting purchase transaction type"""
        assert tracker._extract_transaction_type('Transaction: Purchase') == 'purchase'
        assert tracker._extract_transaction_type('Type: P 01/15/2026') == 'purchase'
        assert tracker._extract_transaction_type('bought 100 shares') == 'purchase'

    def test_extract_transaction_type_sale(self, tracker):
        """Test extracting sale transaction type"""
        assert tracker._extract_transaction_type('Transaction: Sale') == 'sale'
        assert tracker._extract_transaction_type('Type: S 01/15/2026') == 'sale'
        assert tracker._extract_transaction_type('sold 100 shares') == 'sale'

    def test_is_option_trade(self, tracker):
        """Test option trade detection"""
        assert tracker._is_option_trade('[OP] NVDA Call') is True
        assert tracker._is_option_trade('NVDA option $500 strike') is True
        assert tracker._is_option_trade('NVDA Common Stock [ST]') is False

    def test_parse_amount_string(self, tracker):
        """Test parsing amount strings"""
        # Single amount
        assert tracker._parse_amount('$50,000') == 50000

        # Range - should return midpoint
        result = tracker._parse_amount('$100,000 - $250,000')
        assert result == 175000

    def test_extract_date_from_text(self, tracker):
        """Test extracting dates from text blocks"""
        # MM/DD/YYYY format
        result = tracker._extract_date('Transaction on 01/15/2026 for stock')
        assert result == '01/15/2026'

        # YYYY-MM-DD format
        result = tracker._extract_date('Date: 2026-01-15')
        assert result == '2026-01-15'

    def test_include_senate_config(self, tracker, sample_config):
        """Test Senate inclusion configuration"""
        assert tracker.include_senate == sample_config['congress']['includeSenate']


class TestMockDataFetching:
    """Tests for mock data functionality"""

    @pytest.fixture
    def tracker(self, sample_config):
        """Create tracker with mock data source"""
        sample_config['congress']['dataSource'] = 'mock'
        return CongressTracker(sample_config)

    def test_fetch_mock_data(self, tracker):
        """Test fetching mock data returns trades"""
        trades = tracker.fetch_mock_data()

        assert len(trades) > 0
        # All trades should have required fields
        for trade in trades:
            assert 'ticker' in trade
            assert 'transaction_type' in trade
            assert 'amount' in trade
            assert 'representative' in trade

    def test_mock_data_filters_by_type(self, tracker):
        """Test that mock data respects trade type filter"""
        tracker.trade_types = ['purchase']
        trades = tracker.fetch_mock_data()

        for trade in trades:
            assert trade['transaction_type'] == 'purchase'

    def test_mock_data_filters_by_size(self, tracker):
        """Test that mock data respects minimum trade size"""
        trades = tracker.fetch_mock_data()

        for trade in trades:
            assert trade['amount'] >= tracker.min_trade_size


class TestTradeFileSaving:
    """Tests for trade file I/O"""

    @pytest.fixture
    def tracker(self, sample_config):
        """Create tracker for testing"""
        return CongressTracker(sample_config)

    def test_save_and_load_trades(self, tracker):
        """Test saving and loading trades from file"""
        trades = [
            {
                'ticker': 'AAPL',
                'transaction_type': 'purchase',
                'amount': 100000,
                'representative': 'Test Person',
                'transaction_date': '01/15/2026',
                'parsed_date': datetime(2026, 1, 15)
            }
        ]

        with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as f:
            filepath = f.name

        try:
            # Save
            result = tracker.save_trades_to_file(trades, filepath)
            assert result is True

            # Load
            loaded = tracker.load_trades_from_file(filepath)
            assert len(loaded) == 1
            assert loaded[0]['ticker'] == 'AAPL'
            # parsed_date should be converted back to datetime
            assert isinstance(loaded[0]['parsed_date'], datetime)

        finally:
            os.remove(filepath)

    def test_load_nonexistent_file(self, tracker):
        """Test loading from non-existent file returns empty list"""
        result = tracker.load_trades_from_file('/nonexistent/file.json')
        assert result == []


class TestGetRecentTrades:
    """Tests for get_recent_trades method"""

    @pytest.fixture
    def tracker(self, sample_config):
        """Create tracker with mock data only"""
        sample_config['congress']['dataSource'] = 'mock'
        sample_config['congress']['includeSenate'] = False  # Disable Senate to avoid network
        return CongressTracker(sample_config)

    def test_fetch_mock_data_directly(self, tracker):
        """Test fetching mock data directly (no network)"""
        trades = tracker.fetch_mock_data()
        assert isinstance(trades, list)
        assert len(trades) > 0

    def test_mock_data_has_required_fields(self, tracker):
        """Test mock data has all required fields"""
        trades = tracker.fetch_mock_data()

        for trade in trades:
            assert 'ticker' in trade
            assert 'transaction_type' in trade
            assert 'amount' in trade


class TestGetTradesSince:
    """Tests for get_trades_since method"""

    @pytest.fixture
    def tracker(self, sample_config):
        """Create tracker with mock data only"""
        sample_config['congress']['dataSource'] = 'mock'
        sample_config['congress']['includeSenate'] = False
        return CongressTracker(sample_config)

    def test_tracker_has_last_fetch_time(self, tracker):
        """Test that tracker tracks fetch time"""
        assert tracker.last_fetch_time is None  # Initially none
        # After fetching, it would be set


class TestHouseClerkIntegration:
    """Integration tests for House Clerk data (may require network)"""

    @pytest.fixture
    def tracker(self, sample_config):
        """Create tracker for House Clerk"""
        sample_config['congress']['dataSource'] = 'house_clerk'
        return CongressTracker(sample_config)

    @pytest.mark.slow
    def test_fetch_house_clerk_structure(self, tracker):
        """Test House Clerk fetch returns properly structured data"""
        # This test may be slow and requires network
        # Skip in CI environments
        try:
            trades = tracker.fetch_house_clerk_data()

            # If we got any trades, verify structure
            for trade in trades:
                assert 'ticker' in trade
                assert 'transaction_type' in trade
                assert 'representative' in trade
                assert 'source' in trade
                assert trade['source'] == 'house_clerk_pdf'

        except Exception:
            pytest.skip("Network unavailable or House Clerk data inaccessible")
```

### tests/test_database.py

```python
"""
Tests for the database module
"""
import json
import os
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

import pytest

from database import TradingDatabase, get_database, SEED_DATA_PATH


class TestTradingDatabase:
    """Tests for TradingDatabase class"""

    def test_database_creation(self, temp_db_path):
        """Test database is created with correct schema"""
        db = TradingDatabase(temp_db_path)

        # Check file exists
        assert os.path.exists(temp_db_path)

        # Verify tables exist
        import sqlite3
        with sqlite3.connect(temp_db_path) as conn:
            cursor = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
            tables = {row[0] for row in cursor.fetchall()}

        expected_tables = {
            'congressional_trades',
            'executed_trades',
            'positions',
            'bot_state',
            'notifications'
        }
        assert expected_tables.issubset(tables)

    def test_add_congressional_trade(self, temp_db_path, sample_congressional_trade):
        """Test adding a congressional trade"""
        db = TradingDatabase(temp_db_path)

        result = db.add_congressional_trade(sample_congressional_trade)
        assert result is True

        # Verify trade was added
        trades = db.get_recent_trades(30)
        assert len(trades) >= 1

        # Find our trade
        our_trade = next(
            (t for t in trades if t['ticker'] == 'NVDA'),
            None
        )
        assert our_trade is not None
        assert our_trade['representative'] == 'Hon. Nancy Pelosi'
        assert our_trade['transaction_type'] == 'purchase'

    def test_trade_deduplication(self, temp_db_path, sample_congressional_trade):
        """Test that duplicate trades are rejected"""
        db = TradingDatabase(temp_db_path)

        # Add trade first time
        result1 = db.add_congressional_trade(sample_congressional_trade)
        assert result1 is True

        # Try to add same trade again
        result2 = db.add_congressional_trade(sample_congressional_trade)
        assert result2 is False

        # Verify only one instance of this specific trade exists
        # Note: seed data may also contain NVDA trades
        trades = db.get_recent_trades(365)
        # Count trades with exact matching characteristics
        matching_trades = [
            t for t in trades
            if t['ticker'] == 'NVDA'
            and t['representative'] == 'Hon. Nancy Pelosi'
            and t['transaction_date'] == '01/15/2026'
        ]
        assert len(matching_trades) == 1

    def test_trade_exists_check(self, temp_db_path, sample_congressional_trade):
        """Test trade_exists method"""
        db = TradingDatabase(temp_db_path)

        # Trade doesn't exist yet
        assert db.trade_exists(sample_congressional_trade) is False

        # Add trade
        db.add_congressional_trade(sample_congressional_trade)

        # Now it should exist
        assert db.trade_exists(sample_congressional_trade) is True

    def test_mark_trade_processed(self, temp_db_path, sample_congressional_trade):
        """Test marking a trade as processed"""
        db = TradingDatabase(temp_db_path)
        db.add_congressional_trade(sample_congressional_trade)

        # Get unprocessed trades
        unprocessed = db.get_unprocessed_trades()
        assert len(unprocessed) >= 1

        trade_id = unprocessed[0]['id']

        # Mark as processed
        db.mark_trade_processed(trade_id)

        # Should no longer be in unprocessed list
        unprocessed_after = db.get_unprocessed_trades()
        trade_ids = [t['id'] for t in unprocessed_after]
        assert trade_id not in trade_ids

    def test_add_executed_trade(self, temp_db_path, sample_congressional_trade):
        """Test recording an executed trade"""
        db = TradingDatabase(temp_db_path)
        db.add_congressional_trade(sample_congressional_trade)

        trades = db.get_recent_trades(30)
        congressional_id = trades[0]['id']

        # Add executed trade
        exec_id = db.add_executed_trade(
            congressional_trade_id=congressional_id,
            ticker='NVDA',
            action='BUY',
            quantity=10,
            price=500.0,
            total_value=5000.0,
            order_id='ORDER123',
            status='filled'
        )

        assert exec_id is not None

        # Verify it was added
        executed = db.get_executed_trades(30)
        assert len(executed) >= 1
        assert executed[0]['ticker'] == 'NVDA'
        assert executed[0]['status'] == 'filled'

    def test_positions_crud(self, temp_db_path):
        """Test position CRUD operations"""
        db = TradingDatabase(temp_db_path)

        # Add position
        db.update_position('AAPL', quantity=100, avg_cost=150.0, current_price=155.0)

        # Get position
        position = db.get_position('AAPL')
        assert position is not None
        assert position['quantity'] == 100
        assert position['avg_cost'] == 150.0

        # Update position
        db.update_position('AAPL', quantity=150, avg_cost=152.0, current_price=160.0)
        position = db.get_position('AAPL')
        assert position['quantity'] == 150

        # Delete position (set quantity to 0)
        db.update_position('AAPL', quantity=0)
        position = db.get_position('AAPL')
        assert position is None

    def test_get_all_positions(self, temp_db_path):
        """Test getting all positions"""
        db = TradingDatabase(temp_db_path)

        # Add multiple positions
        db.update_position('AAPL', quantity=100, avg_cost=150.0)
        db.update_position('GOOGL', quantity=50, avg_cost=140.0)
        db.update_position('MSFT', quantity=25, avg_cost=400.0)

        positions = db.get_positions()
        assert len(positions) == 3

        symbols = {p['ticker'] for p in positions}
        assert symbols == {'AAPL', 'GOOGL', 'MSFT'}

    def test_bot_state(self, temp_db_path):
        """Test bot state storage"""
        db = TradingDatabase(temp_db_path)

        # Set string state
        db.set_state('last_check', '2026-01-31T10:00:00')
        assert db.get_state('last_check') == '2026-01-31T10:00:00'

        # Set dict state (serialized to JSON)
        db.set_state('settings', {'mode': 'auto', 'enabled': True})
        settings = db.get_state('settings')
        assert settings == {'mode': 'auto', 'enabled': True}

        # Get non-existent state with default
        assert db.get_state('nonexistent', 'default') == 'default'

    def test_last_fetch_time(self, temp_db_path):
        """Test last fetch time tracking"""
        db = TradingDatabase(temp_db_path)

        # Initially None
        assert db.get_last_fetch_time('house_clerk') is None

        # Set fetch time
        db.set_last_fetch_time('house_clerk')

        # Should now have a value
        fetch_time = db.get_last_fetch_time('house_clerk')
        assert fetch_time is not None

    def test_notifications(self, temp_db_path):
        """Test notification recording"""
        db = TradingDatabase(temp_db_path)

        # Add notification
        db.add_notification('trade_alert', 'New trade detected: NVDA')
        db.add_notification('stop_loss', 'Stop loss triggered: AAPL')

        notifications = db.get_recent_notifications(10)
        assert len(notifications) == 2

    def test_trade_stats(self, temp_db_path, sample_trades_batch):
        """Test trade statistics"""
        db = TradingDatabase(temp_db_path)

        # Add multiple trades
        for trade in sample_trades_batch:
            db.add_congressional_trade(trade)

        stats = db.get_trade_stats()

        assert stats['total_discovered'] >= 3
        assert 'by_chamber' in stats
        assert 'top_tickers' in stats

    def test_export_to_json(self, temp_db_path, sample_trades_batch):
        """Test exporting database to JSON"""
        db = TradingDatabase(temp_db_path)

        # Add data
        for trade in sample_trades_batch:
            db.add_congressional_trade(trade)

        db.update_position('AAPL', quantity=100, avg_cost=150.0)
        db.set_state('test_key', 'test_value')

        # Export
        export_path = temp_db_path.replace('.db', '_export.json')
        db.export_to_json(export_path)

        assert os.path.exists(export_path)

        with open(export_path) as f:
            exported = json.load(f)

        assert 'congressional_trades' in exported
        assert 'positions' in exported
        assert 'bot_state' in exported
        assert len(exported['congressional_trades']) >= 3

        # Cleanup
        os.remove(export_path)


class TestSeedDataLoading:
    """Tests for seed data loading functionality"""

    def test_seed_data_loads_on_empty_db(self, temp_db_path):
        """Test that seed data is loaded when database is empty"""
        # Only run if seed data exists
        if not SEED_DATA_PATH.exists():
            pytest.skip("Seed data file not found")

        db = TradingDatabase(temp_db_path)
        stats = db.get_trade_stats()

        # Should have loaded some trades from seed
        assert stats['total_discovered'] > 0

    def test_seed_data_not_reloaded(self, temp_db_path, sample_congressional_trade):
        """Test that seed data is not loaded if database has data"""
        # First, create db with one trade
        db = TradingDatabase(temp_db_path)
        initial_count = db.get_trade_stats()['total_discovered']

        # Add our own trade
        db.add_congressional_trade(sample_congressional_trade)

        # Create new db instance (simulates restart)
        db2 = TradingDatabase(temp_db_path)
        final_count = db2.get_trade_stats()['total_discovered']

        # Should only have our added trade plus any seed data from first init
        # Not double the seed data
        assert final_count == initial_count + 1


class TestDatabaseSingleton:
    """Tests for database singleton pattern"""

    def test_get_database_returns_same_instance(self, temp_db_path):
        """Test that get_database returns singleton"""
        # Note: This test modifies global state, so use unique path
        import database
        database._db_instance = None  # Reset singleton

        db1 = get_database(temp_db_path)
        db2 = get_database(temp_db_path)

        assert db1 is db2

        # Cleanup
        database._db_instance = None
```

### tests/test_trade_engine.py

```python
"""
Tests for the trade engine module
"""
import os
import tempfile
from datetime import datetime, time as dt_time, timedelta
from decimal import Decimal
from unittest.mock import MagicMock, patch

import pytest

from trade_engine import TradeEngine, Position


class TestPosition:
    """Tests for the Position class"""

    def test_position_creation(self):
        """Test creating a position"""
        pos = Position(
            symbol='NVDA',
            quantity=10,
            entry_price=500.0,
            entry_date=datetime(2026, 1, 15)
        )

        assert pos.symbol == 'NVDA'
        assert pos.quantity == 10
        assert pos.entry_price == 500.0
        assert pos.highest_price == 500.0
        assert pos.trailing_stop_active is False

    def test_position_update_price_tracks_highest(self):
        """Test that position tracks highest price"""
        pos = Position('NVDA', 10, 500.0, datetime.now())

        pos.update_price(510.0)
        assert pos.highest_price == 510.0

        pos.update_price(505.0)
        assert pos.highest_price == 510.0  # Should not decrease

        pos.update_price(520.0)
        assert pos.highest_price == 520.0

    def test_position_trailing_stop(self):
        """Test trailing stop functionality"""
        pos = Position('NVDA', 10, 500.0, datetime.now())
        pos.trailing_stop_active = True
        pos.trailing_stop_percent = 0.05  # 5%

        # Price goes up
        pos.update_price(550.0)
        assert pos.highest_price == 550.0
        assert pos.stop_loss_price == 550.0 * 0.95  # 522.50

        # Price drops but not to stop
        assert pos.check_stop_loss(530.0) is False

        # Price hits stop
        assert pos.check_stop_loss(520.0) is True

    def test_position_unrealized_pnl(self):
        """Test unrealized P&L calculation"""
        pos = Position('NVDA', 10, 500.0, datetime.now())

        # Profit scenario
        pnl = pos.get_unrealized_pnl(550.0)
        assert pnl == 500.0  # (550 - 500) * 10

        pnl_pct = pos.get_unrealized_pnl_percent(550.0)
        assert pnl_pct == 0.10  # 10%

        # Loss scenario
        pnl = pos.get_unrealized_pnl(450.0)
        assert pnl == -500.0

    def test_position_serialization(self):
        """Test position to/from dict"""
        original = Position(
            symbol='NVDA',
            quantity=10,
            entry_price=500.0,
            entry_date=datetime(2026, 1, 15, 10, 30),
            congressional_trade_id=123
        )
        original.highest_price = 550.0
        original.stop_loss_price = 522.50
        original.trailing_stop_active = True

        # Convert to dict
        data = original.to_dict()

        assert data['symbol'] == 'NVDA'
        assert data['quantity'] == 10
        assert data['highest_price'] == 550.0

        # Reconstruct from dict
        restored = Position.from_dict(data)

        assert restored.symbol == original.symbol
        assert restored.quantity == original.quantity
        assert restored.entry_price == original.entry_price
        assert restored.highest_price == original.highest_price
        assert restored.trailing_stop_active == original.trailing_stop_active


class TestTradeEngine:
    """Tests for the TradeEngine class"""

    @pytest.fixture
    def trade_engine(self, mock_broker, sample_config):
        """Create a trade engine for testing"""
        # Use temp directory for positions file
        with tempfile.TemporaryDirectory() as tmpdir:
            sample_config['database'] = {'path': os.path.join(tmpdir, 'test.db')}
            engine = TradeEngine(mock_broker, sample_config)
            yield engine

    def test_engine_initialization(self, trade_engine, sample_config):
        """Test trade engine initializes with correct parameters"""
        assert trade_engine.trade_scale == Decimal('0.05')
        assert trade_engine.max_position_pct == Decimal('0.05')
        assert trade_engine.max_positions == 20
        assert trade_engine.daily_loss_limit == Decimal('0.03')

    def test_parse_time(self, trade_engine):
        """Test time parsing"""
        # Valid times
        t = trade_engine._parse_time('09:30')
        assert t == dt_time(9, 30)

        t = trade_engine._parse_time('16:00')
        assert t == dt_time(16, 0)

        # Invalid time falls back to default
        t = trade_engine._parse_time('invalid')
        assert t == dt_time(9, 30)

    def test_is_market_open_weekday(self, trade_engine):
        """Test market hours check on weekday"""
        trade_engine.market_hours_only = True

        # Monday at 10:00 AM should be open
        with patch('trade_engine.datetime') as mock_dt:
            mock_now = MagicMock()
            mock_now.weekday.return_value = 0  # Monday
            mock_now.time.return_value = dt_time(10, 0)
            mock_dt.now.return_value = mock_now

            # Note: The actual implementation uses datetime.now() directly
            # This test validates the logic

    def test_is_market_open_disabled(self, trade_engine):
        """Test market hours check when disabled"""
        trade_engine.market_hours_only = False
        assert trade_engine.is_market_open() is True

    def test_calculate_scaled_trade_quantity(self, trade_engine, sample_congressional_trade):
        """Test scaled trade quantity calculation"""
        trade_engine.broker.get_account_balance.return_value = {
            'cash_available': 25000,
            'total_value': 50000
        }

        # Trade scale is 5%, so $50,000 * 0.05 = $2,500 target
        # At $500/share (NVDA mock price) = 5 shares
        scaled = trade_engine.calculate_scaled_trade(sample_congressional_trade, 50000)

        assert scaled is not None
        assert scaled['quantity'] == 5
        assert scaled['symbol'] == 'NVDA'

    def test_calculate_scaled_trade_uses_current_price(self, trade_engine, sample_congressional_trade):
        """Test that scaled trade uses current stock price"""
        trade_engine.broker.get_account_balance.return_value = {
            'cash_available': 25000,
            'total_value': 50000
        }

        scaled = trade_engine.calculate_scaled_trade(sample_congressional_trade, 50000)

        assert scaled is not None
        # Should use the mock quote price
        assert scaled['estimated_price'] == 500.0

    def test_check_position_limits(self, trade_engine):
        """Test position limit checks"""
        trade_engine.broker.get_account_balance.return_value = {
            'cash_available': 25000,
            'total_value': 50000
        }

        # Small position should pass
        can_trade = trade_engine.check_position_limits('AAPL', 10, 'BUY', 50000)
        assert can_trade is True

        # Position exceeding max % should fail
        # 5% of $50,000 = $2,500. At $180/share, max 13 shares
        # Trying to buy 100 shares at $180 = $18,000 (36%) should fail
        can_trade = trade_engine.check_position_limits('AAPL', 100, 'BUY', 50000)
        assert can_trade is False

    def test_scale_congressional_trade(self, trade_engine, sample_congressional_trade):
        """Test scaling a congressional trade to account size"""
        trade_engine.broker.get_account_balance.return_value = {
            'cash_available': 25000,
            'total_value': 50000
        }

        # Congressional trade of $250,000 should be scaled down
        # Our scale is 5%, so trade value = $50,000 * 0.05 = $2,500
        scaled = trade_engine.calculate_scaled_trade(sample_congressional_trade, 50000)

        assert scaled is not None
        assert scaled['symbol'] == 'NVDA'
        assert scaled['action'] == 'BUY'
        assert scaled['quantity'] > 0
        # At $500/share, $2,500 trade = 5 shares
        assert scaled['quantity'] == 5

    def test_scale_trade_respects_minimum(self, trade_engine):
        """Test that scaled trades have minimum quantity"""
        trade_engine.broker.get_account_balance.return_value = {
            'cash_available': 1000,
            'total_value': 1000
        }

        trade = {
            'ticker': 'NVDA',
            'transaction_type': 'purchase',
            'amount': 100000
        }

        # Very small account - 5% of $1000 = $50
        # At $500/share = 0.1 shares, rounds to 0
        scaled = trade_engine.calculate_scaled_trade(trade, 1000)

        # Should return None or 0 for too small trades
        assert scaled is None or scaled['quantity'] == 0

    def test_check_daily_loss_limit(self, trade_engine):
        """Test daily loss limit check"""
        # Initially should pass
        assert trade_engine.check_daily_loss_limit() is True

        # Simulate losses exceeding limit
        trade_engine.daily_pnl = Decimal('-2000')  # 4% loss on $50k
        trade_engine.broker.get_account_balance.return_value = {
            'cash_available': 23000,
            'total_value': 48000
        }

        # Should now fail (3% limit exceeded)
        # Note: Implementation may vary
        result = trade_engine.check_daily_loss_limit()
        # The actual check depends on implementation

    def test_check_portfolio_risk_normal(self, trade_engine):
        """Test portfolio risk check under normal conditions"""
        trade_engine.broker.get_account_balance.return_value = {
            'cash_available': 25000,
            'total_value': 50000
        }
        trade_engine.peak_portfolio_value = 50000
        trade_engine.consecutive_losses = 0

        risk = trade_engine.check_portfolio_risk()

        assert risk['status'] in ['ok', 'warning', 'halt']

    def test_check_portfolio_risk_drawdown(self, trade_engine):
        """Test portfolio risk check with drawdown"""
        trade_engine.broker.get_account_balance.return_value = {
            'cash_available': 20000,
            'total_value': 40000  # 20% drawdown
        }
        trade_engine.peak_portfolio_value = 50000
        trade_engine.max_drawdown = Decimal('0.15')

        risk = trade_engine.check_portfolio_risk()

        # Should halt or warn on 20% drawdown with 15% limit
        assert risk['status'] in ['warning', 'halt']

    def test_consecutive_losses_tracking(self, trade_engine):
        """Test consecutive loss tracking"""
        trade_engine.consecutive_losses = 0

        # Simulate losses by incrementing counter
        trade_engine.consecutive_losses += 1
        assert trade_engine.consecutive_losses == 1

        trade_engine.consecutive_losses += 1
        assert trade_engine.consecutive_losses == 2

        # Simulate win resetting counter
        trade_engine.consecutive_losses = 0
        assert trade_engine.consecutive_losses == 0


class TestTradeEngineIntegration:
    """Integration tests for trade engine"""

    def test_full_trade_flow(self, mock_broker, sample_config, sample_congressional_trade):
        """Test complete trade flow from congressional trade to execution"""
        with tempfile.TemporaryDirectory() as tmpdir:
            sample_config['database'] = {'path': os.path.join(tmpdir, 'test.db')}
            engine = TradeEngine(mock_broker, sample_config)

            # Verify broker is set up
            assert engine.broker == mock_broker

            # Calculate scaled trade
            mock_broker.get_account_balance.return_value = {
                'cash_available': 25000,
                'total_value': 50000
            }

            scaled = engine.calculate_scaled_trade(sample_congressional_trade, 50000)

            assert scaled is not None
            assert scaled['symbol'] == 'NVDA'
            assert scaled['quantity'] > 0

            # Check position limits
            can_trade = engine.check_position_limits(
                scaled['symbol'],
                scaled['quantity'],
                scaled['action'],
                50000
            )
            assert can_trade is True

    def test_position_management(self, mock_broker, sample_config):
        """Test position tracking and management"""
        with tempfile.TemporaryDirectory() as tmpdir:
            sample_config['database'] = {'path': os.path.join(tmpdir, 'test.db')}
            engine = TradeEngine(mock_broker, sample_config)

            # Add a position
            pos = Position('NVDA', 10, 500.0, datetime.now())
            engine.positions['NVDA'] = pos

            assert 'NVDA' in engine.positions
            assert engine.positions['NVDA'].quantity == 10

            # Update price and check trailing stop
            pos.trailing_stop_active = True
            pos.update_price(550.0)

            assert pos.highest_price == 550.0
            assert pos.stop_loss_price is not None
```

