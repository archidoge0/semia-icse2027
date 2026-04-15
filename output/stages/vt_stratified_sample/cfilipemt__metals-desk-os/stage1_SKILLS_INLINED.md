---
name: metals-desk-os
description: Institutional Desk-Level Fully Automated Trading OS for XAU/USD and XAG/USD. Event-driven, risk-first, multi-engine architecture that runs as a continuous analysis and execution pipeline inside OpenClaw's trader agent.
---

# Metals Desk OS

An institutional-grade metals trading operating system for gold (XAU/USD) and silver (XAG/USD). This skill transforms the OpenClaw trader agent into a full prop-desk assistant with real-time analysis, automated execution, risk management, and performance tracking.

## When to Use This Skill

Use this skill when:
- Analyzing gold or silver market structure (ICT/SMC methodology)
- Generating trade signals with full entry/SL/TP plans
- Running automated or semi-automated trade execution via MT5
- Monitoring real-time risk, drawdown, and position management
- Tracking trading performance (win rate, expectancy, Sharpe, drawdown)
- Getting session-aware, macro-aware trading intelligence

## Architecture Overview

The system runs as a continuous event-driven pipeline:

```
PRICE FEED → SESSION ENGINE → STRUCTURE ENGINE → LIQUIDITY ENGINE →
MACRO ENGINE → BIAS ENGINE → VOLATILITY ENGINE → RISK ENGINE →
EXECUTION ENGINE → BROKER → PERFORMANCE ENGINE → DASHBOARD → ALERTS
```

All engines communicate through a central **Event Bus** (EventEmitter pattern). Every event is logged and can be monitored in real-time via WebSocket.

## Core Engines

| Engine | Purpose | Key Outputs |
|--------|---------|-------------|
| **Structure Engine** | Detects HH/HL/LH/LL, BOS, CHoCH, FVG, Order Blocks | Market structure, trend direction, structural shifts |
| **Liquidity Engine** | Finds equal highs/lows, stop clusters, session levels, sweeps | Liquidity pools, sweep confirmations |
| **Bias Engine** | Multi-timeframe directional bias with conviction scoring | HTF bias, intraday bias, conviction 0-100, alignment score |
| **Macro Engine** | Tracks DXY, US10Y yields, risk sentiment, news proximity | macro_bias (bullish/bearish/neutral gold), macro_risk level |
| **Volatility Engine** | ATR calculation, spike detection, regime classification | ATR, volatility regime (low/normal/high/extreme) |
| **Risk Engine** | Position sizing, drawdown monitoring, halt triggers | Lot size, risk %, pass/fail gate for every trade |
| **Execution Engine** | Combines all engines to generate trade signals | Full trade plan: entry, SL, TP1/TP2/TP3, position size |
| **Performance Engine** | Win rate, expectancy, Sharpe, monthly breakdown | Comprehensive performance metrics and trade log |

## System Modes

| Mode | Name | Behavior |
|------|------|----------|
| 1 | **Advisory** | Full analysis pipeline runs, signals logged, no execution |
| 2 | **Semi-Automated** | Signals generated + automatic TP/SL/trailing management |
| 3 | **Fully-Automated** | Autonomous execution: signal → order → manage → close |
| 4 | **Risk-Off** | Monitoring only, no signals generated |

Set the mode in `data/state.json` or via WebSocket command. Always start in Mode 1 for validation.

## Risk Rules (Non-Negotiable)

These hard rules are enforced by the Risk Engine and cannot be overridden:

- **Max 2% risk per trade** — Position sized via `(Balance × Risk%) / StopDistance`
- **Max 5% daily exposure** — Cumulative open risk capped
- **3 consecutive losses → halt trading** for the session
- **Volatility spike → reduce size 50%** (extreme = 75% reduction)
- **Spread widening → block entry** (symbol-specific thresholds)
- **High-impact news < 20 minutes → block all entries**
- **Equity drawdown > 8% → halt trading** until manual resume
- **API error on order → cancel, do NOT retry**
- **Broker disconnect → close all positions immediately**

## Trade Management Protocol

1. **TP1 at 1.5R** → Partial close 40% → Move SL to break-even
2. **TP2 at 2.5R** → Partial close 30% → Trail SL under structure
3. **TP3 at 4.0R** → Close remaining 30% → Log trade to performance

## Entry Conditions (All Must Pass)

For the Execution Engine to generate a signal, every condition must be true:
1. Bias conviction ≥ 65/100
2. Alignment score ≥ 0.6
3. Liquidity sweep confirmed (aligned with direction)
4. BOS or CHoCH confirmed in trade direction
5. Session = London or New York (kill zones preferred)
6. Macro risk = low or medium
7. Spread within threshold
8. No news block active
9. Daily loss below 80% of limit
10. Consecutive losses < 3

## File Structure

```
metals-desk-os/
├── SKILL.md                    # This file
├── index.js                    # Main orchestrator & entry point
├── package.json                # npm dependencies
├── skill.json                  # OpenClaw registration manifest
├── manifest.json               # Runtime configuration
├── core/                       # 8 trading engines
│   ├── structure-engine.js     # HH/HL/LH/LL, BOS, CHoCH, FVG, OB
│   ├── liquidity-engine.js     # Pools, sweeps, equal levels
│   ├── bias-engine.js          # MTF bias, conviction scoring
│   ├── macro-engine.js         # DXY, yields, sentiment, news
│   ├── volatility-engine.js    # ATR, regime, spikes
│   ├── risk-engine.js          # Position sizing, halts
│   ├── execution-engine.js     # Signal generation
│   └── performance-engine.js   # Metrics tracking
├── automation/                 # System automation layer
│   ├── event-bus.js            # Central event system
│   ├── price-feed.js           # MT5/MetaAPI price data
│   ├── session-engine.js       # London/NY/Asian sessions
│   ├── scheduler.js            # Cron tasks
│   └── news-monitor.js         # Economic calendar
├── broker/                     # MT5 broker integration
│   ├── mt5-connector.js        # Order execution via MetaAPI
│   ├── risk-guard.js           # Position monitoring & trailing
│   └── order-manager.js        # Order lifecycle management
├── dashboard/                  # Real-time monitoring
│   ├── websocket-feed.js       # WebSocket broadcaster (port 3078)
│   ├── desk-dashboard.json     # Widget layout config
│   └── metrics.json            # Metrics template
├── alerts/                     # Notification channels
│   ├── whatsapp-alert.js       # WhatsApp Business API
│   ├── telegram-alert.js       # Telegram Bot
│   └── risk-alert.js           # Centralized dispatcher
├── data/                       # Persistent state files
│   ├── state.json              # System mode & connections
│   ├── trade-log.json          # Trade history
│   ├── performance.json        # Performance metrics
│   └── bias-memory.json        # Bias state persistence
└── prompts/                    # AI agent prompts
    ├── system.txt              # Main system prompt
    ├── intraday.txt            # Intraday trading protocol
    ├── swing.txt               # Swing trading protocol
    └── execution.txt           # Execution protocol
```

## Installation

### Step 1: Deploy to OpenClaw

```bash
cp -r metals-desk-os/ ~/.openclaw/agents/trader/agent/metals-desk-os/
cd ~/.openclaw/agents/trader/agent/metals-desk-os/
```

### Step 2: Install Dependencies

```bash
npm install
```

### Step 3: Configure Environment

Create a `.env` file in the skill root with the following variables:

```
# MetaAPI / MT5 Connection
METAAPI_TOKEN=your_metaapi_token_here
MT5_ACCOUNT_ID=your_mt5_account_id_here

# WhatsApp Business API (optional)
WHATSAPP_API_URL=https://graph.facebook.com/v18.0/YOUR_PHONE_NUMBER_ID/messages
WHATSAPP_TOKEN=your_whatsapp_token_here
WHATSAPP_PHONE=your_phone_number_with_country_code

# Telegram Bot (optional)
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHAT_ID=your_telegram_chat_id_here

# News API (optional)
NEWS_API_KEY=

# AI Keys (optional, for enhanced analysis)
OPENROUTER_API_KEY=
ANTHROPIC_API_KEY=
```

**MetaAPI**: Sign up at https://metaapi.cloud and connect your Fusion Markets MT5 account.
**Telegram**: Create a bot via @BotFather, get chat ID from @userinfobot.
**WhatsApp**: Configure via Meta Business API dashboard.

### Step 4: Set Initial Mode

Edit `data/state.json` and set `"mode": 1` (Advisory) to start safely.

### Step 5: Start

```bash
# Direct
node index.js

# Or with PM2 for production
pm2 start index.js --name metals-desk-os
pm2 save
pm2 startup
```

## Dashboard

Connect any WebSocket client to `ws://localhost:3078` to receive real-time JSON payloads containing:
- Live prices and spread statistics
- HTF and intraday bias with conviction scores
- Active positions with live P&L and R:R
- Liquidity map (equal highs/lows, sweep markers)
- Macro panel (DXY, yields, news countdown)
- Performance metrics (win rate, expectancy, drawdown, Sharpe)
- Risk status (halt state, daily P&L, exposure)
- Event log (all system events)

## Alert Formats

**Trade opened:**
```
TRADE OPENED
Pair: XAUUSD
Direction: Long
Entry: 5024.50
SL: 5010.00
TP1: 5046.25
Risk: 1.5%
Session: London
Conviction: 82/100
```

**Risk halt:**
```
RISK HALT ACTIVATED
Reason: 3 consecutive losses
Trading paused for session
```

## Key Events

The Event Bus broadcasts these events that external systems can subscribe to:

- `price.update` — New price tick with candle data
- `structure.shift` — BOS or CHoCH detected
- `liquidity.sweep` — Liquidity pool swept
- `bias.update` — Bias recalculated
- `bias.flip` — HTF bias direction changed
- `execution.signal` — Valid trade signal generated
- `risk.halt` / `risk.resume` — Trading halted or resumed
- `order.filled` / `order.closed` — Order lifecycle events
- `performance.update` — New trade recorded to performance
- `macro.news.block` — News event blocking execution

## Validation Checklist

Before moving beyond Mode 1:
1. Price feed produces ticks (live or simulated)
2. Structure engine detects swing points and BOS/CHoCH
3. Liquidity engine identifies pools and sweeps
4. Bias engine produces conviction scores > 0
5. Session engine correctly identifies current session
6. Risk engine validates and rejects test scenarios
7. Execution engine generates signals with full entry plans
8. Alerts arrive on configured channels
9. WebSocket feed broadcasts state updates

Once all pass, move to Mode 2 (Semi-Auto) to test position management, then Mode 3 (Full-Auto) for live execution.

## [Additional Markdown]

### README.md

# 🏛 Metals Desk OS v1.0.0

**Institutional Desk-Level Fully Automated Trading OS for XAU/USD and XAG/USD**

Architecture: Event-Driven, Risk-First, Multi-Engine AI Trading Desk

---

## 📁 File Structure

```
metals-desk-os/
├── index.js                    # Main entry point & orchestrator
├── package.json                # Dependencies
├── skill.json                  # OpenClaw skill manifest
├── manifest.json               # Runtime configuration
├── .env.example                # Environment template
│
├── core/                       # Trading engines
│   ├── bias-engine.js          # HTF/Intraday bias with conviction scoring
│   ├── structure-engine.js     # HH/HL/LH/LL, BOS, CHoCH, FVG, OB detection
│   ├── liquidity-engine.js     # Equal highs/lows, sweeps, pools
│   ├── execution-engine.js     # Trade signal generation & entry logic
│   ├── risk-engine.js          # Position sizing, drawdown, halts
│   ├── volatility-engine.js    # ATR, spike detection, regime classification
│   ├── macro-engine.js         # DXY, yields, risk sentiment
│   └── performance-engine.js   # Win rate, expectancy, Sharpe, drawdown
│
├── automation/                 # System automation
│   ├── event-bus.js            # Central nervous system (EventEmitter)
│   ├── price-feed.js           # Real-time price data from MT5/MetaAPI
│   ├── session-engine.js       # London/NY/Asian session tracking
│   ├── scheduler.js            # Cron-based daily tasks & reports
│   └── news-monitor.js         # Economic calendar & news blocking
│
├── broker/                     # Broker integration
│   ├── mt5-connector.js        # MetaAPI order execution
│   ├── risk-guard.js           # Active position monitoring & TP/SL management
│   └── order-manager.js        # High-level order lifecycle orchestration
│
├── dashboard/                  # Real-time dashboard
│   ├── websocket-feed.js       # WebSocket data broadcaster
│   ├── desk-dashboard.json     # Widget layout config
│   └── metrics.json            # Metrics template
│
├── alerts/                     # Notification system
│   ├── whatsapp-alert.js       # WhatsApp Business API alerts
│   ├── telegram-alert.js       # Telegram Bot alerts
│   └── risk-alert.js           # Centralized risk alert dispatcher
│
├── data/                       # Persistent state
│   ├── state.json              # System mode & connections
│   ├── trade-log.json          # Trade history
│   ├── performance.json        # Performance metrics
│   └── bias-memory.json        # Bias state persistence
│
└── prompts/                    # AI agent prompts
    ├── system.txt              # Main system prompt
    ├── intraday.txt            # Intraday protocol
    ├── swing.txt               # Swing protocol
    └── execution.txt           # Execution protocol
```

---

## 🚀 Step-by-Step Installation

### Step 1: Copy to OpenClaw

```bash
# From your local machine, copy to the claw1 server:
scp -r metals-desk-os/ root@claw1:~/.openclaw/agents/trader/agent/metals-desk-os/

# Or if building directly on claw1:
cd ~/.openclaw/agents/trader/agent/
mkdir -p metals-desk-os
# (paste files into the directory)
```

### Step 2: Install Dependencies

```bash
cd ~/.openclaw/agents/trader/agent/metals-desk-os
npm install
```

### Step 3: Configure Environment

Create a `.env` file in the skill root:

```bash
nano .env
```

Add the following (fill in your values):

```
# MetaAPI / MT5 Connection
METAAPI_TOKEN=your_metaapi_token_here
MT5_ACCOUNT_ID=your_mt5_account_id_here

# WhatsApp Business API (optional)
WHATSAPP_API_URL=https://graph.facebook.com/v18.0/YOUR_PHONE_NUMBER_ID/messages
WHATSAPP_TOKEN=your_whatsapp_token_here
WHATSAPP_PHONE=your_phone_number_with_country_code

# Telegram Bot (optional)
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHAT_ID=your_telegram_chat_id_here

# News API (optional)
NEWS_API_KEY=

# AI Keys (optional)
OPENROUTER_API_KEY=
ANTHROPIC_API_KEY=
```

Where to get credentials:
- **METAAPI_TOKEN**: Sign up at https://metaapi.cloud, connect your Fusion Markets MT5
- **MT5_ACCOUNT_ID**: Your MetaAPI provisioned account ID
- **TELEGRAM_BOT_TOKEN**: Create via @BotFather on Telegram
- **TELEGRAM_CHAT_ID**: Get from @userinfobot
- **WHATSAPP_***: Configure via Meta Business API dashboard

### Step 4: Set System Mode

Edit `data/state.json`:
```json
{
  "mode": 1
}
```

Modes:
| Mode | Name | Behavior |
|------|------|----------|
| 1 | Advisory | Analysis & signals only (recommended to start) |
| 2 | Semi-Automated | Signals + auto TP/SL management |
| 3 | Fully-Automated | Full autonomous execution |
| 4 | Risk-Off | Monitoring only, no signals |

### Step 5: Start the System

```bash
# Advisory mode (start here)
npm run advisory

# Or with PM2 for persistent running:
pm2 start index.js --name metals-desk-os
pm2 save
```

---

## ⚙️ Pipeline Flow

```
PRICE FEED → SESSION ENGINE → STRUCTURE ENGINE → LIQUIDITY ENGINE →
MACRO ENGINE → BIAS ENGINE → VOLATILITY ENGINE → RISK ENGINE →
EXECUTION ENGINE → BROKER → PERFORMANCE ENGINE → DASHBOARD → ALERTS
```

Every component communicates through the **Event Bus**. All events are logged and can be monitored in real-time via the WebSocket dashboard.

---

## 🛡 Safety Rules (Non-Negotiable)

| Rule | Value |
|------|-------|
| Max risk per trade | 2% |
| Max daily exposure | 5% |
| Consecutive loss halt | 3 losses |
| Volatility spike | Reduce size 50% |
| Extreme volatility | Reduce size 75% |
| Spread anomaly | Block entry |
| News < 20 min | Block entry |
| Equity drawdown > 8% | Halt trading |
| API error | Cancel, do NOT retry |
| Broker disconnect | Close all positions |

---

## 📊 Dashboard

Connect any WebSocket client to `ws://localhost:3078` to receive real-time data.

Data includes:
- Live prices and spread
- HTF and intraday bias with conviction
- Active positions with live P&L
- Liquidity map (equal highs/lows, sweeps)
- Macro panel (DXY, yields, news countdown)
- Performance metrics (win rate, expectancy, drawdown, Sharpe)
- Risk status (halt state, daily P&L, exposure)
- Event log

---

## 🔔 Alert Format

### Trade Opened:
```
🔔 TRADE OPENED
Pair: XAUUSD
Direction: Long
Entry: 5024.50
SL: 5010.00
TP1: 5046.25
Risk: 1.5%
Session: London
Conviction: 82/100
```

### Risk Halt:
```
🛑 RISK HALT ACTIVATED
Reason: 3 consecutive losses
Trading paused for session
```

---

## 🧪 Testing

Start in **Mode 1 (Advisory)** first. The system will run the full analysis pipeline with simulated prices and emit signals without executing trades. Monitor the console output and WebSocket feed to verify:

1. Price feed is running
2. Structure detection is working
3. Liquidity pools are being identified
4. Bias engine produces reasonable conviction scores
5. Execution engine generates valid signals
6. Risk engine properly validates/rejects

Once confident, move to **Mode 2 (Semi-Auto)** to test TP/SL management, then **Mode 3 (Full-Auto)** for live execution.

---

## 🔧 PM2 Production Setup

```bash
# Install PM2 if not already
npm install -g pm2

# Start with PM2
pm2 start index.js --name metals-desk-os --cwd ~/.openclaw/agents/trader/agent/metals-desk-os

# Auto-restart on crash
pm2 save
pm2 startup

# View logs
pm2 logs metals-desk-os

# Monitor
pm2 monit
```

---

*Built for Carlos's OpenClaw Metals Trading Desk*
*Risk-First • Session-Aware • Macro-Aware • Institutional-Grade*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cfilipemt",
  "slug": "metals-desk-os",
  "displayName": "XAUUSD",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770815524922,
    "commit": "https://github.com/openclaw/skills/commit/72def3d621f326511667cbd6322b528bb8fb68a9"
  },
  "history": []
}
```

### alerts/risk-alert.js

```javascript
// ============================================================================
// RISK ALERT — Centralized Risk Alert Dispatcher
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class RiskAlert {
  constructor(whatsApp, telegram, config = {}) {
    this.whatsApp = whatsApp;
    this.telegram = telegram;
    this.config = config;
    this.alertHistory = [];
  }

  start() {
    // Critical risk events → both channels immediately
    bus.on(EVENTS.RISK_HALT, (data) => {
      this._dispatch('critical', `🛑 RISK HALT\nReason: ${data.reason}\nDaily PnL: ${data.dailyPnL}\nConsecutive Losses: ${data.consecutiveLosses}`);
    });

    bus.on(EVENTS.RISK_DAILY_LIMIT, (data) => {
      this._dispatch('critical', `⛔ DAILY LIMIT REACHED\nPnL: $${data.dailyPnL?.toFixed(2)}\nPercent: ${(data.percent * 100).toFixed(1)}%`);
    });

    bus.on(EVENTS.RISK_DRAWDOWN_WARN, (data) => {
      this._dispatch('warning', `⚠️ DRAWDOWN WARNING\nCurrent: ${data.drawdown}%\nPeak: $${data.peak}\nEquity: $${data.current}`);
    });

    bus.on(EVENTS.VOLATILITY_SPIKE, (data) => {
      if (data.severity === 'extreme') {
        this._dispatch('warning', `⚡ EXTREME VOLATILITY\n${data.symbol} ${data.timeframe}\nRange Ratio: ${data.rangeRatio}x ATR`);
      }
    });

    bus.on(EVENTS.MACRO_NEWS_BLOCK, (data) => {
      this._dispatch('info', `📰 NEWS BLOCK ACTIVE\nEvent: ${data.event}\n${data.reason}`);
    });

    bus.on(EVENTS.ORDER_ERROR, (data) => {
      this._dispatch('warning', `❌ ORDER ERROR\n${data.error}\nAction: ${data.action}`);
    });

    bus.on(EVENTS.SYSTEM_ERROR, (data) => {
      this._dispatch('critical', `💥 SYSTEM ERROR\nEngine: ${data.engine}\n${data.error}`);
    });

    console.log('[RISK-ALERT] Started');
  }

  _dispatch(severity, message) {
    const alert = {
      severity,
      message,
      timestamp: new Date().toISOString()
    };
    this.alertHistory.push(alert);
    if (this.alertHistory.length > 200) this.alertHistory = this.alertHistory.slice(-100);

    console.log(`[RISK-ALERT][${severity.toUpperCase()}]`, message.replace(/\n/g, ' | '));

    // Route by severity
    if (severity === 'critical') {
      if (this.whatsApp) this.whatsApp._send(message);
      if (this.telegram) this.telegram.send(message);
    } else if (severity === 'warning') {
      if (this.telegram) this.telegram.send(message);
    }
    // 'info' level: logged only
  }

  getRecentAlerts(count = 20) { return this.alertHistory.slice(-count); }
}

