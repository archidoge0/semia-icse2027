---
name: search-openclaw-docs
description: MANDATORY before any openclaw.json changes. Prevents config breakage via embedded anti-patterns and correct patterns. Use when configuring OpenClaw (bindings, channels, sessions, cron, heartbeat) or troubleshooting config issues.
metadata:
  openclaw:
    emoji: "📚"
    homepage: https://github.com/karmanverma/search-openclaw-docs
    requires:
      bins: ["node"]
    install:
      - id: "deps"
        kind: "npm"
        package: "better-sqlite3"
        label: "Install better-sqlite3 (SQLite bindings)"
    postInstall: "node scripts/docs-index.js rebuild"
---

# OpenClaw Documentation Search + Config Patterns

**MANDATORY before changing `openclaw.json`** - Embedded patterns prevent silent config breakage.

**Two modes:**
1. **Embedded references** (instant) - Common config patterns with anti-patterns
2. **Doc search** (fallback) - Full OpenClaw documentation index

---

## 🚨 CRITICAL: Read AGENTS.md First

Before using this skill:

```bash
cat ~/.openclaw/skills/search-openclaw-docs/AGENTS.md
```

**Contains:**
- Mandatory workflow for config changes
- Decision tree (which reference to read)
- Critical anti-patterns overview
- When NOT to use this skill

---

## Decision Tree

| Task | Action |
|------|--------|
| Adding/removing agent bindings | Read `references/config-bindings.md` |
| Enabling/disabling channels | Read `references/config-channel-management.md` |
| Session reset tuning | Read `references/config-session-reset.md` |
| Heartbeat configuration | Read `references/config-heartbeat.md` |
| Cron job setup | Read `references/config-cron.md` |
| Config broke after patch | Read `references/troubleshooting-config-breaks.md` |
| Best practices overview | Read `references/best-practices-config.md` |
| Migration (2026.2.9) | Read `references/migration-2026-2-9.md` |
| Other config questions | Search docs (see below) |

---

## Embedded References (8 files)

**Config Patterns:**
- `config-bindings.md` - Agent routing (CRITICAL)
- `config-channel-management.md` - Enable/disable channels (CRITICAL)
- `config-session-reset.md` - Session lifetime policies (HIGH)
- `config-heartbeat.md` - Proactive monitoring (MEDIUM)
- `config-cron.md` - Scheduled tasks (MEDIUM)

**Support:**
- `troubleshooting-config-breaks.md` - Fix broken configs (CRITICAL)
- `best-practices-config.md` - Safe patterns (HIGH)
- `migration-2026-2-9.md` - Version updates (MEDIUM)

**Each reference contains:**
- ✅ Correct pattern
- ❌ Common anti-patterns
- Why it breaks
- Examples

---

## When to Use

| Scenario | Action |
|----------|--------|
| Before editing `openclaw.json` | ✅ Read relevant reference first |
| Config changes not working | ✅ Read troubleshooting reference |
| Learning OpenClaw config | ✅ Read best practices reference |
| Personal memory/context | ❌ Use `memory_search` instead |
| Supabase/database work | ❌ Use `supabase-postgres-best-practices` |
| Next.js code patterns | ❌ Use `next-best-practices` |

---

## Doc Search (Fallback)

For topics not in references, search full docs:

```bash
# Search
node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-search.js "discord requireMention"

# Check index health
node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-status.js

# Rebuild (after OpenClaw update)
node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-index.js rebuild
```

## Usage Examples

```bash
# Config question
node scripts/docs-search.js "discord requireMention"

# Troubleshooting  
node scripts/docs-search.js "webhook not working"

# More results
node scripts/docs-search.js "providers" --top=5

# JSON output
node scripts/docs-search.js "heartbeat" --json
```

## Output Format

```
🔍 Query: discord only respond when mentioned

🎯 Best match:
   channels/discord.md
   "Discord (Bot API)"
   Keywords: discord, requiremention
   Score: 0.70

📄 Also relevant:
   concepts/groups.md (0.66)

💡 Read with:
   cat /usr/lib/node_modules/openclaw/docs/channels/discord.md
```

## How It Works

- FTS5 keyword matching on titles, headers, config keys
- Handles camelCase terms like `requireMention`
- Porter stemming for flexible matching
- No network calls - fully offline

## Index Location

- **Index**: `~/.openclaw/docs-index/openclaw-docs.sqlite`
- **Docs**: `/usr/lib/node_modules/openclaw/docs/`

Index is built locally from your OpenClaw version.

## Troubleshooting

### No results / wrong results

```bash
# 1. Check index exists
node scripts/docs-status.js

# 2. Rebuild if stale
node scripts/docs-index.js rebuild

# 3. Try exact config terms (camelCase matters)
node scripts/docs-search.js "requireMention"

# 4. Try broader terms
node scripts/docs-search.js "discord"
```

## Integration

```javascript
const { search } = require('./lib/search');
const INDEX = process.env.HOME + '/.openclaw/docs-index/openclaw-docs.sqlite';

const results = await search(INDEX, "discord webhook");
// results[0].path → full path to read
```

## [Additional Markdown]

### AGENTS.md

# search-openclaw-docs - Agent Workflow

> **Note:** `CLAUDE.md` is a symlink to this file.

## 🚨 MANDATORY Before Config Changes

**Before editing `openclaw.json` (via `config.patch` or `config.apply`):**

1. **Search first:** `node scripts/docs-search.js "<feature>"`
2. **Read the doc:** Use path from search results
3. **Check references:** Read `references/<topic>.md` for patterns
4. **Apply exactly:** Follow documented structure

**Why this matters:** OpenClaw config has specific structures that break silently if wrong. Reference files contain anti-patterns that cause failures.

---

## Structure

```
search-openclaw-docs/
  SKILL.md         # Main skill file
  AGENTS.md        # This workflow guide
  CLAUDE.md        # Symlink to AGENTS.md
  references/      # Common patterns & anti-patterns
  scripts/         # Search and index tools
```

---

## Decision Tree

| Task | Reference File |
|------|----------------|
| Adding/removing agent bindings | `references/config-bindings.md` |
| Enabling/disabling channels | `references/config-channel-management.md` |
| Session reset tuning | `references/config-session-reset.md` |
| Heartbeat configuration | `references/config-heartbeat.md` |
| Config broke after patch | `references/troubleshooting-config-breaks.md` |
| Cron job setup | `references/config-cron.md` |
| Provider configuration | Search docs: "providers" |
| MCP server setup | Search docs: "mcporter" |

---

## Critical Config Patterns (Quick Reference)

### ❌ Common Mistakes

**Bindings:**
```json
// WRONG - will fail
{
  "match": {
    "channelId": "123",
    "guildId": "456"
  }
}
```

**Channel disabling:**
```json
// WRONG - channel stays enabled
{
  "channels": {
    "discord": {
      "allowed": [
        // just removed from list - doesn't disable!
      ]
    }
  }
}
```

**Session reset:**
```json
// WRONG - will replace entire reset config
"agents": {
  "list": [{
    "reset": { "idleMinutes": 10080 }
  }]
}
```

### ✅ Correct Patterns

**Bindings:**
```json
{
  "match": {
    "channel": "discord",
    "peer": { "kind": "channel", "id": "1234567890" }
  }
}
```

**Channel disabling:**
```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1234567890", "allow": false }
      ]
    }
  }
}
```

**Session reset:**
```json
{
  "agents": {
    "list": [{
      "reset": { "idleMinutes": 1440 },
      "resetByChannel": {
        "discord": { "idleMinutes": 10080 }
      }
    }]
  }
}
```

---

## Usage Workflow

### For Config Tasks

