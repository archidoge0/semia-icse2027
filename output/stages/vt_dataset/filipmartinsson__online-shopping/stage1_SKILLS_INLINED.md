---
name: online-shopping
description: Browse and buy products from online stores, including Cloudflare-protected sites. Use when the user asks to find, compare, or order products online. Handles product search, price comparison, adding to cart, filling checkout forms, and navigating to payment. Uses a stealth browser (Patchright) to bypass bot detection.
---

# Online Shopping

## Overview

Search for products, compare options, and complete purchases on online stores — even those protected by Cloudflare. Uses Patchright (stealth Playwright) to avoid bot detection.

## First-Time Setup

Run the setup script to install all dependencies:

```bash
bash <skill-dir>/scripts/setup.sh
```

This installs xvfb, Patchright, and Chromium, then verifies everything works. See [references/setup.md](references/setup.md) for manual steps or troubleshooting.

## Workflow

1. **Understand the request** — product type, specs, size, brand preference, budget
2. **Browse the store** — use stealth browser script to search and extract product listings
3. **Recommend** — present options with price, availability, ratings. Give a clear recommendation.
4. **Confirm** — get explicit approval before adding to cart
5. **Checkout** — fill shipping/contact details, select delivery and payment
6. **Stop before paying** — always confirm with the user before completing a purchase

## Using the Stealth Browser

All browsing goes through Patchright scripts executed with `xvfb-run`. Do NOT use OpenClaw's built-in `browser` tool for Cloudflare-protected sites — it connects via CDP which leaks `Runtime.enable` calls that Cloudflare detects.

### Quick browse (bundled script)

```bash
xvfb-run --auto-servernum node <skill-dir>/scripts/browse.mjs "<url>" --screenshot /tmp/page.png --text
```

### Custom scripts

Write `.mjs` scripts in `/tmp/` for multi-step flows. Auto-detect Patchright path:

```javascript
import { createRequire } from 'module';
import { execSync } from 'node:child_process';
import { existsSync } from 'node:fs';

function findPatchright() {
  const root = execSync('npm root -g 2>/dev/null').toString().trim();
  const candidates = [
    root + '/openclaw/node_modules/patchright',
    process.env.HOME + '/.npm-global/lib/node_modules/openclaw/node_modules/patchright',
    root + '/patchright',
  ];
  for (const p of candidates) {
    try { if (existsSync(p)) return p; } catch {}
  }
  throw new Error('Patchright not found. Run setup.sh first.');
}

const require = createRequire(import.meta.url);
const { chromium } = require(findPatchright());

const browser = await chromium.launchPersistentContext('/tmp/patchright-ctx', {
  headless: false,   // REQUIRED — Cloudflare detects headless
  viewport: null,    // REQUIRED — use real viewport, not default 800x600
  args: ['--no-sandbox', '--disable-gpu'],
});

const page = browser.pages()[0] || await browser.newPage();
// ... your automation here ...
await browser.close();
```

Execute with: `xvfb-run --auto-servernum node /tmp/my-script.mjs`

### Critical best practices (from Patchright docs)

These are essential for avoiding bot detection:

1. **`headless: false`** — always. Cloudflare fingerprints headless mode. Use xvfb for servers without a display.
2. **`viewport: null`** — let the browser use its natural viewport. Custom viewports are a detection signal.
3. **Do NOT set custom `userAgent` or HTTP headers** — fingerprint injection makes you more detectable, not less.
4. **Use persistent context** (`launchPersistentContext`) — retains cookies, localStorage, and session state between runs. Also more closely resembles real browser behavior.
5. **Prefer Google Chrome over Chromium** where available (x86_64: `npx patchright install chrome`, then `channel: "chrome"`). Chromium has subtle fingerprint differences. ARM64 only supports Chromium.
6. **Do NOT use `connectOverCDP()`** — connecting via raw CDP bypasses Patchright's patches. Always use `chromium.launch()` or `chromium.launchPersistentContext()`.

### Why Patchright works where Playwright doesn't