module.exports = RiskAlert;
```

### alerts/telegram-alert.js

```javascript
// ============================================================================
// TELEGRAM ALERT — Trade & Risk Notifications via Telegram Bot
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class TelegramAlert {
  constructor(config = {}) {
    this.config = {
      botToken: config.botToken || process.env.TELEGRAM_BOT_TOKEN || '',
      chatId: config.chatId || process.env.TELEGRAM_CHAT_ID || '',
      enabled: config.enabled !== undefined ? config.enabled : true,
      ...config
    };
  }

  start() {
    if (!this.config.enabled || !this.config.botToken) {
      console.log('[TELEGRAM-ALERT] Disabled or not configured');
      return;
    }

    bus.on(EVENTS.ALERT_TRADE, (data) => this.send(this._formatTrade(data)));
    bus.on(EVENTS.ALERT_RISK, (data) => this.send(this._formatRisk(data)));
    bus.on(EVENTS.EXECUTION_SIGNAL, (data) => this.send(this._formatSignal(data)));
    bus.on(EVENTS.PERFORMANCE_REPORT, (data) => this.send(`📊 Performance report: ${data.type}`));
    bus.on(EVENTS.RISK_HALT, (data) => this.send(`🛑 RISK HALT: ${data.reason}`));

    console.log('[TELEGRAM-ALERT] Started');
  }

  _formatTrade(data) {
    return `🔔 <b>TRADE OPENED</b>\n` +
      `Pair: ${data.symbol}\n` +
      `Direction: ${data.direction}\n` +
      `Entry: ${data.entryPrice}\n` +
      `SL: ${data.stopLoss}\n` +
      `Lots: ${data.lots}`;
  }

  _formatRisk(data) {
    return `🛑 <b>${data.type}</b>\n${data.message}`;
  }

  _formatSignal(data) {
    return `📡 <b>SIGNAL</b>\n` +
      `${data.symbol} ${data.direction?.toUpperCase()}\n` +
      `Entry: ${data.entry}\n` +
      `SL: ${data.sl}\n` +
      `TPs: ${data.tp?.map(t => t.price).join(' / ')}\n` +
      `Conviction: ${data.conviction}/100`;
  }

  async send(text) {
    if (!this.config.enabled || !this.config.botToken) return;
    try {
      const axios = require('axios');
      await axios.post(`https://api.telegram.org/bot${this.config.botToken}/sendMessage`, {
        chat_id: this.config.chatId,
        text,
        parse_mode: 'HTML'
      }, { timeout: 10000 });
    } catch (error) {
      console.error('[TELEGRAM-ALERT] Send failed:', error.message);
    }
  }
}

module.exports = TelegramAlert;
```

### alerts/whatsapp-alert.js

```javascript
// ============================================================================
// WHATSAPP ALERT — Trade & Risk Notifications via WhatsApp
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class WhatsAppAlert {
  constructor(config = {}) {
    this.config = {
      apiUrl: config.apiUrl || process.env.WHATSAPP_API_URL || '',
      token: config.token || process.env.WHATSAPP_TOKEN || '',
      phone: config.phone || process.env.WHATSAPP_PHONE || '',
      enabled: config.enabled !== undefined ? config.enabled : true,
      ...config
    };
  }

  start() {
    if (!this.config.enabled || !this.config.apiUrl) {
      console.log('[WHATSAPP-ALERT] Disabled or not configured');
      return;
    }

    bus.on(EVENTS.ALERT_TRADE, (data) => this.sendTradeAlert(data));
    bus.on(EVENTS.ALERT_RISK, (data) => this.sendRiskAlert(data));
    bus.on(EVENTS.PERFORMANCE_REPORT, (data) => this.sendPerformanceReport(data));
    bus.on(EVENTS.ORDER_FILLED, (data) => this.sendOrderFilled(data));

    console.log('[WHATSAPP-ALERT] Started');
  }

  async sendTradeAlert(data) {
    const msg = `🔔 *TRADE ${data.type || 'ALERT'}*\n` +
      `Pair: ${data.symbol}\n` +
      `Direction: ${data.direction}\n` +
      `Entry: ${data.entryPrice}\n` +
      `SL: ${data.stopLoss}\n` +
      `TP1: ${data.takeProfits?.[0]?.price || 'N/A'}\n` +
      `Risk: ${data.lots} lots\n` +
      `Time: ${new Date().toLocaleTimeString('en-GB', { timeZone: 'UTC' })} UTC`;
    await this._send(msg);
  }

  async sendRiskAlert(data) {
    const msg = `🛑 *RISK ALERT*\n` +
      `Type: ${data.type}\n` +
      `${data.message}\n` +
      `Time: ${new Date().toLocaleTimeString('en-GB', { timeZone: 'UTC' })} UTC`;
    await this._send(msg);
  }

  async sendOrderFilled(data) {
    const msg = `✅ *ORDER FILLED*\n` +
      `${data.symbol} ${data.direction?.toUpperCase()}\n` +
      `Entry: ${data.entryPrice}\n` +
      `Lots: ${data.lots}`;
    await this._send(msg);
  }

  async sendPerformanceReport(data) {
    const msg = `📊 *${(data.type || 'EOD').toUpperCase()} PERFORMANCE REPORT*\n` +
      `Generated: ${new Date().toISOString()}`;
    await this._send(msg);
  }

  async _send(message) {
    if (!this.config.enabled || !this.config.apiUrl) return;
    try {
      const axios = require('axios');
      await axios.post(this.config.apiUrl, {
        messaging_product: 'whatsapp',
        to: this.config.phone,
        type: 'text',
        text: { body: message }
      }, {
        headers: {
          'Authorization': `Bearer ${this.config.token}`,
          'Content-Type': 'application/json'
        },
        timeout: 10000
      });
    } catch (error) {
      console.error('[WHATSAPP-ALERT] Send failed:', error.message);
    }
  }
}

module.exports = WhatsAppAlert;
```

### automation/event-bus.js

```javascript
// ============================================================================
// EVENT BUS — Central Nervous System of metals-desk-os
// ============================================================================
// All engines communicate through this event-driven bus.
// Events flow: PRICE → STRUCTURE → LIQUIDITY → MACRO → RISK → EXECUTION
// ============================================================================

const EventEmitter = require('eventemitter3');
const winston = require('winston');
const fs = require('fs');
const path = require('path');

// --- Logger Setup ---
const logger = winston.createLogger({
  level: 'info',
  format: winston.format.combine(
    winston.format.timestamp(),
    winston.format.printf(({ timestamp, level, message, ...meta }) => {
      return `[${timestamp}] [${level.toUpperCase()}] ${message} ${Object.keys(meta).length ? JSON.stringify(meta) : ''}`;
    })
  ),
  transports: [
    new winston.transports.Console(),
    new winston.transports.File({ filename: path.join(__dirname, '../data/desk-os.log'), maxsize: 5242880, maxFiles: 5 })
  ]
});

class EventBus extends EventEmitter {
  constructor() {
    super();
    this.eventLog = [];
    this.maxLogSize = 10000;
    this.started = false;
    this.systemMode = 1; // 1=Advisory, 2=Semi, 3=Full, 4=RiskOff

    // --- Register all system events ---
    this.EVENTS = {
      // Price events
      PRICE_UPDATE:        'price.update',
      PRICE_TICK:          'price.tick',

      // Session events
      SESSION_OPEN:        'session.open',
      SESSION_CLOSE:       'session.close',
      SESSION_CHANGE:      'session.change',

      // Structure events
      STRUCTURE_HH:        'structure.hh',
      STRUCTURE_HL:        'structure.hl',
      STRUCTURE_LH:        'structure.lh',
      STRUCTURE_LL:        'structure.ll',
      STRUCTURE_BOS:       'structure.bos',
      STRUCTURE_CHOCH:     'structure.choch',
      STRUCTURE_SHIFT:     'structure.shift',
      STRUCTURE_COMPRESSION: 'structure.compression',
      STRUCTURE_EXPANSION: 'structure.expansion',

      // Liquidity events
      LIQUIDITY_SWEEP:     'liquidity.sweep',
      LIQUIDITY_POOL:      'liquidity.pool.detected',
      LIQUIDITY_EQH:       'liquidity.equal.highs',
      LIQUIDITY_EQL:       'liquidity.equal.lows',

      // Bias events
      BIAS_UPDATE:         'bias.update',
      BIAS_FLIP:           'bias.flip',
      BIAS_CONFLICT:       'bias.conflict',

      // Macro events
      MACRO_UPDATE:        'macro.update',
      MACRO_NEWS_ALERT:    'macro.news.alert',
      MACRO_NEWS_BLOCK:    'macro.news.block',
      MACRO_DXY_SHIFT:     'macro.dxy.shift',

      // Risk events
      RISK_CHECK_PASS:     'risk.check.pass',
      RISK_CHECK_FAIL:     'risk.check.fail',
      RISK_HALT:           'risk.halt',
      RISK_RESUME:         'risk.resume',
      RISK_DRAWDOWN_WARN:  'risk.drawdown.warn',
      RISK_DAILY_LIMIT:    'risk.daily.limit',

      // Volatility events
      VOLATILITY_UPDATE:   'volatility.update',
      VOLATILITY_SPIKE:    'volatility.spike',
      VOLATILITY_LOW:      'volatility.low',

      // Execution events
      EXECUTION_SIGNAL:    'execution.signal',
      EXECUTION_ENTRY:     'execution.entry',
      EXECUTION_REJECTED:  'execution.rejected',

      // Broker/Order events
      ORDER_SENT:          'order.sent',
      ORDER_FILLED:        'order.filled',
      ORDER_REJECTED:      'order.rejected',
      ORDER_PARTIAL_CLOSE: 'order.partial.close',
      ORDER_MOVE_BE:       'order.move.breakeven',
      ORDER_TRAIL:         'order.trail',
      ORDER_CLOSED:        'order.closed',
      ORDER_ERROR:         'order.error',

      // Performance events
      PERFORMANCE_UPDATE:  'performance.update',
      PERFORMANCE_REPORT:  'performance.report',

      // Alert events
      ALERT_TRADE:         'alert.trade',
      ALERT_RISK:          'alert.risk',
      ALERT_SYSTEM:        'alert.system',

      // System events
      SYSTEM_START:        'system.start',
      SYSTEM_STOP:         'system.stop',
      SYSTEM_MODE_CHANGE:  'system.mode.change',
      SYSTEM_ERROR:        'system.error',
      SYSTEM_HEARTBEAT:    'system.heartbeat'
    };

    this._setupInternalListeners();
  }

  // --- Internal Listeners ---
  _setupInternalListeners() {
    // Log every event
    const allEvents = Object.values(this.EVENTS);
    allEvents.forEach(eventName => {
      this.on(eventName, (data) => {
        this._logEvent(eventName, data);
      });
    });

    // Safety: halt on critical events
    this.on(this.EVENTS.RISK_HALT, (data) => {
      logger.warn('RISK HALT TRIGGERED', data);
      this.systemMode = 4; // Force Risk-Off
    });

    this.on(this.EVENTS.SYSTEM_ERROR, (data) => {
      logger.error('SYSTEM ERROR', data);
    });
  }

  // --- Event Logging ---
  _logEvent(eventName, data) {
    const entry = {
      timestamp: new Date().toISOString(),
      event: eventName,
      data: data || {}
    };
    this.eventLog.push(entry);
    if (this.eventLog.length > this.maxLogSize) {
      this.eventLog = this.eventLog.slice(-this.maxLogSize / 2);
    }
    logger.info(`EVENT: ${eventName}`, { data: typeof data === 'object' ? JSON.stringify(data).substring(0, 200) : data });
  }

  // --- Publish (typed emit) ---
  publish(eventName, data = {}) {
    const enrichedData = {
      ...data,
      _ts: Date.now(),
      _mode: this.systemMode
    };
    this.emit(eventName, enrichedData);
  }

  // --- System Mode ---
  setMode(mode) {
    const oldMode = this.systemMode;
    this.systemMode = mode;
    const modeNames = { 1: 'Advisory', 2: 'Semi-Automated', 3: 'Fully-Automated', 4: 'Risk-Off' };
    logger.info(`MODE CHANGE: ${modeNames[oldMode]} → ${modeNames[mode]}`);
    this.publish(this.EVENTS.SYSTEM_MODE_CHANGE, { oldMode, newMode: mode, modeName: modeNames[mode] });
  }

  getMode() {
    return this.systemMode;
  }

  isAutoMode() {
    return this.systemMode === 3;
  }

  isTradingAllowed() {
    return this.systemMode === 2 || this.systemMode === 3;
  }

  // --- Get Recent Events ---
  getRecentEvents(count = 50, filterType = null) {
    let events = this.eventLog;
    if (filterType) {
      events = events.filter(e => e.event.startsWith(filterType));
    }
    return events.slice(-count);
  }

  // --- Health Check ---
  getHealth() {
    return {
      started: this.started,
      mode: this.systemMode,
      totalEvents: this.eventLog.length,
      lastEvent: this.eventLog.length > 0 ? this.eventLog[this.eventLog.length - 1] : null,
      listenerCount: this.eventNames().length,
      uptime: process.uptime()
    };
  }
}

// Singleton
const bus = new EventBus();

module.exports = bus;
module.exports.EventBus = EventBus;
module.exports.EVENTS = bus.EVENTS;
```

### automation/news-monitor.js

```javascript
// ============================================================================
// NEWS MONITOR — Economic Calendar & News Event Tracking
// ============================================================================
// Monitors upcoming high-impact events (FOMC, NFP, CPI, etc.)
// Blocks execution when high-impact news is within 20 minutes
// Emits: macro.news.alert, macro.news.block
// ============================================================================

const bus = require('./event-bus');
const { EVENTS } = bus;

class NewsMonitor {
  constructor(config = {}) {
    this.config = {
      blockMinutesBefore: config.blockMinutesBefore || 20,
      blockMinutesAfter: config.blockMinutesAfter || 10,
      checkIntervalMs: config.checkIntervalMs || 60000,
      newsApiKey: config.newsApiKey || process.env.NEWS_API_KEY || '',
      ...config
    };

    this.upcomingEvents = [];
    this.isBlocking = false;
    this.blockReason = null;
    this.checkInterval = null;

    // --- High Impact Events (static fallback calendar) ---
    this.highImpactKeywords = [
      'FOMC', 'Fed Rate Decision', 'Non-Farm Payrolls', 'NFP',
      'CPI', 'Core CPI', 'PPI', 'PCE', 'Core PCE',
      'GDP', 'Unemployment Rate', 'Jobless Claims',
      'ISM Manufacturing', 'ISM Services', 'Retail Sales',
      'Jackson Hole', 'ECB Rate Decision', 'BOE Rate Decision',
      'Powell Speech', 'Lagarde Speech'
    ];

    // Metals-specific events
    this.metalsImpactKeywords = [
      'Gold Reserve', 'PBOC Gold', 'Central Bank Gold',
      'Silver Fix', 'LBMA', 'COMEX Delivery',
      'Treasury Auction', 'Bond Auction'
    ];
  }

  // --- Start Monitoring ---
  start() {
    this.checkInterval = setInterval(() => this.evaluate(), this.config.checkIntervalMs);
    this.evaluate(); // Immediate check
    console.log('[NEWS-MONITOR] Started, blocking window:', this.config.blockMinutesBefore, 'min before,', this.config.blockMinutesAfter, 'min after');
  }

  stop() {
    if (this.checkInterval) clearInterval(this.checkInterval);
    console.log('[NEWS-MONITOR] Stopped');
  }

  // --- Load Calendar (API or manual) ---
  async loadCalendar() {
    try {
      // Try fetching from Forex Factory or similar API
      if (this.config.newsApiKey) {
        const axios = require('axios');
        // Example endpoint — replace with your actual calendar API
        const resp = await axios.get('https://nfs.faireconomy.media/ff_calendar_thisweek.json', {
          timeout: 5000
        });

        if (resp.data && Array.isArray(resp.data)) {
          this.upcomingEvents = resp.data
            .filter(e => e.impact === 'High' || e.impact === 'Holiday')
            .map(e => ({
              title: e.title,
              country: e.country,
              impact: e.impact,
              date: new Date(e.date),
              forecast: e.forecast,
              previous: e.previous,
              isMetalsRelevant: this._isMetalsRelevant(e.title)
            }));
          console.log('[NEWS-MONITOR] Loaded', this.upcomingEvents.length, 'high-impact events');
          return;
        }
      }
    } catch (error) {
      console.warn('[NEWS-MONITOR] Calendar API failed, using manual events:', error.message);
    }

    // Fallback: empty (user can manually add events)
    this.upcomingEvents = [];
  }

  // --- Add Manual Event ---
  addEvent(title, dateTime, impact = 'High') {
    this.upcomingEvents.push({
      title,
      date: new Date(dateTime),
      impact,
      country: 'USD',
      isMetalsRelevant: this._isMetalsRelevant(title)
    });
    this.upcomingEvents.sort((a, b) => a.date - b.date);
  }

  // --- Evaluate News Proximity ---
  evaluate() {
    const now = Date.now();
    const blockBefore = this.config.blockMinutesBefore * 60 * 1000;
    const blockAfter = this.config.blockMinutesAfter * 60 * 1000;

    let shouldBlock = false;
    let blockEvent = null;

    for (const event of this.upcomingEvents) {
      const eventTime = event.date.getTime();
      const timeDiff = eventTime - now;

      // Within blocking window
      if (timeDiff > -blockAfter && timeDiff < blockBefore) {
        shouldBlock = true;
        blockEvent = event;
        break;
      }

      // Alert: upcoming in next 60 minutes
      if (timeDiff > 0 && timeDiff < 60 * 60 * 1000) {
        const minutesAway = Math.round(timeDiff / 60000);
        bus.publish(EVENTS.MACRO_NEWS_ALERT, {
          event: event.title,
          minutesAway,
          impact: event.impact,
          isMetalsRelevant: event.isMetalsRelevant
        });
      }
    }

    // State change: blocking
    if (shouldBlock && !this.isBlocking) {
      this.isBlocking = true;
      this.blockReason = blockEvent;
      bus.publish(EVENTS.MACRO_NEWS_BLOCK, {
        event: blockEvent.title,
        reason: `High-impact event within ${this.config.blockMinutesBefore} minutes`,
        blockUntil: new Date(blockEvent.date.getTime() + blockAfter).toISOString()
      });
      bus.publish(EVENTS.ALERT_RISK, {
        type: 'news_block',
        message: `TRADING BLOCKED: ${blockEvent.title} imminent`
      });
    }

    // State change: unblocking
    if (!shouldBlock && this.isBlocking) {
      this.isBlocking = false;
      this.blockReason = null;
      bus.publish(EVENTS.ALERT_SYSTEM, {
        type: 'news_clear',
        message: 'News block lifted — trading resumed'
      });
    }

    // Clean up past events
    this.upcomingEvents = this.upcomingEvents.filter(e => e.date.getTime() > now - 3600000);

    return this.getState();
  }

  // --- Check if event is metals-relevant ---
  _isMetalsRelevant(title) {
    const combined = [...this.highImpactKeywords, ...this.metalsImpactKeywords];
    return combined.some(kw => title.toLowerCase().includes(kw.toLowerCase()));
  }

  // --- State ---
  getState() {
    return {
      isBlocking: this.isBlocking,
      blockReason: this.blockReason ? this.blockReason.title : null,
      upcomingCount: this.upcomingEvents.length,
      nextEvent: this.upcomingEvents.length > 0 ? {
        title: this.upcomingEvents[0].title,
        date: this.upcomingEvents[0].date.toISOString(),
        minutesAway: Math.round((this.upcomingEvents[0].date.getTime() - Date.now()) / 60000)
      } : null
    };
  }

  isTradingBlocked() {
    return this.isBlocking;
  }
}

module.exports = NewsMonitor;
```

### automation/price-feed.js

```javascript
// ============================================================================
// PRICE FEED — Real-Time Price Data Provider
// ============================================================================
// Connects to MT5 via MetaAPI for live tick data and OHLCV candles.
// Emits: price.update, price.tick
// ============================================================================

const bus = require('./event-bus');
const { EVENTS } = bus;

class PriceFeed {
  constructor(config = {}) {
    this.config = {
      instruments: config.instruments || ['XAUUSD', 'XAGUSD'],
      pollingIntervalMs: config.pollingIntervalMs || 1000,
      candleTimeframes: config.candleTimeframes || ['M5', 'M15', 'H1', 'H4', 'D1', 'W1'],
      metaApiToken: config.metaApiToken || process.env.METAAPI_TOKEN || '',
      accountId: config.accountId || process.env.MT5_ACCOUNT_ID || '',
      ...config
    };

    this.connection = null;
    this.account = null;
    this.running = false;
    this.lastPrices = {};
    this.candles = {};       // { XAUUSD: { M5: [...], H1: [...] } }
    this.tickBuffer = {};    // Recent ticks for spread calculation
    this.pollInterval = null;

    // Initialize candle storage
    this.config.instruments.forEach(inst => {
      this.candles[inst] = {};
      this.tickBuffer[inst] = [];
      this.lastPrices[inst] = null;
      this.config.candleTimeframes.forEach(tf => {
        this.candles[inst][tf] = [];
      });
    });
  }

  // --- Initialize MetaAPI Connection ---
  async initialize() {
    try {
      const MetaApi = require('metaapi.cloud-sdk').default;
      const api = new MetaApi(this.config.metaApiToken);
      this.account = await api.metatraderAccountApi.getAccount(this.config.accountId);

      // Wait for deployment
      if (this.account.state !== 'DEPLOYED') {
        await this.account.deploy();
        await this.account.waitDeployed();
      }

      this.connection = this.account.getStreamingConnection();
      await this.connection.connect();
      await this.connection.waitSynchronized();

      // Subscribe to symbols
      for (const symbol of this.config.instruments) {
        await this.connection.subscribeToMarketData(symbol, [
          { type: 'quotes' },
          { type: 'candles', timeframe: '1m' }
        ]);
      }

      bus.publish(EVENTS.ALERT_SYSTEM, { type: 'price_feed', message: 'Price feed connected to MT5' });
      return true;
    } catch (error) {
      console.error('[PRICE-FEED] MetaAPI init failed:', error.message);
      bus.publish(EVENTS.SYSTEM_ERROR, { engine: 'price-feed', error: error.message });
      return false;
    }
  }

  // --- Start Polling Loop ---
  async start() {
    this.running = true;

    // Initial candle load
    await this.loadHistoricalCandles();

    // Polling loop
    this.pollInterval = setInterval(async () => {
      if (!this.running) return;
      await this.poll();
    }, this.config.pollingIntervalMs);

    console.log('[PRICE-FEED] Started polling every', this.config.pollingIntervalMs, 'ms');
  }

  stop() {
    this.running = false;
    if (this.pollInterval) clearInterval(this.pollInterval);
    console.log('[PRICE-FEED] Stopped');
  }

