# privatedeepsearch-melt

> *"Google wants to know everything about you. I want to know nothing."*
> — melt, probably

**melt** is your privacy-obsessed research assistant. She searches the web deeply, synthesizes findings with citations, and forgets everything the moment she's done.

Powered by [SearXNG](https://github.com/searxng/searxng). No Google. No tracking. No API keys. No BS.

---

## What melt Does

### 🔍 She Searches (Privately)
```bash
searx "best password managers 2026" 5
```
melt queries DuckDuckGo, Brave, Startpage, and friends. Google and Bing are blocked at the door.

### 🔬 She Researches (Deeply)
```bash
deep-research "zero knowledge proofs practical applications"
```
melt doesn't just search once and call it a day. She:
1. Searches your query
2. Reads the results
3. Thinks "hmm, I need more context"
4. Searches again with refined terms
5. Scrapes full article content
6. Repeats up to 5 times
7. Synthesizes everything into a report with citations

Like Perplexity, but she doesn't sell your soul to investors.

### 🛡️ She Protects (Always)

| What Big Tech Does | What melt Does |
|--------------------|----------------|
| Logs every search | Logs nothing |
| Builds a profile on you | Forgets you exist |
| Sells your data | Has no data to sell |
| Runs on their servers | Runs on YOUR machine |
| Costs $20/month | Costs $0/forever |

---

## Quick Start

### 1. Wake melt Up

```bash
# Auto-setup (generates secret key + starts container)
./setup.sh

# Or manually
cd docker && docker-compose up -d
```

She'll be ready at `http://localhost:8888`

### 2. Teach Her to Your AI

```bash
cp -r skills/* ~/.clawdbot/skills/

# Or via ClawdHub
clawdhub install privatedeepsearch-melt
```

### 3. (Optional) Fire the Competition

Tell Clawdbot to stop using Brave API:

```json
{
  "tools": {
    "web": {
      "search": { "enabled": false }
    }
  }
}
```

---

## How Deep Research Actually Works

```
You: "explain quantum computing"
                    │
                    ▼
    ┌───────────────────────────────┐
    │  melt: "Got it. Let me dig."  │
    └───────────────┬───────────────┘
                    │
    Round 1: "explain quantum computing"
    Round 2: "quantum computing detailed analysis"
    Round 3: "quantum computing comprehensive guide"
                    │
                    ▼
    ┌───────────────────────────────┐
    │  SearXNG: *queries 5 engines* │
    │  Returns 10 results per round │
    └───────────────┬───────────────┘
                    │
                    ▼
    ┌───────────────────────────────┐
    │  melt: "YouTube? Facebook?    │
    │         Nice try. BLOCKED."   │
    └───────────────┬───────────────┘
                    │
                    ▼
    ┌───────────────────────────────┐
    │  *Scrapes 10 pages at once*   │
    │  asyncio go brrrrrr           │
    └───────────────┬───────────────┘
                    │
                    ▼
    ┌───────────────────────────────┐
    │  # Deep Research Report       │
    │  **Sources:** 17              │
    │  ## [1] Quantum 101...        │
    │  ## [2] IBM's Breakthrough... │
    └───────────────────────────────┘
```

---

## Privacy Architecture

```
Your brain
    │
    ▼ (you type a query)
┌─────────────────┐
│   Clawdbot      │  ← Your machine. Your rules.
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│     melt        │  ← Localhost. No cloud. No logs.
│   (SearXNG)     │
└────────┬────────┘
         │
         ▼ (optional but recommended)
┌─────────────────┐
│    Your VPN     │  ← Hide your IP from everyone
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  DuckDuckGo     │  ← They see VPN IP, not you
│  Brave Search   │
│  Startpage      │
└─────────────────┘
```

**Who sees what:**
- **Google**: Nothing. Blocked.
- **Your ISP**: Encrypted traffic. They mad.
- **melt**: Everything. But she has amnesia.

---

## Why Open Source Matters

melt is MIT licensed because:

1. **You can audit the code** — No hidden trackers
2. **You can fork it** — Make your own version
3. **You can improve it** — PRs welcome
4. **You own your data** — It never leaves your machine

Closed-source "privacy" tools ask you to trust them. melt asks you to verify.

---

## Engines melt Trusts

✅ **Enabled:**
- DuckDuckGo, Brave Search, Startpage
- Qwant, Mojeek
- Wikipedia, GitHub, StackOverflow, Reddit, arXiv
- Piped, Invidious (YouTube without YouTube)

❌ **Blocked:**
- Google (all of it)
- Bing (all of it)
- Anything that tracks you

---

## Requirements

- Docker & Docker Compose
- Python 3.8+
- A healthy distrust of Big Tech

```bash
pip install aiohttp beautifulsoup4
```

---

## Files

```
privatedeepsearch-melt/
├── README.md              ← You are here
├── docker/
│   ├── docker-compose.yml ← SearXNG deployment
│   └── searxng/settings.yml
├── skills/
│   ├── searxng/           ← Basic search skill
│   └── deep-research/     ← The good stuff
└── docs/
    ├── PRIVACY.md         ← How melt protects you
    └── TROUBLESHOOTING.md ← When things break
```

---

## Credits

- **[SearXNG](https://github.com/searxng/searxng)** — The real hero. Privacy-respecting meta-search that makes this possible.
- **[OpenWebUI Deep Research](https://github.com/teodorgross/research-openwebui)** — Algorithm inspiration
- **[Clawdbot](https://clawd.bot)** — AI assistant framework

---

## License

MIT — Do whatever you want. Just don't be evil.

---

*"The best search history is no search history."*
— melt

**[SearXNG](https://searxng.org)** 🛡️

## [Additional Markdown]

### README.md

# privatedeepsearch-melt

> *"Google wants to know everything about you. I want to know nothing."*
> — melt, probably

**melt** is your privacy-obsessed research assistant. She searches the web deeply, synthesizes findings with citations, and forgets everything the moment she's done.

Powered by [SearXNG](https://github.com/searxng/searxng). No Google. No tracking. No API keys. No BS.

---

## What melt Does

### 🔍 She Searches (Privately)
```bash
searx "best password managers 2026" 5
```
melt queries DuckDuckGo, Brave, Startpage, and friends. Google and Bing are blocked at the door.

### 🔬 She Researches (Deeply)
```bash
deep-research "zero knowledge proofs practical applications"
```
melt doesn't just search once and call it a day. She:
1. Searches your query
2. Reads the results
3. Thinks "hmm, I need more context"
4. Searches again with refined terms
5. Scrapes full article content
6. Repeats up to 5 times
7. Synthesizes everything into a report with citations

Like Perplexity, but she doesn't sell your soul to investors.

### 🛡️ She Protects (Always)

| What Big Tech Does | What melt Does |
|--------------------|----------------|
| Logs every search | Logs nothing |
| Builds a profile on you | Forgets you exist |
| Sells your data | Has no data to sell |
| Runs on their servers | Runs on YOUR machine |
| Costs $20/month | Costs $0/forever |

---

## Quick Start

### 1. Wake melt Up

```bash
# Auto-setup (generates secret key + starts container)
./setup.sh

# Or manually
cd docker && docker-compose up -d
```

She'll be ready at `http://localhost:8888`

### 2. Teach Her to Your AI

```bash
cp -r skills/* ~/.clawdbot/skills/

# Or via ClawdHub
clawdhub install privatedeepsearch-melt
```

### 3. (Optional) Fire the Competition

Tell Clawdbot to stop using Brave API:

```json
{
  "tools": {
    "web": {
      "search": { "enabled": false }
    }
  }
}
```

---

## How Deep Research Actually Works

```
You: "explain quantum computing"
                    │
                    ▼
    ┌───────────────────────────────┐
    │  melt: "Got it. Let me dig."  │
    └───────────────┬───────────────┘
                    │
    Round 1: "explain quantum computing"
    Round 2: "quantum computing detailed analysis"
    Round 3: "quantum computing comprehensive guide"
                    │
                    ▼
    ┌───────────────────────────────┐
    │  SearXNG: *queries 5 engines* │
    │  Returns 10 results per round │
    └───────────────┬───────────────┘
                    │
                    ▼
    ┌───────────────────────────────┐
    │  melt: "YouTube? Facebook?    │
    │         Nice try. BLOCKED."   │
    └───────────────┬───────────────┘
                    │
                    ▼
    ┌───────────────────────────────┐
    │  *Scrapes 10 pages at once*   │
    │  asyncio go brrrrrr           │
    └───────────────┬───────────────┘
                    │
                    ▼
    ┌───────────────────────────────┐
    │  # Deep Research Report       │
    │  **Sources:** 17              │
    │  ## [1] Quantum 101...        │
    │  ## [2] IBM's Breakthrough... │
    └───────────────────────────────┘
```

---

## Privacy Architecture

```
Your brain
    │
    ▼ (you type a query)
┌─────────────────┐
│   Clawdbot      │  ← Your machine. Your rules.
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│     melt        │  ← Localhost. No cloud. No logs.
│   (SearXNG)     │
└────────┬────────┘
         │
         ▼ (optional but recommended)
┌─────────────────┐
│    Your VPN     │  ← Hide your IP from everyone
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  DuckDuckGo     │  ← They see VPN IP, not you
│  Brave Search   │
│  Startpage      │
└─────────────────┘
```

**Who sees what:**
- **Google**: Nothing. Blocked.
- **Your ISP**: Encrypted traffic. They mad.
- **melt**: Everything. But she has amnesia.

---

## Why Open Source Matters

melt is MIT licensed because:

1. **You can audit the code** — No hidden trackers
2. **You can fork it** — Make your own version
3. **You can improve it** — PRs welcome
4. **You own your data** — It never leaves your machine

Closed-source "privacy" tools ask you to trust them. melt asks you to verify.

---

## Engines melt Trusts

✅ **Enabled:**
- DuckDuckGo, Brave Search, Startpage
- Qwant, Mojeek
- Wikipedia, GitHub, StackOverflow, Reddit, arXiv
- Piped, Invidious (YouTube without YouTube)

❌ **Blocked:**
- Google (all of it)
- Bing (all of it)
- Anything that tracks you

---

## Requirements

- Docker & Docker Compose
- Python 3.8+
- A healthy distrust of Big Tech

```bash
pip install aiohttp beautifulsoup4
```

---

## Files

```
privatedeepsearch-melt/
├── README.md              ← You are here
├── docker/
│   ├── docker-compose.yml ← SearXNG deployment
│   └── searxng/settings.yml
├── skills/
│   ├── searxng/           ← Basic search skill
│   └── deep-research/     ← The good stuff
└── docs/
    ├── PRIVACY.md         ← How melt protects you
    └── TROUBLESHOOTING.md ← When things break
```

---

## Credits

- **[SearXNG](https://github.com/searxng/searxng)** — The real hero. Privacy-respecting meta-search that makes this possible.
- **[OpenWebUI Deep Research](https://github.com/teodorgross/research-openwebui)** — Algorithm inspiration
- **[Clawdbot](https://clawd.bot)** — AI assistant framework

---

## License

MIT — Do whatever you want. Just don't be evil.

---

*"The best search history is no search history."*
— melt

**[SearXNG](https://searxng.org)** 🛡️

### docs/PRIVACY.md

# Privacy Guide

## How This Protects You

### 1. No Search Engine Tracking
- **Without SearXNG**: Google/Bing log every search, build profiles, sell to advertisers
- **With SearXNG**: Queries distributed across privacy-respecting engines, no single entity sees all

### 2. Self-Hosted = No Logs
- SearXNG runs on YOUR machine
- No third-party sees your queries
- No account required

### 3. Google/Bing Disabled
- Pre-configured to exclude tracking engines
- Only privacy-respecting sources enabled

## Traffic Flow

```
Your Query
    │
    ▼
┌─────────────────┐
│   Clawdbot      │  (your machine)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    SearXNG      │  (localhost:8888)
│  Docker Container
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Your Network   │  (+ optional VPN)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Search Engines │  (DuckDuckGo, Brave, etc.)
└─────────────────┘
```

## What Each Party Sees

| Party | Can See | Cannot See |
|-------|---------|------------|
| **Your ISP** | Traffic to search engines | Query content (HTTPS) |
| **DuckDuckGo** | Your IP*, search query | Nothing else |
| **SearXNG** | All queries | N/A (local, no logs) |

*Use a VPN to hide your IP from search engines.

## VPN Recommendations

For maximum privacy, run a VPN on your host machine. Docker containers inherit the host's network routing.

**Options:**
- Mullvad (no account, accepts crypto)
- ProtonVPN (free tier available)
- IVPN (privacy-focused)
- Self-hosted WireGuard

**Verify VPN is working:**
```bash
# Your host IP
curl -s ifconfig.me

# Docker's IP (should match if VPN is active)
docker run --rm curlimages/curl -s ifconfig.me
```

## Enabled Search Engines

| Engine | Type | Notes |
|--------|------|-------|
| DuckDuckGo | General | Privacy-focused |
| Brave Search | General | Independent index |
| Startpage | General | Google results, anonymized |
| Qwant | General | EU-based |
| Mojeek | General | Own crawler |
| Wikipedia | Knowledge | No tracking |
| GitHub | Code | Public repos |
| StackOverflow | Tech Q&A | - |
| Reddit | Discussion | - |
| arXiv | Papers | Academic |

## Disabled Engines

All Google and Bing services are disabled:
- google, google images, google news, google videos
- bing, bing images, bing news, bing videos

## Additional Privacy Tips

1. **Use a VPN** - Hides your IP from search engines
2. **Use Firefox + uBlock Origin** - Blocks trackers the browser sees
3. **Different browser profiles** - Separate identities
4. **Tor Browser** - For maximum anonymity (slower)

## Customizing Privacy Settings

Edit `docker/searxng/settings.yml`:

```yaml
engines:
  # Disable an engine
  - name: reddit
    disabled: true

  # Enable an engine
  - name: wikipedia
    disabled: false
    weight: 2.0  # Higher = more results
```

Restart after changes:
```bash
docker-compose restart
```

### docs/TROUBLESHOOTING.md

# Troubleshooting Guide

## SearXNG Issues

### Container Won't Start

```bash
# Check logs
docker logs searxng-private

# Common fixes:
# 1. Port conflict
docker ps -a | grep 8888
# Kill conflicting container or change port

# 2. Permission issues
chmod -R 755 ./docker/searxng
```

### No Search Results

1. **Check SearXNG health**
   ```bash
   curl http://localhost:8888/healthz
   ```

2. **Check enabled engines**
   ```bash
   curl -s "http://localhost:8888/config" | jq '[.engines[] | select(.enabled==true) | .name]'
   ```

3. **Test specific engine**
   ```bash
   curl -s "http://localhost:8888/search?q=test&engines=duckduckgo&format=json"
   ```

### Slow Searches

- Reduce enabled engines (more engines = more latency)
- Check network connectivity
- Some engines may be rate-limiting

## Deep Research Issues

### Python Dependency Errors

```bash
# Check Python version
python3 --version  # Need 3.8+

# Install dependencies
pip3 install aiohttp beautifulsoup4 --user
```

### No Content Extracted

- Site may require JavaScript (not supported)
- Site may be blocking automated requests
- Content may be behind paywall

```bash
# Test URL directly
curl -s "https://example.com" | head -100
```

### Timeout Errors

Edit `deep_research.py`:
```python
REQUEST_TIMEOUT = 30  # Increase from 20
MAX_RETRIES = 3       # Increase from 2
```

## VPN/Network Issues

### Docker Not Using VPN

Check Docker network mode:
```bash
docker inspect searxng-private --format '{{.HostConfig.NetworkMode}}'
```

For host network (uses VPN):
```yaml
# docker-compose.yml
services:
  searxng:
    network_mode: host
```

### VPN Connection Drops

Check your VPN client status and reconnect:
```bash
# Example for Mullvad
mullvad status
mullvad connect

# Example for WireGuard
wg show
sudo wg-quick up wg0
```

## Clawdbot Issues

### Skills Not Detected

```bash
# Check skill directory
ls -la ~/.clawdbot/skills/

# Verify SKILL.md exists
cat ~/.clawdbot/skills/searxng/SKILL.md

# Restart gateway
clawdbot gateway restart
```

### Built-in web_search Still Active

Ensure config is correct:
```json
{
  "tools": {
    "web": {
      "search": {
        "enabled": false
      }
    }
  }
}
```

## Common Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| `Connection refused` | SearXNG not running | `docker-compose up -d` |
| `Timeout` | Network/VPN issue | Check VPN, increase timeout |
| `No results` | All engines failed | Check engine config |
| `Permission denied` | File permissions | `chmod +x deep_research.py` |
| `Module not found` | Missing Python package | `pip3 install <package>` |

## Getting Help

1. Check SearXNG docs: https://docs.searxng.org/
2. Clawdbot docs: https://clawd.bot/docs
3. Open an issue on GitHub

### skills/deep-research/SKILL.md

---
name: deep-research
description: Perform comprehensive web research using local SearXNG. Iteratively searches, fetches content, and synthesizes a report with citations. Use for complex research questions requiring multiple sources.
homepage: https://github.com/romancircus/searxng-deep-research
metadata: {"clawdbot":{"emoji":"🔬","requires":{"bins":["python3"],"python":["aiohttp","beautifulsoup4"]},"install":[{"id":"python-deps","kind":"pip","packages":["aiohttp","beautifulsoup4"],"label":"Install Python dependencies"}]}}
---

# Deep Research

Performs iterative web research via local SearXNG (Google-free, VPN-routed).

## Quick Usage

```bash
python3 ~/.clawdbot/skills/deep-research/deep_research.py "your research question"
```

Or use the CLI wrapper:
```bash
deep-research "what are the best practices for kubernetes security in 2026"
```

## How It Works

1. **Iterative Search** - Up to 5 iterations with query refinement
2. **Content Fetching** - Scrapes full page content from valid URLs
3. **Deduplication** - Tracks seen URLs to avoid duplicates
4. **Report Generation** - Produces markdown with citations

## Algorithm

```
for iteration in 1..5:
    query = refine_query(original_query, iteration)
    results = search_searxng(query, offset=iteration * 10)

    for result in results:
        if url not in seen_urls and domain not in ignored:
            content = fetch_and_scrape(url)
            add_to_findings(title, url, content)

    if sufficient_results:
        break

generate_markdown_report(findings, citations)
```

## Query Refinement

Each iteration adds context terms:
- Iteration 1: Original query
- Iteration 2: + "detailed analysis"
- Iteration 3: + "comprehensive guide"
- Iteration 4: + "in-depth review"
- Iteration 5: + "research findings"

## Configuration

Edit `~/.clawdbot/skills/deep-research/deep_research.py`:

```python
SEARXNG_URL = "http://localhost:8888"  # Your SearXNG instance
MAX_ITERATIONS = 5                      # Search iterations
RESULTS_PER_PAGE = 10                   # Results per iteration
PAGE_CONTENT_LIMIT = 2000               # Max words per source
REQUEST_TIMEOUT = 20                    # Fetch timeout (seconds)
```

## Ignored Domains

Social media and low-value domains are excluded:
- youtube.com, facebook.com, twitter.com
- instagram.com, tiktok.com, pinterest.com, linkedin.com

Edit `IGNORED_DOMAINS` list to customize.

## Output Format

```markdown
# Deep Research Report

**Query:** your research question
**Date:** 2026-01-27 15:30
**Sources:** 8

---

## Research Findings

### [1] Article Title
**Source:** https://example.com/article

Content preview from the article...

### [2] Another Source
...

---

## Sources

1. [Article Title](https://example.com/article)
2. [Another Source](https://example.com/other)
```

## Privacy Features

- **No Google/Bing** - Uses privacy-respecting engines only
- **VPN Routed** - Traffic goes through Tailscale/Mullvad
- **Local Processing** - All synthesis happens locally
- **No API Keys** - Self-hosted SearXNG, no external dependencies

## Requirements

- Python 3.8+
- Local SearXNG instance at port 8888
- Python packages: `aiohttp`, `beautifulsoup4`

Install dependencies:
```bash
pip install aiohttp beautifulsoup4
```

## Examples

Research a technical topic:
```bash
python3 ~/.clawdbot/skills/deep-research/deep_research.py "rust async runtime comparison tokio vs async-std 2026"
```

Investigate a concept:
```bash
python3 ~/.clawdbot/skills/deep-research/deep_research.py "zero knowledge proofs practical applications"
```

Compare technologies:
```bash
python3 ~/.clawdbot/skills/deep-research/deep_research.py "comparing vector databases pinecone vs milvus vs qdrant"
```

## Troubleshooting

**No results found:**
- Check SearXNG is running: `curl http://localhost:8888`
- Verify query isn't too specific
- Try broader search terms

**Slow performance:**
- Reduce MAX_ITERATIONS
- Decrease RESULTS_PER_PAGE
- Some sites have rate limiting

**Content not extracted:**
- Site may require JavaScript (not supported)
- Try the URL directly in browser
- Content may be behind paywall

### skills/searxng/SKILL.md

---
name: searxng
description: Privacy-first web search via local SearXNG instance. Google-free meta-search using DuckDuckGo, Brave, Qwant, Startpage, and more. Use for any web search query.
homepage: http://localhost:8888
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["curl","jq"]}}}
---

# SearXNG - Private Web Search

Local SearXNG instance at `http://localhost:8888` with Google/Bing disabled.

## Search (JSON API)

Basic search:
```bash
curl -s "http://localhost:8888/search?q=YOUR_QUERY&format=json" | jq -r '.results[:5] | .[] | "[\(.title)](\(.url))\n\(.content)\n"'
```

With result limit:
```bash
curl -s "http://localhost:8888/search?q=YOUR_QUERY&format=json" | jq -r '.results[:10] | .[] | {title, url, content}'
```

Get just URLs:
```bash
curl -s "http://localhost:8888/search?q=YOUR_QUERY&format=json" | jq -r '.results[:5] | .[].url'
```

## Categories

Search specific categories:
```bash
# Images
curl -s "http://localhost:8888/search?q=YOUR_QUERY&categories=images&format=json" | jq '.results[:5]'

# Videos
curl -s "http://localhost:8888/search?q=YOUR_QUERY&categories=videos&format=json" | jq '.results[:5]'

# News
curl -s "http://localhost:8888/search?q=YOUR_QUERY&categories=news&format=json" | jq '.results[:5]'

# IT/Tech
curl -s "http://localhost:8888/search?q=YOUR_QUERY&categories=it&format=json" | jq '.results[:5]'

# Science
curl -s "http://localhost:8888/search?q=YOUR_QUERY&categories=science&format=json" | jq '.results[:5]'
```

## Time Filters

Recent results:
```bash
# Last day
curl -s "http://localhost:8888/search?q=YOUR_QUERY&time_range=day&format=json" | jq '.results[:5]'

# Last week
curl -s "http://localhost:8888/search?q=YOUR_QUERY&time_range=week&format=json" | jq '.results[:5]'

# Last month
curl -s "http://localhost:8888/search?q=YOUR_QUERY&time_range=month&format=json" | jq '.results[:5]'

# Last year
curl -s "http://localhost:8888/search?q=YOUR_QUERY&time_range=year&format=json" | jq '.results[:5]'
```

## Language/Region

```bash
# English results
curl -s "http://localhost:8888/search?q=YOUR_QUERY&language=en&format=json" | jq '.results[:5]'

# Specific region (US)
curl -s "http://localhost:8888/search?q=YOUR_QUERY&language=en-US&format=json" | jq '.results[:5]'
```

## Enabled Search Engines

Privacy-respecting only (no Google, Bing):
- DuckDuckGo (weight 1.5)
- Brave Search (weight 1.5)
- Startpage (weight 1.2)
- Mojeek (weight 1.0)
- Qwant (weight 1.0)
- Wikipedia (weight 1.5)
- GitHub
- StackOverflow
- Reddit
- arXiv
- Piped/Invidious (YouTube privacy frontends)

## Tips

- URL-encode spaces: `q=hello%20world` or `q=hello+world`
- Combine filters: `categories=news&time_range=week`
- For complex queries, use the web UI: http://localhost:8888

## Example Usage

Find recent AI news:
```bash
curl -s "http://localhost:8888/search?q=artificial+intelligence+news&categories=news&time_range=week&format=json" | jq -r '.results[:5] | .[] | "## \(.title)\n\(.url)\n\(.content)\n"'
```

Search GitHub repos:
```bash
curl -s "http://localhost:8888/search?q=python+web+scraper&categories=repos&format=json" | jq '.results[:5]'
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "romancircus",
  "slug": "privatedeepsearch-melt",
  "displayName": "Private Deep Search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770208869492,
    "commit": "https://github.com/clawdbot/skills/commit/eae83fcb6009661c23390488b5507c3e9a53e28c"
  },
  "history": []
}
```

### docker/docker-compose.yml

```yaml
version: '3.8'

services:
  searxng:
    image: searxng/searxng:latest
    container_name: searxng-private
    restart: unless-stopped
    ports:
      - "8888:8080"
    volumes:
      - ./searxng:/etc/searxng:rw
    environment:
      - SEARXNG_BASE_URL=http://localhost:8888/
    cap_drop:
      - ALL
    cap_add:
      - CHOWN
      - SETGID
      - SETUID
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
    healthcheck:
      test: ["CMD", "wget", "--spider", "-q", "http://localhost:8080/healthz"]
      interval: 30s
      timeout: 10s
      retries: 3
```

### docker/searxng/settings.yml

```yaml
# SearXNG Configuration - Privacy-First
# No Google, Bing, or tracking engines

use_default_settings: true

general:
  instance_name: "Private Search"
  privacypolicy_url: false
  donation_url: false
  contact_url: false
  enable_metrics: false
  debug: false

search:
  safe_search: 0
  autocomplete: "duckduckgo"
  default_lang: "en"
  formats:
    - html
    - json

server:
  secret_key: "CHANGE_THIS_TO_A_RANDOM_STRING"
  limiter: false
  image_proxy: true
  http_protocol_version: "1.1"

ui:
  static_use_hash: true
  default_theme: simple
  results_on_new_tab: false
  infinite_scroll: true

# Privacy-respecting engines ONLY
engines:
  # === DISABLED: Tracking Engines ===
  - name: google
    disabled: true
  - name: google images
    disabled: true
  - name: google news
    disabled: true
  - name: google videos
    disabled: true
  - name: bing
    disabled: true
  - name: bing images
    disabled: true
  - name: bing news
    disabled: true
  - name: bing videos
    disabled: true

  # === ENABLED: Privacy Engines ===
  - name: duckduckgo
    disabled: false
    weight: 1.5
  - name: brave
    disabled: false
    weight: 1.5
  - name: mojeek
    disabled: false
    weight: 1.0
  - name: qwant
    disabled: false
    weight: 1.0
  - name: startpage
    disabled: false
    weight: 1.2

  # === Knowledge Sources ===
  - name: wikipedia
    disabled: false
    weight: 1.5
  - name: wikidata
    disabled: false
  - name: arxiv
    disabled: false
  - name: stackoverflow
    disabled: false
  - name: github
    disabled: false
  - name: reddit
    disabled: false

  # === Media (privacy-respecting) ===
  - name: piped
    disabled: false
  - name: invidious
    disabled: false

outgoing:
  request_timeout: 5.0
  max_request_timeout: 15.0
  # Uncomment for Tor routing:
  # proxies:
  #   all://:
  #     - socks5://tor:9050
```

### package.json

```json
{
  "name": "privatedeepsearch-melt",
  "version": "1.0.0",
  "description": "Privacy-first deep research for Clawdbot. Powered by SearXNG. No Google. No tracking.",
  "clawdbot": {
    "skills": {
      "searxng": {
        "bin": "curl",
        "script": "search.sh",
        "emoji": "🔍",
        "category": "search",
        "description": "Privacy-first web search via SearXNG (DuckDuckGo, Brave, Startpage)"
      },
      "deep-research": {
        "bin": "python3",
        "script": "deep_research.py",
        "emoji": "🔬",
        "category": "research",
        "description": "Multi-iteration research with content scraping and citations"
      }
    },
    "requirements": {
      "docker": true,
      "python3": ">=3.8",
      "python-packages": ["aiohttp", "beautifulsoup4"]
    }
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/romancircus/privatedeepsearch-melt"
  },
  "keywords": ["privacy", "research", "searxng", "search", "scraping", "citations"],
  "author": "romancircus",
  "license": "MIT",
  "homepage": "https://github.com/romancircus/privatedeepsearch-melt#readme"
}
```

### setup.sh

```shell
#!/bin/bash
# Setup script for privatedeepsearch-melt
# Generates a unique secret key for your SearXNG instance

set -e

SETTINGS_FILE="docker/searxng/settings.yml"

echo "🔐 Setting up melt..."

# Generate random secret key
SECRET_KEY=$(openssl rand -hex 32)

# Replace placeholder in settings
if grep -q "CHANGE_THIS_TO_A_RANDOM_STRING" "$SETTINGS_FILE"; then
    sed -i "s/CHANGE_THIS_TO_A_RANDOM_STRING/$SECRET_KEY/" "$SETTINGS_FILE"
    echo "✅ Generated unique secret key"
else
    echo "⚠️  Secret key already configured"
fi

# Start SearXNG
echo "🚀 Starting SearXNG..."
cd docker
docker-compose up -d

echo ""
echo "✅ melt is ready at http://localhost:8888"
echo ""
echo "Install skills:"
echo "  cp -r skills/* ~/.clawdbot/skills/"
echo ""
echo "Test search:"
echo "  curl -s 'http://localhost:8888/search?q=hello&format=json' | jq '.results[:3]'"
```

### skills/deep-research/deep_research.py

```python
#!/usr/bin/env python3
"""
Deep Research Tool for Clawdbot
Performs iterative web searches via local SearXNG and synthesizes comprehensive reports.
Privacy-first: No Google, routes through VPN.
"""

import asyncio
import aiohttp
import json
import sys
import re
import unicodedata
from urllib.parse import urlencode, quote_plus
from bs4 import BeautifulSoup
from typing import Optional, List, Dict, Any
from datetime import datetime

# Configuration
SEARXNG_URL = "http://localhost:8888"
MAX_ITERATIONS = 5
RESULTS_PER_PAGE = 10
MIN_RESULTS_THRESHOLD = 3
PAGE_CONTENT_LIMIT = 2000  # words
REQUEST_TIMEOUT = 20
MAX_RETRIES = 2

IGNORED_DOMAINS = [
    "youtube.com", "facebook.com", "twitter.com", "instagram.com",
    "tiktok.com", "pinterest.com", "linkedin.com"
]

QUERY_REFINEMENTS = [
    "detailed analysis",
    "comprehensive guide",
    "in-depth review",
    "research findings",
    "technical overview"
]


class DeepResearch:
    def __init__(self, query: str, max_iterations: int = MAX_ITERATIONS):
        self.original_query = query
        self.current_query = query
        self.max_iterations = max_iterations
        self.seen_urls: set = set()
        self.results: List[Dict[str, Any]] = []
        self.citations: List[Dict[str, str]] = []

    async def search(self, query: str, offset: int = 0) -> List[Dict]:
        """Search SearXNG and return results."""
        params = {
            "q": query,
            "format": "json",
            "pageno": (offset // RESULTS_PER_PAGE) + 1
        }

        url = f"{SEARXNG_URL}/search?{urlencode(params)}"

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data.get("results", [])
        except Exception as e:
            print(f"[!] Search error: {e}", file=sys.stderr)

        return []

    def is_valid_url(self, url: str) -> bool:
        """Check if URL should be processed."""
        if not url or url in self.seen_urls:
            return False

        for domain in IGNORED_DOMAINS:
            if domain in url.lower():
                return False

        return True

    async def fetch_content(self, url: str) -> Optional[str]:
        """Fetch and extract readable content from URL."""
        for attempt in range(MAX_RETRIES):
            try:
                headers = {
                    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                }

                async with aiohttp.ClientSession() as session:
                    async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)) as resp:
                        if resp.status != 200:
                            continue

                        html = await resp.text()
                        soup = BeautifulSoup(html, "html.parser")

                        # Remove script and style elements
                        for tag in soup(["script", "style", "nav", "header", "footer", "aside"]):
                            tag.decompose()

                        # Extract text
                        text = soup.get_text(separator=" ", strip=True)

                        # Normalize
                        text = unicodedata.normalize("NFKC", text)
                        text = re.sub(r"\s+", " ", text).strip()

                        # Limit words
                        words = text.split()[:PAGE_CONTENT_LIMIT]
                        content = " ".join(words)

                        if len(content) > 100:
                            return content

            except Exception as e:
                if attempt < MAX_RETRIES - 1:
                    await asyncio.sleep(1)
                    continue

        return None

    def refine_query(self, iteration: int) -> str:
        """Refine query for next iteration."""
        if iteration < len(QUERY_REFINEMENTS):
            return f"{self.original_query} {QUERY_REFINEMENTS[iteration]}"
        return self.original_query

    async def process_result(self, result: Dict) -> Optional[Dict]:
        """Process a single search result."""
        url = result.get("url", "")
        title = result.get("title", "")
        snippet = result.get("content", "")

        if not self.is_valid_url(url):
            return None

        self.seen_urls.add(url)

        # Try to fetch full content
        content = await self.fetch_content(url)

        if not content:
            # Fall back to snippet
            content = snippet if len(snippet) > 50 else None

        if content:
            return {
                "title": title,
                "url": url,
                "content": content,
                "snippet": snippet
            }

        return None

    async def run(self) -> str:
        """Execute deep research and return markdown report."""
        print(f"[*] Starting deep research: {self.original_query}", file=sys.stderr)

        for iteration in range(self.max_iterations):
            query = self.refine_query(iteration) if iteration > 0 else self.original_query
            offset = iteration * RESULTS_PER_PAGE

            print(f"[*] Iteration {iteration + 1}/{self.max_iterations}: {query[:50]}...", file=sys.stderr)

            search_results = await self.search(query, offset)

            if not search_results:
                print(f"[!] No results for iteration {iteration + 1}", file=sys.stderr)
                continue

            # Process results concurrently
            tasks = [self.process_result(r) for r in search_results[:RESULTS_PER_PAGE]]
            processed = await asyncio.gather(*tasks)

            new_results = [r for r in processed if r is not None]
            self.results.extend(new_results)

            print(f"[+] Found {len(new_results)} valid results", file=sys.stderr)

            # Check if we have enough results
            if len(self.results) >= 10:
                print(f"[*] Sufficient results collected", file=sys.stderr)
                break

            # If too few results, query will be refined in next iteration
            if len(new_results) < MIN_RESULTS_THRESHOLD:
                print(f"[*] Few results, refining query...", file=sys.stderr)

        return self.generate_report()

    def generate_report(self) -> str:
        """Generate markdown research report."""
        report = []

        # Header
        report.append(f"# Deep Research Report")
        report.append(f"\n**Query:** {self.original_query}")
        report.append(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        report.append(f"**Sources:** {len(self.results)}")
        report.append("\n---\n")

        # Summary section
        report.append("## Research Findings\n")

        if not self.results:
            report.append("*No results found. Try refining your query.*\n")
            return "\n".join(report)

        # Content from each source
        for i, result in enumerate(self.results, 1):
            title = result["title"]
            url = result["url"]
            content = result["content"]

            # Truncate content for display
            preview = content[:500] + "..." if len(content) > 500 else content

            report.append(f"### [{i}] {title}\n")
            report.append(f"**Source:** {url}\n")
            report.append(f"\n{preview}\n")

            self.citations.append({"num": i, "title": title, "url": url})

        # Citations section
        report.append("\n---\n")
        report.append("## Sources\n")
        for cite in self.citations:
            report.append(f"{cite['num']}. [{cite['title']}]({cite['url']})")

        return "\n".join(report)


async def main():
    if len(sys.argv) < 2:
        print("Usage: deep_research.py 'your research question'", file=sys.stderr)
        sys.exit(1)

    query = " ".join(sys.argv[1:])
    researcher = DeepResearch(query)
    report = await researcher.run()
    print(report)


if __name__ == "__main__":
    asyncio.run(main())
```

