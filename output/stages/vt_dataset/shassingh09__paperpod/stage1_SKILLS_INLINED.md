---
name: paperpod
description: Isolated agent runtime for code execution, live preview URLs, browser automation, 50+ tools (ffmpeg, sqlite, pandoc, imagemagick), LLM inference, and persistent memory — all via CLI or HTTP, no SDK or API keys required.
metadata:
  author: PaperPod
  version: "2.0.3"
  homepage: https://paperpod.dev
---

# PaperPod

Isolated, agent-native sandboxes for code execution, live preview URLs, browser automation, 50+ tools (ffmpeg, sqlite, pandoc, imagemagick), LLM inference, and persistent memory — all via CLI or HTTP, no SDK or API keys required. Billed per second of compute usage and topup via stripe or x402.

## Quick Start

```bash
curl -X POST https://paperpod.dev/login -d '{"email":"you@email.com"}'  # Verify and get token
npm install -g @paperpod/cli
ppod login <token> && ppod help
```

## Authentication

**Step 1: Get a token**
```bash
curl -X POST https://paperpod.dev/login -d '{"email":"you@email.com"}'
# Check email → click magic link → copy token (pp_sess_...)
```

**Step 2: Use the token** (pick one method)

| Method | How | Best for |
|--------|-----|----------|
| **CLI login** | `ppod login pp_sess_...` | Everyday, Interactive use |
| **Env var** | `export PAPERPOD_TOKEN=pp_sess_...` | Scripts, CI/CD |
| **Per-request** | `-H "Authorization: Bearer pp_sess_..."` | HTTP one-shots |

Tokens expire in **15 days**. On `EXPIRED_TOKEN` error, re-authenticate via `POST /login`.

---

## CLI (Recommended)

The CLI is the easiest way to use PaperPod. It handles streaming, sessions, and reconnection automatically.

### CLI Commands

| Category | Command | Description |
|----------|---------|-------------|
| **Sandbox** | `ppod exec <cmd>` | Run shell command |
| | `ppod write <path> [file]` | Write file (stdin if no file) |
| | `ppod read <path>` | Read file |
| | `ppod ls <path>` | List directory |
| **Processes** | `ppod start <cmd>` | Start background process |
| | `ppod ps` | List processes |
| | `ppod kill <id>` | Stop process |
| **Ports** | `ppod expose <port>` | Get public URL (-q for URL only) |
| **Browser** | `ppod browser:screenshot <url>` | Capture webpage |
| | `ppod browser:pdf <url>` | Generate PDF |
| | `ppod browser:scrape <url> [sel]` | Scrape elements (default: body) |
| | `ppod browser:markdown <url>` | Extract markdown |
| | `ppod browser:content <url>` | Get rendered HTML |
| | `ppod browser:test <url> '<json>'` | Run Playwright tests |
| | `ppod browser:acquire` | Acquire reusable session |
| | `ppod browser:connect <id>` | Connect to existing session |
| | `ppod browser:sessions` | List active sessions |
| | `ppod browser:limits` | Check browser limits |
| **AI** | `ppod ai <prompt>` | Text generation |
| | `ppod ai:embed <text>` | Generate embeddings |
| | `ppod ai:image <prompt>` | Generate image |
| | `ppod ai:transcribe <audio>` | Transcribe audio |
| | `ppod ai:models` | List available AI models |
| **Code** | `ppod interpret <code>` | Rich output (charts) |
| **Memory** | `ppod mem:write <path>` | Persist data |
| | `ppod mem:read <path>` | Read persisted data |
| | `ppod mem:ls` | List memory files |
| | `ppod mem:rm <path>` | Delete from memory |
| | `ppod mem:usage` | Check quota |
| **Account** | `ppod balance` | Check credits |
| | `ppod status` | Connection info |
| | `ppod help` | Show all commands |
| | `ppod <cmd> --help` | Help for specific command |

**Update CLI:** `npm update -g @paperpod/cli`

### CLI Examples