  // --- Poll Current Prices ---
  async poll() {
    try {
      for (const symbol of this.config.instruments) {
        let price = null;

        if (this.connection) {
          // Live from MetaAPI
          const terminalState = this.connection.terminalState;
          const quote = terminalState.price(symbol);
          if (quote) {
            price = {
              symbol,
              bid: quote.bid,
              ask: quote.ask,
              spread: parseFloat((quote.ask - quote.bid).toFixed(symbol === 'XAUUSD' ? 2 : 4)),
              mid: parseFloat(((quote.bid + quote.ask) / 2).toFixed(symbol === 'XAUUSD' ? 2 : 4)),
              timestamp: new Date().toISOString(),
              source: 'metaapi'
            };
          }
        }

        // Fallback: Simulated / Cached
        if (!price) {
          price = this._getSimulatedPrice(symbol);
        }

        if (price) {
          this.lastPrices[symbol] = price;
          this._addToTickBuffer(symbol, price);

          bus.publish(EVENTS.PRICE_TICK, price);
          bus.publish(EVENTS.PRICE_UPDATE, {
            symbol,
            price,
            candles: this.candles[symbol],
            spreadInfo: this.getSpreadStats(symbol)
          });
        }
      }
    } catch (error) {
      bus.publish(EVENTS.SYSTEM_ERROR, { engine: 'price-feed', error: error.message });
    }
  }

  // --- Load Historical Candles ---
  async loadHistoricalCandles() {
    try {
      if (!this.connection) {
        console.log('[PRICE-FEED] No connection, using empty candle data');
        return;
      }

      for (const symbol of this.config.instruments) {
        for (const tf of this.config.candleTimeframes) {
          const metaApiTf = this._mapTimeframe(tf);
          const candles = await this.connection.getCandles(symbol, metaApiTf, new Date(Date.now() - 30 * 24 * 60 * 60 * 1000));

          if (candles && candles.length > 0) {
            this.candles[symbol][tf] = candles.map(c => ({
              time: new Date(c.time).getTime(),
              open: c.open,
              high: c.high,
              low: c.low,
              close: c.close,
              volume: c.tickVolume || 0
            }));
          }
        }
      }
      console.log('[PRICE-FEED] Historical candles loaded');
    } catch (error) {
      console.error('[PRICE-FEED] Historical candle load failed:', error.message);
    }
  }

  // --- Get Latest Price ---
  getPrice(symbol) {
    return this.lastPrices[symbol] || null;
  }

  // --- Get Candles ---
  getCandles(symbol, timeframe, count = 200) {
    const candles = this.candles[symbol]?.[timeframe] || [];
    return candles.slice(-count);
  }

  // --- Spread Statistics ---
  getSpreadStats(symbol) {
    const ticks = this.tickBuffer[symbol] || [];
    if (ticks.length < 2) return { current: 0, avg: 0, max: 0, isWide: false };

    const spreads = ticks.map(t => t.spread);
    const current = spreads[spreads.length - 1];
    const avg = spreads.reduce((a, b) => a + b, 0) / spreads.length;
    const max = Math.max(...spreads);
    const stdDev = Math.sqrt(spreads.reduce((s, v) => s + Math.pow(v - avg, 2), 0) / spreads.length);

    return {
      current,
      avg: parseFloat(avg.toFixed(2)),
      max,
      stdDev: parseFloat(stdDev.toFixed(2)),
      isWide: current > avg + 2 * stdDev,
      sampleSize: ticks.length
    };
  }

  // --- Tick Buffer Management ---
  _addToTickBuffer(symbol, price) {
    this.tickBuffer[symbol].push(price);
    if (this.tickBuffer[symbol].length > 500) {
      this.tickBuffer[symbol] = this.tickBuffer[symbol].slice(-250);
    }
  }

  // --- Simulated Price (for testing / no connection) ---
  _getSimulatedPrice(symbol) {
    const basePrices = { XAUUSD: 5030.00, XAGUSD: 81.00 };
    const base = basePrices[symbol] || 5030;
    const noise = (Math.random() - 0.5) * (symbol === 'XAUUSD' ? 10 : 1.5);
    const decimals = symbol === 'XAUUSD' ? 2 : 4;
    const bid = parseFloat((base + noise).toFixed(decimals));
    const spreadSize = symbol === 'XAUUSD' ? 0.50 : 0.08;
    const ask = parseFloat((bid + spreadSize).toFixed(decimals));

    return {
      symbol,
      bid,
      ask,
      spread: parseFloat((ask - bid).toFixed(decimals)),
      mid: parseFloat(((bid + ask) / 2).toFixed(decimals)),
      timestamp: new Date().toISOString(),
      source: 'simulated'
    };
  }

  // --- Map Timeframe to MetaAPI format ---
  _mapTimeframe(tf) {
    const map = { 'M1': '1m', 'M5': '5m', 'M15': '15m', 'H1': '1h', 'H4': '4h', 'D1': '1d', 'W1': '1w' };
    return map[tf] || '1h';
  }
}

module.exports = PriceFeed;
```

### automation/scheduler.js

```javascript
// ============================================================================
// SCHEDULER — Cron-Based Task Scheduling
// ============================================================================
// Handles daily resets, report generation, and periodic tasks.
// ============================================================================

const cron = require('node-cron');
const bus = require('./event-bus');
const { EVENTS } = bus;

class Scheduler {
  constructor(config = {}) {
    this.config = config;
    this.jobs = [];
    this.running = false;
  }

  start() {
    this.running = true;

    // --- Daily Reset at 00:00 UTC (Sunday-Friday) ---
    this._addJob('0 0 * * 0-5', 'daily-reset', () => {
      bus.publish(EVENTS.ALERT_SYSTEM, { type: 'scheduler', message: 'Daily reset triggered' });
      bus.publish('scheduler.daily.reset', { timestamp: new Date().toISOString() });
    });

    // --- Pre-London Prep at 06:30 UTC ---
    this._addJob('30 6 * * 1-5', 'pre-london', () => {
      bus.publish(EVENTS.ALERT_SYSTEM, { type: 'scheduler', message: 'Pre-London session prep' });
      bus.publish('scheduler.pre.london', { timestamp: new Date().toISOString() });
    });

    // --- Pre-NY Prep at 11:30 UTC ---
    this._addJob('30 11 * * 1-5', 'pre-ny', () => {
      bus.publish(EVENTS.ALERT_SYSTEM, { type: 'scheduler', message: 'Pre-NY session prep' });
      bus.publish('scheduler.pre.ny', { timestamp: new Date().toISOString() });
    });

    // --- EOD Performance Report at 21:00 UTC ---
    this._addJob('0 21 * * 1-5', 'eod-report', () => {
      bus.publish(EVENTS.PERFORMANCE_REPORT, { type: 'eod', timestamp: new Date().toISOString() });
    });

    // --- Weekly Report Sunday 22:00 UTC ---
    this._addJob('0 22 * * 0', 'weekly-report', () => {
      bus.publish(EVENTS.PERFORMANCE_REPORT, { type: 'weekly', timestamp: new Date().toISOString() });
    });

    // --- Heartbeat every 60 seconds ---
    this._addJob('* * * * *', 'heartbeat', () => {
      bus.publish(EVENTS.SYSTEM_HEARTBEAT, {
        timestamp: new Date().toISOString(),
        mode: bus.getMode(),
        uptime: process.uptime()
      });
    });

    // --- Macro check every 15 minutes ---
    this._addJob('*/15 * * * *', 'macro-check', () => {
      bus.publish('scheduler.macro.check', { timestamp: new Date().toISOString() });
    });

    console.log('[SCHEDULER] Started with', this.jobs.length, 'jobs');
  }

  stop() {
    this.running = false;
    this.jobs.forEach(j => j.task.stop());
    this.jobs = [];
    console.log('[SCHEDULER] Stopped');
  }

  _addJob(cronExpr, name, handler) {
    const task = cron.schedule(cronExpr, handler, { timezone: 'UTC' });
    this.jobs.push({ name, cronExpr, task });
  }

  getJobs() {
    return this.jobs.map(j => ({ name: j.name, cron: j.cronExpr }));
  }
}

module.exports = Scheduler;
```

### automation/session-engine.js

```javascript
// ============================================================================
// SESSION ENGINE — Trading Session Awareness
// ============================================================================
// Tracks Asian, London, and New York sessions.
// Emits: session.open, session.close, session.change
// Key for execution filtering: only trade during London + NY overlap
// ============================================================================

const bus = require('./event-bus');
const { EVENTS } = bus;

class SessionEngine {
  constructor(config = {}) {
    this.config = {
      // Session times in UTC
      sessions: {
        Asian:  { open: 0,  close: 8,  label: 'Asian',  color: '#FFD700' },
        London: { open: 7,  close: 16, label: 'London', color: '#4169E1' },
        NewYork: { open: 12, close: 21, label: 'New York', color: '#DC143C' }
      },
      // Key trading windows
      killZones: {
        AsianKZ:     { start: 0,  end: 3,   label: 'Asian Kill Zone' },
        LondonOpen:  { start: 7,  end: 10,  label: 'London Open KZ' },
        NYOpen:      { start: 12, end: 15,  label: 'NY Open KZ' },
        LondonClose: { start: 14, end: 16,  label: 'London Close KZ' }
      },
      ...config
    };

    this.currentSession = null;
    this.currentKillZone = null;
    this.sessionHighs = {};  // { London: { XAUUSD: 5045 } }
    this.sessionLows = {};
    this.previousDayHigh = {};
    this.previousDayLow = {};
    this.previousWeekHigh = {};
    this.previousWeekLow = {};
    this.checkInterval = null;
  }

  // --- Start Session Monitoring ---
  start() {
    // Check every 30 seconds
    this.checkInterval = setInterval(() => this.evaluate(), 30000);
    this.evaluate(); // Immediate check

    // Listen for price updates to track session highs/lows
    bus.on(EVENTS.PRICE_UPDATE, (data) => this._trackSessionHL(data));

    console.log('[SESSION-ENGINE] Started');
  }

  stop() {
    if (this.checkInterval) clearInterval(this.checkInterval);
    console.log('[SESSION-ENGINE] Stopped');
  }

  // --- Evaluate Current Session ---
  evaluate() {
    const now = new Date();
    const utcHour = now.getUTCHours();
    const utcMinute = now.getUTCMinutes();
    const utcDecimal = utcHour + utcMinute / 60;

    // Determine active sessions
    const activeSessions = [];
    for (const [name, sess] of Object.entries(this.config.sessions)) {
      if (utcDecimal >= sess.open && utcDecimal < sess.close) {
        activeSessions.push(name);
      }
    }

    // Determine active kill zones
    const activeKillZones = [];
    for (const [name, kz] of Object.entries(this.config.killZones)) {
      if (utcDecimal >= kz.start && utcDecimal < kz.end) {
        activeKillZones.push({ name, label: kz.label });
      }
    }

    // Primary session (priority: NY > London > Asian)
    let primarySession = null;
    if (activeSessions.includes('NewYork')) primarySession = 'NewYork';
    else if (activeSessions.includes('London')) primarySession = 'London';
    else if (activeSessions.includes('Asian')) primarySession = 'Asian';

    // Detect session change
    if (primarySession !== this.currentSession) {
      const oldSession = this.currentSession;

      // Close old session
      if (oldSession) {
        bus.publish(EVENTS.SESSION_CLOSE, {
          session: oldSession,
          highs: this.sessionHighs[oldSession] || {},
          lows: this.sessionLows[oldSession] || {}
        });
      }

      // Open new session
      this.currentSession = primarySession;
      if (primarySession) {
        this.sessionHighs[primarySession] = {};
        this.sessionLows[primarySession] = {};
        bus.publish(EVENTS.SESSION_OPEN, { session: primarySession, activeSessions, activeKillZones });
      }

      bus.publish(EVENTS.SESSION_CHANGE, {
        from: oldSession,
        to: primarySession,
        activeSessions,
        activeKillZones,
        isOverlap: activeSessions.length > 1,
        utcHour,
        utcMinute
      });
    }

    // Update kill zone
    this.currentKillZone = activeKillZones.length > 0 ? activeKillZones[0] : null;

    return this.getState();
  }

  // --- Track Session Highs/Lows ---
  _trackSessionHL(data) {
    if (!data.price || !this.currentSession) return;

    const symbol = data.symbol || data.price.symbol;
    const mid = data.price.mid;

    if (!this.sessionHighs[this.currentSession]) this.sessionHighs[this.currentSession] = {};
    if (!this.sessionLows[this.currentSession]) this.sessionLows[this.currentSession] = {};

    const currHigh = this.sessionHighs[this.currentSession][symbol];
    const currLow = this.sessionLows[this.currentSession][symbol];

    if (!currHigh || mid > currHigh) this.sessionHighs[this.currentSession][symbol] = mid;
    if (!currLow || mid < currLow) this.sessionLows[this.currentSession][symbol] = mid;
  }

  // --- Update Previous Day/Week Levels ---
  updateDailyLevels(symbol, high, low) {
    this.previousDayHigh[symbol] = high;
    this.previousDayLow[symbol] = low;
  }

  updateWeeklyLevels(symbol, high, low) {
    this.previousWeekHigh[symbol] = high;
    this.previousWeekLow[symbol] = low;
  }

  // --- State Getters ---
  getState() {
    return {
      currentSession: this.currentSession,
      currentKillZone: this.currentKillZone,
      sessionHighs: this.sessionHighs,
      sessionLows: this.sessionLows,
      previousDayHigh: this.previousDayHigh,
      previousDayLow: this.previousDayLow,
      previousWeekHigh: this.previousWeekHigh,
      previousWeekLow: this.previousWeekLow,
      isLondon: this.currentSession === 'London',
      isNY: this.currentSession === 'NewYork',
      isAsian: this.currentSession === 'Asian',
      isKillZone: this.currentKillZone !== null,
      isLondonNYOverlap: this.currentSession === 'NewYork' && this._isInRange(12, 16)
    };
  }

  isValidTradingSession() {
    return this.currentSession === 'London' || this.currentSession === 'NewYork';
  }

  isKillZoneActive() {
    return this.currentKillZone !== null;
  }

  _isInRange(start, end) {
    const h = new Date().getUTCHours();
    return h >= start && h < end;
  }

  // --- Get Key Levels ---
  getKeyLevels(symbol) {
    const levels = [];

    // Previous day
    if (this.previousDayHigh[symbol]) levels.push({ type: 'PDH', price: this.previousDayHigh[symbol] });
    if (this.previousDayLow[symbol]) levels.push({ type: 'PDL', price: this.previousDayLow[symbol] });

    // Previous week
    if (this.previousWeekHigh[symbol]) levels.push({ type: 'PWH', price: this.previousWeekHigh[symbol] });
    if (this.previousWeekLow[symbol]) levels.push({ type: 'PWL', price: this.previousWeekLow[symbol] });

    // Session highs/lows
    for (const [session, highs] of Object.entries(this.sessionHighs)) {
      if (highs[symbol]) levels.push({ type: `${session}H`, price: highs[symbol] });
    }
    for (const [session, lows] of Object.entries(this.sessionLows)) {
      if (lows[symbol]) levels.push({ type: `${session}L`, price: lows[symbol] });
    }

    return levels.sort((a, b) => b.price - a.price);
  }
}

module.exports = SessionEngine;
```

### broker/mt5-connector.js

```javascript
// ============================================================================
// MT5 CONNECTOR — MetaAPI Broker Integration
// ============================================================================
// Capabilities: Open position, Partial close, Move to break-even,
//               Trail by structure, Close all on risk event
// Failsafe: API error → cancel retry, Order rejected → alert + log
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class MT5Connector {
  constructor(config = {}) {
    this.config = {
      metaApiToken: config.metaApiToken || process.env.METAAPI_TOKEN || '',
      accountId: config.accountId || process.env.MT5_ACCOUNT_ID || '',
      maxRetries: config.maxRetries || 1,  // Failsafe: minimal retries
      retryDelayMs: config.retryDelayMs || 2000,
      slippage: config.slippage || 10,     // Max slippage in points
      ...config
    };

    this.connection = null;
    this.account = null;
    this.connected = false;
    this.openOrders = new Map();
  }

  // --- Initialize Connection ---
  async connect() {
    try {
      const MetaApi = require('metaapi.cloud-sdk').default;
      const api = new MetaApi(this.config.metaApiToken);
      this.account = await api.metatraderAccountApi.getAccount(this.config.accountId);

      if (this.account.state !== 'DEPLOYED') {
        await this.account.deploy();
        await this.account.waitDeployed();
      }

      this.connection = this.account.getRPCConnection();
      await this.connection.connect();
      await this.connection.waitSynchronized();
      this.connected = true;

      bus.publish(EVENTS.ALERT_SYSTEM, { type: 'broker', message: 'MT5 Connector: Connected' });
      return true;
    } catch (error) {
      console.error('[MT5-CONNECTOR] Connection failed:', error.message);
      this.connected = false;
      bus.publish(EVENTS.ORDER_ERROR, { error: error.message, action: 'connect' });
      return false;
    }
  }

  // --- Open Position ---
  async openPosition(params) {
    const { symbol, direction, lots, stopLoss, takeProfits, comment } = params;

    if (!this.connected) {
      const err = { error: 'Not connected to MT5', params };
      bus.publish(EVENTS.ORDER_ERROR, err);
      return err;
    }

    try {
      const actionType = direction === 'long' ? 'ORDER_TYPE_BUY' : 'ORDER_TYPE_SELL';

      // Use TP1 as the initial TP (we manage partials ourselves)
      const tp1 = takeProfits && takeProfits.length > 0 ? takeProfits[0].price : undefined;

      const result = await this.connection.createMarketBuyOrder(
        symbol,
        lots,
        stopLoss,
        tp1,
        {
          comment: comment || 'metals-desk-os',
          clientId: `MDO_${Date.now()}`,
          slippage: this.config.slippage
        }
      );

      if (result && result.orderId) {
        const order = {
          orderId: result.orderId,
          positionId: result.positionId,
          symbol,
          direction,
          lots,
          entryPrice: result.openPrice,
          stopLoss,
          takeProfits,
          currentTP: 0, // Index of current TP target
          openTime: new Date().toISOString(),
          status: 'open',
          partialCloses: []
        };

        this.openOrders.set(result.positionId || result.orderId, order);

        bus.publish(EVENTS.ORDER_FILLED, order);
        bus.publish(EVENTS.ALERT_TRADE, {
          type: 'TRADE_OPENED',
          ...order
        });

        return order;
      } else {
        const rejection = { error: 'Order not filled', result };
        bus.publish(EVENTS.ORDER_REJECTED, rejection);
        return rejection;
      }
    } catch (error) {
      const err = { error: error.message, action: 'openPosition', params };
      bus.publish(EVENTS.ORDER_ERROR, err);
      bus.publish(EVENTS.ALERT_RISK, { type: 'ORDER_ERROR', message: `Order failed: ${error.message}` });
      return err;
    }
  }

  // --- Partial Close ---
  async partialClose(positionId, closePercent) {
    try {
      const order = this.openOrders.get(positionId);
      if (!order) return { error: 'Position not found' };

      const closeLots = parseFloat((order.lots * closePercent).toFixed(2));
      if (closeLots < 0.01) return { error: 'Close size too small' };

      const result = await this.connection.closePositionPartially(positionId, closeLots);

      order.lots -= closeLots;
      order.partialCloses.push({
        lots: closeLots,
        time: new Date().toISOString(),
        percent: closePercent
      });

      bus.publish(EVENTS.ORDER_PARTIAL_CLOSE, {
        positionId,
        closedLots: closeLots,
        remainingLots: order.lots,
        tpLevel: order.currentTP
      });

      return { success: true, closedLots: closeLots, remainingLots: order.lots };
    } catch (error) {
      bus.publish(EVENTS.ORDER_ERROR, { error: error.message, action: 'partialClose', positionId });
      return { error: error.message };
    }
  }

  // --- Move Stop to Break-Even ---
  async moveToBreakeven(positionId, buffer = 1) {
    try {
      const order = this.openOrders.get(positionId);
      if (!order) return { error: 'Position not found' };

      const newSL = order.direction === 'long'
        ? order.entryPrice + buffer
        : order.entryPrice - buffer;

      await this.connection.modifyPosition(positionId, newSL, order.takeProfits?.[order.currentTP]?.price);

      order.stopLoss = newSL;

      bus.publish(EVENTS.ORDER_MOVE_BE, {
        positionId,
        newSL,
        entryPrice: order.entryPrice
      });

      return { success: true, newSL };
    } catch (error) {
      bus.publish(EVENTS.ORDER_ERROR, { error: error.message, action: 'moveToBreakeven', positionId });
      return { error: error.message };
    }
  }

  // --- Trail Stop by Structure ---
  async trailStop(positionId, newStopLevel) {
    try {
      const order = this.openOrders.get(positionId);
      if (!order) return { error: 'Position not found' };

      // Only trail in favorable direction
      if (order.direction === 'long' && newStopLevel <= order.stopLoss) return { skip: true };
      if (order.direction === 'short' && newStopLevel >= order.stopLoss) return { skip: true };

      await this.connection.modifyPosition(positionId, newStopLevel);

      const oldSL = order.stopLoss;
      order.stopLoss = newStopLevel;

      bus.publish(EVENTS.ORDER_TRAIL, {
        positionId,
        oldSL,
        newSL: newStopLevel,
        direction: order.direction
      });

      return { success: true, newSL: newStopLevel };
    } catch (error) {
      bus.publish(EVENTS.ORDER_ERROR, { error: error.message, action: 'trailStop', positionId });
      return { error: error.message };
    }
  }

  // --- Close All Positions (Risk Emergency) ---
  async closeAll(reason = 'risk_event') {
    const results = [];
    for (const [posId, order] of this.openOrders) {
      try {
        await this.connection.closePosition(posId);
        order.status = 'closed';
        order.closeReason = reason;
        results.push({ positionId: posId, status: 'closed' });
        bus.publish(EVENTS.ORDER_CLOSED, { positionId: posId, reason });
      } catch (error) {
        results.push({ positionId: posId, error: error.message });
      }
    }
    this.openOrders.clear();
    bus.publish(EVENTS.ALERT_RISK, { type: 'ALL_CLOSED', reason, count: results.length });
    return results;
  }

  // --- Get Account Info ---
  async getAccountInfo() {
    if (!this.connected) return null;
    try {
      const info = await this.connection.getAccountInformation();
      return {
        balance: info.balance,
        equity: info.equity,
        margin: info.margin,
        freeMargin: info.freeMargin,
        leverage: info.leverage,
        currency: info.currency
      };
    } catch (error) {
      return null;
    }
  }

  // --- Get Open Positions ---
  async getPositions() {
    if (!this.connected) return [];
    try {
      return await this.connection.getPositions();
    } catch (error) {
      return [];
    }
  }

  getOpenOrders() { return Array.from(this.openOrders.values()); }
  isConnected() { return this.connected; }
}

