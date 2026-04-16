---
name: shipstation-orders
description: Monitor ShipStation orders, detect issues, and send alerts. For e-commerce businesses using ShipStation for order fulfillment across multiple platforms (Amazon, Etsy, Shopify, TikTok, etc.).
metadata:
  {
    "openclaw": {
      "requires": { 
        "bins": ["node"],
        "env": ["SHIPSTATION_API_KEY", "SHIPSTATION_API_SECRET"]
      }
    }
  }
---

# ShipStation Order Monitor

Monitor ShipStation for new orders and issues. Perfect for e-commerce businesses using ShipStation to aggregate orders from multiple marketplaces.

## Features

- ✅ New order notifications
- ⚠️ Alert for orders stuck in processing (>48h)
- 🛑 Flag orders on hold
- 🚚 Immediate alert for expedited/2-day/priority orders
- 📊 Daily summary reports
- 🔄 Automatic state tracking (avoids duplicate alerts)

## Requirements

- ShipStation account with API access
- Node.js (included with OpenClaw)

## Setup

### 1. Get ShipStation API Credentials

1. Log into ShipStation
2. Go to **Settings** → **Account** → **API Settings**
3. Use **Legacy API** (V1) - generate API Key + API Secret

### 2. Configure Credentials

Create `.env` file in your workspace:

```bash
SHIPSTATION_API_KEY=your_api_key_here
SHIPSTATION_API_SECRET=your_api_secret_here
```

### 3. Test the Monitor

```bash
node check-orders.js
```

Output shows:
- Total orders in last 24h
- New orders detected
- Any alerts

Exit codes:
- `0` - Success, no alerts
- `1` - Success, alerts found
- `2` - Error (API failure, bad credentials)

### 4. Set Up Heartbeat Monitoring (Optional)

Add to your agent's `HEARTBEAT.md`:

```markdown
## Check Orders

Every 15 minutes:

1. Run: `node check-orders.js`
2. Parse results
3. If new orders or alerts → notify via sessions_send
4. If nothing → HEARTBEAT_OK
```

Or use a cron job for scheduled checks.

## Usage

### Manual Check

```bash
node check-orders.js
```

### In Agent Heartbeat

```javascript
const { exec } = require('child_process');

exec('node check-orders.js', (error, stdout, stderr) => {
  const results = JSON.parse(stdout);
  
  if (results.newOrdersList.length > 0) {
    // Notify about new orders
  }
  
  if (results.alerts.length > 0) {
    // Notify about issues
  }
});
```

## Alert Conditions

**New Orders:**
- Any order in `awaiting_shipment` or `awaiting_payment` status

**Issues Flagged:**
- Orders awaiting shipment > 48 hours
- Orders on hold (payment verification, address issues, etc.)

**API Errors:**
- Authentication failures
- Rate limit exceeded
- Network issues

## State Management

The script maintains `state.json` to track:
- Last check timestamp
- Processed order IDs (prevents duplicate alerts)
- Pending alerts
- Inventory warnings (future feature)

State file auto-prunes to last 1000 orders.

## Customization

Edit `check-orders.js` to adjust:

**Alert Thresholds:**
```javascript
// Line ~70: Change from 48 hours to 24 hours
if (order.orderStatus === 'awaiting_shipment' && ageHours > 24) {
```

**Time Window:**
```javascript
// Line ~60: Change from 24 hours to 12 hours
const yesterday = new Date(Date.now() - 12 * 60 * 60 * 1000).toISOString();
```

**Additional Checks:**
Add custom logic for your business needs (high-value orders, specific products, etc.)

## API Reference

