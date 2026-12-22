---
name: jina
description: Web reading and searching via Jina AI APIs. Fetch clean markdown from URLs (r.jina.ai), web search (s.jina.ai), or deep multi-step research (DeepSearch).
homepage: "https://github.com/adhishthite/jina-ai-skill"
metadata:
  {
    "clawdbot":
      {
        "emoji": "🔍",
        "requires": { "env": ["JINA_API_KEY"] },
        "primaryEnv": "JINA_API_KEY",
        "files": ["scripts/*"],
      },
  }
---

# Jina AI — Reader, Search & DeepSearch

Web reading and search powered by Jina AI. Requires `JINA_API_KEY` environment variable.

> **Trust & Privacy:** By using this skill, URLs and queries are transmitted to Jina AI (jina.ai). Only install if you trust Jina with your data.

> **Model Invocation:** This skill may be invoked autonomously by the model without explicit user trigger (standard for integration skills). If you prefer manual-only invocation, disable model invocation in your OpenClaw skill settings.

**Get your API key:** https://jina.ai/ → Dashboard → API Keys

## External Endpoints

This skill makes HTTP requests to the following external endpoints only:

| Endpoint | URL Pattern | Purpose |
|----------|-------------|---------|
| **Reader API** | `https://r.jina.ai/{url}` | Sends URL content request to Jina for conversion to markdown |
| **Search API** | `https://s.jina.ai/{query}` | Sends search query to Jina for web search results |
| **DeepSearch API** | `https://deepsearch.jina.ai/v1/chat/completions` | Sends research question to Jina for multi-step research |

No other external network calls are made by this skill.

## Security & Privacy

- **Authentication:** Only your `JINA_API_KEY` is transmitted to Jina's servers (via `Authorization` header)
- **Data sent:** URLs and search queries you provide are sent to Jina's servers for processing
- **Local files:** No local files are read or transmitted by this skill
- **Local storage:** No data is stored locally beyond stdout output
- **Environment access:** Scripts only access the `JINA_API_KEY` environment variable; no other env vars are read
- **Cookies:** Cookies are not forwarded by default; the `X-Set-Cookie` header is available for authenticated content but is opt-in only

## Endpoints

| Endpoint | Base URL | Purpose |
|----------|----------|---------|
| **Reader** | `https://r.jina.ai/{url}` | Convert any URL → clean markdown |
| **Search** | `https://s.jina.ai/{query}` | Web search with LLM-friendly results |
| **DeepSearch** | `https://deepsearch.jina.ai/v1/chat/completions` | Multi-step research agent |

All endpoints accept `Authorization: Bearer $JINA_API_KEY`.

---

## Reader API (`r.jina.ai`)

Fetches any URL and returns clean, LLM-friendly content. Works with web pages, PDFs, and JS-heavy sites.

### Basic Usage

```bash
# Plain text output
curl -s "https://r.jina.ai/https://example.com" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: text/plain"

# JSON output (includes url, title, content, timestamp)
curl -s "https://r.jina.ai/https://example.com" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: application/json"
```

Or use the helper script: `scripts/jina-reader.sh <url> [--json]`

### Parameters (via headers or query params)

#### Content Control

| Header | Query Param | Values | Default | Description |
|--------|-------------|--------|---------|-------------|
| `X-Respond-With` | `respondWith` | `content`, `markdown`, `html`, `text`, `screenshot`, `pageshot`, `vlm`, `readerlm-v2` | `content` | Output format |
| `X-Retain-Images` | `retainImages` | `none`, `all`, `alt`, `all_p`, `alt_p` | `all` | Image handling |
| `X-Retain-Links` | `retainLinks` | `none`, `all`, `text`, `gpt-oss` | `all` | Link handling |
| `X-With-Generated-Alt` | `withGeneratedAlt` | `true`/`false` | `false` | Auto-caption images |
| `X-With-Links-Summary` | `withLinksSummary` | `true` | - | Append links section |
| `X-With-Images-Summary` | `withImagesSummary` | `true`/`false` | `false` | Append images section |
| `X-Token-Budget` | `tokenBudget` | number | - | Max tokens for response |

