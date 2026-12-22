---
name: clawd-throttle
description: Routes LLM requests to the cheapest capable model across 8 providers (Anthropic, Google, OpenAI, DeepSeek, xAI, Moonshot, Mistral, Ollama) and 25+ models. Scores prompts on 8 dimensions in under 1ms, supports three routing modes (eco, standard, gigachad), and logs all decisions for cost tracking.
homepage: https://github.com/liekzejaws/clawd-throttle
metadata: {"clawdbot":{"emoji":"\uD83C\uDFCE\uFE0F","requires":{"bins":["node"],"env":["ANTHROPIC_API_KEY","GOOGLE_AI_API_KEY"],"optionalEnv":["XAI_API_KEY","OPENAI_API_KEY","DEEPSEEK_API_KEY","MOONSHOT_API_KEY","MISTRAL_API_KEY"]},"install":[{"id":"clawd-throttle","kind":"node","script":"scripts/setup.ps1","label":"Setup Clawd Throttle (API keys + routing mode)"}]}}
---

# Clawd Throttle

Route every LLM request to the cheapest model that can handle it. Stop
paying Opus prices for "hello" and "summarize this."

Supports **8 providers** and **25+ models**: Anthropic (Claude), Google
(Gemini), OpenAI (GPT / o-series), xAI (Grok), DeepSeek, Moonshot (Kimi),
Mistral, and Ollama (local).

## How It Works

1. Your prompt arrives
2. The classifier scores it on 8 dimensions (token count, code presence,
   reasoning markers, simplicity indicators, multi-step patterns, question
   count, system prompt complexity, conversation depth) in under 1 millisecond
3. The router maps the resulting tier (simple / standard / complex) to a
   model based on your active mode and configured providers
4. The request is proxied to the correct API
5. The routing decision and cost are logged to a local JSONL file

## Routing Modes

| Mode | Simple | Standard | Complex |
|------|--------|----------|---------|
| **eco** | Grok 4.1 Fast | Gemini Flash | Haiku |
| **standard** | Grok 4.1 Fast | Haiku | Sonnet |
| **gigachad** | Haiku | Sonnet | Opus 4.6 |

Each cell shows the first-choice model. The router tries a preference list
and falls through to the next available provider if the first is not
configured.

## Available Commands

| Command | What It Does |
|---------|-------------|
| `route_request` | Send a prompt and get a response from the cheapest capable model |
| `classify_prompt` | Analyze prompt complexity without making an LLM call |
| `get_routing_stats` | View cost savings and model distribution stats |
| `get_config` | View current configuration (keys redacted) |
| `set_mode` | Change routing mode at runtime |
| `get_recent_routing_log` | Inspect recent routing decisions |

## Overrides

- Heartbeats and summaries always route to the cheapest model
- Type `/opus`, `/sonnet`, `/haiku`, `/flash`, or `/grok-fast` to force a specific model
- Sub-agent calls automatically step down one tier from their parent

## Setup

1. Get at least one API key (Anthropic or Google required; others optional):
   - Anthropic: https://console.anthropic.com/settings/keys
   - Google AI: https://aistudio.google.com/app/apikey
   - xAI: https://console.x.ai
   - OpenAI: https://platform.openai.com/api-keys
   - DeepSeek: https://platform.deepseek.com
   - Moonshot: https://platform.moonshot.cn
   - Mistral: https://console.mistral.ai
2. Run the setup script:
   ```
   npm run setup
   ```
3. Choose your routing mode (eco / standard / gigachad)

## Privacy

- Prompt content is never stored. Only a SHA-256 hash is logged.
- All data stays local in ~/.config/clawd-throttle/
- API keys stored in your local config file

## [Additional Markdown]

### README.md

# Clawd Throttle

Route every LLM request to the cheapest model that can handle it.

Clawd Throttle is an OpenClaw skill (MCP server) and HTTP reverse proxy that classifies prompt complexity in under 1ms and routes to the cheapest capable model across 8 LLM providers and 30+ models.

## Supported Providers

| Provider | Models | Input $/MTok | Output $/MTok |
|----------|--------|-------------|---------------|
| **Anthropic** | Opus 4.6, Opus 4.5, Sonnet 4.5, Haiku 4.5, Haiku 3.5 | $0.25–$5.00 | $1.25–$25.00 |
| **OpenAI** | GPT-5.2, GPT-5.1, GPT-5-mini, GPT-5-nano, GPT-4o, GPT-4o-mini, o3 | $0.10–$5.00 | $0.40–$30.00 |
| **Google** | Gemini 2.5 Pro, 2.5 Flash, 2.0 Flash-Lite | $0.01–$1.25 | $0.02–$10.00 |
| **DeepSeek** | DeepSeek-Chat, DeepSeek-Reasoner | $0.14–$0.55 | $0.28–$2.19 |
| **xAI** | Grok-4, Grok-3, Grok-3-mini, Grok-4.1-fast | $0.30–$3.00 | $0.50–$15.00 |
| **Moonshot** | Kimi K2.5, K2-thinking | $0.35–$0.60 | $1.50–$2.50 |
| **Mistral** | Mistral Large, Small, Codestral | $0.10–$2.00 | $0.30–$6.00 |
| **Ollama** | Local models (any) | $0.00 | $0.00 |

All API keys are **optional**. Configure one or more providers — Clawd Throttle automatically routes to the best available model.

## Quick Start

```bash
# 1. Clone and install
npm install

# 2. Set at least one API key
export ANTHROPIC_API_KEY=sk-...    # or any other provider

# 3. Run setup (optional — prompts for all keys and mode)
npm run setup          # Windows
npm run setup:unix     # macOS/Linux

# 4. Start
npm start              # MCP stdio server
npm start -- --http    # MCP + HTTP proxy
npm start -- --http-only  # HTTP proxy only
```

```json
{
  "clawd-throttle": {
    "command": "npx",
    "args": ["tsx", "src/index.ts"],
    "cwd": "/path/to/clawd-throttle"
  }
}
```

## HTTP Proxy Mode

Clawd Throttle runs as an HTTP reverse proxy that accepts OpenAI and Anthropic API formats. Any client that can point at a custom base URL works without code changes.

### Starting the Proxy

```bash
CLAWD_THROTTLE_HTTP=true npm start           # Enable HTTP proxy
npm start -- --http                           # CLI flag (HTTP + MCP)
npm start -- --http-only                      # HTTP only
CLAWD_THROTTLE_HTTP_PORT=9090 npm start -- --http  # Custom port
```

### Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/messages` | Anthropic Messages API format |
| POST | `/v1/chat/completions` | OpenAI Chat Completions format |
| GET | `/health` | Health check with uptime and mode |
| GET | `/stats` | Routing stats (optional `?days=N`, default 30) |

### Examples

**OpenAI format:**
```bash
curl http://localhost:8484/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "system", "content": "You are helpful."},
      {"role": "user", "content": "Explain monads"}
    ],
    "max_tokens": 1000
  }'
```

**Streaming:**
```bash
curl --no-buffer http://localhost:8484/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{"role": "user", "content": "Write a haiku"}],
    "max_tokens": 100,
    "stream": true
  }'
```

**Force a specific model:**
```bash
curl http://localhost:8484/v1/messages \
  -H "Content-Type: application/json" \
  -H "X-Throttle-Force-Model: deepseek" \
  -d '{
    "messages": [{"role": "user", "content": "hello"}],
    "max_tokens": 100
  }'
```

### Response Headers

| Header | Description |
|--------|-------------|
| `X-Throttle-Model` | The model that handled the request |
| `X-Throttle-Tier` | Classified tier: simple, standard, or complex |
| `X-Throttle-Score` | Raw classifier score (0.00–1.00) |
| `X-Throttle-Request-Id` | Unique request ID for log correlation |

### Client Configuration

Point any OpenAI-compatible client at the proxy:

```python
# Python (openai SDK)
import openai
client = openai.OpenAI(base_url="http://localhost:8484/v1", api_key="unused")
response = client.chat.completions.create(
    model="auto",
    messages=[{"role": "user", "content": "hello"}],
)
```

```typescript
// TypeScript (Anthropic SDK)
import Anthropic from '@anthropic-ai/sdk';
const client = new Anthropic({
  baseURL: 'http://localhost:8484',
  apiKey: 'unused',
});
```

## Routing Modes

Routing uses **preference lists** — ordered arrays of models per (mode, tier). The router picks the first model whose provider has a configured API key.

| Mode | Simple | Standard | Complex |
|------|--------|----------|---------|
| **eco** | Ollama, Flash-Lite, GPT-5-nano | Flash, GPT-4o-mini, DeepSeek | DeepSeek-R1, Kimi, Sonnet |
| **standard** | Flash, GPT-4o-mini, DeepSeek | Kimi, Sonnet, GPT-5.1 | Opus 4.5, GPT-5.2, Grok-4 |
| **performance** | Haiku, GPT-5-mini, Kimi | Sonnet, GPT-5.1, Grok-3 | Opus 4.6, GPT-5.2, o3 |

## How It Works

1. Prompt arrives via `route_request` MCP tool or HTTP proxy endpoint
2. Classifier scores it on 8 dimensions in <1ms
3. Composite score maps to a tier: simple (<=0.30), standard, or complex (>=0.65)
4. Preference list lookup: first model whose provider is configured wins
5. Fallback: if no preferred model available, use cheapest available model
6. Request proxied to the selected provider's API
7. Decision logged to JSONL for cost tracking

## MCP Tools

| Tool | Description |
|------|-------------|
| `route_request` | Send prompt to cheapest capable model, get response + routing metadata |
| `classify_prompt` | Analyze complexity without API call (diagnostic) |
| `get_routing_stats` | Cost savings, model distribution, tier breakdown |
| `set_mode` | Change routing mode at runtime |
| `get_config` | View config with all 8 providers (keys redacted) |
| `get_recent_routing_log` | Inspect recent routing decisions |

## Overrides

- **Heartbeats/summaries**: "ping", "summarize this" -> always cheapest
- **Force model**: `/opus`, `/deepseek`, `/grok`, `/kimi`, `/mistral`, `/local`, `/gpt-5`, `/o3`, etc.
- **HTTP header**: `X-Throttle-Force-Model: deepseek`
- **Sub-agents**: Pass `parentRequestId` to step down one tier automatically

## Configuration

Config file: `~/.config/clawd-throttle/config.json`

### Environment Variables

| Variable | Description |
|----------|-------------|
| `ANTHROPIC_API_KEY` | Anthropic API key |
| `GOOGLE_AI_API_KEY` | Google AI API key |
| `OPENAI_API_KEY` | OpenAI API key |
| `DEEPSEEK_API_KEY` | DeepSeek API key |
| `XAI_API_KEY` | xAI/Grok API key |
| `MOONSHOT_API_KEY` | Moonshot/Kimi API key |
| `MISTRAL_API_KEY` | Mistral API key |
| `OLLAMA_BASE_URL` | Ollama base URL (default: http://localhost:11434/v1) |
| `CLAWD_THROTTLE_MODE` | eco, standard, or performance |
| `CLAWD_THROTTLE_LOG_LEVEL` | debug, info, warn, error |
| `CLAWD_THROTTLE_HTTP` | Set to `true` to enable HTTP proxy |
| `CLAWD_THROTTLE_HTTP_PORT` | HTTP proxy port (default: 8484) |

## Requirements

- Node.js 18+
- At least one LLM provider API key (or Ollama running locally)

## Privacy

- Prompt content is never stored — only SHA-256 hashes in logs
- All data stays local in `~/.config/clawd-throttle/`
- API keys stored in your local config file or environment variables

## Development

```bash
npm run dev          # Watch mode
npm test             # Run tests
npm run stats        # View routing stats
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "liekzejaws",
  "slug": "clawd-throttle",
  "displayName": "Clawd Throttle",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1770843796904,
    "commit": "https://github.com/openclaw/skills/commit/e49d7d5bbf262a73928184f11b7f956ce275c690"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770612579499,
      "commit": "https://github.com/openclaw/skills/commit/8dd2d99195d8c488ddad15ae156d6b56a8ea04e9"
    }
  ]
}
```

### data/classifier-weights.json

```json
{
  "tokenCount": 0.20,
  "codePresence": 0.18,
  "reasoningMarkers": 0.18,
  "simpleIndicators": -0.15,
  "multiStepPatterns": 0.15,
  "questionCount": 0.07,
  "systemPromptSignals": 0.10,
  "conversationDepth": 0.10
}
```

### data/model-catalog.json

```json
{
  "models": [
    {
      "id": "gpt-5.2",
      "displayName": "GPT-5.2",
      "provider": "openai",
      "inputCostPerMTok": 1.75,
      "outputCostPerMTok": 14.00,
      "maxContextTokens": 128000
    },
    {
      "id": "gpt-5.1",
      "displayName": "GPT-5.1",
      "provider": "openai",
      "inputCostPerMTok": 1.25,
      "outputCostPerMTok": 10.00,
      "maxContextTokens": 128000
    },
    {
      "id": "gpt-5-mini",
      "displayName": "GPT-5 Mini",
      "provider": "openai",
      "inputCostPerMTok": 0.25,
      "outputCostPerMTok": 2.00,
      "maxContextTokens": 128000
    },
    {
      "id": "gpt-5-nano",
      "displayName": "GPT-5 Nano",
      "provider": "openai",
      "inputCostPerMTok": 0.05,
      "outputCostPerMTok": 0.40,
      "maxContextTokens": 128000
    },
    {
      "id": "gpt-4o",
      "displayName": "GPT-4o",
      "provider": "openai",
      "inputCostPerMTok": 2.50,
      "outputCostPerMTok": 10.00,
      "maxContextTokens": 128000
    },
    {
      "id": "gpt-4o-mini",
      "displayName": "GPT-4o Mini",
      "provider": "openai",
      "inputCostPerMTok": 0.15,
      "outputCostPerMTok": 0.60,
      "maxContextTokens": 128000
    },
    {
      "id": "o3",
      "displayName": "o3",
      "provider": "openai",
      "inputCostPerMTok": 2.00,
      "outputCostPerMTok": 8.00,
      "maxContextTokens": 200000
    },
    {
      "id": "claude-opus-4-6",
      "displayName": "Claude Opus 4.6",
      "provider": "anthropic",
      "inputCostPerMTok": 5.00,
      "outputCostPerMTok": 25.00,
      "maxContextTokens": 200000
    },
    {
      "id": "claude-opus-4-5",
      "displayName": "Claude Opus 4.5",
      "provider": "anthropic",
      "inputCostPerMTok": 5.00,
      "outputCostPerMTok": 25.00,
      "maxContextTokens": 200000
    },
    {
      "id": "claude-sonnet-4-5",
      "displayName": "Claude Sonnet 4.5",
      "provider": "anthropic",
      "inputCostPerMTok": 3.00,
      "outputCostPerMTok": 15.00,
      "maxContextTokens": 200000
    },
    {
      "id": "claude-haiku-4-5",
      "displayName": "Claude Haiku 4.5",
      "provider": "anthropic",
      "inputCostPerMTok": 1.00,
      "outputCostPerMTok": 5.00,
      "maxContextTokens": 200000
    },
    {
      "id": "claude-haiku-3-5",
      "displayName": "Claude Haiku 3.5",
      "provider": "anthropic",
      "inputCostPerMTok": 0.80,
      "outputCostPerMTok": 4.00,
      "maxContextTokens": 200000
    },
    {
      "id": "gemini-2.5-pro",
      "displayName": "Gemini 2.5 Pro",
      "provider": "google",
      "inputCostPerMTok": 1.25,
      "outputCostPerMTok": 10.00,
      "maxContextTokens": 1048576
    },
    {
      "id": "gemini-2.5-flash",
      "displayName": "Gemini 2.5 Flash",
      "provider": "google",
      "inputCostPerMTok": 0.30,
      "outputCostPerMTok": 2.50,
      "maxContextTokens": 1048576
    },
    {
      "id": "deepseek-chat",
      "displayName": "DeepSeek V3",
      "provider": "deepseek",
      "inputCostPerMTok": 0.30,
      "outputCostPerMTok": 1.20,
      "maxContextTokens": 128000
    },
    {
      "id": "deepseek-reasoner",
      "displayName": "DeepSeek R1",
      "provider": "deepseek",
      "inputCostPerMTok": 0.70,
      "outputCostPerMTok": 2.50,
      "maxContextTokens": 128000
    },
    {
      "id": "grok-4-0709",
      "displayName": "Grok 4",
      "provider": "xai",
      "inputCostPerMTok": 3.00,
      "outputCostPerMTok": 15.00,
      "maxContextTokens": 256000
    },
    {
      "id": "grok-3",
      "displayName": "Grok 3",
      "provider": "xai",
      "inputCostPerMTok": 3.00,
      "outputCostPerMTok": 15.00,
      "maxContextTokens": 131072
    },
    {
      "id": "grok-3-mini",
      "displayName": "Grok 3 Mini",
      "provider": "xai",
      "inputCostPerMTok": 0.30,
      "outputCostPerMTok": 0.50,
      "maxContextTokens": 131072
    },
    {
      "id": "grok-4-1-fast-non-reasoning",
      "displayName": "Grok 4.1 Fast",
      "provider": "xai",
      "inputCostPerMTok": 0.20,
      "outputCostPerMTok": 0.50,
      "maxContextTokens": 2000000
    },
    {
      "id": "kimi-k2.5",
      "displayName": "Kimi K2.5",
      "provider": "moonshot",
      "inputCostPerMTok": 0.60,
      "outputCostPerMTok": 3.00,
      "maxContextTokens": 131072
    },
    {
      "id": "kimi-k2-thinking",
      "displayName": "Kimi K2 Thinking",
      "provider": "moonshot",
      "inputCostPerMTok": 0.60,
      "outputCostPerMTok": 3.00,
      "maxContextTokens": 131072
    },
    {
      "id": "mistral-large",
      "displayName": "Mistral Large",
      "provider": "mistral",
      "inputCostPerMTok": 2.00,
      "outputCostPerMTok": 6.00,
      "maxContextTokens": 128000
    },
    {
      "id": "mistral-small",
      "displayName": "Mistral Small",
      "provider": "mistral",
      "inputCostPerMTok": 0.10,
      "outputCostPerMTok": 0.30,
      "maxContextTokens": 128000
    },
    {
      "id": "codestral",
      "displayName": "Codestral",
      "provider": "mistral",
      "inputCostPerMTok": 0.30,
      "outputCostPerMTok": 0.90,
      "maxContextTokens": 256000
    },
    {
      "id": "ollama-default",
      "displayName": "Ollama (Local)",
      "provider": "ollama",
      "inputCostPerMTok": 0.00,
      "outputCostPerMTok": 0.00,
      "maxContextTokens": 128000
    }
  ]
}
```

### data/routing-table.json

```json
{
  "eco": {
    "simple":   ["grok-4-1-fast-non-reasoning", "gemini-2.5-flash", "gpt-5-nano", "mistral-small", "ollama-default"],
    "standard": ["gemini-2.5-flash", "grok-4-1-fast-non-reasoning", "gpt-4o-mini", "deepseek-chat"],
    "complex":  ["claude-haiku-4-5", "deepseek-reasoner", "kimi-k2.5", "grok-3-mini"]
  },
  "standard": {
    "simple":   ["grok-4-1-fast-non-reasoning", "gemini-2.5-flash", "claude-haiku-4-5", "gpt-4o-mini"],
    "standard": ["claude-haiku-4-5", "grok-4-1-fast-non-reasoning", "gemini-2.5-flash", "deepseek-chat"],
    "complex":  ["claude-sonnet-4-5", "claude-haiku-4-5", "gpt-5.1", "deepseek-reasoner"]
  },
  "gigachad": {
    "simple":   ["claude-haiku-4-5", "grok-4-1-fast-non-reasoning", "gemini-2.5-flash"],
    "standard": ["claude-sonnet-4-5", "claude-haiku-4-5", "gpt-5.1", "grok-4-0709"],
    "complex":  ["claude-opus-4-6", "claude-sonnet-4-5", "gpt-5.2", "o3"]
  }
}
```

### package.json

```json
{
  "name": "clawd-throttle-skill",
  "version": "2.0.0",
  "description": "OpenClaw skill that routes LLM requests to the cheapest capable model based on prompt complexity",
  "type": "module",
  "main": "src/index.ts",
  "scripts": {
    "start": "tsx src/index.ts",
    "dev": "tsx watch src/index.ts",
    "stats": "tsx src/cli.ts",
    "test": "vitest run",
    "test:watch": "vitest",
    "setup": "powershell -ExecutionPolicy Bypass -File scripts/setup.ps1",
    "setup:unix": "bash scripts/setup.sh"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.22.0",
    "zod": "^3.25.0"
  },
  "devDependencies": {
    "tsx": "^4.19.0",
    "typescript": "^5.6.0",
    "vitest": "^2.1.0"
  }
}
```

### scripts/setup.sh

```shell
#!/bin/bash
set -e

echo ""
echo "=== Clawd Throttle Setup ==="
echo "Universal LLM Cost Optimizer — 8 providers, 30+ models"
echo ""

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "Error: Node.js 18+ is required. Install from https://nodejs.org/"
    exit 1
fi

echo "Node.js version: $(node --version)"

# Install dependencies
echo ""
echo "Installing dependencies..."
npm install

echo ""
echo "Dependencies installed."

# --- Provider API Keys (all optional) ---
echo ""
echo "Configure your LLM providers (all optional — press Enter to skip):"
echo "You only need ONE provider to get started."
echo ""

# Anthropic
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "[Anthropic] Claude Opus, Sonnet, Haiku"
    echo "  Get a key at: https://console.anthropic.com/settings/keys"
    read -rp "  ANTHROPIC_API_KEY: " ANTHROPIC_API_KEY
    [ -n "$ANTHROPIC_API_KEY" ] && export ANTHROPIC_API_KEY
else
    echo "[Anthropic] Key found in environment."
fi

# Google
if [ -z "$GOOGLE_AI_API_KEY" ]; then
    echo "[Google] Gemini 2.5 Pro, Flash, Flash-Lite"
    echo "  Get a key at: https://aistudio.google.com/app/apikey"
    read -rp "  GOOGLE_AI_API_KEY: " GOOGLE_AI_API_KEY
    [ -n "$GOOGLE_AI_API_KEY" ] && export GOOGLE_AI_API_KEY
else
    echo "[Google] Key found in environment."
fi

# OpenAI
if [ -z "$OPENAI_API_KEY" ]; then
    echo "[OpenAI] GPT-5.2, GPT-5.1, GPT-5-mini, o3"
    echo "  Get a key at: https://platform.openai.com/api-keys"
    read -rp "  OPENAI_API_KEY: " OPENAI_API_KEY
    [ -n "$OPENAI_API_KEY" ] && export OPENAI_API_KEY
else
    echo "[OpenAI] Key found in environment."
fi

# DeepSeek
if [ -z "$DEEPSEEK_API_KEY" ]; then
    echo "[DeepSeek] DeepSeek-Chat, DeepSeek-Reasoner"
    echo "  Get a key at: https://platform.deepseek.com/api-keys"
    read -rp "  DEEPSEEK_API_KEY: " DEEPSEEK_API_KEY
    [ -n "$DEEPSEEK_API_KEY" ] && export DEEPSEEK_API_KEY
else
    echo "[DeepSeek] Key found in environment."
fi

# xAI
if [ -z "$XAI_API_KEY" ]; then
    echo "[xAI] Grok-4, Grok-3, Grok-3-mini"
    echo "  Get a key at: https://console.x.ai/"
    read -rp "  XAI_API_KEY: " XAI_API_KEY
    [ -n "$XAI_API_KEY" ] && export XAI_API_KEY
else
    echo "[xAI] Key found in environment."
fi

# Moonshot
if [ -z "$MOONSHOT_API_KEY" ]; then
    echo "[Moonshot] Kimi K2.5, K2-thinking"
    echo "  Get a key at: https://platform.moonshot.ai/console/api-keys"
    read -rp "  MOONSHOT_API_KEY: " MOONSHOT_API_KEY
    [ -n "$MOONSHOT_API_KEY" ] && export MOONSHOT_API_KEY
else
    echo "[Moonshot] Key found in environment."
fi

# Mistral
if [ -z "$MISTRAL_API_KEY" ]; then
    echo "[Mistral] Mistral Large, Small, Codestral"
    echo "  Get a key at: https://console.mistral.ai/api-keys"
    read -rp "  MISTRAL_API_KEY: " MISTRAL_API_KEY
    [ -n "$MISTRAL_API_KEY" ] && export MISTRAL_API_KEY
else
    echo "[Mistral] Key found in environment."
fi

# Ollama
echo "[Ollama] Local models (no API key needed)"
if [ -z "$OLLAMA_BASE_URL" ]; then
    echo "  Default: http://localhost:11434/v1"
    read -rp "  OLLAMA_BASE_URL (press Enter for default): " OLLAMA_BASE_URL
    [ -n "$OLLAMA_BASE_URL" ] && export OLLAMA_BASE_URL
else
    echo "  Base URL: $OLLAMA_BASE_URL"
fi

# Count configured
CONFIGURED=1  # Ollama is always available
[ -n "$ANTHROPIC_API_KEY" ]  && CONFIGURED=$((CONFIGURED + 1))
[ -n "$GOOGLE_AI_API_KEY" ]  && CONFIGURED=$((CONFIGURED + 1))
[ -n "$OPENAI_API_KEY" ]     && CONFIGURED=$((CONFIGURED + 1))
[ -n "$DEEPSEEK_API_KEY" ]   && CONFIGURED=$((CONFIGURED + 1))
[ -n "$XAI_API_KEY" ]        && CONFIGURED=$((CONFIGURED + 1))
[ -n "$MOONSHOT_API_KEY" ]   && CONFIGURED=$((CONFIGURED + 1))
[ -n "$MISTRAL_API_KEY" ]    && CONFIGURED=$((CONFIGURED + 1))

echo ""
echo "$CONFIGURED provider(s) configured (including Ollama)."

# Create config directory
CONFIG_DIR="${CLAWD_THROTTLE_CONFIG_DIR:-$HOME/.config/clawd-throttle}"
mkdir -p "$CONFIG_DIR"
echo ""
echo "Config directory: $CONFIG_DIR"

# Select routing mode
echo ""
echo "Select your default routing mode:"
echo ""
echo "  1. eco          Cheapest models first. Great for high-volume, simple tasks."
echo "  2. standard     Balanced. Cost-effective mix of quality and savings."
echo "  3. performance  Best quality. Premium models for complex reasoning."
echo ""
read -rp "Enter choice [1/2/3] (default: 2): " CHOICE
case "$CHOICE" in
    1) MODE="eco" ;;
    3) MODE="performance" ;;
    *) MODE="standard" ;;
esac

# Write config.json
cat > "$CONFIG_DIR/config.json" << CONFIGEOF
{
  "mode": "$MODE",
  "logging": {
    "level": "info",
    "logFilePath": "$CONFIG_DIR/routing.jsonl"
  },
  "classifier": {
    "weightsPath": "",
    "thresholds": {
      "simpleMax": 0.30,
      "complexMin": 0.65
    }
  },
  "modelCatalogPath": ""
}
CONFIGEOF

# Append provider sections only if keys were provided
# (The env vars will be picked up at runtime regardless)

echo ""
echo "Configuration saved to: $CONFIG_DIR/config.json"
echo "Routing mode: $MODE"
echo ""
echo "Tip: Set API keys as environment variables for automatic pickup:"
echo "  export ANTHROPIC_API_KEY=sk-..."
echo "  export OPENAI_API_KEY=sk-..."
echo "  export GOOGLE_AI_API_KEY=..."
echo ""
echo "Setup complete! To start:"
echo "  npm start               # MCP stdio server"
echo "  npm start -- --http     # MCP + HTTP proxy"
echo "  npm start -- --http-only # HTTP proxy only"
echo ""
```

### src/classifier/dimensions.ts

```typescript
interface Breakpoint {
  value: number;
  score: number;
}

function interpolateBreakpoints(value: number, breakpoints: Breakpoint[]): number {
  if (value <= breakpoints[0]!.value) return breakpoints[0]!.score;
  if (value >= breakpoints[breakpoints.length - 1]!.value) return breakpoints[breakpoints.length - 1]!.score;

  for (let i = 0; i < breakpoints.length - 1; i++) {
    const low = breakpoints[i]!;
    const high = breakpoints[i + 1]!;
    if (value >= low.value && value <= high.value) {
      const ratio = (value - low.value) / (high.value - low.value);
      return low.score + ratio * (high.score - low.score);
    }
  }

  return breakpoints[breakpoints.length - 1]!.score;
}

export function scoreTokenCount(text: string): number {
  const estimatedTokens = Math.ceil(text.length / 4);

  return interpolateBreakpoints(estimatedTokens, [
    { value: 50, score: 0.00 },
    { value: 200, score: 0.15 },
    { value: 500, score: 0.30 },
    { value: 1000, score: 0.50 },
    { value: 3000, score: 0.70 },
    { value: 8000, score: 0.85 },
    { value: 16000, score: 1.00 },
  ]);
}

export function scoreCodePresence(text: string): number {
  let score = 0;

  const fencedBlocks = (text.match(/```[\s\S]*?```/g) || []).length;
  score += Math.min(0.60, fencedBlocks * 0.30);

  const inlineCode = (text.match(/`[^`]+`/g) || []).length;
  score += Math.min(0.20, inlineCode * 0.05);

  const keywords = (text.match(
    /\b(function|const|let|var|class|import|export|return|async|await|def|fn|pub|struct|impl|enum|interface|type|module|require|yield|throw|catch|try|finally|for|while|if|else|switch|case)\b/g
  ) || []).length;
  score += Math.min(0.30, keywords * 0.03);

  const syntaxChars = (text.match(/[{}\[\]();=><|&]/g) || []).length;
  score += Math.min(0.20, syntaxChars * 0.005);

  const fileExts = (text.match(/\.\b(ts|tsx|js|jsx|py|rs|go|java|cpp|c|rb|sh|sql|css|html|json|yaml|yml|toml|xml)\b/g) || []).length;
  score += Math.min(0.30, fileExts * 0.10);

  return Math.min(1.0, score);
}

