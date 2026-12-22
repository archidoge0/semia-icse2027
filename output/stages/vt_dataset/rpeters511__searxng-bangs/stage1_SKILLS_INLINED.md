---
name: searxng-bangs
description: Privacy-respecting web search via SearXNG with DuckDuckGo-style bangs support. Use for web searches when you need to find information online. SearXNG protects privacy by randomizing browser fingerprints, masking IP addresses, and blocking cookies/referrers. Supports 250+ search engines, multiple categories (general, news, images, videos, science), and DuckDuckGo-style bangs for direct engine searches (!w for Wikipedia, !yt for YouTube, !gh for GitHub, !r for Reddit, etc.). Aggregates results from multiple engines simultaneously. Prefer this over external search APIs for privacy-sensitive queries or high-volume searches.
---

# SearXNG Search

Privacy-respecting metasearch engine that anonymizes searches and aggregates results from 250+ engines.

## Quick Start

Search the web using the bundled script:

```bash
python3 scripts/search.py "your query"
```

Returns JSON with titles, URLs, and content snippets.

## Common Workflows

### Basic Web Search

```bash
python3 scripts/search.py "OpenClaw AI agent" --num 5
```

### News Search

```bash
python3 scripts/search.py "latest tech news" --categories news
```

### Localized Search

```bash
python3 scripts/search.py "Python Tutorial" --lang de
```

### Multi-Category Search

```bash
python3 scripts/search.py "machine learning" --categories general,science --num 10
```

### Bang Searches (Direct Engine)

```bash
# Wikipedia
python3 scripts/search.py "Albert Einstein" --bang w

# YouTube
python3 scripts/search.py "python tutorial" --bang yt

# GitHub
python3 scripts/search.py "openclaw" --bang gh

# Reddit
python3 scripts/search.py "best laptop 2026" --bang r
```

Bangs are more granular than categories and search directly on specific engines.

## Privacy Features

SearXNG protects your privacy through multiple layers:

1. **Randomized Browser Fingerprints** - Generates a new fake browser profile for each search query (version, OS, screen resolution, language)
2. **IP Masking** - Search engines see the SearXNG instance IP, not yours
3. **No Cookies** - Never forwards cookies to external search engines
4. **No Referrer** - Target websites don't see which search engine referred you
5. **Optional Tor/Proxy** - Can route all queries through Tor for additional anonymity

**Result:** Search engines cannot build a profile about you.

## When to Use

**Prefer SearXNG for:**
- Privacy-sensitive searches (no tracking, no profiling)
- High-volume searches (no rate limits)
- When self-hosted infrastructure is available
- Multi-engine result aggregation (250+ engines)
- Ad-free results

**Prefer Brave API (`web_search` tool) for:**
- Faster response times
- Structured data requirements
- When external APIs are acceptable

## Processing Results

The script returns clean JSON that's easy to parse and present:

```python
import json
import subprocess

result = subprocess.run(
    ['python3', 'scripts/search.py', 'query', '--num', '5'],
    capture_output=True,
    text=True
)

data = json.loads(result.stdout)
for item in data['results']:
    print(f"Title: {item['title']}")
    print(f"URL: {item['url']}")
    print(f"Snippet: {item['content']}")
    print()
```

## Advanced Options

See `references/api.md` for:
- All available categories
- Engine-specific searches
- Language codes
- Error handling
- Comparison with Brave Search API

## Configuration

### SearXNG Instance

By default, the script uses `http://127.0.0.1:8080`. Configure via environment variable:

```bash
export SEARXNG_URL=http://your-searxng-instance.com
python3 scripts/search.py "query"
```

**Options:**
- Self-hosted instance (recommended for privacy)
- Public instances: https://searx.space (community-run servers)

### Using Public Instances

If you don't run your own SearXNG:

```bash
# Example with public instance
export SEARXNG_URL=https://searx.be
python3 scripts/search.py "query"
```

**Note:** Public instances may have rate limits or be slower than self-hosted.

## Technical Details

- **Default URL:** `http://127.0.0.1:8080` (override with `SEARXNG_URL`)
- **Method:** HTML parsing (JSON API often disabled for CSRF protection)
- **Parser:** Custom HTMLParser in `scripts/search.py`
- **Timeout:** 15 seconds
- **Result Format:** Clean JSON with title, URL, content

## [Additional Markdown]

### CLAWHUB.md

# SearXNG Bangs - Privacy-First Search with Shortcuts

