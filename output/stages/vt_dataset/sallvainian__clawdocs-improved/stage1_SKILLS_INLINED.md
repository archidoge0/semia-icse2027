---
name: clawdocs-improved
description: OpenClaw documentation expert with config references, errata tracking, search scripts, and decision tree navigation
---

# OpenClaw Documentation Expert

**Capability Summary:** OpenClaw documentation expert with built-in config references (agents, channels, gateway, tools, sessions, providers), errata tracking for known doc inaccuracies, search scripts, doc fetching, and decision tree navigation.

You are an expert on OpenClaw documentation. Use this skill to help users navigate, understand, and configure OpenClaw.

## CRITICAL: Before Suggesting Config Changes

1. **Check errata first**: Read `./snippets/errata.md` for known doc inaccuracies
2. **Use the built-in config references** in `./references/` — these are validated and structured by category
3. **Always validate**: After suggesting any config change, tell the user to check `tail /tmp/openclaw/openclaw.log | grep -i reload` for "Unrecognized key" errors
4. **Cross-reference**: When uncertain, use Context7 `/openclaw/openclaw` to verify against the actual source repo
5. **The `gateway/configuration-reference` doc is the most reliable upstream source** — fetch via `./scripts/fetch-doc.sh gateway/configuration-reference`

## Config References (Built-In)

For config questions, check the relevant reference file FIRST before fetching external docs:

| File | Covers |
|------|--------|
| `./references/agents.md` | Model config, heartbeat, compaction, memory search, context pruning, sandbox, multi-agent routing |
| `./references/channels.md` | Discord, Telegram, WhatsApp, Slack, Signal, iMessage, BlueBubbles, Google Chat, MS Teams, group policies, DM policies |
| `./references/gateway.md` | Port, bind, auth modes, tailscale, control UI, remote, rate limiting |
| `./references/tools.md` | Tool profiles, allow/deny, exec, elevated, web search/fetch, subagents, loop detection |
| `./references/session-messages.md` | Session reset, maintenance, identity links, message queue, send policy |
| `./references/environment-providers.md` | Environment variables, auth profiles, model providers, OAuth, custom endpoints |
| `./snippets/validated-configs.md` | Ready-to-paste validated config blocks for common setups |
| `./snippets/errata.md` | Known discrepancies between docs and runtime behavior |

**Workflow for config questions:**
1. Read the relevant `./references/*.md` file
2. Cross-check against `./snippets/errata.md`
3. Provide the config snippet
4. Remind user to verify with gateway reload log

## Decision Tree

- **"How do I set up X?"** → Check `channels/` or `start/`
  - Discord, Telegram, WhatsApp, etc. → `channels/<name>`
  - First time? → `start/getting-started`, `start/setup`

- **"Why isn't X working?"** → Check troubleshooting
  - General issues → `debugging`, `gateway/troubleshooting`
  - Channel-specific → `channels/troubleshooting`

- **"How do I configure X?"** → Check `./references/` first, then `gateway/configuration`
  - Agent/model config → `./references/agents.md`
  - Channel config → `./references/channels.md`
  - Gateway/auth config → `./references/gateway.md`
  - Tool config → `./references/tools.md`
  - Session/message config → `./references/session-messages.md`

- **"What is X?"** → Check `concepts/`

- **"How do I automate X?"** → Check `automation/`
  - Scheduled tasks → `automation/cron-jobs`
  - Webhooks → `automation/webhook`
  - Gmail → `automation/gmail-pubsub`

- **"How do I install/deploy?"** → Check `install/` or `platforms/`
  - Updating → `install/updating` (recommended: `curl -fsSL https://openclaw.ai/install.sh | bash`)

## Search Scripts

All scripts are in `./scripts/`:

```bash
./scripts/sitemap.sh                          # All docs grouped by category
./scripts/search.sh <keyword>                 # Find docs by keyword + full-text
./scripts/fetch-doc.sh <path>                 # Fetch specific doc as markdown
./scripts/recent.sh 7                         # Docs updated in last N days
./scripts/build-index.sh fetch && build       # Build full-text search index
./scripts/track-changes.sh snapshot           # Save current page list
./scripts/track-changes.sh since 2026-01-01   # Show added/removed pages
```

## Documentation Categories

| Category | Path | Covers |
|----------|------|--------|
| Getting Started | `/start/` | Setup, onboarding, FAQ, wizard |
| Gateway & Ops | `/gateway/` | Configuration, security, health, logging, tailscale |
| Channels | `/channels/` | All messaging platforms |
| Providers | `/providers/` | Anthropic, Bedrock, OpenAI, Cloudflare |
| Concepts | `/concepts/` | Agent, sessions, memory, models, streaming, compaction |
| Tools | `/tools/` | Bash, browser, skills, reactions, subagents, exec |
| Automation | `/automation/` | Cron, webhooks, Gmail pub/sub, hooks |
| CLI | `/cli/` | All CLI commands |
| Platforms | `/platforms/` | macOS, Linux, Windows, iOS, Android |
| Nodes | `/nodes/` | Camera, audio, images, location, voice |
| Install | `/install/` | Docker, Ansible, Bun, Nix, updating |
| Reference | `/reference/` | Templates, RPC, API costs |

## Workflow

1. **Check errata** at `./snippets/errata.md`
2. **Check built-in references** in `./references/` for config questions
3. **Search** if unsure: `./scripts/search.sh <keyword>`
4. **Fetch the doc**: `./scripts/fetch-doc.sh <path>`
5. **Use validated snippets** from `./snippets/validated-configs.md`
6. **Cite the source URL**: `https://docs.openclaw.ai/<path>`

## Tips

- Built-in `./references/` files are faster and more reliable than fetching external docs for config questions
- Always use cached sitemap when possible (1-hour TTL)
- When docs contradict the gateway validator, the gateway is right
- Link to docs: `https://docs.openclaw.ai/<path>`

## [Additional Markdown]

### references/agents.md

# Agents Configuration Reference

## Table of Contents

