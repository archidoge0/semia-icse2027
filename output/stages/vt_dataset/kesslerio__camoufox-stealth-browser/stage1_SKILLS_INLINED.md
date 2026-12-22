---
name: camoufox-stealth-browser
homepage: https://github.com/kesslerio/camoufox-stealth-browser-clawhub-skill
description: C++ level anti-bot browser automation using Camoufox (patched Firefox) in isolated containers. Bypasses Cloudflare Turnstile, Datadome, Airbnb, Yelp. Superior to Chrome-based solutions (undetected-chromedriver, puppeteer-stealth) which only patch at JS level. Use when standard Playwright/Selenium gets blocked.
metadata:
  openclaw:
    emoji: "🦊"
    requires:
      bins: ["distrobox"]
      env: []
---

# Camoufox Stealth Browser 🦊

**C++ level** anti-bot evasion using Camoufox — a custom Firefox fork with stealth patches compiled into the browser itself, not bolted on via JavaScript.

## Why Camoufox > Chrome-based Solutions

| Approach | Detection Level | Tools |
|----------|-----------------|-------|
| **Camoufox (this skill)** | C++ compiled patches | Undetectable fingerprints baked into browser |
| undetected-chromedriver | JS runtime patches | Can be detected by timing analysis |
| puppeteer-stealth | JS injection | Patches applied after page load = detectable |
| playwright-stealth | JS injection | Same limitations |

**Camoufox patches Firefox at the source code level** — WebGL, Canvas, AudioContext fingerprints are genuinely spoofed, not masked by JavaScript overrides that anti-bot systems can detect.

## Key Advantages

1. **C++ Level Stealth** — Fingerprint spoofing compiled into the browser, not JS hacks
2. **Container Isolation** — Runs in distrobox, keeping your host system clean
3. **Dual-Tool Approach** — Camoufox for browsers, curl_cffi for API-only (no browser overhead)
4. **Firefox-Based** — Less fingerprinted than Chrome (everyone uses Chrome for bots)

## When to Use

- Standard Playwright/Selenium gets blocked
- Site shows Cloudflare challenge or "checking your browser"
- Need to scrape Airbnb, Yelp, or similar protected sites
- `puppeteer-stealth` or `undetected-chromedriver` stopped working
- You need **actual** stealth, not JS band-aids

## Tool Selection

| Tool | Level | Best For |
|------|-------|----------|
| **Camoufox** | C++ patches | All protected sites - Cloudflare, Datadome, Yelp, Airbnb |
| **curl_cffi** | TLS spoofing | API endpoints only - no JS needed, very fast |

## Quick Start

All scripts run in `pybox` distrobox for isolation.

⚠️ **Use `python3.14` explicitly** - pybox may have multiple Python versions with different packages installed.

### 1. Setup (First Time)

```bash
# Install tools in pybox (use python3.14)
distrobox-enter pybox -- python3.14 -m pip install camoufox curl_cffi

# Camoufox browser downloads automatically on first run (~700MB Firefox fork)
```

### 2. Fetch a Protected Page

**Browser (Camoufox):**
```bash
distrobox-enter pybox -- python3.14 scripts/camoufox-fetch.py "https://example.com" --headless
```

**API only (curl_cffi):**
```bash
distrobox-enter pybox -- python3.14 scripts/curl-api.py "https://api.example.com/endpoint"
```

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     OpenClaw Agent                       │
├─────────────────────────────────────────────────────────┤
│  distrobox-enter pybox -- python3.14 scripts/xxx.py         │
├─────────────────────────────────────────────────────────┤
│                      pybox Container                     │
│         ┌─────────────┐  ┌─────────────┐               │
│         │  Camoufox   │  │  curl_cffi  │               │
│         │  (Firefox)  │  │  (TLS spoof)│               │
│         └─────────────┘  └─────────────┘               │
└─────────────────────────────────────────────────────────┘
```

## Tool Details

### Camoufox  
- **What:** Custom Firefox build with C++ level stealth patches
- **Pros:** Best fingerprint evasion, passes Turnstile automatically
- **Cons:** ~700MB download, Firefox-based
- **Best for:** All protected sites - Cloudflare, Datadome, Yelp, Airbnb

### curl_cffi
- **What:** Python HTTP client with browser TLS fingerprint spoofing
- **Pros:** No browser overhead, very fast
- **Cons:** No JS execution, API endpoints only
- **Best for:** Known API endpoints, mobile app reverse engineering

## Critical: Proxy Requirements

**Datacenter IPs (AWS, DigitalOcean) = INSTANT BLOCK on Airbnb/Yelp**

You MUST use residential or mobile proxies:

```python
# Example proxy config
proxy = "http://user:pass@residential-proxy.example.com:8080"
```

See **[references/proxy-setup.md](references/proxy-setup.md)** for proxy configuration.

## Behavioral Tips

Sites like Airbnb/Yelp use behavioral analysis. To avoid detection:

1. **Warm up:** Don't hit target URL directly. Visit homepage first, scroll, click around.
2. **Mouse movements:** Inject random mouse movements (Camoufox handles this).
3. **Timing:** Add random delays (2-5s between actions), not fixed intervals.
4. **Session stickiness:** Use same proxy IP for 10-30 min sessions, don't rotate every request.

## Headless Mode Warning

⚠️ Old `--headless` flag is DETECTED. Options:

1. **New Headless:** Use `headless="new"` (Chrome 109+)
2. **Xvfb:** Run headed browser in virtual display
3. **Headed:** Just run headed if you can (most reliable)

```bash
# Xvfb approach (Linux)
Xvfb :99 -screen 0 1920x1080x24 &
export DISPLAY=:99
python scripts/camoufox-fetch.py "https://example.com"
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Access Denied" immediately | Use residential proxy |
| Cloudflare challenge loops | Try Camoufox instead of Nodriver |
| Browser crashes in pybox | Install missing deps: `sudo dnf install gtk3 libXt` |
| TLS fingerprint blocked | Use curl_cffi with `impersonate="chrome120"` |
| Turnstile checkbox appears | Add mouse movement, increase wait time |
| `ModuleNotFoundError: camoufox` | Use `python3.14` not `python` or `python3` |
| `greenlet` segfault (exit 139) | Python version mismatch - use `python3.14` explicitly |
| `libstdc++.so.6` errors | NixOS lib path issue - use `python3.14` in pybox |

