---
name: Dashboard
slug: dashboard
version: 1.0.1
description: Build custom dashboards from any data source with local hosting and visual QA loops.
changelog: User-driven data source model, explicit credential handling
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Data Storage

```
~/dashboard/
├── registry.json           # Dashboard index
├── {name}/
│   ├── config.json         # Layout, widgets
│   ├── data.json           # Current data
│   └── index.html          # Dashboard page
```

Create on first use: `mkdir -p ~/dashboard`

## Scope

This skill:
- ✅ Generates static HTML dashboards
- ✅ Creates fetch scripts user can run
- ✅ Stores dashboards in ~/dashboard/

**User-driven model:**
- User specifies data sources
- User provides API credentials via environment
- User runs fetch scripts (cron or manual)
- Skill generates HTML and fetch scripts

This skill does NOT:
- ❌ Access credentials without user providing them
- ❌ Run automated fetches (user's cron runs scripts)
- ❌ Scrape services without user consent

## Quick Reference

| Topic | File |
|-------|------|
| Data source patterns | `sources.md` |
| Visual design rules | `design.md` |
| Widget templates | `widgets.md` |

## Core Rules

### 1. User Provides Data
When creating a dashboard:
```
User: "Dashboard for my Stripe revenue"
Agent: "I'll create a fetch script. Set STRIPE_API_KEY 
        in your environment, then run the script."
→ Generates: ~/dashboard/stripe/fetch.sh
→ User adds to cron: */15 * * * * ~/dashboard/stripe/fetch.sh
```

### 2. Architecture
```
[User's Cron] → [fetch.sh] → [data.json] → [index.html]
                    ↓
              Uses $API_KEY from env
```

Agent generates scripts. User runs them.

### 3. Fetch Script Template
```bash
#!/bin/bash
# Requires: STRIPE_API_KEY in environment
curl -s -u "$STRIPE_API_KEY:" \
  https://api.stripe.com/v1/balance \
  | jq '.' > ~/dashboard/stripe/data.json
```

### 4. Visual QA (Before Delivery)
- Open in browser, take screenshot
- Check: no overlap, readable fonts (≥14px), good contrast
- If issues → fix → repeat
- Only deliver after visual validation

### 5. Design Defaults
| Element | Value |
|---------|-------|
| Background | `#0f172a` (dark) / `#f8fafc` (light) |
| Text | `#e2e8f0` (dark) / `#1e293b` (light) |
| Spacing | 16px, 24px, 32px |
| Corners | 8px |
| KPI | 48-72px number, 14px label |

### 6. Security
- Credentials via env vars, never in files
- Dashboards on `127.0.0.1` by default
- No PII in displayed data
- User adds auth if exposing to network

## [Additional Markdown]

### design.md

# Dashboard Design Rules

## Color Palette

### Dark Mode (Default)
| Element | Color |
|---------|-------|
| Background | `#0f172a` |
| Card | `#1e293b` |
| Text | `#e2e8f0` |
| Accent | `#3b82f6` |

### Light Mode
| Element | Color |
|---------|-------|
| Background | `#f8fafc` |
| Card | `#ffffff` |
| Text | `#1e293b` |
| Accent | `#2563eb` |

## Typography

| Element | Size | Weight |
|---------|------|--------|
| KPI value | 48-72px | Bold |
| KPI label | 14px | Normal |
| Section header | 20px | Semibold |
| Body text | 14px | Normal |

## Spacing

Use multiples of 4px:
- Card padding: 16px
- Section gap: 24px
- Dashboard margin: 32px

## Cards

```css
.card {
  border-radius: 8px;
  padding: 16px;
  background: var(--card-bg);
}
```

## Charts

- Use ECharts or Chart.js consistently
- Always include axis labels
- Use color palette accent for primary data
- Gray for secondary/comparison data

### sources.md

# Data Sources by Use Case

## Business / SaaS Metrics
- **Stripe/Paddle:** MRR, churn, LTV, subscriptions via API
- **Analytics:** Mixpanel, Amplitude, PostHog, Google Analytics
- **CRM:** HubSpot, Pipedrive for sales pipeline
- **Custom DB:** Direct PostgreSQL/MySQL queries for user data

## Infrastructure / DevOps
- **Containers:** Docker stats, compose status, restart counts
- **Servers:** CPU, RAM, disk via SSH or agent
- **CI/CD:** GitLab/GitHub Actions API for pipeline status
- **Logs:** Container stdout/stderr, application logs
- **Monitoring:** Prometheus metrics if available (not required)
- **SSL:** Certificate expiration tracking

## IoT / Home Automation
- **Home Assistant:** REST API or WebSocket with Long-Lived Token
- **Sensors:** Temperature, humidity, motion, door/window status
- **Energy:** Smart meter readings, consumption tracking
- **Cameras:** Snapshot URLs, RTSP streams

## Financial / Trading
- **Crypto exchanges:** Binance, Coinbase, Kraken APIs
- **Brokers:** Interactive Brokers, Degiro (where API available)
- **On-chain:** Wallet addresses for ETH/BTC holdings
- **Price feeds:** CoinGecko, Yahoo Finance
- **Manual entry:** For assets without APIs (real estate, art)

## Content Creator
- **YouTube:** Studio API for views, subscribers, revenue
- **TikTok:** Analytics export or API
- **Social:** Twitter, Instagram insights
- **Monetization:** AdSense, sponsorship tracking (often manual)

## Universal
- **CSV upload:** For any data not API-accessible
- **Google Sheets:** Live connection to collaborative spreadsheets
- **REST endpoints:** Generic JSON API consumption
- **Webhooks:** Receive push updates from external services

### widgets.md

# Dashboard Widgets

## KPI Card

```html
<div class="kpi-card">
  <span class="value">$12,450</span>
  <span class="label">Monthly Revenue</span>
  <span class="delta positive">+12%</span>
</div>
```

## Line Chart

Best for: Trends over time
```json
{
  "type": "line",
  "data": "data.json#revenue",
  "xAxis": "date",
  "yAxis": "amount"
}
```

## Bar Chart

Best for: Comparisons
```json
{
  "type": "bar",
  "data": "data.json#categories",
  "xAxis": "name",
  "yAxis": "value"
}
```

## Status Indicator

```html
<div class="status">
  <span class="dot green"></span>
  <span class="label">API Healthy</span>
  <span class="time">Updated 2m ago</span>
</div>
```

## Table

Best for: Detailed data
```json
{
  "type": "table",
  "data": "data.json#transactions",
  "columns": ["date", "description", "amount"]
}
```

## Widget Sizing

| Size | Width | Use for |
|------|-------|---------|
| Small | 1/4 | KPIs |
| Medium | 1/2 | Charts |
| Large | Full | Tables, maps |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "dashboard",
  "displayName": "Dashboard",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771263565042,
    "commit": "https://github.com/openclaw/skills/commit/f418e981dfac12211e7b895b3905422be6595748"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770977800856,
      "commit": "https://github.com/openclaw/skills/commit/55528bbd8d3d0e68f8aba6be90c6f886d59fddd6"
    }
  ]
}
```

