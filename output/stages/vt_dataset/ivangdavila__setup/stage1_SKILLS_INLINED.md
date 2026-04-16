---
name: Setup
description: Configure OpenClaw installations with optimized settings, channel setup, security hardening, and production recommendations.
---

## Quick Reference

| Task | Load |
|------|------|
| Messaging channels (Telegram, WhatsApp, Discord, etc.) | `channels.md` |
| Agent settings, models, workspaces | `agents.md` |
| Security, auth, DM policies, allowlists | `security.md` |
| Tools: exec, browser, web, media | `tools.md` |
| Cron, hooks, heartbeats, automation | `automation.md` |
| Recommendations by use case | `recommendations.md` |
| Memory search, embeddings, QMD | `memory.md` |
| Gateway: port, TLS, Tailscale, remote | `gateway.md` |

---

## First Setup Checklist

Before any config, run:
```bash
openclaw onboard --install-daemon  # Full wizard
openclaw doctor                    # Check issues
```

**Minimum viable config:**
- [ ] At least one channel connected (Telegram recommended for testing)
- [ ] Model configured (Anthropic Claude or OpenAI)
- [ ] Workspace path set (`agents.defaults.workspace`)
- [ ] Owner allowlist configured (your user ID in `channels.*.allowFrom`)

---

## Config Locations

| File | Purpose |
|------|---------|
| `~/.openclaw/openclaw.json` | Main config |
| `~/.openclaw/.env` | Environment variables |
| `~/.openclaw/workspace/` | Default workspace |
| `~/.openclaw/sessions/` | Session storage |

**Hot reload:** Most settings apply instantly. Gateway settings (port, TLS) require restart.

---

## Common Mistakes to Avoid

1. **Open DM policy without allowlist** → Anyone can message your bot
2. **No auth token on remote gateway** → Exposed to internet
3. **Model without fallbacks** → Single point of failure
4. **Heartbeat without delivery target** → Lost proactive messages
5. **exec.security: "full" in groups** → Dangerous command access

---

## When You're Done

```bash
openclaw doctor       # Verify config
openclaw status       # Check runtime
openclaw health       # Gateway health
```

## [Additional Markdown]

### agents.md

# Agent Configuration

## Core Settings

```json
{
  "agents": {
    "defaults": {
      "workspace": "~/clawd",
      "model": {
        "primary": "anthropic/claude-sonnet-4-20250514",
        "fallbacks": ["openai/gpt-4o"]
      }
    }
  }
}
```

---