### Python Version Issues (NixOS/pybox)

The `pybox` container may have multiple Python versions with separate site-packages:

```bash
# Check which Python has camoufox
distrobox-enter pybox -- python3.14 -c "import camoufox; print('OK')"

# Wrong (may use different Python)
distrobox-enter pybox -- python3.14 scripts/camoufox-session.py ...

# Correct (explicit version)
distrobox-enter pybox -- python3.14 scripts/camoufox-session.py ...
```

If you get segfaults or import errors, always use `python3.14` explicitly.

## Examples

### Scrape Airbnb Listing

```bash
distrobox-enter pybox -- python3.14 scripts/camoufox-fetch.py \
  "https://www.airbnb.com/rooms/12345" \
  --headless --wait 10 \
  --screenshot airbnb.png
```

### Scrape Yelp Business

```bash
distrobox-enter pybox -- python3.14 scripts/camoufox-fetch.py \
  "https://www.yelp.com/biz/some-restaurant" \
  --headless --wait 8 \
  --output yelp.html
```

### API Scraping with TLS Spoofing

```bash
distrobox-enter pybox -- python3.14 scripts/curl-api.py \
  "https://api.yelp.com/v3/businesses/search?term=coffee&location=SF" \
  --headers '{"Authorization": "Bearer xxx"}'
```

## Session Management

Persistent sessions allow reusing authenticated state across runs without re-logging in.

### Quick Start

```bash
# 1. Login interactively (headed browser opens)
distrobox-enter pybox -- python3.14 scripts/camoufox-session.py \
  --profile airbnb --login "https://www.airbnb.com/account-settings"

# Complete login in browser, then press Enter to save session

# 2. Reuse session in headless mode
distrobox-enter pybox -- python3.14 scripts/camoufox-session.py \
  --profile airbnb --headless "https://www.airbnb.com/trips"

# 3. Check session status
distrobox-enter pybox -- python3.14 scripts/camoufox-session.py \
  --profile airbnb --status "https://www.airbnb.com"
```

### Flags

| Flag | Description |
|------|-------------|
| `--profile NAME` | Named profile for session storage (required) |
| `--login` | Interactive login mode - opens headed browser |
| `--headless` | Use saved session in headless mode |
| `--status` | Check if session appears valid |
| `--export-cookies FILE` | Export cookies to JSON for backup |
| `--import-cookies FILE` | Import cookies from JSON file |

### Storage

- **Location:** `~/.stealth-browser/profiles/<name>/`
- **Permissions:** Directory `700`, files `600`
- **Profile names:** Letters, numbers, `_`, `-` only (1-63 chars)

### Cookie Handling

- **Save:** All cookies from all domains stored in browser profile
- **Restore:** Only cookies matching target URL domain are used
- **SSO:** If redirected to Google/auth domain, re-authenticate once and profile updates

### Login Wall Detection

The script detects session expiry using multiple signals:

1. **HTTP status:** 401, 403
2. **URL patterns:** `/login`, `/signin`, `/auth`
3. **Title patterns:** "login", "sign in", etc.
4. **Content keywords:** "captcha", "verify", "authenticate"
5. **Form detection:** Password input fields

If detected during `--headless` mode, you'll see:
```
🔒 Login wall signals: url-path, password-form
```

Re-run with `--login` to refresh the session.

### Remote Login (SSH)

Since `--login` requires a visible browser, you need display forwarding:

**X11 Forwarding (Preferred):**
```bash
# Connect with X11 forwarding
ssh -X user@server

# Run login (opens browser on your local machine)
distrobox-enter pybox -- python3.14 scripts/camoufox-session.py \
  --profile mysite --login "https://example.com"
```

**VNC Alternative:**
```bash
# On server: start VNC session
vncserver :1

# On client: connect to VNC
vncviewer server:1

# In VNC session: run login
distrobox-enter pybox -- python3.14 scripts/camoufox-session.py \
  --profile mysite --login "https://example.com"
```

### Security Notes

⚠️ **Cookies are credentials.** Treat profile directories like passwords:
- Profile dirs have `chmod 700` (owner only)
- Cookie exports have `chmod 600`
- Don't share profiles or exported cookies over insecure channels
- Consider encrypting backups

### Limitations

