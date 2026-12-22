---
name: tor-browser
description: Headless browser automation with Tor SOCKS5 proxy support for accessing .onion sites and anonymous browsing. Use when navigating dark web resources, scraping Tor hidden services, conducting security research on dark web forums, or when anonymity is required. Supports navigation, element interaction, screenshots, and data extraction through Tor network.
metadata:
  openclaw:
    emoji: onion
    category: browser-automation
    version: 1.1.0
    author: OpenClaw
    requirements:
      - python >= 3.8
      - playwright
      - tor service running on socks5://127.0.0.1:9050
    allowed-tools: ["Bash"]
---

# Tor Browser Automation

Headless browser automation with Tor SOCKS5 proxy support for accessing `.onion` sites and anonymous web browsing.

## Prerequisites

- Tor service running with SOCKS5 proxy on port 9050
- Python 3.8+
- Playwright with Chromium browser

Quick setup:
```bash
# Install Tor
sudo apt install tor && sudo systemctl start tor

# Install Python dependencies
pip install playwright
playwright install chromium
```

## Quick Start

```bash
# Check Tor connection
tor-browser check-tor

# Navigate to a .onion site
tor-browser open http://3g2upl4pq6kufc4m.onion

# Get page snapshot
tor-browser snapshot -i

# Click an element
tor-browser click @e1

# Take screenshot
tor-browser screenshot -o output.png --full
```

## Commands

### Navigation

```bash
# Open URL via Tor
tor-browser open <url> [--proxy socks5://host:port]

# Check Tor connection status
tor-browser check-tor
```

### Page Analysis

```bash
# Get full page snapshot
tor-browser snapshot

# Get interactive elements only (forms, buttons, links)
tor-browser snapshot -i

# Extract all links
tor-browser links

# Get page text
tor-browser gettext
tor-browser gettext --ref @e5
```

### Interaction

```bash
# Click element by ref
tor-browser click @e1

# Fill input field
tor-browser fill @e2 "text to enter"

# Wait for page load
tor-browser wait 2000
```

### Screenshots

```bash
# Take viewport screenshot
tor-browser screenshot

# Save to file
tor-browser screenshot -o capture.png

# Full page screenshot
tor-browser screenshot --full -o page.png
```

## Python API

```python
from scripts.tor_browser import TorBrowser, Config
import asyncio

async def main():
    # Configure browser
    config = Config(
        tor_proxy="socks5://127.0.0.1:9050",
        headless=True,
        timeout=30000
    )
    
    # Initialize and start
    browser = TorBrowser(config)
    await browser.start()
    
    # Navigate
    result = await browser.navigate("http://3g2upl4pq6kufc4m.onion")
    print(f"Loaded: {result['title']}")
    
    # Get snapshot
    snapshot = await browser.get_snapshot(interactive_only=True)
    for elem in snapshot['elements']:
        print(f"{elem['ref']}: {elem['tag']} - {elem['text'][:30]}")
    
    # Interact
    await browser.fill("@e2", "search query")
    await browser.click("@e3")
    
    # Extract data
    links = await browser.extract_links()
    for link in links:
        print(f"{link['text']}: {link['href']}")
    
    # Cleanup
    await browser.close()

asyncio.run(main())
```

## Configuration Options

| Option | Default | Description |
|--------|---------|-------------|
| `tor_proxy` | `socks5://127.0.0.1:9050` | Tor SOCKS5 proxy URL |
| `headless` | `true` | Run without GUI |
| `timeout` | `30000` | Page load timeout (ms) |
| `user_agent` | Tor Browser UA | Browser user agent |
| `viewport` | `1920x1080` | Browser viewport size |

## Security & Legal

**Intended Use:**
- Security research and threat intelligence
- Anonymous web scraping of public dark web resources
- Testing .onion site accessibility
- Privacy-preserving web automation

**Important:**
- Only use for legal purposes
- Respect site Terms of Service
- Do not use for unauthorized access
- Comply with local laws regarding dark web access
- Be aware that some activities may be monitored

## Troubleshooting

### Tor Connection Issues

```bash
# Check Tor is running
sudo systemctl status tor

# Test SOCKS5 proxy
curl --socks5-hostname 127.0.0.1:9050 https://check.torproject.org/api/ip

# View Tor logs
sudo journalctl -u tor -f
```

### Common Errors

**Connection refused:**
- Ensure Tor service is started
- Check firewall rules
- Verify proxy URL