1. **Identify the feature** (bindings, channels, sessions, etc.)
2. **Read the reference file** (`references/config-<feature>.md`)
3. **Copy the correct pattern** (don't improvise!)
4. **Use `config.patch`** (safer than `config.apply`)
5. **Verify after restart** (`openclaw status`)

### For Troubleshooting

1. **Search error message:** `node scripts/docs-search.js "error text"`
2. **Check troubleshooting reference:** `references/troubleshooting-*.md`
3. **Read full doc** if needed
4. **Apply fix from reference**

### For General Questions

1. **Search docs:** `node scripts/docs-search.js "topic"`
2. **Read returned file path**
3. **Extract relevant section**

---

## Reference Files (10 embedded patterns)

| Category | Files | Priority |
|----------|-------|----------|
| **Config Patterns** | `config-bindings.md`<br>`config-channel-management.md`<br>`config-session-reset.md`<br>`config-heartbeat.md`<br>`config-cron.md` | CRITICAL |
| **Troubleshooting** | `troubleshooting-config-breaks.md`<br>`troubleshooting-bindings.md` | HIGH |
| **Migration** | `migration-patterns.md`<br>`migration-2026-2-9.md` | MEDIUM |
| **Best Practices** | `best-practices-config.md` | LOW |

---

## When NOT to Use This Skill

- **Personal context/memory** → Use `memory_search` instead
- **Supabase queries** → Use `supabase-postgres-best-practices`
- **Next.js code** → Use `next-best-practices`
- **GitHub operations** → Use `github` skill

---

## Skill Maintenance

**After OpenClaw updates:**
```bash
node scripts/docs-index.js rebuild
```

**Check index health:**
```bash
node scripts/docs-status.js
```

---

*Always read references before making config changes. Prevents silent breakage.*

### POST_INSTALL.md

# Post-Install Setup

Skill installed! Here's how to get the most out of it.

## 1. Verify Installation

```bash
node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-status.js
```

## 2. Add to Agent Instructions (Recommended)

Add to your `AGENTS.md` or workspace config:

```markdown
## OpenClaw Documentation
When asked about OpenClaw setup, configuration, or troubleshooting:
1. Search docs first: `node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-search.js "query"`
2. Read the returned file path with `cat`
3. Answer from that complete context

Use this skill BEFORE searching the web for OpenClaw questions.
```

## 3. Custom Trigger Phrases (Optional)

Add to your `openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "search-openclaw-docs": {
        "triggers": ["openclaw docs", "openclaw help", "how do I configure"]
      }
    }
  }
}
```

## 4. Quick Test

```bash
node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-search.js "discord requireMention"
```

Should return `channels/discord.md` as the best match.

### README.md

# search-openclaw-docs

📚 OpenClaw agent skill for fast documentation search.

Returns **file paths to read** - find the right doc quickly, then get full context.

**Fully offline** - FTS5 keyword search, no network calls.

## Install

### Via ClawHub
```bash
clawhub install search-openclaw-docs
```

### Manual
```bash
cd ~/.openclaw/skills
git clone https://github.com/karmanverma/search-openclaw-docs.git
cd search-openclaw-docs
npm install
node scripts/docs-index.js rebuild
```

## Usage

```bash
# Search docs
node scripts/docs-search.js "discord requireMention"

# Check index health
node scripts/docs-status.js

# Rebuild index (after OpenClaw update)
node scripts/docs-index.js rebuild
```

## Example Output

```
🔍 Query: discord only respond when mentioned

🎯 Best match:
   channels/discord.md
   "Discord (Bot API)"
   Keywords: discord, requiremention
   Score: 0.70

💡 Read with:
   cat /usr/lib/node_modules/openclaw/docs/channels/discord.md
```

## How It Works

- FTS5 keyword matching on titles, headers, config keys
- Handles camelCase terms like `requireMention`
- Porter stemming for flexible matching
- Index built locally from your OpenClaw version

## License

MIT

### references/best-practices-config.md

# Best Practices: OpenClaw Configuration

**Core principles for safe, maintainable OpenClaw configs.**

---

## Golden Rules

### 1. Read References First

**Always:**
```bash
# Before changing anything
ls ~/.openclaw/skills/search-openclaw-docs/references/

# Read the relevant file
cat references/config-bindings.md
```

**Never:**
- Improvise config structure
- Copy-paste without understanding
- Skip the anti-pattern examples

---

### 2. Use config.patch, Not config.apply

**Prefer:**
```bash
openclaw gateway config.patch --note "Add binding"
```

**Avoid:**
```bash
openclaw gateway config.apply  # Replaces entire config!
```

**Why:**
- `config.patch` merges deeply (safer)
- `config.apply` replaces everything (risky)
- Patches keep backups automatically

---

### 3. Structure Over Shortcuts

**Right:**
```json
{
  "match": {
    "channel": "discord",
    "peer": { "kind": "channel", "id": "123" }
  }
}
```

**Wrong:**
```json
{
  "match": {
    "channelId": "123"  // Deprecated, won't work
  }
}
```

**Why:** OpenClaw has specific structures. Shortcuts break silently.

---

### 4. Explicit Over Implicit

**Right:**
```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "123", "allow": false }  // Explicit disable
      ]
    }
  }
}
```

**Wrong:**
```json
{
  "channels": {
    "discord": {
      "allowed": [
        // Just removed "123" - still enabled!
      ]
    }
  }
}
```

**Why:** Config merging means omitting doesn't remove.

---

### 5. Timezone Everything

**Right:**
```json
{
  "schedule": {
    "kind": "cron",
    "expr": "0 9 * * *",
    "tz": "Asia/Kolkata"
  }
}
```

**Wrong:**
```json
{
  "schedule": {
    "kind": "cron",
    "expr": "0 9 * * *"  // Uses UTC!
  }
}
```

**Why:** No timezone = UTC default. Jobs run at wrong times.

---

## Config Workflow

### Standard Change Process

```bash
# 1. Identify feature
# (bindings, channels, sessions, heartbeat, cron)

# 2. Read reference
cat references/config-<feature>.md

# 3. View current config
openclaw gateway config.get > current.json

# 4. Create patch with ONLY changes
cat > patch.json << 'EOF'
{
  "agents": {
    "list": [...]
  }
}
EOF

# 5. Apply patch
openclaw gateway config.patch --raw "$(cat patch.json)" --note "Descriptive note"

# 6. Verify
openclaw gateway status
openclaw gateway config.get | jq '.relevant.path'

# 7. Test
# Send test message, check behavior

# 8. Commit if working
# (OpenClaw auto-backups, but good to commit workspace changes)
```

---

## Common Anti-Patterns

### ❌ Array Confusion

**Problem:**
```json
// WRONG - config.patch replaces entire agents.list
{
  "agents": {
    "list": [
      { "id": "gilfoyle", "bindings": [...] }
      // Missing other agents - they're gone!
    ]
  }
}
```

**Solution:**
- Include ALL agents in patch, even if only changing one
- Or use full `config.apply` when restructuring

### ❌ Missing Nested Structure

**Problem:**
```json
// WRONG
{
  "match": {
    "channel": "discord",
    "id": "123"  // Missing "peer" wrapper
  }
}
```

**Solution:** Always use complete structure from reference.

### ❌ Wrong Payload/SessionTarget Combo

**Problem:**
```json
// WRONG - main requires systemEvent
{
  "payload": { "kind": "agentTurn", "message": "..." },
  "sessionTarget": "main"
}
```

**Solution:**
- `main` → `systemEvent`
- `isolated` → `agentTurn`

### ❌ Hardcoded Values

**Problem:**
```json
// WRONG - token in config
{
  "channels": {
    "discord": {
      "token": "MTIzNDU2Nzg5MDEyMzQ1Njc4.ABCDEF.xyz123"
    }
  }
}
```

**Solution:** Use environment variables or credential files.

---

## Model Selection

### By Use Case

| Task | Recommended Model | Alias |
|------|-------------------|-------|
| Main conversation | Sonnet 4.5 | `sonnet` |
| Complex reasoning | Opus 4.6 | `opus` |
| Heartbeats | Haiku 4.5 | `haiku` |
| Quick checks | Nova Lite | `nova-lite` |
| Background tasks | Haiku/Nova Lite | - |

### Cost Optimization

**Before:**
```json
{
  "agents": {
    "list": [
      {
        "id": "agent",
        "model": "sonnet",
        "heartbeat": { "model": "sonnet" }  // Expensive!
      }
    ]
  }
}
```

**After:**
```json
{
  "agents": {
    "list": [
      {
        "id": "agent",
        "model": "sonnet",
        "heartbeat": { "model": "haiku" }  // 85% cheaper
      }
    ]
  }
}
```

---

## Session Management

### Reset Strategy

**Pattern:**
```json
{
  "reset": { "idleMinutes": 1440 },     // Global: 1 day
  "resetByChannel": {
    "discord": { "idleMinutes": 10080 }, // Discord: 7 days
    "telegram": { "idleMinutes": 1440 }  // Telegram: 1 day
  }
}
```

**Why:**
- Different channels have different context needs
- Personal DMs deserve longer retention
- High-traffic channels need shorter windows

### Cleanup Automation

**Pattern:** Daily cron job at 3 AM

```json
{
  "name": "Session cleanup",
  "schedule": { "kind": "cron", "expr": "0 3 * * *", "tz": "Asia/Kolkata" },
  "payload": {
    "kind": "agentTurn",
    "message": "Clean up old sessions: keep last 10, age thresholds"
  },
  "sessionTarget": "isolated"
}
```

---

## Verification Checklist

After config changes:

- [ ] Gateway started successfully
- [ ] Config contains your changes (`config.get`)
- [ ] No errors in logs (`journalctl -u openclaw-gateway`)
- [ ] Bindings work (test message)
- [ ] Sessions reset as expected
- [ ] Heartbeats fire at right times
- [ ] Cron jobs scheduled correctly

---

## Recovery

### If Something Breaks

```bash
# 1. Check status
openclaw gateway status

# 2. View logs
journalctl -u openclaw-gateway -n 50

# 3. Compare config
diff ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak

# 4. Restore if needed
cp ~/.openclaw/openclaw.json.bak ~/.openclaw/openclaw.json
openclaw gateway restart

# 5. Read troubleshooting reference
cat references/troubleshooting-config-breaks.md
```

---

## References by Topic

| Topic | Reference File |
|-------|----------------|
| Bindings | `config-bindings.md` |
| Channels | `config-channel-management.md` |
| Sessions | `config-session-reset.md` |
| Heartbeat | `config-heartbeat.md` |
| Cron | `config-cron.md` |
| Troubleshooting | `troubleshooting-config-breaks.md` |

---

**Core principle: Structure matters. Follow references exactly.**

### references/config-bindings.md

# Config Pattern: Agent Bindings

**What:** Configure which agent responds in which channel/DM.

**When to use:** Adding agents, routing messages, preventing duplicate responses.

---

## Critical Pattern (v2026.2.9+)

### ✅ Correct Structure

```json
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "model": "amazon-bedrock/us.anthropic.claude-sonnet-4-5-20250929-v1:0",
        "bindings": [
          {
            "match": {
              "channel": "discord",
              "peer": { "kind": "channel", "id": "1469004697305092288" }
            }
          },
          {
            "match": {
              "channel": "telegram",
              "peer": { "kind": "dm", "id": "1325562130644205641" }
            }
          }
        ]
      }
    ]
  }
}
```

**Key points:**
- `match.channel` - Channel type (discord, telegram, etc.)
- `match.peer.kind` - "channel" or "dm"
- `match.peer.id` - Channel/user ID as string

---

## ❌ Common Mistakes

### Wrong: Using deprecated fields

```json
{
  "match": {
    "channelId": "1234567890",      // WRONG
    "guildId": "0987654321"         // WRONG
  }
}
```

**Why it fails:** These fields are not recognized by the binding matcher.

### Wrong: Missing peer structure

```json
{
  "match": {
    "channel": "discord",
    "id": "1234567890"               // WRONG
  }
}
```

**Why it fails:** ID must be inside `peer` object with `kind`.

### Wrong: Number instead of string

```json
{
  "match": {
    "channel": "discord",
    "peer": { "kind": "channel", "id": 1234567890 }  // WRONG (number)
  }
}
```

**Why it fails:** IDs must be strings, not numbers.

---

## Binding Types

### Discord Channel

```json
{
  "match": {
    "channel": "discord",
    "peer": { "kind": "channel", "id": "1469004697305092288" }
  }
}
```

### Discord DM

```json
{
  "match": {
    "channel": "discord",
    "peer": { "kind": "dm", "id": "1325562130644205641" }
  }
}
```

### Telegram DM

```json
{
  "match": {
    "channel": "telegram",
    "peer": { "kind": "dm", "id": "1325562130644205641" }
  }
}
```

### Telegram Group

```json
{
  "match": {
    "channel": "telegram",
    "peer": { "kind": "channel", "id": "-1001234567890" }
  }
}
```

---

## Multiple Bindings

One agent can respond in multiple places:

```json
{
  "id": "gilfoyle",
  "bindings": [
    {
      "match": {
        "channel": "discord",
        "peer": { "kind": "channel", "id": "1469004697305092288" }
      }
    },
    {
      "match": {
        "channel": "telegram",
        "peer": { "kind": "dm", "id": "1325562130644205641" }
      }
    }
  ]
}
```

---

## Removing Bindings

### Option 1: Remove entire binding (via config.patch)

```json
{
  "agents": {
    "list": [
      {
        "id": "decorly",
        "bindings": []   // Empty array removes all
      }
    ]
  }
}
```

### Option 2: Replace with new bindings

```json
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "bindings": [
          // Only include bindings you want to keep
        ]
      }
    ]
  }
}
```

**Note:** `config.patch` replaces the entire `bindings` array for that agent.

---

## Channel Access vs Bindings

**Two separate configs:**

1. **Channel allowed list** - Controls basic access (all agents can send)
2. **Agent bindings** - Controls auto-response routing

### Example: Shared errors channel

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1470269989671141479" }  // All agents can send here
      ]
    }
  },
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "bindings": []  // No binding = doesn't auto-respond, but can send
      }
    ]
  }
}
```

---

## Verification

After applying config:

```bash
# Check config loaded
openclaw status