export function scoreReasoningMarkers(text: string): number {
  let score = 0;

  const analyticalHits = (text.match(
    /\b(explain|analyze|compare|evaluate|assess|critique|reason|trade-?offs?|pros?\s+and\s+cons?|implications?|consequences?|consider|weigh|differentiate|contrast|justify)\b/gi
  ) || []).length;
  score += Math.min(0.50, analyticalHits * 0.08);

  const cotHits = (text.match(
    /\b(step[- ]by[- ]step|think through|break down|work through|let'?s think|chain of thought|think carefully|think about this|reasoning)\b/gi
  ) || []).length;
  score += Math.min(0.60, cotHits * 0.20);

  const debugHits = (text.match(
    /\b(debug|diagnose|troubleshoot|root cause|investigate|figure out why|what went wrong|what's? causing)\b/gi
  ) || []).length;
  score += Math.min(0.40, debugHits * 0.12);

  const whyHowHits = (text.match(
    /\b(why\s+(does|did|is|are|do|would|should|doesn't|isn't|can't))\b|\b(how\s+does|how\s+do|how\s+would|how\s+can)\b/gi
  ) || []).length;
  score += Math.min(0.30, whyHowHits * 0.12);

  return Math.min(1.0, score);
}

export function scoreSimpleIndicators(text: string): number {
  const trimmed = text.trim();

  if (/^(hi|hello|hey|thanks|thank you|ok|okay|yes|no|sure|got it|sounds good|great|cool|nice|yep|nope|nah)[.!?\s]*$/i.test(trimmed)) {
    return 1.0;
  }

  let score = 0;

  if (trimmed.length < 40) score += 0.35;
  else if (trimmed.length < 80) score += 0.25;
  else if (trimmed.length < 150) score += 0.10;

  const simpleTaskHits = (trimmed.match(
    /\b(translate|convert|format|summarize|tldr|tl;dr|what is|define|list|name|spell|count|repeat|echo|quote)\b/gi
  ) || []).length;
  score += Math.min(0.60, simpleTaskHits * 0.15);

  const simpleAdjHits = (trimmed.match(
    /\b(quick|brief|short|simple|one-?liner|fast|easy|basic|straightforward)\b/gi
  ) || []).length;
  score += Math.min(0.40, simpleAdjHits * 0.10);

  if (!trimmed.includes('?')) {
    score += 0.05;
  }

  const sentenceCount = trimmed.split(/[.!?]+/).filter(s => s.trim().length > 0).length;
  if (sentenceCount <= 1) score += 0.10;

  return Math.min(1.0, score);
}

export function scoreMultiStepPatterns(text: string): number {
  let score = 0;

  const seqHits = (text.match(
    /\b(first|then|next|after that|finally|lastly|step\s*\d+|phase\s*\d+|part\s*\d+)\b/gi
  ) || []).length;
  score += Math.min(0.50, seqHits * 0.10);

  const addHits = (text.match(
    /\b(and then|also|additionally|furthermore|moreover|as well as|on top of that|in addition|plus)\b/gi
  ) || []).length;
  score += Math.min(0.30, addHits * 0.06);

  const numberedItems = (text.match(/^\s*\d+[.)]\s/gm) || []).length;
  score += Math.min(0.40, numberedItems * 0.08);

  const bulletItems = (text.match(/^\s*[-*+]\s/gm) || []).length;
  score += Math.min(0.30, bulletItems * 0.06);

  const buildHits = (text.match(
    /\b(implement|build|create|design|architect|refactor|migrate|restructure|rewrite|overhaul|set up|configure|deploy|integrate)\b/gi
  ) || []).length;
  score += Math.min(0.40, buildHits * 0.10);

  return Math.min(1.0, score);
}

export function scoreQuestionCount(text: string): number {
  const explicitQuestions = (text.match(/\?/g) || []).length;

  let score = interpolateBreakpoints(explicitQuestions, [
    { value: 0, score: 0.00 },
    { value: 1, score: 0.15 },
    { value: 2, score: 0.30 },
    { value: 3, score: 0.50 },
    { value: 4, score: 0.70 },
    { value: 5, score: 0.85 },
    { value: 7, score: 1.00 },
  ]);

  const implicitHits = (text.match(
    /(?:^|\.\s+)(how|why|what|when|where|which|who|whom|whose|can|could|would|should|is|are|do|does|did|will|shall)\s/gim
  ) || []).length;
  score += Math.min(0.30, implicitHits * 0.08);

  return Math.min(1.0, score);
}

export function scoreSystemPromptSignals(systemPrompt?: string): number {
  if (!systemPrompt || systemPrompt.trim().length === 0) {
    return 0.0;
  }

  let score = 0;
  const len = systemPrompt.length;

  if (len <= 100) score += 0.10;
  else if (len <= 500) score += 0.25;
  else if (len <= 2000) score += 0.45;
  else if (len <= 5000) score += 0.65;
  else score += 0.80;

  const structuredHits = (systemPrompt.match(
    /\b(json|schema|structured|format:|output format|xml|markdown table|csv|typescript interface|response format)\b/gi
  ) || []).length;
  score += Math.min(0.20, structuredHits * 0.08);

  const roleHits = (systemPrompt.match(
    /\b(you are|act as|your role|persona|character|behave as|you're a|you will act)\b/gi
  ) || []).length;
  score += Math.min(0.15, roleHits * 0.08);

  const constraintHits = (systemPrompt.match(
    /\b(you must|you must not|never|always|do not|don't|required|forbidden|mandatory|constraint|rule:|important:)\b/gi
  ) || []).length;
  score += Math.min(0.15, constraintHits * 0.04);

  return Math.min(1.0, score);
}

export function scoreConversationDepth(messageCount?: number): number {
  if (messageCount === undefined || messageCount <= 1) return 0.0;

  return interpolateBreakpoints(messageCount, [
    { value: 1, score: 0.00 },
    { value: 3, score: 0.10 },
    { value: 6, score: 0.25 },
    { value: 10, score: 0.45 },
    { value: 20, score: 0.65 },
    { value: 50, score: 0.85 },
    { value: 100, score: 1.00 },
  ]);
}
```

### src/classifier/engine.ts

```typescript
import fs from 'node:fs';
import { performance } from 'node:perf_hooks';
import type {
  ClassificationResult,
  ClassificationMeta,
  DimensionScores,
  DimensionWeights,
  ComplexityTier,
} from './types.js';
import {
  scoreTokenCount,
  scoreCodePresence,
  scoreReasoningMarkers,
  scoreSimpleIndicators,
  scoreMultiStepPatterns,
  scoreQuestionCount,
  scoreSystemPromptSignals,
  scoreConversationDepth,
} from './dimensions.js';

const DEFAULT_WEIGHTS: DimensionWeights = {
  tokenCount: 0.20,
  codePresence: 0.15,
  reasoningMarkers: 0.18,
  simpleIndicators: -0.15,
  multiStepPatterns: 0.15,
  questionCount: 0.07,
  systemPromptSignals: 0.10,
  conversationDepth: 0.10,
};

export function loadWeights(weightsPath: string): DimensionWeights {
  if (!weightsPath || !fs.existsSync(weightsPath)) {
    return { ...DEFAULT_WEIGHTS };
  }
  const raw = fs.readFileSync(weightsPath, 'utf-8');
  return JSON.parse(raw) as DimensionWeights;
}

export function classifyPrompt(
  text: string,
  meta: ClassificationMeta,
  weights: DimensionWeights,
  thresholds: { simpleMax: number; complexMin: number },
): ClassificationResult {
  const t0 = performance.now();

  const dimensions: DimensionScores = {
    tokenCount: scoreTokenCount(text),
    codePresence: scoreCodePresence(text),
    reasoningMarkers: scoreReasoningMarkers(text),
    simpleIndicators: scoreSimpleIndicators(text),
    multiStepPatterns: scoreMultiStepPatterns(text),
    questionCount: scoreQuestionCount(text),
    systemPromptSignals: scoreSystemPromptSignals(meta.systemPrompt),
    conversationDepth: scoreConversationDepth(meta.messageCount),
  };

  let composite = 0;
  const keys = Object.keys(weights) as (keyof DimensionWeights)[];
  for (const key of keys) {
    composite += dimensions[key] * weights[key];
  }

  composite = Math.max(0, Math.min(1, composite));

  let tier: ComplexityTier;
  if (composite <= thresholds.simpleMax) {
    tier = 'simple';
  } else if (composite >= thresholds.complexMin) {
    tier = 'complex';
  } else {
    tier = 'standard';
  }

  const t1 = performance.now();

  return {
    tier,
    score: composite,
    dimensions,
    classifiedInMs: t1 - t0,
  };
}
```

### src/classifier/types.ts

```typescript
export type ComplexityTier = 'simple' | 'standard' | 'complex';

export interface DimensionScores {
  tokenCount: number;
  codePresence: number;
  reasoningMarkers: number;
  simpleIndicators: number;
  multiStepPatterns: number;
  questionCount: number;
  systemPromptSignals: number;
  conversationDepth: number;
}

export interface DimensionWeights {
  tokenCount: number;
  codePresence: number;
  reasoningMarkers: number;
  simpleIndicators: number;
  multiStepPatterns: number;
  questionCount: number;
  systemPromptSignals: number;
  conversationDepth: number;
}

export interface ClassificationMeta {
  messageCount?: number;
  systemPrompt?: string;
}

export interface ClassificationResult {
  tier: ComplexityTier;
  score: number;
  dimensions: DimensionScores;
  classifiedInMs: number;
}
```

### src/cli.ts

```typescript
import { parseArgs } from 'node:util';
import { loadConfig } from './config/index.js';
import { LogReader } from './logging/reader.js';
import { computeStats, formatStatsTable } from './logging/stats.js';

const { values } = parseArgs({
  options: {
    days: { type: 'string', short: 'd', default: '30' },
    format: { type: 'string', short: 'f', default: 'table' },
    help: { type: 'boolean', short: 'h', default: false },
  },
  strict: false,
});

if (values.help) {
  console.log(`
Clawd Throttle - Routing Statistics

Usage: npm run stats -- [options]

Options:
  -d, --days <n>       Lookback period in days (default: 30)
  -f, --format <fmt>   Output format: table or json (default: table)
  -h, --help           Show this help message

Examples:
  npm run stats                     Show last 30 days (table)
  npm run stats -- -d 7             Show last 7 days
  npm run stats -- -f json          Output as JSON
  npm run stats -- -d 90 -f json    Last 90 days as JSON
`);
  process.exit(0);
}

const config = loadConfig();
const reader = new LogReader(config.logging.logFilePath);

const days = parseInt(values.days as string, 10) || 30;
const since = new Date();
since.setDate(since.getDate() - days);

const entries = reader.readSince(since.toISOString());
const stats = computeStats(entries);

if (values.format === 'json') {
  console.log(JSON.stringify(stats, null, 2));
} else {
  console.log(formatStatsTable(stats, days));
}
```

### src/config/defaults.ts

```typescript
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';
import type { ThrottleConfig } from './types.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const projectRoot = path.resolve(__dirname, '..', '..');

const configDir = process.env['CLAWD_THROTTLE_CONFIG_DIR']
  ?? path.join(os.homedir(), '.config', 'clawd-throttle');

export const defaults: ThrottleConfig = {
  mode: 'standard',
  anthropic: {
    apiKey: '',
    baseUrl: 'https://api.anthropic.com',
    authType: 'auto',
  },
  google: {
    apiKey: '',
    baseUrl: 'https://generativelanguage.googleapis.com',
  },
  openai: {
    apiKey: '',
    baseUrl: 'https://api.openai.com/v1',
  },
  deepseek: {
    apiKey: '',
    baseUrl: 'https://api.deepseek.com/v1',
  },
  xai: {
    apiKey: '',
    baseUrl: 'https://api.x.ai/v1',
  },
  moonshot: {
    apiKey: '',
    baseUrl: 'https://api.moonshot.ai/v1',
  },
  mistral: {
    apiKey: '',
    baseUrl: 'https://api.mistral.ai/v1',
  },
  ollama: {
    apiKey: '',
    baseUrl: 'http://localhost:11434/v1',
  },
  logging: {
    level: 'info',
    logFilePath: path.join(configDir, 'routing.jsonl'),
  },
  classifier: {
    weightsPath: path.join(projectRoot, 'data', 'classifier-weights.json'),
    thresholds: {
      simpleMax: 0.30,
      complexMin: 0.65,
    },
  },
  modelCatalogPath: path.join(projectRoot, 'data', 'model-catalog.json'),
  routingTablePath: path.join(projectRoot, 'data', 'routing-table.json'),
  http: {
    port: 8484,
    enabled: false,
  },
};

export { configDir };
```

### src/config/index.ts

```typescript
import fs from 'node:fs';
import path from 'node:path';
import type { ThrottleConfig } from './types.js';
import { defaults, configDir } from './defaults.js';

const configFilePath = path.join(configDir, 'config.json');

function deepMerge<T extends Record<string, unknown>>(base: T, override: Partial<T>): T {
  const result = { ...base };
  for (const key of Object.keys(override) as (keyof T)[]) {
    const val = override[key];
    if (val !== undefined && val !== null && typeof val === 'object' && !Array.isArray(val)) {
      result[key] = deepMerge(
        result[key] as Record<string, unknown>,
        val as Record<string, unknown>,
      ) as T[keyof T];
    } else if (val !== undefined) {
      result[key] = val as T[keyof T];
    }
  }
  return result;
}

export function loadConfig(): ThrottleConfig {
  let fileConfig: Partial<ThrottleConfig> = {};

  if (fs.existsSync(configFilePath)) {
    const raw = fs.readFileSync(configFilePath, 'utf-8');
    fileConfig = JSON.parse(raw) as Partial<ThrottleConfig>;
  }

  const config = deepMerge(defaults as unknown as Record<string, unknown>, fileConfig as Record<string, unknown>) as unknown as ThrottleConfig;

  // Migrate legacy 'performance' mode → 'gigachad'
  if ((config as Record<string, unknown>).mode === 'performance') {
    config.mode = 'gigachad';
  }

  // Provider API keys
  if (process.env['ANTHROPIC_API_KEY']) {
    config.anthropic.apiKey = process.env['ANTHROPIC_API_KEY'];
  }
  if (process.env['ANTHROPIC_AUTH_TYPE']) {
    const envAuthType = process.env['ANTHROPIC_AUTH_TYPE'];
    if (envAuthType === 'api-key' || envAuthType === 'bearer' || envAuthType === 'auto') {
      config.anthropic.authType = envAuthType;
    }
  }
  if (process.env['ANTHROPIC_BASE_URL']) {
    config.anthropic.baseUrl = process.env['ANTHROPIC_BASE_URL'];
  }
  if (process.env['GOOGLE_AI_API_KEY']) {
    config.google.apiKey = process.env['GOOGLE_AI_API_KEY'];
  }
  if (process.env['OPENAI_API_KEY']) {
    config.openai.apiKey = process.env['OPENAI_API_KEY'];
  }
  if (process.env['DEEPSEEK_API_KEY']) {
    config.deepseek.apiKey = process.env['DEEPSEEK_API_KEY'];
  }
  if (process.env['XAI_API_KEY']) {
    config.xai.apiKey = process.env['XAI_API_KEY'];
  }
  if (process.env['MOONSHOT_API_KEY']) {
    config.moonshot.apiKey = process.env['MOONSHOT_API_KEY'];
  }
  if (process.env['MISTRAL_API_KEY']) {
    config.mistral.apiKey = process.env['MISTRAL_API_KEY'];
  }
  if (process.env['OLLAMA_BASE_URL']) {
    config.ollama.baseUrl = process.env['OLLAMA_BASE_URL'];
  }

  // Routing and general settings
  if (process.env['CLAWD_THROTTLE_MODE']) {
    const envMode = process.env['CLAWD_THROTTLE_MODE'];
    if (envMode === 'eco' || envMode === 'standard' || envMode === 'gigachad') {
      config.mode = envMode;
    }
  }
  if (process.env['CLAWD_THROTTLE_LOG_LEVEL']) {
    config.logging.level = process.env['CLAWD_THROTTLE_LOG_LEVEL'] as ThrottleConfig['logging']['level'];
  }
  if (process.env['CLAWD_THROTTLE_HTTP'] === 'true' || process.env['CLAWD_THROTTLE_HTTP'] === '1') {
    config.http.enabled = true;
  }
  if (process.env['CLAWD_THROTTLE_HTTP_PORT']) {
    const port = parseInt(process.env['CLAWD_THROTTLE_HTTP_PORT'], 10);
    if (!isNaN(port) && port > 0 && port < 65536) {
      config.http.port = port;
    }
  }

  return config;
}

export function saveConfig(partial: Partial<ThrottleConfig>): void {
  fs.mkdirSync(configDir, { recursive: true });
  const existing = fs.existsSync(configFilePath)
    ? JSON.parse(fs.readFileSync(configFilePath, 'utf-8')) as Partial<ThrottleConfig>
    : {};
  const merged = deepMerge(existing as Record<string, unknown>, partial as Record<string, unknown>);
  fs.writeFileSync(configFilePath, JSON.stringify(merged, null, 2), 'utf-8');
}

export { configDir };
export type { ThrottleConfig } from './types.js';
export type { RoutingMode, LogLevel } from './types.js';
```

### src/config/types.ts

```typescript
export type RoutingMode = 'eco' | 'standard' | 'gigachad';

export type LogLevel = 'debug' | 'info' | 'warn' | 'error';

export interface ThrottleConfig {
  mode: RoutingMode;

  anthropic: {
    apiKey: string;
    baseUrl: string;
    authType: 'api-key' | 'bearer' | 'auto';
  };

  google: {
    apiKey: string;
    baseUrl: string;
  };

  openai: {
    apiKey: string;
    baseUrl: string;
  };

  deepseek: {
    apiKey: string;
    baseUrl: string;
  };

  xai: {
    apiKey: string;
    baseUrl: string;
  };

  moonshot: {
    apiKey: string;
    baseUrl: string;
  };

  mistral: {
    apiKey: string;
    baseUrl: string;
  };

  ollama: {
    apiKey: string;
    baseUrl: string;
  };

  logging: {
    level: LogLevel;
    logFilePath: string;
  };

  classifier: {
    weightsPath: string;
    thresholds: {
      simpleMax: number;
      complexMin: number;
    };
  };

  modelCatalogPath: string;
  routingTablePath: string;

  http: {
    port: number;
    enabled: boolean;
  };
}
```

### src/index.ts

```typescript
import { parseArgs } from 'node:util';
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { loadConfig } from './config/index.js';
import { setLogLevel, createLogger } from './utils/logger.js';
import { ModelRegistry, loadRoutingTable } from './router/model-registry.js';
import { LogWriter } from './logging/writer.js';
import { LogReader } from './logging/reader.js';
import { loadWeights } from './classifier/engine.js';
import { registerTools } from './server/tools.js';
import { registerResources } from './server/resources.js';
import { registerPrompts } from './server/prompts.js';

const log = createLogger('main');

const { values: flags } = parseArgs({
  options: {
    http: { type: 'boolean', default: false },
    'http-only': { type: 'boolean', default: false },
  },
  strict: false,
});

async function main(): Promise<void> {
  log.info('Clawd Throttle starting...');

  // 1. Load configuration
  const config = loadConfig();
  setLogLevel(config.logging.level);
  log.info(`Configuration loaded. Mode: ${config.mode}`);

  // 2. Initialize model registry
  const registry = new ModelRegistry(config.modelCatalogPath);

  // 3. Validate at least one provider is configured
  const configured = registry.getConfiguredProviders(config);
  if (configured.length === 0) {
    log.error(
      'No provider API keys configured. Set at least one: ' +
      'ANTHROPIC_API_KEY, GOOGLE_AI_API_KEY, OPENAI_API_KEY, DEEPSEEK_API_KEY, ' +
      'XAI_API_KEY, MOONSHOT_API_KEY, MISTRAL_API_KEY, or configure Ollama.',
    );
    process.exit(1);
  }
  log.info(`Configured providers: ${configured.join(', ')}`);

  // 4. Load routing table
  const routingTable = loadRoutingTable(config.routingTablePath);

  // 5. Initialize classifier weights
  const weights = loadWeights(config.classifier.weightsPath);

  // 6. Initialize logging
  const logWriter = new LogWriter(config.logging.logFilePath);
  const logReader = new LogReader(config.logging.logFilePath);
  log.info(`Routing log: ${config.logging.logFilePath}`);

  // 7. Start HTTP proxy if enabled
  const httpEnabled = config.http.enabled || flags.http || flags['http-only'];
  if (httpEnabled) {
    const { createHttpProxy } = await import('./server/http-proxy.js');
    const httpServer = createHttpProxy({ config, registry, weights, logWriter, logReader, routingTable });
    httpServer.listen(config.http.port, () => {
      log.info(`HTTP proxy listening on http://localhost:${config.http.port}`);
    });
  }

  // 8. Start MCP stdio server (unless --http-only)
  if (!flags['http-only']) {
    const server = new McpServer({
      name: 'clawd-throttle',
      version: '1.0.0',
    });

    registerTools(server, config, registry, weights, logWriter, logReader, routingTable);
    registerResources(server, config, logReader);
    registerPrompts(server);
    log.info('MCP tools, resources, and prompts registered');

    const transport = new StdioServerTransport();
    await server.connect(transport);
    log.info('Clawd Throttle is running on stdio transport');
  }
}

main().catch((err) => {
  const log = createLogger('main');
  log.error('Fatal error during startup', err);
  process.exit(1);
});
```

### src/logging/reader.ts

```typescript
import fs from 'node:fs';
import type { RoutingLogEntry } from './types.js';
import { createLogger } from '../utils/logger.js';

const log = createLogger('log-reader');

export class LogReader {
  private logFilePath: string;

  constructor(logFilePath: string) {
    this.logFilePath = logFilePath;
  }

  readSince(sinceIso: string): RoutingLogEntry[] {
    if (!fs.existsSync(this.logFilePath)) return [];

    const results: RoutingLogEntry[] = [];
    const lines = fs.readFileSync(this.logFilePath, 'utf-8').split('\n');
    for (const line of lines) {
      if (!line.trim()) continue;
      try {
        const entry = JSON.parse(line) as RoutingLogEntry;
        if (entry.timestamp >= sinceIso) {
          results.push(entry);
        }
      } catch {
        log.warn('Skipping malformed log line');
      }
    }
    return results;
  }

  getEntryById(requestId: string): RoutingLogEntry | null {
    if (!fs.existsSync(this.logFilePath)) return null;

    const lines = fs.readFileSync(this.logFilePath, 'utf-8').split('\n');
    for (let i = lines.length - 1; i >= 0; i--) {
      const line = lines[i]!.trim();
      if (!line) continue;
      try {
        const entry = JSON.parse(line) as RoutingLogEntry;
        if (entry.requestId === requestId) return entry;
      } catch { /* skip */ }
    }
    return null;
  }

  tail(limit: number): RoutingLogEntry[] {
    if (!fs.existsSync(this.logFilePath)) return [];

    const lines = fs.readFileSync(this.logFilePath, 'utf-8').split('\n').filter(l => l.trim());
    const startIdx = Math.max(0, lines.length - limit);
    const results: RoutingLogEntry[] = [];
    for (let i = lines.length - 1; i >= startIdx; i--) {
      try {
        results.push(JSON.parse(lines[i]!) as RoutingLogEntry);
      } catch { /* skip */ }
    }
    return results;
  }
}
```

### src/logging/stats.ts

```typescript
import type { RoutingLogEntry, AggregateStats } from './types.js';
import type { ComplexityTier } from '../classifier/types.js';
import type { ModelSpec } from '../router/types.js';

/** Default baseline if none provided (legacy Opus pricing). */
const DEFAULT_BASELINE = { inputCostPerMTok: 5.00, outputCostPerMTok: 25.00, displayName: 'claude-opus-4-6' };

export function computeStats(
  entries: RoutingLogEntry[],
  baselineModel?: ModelSpec,
): AggregateStats {
  const baseline = baselineModel ?? DEFAULT_BASELINE as Pick<ModelSpec, 'inputCostPerMTok' | 'outputCostPerMTok' | 'displayName'>;
  const baselineName = baseline.displayName;

  if (entries.length === 0) {
    return {
      totalRequests: 0,
      totalCostUsd: 0,
      costIfAlwaysPremium: 0,
      baselineModel: baselineName,
      estimatedSavingsUsd: 0,
      savingsPercent: 0,
      modelDistribution: {},
      tierDistribution: { simple: 0, standard: 0, complex: 0 },
      periodStart: new Date().toISOString(),
      periodEnd: new Date().toISOString(),
      avgLatencyMs: 0,
    };
  }

  let totalCostUsd = 0;
  let costIfAlwaysPremium = 0;
  let totalLatencyMs = 0;

  const modelDist: Record<string, { count: number; costUsd: number }> = {};
  const tierDist: Record<ComplexityTier, number> = { simple: 0, standard: 0, complex: 0 };

  for (const entry of entries) {
    totalCostUsd += entry.estimatedCostUsd;
    totalLatencyMs += entry.latencyMs;

    costIfAlwaysPremium +=
      (entry.inputTokens / 1_000_000) * baseline.inputCostPerMTok +
      (entry.outputTokens / 1_000_000) * baseline.outputCostPerMTok;

    if (!modelDist[entry.selectedModel]) {
      modelDist[entry.selectedModel] = { count: 0, costUsd: 0 };
    }
    modelDist[entry.selectedModel]!.count++;
    modelDist[entry.selectedModel]!.costUsd += entry.estimatedCostUsd;

    tierDist[entry.tier]++;
  }

  const estimatedSavingsUsd = costIfAlwaysPremium - totalCostUsd;
  const savingsPercent = costIfAlwaysPremium > 0
    ? (estimatedSavingsUsd / costIfAlwaysPremium) * 100
    : 0;

  const modelDistFull: AggregateStats['modelDistribution'] = {};
  for (const [modelId, data] of Object.entries(modelDist)) {
    modelDistFull[modelId] = {
      count: data.count,
      costUsd: data.costUsd,
      percentOfRequests: (data.count / entries.length) * 100,
    };
  }

  const timestamps = entries.map(e => e.timestamp).sort();

  return {
    totalRequests: entries.length,
    totalCostUsd,
    costIfAlwaysPremium,
    baselineModel: baselineName,
    estimatedSavingsUsd,
    savingsPercent,
    modelDistribution: modelDistFull,
    tierDistribution: tierDist,
    periodStart: timestamps[0]!,
    periodEnd: timestamps[timestamps.length - 1]!,
    avgLatencyMs: Math.round(totalLatencyMs / entries.length),
  };
}

export function formatStatsTable(stats: AggregateStats, days: number): string {
  const lines: string[] = [];

  lines.push('');
  lines.push(`=== Clawd Throttle - Routing Stats (last ${days} days) ===`);
  lines.push('');
  lines.push(`Total requests:       ${stats.totalRequests.toLocaleString()}`);
  lines.push(`Total cost:           $${stats.totalCostUsd.toFixed(2)}`);
  lines.push(`Cost if always ${stats.baselineModel}: $${stats.costIfAlwaysPremium.toFixed(2)}`);
  lines.push(`Estimated savings:    $${stats.estimatedSavingsUsd.toFixed(2)} (${stats.savingsPercent.toFixed(1)}%)`);
  lines.push('');
  lines.push('Model Distribution:');

  for (const [modelId, data] of Object.entries(stats.modelDistribution)) {
    const pct = data.percentOfRequests.toFixed(1);
    lines.push(`  ${modelId.padEnd(30)} ${String(data.count).padStart(6)} requests   $${data.costUsd.toFixed(2).padStart(8)}   (${pct}%)`);
  }

  lines.push('');
  lines.push('Complexity Distribution:');
  for (const [tier, count] of Object.entries(stats.tierDistribution)) {
    const pct = stats.totalRequests > 0 ? ((count / stats.totalRequests) * 100).toFixed(1) : '0.0';
    lines.push(`  ${tier.padEnd(12)} ${String(count).padStart(6)} (${pct}%)`);
  }

  lines.push('');
  lines.push(`Avg latency:          ${stats.avgLatencyMs.toLocaleString()}ms`);
  lines.push(`Period:               ${stats.periodStart.slice(0, 10)} to ${stats.periodEnd.slice(0, 10)}`);
  lines.push('');

  return lines.join('\n');
}
```

### src/logging/types.ts

```typescript
import type { ComplexityTier } from '../classifier/types.js';
import type { RoutingMode } from '../config/types.js';
import type { OverrideKind, ApiProvider } from '../router/types.js';

export interface RoutingLogEntry {
  requestId: string;
  timestamp: string;
  promptHash: string;
  compositeScore: number;
  tier: ComplexityTier;
  selectedModel: string;
  provider: ApiProvider;
  mode: RoutingMode;
  override: OverrideKind;
  inputTokens: number;
  outputTokens: number;
  estimatedCostUsd: number;
  latencyMs: number;
  parentRequestId?: string;
}

export interface AggregateStats {
  totalRequests: number;
  totalCostUsd: number;
  costIfAlwaysPremium: number;
  baselineModel: string;
  estimatedSavingsUsd: number;
  savingsPercent: number;
  modelDistribution: Record<string, {
    count: number;
    costUsd: number;
    percentOfRequests: number;
  }>;
  tierDistribution: Record<ComplexityTier, number>;
  periodStart: string;
  periodEnd: string;
  avgLatencyMs: number;
}
```

### src/logging/writer.ts

```typescript
import fs from 'node:fs';
import path from 'node:path';
import type { RoutingLogEntry } from './types.js';
import type { ModelSpec } from '../router/types.js';
import { createLogger } from '../utils/logger.js';

const log = createLogger('log-writer');

export class LogWriter {
  private logFilePath: string;

  constructor(logFilePath: string) {
    this.logFilePath = logFilePath;
    fs.mkdirSync(path.dirname(logFilePath), { recursive: true });
  }

  append(entry: RoutingLogEntry): void {
    try {
      const line = JSON.stringify(entry) + '\n';
      fs.appendFileSync(this.logFilePath, line, 'utf-8');
    } catch (err) {
      log.error('Failed to write routing log entry', err);
    }
  }
}

export function estimateCost(
  model: ModelSpec,
  inputTokens: number,
  outputTokens: number,
): number {
  return (inputTokens / 1_000_000) * model.inputCostPerMTok
       + (outputTokens / 1_000_000) * model.outputCostPerMTok;
}
```

### src/proxy/anthropic-auth.ts

```typescript
import type { ThrottleConfig } from '../config/types.js';
import { createLogger } from '../utils/logger.js';

const log = createLogger('anthropic-auth');

/**
 * Build authentication headers for Anthropic API calls.
 *
 * - 'api-key': uses x-api-key header (standard Anthropic API)
 * - 'bearer': uses Authorization: Bearer header (OAuth / proxy)
 * - 'auto': detects from key format — sk-ant-* uses api-key, else bearer
 */
export function buildAnthropicAuthHeaders(config: ThrottleConfig): Record<string, string> {
  const { apiKey, authType, baseUrl } = config.anthropic;

  const useApiKey = authType === 'api-key'
    || (authType === 'auto' && apiKey.startsWith('sk-ant-'));

  if (useApiKey) {
    return { 'x-api-key': apiKey };
  }

  if (baseUrl.includes('api.anthropic.com')) {
    log.warn(
      'Bearer auth with api.anthropic.com will likely fail. ' +
      'OAuth/setup-tokens require a proxy (e.g. claude-max-api-proxy). ' +
      'Set ANTHROPIC_BASE_URL to your proxy endpoint.',
    );
  }

  return { 'Authorization': `Bearer ${apiKey}` };
}
```

### src/proxy/anthropic-stream.ts

```typescript
import type { ProxyRequest, StreamingProxyResult } from './types.js';
import type { ThrottleConfig } from '../config/types.js';
import { performance } from 'node:perf_hooks';
import { buildAnthropicAuthHeaders } from './anthropic-auth.js';

/**
 * Streaming variant of callAnthropic. Returns the raw Response
 * with an SSE body stream instead of parsing it.
 */
export async function callAnthropicStream(
  request: ProxyRequest,
  config: ThrottleConfig,
): Promise<StreamingProxyResult> {
  const url = `${config.anthropic.baseUrl}/v1/messages`;
  const startMs = performance.now();

  const body: Record<string, unknown> = {
    model: request.modelId,
    max_tokens: request.maxTokens,
    stream: true,
    messages: request.messages.map(m => ({
      role: m.role,
      content: m.content,
    })),
  };

  if (request.systemPrompt) {
    body.system = request.systemPrompt;
  }
  if (request.temperature !== undefined) {
    body.temperature = request.temperature;
  }

  const response = await fetch(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      ...buildAnthropicAuthHeaders(config),
      'anthropic-version': '2023-06-01',
    },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`Anthropic API error (${response.status}): ${errorText}`);
  }

  return {
    response,
    modelId: request.modelId,
    provider: 'anthropic',
    startMs,
  };
}
```

### src/proxy/anthropic.ts

```typescript
import type { ProxyRequest, ProxyResponse } from './types.js';
import type { ThrottleConfig } from '../config/types.js';
import { performance } from 'node:perf_hooks';
import { buildAnthropicAuthHeaders } from './anthropic-auth.js';

export async function callAnthropic(
  request: ProxyRequest,
  config: ThrottleConfig,
): Promise<ProxyResponse> {
  const url = `${config.anthropic.baseUrl}/v1/messages`;
  const startMs = performance.now();

  const body: Record<string, unknown> = {
    model: request.modelId,
    max_tokens: request.maxTokens,
    messages: request.messages.map(m => ({
      role: m.role,
      content: m.content,
    })),
  };

  if (request.systemPrompt) {
    body.system = request.systemPrompt;
  }
  if (request.temperature !== undefined) {
    body.temperature = request.temperature;
  }

  const response = await fetch(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      ...buildAnthropicAuthHeaders(config),
      'anthropic-version': '2023-06-01',
    },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`Anthropic API error (${response.status}): ${errorText}`);
  }

  const data = await response.json() as {
    content: Array<{ type: string; text: string }>;
    usage: { input_tokens: number; output_tokens: number };
    stop_reason: string;
  };

  const latencyMs = performance.now() - startMs;

  const textContent = data.content
    .filter(c => c.type === 'text')
    .map(c => c.text)
    .join('');

  return {
    content: textContent,
    inputTokens: data.usage.input_tokens,
    outputTokens: data.usage.output_tokens,
    modelId: request.modelId,
    provider: 'anthropic',
    latencyMs: Math.round(latencyMs),
    finishReason: data.stop_reason,
  };
}
```

### src/proxy/dispatcher.ts

```typescript
import type { ProxyRequest, ProxyResponse, StreamingProxyResult, ProviderConfig } from './types.js';
import type { ThrottleConfig } from '../config/types.js';
import type { ApiProvider } from '../router/types.js';
import { callAnthropic } from './anthropic.js';
import { callGoogle } from './google.js';
import { callAnthropicStream } from './anthropic-stream.js';
import { callGoogleStream } from './google-stream.js';
import { callOpenAiCompat } from './openai-compat.js';
import { callOpenAiCompatStream } from './openai-compat-stream.js';

/**
 * Extract { apiKey, baseUrl } for any provider from the config.
 */
export function getProviderConfig(provider: ApiProvider, config: ThrottleConfig): ProviderConfig {
  const section = config[provider] as { apiKey: string; baseUrl: string };
  return { apiKey: section.apiKey, baseUrl: section.baseUrl };
}

export async function dispatch(
  request: ProxyRequest,
  config: ThrottleConfig,
): Promise<ProxyResponse> {
  switch (request.provider) {
    case 'anthropic':
      return callAnthropic(request, config);
    case 'google':
      return callGoogle(request, config);
    default:
      // OpenAI, DeepSeek, xAI, Moonshot, Mistral, Ollama
      return callOpenAiCompat(request, getProviderConfig(request.provider, config));
  }
}

export async function streamDispatch(
  request: ProxyRequest,
  config: ThrottleConfig,
): Promise<StreamingProxyResult> {
  switch (request.provider) {
    case 'anthropic':
      return callAnthropicStream(request, config);
    case 'google':
      return callGoogleStream(request, config);
    default:
      // OpenAI, DeepSeek, xAI, Moonshot, Mistral, Ollama
      return callOpenAiCompatStream(request, getProviderConfig(request.provider, config));
  }
}
```

### src/proxy/google-stream.ts

```typescript
import type { ProxyRequest, StreamingProxyResult } from './types.js';
import type { ThrottleConfig } from '../config/types.js';
import { performance } from 'node:perf_hooks';

/**
 * Streaming variant of callGoogle. Uses the streamGenerateContent
 * endpoint and returns the raw Response with an SSE body stream.
 */
export async function callGoogleStream(
  request: ProxyRequest,
  config: ThrottleConfig,
): Promise<StreamingProxyResult> {
  const url = `${config.google.baseUrl}/v1beta/models/${request.modelId}:streamGenerateContent?alt=sse&key=${config.google.apiKey}`;
  const startMs = performance.now();

  const contents = request.messages.map(m => ({
    role: m.role === 'assistant' ? 'model' : 'user',
    parts: [{ text: m.content }],
  }));

  const body: Record<string, unknown> = {
    contents,
    generationConfig: {
      maxOutputTokens: request.maxTokens,
      temperature: request.temperature ?? 0.7,
    },
  };

  if (request.systemPrompt) {
    body.systemInstruction = {
      parts: [{ text: request.systemPrompt }],
    };
  }

  const response = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`Google AI API error (${response.status}): ${errorText}`);
  }

  return {
    response,
    modelId: request.modelId,
    provider: 'google',
    startMs,
  };
}
```

### src/proxy/google.ts

```typescript
import type { ProxyRequest, ProxyResponse } from './types.js';
import type { ThrottleConfig } from '../config/types.js';
import { performance } from 'node:perf_hooks';

