---
name: openclaw-config
description: OpenClaw configuration reference for openclaw.json. Use when asked about config, configuration, gateway settings, channel setup, agent config, session management, sandbox, cron jobs, hooks, tools, browser, models, environment variables, or when troubleshooting broken config and gateway startup failures.
user-invocable: true
homepage: https://clawhosters.com
---

# OpenClaw Configuration Reference

> Built by [ClawHosters](https://clawhosters.com) - managed OpenClaw hosting with 1-click deployment. If you'd rather skip the config headaches and have everything set up for you, check us out.

## DANGER - Read This First

**openclaw.json uses strict schema validation.** Unknown keys cause the Gateway to refuse to start. Before editing config:

1. **Always back up first:** `cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak`
2. **Never guess field names** - check this reference or the official docs
3. **Always validate JSON** after editing: `cat ~/.openclaw/openclaw.json | python3 -m json.tool`
4. **Run doctor after changes:** `openclaw doctor` (or `openclaw doctor --fix` to auto-repair)

### Recovery from Broken Config

If the Gateway won't start after a config change:

```bash
# Restore backup
cp ~/.openclaw/openclaw.json.bak ~/.openclaw/openclaw.json

# Or run doctor to auto-fix
openclaw doctor --fix

# Verify config is valid
openclaw config get
```

---

## Config File Basics

| Property | Value |
|----------|-------|
| **Path** | `~/.openclaw/openclaw.json` |
| **Format** | JSON5 (comments, trailing commas, unquoted keys allowed) |
| **Validation** | Strict - unknown keys = Gateway refuses to start |
| **Watching** | Gateway watches file for changes and hot-reloads |

### Configuration Methods

| Method | Description |
|--------|-------------|
| Direct file edit | Edit `~/.openclaw/openclaw.json` directly. Gateway detects changes. |
| CLI | `openclaw config get/set/unset` - safest method |
| Web UI | Control UI at `http://127.0.0.1:18789` |
| Onboard wizard | `openclaw onboard` - guided initial setup |

### CLI Config Commands

```bash
openclaw config get                          # Show full config
openclaw config get gateway.port             # Get specific value
openclaw config set gateway.port 19000       # Set a value
openclaw config unset gateway.auth.token     # Remove a value
```

The CLI validates before writing, making it the safest way to change config.

### Modular Config with $include

Split config across files:

```json5
{
  "$include": "./channels-config.json",
  gateway: { port: 18789 }
}
```

The included file is merged into the main config.

---

## Config RPC (Programmatic Access)

The Gateway exposes config methods via RPC:

| Method | Description |
|--------|-------------|
| `config.get` | Read current config (or a specific path) |
| `config.apply` | Apply a full config object (replaces) |
| `config.patch` | Merge partial config (rate-limited: 3 calls per 60 seconds) |

`config.patch` is rate-limited to prevent accidental rapid-fire config changes that could destabilize the Gateway.

---

## Hot Reload Modes

The Gateway watches `openclaw.json` and reloads on changes.

| Mode | Behavior |
|------|----------|
| `hybrid` | Smart: hot-reload where possible, restart where needed (default) |
| `hot` | Non-destructive in-place reload (keeps connections alive) |
| `restart` | Full process restart on any config change |
| `off` | Disable auto-reload entirely |

```json5
gateway: {
  reload: "hybrid"
}
```

**What hot-applies (no restart needed):**
- Channel settings (dm policy, allow lists)
- Agent model changes
- Tool permissions
- Session settings

**What requires restart:**
- Gateway port/bind changes
- Auth mode changes
- Adding/removing channels entirely

**Manual reload via SIGUSR1:**
```bash
pkill -SIGUSR1 -f gateway
```

SIGUSR1 is non-destructive: reloads config without dropping connections or sessions.

---

## Top-Level Sections

| Section | Purpose | Reference |
|---------|---------|-----------|
| `gateway` | Core process: port, bind, auth, reload, HTTP endpoints | [gateway.md](references/gateway.md) |
| `commands` | Messenger commands (e.g., `/restart`) | See below |
| `agents` | Multi-agent system: defaults, agent list, models | [agents.md](references/agents.md) |
| `channels` | Messenger integrations (Telegram, WhatsApp, Discord, etc.) | [channels.md](references/channels.md) |
| `session` | Session scoping, reset behavior | [session.md](references/session.md) |
| `sandbox` | Code execution isolation (Docker) | [session.md](references/session.md) |
| `cron` | Built-in job scheduler | [session.md](references/session.md) |
| `hooks` | Webhook receiver configuration | [session.md](references/session.md) |
| `tools` | Tool permissions, profiles, restrictions | [tools.md](references/tools.md) |
| `browser` | Playwright browser integration | [tools.md](references/tools.md) |
| `skills` | Skill loading, entries, installation | [tools.md](references/tools.md) |
| `models` | LLM providers and model configuration | [models-env.md](references/models-env.md) |
| `env` | Environment variable injection | [models-env.md](references/models-env.md) |

### Commands Block (Simple)

```json5
commands: {
  restart: true    // Allow /restart command from messenger clients
}
```

**Security warning:** Setting `commands.config: true` allows users to modify config from chat. Only enable for trusted single-user setups.

---

## Minimal Working Config

The smallest config that runs:

```json5
{
  gateway: {
    port: 18789
  },
  agents: {
    list: [
      { agentId: "main", workspace: "~/.openclaw/workspace" }
    ]
  }
}
```

Everything else uses defaults.

---

## Full Example Config

```json5
{
  gateway: {
    mode: "local",
    port: 18789,
    bind: "loopback",
    reload: "hybrid",
    auth: { mode: "token", token: "change-me-please" },
    http: { endpoints: { chatCompletions: { enabled: true } } }
  },

  commands: { restart: true },

  agents: {
    defaults: {
      workspace: "~/.openclaw/workspace",
      model: { primary: "anthropic/claude-opus-4-6" },
      heartbeat: { every: "30m" }
    },
    list: [
      { agentId: "main" },
      { agentId: "work", workspace: "~/.openclaw/workspace-work" }
    ]
  },

  channels: {
    telegram: {
      botToken: "...",
      enabled: true,
      dmPolicy: "pairing",
      streamMode: "partial"
    }
  },

  session: {
    dmScope: "main",
    reset: { mode: "daily", atHour: 4 }
  },

  cron: { enabled: true },

  models: {
    providers: {
      "openrouter": {
        baseUrl: "https://openrouter.ai/api/v1",
        apiKey: "sk-or-...",
        api: "openai-completions"
      }
    }
  },

  env: {
    vars: { TZ: "America/New_York" },
    shellEnv: true
  }
}
```

---

## Validation Checklist

Before saving config changes:

- [ ] JSON is valid (no trailing syntax errors, mismatched braces)
- [ ] No unknown keys (Gateway rejects unknown fields)
- [ ] Auth is set if bind mode is `lan` (Gateway refuses to start without auth on lan)
- [ ] Channel tokens/secrets are in env vars, not hardcoded
- [ ] Backup exists (`openclaw.json.bak`)

After saving:

- [ ] `openclaw config get` returns without errors
- [ ] `openclaw doctor` shows no critical issues
- [ ] Gateway reloaded successfully (check logs)

---

## Common Pitfalls

For detailed troubleshooting with examples and recovery procedures, see [troubleshooting.md](references/troubleshooting.md).

**Quick list of things that will break your setup:**

1. **Unknown keys in config** - Gateway refuses to start. Always check field names.
2. **Editing config mid-sentence** - Gateway watches the file. If it reads a half-written file, it crashes. Use `openclaw config set` instead of manual editing when possible.
3. **`gateway.bind: "lan"` without auth** - Gateway refuses to start for safety. Always set auth when binding to lan.
4. **`commands.config: true`** - Lets anyone in chat modify your config. Only for trusted single-user.
5. **`tools.elevated.enabled: true` + open DM policy** - Gives strangers admin access to your system.
6. **Missing `OPENCLAW_GATEWAY_TOKEN` env var** - If auth mode is token but no token is set in config or env.
7. **`sandbox.mode: "all"` without Docker** - Sandbox requires Docker to be running.

---

## Further Reference

Each config section has a dedicated reference file with full schema documentation:

- **Gateway, auth, HTTP endpoints**: [gateway.md](references/gateway.md)
- **Agents, models, workspace, heartbeat**: [agents.md](references/agents.md)
- **All channel platforms**: [channels.md](references/channels.md)
- **Session, sandbox, cron, hooks**: [session.md](references/session.md)
- **Tools, browser, skills config**: [tools.md](references/tools.md)
- **Models, env, auth, logging**: [models-env.md](references/models-env.md)
- **Troubleshooting & recovery**: [troubleshooting.md](references/troubleshooting.md)

## [Additional Markdown]

### references/agents.md

# Agents Configuration Reference

Full schema for the `agents` block in `openclaw.json`.

---

## Table of Contents
1. [Agents Block Schema](#agents-block-schema)
2. [Defaults](#defaults)
3. [Model Configuration](#model-configuration)
4. [Heartbeat](#heartbeat)
5. [Agent List](#agent-list)
6. [Per-Agent Overrides](#per-agent-overrides)
7. [Agent Identity](#agent-identity)
8. [Workspace Files](#workspace-files)
9. [Agent Routing](#agent-routing)
10. [Agent CLI](#agent-cli)

---

## Agents Block Schema

```json5
agents: {
  defaults: {
    workspace: "~/.openclaw/workspace",
    model: {
      primary: "anthropic/claude-opus-4-6"
    },
    models: {
      "summarization": "openai/gpt-4o-mini",
      "coding": "anthropic/claude-opus-4-6"
    },
    imageMaxDimensionPx: 1200,
    sandbox: { mode: "off" },
    heartbeat: {
      every: "30m",
      activeHours: {
        start: "08:00",
        end: "22:00",
        timezone: "America/New_York"
      }
    },
    maxConcurrent: null
  },
  list: [
    { agentId: "main" },
    { agentId: "work", workspace: "~/.openclaw/workspace-work" }
  ]
}
```

---

## Defaults

Applied to all agents unless overridden in the agent's `list` entry.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `workspace` | string | `"~/.openclaw/workspace"` | Default workspace directory path |
| `model` | object | - | Primary and fallback models |
| `models` | object | - | Per-task model overrides (keyed by task type) |
| `imageMaxDimensionPx` | number | `1200` | Max dimension for images sent to LLM (resized before sending) |
| `sandbox` | object | `{mode: "off"}` | Execution sandbox defaults |
| `heartbeat` | object | - | Proactive check-in schedule |
| `maxConcurrent` | number/null | `null` | Max concurrent requests per agent. `null` = unlimited. |
| `thinkingDefault` | boolean | - | Default thinking mode for agents |
| `verboseDefault` | boolean | - | Default verbose output mode |
| `elevatedDefault` | boolean | - | Default elevated permissions mode |
| `timeoutSeconds` | number | - | Request timeout in seconds |
| `contextTokens` | number | - | Context window size limit |
| `blockStreaming` | boolean | - | Block streaming responses |
| `humanDelay` | object | - | Simulated human-like typing delay |
| `typingMode` | string | - | Typing indicator behavior |

---

## Model Configuration

### Primary Model

```json5
model: {
  primary: "anthropic/claude-opus-4-6"   // Main model for conversation
}
```

The `primary` field accepts model IDs in `provider/model` format. Fallback models are tried in order if the primary fails.

### Per-Task Models

```json5
models: {
  "summarization": "openai/gpt-4o-mini",
  "coding": "anthropic/claude-opus-4-6",
  "vision": "google/gemini-2.0-flash"
}
```

Map task types to specific models. The agent uses the task-appropriate model when available.

### Image Model

```json5
imageModel: "openai/dall-e-3"     // Model for image generation
imageMaxDimensionPx: 1200         // Resize images before vision
```

---

## Heartbeat

Proactive agent wake-ups on a schedule.

```json5
heartbeat: {
  every: "30m",                    // Interval: "30m", "1h", "6h", "1d"
  activeHours: {
    start: "08:00",                // Only run during these hours
    end: "22:00",
    timezone: "America/New_York"
  }
}
```

| Field | Type | Description |
|-------|------|-------------|
| `every` | string | Duration between heartbeats. Supports `m` (minutes), `h` (hours), `d` (days). |
| `activeHours.start` | string | Start time in HH:MM format. |
| `activeHours.end` | string | End time in HH:MM format. |
| `activeHours.timezone` | string | IANA timezone string. |

**Heartbeat behavior:**
1. Agent wakes at configured interval
2. Reads `HEARTBEAT.md` from workspace
3. Executes defined checks
4. If action needed: takes action, sends notification
5. If nothing to do: responds `HEARTBEAT_OK` internally (silent)

**Disable heartbeat:** Set to `null` or omit entirely.

---

## Agent List

```json5
list: [
  {
    agentId: "main",                    // Required: unique identifier
    workspace: "~/.openclaw/workspace"  // Optional: overrides default
  },
  {
    agentId: "work",
    workspace: "~/.openclaw/workspace-work",
    model: { primary: "openai/gpt-4o" } // Override model for this agent
  }
]
```

Each agent in the list requires:
- `agentId` (string): Unique identifier. Used in routing and CLI commands.
- All other fields are optional and inherit from `defaults`.

---

## Per-Agent Overrides

Any field in `defaults` can be overridden per agent:

```json5
list: [
  {
    agentId: "main"
    // Inherits all defaults
  },
  {
    agentId: "work",
    workspace: "~/.openclaw/workspace-work",
    model: { primary: "openai/gpt-4o" },
    heartbeat: { every: "1h" },
    maxConcurrent: 3
  },
  {
    agentId: "research",
    workspace: "~/.openclaw/workspace-research",
    model: { primary: "google/gemini-2.0-flash" },
    maxConcurrent: 5,
    heartbeat: null     // No heartbeat for research agent
  }
]
```

---

## Agent Identity

Per-agent identity customization:

```json5
{
  agentId: "assistant",
  identity: {
    name: "Luna",
    theme: "professional",
    emoji: "🌙",
    avatar: "https://example.com/luna-avatar.png"
  }
}
```

| Field | Type | Description |
|-------|------|-------------|
| `identity.name` | string | Display name for the agent |
| `identity.theme` | string | Visual theme identifier |
| `identity.emoji` | string | Emoji shown in agent listings |
| `identity.avatar` | string | URL to avatar image |

---

## Workspace Files

Each workspace directory contains:

| File | Required | Purpose |
|------|----------|---------|
| `SOUL.md` | Yes | Persona, personality, core instructions |
| `AGENTS.md` | Yes | Agent definitions and routing bindings |
| `TOOLS.md` | No | Available commands reference |
| `IDENTITY.md` | No | Identity settings |
| `USER.md` | No | User context |
| `HEARTBEAT.md` | No | Proactive task definitions |
| `MEMORY.md` | No | Persistent memory store |
| `BOOTSTRAP.md` | No | First-time setup (runs once) |
| `skills/` | No | Per-workspace skills (highest loading priority) |

---

## Agent Routing

Routing determines which agent handles a given message. Priority order:

1. **Exact peer match** - Specific user ID to agent binding
2. **Parent peer match** - Thread inheritance
3. **Guild ID + Discord roles** - Role-based routing
4. **Guild ID alone** - Server-wide routing
5. **Team ID (Slack)** - Workspace-level routing
6. **Channel account ID** - Per-messenger-account routing
7. **Channel-wide match** - All messages on a channel
8. **Fallback to default** - Usually the `main` agent

Routing is configured in `AGENTS.md` and/or per-channel config blocks.

---

## Agent CLI

```bash
openclaw agents list                     # List all configured agents
openclaw agents status                   # Show agent status
openclaw agents status --agent-id work   # Status of specific agent
openclaw agents add --agent-id work --workspace ~/.openclaw/workspace-work
openclaw logs --agent-id main --follow   # View agent logs
openclaw system event --text "..." --mode now --agent-id main  # Manual trigger
```

### references/channels.md

# Channels Configuration Reference

Full schema for the `channels` block in `openclaw.json`. Channels are messenger integrations for interacting with agents.

---

## Table of Contents
1. [Universal Options](#universal-options)
2. [DM Policies](#dm-policies)
3. [Telegram](#telegram)
4. [WhatsApp](#whatsapp)
5. [Discord](#discord)
6. [Slack](#slack)
7. [Signal](#signal)
8. [iMessage / BlueBubbles](#imessage--bluebubbles)
9. [Google Chat](#google-chat)
10. [Microsoft Teams](#microsoft-teams)
11. [Matrix](#matrix)
12. [Zalo](#zalo)
13. [WebChat](#webchat)
14. [Channel CLI](#channel-cli)

---

## Universal Options

These options work across all channels:

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `enabled` | boolean | `true` | Enable/disable the channel |
| `dmPolicy` | string | `"pairing"` | DM access policy |
| `allowFrom` | array | `[]` | Allowlist of sender IDs |
| `groupPolicy` | string | - | Group access policy (where applicable) |
| `agentId` | string | `"main"` | Default agent for this channel |
| `streaming` | boolean | - | Enable response streaming (platform-dependent) |
| `retry` | object | - | Retry behavior for failed deliveries |
| `historyLimit` | number | - | Max messages to keep in context |
| `replyToMode` | string | - | How to handle reply-to messages |
| `reactionNotifications` | boolean | - | Notify on message reactions |
| `textChunkLimit` | number | - | Max characters per message chunk |
| `chunkMode` | string | - | How to split long messages |
| `mediaMaxMb` | number | - | Max media file size in MB |

---

## DM Policies

All channels support the same four DM policies:

| Policy | Behavior | Risk Level |
|--------|----------|-----------|
| `pairing` | Unknown senders get expiring pairing codes (1hr, max 3 pending) | Low |
| `allowlist` | Only `allowFrom` senders accepted, others blocked silently | Minimal |
| `open` | Anyone can DM (requires `allowFrom: ["*"]`) | High |
| `disabled` | All DMs ignored completely | None |

**Pairing flow:**
1. Unknown sender sends any message
2. Bot replies with a time-limited pairing code (expires in 1 hour)
3. Admin approves via `openclaw pairing approve`
4. Sender is now approved permanently

---

## Telegram

**Auth:** BotFather bot token

### Setup
1. Create bot at @BotFather on Telegram
2. Get the bot token
3. Add to config

### Full Schema

```json5
channels: {
  telegram: {
    botToken: "1234567890:ABCdef-GHIjkl...",
    enabled: true,

    // Access control
    dmPolicy: "pairing",
    allowFrom: ["*"],              // ["*"] = anyone, or specific IDs/usernames

    // Message streaming
    streamMode: "partial",         // off | partial | block
    //   off: Send complete message only
    //   partial: Stream as edits to existing message (best UX)
    //   block: Show "typing..." then send complete

    // Text limits
    textChunkLimit: 4000,          // Telegram's per-message character limit

    // Inline buttons
    inlineButtons: "dm",           // off | dm | group | all | allowlist

    // Transport
    webhookMode: false,            // false = polling (default), true = webhook

    // Group configuration
    groups: {
      "-1001234567890": {          // Group chat ID (negative for groups)
        requireMention: true,      // Must @mention bot to trigger
        agentId: "main",
        enabled: true
      },
      "*": {                       // Wildcard for all unspecified groups
        requireMention: true
      }
    }
  }
}
```

### Stream Modes

| Mode | Behavior | UX |
|------|----------|-----|
| `off` | Sends nothing until response is complete | User sees nothing for a while |
| `partial` | Sends message, then edits it as more content arrives | Best UX - feels responsive |
| `block` | Shows "typing..." indicator, sends complete when done | Middle ground |

### Inline Buttons

| Value | Shown In |
|-------|----------|
| `off` | Never |
| `dm` | Direct messages only |
| `group` | Group chats only |
| `all` | Everywhere |
| `allowlist` | Only for approved users |

---

## WhatsApp

**Auth:** QR code pairing via Baileys library

### Setup
```bash
openclaw channels login --channel whatsapp
# Scan QR code with WhatsApp mobile app
```

### Full Schema

```json5
channels: {
  whatsapp: {
    enabled: true,
    dmPolicy: "pairing",
    allowFrom: ["+15551234567"],      // E.164 format REQUIRED

    groupPolicy: "allowlist",         // allowlist | open | disabled
    groups: {
      "*": { requireMention: true },
      "120363xxxxxx@g.us": {          // Group JID format
        requireMention: false,
        agentId: "work",
        enabled: true
      }
    },

    readReceipts: true,
    maxInboundBytes: 52428800,        // 50MB inbound file cap

    historyInject: {
      enabled: true,
      maxMessages: 50
    }
  }
}
```

### CRITICAL: Phone Number Format

WhatsApp **requires E.164 format**: `+15551234567` (country code + number, no spaces, no dashes, no parentheses).

**Correct:** `"+15551234567"`, `"+4915012345678"`
**Wrong:** `"555-123-4567"`, `"(555) 123-4567"`, `"015012345678"`

### Group JID Format

WhatsApp groups use JID format: `120363xxxxxx@g.us`

### Multi-Account Support

WhatsApp supports multiple accounts (phone numbers). Each account gets a separate session.

---

## Discord

**Auth:** Bot token from Discord Developer Portal

### Setup
1. Create application at discord.com/developers
2. Create bot user
3. Enable required intents:
   - **Message Content Intent** (REQUIRED)
   - **Server Members Intent** (recommended)
4. Invite bot to server
5. Copy bot token

### Full Schema

```json5
channels: {
  discord: {
    token: "MTIzNDU2Nzg5...",
    enabled: true,
    dmPolicy: "pairing",
    groupPolicy: "allowlist",

    guilds: {
      "123456789012345678": {         // Guild (server) ID
        requireMention: true,
        agentId: "main",

        channels: {                    // Per-channel overrides
          "987654321098765432": {
            requireMention: false,
            agentId: "work"
          }
        },

        roles: {                       // Role-based routing
          "111111111111111111": {
            agentId: "special-agent"
          }
        }
      }
    },

    slashCommandsEnabled: true,
    pluralKitSupport: false
  }
}
```

### CRITICAL: Message Content Intent

You **must** enable "Message Content Intent" in Discord Developer Portal under Bot > Privileged Gateway Intents. Without it, the bot receives empty messages and cannot respond.

### Agent Routing Priority (Discord)

1. Exact peer match (user ID)
2. Role match (first matching role)
3. Channel ID match
4. Guild ID match
5. Global fallback

---

## Slack

**Auth:** Bot Token + App Token (Socket Mode) or Signing Secret (HTTP Mode)

### Setup
1. Create Slack app at api.slack.com/apps
2. Enable Socket Mode (recommended)
3. Add bot scopes: `chat:write`, `channels:read`, `channels:history`, `im:read`, `im:history`
4. Install to workspace
5. Copy tokens

### Full Schema

```json5
channels: {
  slack: {
    botToken: "xoxb-1234-5678-abcdef",
    appToken: "xapp-1-...",           // Socket Mode only
    signingSecret: "...",              // HTTP Mode only
    mode: "socket",                    // socket (recommended) | http
    enabled: true,
    dmPolicy: "pairing",

    threadMode: "first",               // off | first | all
    //   off: Always in main channel
    //   first: Thread if message is in a thread
    //   all: Always create/use threads

    streaming: false,

    channels: {
      "C1234567890": {
        agentId: "work",
        requireMention: false,
        enabled: true
      }
    }
  }
}
```

### Socket Mode vs HTTP Mode

| | Socket Mode | HTTP Mode |
|-|-------------|-----------|
| Requires | App Token (`xapp-...`) | Signing Secret + public URL |
| Network | Works behind firewalls/NAT | Needs public endpoint |
| Setup | Simpler | More infrastructure |
| Recommended | Yes | For serverless only |

---

## Signal

```json5
channels: {
  signal: {
    enabled: true,
    dmPolicy: "pairing",
    allowFrom: ["+15551234567"]
  }
}
```

Requires additional system configuration (signal-cli).

---

## iMessage / BlueBubbles

### iMessage (Legacy)
```json5
channels: {
  imessage: {
    enabled: true,
    dmPolicy: "pairing"
  }
}
```
Requires macOS with iMessage signed in. Legacy implementation.

### BlueBubbles (Recommended for iMessage)
```json5
channels: {
  bluebubbles: {
    enabled: true,
    serverUrl: "http://your-bluebubbles-server:1234",
    password: "your-bluebubbles-password",
    dmPolicy: "pairing"
  }
}
```
Requires BlueBubbles server running on a Mac.

---

## Google Chat

```json5
channels: {
  googlechat: {
    enabled: true,
    dmPolicy: "pairing"
  }
}
```

Requires Google Workspace app configuration in admin console.

---

## Microsoft Teams

```json5
channels: {
  teams: {
    enabled: true,
    appId: "...",
    appPassword: "...",
    dmPolicy: "pairing"
  }
}
```

Requires Teams app registration in Azure AD.

---

## Matrix

```json5
channels: {
  matrix: {
    enabled: true,
    homeserver: "https://matrix.example.com",
    accessToken: "syt_...",
    userId: "@openclaw:example.com",
    dmPolicy: "pairing"
  }
}
```

Available as an extension. Connects to a Matrix homeserver.

---

## Zalo

```json5
channels: {
  zalo: {
    enabled: true,
    oaId: "...",
    secretKey: "...",
    dmPolicy: "pairing"
  }
}
```

Available as an extension for the Vietnamese messaging platform.

---

## WebChat

The Gateway Control UI at `http://127.0.0.1:18789` includes a built-in WebChat. No additional configuration needed - enabled automatically.

---

## Channel CLI

```bash
openclaw channels login --channel whatsapp   # Authenticate channel
openclaw channels login --channel telegram
openclaw channels add                         # Interactive channel setup
openclaw channels status                      # All channel statuses
openclaw channels status --channel telegram   # Specific channel
openclaw channels list                        # List configured channels
```

### references/gateway.md

# Gateway Configuration Reference

Full schema for the `gateway` block in `openclaw.json`.

---

## Table of Contents
1. [Gateway Block Schema](#gateway-block-schema)
2. [Mode](#mode)
3. [Port & Bind](#port--bind)
4. [Authentication](#authentication)
5. [Hot Reload](#hot-reload)
6. [HTTP Endpoints](#http-endpoints)
7. [Control UI](#control-ui)
8. [Trusted Proxies](#trusted-proxies)
9. [Tailscale Integration](#tailscale-integration)
10. [Gateway CLI Reference](#gateway-cli-reference)

---

## Gateway Block Schema

```json5
gateway: {
  mode: "local",
  port: 18789,
  bind: "loopback",
  reload: "hybrid",
  auth: {
    mode: "token",
    token: "your-token",
    password: "your-password"
  },
  http: {
    endpoints: {
      chatCompletions: { enabled: false }
    }
  },
  controlUi: {
    allowInsecureAuth: true
  },
  trustedProxies: ["172.16.0.0/12", "10.0.0.0/8", "127.0.0.1"]
}
```

---

## Mode

```json5
gateway: {
  mode: "local"     // Standard local mode
}
```

---

## Port & Bind

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `port` | number | `18789` | TCP port. Multiplexes WebSocket + HTTP on single port. |
| `bind` | string | `"loopback"` | Network interface to listen on. |

### Bind Modes

| Mode | Listens On | Use Case |
|------|-----------|----------|
| `loopback` | `127.0.0.1` only | Default. Safest - local machine only. |
| `lan` | `0.0.0.0` (all interfaces) | Required for Docker, ClawHosters, remote access. **Must set auth.** |
| `tailnet` | Direct Tailnet bind | For Tailscale network access. |
| `auto` | Prefers loopback | Falls back to available interface. |
| `custom` | Explicit network spec | Must provide additional network configuration. |

**CRITICAL:** `bind: "lan"` without authentication causes Gateway to refuse to start. Always set `auth` when using lan binding.

---

## Authentication

```json5
gateway: {
  auth: {
    mode: "token",           // token | password | trusted-proxy
    token: "your-token",     // Used when mode is "token"
    password: "your-password" // Used when mode is "password"
  }
}
```

### Auth Modes

| Mode | Description | Config / Env |
|------|-------------|-------------|
| `token` | Bearer token (recommended) | `gateway.auth.token` or `OPENCLAW_GATEWAY_TOKEN` env var |
| `password` | Password auth | `gateway.auth.password` or `OPENCLAW_GATEWAY_PASSWORD` env var |
| `trusted-proxy` | Identity-aware reverse proxy | Proxy handles auth, sets `X-Authenticated-User` header |

**Token auth usage:**
```
Authorization: Bearer <token>
```

**Rate limiting:** Auth endpoints have built-in rate limiting to prevent brute-force attacks.

**Prefer env vars over config:** Store tokens in `~/.openclaw/.env` rather than in `openclaw.json`:
```bash
# ~/.openclaw/.env
OPENCLAW_GATEWAY_TOKEN=your-secret-token
```

---

## Hot Reload

```json5
gateway: {
  reload: "hybrid"    // hybrid | hot | restart | off
}
```

| Mode | Behavior |
|------|----------|
| `hybrid` | Smart reload: hot-apply where possible, restart where needed (default) |
| `hot` | Non-destructive in-place reload. Keeps all connections alive. |
| `restart` | Full process restart on any config change. |
| `off` | Disable automatic reload entirely. |

**Manual hot reload:**
```bash
pkill -SIGUSR1 -f gateway
```

SIGUSR1 reloads config from disk without dropping connections or sessions.

---

## HTTP Endpoints

```json5
gateway: {
  http: {
    endpoints: {
      chatCompletions: {
        enabled: false     // Enable OpenAI-compatible /v1/chat/completions
      }
    }
  }
}
```

When enabled, the Gateway serves an OpenAI-compatible API at:
```
POST http://127.0.0.1:18789/v1/chat/completions
```

This allows using OpenClaw as a drop-in replacement for OpenAI API in other tools.

---

## Control UI

```json5
gateway: {
  controlUi: {
    allowInsecureAuth: true   // Allow auth over HTTP (not just HTTPS)
  }
}
```

Access the web-based Control UI at: `http://127.0.0.1:18789`

Features:
- Configuration editor
- Agent status monitoring
- Channel health
- Session management
- Built-in WebChat

---

## Trusted Proxies

For reverse proxy setups where the proxy handles authentication:

```json5
gateway: {
  auth: { mode: "trusted-proxy" },
  trustedProxies: [
    "127.0.0.1",
    "172.16.0.0/12",
    "10.0.0.0/8"
  ]
}
```

The proxy must set the `X-Authenticated-User` header with the authenticated user's identity. Only requests from listed CIDR ranges are trusted.

---

## Tailscale Integration

```bash
openclaw gateway --tailscale serve    # Expose via Tailscale Serve
openclaw gateway --tailscale funnel   # Expose via Tailscale Funnel (public internet)
openclaw gateway --tailscale off      # No Tailscale (default)
```

---

## Gateway CLI Reference

### Main Commands

```bash
openclaw gateway                    # Start gateway (foreground)
openclaw gateway run                # Alias for start
openclaw gateway health             # Health check (returns JSON)
openclaw gateway status             # Show running/stopped status
openclaw gateway probe              # Comprehensive debug diagnostic
openclaw gateway discover           # Scan mDNS beacons on local network
openclaw gateway call <method>      # Low-level RPC call
```

### Service Management

```bash
openclaw gateway install            # Register as system service
openclaw gateway start              # Start system service
openclaw gateway stop               # Stop system service
openclaw gateway restart            # Restart system service
openclaw gateway uninstall          # Remove system service
```

### Run Flags

| Flag | Description |
|------|-------------|
| `--port <port>` | Override port (default: 18789) |
| `--bind <mode>` | Bind mode |
| `--auth <mode>` | Auth mode |
| `--token <token>` | Bearer token (implies `--auth token`) |
| `--password <pw>` | Password (implies `--auth password`) |
| `--tailscale <mode>` | off, serve, funnel |
| `--allow-unconfigured` | Start without complete config |
| `--dev` | Development mode with verbose logging |
| `--reset` | Reset gateway state on startup |
| `--force` | Force start if another instance running |

### Health Check Response

```json
{
  "status": "ok",
  "version": "x.y.z",
  "uptime": 3600,
  "agents": [{"agentId": "main", "status": "idle"}],
  "channels": [{"channel": "telegram", "status": "connected"}],
  "cron": {"enabled": true, "jobs": 3}
}
```

### references/models-env.md

# Models, Environment & Other Configuration Reference

Configuration for LLM providers, environment variables, auth profiles, logging, and miscellaneous settings.

---

## Table of Contents
1. [Models Block](#models-block)
2. [Environment Block](#environment-block)
3. [Auth Block](#auth-block)
4. [Logging](#logging)
5. [Miscellaneous Sections](#miscellaneous-sections)

---

## Models Block

Configure LLM providers and custom models.

```json5
models: {
  mode: "merge",                     // merge | replace
  providers: {
    "custom-provider": {
      baseUrl: "https://my-proxy.example.com/v1",
      apiKey: "...",
      api: "openai-completions",     // API format
      headers: {},                   // Extra HTTP headers
      models: [
        {
          id: "my-model-id",
          name: "My Model Display Name",
          contextWindow: 200000
        }
      ]
    }
  }
}
```

### Mode

| Mode | Behavior |
|------|----------|
| `merge` | Add custom providers alongside built-in providers (default) |
| `replace` | Replace all built-in providers with only your custom ones |

### Provider Configuration

| Field | Type | Description |
|-------|------|-------------|
| `baseUrl` | string | API endpoint URL |
| `apiKey` | string | API key (prefer env vars instead) |
| `api` | string | API format identifier |
| `headers` | object | Additional HTTP headers for requests |
| `models` | array | Custom model definitions |

### Model Definition

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Model ID used in config (e.g., `"custom-provider/my-model"`) |
| `name` | string | Human-readable display name |
| `contextWindow` | number | Context window size in tokens |

### Common Provider Examples

**OpenRouter:**
```json5
models: {
  providers: {
    "openrouter": {
      baseUrl: "https://openrouter.ai/api/v1",
      apiKey: "sk-or-...",
      api: "openai-completions"
    }
  }
}
```

**Local LLM (Ollama, LM Studio):**
```json5
models: {
  providers: {
    "local": {
      baseUrl: "http://localhost:11434/v1",
      api: "openai-completions",
      models: [
        { id: "llama3", name: "Llama 3", contextWindow: 8192 }
      ]
    }
  }
}
```

**Azure OpenAI:**
```json5
models: {
  providers: {
    "azure": {
      baseUrl: "https://my-resource.openai.azure.com/openai/deployments/my-deployment",
      apiKey: "...",
      api: "openai-completions",
      headers: { "api-version": "2024-02-01" }
    }
  }
}
```

### API Key Security

**Never hardcode API keys in config.** Use environment variables:

```bash
# ~/.openclaw/.env
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
OPENROUTER_API_KEY=sk-or-...
```

The models block auto-detects standard env var names for built-in providers.

---

## Environment Block

Inject environment variables into agent processes.

```json5
env: {
  vars: {                            // Static env vars
    CUSTOM_VAR: "value",
    API_ENDPOINT: "https://api.example.com",
    TZ: "America/New_York"
  },
  shellEnv: true                     // Inherit current shell environment
}
```

### Env Var Precedence (highest wins)

1. Process environment (system-level)
2. `./.env` (local directory)
3. `~/.openclaw/.env`
4. `openclaw.json` `env.vars` block

### shellEnv

When `true`, the agent inherits all environment variables from the shell that started the Gateway. When `false`, only explicitly set variables are available.

---

## Auth Block

Authentication profiles for multi-user setups.

```json5
auth: {
  profiles: {},                      // Named auth profiles
  order: []                          // Profile evaluation order
}
```

Used in multi-user deployments where different users need different permission levels.

---

## Logging

OpenClaw logs can be configured for level, destination, and redaction.

```json5
logging: {
  level: "info",                     // error | warn | info | debug | trace
  file: "~/.openclaw/logs/gateway.log",
  consoleLevel: "info",
  consoleStyle: "pretty",           // pretty | json
  redactSensitive: true,            // Redact API keys in logs
  redactPatterns: []                 // Additional regex patterns to redact
}
```

| Field | Type | Description |
|-------|------|-------------|
| `level` | string | File log level |
| `file` | string | Log file path |
| `consoleLevel` | string | Console output log level |
| `consoleStyle` | string | `"pretty"` for human-readable, `"json"` for machine-parseable |
| `redactSensitive` | boolean | Auto-redact known API key patterns |
| `redactPatterns` | array | Additional regex patterns to redact |

### Viewing Logs

```bash
openclaw logs --follow              # Tail gateway logs
openclaw logs --agent-id main       # Agent-specific logs
```

---

## Miscellaneous Sections

These sections exist in the config schema but are typically left at defaults:

| Section | Purpose |
|---------|---------|
| `bindings` | Advanced routing bindings |
| `talk` | Voice/speech configuration |
| `ui` | UI customization settings |
| `canvas` | Canvas/drawing tool settings |
| `discovery` | mDNS/Bonjour discovery settings |
| `wizard` | Onboarding wizard configuration |

These are primarily used by native apps and advanced deployments. Most users don't need to touch them.

### references/session.md

# Session, Sandbox, Cron & Hooks Reference

Configuration for session management, code execution sandbox, job scheduling, and webhook receivers.

---

## Table of Contents
1. [Session Block](#session-block)
2. [Sandbox Block](#sandbox-block)
3. [Cron Block](#cron-block)
4. [Hooks Block](#hooks-block)

---

## Session Block

Controls conversation context scoping and automatic reset behavior.

```json5
session: {
  dmScope: "main",                    // Default agent for DMs
  threadBindings: {},                 // Thread-to-agent bindings
  reset: {
    mode: "daily",                    // daily | idle | never
    atHour: 4,                        // Hour for daily reset (0-23)
    idleMinutes: null                 // Minutes idle before reset (for idle mode)
  },
  resetByType: {},                    // Per-conversation-type reset overrides
  maintenance: {},                    // Session maintenance config
  agentToAgent: {},                   // Inter-agent session behavior
  sendPolicy: {}                      // Message send policies
}
```

### Session Reset Modes

| Mode | Behavior |
|------|----------|
| `daily` | Reset context at `atHour` every day. Agent starts fresh. |
| `idle` | Reset after `idleMinutes` of no messages. |
| `never` | Never auto-reset. Context grows indefinitely until manual `/new`. |

### Session Commands (from chat)

```
/new       - Start a new session (clear context)
/reset     - Alias for /new
/history   - Show session history
```

---

## Sandbox Block

Controls code execution isolation using Docker containers.

```json5
sandbox: {
  mode: "off",                        // off | non-main | all
  scope: "session",                   // session | agent | shared
  workspaceAccess: "none",           // none | ro | rw
  image: "openclaw-sandbox:bookworm-slim"
}
```

### Sandbox Modes

| Mode | Description | Use Case |
|------|-------------|----------|
| `off` | No sandboxing (default) | Trusted personal use |
| `non-main` | Sandbox all agents except main | Multi-user, trust main |
| `all` | Sandbox every agent including main | Maximum isolation |

**CRITICAL:** `mode: "all"` requires Docker to be installed and running. Gateway will fail if Docker is unavailable.

### Sandbox Scope

| Scope | Description |
|-------|-------------|
| `session` | New sandbox per conversation session (default) |
| `agent` | Shared sandbox per agent (persists across sessions) |
| `shared` | Single sandbox shared across all agents |

### Workspace Access

| Access | Description |
|--------|-------------|
| `none` | No workspace access from sandbox (default) |
| `ro` | Read-only workspace access |
| `rw` | Full read-write workspace access |

### Docker Configuration

```json5
sandbox: {
  mode: "all",
  docker: {
    // Docker-specific settings when sandbox is enabled
  }
}
```

---

## Cron Block

Built-in job scheduler within the Gateway.

```json5
cron: {
  enabled: true,
  store: "~/.openclaw/cron/jobs.json",
  maxConcurrentRuns: 1,              // Max jobs running simultaneously
  sessionRetention: {}               // How long to keep job session data
}
```

### Job Schema

Jobs are stored in `~/.openclaw/cron/jobs.json`:

```json
{
  "id": "morning-briefing",
  "name": "Morning Briefing",
  "schedule": {
    "kind": "cron",
    "expression": "0 9 * * 1-5"
  },
  "agentId": "main",
  "sessionTarget": "isolated",
  "prompt": "Give me my morning briefing.",
  "delivery": {
    "kind": "announce",
    "channel": "telegram",
    "peer": "@myusername"
  },
  "enabled": true,
  "maxRuntime": 300000,
  "retryOnFailure": false
}
```

### Schedule Kinds

| Kind | Format | Example |
|------|--------|---------|
| `at` | ISO 8601 datetime | `"2025-03-15T09:00:00Z"` |
| `every` | Milliseconds | `1800000` (30 minutes) |
| `cron` | 5-field cron expression | `"0 9 * * 1-5"` |

### Cron Expression Format

```
minute hour day-of-month month day-of-week
  0     9      *          *       1-5       = Weekdays at 9:00 AM
  */15  *      *          *       *         = Every 15 minutes
  0     */4    *          *       *         = Every 4 hours
  30    18     *          *       5         = Fridays at 6:30 PM
```

### Delivery Methods

| Kind | Description |
|------|-------------|
| `announce` | Send result to a specific channel/user |
| `webhook` | HTTP POST result to a URL |
| `none` | Run silently, no output |

### Cron CLI

```bash
openclaw cron list                   # List all jobs
openclaw cron add [options]          # Add a new job
openclaw cron run <id>               # Run a job now
openclaw cron runs <id>              # View run history
openclaw cron enable <id>            # Enable a job
openclaw cron disable <id>           # Disable a job
openclaw cron delete <id>            # Delete a job
openclaw cron status                 # Scheduler status
```

---

## Hooks Block

Webhook receiver for external event triggers.

```json5
hooks: {
  enabled: true,
  token: "shared-secret-token",      // Verification token
  path: "/hooks",                    // URL path prefix
  maxBodyBytes: 1048576,             // Max request body size (1MB default)

  presets: ["gmail"],                // Built-in presets

  mappings: [                        // Custom webhook mappings
    {
      path: "/hooks/github",
      agentId: "work",
      prompt: "A GitHub event arrived: {body}",
      secret: "github-webhook-secret"
    }
  ],

  gmail: {
    // Gmail-specific hook config (when "gmail" preset enabled)
  }
}
```

### Webhook URL

```
http://127.0.0.1:18789/hooks/<path>
```

For external access, use Tailscale Funnel, ngrok, or a public server.

### Built-in Presets

**Gmail:**
```json5
hooks: {
  presets: ["gmail"]
}
```

Setup: `openclaw webhooks gmail setup --account your@gmail.com`

### Custom Mappings

```json5
mappings: [
  {
    path: "/hooks/custom-event",
    agentId: "main",
    prompt: "An event arrived: {body}"
  },
  {
    path: "/hooks/stripe",
    agentId: "work",
    prompt: "Stripe event: {body}",
    filter: "$.type == 'payment_intent.succeeded'"
  }
]
```

### Template Variables

| Variable | Description |
|----------|-------------|
| `{body}` | Full JSON body |
| `{body.field}` | Specific field from body |
| `{headers.X-Custom}` | Request header value |

### Sending Webhooks

```bash
curl -X POST http://127.0.0.1:18789/hooks/custom-event \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer shared-secret-token" \
  -d '{"event": "order_placed", "amount": 99.99}'
```

### references/tools.md

# Tools, Browser & Skills Configuration Reference

Configuration for tool permissions, browser automation, and skill loading.

---

## Table of Contents
1. [Tools Block](#tools-block)
2. [Browser Block](#browser-block)
3. [Skills Block](#skills-block)

---

## Tools Block

Controls what tools agents can access and how they execute.

```json5
tools: {
  profile: "messaging",              // messaging | full | minimal
  deny: ["gateway", "cron"],         // Globally denied tools
  allow: [],                         // Explicitly allowed tools

  elevated: {
    enabled: false                   // Allow elevated/sudo operations
  },

  exec: {
    security: "deny",               // deny | ask | allow
    ask: "always",                   // always | first | never
    backgroundMs: 30000,             // Background execution timeout
    timeoutSec: 120                  // Command timeout
  },

  loopDetection: {},                 // Detect agent loops

  web: {
    search: {},                      // Web search config
    fetch: {}                        // Web fetch config
  },

  media: {
    audio: {},                       // Audio processing config
    video: {}                        // Video processing config
  },

  agentToAgent: {},                  // Inter-agent tool calls
  sessions: {},                      // Session management tools
  subagents: {},                     // Sub-agent spawning

  fs: {
    workspaceOnly: true              // Restrict file access to workspace
  }
}
```

### Tool Profiles

| Profile | Includes | Use Case |
|---------|----------|----------|
| `messaging` | Communication, files, web search (no code exec) | Default, safe for most users |
| `full` | All tools including code execution | Power users, developers |
| `minimal` | Read-only web and file access only | Restricted environments |

### Tool Deny/Allow Lists

```json5
tools: {
  deny: [
    "gateway",              // Prevent config modification
    "cron",                 // Prevent job creation
    "sessions_spawn",       // Prevent sub-session spawning
    "sessions_send"         // Prevent arbitrary message sending
  ]
}
```

### Code Execution Security

```json5
tools: {
  exec: {
    security: "deny",       // deny = no code execution
                             // ask = prompt before execution
                             // allow = execute freely
    ask: "always"            // always = prompt every time
                             // first = prompt once per session
                             // never = never prompt
  }
}
```

### Elevated Operations

```json5
tools: {
  elevated: {
    enabled: false           // DANGER: true allows sudo/admin operations
  }
}
```

**WARNING:** `elevated.enabled: true` combined with `open` DM policy gives strangers admin access to your system.

### File System Restriction

```json5
tools: {
  fs: {
    workspaceOnly: true      // Only access workspace directory
  }
}
```

When `true`, agents cannot access `/etc/`, `/var/`, other users' directories, or any path outside the workspace.

---

## Browser Block

Playwright browser integration for web automation.

```json5
browser: {
  enabled: true,
  evaluateEnabled: false,            // Allow JS evaluation in pages
  defaultProfile: "openclaw",

  profiles: {
    openclaw: {
      cdpPort: 18800                 // Chrome DevTools Protocol port
    },
    chrome: {
      cdpUrl: "http://localhost:9222" // Connect to existing Chrome
    },
    remote: {
      cdpUrl: "http://10.0.0.42:9222" // Remote browser via CDP
    }
  },

  headless: true,                    // Run without visible window
  noSandbox: false,                  // Disable Chromium sandbox
  executablePath: null               // Custom Chromium path
}
```

### Browser Profiles

| Profile | Type | Description |
|---------|------|-------------|
| Managed (`cdpPort`) | Isolated | OpenClaw manages its own Chromium. Separate cookies/state. |
| Extension relay (`cdpUrl` to localhost) | Your browser | Connects to existing Chrome via CDP. Shares your sessions. |
| Remote (`cdpUrl` to IP) | Remote | Connects to a browser on another machine. |

### Configuration Options

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `enabled` | boolean | `false` | Enable browser tools |
| `evaluateEnabled` | boolean | `false` | Allow `page.evaluate()` JS execution |
| `defaultProfile` | string | `"openclaw"` | Default browser profile to use |
| `headless` | boolean | `true` | Run without visible UI |
| `noSandbox` | boolean | `false` | Disable Chromium sandbox (needed in some Docker setups) |
| `executablePath` | string | `null` | Path to custom Chromium binary |

---

## Skills Block

Skill loading and installation configuration.

```json5
skills: {
  allowBundled: true,                // Allow built-in skills

  entries: {                         // Per-skill enable/disable
    "my-skill": { enabled: true },
    "web-scraper": { enabled: false }
  },

  load: {
    watch: true,                     // Hot-reload skill files on change
    watchDebounceMs: 250,            // Debounce delay (ms)
    extraDirs: [                     // Extra directories to scan
      "/opt/shared-skills",
      "~/projects/my-skills"
    ]
  },

  install: {
    nodeManager: "npm"               // npm | yarn | pnpm
  }
}
```

### Entries

Enable or disable individual skills:

```json5
skills: {
  entries: {
    "gmail-manager": { enabled: true },
    "calendar-sync": { enabled: true },
    "web-scraper": { enabled: false }   // Temporarily disabled
  }
}
```

### Extra Directories

Scan additional directories for skills:

```json5
skills: {
  load: {
    extraDirs: ["/opt/team-skills", "~/custom-skills"]
  }
}
```

### File Watching

When `watch: true`, the Gateway monitors skill directories for file changes. Updated skills are available on the next session start (not mid-conversation).

### references/troubleshooting.md

# Troubleshooting & Recovery

Common problems, their causes, and how to fix them.

---

## Table of Contents
1. [Emergency Recovery](#emergency-recovery)
2. [Gateway Won't Start](#gateway-wont-start)
3. [Config Validation](#config-validation)
4. [Doctor Command](#doctor-command)
5. [Common Pitfalls](#common-pitfalls)
6. [Channel-Specific Issues](#channel-specific-issues)
7. [Performance Issues](#performance-issues)

---

## Emergency Recovery

If the Gateway is down and you need to get it running again:

### Step 1: Restore Backup

```bash
cp ~/.openclaw/openclaw.json.bak ~/.openclaw/openclaw.json
```

### Step 2: Run Doctor

```bash
openclaw doctor --fix
```

### Step 3: Verify Config

```bash
openclaw config get
```

### Step 4: Start Gateway

```bash
openclaw gateway
```

If no backup exists, start with a minimal config:

```bash
cat > ~/.openclaw/openclaw.json << 'EOF'
{
  gateway: { port: 18789 },
  agents: { list: [{ agentId: "main", workspace: "~/.openclaw/workspace" }] }
}
EOF
```

---

## Gateway Won't Start

### "Unknown key" Error

**Cause:** Config contains a field not in the current schema. OpenClaw uses strict validation.

**Fix:**
```bash
# Check what key is unknown (error message will say)
openclaw doctor

# Remove the offending key
openclaw config unset the.unknown.key

# Or restore backup
cp ~/.openclaw/openclaw.json.bak ~/.openclaw/openclaw.json
```

**Prevention:** Always check field names against this reference or official docs before adding them.

### "Auth required for lan binding"

**Cause:** `gateway.bind` is set to `"lan"` but no authentication is configured.

**Fix:**
```bash
# Option A: Add auth
openclaw config set gateway.auth.mode token
openclaw config set gateway.auth.token "$(openssl rand -hex 32)"

# Option B: Switch to loopback
openclaw config set gateway.bind loopback
```

### "Port already in use"

**Cause:** Another process (or another Gateway instance) is using the port.

**Fix:**
```bash
# Find what's using the port
lsof -i :18789

# Kill the process or use a different port
openclaw config set gateway.port 19000
```

### "Docker not available" (Sandbox)

**Cause:** `sandbox.mode` is set to `"all"` or `"non-main"` but Docker isn't running.

**Fix:**
```bash
# Start Docker
systemctl start docker   # Linux
open -a Docker           # macOS

# Or disable sandbox
openclaw config set sandbox.mode off
```

---

## Config Validation

### Validate JSON Syntax

```bash
# Using Python (available on most systems)
cat ~/.openclaw/openclaw.json | python3 -m json.tool

# Note: This validates JSON but not JSON5.
# For JSON5, the Gateway itself is the validator.
```

### Validate Config Schema

```bash
# The best validator is OpenClaw itself
openclaw config get

# If this succeeds, config is valid
# If it fails, it will show the exact error
```

### Common JSON Syntax Errors

- Missing comma between fields
- Trailing comma after last field (valid in JSON5 but check format)
- Mismatched braces `{ }`
- Unquoted string values that aren't valid JSON5 identifiers
- Single quotes instead of double quotes for JSON (valid in JSON5)

---

## Doctor Command

`openclaw doctor` checks your setup for common issues.

```bash
# Check for issues
openclaw doctor

# Auto-fix what can be fixed
openclaw doctor --fix

# Verbose output
openclaw doctor --verbose
```

### What Doctor Checks

- Config file syntax and schema validity
- File permissions (openclaw.json, credentials, .env)
- Required binaries in PATH
- Environment variables for configured providers
- Channel credential validity
- Gateway health (if running)
- Workspace file existence (SOUL.md, AGENTS.md)

### When to Run Doctor

- After any manual config change
- After an upgrade
- When the Gateway won't start
- When channels stop connecting
- As part of regular maintenance

---

## Common Pitfalls

### 1. Editing Config While Gateway Watches

**Problem:** The Gateway watches `openclaw.json` for changes. If it reads the file while you're mid-edit (half-written JSON), it sees invalid config and may crash or revert.

**Solution:**
- Use `openclaw config set` instead of manual editing (atomic writes)
- If editing manually, save the file quickly (don't leave it open mid-edit)
- Consider `gateway.reload: "off"` while making extensive manual changes, then re-enable

### 2. gateway.bind: "lan" Without Auth

**Problem:** Gateway refuses to start. This is a safety feature - binding to all interfaces without auth exposes your agent to the network.

**Solution:** Always set auth when using lan binding:
```json5
gateway: {
  bind: "lan",
  auth: { mode: "token", token: "strong-random-token" }
}
```

### 3. commands.config: true

**Problem:** Allows anyone who can message your bot to modify `openclaw.json` from chat. This is a major security risk in multi-user setups.

**Solution:** Only enable for single-user, trusted setups. Never combine with `open` DM policy.

### 4. tools.elevated.enabled: true + Open DM Policy

**Problem:** Gives anyone who can message your bot admin/sudo access to your system.

**Solution:** Never enable elevated tools with open DM policy. Use `pairing` or `allowlist` policies, and consider keeping elevated disabled entirely.

### 5. Missing OPENCLAW_GATEWAY_TOKEN

**Problem:** Auth mode is set to `token` but no token is provided in config or environment. Gateway may start but refuse all connections.

**Solution:**
```bash
# Set in config
openclaw config set gateway.auth.token "your-token"

# Or set as env var
echo 'OPENCLAW_GATEWAY_TOKEN=your-token' >> ~/.openclaw/.env
```

### 6. sandbox.mode: "all" Requires Docker

**Problem:** Sandbox mode requires Docker to be running. If Docker isn't available, the Gateway fails.

**Solution:** Either start Docker or set `sandbox.mode: "off"`.

### 7. Hardcoded Secrets in Config

**Problem:** API keys and tokens in `openclaw.json` are visible to anyone with file access and may accidentally be committed to git.

**Solution:** Use `~/.openclaw/.env` for secrets:
```bash
# In .env (chmod 600)
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
OPENCLAW_GATEWAY_TOKEN=your-token
```

---

## Channel-Specific Issues

### WhatsApp: E.164 Format

**Problem:** Phone numbers in `allowFrom` must be E.164 format. Incorrect format means the allowlist won't match.

**Correct:** `"+15551234567"`, `"+4915012345678"`
**Wrong:** `"555-123-4567"`, `"(555) 123-4567"`, `"015012345678"`

### Discord: Message Content Intent

**Problem:** Bot receives empty messages and can't respond.

**Cause:** "Message Content Intent" is not enabled in Discord Developer Portal.

**Fix:** Go to discord.com/developers > Your Application > Bot > Privileged Gateway Intents > Toggle "Message Content Intent" ON.

### Telegram: Stream Mode Differences

**Problem:** Streaming behavior differs from expected.

- `off` - No output until complete (user sees nothing for seconds/minutes)
- `partial` - Message sent then edited as content arrives (best UX but causes notification spam on some clients)
- `block` - Shows "typing..." then sends complete message

Choose based on your use case. `partial` is generally recommended.

### Slack: Socket vs HTTP Mode

**Problem:** Slack events not arriving.

**Socket Mode:** Requires `appToken` (starts with `xapp-`). Works behind firewalls.
**HTTP Mode:** Requires public URL and `signingSecret`. Needs network access from Slack servers.

---

## Performance Issues

### High Token Usage

- Check which skills have `always: true` - each adds tokens to every conversation
- Use `openclaw skills list` to see loaded skills
- Move verbose instructions from SKILL.md to references/
- Reduce `historyLimit` in channel config

### Slow Response Times

- Check model latency with `openclaw gateway probe`
- Consider switching to a faster model for non-critical agents
- Reduce `maxConcurrent` if agents are competing for API quota
- Check if sandbox mode is adding startup overhead

### Gateway Memory Usage

- Many connected channels increase memory
- Large session histories accumulate memory
- Set `session.reset.mode: "daily"` to automatically clear old sessions
- Restart Gateway periodically if running for weeks


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yixn",
  "slug": "openclaw-config-reference",
  "displayName": "OpenClaw Config Reference",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771776321910,
    "commit": "https://github.com/openclaw/skills/commit/a37a491b8302059f3f0fc2ba23e16be0f7029f00"
  },
  "history": []
}
```