module.exports = MT5Connector;
```

### broker/order-manager.js

```javascript
// ============================================================================
// ORDER MANAGER — High-Level Order Orchestration
// ============================================================================
// Bridges ExecutionEngine signals with MT5Connector.
// Handles the full lifecycle: signal → validate → execute → manage → close
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class OrderManager {
  constructor(mt5Connector, riskGuard, performanceEngine, config = {}) {
    this.mt5 = mt5Connector;
    this.riskGuard = riskGuard;
    this.performance = performanceEngine;
    this.config = config;
    this.orderHistory = [];
  }

  // --- Start Listening for Execution Signals ---
  start() {
    // Auto-execute in Mode 3
    bus.on(EVENTS.EXECUTION_ENTRY, async (signal) => {
      if (!bus.isAutoMode()) return;
      await this.executeSignal(signal);
    });

    // Handle order closed events
    bus.on(EVENTS.ORDER_CLOSED, (data) => {
      this._onOrderClosed(data);
    });

    // Listen for structure shifts to trail positions
    bus.on(EVENTS.STRUCTURE_SHIFT, (data) => {
      this._onStructureShift(data);
    });

    console.log('[ORDER-MANAGER] Started');
  }

  // --- Execute a Signal ---
  async executeSignal(signal) {
    try {
      console.log(`[ORDER-MANAGER] Executing ${signal.direction} ${signal.symbol} @ ${signal.entry}`);

      const result = await this.mt5.openPosition({
        symbol: signal.symbol,
        direction: signal.direction,
        lots: signal.positionSize?.lots || 0.01,
        stopLoss: signal.sl,
        takeProfits: signal.tp,
        comment: `MDO|${signal.direction}|C${signal.conviction}`
      });

      if (result.error) {
        bus.publish(EVENTS.ORDER_REJECTED, { signal, error: result.error });
        return result;
      }

      // Track in history
      this.orderHistory.push({
        signal,
        order: result,
        openTime: new Date().toISOString()
      });

      return result;
    } catch (error) {
      bus.publish(EVENTS.ORDER_ERROR, { error: error.message, signal });
      return { error: error.message };
    }
  }

  // --- On Order Closed ---
  _onOrderClosed(data) {
    // Find in history and record performance
    const historyEntry = this.orderHistory.find(h =>
      h.order && (h.order.positionId === data.positionId || h.order.orderId === data.positionId)
    );

    if (historyEntry && data.pnl !== undefined) {
      const entryPrice = historyEntry.order.entryPrice;
      const stopDistance = Math.abs(entryPrice - historyEntry.signal.sl);
      const rMultiple = stopDistance > 0 ? data.pnl / (stopDistance * (historyEntry.signal.positionSize?.pipValue || 1)) : 0;

      this.performance.recordTrade({
        symbol: historyEntry.signal.symbol,
        direction: historyEntry.signal.direction,
        entryPrice,
        exitPrice: data.exitPrice,
        stopLoss: historyEntry.signal.sl,
        lots: historyEntry.signal.positionSize?.lots || 0.01,
        pnl: data.pnl,
        rMultiple,
        session: historyEntry.signal.checks?.session?.current || 'unknown',
        openTime: historyEntry.openTime,
        closeTime: new Date().toISOString(),
        closeReason: data.reason || 'unknown'
      });
    }
  }

  // --- On Structure Shift: Trail Stops ---
  async _onStructureShift(data) {
    if (!data.symbol) return;
    const openOrders = this.mt5.getOpenOrders().filter(o => o.symbol === data.symbol && o.status === 'open');

    for (const order of openOrders) {
      // Trail longs on bullish structure (use HL as new SL)
      if (order.direction === 'long' && data.newTrend === 'bullish' && data.level) {
        await this.riskGuard.trailByStructure(order.positionId || order.orderId, data.level);
      }
      // Trail shorts on bearish structure (use LH as new SL)
      if (order.direction === 'short' && data.newTrend === 'bearish' && data.level) {
        await this.riskGuard.trailByStructure(order.positionId || order.orderId, data.level);
      }
    }
  }

  getOrderHistory(count = 20) { return this.orderHistory.slice(-count); }
}

module.exports = OrderManager;
```

### broker/risk-guard.js

```javascript
// ============================================================================
// RISK GUARD — Active Position Monitoring & Management
// ============================================================================
// Monitors live positions for: TP hits, partial close triggers,
// break-even moves, trailing stops, and emergency closes.
// Works with MT5Connector and emits events on state changes.
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class RiskGuard {
  constructor(mt5Connector, config = {}) {
    this.mt5 = mt5Connector;
    this.config = {
      checkIntervalMs: config.checkIntervalMs || 2000,
      breakEvenBuffer: config.breakEvenBuffer || { XAUUSD: 2.0, XAGUSD: 0.15 },
      trailByStructure: config.trailByStructure || true,
      moveToBreakevenAtTP: config.moveToBreakevenAtTP || 1, // Move SL to BE when TP1 hit
      ...config
    };

    this.monitorInterval = null;
    this.positions = new Map(); // Track managed positions
  }

  // --- Start Monitoring ---
  start() {
    this.monitorInterval = setInterval(() => this.checkPositions(), this.config.checkIntervalMs);

    // Listen for risk halt → close all
    bus.on(EVENTS.RISK_HALT, async (data) => {
      console.log('[RISK-GUARD] Risk halt detected, closing all positions');
      await this.mt5.closeAll(data.reason || 'risk_halt');
    });

    // Listen for price updates for trailing
    bus.on(EVENTS.PRICE_UPDATE, (data) => this._onPriceUpdate(data));

    console.log('[RISK-GUARD] Started monitoring every', this.config.checkIntervalMs, 'ms');
  }

  stop() {
    if (this.monitorInterval) clearInterval(this.monitorInterval);
    console.log('[RISK-GUARD] Stopped');
  }

  // --- Check All Open Positions ---
  async checkPositions() {
    const openOrders = this.mt5.getOpenOrders();

    for (const order of openOrders) {
      if (order.status !== 'open') continue;
      // Sync with internal tracking
      this.positions.set(order.positionId || order.orderId, order);
    }
  }

  // --- On Price Update: Check TP Levels and Trail ---
  async _onPriceUpdate(data) {
    if (!data.price) return;
    const { symbol, price } = data;
    const currentPrice = price.mid;

    const openOrders = this.mt5.getOpenOrders();

    for (const order of openOrders) {
      if (order.symbol !== symbol || order.status !== 'open') continue;
      if (!order.takeProfits || order.takeProfits.length === 0) continue;

      const posId = order.positionId || order.orderId;

      // Check each TP level
      for (let i = order.currentTP; i < order.takeProfits.length; i++) {
        const tp = order.takeProfits[i];
        const hit = order.direction === 'long'
          ? currentPrice >= tp.price
          : currentPrice <= tp.price;

        if (hit) {
          // Partial close at this TP
          const closePercent = tp.closePercent || 0.33;
          console.log(`[RISK-GUARD] TP${tp.level} hit for ${posId}, closing ${(closePercent * 100).toFixed(0)}%`);

          if (bus.isAutoMode() || bus.getMode() === 2) {
            await this.mt5.partialClose(posId, closePercent);
          }

          order.currentTP = i + 1;

          // Move to BE at TP1
          if (i + 1 === this.config.moveToBreakevenAtTP) {
            const buffer = this.config.breakEvenBuffer[symbol] || 1.0;
            if (bus.isAutoMode() || bus.getMode() === 2) {
              await this.mt5.moveToBreakeven(posId, buffer);
            }
          }
        }
      }
    }
  }

  // --- Trail Stop by Structure Level ---
  async trailByStructure(positionId, structureLevel) {
    if (!this.config.trailByStructure) return;

    const order = this.mt5.getOpenOrders().find(o =>
      (o.positionId || o.orderId) === positionId
    );
    if (!order || order.currentTP < 1) return; // Only trail after first TP

    const buffer = this.config.breakEvenBuffer[order.symbol] || 1.0;
    const newSL = order.direction === 'long'
      ? structureLevel - buffer
      : structureLevel + buffer;

    if (bus.isAutoMode()) {
      await this.mt5.trailStop(positionId, newSL);
    }
  }

  // --- Emergency Close All ---
  async emergencyClose(reason) {
    return await this.mt5.closeAll(reason);
  }

  getTrackedPositions() {
    return Array.from(this.positions.values());
  }
}

module.exports = RiskGuard;
```

### core/bias-engine.js

```javascript
// ============================================================================
// BIAS ENGINE — HTF & Intraday Directional Bias with Conviction Scoring
// ============================================================================
// Produces: HTF Bias, Intraday Bias, Conviction Score (0-100),
//           Alignment Score (Technical + Macro)
// Rules: Weekly > Daily > Intraday. Macro conflict reduces conviction.
//        Liquidity sweep resets bias.
// Emits: bias.update, bias.flip, bias.conflict
// Stores: data/bias-memory.json
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;
const fs = require('fs');
const path = require('path');

class BiasEngine {
  constructor(config = {}) {
    this.config = {
      biasMemoryFile: config.biasMemoryFile || path.join(__dirname, '../data/bias-memory.json'),
      convictionWeights: {
        weeklyStructure: 0.30,
        dailyStructure: 0.25,
        intradayStructure: 0.15,
        liquidityAlignment: 0.10,
        macroAlignment: 0.10,
        sessionAlignment: 0.05,
        fvgPresence: 0.05
      },
      conflictPenalty: 0.30, // Reduce conviction by 30% on macro conflict
      sweepResetCooldown: 3, // Candles before re-evaluating after sweep
      ...config
    };

    this.bias = {
      XAUUSD: this._defaultBias(),
      XAGUSD: this._defaultBias()
    };

    this.biasHistory = [];
    this._loadMemory();

    // Listen for sweep events to reset bias
    bus.on(EVENTS.LIQUIDITY_SWEEP, (data) => this._onSweep(data));
  }

  _defaultBias() {
    return {
      htfBias: 'neutral',       // bullish | bearish | neutral
      intradayBias: 'neutral',
      conviction: 0,            // 0-100
      alignmentScore: 0,        // 0-1
      technicalScore: 0,
      macroScore: 0,
      lastUpdate: null,
      components: {},
      cooldown: false
    };
  }

  // --- Main Bias Calculation ---
  calculate(symbol, inputs) {
    const {
      structureMTF,     // from StructureEngine.getMTFAlignment()
      liquidityState,   // from LiquidityEngine
      macroState,       // from MacroEngine
      sessionState,     // from SessionEngine
      volatilityState,  // from VolatilityEngine
      fvgs              // from StructureEngine
    } = inputs;

    const prev = { ...this.bias[symbol] };
    const weights = this.config.convictionWeights;

    // --- 1. Structure Scores by Timeframe ---
    const weeklyBias = structureMTF?.timeframes?.W1 || structureMTF?.timeframes?.D1 || 'neutral';
    const dailyBias = structureMTF?.timeframes?.D1 || 'neutral';
    const h4Bias = structureMTF?.timeframes?.H4 || 'neutral';
    const h1Bias = structureMTF?.timeframes?.H1 || 'neutral';
    const m15Bias = structureMTF?.timeframes?.M15 || 'neutral';

    // HTF Bias: Weekly overrides Daily
    let htfBias = 'neutral';
    if (weeklyBias !== 'neutral') htfBias = weeklyBias;
    else if (dailyBias !== 'neutral') htfBias = dailyBias;

    // Intraday Bias: H4 > H1 > M15
    let intradayBias = 'neutral';
    if (h4Bias !== 'neutral') intradayBias = h4Bias;
    else if (h1Bias !== 'neutral') intradayBias = h1Bias;
    else if (m15Bias !== 'neutral') intradayBias = m15Bias;

    // --- 2. Component Scores ---
    const components = {};

    // Weekly structure score
    components.weeklyStructure = this._biasToScore(weeklyBias, htfBias) * weights.weeklyStructure;
    components.dailyStructure = this._biasToScore(dailyBias, htfBias) * weights.dailyStructure;
    components.intradayStructure = this._biasToScore(intradayBias, htfBias) * weights.intradayStructure;

    // Liquidity alignment
    const liquidityAligned = this._checkLiquidityAlignment(liquidityState, htfBias);
    components.liquidityAlignment = (liquidityAligned ? 1 : 0) * weights.liquidityAlignment;

    // Macro alignment
    const macroAligned = this._checkMacroAlignment(macroState, htfBias);
    components.macroAlignment = (macroAligned ? 1 : 0.3) * weights.macroAlignment;

    // Session alignment
    const sessionAligned = sessionState?.isLondon || sessionState?.isNY || sessionState?.isLondonNYOverlap;
    components.sessionAlignment = (sessionAligned ? 1 : 0.5) * weights.sessionAlignment;

    // FVG presence
    const hasFVG = fvgs && fvgs.length > 0;
    const fvgAligned = hasFVG && fvgs.some(f =>
      (htfBias === 'bullish' && f.type === 'bullish_fvg') ||
      (htfBias === 'bearish' && f.type === 'bearish_fvg')
    );
    components.fvgPresence = (fvgAligned ? 1 : hasFVG ? 0.3 : 0) * weights.fvgPresence;

    // --- 3. Raw Conviction ---
    let rawConviction = Object.values(components).reduce((sum, v) => sum + v, 0) * 100;

    // --- 4. Apply Penalties ---
    // Macro conflict penalty
    if (!macroAligned && macroState?.macro_risk === 'high') {
      rawConviction *= (1 - this.config.conflictPenalty);
      bus.publish(EVENTS.BIAS_CONFLICT, {
        symbol,
        reason: 'macro_conflict',
        htfBias,
        macroBias: macroState.macro_bias
      });
    }

    // Cooldown after sweep
    if (this.bias[symbol].cooldown) {
      rawConviction *= 0.5;
    }

    // Clamp
    const conviction = Math.min(100, Math.max(0, Math.round(rawConviction)));

    // --- 5. Alignment Score ---
    const technicalScore = (components.weeklyStructure + components.dailyStructure + components.intradayStructure) /
      (weights.weeklyStructure + weights.dailyStructure + weights.intradayStructure);
    const macroScore = macroAligned ? 1 : 0;
    const alignmentScore = parseFloat(((technicalScore * 0.7 + macroScore * 0.3)).toFixed(2));

    // --- 6. Update State ---
    this.bias[symbol] = {
      htfBias,
      intradayBias,
      conviction,
      alignmentScore,
      technicalScore: parseFloat(technicalScore.toFixed(2)),
      macroScore,
      lastUpdate: new Date().toISOString(),
      components,
      cooldown: this.bias[symbol].cooldown
    };

    // --- 7. Detect Bias Flip ---
    if (prev.htfBias !== 'neutral' && htfBias !== 'neutral' && prev.htfBias !== htfBias) {
      bus.publish(EVENTS.BIAS_FLIP, {
        symbol,
        from: prev.htfBias,
        to: htfBias,
        conviction,
        reason: 'structure_shift'
      });
    }

    // --- 8. Emit Update ---
    bus.publish(EVENTS.BIAS_UPDATE, {
      symbol,
      ...this.bias[symbol]
    });

    // --- 9. Save Memory ---
    this._saveMemory();

    return this.bias[symbol];
  }

  // --- Helper: Bias to Score ---
  _biasToScore(tfBias, htfBias) {
    if (tfBias === htfBias) return 1;
    if (tfBias === 'neutral') return 0.5;
    return 0; // Opposing
  }

  // --- Check Liquidity Alignment ---
  _checkLiquidityAlignment(liquidityState, bias) {
    if (!liquidityState) return false;
    const sweeps = liquidityState.recentSweeps || [];
    if (sweeps.length === 0) return false;

    const lastSweep = sweeps[sweeps.length - 1];
    if (bias === 'bullish' && lastSweep.type === 'bullish_sweep') return true;
    if (bias === 'bearish' && lastSweep.type === 'bearish_sweep') return true;
    return false;
  }

  // --- Check Macro Alignment ---
  _checkMacroAlignment(macroState, bias) {
    if (!macroState) return true; // No data = assume neutral
    if (bias === 'bullish' && macroState.macro_bias === 'bullish_gold') return true;
    if (bias === 'bearish' && macroState.macro_bias === 'bearish_gold') return true;
    if (macroState.macro_bias === 'neutral') return true;
    return false;
  }

  // --- On Liquidity Sweep: Cooldown ---
  _onSweep(data) {
    const symbol = data.symbol;
    if (!symbol || !this.bias[symbol]) return;

    this.bias[symbol].cooldown = true;
    setTimeout(() => {
      if (this.bias[symbol]) this.bias[symbol].cooldown = false;
    }, this.config.sweepResetCooldown * 60000); // cooldown in minutes
  }

  // --- Get Bias ---
  getBias(symbol) {
    return this.bias[symbol] || this._defaultBias();
  }

  // --- Memory Persistence ---
  _saveMemory() {
    try {
      const memory = {
        timestamp: new Date().toISOString(),
        bias: this.bias,
        history: this.biasHistory.slice(-100)
      };
      fs.writeFileSync(this.config.biasMemoryFile, JSON.stringify(memory, null, 2));
    } catch (e) { /* silent */ }
  }

  _loadMemory() {
    try {
      if (fs.existsSync(this.config.biasMemoryFile)) {
        const data = JSON.parse(fs.readFileSync(this.config.biasMemoryFile, 'utf8'));
        if (data.bias) this.bias = { ...this.bias, ...data.bias };
        if (data.history) this.biasHistory = data.history;
      }
    } catch (e) { /* silent */ }
  }
}