#### CSS Selectors

| Header | Query Param | Description |
|--------|-------------|-------------|
| `X-Target-Selector` | `targetSelector` | Only extract matching elements |
| `X-Wait-For-Selector` | `waitForSelector` | Wait for elements before extracting |
| `X-Remove-Selector` | `removeSelector` | Remove elements before extraction |

#### Browser & Network

| Header | Query Param | Description |
|--------|-------------|-------------|
| `X-Timeout` | `timeout` | Page load timeout (1-180s) |
| `X-Respond-Timing` | `respondTiming` | When page is "ready" (`html`, `network-idle`, etc.) |
| `X-No-Cache` | `noCache` | Bypass cached content |
| `X-Proxy` | `proxy` | Country code or `auto` for proxy |
| `X-Set-Cookie` | `setCookies` | Forward cookies for authenticated content |

### Common Patterns

```bash
# Extract main content, remove navigation elements
curl -s "https://r.jina.ai/https://example.com/article" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "X-Retain-Images: none" \
  -H "X-Remove-Selector: nav, footer, .sidebar, .ads" \
  -H "Accept: text/plain"

# Extract specific section
curl -s "https://r.jina.ai/https://example.com" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "X-Target-Selector: article.main-content"

# Parse a PDF
curl -s "https://r.jina.ai/https://example.com/paper.pdf" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: text/plain"

# Wait for dynamic content
curl -s "https://r.jina.ai/https://spa-app.com" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "X-Wait-For-Selector: .loaded-content" \
  -H "X-Respond-Timing: network-idle"
```

---

## Search API (`s.jina.ai`)

Web search returning LLM-friendly results with full page content.

### Basic Usage

```bash
# Plain text
curl -s "https://s.jina.ai/your+search+query" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: text/plain"

# JSON
curl -s "https://s.jina.ai/your+search+query" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: application/json"
```

Or use the helper script: `scripts/jina-search.sh "<query>" [--json]`

### Search Parameters

| Param | Values | Description |
|-------|--------|-------------|
| `site` | domain | Limit to specific site |
| `type` | `web`, `images`, `news` | Search type |
| `num` / `count` | 0-20 | Number of results |
| `gl` | country code | Geo-location (e.g. `us`, `in`) |
| `filetype` | extension | Filter by file type |
| `intitle` | string | Must appear in title |

All Reader parameters also work on search results.

### Common Patterns

```bash
# Site-scoped search
curl -s "https://s.jina.ai/OpenAI+GPT-5?site=reddit.com" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: text/plain"

# News search
curl -s "https://s.jina.ai/latest+AI+news?type=news&num=5" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: application/json"

# Search for PDFs
curl -s "https://s.jina.ai/machine+learning+survey?filetype=pdf&num=5" \
  -H "Authorization: Bearer $JINA_API_KEY"
```

---

## DeepSearch

Multi-step research agent that combines search + reading + reasoning. OpenAI-compatible chat completions API.

```bash
curl -s "https://deepsearch.jina.ai/v1/chat/completions" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jina-deepsearch-v1",
    "messages": [{"role": "user", "content": "Your research question here"}],
    "stream": false
  }'
```

Or use the helper script: `scripts/jina-deepsearch.sh "<question>"`

Use for complex research requiring multiple sources and reasoning chains.

---

## Helper Scripts

| Script | Purpose |
|--------|---------|
| `scripts/jina-reader.sh` | Read any URL as markdown |
| `scripts/jina-search.sh` | Web search |
| `scripts/jina-deepsearch.sh` | Deep multi-step research |
| `scripts/jina-reader.py` | Python reader (no deps beyond stdlib) |

---

## Rate Limits

- **Free (no key):** 20 RPM
- **With API key:** Higher limits, token-based pricing

## API Docs