export async function callGoogle(
  request: ProxyRequest,
  config: ThrottleConfig,
): Promise<ProxyResponse> {
  const url = `${config.google.baseUrl}/v1beta/models/${request.modelId}:generateContent?key=${config.google.apiKey}`;
  const startMs = performance.now();

  const contents = request.messages.map(m => ({
    role: m.role === 'assistant' ? 'model' : 'user',
    parts: [{ text: m.content }],
  }));

  const body: Record<string, unknown> = {
    contents,
    generationConfig: {
      maxOutputTokens: request.maxTokens,
      temperature: request.temperature ?? 0.7,
    },
  };

  if (request.systemPrompt) {
    body.systemInstruction = {
      parts: [{ text: request.systemPrompt }],
    };
  }

  const response = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`Google AI API error (${response.status}): ${errorText}`);
  }

  const data = await response.json() as {
    candidates: Array<{
      content: { parts: Array<{ text: string }> };
      finishReason: string;
    }>;
    usageMetadata: {
      promptTokenCount: number;
      candidatesTokenCount: number;
    };
  };

  const latencyMs = performance.now() - startMs;

  const textContent = data.candidates[0]?.content.parts
    .map(p => p.text)
    .join('') ?? '';

  return {
    content: textContent,
    inputTokens: data.usageMetadata.promptTokenCount,
    outputTokens: data.usageMetadata.candidatesTokenCount,
    modelId: request.modelId,
    provider: 'google',
    latencyMs: Math.round(latencyMs),
    finishReason: data.candidates[0]?.finishReason ?? 'unknown',
  };
}
```

### src/proxy/openai-compat-stream.ts

```typescript
import type { ProxyRequest, StreamingProxyResult, ProviderConfig } from './types.js';
import { performance } from 'node:perf_hooks';