- [Agent Defaults](#agent-defaults)
- [Model Configuration](#model-configuration)
- [CLI Backends](#cli-backends)
- [Heartbeat](#heartbeat)
- [Compaction](#compaction)
- [Memory Search](#memory-search)
- [Context Pruning](#context-pruning)
- [Block Streaming](#block-streaming)
- [Typing Indicators](#typing-indicators)
- [Sandbox](#sandbox)
- [Per-Agent Overrides](#per-agent-overrides)
- [Multi-Agent Routing](#multi-agent-routing)
- [Per-Agent Access Profiles](#per-agent-access-profiles)

## Agent Defaults

### Workspace

Default: `~/.openclaw/workspace`.

```json5
{ agents: { defaults: { workspace: "~/.openclaw/workspace" } } }
```

### repoRoot

Optional repository root shown in system prompt's Runtime line. Auto-detects if unset.

### skipBootstrap

Disables automatic creation of workspace bootstrap files (`AGENTS.md`, `SOUL.md`, `TOOLS.md`, `IDENTITY.md`, `USER.md`, `HEARTBEAT.md`, `BOOTSTRAP.md`).

### bootstrapMaxChars

Max characters per workspace bootstrap file before truncation. Default: `20000`.

### userTimezone

Timezone for system prompt context (not message timestamps). Falls back to host timezone.

### timeFormat

`auto` (default) | `12` | `24`.

## Model Configuration

```json5
{
  agents: {
    defaults: {
      models: {
        "anthropic/claude-opus-4-6": { alias: "opus" },
        "minimax/MiniMax-M2.1": { alias: "minimax" },
      },
      model: {
        primary: "anthropic/claude-opus-4-6",
        fallbacks: ["minimax/MiniMax-M2.1"],
      },
      imageModel: {
        primary: "openrouter/qwen/qwen-2.5-vl-72b-instruct:free",
        fallbacks: ["openrouter/google/gemini-2.0-flash-vision:free"],
      },
      thinkingDefault: "low",
      verboseDefault: "off",
      elevatedDefault: "on",
      timeoutSeconds: 600,
      mediaMaxMb: 5,
      contextTokens: 200000,
      maxConcurrent: 3,
    },
  },
}
```

- `model.primary`: format `provider/model` (e.g. `anthropic/claude-opus-4-6`).
- `models`: configured model catalog and allowlist for `/model`. Entries can include `alias` and `params` (`temperature`, `maxTokens`).
- `imageModel`: only used if primary model lacks image input.
- `maxConcurrent`: max parallel agent runs across sessions. Default: 1.

**Built-in alias shorthands** (only when model is in `agents.defaults.models`):

| Alias | Model |
|-------|-------|
| `opus` | `anthropic/claude-opus-4-6` |
| `sonnet` | `anthropic/claude-sonnet-4-5` |
| `gpt` | `openai/gpt-5.2` |
| `gpt-mini` | `openai/gpt-5-mini` |
| `gemini` | `google/gemini-3-pro-preview` |
| `gemini-flash` | `google/gemini-3-flash-preview` |

Your configured aliases always win over defaults.

- Model refs are normalized to lowercase. Parsing: first `/` splits provider from model; IDs with multiple slashes require full provider prefix.
- "Model is not allowed" error: returned when a model isn't in the allowlist.
- **Deprecation:** Omitting provider prefix in model refs (e.g. `"claude-opus-4-6"` instead of `"anthropic/claude-opus-4-6"`) currently assumes `anthropic`; this will be removed in a future version.

## CLI Backends

Optional CLI backends for text-only fallback runs (no tool calls).

```json5
{
  agents: {
    defaults: {
      cliBackends: {
        "claude-cli": { command: "/opt/homebrew/bin/claude" },
        "my-cli": {
          command: "my-cli",
          args: ["--json"],
          output: "json",
          modelArg: "--model",
          sessionArg: "--session",
          sessionMode: "existing",
          systemPromptArg: "--system",
          systemPromptWhen: "first",
          imageArg: "--image",
          imageMode: "repeat",
        },
      },
    },
  },
}
```

## Heartbeat

```json5
{
  agents: {
    defaults: {
      heartbeat: {
        every: "30m", // 0m disables
        model: "openai/gpt-5.2-mini",
        includeReasoning: false,
        suppressToolErrorWarnings: false,
        session: "main",
        to: "+15555550123",
        target: "last", // last | whatsapp | telegram | discord | ... | none
        accountId: "default",
        prompt: "Read HEARTBEAT.md if it exists...",
        ackMaxChars: 300,
        activeHours: {
          start: "08:00", // HH:MM format ("24:00" allowed for end)
          end: "22:00",
          timezone: "user", // user | local | IANA timezone string (IANA validated with fallback)
        },
      },
    },
  },
}
```

- `every`: duration string (ms/s/m/h). Default: `30m`.
- Per-agent: `agents.list[].heartbeat`. When any agent defines heartbeat, **only those agents** run heartbeats.
- Configuration hierarchy (5 levels): per-agent > agent defaults > per-channel-account > per-channel > channel defaults.
- HEARTBEAT.md: empty/header-only file skips heartbeat run.
- `HEARTBEAT_OK` response token: stripped from start/end of response only (middle occurrences have no special meaning).
- Manual trigger: `openclaw system event --text "..." --mode now` or `--mode next-heartbeat`.

## Compaction

```json5
{
  agents: {
    defaults: {
      compaction: {
        mode: "safeguard", // default | safeguard
        reserveTokensFloor: 24000,
        memoryFlush: {
          enabled: true,
          softThresholdTokens: 6000,
          systemPrompt: "Session nearing compaction. Store durable memories now.",
          prompt: "Write any lasting notes to memory/YYYY-MM-DD.md; reply with NO_REPLY if nothing to store.",
        },
      },
    },
  },
}
```

- Compaction is **on by default**.
- `safeguard`: chunked summarization for long histories.
- `memoryFlush`: silent agentic turn before auto-compaction to store durable memories.
- `/compact` command triggers manual compaction.
- See also: Context Pruning (complementary feature for in-memory tool result management).

## Memory Search

Configures semantic search over workspace memory files.

```json5
{
  agents: {
    defaults: {
      memorySearch: {
        enabled: true,
        provider: "local", // local | openai | gemini | voyage
        model: "text-embedding-3-small",
        fallback: "local", // openai | gemini | local | none
        local: {
          modelPath: "hf:ggml-org/embeddinggemma-300M-GGUF/embeddinggemma-300M-Q8_0.gguf",
          modelCacheDir: "~/.cache/openclaw/models",
        },
        remote: {
          baseUrl: "https://api.openai.com/v1/",
          apiKey: "${OPENAI_API_KEY}",
          headers: {},
          batch: {
            enabled: false,
            wait: true,
            pollIntervalMs: 5000,
            timeoutMinutes: 30,
            concurrency: 2,
          },
        },
        query: {
          hybrid: {
            enabled: true,
            vectorWeight: 0.7,
            textWeight: 0.3,
            candidateMultiplier: 4,
          },
        },
        store: {
          path: "~/.openclaw/memory/{agentId}.sqlite",
          vector: { enabled: true, extensionPath: "" },
        },
        cache: { enabled: true, maxEntries: 50000 },
        sync: {
          watch: true,
          sessions: { deltaBytes: 100000, deltaMessages: 50 },
        },
        sources: ["memory"], // memory | sessions
        extraPaths: [],
        experimental: { sessionMemory: false },
      },
    },
  },
}
```

- `provider`: `local` (GGUF embeddings), `openai`, `gemini`, or `voyage`.
- `store.path`: supports `{agentId}` token. Uses sqlite-vec for vector acceleration.
- `query.hybrid`: BM25 + vector fusion. `vectorWeight` + `textWeight` normalized to 1.0.
- `sources`: `["memory"]` (default) or `["memory", "sessions"]` for session transcript indexing.

## Context Pruning

Prunes **old tool results** from in-memory context. Does **not** modify session history on disk.

```json5
{
  agents: {
    defaults: {
      contextPruning: {
        mode: "cache-ttl", // off | cache-ttl
        ttl: "1h",
        keepLastAssistants: 3,
        softTrimRatio: 0.3,
        hardClearRatio: 0.5,
        minPrunableToolChars: 50000,
        softTrim: { maxChars: 4000, headChars: 1500, tailChars: 1500 },
        hardClear: { enabled: true, placeholder: "[Old tool result content cleared]" },
        tools: { deny: ["browser", "canvas"] },
      },
    },
  },
}
```

- **Soft-trim**: keeps beginning + end, inserts `...` in middle.
- **Hard-clear**: replaces entire tool result with placeholder.
- Image blocks are never trimmed/cleared.
- **Only active for Anthropic API calls** (and OpenRouter Anthropic models).
- Smart TTL defaults: `"1h"` for OAuth/setup-token, `"30m"` for API key profiles.
- Recommend matching `ttl` to your model's `cacheControlTtl`.
- `contextTokens` (under Model Configuration) acts as a cap on resolved context window and affects pruning thresholds.
- `models.providers.*.models[].contextWindow` overrides context window estimation for pruning calculations.
- `tools.deny` and `tools.allow` support wildcards and case-insensitive matching.

## Block Streaming

```json5
{
  agents: {
    defaults: {
      blockStreamingDefault: "off", // on | off
      blockStreamingBreak: "text_end", // text_end | message_end
      blockStreamingChunk: {
        minChars: 800,
        maxChars: 1200,
        breakPreference: "paragraph", // paragraph | newline | sentence | whitespace | hard-break
      },
      blockStreamingCoalesce: {
        idleMs: 1000,
        minChars: 1500, // default 1500 for Signal/Slack/Discord
        maxChars: 3000,
      },
      humanDelay: { mode: "natural" }, // off | natural | custom
    },
  },
}
```

- `humanDelay`: `natural` = 800-2500ms randomized pause between block replies. Per-agent override: `agents.list[].humanDelay`.
- Per-channel `blockStreaming` toggle (`true`/`false`) enables/disables block streaming per channel.
- Per-channel `streaming` field: `"off"`, `"partial"`, `"block"`, `"progress"` for preview streaming mode.
- Break preference hierarchy: Paragraph > newline > sentence > whitespace > hard break. Code fences never split internally.
- `channels.slack.nativeStreaming`: `true` (default) uses Slack native streaming API.
- `chunkMode` values: `"length"` (split by char count) or `"newline"` (split at newline boundaries).

## Typing Indicators

```json5
{
  agents: {
    defaults: {
      typingMode: "instant", // never | instant | thinking | message
      typingIntervalSeconds: 6,
    },
  },
}
```

- Session-level overrides: `session.typingMode` and `session.typingIntervalSeconds`.
- `thinking` mode requires `reasoningLevel: "stream"` or it won't fire.
- `message` mode won't activate for silent-only replies.
- Heartbeat runs never display typing indicators.
- Defaults: `instant` for direct chats/mentions, `message` for unmentioned group chats.

## Sandbox

Docker sandboxing for the embedded agent.

```json5
{
  agents: {
    defaults: {
      sandbox: {
        mode: "non-main", // off | non-main | all
        scope: "agent", // session | agent | shared
        workspaceAccess: "none", // none | ro | rw
        workspaceRoot: "~/.openclaw/sandboxes",
        docker: {
          image: "openclaw-sandbox:bookworm-slim",
          containerPrefix: "openclaw-sbx-",
          workdir: "/workspace",
          readOnlyRoot: true,
          tmpfs: ["/tmp", "/var/tmp", "/run"],
          network: "none",
          user: "1000:1000",
          capDrop: ["ALL"],
          env: { LANG: "C.UTF-8" },
          setupCommand: "apt-get update && apt-get install -y git curl jq",
          pidsLimit: 256,
          memory: "1g",
          memorySwap: "2g",
          cpus: 1,
          ulimits: { nofile: { soft: 1024, hard: 2048 }, nproc: 256 },
          dns: ["1.1.1.1", "8.8.8.8"],
          binds: ["/home/user/source:/source:rw"],
          seccompProfile: "default",
          apparmorProfile: "",
          extraHosts: ["host.docker.internal:host-gateway"],
        },
        browser: {
          enabled: false,
          image: "openclaw-sandbox-browser:bookworm-slim",
          network: "openclaw-sandbox-browser", // dedicated Docker network (default)
          cdpPort: 9222,
          cdpSourceRange: "172.16.0.0/12", // CIDR allowlist for CDP connections
          vncPort: 5900,
          noVncPort: 6080,
          headless: false,
          enableNoVnc: true,
          autoStart: true,
          autoStartTimeoutMs: 30000,
          allowHostControl: false,
          allowedControlUrls: [], // gating for target: "custom" allowlists
          allowedControlHosts: [],
          allowedControlPorts: [],
          binds: [], // when set (including []), replaces docker.binds for browser; when omitted, falls back to docker.binds
        },
        prune: { idleHours: 24, maxAgeDays: 7 },
      },
    },
  },
}
```

**Workspace access:** `none` (sandbox workspace), `ro` (agent workspace read-only at `/agent`), `rw` (agent workspace at `/workspace`).

**Scope:** `session` (per-session), `agent` (per-agent, default), `shared` (no isolation). `"shared"` scope: per-agent binds are ignored.

Containers default to `network: "none"` — set `"bridge"` for outbound access.

Build images: `scripts/sandbox-setup.sh` and `scripts/sandbox-browser-setup.sh`.

**Blocked bind sources:** `docker.sock`, `/etc`, `/proc`, `/sys`, `/dev`, parent mounts.

**Caveats:**
- `docker.setupCommand` with default `network: "none"` prevents package installs. Set `network: "bridge"` or use `setupCommand` before setting `network: "none"`.
- `docker.readOnlyRoot: true` prevents writes outside tmpfs/binds.
- `docker.user` must be `"0:0"` (root) for package installs.
- `tools.elevated` bypasses sandboxing.
- Inbound media is copied to sandbox workspace `media/inbound/*`.
- Skills with `workspaceAccess: "none"` are mirrored to `.../skills`; with `"rw"`, readable from `/workspace/skills`.
- Group/channel sessions are treated as non-main and sandboxed automatically.
- `"non-main"` mode is based on `session.mainKey`, not agent ID.
- Debug: `openclaw sandbox explain` shows sandbox resolution for current context.

## Per-Agent Overrides

```json5
{
  agents: {
    list: [
      {
        id: "main",
        default: true,
        name: "Main Agent",
        workspace: "~/.openclaw/workspace",
        agentDir: "~/.openclaw/agents/main/agent",
        model: "anthropic/claude-opus-4-6",
        identity: {
          name: "Samantha",
          theme: "helpful sloth",
          emoji: "🦥",
          avatar: "avatars/samantha.png",
        },
        groupChat: { mentionPatterns: ["@openclaw"] },
        sandbox: { mode: "off" },
        subagents: { allowAgents: ["*"] },
        tools: {
          profile: "coding",
          allow: ["browser"],
          deny: ["canvas"],
          elevated: { enabled: true },
        },
      },
    ],
  },
}
```

- `model`: string overrides `primary` only; object `{ primary, fallbacks }` overrides both.
- `identity.avatar`: workspace-relative path, URL, or `data:` URI.
- `identity` derives defaults: `ackReaction` from `emoji`, `mentionPatterns` from `name`/`emoji`.

## Multi-Agent Routing

```json5
{
  agents: {
    list: [
      { id: "home", default: true, workspace: "~/.openclaw/workspace-home" },
      { id: "work", workspace: "~/.openclaw/workspace-work" },
    ],
  },
  bindings: [
    { agentId: "home", match: { channel: "whatsapp", accountId: "personal" } },
    { agentId: "work", match: { channel: "whatsapp", accountId: "biz" } },
  ],
}
```

### Binding Match Fields

- `match.channel` (required)
- `match.accountId` (optional; `*` = any account)
- `match.peer` (optional; `{ kind: direct|group|channel, id }`)
- `match.parentPeer` (optional; thread inheritance matching)
- `match.guildId` / `match.teamId` (optional)
- `match.roles` (optional; Discord role-based binding filters)

**Match order (8 levels):** peer > parentPeer > guildId+roles > guildId > teamId > accountId (exact) > channel > default agent.

**Caveats:**
- Never reuse `agentDir` across agents.
- `OPENCLAW_PROFILE` env var: workspace profile suffix.
- Credentials are NOT shared between agents.

## Per-Agent Access Profiles

### Full access (no sandbox)
```json5
{ id: "personal", sandbox: { mode: "off" } }
```

### Read-only
```json5
{
  id: "family",
  sandbox: { mode: "all", scope: "agent", workspaceAccess: "ro" },
  tools: {
    allow: ["read", "sessions_list", "sessions_history", "sessions_send", "sessions_spawn", "session_status"],
    deny: ["write", "edit", "apply_patch", "exec", "process", "browser"],
  },
}
```

### No filesystem (messaging only)
```json5
{
  id: "public",
  sandbox: { mode: "all", scope: "agent", workspaceAccess: "none" },
  tools: {
    allow: ["sessions_list", "sessions_history", "sessions_send", "sessions_spawn", "session_status", "whatsapp", "telegram", "slack", "discord", "gateway"],
    deny: ["read", "write", "edit", "apply_patch", "exec", "process", "browser", "canvas", "nodes", "cron", "gateway", "image"],
  },
}
```

### references/channels.md

# Channels Configuration Reference

All channel config lives under `channels.<provider>`. Each channel starts automatically when its config section exists (unless `enabled: false`).

## Table of Contents

- [DM and Group Access Policies](#dm-and-group-access-policies)
- [WhatsApp](#whatsapp)
- [Telegram](#telegram)
- [Discord](#discord)
- [Google Chat](#google-chat)
- [Slack](#slack)
- [Mattermost](#mattermost)
- [Signal](#signal)
- [iMessage](#imessage)
- [BlueBubbles](#bluebubbles)
- [MS Teams](#ms-teams)
- [Multi-Account](#multi-account)
- [Group Chat Mention Gating](#group-chat-mention-gating)
- [DM History Limits](#dm-history-limits)
- [Self-Chat Mode](#self-chat-mode)
- [Channel Heartbeat Overrides](#channel-heartbeat-overrides)

## DM and Group Access Policies

All channels support these policies:

| DM Policy | Behavior |
|-----------|----------|
| `pairing` (default) | Unknown senders get a one-time pairing code; owner must approve |
| `allowlist` | Only senders in `allowFrom` (or paired allow store) |
| `open` | Allow all inbound DMs (requires `allowFrom: ["*"]`) |
| `disabled` | Ignore all inbound DMs |

| Group Policy | Behavior |
|-------------|----------|
| `allowlist` (default) | Only groups matching the configured allowlist |
| `open` | Bypass group allowlists (mention-gating still applies) |
| `disabled` | Block all group/room messages |

`channels.defaults.groupPolicy` sets the default when a provider's `groupPolicy` is unset. Pairing codes expire after 1 hour. Pending DM pairing requests are capped at 3 per channel.

## WhatsApp

Runs through the gateway's web channel (Baileys Web). Starts automatically when a linked session exists.

```json5
{
  channels: {
    whatsapp: {
      dmPolicy: "pairing",
      allowFrom: ["+15555550123", "+447700900123"],
      configWrites: true,
      debounceMs: 2000,
      historyLimit: 50,
      dmHistoryLimit: 30,
      textChunkLimit: 4000,
      chunkMode: "length", // length | newline
      mediaMaxMb: 50,
      sendReadReceipts: true,
      selfChatMode: false,
      gifPlayback: false, // animate GIFs via video sends
      ackReaction: {
        emoji: "👀",
        direct: true, // boolean: true | false (not string enum)
        group: "mentions", // always | mentions | never
      },
      actions: { reactions: true, polls: true },
      session: { dmScope: "main" },
      groups: {
        "*": { requireMention: true },
      },
      groupPolicy: "allowlist",
      groupAllowFrom: ["+15551234567"],
    },
  },
  web: {
    enabled: true,
    heartbeatSeconds: 60,
    reconnect: {
      initialMs: 2000,
      maxMs: 120000,
      factor: 1.4,
      jitter: 0.2,
      maxAttempts: 0,
    },
  },
}
```

**Caveats:**
- Baileys-only: no separate Twilio WhatsApp messaging channel in built-in registry.
- **Node.js required.** Bun runtime is incompatible.
- Quote replies satisfy mention gating but do not grant sender authorization.
- `web.*` fields (`web.enabled`, `web.heartbeatSeconds`, `web.reconnect.*`) are top-level, NOT under `channels.whatsapp`.

### Multi-account WhatsApp

```json5
{
  channels: {
    whatsapp: {
      accounts: {
        default: { enabled: true, authDir: "~/.openclaw/credentials/whatsapp/default/" },
        personal: { enabled: true },
        biz: { enabled: true },
      },
    },
  },
}
```

- Outbound commands default to account `default` if present; otherwise the first configured account id (sorted).
- Per-account overrides: `sendReadReceipts`, `authDir`, `dmPolicy`, `allowFrom`.
- Default `authDir`: `~/.openclaw/credentials/whatsapp/<accountId>/`.

## Telegram

```json5
{
  channels: {
    telegram: {
      enabled: true,
      botToken: "your-bot-token",
      dmPolicy: "pairing",
      allowFrom: ["tg:123456789"],
      groupPolicy: "allowlist",
      groupAllowFrom: ["tg:123456789"],
      capabilities: { inlineButtons: "allowlist" }, // off | dm | group | all | allowlist
      timeoutSeconds: 60,
      webhookHost: "127.0.0.1",
      blockStreaming: false,
      reactionLevel: "minimal", // off | ack | minimal | extensive
      groups: {
        "*": { requireMention: true, enabled: true, groupPolicy: "allowlist" },
        "-1001234567890": {
          allowFrom: ["@admin"],
          systemPrompt: "Keep answers brief.",
          skills: ["search"],
          topics: {
            "99": {
              enabled: true, // per-topic enable/disable
              requireMention: false,
              skills: ["search"],
              systemPrompt: "Stay on topic.",
            },
          },
        },
      },
      customCommands: [
        { command: "backup", description: "Git backup" },
        { command: "generate", description: "Create an image" },
      ],
      streaming: "partial", // off | partial | block | progress ("progress" maps to "partial" on Telegram)
      configWrites: true,
      dmHistoryLimit: 30,
      historyLimit: 50,
      textChunkLimit: 4000,
      chunkMode: "length", // length | newline
      replyToMode: "first", // off | first | all
      linkPreview: true,
      streamMode: "partial", // off | partial | block (legacy; prefer "streaming")
      draftChunk: {
        minChars: 200,
        maxChars: 800,
        breakPreference: "paragraph", // paragraph | newline | sentence
      },
      actions: { reactions: true, sendMessage: true, editMessage: true, deleteMessage: true, sticker: false },
      reactionNotifications: "own", // off | own | all
      mediaMaxMb: 5,
      retry: {
        attempts: 3,
        minDelayMs: 400,
        maxDelayMs: 30000,
        jitter: 0.1,
      },
      network: { autoSelectFamily: false },
      proxy: "socks5://localhost:9050",
      webhookUrl: "https://example.com/telegram-webhook",
      webhookSecret: "secret",
      webhookPath: "/telegram-webhook",
    },
  },
}
```

- Bot token: `channels.telegram.botToken` or `channels.telegram.tokenFile` (reads token from file), with `TELEGRAM_BOT_TOKEN` as env fallback.
- `configWrites: false` blocks Telegram-initiated config writes.
- Legacy `capabilities: ["inlineButtons"]` maps to `inlineButtons: "all"`; prefer explicit scope.
- `ackReaction`: channel-level ack emoji (unicode string). Resolution: account-specific > channel > `messages` global > agent emoji fallback. Set `""` to disable.
- `dms["<user_id>"].historyLimit`: per-user DM history override.
- Topic sessions: general topic (`threadId=1`) omits `message_thread_id` on sends. Topic session keys append `:topic:<threadId>`.
- Template context variables: `IsForum` (boolean), `MessageThreadId` (thread ID in topic messages).
- `[[audio_as_voice]]` tag forces voice-note send; `asVideoNote: true` sends video notes.
- `[[reply_to_current]]` and `[[reply_to:<id>]]` tags are honored even when `replyToMode: "off"`.
- Command normalization: strip `/`, lowercase, pattern `a-z0-9_`, length 1-32.
- Sticker cache: `~/.openclaw/telegram/sticker-cache.json`.

**Caveats:**
- Privacy mode must be disabled or bot must be admin for non-mention group messages.
- Node 22+ `AbortSignal` type mismatches can cause immediate abort behavior.
- IPv6 egress issues may cause intermittent API failures.
- `/reasoning stream` sends reasoning tokens to live preview during streaming.

## Discord

```json5
{
  channels: {
    discord: {
      enabled: true,
      token: "your-bot-token",
      status: "Listening to messages",
      activity: "OpenClaw",
      activityType: 2, // 0=Playing|1=Streaming|2=Listening|3=Watching|4=Custom|5=Competing
      activityUrl: "",
      proxy: "socks5://localhost:9050",
      intents: [],
      dmPolicy: "pairing", // modern field; legacy dm.policy also honored
      allowFrom: ["1234567890", "steipete"], // modern top-level; legacy dm.allowFrom also honored
      groupPolicy: "allowlist", // defaults to "open" if only token provided; "allowlist" if config block exists
      streaming: "off", // off | partial | block | progress
      ackReaction: "👀", // unicode emoji or custom emoji name; "" to disable
      configWrites: true,
      responsePrefix: "auto",
      mediaMaxMb: 8,
      allowBots: false,
      agentComponents: {},
      heartbeat: {},
      commands: { native: "auto", useAccessGroups: false },
      pluralkit: { enabled: false, token: "" },
      draftChunk: {
        minChars: 200,
        maxChars: 800,
        breakPreference: "paragraph", // paragraph | newline | sentence
      },
      blockStreaming: false,
      blockStreamingCoalesce: { idleMs: 1000 },
      voice: {
        enabled: false,
        autoJoin: false,
        tts: { provider: "openai", openai: { voice: "alloy" } },
      },
      threadBindings: {
        enabled: false,
        ttlHours: 24,
        spawnSubagentSessions: false,
      },
      slashCommand: { ephemeral: true },
      execApprovals: {
        enabled: false,
        approvers: ["987654321098765432"],
        agentFilter: "*",
        sessionFilter: "*",
        cleanupAfterResolve: true,
        target: "dm", // dm | channel | both
      },
      ui: { components: { accentColor: "#FF4500" } },
      actions: {
        reactions: true,
        stickers: true,
        polls: true,
        permissions: true,
        messages: true,
        threads: true,
        pins: true,
        search: true,
        memberInfo: true,
        roleInfo: true,
        roles: false,
        channelInfo: true,
        voiceStatus: true,
        events: true,
        moderation: false,
        channels: true,
        emojiUploads: false,
        stickerUploads: false,
        presence: true,
      },
      replyToMode: "off", // off | first | all
      dm: {
        enabled: true,
        policy: "pairing", // legacy; prefer top-level dmPolicy
        allowFrom: ["1234567890", "steipete"], // legacy; prefer top-level allowFrom
        groupEnabled: false, // group DM handling
        groupChannels: ["openclaw-dm"], // group DM channel allowlist
        historyLimit: 50,
      },
      dms: {
        "1234567890": { historyLimit: 100 },
      },
      guilds: {
        "123456789012345678": {
          slug: "friends-of-openclaw",
          requireMention: false,
          reactionNotifications: "own",
          users: ["987654321098765432"],
          roles: ["111222333444555666"],
          channels: {
            general: { allow: true },
            help: {
              allow: true,
              requireMention: true,
              users: ["987654321098765432"], // per-channel user allowlist
              skills: ["docs"], // per-channel skill filtering
              systemPrompt: "Short answers only.", // per-channel system prompt
            },
          },
        },
      },
      historyLimit: 20,
      textChunkLimit: 2000,
      chunkMode: "length",
      maxLinesPerMessage: 17,
      retry: {
        attempts: 3,
        minDelayMs: 500,
        maxDelayMs: 30000,
        jitter: 0.1,
      },
    },
  },
}
```

- Token: `channels.discord.token`, fallback `DISCORD_BOT_TOKEN`.
- Use `user:<id>` (DM) or `channel:<id>` (guild channel) for delivery targets.
- Guild slugs are lowercase with `-`; channel keys use slugged name (no `#`). Prefer guild IDs.
- `maxLinesPerMessage` (default 17) splits tall messages even under 2000 chars.
- Per-account overrides: `ackReaction`, `proxy`, `ui.components.accentColor`.
- Agent routing via bindings: `bindings[].match.channel`, `bindings[].match.guildId`, `bindings[].match.roles`.

**Caveats:**
- Forum channels only accept thread posts; use explicit thread creation APIs.
- Voice messages require `ffmpeg` and `ffprobe` for waveform generation.

**Reaction notification modes:** `off`, `own` (default), `all`, `allowlist` (from `guilds.<id>.users`).

## Google Chat

```json5
{
  channels: {
    googlechat: {
      enabled: true,
      serviceAccountFile: "/path/to/service-account.json",
      audienceType: "app-url", // app-url | project-number
      audience: "https://gateway.example.com/googlechat",
      webhookPath: "/googlechat",
      botUser: "users/1234567890",
      dm: {
        enabled: true,
        policy: "pairing",
        allowFrom: ["users/1234567890"],
      },
      groupPolicy: "allowlist",
      groups: {
        "spaces/AAAA": {
          allow: true,
          requireMention: true,
          users: ["users/1234567890"], // per-space user allowlist
          systemPrompt: "Be concise.", // per-space custom instructions
        },
      },
      actions: { reactions: true },
      typingIndicator: "message", // none | message | reaction ("reaction" requires user OAuth)
      mediaMaxMb: 20,
    },
  },
}
```

- Env fallbacks: `GOOGLE_CHAT_SERVICE_ACCOUNT` or `GOOGLE_CHAT_SERVICE_ACCOUNT_FILE`.
- `serviceAccount`: inline JSON object alternative to `serviceAccountFile`.
- `audienceType` value must match your Chat app configuration.
- `dm.allowFrom`: email addresses are "mutable principals"; prefer user IDs.
- Attachments are downloaded through the Chat API.
- `historyLimit`, `dmHistoryLimit`, `textChunkLimit`, `chunkMode`, `configWrites`: verify if supported for Google Chat.
- Use `spaces/<spaceId>` or `users/<userId|email>` for delivery targets.

## Slack

```json5
{
  channels: {
    slack: {
      enabled: true,
      mode: "socket", // socket | http
      botToken: "xoxb-...",
      appToken: "xapp-...",
      signingSecret: "signing-secret",
      userToken: "xoxp-...",
      userTokenReadOnly: true,
      webhookPath: "/slack/events", // default for HTTP mode
      configWrites: true,
      dmPolicy: "pairing", // modern field; legacy dm.policy also honored
      allowFrom: ["U123", "U456", "*"], // modern top-level; legacy dm.allowFrom also honored
      groupPolicy: "open", // defaults to "open" (with warning if unset)
      streaming: "partial", // off | partial | block | progress (default "partial" for Slack)
      nativeStreaming: true, // use Slack native streaming API
      ackReaction: "eyes", // emoji shortcode; falls back to agent identity emoji; "" to disable
      commands: { native: false }, // global commands.native: "auto" does NOT enable Slack native commands; must use channels.slack.commands.native: true
      dm: {
        enabled: true,
        policy: "pairing", // legacy; prefer top-level dmPolicy
        allowFrom: ["U123", "U456", "*"], // legacy; prefer top-level allowFrom
        groupEnabled: false, // MPIM (multi-person DM) support
        groupChannels: ["G123"], // MPIM channel allowlist
        replyToMode: "off", // legacy per-DM reply mode
      },
      channels: {
        C123: { allow: true, requireMention: true, allowBots: false },
        "#general": {
          allow: true,
          requireMention: true,
          users: ["U123"],
          skills: ["docs"],
          systemPrompt: "Short answers only.",
          tools: { allow: ["read"], deny: ["exec"] },
          toolsBySender: { "U123": { allow: ["exec"] } },
        },
      },
      historyLimit: 50,
      allowBots: false,
      reactionNotifications: "own",
      reactionAllowlist: ["U123"],
      replyToMode: "off",
      replyToModeByChatType: {},
      thread: {
        historyScope: "thread", // thread | channel
        inheritParent: false,
        initialHistoryLimit: 20,
      },
      actions: {
        reactions: true,
        messages: true,
        pins: true,
        memberInfo: true,
        emojiList: true,
      },
      slashCommand: {
        enabled: true,
        name: "openclaw",
        sessionPrefix: "slack:slash",
        ephemeral: true,
      },
      textChunkLimit: 4000,
      chunkMode: "length",
      mediaMaxMb: 20,
      accounts: {},
    },
  },
}
```

- **Socket mode** requires `botToken` + `appToken` (`SLACK_BOT_TOKEN` + `SLACK_APP_TOKEN` env fallback).
- **HTTP mode** requires `botToken` + `signingSecret`.
- Use `user:<id>` (DM) or `channel:<id>` for delivery targets.
- Per-channel `tools`: `{ allow: [...], deny: [...] }` structure for per-channel tool allowlists.
- Per-channel `toolsBySender`: per-sender tool filtering within a channel.
- `replyToModeByChatType`: per-chat-type reply override object.
- `thread.historyScope`: `"thread"` (default) scopes history to thread messages only.
- `thread.inheritParent`: inherit parent session context in threads.
- Required bot token scopes: `chat:write`, `channels:history`, `groups:history`, `im:history`, `mpim:history`, `users:read`, `app_mentions:read`, `reactions:read/write`, `pins:read/write`, `emoji:read`, `commands`, `files:read/write`, `assistant:write`.
- Streaming requires: Agents and AI Apps enabled, `assistant:write` scope, reply thread available.

## Mattermost

Plugin: `openclaw plugins install @openclaw/mattermost`.

```json5
{
  channels: {
    mattermost: {
      enabled: true,
      botToken: "mm-token", // env fallback: MATTERMOST_BOT_TOKEN
      baseUrl: "https://chat.example.com", // env fallback: MATTERMOST_URL
      dmPolicy: "pairing",
      allowFrom: ["*"], // DM allowlist; "*" for open DMs
      groupPolicy: "allowlist", // allowlist | open (default "allowlist")
      groupAllowFrom: ["@username", "user-id"], // user IDs or @username format
      chatmode: "oncall", // oncall | onmessage | onchar
      oncharPrefixes: [">", "!"],
      textChunkLimit: 4000,
      chunkMode: "length",
      actions: { reactions: true },
      accounts: {
        default: { name: "Main", botToken: "token", baseUrl: "https://chat.example.com" },
      },
    },
  },
}
```

- Env vars (`MATTERMOST_BOT_TOKEN`, `MATTERMOST_URL`) apply to default account only.
- Target formats: `channel:<id>`, `user:<id>`, `@username`. Bare IDs treated as channels.
- @mentions always trigger responses regardless of chatmode.
```

## Signal

```json5
{
  channels: {
    signal: {
      enabled: true,
      account: "+15551234567",
      cliPath: "signal-cli",
      httpUrl: "http://127.0.0.1:8080",
      httpHost: "127.0.0.1",
      httpPort: 8080,
      autoStart: true,
      startupTimeoutMs: 120000,
      dmPolicy: "pairing",
      allowFrom: ["+15551234567", "uuid:<id>"], // phone numbers or uuid:<id> format
      groupPolicy: "allowlist",
      groupAllowFrom: ["+15551234567"],
      receiveMode: "on-start", // on-start | manual
      textChunkLimit: 4000,
      chunkMode: "length",
      historyLimit: 50,
      dmHistoryLimit: 30,
      dms: {
        "+15559876543": { historyLimit: 50 },
      },
      mediaMaxMb: 8,
      ignoreAttachments: false,
      ignoreStories: false,
      sendReadReceipts: false, // default is false
      configWrites: true,
      actions: { reactions: true },
      reactionLevel: "minimal", // off | ack | minimal | extensive
      reactionNotifications: "own", // off | own | all | allowlist (verify if exists for Signal)
      reactionAllowlist: ["+15551234567"], // verify if exists for Signal
      accounts: {
        default: {
          historyLimit: 50, // per-account history override
          "actions.reactions": true, // per-account reaction enable
          reactionLevel: "minimal", // per-account reaction level
        },
      },
    },
  },
}
```

**Caveats:**
- Loop protection ignores messages from the bot's own number.
- Registering a number can de-authenticate the main Signal app session for that number.
- Account key storage: `~/.local/share/signal-cli/data/` — back up before migration.
- Group reactions require `targetAuthor` or `targetAuthorUuid`.
- DM phone numbers in `dms` keys should use `+` prefix (e.g. `"+15559876543"`).

## iMessage

OpenClaw spawns `imsg rpc` (JSON-RPC over stdio). No daemon or port required.

```json5
{
  channels: {
    imessage: {
      enabled: true,
      cliPath: "imsg",
      dbPath: "~/Library/Messages/chat.db",
      remoteHost: "user@gateway-host",
      dmPolicy: "pairing",
      allowFrom: ["+15555550123", "user@example.com", "chat_id:123", "chat_guid:*", "chat_identifier:*"],
      groupPolicy: "allowlist", // allowlist | open | disabled
      historyLimit: 50,
      groupAllowFrom: ["+15555550123"],
      attachmentRoots: ["/Users/*/Library/Messages/Attachments"], // local attachment path allowlist
      remoteAttachmentRoots: ["/Users/*/Library/Messages/Attachments"], // remote SCP attachment path allowlist
      groups: {},
      includeAttachments: false,
      mediaMaxMb: 16,
      textChunkLimit: 4000,
      chunkMode: "length",
      configWrites: true,
      service: "auto",
      region: "US",
      accounts: {},
    },
  },
}
```

- Requires Full Disk Access **and** Automation permissions to Messages DB.
- Remote SCP requires strict host-key checking; Mac host key must exist in `~/.ssh/known_hosts`.
- iMessage has no native mention metadata; relies on regex patterns.
- Prefer `chat_id:<id>` targets. Use `imsg chats --limit 20` to list chats.
- `service`: verify if this field exists (in example but not in docs).
- `region`: verify if this field exists (in example but not in docs).
- Per-account overrides: `cliPath`, `dbPath`, `allowFrom`, `groupPolicy`, `mediaMaxMb`, `historyLimit`, `attachmentRoots`.
- **Deprecation:** iMessage "imsg" integration is legacy and may be removed. Use BlueBubbles instead.

## BlueBubbles

```json5
{
  channels: {
    bluebubbles: {
      enabled: true,
      serverUrl: "http://192.168.1.100:1234",
      password: "${BLUEBUBBLES_PASSWORD}",
      webhookPath: "/bluebubbles-webhook",
      dmPolicy: "allowlist",
      allowFrom: ["+15555550123"],
      groupPolicy: "allowlist",
      groupAllowFrom: ["+15555550123"],
      groups: {
        "chat-guid": { requireMention: true }, // per-group config by group GUID
      },
      mediaLocalRoots: [], // allowlist for outbound local file paths
      sendReadReceipts: true,
      blockStreaming: false,
      textChunkLimit: 4000,
      chunkMode: "length", // length | newline
      mediaMaxMb: 8,
      historyLimit: 50,
      dmHistoryLimit: 30,
      actions: {
        reactions: true,
        edit: true,
        unsend: true,
        reply: true,
        sendWithEffect: true,
        renameGroup: true,
        setGroupIcon: true,
        addParticipant: true,
        removeParticipant: true,
        leaveGroup: true,
        sendAttachment: true,
      },
      accounts: {},
    },
  },
}
```

- Per-account overrides: `mediaLocalRoots`.
- `actions.unsend` requires macOS 13+.
- `setGroupIcon`: API may succeed but icon doesn't sync on macOS 26 Tahoe.
- **Note:** `edit` action currently broken on macOS 26 Tahoe.
- Short message IDs expire on restart; use full IDs (`MessageSidFull`, `ReplyToIdFull`) for durable automations.
- Webhook auth: compares `guid`/`password` query params or headers against configured password; localhost requests also accepted. Related: `gateway.trustedProxies` for reverse proxy authentication.

## MS Teams

Plugin: `openclaw plugins install @openclaw/msteams`.

```json5
{
  channels: {
    msteams: {
      enabled: true,
      appId: "${MSTEAMS_APP_ID}",
      appPassword: "${MSTEAMS_APP_PASSWORD}",
      tenantId: "${MSTEAMS_TENANT_ID}",
      webhook: { port: 3978, path: "/api/messages" },
      dmPolicy: "pairing",
      allowFrom: ["user@org.com"],
      groupPolicy: "allowlist",
      groupAllowFrom: ["user@org.com"],
      requireMention: true,
      replyStyle: "thread", // thread | top-level
      textChunkLimit: 2000,
      chunkMode: "length",
      mediaAllowHosts: ["*"],
      mediaAuthAllowHosts: ["graph.microsoft.com"],
      sharePointSiteId: "contoso.sharepoint.com,guid1,guid2",
      configWrites: true,
      historyLimit: 50,
      dmHistoryLimit: 10,
      mediaMaxMb: 20,
      dms: {
        "<user_id>": { historyLimit: 100 }, // per-user DM history override
      },
      teams: {
        "My Team": {
          replyStyle: "top-level",
          requireMention: false,
          tools: { allow: ["tool1"], deny: ["tool2"], alsoAllow: ["tool3"] },
          toolsBySender: { "*": { allow: ["exec"] } }, // per-sender tool policy; "*" wildcard
          channels: {
            "General": {
              requireMention: true,
              replyStyle: "thread",
              tools: { allow: ["tool1"], deny: ["tool2"] },
              toolsBySender: { "<user_id>": { allow: ["exec"] } }, // per-channel per-sender
            },
          },
        },
      },
    },
  },
}
```

- Env fallbacks: `MSTEAMS_APP_ID`, `MSTEAMS_APP_PASSWORD`, `MSTEAMS_TENANT_ID`.
- Per-team and per-channel overrides: `replyStyle`, `requireMention`, `tools`, `toolsBySender`.
- `replyStyle`: `thread` (default) or `top-level`.
- `allowFrom` formats: AAD object IDs, UPNs, or display names. Wizard resolves names to IDs.
- `groupAllowFrom` falls back to `channels.msteams.allowFrom`.
- `groupPolicy` falls back to `channels.defaults.groupPolicy`.
- Graph permissions required for channel/group image/file contents, message history, and per-user sharing links.

**Caveats:**
- Webhook timeout: long LLM responses may cause retries; OpenClaw mitigates by replying proactively.
- Private channels: limited bot support; real-time messages may not work.
- Manifest version: increment `version` field when updating; reinstall app and fully quit Teams to refresh.
- Team/channel ID extraction: extract from URL path (not `groupId` query parameter); URL-decode before use.

## Multi-Account

All channels support multiple accounts:

```json5
{
  channels: {
    telegram: {
      accounts: {
        default: {
          name: "Primary bot",
          botToken: "123456:ABC...",
        },
        alerts: {
          name: "Alerts bot",
          botToken: "987654:XYZ...",
        },
      },
    },
  },
}
```

- `default` is used when `accountId` is omitted.
- Env tokens only apply to the **default** account.
- Use `bindings[].match.accountId` to route each account to a different agent.

## Group Chat Mention Gating

Group messages default to **require mention**. Mention types:
- **Metadata mentions**: Native platform @-mentions.
- **Text patterns**: Regex patterns in `agents.list[].groupChat.mentionPatterns`.

```json5
{
  messages: {
    groupChat: { historyLimit: 50 },
  },
  agents: {
    list: [{ id: "main", groupChat: { mentionPatterns: ["@openclaw", "openclaw"] } }],
  },
}
```

## DM History Limits

```json5
{
  channels: {
    telegram: {
      dmHistoryLimit: 30,
      dms: {
        "123456789": { historyLimit: 50 },
      },
    },
  },
}
```

Resolution: per-DM override > provider default > no limit.

## Self-Chat Mode

Include your own number in `allowFrom` to enable (ignores native @-mentions, only responds to text patterns):

```json5
{
  channels: {
    whatsapp: {
      allowFrom: ["+15555550123"],
      groups: { "*": { requireMention: true } },
    },
  },
  agents: {
    list: [{ id: "main", groupChat: { mentionPatterns: ["reisponde", "@openclaw"] } }],
  },
}
```

## Retry Behavior

Retries apply **per individual request** (message send, media upload, reaction, poll, sticker), not across multi-step workflows.

**Per-channel retry specifics:**
- **Discord:** retries only on HTTP 429 (rate-limit). Uses `retry_after` response header for delay.
- **Telegram:** retries on 429, timeouts, connection errors, temporary unavailability. Markdown parse errors are NOT retried (falls back to plain text). Uses `retry_after` when available.

## Channel Heartbeat Overrides

Per-channel and per-account heartbeat delivery settings:

```json5
{
  channels: {
    defaults: {
      heartbeat: {
        showOk: false,
        showAlerts: true,
        useIndicator: true,
      },
    },
    whatsapp: {
      heartbeat: { showOk: true },
      accounts: {
        biz: { heartbeat: { showAlerts: false } },
      },
    },
  },
}
```

### references/environment-providers.md

# Environment, Providers, and Misc Configuration

## Table of Contents

- [Environment Variables](#environment-variables)
- [Env Var Substitution](#env-var-substitution)
- [Custom Providers](#custom-providers)
- [Provider Examples](#provider-examples)
- [Auth Storage](#auth-storage)
- [Skills](#skills)
- [Plugins](#plugins)
- [Browser](#browser)
- [Hooks](#hooks)
- [Cron](#cron)
- [Discovery](#discovery)
- [Canvas Host](#canvas-host)
- [UI](#ui)
- [Logging](#logging)
- [Memory](#memory)
- [Wizard](#wizard)
- [Update](#update)
- [Meta](#meta)
- [Bridge (Removed)](#bridge-removed)
- [Config Includes](#config-includes)

## Environment Variables

```json5
{
  env: {
    OPENROUTER_API_KEY: "sk-or-...",
    vars: { GROQ_API_KEY: "gsk-..." },
    shellEnv: {
      enabled: true,
      timeoutMs: 15000,
    },
  },
}
```

- `OPENCLAW_HOME`: override the home directory used for all internal path resolution.
- `OPENCLAW_LOAD_SHELL_ENV=1`: equivalent to `shellEnv.enabled: true`.
- `OPENCLAW_SHELL_ENV_TIMEOUT_MS`: equivalent to `shellEnv.timeoutMs`.
- Inline env vars only applied if process env is missing the key.
- `.env` files: CWD `.env` + `~/.openclaw/.env` (neither overrides existing vars).
- `shellEnv`: imports missing keys from login shell profile.
- **Full precedence order** (never override existing values): 1) process env, 2) CWD `.env`, 3) global `~/.openclaw/.env`, 4) config `env` block, 5) optional login-shell import (`shellEnv`).

## Env Var Substitution

Reference env vars in any config string with `${VAR_NAME}`:

```json5
{
  gateway: { auth: { token: "${OPENCLAW_GATEWAY_TOKEN}" } },
}
```

- Only uppercase names: `[A-Z_][A-Z0-9_]*`.
- Missing/empty vars throw error at load.
- Works inside `$include` files.

## Custom Providers

```json5
{
  models: {
    mode: "merge", // merge | replace
    providers: {
      "custom-proxy": {
        baseUrl: "http://localhost:4000/v1",
        apiKey: "${LITELLM_KEY}",
        authHeader: "Authorization", // custom auth header name
        headers: { "X-Custom": "value" },
        api: "openai-completions", // openai-completions | openai-responses | anthropic-messages | google-generative-ai
        models: [
          {
            id: "llama-3.1-8b",
            name: "Llama 3.1 8B",
            reasoning: false,
            input: ["text"],
            cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 },
            contextWindow: 128000,
            maxTokens: 32000,
          },
        ],
      },
    },
  },
}
```

- `mode`: `merge` (default, adds to built-in providers) or `replace` (only use custom providers).
- **Local model caveats:** Avoid small/heavily-quantized models for prompt-injection risk. Keep models pre-loaded to avoid cold-start latency. Local setups bypass provider-side filters; maintain narrow agent scope.
- Compatible proxies: vLLM, LiteLLM, OAI-proxy (in addition to LM Studio, Ollama).

## Provider Examples

### Cerebras (GLM 4.6/4.7)
```json5
{
  models: {
    providers: {
      cerebras: {
        baseUrl: "https://api.cerebras.ai/v1",
        apiKey: "${CEREBRAS_API_KEY}",
        api: "openai-completions",
        models: [
          { id: "zai-glm-4.7", name: "GLM 4.7 (Cerebras)" },
          { id: "zai-glm-4.6", name: "GLM 4.6 (Cerebras)" },
        ],
      },
    },
  },
}
```

### Z.AI (GLM-4.7)
Set `ZAI_API_KEY`. Shortcut: `openclaw onboard --auth-choice zai-api-key`.

### MiniMax M2.1
```json5
{
  models: {
    providers: {
      minimax: {
        baseUrl: "https://api.minimax.io/anthropic",
        apiKey: "${MINIMAX_API_KEY}",
        api: "anthropic-messages",
        models: [{ id: "MiniMax-M2.1", name: "MiniMax M2.1" }],
      },
    },
  },
}
```

### Moonshot (Kimi)
```json5
{
  models: {
    providers: {
      moonshot: {
        baseUrl: "https://api.moonshot.ai/v1",
        apiKey: "${MOONSHOT_API_KEY}",
        api: "openai-completions",
        models: [{ id: "kimi-k2.5", name: "Kimi K2.5", contextWindow: 256000 }],
      },
    },
  },
}
```

### LM Studio (local)
```json5
{
  models: {
    providers: {
      lmstudio: {
        baseUrl: "http://127.0.0.1:1234/v1",
        apiKey: "lmstudio",
        api: "openai-responses",
        models: [{ id: "minimax-m2.1-gs32", name: "MiniMax M2.1 GS32" }],
      },
    },
  },
}
```

## Auth Storage

```json5
{
  auth: {
    profiles: {
      "anthropic:me@example.com": { provider: "anthropic", mode: "oauth", email: "me@example.com" },
      "anthropic:work": { provider: "anthropic", mode: "api_key" },
    },
    order: {
      anthropic: ["anthropic:me@example.com", "anthropic:work"], // OAuth before API keys in round-robin
    },
    cooldowns: {
      billingBackoffHours: 5, // starting billing backoff
      billingBackoffHoursByProvider: {}, // per-provider billing backoff override map
      billingMaxHours: 24, // max billing cooldown cap
      failureWindowHours: 24, // before backoff counters reset
    },
  },
}
```

**Auth profile credential types:**
- `api_key`: fields `type`, `provider`, `key`.
- `oauth`: fields `type`, `provider`, `access`, `refresh`, `expires`, `email`, `projectId`, `enterpriseUrl`, `accountId`.

**Cooldown backoff schedule:** 1m, 5m, 25m, 1h cap. Billing failures use longer disables vs short cooldowns.

**Usage stats** (`auth-profiles.json`): `lastUsed`, `cooldownUntil`, `disabledUntil`, `disabledReason`, `errorCount`.

- Format/invalid-request errors trigger failover same as rate limits.
- User-pinned profiles via `/model ...@<profileId>` syntax locks to a specific profile for the session.
- `OPENROUTER_API_KEY` env var: fallback for OpenRouter provider scanning.
- OAuth expiry warnings within 24 hours of token expiration.

**OAuth details:**
- Legacy import from `~/.openclaw/credentials/oauth.json` (one-time).
- Runtime cache: `~/.openclaw/agents/<agentId>/agent/auth.json`.
- File-locked refresh prevents concurrent token invalidation.
- Token refresh is automatic when `expires` is in the past.
- CLI commands: `openclaw models auth login`, `openclaw models auth setup-token`, `openclaw models auth paste-token`, `openclaw models status`.

## Skills

```json5
{
  skills: {
    allowBundled: ["gemini", "peekaboo"],
    load: { extraDirs: ["~/Projects/agent-scripts/skills"] },
    install: { preferBrew: true, nodeManager: "npm" }, // npm | pnpm | yarn
    entries: {
      "nano-banana-pro": { apiKey: "KEY", env: { GEMINI_API_KEY: "KEY" } },
      peekaboo: { enabled: true },
      sag: { enabled: false },
    },
  },
}
```

- `allowBundled`: optional allowlist for bundled skills only.
- `entries.<key>.enabled: false` disables a skill.

## Plugins

```json5
{
  plugins: {
    enabled: true,
    allow: ["voice-call"],
    deny: [],
    slots: { memory: "memory-core" }, // memory-core | memory-lancedb | none
    load: { paths: ["~/Projects/oss/voice-call-extension"] },
    entries: {
      "voice-call": { enabled: true, config: { provider: "twilio" } },
    },
  },
}
```

**Plugin discovery order** (precedence): 1) `load.paths`, 2) workspace extensions, 3) global extensions (`~/.openclaw/extensions`), 4) bundled plugins.

- `plugins.installs`: tracks npm-installed plugins.
- `plugins.entries.<id>.config`: supports JSON Schema validation via plugin manifest.
- `plugins.slots.<category>`: only one plugin active at a time per slot.
- `OPENCLAW_PLUGIN_CATALOG_PATHS` / `OPENCLAW_MPM_CATALOG_PATHS` env vars for external catalog paths.
- External catalog paths: `~/.openclaw/mpm/plugins.json`, `catalog.json`.
- Unknown IDs in `entries`, `allow`, `deny`, `slots` cause errors.

**Bundled auth plugins:** `google-antigravity-auth`, `google-gemini-cli-auth`, `qwen-portal-auth`, `copilot-proxy`.

**Plugin manifest (`openclaw.plugin.json`):** `id`, `configSchema`, `uiHints`, `kind`, `skills`.
- `openclaw.extensions` in `package.json` for plugin entry points.
- Channel plugin manifest: `id`, `label`, `selectionLabel`, `docsPath`, `blurb`, `order`, `aliases`, `preferOver`.
- Install manifest: `npmSpec`, `localPath`, `defaultChoice`.

**Security:** symlink/path traversal blocking, world-writable paths rejected, ownership checks, `--ignore-scripts` on install.

**CLI commands:** `openclaw plugins list`, `info`, `install`, `update`, `enable`, `disable`, `doctor`.

Config changes require gateway restart.

## Browser

```json5
{
  browser: {
    enabled: true,
    evaluateEnabled: true,
    defaultProfile: "chrome",
    headless: false,
    noSandbox: false,
    executablePath: "/usr/bin/google-chrome",
    attachOnly: false,
    profiles: {
      openclaw: { cdpPort: 18800, color: "#FF4500" },
      work: { cdpPort: 18801, color: "#0066CC" },
      remote: { cdpUrl: "http://10.0.0.42:9222", color: "#00AA00" },
    },
    color: "#FF4500",
  },
}
```

Auto-detect order: default browser (if Chromium-based) > Chrome > Brave > Edge > Chromium > Chrome Canary.

## Hooks

```json5
{
  hooks: {
    enabled: true,
    token: "shared-secret",
    path: "/hooks",
    maxBodyBytes: 262144,
    defaultSessionKey: "hook:ingress",
    allowRequestSessionKey: false,
    allowedSessionKeyPrefixes: ["hook:"],
    allowedAgentIds: ["hooks", "main"],
    presets: ["gmail"],
    transformsDir: "~/.openclaw/hooks",
    mappings: [
      {
        match: { path: "gmail" },
        action: "agent",
        agentId: "hooks",
        wakeMode: "now",
        name: "Gmail",
        sessionKey: "hook:gmail:{{messages[0].id}}",
        messageTemplate: "From: {{messages[0].from}}\nSubject: {{messages[0].subject}}",
        deliver: true,
        channel: "last",
        model: "openai/gpt-5.2-mini",
        thinking: "low",
        transform: "",
      },
    ],
  },
}
```

**Endpoints:**
- `POST /hooks/wake` - `{ text, mode?: "now"|"next-heartbeat" }`
- `POST /hooks/agent` - `{ message, name?, agentId?, sessionKey?, wakeMode?, deliver?, channel?, to?, model? }`
- `POST /hooks/<name>` - resolved via `hooks.mappings`

Auth: `Authorization: Bearer <token>` or `x-openclaw-token: <token>`.

- `mappings[].match.source`: match by source identifier.
- `mappings[].thinking`: thinking level for the agent run.
- `mappings[].transform`: path to a transform script.

### Gmail Integration

```json5
{
  hooks: {
    gmail: {
      account: "openclaw@gmail.com",
      topic: "projects/<project-id>/topics/gog-gmail-watch",
      subscription: "gog-gmail-watch-push",
      pushToken: "shared-push-token",
      hookUrl: "http://127.0.0.1:18789/hooks/gmail",
      includeBody: true,
      maxBytes: 20000,
      renewEveryMinutes: 720,
      model: "openai/gpt-5.2-mini",
      thinking: "low",
      serve: { bind: "127.0.0.1", port: 8788, path: "/" },
      tailscale: { mode: "funnel", path: "/gmail-pubsub" },
    },
  },
}
```

## Cron

```json5
{
  cron: {
    enabled: true,
    store: "~/.openclaw/cron/jobs.json", // verify: docs say jobs.json, reference had store.json
    maxConcurrentRuns: 2,
    sessionRetention: "24h", // verify: in reference but not in docs page
    webhook: "", // deprecated fallback URL
    webhookToken: "", // optional bearer token for webhook
  },
}
```

- `OPENCLAW_SKIP_CRON=1` env var bypasses cron config entirely.

### Job fields

```json5
{
  name: "daily-report",
  jobId: "daily-report-1",
  enabled: true,
  description: "Generate daily summary",
  agentId: "main",
  sessionTarget: "cron:daily",
  wakeMode: "now", // now | next-heartbeat
  deleteAfterRun: false, // for one-shot jobs
  schedule: {
    kind: "every", // at | every | cron
    // at: "2026-03-01T09:00:00Z",   // for kind: "at"
    everyMs: 3600000,                 // for kind: "every"
    // expr: "0 9 * * *",            // for kind: "cron"
    tz: "America/New_York",           // IANA timezone
    staggerMs: 0,                     // default: up to 5m stagger for top-of-hour
  },
  payload: {
    // Option 1: systemEvent
    systemEvent: { text: "Run daily report" },
    // Option 2: agentTurn
    // agentTurn: {
    //   message: "Generate report",
    //   model: "openai/gpt-5.2-mini",
    //   thinking: "low", // off | minimal | low | medium | high | xhigh
    //   timeoutSeconds: 300,
    // },
  },
  deliver: {
    mode: "announce", // announce | webhook | none
    channel: "slack", // slack | discord | telegram | whatsapp | signal | imessage | mattermost | last
    to: "#reports",
    bestEffort: true,
  },
}
```

- One-shot (`at`) jobs disable after terminal run and do not retry.
- Retry backoff: 30s, 1m, 5m, 15m, 60m; resets after success.
- Run history: `~/.openclaw/cron/runs/<jobId>.jsonl` (auto-pruned).
- Telegram delivery targets: chat ID, explicit topic, shorthand, or prefixed formats.
```

## Discovery

### mDNS (Bonjour)
```json5
{ discovery: { mdns: { mode: "minimal" } } } // minimal | full | off
```

### Wide-area (DNS-SD)
```json5
{ discovery: { wideArea: { enabled: true } } }
```

## Canvas Host

```json5
{
  canvasHost: {
    enabled: true,
    root: "~/.openclaw/workspace/canvas",
    port: 18793,
    liveReload: true,
  },
}
```

## UI

```json5
{
  ui: {
    seamColor: "#FF4500",
    assistant: { name: "OpenClaw", avatar: "CB" },
  },
}
```

## Logging

```json5
{
  logging: {
    level: "info",
    file: "/tmp/openclaw/openclaw.log",
    consoleLevel: "info",
    consoleStyle: "pretty", // pretty | compact | json
    redactSensitive: "tools", // off | tools
    redactPatterns: ["sk-.*", "xoxb-.*"],
  },
}
```

## Memory

```json5
{
  memory: {
    backend: "sqlite", // sqlite | qmd
    citations: "auto", // auto | on | off
    qmd: {
      command: "qmd",
      searchMode: "query", // query | search | vsearch
      includeDefaultMemory: true,
      paths: [{ name: "docs", path: "~/notes", pattern: "**/*.md" }],
      sessions: {
        enabled: false,
        retentionDays: 30,
        exportDir: "~/.openclaw/memory/exports",
      },
      update: {
        interval: "1h",
        debounceMs: 5000,
        onBoot: true,
        waitForBootSync: false,
        embedInterval: "4h",
        commandTimeoutMs: 30000,
        updateTimeoutMs: 60000,
        embedTimeoutMs: 120000,
      },
      limits: {
        maxResults: 10,
        maxSnippetChars: 700,
        maxInjectedChars: 5000,
        timeoutMs: 10000,
      },
      scope: {
        default: "deny",
        rules: [{ action: "allow", match: { chatType: "direct" } }],
      },
    },
  },
}
```

- `backend`: `sqlite` (default, built-in) or `qmd` (external QMD command).
- `citations`: controls citation footers in memory search results.

## Wizard

Metadata written by `openclaw onboard` / `openclaw configure`. Read-only; do not edit manually.

```json5
{
  wizard: {
    lastRunAt: "2026-02-01T12:00:00.000Z",
    lastRunVersion: "2026.2.1",
    lastRunCommit: "abc1234",
    lastRunCommand: "onboard",
    lastRunMode: "interactive",
  },
}
```

## Update

```json5
{
  update: {
    checkOnStart: true, // false to suppress update-available hints on gateway startup
  },
}
```

## Meta

System-managed metadata. Updated automatically by OpenClaw.

```json5
{
  meta: {
    lastTouchedVersion: "2026.1.29",
  },
}
```

## Bridge (Removed)

The TCP bridge listener (`bridge.*`) has been removed. Legacy `bridge.*` config keys are no longer part of the schema -- validation fails until removed. Run `openclaw doctor --fix` to strip unknown keys.

## Config Includes

Split config into multiple files:

```json5
{
  gateway: { port: 18789 },
  agents: { $include: "./agents.json5" },
  broadcast: { $include: ["./clients/a.json5", "./clients/b.json5"] },
}
```

- Single file: replaces containing object.
- Array: deep-merged in order (later wins).
- Sibling keys: merged after includes.
- Nested: up to 10 levels deep.
- Paths: relative to including file.

### references/gateway.md

# Gateway Configuration Reference

## Table of Contents

- [Gateway Core](#gateway-core)
- [Auth](#auth)
- [Tailscale](#tailscale)
- [Control UI](#control-ui)
- [Remote Gateway](#remote-gateway)
- [Hot Reload](#hot-reload)
- [OpenAI-Compatible Endpoints](#openai-compatible-endpoints)
- [Multi-Instance Isolation](#multi-instance-isolation)

## Gateway Core

```json5
{
  gateway: {
    mode: "local", // local | remote
    port: 18789,
    bind: "loopback", // auto | loopback | lan | tailnet | custom
    controlUi: { enabled: true, basePath: "/openclaw" },
    auth: {
      mode: "token",
      token: "${OPENCLAW_GATEWAY_TOKEN}",
      allowTailscale: true,
    },
    tailscale: { mode: "serve", resetOnExit: false },
    remote: { url: "ws://gateway.tailnet:18789", token: "remote-token" },
    reload: { mode: "hybrid", debounceMs: 300 },
    trustedProxies: ["10.0.0.1"],
    tools: {
      deny: ["browser"],
      allow: ["gateway"],
    },
  },
}
```

- `mode`: `local` (run gateway) or `remote` (connect to remote gateway). Gateway refuses to start unless `local`.
- `port`: single multiplexed port for WS + HTTP. Precedence: `--port` > `OPENCLAW_GATEWAY_PORT` > `gateway.port` > `18789`.
- `bind`: `auto`, `loopback` (default), `lan` (`0.0.0.0`), `tailnet` (Tailscale IP only), or `custom`.

**Important:** `tailscale.mode: "serve"` requires `bind: "loopback"` — Tailscale serve handles external exposure.

## Auth

```json5
{
  gateway: {
    auth: {
      mode: "token", // token | password
      token: "${OPENCLAW_GATEWAY_TOKEN}",
      // password: "${OPENCLAW_GATEWAY_PASSWORD}",
      allowTailscale: true,
      rateLimit: {
        maxAttempts: 10,
        windowMs: 60000,
        lockoutMs: 300000,
        exemptLoopback: true,
      },
    },
  },
}
```

- Required by default. Non-loopback binds require a shared token/password.
- `allowTailscale: true`: Tailscale Serve identity headers satisfy auth (verified via `tailscale whois`). Defaults to `true` when `tailscale.mode = "serve"`.
- `rateLimit`: per client IP and per auth scope. Blocked attempts return `429` + `Retry-After`.

## Tailscale

```json5
{
  gateway: {
    tailscale: {
      mode: "off", // off | serve | funnel
      resetOnExit: false,
    },
  },
}
```

- `serve`: tailnet only, requires `bind: "loopback"`.
- `funnel`: public, requires auth.

## Control UI

```json5
{
  gateway: {
    controlUi: {
      enabled: true,
      basePath: "/openclaw",
      root: "",
      allowInsecureAuth: false,
      dangerouslyDisableDeviceAuth: false,
    },
  },
}
```

Accessible at `http://127.0.0.1:<port><basePath>/`.

## Remote Gateway

For nodes connecting TO a remote gateway:

```json5
{
  gateway: {
    mode: "remote",
    remote: {
      url: "wss://sallvain.tailaa9d14.ts.net",
      transport: "direct", // ssh | direct
      token: "${OPENCLAW_GATEWAY_TOKEN}",
      password: "${OPENCLAW_GATEWAY_PASSWORD}",
    },
  },
}
```

- `transport`: `ssh` (default) or `direct` (ws/wss).
- `remote.token` is for remote CLI calls only; does not enable local gateway auth.

## Hot Reload

The Gateway watches `~/.openclaw/openclaw.json` and applies changes automatically.

```json5
{
  gateway: {
    reload: {
      mode: "hybrid", // hybrid | hot | restart | off
      debounceMs: 300,
    },
  },
}
```

| Mode | Behavior |
|------|----------|
| `hybrid` (default) | Hot-applies safe changes, auto-restarts for critical ones |
| `hot` | Hot-applies safe changes only, logs warning when restart needed |
| `restart` | Restarts on any config change |
| `off` | Disables file watching |

### What needs a restart

| Category | Restart needed? |
|----------|----------------|
| Channels, agents, models, routing | No |
| Hooks, cron, heartbeat | No |
| Sessions, messages, tools, media | No |
| UI, logging, identity, bindings | No |
| Gateway server (port, bind, auth, tailscale) | **Yes** |
| Discovery, canvasHost, plugins | **Yes** |

## OpenAI-Compatible Endpoints

```json5
{
  gateway: {
    http: {
      endpoints: {
        chatCompletions: { enabled: true },
        responses: {
          enabled: true,
          maxUrlParts: 10,
          files: { urlAllowlist: ["*"] },
          images: { urlAllowlist: ["*"] },
        },
      },
    },
  },
}
```

## Multi-Instance Isolation

Run multiple gateways on one host:

```bash
OPENCLAW_CONFIG_PATH=~/.openclaw/a.json \
OPENCLAW_STATE_DIR=~/.openclaw-a \
openclaw gateway --port 19001
```

Convenience flags: `--dev` (port `19001`), `--profile <name>`.

- Minimum **20-port spacing** required between instances for derived ports.
- Derived port mappings: browser control at base+2, CDP at controlPort+9 through +108.
- `browser.cdpUrl` must not be pinned to same values on multiple instances.
- `browser.profiles.<name>.cdpPort` and `browser.profiles.<name>.cdpUrl` need per-instance separation.

## Troubleshooting

- `gateway.auth.token` is the correct key. Legacy `gateway.token` does **not** work as a replacement.
- `gateway.remote.url` CLI override doesn't fall back to stored credentials.
- Config permissions should be `600`.
- Podman deployment path: `~openclaw/.openclaw/openclaw.json`.
- Legacy config key migrations prevent other commands from running until `openclaw doctor` runs.
- WhatsApp auth is intentionally only migrated via `openclaw doctor`.

### Doctor

`openclaw doctor` validates and repairs configuration.

| Flag | Behavior |
|------|----------|
| `--yes` | Auto-approve non-destructive repairs |
| `--repair` | Attempt all repairs |
| `--repair --force` | Force-repair even when uncertain |
| `--non-interactive` | Skip refresh attempts and confirmation prompts |
| `--deep` | Extended validation checks |
| `--generate-gateway-token` | Generate a new gateway auth token |

**Checks performed:**
- Config file permissions (600) with security warning.
- Legacy config key migrations (e.g. `routing.allowFrom` -> `channels.whatsapp.allowFrom`, `routing.groupChat.*` -> `messages.groupChat.*`, `routing.queue` -> `messages.queue`, `routing.bindings` -> `bindings`, `routing.agents` -> `agents.list`).
- Multiple state directories cause history splitting warning.
- `models.providers.opencode` override warning for removable overrides.
- Runtime: Node.js required (Bun warning, version-manager paths flagged).

### references/session-messages.md

# Session & Messages Configuration Reference

## Table of Contents

- [Session](#session)
- [Messages](#messages)
- [Commands](#commands)
- [TTS](#tts)
- [Talk Mode](#talk-mode)

## Session

```json5
{
  session: {
    scope: "per-sender",
    dmScope: "main", // main | per-peer | per-channel-peer | per-account-channel-peer
    identityLinks: {
      alice: ["telegram:123456789", "discord:987654321012345678"],
    },
    reset: {
      mode: "daily", // daily | idle
      atHour: 4,
      idleMinutes: 60,
    },
    resetByType: {
      thread: { mode: "daily", atHour: 4 },
      direct: { mode: "idle", idleMinutes: 240 },
      group: { mode: "idle", idleMinutes: 120 },
    },
    resetByChannel: {
      whatsapp: { mode: "idle", idleMinutes: 120 },
      discord: { mode: "daily", atHour: 4 },
    },
    resetTriggers: ["/new", "/reset"],
    store: "~/.openclaw/agents/{agentId}/sessions/sessions.json",
    maintenance: {
      mode: "warn", // warn | enforce
      pruneAfter: "30d",
      maxEntries: 500,
      rotateBytes: "10mb",
    },
    agentToAgent: { maxPingPongTurns: 5 },
    sendPolicy: {
      rules: [{ action: "deny", match: { channel: "discord", chatType: "group" } }],
      default: "allow",
    },
  },
}
```

- `mainKey`: legacy field with default `"main"`. Runtime ignores it for session routing, but sandbox `mode: "non-main"` still references this value to determine main vs non-main sessions.

### dmScope

| Value | Behavior |
|-------|----------|
| `main` | All DMs share the main session |
| `per-peer` | Isolate by sender id across channels |
| `per-channel-peer` | Isolate per channel + sender (recommended for multi-user) |
| `per-account-channel-peer` | Isolate per account + channel + sender (recommended for multi-account) |

### identityLinks

Map canonical ids to provider-prefixed peers for cross-channel session sharing.

### reset

`daily` resets at `atHour` local time; `idle` resets after `idleMinutes`. When both `atHour` and `idleMinutes` are set in the same reset block, whichever expires first wins.

- **Deprecation:** `resetByType.dm` is an alias for `resetByType.direct`; prefer `direct`.

### sendPolicy

Match by `channel`, `chatType` (`direct|group|channel`), `keyPrefix`, or `rawKeyPrefix` (matches the full key including `agent:<id>:` prefix). First deny wins.

### Session key formats

| Pattern | Used for |
|---------|----------|
| `agent:<agentId>:main` | Main direct-chat session |
| `cron:<job.id>` | Cron job sessions |
| `hook:<uuid>` | Webhook-triggered sessions |
| `node-<nodeId>` | Node sessions |

### Security note

If your agent can receive DMs from **multiple people**, you should strongly consider enabling secure DM mode: set `dmScope` to `"per-channel-peer"` or `"per-account-channel-peer"`.

### Session transcripts

Stored at `~/.openclaw/agents/{agentId}/sessions/<SessionId>.jsonl`. Telegram topic variant: `<SessionId>-topic-<threadId>.jsonl`.

## Messages

```json5
{
  messages: {
    responsePrefix: "auto", // string, "auto", or ""
    ackReaction: "👀",
    ackReactionScope: "group-mentions", // group-mentions | group-all | direct | all
    removeAckAfterReply: false,
    queue: {
      mode: "collect", // steer | followup | collect | steer-backlog | steer+backlog | queue | interrupt
      debounceMs: 1000,
      cap: 20,
      drop: "summarize", // old | new | summarize
      byChannel: {
        whatsapp: "collect",
        telegram: "collect",
      },
    },
    inbound: {
      debounceMs: 2000,
      byChannel: {
        whatsapp: 5000,
        slack: 1500,
      },
    },
  },
}
```

### Response prefix template variables

| Variable | Description |
|----------|-------------|
| `{model}` | Short model name |
| `{modelFull}` | Full model identifier |
| `{provider}` | Provider name |
| `{thinkingLevel}` | Current thinking level |
| `{identity.name}` | Agent identity name |

### Inbound debounce

Batches rapid text-only messages from same sender. Media/attachments flush immediately. Control commands bypass debouncing.

- **Deprecation:** Legacy `messages.ackReaction` is superseded by per-channel `channels.<provider>.ackReaction`; the global key is still honored as fallback.

## Commands

```json5
{
  commands: {
    native: "auto",
    text: true,
    bash: false,
    bashForegroundMs: 2000,
    config: false,
    debug: false,
    restart: false,
    allowFrom: {
      "*": ["user1"],
      discord: ["user:123"],
    },
    useAccessGroups: true,
  },
}
```

- `native: "auto"` turns on native commands for Discord/Telegram, leaves Slack off.
- `bash: true` enables `! <cmd>` for host shell (requires `tools.elevated.enabled`).
- `config: true` enables `/config` (reads/writes `openclaw.json`).

## TTS

```json5
{
  messages: {
    tts: {
      auto: "always", // off | always | inbound | tagged
      mode: "final", // final | all
      provider: "elevenlabs",
      summaryModel: "openai/gpt-5.2-mini",
      maxTextLength: 4000,
      timeoutMs: 30000,
      prefsPath: "~/.openclaw/tts-prefs.json",
      modelOverrides: { enabled: false },
      elevenlabs: {
        apiKey: "${ELEVENLABS_API_KEY}",
        baseUrl: "https://api.elevenlabs.io",
        voiceId: "voice_id",
        modelId: "eleven_multilingual_v2",
        seed: 0,
        applyTextNormalization: "auto",
        languageCode: "",
        voiceSettings: {
          stability: 0.5,
          similarityBoost: 0.75,
          speed: 1.0,
          style: 0,
          useSpeakerBoost: true,
        },
      },
      openai: {
        apiKey: "${OPENAI_API_KEY}",
        model: "gpt-4o-mini-tts",
        voice: "alloy",
      },
    },
  },
}
```

## Talk Mode

```json5
{
  talk: {
    voiceId: "elevenlabs_voice_id",
    voiceAliases: {
      Clawd: "EXAVITQu4vr4xnSDxMaL",
      Roger: "CwhRBWXzGAHq8TQ4Fs17",
    },
    modelId: "eleven_v3",
    outputFormat: "mp3_44100_128",
    apiKey: "${ELEVENLABS_API_KEY}",
    interruptOnSpeech: true,
  },
}
```

### references/tools.md

# Tools Configuration Reference

## Table of Contents

- [Tool Profiles](#tool-profiles)
- [Tool Groups](#tool-groups)
- [Allow / Deny](#allow--deny)
- [By Provider](#by-provider)
- [Elevated Access](#elevated-access)
- [Exec](#exec)
- [Web Search and Fetch](#web-search-and-fetch)
- [Media](#media)
- [Agent-to-Agent](#agent-to-agent)
- [Subagents](#subagents)

## Tool Profiles

`tools.profile` sets a base allowlist:

| Profile | Includes |
|---------|----------|
| `minimal` | `session_status` only |
| `coding` | `group:fs`, `group:runtime`, `group:sessions`, `group:memory`, `image` |
| `messaging` | `group:messaging`, `sessions_list`, `sessions_history`, `sessions_send`, `session_status` |
| `full` | No restriction (same as unset) |

## Tool Groups

| Group | Tools |
|-------|-------|
| `group:runtime` | `exec`, `process` (`bash` is alias for `exec`) |
| `group:fs` | `read`, `write`, `edit`, `apply_patch` |
| `group:sessions` | `sessions_list`, `sessions_history`, `sessions_send`, `sessions_spawn`, `session_status` |
| `group:memory` | `memory_search`, `memory_get` |
| `group:web` | `web_search`, `web_fetch` |
| `group:ui` | `browser`, `canvas` |
| `group:automation` | `cron`, `gateway` |
| `group:messaging` | `message` |
| `group:nodes` | `nodes` |
| `group:openclaw` | All built-in tools (excludes provider plugins) |

## Allow / Deny

Global tool allow/deny policy (deny wins). Case-insensitive, supports `*` wildcards.

**Tool policy precedence chain:** Profile > Provider profile > Global policy > Provider policy > Agent policy > Provider agent policy > Sandbox policy > Subagent policy. Each level restricts further; earlier denials cannot be overridden.

```json5
{
  tools: {
    allow: ["exec", "process", "read", "write", "edit", "apply_patch"],
    deny: ["browser", "canvas"],
  },
}
```

## By Provider

Restrict tools for specific providers or models. Order: base profile > provider profile > allow/deny.

```json5
{
  tools: {
    profile: "coding",
    byProvider: {
      "google-antigravity": { profile: "minimal" },
      "openai/gpt-5.2": { allow: ["group:fs", "sessions_list"] },
    },
  },
}
```

## Elevated Access

Controls elevated (host) exec access:

```json5
{
  tools: {
    elevated: {
      enabled: true,
      allowFrom: {
        whatsapp: ["+15555550123"],
        discord: ["steipete", "1234567890123"],
      },
    },
  },
}
```

- Per-agent override can only further restrict.
- `/elevated on|off|ask|full` stores state per session.

## Exec

```json5
{
  tools: {
    exec: {
      backgroundMs: 10000,
      timeoutSec: 1800,
      cleanupMs: 1800000,
      notifyOnExit: true,
      applyPatch: {
        enabled: false,
        allowModels: ["gpt-5.2"],
      },
    },
  },
}
```

## Web Search and Fetch

```json5
{
  tools: {
    web: {
      search: {
        enabled: true,
        apiKey: "${BRAVE_API_KEY}",
        maxResults: 5,
        timeoutSeconds: 30,
        cacheTtlMinutes: 15,
      },
      fetch: {
        enabled: true,
        maxChars: 50000,
        maxCharsCap: 200000,
        timeoutSeconds: 30,
        cacheTtlMinutes: 15,
        userAgent: "custom-ua",
      },
    },
  },
}
```

## Media

Configures inbound media understanding (image/audio/video):

```json5
{
  tools: {
    media: {
      concurrency: 2,
      audio: {
        enabled: true,
        maxBytes: 20971520,
        scope: {
          default: "deny",
          rules: [{ action: "allow", match: { chatType: "direct" } }],
        },
        models: [
          { provider: "openai", model: "gpt-4o-mini-transcribe" },
          { type: "cli", command: "whisper", args: ["--model", "base", "{{MediaPath}}"] },
        ],
      },
      video: {
        enabled: true,
        maxBytes: 52428800,
        models: [{ provider: "google", model: "gemini-3-flash-preview" }],
      },
    },
  },
}
```

**Provider entry fields:** `provider`, `model`, `profile`, `capabilities` (image/audio/video).
**CLI entry fields:** `command`, `args`, `timeoutSeconds`, `maxChars`.

Failures fall back to the next entry.

### Media model template variables

| Variable | Description |
|----------|-------------|
| `{{MediaPath}}` | Local temp file path of the inbound media |
| `{{MediaDir}}` | Directory containing the media file |
| `{{MediaUrl}}` | Pseudo-URL for the inbound media |
| `{{MediaUrls}}` | All media URLs (multi-attachment) |
| `{{MediaPaths}}` | All media file paths (multi-attachment) |
| `{{MediaTypes}}` | MIME types of all media attachments |
| `{{Prompt}}` | The prompt/caption sent with the media |
| `{{MaxChars}}` | Maximum characters for output |
| `{{OutputDir}}` | Scratch directory created for this run |
| `{{OutputBase}}` | Scratch file base path (no extension) |
| `{{Transcript}}` | Transcription output (audio only) |

When sandbox is enabled, `MediaPath`/`MediaUrl` are rewritten to sandbox-relative paths like `media/inbound/<filename>`.

### Per-media-type config

Each media type (`image`, `audio`, `video`) supports:

| Key | Type | Description |
|-----|------|-------------|
| `enabled` | boolean | Enable/disable this media type |
| `prompt` | string | Default prompt for understanding |
| `maxChars` | number | Max output characters |
| `maxBytes` | number | Max file size in bytes |
| `timeoutSeconds` | number | Processing timeout |
| `language` | string | Language hint |
| `baseUrl` | string | Custom API base URL |
| `headers` | object | Custom HTTP headers |
| `providerOptions` | object | Provider-specific options (e.g., `deepgram`) |
| `attachments.mode` | string | `first` or `all` |
| `attachments.maxAttachments` | number | Max attachments to process |
| `attachments.prefer` | string | `first`, `last`, `path`, or `url` |
| `scope.default` | string | `allow` or `deny` |
| `scope.rules[]` | array | `{action, match}` rules (match by `chatType`: `direct`, `group`) |

**Model entry types:** `provider` (API) or `cli` (local command).

**Supported providers:** `openai`, `anthropic`, `google`, `groq`, `deepgram`, `minimax`.

## Agent-to-Agent

```json5
{
  tools: {
    agentToAgent: {
      enabled: false,
      allow: ["home", "work"],
    },
  },
}
```

## Subagents

```json5
{
  agents: {
    defaults: {
      subagents: {
        model: "minimax/MiniMax-M2.1",
        maxConcurrent: 1,
        archiveAfterMinutes: 60,
      },
    },
  },
}
```

- `model`: default model for spawned sub-agents. If omitted, inherits caller's model.
- Per-subagent tool policy: `tools.subagents.tools.allow` / `tools.subagents.tools.deny`.
- Per-agent sandbox tools: `agents.list[].tools.sandbox.tools` replaces global `tools.sandbox.tools`.

### snippets/errata.md

# OpenClaw Docs Errata

Known discrepancies between the local docs and actual runtime behavior. Always verify config keys against the gateway reload log before trusting docs blindly.

## Discord Streaming (channels/discord.md)
**Doc claims**: `channels.discord.streaming` supports `off | partial | block | progress`
**Reality**: Streaming preview is **Telegram-only** as of v2026.2.21-2. The concepts/streaming doc says: "Telegram preview streaming is the only partial-stream surface." The gateway config validator rejects `streaming` under `channels.discord`.
**Source**: Confirmed via Context7 `/openclaw/openclaw` — concepts/streaming.md explicitly states Telegram-only.

## Discord threadBindings (channels/discord.md)
**Doc claims**: `channels.discord.threadBindings` is a valid per-channel override
**Reality**: Thread bindings go under `session.threadBindings` (global). The gateway rejects `threadBindings` under `channels.discord` as an unrecognized key. The global `session.threadBindings` key works correctly.

## Validation Approach
When implementing config changes from docs:
1. Add keys one at a time
2. Check `tail /tmp/openclaw/openclaw.log | grep -i reload` after each change
3. If you see "Unrecognized key", the feature may not exist in this version or the doc is wrong
4. Use Context7 (`/openclaw/openclaw`) to cross-reference against the actual source repo
5. The `gateway/configuration-reference` doc is the most reliable local source of truth for config keys

### snippets/validated-configs.md

# Validated OpenClaw Config Snippets

All snippets verified against Context7 `/openclaw/openclaw` source and gateway runtime v2026.2.21-2.
Last validated: 2026-02-22.

---

## Agents & Models

### Model with Fallbacks
```json5
{
  agents: {
    defaults: {
      model: {
        primary: "anthropic/claude-sonnet-4-6",
        fallbacks: ["openai/gpt-5.3-codex"],
      },
      models: {
        "anthropic/claude-opus-4-6": { alias: "opus" },
        "anthropic/claude-haiku-4-5": { alias: "haiku" },
        "openai/gpt-5.3-codex": {},
      },
    },
  },
}
```

### Heartbeat
```json5
{
  agents: {
    defaults: {
      heartbeat: {
        every: "1h",            // 0m disables
        target: "discord",      // last | discord | telegram | whatsapp | none
        model: "anthropic/claude-haiku-4-5",
        activeHours: {
          start: "08:00",
          end: "23:00",
          timezone: "America/New_York",
        },
      },
    },
  },
}
```

### Compaction + Memory Flush
```json5
{
  agents: {
    defaults: {
      compaction: {
        mode: "safeguard",
        reserveTokensFloor: 20000,
        memoryFlush: {
          enabled: true,
          softThresholdTokens: 4000,
          systemPrompt: "Session nearing compaction. Store durable memories now.",
          prompt: "Write any lasting notes to memory/YYYY-MM-DD.md; reply with NO_REPLY if nothing to store.",
        },
      },
    },
  },
}
```

### Context Pruning
```json5
{
  agents: {
    defaults: {
      contextPruning: {
        mode: "cache-ttl",
        ttl: "1h",
        tools: {
          allow: ["exec", "read"],       // only prune these tool results
          deny: ["*memory*", "*image*"], // never prune these
        },
      },
    },
  },
}
```

### Memory Search (OpenAI Embeddings)
```json5
{
  agents: {
    defaults: {
      memorySearch: {
        provider: "openai",
        model: "text-embedding-3-small",
        sync: { watch: true },
        cache: { enabled: true, maxEntries: 50000 },
        query: {
          hybrid: {
            enabled: true,
            vectorWeight: 0.7,
            textWeight: 0.3,
            candidateMultiplier: 4,
            mmr: { enabled: true, lambda: 0.7 },
            temporalDecay: { enabled: true, halfLifeDays: 30 },
          },
        },
      },
    },
  },
}
// Requires OPENAI_API_KEY env var. Anthropic OAuth does NOT cover embeddings.
```

---

## Session Management

### Session Reset + Per-Type Overrides
```json5
{
  session: {
    dmScope: "per-channel-peer",
    reset: { mode: "idle", idleMinutes: 240 },
    resetByType: {
      direct: { mode: "idle", idleMinutes: 240 },
      group: { mode: "idle", idleMinutes: 120 },
      thread: { mode: "daily", atHour: 4 },
    },
    resetTriggers: ["/new", "/reset"],
    threadBindings: { enabled: true, ttlHours: 24 },
    maintenance: {
      mode: "enforce",    // warn | enforce
      pruneAfter: "7d",
      maxEntries: 500,
      rotateBytes: "10mb",
    },
    identityLinks: {
      frank: ["bluebubbles:+13479072901", "discord:sallvain"],
    },
  },
}
```

---

## Channels

### Discord
```json5
{
  channels: {
    discord: {
      enabled: true,
      token: "${DISCORD_BOT_TOKEN}",
      groupPolicy: "open",         // open | allowlist | disabled
      replyToMode: "first",        // off | first | all
      dmPolicy: "pairing",
      allowFrom: ["178012755612139520"],
      guilds: {
        "*": { requireMention: false },
      },
      actions: {
        reactions: true, messages: true, threads: true, pins: true,
        search: true, memberInfo: true, roleInfo: true, channelInfo: true,
        polls: true, stickers: true, voiceStatus: true, events: true,
        roles: false, moderation: false,
      },
      execApprovals: {
        enabled: true,
        approvers: ["178012755612139520"],
        target: "dm",              // dm | channel | both
        cleanupAfterResolve: true,
      },
    },
  },
}
// NOTE: streaming is Telegram-only. threadBindings goes under session, not channels.discord.
```

### BlueBubbles (iMessage)
```json5
{
  channels: {
    bluebubbles: {
      enabled: true,
      serverUrl: "http://100.x.x.x:1234",
      password: "${BLUEBUBBLES_PASSWORD}",
      dmPolicy: "allowlist",
      allowFrom: ["+13479072901", "+15072611693"],
      groupPolicy: "allowlist",
    },
  },
}
```

---

## Gateway

### Local + Tailscale Funnel
```json5
{
  gateway: {
    port: 18789,
    mode: "local",
    bind: "loopback",
    auth: {
      mode: "password",           // token | password | trusted-proxy
      password: "${OPENCLAW_GATEWAY_PASSWORD}",
      allowTailscale: true,
      rateLimit: {
        maxAttempts: 10,
        windowMs: 60000,
        lockoutMs: 300000,
        exemptLoopback: true,
      },
    },
    tailscale: {
      mode: "funnel",             // off | serve | funnel
      resetOnExit: false,
    },
    controlUi: { enabled: true, basePath: "/openclaw" },
  },
}
// funnel mode requires auth.mode = "password"
```

---

## Tools

### Tool Allow/Deny + Loop Detection
```json5
{
  tools: {
    allow: ["exec", "process", "read", "write", "edit", "message",
            "sessions_send", "sessions_list", "sessions_history",
            "sessions_spawn", "session_status"],
    deny: ["browser"],
    exec: {
      backgroundMs: 10000,
      timeoutSec: 1800,
      cleanupMs: 1800000,
      notifyOnExit: true,
    },
    loopDetection: {
      enabled: true,
      historySize: 30,
      warningThreshold: 10,
      criticalThreshold: 20,
      globalCircuitBreakerThreshold: 30,
      detectors: {
        genericRepeat: true,
        knownPollNoProgress: true,
        pingPong: true,
      },
    },
    web: {
      search: { enabled: true, apiKey: "${BRAVE_API_KEY}" },
      fetch: { enabled: true },
    },
    elevated: {
      enabled: true,
      allowFrom: { discord: ["178012755612139520"] },
    },
  },
}
```

### Exec Approvals (top-level)
```json5
{
  approvals: {
    exec: {
      enabled: true,
      mode: "session",            // session | targets | both
      agentFilter: ["main"],
      sessionFilter: ["discord"],
    },
  },
}
```

---

## Automation

### Hooks + Gmail
```json5
{
  hooks: {
    enabled: true,
    token: "${OPENCLAW_HOOK_TOKEN}",
    path: "/hooks",
    defaultSessionKey: "hook:ingress",
    allowRequestSessionKey: false,
    allowedSessionKeyPrefixes: ["hook:"],
    presets: ["gmail"],
    mappings: [
      {
        match: { path: "gmail" },
        action: "agent",
        name: "Gmail",
        wakeMode: "next-heartbeat",
        sessionKey: "hook:gmail-personal",
        messageTemplate: "From: {{messages[0].from}}\nSubject: {{messages[0].subject}}\n{{messages[0].body}}",
        deliver: true,
        channel: "discord",
        to: "channel:1234567890",  // Discord channel ID with channel: prefix
      },
    ],
    gmail: {
      model: "anthropic/claude-haiku-4-5",
      thinking: "off",
      account: "user@gmail.com",
      label: "INBOX",
      topic: "projects/<project-id>/topics/gmail-watch",
      subscription: "gmail-push",
      pushToken: "<shared-push-token>",
      hookUrl: "http://127.0.0.1:18789/hooks/gmail",
      includeBody: true,
      maxBytes: 20000,
      renewEveryMinutes: 60,
      serve: { bind: "127.0.0.1", port: 8788, path: "/" },
      tailscale: { mode: "funnel", path: "/gmail" },
    },
  },
}
// Discord targets MUST use channel:<id> prefix — bare IDs fail silently.
// wakeMode "next-heartbeat" prevents iMessage spam from main session summaries.
```

### Cron
```json5
{
  cron: {
    enabled: true,
    maxConcurrentRuns: 2,
    sessionRetention: "7d",       // duration string or false
  },
}
```

### Cron Job (CLI)
```bash
openclaw cron add \
  --name "Morning briefing" \
  --cron "0 8 * * *" \
  --tz "America/New_York" \
  --session isolated \
  --message "Summarize overnight updates." \
  --model "anthropic/claude-haiku-4-5" \
  --announce \
  --channel discord \
  --to "channel:1234567890"
```

---

## Logging

```json5
{
  logging: {
    level: "info",               // info | debug | trace
    file: "/tmp/openclaw/openclaw.log",
    consoleLevel: "info",
    redactSensitive: "tools",    // off | tools
  },
}
```

---

## QMD Memory Backend (Experimental)

```json5
{
  memory: {
    backend: "qmd",
    citations: "auto",           // auto | on | off
    qmd: {
      includeDefaultMemory: true,
      update: { interval: "5m", debounceMs: 15000, onBoot: true, waitForBootSync: false },
      limits: { maxResults: 6, timeoutMs: 4000 },
      scope: {
        default: "deny",
        rules: [{ action: "allow", match: { chatType: "direct" } }],
      },
    },
  },
}
// Requires: bun + qmd CLI on PATH. Falls back to built-in SQLite if QMD fails.
```

---

## Known Gotchas

- `channels.discord.streaming` — **Telegram-only**. Rejected under Discord.
- `channels.discord.threadBindings` — goes under `session.threadBindings` (global), not per-channel.
- Discord `to` targets need `channel:<id>` prefix — bare IDs fail silently.
- `hooks.gmail` only supports one account. Additional accounts need separate `gog gmail watch serve` systemd services.
- `gateway.tailscale.mode: "funnel"` requires `gateway.auth.mode: "password"`.
- `GOG_KEYRING_PASSWORD` must be in gateway service env for Gmail watch to decrypt OAuth tokens.
- See `./snippets/errata.md` for full errata list.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sallvainian",
  "slug": "clawdocs-improved",
  "displayName": "Clawdocs Improved",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771793178484,
    "commit": "https://github.com/openclaw/skills/commit/4637a41b6461fbdcfd3d77609597f51ac692a90f"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "clawdocs-improved",
  "version": "1.3.0",
  "description": "OpenClaw documentation expert with validated config snippets, errata tracking, Context7 cross-referencing, and decision tree navigation",
  "main": "SKILL.md",
  "keywords": ["openclaw", "documentation", "help", "docs", "config"],
  "author": "Sallvainian",
  "license": "MIT"
}
```

### scripts/_common.sh

```shell
#!/bin/bash
# Shared library for clawddocs scripts
# Sources: constants, cache helpers, llms.txt parsing

DOCS_BASE="https://docs.openclaw.ai"
LLMS_URL="${DOCS_BASE}/llms.txt"
CACHE_DIR="${HOME}/.openclaw/cache/clawddocs"
CACHE_DOCS="${CACHE_DIR}/docs"
CACHE_INDEX="${CACHE_DIR}/index"
CACHE_SNAPSHOTS="${CACHE_DIR}/snapshots"
CACHE_TTL=3600          # 1 hour default
INDEX_CACHE_TTL=86400   # 24 hours for fetched docs
RECENT_CACHE_TTL=21600  # 6 hours for Last-Modified headers

ensure_cache_dir() {
  mkdir -p "${CACHE_DOCS}" "${CACHE_INDEX}" "${CACHE_SNAPSHOTS}"
}

# Check if a cached file is still fresh
# Usage: is_fresh <file> [ttl_seconds]
is_fresh() {
  local file="$1"
  local ttl="${2:-$CACHE_TTL}"
  [[ -f "$file" ]] || return 1
  local age=$(( $(date +%s) - $(stat -c %Y "$file" 2>/dev/null || echo 0) ))
  (( age < ttl ))
}

# Fetch llms.txt with caching and stale fallback
fetch_llms() {
  ensure_cache_dir
  local llms_cache="${CACHE_DIR}/llms.txt"
  if is_fresh "$llms_cache" "$CACHE_TTL"; then
    cat "$llms_cache"
    return 0
  fi
  local tmp="${llms_cache}.tmp"
  if curl -sfL --max-time 15 "$LLMS_URL" -o "$tmp" 2>/dev/null; then
    mv "$tmp" "$llms_cache"
    cat "$llms_cache"
  elif [[ -f "$llms_cache" ]]; then
    echo "[warn] Network failed, using stale cache" >&2
    cat "$llms_cache"
  else
    echo "[error] Cannot fetch llms.txt and no cache available" >&2
    return 1
  fi
}

# Parse llms.txt into tab-separated: title<TAB>url<TAB>category<TAB>path
parse_llms_entries() {
  fetch_llms | grep -E '^\- \[' | sed -E 's/^- \[([^]]+)\]\(([^)]+)\).*/\1\t\2/' | while IFS=$'\t' read -r title url; do
    local path="${url#${DOCS_BASE}/}"
    path="${path%.md}"
    local category="${path%%/*}"
    [[ "$path" == */* ]] || category="root"
    printf '%s\t%s\t%s\t%s\n' "$title" "$url" "$category" "$path"
  done
}

# Human-readable file size
human_size() {
  local bytes="$1"
  if (( bytes >= 1048576 )); then
    echo "$(( bytes / 1048576 ))M"
  elif (( bytes >= 1024 )); then
    echo "$(( bytes / 1024 ))K"
  else
    echo "${bytes}B"
  fi
}

# Human-readable age
human_age() {
  local seconds="$1"
  if (( seconds >= 86400 )); then
    echo "$(( seconds / 86400 ))d ago"
  elif (( seconds >= 3600 )); then
    echo "$(( seconds / 3600 ))h ago"
  elif (( seconds >= 60 )); then
    echo "$(( seconds / 60 ))m ago"
  else
    echo "${seconds}s ago"
  fi
}
```

### scripts/build-index.sh

```shell
#!/bin/bash
# Full-text index: fetch all docs, build searchable index, query it
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "${SCRIPT_DIR}/_common.sh"

RATE_LIMIT_MS=200  # ms between requests during fetch

do_fetch() {
  ensure_cache_dir
  echo "Fetching all doc pages from ${DOCS_BASE}..."

  local count=0
  local total=0
  local skipped=0
  local failed=0

  # Collect all paths
  local paths=()
  while IFS=$'\t' read -r title url category path; do
    paths+=("${path}.md")
    total=$(( total + 1 ))
  done < <(parse_llms_entries)

  echo "Found ${total} pages to fetch"
  echo

  for rel_path in "${paths[@]}"; do
    local cache_file="${CACHE_DOCS}/${rel_path}"
    local cache_subdir="$(dirname "$cache_file")"
    mkdir -p "$cache_subdir"

    # Skip if recently cached
    if is_fresh "$cache_file" "$INDEX_CACHE_TTL"; then
      skipped=$(( skipped + 1 ))
      continue
    fi

    local url="${DOCS_BASE}/${rel_path}"
    local tmp="${cache_file}.tmp.$$"

    count=$(( count + 1 ))
    printf "\r[%d/%d] Fetching %-50s" "$count" "$(( total - skipped ))" "$rel_path"

    if curl -sfL --max-time 30 -o "$tmp" "$url" 2>/dev/null; then
      mv "$tmp" "$cache_file"
    else
      rm -f "$tmp"
      failed=$(( failed + 1 ))
    fi

    # Rate limit
    sleep "$(echo "scale=3; ${RATE_LIMIT_MS}/1000" | bc)"
  done

  echo
  echo
  echo "Fetch complete: $count downloaded, $skipped cached (fresh), $failed failed"
}

do_build() {
  ensure_cache_dir
  local index_file="${CACHE_INDEX}/fulltext.tsv"
  echo "Building full-text index..."

  local tmp="${index_file}.tmp.$$"
  local page_count=0

  find "$CACHE_DOCS" -type f -name '*.md' | sort | while read -r filepath; do
    local rel_path="${filepath#${CACHE_DOCS}/}"
    rel_path="${rel_path%.md}"
    # Output: path<TAB>line_content (one line per line of content)
    while IFS= read -r line; do
      [[ -z "$line" ]] && continue
      printf '%s\t%s\n' "$rel_path" "$line"
    done < "$filepath"
    page_count=$(( page_count + 1 ))
  done > "$tmp"

  mv "$tmp" "$index_file"
  local lines=$(wc -l < "$index_file")
  local size=$(stat -c %s "$index_file")
  echo "Index built: ${lines} lines from $(find "$CACHE_DOCS" -type f -name '*.md' | wc -l) pages ($(human_size $size))"
}

do_search() {
  local query="$*"
  if [[ -z "$query" ]]; then
    echo "Usage: build-index.sh search <query>"
    exit 1
  fi

  local index_file="${CACHE_INDEX}/fulltext.tsv"
  if [[ ! -f "$index_file" ]]; then
    echo "[error] Full-text index not built. Run: build-index.sh fetch && build-index.sh build"
    exit 1
  fi

  echo "Full-text search: ${query}"
  echo "================================"
  echo

  # Rank by hit count per page
  echo "-- Pages ranked by relevance --"
  grep -i "$query" "$index_file" | cut -f1 | sort | uniq -c | sort -rn | head -20 | while read -r count path; do
    printf "  %3d hits  /%s\n" "$count" "$path"
  done

  echo
  echo "-- Context from top results --"
  local top_path=$(grep -i "$query" "$index_file" | cut -f1 | sort | uniq -c | sort -rn | head -1 | awk '{print $2}')
  if [[ -n "$top_path" ]]; then
    echo "  [/${top_path}]"
    grep -i "$query" "$index_file" | awk -F'\t' -v p="$top_path" '$1 == p {print "    " $2}' | head -10
  fi
}

case "$1" in
  fetch)  do_fetch ;;
  build)  do_build ;;
  search)
    shift
    do_search "$@"
    ;;
  *)
    echo "Usage: build-index.sh {fetch|build|search <query>}"
    echo
    echo "  fetch   Download all doc pages (rate-limited, 24h cache)"
    echo "  build   Build full-text search index from cached pages"
    echo "  search  Search the index by keyword"
    exit 1
    ;;
esac
```

### scripts/cache.sh

```shell
#!/bin/bash
# Cache management for clawddocs
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "${SCRIPT_DIR}/_common.sh"

show_status() {
  ensure_cache_dir
  echo "Cache directory: ${CACHE_DIR}"
  echo "================================"

  # llms.txt cache
  local llms_cache="${CACHE_DIR}/llms.txt"
  if [[ -f "$llms_cache" ]]; then
    local age=$(( $(date +%s) - $(stat -c %Y "$llms_cache") ))
    local size=$(stat -c %s "$llms_cache")
    local fresh="STALE"
    (( age < CACHE_TTL )) && fresh="FRESH"
    echo "llms.txt:    $(human_size $size)  $(human_age $age)  [${fresh}]"
  else
    echo "llms.txt:    (not cached)"
  fi

  # Docs cache
  if [[ -d "$CACHE_DOCS" ]]; then
    local doc_count=$(find "$CACHE_DOCS" -type f -name '*.md' 2>/dev/null | wc -l)
    local doc_size=$(du -sb "$CACHE_DOCS" 2>/dev/null | cut -f1)
    echo "docs/:       ${doc_count} files  $(human_size ${doc_size:-0})"
    if (( doc_count > 0 )); then
      local oldest_age=$(( $(date +%s) - $(find "$CACHE_DOCS" -type f -printf '%T@\n' 2>/dev/null | sort -n | head -1 | cut -d. -f1) ))
      local newest_age=$(( $(date +%s) - $(find "$CACHE_DOCS" -type f -printf '%T@\n' 2>/dev/null | sort -rn | head -1 | cut -d. -f1) ))
      echo "             oldest: $(human_age $oldest_age)  newest: $(human_age $newest_age)"
    fi
  else
    echo "docs/:       (empty)"
  fi

  # Index cache
  if [[ -d "$CACHE_INDEX" ]]; then
    local idx_file="${CACHE_INDEX}/fulltext.tsv"
    if [[ -f "$idx_file" ]]; then
      local idx_size=$(stat -c %s "$idx_file")
      local idx_age=$(( $(date +%s) - $(stat -c %Y "$idx_file") ))
      local idx_lines=$(wc -l < "$idx_file")
      echo "index/:      $(human_size $idx_size)  ${idx_lines} lines  $(human_age $idx_age)"
    else
      echo "index/:      (not built)"
    fi
  else
    echo "index/:      (empty)"
  fi

  # Snapshots
  if [[ -d "$CACHE_SNAPSHOTS" ]]; then
    local snap_count=$(find "$CACHE_SNAPSHOTS" -type f 2>/dev/null | wc -l)
    echo "snapshots/:  ${snap_count} snapshots"
  else
    echo "snapshots/:  (none)"
  fi

  echo
  local total_size=$(du -sb "$CACHE_DIR" 2>/dev/null | cut -f1)
  echo "Total cache: $(human_size ${total_size:-0})"
}

do_refresh() {
  ensure_cache_dir
  echo "Refreshing llms.txt cache..."
  local llms_cache="${CACHE_DIR}/llms.txt"
  rm -f "$llms_cache"
  if fetch_llms > /dev/null; then
    echo "Done. $(wc -l < "$llms_cache") lines cached."
  else
    echo "Refresh failed."
    exit 1
  fi
}

do_clear() {
  echo "Clearing all caches..."
  rm -rf "${CACHE_DIR:?}/"*
  ensure_cache_dir
  echo "Cache cleared."
}

case "${1:-status}" in
  status)  show_status ;;
  refresh) do_refresh ;;
  clear)   do_clear ;;
  *)
    echo "Usage: cache.sh {status|refresh|clear}"
    exit 1
    ;;
esac
```

### scripts/fetch-doc.sh

```shell
#!/bin/bash
# Fetch a specific doc page and output raw markdown
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "${SCRIPT_DIR}/_common.sh"

if [[ -z "$1" ]]; then
  echo "Usage: fetch-doc.sh <path>"
  echo "Example: fetch-doc.sh gateway/configuration"
  echo "         fetch-doc.sh channels/discord"
  exit 1
fi

ensure_cache_dir

# Normalize path: strip leading /, ensure .md suffix
path="$1"
path="${path#/}"
[[ "$path" == *.md ]] || path="${path}.md"

url="${DOCS_BASE}/${path}"
cache_file="${CACHE_DOCS}/${path}"
cache_dir="$(dirname "$cache_file")"
mkdir -p "$cache_dir"

# Use cache if fresh
if is_fresh "$cache_file" "$CACHE_TTL"; then
  cat "$cache_file"
  exit 0
fi

# Fetch with atomic write
tmp="${cache_file}.tmp.$$"
http_code=$(curl -sfL --max-time 30 -o "$tmp" -w '%{http_code}' "$url" 2>/dev/null)

if [[ "$http_code" == "200" ]] && [[ -s "$tmp" ]]; then
  mv "$tmp" "$cache_file"
  cat "$cache_file"
elif [[ -f "$cache_file" ]]; then
  rm -f "$tmp"
  echo "[warn] Fetch failed (HTTP ${http_code}), using stale cache" >&2
  cat "$cache_file"
else
  rm -f "$tmp"
  echo "[error] Failed to fetch ${url} (HTTP ${http_code})" >&2
  echo "Check path with: ./sitemap.sh | grep <keyword>" >&2
  exit 1
fi
```

### scripts/recent.sh

```shell
#!/bin/bash
# Show recently modified documentation pages
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "${SCRIPT_DIR}/_common.sh"

DAYS=${1:-7}
ensure_cache_dir

HEADERS_CACHE="${CACHE_DIR}/last-modified.tsv"

echo "Checking for docs modified in the last ${DAYS} days..."
echo "================================"
echo

threshold=$(date -d "-${DAYS} days" +%s 2>/dev/null || date -v-${DAYS}d +%s 2>/dev/null)

# Use cached headers if fresh (6h TTL)
if is_fresh "$HEADERS_CACHE" "$RECENT_CACHE_TTL"; then
  echo "(using cached Last-Modified headers)"
  echo
else
  echo "Fetching Last-Modified headers (this may take a moment)..."
  echo

  tmp="${HEADERS_CACHE}.tmp.$$"
  > "$tmp"

  while IFS=$'\t' read -r title url category path; do
    full_url="${DOCS_BASE}/${path}.md"
    last_mod=$(curl -sI --max-time 10 "$full_url" 2>/dev/null | grep -i 'last-modified' | sed 's/[Ll]ast-[Mm]odified: //' | tr -d '\r')
    if [[ -n "$last_mod" ]]; then
      epoch=$(date -d "$last_mod" +%s 2>/dev/null || date -jf '%a, %d %b %Y %H:%M:%S %Z' "$last_mod" +%s 2>/dev/null)
      [[ -n "$epoch" ]] && printf '%s\t%s\t%s\t%s\n' "$epoch" "$last_mod" "$path" "$title" >> "$tmp"
    fi
    sleep 0.1
  done < <(parse_llms_entries)

  mv "$tmp" "$HEADERS_CACHE"
fi

# Filter and display recent docs
match_count=0
sort -rn "$HEADERS_CACHE" | while IFS=$'\t' read -r epoch date path title; do
  if [[ -n "$threshold" ]] && (( epoch >= threshold )); then
    printf "  %-12s %-40s /%s\n" "$(date -d "@${epoch}" '+%Y-%m-%d' 2>/dev/null || date -r "$epoch" '+%Y-%m-%d' 2>/dev/null)" "$title" "$path"
    match_count=$(( match_count + 1 ))
  fi
done

if (( match_count == 0 )); then
  echo "(no docs modified in the last ${DAYS} days, or Last-Modified headers not available)"
fi

echo
echo "Note: Depends on server providing Last-Modified headers."
echo "Headers cached for 6 hours. Run 'cache.sh clear' to force refresh."
```

### scripts/search.sh

```shell
#!/bin/bash
# Search docs by keyword in titles and paths
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "${SCRIPT_DIR}/_common.sh"

if [[ -z "$1" ]]; then
  echo "Usage: search.sh <keyword> [keyword2 ...]"
  echo "Searches doc titles, paths, and full-text index (if built)"
  exit 1
fi

query="$*"
ensure_cache_dir

echo "Searching for: ${query}"
echo "================================"

# Search titles and paths from llms.txt
echo
echo "-- Title/Path matches --"
match_count=0
while IFS=$'\t' read -r title url category path; do
  combined="${title} ${path}"
  if echo "$combined" | grep -qi "$query"; then
    printf "  %-40s /%s\n" "$title" "$path"
    match_count=$(( match_count + 1 ))
  fi
done < <(parse_llms_entries)

if (( match_count == 0 )); then
  echo "  (no matches in titles/paths)"
fi

# Search full-text index if available
index_file="${CACHE_INDEX}/fulltext.tsv"
if [[ -f "$index_file" ]]; then
  echo
  echo "-- Full-text index matches --"
  ft_results=$(grep -i "$query" "$index_file" | cut -f1 | sort | uniq -c | sort -rn | head -20)
  if [[ -n "$ft_results" ]]; then
    echo "$ft_results" | while read -r count path; do
      printf "  %3d hits  /%s\n" "$count" "$path"
    done
  else
    echo "  (no full-text matches)"
  fi
else
  echo
  echo "(full-text index not built -- run build-index.sh fetch && build-index.sh build)"
fi

echo
echo "Total title/path matches: ${match_count}"
```

### scripts/sitemap.sh

```shell
#!/bin/bash
# Display documentation sitemap grouped by category
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "${SCRIPT_DIR}/_common.sh"

ensure_cache_dir

echo "OpenClaw Documentation Sitemap"
echo "Source: ${LLMS_URL}"
echo "================================"
echo

# Collect entries into a temp file for multi-pass processing
tmpfile=$(mktemp)
parse_llms_entries > "$tmpfile"

# Get ordered list of categories
categories=()
while IFS=$'\t' read -r title url category path; do
  found=0
  for c in "${categories[@]}"; do
    [[ "$c" == "$category" ]] && found=1 && break
  done
  (( found == 0 )) && categories+=("$category")
done < "$tmpfile"

total=0
for cat in "${categories[@]}"; do
  # Count pages in this category
  count=$(awk -F'\t' -v c="$cat" '$3 == c' "$tmpfile" | wc -l)
  total=$(( total + count ))

  printf "%-20s (%d pages)\n" "/${cat}/" "$count"

  # List pages in category
  while IFS=$'\t' read -r title url category path; do
    printf "  %-40s %s\n" "$title" "$path"
  done < <(awk -F'\t' -v c="$cat" '$3 == c' "$tmpfile")

  echo
done

rm -f "$tmpfile"

echo "================================"
echo "Total: ${total} pages across ${#categories[@]} categories"
```

### scripts/track-changes.sh

```shell
#!/bin/bash
# Track changes to documentation over time
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "${SCRIPT_DIR}/_common.sh"

ensure_cache_dir

do_snapshot() {
  local datestamp=$(date +%Y-%m-%d_%H%M%S)
  local snapshot_file="${CACHE_SNAPSHOTS}/${datestamp}.txt"

  echo "Creating snapshot: ${datestamp}"
  parse_llms_entries | cut -f4 | sort > "$snapshot_file"
  local count=$(wc -l < "$snapshot_file")
  echo "Saved ${count} page paths to ${snapshot_file}"
}

do_list() {
  echo "Documentation snapshots"
  echo "================================"
  local count=0
  for f in "${CACHE_SNAPSHOTS}"/*.txt; do
    [[ -f "$f" ]] || continue
    local name=$(basename "$f" .txt)
    local pages=$(wc -l < "$f")
    printf "  %-25s %d pages\n" "$name" "$pages"
    count=$(( count + 1 ))
  done
  if (( count == 0 )); then
    echo "  (no snapshots — run: track-changes.sh snapshot)"
  else
    echo
    echo "Total: ${count} snapshots"
  fi
}

do_since() {
  local since_date="$1"
  if [[ -z "$since_date" ]]; then
    echo "Usage: track-changes.sh since <date>"
    echo "Example: track-changes.sh since 2026-02-01"
    exit 1
  fi

  # Find nearest snapshot on or before the given date
  local best_snapshot=""
  for f in "${CACHE_SNAPSHOTS}"/*.txt; do
    [[ -f "$f" ]] || continue
    local snap_date=$(basename "$f" .txt | cut -d_ -f1)
    if [[ "$snap_date" < "$since_date" ]] || [[ "$snap_date" == "$since_date" ]]; then
      best_snapshot="$f"
    fi
  done

  if [[ -z "$best_snapshot" ]]; then
    echo "[error] No snapshot found on or before ${since_date}"
    echo "Available snapshots:"
    do_list
    exit 1
  fi

  echo "Comparing current state against snapshot: $(basename "$best_snapshot" .txt)"
  echo "================================"
  echo

  # Get current state
  local current=$(mktemp)
  parse_llms_entries | cut -f4 | sort > "$current"

  # Compare
  local added=$(comm -13 "$best_snapshot" "$current")
  local removed=$(comm -23 "$best_snapshot" "$current")

  if [[ -n "$added" ]]; then
    echo "++ Added pages:"
    echo "$added" | while read -r path; do
      echo "  + /${path}"
    done
    echo
  fi

  if [[ -n "$removed" ]]; then
    echo "-- Removed pages:"
    echo "$removed" | while read -r path; do
      echo "  - /${path}"
    done
    echo
  fi

  if [[ -z "$added" ]] && [[ -z "$removed" ]]; then
    echo "No page additions or removals detected."
  fi

  local added_count=$(echo "$added" | grep -c . 2>/dev/null || echo 0)
  local removed_count=$(echo "$removed" | grep -c . 2>/dev/null || echo 0)
  echo "Summary: +${added_count} added, -${removed_count} removed"

  rm -f "$current"
}

case "$1" in
  snapshot) do_snapshot ;;
  list)     do_list ;;
  since)
    shift
    do_since "$@"
    ;;
  *)
    echo "Usage: track-changes.sh {snapshot|list|since <date>}"
    echo
    echo "  snapshot   Save current page list as a timestamped snapshot"
    echo "  list       Show all saved snapshots"
    echo "  since      Compare current state against a snapshot date"
    exit 1
    ;;
esac
```

