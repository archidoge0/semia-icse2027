---
name: jd-price-protect
description: Auto-apply JD.com (京东) price protection on all eligible orders. Connects to Chrome via OpenClaw Browser Relay CDP, navigates to JD price protection page, clicks all "申请价保" buttons, and reports refund results. Supports pagination and scheduled cron usage.
tags: [shopping, automation, browser, jd, price-protection, china, 京东, 价保]
author: Danielwangyy
version: 1.0.0
---

# JD Price Protection

Auto-apply price protection (价格保护) on all eligible JD.com orders via Chrome Browser Relay.

## Prerequisites

- Chrome with OpenClaw Browser Relay extension installed and connected (badge ON)
- User must be logged into JD.com in Chrome
- OpenClaw gateway running

## Usage

Run the script:

```bash
node <skill-dir>/scripts/price-protect.js
```

The script will:
1. Connect to Chrome via OpenClaw's CDP relay (auto-derives relay token from gateway config)
2. Navigate to `https://pcsitepp-fm.jd.com/` if needed
3. Click every "申请价保" button on the page
4. Reload and collect results (successes with refund amounts, failures with reasons)
5. Output JSON results

## Interpreting Results

```json
{
  "total": 11,
  "clicked": 11,
  "success": [{"name": "ANKER 140W充电线...", "amount": "6.00"}],
  "failed": [{"name": "KAMAN收纳盒...", "reason": "无差价"}]
}
```

- Only notify user if `success` array is non-empty (refunds obtained)
- If all items show "无差价", update state silently

## Scheduled Usage

Set up a cron job to run every ~8 hours. Example agent prompt:

> Run `node <skill-dir>/scripts/price-protect.js`. If Chrome relay is disconnected (error), skip silently. If refunds found, notify user. Otherwise update checkedAt silently.

## Troubleshooting

- **"No browser page available"**: Chrome relay disconnected. User must click Browser Relay toolbar icon.
- **"No gateway token found"**: Set `GATEWAY_TOKEN` env var or ensure `~/.openclaw/openclaw.json` has `gateway.auth.token`.
- **Timeout on clicks**: A popup may be blocking. Script presses Escape after each click to dismiss.

## How It Works

Derives the relay auth token via `HMAC-SHA256(gatewayToken, "openclaw-extension-relay-v1:<port>")`, connects Playwright to Chrome's CDP websocket, then uses `getByText('申请价保', {exact: true}).click()` to trigger each button.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "danielwangyy",
  "slug": "jd-price-protect",
  "displayName": "JD Price Protection 京东自动价保",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771945452670,
    "commit": "https://github.com/openclaw/skills/commit/7daeb53a387f999b42ef0f6fa2543b732c934bcd"
  },
  "history": []
}
```

### scripts/price-protect.js

```javascript
#!/usr/bin/env node
// JD Price Protection - Click all "申请价保" buttons via CDP
const { createHmac } = require('crypto');
const { readFileSync } = require('fs');
const { join } = require('path');

const RELAY_CONTEXT = 'openclaw-extension-relay-v1';
const HOME = process.env.HOME || process.env.USERPROFILE;

function getGatewayToken() {
  const cfg = JSON.parse(readFileSync(join(HOME, '.openclaw/openclaw.json'), 'utf8'));
  return cfg.gateway?.auth?.token;
}

function deriveRelayToken(gatewayToken, port) {
  return createHmac('sha256', gatewayToken).update(`${RELAY_CONTEXT}:${port}`).digest('hex');
}

function findPlaywright() {
  const paths = [
    'playwright-core',
    join(HOME, '.nvm/versions/node', process.version, 'lib/node_modules/openclaw/node_modules/playwright-core'),
  ];
  for (const p of paths) { try { return require(p); } catch {} }
  throw new Error('playwright-core not found');
}