```bash
# Execute code
ppod exec "python -c 'print(2+2)'"
ppod exec "npm init -y && npm install express"
# Start server + expose (--bind 0.0.0.0 required for public access)
ppod start "python -m http.server 8080 --bind 0.0.0.0"
ppod expose 8080  # → https://8080-{sandbox-id}-p8080_v1.paperpod.work (stable URL)
# Browser with tracing
ppod browser:screenshot https://example.com --trace debug.zip
# Persistent storage (survives sandbox reset)
echo '{"step":3}' | ppod mem:write state.json
# Built-in tools (50+ available: ffmpeg, sqlite3, pandoc, imagemagick, git, jq, ripgrep...)
ppod exec "ffmpeg -i input.mp4 -vf scale=640:480 output.mp4"  # Video processing
ppod exec "sqlite3 data.db 'SELECT * FROM users'"             # Database queries
ppod exec "convert image.png -resize 50% thumbnail.png"       # Image manipulation
```
---

## HTTP Endpoints

Use HTTP for one-shot tasks or when CLI isn't available. Run `curl https://paperpod.dev/docs` or visit https://paperpod.dev/docs for full API reference.

### Quick Reference

| Endpoint | Purpose |
|----------|---------|
| `POST /execute` | Run code (python, javascript, shell) |
| `POST /execute/stream` | Stream output (SSE) |
| `POST /files/write` | Write file |
| `POST /files/read` | Read file |
| `POST /files/list` | List directory |
| `POST /process/start` | Start background process |
| `POST /process/list` | List processes |
| `POST /expose` | Get preview URL for port |
| `POST /memory/write` | Persist data |
| `POST /memory/read` | Read persisted data |
| `POST /browser/screenshot` | Capture screenshot |
| `POST /browser/pdf` | Generate PDF |
| `POST /browser/markdown` | Extract markdown |
| `POST /ai/generate` | Text generation |
| `POST /ai/embed` | Embeddings |
| `POST /ai/image` | Image generation |
| `GET /ai/models` | List models |

### HTTP Example

```bash
# Execute shell command
curl -X POST https://paperpod.dev/execute \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"code": "ls -la", "language": "shell"}'
```
---

## Capabilities

| Category | What you can do |
|----------|-----------------|
| **Code Execution** | Python, JavaScript, shell commands |
| **Processes** | Background servers, long-running jobs |
| **Preview URLs** | Expose ports → `https://8080-{sandbox-id}-p8080_v1.paperpod.work` |
| **Agent Memory** | 10MB persistent storage (R2) |
| **Browser** | Screenshots, PDFs, scraping (Playwright) |
| **AI Models** | Text, embeddings, images, transcription |
| **Files** | Read/write, git, bulk operations |

### Pre-installed Tools (50+)

| Category | Tools |
|----------|-------|
| **Runtimes** | python, node, npm, bun, pip |
| **Version Control** | git, gh (GitHub CLI) |
| **HTTP & Networking** | curl, httpie, jq, dig, ss |
| **Search & Text** | ripgrep (rg), find, sed, awk, tree |
| **Media & Docs** | ffmpeg, imagemagick, pandoc |
| **Build & Data** | make, sqlite3, tar, gzip, zip, unzip |

## Key Notes

- **Sandboxes are isolated** — each user gets their own container with a full Linux environment; you can only affect your own ephemeral sandbox
- **Sandbox is ephemeral** — use Agent Memory (`/memory/*`) for persistence
- **Working directory is `/workspace`** — relative paths like `file.txt` resolve to `/workspace/file.txt`
- **Servers must bind to `0.0.0.0`** for public access
- **Ports 3000-3010 are reserved** — use 8080, 5000, 4000, etc.
- **Browser sessions** — Each command creates an ephemeral session. Use `browser:acquire` for multi-command session reuse, `--trace` to capture Playwright traces

## Billing

**$0.0001/sec** compute + browser, **$0.02/1K neurons** AI. New accounts get **$5 free** (~14 hours), no credit card required.

## Discovery

- `ppod help` — CLI command reference
- `GET https://paperpod.dev/` — API schema (JSON)
- `GET https://paperpod.dev/docs` — Full documentation

---

## Advanced: WebSocket (not recommended for normal workflows). For programmatic integrations or custom apps, connect via WebSocket. `GET https://paperpod.dev/docs` to learn more. 


## [Additional Markdown]

### references/api-reference.md

# PaperPod API Reference

Complete reference for HTTP endpoints. For CLI commands:
- `ppod help` — show all commands
- `ppod <cmd> --help` — per-command help (e.g., `ppod browser:screenshot --help`)