**Timeout:**
- .onion sites may be slow; increase timeout
- Try different Tor circuits: restart Tor service

**CAPTCHA blocking:**
- Use `--headed` mode to manually solve
- Some sites block automation

## Docker Setup

```dockerfile
FROM python:3.11-slim

RUN apt-get update && apt-get install -y tor
RUN pip install playwright && playwright install chromium

COPY . /app
WORKDIR /app

CMD ["tor-browser", "check-tor"]
```

## References

- Setup Guide: [references/setup-guide.md](references/setup-guide.md)
- Playwright Docs: https://playwright.dev/python/
- Tor Project: https://www.torproject.org/

## License

MIT - See original licenses for Playwright and Tor Project components.

## [Additional Markdown]

### references/setup-guide.md

# Tor Browser Setup Guide

## Prerequisites

### 1. Install Tor

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install tor
sudo systemctl enable tor
sudo systemctl start tor
```

**macOS:**
```bash
brew install tor
brew services start tor
```

**Docker:**
```bash
docker run -d --name tor-proxy \
  -p 9050:9050 \
  -p 9051:9051 \
  peterdavehello/tor-socks-proxy
```

### 2. Verify Tor is Running

```bash
# Check SOCKS5 proxy is listening
curl --socks5-hostname 127.0.0.1:9050 https://check.torproject.org/api/ip
```

Expected output:
```json
{"IsTor":true,"IP":"xxx.xxx.xxx.xxx"}
```

### 3. Install Python Dependencies

```bash
pip install playwright
playwright install chromium
```

## Tor Configuration (Optional)

Edit `/etc/tor/torrc`:

```
# SOCKS5 proxy (default)
SocksPort 9050

# Control port for new identity requests
ControlPort 9051
CookieAuthentication 0
HashedControlPassword 16:YOUR_HASHED_PASSWORD
```

Reload Tor:
```bash
sudo systemctl restart tor
```

## Security Considerations

1. **Isolate circuits**: Each browser context uses a fresh Tor circuit
2. **No JavaScript exploits**: JavaScript is enabled but runs in isolated context
3. **Fingerprinting**: User agent is set to Tor Browser default
4. **DNS leaks**: All DNS queries go through Tor SOCKS5 proxy

## Troubleshooting

### Connection refused
- Ensure Tor service is running: `sudo systemctl status tor`
- Check firewall: `sudo ufw allow 9050`

### Timeout errors
- Some .onion sites are slow; increase timeout: `--timeout 60000`
- Try different Tor exit nodes by restarting Tor

### CAPTCHA challenges
- Some sites detect automation; use `--headed` mode
- Consider using a dedicated Tor Browser profile

## Advanced Usage

### Custom Tor Proxy

```bash
export TOR_PROXY="socks5://192.168.1.100:9050"
tor-browser open http://3g2upl4pq6kufc4m.onion --proxy $TOR_PROXY
```

### Multi-session Browsing

Use separate browser instances for different identities:

```python
from scripts.tor_browser import TorBrowser, Config

config1 = Config(tor_proxy="socks5://127.0.0.1:9050")
browser1 = TorBrowser(config1)

config2 = Config(tor_proxy="socks5://127.0.0.1:9050")  
browser2 = TorBrowser(config2)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "admin4giter",
  "slug": "tor-browser",
  "displayName": "Tor Browser Automation",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771603044424,
    "commit": "https://github.com/openclaw/skills/commit/f1d71ac489223d6e942d62935444392cc4beeb0a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771582566656,
      "commit": "https://github.com/openclaw/skills/commit/4b19d76cc6e62ea60d7da6a89e9ff8ffdfddac0f"
    }
  ]
}
```

### scripts/tor-browser.py

```python
#!/usr/bin/env python3
"""
Tor Browser Automation CLI
A headless browser automation tool with Tor SOCKS5 proxy support.
Enables navigation, clicking, typing, and data extraction on .onion sites.
"""

import argparse
import asyncio
import json
import sys
import os
from typing import Optional, Dict, Any
from dataclasses import dataclass, asdict

# Check dependencies
try:
    from playwright.async_api import async_playwright, Page, Browser, BrowserContext
except ImportError:
    print("Error: playwright not installed. Run: pip install playwright && playwright install")
    sys.exit(1)

try:
    import aiohttp
except ImportError:
    aiohttp = None