| Limitation | Reason |
|------------|--------|
| localStorage/sessionStorage not exported | Use browser profile instead (handles automatically) |
| IndexedDB not portable | Stored in browser profile, not cookie export |
| No parallel profile access | No file locking in v1; use one process per profile |

## References

- [references/proxy-setup.md](references/proxy-setup.md) — Proxy configuration guide
- [references/fingerprint-checks.md](references/fingerprint-checks.md) — What anti-bot systems check

## [Additional Markdown]

### README.md

# Camoufox Stealth Browser 🦊

**C++ level** anti-bot evasion — not JavaScript band-aids.

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

## Why Camoufox > Chrome-Based Tools

| Approach | Patches At | Detectable? |
|----------|-----------|-------------|
| **Camoufox** ✅ | C++ (compiled into browser) | No — fingerprints are genuinely different |
| undetected-chromedriver | JS runtime | Yes — timing analysis reveals patches |
| puppeteer-stealth | JS injection | Yes — applied after page load |
| playwright-stealth | JS injection | Yes — same limitations |

Most "stealth" tools patch Chrome with JavaScript after the browser starts. Anti-bot systems detect this via timing analysis and consistency checks.

**Camoufox is different.** It's a Firefox fork with stealth patches compiled into the C++ source code. WebGL, Canvas, and AudioContext fingerprints are genuinely spoofed — not masked by JS overrides.

## Key Features

- 🦊 **C++ Level Stealth** — Fingerprints baked into the browser binary
- 📦 **Container Isolation** — Runs in distrobox, keeps host clean
- ⚡ **Dual-Tool Design** — Camoufox for browsers, curl_cffi for fast API-only scraping
- 🔥 **Firefox-Based** — Less fingerprinted than Chrome (bots love Chrome)

## Quick Start

```bash
# Setup (first time)
distrobox-enter pybox -- python3.14 -m pip install camoufox curl_cffi

# Fetch a Cloudflare-protected page
distrobox-enter pybox -- python3.14 scripts/camoufox-fetch.py \
  "https://yelp.com/biz/example" --headless

# API scraping (no browser needed)
distrobox-enter pybox -- python3.14 scripts/curl-api.py \
  "https://api.example.com" --impersonate chrome120
```

## Requirements

- `distrobox` with a `pybox` container
- Residential proxy for Airbnb/Yelp (datacenter IPs = instant block)

## Tools

| Tool | Use Case | Speed |
|------|----------|-------|
| **Camoufox** | Full browser automation, JS-heavy sites | ~3-5s/page |
| **curl_cffi** | API endpoints, no JS needed | ~100ms/request |

## Documentation

- [SKILL.md](SKILL.md) — Full usage guide with session management
- [references/proxy-setup.md](references/proxy-setup.md) — Proxy configuration
- [references/fingerprint-checks.md](references/fingerprint-checks.md) — What anti-bot systems check

## Comparison with Other Skills

This skill focuses on **doing one thing well**: C++ level stealth with Camoufox.