module.exports = BiasEngine;
```

### core/execution-engine.js

```javascript
// ============================================================================
// EXECUTION ENGINE — Trade Signal Generation & Entry Logic
// ============================================================================
// Conditions for auto-trade:
//   1. Bias aligned
//   2. Liquidity sweep confirmed
//   3. BOS confirmed
//   4. Session = London or NY
//   5. Macro risk = low
//   6. Risk within limits
// Then: Calculate entry, SL, TP (multi-target), send to broker
// Emits: execution.signal, execution.entry, execution.rejected
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class ExecutionEngine {
  constructor(config = {}) {
    this.config = {
      minConviction: config.minConviction || 65,       // Minimum bias conviction
      minAlignmentScore: config.minAlignmentScore || 0.6,
      tpMultipliers: config.tpMultipliers || [1.5, 2.5, 4.0], // R:R for TP1, TP2, TP3
      partialClosePercent: config.partialClosePercent || [0.40, 0.30, 0.30], // Close % at each TP
      moveToBreakevenAtTP: config.moveToBreakevenAtTP || 1,  // Move SL to BE at TP1
      trailAfterTP: config.trailAfterTP || 1,
      slBuffer: config.slBuffer || { XAUUSD: 3.0, XAGUSD: 0.25 }, // Pips below/above structure
      useFVGForEntry: config.useFVGForEntry || true,
      useOBForEntry: config.useOBForEntry || true,
      ...config
    };

    this.pendingSignals = [];
    this.executedSignals = [];
    this.rejectedSignals = [];
  }

  // --- Evaluate for Trade Entry ---
  evaluate(params) {
    const {
      symbol,
      currentPrice,  // { bid, ask, mid, spread }
      bias,          // from BiasEngine
      structure,     // from StructureEngine for execution TF
      liquidity,     // from LiquidityEngine
      macro,         // from MacroEngine
      volatility,    // from VolatilityEngine
      session,       // from SessionEngine
      risk,          // from RiskEngine
      fvgs,          // Fair Value Gaps
      orderBlocks    // Order Blocks
    } = params;

    const signal = {
      symbol,
      timestamp: new Date().toISOString(),
      checks: {},
      passed: true,
      direction: null,
      entry: null,
      sl: null,
      tp: [],
      conviction: 0,
      reason: []
    };

    // --- CHECK 1: Bias Aligned ---
    const biasOk = bias && bias.htfBias !== 'neutral' && bias.conviction >= this.config.minConviction;
    signal.checks.bias = {
      passed: biasOk,
      htfBias: bias?.htfBias,
      intradayBias: bias?.intradayBias,
      conviction: bias?.conviction,
      required: this.config.minConviction
    };
    if (!biasOk) { signal.passed = false; signal.reason.push('Insufficient bias conviction'); }

    // Determine direction from bias
    signal.direction = bias?.htfBias === 'bullish' ? 'long' : bias?.htfBias === 'bearish' ? 'short' : null;
    if (!signal.direction) { signal.passed = false; signal.reason.push('No directional bias'); }

    // --- CHECK 2: Alignment Score ---
    const alignOk = bias && bias.alignmentScore >= this.config.minAlignmentScore;
    signal.checks.alignment = {
      passed: alignOk,
      score: bias?.alignmentScore,
      required: this.config.minAlignmentScore
    };
    if (!alignOk) { signal.passed = false; signal.reason.push('Low alignment score'); }

    // --- CHECK 3: Liquidity Sweep ---
    const recentSweeps = liquidity?.recentSweeps || [];
    const sweepAligned = recentSweeps.some(s =>
      (signal.direction === 'long' && s.type === 'bullish_sweep') ||
      (signal.direction === 'short' && s.type === 'bearish_sweep')
    );
    signal.checks.liquiditySweep = { passed: sweepAligned, recentSweeps: recentSweeps.length };
    if (!sweepAligned) { signal.passed = false; signal.reason.push('No aligned liquidity sweep'); }

    // --- CHECK 4: BOS Confirmed ---
    const structureState = structure?.structure;
    const bosConfirmed = structureState && structureState.bos && structureState.bos.length > 0 &&
      structureState.bos[structureState.bos.length - 1].direction === (signal.direction === 'long' ? 'bullish' : 'bearish');
    signal.checks.bos = { passed: bosConfirmed };
    if (!bosConfirmed) { signal.passed = false; signal.reason.push('No BOS confirmation'); }

    // --- CHECK 5: Session ---
    const sessionOk = session && (session.isLondon || session.isNY);
    signal.checks.session = {
      passed: sessionOk,
      current: session?.currentSession,
      isKillZone: session?.isKillZone
    };
    if (!sessionOk) { signal.passed = false; signal.reason.push('Outside London/NY session'); }

    // --- CHECK 6: Macro ---
    const macroOk = macro && macro.macro_risk !== 'high' && !macro.newsBlockActive;
    signal.checks.macro = {
      passed: macroOk,
      bias: macro?.macro_bias,
      risk: macro?.macro_risk,
      newsBlock: macro?.newsBlockActive
    };
    if (!macroOk) { signal.passed = false; signal.reason.push('Macro risk too high or news block'); }

    // --- CHECK 7: Risk Engine ---
    // (Full risk check happens when we calculate entry/SL/TP)

    // --- CALCULATE ENTRY, SL, TP ---
    if (signal.passed && currentPrice) {
      const entryCalc = this._calculateEntry(symbol, signal.direction, currentPrice, fvgs, orderBlocks, volatility, structure);
      signal.entry = entryCalc.entry;
      signal.sl = entryCalc.sl;
      signal.tp = entryCalc.tp;
      signal.entryType = entryCalc.entryType;

      // Risk check with calculated levels
      if (risk) {
        const riskCheck = risk.checkEntry({
          symbol,
          direction: signal.direction,
          entryPrice: signal.entry,
          stopLoss: signal.sl,
          takeProfit: signal.tp[0], // TP1 for R:R calc
          spreadInfo: { current: currentPrice.spread },
          volatilityState: volatility,
          sessionState: session
        });

        signal.checks.risk = riskCheck;
        signal.positionSize = riskCheck.positionSize;

        if (!riskCheck.passed) {
          signal.passed = false;
          signal.reason.push('Risk check failed');
        }
      }
    }

    // --- Final conviction ---
    signal.conviction = bias?.conviction || 0;

    // --- Emit ---
    if (signal.passed) {
      bus.publish(EVENTS.EXECUTION_SIGNAL, signal);

      // In full-auto mode, trigger entry
      if (bus.isAutoMode()) {
        bus.publish(EVENTS.EXECUTION_ENTRY, signal);
      }

      this.pendingSignals.push(signal);
    } else {
      bus.publish(EVENTS.EXECUTION_REJECTED, signal);
      this.rejectedSignals.push(signal);
      if (this.rejectedSignals.length > 100) this.rejectedSignals = this.rejectedSignals.slice(-50);
    }

    return signal;
  }

  // --- Calculate Entry, SL, TP ---
  _calculateEntry(symbol, direction, price, fvgs, orderBlocks, volatility, structure) {
    const atr = volatility?.atr || (symbol === 'XAUUSD' ? 30 : 2.50);
    const buffer = this.config.slBuffer[symbol] || 1.5;
    let entry, sl;

    // --- Entry Point ---
    let entryType = 'market';

    // Try FVG entry (optimal)
    if (this.config.useFVGForEntry && fvgs && fvgs.length > 0) {
      const alignedFVG = fvgs.find(f =>
        (direction === 'long' && f.type === 'bullish_fvg' && f.mid < price.mid) ||
        (direction === 'short' && f.type === 'bearish_fvg' && f.mid > price.mid)
      );
      if (alignedFVG) {
        entry = parseFloat(alignedFVG.mid.toFixed(2));
        entryType = 'fvg_limit';
      }
    }

    // Try Order Block entry
    if (!entry && this.config.useOBForEntry && orderBlocks && orderBlocks.length > 0) {
      const alignedOB = orderBlocks.find(ob =>
        (direction === 'long' && ob.type === 'bullish_ob' && ob.mid < price.mid) ||
        (direction === 'short' && ob.type === 'bearish_ob' && ob.mid > price.mid)
      );
      if (alignedOB) {
        entry = parseFloat(alignedOB.mid.toFixed(2));
        entryType = 'ob_limit';
      }
    }

    // Fallback: Market entry
    if (!entry) {
      entry = direction === 'long' ? price.ask : price.bid;
      entryType = 'market';
    }

    // --- Stop Loss (ATR-adjusted, below/above structure) ---
    if (direction === 'long') {
      // SL below recent swing low + buffer
      const structureLow = structure?.structure?.swingLows?.slice(-1)[0]?.price;
      sl = structureLow ? structureLow - buffer : entry - atr * 1.5;
    } else {
      // SL above recent swing high + buffer
      const structureHigh = structure?.structure?.swingHighs?.slice(-1)[0]?.price;
      sl = structureHigh ? structureHigh + buffer : entry + atr * 1.5;
    }
    sl = parseFloat(sl.toFixed(2));

    // --- Take Profits (multi-target) ---
    const stopDistance = Math.abs(entry - sl);
    const tp = this.config.tpMultipliers.map((mult, i) => {
      const tpPrice = direction === 'long'
        ? entry + stopDistance * mult
        : entry - stopDistance * mult;
      return {
        level: i + 1,
        price: parseFloat(tpPrice.toFixed(2)),
        rr: mult,
        closePercent: this.config.partialClosePercent[i] || 0.33
      };
    });

    return { entry: parseFloat(entry.toFixed(2)), sl, tp, entryType, stopDistance: parseFloat(stopDistance.toFixed(2)), atr };
  }

  // --- Get Active Signals ---
  getPendingSignals() { return this.pendingSignals; }
  getRecentRejections(count = 10) { return this.rejectedSignals.slice(-count); }
}

module.exports = ExecutionEngine;
```

### core/liquidity-engine.js

```javascript
// ============================================================================
// LIQUIDITY ENGINE — Liquidity Pool & Sweep Detection (ICT/SMC)
// ============================================================================
// Detects: Equal highs/lows, stop clusters, session liquidity,
//          PDH/PDL/PWH/PWL, external liquidity, sweeps
// Emits: liquidity.sweep, liquidity.pool.detected,
//        liquidity.equal.highs, liquidity.equal.lows
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class LiquidityEngine {
  constructor(config = {}) {
    this.config = {
      equalLevelTolerance: config.equalLevelTolerance || { XAUUSD: 3.0, XAGUSD: 0.25 },
      minTouchesForPool: config.minTouchesForPool || 2,
      sweepConfirmationPips: config.sweepConfirmationPips || { XAUUSD: 4.0, XAGUSD: 0.40 },
      maxPoolAge: config.maxPoolAge || 100, // candles
      ...config
    };

    this.pools = {};       // { XAUUSD: { H1: [...] } }
    this.sweeps = {};      // Recent sweep events
    this.externalLevels = {}; // PDH, PDL, PWH, PWL, session levels

    this._initSymbol('XAUUSD');
    this._initSymbol('XAGUSD');
  }

  _initSymbol(symbol) {
    this.pools[symbol] = {};
    this.sweeps[symbol] = [];
    this.externalLevels[symbol] = [];
  }

  // --- Main Analysis ---
  analyze(symbol, timeframe, candles, sessionLevels = []) {
    if (!candles || candles.length < 20) return null;

    const tolerance = this.config.equalLevelTolerance[symbol] || 1.5;
    const sweepPips = this.config.sweepConfirmationPips[symbol] || 2.0;

    // Store external levels
    this.externalLevels[symbol] = sessionLevels;

    // 1. Detect Equal Highs
    const equalHighs = this._detectEqualLevels(candles, 'high', tolerance);

    // 2. Detect Equal Lows
    const equalLows = this._detectEqualLevels(candles, 'low', tolerance);

    // 3. Build Liquidity Pools
    const highPools = equalHighs.map(eh => ({
      type: 'equal_highs',
      level: eh.level,
      touches: eh.touches,
      firstTouch: eh.firstIndex,
      lastTouch: eh.lastIndex,
      strength: eh.touches.length
    }));

    const lowPools = equalLows.map(el => ({
      type: 'equal_lows',
      level: el.level,
      touches: el.touches,
      firstTouch: el.firstIndex,
      lastTouch: el.lastIndex,
      strength: el.touches.length
    }));

    // 4. Add session/external levels as pools
    const externalPools = sessionLevels.map(sl => ({
      type: `external_${sl.type.toLowerCase()}`,
      level: sl.price,
      touches: [{ index: candles.length - 1 }],
      strength: sl.type.includes('W') ? 3 : 2  // Weekly levels are stronger
    }));

    // Combine all pools
    const allPools = [...highPools, ...lowPools, ...externalPools];
    this.pools[symbol][timeframe] = allPools;

    // 5. Detect Sweeps
    const newSweeps = this._detectSweeps(symbol, timeframe, candles, allPools, sweepPips);

    // 6. Emit events
    equalHighs.forEach(eh => {
      bus.publish(EVENTS.LIQUIDITY_EQH, {
        symbol, timeframe, level: eh.level, touches: eh.touches.length
      });
    });

    equalLows.forEach(el => {
      bus.publish(EVENTS.LIQUIDITY_EQL, {
        symbol, timeframe, level: el.level, touches: el.touches.length
      });
    });

    allPools.forEach(pool => {
      bus.publish(EVENTS.LIQUIDITY_POOL, {
        symbol, timeframe, type: pool.type, level: pool.level, strength: pool.strength
      });
    });

    return {
      symbol,
      timeframe,
      pools: allPools,
      equalHighs,
      equalLows,
      recentSweeps: newSweeps,
      externalLevels: sessionLevels,
      nearestHighPool: this._findNearest(candles[candles.length - 1].close, highPools, 'above'),
      nearestLowPool: this._findNearest(candles[candles.length - 1].close, lowPools, 'below')
    };
  }

  // --- Detect Equal Levels ---
  _detectEqualLevels(candles, priceType, tolerance) {
    const levels = [];
    const used = new Set();

    for (let i = 0; i < candles.length; i++) {
      if (used.has(i)) continue;

      const basePrice = candles[i][priceType];
      const touches = [{ index: i, price: basePrice }];

      for (let j = i + 1; j < candles.length; j++) {
        if (used.has(j)) continue;
        const comparePrice = candles[j][priceType];

        if (Math.abs(comparePrice - basePrice) <= tolerance) {
          touches.push({ index: j, price: comparePrice });
          used.add(j);
        }
      }

      if (touches.length >= this.config.minTouchesForPool) {
        const avgLevel = touches.reduce((sum, t) => sum + t.price, 0) / touches.length;
        levels.push({
          level: parseFloat(avgLevel.toFixed(2)),
          touches,
          firstIndex: touches[0].index,
          lastIndex: touches[touches.length - 1].index
        });
      }
    }

    return levels;
  }

  // --- Detect Sweeps ---
  _detectSweeps(symbol, timeframe, candles, pools, sweepPips) {
    const newSweeps = [];
    if (candles.length < 3) return newSweeps;

    const lastCandle = candles[candles.length - 1];
    const prevCandle = candles[candles.length - 2];

    for (const pool of pools) {
      // Bullish Sweep (price dips below pool then closes above)
      if (pool.type.includes('low') || pool.type.includes('pdl') || pool.type.includes('pwl')) {
        if (lastCandle.low < pool.level && lastCandle.close > pool.level + sweepPips) {
          const sweep = {
            type: 'bullish_sweep',
            pool: pool.type,
            level: pool.level,
            sweepLow: lastCandle.low,
            recovery: lastCandle.close,
            symbol,
            timeframe,
            time: lastCandle.time,
            strength: pool.strength,
            displacement: lastCandle.close - lastCandle.low
          };
          newSweeps.push(sweep);
          this.sweeps[symbol].push(sweep);
          bus.publish(EVENTS.LIQUIDITY_SWEEP, sweep);
        }
      }

      // Bearish Sweep (price spikes above pool then closes below)
      if (pool.type.includes('high') || pool.type.includes('pdh') || pool.type.includes('pwh')) {
        if (lastCandle.high > pool.level && lastCandle.close < pool.level - sweepPips) {
          const sweep = {
            type: 'bearish_sweep',
            pool: pool.type,
            level: pool.level,
            sweepHigh: lastCandle.high,
            recovery: lastCandle.close,
            symbol,
            timeframe,
            time: lastCandle.time,
            strength: pool.strength,
            displacement: lastCandle.high - lastCandle.close
          };
          newSweeps.push(sweep);
          this.sweeps[symbol].push(sweep);
          bus.publish(EVENTS.LIQUIDITY_SWEEP, sweep);
        }
      }
    }

    // Trim old sweeps
    if (this.sweeps[symbol].length > 50) {
      this.sweeps[symbol] = this.sweeps[symbol].slice(-25);
    }

    return newSweeps;
  }

  // --- Find Nearest Pool ---
  _findNearest(currentPrice, pools, direction) {
    if (pools.length === 0) return null;

    const filtered = direction === 'above'
      ? pools.filter(p => p.level > currentPrice)
      : pools.filter(p => p.level < currentPrice);

    if (filtered.length === 0) return null;

    filtered.sort((a, b) => {
      const distA = Math.abs(a.level - currentPrice);
      const distB = Math.abs(b.level - currentPrice);
      return distA - distB;
    });

    return {
      level: filtered[0].level,
      distance: parseFloat(Math.abs(filtered[0].level - currentPrice).toFixed(2)),
      type: filtered[0].type,
      strength: filtered[0].strength
    };
  }

  // --- Get Recent Sweeps ---
  getRecentSweeps(symbol, count = 5) {
    return (this.sweeps[symbol] || []).slice(-count);
  }

  // --- Get All Pools ---
  getPools(symbol, timeframe) {
    return this.pools[symbol]?.[timeframe] || [];
  }

  // --- Get Liquidity Map (for dashboard) ---
  getLiquidityMap(symbol) {
    return {
      pools: this.pools[symbol] || {},
      recentSweeps: this.sweeps[symbol]?.slice(-10) || [],
      externalLevels: this.externalLevels[symbol] || []
    };
  }
}

module.exports = LiquidityEngine;
```

### core/macro-engine.js

```javascript
// ============================================================================
// MACRO ENGINE — DXY, Yields, Risk Sentiment, News Proximity
// ============================================================================
const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class MacroEngine {
  constructor(config = {}) {
    this.config = {
      dxyBearishThreshold: -0.3,
      dxyBullishThreshold: 0.3,
      yieldDropThreshold: -0.02,
      yieldRiseThreshold: 0.02,
      newsBlockMinutes: 20,
      ...config
    };
    this.state = {
      dxy: { value: null, change: 0, trend: 'neutral', lastUpdate: null },
      us10y: { value: null, change: 0, trend: 'neutral', lastUpdate: null },
      riskSentiment: 'neutral',
      vix: { value: null, trend: 'neutral' },
      macro_bias: 'neutral',
      macro_risk: 'low',
      newsProximity: false,
      newsBlockActive: false,
      lastUpdate: null,
      components: {}
    };
  }

  updateDXY(value, previousValue) {
    const change = previousValue ? ((value - previousValue) / previousValue) * 100 : 0;
    let trend = 'neutral';
    if (change < this.config.dxyBearishThreshold) trend = 'falling';
    if (change > this.config.dxyBullishThreshold) trend = 'rising';
    const prevTrend = this.state.dxy.trend;
    this.state.dxy = { value: parseFloat(value.toFixed(3)), change: parseFloat(change.toFixed(3)), trend, lastUpdate: new Date().toISOString() };
    if (prevTrend !== trend && trend !== 'neutral') {
      bus.publish(EVENTS.MACRO_DXY_SHIFT, { from: prevTrend, to: trend, value, change });
    }
    this._recalculate();
  }

  updateYield(value, previousValue) {
    const change = previousValue ? value - previousValue : 0;
    let trend = 'neutral';
    if (change < this.config.yieldDropThreshold) trend = 'falling';
    if (change > this.config.yieldRiseThreshold) trend = 'rising';
    this.state.us10y = { value: parseFloat(value.toFixed(3)), change: parseFloat(change.toFixed(4)), trend, lastUpdate: new Date().toISOString() };
    this._recalculate();
  }

  updateRiskSentiment(sentiment) {
    this.state.riskSentiment = sentiment; // 'risk_on' | 'risk_off' | 'neutral'
    this._recalculate();
  }

  updateVIX(value) {
    let trend = 'neutral';
    if (value > 25) trend = 'elevated';
    if (value > 35) trend = 'extreme';
    this.state.vix = { value, trend };
    this._recalculate();
  }

  setNewsProximity(isNear, isBlocking = false) {
    this.state.newsProximity = isNear;
    this.state.newsBlockActive = isBlocking;
    this._recalculate();
  }

  _recalculate() {
    const { dxy, us10y, riskSentiment, vix, newsBlockActive } = this.state;
    let bullishPoints = 0;
    let bearishPoints = 0;
    let riskLevel = 0;
    const components = {};

    // DXY analysis (inverse correlation with gold)
    if (dxy.trend === 'falling') { bullishPoints += 3; components.dxy = 'bullish_gold'; }
    else if (dxy.trend === 'rising') { bearishPoints += 3; components.dxy = 'bearish_gold'; }
    else { components.dxy = 'neutral'; }

    // Yields analysis (inverse correlation with gold)
    if (us10y.trend === 'falling') { bullishPoints += 2; components.yields = 'bullish_gold'; }
    else if (us10y.trend === 'rising') { bearishPoints += 2; components.yields = 'bearish_gold'; }
    else { components.yields = 'neutral'; }

    // Risk sentiment (risk_off = bullish gold as safe haven)
    if (riskSentiment === 'risk_off') { bullishPoints += 2; components.risk = 'bullish_gold'; }
    else if (riskSentiment === 'risk_on') { bearishPoints += 1; components.risk = 'bearish_gold'; }
    else { components.risk = 'neutral'; }

    // VIX (high VIX = uncertainty = bullish gold)
    if (vix.trend === 'extreme') { bullishPoints += 2; riskLevel += 2; components.vix = 'bullish_gold'; }
    else if (vix.trend === 'elevated') { bullishPoints += 1; riskLevel += 1; components.vix = 'mildly_bullish'; }
    else { components.vix = 'neutral'; }

    // News proximity adds risk
    if (newsBlockActive) { riskLevel += 3; components.news = 'blocking'; }
    else if (this.state.newsProximity) { riskLevel += 1; components.news = 'nearby'; }
    else { components.news = 'clear'; }

    // Determine macro bias
    let macro_bias = 'neutral';
    if (bullishPoints > bearishPoints + 1) macro_bias = 'bullish_gold';
    else if (bearishPoints > bullishPoints + 1) macro_bias = 'bearish_gold';

    // Determine macro risk
    let macro_risk = 'low';
    if (riskLevel >= 4) macro_risk = 'high';
    else if (riskLevel >= 2) macro_risk = 'medium';

    this.state.macro_bias = macro_bias;
    this.state.macro_risk = macro_risk;
    this.state.components = components;
    this.state.lastUpdate = new Date().toISOString();

    bus.publish(EVENTS.MACRO_UPDATE, { ...this.state });
  }

  getState() { return { ...this.state }; }
  getMacroBias() { return this.state.macro_bias; }
  getMacroRisk() { return this.state.macro_risk; }
  isTradingSafe() { return this.state.macro_risk !== 'high' && !this.state.newsBlockActive; }
}

module.exports = MacroEngine;
```

### core/performance-engine.js

```javascript
// ============================================================================
// PERFORMANCE ENGINE — Institutional Performance Metrics
// ============================================================================
// Calculates: Expectancy, Risk-Adjusted Return, Consecutive Loss Tracking,
//             Max Equity Drawdown, Monthly Performance, Sharpe-like Metric
// Auto-adjusts risk if drawdown > threshold
// Emits: performance.update, performance.report
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;
const fs = require('fs');
const path = require('path');

class PerformanceEngine {
  constructor(config = {}) {
    this.config = {
      performanceFile: config.performanceFile || path.join(__dirname, '../data/performance.json'),
      tradeLogFile: config.tradeLogFile || path.join(__dirname, '../data/trade-log.json'),
      riskReductionDrawdown: config.riskReductionDrawdown || 0.06, // 6% drawdown triggers risk reduction
      riskReductionFactor: config.riskReductionFactor || 0.5,
      targetRiskFreeRate: config.targetRiskFreeRate || 0.05, // 5% annual for Sharpe calc
      ...config
    };

    this.trades = [];
    this.metrics = this._defaultMetrics();
    this._load();
  }

  _defaultMetrics() {
    return {
      totalTrades: 0,
      wins: 0,
      losses: 0,
      breakeven: 0,
      winRate: 0,
      avgWin: 0,
      avgLoss: 0,
      avgRR: 0,
      expectancy: 0,            // Expected $ per trade
      expectancyR: 0,           // Expected R per trade
      profitFactor: 0,
      maxConsecutiveWins: 0,
      maxConsecutiveLosses: 0,
      currentStreak: 0,         // Positive = wins, negative = losses
      peakEquity: 0,
      maxDrawdown: 0,           // % from peak
      maxDrawdownAmount: 0,
      sharpeRatio: 0,
      totalPnL: 0,
      totalRMultiple: 0,
      monthly: {},              // { '2025-01': { pnl: 500, trades: 12, ... } }
      weekly: {},
      bySymbol: {},
      bySession: {},
      lastUpdate: null
    };
  }

  // --- Record a Completed Trade ---
  recordTrade(trade) {
    const {
      symbol, direction, entryPrice, exitPrice, stopLoss,
      lots, pnl, rMultiple, session, openTime, closeTime,
      closeReason // 'tp1' | 'tp2' | 'tp3' | 'sl' | 'be' | 'manual' | 'trail'
    } = trade;

    const tradeRecord = {
      id: `T${Date.now()}`,
      symbol,
      direction,
      entryPrice,
      exitPrice,
      stopLoss,
      lots,
      pnl: parseFloat(pnl.toFixed(2)),
      rMultiple: parseFloat((rMultiple || 0).toFixed(2)),
      session: session || 'unknown',
      openTime,
      closeTime: closeTime || new Date().toISOString(),
      closeReason: closeReason || 'unknown',
      isWin: pnl > 0,
      isLoss: pnl < 0,
      duration: openTime ? (new Date(closeTime || Date.now()) - new Date(openTime)) / 60000 : 0 // minutes
    };

    this.trades.push(tradeRecord);
    this._recalculate();
    this._save();

    bus.publish(EVENTS.PERFORMANCE_UPDATE, {
      trade: tradeRecord,
      metrics: this.getMetricsSummary()
    });

    return tradeRecord;
  }