/**
 * Generic streaming proxy for OpenAI Chat Completions-compatible APIs.
 * Returns the raw Response with SSE body — caller owns parsing.
 */
export async function callOpenAiCompatStream(
  request: ProxyRequest,
  providerConfig: ProviderConfig,
): Promise<StreamingProxyResult> {
  const url = `${providerConfig.baseUrl}/chat/completions`;
  const startMs = performance.now();

  // Build messages array with system prompt as first message
  const messages: Array<{ role: string; content: string }> = [];
  if (request.systemPrompt) {
    messages.push({ role: 'system', content: request.systemPrompt });
  }
  for (const m of request.messages) {
    messages.push({ role: m.role, content: m.content });
  }

  const body: Record<string, unknown> = {
    model: request.modelId,
    messages,
    max_tokens: request.maxTokens,
    stream: true,
  };

  if (request.temperature !== undefined) {
    body.temperature = request.temperature;
  }

  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
  };

  if (providerConfig.apiKey) {
    headers['Authorization'] = `Bearer ${providerConfig.apiKey}`;
  }

  const response = await fetch(url, {
    method: 'POST',
    headers,
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`OpenAI-compat streaming API error (${response.status}): ${errorText}`);
  }

  return {
    response,
    modelId: request.modelId,
    provider: request.provider,
    startMs,
  };
}
```

### src/proxy/openai-compat.ts

```typescript
import type { ProxyRequest, ProxyResponse, ProviderConfig } from './types.js';
import { performance } from 'node:perf_hooks';

/**
 * Generic proxy for OpenAI Chat Completions-compatible APIs.
 * Works for: OpenAI, DeepSeek, xAI/Grok, Moonshot/Kimi, Mistral, Ollama.
 */
export async function callOpenAiCompat(
  request: ProxyRequest,
  providerConfig: ProviderConfig,
): Promise<ProxyResponse> {
  const url = `${providerConfig.baseUrl}/chat/completions`;
  const startMs = performance.now();

  // Build messages array with system prompt as first message
  const messages: Array<{ role: string; content: string }> = [];
  if (request.systemPrompt) {
    messages.push({ role: 'system', content: request.systemPrompt });
  }
  for (const m of request.messages) {
    messages.push({ role: m.role, content: m.content });
  }

  const body: Record<string, unknown> = {
    model: request.modelId,
    messages,
    max_tokens: request.maxTokens,
  };

  if (request.temperature !== undefined) {
    body.temperature = request.temperature;
  }

  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
  };

  // Omit Authorization header for Ollama (no auth needed)
  if (providerConfig.apiKey) {
    headers['Authorization'] = `Bearer ${providerConfig.apiKey}`;
  }

  const response = await fetch(url, {
    method: 'POST',
    headers,
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`OpenAI-compat API error (${response.status}): ${errorText}`);
  }

  const data = await response.json() as {
    choices: Array<{
      message: { content: string };
      finish_reason: string;
    }>;
    usage: {
      prompt_tokens: number;
      completion_tokens: number;
    };
  };

  const latencyMs = performance.now() - startMs;

  return {
    content: data.choices[0]?.message.content ?? '',
    inputTokens: data.usage?.prompt_tokens ?? 0,
    outputTokens: data.usage?.completion_tokens ?? 0,
    modelId: request.modelId,
    provider: request.provider,
    latencyMs: Math.round(latencyMs),
    finishReason: data.choices[0]?.finish_reason ?? 'stop',
  };
}
```

### src/proxy/types.ts

```typescript
import type { ApiProvider } from '../router/types.js';

export interface ProxyMessage {
  role: 'user' | 'assistant';
  content: string;
}

export interface ProxyRequest {
  provider: ApiProvider;
  modelId: string;
  messages: ProxyMessage[];
  systemPrompt?: string;
  maxTokens: number;
  temperature?: number;
}

export interface ProxyResponse {
  content: string;
  inputTokens: number;
  outputTokens: number;
  modelId: string;
  provider: ApiProvider;
  latencyMs: number;
  finishReason: string;
}

export interface StreamingProxyResult {
  response: Response;
  modelId: string;
  provider: ApiProvider;
  startMs: number;
}

export interface ProviderConfig {
  apiKey: string;
  baseUrl: string;
}
```

### src/router/engine.ts

```typescript
import type { ClassificationResult } from '../classifier/types.js';
import type { RoutingMode } from '../config/types.js';
import type { ThrottleConfig } from '../config/types.js';
import type { RoutingDecision, OverrideResult } from './types.js';
import type { ModelRegistry, RoutingTable } from './model-registry.js';

export function routeRequest(
  classification: ClassificationResult,
  mode: RoutingMode,
  override: OverrideResult,
  registry: ModelRegistry,
  config: ThrottleConfig,
  routingTable: RoutingTable,
): RoutingDecision {
  // If an override is active, use the forced model
  if (override.kind !== 'none' && override.forcedModelId) {
    const model = registry.getById(override.forcedModelId);
    return {
      model,
      tier: classification.tier,
      mode,
      override: override.kind,
      reasoning: `Override ${override.kind}: forced to ${model.displayName}`,
    };
  }

  // Preference-list routing: pick first available model
  const preferenceList = routingTable[mode]?.[classification.tier];
  if (!preferenceList || preferenceList.length === 0) {
    throw new Error(`No routing entry for mode=${mode}, tier=${classification.tier}`);
  }

  const model = registry.resolvePreference(preferenceList, config);
  if (model) {
    return {
      model,
      tier: classification.tier,
      mode,
      override: 'none',
      reasoning: `Mode=${mode}, Tier=${classification.tier}, Score=${classification.score.toFixed(3)} => ${model.displayName}`,
    };
  }

  // Fallback: try ANY available model (cheapest first)
  const fallback = registry.getCheapestAvailable(config);
  if (!fallback) {
    throw new Error('No models available — configure at least one provider API key');
  }

  return {
    model: fallback,
    tier: classification.tier,
    mode,
    override: 'none',
    reasoning: `Fallback: no preferred model available for mode=${mode}, tier=${classification.tier}. Using ${fallback.displayName}`,
  };
}
```

### src/router/model-registry.ts

```typescript
import fs from 'node:fs';
import type { ModelSpec, ApiProvider } from './types.js';
import type { ThrottleConfig, RoutingMode } from '../config/types.js';
import type { ComplexityTier } from '../classifier/types.js';
import type { ProviderConfig } from '../proxy/types.js';
import { createLogger } from '../utils/logger.js';

const log = createLogger('model-registry');

interface ModelCatalogFile {
  models: ModelSpec[];
}

export type RoutingTable = Record<RoutingMode, Record<ComplexityTier, string[]>>;

const ALL_PROVIDERS: ApiProvider[] = [
  'anthropic', 'google', 'openai', 'deepseek',
  'xai', 'moonshot', 'mistral', 'ollama',
];

export class ModelRegistry {
  private models: Map<string, ModelSpec>;

  constructor(catalogPath: string) {
    this.models = new Map();
    const raw = fs.readFileSync(catalogPath, 'utf-8');
    const catalog = JSON.parse(raw) as ModelCatalogFile;
    for (const model of catalog.models) {
      this.models.set(model.id, model);
    }
    log.info(`Loaded ${this.models.size} models from catalog`);
  }

  getById(id: string): ModelSpec {
    const model = this.models.get(id);
    if (!model) {
      throw new Error(`Unknown model ID: ${id}`);
    }
    return model;
  }

  getAll(): ModelSpec[] {
    return Array.from(this.models.values());
  }

  getCheapest(): ModelSpec {
    return this.getAll().sort(
      (a, b) => a.inputCostPerMTok - b.inputCostPerMTok
    )[0]!;
  }

  /**
   * Check if a provider has a usable API key configured.
   * Special case: ollama is "configured" if its baseUrl is set (always true by default).
   */
  isProviderConfigured(provider: ApiProvider, config: ThrottleConfig): boolean {
    if (provider === 'ollama') {
      return config.ollama.baseUrl.length > 0;
    }
    const providerConfig = config[provider] as { apiKey: string; baseUrl: string };
    return providerConfig.apiKey.length > 0;
  }

  /**
   * Get the provider config (apiKey + baseUrl) for any provider.
   */
  getProviderConfig(provider: ApiProvider, config: ThrottleConfig): ProviderConfig {
    const section = config[provider] as { apiKey: string; baseUrl: string };
    return { apiKey: section.apiKey, baseUrl: section.baseUrl };
  }

  /**
   * Return the first available model from a preference list.
   * A model is "available" if its provider has a configured API key.
   */
  resolvePreference(preferenceList: string[], config: ThrottleConfig): ModelSpec | null {
    for (const modelId of preferenceList) {
      const model = this.models.get(modelId);
      if (model && this.isProviderConfigured(model.provider, config)) {
        return model;
      }
    }
    return null;
  }

  /**
   * Get the cheapest available model across all configured providers.
   */
  getCheapestAvailable(config: ThrottleConfig): ModelSpec | null {
    const available = this.getAll()
      .filter(m => this.isProviderConfigured(m.provider, config))
      .sort((a, b) => a.inputCostPerMTok - b.inputCostPerMTok);
    return available[0] ?? null;
  }

  /**
   * Get the most expensive model in the catalog (for savings baseline).
   */
  getMostExpensive(): ModelSpec {
    return this.getAll().sort(
      (a, b) => b.outputCostPerMTok - a.outputCostPerMTok
    )[0]!;
  }

  /**
   * Return list of providers that have API keys configured.
   */
  getConfiguredProviders(config: ThrottleConfig): ApiProvider[] {
    return ALL_PROVIDERS.filter(p => this.isProviderConfigured(p, config));
  }
}

/**
 * Load the routing preference table from a JSON file.
 */
export function loadRoutingTable(tablePath: string): RoutingTable {
  const raw = fs.readFileSync(tablePath, 'utf-8');
  const table = JSON.parse(raw) as RoutingTable;
  log.info(`Loaded routing table from ${tablePath}`);
  return table;
}
```

### src/router/overrides.ts

```typescript
import type { OverrideResult } from './types.js';
import type { LogReader } from '../logging/reader.js';
import { createLogger } from '../utils/logger.js';

const log = createLogger('overrides');

// Model hierarchy for sub-agent step-down (cheapest → most expensive)
const MODEL_HIERARCHY: string[] = [
  'gemini-2.5-flash',                // tier 0 — budget
  'grok-4-1-fast-non-reasoning',     // tier 1 — speed
  'claude-haiku-4-5',                // tier 2 — capable
  'claude-sonnet-4-5',               // tier 3 — balanced
  'claude-opus-4-6',                 // tier 4 — premium
];

// Default cheapest model for heartbeats
const HEARTBEAT_MODEL = 'grok-4-1-fast-non-reasoning';

// Force model aliases: short name → catalog model ID
export const FORCE_MODEL_MAP: Record<string, string> = {
  // Anthropic
  opus: 'claude-opus-4-6',
  'opus-4-6': 'claude-opus-4-6',
  'opus-4-5': 'claude-opus-4-5',
  sonnet: 'claude-sonnet-4-5',
  haiku: 'claude-haiku-4-5',
  'haiku-3-5': 'claude-haiku-3-5',
  flash: 'gemini-2.5-flash',
  // OpenAI
  'gpt-5': 'gpt-5.2',
  'gpt-5.2': 'gpt-5.2',
  'gpt-5.1': 'gpt-5.1',
  'gpt-5-mini': 'gpt-5-mini',
  'gpt-5-nano': 'gpt-5-nano',
  'gpt-4o': 'gpt-4o',
  'gpt-4o-mini': 'gpt-4o-mini',
  o3: 'o3',
  // DeepSeek
  deepseek: 'deepseek-chat',
  'deepseek-r1': 'deepseek-reasoner',
  'deepseek-reasoner': 'deepseek-reasoner',
  // xAI / Grok
  grok: 'grok-4-0709',
  'grok-4': 'grok-4-0709',
  'grok-4-0709': 'grok-4-0709',
  'grok-3': 'grok-3',
  'grok-mini': 'grok-3-mini',
  'grok-fast': 'grok-4-1-fast-non-reasoning',
  'grok-4.1-fast': 'grok-4-1-fast-non-reasoning',
  'grok-4-1-fast-non-reasoning': 'grok-4-1-fast-non-reasoning',
  // Moonshot / Kimi
  kimi: 'kimi-k2.5',
  'kimi-thinking': 'kimi-k2-thinking',
  // Mistral
  mistral: 'mistral-large',
  'mistral-small': 'mistral-small',
  codestral: 'codestral',
  // Ollama
  local: 'ollama-default',
  ollama: 'ollama-default',
};

// Legacy override kinds for backward compatibility
const LEGACY_FORCE_KINDS: Record<string, OverrideResult['kind']> = {
  opus: 'force_opus',
  sonnet: 'force_sonnet',
  flash: 'force_flash',
};

export function detectOverrides(
  messages: Array<{ role: string; content: string }>,
  forceModel: string | undefined,
  parentRequestId: string | undefined,
  logReader: LogReader,
): OverrideResult {
  const lastUserContent = messages
    .filter(m => m.role === 'user')
    .pop()?.content ?? '';

  // 1. Heartbeat / summary detection
  if (isHeartbeatOrSummary(lastUserContent)) {
    log.debug('Override: heartbeat/summary detected');
    return {
      kind: 'heartbeat',
      forcedModelId: HEARTBEAT_MODEL,
    };
  }

  // 2. Explicit force commands (via forceModel parameter)
  if (forceModel && FORCE_MODEL_MAP[forceModel]) {
    const kind = LEGACY_FORCE_KINDS[forceModel] ?? 'force_model';
    return { kind, forcedModelId: FORCE_MODEL_MAP[forceModel] };
  }

  // 3. Slash-command force (e.g. /opus, /grok, /deepseek)
  const trimmed = lastUserContent.trim().toLowerCase();
  if (trimmed.startsWith('/')) {
    const command = trimmed.split(/\s/)[0]!.slice(1); // strip leading /
    if (FORCE_MODEL_MAP[command]) {
      const kind = LEGACY_FORCE_KINDS[command] ?? 'force_model';
      log.debug(`Override: slash command /${command} => ${FORCE_MODEL_MAP[command]}`);
      return { kind, forcedModelId: FORCE_MODEL_MAP[command] };
    }
  }

  // 4. Sub-agent tier inheritance
  if (parentRequestId) {
    const parentEntry = logReader.getEntryById(parentRequestId);
    if (parentEntry) {
      const steppedDown = stepDownModel(parentEntry.selectedModel);
      const inherited = steppedDown === parentEntry.selectedModel;
      log.debug(
        `Sub-agent: parent=${parentEntry.selectedModel}, child=${steppedDown}, ` +
        `action=${inherited ? 'inherit' : 'stepdown'}`
      );
      return {
        kind: inherited ? 'sub_agent_inherit' : 'sub_agent_stepdown',
        forcedModelId: steppedDown,
      };
    } else {
      log.warn(`Sub-agent parentRequestId=${parentRequestId} not found in log`);
    }
  }

  // 5. No override
  return { kind: 'none' };
}

function isHeartbeatOrSummary(text: string): boolean {
  const normalized = text.trim().toLowerCase();

  const patterns: RegExp[] = [
    /^(ping|pong|heartbeat|health[- ]?check|status[- ]?check|alive\??|are you there\??)$/,
    /^(summarize|summary|tldr|tl;dr|recap|brief overview)$/,
    /^(summarize|summary|tldr|tl;dr|recap|brief overview)\s+(this|the|our|above|conversation|chat|thread|discussion|everything)$/,
    /^give\s+me\s+a\s+(brief\s+)?(summary|recap|overview)$/,
    /^can\s+you\s+(summarize|recap)\s+(this|the|our|everything)(\??)$/,
  ];

  return patterns.some(p => p.test(normalized));
}

function stepDownModel(parentModelId: string): string {
  const parentIndex = MODEL_HIERARCHY.indexOf(parentModelId);

  if (parentIndex === -1) {
    log.warn(`Unknown model in hierarchy: ${parentModelId}`);
    return parentModelId;
  }

  if (parentIndex === 0) {
    return parentModelId;
  }

  return MODEL_HIERARCHY[parentIndex - 1]!;
}
```

### src/router/types.ts

```typescript
import type { ComplexityTier } from '../classifier/types.js';
import type { RoutingMode } from '../config/types.js';

export type ApiProvider =
  | 'anthropic' | 'google' | 'openai' | 'deepseek'
  | 'xai' | 'moonshot' | 'mistral' | 'ollama';

export interface ModelSpec {
  id: string;
  displayName: string;
  provider: ApiProvider;
  inputCostPerMTok: number;
  outputCostPerMTok: number;
  maxContextTokens: number;
}

export type OverrideKind =
  | 'heartbeat'
  | 'summary'
  | 'force_opus'
  | 'force_sonnet'
  | 'force_flash'
  | 'force_model'
  | 'sub_agent_inherit'
  | 'sub_agent_stepdown'
  | 'none';

export interface OverrideResult {
  kind: OverrideKind;
  forcedModelId?: string;
}

export interface RoutingDecision {
  model: ModelSpec;
  tier: ComplexityTier;
  mode: RoutingMode;
  override: OverrideKind;
  reasoning: string;
}
```

### src/server/format-anthropic.ts

```typescript
import type { ProxyMessage } from '../proxy/types.js';
import type { ProxyResponse } from '../proxy/types.js';

export interface ParsedRequest {
  messages: ProxyMessage[];
  systemPrompt: string | undefined;
  maxTokens: number;
  temperature: number | undefined;
  stream: boolean;
}

/**
 * Parse an Anthropic Messages API request body into our internal format.
 * Handles content as string or Array<{type:"text", text:string}>.
 */
export function parseAnthropicRequest(body: Record<string, unknown>): ParsedRequest {
  const rawMessages = body.messages as Array<{ role: string; content: unknown }>;
  if (!rawMessages || !Array.isArray(rawMessages) || rawMessages.length === 0) {
    throw new Error('Missing or empty messages array');
  }

  const messages: ProxyMessage[] = rawMessages.map(m => ({
    role: m.role as 'user' | 'assistant',
    content: flattenContent(m.content),
  }));

  let systemPrompt: string | undefined;
  if (typeof body.system === 'string') {
    systemPrompt = body.system;
  } else if (Array.isArray(body.system)) {
    // system can also be an array of content blocks
    systemPrompt = (body.system as Array<{ type: string; text: string }>)
      .filter(b => b.type === 'text')
      .map(b => b.text)
      .join('\n');
  }

  return {
    messages,
    systemPrompt,
    maxTokens: typeof body.max_tokens === 'number' ? body.max_tokens : 4096,
    temperature: typeof body.temperature === 'number' ? body.temperature : undefined,
    stream: body.stream === true,
  };
}

/**
 * Format a ProxyResponse into Anthropic Messages API response shape.
 */
export function formatAnthropicResponse(
  proxyResponse: ProxyResponse,
  requestId: string,
): Record<string, unknown> {
  return {
    id: `msg_${requestId}`,
    type: 'message',
    role: 'assistant',
    content: [{ type: 'text', text: proxyResponse.content }],
    model: proxyResponse.modelId,
    stop_reason: mapFinishReason(proxyResponse.finishReason),
    stop_sequence: null,
    usage: {
      input_tokens: proxyResponse.inputTokens,
      output_tokens: proxyResponse.outputTokens,
    },
  };
}

/**
 * Transform a Google SSE data payload into an Anthropic-format SSE event string.
 * Returns null if the chunk should be skipped.
 */