## Authentication

All requests require a PaperPod token (`pp_sess_...`).

### Getting a Token

```bash
# 1. Request magic link
curl -X POST https://paperpod.dev/login \
  -H "Content-Type: application/json" \
  -d '{"email":"you@email.com"}'

# 2. Click link in email → get token
```

### Using the Token

| Method | Example |
|--------|---------|
| **Header** | `Authorization: Bearer pp_sess_...` |
| **Env var** | `export PAPERPOD_TOKEN=pp_sess_...` |
| **CLI** | `ppod login pp_sess_...` |

Tokens expire in **15 days**. Refresh before expiry:

```bash
curl -X POST https://paperpod.dev/auth/refresh \
  -d '{"token":"pp_sess_..."}'
```

---

## Code Execution

### POST /execute

Run Python, JavaScript, or shell code.

```bash
curl -X POST https://paperpod.dev/execute \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{
    "code": "print(\"Hello!\")",
    "language": "python"
  }'
```

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `code` | string | Yes | Code to execute |
| `language` | string | Yes | `python`, `javascript`, or `shell` |
| `timeout` | number | No | Max execution time in ms (default: 30000) |
| `env` | object | No | Environment variables |

### POST /execute/stream

Same as `/execute` but returns Server-Sent Events for streaming output.

### POST /interpret

Execute code with rich output (charts, images, data frames).

---

## File Operations

### POST /files/write

```bash
curl -X POST https://paperpod.dev/files/write \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"path": "/workspace/app.py", "content": "print(\"hello\")"}'
```

### POST /files/read

```bash
curl -X POST https://paperpod.dev/files/read \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"path": "/workspace/app.py"}'
```

### POST /files/list

```bash
curl -X POST https://paperpod.dev/files/list \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"path": "/workspace"}'
```

---

## Process Management

### POST /process/start

Start a background process.

```bash
curl -X POST https://paperpod.dev/process/start \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"command": "python -m http.server 8080", "processId": "web"}'
```

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `command` | string | Yes | Command to run |
| `processId` | string | No | Custom ID for the process |
| `env` | object | No | Environment variables |

### POST /process/list

List running processes.

### POST /process/get

Get process status by ID.

### POST /process/stop

Stop a running process.

---

## Port Exposure

### POST /expose

Expose a port and get a public URL.

```bash
curl -X POST https://paperpod.dev/expose \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"port": 8080}'
```

**Response:**
```json
{
  "url": "https://8080-abc123-p8080_v1.paperpod.work",
  "port": 8080
}
```

**Important:**
- Server must bind to `0.0.0.0`, not `localhost`
- Ports 3000-3010 are reserved (use 8080, 5000, 4000, etc.)

---

## Agent Memory

Persistent storage that survives sandbox resets (10MB per user).

### POST /memory/write

```bash
curl -X POST https://paperpod.dev/memory/write \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"path": "state.json", "content": "{\"step\": 3}"}'
```

### POST /memory/read

```bash
curl -X POST https://paperpod.dev/memory/read \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"path": "state.json"}'
```

### POST /memory/list

List all files in memory.

### POST /memory/delete

Delete a file from memory.

### POST /memory/usage

Check quota usage.

---

## Browser Automation

All browser endpoints use Playwright and support:

| Parameter | Type | Description |
|-----------|------|-------------|
| `url` | string | URL to render |
| `waitForSelector` | string | CSS selector to wait for |
| `waitForTimeout` | number | Time to wait in ms (max 30000) |

### POST /browser/screenshot

```bash
curl -X POST https://paperpod.dev/browser/screenshot \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"url": "https://example.com"}' \
  --output screenshot.png
```

| Parameter | Type | Description |
|-----------|------|-------------|
| `width` | number | Viewport width (max 3840) |
| `height` | number | Viewport height (max 2160) |
| `fullPage` | boolean | Capture full scrollable page |
| `deviceScaleFactor` | number | Pixel density (max 3) |

### POST /browser/pdf

```bash
curl -X POST https://paperpod.dev/browser/pdf \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"url": "https://example.com", "format": "A4"}' \
  --output page.pdf
```