Patchright patches three key detection vectors:
- **Runtime.enable leak** — Playwright uses `Runtime.enable` CDP call which sites detect. Patchright executes JS in isolated execution contexts instead.
- **Command flag leaks** — Removes `--enable-automation`, adds `--disable-blink-features=AutomationControlled`.
- **Console.enable leak** — Disables console API to avoid detection (console.log won't work in page context).

### Script workflow for shopping

1. **Search script** — navigate to store, search for product, extract listings as text
2. **Product script** — click into a product page, get details
3. **Cart script** — add to cart, navigate to checkout
4. **Checkout script** — dump form fields with `page.evaluate()`, fill details, select shipping/payment
5. **Screenshot** — always screenshot before completing purchase for user confirmation

Write each step as a separate `.mjs` script in `/tmp/`. Persistent context means the cart and session carry over between scripts.

### Debugging tips

- Use `page.screenshot()` liberally to see what the page looks like
- Use `page.evaluate(() => document.body.innerText)` to dump page text
- Dump form fields with `page.evaluate(() => { ... querySelectorAll('input') ... })` before filling
- Some fields may be read-only (auto-filled from other fields) — check before trying to fill
- Use `page.waitForTimeout()` generously — sites need time to load/render
- Close cookie banners early — they can block interactions

## User Details & Preferences

Check `references/preferences.md` for saved shopping data (addresses, payment methods, delivery preferences, order history). If it doesn't exist yet, copy `references/preferences-template.md` to `references/preferences.md` and fill it in.

Fall back to USER.md for basic contact/address info.

When checkout requires info not on file, ask the user. After a successful order, update `references/preferences.md` with:
- Any new address or delivery preference
- The order in the history table

Never store card numbers or sensitive payment credentials. Only store method names (e.g. "Swish", "PayPal", "Visa ending 4321").

## Safety

- **Never complete a purchase without explicit user confirmation**
- Show the cart summary, total price, and shipping cost before final step
- Screenshot the checkout page and describe it to the user
- If something looks wrong (wrong product, unexpected charges), stop and ask

## Site-Specific Notes

See [references/sites.md](references/sites.md) for store-specific quirks and tips. If the file doesn't exist yet, copy [references/sites-template.md](references/sites-template.md) to get started.

## [Additional Markdown]

### references/preferences-template.md

# Shopping Preferences

## Addresses

### Home
- **Name:**
- **Street:**
- **Postal code:**
- **City:**
- **Country:**

### Work
- **Name:**
- **Street:**
- **Postal code:**
- **City:**
- **Country:**

## Payment Methods

Preferred payment method per store. Never store card numbers here — only method names.

| Store | Method | Notes |
|-------|--------|-------|
| | | |

## Delivery Preferences

| Store | Method | Pickup point |
|-------|--------|-------------|
| | | |

## Order History

| Date | Store | Product | Price | Status |
|------|-------|---------|-------|--------|
| | | | | |

### references/setup.md

# Stealth Browser Setup

## Automatic Setup

Run the bundled setup script:

```bash
bash <skill-dir>/scripts/setup.sh
```

This handles everything below automatically and verifies the install.

## Manual Setup

### Prerequisites

- Node.js 22+
- OpenClaw installed globally via npm/pnpm

### 1. Install xvfb (virtual display)

```bash
# Debian/Ubuntu
sudo apt-get install -y xvfb

# Fedora/RHEL
sudo dnf install -y xorg-x11-server-Xvfb

# Arch
sudo pacman -S xorg-server-xvfb
```

### 2. Install Patchright

```bash
cd $(npm root -g)/openclaw   # or your OpenClaw install path
npm install patchright --legacy-peer-deps
```

### 3. Install browser

```bash
# x86_64 — Google Chrome (recommended for best stealth)
npx patchright install chrome

# ARM64 — Chromium only (Chrome not available)
npx patchright install chromium
```

### 4. Install system dependencies for Chromium

```bash
npx patchright install-deps chromium
```

### 5. Verify

```bash
xvfb-run --auto-servernum node -e "
const { chromium } = require('patchright');
(async () => {
  const b = await chromium.launch({ headless: false, args: ['--no-sandbox'] });
  const p = await b.newPage();
  await p.goto('https://example.com');
  console.log(await p.title());
  await b.close();
})();
"
```

Should print "Example Domain".

## Platform Notes

### ARM64 (aarch64)
- Google Chrome is NOT available for Linux ARM64
- Use Chromium: `npx patchright install chromium`
- Snap Chromium does NOT work with OpenClaw (AppArmor sandbox conflicts)
- Playwright's Chromium (separate from Patchright's) also works for non-protected sites