## Model Configuration

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "anthropic/claude-sonnet-4-20250514",
        "fallbacks": [
          "anthropic/claude-3-5-sonnet-20241022",
          "openai/gpt-4o"
        ]
      },
      "imageModel": {
        "primary": "anthropic/claude-sonnet-4-20250514"
      }
    }
  }
}
```

**Model format:** `provider/model-id`

**Providers:**
- `anthropic` — Claude models
- `openai` — GPT models
- `google` — Gemini models
- `openrouter` — Any model via OpenRouter

---

## Heartbeat (Proactive Check-ins)

```json
{
  "agents": {
    "defaults": {
      "heartbeat": {
        "every": "30m",
        "target": "telegram",
        "to": "YOUR_USER_ID",
        "activeHours": {
          "start": "08:00",
          "end": "23:00",
          "timezone": "America/New_York"
        },
        "prompt": "Check HEARTBEAT.md and respond accordingly."
      }
    }
  }
}
```

**every:** Duration string (`30m`, `1h`, `2h30m`)
**target:** Channel to deliver to (`telegram`, `whatsapp`, `last`, `none`)

---

## Sub-agent Settings

```json
{
  "agents": {
    "defaults": {
      "subagents": {
        "maxConcurrent": 5,
        "archiveAfterMinutes": 30,
        "model": "anthropic/claude-sonnet-4-20250514",
        "thinking": "low"
      }
    }
  }
}
```

**thinking levels:** `off`, `minimal`, `low`, `medium`, `high`

---

## Workspace Files

OpenClaw looks for these in your workspace:

| File | Purpose |
|------|---------|
| `AGENTS.md` | Instructions for the agent |
| `SOUL.md` | Persona and tone |
| `USER.md` | Info about you |
| `MEMORY.md` | Long-term memory |
| `HEARTBEAT.md` | Heartbeat task list |
| `TOOLS.md` | Tool usage guidance |
| `memory/*.md` | Additional memory files |

---

## Context and Memory

```json
{
  "agents": {
    "defaults": {
      "contextTokens": 128000,
      "bootstrapMaxChars": 20000,
      "memorySearch": {
        "enabled": true,
        "provider": "openai",
        "sources": ["memory", "sessions"]
      }
    }
  }
}
```

**memorySearch.provider:** `openai`, `gemini`, `voyage`, `local`

---

## Context Pruning

Automatically manage context length:

```json
{
  "agents": {
    "defaults": {
      "contextPruning": {
        "mode": "cache-ttl",
        "ttl": "2h",
        "keepLastAssistants": 3
      }
    }
  }
}
```

---

## Compaction (Memory Flush)

When context gets full, flush to memory:

```json
{
  "agents": {
    "defaults": {
      "compaction": {
        "memoryFlush": {
          "enabled": true,
          "softThresholdTokens": 100000
        }
      }
    }
  }
}
```

---

## Multiple Agents

Define different agents for different purposes:

```json
{
  "agents": {
    "list": [
      {
        "id": "main",
        "default": true,
        "workspace": "~/clawd",
        "model": { "primary": "anthropic/claude-opus-4-5-20251101" }
      },
      {
        "id": "coding",
        "workspace": "~/projects/myapp",
        "model": { "primary": "anthropic/claude-sonnet-4-20250514" },
        "skills": ["github", "coding"]
      }
    ]
  }
}
```

---

## Agent Bindings

Route specific channels/groups to specific agents:

```json
{
  "bindings": [
    {
      "agentId": "coding",
      "match": {
        "channel": "telegram",
        "peer": { "kind": "group", "id": "-100GROUPID" }
      }
    }
  ]
}
```

---

## Sandbox Mode

Isolate sub-agents in Docker:

```json
{
  "agents": {
    "defaults": {
      "sandbox": {
        "mode": "non-main",
        "workspaceAccess": "ro",
        "docker": {
          "image": "node:20-slim",
          "memory": "2g",
          "cpus": 2
        }
      }
    }
  }
}
```

**mode:** `off`, `non-main` (sub-agents only), `all`

### automation.md

# Automation Configuration

## Cron Jobs

Enable cron scheduler:

```json
{
  "cron": {
    "enabled": true,
    "maxConcurrentRuns": 3
  }
}
```

**Job types:**
- `systemEvent` — Inject text into main session
- `agentTurn` — Run isolated task with result delivery

---

## Heartbeat vs Cron

| Feature | Heartbeat | Cron |
|---------|-----------|------|
| Timing | Approximate (every X) | Exact (at specific time) |
| Context | Has session history | Isolated |
| Use | Periodic checks | Scheduled tasks |
| Model | Main session model | Can specify different |

**Heartbeat:** For batching periodic checks (email, calendar, etc.)
**Cron:** For exact timing, isolated tasks, reminders

---

## Heartbeat Setup

```json
{
  "agents": {
    "defaults": {
      "heartbeat": {
        "every": "30m",
        "target": "telegram",
        "to": "YOUR_USER_ID",
        "activeHours": {
          "start": "08:00",
          "end": "23:00",
          "timezone": "America/New_York"
        },
        "prompt": "Read HEARTBEAT.md if it exists. Follow it strictly. If nothing needs attention, reply HEARTBEAT_OK."
      }
    }
  }
}
```

Create `HEARTBEAT.md` in workspace with periodic tasks.

---

## Webhooks

```json
{
  "hooks": {
    "enabled": true,
    "path": "/hooks",
    "token": "${WEBHOOK_TOKEN}",
    "mappings": [
      {
        "id": "github-push",
        "match": { "path": "/hooks/github" },
        "action": "agent",
        "messageTemplate": "GitHub push: {{body.repository.name}}"
      }
    ]
  }
}
```

**Actions:**
- `wake` — Wake the session
- `agent` — Send message to agent

---

## Gmail Pub/Sub

Real-time email notifications:

```json
{
  "hooks": {
    "gmail": {
      "account": "your@gmail.com",
      "label": "INBOX",
      "includeBody": true,
      "maxBytes": 50000,
      "model": "anthropic/claude-haiku"
    }
  }
}
```

**Setup:**
```bash
openclaw gmail setup
```

---

## Session Reset

Auto-reset sessions on schedule:

```json
{
  "session": {
    "reset": {
      "mode": "daily",
      "atHour": 4
    },
    "resetByType": {
      "dm": { "mode": "idle", "idleMinutes": 120 },
      "group": { "mode": "idle", "idleMinutes": 60 }
    }
  }
}
```

**modes:** `daily` (at specific hour), `idle` (after inactivity)

---

## Message Queue

Handle rapid messages:

```json
{
  "messages": {
    "queue": {
      "mode": "steer",
      "debounceMs": 500,
      "cap": 10
    }
  }
}
```

**modes:**
- `steer` — Inject follow-ups into current turn ⭐
- `collect` — Batch messages
- `queue` — Process one at a time
- `interrupt` — Cancel current, start new

---

## Ack Reactions

React to messages while processing:

```json
{
  "messages": {
    "ackReaction": "👀",
    "ackReactionScope": "all",
    "removeAckAfterReply": true
  }
}
```

**scopes:** `group-mentions`, `group-all`, `direct`, `all`

---

## Inbound Debouncing

Batch rapid messages from same sender:

```json
{
  "messages": {
    "inbound": {
      "debounceMs": 1000,
      "byChannel": {
        "whatsapp": 2000
      }
    }
  }
}
```

---

## Typing Indicators

Show "typing..." while processing:

```json
{
  "agents": {
    "defaults": {
      "typingMode": "thinking",
      "typingIntervalSeconds": 5
    }
  }
}
```

**modes:** `never`, `instant`, `thinking`, `message`

### channels.md

# Channels Configuration

## Available Channels

| Channel | Config Key | Auth Method | Easiest Setup |
|---------|------------|-------------|---------------|
| Telegram | `channels.telegram` | Bot token | ⭐ Recommended first |
| WhatsApp | `channels.whatsapp` | QR pairing | Good for personal |
| Discord | `plugins.entries.discord` | Bot token | Good for communities |
| Slack | `plugins.entries.slack` | OAuth | Good for work |
| Signal | `plugins.entries.signal` | signal-cli | Privacy-focused |
| iMessage | `plugins.entries.bluebubbles` | BlueBubbles | macOS only |
| MS Teams | `plugins.entries.msteams` | Azure Bot | Enterprise |

---

## Telegram Setup

```json
{
  "channels": {
    "telegram": {
      "botToken": "YOUR_BOT_TOKEN",
      "dmPolicy": "pairing",
      "allowFrom": ["YOUR_USER_ID"],
      "groupPolicy": "allowlist",
      "groups": {
        "-100GROUPID": {
          "enabled": true,
          "requireMention": true
        }
      }
    }
  }
}
```

**Get bot token:** Message @BotFather on Telegram, `/newbot`
**Get your user ID:** Message @userinfobot

**dmPolicy options:**
- `pairing` — Unknown senders get a code, approve with CLI ⭐
- `allowlist` — Only allowFrom users can message
- `open` — Anyone can message (requires `"*"` in allowFrom)
- `disabled` — No DMs accepted

---

## WhatsApp Setup

```json
{
  "channels": {
    "whatsapp": {
      "dmPolicy": "pairing",
      "allowFrom": ["+15551234567"],
      "selfChatMode": true
    }
  }
}
```

**selfChatMode:** Enable if using your personal WhatsApp number.

**First run:** Shows QR code in terminal → scan with WhatsApp.

---

## Discord Setup

```json
{
  "plugins": {
    "entries": {
      "discord": {
        "enabled": true,
        "config": {}
      }
    }
  },
  "channels": {
    "discord": {
      "token": "YOUR_BOT_TOKEN",
      "dm": {
        "policy": "pairing",
        "allowFrom": ["YOUR_DISCORD_USER_ID"]
      },
      "guilds": {
        "GUILD_ID": {
          "enabled": true,
          "channelAllowFrom": ["CHANNEL_ID"]
        }
      }
    }
  }
}
```

**Create bot:** Discord Developer Portal → New Application → Bot

---

## Slack Setup

```json
{
  "plugins": {
    "entries": {
      "slack": {
        "enabled": true,
        "config": {}
      }
    }
  },
  "channels": {
    "slack": {
      "botToken": "xoxb-...",
      "appToken": "xapp-...",
      "dm": {
        "policy": "pairing"
      }
    }
  }
}
```

**Create app:** api.slack.com → Create New App → Socket Mode

---

## Multi-Channel Config

Multiple channels can run simultaneously:

```json
{
  "channels": {
    "telegram": { "botToken": "...", "allowFrom": ["123"] },
    "whatsapp": { "allowFrom": ["+1555..."] }
  },
  "plugins": {
    "entries": {
      "discord": { "enabled": true },
      "slack": { "enabled": true }
    }
  }
}
```

---

## Per-Channel Settings

Settings you can customize per channel:

| Setting | What it does |
|---------|--------------|
| `allowFrom` | User IDs allowed to message |
| `historyLimit` | Messages to include as context |
| `textChunkLimit` | Max characters per message |
| `blockStreaming` | Stream responses in chunks |
| `replyToMode` | Quote original messages (off/first/all) |
| `timeoutSeconds` | API timeout |
| `mediaMaxMb` | Max media size |

---

## Group Settings

```json
{
  "channels": {
    "telegram": {
      "groups": {
        "-100GROUPID": {
          "enabled": true,
          "requireMention": true,
          "allowFrom": ["123", "456"],
          "systemPrompt": "You are helping the Dev team...",
          "skills": ["coding", "github"]
        }
      }
    }
  }
}
```

**topics:** For Telegram supergroups with topics:
```json
{
  "groups": {
    "-100GROUPID": {
      "topics": {
        "1": { "enabled": true },
        "2": { "enabled": false }
      }
    }
  }
}
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Bot not responding | Check `openclaw doctor`, verify token |
| "Not allowed" messages | Add user to `allowFrom` |
| Can't send to groups | Add group ID to `groups` config |
| Media not working | Check `mediaMaxMb` limit |
| Slow responses | Check `timeoutSeconds`, model latency |

### gateway.md

# Gateway Configuration

## Basic Settings

```json
{
  "gateway": {
    "port": 18789,
    "bind": "loopback",
    "mode": "local"
  }
}
```

**bind options:**
- `loopback` — localhost only (default) ⭐
- `lan` — accessible on local network
- `auto` — auto-detect
- `tailnet` — Tailscale only

---

## Remote Access

### Via Tailscale (Recommended)

```json
{
  "gateway": {
    "bind": "tailnet",
    "tailscale": {
      "mode": "serve"
    },
    "auth": {
      "allowTailscale": true
    }
  }
}
```

**modes:**
- `serve` — Tailnet only (private)
- `funnel` — Public internet (requires password auth)

### Via SSH Tunnel

From remote machine:
```bash
ssh -L 18789:localhost:18789 user@gateway-host
```

Then connect to `ws://localhost:18789`

### Direct Remote

```json
{
  "gateway": {
    "bind": "lan",
    "auth": {
      "mode": "token",
      "token": "${GATEWAY_TOKEN}"
    }
  }
}
```

---

## TLS (HTTPS)

```json
{
  "gateway": {
    "tls": {
      "enabled": true,
      "autoGenerate": true
    }
  }
}
```

Or with custom certs:

```json
{
  "gateway": {
    "tls": {
      "enabled": true,
      "certPath": "/path/to/cert.pem",
      "keyPath": "/path/to/key.pem"
    }
  }
}
```

---

## Control UI

```json
{
  "gateway": {
    "controlUi": {
      "enabled": true,
      "basePath": "/",
      "allowedOrigins": ["https://control.example.com"]
    }
  }
}
```

Access at `http://127.0.0.1:18789`

---

## Hot Reload

```json
{
  "gateway": {
    "reload": {
      "mode": "hybrid",
      "debounceMs": 300
    }
  }
}
```

**modes:**
- `hybrid` — Hot-reload safe changes, restart for critical ⭐
- `hot` — Hot-reload only, warn on restart-needed
- `restart` — Always restart on change
- `off` — Manual restart required

---

## Config Reload Behavior

| Setting Category | Hot Reload? |
|------------------|-------------|
| Channels | ✅ Yes |
| Agents, Models | ✅ Yes |
| Automation (cron, hooks) | ✅ Yes |
| Tools, Browser, Skills | ✅ Yes |
| Gateway (port, TLS, auth) | ❌ Restart |
| Plugins | ❌ Restart |

---

## Remote Client Mode

Connect to a remote gateway:

```json
{
  "gateway": {
    "mode": "remote",
    "remote": {
      "url": "wss://gateway.example.com:18789",
      "token": "${REMOTE_TOKEN}"
    }
  }
}
```

---

## Node Browser Routing

Route browser commands to a node:

```json
{
  "gateway": {
    "nodes": {
      "browser": {
        "mode": "auto",
        "node": "my-mac"
      }
    }
  }
}
```

**modes:**
- `auto` — Pick connected browser node
- `manual` — Require explicit node param
- `off` — Disable node browser

---

## HTTP Endpoints

OpenAI-compatible API:

```json
{
  "gateway": {
    "http": {
      "endpoints": {
        "chatCompletions": { "enabled": true },
        "responses": { "enabled": true }
      }
    }
  }
}
```

Access at `POST /v1/chat/completions`

---

## Logging

```json
{
  "logging": {
    "level": "info",
    "consoleLevel": "info",
    "consoleStyle": "pretty",
    "file": "~/.openclaw/logs/gateway.log"
  }
}
```

**levels:** `silent`, `fatal`, `error`, `warn`, `info`, `debug`, `trace`

### memory.md

# Memory Configuration

## Built-in Memory Search

```json
{
  "agents": {
    "defaults": {
      "memorySearch": {
        "enabled": true,
        "provider": "openai",
        "sources": ["memory", "sessions"],
        "model": "text-embedding-3-small"
      }
    }
  }
}
```

**providers:** `openai`, `gemini`, `voyage`, `local`
**sources:**
- `memory` — MEMORY.md + memory/*.md
- `sessions` — Past session transcripts

---

## Memory Files

Place in workspace:

| File | Purpose |
|------|---------|
| `MEMORY.md` | Long-term curated knowledge |
| `memory/*.md` | Topic-specific memory files |
| `memory/YYYY-MM-DD.md` | Daily logs |
| `memory/INDEX.md` | Memory index/TOC |

---

## Embedding Configuration

### OpenAI (Recommended)

```json
{
  "agents": {
    "defaults": {
      "memorySearch": {
        "provider": "openai",
        "model": "text-embedding-3-small"
      }
    }
  }
}
```

### Local (No API)

```json
{
  "agents": {
    "defaults": {
      "memorySearch": {
        "provider": "local",
        "local": {
          "modelPath": "hf:BAAI/bge-small-en-v1.5"
        }
      }
    }
  }
}
```

---

## Hybrid Search

Combine vector + text search:

```json
{
  "agents": {
    "defaults": {
      "memorySearch": {
        "query": {
          "hybrid": {
            "enabled": true,
            "vectorWeight": 0.7,
            "textWeight": 0.3
          },
          "maxResults": 6,
          "minScore": 0.5
        }
      }
    }
  }
}
```

---

## Memory Sync

Control when index updates:

```json
{
  "agents": {
    "defaults": {
      "memorySearch": {
        "sync": {
          "onSessionStart": true,
          "onSearch": true,
          "watch": true,
          "watchDebounceMs": 2000
        }
      }
    }
  }
}
```

---

## QMD Backend (Alternative)

For larger memory stores:

```json
{
  "memory": {
    "backend": "qmd",
    "qmd": {
      "includeDefaultMemory": true,
      "paths": [
        { "path": "~/notes", "pattern": "**/*.md" }
      ],
      "update": {
        "interval": "5m",
        "onBoot": true
      },
      "limits": {
        "maxResults": 6,
        "maxSnippetChars": 700
      }
    }
  }
}
```

---

## Session Indexing

Include past conversations in search:

```json
{
  "agents": {
    "defaults": {
      "memorySearch": {
        "sources": ["memory", "sessions"],
        "sync": {
          "sessions": {
            "deltaBytes": 100000,
            "deltaMessages": 50
          }
        }
      }
    }
  }
}
```

---

## LanceDB Plugin (Advanced)

Full-featured memory with auto-capture:

```json
{
  "plugins": {
    "entries": {
      "memory-lancedb": {
        "enabled": true,
        "config": {
          "embedding": {
            "apiKey": "${OPENAI_API_KEY}",
            "model": "text-embedding-3-small"
          },
          "autoCapture": true,
          "autoRecall": true
        }
      }
    }
  }
}
```

---

## Batch Embeddings

Speed up indexing with batch API:

```json
{
  "agents": {
    "defaults": {
      "memorySearch": {
        "remote": {
          "batch": {
            "enabled": true,
            "concurrency": 2,
            "timeoutMinutes": 60
          }
        }
      }
    }
  }
}
```

### recommendations.md

# Recommendations by Use Case

## Personal Assistant (Single User)

```json
{
  "agents": {
    "defaults": {
      "workspace": "~/clawd",
      "model": { "primary": "anthropic/claude-sonnet-4-20250514" },
      "heartbeat": { "every": "30m", "target": "telegram" }
    }
  },
  "channels": {
    "telegram": {
      "dmPolicy": "allowlist",
      "allowFrom": ["YOUR_USER_ID"]
    }
  },
  "tools": {
    "profile": "full",
    "exec": { "security": "full" }
  }
}
```

**Key points:**
- Full tool access for yourself
- Heartbeat for proactive check-ins
- Strict allowlist (only you)

---

## Multi-User Bot (Team/Community)

```json
{
  "channels": {
    "telegram": {
      "dmPolicy": "pairing",
      "groupPolicy": "allowlist",
      "groups": {
        "-100GROUPID": {
          "enabled": true,
          "requireMention": true,
          "allowFrom": ["123", "456", "789"]
        }
      }
    }
  },
  "tools": {
    "exec": { "security": "allowlist" }
  },
  "session": {
    "dmScope": "per-peer"
  }
}
```

**Key points:**
- Pairing for unknown users
- Per-peer sessions (privacy)
- Restricted exec (allowlist only)
- Mention required in groups

---

## Developer Workstation

```json
{
  "agents": {
    "defaults": {
      "workspace": "~/projects",
      "model": { "primary": "anthropic/claude-opus-4-5-20251101" }
    }
  },
  "tools": {
    "profile": "full",
    "exec": {
      "security": "full",
      "safeBins": ["git", "npm", "pnpm", "node", "python", "docker"]
    }
  },
  "browser": {
    "enabled": true,
    "defaultProfile": "openclaw"
  },
  "skills": {
    "entries": {
      "github": { "enabled": true },
      "coding-agent": { "enabled": true }
    }
  }
}
```

**Key points:**
- Opus for complex tasks
- Full exec access
- Browser for web automation
- Coding skills enabled

---

## Remote/Cloud Deployment

```json
{
  "gateway": {
    "bind": "lan",
    "auth": { "mode": "token", "token": "${GATEWAY_TOKEN}" },
    "tls": { "enabled": true, "autoGenerate": true }
  },
  "agents": {
    "defaults": {
      "sandbox": { "mode": "non-main" }
    }
  },
  "tools": {
    "exec": {
      "security": "allowlist",
      "host": "sandbox"
    }
  }
}
```

**Key points:**
- TLS required
- Token auth required
- Sandbox sub-agents
- Exec in sandbox only

---

## High-Volume Production

```json
{
  "agents": {
    "defaults": {
      "maxConcurrent": 10,
      "subagents": { "maxConcurrent": 20 },
      "model": {
        "primary": "anthropic/claude-sonnet-4-20250514",
        "fallbacks": ["anthropic/claude-haiku"]
      }
    }
  },
  "cron": { "maxConcurrentRuns": 5 },
  "messages": {
    "queue": { "mode": "steer", "cap": 20 }
  },
  "tools": {
    "media": { "concurrency": 4 }
  }
}
```

**Key points:**
- Model fallbacks
- Concurrent limits tuned
- Haiku for high-volume tasks
- Queue mode: steer

---

## Privacy-Focused

```json
{
  "channels": {
    "signal": {
      "dmPolicy": "allowlist",
      "allowFrom": ["YOUR_UUID"]
    }
  },
  "agents": {
    "defaults": {
      "memorySearch": { "enabled": false }
    }
  },
  "session": {
    "reset": { "mode": "idle", "idleMinutes": 30 }
  },
  "logging": { "level": "warn" }
}
```

**Key points:**
- Signal (E2E encrypted)
- Memory search disabled
- Short session retention
- Minimal logging

---

## Voice-First

```json
{
  "messages": {
    "tts": {
      "enabled": true,
      "auto": "inbound",
      "provider": "elevenlabs",
      "elevenlabs": {
        "voiceId": "21m00Tcm4TlvDq8ikWAM"
      }
    }
  },
  "tools": {
    "media": {
      "audio": {
        "enabled": true,
        "models": [{ "provider": "openai", "model": "whisper-1" }]
      }
    }
  },
  "plugins": {
    "entries": {
      "voice-call": { "enabled": true }
    }
  }
}
```

**Key points:**
- TTS auto on inbound audio
- Audio transcription enabled
- Voice-call plugin for phone

---

## Minimal/Cheap

```json
{
  "agents": {
    "defaults": {
      "model": { "primary": "anthropic/claude-haiku" },
      "subagents": { "model": "anthropic/claude-haiku" }
    }
  },
  "tools": {
    "profile": "minimal"
  },
  "agents": {
    "defaults": {
      "contextTokens": 32000
    }
  }
}
```

**Key points:**
- Haiku everywhere (cheapest)
- Minimal tools
- Reduced context window

### security.md

# Security Configuration

## DM Policies

Every channel needs a DM policy:

| Policy | Behavior | Use Case |
|--------|----------|----------|
| `pairing` | Unknown users get code, CLI approval | ⭐ Recommended |
| `allowlist` | Only allowFrom users | Strict access |
| `open` | Anyone can message | Public bots only |
| `disabled` | No DMs | Channel-only bot |

```json
{
  "channels": {
    "telegram": {
      "dmPolicy": "pairing",
      "allowFrom": ["YOUR_USER_ID"]
    }
  }
}
```

**Approve pending users:**
```bash
openclaw pairing list
openclaw pairing approve telegram ABC123
```

---

## Gateway Authentication

For remote access, ALWAYS set auth:

```json
{
  "gateway": {
    "auth": {
      "mode": "token",
      "token": "your-secure-token-here"
    }
  }
}
```

**mode options:**
- `token` — API token (recommended)
- `password` — Password auth (for Tailscale Funnel)

---

## Tailscale Integration

Expose gateway securely via Tailscale:

```json
{
  "gateway": {
    "bind": "tailnet",
    "tailscale": {
      "mode": "serve"
    },
    "auth": {
      "allowTailscale": true
    }
  }
}
```

**mode:** `off`, `serve` (tailnet only), `funnel` (public, requires password)

---

## Tool Access Control

### Exec Tool

```json
{
  "tools": {
    "exec": {
      "host": "gateway",
      "security": "allowlist",
      "safeBins": ["cat", "ls", "grep", "head", "tail"]
    }
  }
}
```

**security levels:**
- `deny` — No exec allowed
- `allowlist` — Only safeBins ⭐
- `full` — Any command (dangerous)

### Elevated Permissions

```json
{
  "tools": {
    "elevated": {
      "enabled": true,
      "allowFrom": {
        "telegram": ["YOUR_USER_ID"]
      }
    }
  }
}
```

---

## Owner Access

Define who has owner-level access:

```json
{
  "commands": {
    "ownerAllowFrom": [
      "telegram:123456",
      "whatsapp:+15551234567"
    ]
  }
}
```

---

## Per-Group Security

Different tools for different groups:

```json
{
  "channels": {
    "telegram": {
      "groups": {
        "-100GROUPID": {
          "tools": {
            "deny": ["exec", "gateway"]
          },
          "toolsBySender": {
            "123456": {
              "alsoAllow": ["exec"]
            }
          }
        }
      }
    }
  }
}
```

---

## Cross-Context Messaging

Control whether agent can send to other channels:

```json
{
  "tools": {
    "message": {
      "crossContext": {
        "allowWithinProvider": true,
        "allowAcrossProviders": false,
        "marker": {
          "enabled": true
        }
      }
    }
  }
}
```

---

## Sensitive Data

Never put secrets directly in config. Use env vars:

```json
{
  "channels": {
    "telegram": {
      "botToken": "${TELEGRAM_BOT_TOKEN}"
    }
  }
}
```

Store in `~/.openclaw/.env`:
```bash
TELEGRAM_BOT_TOKEN=1234567890:ABC...
```

---

## Security Checklist

- [ ] DM policy set to `pairing` or `allowlist`
- [ ] Gateway auth configured for remote access
- [ ] Exec security set to `allowlist` (not `full`)
- [ ] Elevated permissions restricted to known users
- [ ] Secrets in env vars, not config
- [ ] Group tools restricted appropriately
- [ ] Cross-context messaging controlled

---

## Run Security Check

```bash
openclaw doctor
```

This flags:
- Open DM policies
- Missing auth tokens
- Dangerous exec settings
- Exposed gateway bindings

### tools.md

# Tools Configuration

## Tool Profiles

```json
{
  "tools": {
    "profile": "full"
  }
}
```

| Profile | Tools Included |
|---------|----------------|
| `minimal` | read, write, edit |
| `coding` | minimal + exec, browser |
| `messaging` | minimal + message, cron |
| `full` | All tools ⭐ |

---

## Web Search

```json
{
  "tools": {
    "web": {
      "search": {
        "enabled": true,
        "provider": "brave",
        "apiKey": "${BRAVE_API_KEY}",
        "maxResults": 5,
        "cacheTtlMinutes": 30
      },
      "fetch": {
        "enabled": true,
        "maxChars": 50000,
        "timeoutSeconds": 30
      }
    }
  }
}
```

**providers:** `brave`, `perplexity`

---

## Browser Control

```json
{
  "browser": {
    "enabled": true,
    "headless": false,
    "defaultProfile": "openclaw",
    "profiles": {
      "openclaw": {
        "color": "#FF6B00",
        "cdpPort": 9222
      },
      "chrome": {
        "driver": "extension"
      }
    }
  }
}
```

**profiles:**
- `openclaw` — Managed browser (isolated, persistent)
- `chrome` — User's Chrome via extension relay

---

## Media Processing

### Image Understanding

```json
{
  "tools": {
    "media": {
      "image": {
        "enabled": true,
        "maxBytes": 20971520
      }
    }
  }
}
```

### Audio Transcription

```json
{
  "tools": {
    "media": {
      "audio": {
        "enabled": true,
        "models": [
          {
            "provider": "openai",
            "model": "whisper-1"
          }
        ]
      }
    }
  }
}
```

### Video Understanding

```json
{
  "tools": {
    "media": {
      "video": {
        "enabled": true
      }
    }
  }
}
```

---

## Exec Tool

```json
{
  "tools": {
    "exec": {
      "host": "gateway",
      "security": "allowlist",
      "safeBins": [
        "cat", "ls", "head", "tail", "grep",
        "git", "npm", "node", "python"
      ],
      "timeoutSec": 300,
      "backgroundMs": 10000,
      "pathPrepend": ["/usr/local/bin"]
    }
  }
}
```

**host:** `gateway` (local), `sandbox` (Docker), `node` (remote)

---

## TTS (Text-to-Speech)

```json
{
  "messages": {
    "tts": {
      "enabled": true,
      "auto": "tagged",
      "provider": "elevenlabs",
      "elevenlabs": {
        "apiKey": "${ELEVENLABS_API_KEY}",
        "voiceId": "21m00Tcm4TlvDq8ikWAM"
      }
    }
  }
}
```

**auto modes:** `off`, `always`, `inbound`, `tagged`
**providers:** `elevenlabs`, `openai`, `edge`

---

## Skills

Install and configure skills:

```json
{
  "skills": {
    "load": {
      "extraDirs": ["~/my-skills"],
      "watch": true
    },
    "entries": {
      "github": {
        "enabled": true,
        "env": {
          "GITHUB_TOKEN": "${GITHUB_TOKEN}"
        }
      }
    }
  }
}
```

**CLI commands:**
```bash
clawhub search <query>
clawhub install <skill>
clawhub list
```

---

## Tool Allowlists

Fine-grained control:

```json
{
  "tools": {
    "allow": ["read", "write", "edit", "exec"],
    "deny": ["gateway"],
    "alsoAllow": ["browser"]
  }
}
```

Per-provider overrides:

```json
{
  "tools": {
    "byProvider": {
      "anthropic": {
        "profile": "full"
      },
      "openai": {
        "profile": "coding",
        "deny": ["exec"]
      }
    }
  }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "setup",
  "displayName": "Setup",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770941994313,
    "commit": "https://github.com/openclaw/skills/commit/ff03890368eaa7bcf3ebb2e30bb276708bfdd75a"
  },
  "history": []
}
```