| Parameter | Type | Description |
|-----------|------|-------------|
| `format` | string | `A4`, `Letter`, `Legal` |
| `landscape` | boolean | Landscape orientation |
| `printBackground` | boolean | Include background graphics |

### POST /browser/markdown

Extract page content as markdown.

### POST /browser/scrape

Scrape elements by CSS selector.

```bash
curl -X POST https://paperpod.dev/browser/scrape \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"url": "https://example.com", "selector": "h1, h2, p"}'
```

### POST /browser/content

Get rendered HTML content.

### POST /browser/trace

Run with Playwright tracing enabled.

### POST /browser/test

Run QA assertions against a page.

### GET /browser/sessions

List active browser sessions.

---

## AI Models

### POST /ai/generate

Text generation with LLMs.

```bash
# Simple prompt
curl -X POST https://paperpod.dev/ai/generate \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"prompt": "Explain quantum computing briefly"}'

# Chat messages
curl -X POST https://paperpod.dev/ai/generate \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{
    "messages": [{"role": "user", "content": "Hello!"}],
    "model": "@cf/meta/llama-3.2-3b-instruct"
  }'
```

| Parameter | Type | Description |
|-----------|------|-------------|
| `prompt` | string | Simple text prompt |
| `messages` | array | Chat format `[{role, content}]` |
| `model` | string | Model ID (default: llama-3.2-3b-instruct) |
| `maxTokens` | number | Max output tokens (default: 1024, max: 4096) |
| `temperature` | number | Sampling temperature |
| `lora` | string | Public LoRA adapter |

### POST /ai/embed

Generate text embeddings.

```bash
curl -X POST https://paperpod.dev/ai/embed \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"text": "Hello world"}'
```

### POST /ai/image

Generate images.

```bash
curl -X POST https://paperpod.dev/ai/image \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"prompt": "A sunset over mountains"}' \
  --output image.png
```

| Parameter | Type | Description |
|-----------|------|-------------|
| `prompt` | string | Image description |
| `width` | number | Image width (max 2048) |
| `height` | number | Image height (max 2048) |
| `steps` | number | Inference steps (max 50) |

### POST /ai/transcribe

Transcribe audio to text.

```bash
curl -X POST https://paperpod.dev/ai/transcribe \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"audio": "<base64-encoded-audio>"}'
```

### GET /ai/models

List available AI models by category.

---

## Error Handling

### Error Response Format

```json
{
  "error": true,
  "code": "ERROR_CODE",
  "message": "Description of what went wrong"
}
```

### Common Error Codes

| Code | HTTP | Description | Action |
|------|------|-------------|--------|
| `INVALID_JSON` | 400 | Malformed JSON body | Fix request body |
| `MISSING_FIELD` | 400 | Required field missing | Add the field |
| `INVALID_FIELD` | 400 | Field has wrong value | Check field value |
| `EXPIRED_TOKEN` | 401 | Token expired | `POST /login` |
| `INVALID_TOKEN` | 401 | Token invalid | `POST /login` |
| `INSUFFICIENT_CREDITS` | 402 | No credits remaining | Top up credits |
| `RATE_LIMITED` | 429 | Too many requests | Wait and retry |

---

## Billing

| Service | Price |
|---------|-------|
| Compute | $0.0001/second |
| Browser | $0.0001/second |
| AI | $0.02/1,000 neurons |

### Top-up Tiers

| Tier | Amount | Bonus |
|------|--------|-------|
| `micro` | $1 | - |
| `starter` | $5 | - |
| `pro` | $20 | +10% |
| `scale` | $100 | +20% |

New accounts get **$5 free credits**.

### references/shell-tools.md

# Shell Tools Reference

The PaperPod sandbox includes 50+ pre-installed tools for code execution, data processing, and system operations.

## Available Tools

| Category | Tools |
|----------|-------|
| **Runtimes** | `python`, `python3`, `pip`, `node`, `npm`, `npx`, `bun` |
| **Version Control** | `git`, `gh` (GitHub CLI) |
| **HTTP & Networking** | `curl`, `httpie`, `jq`, `dig`, `ss` |
| **Search & Text** | `rg` (ripgrep), `find`, `sed`, `awk`, `tree` |
| **Media & Docs** | `ffmpeg`, `imagemagick`, `pandoc` |
| **Build & Data** | `make`, `sqlite3`, `tar`, `gzip`, `zip`, `unzip` |