- Reader: https://jina.ai/reader
- Search: https://s.jina.ai/docs
- OpenAPI specs: https://r.jina.ai/openapi.json | https://s.jina.ai/openapi.json

## When to Use

| Need | Use |
|------|-----|
| Fetch a URL as markdown | **Reader** — better than web_fetch for JS-heavy sites |
| Web search | **Search** — LLM-friendly results |
| Complex multi-source research | **DeepSearch** |
| Parse a PDF from URL | **Reader** — pass PDF URL directly |
| Screenshot a page | **Reader** with `X-Respond-With: screenshot` |
| Extract structured data | **Reader** with `jsonSchema` param |

## [Additional Markdown]

### README.md

# Jina AI — Web Reader, Search & DeepSearch

[![ClawHub](https://img.shields.io/badge/ClawHub-Install-blue)](https://clawhub.ai/adhishthite/jina-ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

OpenClaw skill for Jina AI APIs. Fetch clean markdown from URLs, search the web, or run deep multi-step research.

**Get your API key:** https://jina.ai/ → Dashboard → API Keys

---

## Features

| Feature | Description | Script |
|---------|-------------|--------|
| **Reader** | Convert any URL → clean markdown | `scripts/jina-reader.sh` |
| **Search** | Web search with LLM-friendly results | `scripts/jina-search.sh` |
| **DeepSearch** | Multi-step research agent | `scripts/jina-deepsearch.sh` |

---

## Installation

### Via ClawHub (recommended)

```bash
openclaw skill install adhishthite/jina-ai
```

### Manual

```bash
git clone https://github.com/adhishthite/jina-ai-skill.git
# Add to your OpenClaw skills directory
```

---

## Configuration

Set your Jina AI API key as an environment variable:

```bash
export JINA_API_KEY="your-api-key"
```

Add to your shell profile (`~/.bashrc`, `~/.zshrc`, etc.) for persistence.

---

## Usage

### Reader — Fetch URL as Markdown

```bash
# Basic usage
./scripts/jina-reader.sh https://example.com

# JSON output (includes url, title, content)
./scripts/jina-reader.sh https://example.com --json

# Python version (no external deps)
python3 scripts/jina-reader.py https://example.com
```

### Search — Web Search

```bash
# Basic search
./scripts/jina-search.sh "OpenAI GPT-5"

# JSON output
./scripts/jina-search.sh "Python tutorials" --json

# Site-specific search
./scripts/jina-search.sh "OpenAI site:reddit.com"
```

### DeepSearch — Multi-step Research

```bash
./scripts/jina-deepsearch.sh "What are the latest developments in quantum computing?"
```

DeepSearch performs multiple search + read + reasoning steps to answer complex questions. Can take 30-120 seconds depending on complexity.

---

## API Endpoints

| Endpoint | Base URL | Purpose |
|----------|----------|---------|
| Reader | `https://r.jina.ai/{url}` | Convert any URL → clean markdown |
| Search | `https://s.jina.ai/{query}` | Web search with LLM-friendly results |
| DeepSearch | `https://deepsearch.jina.ai/v1/chat/completions` | Multi-step research agent |

---

## License

MIT © Adhish Thite 2026


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adhishthite",
  "slug": "jina-ai",
  "displayName": "Jina AI - Web Reader, Search and Deep Search",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1770815683410,
    "commit": "https://github.com/openclaw/skills/commit/989f0f0286f70057ca12f4cfb86f494ced99abd4"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1770755101753,
      "commit": "https://github.com/openclaw/skills/commit/e8bfca106baba9ca69f76a11eee418069dae2c57"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770752562078,
      "commit": "https://github.com/openclaw/skills/commit/570a513a054c94ee98e34c9ec7cbc2a6487a83f8"
    }
  ]
}
```

### scripts/jina-deepsearch.sh

```shell
#!/usr/bin/env bash
# jina-deepsearch.sh — Deep research via Jina DeepSearch API
#
# SECURITY MANIFEST:
#   Environment variables accessed: JINA_API_KEY (only)
#   External endpoints called: https://deepsearch.jina.ai/v1/chat/completions (only)
#   Local files read: none
#   Local files written: none
#   Data sent: Research question provided as argument + JINA_API_KEY via Authorization header
#   Data received: JSON response with research answer (content extracted to stdout)
#
# Usage: jina-deepsearch.sh "<question>"