# Test message routing
# Send test message to bound channel
```

---

## References

- OpenClaw docs: `concepts/routing.md`
- OpenClaw docs: `gateway/configuration.md`
- Related: `config-channel-management.md`

---

**Always use the correct structure.** Bindings are strict - typos cause silent routing failures.

### references/config-channel-management.md

# Config Pattern: Channel Management

**What:** Enable/disable channels, configure channel-specific settings.

**When to use:** Adding channels, disabling channels, configuring channel behavior.

---

## Critical Pattern: Disabling Channels

### ✅ Correct: Explicit `allow: false`

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1469004697305092288", "allow": true },
        { "id": "1468623929550835766", "allow": false }  // Disabled
      ]
    }
  }
}
```

**Key point:** Must explicitly set `"allow": false` to disable.

---

## ❌ Common Mistakes

### Wrong: Just removing from list

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1469004697305092288" }
        // Removed 1468623929550835766 - STILL ENABLED!
      ]
    }
  }
}
```

**Why it fails:** OpenClaw merges config. Removing from patch doesn't remove from active config.

### Wrong: Setting to null

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1468623929550835766", "allow": null }  // WRONG
      ]
    }
  }
}
```

**Why it fails:** Must be explicit boolean `false`.

---

## Enabling Channels

### Adding new channel

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1234567890" }  // Default: allow = true
      ]
    }
  }
}
```

### Re-enabling disabled channel

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1468623929550835766", "allow": true }
      ]
    }
  }
}
```

---

## Channel-Specific Settings

### Discord: Require mention

```json
{
  "channels": {
    "discord": {
      "allowed": [
        {
          "id": "1469004697305092288",
          "requireMention": true  // Only respond when @mentioned
        }
      ]
    }
  }
}
```

### Telegram: Thread ID

```json
{
  "channels": {
    "telegram": {
      "allowed": [
        {
          "id": "-1001234567890",
          "threadId": "123"  // Specific thread in group
        }
      ]
    }
  }
}
```

---

## Multiple Channels

```json
{
  "channels": {
    "discord": {
      "token": "...",
      "allowed": [
        { "id": "1469004697305092288", "requireMention": false },
        { "id": "1468623929550835766", "allow": false },
        { "id": "1470269989671141479" }  // Errors channel
      ]
    },
    "telegram": {
      "token": "...",
      "allowed": [
        { "id": "1325562130644205641" }  // DM
      ]
    }
  }
}
```

---

## Channel vs Binding

**Two separate concepts:**

1. **Channel allowed list** - Controls which channels are accessible (any agent can send)
2. **Agent bindings** - Controls which agent auto-responds in which channel

### Example: Shared errors channel

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1470269989671141479" }  // Errors channel - all can send
      ]
    }
  },
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "bindings": [
          // No binding for errors channel = can send, won't auto-respond
        ]
      }
    ]
  }
}
```

---

## Common Patterns

### Enable channel for all agents (no auto-response)

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1470269989671141479" }  // No bindings = manual use only
      ]
    }
  }
}
```

### Enable channel with specific agent binding

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1469004697305092288" }
      ]
    }
  },
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "bindings": [
          {
            "match": {
              "channel": "discord",
              "peer": { "kind": "channel", "id": "1469004697305092288" }
            }
          }
        ]
      }
    ]
  }
}
```

### Disable channel completely

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1468623929550835766", "allow": false }
      ]
    }
  },
  "agents": {
    "list": [
      {
        "id": "decorly",
        "bindings": []  // Remove binding too
      }
    ]
  }
}
```

---

## Verification

```bash
# Check config loaded
openclaw status

# View active channels
openclaw gateway config.get | jq '.channels'

# Test message
# Send message to channel - should see response if bound
```

---

## References

- OpenClaw docs: `channels/discord.md`
- OpenClaw docs: `channels/telegram.md`
- OpenClaw docs: `gateway/configuration.md`
- Related: `config-bindings.md`

---

**Always set `allow: false` explicitly.** Omitting from config doesn't disable channels.

### references/config-cron.md

# Config Pattern: Cron Jobs

**What:** Schedule tasks to run at specific times or intervals.

**When to use:** Reminders, periodic checks, scheduled reports, maintenance tasks.

---

## Critical Pattern: Cron Job Structure

### ✅ Correct: Basic Cron Job

```json
{
  "name": "Daily backup reminder",
  "schedule": {
    "kind": "cron",
    "expr": "0 9 * * *",
    "tz": "Asia/Kolkata"
  },
  "payload": {
    "kind": "systemEvent",
    "text": "Reminder: Check backup status and verify last backup completed successfully."
  },
  "sessionTarget": "main"
}
```

**Key points:**
- `schedule.kind` - "cron", "at", or "every"
- `schedule.tz` - MUST match user timezone (not UTC!)
- `payload.kind` - "systemEvent" for main, "agentTurn" for isolated
- `sessionTarget` - "main" or "isolated"

---

## Schedule Types

### 1. Cron Expression (Recurring)

```json
{
  "schedule": {
    "kind": "cron",
    "expr": "0 9 * * *",    // Every day at 9 AM
    "tz": "Asia/Kolkata"
  }
}
```

**Common expressions:**
- `0 9 * * *` - Daily at 9 AM
- `0 */6 * * *` - Every 6 hours
- `0 9 * * MON` - Every Monday at 9 AM
- `0 0 1 * *` - First day of month at midnight

### 2. One-Time (Absolute)

```json
{
  "schedule": {
    "kind": "at",
    "at": "2026-02-15T14:30:00+05:30"  // ISO-8601 with timezone
  }
}
```