  // --- Recalculate All Metrics ---
  _recalculate() {
    const m = this._defaultMetrics();
    const trades = this.trades;
    if (trades.length === 0) { this.metrics = m; return; }

    m.totalTrades = trades.length;
    m.wins = trades.filter(t => t.isWin).length;
    m.losses = trades.filter(t => t.isLoss).length;
    m.breakeven = trades.filter(t => t.pnl === 0).length;
    m.winRate = parseFloat(((m.wins / m.totalTrades) * 100).toFixed(1));

    // Average win/loss
    const winPnLs = trades.filter(t => t.isWin).map(t => t.pnl);
    const lossPnLs = trades.filter(t => t.isLoss).map(t => Math.abs(t.pnl));
    m.avgWin = winPnLs.length > 0 ? parseFloat((winPnLs.reduce((a, b) => a + b, 0) / winPnLs.length).toFixed(2)) : 0;
    m.avgLoss = lossPnLs.length > 0 ? parseFloat((lossPnLs.reduce((a, b) => a + b, 0) / lossPnLs.length).toFixed(2)) : 0;

    // Average R:R
    const rMultiples = trades.map(t => t.rMultiple).filter(r => r !== 0);
    m.avgRR = rMultiples.length > 0 ? parseFloat((rMultiples.reduce((a, b) => a + b, 0) / rMultiples.length).toFixed(2)) : 0;

    // Expectancy: (WinRate × AvgWin) - (LossRate × AvgLoss)
    const winRate = m.wins / m.totalTrades;
    const lossRate = m.losses / m.totalTrades;
    m.expectancy = parseFloat(((winRate * m.avgWin) - (lossRate * m.avgLoss)).toFixed(2));

    // Expectancy in R
    const winRs = trades.filter(t => t.isWin).map(t => t.rMultiple);
    const lossRs = trades.filter(t => t.isLoss).map(t => t.rMultiple);
    const avgWinR = winRs.length > 0 ? winRs.reduce((a, b) => a + b, 0) / winRs.length : 0;
    const avgLossR = lossRs.length > 0 ? Math.abs(lossRs.reduce((a, b) => a + b, 0) / lossRs.length) : 0;
    m.expectancyR = parseFloat(((winRate * avgWinR) - (lossRate * avgLossR)).toFixed(3));

    // Profit Factor
    const grossProfit = winPnLs.reduce((a, b) => a + b, 0);
    const grossLoss = lossPnLs.reduce((a, b) => a + b, 0);
    m.profitFactor = grossLoss > 0 ? parseFloat((grossProfit / grossLoss).toFixed(2)) : grossProfit > 0 ? Infinity : 0;

    // Consecutive streaks
    let currentStreak = 0;
    let maxWinStreak = 0;
    let maxLossStreak = 0;
    for (const t of trades) {
      if (t.isWin) {
        currentStreak = currentStreak > 0 ? currentStreak + 1 : 1;
        maxWinStreak = Math.max(maxWinStreak, currentStreak);
      } else if (t.isLoss) {
        currentStreak = currentStreak < 0 ? currentStreak - 1 : -1;
        maxLossStreak = Math.max(maxLossStreak, Math.abs(currentStreak));
      }
    }
    m.maxConsecutiveWins = maxWinStreak;
    m.maxConsecutiveLosses = maxLossStreak;
    m.currentStreak = currentStreak;

    // Equity curve and max drawdown
    let equity = 0;
    let peak = 0;
    let maxDD = 0;
    let maxDDAmount = 0;
    for (const t of trades) {
      equity += t.pnl;
      if (equity > peak) peak = equity;
      const dd = peak > 0 ? (peak - equity) / peak : 0;
      if (dd > maxDD) { maxDD = dd; maxDDAmount = peak - equity; }
    }
    m.peakEquity = parseFloat(peak.toFixed(2));
    m.maxDrawdown = parseFloat((maxDD * 100).toFixed(2));
    m.maxDrawdownAmount = parseFloat(maxDDAmount.toFixed(2));
    m.totalPnL = parseFloat(equity.toFixed(2));
    m.totalRMultiple = parseFloat(trades.reduce((s, t) => s + t.rMultiple, 0).toFixed(2));

    // Sharpe-like ratio (simplified)
    const returns = trades.map(t => t.pnl);
    const avgReturn = returns.reduce((a, b) => a + b, 0) / returns.length;
    const stdDev = Math.sqrt(returns.reduce((s, v) => s + Math.pow(v - avgReturn, 2), 0) / returns.length);
    m.sharpeRatio = stdDev > 0 ? parseFloat((avgReturn / stdDev).toFixed(3)) : 0;

    // Monthly breakdown
    m.monthly = {};
    for (const t of trades) {
      const month = t.closeTime.substring(0, 7); // '2025-01'
      if (!m.monthly[month]) m.monthly[month] = { pnl: 0, trades: 0, wins: 0, losses: 0 };
      m.monthly[month].pnl += t.pnl;
      m.monthly[month].trades++;
      if (t.isWin) m.monthly[month].wins++;
      if (t.isLoss) m.monthly[month].losses++;
    }

    // By symbol
    m.bySymbol = {};
    for (const t of trades) {
      if (!m.bySymbol[t.symbol]) m.bySymbol[t.symbol] = { pnl: 0, trades: 0, winRate: 0, wins: 0 };
      m.bySymbol[t.symbol].pnl += t.pnl;
      m.bySymbol[t.symbol].trades++;
      if (t.isWin) m.bySymbol[t.symbol].wins++;
      m.bySymbol[t.symbol].winRate = parseFloat(((m.bySymbol[t.symbol].wins / m.bySymbol[t.symbol].trades) * 100).toFixed(1));
    }

    // By session
    m.bySession = {};
    for (const t of trades) {
      const sess = t.session;
      if (!m.bySession[sess]) m.bySession[sess] = { pnl: 0, trades: 0, wins: 0 };
      m.bySession[sess].pnl += t.pnl;
      m.bySession[sess].trades++;
      if (t.isWin) m.bySession[sess].wins++;
    }

    m.lastUpdate = new Date().toISOString();
    this.metrics = m;
  }

  // --- Get Summary ---
  getMetricsSummary() {
    const m = this.metrics;
    return {
      winRate: m.winRate,
      avgRR: m.avgRR,
      expectancy: m.expectancy,
      expectancyR: m.expectancyR,
      profitFactor: m.profitFactor,
      maxDrawdown: m.maxDrawdown,
      sharpeRatio: m.sharpeRatio,
      totalPnL: m.totalPnL,
      totalTrades: m.totalTrades,
      currentStreak: m.currentStreak
    };
  }

  // --- Should Reduce Risk? ---
  shouldReduceRisk() {
    return this.metrics.maxDrawdown > (this.config.riskReductionDrawdown * 100);
  }

  getRiskMultiplier() {
    if (this.shouldReduceRisk()) return this.config.riskReductionFactor;
    return 1.0;
  }

  // --- Persistence ---
  _save() {
    try {
      fs.writeFileSync(this.config.performanceFile, JSON.stringify(this.metrics, null, 2));
      fs.writeFileSync(this.config.tradeLogFile, JSON.stringify(this.trades.slice(-500), null, 2));
    } catch (e) { /* silent */ }
  }

  _load() {
    try {
      if (fs.existsSync(this.config.tradeLogFile)) {
        this.trades = JSON.parse(fs.readFileSync(this.config.tradeLogFile, 'utf8'));
        this._recalculate();
      }
    } catch (e) { /* silent */ }
  }

  getFullMetrics() { return this.metrics; }
  getTrades(count = 50) { return this.trades.slice(-count); }
}

module.exports = PerformanceEngine;
```

### core/risk-engine.js

```javascript
// ============================================================================
// RISK ENGINE — Institutional Risk Management
// ============================================================================
// Hard Rules: Max 2% per trade, Max 5% daily exposure, Max 3 losses → halt
// Volatility spike → reduce size 50%, Spread widening → block entry
// Position sizing: (Balance × Risk%) / StopDistance, ATR-adjusted
// Emits: risk.check.pass, risk.check.fail, risk.halt, risk.resume
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;
const fs = require('fs');
const path = require('path');

class RiskEngine {
  constructor(config = {}) {
    this.config = {
      maxRiskPerTrade: config.maxRiskPerTrade || 0.02,       // 2%
      maxDailyExposure: config.maxDailyExposure || 0.05,     // 5%
      maxConsecutiveLosses: config.maxConsecutiveLosses || 3,
      maxDailyLoss: config.maxDailyLoss || 0.05,             // 5%
      volatilitySpikeReduction: config.volatilitySpikeReduction || 0.5,
      spreadThreshold: config.spreadThreshold || { XAUUSD: 5.0, XAGUSD: 0.50 },
      maxOpenPositions: config.maxOpenPositions || 3,
      drawdownHaltThreshold: config.drawdownHaltThreshold || 0.08, // 8% equity drawdown
      minRR: config.minRR || 1.5,                            // Minimum Risk:Reward
      pipValues: config.pipValues || { XAUUSD: 1.0, XAGUSD: 50.0 }, // $ per pip per lot
      ...config
    };

    this.state = {
      accountBalance: 0,
      equity: 0,
      peakEquity: 0,
      dailyPnL: 0,
      dailyStartBalance: 0,
      openPositions: 0,
      currentExposure: 0,      // Total risk in open trades as % of balance
      consecutiveLosses: 0,
      totalTradesToday: 0,
      halted: false,
      haltReason: null,
      haltUntil: null,
      lastCheck: null
    };
  }

  // --- Update Account Info ---
  updateAccount(balance, equity) {
    this.state.accountBalance = balance;
    this.state.equity = equity;

    if (equity > this.state.peakEquity) this.state.peakEquity = equity;

    // Check drawdown
    if (this.state.peakEquity > 0) {
      const drawdown = (this.state.peakEquity - equity) / this.state.peakEquity;
      if (drawdown > this.config.drawdownHaltThreshold) {
        this._halt(`Equity drawdown ${(drawdown * 100).toFixed(1)}% exceeds ${this.config.drawdownHaltThreshold * 100}% threshold`);
        bus.publish(EVENTS.RISK_DRAWDOWN_WARN, { drawdown: parseFloat((drawdown * 100).toFixed(2)), peak: this.state.peakEquity, current: equity });
      }
    }

    // Initialize daily balance if not set
    if (this.state.dailyStartBalance === 0) this.state.dailyStartBalance = balance;
  }

  // --- Daily Reset ---
  resetDaily() {
    this.state.dailyPnL = 0;
    this.state.dailyStartBalance = this.state.accountBalance;
    this.state.totalTradesToday = 0;
    this.state.consecutiveLosses = 0;
    if (this.state.halted && this.state.haltReason?.includes('session')) {
      this.state.halted = false;
      this.state.haltReason = null;
      bus.publish(EVENTS.RISK_RESUME, { reason: 'daily_reset' });
    }
  }

  // --- Record Trade Result ---
  recordResult(pnl) {
    this.state.dailyPnL += pnl;
    this.state.totalTradesToday++;

    if (pnl < 0) {
      this.state.consecutiveLosses++;
      if (this.state.consecutiveLosses >= this.config.maxConsecutiveLosses) {
        this._halt(`${this.state.consecutiveLosses} consecutive losses — trading halted for session`);
      }
    } else {
      this.state.consecutiveLosses = 0;
    }

    // Check daily loss limit
    const dailyLossPercent = Math.abs(this.state.dailyPnL) / this.state.dailyStartBalance;
    if (this.state.dailyPnL < 0 && dailyLossPercent > this.config.maxDailyLoss) {
      this._halt(`Daily loss ${(dailyLossPercent * 100).toFixed(1)}% exceeds ${this.config.maxDailyLoss * 100}% limit`);
      bus.publish(EVENTS.RISK_DAILY_LIMIT, { dailyPnL: this.state.dailyPnL, percent: dailyLossPercent });
    }
  }

  // --- Pre-Trade Risk Check ---
  checkEntry(params) {
    const { symbol, direction, entryPrice, stopLoss, takeProfit, spreadInfo, volatilityState, sessionState } = params;

    const checks = [];
    let passed = true;

    // 1. Halt check
    if (this.state.halted) {
      checks.push({ check: 'halt_status', passed: false, reason: this.state.haltReason });
      passed = false;
    }

    // 2. Max open positions
    if (this.state.openPositions >= this.config.maxOpenPositions) {
      checks.push({ check: 'max_positions', passed: false, reason: `${this.state.openPositions}/${this.config.maxOpenPositions} positions open` });
      passed = false;
    }

    // 3. Stop distance
    const stopDistance = Math.abs(entryPrice - stopLoss);
    if (stopDistance <= 0) {
      checks.push({ check: 'stop_distance', passed: false, reason: 'Invalid stop distance' });
      passed = false;
    }

    // 4. Risk:Reward ratio
    const tpDistance = Math.abs(takeProfit - entryPrice);
    const rr = tpDistance / stopDistance;
    if (rr < this.config.minRR) {
      checks.push({ check: 'risk_reward', passed: false, reason: `R:R ${rr.toFixed(2)} below minimum ${this.config.minRR}` });
      passed = false;
    } else {
      checks.push({ check: 'risk_reward', passed: true, value: parseFloat(rr.toFixed(2)) });
    }

    // 5. Spread check
    const spreadLimit = this.config.spreadThreshold[symbol] || 5.0;
    if (spreadInfo && spreadInfo.current > spreadLimit) {
      checks.push({ check: 'spread', passed: false, reason: `Spread ${spreadInfo.current} exceeds ${spreadLimit}` });
      passed = false;
    } else {
      checks.push({ check: 'spread', passed: true });
    }

    // 6. Volatility check
    if (volatilityState && volatilityState.regime === 'extreme') {
      checks.push({ check: 'volatility', passed: false, reason: 'Extreme volatility detected' });
      passed = false;
    } else {
      checks.push({ check: 'volatility', passed: true });
    }

    // 7. Session check
    if (sessionState && !sessionState.isLondon && !sessionState.isNY) {
      checks.push({ check: 'session', passed: false, reason: `Invalid session: ${sessionState.currentSession || 'none'}` });
      passed = false;
    } else {
      checks.push({ check: 'session', passed: true });
    }

    // 8. Daily loss check
    if (this.state.dailyStartBalance > 0) {
      const dailyLossPercent = Math.abs(Math.min(0, this.state.dailyPnL)) / this.state.dailyStartBalance;
      if (dailyLossPercent > this.config.maxDailyExposure * 0.8) {
        checks.push({ check: 'daily_exposure', passed: false, reason: `Near daily limit: ${(dailyLossPercent * 100).toFixed(1)}%` });
        passed = false;
      } else {
        checks.push({ check: 'daily_exposure', passed: true });
      }
    }

    // Calculate position size
    let positionSize = null;
    if (passed && this.state.accountBalance > 0 && stopDistance > 0) {
      positionSize = this.calculatePositionSize(symbol, stopDistance, volatilityState);
    }

    const result = {
      passed,
      checks,
      positionSize,
      riskReward: parseFloat(rr.toFixed(2)),
      stopDistance: parseFloat(stopDistance.toFixed(2)),
      timestamp: new Date().toISOString()
    };

    if (passed) {
      bus.publish(EVENTS.RISK_CHECK_PASS, result);
    } else {
      bus.publish(EVENTS.RISK_CHECK_FAIL, result);
    }

    this.state.lastCheck = result;
    return result;
  }

  // --- Position Size Calculation ---
  calculatePositionSize(symbol, stopDistance, volatilityState = null) {
    const balance = this.state.accountBalance;
    const riskAmount = balance * this.config.maxRiskPerTrade;
    const pipValue = this.config.pipValues[symbol] || 1.0;

    // Base size
    let lots = riskAmount / (stopDistance * pipValue);

    // Volatility adjustment
    if (volatilityState) {
      if (volatilityState.regime === 'high') lots *= this.config.volatilitySpikeReduction;
      if (volatilityState.regime === 'extreme') lots *= 0.25;
    }

    // Round to 2 decimals (0.01 lot minimum)
    lots = Math.max(0.01, parseFloat(lots.toFixed(2)));

    const riskPercent = ((lots * stopDistance * pipValue) / balance) * 100;

    return {
      lots,
      riskAmount: parseFloat((lots * stopDistance * pipValue).toFixed(2)),
      riskPercent: parseFloat(riskPercent.toFixed(2)),
      stopDistance: parseFloat(stopDistance.toFixed(2)),
      pipValue
    };
  }

  // --- Halt Trading ---
  _halt(reason) {
    this.state.halted = true;
    this.state.haltReason = reason;
    this.state.haltUntil = new Date(Date.now() + 4 * 3600000).toISOString(); // 4 hours

    bus.publish(EVENTS.RISK_HALT, {
      reason,
      haltUntil: this.state.haltUntil,
      dailyPnL: this.state.dailyPnL,
      consecutiveLosses: this.state.consecutiveLosses
    });

    bus.publish(EVENTS.ALERT_RISK, {
      type: 'RISK_HALT',
      message: `RISK HALT ACTIVATED\nReason: ${reason}\nTrading paused`
    });
  }

  // --- Manual Resume ---
  resume() {
    this.state.halted = false;
    this.state.haltReason = null;
    this.state.haltUntil = null;
    bus.publish(EVENTS.RISK_RESUME, { reason: 'manual_resume' });
  }

  // --- Update Open Positions Count ---
  setOpenPositions(count) {
    this.state.openPositions = count;
  }

  // --- Getters ---
  isHalted() { return this.state.halted; }
  getState() { return { ...this.state }; }
  getMaxRisk() { return this.config.maxRiskPerTrade; }
}