set -euo pipefail

if [[ -z "${JINA_API_KEY:-}" ]]; then
  echo "Error: JINA_API_KEY environment variable is not set." >&2
  echo "Get your key at https://jina.ai/" >&2
  exit 1
fi

if [[ $# -lt 1 || "$1" == "-h" || "$1" == "--help" ]]; then
  echo "Usage: $(basename "$0") \"<question>\""
  echo ""
  echo "Run a deep multi-step research query using Jina DeepSearch."
  echo "This uses multiple search + read + reasoning steps to answer"
  echo "complex research questions."
  echo ""
  echo "Note: DeepSearch can take 30-120 seconds depending on complexity."
  exit 0
fi

QUESTION="$1"

# Escape the question for JSON
JSON_QUESTION=$(printf '%s' "$QUESTION" | python3 -c 'import sys,json; print(json.dumps(sys.stdin.read()))')

response=$(curl -s -w "\n%{http_code}" "https://deepsearch.jina.ai/v1/chat/completions" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"jina-deepsearch-v1\",
    \"messages\": [{\"role\": \"user\", \"content\": ${JSON_QUESTION}}],
    \"stream\": false
  }")

http_code=$(echo "$response" | tail -1)
body=$(echo "$response" | sed '$d')

if [[ "$http_code" -ge 400 ]]; then
  echo "Error: HTTP $http_code" >&2
  echo "$body" >&2
  exit 1
fi

# Extract the content from the response
if command -v python3 &>/dev/null; then
  echo "$body" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    print(data['choices'][0]['message']['content'])
except (KeyError, IndexError, json.JSONDecodeError):
    print(sys.stdin.read() if hasattr(sys.stdin, 'read') else '')
" 2>/dev/null || echo "$body"
else
  echo "$body"
fi
```

### scripts/jina-reader.py

```python
#!/usr/bin/env python3
"""
jina-reader.py — Read any URL via Jina Reader API.

SECURITY MANIFEST:
    Environment variables accessed: JINA_API_KEY (only)
    External endpoints called: https://r.jina.ai/ (only)
    Local files read: none
    Local files written: none
    Data sent: URL provided as argument + JINA_API_KEY via Authorization header
    Data received: Markdown/JSON content via stdout

Usage:
    python3 jina-reader.py <url> [--json]

Requires JINA_API_KEY environment variable.
No external dependencies (uses urllib from stdlib).
"""

import json
import os
import sys
import urllib.request
import urllib.error


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: python3 jina-reader.py <url> [--json]")
        print()
        print("Read any URL (web page or PDF) and return clean markdown.")
        print()
        print("Options:")
        print("  --json    Return JSON output (includes url, title, content)")
        print("  -h        Show this help")
        sys.exit(0)

    api_key = os.environ.get("JINA_API_KEY")
    if not api_key:
        print("Error: JINA_API_KEY environment variable is not set.", file=sys.stderr)
        print("Get your key at https://jina.ai/", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]
    use_json = "--json" in sys.argv[2:]
    accept = "application/json" if use_json else "text/plain"

    req = urllib.request.Request(
        f"https://r.jina.ai/{url}",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Accept": accept,
            "User-Agent": "Mozilla/5.0 (compatible; JinaReader/1.0)",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            content = resp.read().decode("utf-8")
            print(content)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        print(f"Error: HTTP {e.code}", file=sys.stderr)
        print(body, file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Error: {e.reason}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/jina-reader.sh

```shell
#!/usr/bin/env bash
# jina-reader.sh — Read any URL via Jina Reader API
#
# SECURITY MANIFEST:
#   Environment variables accessed: JINA_API_KEY (only)
#   External endpoints called: https://r.jina.ai/ (only)
#   Local files read: none
#   Local files written: none
#   Data sent: URL provided as argument + JINA_API_KEY via Authorization header
#   Data received: Markdown/JSON content via stdout
#
# Usage: jina-reader.sh <url> [--json]

set -euo pipefail

if [[ -z "${JINA_API_KEY:-}" ]]; then
  echo "Error: JINA_API_KEY environment variable is not set." >&2
  echo "Get your key at https://jina.ai/" >&2
  exit 1
fi

if [[ $# -lt 1 || "$1" == "-h" || "$1" == "--help" ]]; then
  echo "Usage: $(basename "$0") <url> [--json]"
  echo ""
  echo "Read any URL (web page or PDF) and return clean markdown."
  echo ""
  echo "Options:"
  echo "  --json    Return JSON output (includes url, title, content)"
  echo "  -h        Show this help"
  exit 0
fi

URL="$1"
ACCEPT="text/plain"

if [[ "${2:-}" == "--json" ]]; then
  ACCEPT="application/json"
fi

# Sanitize URL: percent-encode to prevent shell injection via $() or backticks
SAFE_URL=$(printf '%s' "$URL" | python3 -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.stdin.read().strip(), safe=":/?#[]@!$&'\''()*+,;=-._~%"))')

response=$(curl -s -w "\n%{http_code}" "https://r.jina.ai/${SAFE_URL}" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: $ACCEPT")

http_code=$(echo "$response" | tail -1)
body=$(echo "$response" | sed '$d')

if [[ "$http_code" -ge 400 ]]; then
  echo "Error: HTTP $http_code" >&2
  echo "$body" >&2
  exit 1
fi

echo "$body"
```

### scripts/jina-search.sh

```shell
#!/usr/bin/env bash
# jina-search.sh — Web search via Jina Search API
#
# SECURITY MANIFEST:
#   Environment variables accessed: JINA_API_KEY (only)
#   External endpoints called: https://s.jina.ai/ (only)
#   Local files read: none
#   Local files written: none
#   Data sent: Search query provided as argument + JINA_API_KEY via Authorization header
#   Data received: Markdown/JSON search results via stdout
#
# Usage: jina-search.sh "<query>" [--json]

set -euo pipefail

if [[ -z "${JINA_API_KEY:-}" ]]; then
  echo "Error: JINA_API_KEY environment variable is not set." >&2
  echo "Get your key at https://jina.ai/" >&2
  exit 1
fi

if [[ $# -lt 1 || "$1" == "-h" || "$1" == "--help" ]]; then
  echo "Usage: $(basename "$0") \"<query>\" [--json]"
  echo ""
  echo "Search the web and return LLM-friendly results."
  echo ""
  echo "Options:"
  echo "  --json    Return JSON output"
  echo "  -h        Show this help"
  echo ""
  echo "Search operators (append to query):"
  echo "  site:example.com    Limit to domain"
  echo "  filetype:pdf        Filter by file type"
  echo "  intitle:keyword     Must appear in title"
  exit 0
fi

QUERY="$1"
ACCEPT="text/plain"

if [[ "${2:-}" == "--json" ]]; then
  ACCEPT="application/json"
fi

# URL-encode the query safely to prevent shell injection
ENCODED_QUERY=$(printf '%s' "$QUERY" | python3 -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.stdin.read().strip(), safe=""))')

response=$(curl -s -w "\n%{http_code}" "https://s.jina.ai/${ENCODED_QUERY}" \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Accept: $ACCEPT")

http_code=$(echo "$response" | tail -1)
body=$(echo "$response" | sed '$d')

if [[ "$http_code" -ge 400 ]]; then
  echo "Error: HTTP $http_code" >&2
  echo "$body" >&2
  exit 1
fi

echo "$body"
```