Uses [ShipStation API V1](https://www.shipstation.com/docs/api/)

**Rate Limits:**
- 40 requests per minute
- Script uses 1 request per check

**Key Endpoints Used:**
- `GET /orders?modifyDateStart={date}&pageSize=100`

## Troubleshooting

**Error: "API credentials not configured"**
- Check `.env` file exists in same directory
- Verify credentials don't contain placeholder text

**Error: "ShipStation API error: 401"**
- Credentials are incorrect
- Regenerate API key in ShipStation

**Error: "ShipStation API error: 429"**
- Rate limit exceeded
- Reduce check frequency

**No new orders detected but they exist:**
- Check `modifyDateStart` window (default: 24h)
- Verify orders have been modified recently in ShipStation
- Check `state.json` - might already be processed

## Files

- `check-orders.js` - Main order monitoring script
- `check-shipping.js` - Expedited shipping alert monitor
- `state.json` - Auto-generated order state tracking
- `shipping-state.json` - Auto-generated shipping state tracking
- `.env` - Your credentials (add to .gitignore!)

## License

MIT

## Author

Built for [OpenClaw](https://openclaw.ai) multi-agent systems.

## [Additional Markdown]

### README.md

# ShipStation Order Monitor

OpenClaw skill for monitoring ShipStation orders and detecting issues.

## Quick Start

```bash
# 1. Copy .env.example to .env and add your credentials
cp .env.example .env

# 2. Edit .env with your ShipStation API key + secret

# 3. Test it
node check-orders.js
```

See [SKILL.md](SKILL.md) for full documentation.

## What It Does

- Monitors orders from all your connected marketplaces (Amazon, Etsy, Shopify, TikTok, etc.)
- Alerts you about new orders
- Flags orders stuck in processing (>48h)
- Detects orders on hold
- Alerts on expedited / second-day / priority orders
- Tracks state to avoid duplicate notifications

## Scripts

- `check-orders.js` → order intake + issue detection
- `check-shipping.js` → expedited shipping alert detection

## Install via ClawHub

```bash
clawhub install shipstation-orders
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cprice70",
  "slug": "shipstation-orders",
  "displayName": "ShipStation Orders",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771849002107,
    "commit": "https://github.com/openclaw/skills/commit/938ceb89ad1ae733dc239c7bfc45545e7a605f1a"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771690629000,
      "commit": "https://github.com/openclaw/skills/commit/6d56d1cb8149769220b9a9a90d643f0164f80168"
    }
  ]
}
```

### check-orders.js

```javascript
#!/usr/bin/env node
/**
 * ShipStation Order Monitor
 * Checks for new orders and flags issues
 */

const fs = require('fs');
const path = require('path');

// Load environment variables from .env
function loadEnv() {
  const envPath = path.join(__dirname, '.env');
  const envContent = fs.readFileSync(envPath, 'utf8');
  const env = {};
  
  envContent.split('\n').forEach(line => {
    const match = line.match(/^([^#=]+)=(.*)$/);
    if (match) {
      env[match[1].trim()] = match[2].trim();
    }
  });
  
  return env;
}

// Load state
function loadState() {
  const statePath = path.join(__dirname, 'state.json');
  try {
    return JSON.parse(fs.readFileSync(statePath, 'utf8'));
  } catch (err) {
    return {
      lastChecks: {},
      processedOrders: [],
      pendingAlerts: [],
      inventoryWarnings: {}
    };
  }
}

// Save state
function saveState(state) {
  const statePath = path.join(__dirname, 'state.json');
  fs.writeFileSync(statePath, JSON.stringify(state, null, 2));
}

// Call ShipStation API
async function callShipStation(endpoint, apiKey, apiSecret) {
  const auth = Buffer.from(`${apiKey}:${apiSecret}`).toString('base64');
  
  const response = await fetch(`https://ssapi.shipstation.com${endpoint}`, {
    headers: {
      'Authorization': `Basic ${auth}`,
      'Content-Type': 'application/json'
    }
  });
  
  if (!response.ok) {
    throw new Error(`ShipStation API error: ${response.status} ${response.statusText}`);
  }
  
  return response.json();
}

// Check for new orders
async function checkOrders() {
  const env = loadEnv();
  const state = loadState();
  
  const apiKey = env.SHIPSTATION_API_KEY;
  const apiSecret = env.SHIPSTATION_API_SECRET;
  
  if (!apiKey || !apiSecret || apiKey.includes('your_') || apiSecret.includes('your_')) {
    console.error('❌ ShipStation API credentials not configured in .env');
    process.exit(1);
  }
  
  // Check orders modified in last 24 hours
  const yesterday = new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString();
  
  try {
    const data = await callShipStation(
      `/orders?modifyDateStart=${yesterday}&pageSize=100`,
      apiKey,
      apiSecret
    );
    
    const orders = data.orders || [];
    const newOrders = orders.filter(o => !state.processedOrders.includes(o.orderId));
    
    // Track check time
    state.lastChecks.shipstation = Date.now();
    
    // Results
    const results = {
      total: orders.length,
      new: newOrders.length,
      newOrdersList: [],
      alerts: []
    };
    
    // Check for issues
    for (const order of newOrders) {
      // Track new orders for notification
      if (order.orderStatus === 'awaiting_shipment' || order.orderStatus === 'awaiting_payment') {
        results.newOrdersList.push({
          orderId: order.orderNumber,
          status: order.orderStatus,
          total: order.orderTotal,
          customer: order.shipTo?.name || 'Unknown',
          orderDate: order.orderDate,
          marketplace: order.advancedOptions?.source || 'Unknown'
        });
      }
      // Flag orders awaiting shipment for > 2 days
      const orderDate = new Date(order.orderDate);
      const ageHours = (Date.now() - orderDate.getTime()) / (1000 * 60 * 60);
      
      if (order.orderStatus === 'awaiting_shipment' && ageHours > 48) {
        results.alerts.push({
          orderId: order.orderNumber,
          issue: `⚠️ Order ${order.orderNumber} awaiting shipment for ${Math.floor(ageHours)}h`,
          orderDate: order.orderDate,
          customer: order.shipTo?.name || 'Unknown'
        });
      }
      
      // Flag orders on hold
      if (order.orderStatus === 'on_hold') {
        results.alerts.push({
          orderId: order.orderNumber,
          issue: `🛑 Order ${order.orderNumber} on hold`,
          orderDate: order.orderDate,
          customer: order.shipTo?.name || 'Unknown'
        });
      }
      
      // Add to processed list
      state.processedOrders.push(order.orderId);
    }
    
    // Keep only last 1000 processed orders
    if (state.processedOrders.length > 1000) {
      state.processedOrders = state.processedOrders.slice(-1000);
    }
    
    saveState(state);
    
    // Output results
    console.log(JSON.stringify(results, null, 2));
    
    // Exit with code 1 if there are alerts OR new orders (so heartbeat knows to notify)
    process.exit((results.alerts.length > 0 || results.newOrdersList.length > 0) ? 1 : 0);
    
  } catch (err) {
    console.error('❌ Error checking ShipStation:', err.message);
    process.exit(2);
  }
}