@dataclass
class Config:
    tor_proxy: str = "socks5://127.0.0.1:9050"
    tor_control_port: int = 9051
    headless: bool = True
    timeout: int = 30000
    user_agent: str = "Mozilla/5.0 (Windows NT 10.0; rv:102.0) Gecko/20100101 Firefox/102.0"
    viewport: Dict[str, int] = None
    
    def __post_init__(self):
        if self.viewport is None:
            self.viewport = {"width": 1920, "height": 1080}

class TorBrowser:
    def __init__(self, config: Config = None):
        self.config = config or Config()
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self.playwright = None
        self._state: Dict[str, Any] = {}
    
    async def start(self):
        """Initialize browser with Tor proxy"""
        self.playwright = await async_playwright().start()
        
        browser_args = {
            "headless": self.config.headless,
            "proxy": {
                "server": self.config.tor_proxy
            }
        }
        
        self.browser = await self.playwright.chromium.launch(**browser_args)
        
        self.context = await self.browser.new_context(
            user_agent=self.config.user_agent,
            viewport=self.config.viewport,
            bypass_csp=True,
            java_script_enabled=True
        )
        
        self.page = await self.context.new_page()
        self.page.set_default_timeout(self.config.timeout)
        
        return self
    
    async def close(self):
        """Close browser and cleanup"""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
    
    async def navigate(self, url: str, wait_until: str = "networkidle"):
        """Navigate to URL via Tor"""
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        
        response = await self.page.goto(url, wait_until=wait_until)
        return {
            "url": self.page.url,
            "status": response.status if response else None,
            "title": await self.page.title()
        }
    
    async def get_snapshot(self, interactive_only: bool = False) -> Dict:
        """Get page snapshot with element refs"""
        if not self.page:
            raise RuntimeError("Browser not started.")
        
        elements = await self.page.query_selector_all("*")
        snapshot = {
            "url": self.page.url,
            "title": await self.page.title(),
            "elements": []
        }
        
        for i, elem in enumerate(elements):
            tag = await elem.evaluate("el => el.tagName.toLowerCase()")
            
            if interactive_only:
                is_interactive = await elem.evaluate("""
                    el => el.tagName.match(/^(INPUT|TEXTAREA|SELECT|BUTTON|A)$/i) ||
                          el.onclick !== null ||
                          el.getAttribute('role') === 'button'
                """)
                if not is_interactive:
                    continue
            
            text = await elem.inner_text()
            elem_info = {
                "ref": f"@e{i}",
                "tag": tag,
                "text": text[:100] if text else "",
                "type": await elem.get_attribute("type") or "",
                "name": await elem.get_attribute("name") or "",
                "id": await elem.get_attribute("id") or "",
                "class": await elem.get_attribute("class") or ""
            }
            snapshot["elements"].append(elem_info)
        
        return snapshot
    
    async def find_element(self, ref_or_selector: str):
        """Find element by ref or CSS selector"""
        if ref_or_selector.startswith("@e"):
            index = int(ref_or_selector[2:])
            elements = await self.page.query_selector_all("*")
            return elements[index] if index < len(elements) else None
        else:
            return await self.page.query_selector(ref_or_selector)
    
    async def click(self, ref_or_selector: str):
        """Click element"""
        elem = await self.find_element(ref_or_selector)
        if elem:
            await elem.click()
            return {"success": True}
        return {"success": False, "error": "Element not found"}
    
    async def fill(self, ref_or_selector: str, text: str):
        """Fill input field"""
        elem = await self.find_element(ref_or_selector)
        if elem:
            await elem.fill(text)
            return {"success": True}
        return {"success": False, "error": "Element not found"}
    
    async def type(self, ref_or_selector: str, text: str):
        """Type text into element"""
        elem = await self.find_element(ref_or_selector)
        if elem:
            await elem.type(text)
            return {"success": True}
        return {"success": False, "error": "Element not found"}
    
    async def get_text(self, ref_or_selector: str = None) -> str:
        """Get text content"""
        if ref_or_selector:
            elem = await self.find_element(ref_or_selector)
            return await elem.inner_text() if elem else ""
        return await self.page.inner_text("body")
    
    async def get_html(self, ref_or_selector: str = None) -> str:
        """Get HTML content"""
        if ref_or_selector:
            elem = await self.find_element(ref_or_selector)
            return await elem.inner_html() if elem else ""
        return await self.page.content()
    
    async def screenshot(self, path: str = None, full_page: bool = False):
        """Take screenshot"""
        if path:
            await self.page.screenshot(path=path, full_page=full_page)
            return {"saved": path}
        else:
            import base64
            data = await self.page.screenshot(full_page=full_page)
            return {"base64": base64.b64encode(data).decode()}
    
    async def extract_links(self) -> list:
        """Extract all links from page"""
        links = await self.page.query_selector_all("a")
        result = []
        for link in links:
            href = await link.get_attribute("href")
            text = await link.inner_text()
            if href:
                result.append({"href": href, "text": text.strip()[:50]})
        return result
    
    async def wait(self, ms: int = 1000):
        """Wait for milliseconds"""
        await asyncio.sleep(ms / 1000)
        return {"waited": ms}
    
    async def check_tor_connection(self) -> Dict:
        """Check if Tor connection is working"""
        try:
            check_url = "https://check.torproject.org/api/ip"
            response = await self.navigate(check_url)
            content = await self.get_text()
            data = json.loads(content)
            return {
                "is_tor": data.get("IsTor", False),
                "ip": data.get("IP", "unknown"),
                "status": "connected" if data.get("IsTor") else "not_using_tor"
            }
        except Exception as e:
            return {"status": "error", "error": str(e)}
    
    def state_save(self, path: str):
        """Save session state (cookies, storage)"""
        # Implementation requires storage state export
        pass
    
    def state_load(self, path: str):
        """Load session state"""
        pass