For CAPTCHA solving, task checkpointing, and proxy rotation, see the [GitHub issues](https://github.com/kesslerio/stealth-browser-clawhub-skill/issues) for planned features.

## License

Apache 2.0 — See [LICENSE](LICENSE)

---

Made with 🦊 by [Kessler.io](https://kessler.io)

### references/fingerprint-checks.md

# Browser Fingerprint Checks

What anti-bot systems check and how to evade.

## Detection Layers

```
┌─────────────────────────────────────────────┐
│           Layer 1: Network/IP               │
│  • IP reputation score                      │
│  • Datacenter vs residential                │
│  • Geo-location consistency                 │
├─────────────────────────────────────────────┤
│           Layer 2: TLS Fingerprint          │
│  • JA3/JA4 hash                            │
│  • Cipher suite order                       │
│  • TLS extensions                           │
├─────────────────────────────────────────────┤
│           Layer 3: HTTP Headers             │
│  • User-Agent consistency                   │
│  • Header order                             │
│  • Accept-Language                          │
├─────────────────────────────────────────────┤
│           Layer 4: Browser Fingerprint      │
│  • navigator.webdriver                      │
│  • Canvas/WebGL hash                        │
│  • Audio fingerprint                        │
│  • Font enumeration                         │
├─────────────────────────────────────────────┤
│           Layer 5: Behavioral               │
│  • Mouse movements                          │
│  • Scroll patterns                          │
│  • Timing analysis                          │
│  • Click patterns                           │
└─────────────────────────────────────────────┘
```

## Specific Checks & Countermeasures

### 1. navigator.webdriver

**What:** `navigator.webdriver` returns `true` for automated browsers.

**Check:**
```javascript
navigator.webdriver  // true = bot
```

**Countermeasure:**
- Nodriver: Automatically patches
- Camoufox: Patched at C++ level
- Playwright-stealth: `delete navigator.webdriver` (weak, can be detected)

### 2. Chrome DevTools Protocol (CDP)

**What:** Presence of CDP side-channels reveals automation.

**Check:**
```javascript
// Sites check for CDP artifacts
window.cdc_adoQpoasnfa76pfcZLmcfl_Array
window.cdc_adoQpoasnfa76pfcZLmcfl_Promise
```

**Countermeasure:**
- Nodriver: Uses CDP but patches artifacts
- Camoufox: No CDP (native Firefox)
- Patchright: Patches CDP artifacts

### 3. Canvas Fingerprint

**What:** Each GPU/driver combo renders slightly differently.

**Check:**
```javascript
canvas.toDataURL()  // Unique hash per system
```

**Countermeasure:**
- Camoufox: Injects deterministic noise
- Some detection tools look for perfectly identical canvas = bot

### 4. WebGL Fingerprint

**What:** GPU vendor/renderer strings.

**Check:**
```javascript
gl.getParameter(gl.RENDERER)  // "ANGLE (Intel HD Graphics)"
gl.getParameter(gl.VENDOR)    // "Google Inc."
```

**Countermeasure:**
- Camoufox: Spoofs to common values
- Avoid VMs with "llvmpipe" or "SwiftShader" (instant bot flag)

### 5. Audio Fingerprint

**What:** AudioContext processing variations.

**Check:**
```javascript
new AudioContext().createOscillator()  // Unique waveform
```

**Countermeasure:**
- Camoufox: Adds noise to audio processing

### 6. Font Enumeration

**What:** Bots often have minimal fonts installed.

**Check:**
```javascript
// Test if specific fonts render
document.fonts.check('12px "Segoe UI"')
```

**Countermeasure:**
- Install standard fonts in your environment
- Camoufox: Spoofs font list

### 7. Screen/Window Size

**What:** Unusual dimensions = bot.

**Check:**
```javascript
screen.width, screen.height
window.innerWidth, window.innerHeight
```

**Countermeasure:**
- Use standard resolutions: 1920x1080, 1366x768
- Avoid: 800x600, odd dimensions

### 8. Timezone Consistency

**What:** Timezone must match IP geo-location.

**Check:**
```javascript
Intl.DateTimeFormat().resolvedOptions().timeZone
new Date().getTimezoneOffset()
```

**Countermeasure:**
- Set timezone to match proxy location:
  ```bash
  TZ="America/New_York" python script.py
  ```

### 9. Language Consistency

**What:** Browser language should match geo.

**Check:**
```javascript
navigator.language       // "en-US"
navigator.languages      // ["en-US", "en"]
```

**Countermeasure:**
- Configure browser locale to match proxy:
  ```python
  # Camoufox
  async with AsyncCamoufox(locale="en-US") as browser:
  ```

### 10. Hardware Concurrency

**What:** VMs often report 1-2 CPUs.

**Check:**
```javascript
navigator.hardwareConcurrency  // 1 or 2 = suspicious
```

**Countermeasure:**
- Camoufox: Spoofs to 4-8
- Or use real hardware, not minimal VM

### 11. Headless Detection

**What:** Multiple signals reveal headless mode.

**Checks:**
```javascript
navigator.plugins.length === 0
navigator.mimeTypes.length === 0
window.chrome === undefined
```

**Countermeasure:**
- Use "new headless" mode: `headless="new"`
- Or run headed in Xvfb
- Camoufox headless is well-patched

### 12. Mouse/Keyboard Events

**What:** Bots often have no mouse history.

**Check:**
```javascript
// Sites track mouse movement patterns
document.addEventListener('mousemove', analyze)
```

**Countermeasure:**
- Inject random mouse movements
- Nodriver/Camoufox: Built-in human-like movement
- Don't teleport cursor - use bezier curves

## Test Sites

Check your stealth setup:

| Site | What It Tests |
|------|--------------|
| https://bot.sannysoft.com | Comprehensive bot detection |
| https://browserleaks.com | All fingerprints |
| https://nowsecure.nl | Cloudflare detection |
| https://pixelscan.net | Bot detection score |
| https://abrahamjuliot.github.io/creepjs | Advanced fingerprinting |

## Tool Comparison

| Check | Camoufox | Plain Playwright |
|-------|----------|------------------|
| webdriver | ✅ | ❌ |
| CDP artifacts | ✅ (no CDP) | ❌ |
| Canvas | ✅ | ❌ |
| WebGL | ✅ | ❌ |
| Audio | ✅ | ❌ |
| Fonts | ✅ | ❌ |
| Headless | ✅ | ❌ |
| TLS | ✅ | ❌ |

Legend: ✅ = patched, ❌ = detected

### references/proxy-setup.md

# Proxy Setup Guide

## Why Proxies Matter

**Datacenter IPs = INSTANT BLOCK** on protected sites like Airbnb, Yelp, and anything with Cloudflare/Datadome.

Anti-bot systems check IP reputation scores. AWS, DigitalOcean, Vultr, Linode IPs have high "fraud scores" and are blocked immediately.

## Proxy Types (Best to Worst for Anti-Bot)

| Type | Detection Risk | Speed | Cost | Best For |
|------|---------------|-------|------|----------|
| **Mobile 4G/5G** | Very Low | Medium | $$$ | Hardest targets |
| **Residential Rotating** | Low | Medium | $$ | General scraping |
| **Residential Static** | Low | Fast | $$ | Session-based work |
| **ISP Proxies** | Medium | Fast | $$ | Light protection |
| **Datacenter** | BLOCKED | Fast | $ | Non-protected sites only |

## Recommended Providers

### Residential/Mobile Proxies
- **Bright Data** (formerly Luminati) - Enterprise grade
- **Oxylabs** - Good residential pool
- **Smartproxy** - Budget friendly
- **IPRoyal** - Cheap residential
- **PacketStream** - P2P residential

### Proxy Format

```
# Without auth
http://host:port
socks5://host:port

# With auth
http://username:password@host:port
socks5://username:password@host:port

# Rotating (some providers)
http://username:password@gate.provider.com:port
```

## Configuration Examples

### Camoufox

```python
from camoufox.async_api import AsyncCamoufox

async with AsyncCamoufox(
    proxy={
        "server": "http://proxy.example.com:8080",
        "username": "user",
        "password": "pass"
    }
) as browser:
    page = await browser.new_page()
```

### curl_cffi

```python
from curl_cffi import requests

response = requests.get(
    "https://example.com",
    proxies={
        "http": "http://user:pass@proxy.example.com:8080",
        "https": "http://user:pass@proxy.example.com:8080"
    },
    impersonate="chrome120"
)
```

### Environment Variable

```bash
export HTTP_PROXY="http://user:pass@proxy.example.com:8080"
export HTTPS_PROXY="http://user:pass@proxy.example.com:8080"
```

## Session Stickiness

**Don't rotate every request!** This looks like a bot.

Real users:
- Stay on same IP for 10-30 minutes
- Make multiple requests from same session
- Have consistent fingerprints

```python
# Good: Sticky session
session_proxy = "http://user-session-abc123:pass@gate.provider.com:8080"

# Bad: Rotate every request
rotating_proxy = "http://user:pass@rotate.provider.com:8080"  # Only for initial requests
```

## Geo-Targeting

Match proxy location to expected user location:

```python
# Scraping US Airbnb listings? Use US proxy
us_proxy = "http://user-country-us:pass@gate.provider.com:8080"

# Scraping UK Yelp? Use UK proxy  
uk_proxy = "http://user-country-gb:pass@gate.provider.com:8080"
```

## Testing Your Proxy

```bash
# Check IP and detection
distrobox-enter pybox -- python -c "
from curl_cffi import requests
r = requests.get('https://httpbin.org/ip', impersonate='chrome120', 
                 proxies={'https': 'http://user:pass@proxy:port'})
print(r.json())
"

# Check for bot detection
distrobox-enter pybox -- python scripts/nodriver-fetch.py \
    "https://bot.sannysoft.com" \
    --proxy "http://user:pass@proxy:port" \
    --screenshot bot-test.png
```

## Cost Optimization

1. **Use datacenter for non-protected sites** - Save residential bandwidth
2. **Cache aggressively** - Don't re-fetch unchanged pages
3. **Use API endpoints** - Faster than full browser rendering
4. **Rotate only when blocked** - Start with sticky sessions
5. **Off-peak scraping** - Some providers charge less at night

## Troubleshooting

| Issue | Cause | Fix |
|-------|-------|-----|
| 403 immediately | Datacenter IP | Use residential |
| 403 after few requests | IP burned | Rotate to new IP |
| Captcha appears | Suspicious behavior | Slow down, add randomness |
| Connection timeout | Bad proxy | Try different proxy/provider |
| SSL errors | Proxy doesn't support HTTPS | Use HTTPS proxy or tunnel |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "camoufox-stealth-browser",
  "displayName": "Camoufox Stealth Browser",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770019183685,
    "commit": "https://github.com/clawdbot/skills/commit/2b647c768d0b116f27a960a1e0c279db3d66864f"
  },
  "history": []
}
```

### scripts/camoufox-fetch.py

```python
#!/usr/bin/env python3
"""
Camoufox stealth browser fetch.
Maximum anti-bot evasion - C++ level Firefox patches.
Best for: Yelp, Datadome, aggressive Cloudflare Turnstile.

Usage:
    python camoufox-fetch.py "https://example.com" [options]

Options:
    --wait N          Wait N seconds after page load (default: 8)
    --screenshot FILE Save screenshot to file
    --output FILE     Save HTML to file
    --proxy URL       Use proxy (http://user:pass@host:port)
    --headless        Run headless (still stealthy with Camoufox)
"""