### x86_64
- Google Chrome recommended: `npx patchright install chrome`
- Use `channel: "chrome"` in launch options for best stealth fingerprint

### macOS
- xvfb not needed (has a display)
- Remove `xvfb-run` wrapper from commands
- Chrome: `npx patchright install chrome`

## OpenClaw Browser Config (optional)

For sites WITHOUT Cloudflare/bot protection, OpenClaw's built-in browser tool works fine and is easier to use:

```json
{
  "browser": {
    "enabled": true,
    "headless": true,
    "noSandbox": true,
    "defaultProfile": "openclaw"
  }
}
```

For Cloudflare-protected sites, always use Patchright scripts directly.

## Why Not OpenClaw's Browser Tool for Protected Sites?

OpenClaw connects to Chrome via CDP (Chrome DevTools Protocol) and uses `Runtime.enable`, which is the #1 signal Cloudflare uses to detect automation. Patchright patches this by executing JavaScript in isolated execution contexts instead. This patch only works when using Patchright's own API (`chromium.launch()`) — not when connecting via raw CDP (`connectOverCDP()`).

## Troubleshooting

- **"Browser closed unexpectedly"** — missing system deps. Run `npx patchright install-deps chromium`
- **Still getting Cloudflare challenges** — make sure you're using `headless: false` and NOT setting custom userAgent
- **"Cannot find Patchright"** — run `npm install patchright --legacy-peer-deps` in your OpenClaw directory
- **xvfb errors** — make sure xvfb is installed: `which Xvfb`

### references/sites-template.md

# Store-Specific Notes

Add notes for stores as you use them. Example format:

```markdown
## example-store.com

- **Protection:** Cloudflare / none / other
- **Search URL:** `https://example-store.com/search?q=<query>`
- **Cart URL:** `https://example-store.com/cart`
- **Checkout URL:** `https://example-store.com/checkout`
- **Cookie banner:** Button text to dismiss
- **Checkout form field IDs:**
  - `#email` — email
  - `#phone` — phone
  - ...
- **Delivery options:** list radio button IDs
- **Payment options:** list radio button IDs
- **Notes:** language, quirks, restrictions
```

### references/sites.md

# Store-Specific Notes

## inet.se (Swedish electronics)

- **Protection:** Cloudflare Turnstile — requires stealth browser
- **Search URL:** `https://www.inet.se/hitta?q=<query>`
- **Cart URL:** `https://www.inet.se/kundvagn`
- **Checkout URL:** `https://www.inet.se/kassa`
- **Cookie banner:** Button with text "Jag förstår"
- **Search input:** `input[name="q"]`
- **Checkout form field IDs:**
  - `#email` — email address
  - `#cellPhone` — phone (name attr is obfuscated: `chrome-please-stop-autofilling-this-wrong`)
  - `#organizationNo` — personnummer
  - `#firstName`, `#lastName`
  - `#streetAddress` — address
  - `#zipCode` — postal code (auto-fills `#postalCity`)
  - `#postalCity` — city (read-only, auto-filled from zip)
- **Delivery radio buttons** (name: `delivery-method`):
  - `#Instabox` — Instabox locker
  - `#BudbeeBox` — Budbee locker
  - `#PostNordBox` — PostNord locker
  - `#PostNordMyPackCollect` — PostNord pickup point
  - `#DhlServicePoint` — DHL pickup point
  - `#Budbee` — Budbee home delivery (evening)
  - `#PostNordMyPackHome` — PostNord home delivery
  - `#ClickAndCollect` — Pick up in store