async function run() {
  const port = parseInt(process.env.RELAY_PORT || '18792');
  const gwToken = process.env.GATEWAY_TOKEN || getGatewayToken();
  if (!gwToken) throw new Error('No gateway token found');

  const relayToken = deriveRelayToken(gwToken, port);
  const { chromium } = findPlaywright();

  const browser = await chromium.connectOverCDP(`ws://127.0.0.1:${port}/cdp`, {
    headers: { 'x-openclaw-relay-token': relayToken }, timeout: 5000
  });

  const page = browser.contexts().flatMap(c => c.pages())
    .find(p => p.url().includes('pcsitepp-fm.jd.com'));

  if (!page) {
    // Try navigating any available page
    const anyPage = browser.contexts().flatMap(c => c.pages())[0];
    if (anyPage) {
      await anyPage.goto('https://pcsitepp-fm.jd.com/', { waitUntil: 'networkidle', timeout: 15000 });
      return run_on_page(anyPage, browser);
    }
    throw new Error('No browser page available. Ensure Chrome relay is connected.');
  }

  return run_on_page(page, browser);
}

async function clickAllButtons(page) {
  const btns = page.getByText('申请价保', { exact: true });
  const count = await btns.count();
  let clicked = 0;
  for (let i = 0; i < count; i++) {
    try {
      await btns.nth(i).scrollIntoViewIfNeeded({ timeout: 2000 });
      await page.waitForTimeout(300);
      await btns.nth(i).click({ timeout: 3000, force: true });
      clicked++;
      await page.waitForTimeout(2500);
      await page.keyboard.press('Escape');
      await page.waitForTimeout(500);
    } catch { /* skip non-clickable */ }
  }
  return { count, clicked };
}

async function collectResults(page) {
  const items = [];
  const rows = await page.locator('#dataList tr').all();
  for (const row of rows) {
    const text = await row.innerText().catch(() => '');
    if (!text.includes('￥')) continue;
    const name = text.split('\n')[0].substring(0, 40);
    if (text.includes('价保成功')) {
      const m = text.match(/金额：([\d.]+)/);
      items.push({ name, type: 'success', amount: m ? m[1] : '?' });
    } else if (text.includes('价保失败') || text.includes('无差价')) {
      items.push({ name, type: 'failed', reason: text.includes('无差价') ? '无差价' : '失败' });
    }
  }
  return items;
}

async function hasNextPage(page) {
  const next = page.locator('.page-next:not(.disabled), a:has-text("下一页"):not(.disabled)');
  return (await next.count()) > 0 ? next.first() : null;
}

async function run_on_page(page, browser) {
  if (!page.url().includes('pcsitepp-fm.jd.com')) {
    await page.goto('https://pcsitepp-fm.jd.com/', { waitUntil: 'networkidle', timeout: 15000 });
  }
  await page.waitForTimeout(2000);

  const results = { total: 0, clicked: 0, pages: 0, success: [], failed: [] };
  const MAX_PAGES = 20; // safety limit

  for (let pg = 0; pg < MAX_PAGES; pg++) {
    results.pages++;
    const { count, clicked } = await clickAllButtons(page);
    results.total += count;
    results.clicked += clicked;

    // Check for next page before reload
    const nextBtn = await hasNextPage(page);
    
    // Reload current page to get results
    await page.reload({ waitUntil: 'networkidle', timeout: 15000 }).catch(() => {});
    await page.waitForTimeout(2000);

    const items = await collectResults(page);
    for (const item of items) {
      if (item.type === 'success') results.success.push({ name: item.name, amount: item.amount });
      else results.failed.push({ name: item.name, reason: item.reason });
    }

    // Navigate to next page
    if (!nextBtn) break;
    const nextAfterReload = await hasNextPage(page);
    if (!nextAfterReload) break;
    try {
      await nextAfterReload.click({ timeout: 3000 });
      await page.waitForLoadState('networkidle', { timeout: 10000 }).catch(() => {});
      await page.waitForTimeout(2000);
    } catch { break; }
  }

  await browser.close();
  return results;
}

run().then(r => {
  console.log(JSON.stringify(r, null, 2));
}).catch(e => {
  console.error('ERROR:', e.message);
  process.exit(1);
});
```

