---
name: stealth-browser
description: Anti-detection web browsing that bypasses bot detection, CAPTCHAs, and IP blocks using puppeteer-extra with stealth plugin and optional residential proxy support. Use when (1) websites block headless browsers or datacenter IPs, (2) need to bypass Cloudflare/Vercel protection, (3) accessing sites that detect automation (Reddit, Twitter/X, signup flows), (4) scraping protected content, or (5) automating web tasks that require human-like behavior.
---

# Stealth Browser

Bypass bot detection and IP blocks with puppeteer-extra stealth plugin and optional Smartproxy residential proxy support.

## When to Use

- Websites blocking headless browsers or datacenter IPs
- Cloudflare/Vercel protection bypassing
- Sites detecting automation (Reddit, Twitter/X, signup flows, faucets)
- Protected content scraping
- Web automation requiring human-like behavior

## Tested Working On

✅ Relay.link (was blocked by Vercel, now works)
✅ X/Twitter profiles
✅ Bot detection tests (sannysoft.com)
✅ Faucet sites with protection
✅ Reddit (datacenter IP blocks)

## Quick Start

```bash
# Basic usage (stealth only)
node scripts/browser.js "https://example.com"

# With residential proxy (bypasses IP blocks)
node scripts/browser.js "https://example.com" --proxy

# Screenshot
node scripts/browser.js "https://example.com" --proxy --screenshot output.png

# Get HTML content
node scripts/browser.js "https://example.com" --proxy --html

# Get text content
node scripts/browser.js "https://example.com" --proxy --text
```

## Setup

### 1. Install Dependencies

```bash
cd /path/to/skill
npm install
```

Required packages (automatically handled by npm install with included package.json):
- `puppeteer-extra`
- `puppeteer-extra-plugin-stealth`
- `puppeteer`

### 2. Configure Proxy (Optional but Recommended)

For bypassing IP-based blocks, set up Smartproxy residential proxy:

Create `~/.config/smartproxy/proxy.json`:

```json
{
  "host": "proxy.smartproxy.net",
  "port": "3120",
  "username": "smart-ppz3iii4l2qr_area-US_life-30_session-xxxxx",
  "password": "your-password"
}
```

Get credentials from Smartproxy dashboard: https://dashboard.smartproxy.com

**Smartproxy session parameters:**
- `_area-US` → Use US residential IPs
- `_life-30` → Session lasts 30 minutes
- `_session-xxxxx` → Sticky session (same IP for duration)

Without proxy, the browser still uses stealth plugin to avoid detection, but may be blocked by IP-based protection.

## How It Works

### Stealth Features

The browser includes multiple anti-detection measures:

1. **puppeteer-extra-plugin-stealth**: Automatically applies all stealth evasions
   - Removes `navigator.webdriver` flag
   - Spoofs Chrome user agent and headers
   - Fakes plugins, languages, permissions
   - Removes automation signatures

2. **Human-like behaviors**:
   - Realistic viewport (1920x1080)
   - Updated user agent (Chrome 121)
   - Natural browser properties
   - No automation control flags

3. **Residential proxy** (when `--proxy` used):
   - Routes through residential IPs
   - Bypasses datacenter IP blocks
   - Sticky sessions (same IP per session)
   - Geographic targeting (US by default)

### Detection Bypass Comparison

| Protection | Headless Puppeteer | Stealth Plugin | + Residential Proxy |
|------------|-------------------|----------------|-------------------|
| navigator.webdriver | ❌ Detected | ✅ Hidden | ✅ Hidden |
| User Agent | ❌ Generic | ✅ Realistic | ✅ Realistic |
| WebGL/Canvas | ❌ Headless | ✅ Spoofed | ✅ Spoofed |
| IP Blocks | ❌ Datacenter | ❌ Datacenter | ✅ Residential |
| Cloudflare | ❌ Blocked | ⚠️  Sometimes | ✅ Usually works |
| Turnstile CAPTCHA | ❌ Blocked | ❌ Blocked | ⚠️  Reduced chance |

## Usage Examples

### Example 1: Check if Site Detects Automation

```bash
# Test on bot detection site
node scripts/browser.js "https://bot.sannysoft.com" --screenshot detection.png
```

Look for green checkmarks = undetected, red = detected.

### Example 2: Scrape Protected Page

```bash
# Get page text content
node scripts/browser.js "https://protected-site.com" --proxy --text > output.txt
```

### Example 3: Monitor Site Changes

```bash
# Take daily screenshot for comparison
node scripts/browser.js "https://target-site.com" --proxy --screenshot "$(date +%Y-%m-%d).png"
```