import asyncio
import argparse
import sys

try:
    from camoufox.async_api import AsyncCamoufox
except ImportError:
    print("Error: camoufox not installed. Run:")
    print("  pip install camoufox")
    print("  python -c 'import camoufox; camoufox.install()'")
    sys.exit(1)


async def fetch_page(url: str, wait: int = 8, screenshot: str = None,
                     output: str = None, proxy: str = None, headless: bool = False):
    """Fetch a page using Camoufox stealth browser."""
    
    print(f"🥷 Starting Camoufox browser (max stealth)...")
    
    # Camoufox config
    config = {
        "headless": headless,
    }
    
    if proxy:
        # Parse proxy URL
        if "@" in proxy:
            # Has auth: http://user:pass@host:port
            auth_part = proxy.split("@")[0].replace("http://", "").replace("https://", "")
            host_part = proxy.split("@")[1]
            user, password = auth_part.split(":")
            host, port = host_part.split(":")
            config["proxy"] = {
                "server": f"http://{host}:{port}",
                "username": user,
                "password": password,
            }
        else:
            config["proxy"] = {"server": proxy}
    
    async with AsyncCamoufox(**config) as browser:
        page = await browser.new_page()
        
        print(f"📡 Navigating to: {url}")
        await page.goto(url, wait_until="domcontentloaded")
        
        # Wait for anti-bot to resolve
        print(f"⏳ Waiting {wait}s for anti-bot resolution...")
        await asyncio.sleep(wait)
        
        # Get page info
        title = await page.title()
        print(f"📄 Page title: {title}")
        
        # Get content
        content = await page.content()
        
        # Check for block indicators
        if "Access Denied" in content or "blocked" in content.lower():
            print("⚠️  Warning: Page may still be blocked. Check proxy quality.")
        elif "challenge" in content.lower() and "cloudflare" in content.lower():
            print("⚠️  Warning: Cloudflare challenge detected. Increase wait time.")
        else:
            print("✅ No obvious block indicators detected")
        
        # Screenshot
        if screenshot:
            await page.screenshot(path=screenshot, full_page=True)
            print(f"📸 Screenshot saved: {screenshot}")
        
        # Save HTML
        if output:
            with open(output, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"💾 HTML saved: {output}")
        
        # Summary
        if not output:
            print(f"\n✅ Success! Page loaded ({len(content)} bytes)")
            print(f"   Final URL: {page.url}")
        
        return content