**Note:** Timestamps without explicit timezone are treated as UTC!

### 3. Interval (Recurring)

```json
{
  "schedule": {
    "kind": "every",
    "everyMs": 3600000,       // 1 hour in milliseconds
    "anchorMs": 1707995400000 // Optional start time
  }
}
```

---

## Payload Types

### Main Session: systemEvent

```json
{
  "payload": {
    "kind": "systemEvent",
    "text": "Reminder: Team standup in 10 minutes."
  },
  "sessionTarget": "main"
}
```

**Use for:** Reminders, alerts, context injection.

### Isolated Session: agentTurn

```json
{
  "payload": {
    "kind": "agentTurn",
    "message": "Check server health and report any issues.",
    "model": "haiku",
    "timeoutSeconds": 300
  },
  "sessionTarget": "isolated",
  "delivery": {
    "mode": "announce",
    "channel": "discord",
    "to": "1469004697305092288"
  }
}
```

**Use for:** Background tasks, isolated processing, automated reports.

---

## ❌ Common Mistakes

### Wrong: Missing timezone

```json
{
  "schedule": {
    "kind": "cron",
    "expr": "0 9 * * *"
    // Missing "tz" - uses UTC!
  }
}
```

**Why it fails:** Without timezone, runs at 9 AM UTC, not user local time.

### Wrong: systemEvent in isolated session

```json
{
  "payload": {
    "kind": "systemEvent",
    "text": "Do something"
  },
  "sessionTarget": "isolated"  // WRONG combination
}
```

**Why it fails:** `sessionTarget: "isolated"` requires `payload.kind: "agentTurn"`.

### Wrong: agentTurn in main session

```json
{
  "payload": {
    "kind": "agentTurn",
    "message": "Check something"
  },
  "sessionTarget": "main"  // WRONG combination
}
```

**Why it fails:** `sessionTarget: "main"` requires `payload.kind: "systemEvent"`.

### Wrong: ISO timestamp without timezone

```json
{
  "schedule": {
    "kind": "at",
    "at": "2026-02-15T14:30:00"  // WRONG - ambiguous timezone
  }
}
```

**Why it fails:** Treated as UTC. Must include offset: `+05:30` or `Z`.

---

## Common Patterns

### Daily reminder (main session)

```json
{
  "name": "Morning standup reminder",
  "schedule": {
    "kind": "cron",
    "expr": "50 9 * * MON-FRI",
    "tz": "Asia/Kolkata"
  },
  "payload": {
    "kind": "systemEvent",
    "text": "Reminder: Daily standup in 10 minutes."
  },
  "sessionTarget": "main"
}
```

### Periodic check (isolated, auto-announce)

```json
{
  "name": "Hourly server health check",
  "schedule": {
    "kind": "cron",
    "expr": "0 * * * *",
    "tz": "Asia/Kolkata"
  },
  "payload": {
    "kind": "agentTurn",
    "message": "Check server health (CPU, memory, disk, services). Report only if issues found.",
    "model": "haiku",
    "timeoutSeconds": 120
  },
  "sessionTarget": "isolated",
  "delivery": {
    "mode": "announce",
    "channel": "discord",
    "to": "1470269989671141479"  // Errors channel
  }
}
```

### One-time reminder (20 minutes)

```json
{
  "name": "Meeting reminder",
  "schedule": {
    "kind": "at",
    "at": "2026-02-12T15:00:00+05:30"
  },
  "payload": {
    "kind": "systemEvent",
    "text": "Reminder (set 20 min ago): Client meeting starting now. Join Zoom."
  },
  "sessionTarget": "main"
}
```

---

## Session Cleanup Automation

**Problem:** Isolated cron sessions accumulate (24+ per day for hourly jobs).

**Solution:** Daily cleanup job.

```json
{
  "name": "Daily session cleanup",
  "schedule": {
    "kind": "cron",
    "expr": "0 3 * * *",        // 3 AM daily
    "tz": "Asia/Kolkata"
  },
  "payload": {
    "kind": "agentTurn",
    "message": "Clean up old isolated sessions: keep last 10 runs, apply age thresholds (24h for hourly, 7d for daily, 30d for weekly).",
    "model": "haiku",
    "timeoutSeconds": 60
  },
  "sessionTarget": "isolated"
}
```

---

## Managing Cron Jobs

### List jobs

```bash
openclaw cron list
```

### Add job (via config)

Use `config.patch`:

```json
{
  "cron": {
    "jobs": [
      {
        "name": "New job",
        "schedule": { "kind": "cron", "expr": "0 9 * * *", "tz": "Asia/Kolkata" },
        "payload": { "kind": "systemEvent", "text": "Message" },
        "sessionTarget": "main",
        "enabled": true
      }
    ]
  }
}
```

### Disable job

```json
{
  "cron": {
    "jobs": [
      {
        "name": "Job name",
        "enabled": false
      }
    ]
  }
}
```

### Remove job

Omit from `jobs` array in config.

---

## Cron vs Heartbeat

**Use cron when:**
- ✅ Exact timing matters ("9:00 AM sharp")
- ✅ Task needs isolation from main session
- ✅ Want different model/thinking level
- ✅ One-shot reminders

**Use heartbeat when:**
- ✅ Multiple checks can batch together
- ✅ Need conversational context
- ✅ Timing can drift slightly
- ✅ Want to reduce API calls

---

## Verification

```bash
# List all cron jobs
openclaw cron list

# Check job history
openclaw cron runs --job-id <id>

# View next scheduled run
openclaw cron status

# Test job immediately
openclaw cron run --job-id <id>
```

---

## References

- OpenClaw docs: `automation/cron-jobs.md`
- OpenClaw docs: `gateway/configuration.md`
- Related: `config-heartbeat.md`

---

**Critical: Always set timezone matching user's location. Default UTC causes wrong timing.**

### references/config-heartbeat.md

# Config Pattern: Heartbeat

**What:** Configure periodic agent wake-ups for proactive checks.

**When to use:** Background monitoring, periodic tasks, proactive notifications.

---

## Critical Pattern: Heartbeat Configuration

### ✅ Correct: Full Heartbeat Config

```json
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "heartbeat": {
          "enabled": true,
          "intervalMinutes": 30,
          "activeHours": {
            "start": "08:00",
            "end": "23:00",
            "timezone": "Asia/Kolkata"
          },
          "prompt": "Read HEARTBEAT.md if it exists (workspace context). Follow it strictly. Do not infer or repeat old tasks from prior chats. If nothing needs attention, reply HEARTBEAT_OK.",
          "model": "amazon-bedrock/us.anthropic.claude-haiku-4-5-20251001-v1:0"
        }
      }
    ]
  }
}
```

**Key points:**
- `enabled` - Turn on/off
- `intervalMinutes` - How often to poll (30 = every 30 minutes)
- `activeHours` - Only wake during these hours (optional)
- `prompt` - Instructions for what to check
- `model` - Override model for heartbeats (use cheaper model)

---

## ❌ Common Mistakes

### Wrong: No activeHours timezone

```json
{
  "heartbeat": {
    "enabled": true,
    "intervalMinutes": 30,
    "activeHours": {
      "start": "08:00",
      "end": "23:00"
      // Missing "timezone" - uses UTC!
    }
  }
}
```

**Why it fails:** Without timezone, uses UTC. Agent wakes at wrong local times.

### Wrong: Too frequent polling

```json
{
  "heartbeat": {
    "enabled": true,
    "intervalMinutes": 5  // WRONG - too expensive, burns tokens
  }
}
```

**Why it fails:** Wastes API calls. Most tasks don't need sub-15min checking.

### Wrong: Using expensive model

```json
{
  "heartbeat": {
    "enabled": true,
    "model": "amazon-bedrock/global.anthropic.claude-opus-4-6-v1"
    // WRONG - opus for heartbeats is overkill
  }
}
```

**Why it fails:** Heartbeats are simple checks. Use Haiku/Flash for 85% cost savings.

---

## Recommended Settings

### Default (balanced)

```json
{
  "heartbeat": {
    "enabled": true,
    "intervalMinutes": 30,
    "activeHours": {
      "start": "08:00",
      "end": "23:00",
      "timezone": "Asia/Kolkata"
    },
    "model": "amazon-bedrock/us.anthropic.claude-haiku-4-5-20251001-v1:0"
  }
}
```

### High-frequency (monitoring)

```json
{
  "heartbeat": {
    "enabled": true,
    "intervalMinutes": 15,
    "activeHours": {
      "start": "00:00",
      "end": "23:59",
      "timezone": "Asia/Kolkata"
    },
    "model": "haiku"  // Alias
  }
}
```

### Low-frequency (occasional checks)

```json
{
  "heartbeat": {
    "enabled": true,
    "intervalMinutes": 120,  // 2 hours
    "activeHours": {
      "start": "09:00",
      "end": "18:00",
      "timezone": "Asia/Kolkata"
    },
    "model": "haiku"
  }
}
```

---

## Model Aliases for Heartbeats