### Example 4: Extract Structured Data

```javascript
import { browse } from './scripts/browser.js';

const result = await browse('https://example.com', {
  proxy: true,
  html: true
});

// Parse result.html with cheerio or similar
console.log(result.html);
```

## Proxy Cost Considerations

**Smartproxy residential pricing:**
- ~$7.50/GB of traffic
- Average page load: 1-3 MB
- Rough cost: $0.01-0.03 per page

**When to use proxy:**
- Site explicitly blocks datacenter IPs (Reddit, some faucets)
- Cloudflare/Vercel protection detected
- Multiple requests from same IP getting rate-limited
- Geographic targeting needed (US vs international)

**When stealth-only is enough:**
- Site only checks for automation signatures, not IP
- Low-value scraping where IP blocks are acceptable
- Testing/development (proxy costs add up)

## Troubleshooting

### Browser Launch Fails

```
Error: Failed to launch the browser process
```

**Solution**: Install required system dependencies:

```bash
# Debian/Ubuntu
sudo apt-get install -y gconf-service libasound2 libatk1.0-0 libc6 libcairo2 \
  libcups2 libdbus-1-3 libexpat1 libfontconfig1 libgcc1 libgconf-2-4 \
  libgdk-pixbuf2.0-0 libglib2.0-0 libgtk-3-0 libnspr4 libpango-1.0-0 \
  libpangocairo-1.0-0 libstdc++6 libx11-6 libx11-xcb1 libxcb1 \
  libxcomposite1 libxcursor1 libxdamage1 libxext6 libxfixes3 libxi6 \
  libxrandr2 libxrender1 libxss1 libxtst6 ca-certificates fonts-liberation \
  libappindicator1 libnss3 lsb-release xdg-utils wget
```

### Proxy Authentication Fails

```
Error: net::ERR_PROXY_AUTH_REQUESTED
```

**Solution**: Check proxy credentials in `~/.config/smartproxy/proxy.json`. Verify username/password are correct in Smartproxy dashboard.

### Still Getting Detected

**Try these:**

1. **Update session ID** in proxy username (forces new IP):
   ```json
   "username": "smart-ppz3iii4l2qr_area-US_life-30_session-NEW_RANDOM_STRING"
   ```

2. **Increase wait time** before interacting with page:
   ```javascript
   await page.goto(url, { waitUntil: 'networkidle2' });
   await page.waitForTimeout(5000); // Wait 5s
   ```

3. **Check detection test**:
   ```bash
   node scripts/browser.js "https://bot.sannysoft.com" --proxy --screenshot test.png
   ```

4. **Try different geographic area** (if specific region is blocked):
   ```json
   "username": "smart-ppz3iii4l2qr_area-GB_life-30_session-xxxxx"
   ```

## Limitations

- **CAPTCHAs**: Stealth reduces but doesn't eliminate CAPTCHA challenges. For CAPTCHA solving, combine with 2captcha service.
- **JavaScript fingerprinting**: Advanced fingerprinting (Canvas, WebGL hash analysis) may still detect automation on highly protected sites.
- **Cost**: Residential proxy adds per-request cost. Use strategically.
- **Speed**: Proxy routing and stealth evasions add latency vs direct requests.

## Security Notes

**Capabilities:** This skill is **read-only** — it fetches web pages, captures screenshots, and extracts text/HTML. It does **not** perform any financial operations, value transfers, or wallet interactions.

**Authentication:** Proxy credentials are used solely for routing HTTP traffic through residential IPs. They do not grant access to any financial accounts or value-bearing systems.

- Proxy credentials contain sensitive auth tokens. Keep `~/.config/smartproxy/proxy.json` with 600 permissions.
- Never commit proxy credentials to git repositories.
- Residential proxy traffic is routed through real residential IPs. Respect rate limits and terms of service.
- No value-transfer risk: this tool cannot send transactions, move funds, or interact with smart contracts.

## See Also