export function transformGoogleSseToAnthropic(
  data: string,
  requestId: string,
  isFirst: boolean,
): string | null {
  try {
    const parsed = JSON.parse(data);
    const text = parsed?.candidates?.[0]?.content?.parts?.[0]?.text;
    const finishReason = parsed?.candidates?.[0]?.finishReason;

    const events: string[] = [];

    if (isFirst) {
      // Emit message_start
      events.push(formatSseEvent('message_start', JSON.stringify({
        type: 'message_start',
        message: {
          id: `msg_${requestId}`,
          type: 'message',
          role: 'assistant',
          content: [],
          model: 'throttle-routed',
          stop_reason: null,
          stop_sequence: null,
          usage: { input_tokens: parsed?.usageMetadata?.promptTokenCount ?? 0, output_tokens: 0 },
        },
      })));
      events.push(formatSseEvent('content_block_start', JSON.stringify({
        type: 'content_block_start',
        index: 0,
        content_block: { type: 'text', text: '' },
      })));
    }

    if (text) {
      events.push(formatSseEvent('content_block_delta', JSON.stringify({
        type: 'content_block_delta',
        index: 0,
        delta: { type: 'text_delta', text },
      })));
    }

    if (finishReason) {
      const outputTokens = parsed?.usageMetadata?.candidatesTokenCount ?? 0;
      events.push(formatSseEvent('content_block_stop', JSON.stringify({
        type: 'content_block_stop',
        index: 0,
      })));
      events.push(formatSseEvent('message_delta', JSON.stringify({
        type: 'message_delta',
        delta: { stop_reason: 'end_turn', stop_sequence: null },
        usage: { output_tokens: outputTokens },
      })));
      events.push(formatSseEvent('message_stop', JSON.stringify({
        type: 'message_stop',
      })));
    }

    return events.length > 0 ? events.join('') : null;
  } catch {
    return null;
  }
}

function formatSseEvent(event: string, data: string): string {
  return `event: ${event}\ndata: ${data}\n\n`;
}

function flattenContent(content: unknown): string {
  if (typeof content === 'string') return content;
  if (Array.isArray(content)) {
    return content
      .filter((b: Record<string, unknown>) => b.type === 'text')
      .map((b: Record<string, unknown>) => b.text as string)
      .join('\n');
  }
  return String(content ?? '');
}

/**
 * Transform an OpenAI-compatible SSE data payload into Anthropic-format SSE events.
 * Used when client wants Anthropic format but upstream is an OpenAI-compat provider.
 */
export function transformOpenAiSseToAnthropic(
  data: string,
  requestId: string,
  isFirst: boolean,
): string | null {
  try {
    if (data === '[DONE]') {
      const events: string[] = [];
      events.push(formatSseEvent('content_block_stop', JSON.stringify({
        type: 'content_block_stop',
        index: 0,
      })));
      events.push(formatSseEvent('message_delta', JSON.stringify({
        type: 'message_delta',
        delta: { stop_reason: 'end_turn', stop_sequence: null },
        usage: { output_tokens: 0 },
      })));
      events.push(formatSseEvent('message_stop', JSON.stringify({
        type: 'message_stop',
      })));
      return events.join('');
    }

    const parsed = JSON.parse(data);
    const events: string[] = [];

    if (isFirst) {
      // Emit message_start and content_block_start
      events.push(formatSseEvent('message_start', JSON.stringify({
        type: 'message_start',
        message: {
          id: `msg_${requestId}`,
          type: 'message',
          role: 'assistant',
          content: [],
          model: parsed.model ?? 'throttle-routed',
          stop_reason: null,
          stop_sequence: null,
          usage: { input_tokens: 0, output_tokens: 0 },
        },
      })));
      events.push(formatSseEvent('content_block_start', JSON.stringify({
        type: 'content_block_start',
        index: 0,
        content_block: { type: 'text', text: '' },
      })));
    }

    // Extract text delta
    const text = parsed?.choices?.[0]?.delta?.content;
    if (text) {
      events.push(formatSseEvent('content_block_delta', JSON.stringify({
        type: 'content_block_delta',
        index: 0,
        delta: { type: 'text_delta', text },
      })));
    }

    // Check for finish_reason (emit stop events)
    const finishReason = parsed?.choices?.[0]?.finish_reason;
    if (finishReason) {
      events.push(formatSseEvent('content_block_stop', JSON.stringify({
        type: 'content_block_stop',
        index: 0,
      })));
      events.push(formatSseEvent('message_delta', JSON.stringify({
        type: 'message_delta',
        delta: { stop_reason: mapFinishReason(finishReason), stop_sequence: null },
        usage: { output_tokens: parsed?.usage?.completion_tokens ?? 0 },
      })));
      events.push(formatSseEvent('message_stop', JSON.stringify({
        type: 'message_stop',
      })));
    }

    return events.length > 0 ? events.join('') : null;
  } catch {
    return null;
  }
}

function mapFinishReason(reason: string): string {
  switch (reason) {
    case 'end_turn':
    case 'stop':
    case 'STOP':
      return 'end_turn';
    case 'max_tokens':
    case 'MAX_TOKENS':
    case 'length':
      return 'max_tokens';
    default:
      return reason;
  }
}
```

### src/server/format-openai.ts

```typescript
import type { ProxyMessage, ProxyResponse } from '../proxy/types.js';
import type { ApiProvider } from '../router/types.js';

export interface ParsedRequest {
  messages: ProxyMessage[];
  systemPrompt: string | undefined;
  maxTokens: number;
  temperature: number | undefined;
  stream: boolean;
}

/**
 * Parse an OpenAI Chat Completions request body into our internal format.
 * Extracts role:"system" messages into systemPrompt.
 */
export function parseOpenAiRequest(body: Record<string, unknown>): ParsedRequest {
  const rawMessages = body.messages as Array<{ role: string; content: string }>;
  if (!rawMessages || !Array.isArray(rawMessages) || rawMessages.length === 0) {
    throw new Error('Missing or empty messages array');
  }

  const systemMessages: string[] = [];
  const messages: ProxyMessage[] = [];

  for (const m of rawMessages) {
    if (m.role === 'system') {
      systemMessages.push(typeof m.content === 'string' ? m.content : String(m.content));
    } else if (m.role === 'user' || m.role === 'assistant') {
      messages.push({
        role: m.role,
        content: typeof m.content === 'string' ? m.content : String(m.content),
      });
    }
    // skip 'tool', 'function' roles
  }

  if (messages.length === 0) {
    throw new Error('No user or assistant messages found');
  }

  return {
    messages,
    systemPrompt: systemMessages.length > 0 ? systemMessages.join('\n') : undefined,
    maxTokens: typeof body.max_tokens === 'number' ? body.max_tokens : 4096,
    temperature: typeof body.temperature === 'number' ? body.temperature : undefined,
    stream: body.stream === true,
  };
}

/**
 * Format a ProxyResponse into OpenAI Chat Completions response shape.
 */
export function formatOpenAiResponse(
  proxyResponse: ProxyResponse,
  requestId: string,
): Record<string, unknown> {
  return {
    id: `chatcmpl-${requestId}`,
    object: 'chat.completion',
    created: Math.floor(Date.now() / 1000),
    model: proxyResponse.modelId,
    choices: [{
      index: 0,
      message: {
        role: 'assistant',
        content: proxyResponse.content,
      },
      finish_reason: mapFinishReasonToOpenAi(proxyResponse.finishReason),
    }],
    usage: {
      prompt_tokens: proxyResponse.inputTokens,
      completion_tokens: proxyResponse.outputTokens,
      total_tokens: proxyResponse.inputTokens + proxyResponse.outputTokens,
    },
  };
}

/**
 * Transform an Anthropic SSE event into an OpenAI streaming chunk string.
 * Returns null for events that should be skipped (but caller still parses for token accumulation).
 */
export function transformAnthropicSseToOpenAi(
  event: string,
  data: string,
  requestId: string,
  modelId: string,
): string | null {
  try {
    const parsed = JSON.parse(data);

    if (event === 'content_block_delta' && parsed.delta?.type === 'text_delta') {
      return formatOpenAiChunk(requestId, modelId, { content: parsed.delta.text }, null);
    }

    if (event === 'message_delta') {
      const stopReason = parsed.delta?.stop_reason;
      if (stopReason) {
        return formatOpenAiChunk(requestId, modelId, {}, mapFinishReasonToOpenAi(stopReason));
      }
    }

    if (event === 'message_stop') {
      return 'data: [DONE]\n\n';
    }

    return null;
  } catch {
    return null;
  }
}

/**
 * Transform a Google SSE data payload into an OpenAI streaming chunk string.
 */
export function transformGoogleSseToOpenAi(
  data: string,
  requestId: string,
  modelId: string,
): string | null {
  try {
    const parsed = JSON.parse(data);
    const text = parsed?.candidates?.[0]?.content?.parts?.[0]?.text;
    const finishReason = parsed?.candidates?.[0]?.finishReason;

    const events: string[] = [];

    if (text) {
      events.push(formatOpenAiChunk(requestId, modelId, { content: text }, null));
    }

    if (finishReason) {
      events.push(formatOpenAiChunk(requestId, modelId, {}, 'stop'));
      events.push('data: [DONE]\n\n');
    }

    return events.length > 0 ? events.join('') : null;
  } catch {
    return null;
  }
}

function formatOpenAiChunk(
  requestId: string,
  modelId: string,
  delta: Record<string, unknown>,
  finishReason: string | null,
): string {
  const chunk = {
    id: `chatcmpl-${requestId}`,
    object: 'chat.completion.chunk',
    created: Math.floor(Date.now() / 1000),
    model: modelId,
    choices: [{
      index: 0,
      delta,
      finish_reason: finishReason,
    }],
  };
  return `data: ${JSON.stringify(chunk)}\n\n`;
}

function mapFinishReasonToOpenAi(reason: string): string {
  switch (reason) {
    case 'end_turn':
    case 'stop':
    case 'STOP':
      return 'stop';
    case 'max_tokens':
    case 'MAX_TOKENS':
      return 'length';
    default:
      return reason;
  }
}

/**
 * Extract token counts from an Anthropic SSE event for accumulation.
 * Returns partial counts (only the fields present in this event).
 */
export function extractAnthropicTokens(event: string, data: string): {
  inputTokens?: number;
  outputTokens?: number;
} {
  try {
    const parsed = JSON.parse(data);

    if (event === 'message_start') {
      return { inputTokens: parsed.message?.usage?.input_tokens };
    }

    if (event === 'message_delta') {
      return { outputTokens: parsed.usage?.output_tokens };
    }

    return {};
  } catch {
    return {};
  }
}

/**
 * Extract token counts from a Google SSE data payload for accumulation.
 */
export function extractGoogleTokens(data: string): {
  inputTokens?: number;
  outputTokens?: number;
} {
  try {
    const parsed = JSON.parse(data);
    const meta = parsed?.usageMetadata;
    if (meta) {
      return {
        inputTokens: meta.promptTokenCount,
        outputTokens: meta.candidatesTokenCount,
      };
    }
    return {};
  } catch {
    return {};
  }
}

/**
 * Extract token counts from an OpenAI-compatible SSE data payload.
 * OpenAI streaming only includes usage in the final chunk (if stream_options.include_usage is set)
 * or not at all. We parse any chunk that has a usage field.
 */
export function extractOpenAiCompatTokens(data: string): {
  inputTokens?: number;
  outputTokens?: number;
} {
  try {
    if (data === '[DONE]') return {};
    const parsed = JSON.parse(data);
    if (parsed?.usage) {
      return {
        inputTokens: parsed.usage.prompt_tokens,
        outputTokens: parsed.usage.completion_tokens,
      };
    }
    return {};
  } catch {
    return {};
  }
}
```

### src/server/http-handlers.ts

```typescript
import http from 'node:http';
import crypto from 'node:crypto';
import { performance } from 'node:perf_hooks';
import type { ThrottleConfig } from '../config/types.js';
import type { DimensionWeights } from '../classifier/types.js';
import type { ModelRegistry, RoutingTable } from '../router/model-registry.js';
import type { LogWriter } from '../logging/writer.js';
import type { LogReader } from '../logging/reader.js';
import type { ApiProvider } from '../router/types.js';
import { classifyPrompt } from '../classifier/engine.js';
import { routeRequest } from '../router/engine.js';
import { detectOverrides, FORCE_MODEL_MAP } from '../router/overrides.js';
import { dispatch, streamDispatch } from '../proxy/dispatcher.js';
import { estimateCost } from '../logging/writer.js';
import { computeStats } from '../logging/stats.js';
import { hashPrompt } from '../utils/hash.js';
import { createLogger } from '../utils/logger.js';
import { parseAnthropicRequest, formatAnthropicResponse, transformGoogleSseToAnthropic, transformOpenAiSseToAnthropic } from './format-anthropic.js';
import { parseOpenAiRequest, formatOpenAiResponse, transformAnthropicSseToOpenAi, transformGoogleSseToOpenAi, extractAnthropicTokens, extractGoogleTokens, extractOpenAiCompatTokens } from './format-openai.js';

const log = createLogger('http');

export interface HandlerDeps {
  config: ThrottleConfig;
  registry: ModelRegistry;
  weights: DimensionWeights;
  logWriter: LogWriter;
  logReader: LogReader;
  routingTable: RoutingTable;
}

// ─── GET /health ───────────────────────────────────────────────────────

export function handleHealth(
  _req: http.IncomingMessage,
  res: http.ServerResponse,
  config: ThrottleConfig,
): void {
  sendJson(res, 200, {
    status: 'ok',
    mode: config.mode,
    uptime: Math.round(process.uptime()),
  });
}

// ─── GET /stats ────────────────────────────────────────────────────────

export function handleStats(
  req: http.IncomingMessage,
  res: http.ServerResponse,
  deps: HandlerDeps,
): void {
  const url = new URL(req.url ?? '/', `http://localhost`);
  const days = parseInt(url.searchParams.get('days') ?? '30', 10) || 30;

  const since = new Date();
  since.setDate(since.getDate() - days);
  const entries = deps.logReader.readSince(since.toISOString());

  // Use most expensive model as savings baseline
  const baseline = deps.registry.getMostExpensive();
  const stats = computeStats(entries, baseline);

  sendJson(res, 200, stats);
}

// ─── POST /v1/messages (Anthropic format) ──────────────────────────────

export async function handleMessages(
  body: Record<string, unknown>,
  req: http.IncomingMessage,
  res: http.ServerResponse,
  deps: HandlerDeps,
): Promise<void> {
  const { config, registry, weights, logWriter, logReader, routingTable } = deps;

  const parsed = parseAnthropicRequest(body);
  const forceModel = getForceModel(req);
  const requestId = crypto.randomUUID();

  // Classify and route
  const { decision, classification } = classifyAndRoute(
    parsed.messages, parsed.systemPrompt, forceModel, config, registry, weights, logReader, routingTable,
  );

  // Set routing headers
  setThrottleHeaders(res, decision.model.id, classification.tier, classification.score, requestId);

  const proxyRequest = {
    provider: decision.model.provider,
    modelId: decision.model.id,
    messages: parsed.messages,
    systemPrompt: parsed.systemPrompt,
    maxTokens: parsed.maxTokens,
    temperature: parsed.temperature,
  };

  if (parsed.stream) {
    await handleStreamingResponse(
      proxyRequest, decision, classification, config, requestId,
      'anthropic', res, logWriter, parsed.messages,
    );
  } else {
    const proxyResponse = await dispatch(proxyRequest, config);
    const cost = estimateCost(decision.model, proxyResponse.inputTokens, proxyResponse.outputTokens);

    writeLogEntry(logWriter, requestId, classification, decision, proxyResponse.inputTokens,
      proxyResponse.outputTokens, cost, proxyResponse.latencyMs, parsed.messages);

    sendJson(res, 200, formatAnthropicResponse(proxyResponse, requestId));
  }
}

// ─── POST /v1/chat/completions (OpenAI format) ─────────────────────────

export async function handleChatCompletions(
  body: Record<string, unknown>,
  req: http.IncomingMessage,
  res: http.ServerResponse,
  deps: HandlerDeps,
): Promise<void> {
  const { config, registry, weights, logWriter, logReader, routingTable } = deps;

  const parsed = parseOpenAiRequest(body);
  const forceModel = getForceModel(req);
  const requestId = crypto.randomUUID();

  const { decision, classification } = classifyAndRoute(
    parsed.messages, parsed.systemPrompt, forceModel, config, registry, weights, logReader, routingTable,
  );

  setThrottleHeaders(res, decision.model.id, classification.tier, classification.score, requestId);

  const proxyRequest = {
    provider: decision.model.provider,
    modelId: decision.model.id,
    messages: parsed.messages,
    systemPrompt: parsed.systemPrompt,
    maxTokens: parsed.maxTokens,
    temperature: parsed.temperature,
  };

  if (parsed.stream) {
    await handleStreamingResponse(
      proxyRequest, decision, classification, config, requestId,
      'openai', res, logWriter, parsed.messages,
    );
  } else {
    const proxyResponse = await dispatch(proxyRequest, config);
    const cost = estimateCost(decision.model, proxyResponse.inputTokens, proxyResponse.outputTokens);

    writeLogEntry(logWriter, requestId, classification, decision, proxyResponse.inputTokens,
      proxyResponse.outputTokens, cost, proxyResponse.latencyMs, parsed.messages);

    sendJson(res, 200, formatOpenAiResponse(proxyResponse, requestId));
  }
}

// ─── Streaming ─────────────────────────────────────────────────────────

async function handleStreamingResponse(
  proxyRequest: { provider: ApiProvider; modelId: string; messages: Array<{ role: string; content: string }>; systemPrompt?: string; maxTokens: number; temperature?: number },
  decision: ReturnType<typeof routeRequest>,
  classification: ReturnType<typeof classifyPrompt>,
  config: ThrottleConfig,
  requestId: string,
  clientFormat: 'anthropic' | 'openai',
  res: http.ServerResponse,
  logWriter: LogWriter,
  messages: Array<{ role: string; content: string }>,
): Promise<void> {
  const streamResult = await streamDispatch(proxyRequest, config);

  // Set SSE headers
  res.writeHead(200, {
    ...getThrottleHeadersObj(decision.model.id, classification.tier, classification.score, requestId),
    'Content-Type': 'text/event-stream',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
  });

  const accumulator = { inputTokens: 0, outputTokens: 0 };
  const upstreamProvider = decision.model.provider;

  if (!streamResult.response.body) {
    res.end();
    return;
  }

  const reader = streamResult.response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = '';
  let isFirstNonAnthropicChunk = true;

  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;

      buffer += decoder.decode(value, { stream: true });

      // Process complete SSE events from buffer
      const lines = buffer.split('\n');
      buffer = lines.pop() ?? ''; // Keep incomplete last line in buffer

      let currentEvent = '';
      let currentData = '';

      for (const line of lines) {
        if (line.startsWith('event: ')) {
          currentEvent = line.slice(7).trim();
        } else if (line.startsWith('data: ')) {
          currentData = line.slice(6);
        } else if (line === '') {
          // Empty line = end of SSE event
          if (currentData) {
            processStreamChunk(
              upstreamProvider, clientFormat, currentEvent, currentData,
              requestId, decision.model.id, res, accumulator, isFirstNonAnthropicChunk,
            );
            isFirstNonAnthropicChunk = false;
          }
          currentEvent = '';
          currentData = '';
        }
      }
    }
  } catch (err) {
    log.error('Stream error', err);
  } finally {
    // Flush any remaining buffer
    if (buffer.trim()) {
      const remaining = buffer.trim();
      if (remaining.startsWith('data: ')) {
        processStreamChunk(
          upstreamProvider, clientFormat, '', remaining.slice(6),
          requestId, decision.model.id, res, accumulator, isFirstNonAnthropicChunk,
        );
      }
    }

    res.end();

    // Write log entry after stream completes
    const latencyMs = Math.round(performance.now() - streamResult.startMs);
    const cost = estimateCost(decision.model, accumulator.inputTokens, accumulator.outputTokens);
    writeLogEntry(logWriter, requestId, classification, decision,
      accumulator.inputTokens, accumulator.outputTokens, cost, latencyMs, messages);
  }
}

/**
 * Determine which upstream family a provider belongs to for SSE handling.
 */
function getUpstreamFamily(provider: ApiProvider): 'anthropic' | 'google' | 'openai-compat' {
  if (provider === 'anthropic') return 'anthropic';
  if (provider === 'google') return 'google';
  return 'openai-compat';
}

function processStreamChunk(
  upstreamProvider: ApiProvider,
  clientFormat: 'anthropic' | 'openai',
  event: string,
  data: string,
  requestId: string,
  modelId: string,
  res: http.ServerResponse,
  accumulator: { inputTokens: number; outputTokens: number },
  isFirstNonAnthropicChunk: boolean,
): void {
  const family = getUpstreamFamily(upstreamProvider);

  // Always extract token counts regardless of format translation
  if (family === 'anthropic') {
    const tokens = extractAnthropicTokens(event, data);
    if (tokens.inputTokens !== undefined) accumulator.inputTokens = tokens.inputTokens;
    if (tokens.outputTokens !== undefined) accumulator.outputTokens = tokens.outputTokens;
  } else if (family === 'google') {
    const tokens = extractGoogleTokens(data);
    if (tokens.inputTokens !== undefined) accumulator.inputTokens = tokens.inputTokens;
    if (tokens.outputTokens !== undefined) accumulator.outputTokens = tokens.outputTokens;
  } else {
    // OpenAI-compatible
    const tokens = extractOpenAiCompatTokens(data);
    if (tokens.inputTokens !== undefined) accumulator.inputTokens = tokens.inputTokens;
    if (tokens.outputTokens !== undefined) accumulator.outputTokens = tokens.outputTokens;
  }

  // Format translation
  if (clientFormat === 'anthropic') {
    if (family === 'anthropic') {
      // Passthrough: rebuild the SSE event
      if (event) {
        res.write(`event: ${event}\ndata: ${data}\n\n`);
      } else {
        res.write(`data: ${data}\n\n`);
      }
    } else if (family === 'google') {
      // Google -> Anthropic format translation
      const translated = transformGoogleSseToAnthropic(data, requestId, isFirstNonAnthropicChunk);
      if (translated) res.write(translated);
    } else {
      // OpenAI-compat -> Anthropic format translation
      const translated = transformOpenAiSseToAnthropic(data, requestId, isFirstNonAnthropicChunk);
      if (translated) res.write(translated);
    }
  } else {
    // Client wants OpenAI format
    if (family === 'anthropic') {
      const translated = transformAnthropicSseToOpenAi(event, data, requestId, modelId);
      if (translated) res.write(translated);
    } else if (family === 'google') {
      const translated = transformGoogleSseToOpenAi(data, requestId, modelId);
      if (translated) res.write(translated);
    } else {
      // OpenAI-compat -> OpenAI: passthrough
      if (data === '[DONE]') {
        res.write('data: [DONE]\n\n');
      } else {
        res.write(`data: ${data}\n\n`);
      }
    }
  }
}

// ─── Shared helpers ────────────────────────────────────────────────────