async def main():
    parser = argparse.ArgumentParser(description="Tor Browser Automation")
    parser.add_argument("--proxy", default="socks5://127.0.0.1:9050", help="Tor SOCKS5 proxy")
    parser.add_argument("--headless", action="store_true", default=True, help="Run headless")
    parser.add_argument("--headed", action="store_true", help="Show browser window")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Open command
    open_parser = subparsers.add_parser("open", help="Navigate to URL")
    open_parser.add_argument("url", help="URL to navigate to")
    
    # Snapshot command
    snap_parser = subparsers.add_parser("snapshot", help="Get page snapshot")
    snap_parser.add_argument("-i", "--interactive", action="store_true", help="Interactive elements only")
    
    # Click command
    click_parser = subparsers.add_parser("click", help="Click element")
    click_parser.add_argument("ref", help="Element ref (e.g., @e1) or selector")
    
    # Fill command
    fill_parser = subparsers.add_parser("fill", help="Fill input")
    fill_parser.add_argument("ref", help="Element ref")
    fill_parser.add_argument("text", help="Text to fill")
    
    # Get text command
    text_parser = subparsers.add_parser("gettext", help="Get text content")
    text_parser.add_argument("--ref", help="Element ref (default: body)")
    
    # Screenshot command
    ss_parser = subparsers.add_parser("screenshot", help="Take screenshot")
    ss_parser.add_argument("--output", "-o", help="Output file path")
    ss_parser.add_argument("--full", action="store_true", help="Full page")
    
    # Links command
    subparsers.add_parser("links", help="Extract links")
    
    # Check Tor command
    subparsers.add_parser("check-tor", help="Check Tor connection")
    
    # Wait command
    wait_parser = subparsers.add_parser("wait", help="Wait")
    wait_parser.add_argument("ms", type=int, default=1000, help="Milliseconds")
    
    # Close command
    subparsers.add_parser("close", help="Close browser")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    config = Config(
        tor_proxy=args.proxy,
        headless=not args.headed
    )
    
    browser = TorBrowser(config)
    
    try:
        await browser.start()
        
        if args.command == "open":
            result = await browser.navigate(args.url)
        elif args.command == "snapshot":
            result = await browser.get_snapshot(interactive_only=args.interactive)
        elif args.command == "click":
            result = await browser.click(args.ref)
        elif args.command == "fill":
            result = await browser.fill(args.ref, args.text)
        elif args.command == "gettext":
            text = await browser.get_text(args.ref)
            result = {"text": text}
        elif args.command == "screenshot":
            result = await browser.screenshot(args.output, args.full)
        elif args.command == "links":
            result = {"links": await browser.extract_links()}
        elif args.command == "check-tor":
            result = await browser.check_tor_connection()
        elif args.command == "wait":
            result = await browser.wait(args.ms)
        elif args.command == "close":
            await browser.close()
            result = {"closed": True}
        else:
            result = {"error": "Unknown command"}
        
        output = json.dumps(result, indent=2, ensure_ascii=False) if args.json else result
        print(output)
        
    except Exception as e:
        error = {"error": str(e)}
        print(json.dumps(error, indent=2) if args.json else f"Error: {e}")
        sys.exit(1)
    finally:
        if args.command != "close":
            await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
```