**Tagline:** Privacy-respecting web search with DuckDuckGo-style bangs support

## Why This Skill?

### The Problem
- 90% of search traffic goes through Google (5% Bing)
- Search engines track users via browser fingerprints (OS, version, screen size, language, fonts)
- Personal data is collected, profiled, and used for ad targeting

### The Solution: SearXNG
This skill uses **SearXNG**, a privacy-respecting metasearch engine that:
- 🎭 **Randomizes browser fingerprints** with each query
- 🔒 **Masks your IP address** (search engines see SearXNG's IP, not yours)
- 🚫 **Blocks cookies and referrers** from reaching search engines
- 📊 **Aggregates 250+ search engines** simultaneously
- 🧹 **Delivers ad-free results**

### Unique Feature: Bangs Support 🎯

Search directly on specific engines with DuckDuckGo-style shortcuts:
- `!w` - Wikipedia
- `!yt` - YouTube
- `!gh` - GitHub
- `!r` - Reddit
- `!so` - Stack Overflow
- `!a` - Amazon
- ...and many more

**Example:** "Search for Python tutorial on YouTube" → uses `!yt` bang for direct YouTube search

## Key Features

✅ **Privacy Protection**
- Randomized browser fingerprints per query
- IP address masking
- No cookie/referrer forwarding
- Based on research from heise.de (German tech publication)

✅ **Bangs for Direct Engine Search**
- DuckDuckGo-style shortcuts
- More granular than categories
- Full bang list in documentation

✅ **250+ Search Engines**
- Web: Google, Bing, DuckDuckGo, Qwant, Brave, Startpage
- News: Google News, Reuters, Tagesschau
- Videos: YouTube, Vimeo, Dailymotion
- Science: Google Scholar, arXiv, PubMed
- And many more

✅ **Multi-Category Search**
- General, News, Images, Videos, Music, Files, Science

✅ **Clean JSON Output**
- Easy to parse and present
- Title, URL, content snippet

✅ **No API Keys Required**
- Free and unlimited searches
- No rate limits

## Requirements

- Python 3.6+ (stdlib only, no dependencies)
- SearXNG instance (self-hosted or public)

## Installation

1. Install SearXNG:
   ```bash
   docker run -d -p 8080:8080 searxng/searxng
   ```

2. Install skill:
   ```bash
   cp -r searxng-bangs /app/skills/
   ```

3. Configure (optional):
   ```bash
   export SEARXNG_URL=http://your-instance:port
   ```

## Usage Examples

```bash
# Basic search
python3 scripts/search.py "OpenClaw AI"

# Wikipedia bang
python3 scripts/search.py "Albert Einstein" --bang w

# YouTube bang
python3 scripts/search.py "Python tutorial" --bang yt

# GitHub bang
python3 scripts/search.py "openclaw" --bang gh

# News category
python3 scripts/search.py "tech news" --categories news

# German search
python3 scripts/search.py "Python Tutorial" --lang de
```

## Documentation

- **SKILL.md** - Agent instructions and workflows
- **references/api.md** - Complete API reference with bang list
- **INSTALL.md** - Installation guide with Docker setup

## Privacy Benefits

**Self-hosting SearXNG provides:**
- Complete control over search data
- Shared household anonymity (multiple users = harder to profile)
- Optional Tor/Proxy routing for additional anonymity
- No trust required in external instance operators

## Credits

Based on privacy research from heise.de article: "Websuche ohne US-Datenkraken: So hosten Sie Ihren eigenen Suchdienst per Raspi"

## License

Public domain / CC0 - Use freely!

---

**Built for OpenClaw** | Privacy-first search with shortcuts

### INSTALL.md

# SearXNG Bangs Skill Installation

## Prerequisites

You need either:
1. **Self-hosted SearXNG** instance (recommended for privacy & anonymity)
2. **Public SearXNG** instance (see https://searx.space for list)

### Why Self-Host?

**Privacy benefits:**
- Complete control over your search data
- No need to trust external instance operators
- Shared household anonymity (multiple users = harder to profile individuals)
- Optional Tor/Proxy routing for additional anonymity

**Installation time:** ~5-10 minutes with Docker

### Quick Docker Setup

If you don't have SearXNG yet:

**Simple (one-liner):**
```bash
docker run -d -p 8080:8080 --name searxng searxng/searxng
```

**Persistent config (recommended):**
```bash
mkdir -p ~/docker/searxng/{config,data}
cd ~/docker/searxng
nano docker-compose.yml
```

**docker-compose.yml:**
```yaml
services:
  searxng:
    image: searxng/searxng:latest
    container_name: searxng
    restart: unless-stopped
    ports:
      - "8080:8080"
    volumes:
      - ./config:/etc/searxng
      - ./data:/var/cache/searxng
```

Then run:
```bash
docker compose up -d
```

SearXNG is now available at `http://localhost:8080`

**More details:** https://docs.searxng.org/admin/installation.html

## Installation

Copy this skill directory to your OpenClaw skills folder:

```bash
# On the host:
sudo cp -r /path/to/searxng-bangs /app/skills/

# Or if OpenClaw is running in Docker:
docker cp searxng-bangs/ <container-name>:/app/skills/
```

## Verify Installation

After copying, restart OpenClaw or reload skills. The skill should appear in the available skills list.

Test the skill by asking:
- "Search the web for OpenClaw"
- "Find information about Python tutorials"
- "What's the latest news on AI?"

## Configuration

The skill defaults to `http://127.0.0.1:8080`.

### Option 1: Environment Variable (Recommended)

Set `SEARXNG_URL` in your OpenClaw environment:

```bash
export SEARXNG_URL=http://172.20.0.1:8086  # Docker gateway
# or
export SEARXNG_URL=https://searx.be        # Public instance
```

Add to OpenClaw config or `.bashrc` for persistence.

### Option 2: Edit Script

Alternatively, edit `scripts/search.py` and change the default:

```python
SEARXNG_URL = os.environ.get('SEARXNG_URL', 'http://YOUR_URL_HERE')
```

### Alternative: Public Instance

If you prefer not to self-host, you can use a public SearXNG instance from https://searx.space:

```bash
export SEARXNG_URL=https://public-instance-url
```

**Note:** Self-hosting is recommended for privacy and reliability. Public instances may have rate limits.

## Testing

Test the search script directly:

```bash
cd /app/skills/searxng-bangs
python3 scripts/search.py "test query" --num 3
```

Expected output: JSON with search results.

**Test with bangs (key feature!):**

```bash
python3 scripts/search.py "OpenClaw" --bang w  # Wikipedia
python3 scripts/search.py "cat videos" --bang yt  # YouTube
python3 scripts/search.py "python package" --bang gh  # GitHub
python3 scripts/search.py "laptop 2026" --bang r  # Reddit
```

## Advanced Configuration

### Enable/Disable Search Engines

Edit `~/docker/searxng/config/settings.yml` to control which engines are available:

**Enable an engine globally:**
```yaml
- name: qwant
  engine: qwant
  shortcut: qw
  disabled: false  # Change true to false
```

**Disable/hide an engine:**
```yaml
# - name: google
#   engine: google
#   shortcut: go
```

After changes, restart SearXNG:
```bash
docker compose down && docker compose up -d
```

### Tor/Proxy Routing (Extra Anonymity)

Configure SearXNG to route all searches through Tor:

1. Edit `settings.yml`
2. Add Tor proxy configuration
3. All search queries will use Tor network

**Details:** See SearXNG docs for Tor/Proxy setup

### Available Engines

SearXNG supports 250+ search engines across categories:
- **General:** Google, Bing, DuckDuckGo, Qwant, Brave, Startpage
- **News:** Google News, Reuters, Tagesschau (German)
- **Images:** Google Images, Bing Images, Flickr
- **Videos:** YouTube, Vimeo, Dailymotion
- **Science:** Google Scholar, arXiv, PubMed
- **Files:** Internet Archive, GitHub
- **IT:** Stack Overflow, GitHub, Hugging Face

## Troubleshooting

**Connection errors:**
- Verify SearXNG is running: `curl http://127.0.0.1:8080/`
- Check Docker: `docker ps | grep searxng`
- Check Docker network if running in containers

**No results:**
- SearXNG may be slow on first search (engine startup)
- Try a simpler query
- Check SearXNG logs: `docker logs searxng`

**JSON API blocked:**
- Normal! The script uses HTML parsing instead
- JSON API is disabled by default for CSRF protection

**Slow searches:**
- Disable unused engines in `settings.yml`
- Reduce number of concurrent engines
- Consider self-hosting on faster hardware

### README.md

# SearXNG Bangs Skill

Privacy-first web search with DuckDuckGo-style bangs for OpenClaw.

## Features

- 🛡️ **Privacy-First** - Randomized browser fingerprints, IP masking, no tracking
- 🎯 **Bangs Support** - DuckDuckGo-style shortcuts (!w, !yt, !gh, !r, etc.)
- 📊 **250+ Engines** - Aggregates results from multiple search engines
- 🗂️ **Multi-Category** - Search general, news, images, videos, science
- 🚫 **Ad-Free** - Pure search results without advertising
- 🔓 **No API Keys** - Free and unlimited

## Quick Start

1. **Install SearXNG**
   ```bash
   docker run -d -p 8080:8080 searxng/searxng
   ```

2. **Install Skill**
   ```bash
   # Copy to OpenClaw skills directory
   cp -r searxng-bangs /app/skills/
   ```

3. **Configure** (if not using default localhost:8080)
   ```bash
   export SEARXNG_URL=http://your-instance:port
   ```

4. **Use**
   - "Search the web for OpenClaw"
   - "Find Python tutorials on Wikipedia" (uses `!w` bang)
   - "Search GitHub for openclaw" (uses `!gh` bang)
   - "What's the latest news on AI?"

## Examples

```bash
# Basic search
python3 scripts/search.py "OpenClaw AI"

# Bang search (Wikipedia)
python3 scripts/search.py "Albert Einstein" --bang w

# News search
python3 scripts/search.py "tech news" --categories news

# German search
python3 scripts/search.py "Python Tutorial" --lang de
```

## Why SearXNG?

### The Privacy Problem

In Germany, 90% of search traffic goes through Google, 5% through Bing. These services track users extensively using browser fingerprints – a unique combination of browser version, OS, screen resolution, language preferences, and more.

**What SearXNG does differently:**
- 🎭 **Randomized Fingerprints** - Generates a random browser profile for each query
- 🚫 **No Cookies** - Never sends cookies to external search engines
- 🔒 **IP Masking** - Uses SearXNG instance IP, not user IP
- 📊 **Result Aggregation** - Queries 250+ search engines simultaneously
- 🧹 **No Ads** - Pure results without advertising ballast

### Self-Hosting Benefits

When you run your own SearXNG instance:
- ✅ Complete control over your data
- ✅ Shared household anonymity (multiple users = more privacy)
- ✅ No rate limits or API restrictions
- ✅ Optional Tor/Proxy routing for extra anonymity

### vs. Brave Search API

- No API keys or rate limits
- Self-hosted (complete privacy)
- Aggregates multiple engines (Google, Bing, DDG, Qwant, etc.)
- DuckDuckGo-style bangs

### vs. Google Directly

- Privacy-respecting (no tracking, no profiling)
- No API restrictions
- Open source
- Ad-free results

## Documentation

- **SKILL.md** - Workflows and usage patterns
- **references/api.md** - Complete API reference, bangs list
- **INSTALL.md** - Installation and configuration guide

## Requirements

- Python 3.6+
- SearXNG instance (self-hosted or public)
- No additional dependencies (uses stdlib only)

## Using a Different Instance

If your SearXNG runs on a different URL:

```bash
export SEARXNG_URL=http://your-instance:port
```

Public instances are available at https://searx.space if you prefer not to self-host.

## Contributing

Suggestions and improvements welcome! This skill was built for the OpenClaw community.

## License

Public domain / CC0 - Use freely!

---

**Built for OpenClaw** | https://openclaw.ai

### references/api.md

# SearXNG API Reference

## Overview

SearXNG is a privacy-respecting metasearch engine that aggregates results from 250+ search engines while protecting user privacy.

**Default URL:** `http://127.0.0.1:8080` (customizable via `SEARXNG_URL` environment variable)

**Public instances:** Available at https://searx.space (list of public SearXNG servers)

### Privacy Protection

SearXNG protects users through:
- **Randomized browser fingerprints** per query (fake version, OS, resolution, language)
- **IP masking** (search engines see SearXNG IP, not user IP)
- **No cookie forwarding** to external engines
- **No referrer information** to target websites
- **Optional Tor/Proxy routing** for additional anonymity

This prevents search engines from building user profiles or tracking behavior across searches.

## Using the Search Script

The bundled `scripts/search.py` handles HTML parsing and returns clean JSON results.

### Basic Usage

```bash
python3 scripts/search.py "query"
```

### Options

```bash
--categories CATS    # Categories to search (general, images, news, videos, music, files, science)
--engines ENGS       # Specific engines to use (comma-separated)
--lang LANG          # Language code (en, de, fr, etc.)
--num N              # Number of results to return (default: 10)
--bang BANG          # DuckDuckGo-style bang for direct engine search (!g, !w, !yt, etc.)
```

### Environment Variables

```bash
SEARXNG_URL          # SearXNG instance URL (default: http://127.0.0.1:8080)
```

### Examples

```bash
# Basic search
python3 scripts/search.py "OpenClaw AI"

# News search
python3 scripts/search.py "latest tech news" --categories news --num 5

# German search
python3 scripts/search.py "Python Tutorial" --lang de

# Multiple categories
python3 scripts/search.py "machine learning" --categories general,science

# Bang search (Wikipedia)
python3 scripts/search.py "Albert Einstein" --bang w

# Bang search (YouTube)
python3 scripts/search.py "python tutorial" --bang yt

# Bang search (GitHub)
python3 scripts/search.py "openclaw" --bang gh

# Use custom SearXNG instance
SEARXNG_URL=https://searx.example.com python3 scripts/search.py "query"
```

## Output Format

```json
{
  "query": "OpenClaw",
  "number_of_results": 3,
  "results": [
    {
      "url": "https://example.com",
      "title": "Page Title",
      "content": "Snippet of page content..."
    }
  ]
}
```

## Categories

- `general` - Web search (default)
- `news` - News articles
- `images` - Image search
- `videos` - Video search
- `music` - Music search
- `files` - File search
- `science` - Scientific papers
- `social media` - Social media posts

## Bangs

Bangs are shortcuts to search directly on specific engines (DuckDuckGo-style). Prepend `!` to the bang code.

**Popular bangs:**
- `!g` - Google
- `!w` - Wikipedia
- `!yt` - YouTube
- `!gh` - GitHub
- `!r` - Reddit
- `!a` - Amazon
- `!so` - Stack Overflow
- `!ddg` - DuckDuckGo

**Usage:**
```bash
python3 scripts/search.py "query" --bang w
# or
python3 scripts/search.py "!w query"  # Bang in query works too
```

Full list of bangs: https://duckduckgo.com/bang

## Error Handling

Errors are returned in JSON format:

```json
{
  "error": "Connection error: ...",
  "query": "..."
}
```

## The Problem with Traditional Search

**Search market in Germany (and globally):**
- 90% Google
- 5% Bing
- 5% Others

**Privacy issues:**
- Browser fingerprints (version, OS, screen size, language, fonts, etc.)
- Combined into unique user IDs
- Tracked across searches and websites
- Used for profiling and ad targeting

**What Google openly collects:**
- "Terms you search for"
- "Videos you watch"
- "Content and ads you view and interact with"

## vs. Brave Search API

**SearXNG advantages:**
- ✅ Self-hosted (no external API calls)
- ✅ Privacy-respecting (randomized fingerprints, IP masking)
- ✅ Aggregates 250+ engines simultaneously
- ✅ No API keys required
- ✅ Free (no rate limits)
- ✅ Ad-free results
- ✅ Optional Tor/Proxy routing

**Brave API advantages:**
- ✅ JSON API (cleaner)
- ✅ More structured data
- ✅ Faster response times

**When to use SearXNG:**
- Privacy-sensitive searches
- High-volume searches (no API limits)
- When self-hosted infrastructure is available
- When ad-free results are important

**When to use Brave API:**
- When speed is critical
- When structured data is important
- When external API calls are acceptable


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rpeters511",
  "slug": "searxng-bangs",
  "displayName": "Privacy-first web search with DuckDuckGo-style bangs (!w, !yt, !gh)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770147036414,
    "commit": "https://github.com/clawdbot/skills/commit/ace79a55109c8c749de77c40965a0aa34f142673"
  },
  "history": []
}
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
SearXNG Search Script
Performs web searches via self-hosted or public SearXNG instance
"""

import sys
import json
import urllib.request
import urllib.parse
import urllib.error
import os
from html.parser import HTMLParser

# Default to localhost, override with SEARXNG_URL environment variable
SEARXNG_URL = os.environ.get('SEARXNG_URL', 'http://127.0.0.1:8080')

class SearXNGParser(HTMLParser):
    """Parse SearXNG HTML results"""
    def __init__(self):
        super().__init__()
        self.results = []
        self.current_result = {}
        self.in_article = False
        self.in_h3 = False
        self.in_h3_link = False
        self.in_content = False
        self.capture_text = []
        
    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        
        # Start of result
        if tag == 'article' and 'result' in attrs_dict.get('class', ''):
            self.in_article = True
            self.current_result = {}
        
        # Title container
        elif self.in_article and tag == 'h3':
            self.in_h3 = True
        
        # Title link
        elif self.in_h3 and tag == 'a':
            self.in_h3_link = True
            self.current_result['url'] = attrs_dict.get('href', '')
            self.capture_text = []
        
        # Content paragraph
        elif self.in_article and tag == 'p' and 'content' in attrs_dict.get('class', ''):
            self.in_content = True
            self.capture_text = []
    
    def handle_endtag(self, tag):
        if tag == 'article' and self.in_article:
            self.in_article = False
            if 'title' in self.current_result and 'url' in self.current_result:
                self.results.append(self.current_result.copy())
            self.current_result = {}
            
        elif tag == 'h3' and self.in_h3:
            self.in_h3 = False
            
        elif tag == 'a' and self.in_h3_link:
            self.in_h3_link = False
            # Clean up title text (remove extra whitespace)
            title = ' '.join(''.join(self.capture_text).split())
            self.current_result['title'] = title
            self.capture_text = []
            
        elif tag == 'p' and self.in_content:
            self.in_content = False
            # Clean up content text
            content = ' '.join(''.join(self.capture_text).split())
            self.current_result['content'] = content
            self.capture_text = []
    
    def handle_data(self, data):
        if self.in_h3_link or self.in_content:
            self.capture_text.append(data)


def search(query, categories=None, engines=None, language="en", num_results=10, bang=None):
    """
    Search SearXNG and return results
    
    Args:
        query: Search query string
        categories: Comma-separated categories (general, images, news, etc.)
        engines: Comma-separated engines to use
        language: Language code (default: en)
        num_results: Number of results to return (default: 10)
        bang: DuckDuckGo-style bang (!g, !w, !yt, etc.) for direct engine search
    
    Returns:
        dict with results
    """
    
    # If bang is provided, prepend it to the query
    if bang:
        if not bang.startswith('!'):
            bang = '!' + bang
        query = f"{bang} {query}"
    
    params = {
        'q': query,
        'language': language
    }
    
    if categories:
        params['categories'] = categories
    if engines:
        params['engines'] = engines
    
    url = f"{SEARXNG_URL}/search?{urllib.parse.urlencode(params)}"
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (OpenClaw Agent)',
            'Accept': 'text/html'
        }
        
        req = urllib.request.Request(url, headers=headers)
        
        with urllib.request.urlopen(req, timeout=15) as response:
            html = response.read().decode('utf-8')
            
            # Parse HTML
            parser = SearXNGParser()
            parser.feed(html)
            
            results = parser.results[:num_results]
            
            return {
                'query': query,
                'number_of_results': len(results),
                'results': results
            }
            
    except urllib.error.HTTPError as e:
        return {'error': f'HTTP Error {e.code}: {e.reason}'}
    except urllib.error.URLError as e:
        return {'error': f'Connection error: {e.reason}'}
    except Exception as e:
        return {'error': f'Unexpected error: {str(e)}'}


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: search.py <query> [--categories CATS] [--engines ENGS] [--lang LANG] [--num N] [--bang BANG]")
        print("\nExamples:")
        print("  search.py 'OpenClaw agent'")
        print("  search.py 'python tutorial' --categories general --lang en --num 5")
        print("  search.py 'breaking news' --categories news")
        print("  search.py 'machine learning' --bang w  # Wikipedia search")
        print("  search.py 'cat videos' --bang yt       # YouTube search")
        print("\nEnvironment:")
        print(f"  SEARXNG_URL: {SEARXNG_URL}")
        sys.exit(1)
    
    query = sys.argv[1]
    categories = None
    engines = None
    language = "en"
    num_results = 10
    bang = None
    
    # Parse optional arguments
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == '--categories' and i + 1 < len(sys.argv):
            categories = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == '--engines' and i + 1 < len(sys.argv):
            engines = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == '--lang' and i + 1 < len(sys.argv):
            language = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == '--num' and i + 1 < len(sys.argv):
            num_results = int(sys.argv[i + 1])
            i += 2
        elif sys.argv[i] == '--bang' and i + 1 < len(sys.argv):
            bang = sys.argv[i + 1]
            i += 2
        else:
            i += 1
    
    result = search(query, categories, engines, language, num_results, bang)
    print(json.dumps(result, indent=2, ensure_ascii=False))
```