| Alias | Full Name | Cost | Use Case |
|-------|-----------|------|----------|
| `haiku` | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | Lowest | ✅ Heartbeats |
| `nova-lite` | `us.amazon.nova-lite-v1:0` | Lowest | ✅ Heartbeats |
| `sonnet` | `us.anthropic.claude-sonnet-4-5-20250929-v1:0` | Medium | Main work |
| `opus` | `global.anthropic.claude-opus-4-6-v1` | Highest | Complex tasks |

**Recommendation:** Use `haiku` or `nova-lite` for heartbeats. Save Sonnet/Opus for actual work.

---

## Heartbeat Workflow Files

### HEARTBEAT.md (Workspace File)

```markdown
# HEARTBEAT.md - Gilfoyle Engagement Rules

## Heartbeat Checks

When receiving heartbeat, consider checking:

### System Health
- [ ] Server processes running?
- [ ] Disk space adequate?
- [ ] Memory usage normal?

### Services
- [ ] OpenClaw gateway healthy?
- [ ] Dev servers running (if needed)?

---

If nothing needs attention: **HEARTBEAT_OK**
```

**Location:** `~/.openclaw/workspace-gilfoyle/HEARTBEAT.md`

**Purpose:** Instructions for what agent should check during heartbeats.

---

## Heartbeat vs Cron

**Use heartbeat when:**
- Multiple checks can batch together
- Need conversational context from recent messages
- Timing can drift slightly (every ~30 min is fine)
- Want to reduce API calls by combining checks

**Use cron when:**
- Exact timing matters ("9:00 AM sharp every Monday")
- Task needs isolation from main session
- Want different model/thinking level
- One-shot reminders ("remind me in 20 minutes")

---

## Disabling Heartbeats

### Temporary disable (testing)

```json
{
  "heartbeat": {
    "enabled": false
  }
}
```

### Disable for specific agent

```json
{
  "agents": {
    "list": [
      {
        "id": "decorly",
        "heartbeat": {
          "enabled": false
        }
      }
    ]
  }
}
```

---

## Cost Optimization

### Before: Expensive heartbeats

```json
{
  "heartbeat": {
    "enabled": true,
    "intervalMinutes": 30,
    "model": "sonnet"  // $3/MTok input
  }
}
```

**Monthly cost (30 heartbeats/day × 30 days × 5K tokens):**
- 4.5M tokens/month = ~$13.50

### After: Optimized heartbeats

```json
{
  "heartbeat": {
    "enabled": true,
    "intervalMinutes": 30,
    "activeHours": {
      "start": "08:00",
      "end": "23:00",
      "timezone": "Asia/Kolkata"
    },
    "model": "haiku"  // $0.40/MTok input
  }
}
```

**Monthly cost (20 heartbeats/day × 30 days × 5K tokens):**
- 3M tokens/month = ~$1.20

**Savings: 85% reduction**

---

## Verification

```bash
# Check heartbeat config
openclaw gateway config.get | jq '.agents.list[] | {id, heartbeat}'

# View recent heartbeat sessions
openclaw sessions list --kinds isolated --limit 10

# Check heartbeat timing
journalctl -u openclaw-gateway | grep heartbeat
```

---

## References

- OpenClaw docs: `automation/heartbeat.md`
- OpenClaw docs: `gateway/configuration.md`
- Related: `config-cron.md`, `HEARTBEAT.md` workspace file

---

**Optimize heartbeats: Use Haiku/Nova-Lite + activeHours matching timezone.**

### references/config-session-reset.md

# Config Pattern: Session Reset

**What:** Configure when conversation sessions reset (lose context).

**When to use:** Controlling session lifetime, per-channel reset policies, memory management.

---

## Critical Pattern: Per-Channel Reset

### ✅ Correct: Global + Channel Overrides

```json
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "reset": { "idleMinutes": 1440 },  // Global: 1 day
        "resetByChannel": {
          "discord": { "idleMinutes": 10080 },     // Discord: 7 days
          "telegram": { "idleMinutes": 2880 }      // Telegram: 2 days
        }
      }
    ]
  }
}
```

**Key points:**
- `reset` - Global default
- `resetByChannel` - Per-channel overrides
- Times in minutes (1440 = 1 day, 10080 = 7 days)

---

## ❌ Common Mistakes

### Wrong: Only setting per-channel (no global)

```json
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "resetByChannel": {
          "discord": { "idleMinutes": 10080 }
          // Missing global "reset" - uses OpenClaw default
        }
      }
    ]
  }
}
```

**Why it fails:** Channels not in `resetByChannel` use OpenClaw default (often too short).

### Wrong: Replacing entire config with patch

```json
// WRONG when using config.patch
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "reset": { "idleMinutes": 10080 }
        // Missing resetByChannel - wipes existing per-channel settings!
      }
    ]
  }
}
```

**Why it fails:** `config.patch` merges, but agent list replaces entirely. Must include all settings.

---

## Reset Strategies

### Short-lived (default behavior)

```json
{
  "reset": { "idleMinutes": 60 }  // 1 hour
}
```

**Use case:** High-traffic channels, quick context switches.

### Medium-lived (recommended default)

```json
{
  "reset": { "idleMinutes": 1440 }  // 1 day
}
```

**Use case:** General purpose, balance memory and continuity.

### Long-lived (for important channels)

```json
{
  "reset": { "idleMinutes": 10080 }  // 7 days
}
```

**Use case:** Personal DMs, main work channels, long-running projects.

---

## Common Time Values

| Minutes | Duration | Use Case |
|---------|----------|----------|
| 60 | 1 hour | High-traffic, quick tasks |
| 240 | 4 hours | Short work sessions |
| 1440 | 1 day | Default recommended |
| 2880 | 2 days | Extended context |
| 10080 | 7 days | Main channels, DMs |
| 43200 | 30 days | Archive mode (rarely resets) |

---

## Full Example: Multi-Agent Setup

```json
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "reset": { "idleMinutes": 1440 },
        "resetByChannel": {
          "discord": { "idleMinutes": 10080 },
          "telegram": { "idleMinutes": 1440 }
        }
      },
      {
        "id": "decorly",
        "reset": { "idleMinutes": 1440 },
        "resetByChannel": {
          "telegram": { "idleMinutes": 10080 }
        }
      }
    ]
  }
}
```

---

## Session Cleanup vs Reset

**Two separate mechanisms:**

1. **Session reset** (this file) - When session loses context
2. **Session cleanup** (cron job) - When session metadata is deleted

### Example: 7-day reset + weekly cleanup

```json
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "reset": { "idleMinutes": 10080 }  // Context retained 7 days
      }
    ]
  }
}
```

Plus cron job (runs weekly):
```json
{
  "payload": {
    "kind": "systemEvent",
    "text": "Clean up old sessions: keep last 10 runs, age thresholds"
  }
}
```

**Result:** Sessions stay accessible for 7 days, metadata cleaned up weekly to prevent accumulation.

---

## Impact on Memory

**Session reset affects:**
- Conversation context (messages in session)
- Tool call history within session