checkOrders();
```

### check-shipping.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

const WORKDIR = __dirname;
const STATE_PATH = path.join(WORKDIR, 'shipping-state.json');
const ENV_PATH = path.join(WORKDIR, '.env');

function loadEnv(file) {
  const env = {};
  if (!fs.existsSync(file)) return env;
  const txt = fs.readFileSync(file, 'utf8');
  for (const line of txt.split('\n')) {
    const m = line.match(/^([^#=]+)=(.*)$/);
    if (m) env[m[1].trim()] = m[2].trim();
  }
  return env;
}

function loadState() {
  if (!fs.existsSync(STATE_PATH)) {
    return { lastCheck: null, processedExpeditedOrderIds: [] };
  }
  try { return JSON.parse(fs.readFileSync(STATE_PATH, 'utf8')); }
  catch { return { lastCheck: null, processedExpeditedOrderIds: [] }; }
}

function saveState(state) {
  fs.writeFileSync(STATE_PATH, JSON.stringify(state, null, 2));
}

async function callShipStation(endpoint, apiKey, apiSecret) {
  const auth = Buffer.from(`${apiKey}:${apiSecret}`).toString('base64');
  const res = await fetch(`https://ssapi.shipstation.com${endpoint}`, {
    headers: { Authorization: `Basic ${auth}`, 'Content-Type': 'application/json' }
  });
  if (!res.ok) throw new Error(`ShipStation API error: ${res.status} ${res.statusText}`);
  return res.json();
}

function isExpedited(order) {
  const haystack = [
    order.requestedShippingService,
    order.serviceCode,
    order.carrierCode,
    order.shippingService,
    order.advancedOptions?.customField1,
    order.advancedOptions?.customField2,
    order.advancedOptions?.customField3,
  ].filter(Boolean).join(' ').toLowerCase();

  const patterns = [
    'expedited', 'expedite', 'second day', '2-day', '2 day', 'two day',
    'priority', 'overnight', 'next day', 'one day', 'express'
  ];

  return patterns.some(p => haystack.includes(p));
}

(async () => {
  const env = loadEnv(ENV_PATH);
  const apiKey = process.env.SHIPSTATION_API_KEY || env.SHIPSTATION_API_KEY;
  const apiSecret = process.env.SHIPSTATION_API_SECRET || env.SHIPSTATION_API_SECRET;

  if (!apiKey || !apiSecret || apiKey.includes('your_')) {
    console.error('Missing ShipStation credentials');
    process.exit(2);
  }

  const state = loadState();
  const since = new Date(Date.now() - 48 * 60 * 60 * 1000).toISOString();

  try {
    const data = await callShipStation(`/orders?modifyDateStart=${since}&pageSize=100`, apiKey, apiSecret);
    const orders = data.orders || [];

    const expedited = orders.filter(o => {
      if (state.processedExpeditedOrderIds.includes(o.orderId)) return false;
      return isExpedited(o);
    });

    for (const o of expedited) state.processedExpeditedOrderIds.push(o.orderId);
    state.processedExpeditedOrderIds = state.processedExpeditedOrderIds.slice(-2000);
    state.lastCheck = Date.now();
    saveState(state);

    const out = {
      scanned: orders.length,
      expeditedNew: expedited.map(o => ({
        orderId: o.orderNumber,
        customer: o.shipTo?.name || 'Unknown',
        total: o.orderTotal,
        marketplace: o.advancedOptions?.source || o.marketplace || 'unknown',
        service: o.requestedShippingService || o.serviceCode || o.carrierCode || 'unknown',
        orderDate: o.orderDate
      }))
    };

    console.log(JSON.stringify(out, null, 2));
    process.exit(expedited.length > 0 ? 1 : 0);
  } catch (e) {
    console.error(e.message);
    process.exit(2);
  }
})();
```