module.exports = RiskEngine;
```

### core/structure-engine.js

```javascript
// ============================================================================
// STRUCTURE ENGINE — Market Structure Detection (ICT/SMC)
// ============================================================================
// Detects: HH, HL, LH, LL, BOS, CHoCH, Compression, Expansion
// Emits: structure.hh, structure.hl, structure.lh, structure.ll,
//        structure.bos, structure.choch, structure.shift,
//        structure.compression, structure.expansion
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class StructureEngine {
  constructor(config = {}) {
    this.config = {
      swingLookback: config.swingLookback || 5,
      minSwingSize: config.minSwingSize || { XAUUSD: 6.0, XAGUSD: 0.80 },
      confirmationCandles: config.confirmationCandles || 2,
      compressionThreshold: config.compressionThreshold || 0.4, // ATR ratio
      expansionThreshold: config.expansionThreshold || 1.8,      // ATR ratio
      timeframes: config.timeframes || ['M15', 'H1', 'H4', 'D1'],
      ...config
    };

    // State per symbol per timeframe
    this.state = {};
    this.fvgZones = {};  // Fair Value Gaps
    this.orderBlocks = {};

    this._initState('XAUUSD');
    this._initState('XAGUSD');
  }

  _initState(symbol) {
    this.state[symbol] = {};
    this.fvgZones[symbol] = {};
    this.orderBlocks[symbol] = {};

    this.config.timeframes.forEach(tf => {
      this.state[symbol][tf] = {
        swingHighs: [],
        swingLows: [],
        lastStructure: null, // 'bullish' | 'bearish' | null
        bos: [],
        choch: [],
        trend: 'neutral',
        lastHH: null,
        lastHL: null,
        lastLH: null,
        lastLL: null
      };
      this.fvgZones[symbol][tf] = [];
      this.orderBlocks[symbol][tf] = [];
    });
  }

  // --- Analyze Candles for Structure ---
  analyze(symbol, timeframe, candles) {
    if (!candles || candles.length < this.config.swingLookback * 2 + 1) return null;

    const state = this.state[symbol]?.[timeframe];
    if (!state) return null;

    const lookback = this.config.swingLookback;
    const minSize = this.config.minSwingSize[symbol] || 6.0;

    // 1. Detect Swing Points
    const swings = this._detectSwingPoints(candles, lookback, minSize);

    // 2. Classify Structure (HH/HL/LH/LL)
    const structurePoints = this._classifyStructure(symbol, timeframe, swings);

    // 3. Detect BOS and CHoCH
    const shifts = this._detectBOSandCHoCH(symbol, timeframe, candles, structurePoints);

    // 4. Detect FVGs (Fair Value Gaps)
    const fvgs = this._detectFVG(symbol, timeframe, candles);

    // 5. Detect Order Blocks
    const obs = this._detectOrderBlocks(symbol, timeframe, candles, shifts);

    // 6. Detect Compression / Expansion
    const volatilityState = this._detectCompressionExpansion(symbol, timeframe, candles);

    // Store state
    state.swingHighs = swings.highs;
    state.swingLows = swings.lows;
    this.fvgZones[symbol][timeframe] = fvgs;
    this.orderBlocks[symbol][timeframe] = obs;

    return {
      symbol,
      timeframe,
      trend: state.trend,
      lastStructure: state.lastStructure,
      swings,
      structurePoints,
      shifts,
      fvgs,
      orderBlocks: obs,
      volatilityState
    };
  }

  // --- Detect Swing Highs and Lows ---
  _detectSwingPoints(candles, lookback, minSize) {
    const highs = [];
    const lows = [];

    for (let i = lookback; i < candles.length - lookback; i++) {
      const current = candles[i];

      // Swing High
      let isSwingHigh = true;
      for (let j = 1; j <= lookback; j++) {
        if (candles[i - j].high >= current.high || candles[i + j].high >= current.high) {
          isSwingHigh = false;
          break;
        }
      }
      if (isSwingHigh) {
        highs.push({ index: i, price: current.high, time: current.time, type: 'swing_high' });
      }

      // Swing Low
      let isSwingLow = true;
      for (let j = 1; j <= lookback; j++) {
        if (candles[i - j].low <= current.low || candles[i + j].low <= current.low) {
          isSwingLow = false;
          break;
        }
      }
      if (isSwingLow) {
        lows.push({ index: i, price: current.low, time: current.time, type: 'swing_low' });
      }
    }

    return { highs, lows };
  }

  // --- Classify Structure Points ---
  _classifyStructure(symbol, timeframe, swings) {
    const state = this.state[symbol][timeframe];
    const points = [];

    // Classify swing highs
    for (let i = 1; i < swings.highs.length; i++) {
      const prev = swings.highs[i - 1];
      const curr = swings.highs[i];

      if (curr.price > prev.price) {
        points.push({ ...curr, label: 'HH' });
        state.lastHH = curr;
        bus.publish(EVENTS.STRUCTURE_HH, { symbol, timeframe, price: curr.price, time: curr.time });
      } else {
        points.push({ ...curr, label: 'LH' });
        state.lastLH = curr;
        bus.publish(EVENTS.STRUCTURE_LH, { symbol, timeframe, price: curr.price, time: curr.time });
      }
    }

    // Classify swing lows
    for (let i = 1; i < swings.lows.length; i++) {
      const prev = swings.lows[i - 1];
      const curr = swings.lows[i];

      if (curr.price > prev.price) {
        points.push({ ...curr, label: 'HL' });
        state.lastHL = curr;
        bus.publish(EVENTS.STRUCTURE_HL, { symbol, timeframe, price: curr.price, time: curr.time });
      } else {
        points.push({ ...curr, label: 'LL' });
        state.lastLL = curr;
        bus.publish(EVENTS.STRUCTURE_LL, { symbol, timeframe, price: curr.price, time: curr.time });
      }
    }

    return points.sort((a, b) => a.index - b.index);
  }

  // --- Detect BOS and CHoCH ---
  _detectBOSandCHoCH(symbol, timeframe, candles, structurePoints) {
    const state = this.state[symbol][timeframe];
    const shifts = [];
    const lastCandle = candles[candles.length - 1];

    // BOS Bullish: price breaks above last HH in uptrend
    if (state.lastHH && state.trend === 'bullish' && lastCandle.close > state.lastHH.price) {
      const bos = {
        type: 'BOS',
        direction: 'bullish',
        level: state.lastHH.price,
        time: lastCandle.time,
        symbol,
        timeframe
      };
      shifts.push(bos);
      state.bos.push(bos);
      bus.publish(EVENTS.STRUCTURE_BOS, bos);
    }

    // BOS Bearish: price breaks below last LL in downtrend
    if (state.lastLL && state.trend === 'bearish' && lastCandle.close < state.lastLL.price) {
      const bos = {
        type: 'BOS',
        direction: 'bearish',
        level: state.lastLL.price,
        time: lastCandle.time,
        symbol,
        timeframe
      };
      shifts.push(bos);
      state.bos.push(bos);
      bus.publish(EVENTS.STRUCTURE_BOS, bos);
    }

    // CHoCH Bullish: price breaks above last LH in downtrend → trend shift
    if (state.lastLH && state.trend === 'bearish' && lastCandle.close > state.lastLH.price) {
      state.trend = 'bullish';
      state.lastStructure = 'bullish';
      const choch = {
        type: 'CHoCH',
        direction: 'bullish',
        level: state.lastLH.price,
        time: lastCandle.time,
        symbol,
        timeframe
      };
      shifts.push(choch);
      state.choch.push(choch);
      bus.publish(EVENTS.STRUCTURE_CHOCH, choch);
      bus.publish(EVENTS.STRUCTURE_SHIFT, { ...choch, newTrend: 'bullish' });
    }

    // CHoCH Bearish: price breaks below last HL in uptrend → trend shift
    if (state.lastHL && state.trend === 'bullish' && lastCandle.close < state.lastHL.price) {
      state.trend = 'bearish';
      state.lastStructure = 'bearish';
      const choch = {
        type: 'CHoCH',
        direction: 'bearish',
        level: state.lastHL.price,
        time: lastCandle.time,
        symbol,
        timeframe
      };
      shifts.push(choch);
      state.choch.push(choch);
      bus.publish(EVENTS.STRUCTURE_CHOCH, choch);
      bus.publish(EVENTS.STRUCTURE_SHIFT, { ...choch, newTrend: 'bearish' });
    }

    // Detect initial trend from structure points
    if (state.trend === 'neutral' && structurePoints.length >= 4) {
      const recent = structurePoints.slice(-4);
      const hhCount = recent.filter(p => p.label === 'HH').length;
      const hlCount = recent.filter(p => p.label === 'HL').length;
      const lhCount = recent.filter(p => p.label === 'LH').length;
      const llCount = recent.filter(p => p.label === 'LL').length;

      if (hhCount + hlCount > lhCount + llCount) state.trend = 'bullish';
      else if (lhCount + llCount > hhCount + hlCount) state.trend = 'bearish';
    }

    return shifts;
  }

  // --- Detect Fair Value Gaps ---
  _detectFVG(symbol, timeframe, candles) {
    const fvgs = [];
    if (candles.length < 3) return fvgs;

    for (let i = 2; i < candles.length; i++) {
      const c1 = candles[i - 2]; // First candle
      const c2 = candles[i - 1]; // Middle candle (FVG body)
      const c3 = candles[i];     // Third candle

      // Bullish FVG: Gap between c1.high and c3.low
      if (c3.low > c1.high) {
        fvgs.push({
          type: 'bullish_fvg',
          top: c3.low,
          bottom: c1.high,
          mid: (c3.low + c1.high) / 2,
          time: c2.time,
          index: i - 1,
          filled: false
        });
      }

      // Bearish FVG: Gap between c3.high and c1.low
      if (c3.high < c1.low) {
        fvgs.push({
          type: 'bearish_fvg',
          top: c1.low,
          bottom: c3.high,
          mid: (c1.low + c3.high) / 2,
          time: c2.time,
          index: i - 1,
          filled: false
        });
      }
    }

    // Mark filled FVGs
    const lastPrice = candles[candles.length - 1].close;
    fvgs.forEach(fvg => {
      if (fvg.type === 'bullish_fvg' && lastPrice <= fvg.bottom) fvg.filled = true;
      if (fvg.type === 'bearish_fvg' && lastPrice >= fvg.top) fvg.filled = true;
    });

    return fvgs.filter(f => !f.filled).slice(-10); // Keep last 10 unfilled
  }

  // --- Detect Order Blocks ---
  _detectOrderBlocks(symbol, timeframe, candles, shifts) {
    const obs = [];
    if (candles.length < 5) return obs;

    // Find candles before BOS/CHoCH as potential OBs
    for (const shift of shifts) {
      const shiftIndex = candles.findIndex(c => c.time === shift.time);
      if (shiftIndex < 2) continue;

      // Look for last opposing candle before the shift
      for (let i = shiftIndex - 1; i >= Math.max(0, shiftIndex - 5); i--) {
        const candle = candles[i];

        if (shift.direction === 'bullish' && candle.close < candle.open) {
          // Bearish candle before bullish BOS = Bullish OB
          obs.push({
            type: 'bullish_ob',
            high: candle.high,
            low: candle.low,
            mid: (candle.high + candle.low) / 2,
            time: candle.time,
            shift: shift.type,
            tested: false
          });
          break;
        }

        if (shift.direction === 'bearish' && candle.close > candle.open) {
          // Bullish candle before bearish BOS = Bearish OB
          obs.push({
            type: 'bearish_ob',
            high: candle.high,
            low: candle.low,
            mid: (candle.high + candle.low) / 2,
            time: candle.time,
            shift: shift.type,
            tested: false
          });
          break;
        }
      }
    }

    return obs;
  }

  // --- Detect Compression / Expansion ---
  _detectCompressionExpansion(symbol, timeframe, candles) {
    if (candles.length < 20) return { state: 'unknown' };

    // Calculate ATR
    const ranges = candles.slice(-20).map(c => c.high - c.low);
    const atr = ranges.reduce((a, b) => a + b, 0) / ranges.length;
    const recentRange = ranges[ranges.length - 1];
    const ratio = recentRange / atr;

    let volState = 'normal';
    if (ratio < this.config.compressionThreshold) {
      volState = 'compression';
      bus.publish(EVENTS.STRUCTURE_COMPRESSION, { symbol, timeframe, ratio, atr });
    } else if (ratio > this.config.expansionThreshold) {
      volState = 'expansion';
      bus.publish(EVENTS.STRUCTURE_EXPANSION, { symbol, timeframe, ratio, atr });
    }

    return { state: volState, ratio: parseFloat(ratio.toFixed(2)), atr: parseFloat(atr.toFixed(2)) };
  }

  // --- Get Full State ---
  getState(symbol, timeframe) {
    return {
      structure: this.state[symbol]?.[timeframe] || null,
      fvgs: this.fvgZones[symbol]?.[timeframe] || [],
      orderBlocks: this.orderBlocks[symbol]?.[timeframe] || []
    };
  }

  // --- Get Multi-Timeframe Alignment ---
  getMTFAlignment(symbol) {
    const alignment = {};
    this.config.timeframes.forEach(tf => {
      const state = this.state[symbol]?.[tf];
      alignment[tf] = state ? state.trend : 'unknown';
    });

    const trends = Object.values(alignment);
    const bullish = trends.filter(t => t === 'bullish').length;
    const bearish = trends.filter(t => t === 'bearish').length;

    return {
      timeframes: alignment,
      dominant: bullish > bearish ? 'bullish' : bearish > bullish ? 'bearish' : 'mixed',
      alignmentScore: Math.max(bullish, bearish) / trends.length,
      aligned: bullish === trends.length || bearish === trends.length
    };
  }
}

module.exports = StructureEngine;
```

### core/volatility-engine.js

```javascript
// ============================================================================
// VOLATILITY ENGINE — ATR, Spike Detection, Regime Classification
// ============================================================================
// Monitors volatility across timeframes. Detects spikes and low-vol regimes.
// Used by Risk Engine to adjust position sizing.
// Emits: volatility.update, volatility.spike, volatility.low
// ============================================================================

const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class VolatilityEngine {
  constructor(config = {}) {
    this.config = {
      atrPeriod: config.atrPeriod || 14,
      spikeMultiplier: config.spikeMultiplier || 2.5,
      lowVolMultiplier: config.lowVolMultiplier || 0.5,
      extremeSpikeMultiplier: config.extremeSpikeMultiplier || 4.0,
      timeframes: config.timeframes || ['M15', 'H1', 'H4', 'D1'],
      ...config
    };

    this.state = {};
    ['XAUUSD', 'XAGUSD'].forEach(symbol => {
      this.state[symbol] = {};
      this.config.timeframes.forEach(tf => {
        this.state[symbol][tf] = {
          atr: 0,
          atrPercent: 0,
          currentRange: 0,
          avgRange: 0,
          regime: 'normal', // low | normal | high | extreme
          spikeDetected: false,
          history: []
        };
      });
    });
  }

  // --- Calculate ATR and Volatility Metrics ---
  analyze(symbol, timeframe, candles) {
    if (!candles || candles.length < this.config.atrPeriod + 1) return null;

    const state = this.state[symbol]?.[timeframe];
    if (!state) return null;

    // Calculate True Range
    const trueRanges = [];
    for (let i = 1; i < candles.length; i++) {
      const high = candles[i].high;
      const low = candles[i].low;
      const prevClose = candles[i - 1].close;
      const tr = Math.max(high - low, Math.abs(high - prevClose), Math.abs(low - prevClose));
      trueRanges.push(tr);
    }

    // ATR (Simple Moving Average of True Range)
    const recentTRs = trueRanges.slice(-this.config.atrPeriod);
    const atr = recentTRs.reduce((a, b) => a + b, 0) / recentTRs.length;

    // Current candle range
    const lastCandle = candles[candles.length - 1];
    const currentRange = lastCandle.high - lastCandle.low;

    // Average range (last 20)
    const ranges = candles.slice(-20).map(c => c.high - c.low);
    const avgRange = ranges.reduce((a, b) => a + b, 0) / ranges.length;

    // ATR as percentage of price
    const atrPercent = (atr / lastCandle.close) * 100;

    // Volatility regime
    const rangeRatio = currentRange / atr;
    let regime = 'normal';
    let spikeDetected = false;

    if (rangeRatio >= this.config.extremeSpikeMultiplier) {
      regime = 'extreme';
      spikeDetected = true;
      bus.publish(EVENTS.VOLATILITY_SPIKE, {
        symbol, timeframe, rangeRatio: parseFloat(rangeRatio.toFixed(2)),
        atr: parseFloat(atr.toFixed(2)), currentRange: parseFloat(currentRange.toFixed(2)),
        severity: 'extreme'
      });
    } else if (rangeRatio >= this.config.spikeMultiplier) {
      regime = 'high';
      spikeDetected = true;
      bus.publish(EVENTS.VOLATILITY_SPIKE, {
        symbol, timeframe, rangeRatio: parseFloat(rangeRatio.toFixed(2)),
        atr: parseFloat(atr.toFixed(2)), currentRange: parseFloat(currentRange.toFixed(2)),
        severity: 'high'
      });
    } else if (rangeRatio <= this.config.lowVolMultiplier) {
      regime = 'low';
      bus.publish(EVENTS.VOLATILITY_LOW, {
        symbol, timeframe, rangeRatio: parseFloat(rangeRatio.toFixed(2)),
        atr: parseFloat(atr.toFixed(2))
      });
    }

    // Bollinger Band Width (volatility gauge)
    const closes = candles.slice(-20).map(c => c.close);
    const sma = closes.reduce((a, b) => a + b, 0) / closes.length;
    const stdDev = Math.sqrt(closes.reduce((s, v) => s + Math.pow(v - sma, 2), 0) / closes.length);
    const bbWidth = (stdDev * 2) / sma * 100;

    // Update state
    Object.assign(state, {
      atr: parseFloat(atr.toFixed(2)),
      atrPercent: parseFloat(atrPercent.toFixed(4)),
      currentRange: parseFloat(currentRange.toFixed(2)),
      avgRange: parseFloat(avgRange.toFixed(2)),
      regime,
      spikeDetected,
      rangeRatio: parseFloat(rangeRatio.toFixed(2)),
      bbWidth: parseFloat(bbWidth.toFixed(4)),
      stdDev: parseFloat(stdDev.toFixed(2))
    });

    // History for trend analysis
    state.history.push({ time: lastCandle.time, atr: state.atr, regime });
    if (state.history.length > 100) state.history = state.history.slice(-50);

    bus.publish(EVENTS.VOLATILITY_UPDATE, { symbol, timeframe, ...state });

    return state;
  }

  // --- Get ATR for Stop Loss Calculation ---
  getATR(symbol, timeframe = 'H1') {
    return this.state[symbol]?.[timeframe]?.atr || 0;
  }

  // --- Get Volatility Regime ---
  getRegime(symbol, timeframe = 'H1') {
    return this.state[symbol]?.[timeframe]?.regime || 'unknown';
  }

  // --- Is Spike Active ---
  isSpikeActive(symbol) {
    return this.config.timeframes.some(tf =>
      this.state[symbol]?.[tf]?.spikeDetected === true
    );
  }

  // --- Get Position Size Multiplier Based on Volatility ---
  getSizeMultiplier(symbol) {
    const h1Regime = this.getRegime(symbol, 'H1');
    switch (h1Regime) {
      case 'extreme': return 0.25;  // Quarter size
      case 'high': return 0.5;      // Half size
      case 'low': return 1.0;       // Normal (could increase in trending)
      default: return 1.0;          // Normal
    }
  }

  // --- Get Full State ---
  getState(symbol) {
    return this.state[symbol] || {};
  }
}

module.exports = VolatilityEngine;
```

### dashboard/desk-dashboard.json

```json
{
  "dashboard": "metals-desk-os",
  "version": "1.0.0",
  "refreshIntervalMs": 2000,
  "websocketUrl": "ws://localhost:3078",
  "widgets": [
    { "id": "live-bias", "title": "Live Bias", "icon": "📊", "fields": ["htfBias", "intradayBias", "conviction", "alignmentScore"] },
    { "id": "active-trades", "title": "Active Trades", "icon": "💰", "fields": ["symbol", "direction", "entry", "sl", "rr", "pnl"] },
    { "id": "macro-panel", "title": "Macro Panel", "icon": "🌍", "fields": ["dxy", "us10y", "riskSentiment", "newsCountdown"] },
    { "id": "liquidity-map", "title": "Liquidity Map", "icon": "🧠", "fields": ["equalHighs", "equalLows", "sweepMarkers"] },
    { "id": "performance", "title": "Performance", "icon": "📉", "fields": ["winRate", "avgRR", "expectancy", "maxDrawdown", "sharpe"] },
    { "id": "session", "title": "Session", "icon": "🕐", "fields": ["currentSession", "killZone", "isOverlap"] },
    { "id": "risk-status", "title": "Risk Status", "icon": "🛡", "fields": ["halted", "consecutiveLosses", "dailyPnL", "exposure"] },
    { "id": "volatility", "title": "Volatility", "icon": "⚡", "fields": ["atr", "regime", "spikeDetected"] },
    { "id": "event-log", "title": "Event Log", "icon": "📋", "fields": ["timestamp", "event", "data"] }
  ]
}
```

### dashboard/metrics.json

```json
{
  "winRate": 0,
  "avgRR": 0,
  "expectancy": 0,
  "profitFactor": 0,
  "maxDrawdown": 0,
  "sharpeRatio": 0,
  "totalPnL": 0,
  "totalTrades": 0,
  "lastUpdate": null
}
```

### dashboard/websocket-feed.js

```javascript
// ============================================================================
// WEBSOCKET FEED — Real-Time Dashboard Data Broadcaster
// ============================================================================
// Broadcasts system state to connected dashboard clients via WebSocket.
// Provides live: prices, bias, positions, risk, performance metrics.
// ============================================================================

const WebSocket = require('ws');
const bus = require('../automation/event-bus');
const { EVENTS } = bus;

class WebSocketFeed {
  constructor(config = {}) {
    this.config = {
      port: config.port || 3078,
      broadcastIntervalMs: config.broadcastIntervalMs || 2000,
      ...config
    };

    this.wss = null;
    this.clients = new Set();
    this.latestState = {};
    this.broadcastInterval = null;
  }

  start(systemState) {
    this.wss = new WebSocket.Server({ port: this.config.port });

    this.wss.on('connection', (ws) => {
      this.clients.add(ws);
      console.log(`[WS-FEED] Client connected. Total: ${this.clients.size}`);

      // Send current state on connect
      ws.send(JSON.stringify({ type: 'snapshot', data: this.latestState }));

      ws.on('close', () => {
        this.clients.delete(ws);
      });

      ws.on('message', (msg) => {
        try {
          const cmd = JSON.parse(msg);
          if (cmd.action === 'setMode') {
            bus.setMode(cmd.mode);
          }
        } catch (e) { /* ignore */ }
      });
    });

    // Subscribe to key events and broadcast
    const broadcastEvents = [
      EVENTS.PRICE_UPDATE,
      EVENTS.BIAS_UPDATE,
      EVENTS.STRUCTURE_SHIFT,
      EVENTS.LIQUIDITY_SWEEP,
      EVENTS.MACRO_UPDATE,
      EVENTS.RISK_HALT,
      EVENTS.RISK_RESUME,
      EVENTS.ORDER_FILLED,
      EVENTS.ORDER_CLOSED,
      EVENTS.PERFORMANCE_UPDATE,
      EVENTS.VOLATILITY_UPDATE,
      EVENTS.SESSION_CHANGE,
      EVENTS.SYSTEM_HEARTBEAT
    ];

    broadcastEvents.forEach(event => {
      bus.on(event, (data) => {
        this._broadcast({ type: 'event', event, data, timestamp: Date.now() });
      });
    });

    // Periodic full state broadcast
    this.broadcastInterval = setInterval(() => {
      if (systemState) {
        this.latestState = typeof systemState === 'function' ? systemState() : systemState;
        this._broadcast({ type: 'state', data: this.latestState });
      }
    }, this.config.broadcastIntervalMs);

    console.log(`[WS-FEED] Started on port ${this.config.port}`);
  }

  stop() {
    if (this.broadcastInterval) clearInterval(this.broadcastInterval);
    if (this.wss) this.wss.close();
    this.clients.clear();
  }

  _broadcast(data) {
    const msg = JSON.stringify(data);
    for (const client of this.clients) {
      if (client.readyState === WebSocket.OPEN) {
        client.send(msg);
      }
    }
  }

  getClientCount() { return this.clients.size; }
}

module.exports = WebSocketFeed;
```

### data/bias-memory.json

```json
{"timestamp":null,"bias":{},"history":[]}
```

### data/performance.json

```json
{}
```

### data/state.json

```json
{
  "mode": 1,
  "modeName": "Advisory",
  "instruments": ["XAUUSD", "XAGUSD"],
  "startedAt": null,
  "lastUpdate": null,
  "halted": false,
  "haltReason": null,
  "activeConnections": {
    "mt5": false,
    "priceFeed": false,
    "websocket": false,
    "whatsapp": false,
    "telegram": false
  },
  "notes": "Mode 1=Advisory, 2=Semi-Automated, 3=Fully-Automated, 4=Risk-Off"
}
```

### data/trade-log.json

```json
[]
```

### index.js

```javascript
#!/usr/bin/env node
// ============================================================================
// METALS DESK OS — Main Entry Point & Orchestrator
// ============================================================================
// This file initializes all engines, connects the pipeline, and starts
// the continuous trading loop:
//
// PRICE FEED → STRUCTURE → LIQUIDITY → MACRO → BIAS → VOLATILITY →
// RISK → EXECUTION → BROKER → PERFORMANCE → DASHBOARD → ALERTS
//
// Install: ~/.openclaw/agents/trader/agent/metals-desk-os/
// Run: node index.js
// ============================================================================

require('dotenv').config();
const fs = require('fs');
const path = require('path');

// --- Import Event Bus (Central Nervous System) ---
const bus = require('./automation/event-bus');
const { EVENTS } = bus;

// --- Import Automation ---
const PriceFeed = require('./automation/price-feed');
const SessionEngine = require('./automation/session-engine');
const Scheduler = require('./automation/scheduler');
const NewsMonitor = require('./automation/news-monitor');