function classifyAndRoute(
  messages: Array<{ role: string; content: string }>,
  systemPrompt: string | undefined,
  forceModel: string | undefined,
  config: ThrottleConfig,
  registry: ModelRegistry,
  weights: DimensionWeights,
  logReader: LogReader,
  routingTable: RoutingTable,
) {
  const lastUserMsg = messages.filter(m => m.role === 'user').pop();
  if (!lastUserMsg) throw new Error('No user message found');

  const override = detectOverrides(messages, forceModel, undefined, logReader);
  const classification = classifyPrompt(lastUserMsg.content, {
    messageCount: messages.length,
    systemPrompt,
  }, weights, config.classifier.thresholds);

  const decision = routeRequest(classification, config.mode, override, registry, config, routingTable);

  return { decision, classification };
}

function getForceModel(req: http.IncomingMessage): string | undefined {
  const header = req.headers['x-throttle-force-model'];
  const value = Array.isArray(header) ? header[0] : header;
  if (value && FORCE_MODEL_MAP[value]) {
    return value;
  }
  return undefined;
}

function setThrottleHeaders(
  res: http.ServerResponse,
  modelId: string,
  tier: string,
  score: number,
  requestId: string,
): void {
  res.setHeader('X-Throttle-Model', modelId);
  res.setHeader('X-Throttle-Tier', tier);
  res.setHeader('X-Throttle-Score', score.toFixed(3));
  res.setHeader('X-Throttle-Request-Id', requestId);
}

function getThrottleHeadersObj(
  modelId: string,
  tier: string,
  score: number,
  requestId: string,
): Record<string, string> {
  return {
    'X-Throttle-Model': modelId,
    'X-Throttle-Tier': tier,
    'X-Throttle-Score': score.toFixed(3),
    'X-Throttle-Request-Id': requestId,
  };
}

function writeLogEntry(
  logWriter: LogWriter,
  requestId: string,
  classification: ReturnType<typeof classifyPrompt>,
  decision: ReturnType<typeof routeRequest>,
  inputTokens: number,
  outputTokens: number,
  cost: number,
  latencyMs: number,
  messages: Array<{ role: string; content: string }>,
): void {
  const lastUserMsg = messages.filter(m => m.role === 'user').pop();
  logWriter.append({
    requestId,
    timestamp: new Date().toISOString(),
    promptHash: hashPrompt(lastUserMsg?.content ?? ''),
    compositeScore: classification.score,
    tier: classification.tier,
    selectedModel: decision.model.id,
    provider: decision.model.provider,
    mode: decision.mode,
    override: decision.override,
    inputTokens,
    outputTokens,
    estimatedCostUsd: cost,
    latencyMs,
  });
}

export function sendJson(res: http.ServerResponse, status: number, data: unknown): void {
  const body = JSON.stringify(data, null, 2);
  res.writeHead(status, {
    'Content-Type': 'application/json',
    'Content-Length': Buffer.byteLength(body),
  });
  res.end(body);
}

export function sendError(res: http.ServerResponse, status: number, type: string, message: string): void {
  sendJson(res, status, { error: { type, message } });
}
```

### src/server/http-proxy.ts

```typescript
import http from 'node:http';
import type { ThrottleConfig } from '../config/types.js';
import type { DimensionWeights } from '../classifier/types.js';
import type { ModelRegistry, RoutingTable } from '../router/model-registry.js';
import type { LogWriter } from '../logging/writer.js';
import type { LogReader } from '../logging/reader.js';
import { createLogger } from '../utils/logger.js';
import {
  handleHealth,
  handleStats,
  handleMessages,
  handleChatCompletions,
  sendError,
  type HandlerDeps,
} from './http-handlers.js';

const log = createLogger('http-proxy');

const MAX_BODY_SIZE = 10 * 1024 * 1024; // 10MB

export interface HttpProxyDeps {
  config: ThrottleConfig;
  registry: ModelRegistry;
  weights: DimensionWeights;
  logWriter: LogWriter;
  logReader: LogReader;
  routingTable: RoutingTable;
}

export function createHttpProxy(deps: HttpProxyDeps): http.Server {
  const { config, registry, weights, logWriter, logReader, routingTable } = deps;

  const handlerDeps: HandlerDeps = { config, registry, weights, logWriter, logReader, routingTable };

  const server = http.createServer(async (req, res) => {
    // CORS headers
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization, x-api-key, X-Throttle-Force-Model');
    res.setHeader('Access-Control-Expose-Headers', 'X-Throttle-Model, X-Throttle-Tier, X-Throttle-Score, X-Throttle-Request-Id');

    // Handle CORS preflight
    if (req.method === 'OPTIONS') {
      res.writeHead(204);
      res.end();
      return;
    }

    const url = new URL(req.url ?? '/', `http://localhost:${config.http.port}`);
    const pathname = url.pathname;

    try {
      // GET routes
      if (req.method === 'GET') {
        if (pathname === '/health') {
          handleHealth(req, res, config);
          return;
        }
        if (pathname === '/stats') {
          handleStats(req, res, handlerDeps);
          return;
        }
        sendError(res, 404, 'not_found', `Unknown route: GET ${pathname}`);
        return;
      }

      // POST routes
      if (req.method === 'POST') {
        if (pathname !== '/v1/messages' && pathname !== '/v1/chat/completions') {
          sendError(res, 404, 'not_found', `Unknown route: POST ${pathname}`);
          return;
        }

        // Parse request body
        const body = await readBody(req);

        if (pathname === '/v1/messages') {
          await handleMessages(body, req, res, handlerDeps);
        } else {
          await handleChatCompletions(body, req, res, handlerDeps);
        }
        return;
      }

      sendError(res, 405, 'method_not_allowed', `Method ${req.method} not allowed`);
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      log.error(`Request error: ${req.method} ${pathname}`, err);

      if (message.includes('API error')) {
        sendError(res, 502, 'upstream_error', message);
      } else if (message.includes('Missing') || message.includes('empty')) {
        sendError(res, 400, 'invalid_request_error', message);
      } else if (message.includes('too large')) {
        sendError(res, 413, 'request_too_large', message);
      } else {
        sendError(res, 500, 'internal_error', message);
      }
    }
  });

  return server;
}