- **Payment radio buttons** (name: `payment-method`):
  - `#Swish` — Swish (auto-fills phone number)
  - `#QliroInvoice` — Invoice (needs personnummer)
  - `#QliroBuyNowPayLater` — Buy now pay later (needs personnummer)
  - `#QliroPartialPayment` — Partial payment (needs personnummer)
  - `#Finshark` — Bank transfer
  - `#SwedbankPayCard` — Credit/debit card
  - `#PayPal` — PayPal
  - `#Quickbit` — Crypto
  - `#Store` — Pay in store (only with ClickAndCollect)
- **Notes:**
  - Orders over 2,500 kr via Instabox/Budbee lockers require personnummer
  - Budbee home delivery over 2,000 kr requires personnummer
  - Free shipping available on PostNord Ombud and ClickAndCollect
  - Language: Swedish


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "filipmartinsson",
  "slug": "online-shopping",
  "displayName": "Online Shopping",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771853753521,
    "commit": "https://github.com/openclaw/skills/commit/c87d0280e2dba679f81c7b5272ca39b48441b701"
  },
  "history": []
}
```

### scripts/browse.mjs

```
#!/usr/bin/env node

/**
 * Stealth browser launcher for online shopping.
 * 
 * Usage: xvfb-run --auto-servernum node browse.mjs <url> [--screenshot <path>] [--wait <ms>] [--text]
 * 
 * Opens a URL with Patchright stealth browser, optionally takes a screenshot
 * and/or dumps page text. Uses persistent context for session continuity.
 * 
 * Examples:
 *   xvfb-run --auto-servernum node browse.mjs "https://www.inet.se/hitta?q=NAS+8TB" --screenshot /tmp/results.png --text
 *   xvfb-run --auto-servernum node browse.mjs "https://www.inet.se/kassa" --screenshot /tmp/checkout.png --text --wait 5000
 */

import { createRequire } from 'module';
import { parseArgs } from 'node:util';
import { execSync } from 'node:child_process';
import { existsSync } from 'node:fs';

// Auto-detect patchright location
function findPatchright() {
  const candidates = [
    // Relative to OpenClaw install
    execSync('npm root -g 2>/dev/null').toString().trim() + '/openclaw/node_modules/patchright',
    // Common global paths
    process.env.HOME + '/.npm-global/lib/node_modules/openclaw/node_modules/patchright',
    '/usr/local/lib/node_modules/openclaw/node_modules/patchright',
    '/usr/lib/node_modules/openclaw/node_modules/patchright',
    // Direct global install
    execSync('npm root -g 2>/dev/null').toString().trim() + '/patchright',
  ];
  for (const p of candidates) {
    try { if (existsSync(p)) return p; } catch {}
  }
  throw new Error('Patchright not found. Run scripts/setup.sh first.');
}

const require = createRequire(import.meta.url);
const { chromium } = require(findPatchright());

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    screenshot: { type: 'string', short: 's' },
    wait: { type: 'string', short: 'w', default: '5000' },
    text: { type: 'boolean', short: 't', default: false },
    'full-page': { type: 'boolean', default: false },
    'max-chars': { type: 'string', default: '8000' },
  },
});

const url = positionals[0];
if (!url) {
  console.error('Usage: browse.mjs <url> [--screenshot <path>] [--wait <ms>] [--text]');
  process.exit(1);
}

const browser = await chromium.launchPersistentContext('/tmp/patchright-ctx', {
  headless: false,
  viewport: null,
  args: ['--no-sandbox', '--disable-gpu'],
});

const page = browser.pages()[0] || await browser.newPage();
await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 30000 });
await page.waitForTimeout(parseInt(values.wait));

// Close common cookie banners
for (const text of ['Jag förstår', 'Accept all', 'Accept cookies', 'Acceptera']) {
  try {
    const btn = page.locator(`button:has-text("${text}")`);
    if (await btn.isVisible({ timeout: 1000 })) {
      await btn.click();
      await page.waitForTimeout(500);
      break;
    }
  } catch(e) {}
}

