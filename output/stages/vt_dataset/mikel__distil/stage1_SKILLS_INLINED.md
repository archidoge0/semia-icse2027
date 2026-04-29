---
name: distil
description: Fetch web pages as clean Markdown and search the web via the distil.net proxy
version: 1.0.5
metadata:
  openclaw:
    emoji: "🔍"
    requires:
      bins:
        - "node"
        - "npm"
        - "curl"
      env:
        - "DISTIL_API_KEY"
    primaryEnv: "DISTIL_API_KEY"
    install:
      - kind: node
        package: "distil-proxy"
        bins: [distil]
---

# Distil Skill

Gives agents discoverable, consistent access to the Distil proxy — no manual URL construction, no remembering headers or API keys.

Distil converts web pages into clean Markdown, saving 60–80% of tokens for LLM consumption.

## Setup

1. Get your API key from https://distil.net (sign up or use your existing key)
2. Install the `distil` CLI:

   ```bash
   npm install -g distil-proxy
   ```
3. Set the `DISTIL_API_KEY` environment variable

## Commands

```bash
# Fetch any URL as clean Markdown
distil fetch https://example.com

# Search the web and get results as Markdown
distil search "best practices for Go error handling"

# Multi-word queries work naturally — no quoting needed
distil search top 10 AI companies 2025

# Take a screenshot of a web page and return it as an image
distil screenshot https://example.com

# Render a web page (such as a single page javascript app) before trying to extract markdown
distil render https://example.com

# Fetch a URL and return its raw content bypassing any attempt to render markdown
distil raw https://example.com

# Fetch a URL and return its content without using the cache
distil nocache https://example.com
```

## Options

| Environment Variable | Default | Description |
|---------------------|---------|-------------|
| `DISTIL_API_KEY`   | (none, required) | API key |
| `DISTIL_PROXY_URL` | `https://proxy.distil.net` | Proxy base URL (override for self-hosted) |

## Output

- `distil fetch` — returns page content as Markdown on stdout
- `distil search` — returns search results with titles, URLs, descriptions, and page content as Markdown on stdout
- Errors are written to stderr; non-zero exit code on failure

## Examples

```bash
# Research a topic
distil search "OpenClaw agent framework"

# Read documentation
distil fetch https://docs.github.com/en/rest

# Force fresh fetch (bypass cache)
DISTIL_PROXY_URL=https://proxy.distil.net distil nocache https://news.ycombinator.com
```

## Fallback — Direct curl

If you prefer to call the proxy directly:

```bash
# Fetch a page
curl -s "https://proxy.distil.net/https://example.com" \
  -H "X-Distil-Key: YOUR_API_KEY"

# Search the web
curl -s "https://proxy.distil.net/search?q=your+query" \
  -H "X-Distil-Key: YOUR_API_KEY" \
  -H "Accept: text/markdown"
```

## [Additional Markdown]

### LICENSE.md

MIT License

Copyright (c) 2026 exec.io pty ltd

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.


### README.md

# Distil — OpenClaw Native Skill

This directory contains the **Distil native skill for [OpenClaw](https://openclaw.ai)** — gives AI agents running inside OpenClaw direct, zero-configuration access to the Distil web proxy.

## What's in this folder

| File | Description |
|------|-------------|
| `SKILL.md` | OpenClaw skill manifest — describes the skill to OpenClaw and documents commands for the agent |

## How it works

When OpenClaw discovers this skill, it:

1. Reads `SKILL.md` to learn the skill name, description, and what commands are available
2. Installs the `distil-proxy` npm package (or prompts you to do so)
3. The agent can then call `distil fetch <URL>` or `distil search <query>` directly from shell commands

The distil-proxy server can be found at [https://www.npmjs.com/package/distil-proxy](https://www.npmjs.com/package/distil-proxy) with github package located at [https://github.com/exec-io/distil-proxy](https://github.com/exec-io/distil-proxy)

## Installation

```bash
npm install -g distil-proxy
```

Set the `DISTIL_API_KEY` environment variable to your key from [distil.net](https://distil.net).

### Verify the install

```bash
distil fetch https://example.com
```

You should get clean Markdown back. If you see an error about a missing API key, set the `DISTIL_API_KEY` environment variable.

## Usage

```bash
# Fetch any URL as clean Markdown
distil fetch https://example.com

# Search the web and get results as Markdown
distil search "best practices for Go error handling"

# Multi-word queries work naturally — no quoting needed
distil search top 10 AI companies 2025

# Screenshot a page
distil screenshot https://example.com

# Render a javascript SPA before extracting markdown
distil render https://example.com

# Get raw content without markdown conversion
distil raw https://example.com

# Bypass cache
distil nocache https://news.ycombinator.com
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `DISTIL_API_KEY` | (required) | Your Distil API key |
| `DISTIL_PROXY_URL` | `https://proxy.distil.net` | Proxy base URL — override for self-hosted instances |

## Output

- **`distil fetch`** — page content as clean Markdown on stdout, HTTP errors on stderr
- **`distil search`** — search results (titles, URLs, descriptions) as Markdown on stdout
- **Exit codes** — `0` on success, `1` on any error (missing key, HTTP failure, bad usage)

## Getting an API key

Sign up at [distil.net](https://distil.net) — free tier included.

Your key looks like `dk_yourkey`. Set it as an environment variable:

```bash
export DISTIL_API_KEY=dk_yourkey
```

## Troubleshooting

**"DISTIL_API_KEY environment variable is required"** — set `DISTIL_API_KEY=dk_yourkey` in your shell or MCP config

**"fetch failed"** — verify your key is valid at [distil.net/usage](https://distil.net/usage); check connectivity with `curl -s https://proxy.distil.net/healthz`

**Empty output** — the page may require JavaScript rendering; try `distil render` instead of `distil fetch`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mikel",
  "slug": "distil",
  "displayName": "Distil the web & PDFs into markdown",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771743859820,
    "commit": "https://github.com/openclaw/skills/commit/7e246bf4a14e65eb54c77b5c6095425f06846bb5"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771681470095,
      "commit": "https://github.com/openclaw/skills/commit/22866adc78ea9d430bd23691ce4e91d2a25eba23"
    }
  ]
}
```