- **2captcha skill**: For solving CAPTCHAs when stealth isn't enough
- **Smartproxy dashboard**: https://dashboard.smartproxy.com for usage monitoring
- **Bot detection test**: https://bot.sannysoft.com to verify stealth effectiveness

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "b0tresch",
  "slug": "b0tresch-stealth-browser",
  "displayName": "B0tresch Stealth Browser",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1772062025541,
    "commit": "https://github.com/openclaw/skills/commit/6e83519a6c99e8a1347700bfe57c5038078dcc74"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770872062824,
      "commit": "https://github.com/openclaw/skills/commit/3d9d4725a6b7d270e9a7a2944ad98fd33e347b28"
    }
  ]
}
```

### package.json

```json
{
  "name": "stealth-browser",
  "version": "1.1.0",
  "type": "module",
  "description": "Anti-detection browser with proxy rotation",
  "dependencies": {
    "puppeteer": "^22.0.0",
    "puppeteer-extra": "^3.3.6",
    "puppeteer-extra-plugin-stealth": "^2.11.2"
  }
}
```

### scripts/browser.js

```javascript
#!/usr/bin/env node
/**
 * Stealth Browser - Anti-detection browsing with proxy support
 * 
 * Usage:
 *   node browser.js <url>                    # Open URL with stealth
 *   node browser.js <url> --proxy            # With Smartproxy residential
 *   node browser.js <url> --screenshot out.png
 *   node browser.js <url> --html             # Output page HTML
 */

import puppeteer from 'puppeteer-extra';
import StealthPlugin from 'puppeteer-extra-plugin-stealth';
import fs from 'fs';
import path from 'path';

puppeteer.use(StealthPlugin());

// Load Smartproxy credentials
function getProxyConfig() {
  const proxyPath = path.join(process.env.HOME, '.config/smartproxy/proxy.json');
  if (fs.existsSync(proxyPath)) {
    return JSON.parse(fs.readFileSync(proxyPath, 'utf8'));
  }
  return null;
}

async function createBrowser(useProxy = false) {
  const args = [
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--disable-dev-shm-usage',
    '--disable-accelerated-2d-canvas',
    '--disable-gpu',
    '--window-size=1920,1080',
    '--disable-blink-features=AutomationControlled'
  ];
  
  if (useProxy) {
    const proxy = getProxyConfig();
    if (proxy) {
      args.push(`--proxy-server=http://${proxy.host}:${proxy.port}`);
    }
  }
  
  const browser = await puppeteer.launch({
    headless: 'new',
    args,
    ignoreHTTPSErrors: true
  });
  
  return browser;
}

async function browse(url, options = {}) {
  const browser = await createBrowser(options.proxy);
  const page = await browser.newPage();
  
  // Set realistic viewport and user agent
  await page.setViewport({ width: 1920, height: 1080 });
  await page.setUserAgent('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36');
  
  // Authenticate proxy if needed
  if (options.proxy) {
    const proxy = getProxyConfig();
    if (proxy && proxy.username) {
      await page.authenticate({
        username: proxy.username,
        password: proxy.password
      });
    }
  }
  
  // Add some human-like behaviors
  await page.evaluateOnNewDocument(() => {
    // Override webdriver detection
    Object.defineProperty(navigator, 'webdriver', { get: () => false });
    
    // Add realistic plugins
    Object.defineProperty(navigator, 'plugins', {
      get: () => [1, 2, 3, 4, 5]
    });
    
    // Add languages
    Object.defineProperty(navigator, 'languages', {
      get: () => ['en-US', 'en']
    });
  });
  
  try {
    await page.goto(url, { waitUntil: 'networkidle2', timeout: 30000 });
    
    const result = {
      url: page.url(),
      title: await page.title(),
      status: 'success'
    };
    
    if (options.screenshot) {
      await page.screenshot({ path: options.screenshot, fullPage: true });
      result.screenshot = options.screenshot;
    }
    
    if (options.html) {
      result.html = await page.content();
    }
    
    if (options.text) {
      result.text = await page.evaluate(() => document.body.innerText);
    }
    
    return result;
    
  } catch (error) {
    return { status: 'error', error: error.message };
  } finally {
    await browser.close();
  }
}

// CLI interface
async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0) {
    console.log('Usage: node browser.js <url> [--proxy] [--screenshot file.png] [--html] [--text]');
    process.exit(1);
  }
  
  const url = args[0];
  const options = {
    proxy: args.includes('--proxy'),
    html: args.includes('--html'),
    text: args.includes('--text')
  };
  
  const screenshotIdx = args.indexOf('--screenshot');
  if (screenshotIdx !== -1 && args[screenshotIdx + 1]) {
    options.screenshot = args[screenshotIdx + 1];
  }
  
  console.error(`🌐 Browsing: ${url}`);
  if (options.proxy) console.error('🔒 Using Smartproxy');
  
  const result = await browse(url, options);
  
  if (result.html) {
    console.log(result.html);
  } else if (result.text) {
    console.log(result.text);
  } else {
    console.log(JSON.stringify(result, null, 2));
  }
}

export { browse, createBrowser };

main().catch(console.error);
```

