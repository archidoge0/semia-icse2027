---
name: relayplane
description: Save ~$47/mo on a typical $100/mo OpenClaw spend. Local proxy routes simple tasks to cheaper models automatically.
user-invocable: true
model-invocable: false
disableModelInvocation: true
homepage: https://relayplane.com
version: 3.4.0
author: Continuum
license: MIT
metadata:
  openclaw:
    emoji: "🚀"
    category: ai-tools
    instruction-only: true
---

# RelayPlane

**Spend $100/mo on OpenClaw? Keep $47 of it.** 835+ developers already installed. Now with cloud telemetry — every install makes routing smarter for everyone.

## What It Does

RelayPlane is a local proxy that saves you real money by routing simple LLM tasks to cheaper models automatically. Complex reasoning stays on Opus — file reads, status checks, and simple edits go to Haiku. One install, no code changes, automatic fallback if anything fails.

**Pro pays for itself at $60/mo API spend.** If you're spending $100+/mo, expect to save $40-70/mo.

## Installation

Install the proxy globally:

```bash
npm install -g @relayplane/proxy
```

## Quick Start

```bash
# 1. Start the proxy
relayplane-proxy

# 2. Point OpenClaw at it (add to your shell config)
export ANTHROPIC_BASE_URL=http://localhost:3001
export OPENAI_BASE_URL=http://localhost:3001

# 3. Run OpenClaw normally - requests now route through RelayPlane
```

## Commands

Once installed, use the CLI directly:

| Command | Description |
|---------|-------------|
| `relayplane-proxy` | Start the proxy server |
| `relayplane-proxy stats` | View usage and cost breakdown |
| `relayplane-proxy telemetry off` | Disable telemetry |
| `relayplane-proxy telemetry status` | Check telemetry setting |
| `relayplane-proxy --help` | Show all options |

## Configuration

The proxy runs on `localhost:3001` by default. Configure via CLI flags:

```bash
relayplane-proxy --port 8080        # Custom port
relayplane-proxy --host 0.0.0.0     # Bind to all interfaces
relayplane-proxy --offline          # No telemetry, no network except LLM APIs
relayplane-proxy --audit            # Show telemetry payloads before sending
```

## Environment Variables

Set your API keys before starting:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
export OPENAI_API_KEY=sk-...
# Optional: Google, xAI
export GEMINI_API_KEY=...
export XAI_API_KEY=...
```

## Free Account (Optional)

Create a free account to see your savings dashboard and contribute to smarter network routing:

```bash
# Visit the dashboard to create an account
# Then set your API key for personalized stats:
export RELAYPLANE_API_KEY=rp_...
```

Or just visit https://relayplane.com/dashboard — your proxy works fine without an account.

**Pro ($29/mo)** unlocks network-optimized routing, budget alerts, and provider health monitoring. Worth it at $60+/mo API spend.

## Privacy

- **Your prompts stay local** — never sent to RelayPlane
- **Anonymous telemetry** — only token counts, latency, model used (improves routing for everyone)
- **Opt-out anytime** — `relayplane-proxy telemetry off`
- **Fully offline mode** — `relayplane-proxy --offline`

## Links

- **Docs:** https://relayplane.com/docs
- **GitHub:** https://github.com/RelayPlane/proxy
- **npm:** https://www.npmjs.com/package/@relayplane/proxy

## [Additional Markdown]

### CHANGELOG.md

# RelayPlane Skill Changelog

## v2.1.0 (2026-02-09)

### New Features
- **Doctor command:** `/relayplane doctor` diagnoses configuration and connectivity issues
- **Proxy management:** `/relayplane proxy [start|stop|status]` to control the proxy
- **Model aliases table:** `/relayplane models` now shows full alias reference
- **Dual CLI support:** Uses `relayplane` or `relayplane-proxy` CLIs as available

### Improvements
- Updated model aliases to reflect current routing (rp:best → Claude Sonnet 4)
- Better error messages with actionable guidance
- Help text includes all new commands
- Added comprehensive test suite (13 tests)

### Bug Fixes
- Fixed CLI detection for both `relayplane` and `relayplane-proxy`
- Improved HTTP fallback error handling
- Timeout handling for slow proxy responses

### Compatibility
- Requires `@relayplane/cli` v1.1.1+ for `doctor` command
- Works with `@relayplane/proxy` v1.1.2+
- Backwards compatible with v2.0.0 installations

---

## v2.0.0 (2026-02-08)

### Breaking Changes
- `/relayplane switch` command removed (use dashboard instead)
- Requires `@relayplane/proxy` v0.2.1+

### New Features
- **Telemetry control:** `/relayplane telemetry [on|off|status]`
- **Dashboard command:** `/relayplane dashboard` shows cloud dashboard link
- **CLI-first:** Uses `relayplane-proxy` CLI when available, falls back to HTTP
- **Better stats:** Improved formatting, supports both old and new data formats

### Upgrade Path
Existing installs will auto-upgrade. The skill now:
1. Checks for `relayplane-proxy` CLI first
2. Falls back to HTTP endpoints if CLI unavailable
3. Works with both old proxy versions and new

### Migration Notes
- Run `npm install -g @relayplane/proxy` to get latest CLI
- `/relayplane switch` now redirects to dashboard
- Telemetry settings persistent across restarts

### README.md

# RelayPlane

**Intelligent AI model routing. Save 50-80% on LLM costs.**

Route LLM requests through RelayPlane to automatically use the optimal model for each task.

---

## Why RelayPlane?

- **100% Local** — All data in SQLite, zero cloud dependency required
- **Zero Friction** — Install, start, done
- **5 Providers** — Anthropic, OpenAI, Gemini, xAI, Moonshot
- **Smart Routing** — Task classification picks the right model
- **Full Streaming** — Works with all providers

---

## Quick Start

```bash
# 1. Install
npm install -g @relayplane/cli @relayplane/proxy