console.log(`URL: ${page.url()}`);
console.log(`Title: ${await page.title()}`);

if (values.screenshot) {
  await page.screenshot({ path: values.screenshot, fullPage: values['full-page'] });
  console.log(`Screenshot: ${values.screenshot}`);
}

if (values.text) {
  const maxChars = parseInt(values['max-chars']);
  const content = await page.evaluate((max) => document.body.innerText.substring(0, max), maxChars);
  console.log(`\n--- PAGE TEXT ---\n${content}\n--- END ---`);
}

await browser.close();
```

### scripts/setup.sh

```shell
#!/bin/bash
set -e

# Detect OpenClaw install path
OPENCLAW_PATH=$(dirname "$(which openclaw 2>/dev/null || echo "")")
if [ -z "$OPENCLAW_PATH" ] || [ ! -d "$OPENCLAW_PATH" ]; then
  # Try common locations
  for p in \
    "$HOME/.npm-global/lib/node_modules/openclaw" \
    "/usr/local/lib/node_modules/openclaw" \
    "/usr/lib/node_modules/openclaw" \
    "$(npm root -g 2>/dev/null)/openclaw"; do
    if [ -d "$p" ]; then
      OPENCLAW_PATH="$p"
      break
    fi
  done
fi

if [ -z "$OPENCLAW_PATH" ] || [ ! -d "$OPENCLAW_PATH" ]; then
  echo "ERROR: Could not find OpenClaw installation. Install OpenClaw first."
  exit 1
fi

echo "OpenClaw found at: $OPENCLAW_PATH"

# Install xvfb (virtual display)
echo ""
echo "=== Installing xvfb ==="
if command -v Xvfb &>/dev/null; then
  echo "xvfb already installed ✓"
else
  if command -v apt-get &>/dev/null; then
    sudo apt-get update && sudo apt-get install -y xvfb
  elif command -v dnf &>/dev/null; then
    sudo dnf install -y xorg-x11-server-Xvfb
  elif command -v pacman &>/dev/null; then
    sudo pacman -S --noconfirm xorg-server-xvfb
  else
    echo "ERROR: Could not detect package manager. Install xvfb manually."
    exit 1
  fi
fi

# Install Patchright
echo ""
echo "=== Installing Patchright ==="
cd "$OPENCLAW_PATH"
if node -e "require('patchright')" 2>/dev/null; then
  echo "Patchright already installed ✓"
else
  npm install patchright --legacy-peer-deps
fi

# Install Patchright's Chromium
echo ""
echo "=== Installing Chromium for Patchright ==="
ARCH=$(uname -m)
if [ "$ARCH" = "aarch64" ] || [ "$ARCH" = "arm64" ]; then
  echo "ARM64 detected — installing Chromium (Google Chrome not available on ARM64)"
  npx patchright install chromium
else
  echo "x86_64 detected — installing Google Chrome (recommended for best stealth)"
  npx patchright install chrome 2>/dev/null || {
    echo "Chrome install failed, falling back to Chromium"
    npx patchright install chromium
  }
fi

# Install Playwright deps (system libraries needed by Chromium)
echo ""
echo "=== Installing Chromium system dependencies ==="
npx patchright install-deps chromium 2>/dev/null || {
  echo "WARN: Could not install system deps automatically. If the browser fails to launch, install them manually."
}

# Verify
echo ""
echo "=== Verifying ==="
RESULT=$(xvfb-run --auto-servernum node -e "
const { createRequire } = require('module');
const pr = require('patchright');
(async () => {
  const browser = await pr.chromium.launch({ headless: false, args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.goto('https://example.com');
  console.log('Title: ' + await page.title());
  await browser.close();
  console.log('OK');
})().catch(e => { console.error('FAIL:', e.message); process.exit(1); });
" 2>&1)

echo "$RESULT"

if echo "$RESULT" | grep -q "OK"; then
  echo ""
  echo "✅ Setup complete! Stealth browser is working."
  echo "OpenClaw path: $OPENCLAW_PATH"
else
  echo ""
  echo "❌ Verification failed. Check the error above."
  exit 1
fi
```