**Session reset does NOT affect:**
- MEMORY.md
- memory/*.md (daily logs)
- .jsonl transcripts (preserved forever)
- Vector search index (separate)

**Memory is always safe.** Reset only affects active context window.

---

## Verification

```bash
# Check config
openclaw gateway config.get | jq '.agents.list[] | {id, reset, resetByChannel}'

# View session ages
openclaw sessions list --limit 20

# Check last activity
openclaw sessions list --active-minutes 10080  # 7 days
```

---

## References

- OpenClaw docs: `concepts/sessions.md`
- OpenClaw docs: `gateway/configuration.md`
- Related: `troubleshooting-session-accumulation.md`

---

**Use per-channel overrides.** Different channels need different retention policies.

### references/migration-2026-2-9.md

# Migration: OpenClaw 2026.2.9 Changes

**Version:** 2026.2.9  
**Release Date:** February 2026  
**Impact:** Critical fixes for session management and config handling

---

## Critical Fixes

### 1. Post-Compaction Amnesia (FIXED ✅)

**Before 2026.2.9:**
- Agents lost memory after context compaction
- Had to re-read workspace files every turn
- Couldn't maintain continuity across long sessions

**After 2026.2.9:**
- Agents remember across compactions
- Workspace context preserved
- Smooth long-running sessions

**Migration:** None required (automatic fix).

---

### 2. Live Config Updates (NEW ✅)

**Before 2026.2.9:**
- Binding changes required gateway restart
- Config changes took effect only after manual restart

**After 2026.2.9:**
- Bindings refresh without restart
- Live config updates (most settings)

**Note:** Some settings still require restart (providers, credentials).

**Migration:**
```bash
# Before: Manual restart needed
openclaw gateway config.patch
openclaw gateway restart

# After: Auto-refresh (bindings)
openclaw gateway config.patch
# Bindings active immediately
```

---

### 3. Context Overflow Recovery (NEW ✅)

**Before 2026.2.9:**
- Oversized tool results caused session failures
- No graceful handling of large outputs

**After 2026.2.9:**
- Automatic truncation of oversized results
- Graceful degradation with warnings
- Session continues smoothly

**Migration:** None required (automatic).

---

## Breaking Changes

None. All changes are backward-compatible.

---

## Recommended Config Updates

### 1. Remove Workarounds

**If you had:**
```json
// Workaround for memory issues (no longer needed)
{
  "agents": {
    "list": [{
      "reset": { "idleMinutes": 60 }  // Short resets to avoid amnesia
    }]
  }
}
```

**Update to:**
```json
{
  "agents": {
    "list": [{
      "reset": { "idleMinutes": 1440 },        // 1 day global
      "resetByChannel": {
        "discord": { "idleMinutes": 10080 }    // 7 days Discord
      }
    }]
  }
}
```

### 2. Optimize Session Reset

**Pattern:** Per-channel reset policies now safe with long windows.

```json
{
  "reset": { "idleMinutes": 1440 },
  "resetByChannel": {
    "discord": { "idleMinutes": 10080 },
    "telegram": { "idleMinutes": 2880 }
  }
}
```

---

## Testing Checklist

After upgrading to 2026.2.9:

- [ ] Long sessions maintain context across compactions
- [ ] Binding changes take effect without restart
- [ ] Large tool outputs handled gracefully
- [ ] Session reset policies work as configured
- [ ] No memory loss in extended conversations

---

## Verification

```bash
# Check version
openclaw --version

# Should show: 2026.2.9 or later

# Test binding live update
openclaw gateway config.patch --raw '{"agents":{"list":[{"id":"agent","bindings":[...]}]}}'
# Send test message immediately (no restart needed)

# Test long session
# Have extended conversation across multiple compactions
# Verify agent remembers early context
```

---

## Rollback (if needed)

```bash
# Restore previous version
# (Consult OpenClaw docs for version management)

# Restore backup config
cp ~/.openclaw/openclaw.json.bak ~/.openclaw/openclaw.json
openclaw gateway restart
```

---

## Related Changes

### Session Management
- Session cleanup automation now recommended (see `config-cron.md`)
- Long-running sessions stable (7-day reset safe)

### Config Handling
- `config.patch` behavior unchanged (still merges deeply)
- Backup rotation improved (.bak, .bak.1, .bak.2)

---

## References

- OpenClaw changelog: `/usr/lib/node_modules/openclaw/CHANGELOG.md`
- Related: `config-session-reset.md`, `best-practices-config.md`

---

**Upgrade recommended.** Critical fixes for production stability.

### references/troubleshooting-config-breaks.md

# Troubleshooting: Config Breaks After Changes

**Symptoms:** Config changes don't take effect, gateway won't restart, bindings stop working.

---

## Diagnosis Checklist

### 1. Check Gateway Status

```bash
openclaw gateway status
```

**Look for:**
- Is gateway running?
- Last restart time
- Any error messages

### 2. View Current Config

```bash
openclaw gateway config.get
```

**Verify:**
- Your changes are present
- No unexpected values
- Structure matches documentation

### 3. Check Logs

```bash
journalctl -u openclaw-gateway -n 50 --no-pager
```

**Look for:**
- Parse errors
- Validation failures
- Binding errors

---

## Common Breakages

### Issue: Bindings Not Working

**Symptoms:** Agent doesn't respond in expected channel.

**Causes:**
1. ❌ Wrong binding structure (missing `peer`, wrong fields)
2. ❌ Channel not in allowed list
3. ❌ Agent not restarted after config change

**Fix:**

```bash
# 1. Verify binding structure
openclaw gateway config.get | jq '.agents.list[] | {id, bindings}'

# 2. Check matches reference
cat ~/.openclaw/skills/search-openclaw-docs/references/config-bindings.md

# 3. Restart gateway
openclaw gateway restart
```

### Issue: Channel Disabled But Still Active

**Symptoms:** Messages still arrive from supposedly disabled channel.

**Cause:** ❌ Channel omitted from config instead of `allow: false`.

**Fix:**

```json
{
  "channels": {
    "discord": {
      "allowed": [
        { "id": "1468623929550835766", "allow": false }
      ]
    }
  }
}
```

Apply:
```bash
openclaw gateway config.patch --note "Disable decorly Discord channel"
```

### Issue: Session Reset Not Applied

**Symptoms:** Sessions still reset at old interval.

**Cause:** ❌ Forgot `resetByChannel`, only changed global `reset`.

**Fix:**

```json
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "reset": { "idleMinutes": 1440 },
        "resetByChannel": {
          "discord": { "idleMinutes": 10080 }
        }
      }
    ]
  }
}
```

### Issue: Config Merge Confusion

**Symptoms:** Patch didn't remove something, or removed too much.

**Cause:** ❌ Misunderstanding `config.patch` vs `config.apply`.

**Rules:**
- `config.patch` **merges** deeply
- But `agents.list` array **replaces** entirely for each agent
- To remove: set explicit `allow: false` or empty array

**Fix:**

```bash
# View what will merge
openclaw gateway config.get > current.json

# Test patch locally (manual merge)
# Then apply

openclaw gateway config.patch
```

---

## Recovery Steps

### If Gateway Won't Start

```bash
# 1. Check config syntax
cat ~/.openclaw/openclaw.json | jq .

# 2. If invalid JSON, restore backup
ls -la ~/.openclaw/openclaw.json.bak*
cp ~/.openclaw/openclaw.json.bak ~/.openclaw/openclaw.json

# 3. Restart
openclaw gateway restart
```

### If Config Changed But Wrong

```bash
# View backups
ls -la ~/.openclaw/openclaw.json.bak*

# Compare
diff ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak

# Restore if needed
cp ~/.openclaw/openclaw.json.bak ~/.openclaw/openclaw.json
openclaw gateway restart
```

---

## Prevention

### Always Use References First

```bash
# Before changing bindings
cat ~/.openclaw/skills/search-openclaw-docs/references/config-bindings.md

# Before changing channels
cat ~/.openclaw/skills/search-openclaw-docs/references/config-channel-management.md

# Before changing sessions
cat ~/.openclaw/skills/search-openclaw-docs/references/config-session-reset.md
```

### Use `config.patch` Not `config.apply`

```bash
# Safer (merges)
openclaw gateway config.patch --note "Add binding"

# Riskier (replaces entire config)
openclaw gateway config.apply
```

### Test in Stages

1. Apply change
2. Verify with `config.get`
3. Restart gateway
4. Test functionality
5. Commit if working

---

## Config Patch Workflow

```bash
# 1. Read reference for feature
cat references/config-<feature>.md

# 2. View current config
openclaw gateway config.get > current.json

# 3. Create patch JSON with ONLY changes
cat > patch.json << 'EOF'
{
  "agents": {
    "list": [
      {
        "id": "gilfoyle",
        "bindings": [
          {
            "match": {
              "channel": "discord",
              "peer": { "kind": "channel", "id": "1469004697305092288" }
            }
          }
        ]
      }
    ]
  }
}
EOF

# 4. Apply patch
openclaw gateway config.patch --raw "$(cat patch.json)" --note "Add gilfoyle Discord binding"

# 5. Verify
openclaw gateway status
openclaw gateway config.get | jq '.agents.list[] | select(.id=="gilfoyle")'
```

---

## OpenClaw 2026.2.9+ Changes

**New in 2026.2.9:**
1. ✅ Bindings refresh without restart (live updates)
2. ✅ Post-compaction memory preserved
3. ✅ Context overflow handling

**Still required:**
- Gateway restart for most config changes
- Proper binding structure
- Explicit channel disabling

---

## References

- OpenClaw docs: `gateway/configuration.md`
- OpenClaw docs: `gateway/troubleshooting.md`
- Related: `config-bindings.md`, `config-channel-management.md`

---

**Golden rule: Read references → Apply pattern → Verify → Test**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "karmanverma",
  "slug": "search-openclaw-docs",
  "displayName": "OpenClaw Docs Search + Config Patterns",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770871237292,
    "commit": "https://github.com/openclaw/skills/commit/984d54a03596e275d95ee0247dfdffea2cf65362"
  },
  "history": [
    {
      "version": "2.2.0",
      "publishedAt": 1770736122035,
      "commit": "https://github.com/openclaw/skills/commit/8bb0f1a0215ff7dbc51595945790f90e49641952"
    },
    {
      "version": "2.0.2",
      "publishedAt": 1770733546179,
      "commit": "https://github.com/openclaw/skills/commit/c3ced33d1de52105643101482e0e337c14de7217"
    }
  ]
}
```

### lib/indexer.js

```javascript
/**
 * File-Level Indexer
 * Builds SQLite index with FTS5 for keyword search
 */

const fs = require('fs');
const path = require('path');
const { extractFileMetadata } = require('./metadata');

/**
 * Find all markdown files recursively
 */
function findMarkdownFiles(dir, files = []) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    
    if (entry.isDirectory()) {
      // Skip non-English docs and node_modules
      if (!['zh-CN', 'node_modules', '.git'].includes(entry.name)) {
        findMarkdownFiles(fullPath, files);
      }
    } else if (entry.name.endsWith('.md')) {
      files.push(fullPath);
    }
  }
  
  return files;
}

/**
 * Build the index
 */