def main():
    parser = argparse.ArgumentParser(description="Camoufox stealth browser fetch (max evasion)")
    parser.add_argument("url", help="URL to fetch")
    parser.add_argument("--wait", type=int, default=8, help="Wait time in seconds (default: 8)")
    parser.add_argument("--screenshot", help="Save screenshot to file")
    parser.add_argument("--output", help="Save HTML to file")
    parser.add_argument("--proxy", help="Proxy URL (http://user:pass@host:port)")
    parser.add_argument("--headless", action="store_true", help="Run headless")
    
    args = parser.parse_args()
    
    asyncio.run(
        fetch_page(
            url=args.url,
            wait=args.wait,
            screenshot=args.screenshot,
            output=args.output,
            proxy=args.proxy,
            headless=args.headless
        )
    )


if __name__ == "__main__":
    main()
```

### scripts/camoufox-session.py

```python
#!/usr/bin/env python3
"""
Camoufox persistent session manager.

Usage:
    python camoufox-session.py --profile NAME [--login|--headless] [--status]
      [--import-cookies FILE] [--export-cookies FILE] URL
"""

import argparse
import asyncio
import json
import os
import re
import sys
from pathlib import Path
from typing import Iterable, List, Optional, Tuple
from urllib.parse import urlparse

try:
    from camoufox.async_api import AsyncCamoufox
except ImportError:
    print("Error: camoufox not installed. Run:")
    print("  pip install camoufox")
    print("  python -c 'import camoufox; camoufox.install()'")
    sys.exit(1)


PROFILE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,62}$")
LOGIN_PATH_MARKERS = ("/login", "/signin", "/auth")
TITLE_MARKERS = ("login", "sign in", "sign-in", "authenticate", "sign on")
CONTENT_MARKERS = (
    "login",
    "sign in",
    "sign-in",
    "sign on",
    "authenticate",
    "authentication",
    "access denied",
    "unauthorized",
    "forbidden",
    "verify your identity",
)


def validate_profile_name(name: str) -> str:
    if not name or not PROFILE_RE.match(name):
        raise argparse.ArgumentTypeError(
            "Invalid profile name. Use 1-63 chars: letters, numbers, _ or -."
        )
    return name


def ensure_profile_dir(profile_name: str) -> Path:
    base_dir = Path.home() / ".stealth-browser" / "profiles"
    profile_dir = base_dir / profile_name
    profile_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(profile_dir, 0o700)
    return profile_dir


def chmod_file(path: Path) -> None:
    try:
        os.chmod(path, 0o600)
    except FileNotFoundError:
        return


def domain_matches(cookie_domain: str, host: str) -> bool:
    """Check if cookie domain matches host.
    
    Per RFC 6265, the leading dot is ignored for matching purposes.
    We match if host equals the domain or is a subdomain of it.
    This is intentionally permissive to handle various cookie export formats.
    """
    if not cookie_domain or not host:
        return False
    
    # Normalize to lowercase for case-insensitive comparison
    cookie_domain = cookie_domain.lower().lstrip(".")
    host = host.lower()
    
    # Exact match
    if host == cookie_domain:
        return True
    
    # Subdomain match (host ends with .domain)
    if host.endswith("." + cookie_domain):
        return True
    
    return False


def filter_cookies_for_host(cookies: Iterable[dict], host: str) -> List[dict]:
    matched = []
    for cookie in cookies:
        domain = cookie.get("domain", "")
        if domain_matches(domain, host):
            matched.append(cookie)
    return matched


def load_cookies(path: Path) -> List[dict]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError("Cookie file must be a JSON list")
    return data