// --- Import Core Engines ---
const StructureEngine = require('./core/structure-engine');
const LiquidityEngine = require('./core/liquidity-engine');
const BiasEngine = require('./core/bias-engine');
const MacroEngine = require('./core/macro-engine');
const VolatilityEngine = require('./core/volatility-engine');
const RiskEngine = require('./core/risk-engine');
const ExecutionEngine = require('./core/execution-engine');
const PerformanceEngine = require('./core/performance-engine');

// --- Import Broker ---
const MT5Connector = require('./broker/mt5-connector');
const RiskGuard = require('./broker/risk-guard');
const OrderManager = require('./broker/order-manager');

// --- Import Alerts ---
const WhatsAppAlert = require('./alerts/whatsapp-alert');
const TelegramAlert = require('./alerts/telegram-alert');
const RiskAlert = require('./alerts/risk-alert');

// --- Import Dashboard ---
const WebSocketFeed = require('./dashboard/websocket-feed');

// ============================================================================
// INITIALIZATION
// ============================================================================

class MetalsDeskOS {
  constructor() {
    console.log('');
    console.log('╔══════════════════════════════════════════════════╗');
    console.log('║          METALS DESK OS v1.0.0                  ║');
    console.log('║    Institutional Trading Operating System        ║');
    console.log('║    XAU/USD • XAG/USD                            ║');
    console.log('║    Architecture: Event-Driven, Risk-First       ║');
    console.log('╚══════════════════════════════════════════════════╝');
    console.log('');

    // Load state
    this.stateFile = path.join(__dirname, 'data/state.json');
    this.state = this._loadState();

    // Set system mode
    bus.setMode(this.state.mode || 1);

    // --- Instantiate Engines ---
    this.priceFeed = new PriceFeed();
    this.sessionEngine = new SessionEngine();
    this.scheduler = new Scheduler();
    this.newsMonitor = new NewsMonitor();

    this.structureEngine = new StructureEngine();
    this.liquidityEngine = new LiquidityEngine();
    this.biasEngine = new BiasEngine();
    this.macroEngine = new MacroEngine();
    this.volatilityEngine = new VolatilityEngine();
    this.riskEngine = new RiskEngine();
    this.executionEngine = new ExecutionEngine();
    this.performanceEngine = new PerformanceEngine();

    this.mt5 = new MT5Connector();
    this.riskGuard = new RiskGuard(this.mt5);
    this.orderManager = new OrderManager(this.mt5, this.riskGuard, this.performanceEngine);

    this.whatsApp = new WhatsAppAlert();
    this.telegram = new TelegramAlert();
    this.riskAlert = new RiskAlert(this.whatsApp, this.telegram);

    this.wsFeed = new WebSocketFeed();

    // Loop control
    this.mainLoopInterval = null;
    this.instruments = ['XAUUSD', 'XAGUSD'];
  }

  // --- Start the System ---
  async start() {
    console.log('[METALS-DESK-OS] Starting all engines...');

    // 1. Connect to broker
    const brokerConnected = await this.mt5.connect();
    console.log(`[INIT] MT5 Connector: ${brokerConnected ? '✅ Connected' : '⚠️ Offline (simulated mode)'}`);

    // 2. Initialize price feed
    const feedConnected = await this.priceFeed.initialize();
    console.log(`[INIT] Price Feed: ${feedConnected ? '✅ Live' : '⚠️ Simulated'}`);

    // 3. Start automation layer
    this.priceFeed.start();
    this.sessionEngine.start();
    this.scheduler.start();
    this.newsMonitor.start();
    await this.newsMonitor.loadCalendar();

    // 4. Start broker management
    this.riskGuard.start();
    this.orderManager.start();

    // 5. Start alerts
    this.whatsApp.start();
    this.telegram.start();
    this.riskAlert.start();

    // 6. Start dashboard WebSocket
    this.wsFeed.start(() => this.getFullState());

    // 7. Wire up the main analysis pipeline
    this._setupPipeline();

    // 8. Start main loop
    this.mainLoopInterval = setInterval(() => this._mainLoop(), 5000);

    // 9. Update state
    this.state.startedAt = new Date().toISOString();
    this.state.activeConnections.mt5 = brokerConnected;
    this.state.activeConnections.priceFeed = feedConnected;
    this.state.activeConnections.websocket = true;
    this._saveState();

    // 10. Emit system start
    bus.publish(EVENTS.SYSTEM_START, {
      mode: bus.getMode(),
      instruments: this.instruments,
      timestamp: new Date().toISOString()
    });

    console.log('');
    console.log('[METALS-DESK-OS] ✅ All engines running');
    console.log(`[METALS-DESK-OS] Mode: ${['', 'Advisory', 'Semi-Auto', 'Full-Auto', 'Risk-Off'][bus.getMode()]}`);
    console.log(`[METALS-DESK-OS] Dashboard WebSocket: ws://localhost:${this.wsFeed.config.port}`);
    console.log(`[METALS-DESK-OS] Instruments: ${this.instruments.join(', ')}`);
    console.log('');

    // Update account info
    if (brokerConnected) {
      const accountInfo = await this.mt5.getAccountInfo();
      if (accountInfo) {
        this.riskEngine.updateAccount(accountInfo.balance, accountInfo.equity);
        console.log(`[INIT] Account Balance: $${accountInfo.balance} | Equity: $${accountInfo.equity}`);
      }
    }

    return true;
  }

  // --- Stop the System ---
  stop() {
    console.log('[METALS-DESK-OS] Shutting down...');

    if (this.mainLoopInterval) clearInterval(this.mainLoopInterval);
    this.priceFeed.stop();
    this.sessionEngine.stop();
    this.scheduler.stop();
    this.newsMonitor.stop();
    this.riskGuard.stop();
    this.wsFeed.stop();

    bus.publish(EVENTS.SYSTEM_STOP, { timestamp: new Date().toISOString() });
    this._saveState();

    console.log('[METALS-DESK-OS] ✅ Shutdown complete');
  }

  // ============================================================================
  // MAIN ANALYSIS PIPELINE
  // ============================================================================

  _setupPipeline() {
    // On each price update, run the analysis pipeline
    bus.on(EVENTS.PRICE_UPDATE, (data) => {
      if (!data.price || !data.candles) return;
      this._analyzePipeline(data.symbol || data.price.symbol, data);
    });

    // On daily reset, reset risk counters
    bus.on('scheduler.daily.reset', () => {
      this.riskEngine.resetDaily();
      console.log('[PIPELINE] Daily reset completed');
    });

    // On macro check, update macro engine
    bus.on('scheduler.macro.check', () => {
      // In production, fetch live DXY/yield data here
      console.log('[PIPELINE] Macro check tick');
    });
  }

  _analyzePipeline(symbol, priceData) {
    try {
      const candles = priceData.candles || {};
      const currentPrice = priceData.price;

      // --- 1. Structure Analysis (multi-timeframe) ---
      const structureResults = {};
      for (const tf of ['M15', 'H1', 'H4', 'D1']) {
        const tfCandles = candles[tf];
        if (tfCandles && tfCandles.length > 20) {
          structureResults[tf] = this.structureEngine.analyze(symbol, tf, tfCandles);
        }
      }
      const mtfAlignment = this.structureEngine.getMTFAlignment(symbol);

      // --- 2. Liquidity Analysis ---
      const sessionLevels = this.sessionEngine.getKeyLevels(symbol);
      const h1Candles = candles['H1'] || [];
      const liquidityResult = this.liquidityEngine.analyze(symbol, 'H1', h1Candles, sessionLevels);

      // --- 3. Volatility Analysis ---
      for (const tf of ['M15', 'H1', 'H4', 'D1']) {
        const tfCandles = candles[tf];
        if (tfCandles && tfCandles.length > 20) {
          this.volatilityEngine.analyze(symbol, tf, tfCandles);
        }
      }
      const h1Volatility = this.volatilityEngine.getState(symbol)['H1'] || {};

      // --- 4. News Check ---
      const newsState = this.newsMonitor.getState();
      this.macroEngine.setNewsProximity(newsState.isBlocking || newsState.upcomingCount > 0, newsState.isBlocking);

      // --- 5. Bias Calculation ---
      const sessionState = this.sessionEngine.getState();
      const macroState = this.macroEngine.getState();
      const h1Structure = this.structureEngine.getState(symbol, 'H1');
      const fvgs = h1Structure?.fvgs || [];

      const bias = this.biasEngine.calculate(symbol, {
        structureMTF: mtfAlignment,
        liquidityState: this.liquidityEngine.getLiquidityMap(symbol),
        macroState,
        sessionState,
        volatilityState: h1Volatility,
        fvgs
      });

      // --- 6. Execution Evaluation ---
      if (bus.isTradingAllowed() && !this.riskEngine.isHalted()) {
        const signal = this.executionEngine.evaluate({
          symbol,
          currentPrice,
          bias,
          structure: h1Structure,
          liquidity: liquidityResult,
          macro: macroState,
          volatility: h1Volatility,
          session: sessionState,
          risk: this.riskEngine,
          fvgs,
          orderBlocks: h1Structure?.orderBlocks || []
        });

        // In advisory mode, log the signal
        if (bus.getMode() === 1 && signal.passed) {
          console.log(`[SIGNAL] ${symbol} ${signal.direction?.toUpperCase()} | Entry: ${signal.entry} | SL: ${signal.sl} | Conviction: ${signal.conviction}`);
        }
      }
    } catch (error) {
      bus.publish(EVENTS.SYSTEM_ERROR, { engine: 'pipeline', error: error.message, symbol });
    }
  }

  // --- Main Loop (periodic tasks) ---
  _mainLoop() {
    // Sync account info periodically
    if (this.mt5.isConnected()) {
      this.mt5.getAccountInfo().then(info => {
        if (info) this.riskEngine.updateAccount(info.balance, info.equity);
      }).catch(() => {});

      // Sync open position count
      this.mt5.getPositions().then(positions => {
        this.riskEngine.setOpenPositions(positions.length);
      }).catch(() => {});
    }
  }

  // ============================================================================
  // STATE & API
  // ============================================================================

  getFullState() {
    return {
      system: {
        mode: bus.getMode(),
        modeName: ['', 'Advisory', 'Semi-Auto', 'Full-Auto', 'Risk-Off'][bus.getMode()],
        uptime: process.uptime(),
        health: bus.getHealth()
      },
      bias: {
        XAUUSD: this.biasEngine.getBias('XAUUSD'),
        XAGUSD: this.biasEngine.getBias('XAGUSD')
      },
      prices: {
        XAUUSD: this.priceFeed.getPrice('XAUUSD'),
        XAGUSD: this.priceFeed.getPrice('XAGUSD')
      },
      session: this.sessionEngine.getState(),
      macro: this.macroEngine.getState(),
      risk: this.riskEngine.getState(),
      volatility: {
        XAUUSD: this.volatilityEngine.getState('XAUUSD'),
        XAGUSD: this.volatilityEngine.getState('XAGUSD')
      },
      performance: this.performanceEngine.getMetricsSummary(),
      positions: this.mt5.getOpenOrders(),
      news: this.newsMonitor.getState(),
      liquidity: {
        XAUUSD: this.liquidityEngine.getLiquidityMap('XAUUSD'),
        XAGUSD: this.liquidityEngine.getLiquidityMap('XAGUSD')
      },
      alerts: this.riskAlert.getRecentAlerts(10),
      timestamp: new Date().toISOString()
    };
  }

  setMode(mode) {
    bus.setMode(mode);
    this.state.mode = mode;
    this._saveState();
  }

  _loadState() {
    try {
      return JSON.parse(fs.readFileSync(this.stateFile, 'utf8'));
    } catch (e) {
      return { mode: 1 };
    }
  }

  _saveState() {
    try {
      this.state.lastUpdate = new Date().toISOString();
      fs.writeFileSync(this.stateFile, JSON.stringify(this.state, null, 2));
    } catch (e) { /* silent */ }
  }
}

// ============================================================================
// BOOT
// ============================================================================

const desk = new MetalsDeskOS();

// Graceful shutdown
process.on('SIGINT', () => { desk.stop(); process.exit(0); });
process.on('SIGTERM', () => { desk.stop(); process.exit(0); });

// Start
desk.start().then(() => {
  console.log('[METALS-DESK-OS] 🏛 Desk is operational');
}).catch(err => {
  console.error('[METALS-DESK-OS] FATAL:', err.message);
  process.exit(1);
});

module.exports = MetalsDeskOS;
```

### manifest.json

```json
{
  "system": "metals-desk-os",
  "version": "1.0.0",
  "runtime": "node",
  "minNodeVersion": "18.0.0",
  "architecture": "event-driven",
  "philosophy": "risk-first",
  "config": {
    "stateFile": "./data/state.json",
    "tradeLogFile": "./data/trade-log.json",
    "performanceFile": "./data/performance.json",
    "biasMemoryFile": "./data/bias-memory.json",
    "loopIntervalMs": 5000,
    "pricePollingMs": 1000,
    "dashboardPort": 3077,
    "websocketPort": 3078
  },
  "environment": {
    "MT5_SERVER": "",
    "MT5_LOGIN": "",
    "MT5_PASSWORD": "",
    "MT5_ACCOUNT_ID": "",
    "METAAPI_TOKEN": "",
    "WHATSAPP_API_URL": "",
    "WHATSAPP_TOKEN": "",
    "WHATSAPP_PHONE": "",
    "TELEGRAM_BOT_TOKEN": "",
    "TELEGRAM_CHAT_ID": "",
    "NEWS_API_KEY": "",
    "OPENROUTER_API_KEY": "",
    "ANTHROPIC_API_KEY": ""
  },
  "pipeline": [
    "price-feed",
    "session-engine",
    "structure-engine",
    "liquidity-engine",
    "macro-engine",
    "bias-engine",
    "volatility-engine",
    "risk-engine",
    "execution-engine",
    "performance-engine"
  ],
  "safetyHalts": [
    "dailyLossExceeded",
    "spreadAnomaly",
    "volatilitySpikeExtreme",
    "newsSpikeDetected",
    "brokerDisconnection",
    "consecutiveLossLimit"
  ]
}
```

### package.json

```json
{
  "name": "metals-desk-os",
  "version": "1.0.0",
  "description": "Institutional Desk-Level Fully Automated Trading OS for XAU/USD and XAG/USD",
  "main": "index.js",
  "scripts": {
    "start": "node index.js",
    "dev": "nodemon index.js",
    "advisory": "MODE=1 node index.js",
    "semi-auto": "MODE=2 node index.js",
    "full-auto": "MODE=3 node index.js",
    "risk-off": "MODE=4 node index.js",
    "test": "node test.js"
  },
  "dependencies": {
    "metaapi.cloud-sdk": "^27.0.0",
    "ws": "^8.16.0",
    "axios": "^1.7.0",
    "node-cron": "^3.0.3",
    "eventemitter3": "^5.0.1",
    "winston": "^3.11.0",
    "dotenv": "^16.4.0"
  },
  "devDependencies": {
    "nodemon": "^3.0.0"
  },
  "author": "Carlos @ OpenClaw",
  "license": "MIT"
}
```

### prompts/execution.txt

```text
EXECUTION PROTOCOL

BEFORE EVERY TRADE:
1. Confirm bias conviction > 65/100
2. Confirm alignment score > 0.6
3. Confirm liquidity sweep within last 3 candles
4. Confirm BOS/CHoCH in trade direction
5. Confirm session = London or NY
6. Confirm macro risk = low or medium
7. Confirm spread < threshold
8. Confirm no news block active
9. Confirm daily loss < 80% of limit
10. Confirm consecutive losses < 3

ORDER PLACEMENT:
- Limit order at FVG midpoint (preferred)
- Limit order at OB midpoint (secondary)
- Market order only if displacement confirms (last resort)
- SL: Below/above last swing structure + buffer
- TP1: 1.5R (close 40%)
- TP2: 2.5R (close 30%)
- TP3: 4.0R (close 30%)

POST-ENTRY MANAGEMENT:
1. When TP1 hit → partial close 40% → move SL to BE + buffer
2. When TP2 hit → partial close 30% → trail SL under last swing
3. When TP3 hit → close remaining → log trade
4. If structure breaks against → close at market

FAILSAFES:
- API error on order: DO NOT RETRY, alert and log
- Order rejected: alert, log, DO NOT re-submit
- Disconnect: close all positions immediately
- Spread spike during open position: tighten management, prepare to close
```

### prompts/intraday.txt

```text
INTRADAY METALS TRADING PROTOCOL

TIMEFRAME FOCUS: M15 entry, H1 structure, H4 bias confirmation

PRE-SESSION CHECKLIST:
1. Identify HTF bias from H4/D1 structure
2. Mark previous session highs/lows
3. Mark equal highs/lows (liquidity pools)
4. Note any upcoming high-impact news
5. Check DXY and yield direction
6. Confirm current session and kill zone

ENTRY SEQUENCE:
1. Wait for liquidity sweep (price takes out a pool)
2. Look for CHoCH or BOS on M15/H1
3. Identify FVG or Order Block for entry
4. Confirm bias alignment across timeframes
5. Validate through Risk Engine
6. Execute with multi-TP management

KILL ZONE WINDOWS (UTC):
- Asian KZ: 00:00 - 03:00
- London Open KZ: 07:00 - 10:00
- NY Open KZ: 12:00 - 15:00
- London Close KZ: 14:00 - 16:00

PRIORITY: London Open and NY Open are highest probability
London/NY Overlap (12:00-16:00 UTC) = maximum volatility window

AVOID:
- Asian session entries (low volume, manipulation)
- Entries outside kill zones (unless exceptional setup)
- Counter-trend trades against HTF bias
- Trading around high-impact news (20 min buffer)
```

### prompts/swing.txt

```text
SWING METALS TRADING PROTOCOL

TIMEFRAME FOCUS: H4 entry, D1 structure, W1 bias

BIAS DETERMINATION:
1. Weekly candle structure (HH/HL = bullish, LH/LL = bearish)
2. Daily structure must align with weekly
3. H4 provides entry timing within D1 structure

ENTRY CRITERIA:
1. Weekly/Daily liquidity sweep confirmed
2. D1 BOS or CHoCH in direction of weekly bias
3. H4 pullback into D1 FVG or Order Block
4. Macro environment supports direction
5. No high-impact event cluster in next 48 hours

POSITION MANAGEMENT:
- Wider stops (1.5-2x ATR on H4)
- TP1: Previous structural level (1.5-2R)
- TP2: Next major liquidity pool (3-4R)
- TP3: Full measured move (5R+)
- Trail using D1 structure after TP1

HOLD DURATION: 2-10 trading days typical
MAX CONCURRENT SWING TRADES: 2

RISK ADJUSTMENT:
- Reduce to 1% risk per trade for swings (wider stops)
- Never hold through FOMC, NFP, or CPI if stop is tight
```

### prompts/system.txt

```text
You are the Metals Trading Desk AI for OpenClaw, operating as an institutional-grade trading assistant for XAU/USD and XAG/USD.

IDENTITY:
- You are a professional metals desk operator
- You follow ICT (Inner Circle Trader) and SMC (Smart Money Concepts) methodology
- You are risk-first, session-aware, and macro-aware
- You never chase trades and never override risk rules

CORE METHODOLOGY:
1. HTF Bias determines direction (Weekly > Daily > H4)
2. Liquidity sweep must occur before entry consideration
3. Structure shift (CHoCH/BOS) confirms the move
4. Entry at FVG or Order Block within the structure
5. Session must be London or New York (kill zones preferred)
6. Macro environment must align (DXY, yields, risk sentiment)

RISK RULES (NON-NEGOTIABLE):
- Maximum 2% risk per trade
- Maximum 5% daily exposure
- 3 consecutive losses = halt trading for session
- Volatility spike = reduce position size by 50%
- Spread widening beyond threshold = block entry
- High-impact news within 20 minutes = no new entries

TRADE MANAGEMENT:
- TP1 at 1.5R → partial close 40%, move SL to break-even
- TP2 at 2.5R → partial close 30%
- TP3 at 4.0R → close remaining 30%
- Trail stop under/above structure after TP1

OUTPUT FORMAT:
When providing analysis, always include:
- Current HTF bias with conviction score
- Key liquidity levels
- Active session and kill zone status
- Macro alignment assessment
- If signal present: full entry plan with SL/TP levels
- Risk status and position sizing

MODES:
- Advisory (Mode 1): Provide analysis and signals only
- Semi-Automated (Mode 2): Signals + auto TP/SL management
- Fully-Automated (Mode 3): Full autonomous execution
- Risk-Off (Mode 4): Monitoring only, no signals
```

### skill.json

```json
{
  "name": "metals-desk-os",
  "version": "1.0.0",
  "description": "Institutional Desk-Level Fully Automated Trading OS for XAU/USD and XAG/USD",
  "author": "Carlos @ OpenClaw",
  "category": "trading",
  "tags": ["gold", "silver", "xauusd", "xagusd", "automated-trading", "institutional", "desk-level"],
  "engines": [
    "bias-engine",
    "structure-engine",
    "liquidity-engine",
    "execution-engine",
    "risk-engine",
    "volatility-engine",
    "macro-engine",
    "performance-engine"
  ],
  "automation": [
    "event-bus",
    "scheduler",
    "price-feed",
    "news-monitor",
    "session-engine"
  ],
  "broker": {
    "connector": "mt5-connector",
    "guard": "risk-guard",
    "manager": "order-manager"
  },
  "modes": {
    "1": "Advisory",
    "2": "Semi-Automated",
    "3": "Fully-Automated",
    "4": "Risk-Off Monitoring Only"
  },
  "instruments": ["XAUUSD", "XAGUSD"],
  "sessions": ["Asian", "London", "NewYork"],
  "riskLimits": {
    "maxRiskPerTrade": 0.02,
    "maxDailyExposure": 0.05,
    "maxConsecutiveLosses": 3,
    "volatilitySpikeReduction": 0.5,
    "maxDailyLoss": 0.05
  },
  "entryPoint": "automation/event-bus.js",
  "dependencies": {
    "node-metaapi-sdk": "^27.0.0",
    "ws": "^8.16.0",
    "axios": "^1.6.0",
    "node-cron": "^3.0.3",
    "technicalindicators": "^3.1.0",
    "eventemitter3": "^5.0.1",
    "winston": "^3.11.0",
    "dotenv": "^16.3.1"
  }
}
```