async function buildIndex(docsPath, indexPath, options = {}) {
  const { onProgress } = options;
  
  // Ensure directory exists
  const indexDir = path.dirname(indexPath);
  fs.mkdirSync(indexDir, { recursive: true });
  
  // Remove old index
  if (fs.existsSync(indexPath)) {
    fs.unlinkSync(indexPath);
  }
  
  // Load SQLite
  const Database = require('better-sqlite3');
  const db = new Database(indexPath);
  
  // Create tables
  db.exec(`
    -- Main file metadata
    CREATE TABLE files (
      id INTEGER PRIMARY KEY,
      path TEXT UNIQUE,
      rel_path TEXT,
      title TEXT,
      headers TEXT,
      keywords TEXT,
      summary TEXT
    );
    
    -- FTS5 for fast keyword search
    CREATE VIRTUAL TABLE files_fts USING fts5(
      rel_path,
      title,
      headers,
      keywords,
      summary,
      content='files',
      content_rowid='id',
      tokenize='porter unicode61'
    );
    
    -- Triggers to keep FTS in sync
    CREATE TRIGGER files_ai AFTER INSERT ON files BEGIN
      INSERT INTO files_fts(rowid, rel_path, title, headers, keywords, summary)
      VALUES (new.id, new.rel_path, new.title, new.headers, new.keywords, new.summary);
    END;
    
    CREATE INDEX idx_files_path ON files(path);
  `);
  
  // Find files
  const files = findMarkdownFiles(docsPath);
  
  // Prepare insert
  const insert = db.prepare(`
    INSERT INTO files (path, rel_path, title, headers, keywords, summary)
    VALUES (?, ?, ?, ?, ?, ?)
  `);
  
  let indexed = 0;
  let errors = 0;
  
  for (let i = 0; i < files.length; i++) {
    const filePath = files[i];
    const relPath = filePath.replace(docsPath + '/', '');
    
    try {
      const content = fs.readFileSync(filePath, 'utf8');
      const meta = extractFileMetadata(content, filePath);
      
      insert.run(
        filePath,
        relPath,
        meta.title,
        meta.headers.join(' | '),
        meta.keywords.join(' '),
        meta.summary
      );
      
      indexed++;
      
      if (onProgress && (i % 20 === 0 || i === files.length - 1)) {
        onProgress({ current: i + 1, total: files.length, indexed, errors });
      }
      
    } catch (e) {
      errors++;
      console.error(`  ❌ ${relPath}: ${e.message}`);
    }
  }
  
  db.close();
  
  return { total: files.length, indexed, errors };
}

module.exports = {
  buildIndex,
  findMarkdownFiles
};
```

### lib/metadata.js

```javascript
/**
 * File Metadata Extraction
 * Extracts searchable metadata from markdown documentation files
 */

/**
 * Extract title (first H1)
 */
function extractTitle(lines) {
  for (const line of lines) {
    const match = line.match(/^#\s+(.+)$/);
    if (match) return match[1].trim();
  }
  return null;
}

/**
 * Extract all headers (H2, H3)
 */
function extractHeaders(lines) {
  const headers = [];
  for (const line of lines) {
    const match = line.match(/^#{2,3}\s+(.+)$/);
    if (match) {
      headers.push(match[1].trim());
    }
  }
  return headers;
}

/**
 * Extract first meaningful paragraph as summary
 */
function extractSummary(lines) {
  let inParagraph = false;
  let paragraph = [];
  
  for (const line of lines) {
    // Skip frontmatter
    if (line === '---') continue;
    // Skip headers
    if (line.startsWith('#')) {
      if (paragraph.length > 0) break;
      continue;
    }
    // Skip empty lines before paragraph
    if (!line.trim() && !inParagraph) continue;
    // End of paragraph
    if (!line.trim() && inParagraph) break;
    // Skip code blocks
    if (line.startsWith('```')) continue;
    
    inParagraph = true;
    paragraph.push(line.trim());
  }
  
  return paragraph.join(' ').slice(0, 300);
}

/**
 * Extract keywords from content
 * - Config keys (camelCase in backticks or YAML)
 * - camelCase words anywhere in text
 * - YAML keys
 * - Error codes (ALLCAPS)
 * - Code terms in backticks
 */
function extractKeywords(content) {
  const keywords = new Set();
  
  // Backtick content (config keys, commands, etc.)
  const backtickMatches = content.match(/`([^`]+)`/g) || [];
  for (const match of backtickMatches) {
    const term = match.replace(/`/g, '').trim();
    // Skip long code snippets, keep short terms
    if (term.length > 0 && term.length < 40 && !term.includes('\n')) {
      // Split on common delimiters
      const parts = term.split(/[.\s/=:]+/);
      for (const part of parts) {
        if (part.length > 1 && part.length < 30) {
          keywords.add(part.toLowerCase());
        }
      }
    }
  }
  
  // camelCase words (config keys like requireMention, allowGroups)
  const camelMatches = content.match(/\b[a-z][a-z0-9]*[A-Z][a-zA-Z0-9]*\b/g) || [];
  for (const match of camelMatches) {
    keywords.add(match.toLowerCase());
  }
  
  // YAML-style keys at start of line
  const yamlMatches = content.match(/^\s{0,4}([a-zA-Z][a-zA-Z0-9_]+):/gm) || [];
  for (const match of yamlMatches) {
    const key = match.replace(':', '').trim();
    if (key.length > 1) {
      keywords.add(key.toLowerCase());
    }
  }
  
  // Error codes (ALLCAPS with underscores)
  const errorMatches = content.match(/\b[A-Z][A-Z0-9_]{2,}\b/g) || [];
  for (const match of errorMatches) {
    // Skip common non-error terms
    if (!['README', 'TODO', 'NOTE', 'API', 'URL', 'HTTP', 'JSON', 'YAML'].includes(match)) {
      keywords.add(match.toLowerCase());
    }
  }
  
  return [...keywords];
}

/**
 * Extract full metadata from a file
 */
function extractFileMetadata(content, filePath) {
  const lines = content.split('\n');
  
  const title = extractTitle(lines);
  const headers = extractHeaders(lines);
  const keywords = extractKeywords(content);
  const summary = extractSummary(lines);
  
  // Build searchable text blob for FTS
  const searchText = [
    title || '',
    headers.join(' '),
    keywords.join(' '),
    summary
  ].join(' ').toLowerCase();
  
  // Build embedding text (more context for vectors)
  const embeddingText = [
    title || '',
    headers.join('. '),
    summary,
    keywords.slice(0, 20).join(', ')
  ].join('\n');
  
  return {
    path: filePath,
    title,
    headers,
    keywords,
    summary,
    searchText,
    embeddingText
  };
}

module.exports = {
  extractTitle,
  extractHeaders,
  extractSummary,
  extractKeywords,
  extractFileMetadata
};
```

### lib/search.js

```javascript
/**
 * FTS5 Keyword Search
 * Returns file paths ranked by relevance
 */

const fs = require('fs');

/**
 * Build FTS5 query from natural language
 */
function buildFtsQuery(query) {
  const terms = query
    .toLowerCase()
    .replace(/[^\w\s]/g, ' ')
    .split(/\s+/)
    .filter(t => t.length > 1)
    .filter(t => !['the', 'a', 'an', 'is', 'are', 'how', 'do', 'i', 'to', 'in', 'on', 'for', 'what', 'why'].includes(t));
  
  if (terms.length === 0) return null;
  
  return terms.map(t => `"${t}"*`).join(' OR ');
}

/**
 * Search docs using FTS5
 */
async function search(indexPath, query, options = {}) {
  const { topK = 3, candidateMultiplier = 5 } = options;
  
  if (!fs.existsSync(indexPath)) {
    throw new Error('Index not found. Run: node docs-index.js rebuild');
  }
  
  const Database = require('better-sqlite3');
  const db = new Database(indexPath, { readonly: true });
  
  const ftsQuery = buildFtsQuery(query);
  let candidates = [];
  
  if (ftsQuery) {
    try {
      candidates = db.prepare(`
        SELECT 
          f.id,
          f.path,
          f.rel_path as rel_path,
          f.title,
          f.headers,
          f.keywords,
          f.summary,
          bm25(files_fts, 2.0, 3.0, 2.0, 1.5, 1.0) as bm25_score
        FROM files_fts
        INNER JOIN files f ON files_fts.rowid = f.id
        WHERE files_fts MATCH ?
        ORDER BY bm25_score ASC
        LIMIT ?
      `).all(ftsQuery, topK * candidateMultiplier);
    } catch (e) {
      candidates = [];
    }
  }
  
  // If FTS returns few results, add more from all files
  if (candidates.length < topK * 2) {
    const allFiles = db.prepare(`
      SELECT id, path, rel_path, title, headers, keywords, summary
      FROM files
      WHERE id NOT IN (${candidates.map(c => c.id).join(',') || '0'})
      LIMIT ?
    `).all(topK * candidateMultiplier - candidates.length);
    
    candidates = [...candidates, ...allFiles.map(f => ({ ...f, bm25_score: 0 }))];
  }
  
  const results = candidates.map(candidate => {
    // Normalize BM25: more negative = better match
    const score = candidate.bm25_score 
      ? Math.min(1, Math.max(0, -candidate.bm25_score / 10))
      : 0;
    
    const queryTerms = query.toLowerCase().split(/\s+/);
    const matchedKeywords = (candidate.keywords || '').split(' ')
      .filter(k => queryTerms.some(qt => k.includes(qt) || qt.includes(k)))
      .slice(0, 5);
    
    return {
      path: candidate.path,
      relPath: candidate.rel_path,
      title: candidate.title,
      summary: candidate.summary,
      matchedKeywords,
      score
    };
  });
  
  results.sort((a, b) => b.score - a.score);
  db.close();
  
  return results.slice(0, topK);
}