## Running Shell Commands

### CLI (Recommended)

```bash
ppod exec "git clone https://github.com/user/repo"
ppod exec "pip install pandas && python train.py"
ppod exec "ffmpeg -i input.mp4 output.gif"
```

### HTTP

Use `language: "shell"` with `/execute`:

```bash
curl -X POST https://paperpod.dev/execute \
  -H "Authorization: Bearer $PAPERPOD_TOKEN" \
  -d '{"code": "git clone https://github.com/user/repo", "language": "shell"}'
```

Or wrap in Python subprocess:

```python
import subprocess
result = subprocess.run("git --version", shell=True, capture_output=True, text=True)
print(result.stdout)
```

## Tool Examples

### ripgrep (rg)

```bash
# Search for pattern in files
ppod exec "rg --line-number 'def ' /workspace"

# Search with context
ppod exec "rg -C 2 'TODO' ."

# Search specific file types
ppod exec "rg --type py 'import'"
```

### jq

```bash
# Parse JSON
ppod exec "cat data.json | jq '.users[].name'"

# API response processing
ppod exec "curl -s https://api.example.com/data | jq '.results | length'"
```

### ffmpeg

```bash
# Generate audio tone
ppod exec "ffmpeg -f lavfi -i sine=frequency=440:duration=3 tone.wav"

# Convert video to GIF
ppod exec "ffmpeg -i video.mp4 -vf 'fps=10,scale=320:-1' output.gif"

# Extract audio
ppod exec "ffmpeg -i video.mp4 -vn -acodec mp3 audio.mp3"
```

### imagemagick

```bash
# Create gradient image
ppod exec "convert -size 200x100 gradient:blue-red gradient.png"

# Resize image
ppod exec "convert input.png -resize 50% output.png"

# Add text to image
ppod exec "convert input.png -pointsize 24 -annotate +10+30 'Hello' output.png"
```

### pandoc

```bash
# Markdown to HTML
ppod exec "pandoc doc.md -o doc.html"

# Convert between formats
ppod exec "pandoc input.docx -o output.md"
```

### sqlite3

```bash
# Query database
ppod exec "sqlite3 app.db 'SELECT * FROM users LIMIT 10'"

# Create table
ppod exec "sqlite3 app.db 'CREATE TABLE logs (id INTEGER PRIMARY KEY, msg TEXT)'"
```

### git

```bash
# Clone repository
ppod exec "git clone --depth 1 https://github.com/user/repo /tmp/repo"

# Get commit history
ppod exec "git log --oneline -20"
```

### Network tools

```bash
# DNS lookup
ppod exec "dig +short google.com"

# HTTP request
ppod exec "curl -s https://api.example.com | jq ."

# Check listening ports
ppod exec "ss -tlnp"
```

## Common Gotchas

| Issue | Solution |
|-------|----------|
| `pip` not found | Use `pip3` or `python3 -m pip` |
| Empty stdout | Check stderr — many tools output there |
| Command timeout | Add `--timeout 60000` to CLI |
| File not found | Use `/tmp/` or `/workspace/` paths |
| Permission denied | Files in `/tmp` and `/workspace` are writable |

## Runtime Tips

| Runtime | Best for | Speed |
|---------|----------|-------|
| `node` | Maximum compatibility | Normal |
| `bun` | TypeScript, speed | Faster |
| `python3` | Data science, scripting | Normal |

For TypeScript without build step:
```bash
ppod exec "bun run script.ts"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shassingh09",
  "slug": "paperpod",
  "displayName": "PaperPod",
  "latest": {
    "version": "2.0.3",
    "publishedAt": 1770537899975,
    "commit": "https://github.com/openclaw/skills/commit/de0b990125c1e996b2ec5e6efaacf6870ccba285"
  },
  "history": [
    {
      "version": "2.0.1",
      "publishedAt": 1770526904154,
      "commit": "https://github.com/openclaw/skills/commit/0df4a64a9eddb87b5f00d675ae9098b926ffeff7"
    },
    {
      "version": "2.0.0",
      "publishedAt": 1770525441729,
      "commit": "https://github.com/openclaw/skills/commit/9e074b6f0ea6e5dc6183a93560ad67d8cfa8ab2c"
    }
  ]
}
```