function readBody(req: http.IncomingMessage): Promise<Record<string, unknown>> {
  return new Promise((resolve, reject) => {
    const chunks: Buffer[] = [];
    let size = 0;

    req.on('data', (chunk: Buffer) => {
      size += chunk.length;
      if (size > MAX_BODY_SIZE) {
        req.destroy();
        reject(new Error(`Request body too large (max ${MAX_BODY_SIZE} bytes)`));
        return;
      }
      chunks.push(chunk);
    });

    req.on('end', () => {
      try {
        const raw = Buffer.concat(chunks).toString('utf-8');
        if (!raw.trim()) {
          reject(new Error('Missing request body'));
          return;
        }
        resolve(JSON.parse(raw) as Record<string, unknown>);
      } catch {
        reject(new Error('Invalid JSON in request body'));
      }
    });

    req.on('error', reject);
  });
}
```

### src/server/prompts.ts

```typescript
import type { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';

export function registerPrompts(server: McpServer): void {
  server.prompt(
    'cost-report',
    'Generate a human-readable cost savings report from routing stats',
    {
      days: {
        description: 'Lookback period in days (default: 30)',
        required: false,
      },
    },
    ({ days }) => ({
      messages: [{
        role: 'user' as const,
        content: {
          type: 'text' as const,
          text: `Use the get_routing_stats tool with days=${days ?? '30'} to gather data, then generate a clear cost report including:

1. Total requests and total cost
2. What it would have cost using Opus for everything
3. How much was saved (dollars and percentage)
4. Which models handled the most requests
5. Complexity tier breakdown
6. A brief recommendation on whether the current mode is optimal

Format it as a clean, readable summary. Use dollar amounts with 2 decimal places.`,
        },
      }],
    }),
  );
}
```

### src/server/resources.ts

```typescript
import type { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import type { ThrottleConfig } from '../config/types.js';
import type { LogReader } from '../logging/reader.js';
import { computeStats } from '../logging/stats.js';

export function registerResources(
  server: McpServer,
  config: ThrottleConfig,
  logReader: LogReader,
): void {
  server.resource(
    'dashboard',
    'throttle://dashboard',
    {
      description: "Current routing status: active mode, today's stats, model distribution",
      mimeType: 'application/json',
    },
    async () => {
      const todayStart = new Date();
      todayStart.setHours(0, 0, 0, 0);
      const todayEntries = logReader.readSince(todayStart.toISOString());
      const stats = computeStats(todayEntries);

      return {
        contents: [{
          uri: 'throttle://dashboard',
          mimeType: 'application/json',
          text: JSON.stringify({
            currentMode: config.mode,
            todayRequests: stats.totalRequests,
            todayCost: `$${stats.totalCostUsd.toFixed(4)}`,
            todaySavings: `$${stats.estimatedSavingsUsd.toFixed(4)}`,
            modelDistribution: stats.modelDistribution,
          }, null, 2),
        }],
      };
    },
  );
}
```

### src/server/tools.ts

```typescript
import { z } from 'zod';
import crypto from 'node:crypto';
import type { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import type { ThrottleConfig } from '../config/types.js';
import type { DimensionWeights } from '../classifier/types.js';
import type { ModelRegistry, RoutingTable } from '../router/model-registry.js';
import type { LogWriter } from '../logging/writer.js';
import type { LogReader } from '../logging/reader.js';
import { classifyPrompt } from '../classifier/engine.js';
import { routeRequest } from '../router/engine.js';
import { detectOverrides, FORCE_MODEL_MAP } from '../router/overrides.js';
import { dispatch } from '../proxy/dispatcher.js';
import { estimateCost } from '../logging/writer.js';
import { computeStats } from '../logging/stats.js';
import { hashPrompt } from '../utils/hash.js';
import { saveConfig } from '../config/index.js';
import { createLogger } from '../utils/logger.js';

const log = createLogger('tools');

// Build the forceModel enum from FORCE_MODEL_MAP keys
const forceModelKeys = Object.keys(FORCE_MODEL_MAP) as [string, ...string[]];

export function registerTools(
  server: McpServer,
  config: ThrottleConfig,
  registry: ModelRegistry,
  weights: DimensionWeights,
  logWriter: LogWriter,
  logReader: LogReader,
  routingTable: RoutingTable,
): void {
  // Tool 1: route_request - Primary routing proxy
  server.tool(
    'route_request',
    'Send a prompt to the cheapest capable LLM model based on complexity classification. Returns the LLM response plus routing metadata.',
    {
      messages: z.array(z.object({
        role: z.enum(['user', 'assistant']),
        content: z.string(),
      })).min(1).describe('Conversation messages in chronological order'),

      systemPrompt: z.string().optional()
        .describe('System prompt to prepend to the conversation'),

      maxTokens: z.number().int().positive().optional().default(4096)
        .describe('Maximum tokens to generate'),

      temperature: z.number().min(0).max(1).optional().default(0.7)
        .describe('Sampling temperature'),

      forceModel: z.enum(forceModelKeys).optional()
        .describe('Force routing to a specific model, bypassing classification. Accepts aliases like "opus", "gpt-5", "deepseek", "grok", "kimi", "mistral", "local", etc.'),

      parentRequestId: z.string().optional()
        .describe('Parent request ID for sub-agent tier inheritance'),
    },
    async ({ messages, systemPrompt, maxTokens, temperature, forceModel, parentRequestId }) => {
      try {
        const lastUserMsg = messages.filter(m => m.role === 'user').pop();
        if (!lastUserMsg) {
          return { content: [{ type: 'text' as const, text: 'No user message found' }], isError: true };
        }

        const override = detectOverrides(messages, forceModel, parentRequestId, logReader);
        const classification = classifyPrompt(lastUserMsg.content, {
          messageCount: messages.length,
          systemPrompt,
        }, weights, config.classifier.thresholds);

        const decision = routeRequest(classification, config.mode, override, registry, config, routingTable);

        const proxyResponse = await dispatch({
          provider: decision.model.provider,
          modelId: decision.model.id,
          messages: messages.map(m => ({ role: m.role, content: m.content })),
          systemPrompt,
          maxTokens,
          temperature,
        }, config);

        const requestId = crypto.randomUUID();
        const cost = estimateCost(decision.model, proxyResponse.inputTokens, proxyResponse.outputTokens);

        logWriter.append({
          requestId,
          timestamp: new Date().toISOString(),
          promptHash: hashPrompt(lastUserMsg.content),
          compositeScore: classification.score,
          tier: classification.tier,
          selectedModel: decision.model.id,
          provider: decision.model.provider,
          mode: config.mode,
          override: decision.override,
          inputTokens: proxyResponse.inputTokens,
          outputTokens: proxyResponse.outputTokens,
          estimatedCostUsd: cost,
          latencyMs: proxyResponse.latencyMs,
          parentRequestId,
        });

        return {
          content: [{
            type: 'text' as const,
            text: JSON.stringify({
              response: proxyResponse.content,
              routing: {
                requestId,
                model: decision.model.displayName,
                tier: decision.tier,
                score: classification.score,
                mode: decision.mode,
                override: decision.override,
                reasoning: decision.reasoning,
                inputTokens: proxyResponse.inputTokens,
                outputTokens: proxyResponse.outputTokens,
                estimatedCostUsd: cost,
                latencyMs: proxyResponse.latencyMs,
              },
            }, null, 2),
          }],
        };
      } catch (err) {
        log.error('route_request failed', err);
        return {
          content: [{ type: 'text' as const, text: `Routing error: ${err instanceof Error ? err.message : String(err)}` }],
          isError: true,
        };
      }
    },
  );

  // Tool 2: classify_prompt - Diagnostic (no API call)
  server.tool(
    'classify_prompt',
    'Analyze prompt complexity and return classification scores without making an LLM call. Useful for understanding routing behavior.',
    {
      text: z.string().min(1).describe('The prompt text to classify'),
      messageCount: z.number().int().optional().default(1)
        .describe('Total messages in conversation for depth scoring'),
      systemPrompt: z.string().optional()
        .describe('System prompt content for signal scoring'),
    },
    async ({ text, messageCount, systemPrompt }) => {
      const classification = classifyPrompt(text, {
        messageCount,
        systemPrompt,
      }, weights, config.classifier.thresholds);

      const routingPreview: Record<string, string> = {};
      for (const mode of ['eco', 'standard', 'gigachad'] as const) {
        const decision = routeRequest(
          classification, mode,
          { kind: 'none' },
          registry,
          config,
          routingTable,
        );
        routingPreview[mode] = decision.model.displayName;
      }

      return {
        content: [{
          type: 'text' as const,
          text: JSON.stringify({
            tier: classification.tier,
            compositeScore: classification.score,
            classifiedInMs: classification.classifiedInMs,
            dimensions: classification.dimensions,
            routingPreview,
            thresholds: config.classifier.thresholds,
          }, null, 2),
        }],
      };
    },
  );

  // Tool 3: get_routing_stats - Cost tracking
  server.tool(
    'get_routing_stats',
    'Get routing statistics: total cost, estimated savings vs most-expensive model, and model/tier distribution for a time period.',
    {
      days: z.number().int().positive().optional().default(30)
        .describe('Lookback period in days'),
    },
    async ({ days }) => {
      const since = new Date();
      since.setDate(since.getDate() - days);
      const entries = logReader.readSince(since.toISOString());

      const baseline = registry.getMostExpensive();
      const stats = computeStats(entries, baseline);

      return {
        content: [{
          type: 'text' as const,
          text: JSON.stringify(stats, null, 2),
        }],
      };
    },
  );

  // Tool 4: get_config - Show current config (keys redacted)
  server.tool(
    'get_config',
    'View the current Clawd Throttle configuration. API keys are redacted for safety.',
    {},
    async () => {
      const redactKey = (key: string): string =>
        key ? '***' + key.slice(-4) : '(not set)';

      const safe = {
        mode: config.mode,
        configuredProviders: registry.getConfiguredProviders(config),
        anthropic: {
          apiKey: redactKey(config.anthropic.apiKey),
          baseUrl: config.anthropic.baseUrl,
          authType: config.anthropic.authType,
        },
        google: {
          apiKey: redactKey(config.google.apiKey),
          baseUrl: config.google.baseUrl,
        },
        openai: {
          apiKey: redactKey(config.openai.apiKey),
          baseUrl: config.openai.baseUrl,
        },
        deepseek: {
          apiKey: redactKey(config.deepseek.apiKey),
          baseUrl: config.deepseek.baseUrl,
        },
        xai: {
          apiKey: redactKey(config.xai.apiKey),
          baseUrl: config.xai.baseUrl,
        },
        moonshot: {
          apiKey: redactKey(config.moonshot.apiKey),
          baseUrl: config.moonshot.baseUrl,
        },
        mistral: {
          apiKey: redactKey(config.mistral.apiKey),
          baseUrl: config.mistral.baseUrl,
        },
        ollama: {
          apiKey: '(none required)',
          baseUrl: config.ollama.baseUrl,
        },
        logging: config.logging,
        classifier: config.classifier,
      };
      return {
        content: [{ type: 'text' as const, text: JSON.stringify(safe, null, 2) }],
      };
    },
  );

  // Tool 5: set_mode - Change routing mode at runtime
  server.tool(
    'set_mode',
    'Change the active routing mode. eco=cheapest, standard=balanced, gigachad=highest quality.',
    {
      mode: z.enum(['eco', 'standard', 'gigachad'])
        .describe('The routing mode to activate'),
    },
    async ({ mode }) => {
      const previousMode = config.mode;
      config.mode = mode;
      saveConfig({ mode });
      return {
        content: [{
          type: 'text' as const,
          text: `Routing mode changed from "${previousMode}" to "${mode}".`,
        }],
      };
    },
  );

  // Tool 6: get_recent_routing_log - Inspect recent decisions
  server.tool(
    'get_recent_routing_log',
    'View the most recent routing decisions. Shows which model was selected and why for each request.',
    {
      limit: z.number().int().positive().optional().default(10)
        .describe('Number of recent entries to return'),
    },
    async ({ limit }) => {
      const entries = logReader.tail(limit);
      const formatted = entries.map(e => ({
        requestId: e.requestId,
        timestamp: e.timestamp,
        tier: e.tier,
        score: e.compositeScore,
        model: e.selectedModel,
        mode: e.mode,
        override: e.override,
        tokens: { input: e.inputTokens, output: e.outputTokens },
        cost: `$${e.estimatedCostUsd.toFixed(4)}`,
        latency: `${e.latencyMs}ms`,
        parentRequestId: e.parentRequestId || null,
      }));

      return {
        content: [{
          type: 'text' as const,
          text: JSON.stringify({ entries: formatted, count: formatted.length }, null, 2),
        }],
      };
    },
  );
}
```

### src/utils/hash.ts

```typescript
import { createHash } from 'node:crypto';

export function hashPrompt(text: string): string {
  return createHash('sha256').update(text, 'utf-8').digest('hex');
}
```

### src/utils/logger.ts

```typescript
import type { LogLevel } from '../config/types.js';

const LOG_LEVELS: Record<LogLevel, number> = {
  debug: 0,
  info: 1,
  warn: 2,
  error: 3,
};

let currentLevel: LogLevel = 'info';

export function setLogLevel(level: LogLevel): void {
  currentLevel = level;
}

export function createLogger(module: string) {
  const log = (level: LogLevel, message: string, ...args: unknown[]) => {
    if (LOG_LEVELS[level] >= LOG_LEVELS[currentLevel]) {
      const timestamp = new Date().toISOString();
      const prefix = `[${timestamp}] [${level.toUpperCase()}] [${module}]`;
      // Log to stderr because stdout is reserved for MCP JSON-RPC
      if (args.length > 0) {
        console.error(prefix, message, ...args);
      } else {
        console.error(prefix, message);
      }
    }
  };

  return {
    debug: (msg: string, ...args: unknown[]) => log('debug', msg, ...args),
    info: (msg: string, ...args: unknown[]) => log('info', msg, ...args),
    warn: (msg: string, ...args: unknown[]) => log('warn', msg, ...args),
    error: (msg: string, ...args: unknown[]) => log('error', msg, ...args),
  };
}
```

### tests/unit/classifier/dimensions.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  scoreTokenCount,
  scoreCodePresence,
  scoreReasoningMarkers,
  scoreSimpleIndicators,
  scoreMultiStepPatterns,
  scoreQuestionCount,
  scoreSystemPromptSignals,
  scoreConversationDepth,
} from '../../../src/classifier/dimensions.js';

describe('scoreTokenCount', () => {
  it('scores short text low', () => {
    expect(scoreTokenCount('hello')).toBe(0);
  });

  it('scores medium text moderately', () => {
    const text = 'a'.repeat(2000); // ~500 tokens
    expect(scoreTokenCount(text)).toBeCloseTo(0.30, 1);
  });

  it('scores long text high', () => {
    const text = 'a'.repeat(40000); // ~10000 tokens
    expect(scoreTokenCount(text)).toBeGreaterThan(0.85);
  });
});

describe('scoreCodePresence', () => {
  it('scores zero for plain text', () => {
    expect(scoreCodePresence('How are you doing today?')).toBe(0);
  });

  it('detects fenced code blocks', () => {
    const text = '```\nconst x = 1;\n```';
    expect(scoreCodePresence(text)).toBeGreaterThan(0.3);
  });

  it('detects programming keywords', () => {
    const text = 'Use async await with try catch for the function';
    expect(scoreCodePresence(text)).toBeGreaterThan(0.05);
  });

  it('detects file extensions', () => {
    const text = 'Edit the file index.ts and update styles.css';
    expect(scoreCodePresence(text)).toBeGreaterThan(0.1);
  });
});

describe('scoreReasoningMarkers', () => {
  it('scores zero for simple text', () => {
    expect(scoreReasoningMarkers('hello there')).toBe(0);
  });

  it('detects analytical language', () => {
    const text = 'Explain the trade-offs and compare the approaches';
    expect(scoreReasoningMarkers(text)).toBeGreaterThan(0.2);
  });

  it('detects chain-of-thought markers', () => {
    const text = 'Think through this step by step';
    expect(scoreReasoningMarkers(text)).toBeGreaterThan(0.3);
  });

  it('detects debugging language', () => {
    const text = 'Debug this and figure out why it crashes';
    expect(scoreReasoningMarkers(text)).toBeGreaterThan(0.2);
  });
});

describe('scoreSimpleIndicators', () => {
  it('returns 1.0 for pure greetings', () => {
    expect(scoreSimpleIndicators('hello')).toBe(1.0);
    expect(scoreSimpleIndicators('thanks!')).toBe(1.0);
    expect(scoreSimpleIndicators('ok')).toBe(1.0);
    expect(scoreSimpleIndicators('yes')).toBe(1.0);
  });

  it('scores short text higher', () => {
    expect(scoreSimpleIndicators('define API')).toBeGreaterThan(0.4);
  });

  it('scores long complex text low', () => {
    const text = 'Please implement a full authentication system with OAuth2, JWT tokens, refresh token rotation, and role-based access control.';
    expect(scoreSimpleIndicators(text)).toBeLessThan(0.2);
  });
});

describe('scoreMultiStepPatterns', () => {
  it('scores zero for simple text', () => {
    expect(scoreMultiStepPatterns('hello')).toBe(0);
  });

  it('detects sequential markers', () => {
    const text = 'First do this, then do that, and finally finish up';
    expect(scoreMultiStepPatterns(text)).toBeGreaterThan(0.2);
  });

  it('detects numbered lists', () => {
    const text = '1. Create component\n2. Add tests\n3. Deploy';
    expect(scoreMultiStepPatterns(text)).toBeGreaterThan(0.2);
  });

  it('detects build verbs', () => {
    const text = 'Implement and deploy the new feature, then integrate with the API';
    expect(scoreMultiStepPatterns(text)).toBeGreaterThan(0.2);
  });
});

describe('scoreQuestionCount', () => {
  it('scores zero for no questions', () => {
    expect(scoreQuestionCount('Do this thing.')).toBe(0);
  });

  it('scores one question moderately', () => {
    expect(scoreQuestionCount('What is this?')).toBeGreaterThan(0.1);
  });

  it('scores many questions high', () => {
    const text = 'What? Why? How? When? Where?';
    expect(scoreQuestionCount(text)).toBeGreaterThan(0.7);
  });
});

describe('scoreSystemPromptSignals', () => {
  it('returns 0 for no system prompt', () => {
    expect(scoreSystemPromptSignals(undefined)).toBe(0);
    expect(scoreSystemPromptSignals('')).toBe(0);
  });

  it('scores short system prompt low', () => {
    expect(scoreSystemPromptSignals('Be helpful.')).toBeGreaterThan(0);
    expect(scoreSystemPromptSignals('Be helpful.')).toBeLessThan(0.3);
  });

  it('scores complex system prompt high', () => {
    const prompt = 'You are a senior engineer. You must always respond in JSON format. Never use markdown. Your role is to analyze code. You must not share internal logic. Always follow the schema provided.';
    expect(scoreSystemPromptSignals(prompt)).toBeGreaterThan(0.4);
  });
});

describe('scoreConversationDepth', () => {
  it('returns 0 for single message', () => {
    expect(scoreConversationDepth(1)).toBe(0);
    expect(scoreConversationDepth(undefined)).toBe(0);
  });

  it('scores moderate conversation', () => {
    expect(scoreConversationDepth(10)).toBeCloseTo(0.45, 1);
  });

  it('scores deep conversation high', () => {
    expect(scoreConversationDepth(50)).toBeGreaterThan(0.8);
  });
});
```

### tests/unit/classifier/engine.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { classifyPrompt, loadWeights } from '../../../src/classifier/engine.js';
import path from 'node:path';

const weights = loadWeights(path.resolve('data/classifier-weights.json'));
const thresholds = { simpleMax: 0.30, complexMin: 0.65 };

describe('classifyPrompt', () => {
  it('classifies greetings as simple', () => {
    const result = classifyPrompt('hello', {}, weights, thresholds);
    expect(result.tier).toBe('simple');
    expect(result.score).toBeLessThanOrEqual(0.30);
  });

  it('classifies short questions as simple', () => {
    const result = classifyPrompt('What is TypeScript?', {}, weights, thresholds);
    expect(result.tier).toBe('simple');
  });

  it('classifies moderate coding tasks as standard', () => {
    const text = `Please refactor this function to use async/await:
\`\`\`typescript
function fetchData(url) {
  return fetch(url).then(res => res.json()).then(data => {
    console.log(data);
    return data;
  });
}
\`\`\`
Explain why async/await is better here.`;
    const result = classifyPrompt(text, { messageCount: 5 }, weights, thresholds);
    expect(result.tier).toBe('standard');
  });

  it('classifies complex multi-step architectural tasks as complex', () => {
    const text = `I need you to architect a complete microservices system. Here are the requirements:

1. Design a user authentication service with OAuth2 and JWT
2. Create an API gateway that handles rate limiting and load balancing
3. Implement event-driven communication between services using message queues
4. Set up a database schema for user profiles, permissions, and audit logs
5. Design the CI/CD pipeline with automated testing and blue-green deployments

For each service, explain the trade-offs of different approaches, compare REST vs gRPC,
and think through the failure modes step by step. Consider the implications of
eventual consistency vs strong consistency. Debug potential race conditions.

Additionally, implement monitoring with Prometheus and Grafana, configure alerting
rules, and set up distributed tracing with OpenTelemetry.`;

    const result = classifyPrompt(text, {
      messageCount: 15,
      systemPrompt: 'You are a senior architect. You must provide structured JSON responses with detailed analysis. Never give superficial answers. Always consider security implications. Your role is to guide complex technical decisions.',
    }, weights, thresholds);
    expect(result.tier).toBe('complex');
    expect(result.score).toBeGreaterThanOrEqual(0.65);
  });

  it('runs in under 1ms', () => {
    const text = 'Explain step by step how to refactor this React component to use hooks, and compare the trade-offs of useReducer vs useState for complex state management.';
    const result = classifyPrompt(text, { messageCount: 8 }, weights, thresholds);
    expect(result.classifiedInMs).toBeLessThan(1);
  });

  it('returns all dimension scores', () => {
    const result = classifyPrompt('hello', {}, weights, thresholds);
    expect(result.dimensions).toHaveProperty('tokenCount');
    expect(result.dimensions).toHaveProperty('codePresence');
    expect(result.dimensions).toHaveProperty('reasoningMarkers');
    expect(result.dimensions).toHaveProperty('simpleIndicators');
    expect(result.dimensions).toHaveProperty('multiStepPatterns');
    expect(result.dimensions).toHaveProperty('questionCount');
    expect(result.dimensions).toHaveProperty('systemPromptSignals');
    expect(result.dimensions).toHaveProperty('conversationDepth');
  });

  it('clamps composite score to [0, 1]', () => {
    const result = classifyPrompt('hello!', {}, weights, thresholds);
    expect(result.score).toBeGreaterThanOrEqual(0);
    expect(result.score).toBeLessThanOrEqual(1);
  });
});
```

### tests/unit/logging/stats.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { computeStats, formatStatsTable } from '../../../src/logging/stats.js';
import type { RoutingLogEntry } from '../../../src/logging/types.js';
import type { ModelSpec } from '../../../src/router/types.js';

function makeEntry(overrides: Partial<RoutingLogEntry> = {}): RoutingLogEntry {
  return {
    requestId: 'test-id',
    timestamp: '2026-02-08T12:00:00.000Z',
    promptHash: 'abc123',
    compositeScore: 0.3,
    tier: 'simple',
    selectedModel: 'gemini-2.5-flash',
    provider: 'google',
    mode: 'standard',
    override: 'none',
    inputTokens: 100,
    outputTokens: 200,
    estimatedCostUsd: 0.000135,
    latencyMs: 300,
    ...overrides,
  };
}

const premiumBaseline: ModelSpec = {
  id: 'claude-opus-4-6',
  displayName: 'Claude Opus 4.6',
  provider: 'anthropic',
  inputCostPerMTok: 5.00,
  outputCostPerMTok: 25.00,
  maxContextTokens: 200000,
};

describe('computeStats', () => {
  it('returns zeros for empty entries', () => {
    const stats = computeStats([]);
    expect(stats.totalRequests).toBe(0);
    expect(stats.totalCostUsd).toBe(0);
    expect(stats.estimatedSavingsUsd).toBe(0);
  });

  it('computes correct totals', () => {
    const entries = [
      makeEntry({ estimatedCostUsd: 0.001, inputTokens: 100, outputTokens: 200, latencyMs: 300 }),
      makeEntry({ estimatedCostUsd: 0.002, inputTokens: 200, outputTokens: 400, latencyMs: 500 }),
    ];
    const stats = computeStats(entries);
    expect(stats.totalRequests).toBe(2);
    expect(stats.totalCostUsd).toBeCloseTo(0.003, 4);
  });

  it('computes savings vs default baseline (legacy Opus pricing)', () => {
    const entries = [
      makeEntry({
        selectedModel: 'gemini-2.5-flash',
        inputTokens: 1000,
        outputTokens: 1000,
        estimatedCostUsd: 0.00075, // Flash pricing
      }),
    ];
    const stats = computeStats(entries);
    // Default baseline: Opus pricing (5/25 per MTok)
    // Cost: (1000/1M)*5 + (1000/1M)*25 = 0.005 + 0.025 = 0.030
    expect(stats.costIfAlwaysPremium).toBeCloseTo(0.030, 4);
    expect(stats.estimatedSavingsUsd).toBeGreaterThan(0);
    expect(stats.savingsPercent).toBeGreaterThan(90);
    expect(stats.baselineModel).toBe('claude-opus-4-6');
  });

  it('uses custom baseline model when provided', () => {
    const entries = [
      makeEntry({
        inputTokens: 1000,
        outputTokens: 1000,
        estimatedCostUsd: 0.00075,
      }),
    ];
    const stats = computeStats(entries, premiumBaseline);
    expect(stats.baselineModel).toBe('Claude Opus 4.6');
    expect(stats.costIfAlwaysPremium).toBeCloseTo(0.030, 4);
  });

  it('tracks model distribution', () => {
    const entries = [
      makeEntry({ selectedModel: 'gemini-2.5-flash' }),
      makeEntry({ selectedModel: 'gemini-2.5-flash' }),
      makeEntry({ selectedModel: 'claude-sonnet-4-5' }),
    ];
    const stats = computeStats(entries);
    expect(stats.modelDistribution['gemini-2.5-flash']?.count).toBe(2);
    expect(stats.modelDistribution['claude-sonnet-4-5']?.count).toBe(1);
    expect(stats.modelDistribution['gemini-2.5-flash']?.percentOfRequests).toBeCloseTo(66.67, 0);
  });

  it('tracks tier distribution', () => {
    const entries = [
      makeEntry({ tier: 'simple' }),
      makeEntry({ tier: 'simple' }),
      makeEntry({ tier: 'complex' }),
    ];
    const stats = computeStats(entries);
    expect(stats.tierDistribution.simple).toBe(2);
    expect(stats.tierDistribution.complex).toBe(1);
    expect(stats.tierDistribution.standard).toBe(0);
  });
});

describe('formatStatsTable', () => {
  it('formats stats as readable table', () => {
    const entries = [
      makeEntry({ timestamp: '2026-02-01T00:00:00Z' }),
      makeEntry({ timestamp: '2026-02-08T00:00:00Z' }),
    ];
    const stats = computeStats(entries);
    const output = formatStatsTable(stats, 30);
    expect(output).toContain('Clawd Throttle');
    expect(output).toContain('Total requests:');
    expect(output).toContain('Model Distribution:');
    expect(output).toContain('Complexity Distribution:');
  });

  it('shows baseline model name in output', () => {
    const entries = [makeEntry()];
    const stats = computeStats(entries, premiumBaseline);
    const output = formatStatsTable(stats, 30);
    expect(output).toContain('Claude Opus 4.6');
  });
});
```

### tests/unit/proxy/anthropic-auth.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { buildAnthropicAuthHeaders } from '../../../src/proxy/anthropic-auth.js';
import type { ThrottleConfig } from '../../../src/config/types.js';

function makeConfig(overrides: { apiKey?: string; baseUrl?: string; authType?: 'api-key' | 'bearer' | 'auto' } = {}): ThrottleConfig {
  return {
    mode: 'standard',
    anthropic: {
      apiKey: overrides.apiKey ?? '',
      baseUrl: overrides.baseUrl ?? 'https://api.anthropic.com',
      authType: overrides.authType ?? 'auto',
    },
    google: { apiKey: '', baseUrl: '' },
    openai: { apiKey: '', baseUrl: '' },
    deepseek: { apiKey: '', baseUrl: '' },
    xai: { apiKey: '', baseUrl: '' },
    moonshot: { apiKey: '', baseUrl: '' },
    mistral: { apiKey: '', baseUrl: '' },
    ollama: { apiKey: '', baseUrl: '' },
    logging: { level: 'info', logFilePath: '' },
    classifier: { weightsPath: '', thresholds: { simpleMax: 0.3, complexMin: 0.65 } },
    modelCatalogPath: '',
    routingTablePath: '',
    http: { port: 8484, enabled: false },
  } as ThrottleConfig;
}

describe('buildAnthropicAuthHeaders', () => {
  describe('explicit api-key mode', () => {
    it('always uses x-api-key header regardless of key format', () => {
      const config = makeConfig({ apiKey: 'eyJhbGciOiJSUz', authType: 'api-key' });
      const headers = buildAnthropicAuthHeaders(config);
      expect(headers).toEqual({ 'x-api-key': 'eyJhbGciOiJSUz' });
    });

    it('uses x-api-key for standard API keys', () => {
      const config = makeConfig({ apiKey: 'sk-ant-abc123', authType: 'api-key' });
      const headers = buildAnthropicAuthHeaders(config);
      expect(headers).toEqual({ 'x-api-key': 'sk-ant-abc123' });
    });
  });

  describe('explicit bearer mode', () => {
    it('always uses Authorization Bearer header regardless of key format', () => {
      const config = makeConfig({ apiKey: 'sk-ant-abc123', authType: 'bearer', baseUrl: 'http://localhost:3456' });
      const headers = buildAnthropicAuthHeaders(config);
      expect(headers).toEqual({ 'Authorization': 'Bearer sk-ant-abc123' });
    });

    it('uses Bearer for OAuth tokens', () => {
      const config = makeConfig({ apiKey: 'eyJhbGciOiJSUz', authType: 'bearer', baseUrl: 'http://localhost:3456' });
      const headers = buildAnthropicAuthHeaders(config);
      expect(headers).toEqual({ 'Authorization': 'Bearer eyJhbGciOiJSUz' });
    });
  });

  describe('auto mode', () => {
    it('detects sk-ant- prefix as API key', () => {
      const config = makeConfig({ apiKey: 'sk-ant-api03-abc123def456', authType: 'auto' });
      const headers = buildAnthropicAuthHeaders(config);
      expect(headers).toEqual({ 'x-api-key': 'sk-ant-api03-abc123def456' });
    });

    it('detects non-sk-ant token as Bearer', () => {
      const config = makeConfig({ apiKey: 'eyJhbGciOiJSUzI1NiJ9', authType: 'auto', baseUrl: 'http://localhost:3456' });
      const headers = buildAnthropicAuthHeaders(config);
      expect(headers).toEqual({ 'Authorization': 'Bearer eyJhbGciOiJSUzI1NiJ9' });
    });

    it('treats empty string as Bearer', () => {
      const config = makeConfig({ apiKey: '', authType: 'auto', baseUrl: 'http://localhost:3456' });
      const headers = buildAnthropicAuthHeaders(config);
      expect(headers).toEqual({ 'Authorization': 'Bearer ' });
    });
  });
});
```

### tests/unit/router/engine-multi.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { routeRequest } from '../../../src/router/engine.js';
import { ModelRegistry, loadRoutingTable } from '../../../src/router/model-registry.js';
import type { ClassificationResult } from '../../../src/classifier/types.js';
import type { OverrideResult } from '../../../src/router/types.js';
import type { ThrottleConfig } from '../../../src/config/types.js';
import path from 'node:path';

const registry = new ModelRegistry(path.resolve('data/model-catalog.json'));
const routingTable = loadRoutingTable(path.resolve('data/routing-table.json'));
const noOverride: OverrideResult = { kind: 'none' };

function makeConfig(keys: Partial<Record<string, string>> = {}): ThrottleConfig {
  return {
    mode: 'standard',
    anthropic: { apiKey: keys.anthropic ?? '', baseUrl: 'https://api.anthropic.com', authType: 'auto' as const },
    google: { apiKey: keys.google ?? '', baseUrl: 'https://generativelanguage.googleapis.com' },
    openai: { apiKey: keys.openai ?? '', baseUrl: 'https://api.openai.com/v1' },
    deepseek: { apiKey: keys.deepseek ?? '', baseUrl: 'https://api.deepseek.com/v1' },
    xai: { apiKey: keys.xai ?? '', baseUrl: 'https://api.x.ai/v1' },
    moonshot: { apiKey: keys.moonshot ?? '', baseUrl: 'https://api.moonshot.ai/v1' },
    mistral: { apiKey: keys.mistral ?? '', baseUrl: 'https://api.mistral.ai/v1' },
    ollama: { apiKey: '', baseUrl: keys.ollama ?? 'http://localhost:11434/v1' },
    logging: { level: 'info', logFilePath: '' },
    classifier: { weightsPath: '', thresholds: { simpleMax: 0.30, complexMin: 0.65 } },
    modelCatalogPath: '',
    routingTablePath: '',
    http: { port: 8484, enabled: false },
  } as ThrottleConfig;
}

function makeClassification(tier: 'simple' | 'standard' | 'complex', score: number): ClassificationResult {
  return {
    tier,
    score,
    dimensions: {
      tokenCount: 0, codePresence: 0, reasoningMarkers: 0,
      simpleIndicators: 0, multiStepPatterns: 0, questionCount: 0,
      systemPromptSignals: 0, conversationDepth: 0,
    },
    classifiedInMs: 0.1,
  };
}

describe('Multi-provider preference-list routing', () => {
  describe('only Google key configured', () => {
    const config = makeConfig({ google: 'test-google-key' });

    it('eco/simple routes to Flash (Grok Fast not configured)', () => {
      const result = routeRequest(makeClassification('simple', 0.1), 'eco', noOverride, registry, config, routingTable);
      // Preference: grok-fast (xai, no), flash (google, yes)
      expect(result.model.id).toBe('gemini-2.5-flash');
    });

    it('eco/standard routes to Flash', () => {
      const result = routeRequest(makeClassification('standard', 0.4), 'eco', noOverride, registry, config, routingTable);
      expect(result.model.id).toBe('gemini-2.5-flash');
    });

    it('eco/complex falls back when no preferred model available', () => {
      const result = routeRequest(makeClassification('complex', 0.8), 'eco', noOverride, registry, config, routingTable);
      // Preference: haiku (no), deepseek-reasoner (no), kimi-k2.5 (no), grok-3-mini (no)
      // Fallback: cheapest available across Google + Ollama
      expect(result.model.id).toBe('ollama-default');
      expect(result.reasoning).toContain('Fallback');
    });

    it('standard/complex falls back since no Anthropic/OpenAI/xAI configured', () => {
      const result = routeRequest(makeClassification('complex', 0.8), 'standard', noOverride, registry, config, routingTable);
      expect(result.model.provider === 'google' || result.model.provider === 'ollama').toBe(true);
    });
  });

  describe('Google + DeepSeek configured', () => {
    const config = makeConfig({ google: 'test-google', deepseek: 'test-deepseek' });

    it('eco/standard routes to Flash (first in preference)', () => {
      const result = routeRequest(makeClassification('standard', 0.4), 'eco', noOverride, registry, config, routingTable);
      expect(result.model.id).toBe('gemini-2.5-flash');
    });

    it('eco/complex routes to DeepSeek Reasoner', () => {
      const result = routeRequest(makeClassification('complex', 0.8), 'eco', noOverride, registry, config, routingTable);
      // Preference: haiku (no), deepseek-reasoner (yes)
      expect(result.model.id).toBe('deepseek-reasoner');
    });

    it('standard/standard routes to Flash', () => {
      // Preference: haiku (no), grok-fast (no), flash (yes)
      const result = routeRequest(makeClassification('standard', 0.4), 'standard', noOverride, registry, config, routingTable);
      expect(result.model.id).toBe('gemini-2.5-flash');
    });
  });

  describe('all providers configured', () => {
    const config = makeConfig({
      anthropic: 'test', google: 'test', openai: 'test',
      deepseek: 'test', xai: 'test', moonshot: 'test', mistral: 'test',
    });

    it('eco/simple routes to Grok Fast (first in preference)', () => {
      const result = routeRequest(makeClassification('simple', 0.1), 'eco', noOverride, registry, config, routingTable);
      expect(result.model.id).toBe('grok-4-1-fast-non-reasoning');
    });

    it('standard/standard routes to Haiku (first in preference)', () => {
      const result = routeRequest(makeClassification('standard', 0.4), 'standard', noOverride, registry, config, routingTable);
      expect(result.model.id).toBe('claude-haiku-4-5');
    });

    it('standard/complex routes to Sonnet', () => {
      const result = routeRequest(makeClassification('complex', 0.8), 'standard', noOverride, registry, config, routingTable);
      expect(result.model.id).toBe('claude-sonnet-4-5');
    });

    it('gigachad/complex routes to Opus 4.6', () => {
      const result = routeRequest(makeClassification('complex', 0.8), 'gigachad', noOverride, registry, config, routingTable);
      expect(result.model.id).toBe('claude-opus-4-6');
    });
  });

  describe('fallback behavior', () => {
    it('uses cheapest available when no preferred model is configured', () => {
      const config = makeConfig({});
      const result = routeRequest(makeClassification('complex', 0.8), 'standard', noOverride, registry, config, routingTable);
      expect(result.model.id).toBe('ollama-default');
      expect(result.reasoning).toContain('Fallback');
    });
  });

  describe('provider configuration checks', () => {
    it('ollama is always configured (no API key needed)', () => {
      const config = makeConfig({});
      const providers = registry.getConfiguredProviders(config);
      expect(providers).toContain('ollama');
    });

    it('reports all configured providers', () => {
      const config = makeConfig({ anthropic: 'key', openai: 'key' });
      const providers = registry.getConfiguredProviders(config);
      expect(providers).toContain('anthropic');
      expect(providers).toContain('openai');
      expect(providers).toContain('ollama');
      expect(providers).not.toContain('google');
      expect(providers).not.toContain('deepseek');
    });

    it('resolvePreference returns null when no model available', () => {
      const config = makeConfig({});
      const result = registry.resolvePreference(['claude-opus-4-5', 'gpt-5.2', 'grok-4-0709'], config);
      expect(result).toBeNull();
    });

    it('resolvePreference returns first available model', () => {
      const config = makeConfig({ openai: 'key' });
      const result = registry.resolvePreference(['claude-opus-4-5', 'gpt-5.2', 'grok-4-0709'], config);
      expect(result?.id).toBe('gpt-5.2');
    });
  });
});
```

### tests/unit/router/engine.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { routeRequest } from '../../../src/router/engine.js';
import { ModelRegistry, loadRoutingTable } from '../../../src/router/model-registry.js';
import type { ClassificationResult } from '../../../src/classifier/types.js';
import type { OverrideResult } from '../../../src/router/types.js';
import type { ThrottleConfig } from '../../../src/config/types.js';
import path from 'node:path';

const registry = new ModelRegistry(path.resolve('data/model-catalog.json'));
const routingTable = loadRoutingTable(path.resolve('data/routing-table.json'));
const noOverride: OverrideResult = { kind: 'none' };

// Config with Anthropic + Google + Ollama configured (backward-compat baseline)
const config = {
  mode: 'standard',
  anthropic: { apiKey: 'test-key', baseUrl: 'https://api.anthropic.com', authType: 'auto' },
  google: { apiKey: 'test-key', baseUrl: 'https://generativelanguage.googleapis.com' },
  openai: { apiKey: '', baseUrl: 'https://api.openai.com/v1' },
  deepseek: { apiKey: '', baseUrl: 'https://api.deepseek.com/v1' },
  xai: { apiKey: '', baseUrl: 'https://api.x.ai/v1' },
  moonshot: { apiKey: '', baseUrl: 'https://api.moonshot.ai/v1' },
  mistral: { apiKey: '', baseUrl: 'https://api.mistral.ai/v1' },
  ollama: { apiKey: '', baseUrl: 'http://localhost:11434/v1' },
  logging: { level: 'info', logFilePath: '' },
  classifier: { weightsPath: '', thresholds: { simpleMax: 0.30, complexMin: 0.65 } },
  modelCatalogPath: '',
  routingTablePath: '',
  http: { port: 8484, enabled: false },
} as ThrottleConfig;

function makeClassification(tier: 'simple' | 'standard' | 'complex', score: number): ClassificationResult {
  return {
    tier,
    score,
    dimensions: {
      tokenCount: 0, codePresence: 0, reasoningMarkers: 0,
      simpleIndicators: 0, multiStepPatterns: 0, questionCount: 0,
      systemPromptSignals: 0, conversationDepth: 0,
    },
    classifiedInMs: 0.1,
  };
}

describe('routeRequest', () => {
  describe('eco mode', () => {
    it('routes simple to Flash (Grok Fast not configured)', () => {
      const result = routeRequest(makeClassification('simple', 0.1), 'eco', noOverride, registry, config, routingTable);
      // Preference: grok-fast (xai, not configured), gemini-2.5-flash (google, configured)
      expect(result.model.id).toBe('gemini-2.5-flash');
    });

    it('routes standard to Flash', () => {
      const result = routeRequest(makeClassification('standard', 0.4), 'eco', noOverride, registry, config, routingTable);
      // Preference: gemini-2.5-flash, grok-fast, gpt-4o-mini, deepseek-chat
      expect(result.model.id).toBe('gemini-2.5-flash');
    });

    it('routes complex to Haiku', () => {
      const result = routeRequest(makeClassification('complex', 0.8), 'eco', noOverride, registry, config, routingTable);
      // Preference: claude-haiku-4-5, deepseek-reasoner, kimi-k2.5, grok-3-mini
      expect(result.model.id).toBe('claude-haiku-4-5');
    });
  });

  describe('standard mode', () => {
    it('routes simple to Flash (Grok Fast not configured)', () => {
      const result = routeRequest(makeClassification('simple', 0.1), 'standard', noOverride, registry, config, routingTable);
      // Preference: grok-fast (xai, not configured), gemini-2.5-flash (google, configured)
      expect(result.model.id).toBe('gemini-2.5-flash');
    });

    it('routes standard to Haiku', () => {
      const result = routeRequest(makeClassification('standard', 0.4), 'standard', noOverride, registry, config, routingTable);
      // Preference: claude-haiku-4-5, grok-fast, gemini-2.5-flash, deepseek-chat
      expect(result.model.id).toBe('claude-haiku-4-5');
    });

    it('routes complex to Sonnet', () => {
      const result = routeRequest(makeClassification('complex', 0.8), 'standard', noOverride, registry, config, routingTable);
      // Preference: claude-sonnet-4-5, claude-haiku-4-5, gpt-5.1, deepseek-reasoner
      expect(result.model.id).toBe('claude-sonnet-4-5');
    });
  });

  describe('gigachad mode', () => {
    it('routes simple to Haiku', () => {
      const result = routeRequest(makeClassification('simple', 0.1), 'gigachad', noOverride, registry, config, routingTable);
      // Preference: claude-haiku-4-5, grok-fast, gemini-2.5-flash
      expect(result.model.id).toBe('claude-haiku-4-5');
    });

    it('routes standard to Sonnet', () => {
      const result = routeRequest(makeClassification('standard', 0.4), 'gigachad', noOverride, registry, config, routingTable);
      // Preference: claude-sonnet-4-5, claude-haiku-4-5, gpt-5.1, grok-4
      expect(result.model.id).toBe('claude-sonnet-4-5');
    });

    it('routes complex to Opus 4.6', () => {
      const result = routeRequest(makeClassification('complex', 0.8), 'gigachad', noOverride, registry, config, routingTable);
      // Preference: claude-opus-4-6, claude-sonnet-4-5, gpt-5.2, o3
      expect(result.model.id).toBe('claude-opus-4-6');
    });
  });

  describe('overrides', () => {
    it('uses forced model when override is active', () => {
      const override: OverrideResult = { kind: 'force_opus', forcedModelId: 'claude-opus-4-6' };
      const result = routeRequest(makeClassification('simple', 0.1), 'eco', override, registry, config, routingTable);
      expect(result.model.id).toBe('claude-opus-4-6');
      expect(result.override).toBe('force_opus');
    });

    it('uses normal routing when override is none', () => {
      const result = routeRequest(makeClassification('standard', 0.4), 'eco', noOverride, registry, config, routingTable);
      expect(result.override).toBe('none');
      expect(result.model.id).toBe('gemini-2.5-flash');
    });
  });
});
```

### tests/unit/router/overrides.test.ts

```typescript
import { describe, it, expect, beforeEach } from 'vitest';
import { detectOverrides } from '../../../src/router/overrides.js';
import { LogReader } from '../../../src/logging/reader.js';
import { LogWriter } from '../../../src/logging/writer.js';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

describe('detectOverrides', () => {
  let logReader: LogReader;
  let logWriter: LogWriter;
  let tmpLogFile: string;

  beforeEach(() => {
    tmpLogFile = path.join(os.tmpdir(), `clawd-throttle-test-${Date.now()}.jsonl`);
    logReader = new LogReader(tmpLogFile);
    logWriter = new LogWriter(tmpLogFile);
  });

  describe('heartbeat detection', () => {
    it('detects ping as heartbeat', () => {
      const result = detectOverrides([{ role: 'user', content: 'ping' }], undefined, undefined, logReader);
      expect(result.kind).toBe('heartbeat');
      expect(result.forcedModelId).toBe('grok-4-1-fast-non-reasoning');
    });

    it('detects summarize as heartbeat', () => {
      const result = detectOverrides([{ role: 'user', content: 'summarize this' }], undefined, undefined, logReader);
      expect(result.kind).toBe('heartbeat');
    });

    it('does not detect normal text as heartbeat', () => {
      const result = detectOverrides([{ role: 'user', content: 'Write a function' }], undefined, undefined, logReader);
      expect(result.kind).toBe('none');
    });
  });

  describe('force commands (legacy)', () => {
    it('detects forceModel parameter for opus', () => {
      const result = detectOverrides([{ role: 'user', content: 'hello' }], 'opus', undefined, logReader);
      expect(result.kind).toBe('force_opus');
      expect(result.forcedModelId).toBe('claude-opus-4-6');
    });

    it('detects /opus prefix', () => {
      const result = detectOverrides([{ role: 'user', content: '/opus write code' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_opus');
    });

    it('detects /sonnet prefix', () => {
      const result = detectOverrides([{ role: 'user', content: '/sonnet quick question' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_sonnet');
    });

    it('detects /flash prefix', () => {
      const result = detectOverrides([{ role: 'user', content: '/flash hello' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_flash');
    });
  });

  describe('force commands (new providers)', () => {
    it('detects /deepseek slash command', () => {
      const result = detectOverrides([{ role: 'user', content: '/deepseek explain this' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_model');
      expect(result.forcedModelId).toBe('deepseek-chat');
    });

    it('detects /grok slash command', () => {
      const result = detectOverrides([{ role: 'user', content: '/grok what is this' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_model');
      expect(result.forcedModelId).toBe('grok-4-0709');
    });

    it('detects /kimi slash command', () => {
      const result = detectOverrides([{ role: 'user', content: '/kimi analyze this' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_model');
      expect(result.forcedModelId).toBe('kimi-k2.5');
    });

    it('detects /mistral slash command', () => {
      const result = detectOverrides([{ role: 'user', content: '/mistral help me' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_model');
      expect(result.forcedModelId).toBe('mistral-large');
    });

    it('detects /local slash command for ollama', () => {
      const result = detectOverrides([{ role: 'user', content: '/local quick task' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_model');
      expect(result.forcedModelId).toBe('ollama-default');
    });

    it('detects /gpt-5 slash command', () => {
      const result = detectOverrides([{ role: 'user', content: '/gpt-5 complex task' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_model');
      expect(result.forcedModelId).toBe('gpt-5.2');
    });

    it('detects /o3 slash command', () => {
      const result = detectOverrides([{ role: 'user', content: '/o3 reasoning task' }], undefined, undefined, logReader);
      expect(result.kind).toBe('force_model');
      expect(result.forcedModelId).toBe('o3');
    });

    it('detects forceModel parameter for new aliases', () => {
      const result = detectOverrides([{ role: 'user', content: 'hello' }], 'deepseek', undefined, logReader);
      expect(result.kind).toBe('force_model');
      expect(result.forcedModelId).toBe('deepseek-chat');
    });

    it('ignores unknown slash commands', () => {
      const result = detectOverrides([{ role: 'user', content: '/unknown-model hello' }], undefined, undefined, logReader);
      expect(result.kind).toBe('none');
    });
  });

  describe('sub-agent step-down', () => {
    it('steps down from Opus 4.6 to Sonnet', () => {
      const parentId = 'test-parent-opus';
      logWriter.append({
        requestId: parentId,
        timestamp: new Date().toISOString(),
        promptHash: 'abc',
        compositeScore: 0.8,
        tier: 'complex',
        selectedModel: 'claude-opus-4-6',
        provider: 'anthropic',
        mode: 'gigachad',
        override: 'none',
        inputTokens: 100,
        outputTokens: 200,
        estimatedCostUsd: 0.01,
        latencyMs: 500,
      });

      const result = detectOverrides(
        [{ role: 'user', content: 'sub task' }],
        undefined,
        parentId,
        logReader,
      );
      expect(result.kind).toBe('sub_agent_stepdown');
      expect(result.forcedModelId).toBe('claude-sonnet-4-5');
    });

    it('steps down from Sonnet to Haiku', () => {
      const parentId = 'test-parent-sonnet';
      logWriter.append({
        requestId: parentId,
        timestamp: new Date().toISOString(),
        promptHash: 'abc',
        compositeScore: 0.5,
        tier: 'standard',
        selectedModel: 'claude-sonnet-4-5',
        provider: 'anthropic',
        mode: 'standard',
        override: 'none',
        inputTokens: 100,
        outputTokens: 200,
        estimatedCostUsd: 0.01,
        latencyMs: 500,
      });

      const result = detectOverrides(
        [{ role: 'user', content: 'sub task' }],
        undefined,
        parentId,
        logReader,
      );
      expect(result.kind).toBe('sub_agent_stepdown');
      expect(result.forcedModelId).toBe('claude-haiku-4-5');
    });

    it('steps down from Haiku to Grok Fast', () => {
      const parentId = 'test-parent-haiku';
      logWriter.append({
        requestId: parentId,
        timestamp: new Date().toISOString(),
        promptHash: 'abc',
        compositeScore: 0.4,
        tier: 'standard',
        selectedModel: 'claude-haiku-4-5',
        provider: 'anthropic',
        mode: 'standard',
        override: 'none',
        inputTokens: 50,
        outputTokens: 100,
        estimatedCostUsd: 0.001,
        latencyMs: 200,
      });

      const result = detectOverrides(
        [{ role: 'user', content: 'sub task' }],
        undefined,
        parentId,
        logReader,
      );
      expect(result.kind).toBe('sub_agent_stepdown');
      expect(result.forcedModelId).toBe('grok-4-1-fast-non-reasoning');
    });

    it('steps down from Grok Fast to Flash', () => {
      const parentId = 'test-parent-grok-fast';
      logWriter.append({
        requestId: parentId,
        timestamp: new Date().toISOString(),
        promptHash: 'abc',
        compositeScore: 0.1,
        tier: 'simple',
        selectedModel: 'grok-4-1-fast-non-reasoning',
        provider: 'xai',
        mode: 'eco',
        override: 'none',
        inputTokens: 50,
        outputTokens: 100,
        estimatedCostUsd: 0.001,
        latencyMs: 200,
      });

      const result = detectOverrides(
        [{ role: 'user', content: 'sub task' }],
        undefined,
        parentId,
        logReader,
      );
      expect(result.kind).toBe('sub_agent_stepdown');
      expect(result.forcedModelId).toBe('gemini-2.5-flash');
    });

    it('inherits Flash (already cheapest in hierarchy)', () => {
      const parentId = 'test-parent-flash';
      logWriter.append({
        requestId: parentId,
        timestamp: new Date().toISOString(),
        promptHash: 'abc',
        compositeScore: 0.1,
        tier: 'simple',
        selectedModel: 'gemini-2.5-flash',
        provider: 'google',
        mode: 'eco',
        override: 'none',
        inputTokens: 50,
        outputTokens: 100,
        estimatedCostUsd: 0.001,
        latencyMs: 200,
      });

      const result = detectOverrides(
        [{ role: 'user', content: 'sub task' }],
        undefined,
        parentId,
        logReader,
      );
      expect(result.kind).toBe('sub_agent_inherit');
      expect(result.forcedModelId).toBe('gemini-2.5-flash');
    });
  });

  describe('priority order', () => {
    it('heartbeat takes priority over force commands', () => {
      const result = detectOverrides([{ role: 'user', content: 'ping' }], 'opus', undefined, logReader);
      expect(result.kind).toBe('heartbeat');
    });
  });
});
```

### tests/unit/server/format-openai.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  parseOpenAiRequest,
  formatOpenAiResponse,
  transformAnthropicSseToOpenAi,
  transformGoogleSseToOpenAi,
  extractAnthropicTokens,
  extractGoogleTokens,
} from '../../../src/server/format-openai.js';
import type { ProxyResponse } from '../../../src/proxy/types.js';

describe('parseOpenAiRequest', () => {
  it('extracts system messages into systemPrompt', () => {
    const result = parseOpenAiRequest({
      messages: [
        { role: 'system', content: 'You are helpful.' },
        { role: 'user', content: 'Hello' },
      ],
      max_tokens: 100,
    });
    expect(result.systemPrompt).toBe('You are helpful.');
    expect(result.messages).toHaveLength(1);
    expect(result.messages[0]!.role).toBe('user');
    expect(result.messages[0]!.content).toBe('Hello');
  });

  it('concatenates multiple system messages', () => {
    const result = parseOpenAiRequest({
      messages: [
        { role: 'system', content: 'Be helpful.' },
        { role: 'system', content: 'Be concise.' },
        { role: 'user', content: 'Hi' },
      ],
    });
    expect(result.systemPrompt).toBe('Be helpful.\nBe concise.');
  });

  it('handles no system messages', () => {
    const result = parseOpenAiRequest({
      messages: [{ role: 'user', content: 'Hi' }],
    });
    expect(result.systemPrompt).toBeUndefined();
  });

  it('defaults max_tokens to 4096', () => {
    const result = parseOpenAiRequest({
      messages: [{ role: 'user', content: 'Hi' }],
    });
    expect(result.maxTokens).toBe(4096);
  });

  it('parses stream flag', () => {
    const result = parseOpenAiRequest({
      messages: [{ role: 'user', content: 'Hi' }],
      stream: true,
    });
    expect(result.stream).toBe(true);
  });

  it('defaults stream to false', () => {
    const result = parseOpenAiRequest({
      messages: [{ role: 'user', content: 'Hi' }],
    });
    expect(result.stream).toBe(false);
  });

  it('throws on empty messages', () => {
    expect(() => parseOpenAiRequest({ messages: [] })).toThrow('Missing or empty');
  });

  it('throws on only system messages', () => {
    expect(() => parseOpenAiRequest({
      messages: [{ role: 'system', content: 'Be helpful.' }],
    })).toThrow('No user or assistant messages');
  });

  it('passes temperature through', () => {
    const result = parseOpenAiRequest({
      messages: [{ role: 'user', content: 'Hi' }],
      temperature: 0.3,
    });
    expect(result.temperature).toBe(0.3);
  });
});

describe('formatOpenAiResponse', () => {
  const mockResponse: ProxyResponse = {
    content: 'Hello there!',
    inputTokens: 10,
    outputTokens: 5,
    modelId: 'gemini-2.5-flash',
    provider: 'google',
    latencyMs: 300,
    finishReason: 'end_turn',
  };

  it('formats correct OpenAI shape', () => {
    const result = formatOpenAiResponse(mockResponse, 'test-123');
    expect(result.id).toBe('chatcmpl-test-123');
    expect(result.object).toBe('chat.completion');
    expect(result.model).toBe('gemini-2.5-flash');
  });

  it('includes choices with message', () => {
    const result = formatOpenAiResponse(mockResponse, 'test-123') as any;
    expect(result.choices).toHaveLength(1);
    expect(result.choices[0].message.role).toBe('assistant');
    expect(result.choices[0].message.content).toBe('Hello there!');
    expect(result.choices[0].finish_reason).toBe('stop');
  });

  it('includes usage totals', () => {
    const result = formatOpenAiResponse(mockResponse, 'test-123') as any;
    expect(result.usage.prompt_tokens).toBe(10);
    expect(result.usage.completion_tokens).toBe(5);
    expect(result.usage.total_tokens).toBe(15);
  });

  it('maps max_tokens finish reason to length', () => {
    const resp = { ...mockResponse, finishReason: 'max_tokens' };
    const result = formatOpenAiResponse(resp, 'id') as any;
    expect(result.choices[0].finish_reason).toBe('length');
  });
});

describe('transformAnthropicSseToOpenAi', () => {
  it('transforms content_block_delta to OpenAI chunk', () => {
    const data = JSON.stringify({
      type: 'content_block_delta',
      delta: { type: 'text_delta', text: 'Hello' },
    });
    const result = transformAnthropicSseToOpenAi('content_block_delta', data, 'req-1', 'model-1');
    expect(result).toContain('"content":"Hello"');
    expect(result).toContain('chatcmpl-req-1');
    expect(result).toStartWith('data: ');
  });

  it('transforms message_delta with stop_reason', () => {
    const data = JSON.stringify({
      type: 'message_delta',
      delta: { stop_reason: 'end_turn' },
      usage: { output_tokens: 42 },
    });
    const result = transformAnthropicSseToOpenAi('message_delta', data, 'req-1', 'model-1');
    expect(result).toContain('"finish_reason":"stop"');
  });

  it('transforms message_stop to [DONE]', () => {
    const data = JSON.stringify({ type: 'message_stop' });
    const result = transformAnthropicSseToOpenAi('message_stop', data, 'req-1', 'model-1');
    expect(result).toBe('data: [DONE]\n\n');
  });

  it('returns null for ping events', () => {
    const result = transformAnthropicSseToOpenAi('ping', '{}', 'req-1', 'model-1');
    expect(result).toBeNull();
  });

  it('returns null for message_start', () => {
    const data = JSON.stringify({
      type: 'message_start',
      message: { usage: { input_tokens: 25 } },
    });
    const result = transformAnthropicSseToOpenAi('message_start', data, 'req-1', 'model-1');
    expect(result).toBeNull();
  });
});

describe('transformGoogleSseToOpenAi', () => {
  it('transforms text content to OpenAI chunk', () => {
    const data = JSON.stringify({
      candidates: [{ content: { parts: [{ text: 'World' }] } }],
    });
    const result = transformGoogleSseToOpenAi(data, 'req-1', 'model-1');
    expect(result).toContain('"content":"World"');
  });

  it('emits [DONE] on finishReason', () => {
    const data = JSON.stringify({
      candidates: [{ content: { parts: [{ text: '' }] }, finishReason: 'STOP' }],
      usageMetadata: { promptTokenCount: 10, candidatesTokenCount: 20 },
    });
    const result = transformGoogleSseToOpenAi(data, 'req-1', 'model-1');
    expect(result).toContain('[DONE]');
  });
});

describe('extractAnthropicTokens', () => {
  it('extracts input tokens from message_start', () => {
    const data = JSON.stringify({
      type: 'message_start',
      message: { usage: { input_tokens: 42 } },
    });
    expect(extractAnthropicTokens('message_start', data)).toEqual({ inputTokens: 42 });
  });

  it('extracts output tokens from message_delta', () => {
    const data = JSON.stringify({
      type: 'message_delta',
      usage: { output_tokens: 15 },
    });
    expect(extractAnthropicTokens('message_delta', data)).toEqual({ outputTokens: 15 });
  });

  it('returns empty for other events', () => {
    expect(extractAnthropicTokens('ping', '{}')).toEqual({});
  });
});

describe('extractGoogleTokens', () => {
  it('extracts token counts from usageMetadata', () => {
    const data = JSON.stringify({
      usageMetadata: { promptTokenCount: 30, candidatesTokenCount: 50 },
    });
    expect(extractGoogleTokens(data)).toEqual({ inputTokens: 30, outputTokens: 50 });
  });

  it('returns empty when no metadata', () => {
    const data = JSON.stringify({ candidates: [] });
    expect(extractGoogleTokens(data)).toEqual({});
  });
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "lib": ["ES2022"],
    "outDir": "dist",
    "rootDir": ".",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "isolatedModules": true,
    "noUncheckedIndexedAccess": true
  },
  "include": ["src/**/*", "scripts/**/*"],
  "exclude": ["node_modules", "dist", "tests"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    include: ['tests/**/*.test.ts'],
    globals: true,
    testTimeout: 10000,
  },
});
```