def save_cookies(path: Path, cookies: List[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(cookies, handle, indent=2, sort_keys=True)
    chmod_file(path)


def extract_host(url: str) -> str:
    parsed = urlparse(url)
    return parsed.hostname or ""


def login_wall_signals(url: str, title: str, content: str) -> List[str]:
    signals = []
    lower_url = url.lower()
    if any(marker in lower_url for marker in LOGIN_PATH_MARKERS):
        signals.append("url-path")
    lower_title = title.lower()
    if any(marker in lower_title for marker in TITLE_MARKERS):
        signals.append("title")
    lower_content = content.lower()
    if any(marker in lower_content for marker in CONTENT_MARKERS):
        signals.append("content")
    return signals


async def detect_login_wall(page, response) -> Tuple[bool, List[str]]:
    signals = []
    if response is not None:
        status = response.status
        if status in (401, 403):
            signals.append(f"http-{status}")
    try:
        title = await page.title()
    except Exception:
        title = ""
    try:
        content = await page.content()
    except Exception:
        content = ""
    try:
        password_field = await page.query_selector(
            "input[type='password'], input[name='password'], "
            "input[autocomplete='current-password']"
        )
    except Exception:
        password_field = None
    if password_field is not None:
        signals.append("password-form")

    signals.extend(login_wall_signals(page.url, title, content))
    return bool(signals), signals


async def wait_for_enter(prompt: str) -> None:
    await asyncio.get_running_loop().run_in_executor(None, lambda: input(prompt))


async def run_session(
    url: str,
    profile_name: str,
    login_mode: bool,
    headless: bool,
    export_cookies: Optional[Path],
    import_cookies: Optional[Path],
    status_only: bool,
) -> int:
    profile_dir = ensure_profile_dir(profile_name)
    host = extract_host(url)
    if not host:
        print("Error: Invalid URL (missing host)")
        return 2

    print("🥷 Starting Camoufox persistent session...")
    config = {
        "headless": headless,
        "persistent_context": True,
        "user_data_dir": str(profile_dir),
    }

    async with AsyncCamoufox(**config) as context:
        if import_cookies:
            try:
                all_cookies = load_cookies(import_cookies)
            except Exception as exc:
                print(f"Error: Failed to load cookies: {exc}")
                return 2
            matched = filter_cookies_for_host(all_cookies, host)
            if matched:
                try:
                    await context.add_cookies(matched)
                    print(f"🍪 Imported {len(matched)} cookies for {host}")
                except Exception as exc:
                    print(f"Error: Failed to import cookies (invalid format?): {exc}")
                    return 2
            else:
                print(f"🍪 No cookies matched {host}")

        page = await context.new_page()
        print(f"📡 Navigating to: {url}")
        response = await page.goto(url, wait_until="domcontentloaded")
        await asyncio.sleep(2)

        login_wall, signals = await detect_login_wall(page, response)
        if login_wall:
            print(f"🔒 Login wall signals: {', '.join(signals)}")
        else:
            print("✅ No obvious login wall detected")

        if status_only:
            cookies = await context.cookies()
            matched = filter_cookies_for_host(cookies, host)
            print(f"📦 Profile: {profile_name}")
            print(f"   Stored cookies for {host}: {len(matched)}")
            return 0

        if login_mode:
            print("🧭 Login mode enabled (headed).")
            if login_wall:
                print("   Complete login in the open browser window.")
            await wait_for_enter("Press Enter to save session and exit... ")

        if export_cookies:
            cookies = await context.cookies()
            matched = filter_cookies_for_host(cookies, host)
            save_cookies(export_cookies, matched)
            print(f"🍪 Exported {len(matched)} cookies to: {export_cookies}")

    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Camoufox persistent session manager (profile-based)"
    )
    parser.add_argument("url", help="Target URL")
    parser.add_argument(
        "--profile",
        required=True,
        type=validate_profile_name,
        help="Profile name (letters, numbers, _ or -)",
    )
    parser.add_argument(
        "--login",
        action="store_true",
        help="Headed mode for manual login",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run headless using saved session",
    )
    parser.add_argument(
        "--export-cookies",
        help="Export cookies to file",
    )
    parser.add_argument(
        "--import-cookies",
        help="Import cookies from file",
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="Show session status for URL",
    )

    args = parser.parse_args()

    if args.login and args.headless:
        print("Error: --login and --headless are mutually exclusive")
        sys.exit(2)

    export_path = Path(args.export_cookies).expanduser() if args.export_cookies else None
    import_path = Path(args.import_cookies).expanduser() if args.import_cookies else None

    headless = args.headless
    if args.login:
        headless = False

    exit_code = asyncio.run(
        run_session(
            url=args.url,
            profile_name=args.profile,
            login_mode=args.login,
            headless=headless,
            export_cookies=export_path,
            import_cookies=import_path,
            status_only=args.status,
        )
    )
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
```

### scripts/curl-api.py

```python
#!/usr/bin/env python3
"""
TLS-spoofed HTTP client for API scraping.
Mimics real browser TLS fingerprints without running a browser.

Usage:
    python curl-api.py "https://api.example.com/endpoint" [options]

Options:
    --headers JSON    JSON string of headers
    --method METHOD   HTTP method (GET, POST, etc.)
    --data DATA       Request body (for POST/PUT)
    --impersonate VER Browser to impersonate (chrome120, safari17, etc.)
    --proxy URL       Proxy URL
    --output FILE     Save response to file
"""

import argparse
import json
import sys

try:
    from curl_cffi import requests
except ImportError:
    print("Error: curl_cffi not installed. Run: pip install curl_cffi")
    sys.exit(1)


# Available browser impersonations
BROWSERS = [
    "chrome99", "chrome100", "chrome101", "chrome104", "chrome107", 
    "chrome110", "chrome116", "chrome119", "chrome120", "chrome123",
    "chrome99_android", "chrome131",
    "edge99", "edge101",
    "safari15_3", "safari15_5", "safari17_0", "safari17_2_ios",
    "firefox109", "firefox117", "firefox120", "firefox133",
]


def fetch_api(url: str, headers: dict = None, method: str = "GET",
              data: str = None, impersonate: str = "chrome120",
              proxy: str = None, output: str = None):
    """Fetch API endpoint with TLS fingerprint spoofing."""
    
    print(f"🥷 curl_cffi request (impersonating {impersonate})")
    print(f"📡 {method} {url}")
    
    # Validate impersonate
    if impersonate not in BROWSERS:
        print(f"⚠️  Unknown browser '{impersonate}'. Using chrome120.")
        print(f"   Available: {', '.join(BROWSERS[:5])}...")
        impersonate = "chrome120"
    
    # Build request kwargs
    kwargs = {
        "impersonate": impersonate,
    }
    
    if headers:
        kwargs["headers"] = headers
    
    if proxy:
        kwargs["proxies"] = {"http": proxy, "https": proxy}
    
    if data:
        kwargs["data"] = data
    
    # Make request
    try:
        if method.upper() == "GET":
            response = requests.get(url, **kwargs)
        elif method.upper() == "POST":
            response = requests.post(url, **kwargs)
        elif method.upper() == "PUT":
            response = requests.put(url, **kwargs)
        elif method.upper() == "DELETE":
            response = requests.delete(url, **kwargs)
        else:
            response = requests.request(method.upper(), url, **kwargs)
    except Exception as e:
        print(f"❌ Request failed: {e}")
        sys.exit(1)
    
    print(f"📊 Status: {response.status_code}")
    print(f"📏 Response size: {len(response.content)} bytes")
    
    # Check for blocks
    if response.status_code == 403:
        print("⚠️  403 Forbidden - Try different impersonate or residential proxy")
    elif response.status_code == 503:
        print("⚠️  503 Service Unavailable - Likely anti-bot block")
    elif "Access Denied" in response.text:
        print("⚠️  Access Denied in response body")
    
    # Content type
    content_type = response.headers.get("content-type", "")
    print(f"📄 Content-Type: {content_type}")
    
    # Output
    if output:
        mode = "wb" if "octet-stream" in content_type else "w"
        content = response.content if mode == "wb" else response.text
        with open(output, mode) as f:
            f.write(content)
        print(f"💾 Saved to: {output}")
    else:
        # Pretty print JSON if applicable
        if "json" in content_type:
            try:
                data = response.json()
                print("\n📋 Response (JSON):")
                print(json.dumps(data, indent=2)[:2000])
                if len(response.text) > 2000:
                    print(f"... ({len(response.text) - 2000} more bytes)")
            except:
                print("\n📋 Response (raw):")
                print(response.text[:2000])
        else:
            print("\n📋 Response (first 500 chars):")
            print(response.text[:500])
    
    return response


def main():
    parser = argparse.ArgumentParser(description="TLS-spoofed API fetch")
    parser.add_argument("url", help="URL to fetch")
    parser.add_argument("--headers", help="JSON string of headers")
    parser.add_argument("--method", default="GET", help="HTTP method (default: GET)")
    parser.add_argument("--data", help="Request body for POST/PUT")
    parser.add_argument("--impersonate", default="chrome120", 
                        help=f"Browser to impersonate (default: chrome120)")
    parser.add_argument("--proxy", help="Proxy URL")
    parser.add_argument("--output", help="Save response to file")
    
    args = parser.parse_args()
    
    # Parse headers JSON
    headers = None
    if args.headers:
        try:
            headers = json.loads(args.headers)
        except json.JSONDecodeError:
            print(f"❌ Invalid headers JSON: {args.headers}")
            sys.exit(1)
    
    fetch_api(
        url=args.url,
        headers=headers,
        method=args.method,
        data=args.data,
        impersonate=args.impersonate,
        proxy=args.proxy,
        output=args.output
    )


if __name__ == "__main__":
    main()
```

### scripts/setup.sh

```shell
#!/bin/bash
# Setup stealth browser tools in pybox
# Usage: bash scripts/setup.sh

set -e

echo "🥷 Setting up stealth browser tools in pybox..."

# Check if distrobox is available
if ! command -v distrobox &> /dev/null; then
    echo "❌ Error: distrobox not found. Install it first."
    exit 1
fi

# Check if pybox exists
if ! distrobox list | grep -q "pybox"; then
    echo "❌ Error: pybox container not found."
    echo "   Create it with: distrobox create --name pybox --image fedora:latest"
    exit 1
fi

echo "📦 Installing Python packages..."
distrobox-enter pybox -- pip install --upgrade pip
distrobox-enter pybox -- pip install camoufox curl_cffi

echo "🦊 Installing Camoufox browser..."
distrobox-enter pybox -- python -c "import camoufox; camoufox.install()"

echo "🔧 Installing system dependencies for headed mode..."
distrobox-enter pybox -- sudo dnf install -y gtk3 libXt nss at-spi2-atk cups-libs libdrm mesa-libgbm 2>/dev/null || true

echo ""
echo "✅ Setup complete!"
echo ""
echo "Test with:"
echo "  distrobox-enter pybox -- python scripts/nodriver-fetch.py https://bot.sannysoft.com --screenshot test.png"
echo ""
echo "Or for maximum stealth:"
echo "  distrobox-enter pybox -- python scripts/camoufox-fetch.py https://nowsecure.nl --screenshot test.png"
```