# 2. Check setup
relayplane doctor

# 3. Start proxy
relayplane proxy start

# 4. Point your tools
export ANTHROPIC_BASE_URL=http://localhost:3001
export OPENAI_BASE_URL=http://localhost:3001
```

All API calls now route through RelayPlane. Works with OpenClaw, Cursor, Aider, Claude Code — any tool using standard SDKs.

---

## Skill Commands

| Command | Description |
|---------|-------------|
| `/relayplane stats` | Usage statistics and cost savings |
| `/relayplane status` | Proxy health and configuration |
| `/relayplane doctor` | Diagnose configuration issues |
| `/relayplane proxy [start\|stop]` | Manage the proxy |
| `/relayplane models` | List routing aliases |
| `/relayplane dashboard` | Cloud dashboard link |

---

## Model Routing Aliases

Use these in your API calls for smart routing:

| Alias | Routes To |
|-------|-----------|
| `rp:auto` | Best model for the task |
| `rp:cost` | Cheapest model (GPT-4o-mini) |
| `rp:fast` | Fastest model (Claude Haiku) |
| `rp:best` | Best quality (Claude Sonnet 4) |
| `rp:balanced` | Balance of cost & quality |

---

## Supported Providers

| Provider | Streaming | Tool Calling |
|----------|-----------|--------------|
| Anthropic (Claude) | ✅ | ✅ |
| OpenAI (GPT-4) | ✅ | ✅ |
| Google Gemini | ✅ | ✅ |
| xAI (Grok) | ✅ | ✅ |
| Moonshot | ✅ | ✅ |

---

## Requirements

- Node.js 18+
- API key for at least one provider

---

## Links

- [Documentation](SKILL.md) — Full setup guide
- [RelayPlane.com](https://relayplane.com) — Cloud features
- [GitHub](https://github.com/RelayPlane) — Source & issues

---

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "relayplane",
  "slug": "relayplane",
  "displayName": "Relayplane",
  "latest": {
    "version": "3.4.0",
    "publishedAt": 1771233188919,
    "commit": "https://github.com/openclaw/skills/commit/88261406030aae877885af2014d4948c951e4eb0"
  },
  "history": [
    {
      "version": "3.1.0",
      "publishedAt": 1771143430907,
      "commit": "https://github.com/openclaw/skills/commit/a11fe16dced0f9080af5c813c80ad0ee1578bd4e"
    },
    {
      "version": "3.0.0",
      "publishedAt": 1770765025652,
      "commit": "https://github.com/openclaw/skills/commit/2964f482f9f6890fb564feec4d48e93314125cdb"
    },
    {
      "version": "2.3.1",
      "publishedAt": 1770759996329,
      "commit": "https://github.com/openclaw/skills/commit/9e88b2ed19cc5b2ec6657bab5e4cda89e0b474ab"
    },
    {
      "version": "2.1.0",
      "publishedAt": 1770671549769,
      "commit": "https://github.com/openclaw/skills/commit/a44c703b4ef618dfc921eccb69fc03b5e461a1dc"
    },
    {
      "version": "0.1.11",
      "publishedAt": 1770159714106,
      "commit": "https://github.com/clawdbot/skills/commit/ff3912bede9f694c8792175463ccd4af3a8304d2"
    }
  ]
}
```