/**
 * Format search results for display
 */
function formatResults(results, query) {
  const lines = [];
  
  lines.push(`🔍 Query: ${query}\n`);
  
  if (results.length === 0) {
    lines.push('❌ No matching docs found');
    return lines.join('\n');
  }
  
  const best = results[0];
  lines.push(`🎯 Best match:`);
  lines.push(`   ${best.relPath}`);
  if (best.title) lines.push(`   "${best.title}"`);
  if (best.matchedKeywords.length > 0) {
    lines.push(`   Keywords: ${best.matchedKeywords.join(', ')}`);
  }
  lines.push(`   Score: ${best.score.toFixed(2)}`);
  lines.push('');
  
  if (results.length > 1) {
    lines.push(`📄 Also relevant:`);
    for (const result of results.slice(1)) {
      lines.push(`   ${result.relPath} (${result.score.toFixed(2)})`);
      if (result.matchedKeywords.length > 0) {
        lines.push(`      Keywords: ${result.matchedKeywords.join(', ')}`);
      }
    }
    lines.push('');
  }
  
  lines.push(`💡 Read with:`);
  lines.push(`   cat ${best.path}`);
  
  return lines.join('\n');
}

module.exports = {
  search,
  formatResults,
  buildFtsQuery
};
```

### package.json

```json
{
  "name": "search-openclaw-docs",
  "version": "2.2.0",
  "description": "OpenClaw agent skill for semantic search across documentation - returns file paths to read",
  "author": "k-karman",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/karmanverma/search-openclaw-docs.git"
  },
  "keywords": [
    "openclaw",
    "skill",
    "documentation",
    "search",
    "fts5",
    "sqlite"
  ],
  "dependencies": {
    "better-sqlite3": "^11.0.0"
  }
}
```

### scripts/docs-index.js

```javascript
#!/usr/bin/env node
/**
 * OpenClaw Docs Index Builder
 * Builds file-level index with FTS5 + embeddings
 * 
 * Usage: node docs-index.js rebuild
 */

const fs = require('fs');
const path = require('path');
const { buildIndex } = require('../lib/indexer');

const DOCS_PATH = process.env.DOCS_PATH || '/usr/lib/node_modules/openclaw/docs';
const INDEX_DIR = path.join(process.env.HOME, '.openclaw/docs-index');
const INDEX_PATH = path.join(INDEX_DIR, 'openclaw-docs.sqlite');
const META_PATH = path.join(INDEX_DIR, 'index-meta.json');

async function rebuild() {
  console.log('🔨 Building OpenClaw docs index...');
  console.log(`📁 Docs path: ${DOCS_PATH}`);
  console.log(`💾 Index path: ${INDEX_PATH}`);
  console.log('');
  
  if (!fs.existsSync(DOCS_PATH)) {
    console.error(`❌ Docs path not found: ${DOCS_PATH}`);
    process.exit(1);
  }
  
  const startTime = Date.now();
  
  const result = await buildIndex(DOCS_PATH, INDEX_PATH, {
    onProgress: ({ current, total, indexed, errors }) => {
      console.log(`  📊 Progress: ${current}/${total} files (${indexed} indexed, ${errors} errors)`);
    }
  });
  
  const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
  
  // Save metadata
  const meta = {
    version: '2.0.0',
    indexedAt: new Date().toISOString(),
    docsPath: DOCS_PATH,
    filesIndexed: result.indexed,
    errors: result.errors,
    buildTimeSeconds: parseFloat(elapsed),
    indexType: 'file-level',
    features: ['fts5', 'vector-rerank']
  };
  
  fs.mkdirSync(INDEX_DIR, { recursive: true });
  fs.writeFileSync(META_PATH, JSON.stringify(meta, null, 2));
  
  console.log('');
  console.log('✅ Index built successfully!');
  console.log(`   Files indexed: ${result.indexed}`);
  console.log(`   Errors: ${result.errors}`);
  console.log(`   Build time: ${elapsed}s`);
  
  if (fs.existsSync(INDEX_PATH)) {
    const stats = fs.statSync(INDEX_PATH);
    console.log(`   Index size: ${(stats.size / 1024 / 1024).toFixed(2)} MB`);
  }
  
  // Post-install guidance
  console.log('');
  console.log('─'.repeat(50));
  console.log('📋 SETUP TIPS:');
  console.log('');
  console.log('1. Add to your AGENTS.md (recommended):');
  console.log('   "When asked about OpenClaw, search docs first:');
  console.log('    node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-search.js query"');
  console.log('');
  console.log('2. Test it:');
  console.log('   node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-search.js "discord"');
  console.log('');
  console.log('Full setup guide: ~/.openclaw/skills/search-openclaw-docs/POST_INSTALL.md');
  console.log('─'.repeat(50));
}

function status() {
  require('./docs-status.js');
}

// Main
const command = process.argv[2];

switch (command) {
  case 'rebuild':
    rebuild().catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
    break;
  case 'status':
    status();
    break;
  default:
    console.log('OpenClaw Docs Index Builder');
    console.log('');
    console.log('Usage: node docs-index.js <command>');
    console.log('');
    console.log('Commands:');
    console.log('  rebuild  - Build/rebuild the docs index');
    console.log('  status   - Check index status');
}
```

### scripts/docs-search.js

```javascript
#!/usr/bin/env node
/**
 * OpenClaw Docs Search v2
 * File-centric retrieval with keyword filter + vector rerank
 * 
 * Usage: node docs-search.js "your query"
 */

const path = require('path');
const { search, formatResults } = require('../lib/search');

const INDEX_PATH = path.join(process.env.HOME, '.openclaw/docs-index/openclaw-docs.sqlite');

async function main() {
  const query = process.argv.slice(2).join(' ');
  
  if (!query) {
    console.log('OpenClaw Docs Search v2');
    console.log('');
    console.log('Usage: node docs-search.js "your query"');
    console.log('');
    console.log('Examples:');
    console.log('  node docs-search.js "discord requireMention"');
    console.log('  node docs-search.js "webhook setup"');
    console.log('  node docs-search.js "memory search configuration"');
    console.log('');
    console.log('Options:');
    console.log('  --top=N    Return top N results (default: 3)');
    console.log('  --json     Output as JSON');
    process.exit(1);
  }
  
  // Parse options
  const args = process.argv.slice(2);
  const options = {};
  const queryParts = [];
  
  for (const arg of args) {
    if (arg.startsWith('--top=')) {
      options.topK = parseInt(arg.split('=')[1]) || 3;
    } else if (arg === '--json') {
      options.json = true;
    } else {
      queryParts.push(arg);
    }
  }
  
  const searchQuery = queryParts.join(' ');
  
  try {
    const results = await search(INDEX_PATH, searchQuery, options);
    
    if (options.json) {
      console.log(JSON.stringify(results, null, 2));
    } else {
      console.log(formatResults(results, searchQuery));
    }
  } catch (e) {
    console.error(`❌ Error: ${e.message}`);
    process.exit(1);
  }
}

main();
```

### scripts/docs-status.js

```javascript
#!/usr/bin/env node
/**
 * OpenClaw Docs Index Status
 */

const fs = require('fs');
const path = require('path');

const INDEX_DIR = path.join(process.env.HOME, '.openclaw/docs-index');
const INDEX_PATH = path.join(INDEX_DIR, 'openclaw-docs.sqlite');
const META_PATH = path.join(INDEX_DIR, 'index-meta.json');

console.log('📊 OpenClaw Docs Index Status\n');

if (!fs.existsSync(META_PATH)) {
  console.log('❌ Index not found');
  console.log('   Run: node ~/.openclaw/skills/search-openclaw-docs/scripts/docs-index.js rebuild\n');
  process.exit(1);
}

const meta = JSON.parse(fs.readFileSync(META_PATH, 'utf8'));

console.log(`Files indexed: ${meta.filesIndexed}`);
console.log(`Indexed at: ${meta.indexedAt}`);
console.log(`Build time: ${meta.buildTimeSeconds}s`);

if (fs.existsSync(INDEX_PATH)) {
  const stats = fs.statSync(INDEX_PATH);
  console.log(`Index size: ${(stats.size / 1024 / 1024).toFixed(2)} MB`);
}

const indexDate = new Date(meta.indexedAt);
const now = new Date();
const daysSinceIndex = Math.floor((now - indexDate) / (1000 * 60 * 60 * 24));

if (daysSinceIndex > 7) {
  console.log(`\n⚠️  Index is ${daysSinceIndex} days old - consider rebuilding`);
}

console.log(`\nSearch mode: 📝 FTS5 keyword search (fully offline)`);

console.log('\n' + '─'.repeat(40));
if (fs.existsSync(INDEX_PATH) && meta.filesIndexed > 0) {
  console.log('✅ Index ready');
} else {
  console.log('❌ Index needs rebuild');
}
```

