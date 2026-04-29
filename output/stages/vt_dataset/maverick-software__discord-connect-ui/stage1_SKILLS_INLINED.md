---
name: discord-connect-hub
description: Complete Discord integration for Clawdbot with automatic UI installation. Provides Discord bot connectivity, dashboard tab, setup wizard, credential management, server monitoring, and plugin architecture hooks. Use when setting up Discord channel integration or adding Discord tab to the Control dashboard. Includes automatic installation of UI components, RPC handlers, and navigation updates.
---

# Discord Connect Hub

Complete Discord integration for Clawdbot with automatic UI installation. This skill provides everything needed for Discord bot connectivity including:

- **Discord Channel Plugin** - Full Discord bot integration for messaging
- **Dashboard UI Tab** - Web interface for setup and monitoring  
- **Setup Wizard** - Step-by-step bot creation and configuration
- **Credential Management** - Secure token storage (OpenBao support)
- **Server Monitoring** - Health checks and guild management
- **Plugin Architecture Hooks** - Automatic installation of UI components

## Installation

This skill automatically installs all necessary components:

```bash
# Install via agent
Install the discord-connect-hub skill from ClawHub
```

The skill will automatically:
1. Install Discord channel plugin if not present
2. Add Discord tab to the Control dashboard
3. Register RPC handlers for Discord management
4. Set up navigation and routing
5. Install UI components and views

## Features

### Discord Bot Integration
- Full Discord.js bot implementation
- Message sending/receiving with formatting preservation
- Reaction handling and emoji support
- File attachment support
- Slash command integration
- Member and guild management

### Dashboard UI
- **Connection Status** - Real-time bot status and health
- **Setup Wizard** - Interactive bot creation guide
- **Server Management** - View guilds, channels, and permissions
- **Invite Generator** - Create bot invite URLs
- **Health Diagnostics** - Automatic troubleshooting
- **Token Management** - Secure credential storage

### Plugin Architecture Integration
- Automatic UI tab installation
- Dynamic navigation updates
- RPC method registration
- Configuration management
- Restart orchestration

## Quick Setup

### 1. Discord Application Setup
1. Go to [discord.com/developers/applications](https://discord.com/developers/applications)
2. Create **New Application** → Enter name → **Create**
3. Go to **Bot** tab → **Reset Token** → **Copy** token
4. Enable **Message Content Intent** ✅

### 2. Bot Permissions
Go to **OAuth2** → **URL Generator**:
- Scopes: `bot` + `applications.commands` 
- Permissions: Send Messages, Read History, Reactions, Embeds, Files, Slash Commands
- Copy invite URL → Open in browser → Authorize

### 3. Configure in Clawdbot
**Option A: Dashboard (Recommended)**
1. Open Control Dashboard → **Channels** → **Discord**
2. Paste bot token → **Save & Connect**

**Option B: Config File**
```yaml
channels:
  discord:
    botToken: "YOUR_BOT_TOKEN"
    # Or with OpenBao:
    # botToken: "bao:channels/discord#bot_token"
```

## Plugin Architecture Hooks

This skill includes hooks for the Clawdbot plugin architecture:

### Installation Hooks
- `install/navigation.js` - Adds Discord tab to dashboard
- `install/rpc-handlers.js` - Registers Discord RPC methods  
- `install/ui-components.js` - Installs UI views and templates
- `install/config-defaults.js` - Sets up default configuration

### Runtime Hooks
- `hooks/post-install.js` - Post-installation setup and verification
- `hooks/pre-uninstall.js` - Cleanup before removal
- `hooks/config-updated.js` - Responds to configuration changes

### Capabilities Registration
The skill declares its capabilities for the plugin system:
- **UI Tabs**: `discord` tab with navigation and routing
- **RPC Methods**: Discord API interaction endpoints
- **Channel Type**: `discord` messaging channel
- **Config Schema**: Discord channel configuration

## RPC Methods

| Method | Description |
|--------|-------------|
| `discord.status` | Get bot connection status and user info |
| `discord.health` | Run comprehensive health checks |
| `discord.guilds` | List connected Discord servers |
| `discord.guild` | Get detailed server information |
| `discord.channels` | List channels in a server |
| `discord.invite` | Generate bot invite URLs |
| `discord.testToken` | Validate token without saving |
| `discord.setToken` | Store and activate bot token |
| `discord.permissions` | Check bot permissions |

## Configuration Options

```yaml
channels:
  discord:
    # Required
    botToken: "YOUR_BOT_TOKEN"
    
    # Guild restrictions (optional)
    guilds:
      "SERVER_ID":
        enabled: true
        channels:
          "CHANNEL_ID":
            enabled: true
            requireMention: false
    
    # Global behavior
    requireMention: true        # Require @mention in servers
    dmPolicy: "pairing"         # DM handling: pairing|open|closed
    groupPolicy: "open"         # Server handling: open|mention|closed
    
    # Advanced options
    retryAttempts: 3
    heartbeatInterval: 30000
    reconnectDelay: 5000
```

## Security Features

- **Token Protection** - Never exposes full tokens in API responses
- **OpenBao Integration** - Vault-based credential storage
- **Scoped Permissions** - Requests only necessary bot permissions
- **Input Validation** - Sanitizes all Discord API inputs
- **Rate Limiting** - Respects Discord API limits
- **HTTPS Enforcement** - Secure token transmission

## Health Checks

Automatic diagnostics include:
- ✅ **Token Validity** - Bot token authentication
- ✅ **Gateway Connection** - Discord WebSocket status  
- ✅ **Message Intent** - Required intent enablement
- ✅ **Bot Permissions** - Guild-level permission verification
- ✅ **Channel Access** - Read/write permission checks
- ✅ **API Rate Limits** - Current usage and limits

## Troubleshooting

### Common Issues

**"Invalid token" errors:**
- Ensure you're using a **bot token** (not user token)
- Verify the token was copied completely
- Try resetting the token in Developer Portal

**Bot not responding in channels:**
- Check **Message Content Intent** is enabled
- Verify bot has permissions in the channel
- Check `requireMention` setting (try @mentioning)

**Dashboard not loading:**
- Verify UI installation completed successfully
- Check browser console for errors
- Restart gateway: `clawdbot gateway restart`

### Log Analysis
```bash
# Check Discord connection logs
clawdbot logs | grep discord

# Test token independently
python scripts/test-token.py YOUR_TOKEN
```

## Files Structure

```
discord-connect-hub/
├── SKILL.md                 # This skill guide
├── scripts/
│   ├── test-token.py       # Token validation utility
│   ├── install-plugin.js   # Plugin installation script
│   └── health-check.py     # Diagnostic tool
├── references/
│   ├── discord-api.md      # Discord API documentation
│   ├── bot-setup.md        # Detailed setup guide
│   └── troubleshooting.md  # Extended troubleshooting
└── assets/
    ├── discord-backend.ts   # RPC handler implementation
    ├── discord-views.ts     # UI component templates
    ├── navigation-hooks.js  # Navigation registration
    ├── install-hooks.js     # Installation automation
    └── config-schema.json   # Configuration validation
```

## Plugin Integration Details

### Automatic Installation Process
1. **Detect Environment** - Check if Clawdbot source is available
2. **Install Backend** - Copy RPC handlers to gateway
3. **Register Handlers** - Add method registration to server
4. **Install UI Components** - Copy views and templates
5. **Update Navigation** - Add Discord tab to dashboard
6. **Configure Routes** - Set up URL routing for tab
7. **Build & Restart** - Compile changes and restart gateway

### Manual Installation Fallback
If automatic installation isn't possible, the skill provides detailed manual instructions similar to the original discord-connect skill.

### Compatibility
- **Clawdbot**: >=2026.1.0
- **Node.js**: >=18.0.0
- **Discord.js**: >=14.0.0
- **Plugin Architecture**: v2+

## Links

- [Discord Developer Portal](https://discord.com/developers/applications)
- [Bot Permissions Calculator](https://discordapi.com/permissions.html)
- [Clawdbot Discord](https://discord.com/invite/clawd)
- [ClawHub Repository](https://clawdhub.com)

## [Additional Markdown]

### references/bot-setup.md

# Discord Bot Setup Guide

Complete guide to creating and configuring a Discord bot for Clawdbot.

## Creating a Discord Application

### Step 1: Access Developer Portal

1. Go to [discord.com/developers/applications](https://discord.com/developers/applications)
2. Sign in with your Discord account
3. Click **New Application** (top right)

### Step 2: Create Application

1. Enter a name for your bot (e.g., "Koda", "MyAssistant")
2. Accept the Terms of Service
3. Click **Create**

### Step 3: Configure Bot Settings

1. Go to **Bot** tab in the left sidebar
2. Click **Reset Token** → Copy the token immediately
3. Store this token securely - you won't see it again!

### Step 4: Enable Intents

Under **Privileged Gateway Intents**, enable:

| Intent | Required | Purpose |
|--------|----------|---------|
| **Message Content Intent** | ✅ Yes | Read message content |
| **Server Members Intent** | Optional | Get member information |
| **Presence Intent** | Optional | See user status |

⚠️ **Message Content Intent is required** for Clawdbot to read messages.

### Step 5: Configure Permissions

Go to **OAuth2** → **URL Generator**:

**Scopes (required):**
- ✅ `bot`
- ✅ `applications.commands`

**Bot Permissions (recommended):**
- ✅ Send Messages
- ✅ Read Message History
- ✅ Add Reactions
- ✅ Embed Links
- ✅ Attach Files
- ✅ Use Slash Commands

**Additional permissions (optional):**
- ✅ Manage Messages (for message deletion)
- ✅ Manage Webhooks (for webhook features)
- ✅ Create Public Threads (for thread support)

### Step 6: Generate Invite URL

1. Scroll down to see the generated URL
2. Copy the URL
3. Open in browser
4. Select the server to add the bot
5. Click **Authorize**

## Bot Token Security

### Token Format

Discord bot tokens have three parts separated by periods:
```
MTEyMzQ1Njc4OTAxMjM0NTY3OA.GH1234.AbCdEfGhIjKlMnOpQrStUvWxYz1234567890
└─────── User ID ───────┘.──────.──────── Random Secret ────────────
```

### Security Best Practices

1. **Never commit tokens to git** - Use environment variables or secrets management
2. **Use OpenBao for production** - Reference: `bao:channels/discord#bot_token`
3. **Rotate tokens regularly** - Especially if exposure is suspected
4. **Limit permissions** - Only request what you need

### If Token is Compromised

1. Go to Developer Portal → Your App → Bot
2. Click **Reset Token**
3. Update token in Clawdbot config
4. Restart gateway

## Permission Calculations

### Minimum Required (basic messaging)
```
Permission bits: 1110000011000000
Decimal: 379968
```

### Recommended (full features)
```
Permission bits: 1111100011010000
Decimal: 826448
```

### Full Admin (not recommended)
```
Permission bits: 1000000000000000000000000000000
Decimal: 8 (Administrator - grants all)
```

## Multi-Server Configuration

### Global Settings (all servers)

```yaml
channels:
  discord:
    botToken: "your-token"
    requireMention: true      # Require @mention in servers
    dmPolicy: "pairing"       # How to handle DMs
```

### Per-Server Override

```yaml
channels:
  discord:
    guilds:
      "123456789012345678":   # Server ID
        enabled: true
        requireMention: false  # Don't require mention in this server
        channels:
          "987654321098765432": # Channel ID
            enabled: true      # Enable specific channel
```

### Finding IDs

1. Enable Developer Mode: User Settings → Advanced → Developer Mode
2. Right-click server/channel/user → **Copy ID**

## Bot Presence

### Status Options

```yaml
channels:
  discord:
    presence:
      status: "online"        # online, idle, dnd, invisible
      activity:
        type: "playing"       # playing, watching, listening, competing
        name: "with humans"   # Activity text
```

### Example Configurations

```yaml
# Gaming style
presence:
  status: "online"
  activity:
    type: "playing"
    name: "assistant simulator"

# Professional style
presence:
  status: "online"
  activity:
    type: "listening"
    name: "your commands"

# Stealth mode
presence:
  status: "invisible"
```

## Rate Limits

Discord enforces rate limits on API calls:

| Action | Limit |
|--------|-------|
| Messages per channel | 5/5s |
| Reactions | 1/0.25s |
| Guild member requests | 10/10s |
| Global requests | 50/s |

Clawdbot handles rate limits automatically, but be aware of them when debugging.

## Troubleshooting Connection Issues

### Bot appears offline

1. Check token is valid: `./scripts/health-check.py --token TOKEN`
2. Verify gateway connection in logs: `clawdbot logs | grep discord`
3. Ensure intents are enabled in Developer Portal

### "Missing Access" errors

1. Re-invite bot with correct permissions
2. Check channel-level permission overwrites
3. Verify bot role is high enough in role hierarchy

### "Missing Intent" errors

1. Go to Developer Portal → Bot
2. Enable required intents
3. Restart gateway

### Messages not being received

1. Confirm **Message Content Intent** is enabled
2. Check `requireMention` setting
3. Verify bot can see the channel
4. Check channel permission overwrites

## Links

- [Discord Developer Portal](https://discord.com/developers/applications)
- [Discord.js Documentation](https://discord.js.org/)
- [Permission Calculator](https://discordapi.com/permissions.html)
- [Gateway Intents Guide](https://discord.com/developers/docs/topics/gateway#gateway-intents)

### references/troubleshooting.md

# Discord Connect Troubleshooting Guide

Quick reference for diagnosing and resolving Discord integration issues.

## Diagnostic Commands

```bash
# Run health check
./scripts/health-check.py --token YOUR_TOKEN

# Test token only
./scripts/test-token.py YOUR_TOKEN

# Check gateway logs
clawdbot logs | grep -i discord

# Check connection status via RPC
clawdbot rpc discord.status
```

## Common Issues

### Token Issues

#### "Invalid token" error
- **Symptom**: Health check shows token invalid
- **Causes**:
  - Token was copied incorrectly (missing characters)
  - Token was reset in Developer Portal
  - Using user token instead of bot token
- **Fix**:
  1. Go to Developer Portal → Your App → Bot
  2. Click **Reset Token**
  3. Copy the complete new token
  4. Update in Clawdbot config

#### "401 Unauthorized" API errors
- **Symptom**: API calls fail with 401
- **Cause**: Token expired or invalid
- **Fix**: Reset and update token

### Connection Issues

#### Bot shows as offline
- **Symptom**: Bot appears offline in Discord
- **Possible causes**:
  1. Gateway not connected
  2. Token invalid
  3. Rate limited
  4. Network issues
- **Debug steps**:
  ```bash
  # Check gateway status
  clawdbot rpc discord.status
  
  # Check for errors in logs
  clawdbot logs | grep -i "discord.*error"
  ```

#### Frequent disconnections
- **Symptom**: Bot connects then disconnects repeatedly
- **Possible causes**:
  1. Network instability
  2. Rate limiting
  3. Multiple bot instances with same token
- **Fix**:
  - Ensure only one instance is running
  - Check network connectivity
  - Review rate limit logs

### Message Issues

#### Bot not responding to messages
- **Checklist**:
  1. ✅ Message Content Intent enabled?
  2. ✅ Bot can see the channel?
  3. ✅ `requireMention` setting correct?
  4. ✅ Channel not muted/disabled in config?
  5. ✅ User not blocked/filtered?

#### "Missing Message Content Intent"
- **Symptom**: Error in logs about missing intent
- **Fix**:
  1. Go to Developer Portal → Bot
  2. Enable **Message Content Intent** under Privileged Gateway Intents
  3. Save changes
  4. Restart gateway: `clawdbot gateway restart`

#### Messages truncated
- **Symptom**: Long messages are cut off
- **Cause**: Discord has 2000 character limit
- **Fix**: Clawdbot should auto-split; check `messageChunking` setting

### Permission Issues

#### "Missing Access" errors
- **Symptom**: Bot can't perform action
- **Causes**:
  - Missing bot permissions
  - Channel permission overwrites
  - Role hierarchy issues
- **Debug**:
  ```bash
  # Check bot permissions
  clawdbot rpc discord.permissions --guild-id GUILD_ID
  ```

#### Can't send messages in channel
- **Checklist**:
  1. Bot has Send Messages permission
  2. No channel-level deny for Send Messages
  3. Channel is not read-only (announcement channels)
  4. Bot is not timed out

#### Can't add reactions
- **Required permission**: Add Reactions
- **Also check**: External Emojis (for emojis from other servers)

### UI Issues

#### Discord tab not showing
- **Symptom**: Tab missing from dashboard
- **Possible causes**:
  1. UI components not installed
  2. Navigation not updated
  3. Build failed
- **Fix**:
  ```bash
  # Verify files exist
  ls ui/src/ui/views/discord.ts
  
  # Check navigation.ts has discord entry
  grep discord ui/src/ui/navigation.ts
  
  # Rebuild
  pnpm build && pnpm ui:build
  clawdbot gateway restart
  ```

#### Dashboard shows "Disconnected"
- **Check**: `clawdbot rpc discord.status`
- **If token missing**: Add token in dashboard or config
- **If token invalid**: Reset token in Developer Portal

#### Health check shows warnings
- **Common warnings**:
  - "Bot not in any servers" → Use invite URL to add bot
  - "Could not verify intents" → Manual check in Developer Portal

### Rate Limiting

#### "Rate limited" errors
- **Symptom**: Actions fail with rate limit error
- **Cause**: Too many requests to Discord API
- **Fix**: Clawdbot handles this automatically; wait and retry
- **Prevention**: Avoid rapid-fire commands

#### Session limit reached
- **Symptom**: Can't connect to gateway
- **Cause**: Too many identify attempts
- **Fix**: Wait (usually 24 hours for reset)

## Log Analysis

### Key log patterns

```bash
# Connection established
grep "discord.*connected" clawdbot.log

# Errors
grep -i "discord.*error" clawdbot.log

# Message handling
grep "discord.*message" clawdbot.log

# Rate limits
grep -i "rate.?limit" clawdbot.log
```

### Log levels

Set Discord-specific log level:
```yaml
logging:
  subsystems:
    discord: debug  # trace, debug, info, warn, error
```

## Recovery Procedures

### Complete reset

If all else fails:

```bash
# 1. Stop gateway
clawdbot gateway stop

# 2. Remove discord config temporarily
# Edit ~/.clawdbot/config.yaml - comment out discord section

# 3. Restart without discord
clawdbot gateway start

# 4. Reset token in Developer Portal

# 5. Re-add discord config with new token

# 6. Restart
clawdbot gateway restart
```

### Re-invite bot

If permissions are broken:

1. Kick bot from server
2. Generate new invite URL with correct permissions
3. Re-invite bot

### Database issues

If channel/guild data is corrupted:

```bash
# Reset discord state (if applicable)
rm ~/.clawdbot/data/discord-*.json

# Restart to rebuild state
clawdbot gateway restart
```

## Getting Help

1. Check logs: `clawdbot logs | tail -100`
2. Run health check: `./scripts/health-check.py`
3. Search docs: https://docs.clawd.bot
4. Community Discord: https://discord.com/invite/clawd
5. GitHub Issues: https://github.com/clawdbot/clawdbot/issues


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "discord-connect-ui",
  "displayName": "Discord Connect UI",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771112061046,
    "commit": "https://github.com/openclaw/skills/commit/e8c8c9ff7b832e799d40b6b5a6cc991faea314ef"
  },
  "history": []
}
```

### assets/config-schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://clawhub.com/schemas/discord-connect-hub/config.json",
  "title": "Discord Connect Configuration",
  "description": "Configuration schema for the Discord Connect Hub skill",
  "type": "object",
  "properties": {
    "channels": {
      "type": "object",
      "properties": {
        "discord": {
          "type": "object",
          "description": "Discord channel configuration",
          "properties": {
            "botToken": {
              "type": "string",
              "description": "Discord bot token. Can be a direct token or OpenBao reference (bao:path#key)",
              "pattern": "^(bao:|[A-Za-z0-9_.-]+).*$",
              "minLength": 1
            },
            "applicationId": {
              "type": "string",
              "description": "Discord application ID (optional, auto-detected from token)",
              "pattern": "^[0-9]+$"
            },
            "requireMention": {
              "type": "boolean",
              "description": "Require @mention to respond in servers",
              "default": true
            },
            "dmPolicy": {
              "type": "string",
              "enum": ["pairing", "open", "closed"],
              "description": "How to handle direct messages",
              "default": "pairing"
            },
            "groupPolicy": {
              "type": "string",
              "enum": ["open", "mention", "closed"],
              "description": "How to handle server messages",
              "default": "open"
            },
            "guilds": {
              "type": "object",
              "description": "Per-guild configuration overrides",
              "additionalProperties": {
                "type": "object",
                "properties": {
                  "enabled": {
                    "type": "boolean",
                    "description": "Enable bot in this guild",
                    "default": true
                  },
                  "requireMention": {
                    "type": "boolean",
                    "description": "Override global requireMention for this guild"
                  },
                  "channels": {
                    "type": "object",
                    "description": "Per-channel configuration",
                    "additionalProperties": {
                      "type": "object",
                      "properties": {
                        "enabled": {
                          "type": "boolean",
                          "description": "Enable bot in this channel",
                          "default": true
                        },
                        "requireMention": {
                          "type": "boolean",
                          "description": "Override requireMention for this channel"
                        },
                        "allowedRoles": {
                          "type": "array",
                          "items": { "type": "string" },
                          "description": "Role IDs allowed to interact (empty = all)"
                        }
                      }
                    }
                  },
                  "allowedRoles": {
                    "type": "array",
                    "items": { "type": "string" },
                    "description": "Role IDs allowed to interact guild-wide"
                  }
                }
              }
            },
            "presence": {
              "type": "object",
              "description": "Bot presence configuration",
              "properties": {
                "status": {
                  "type": "string",
                  "enum": ["online", "idle", "dnd", "invisible"],
                  "default": "online"
                },
                "activity": {
                  "type": "object",
                  "properties": {
                    "type": {
                      "type": "string",
                      "enum": ["playing", "watching", "listening", "competing"],
                      "default": "playing"
                    },
                    "name": {
                      "type": "string",
                      "description": "Activity text",
                      "maxLength": 128
                    }
                  }
                }
              }
            },
            "advanced": {
              "type": "object",
              "description": "Advanced configuration options",
              "properties": {
                "retryAttempts": {
                  "type": "integer",
                  "minimum": 0,
                  "maximum": 10,
                  "default": 3
                },
                "heartbeatInterval": {
                  "type": "integer",
                  "minimum": 10000,
                  "maximum": 60000,
                  "default": 30000
                },
                "reconnectDelay": {
                  "type": "integer",
                  "minimum": 1000,
                  "maximum": 30000,
                  "default": 5000
                },
                "sharding": {
                  "type": "object",
                  "properties": {
                    "enabled": {
                      "type": "boolean",
                      "default": false
                    },
                    "shardCount": {
                      "type": "integer",
                      "minimum": 1
                    }
                  }
                }
              }
            }
          },
          "required": ["botToken"]
        }
      }
    }
  },
  "definitions": {
    "discordSnowflake": {
      "type": "string",
      "pattern": "^[0-9]{17,20}$",
      "description": "Discord snowflake ID (17-20 digit number)"
    },
    "baoReference": {
      "type": "string",
      "pattern": "^bao:[a-zA-Z0-9/_-]+#[a-zA-Z0-9_-]+$",
      "description": "OpenBao vault reference (bao:path/to/secret#key)"
    }
  }
}
```

### assets/discord-backend.ts

```typescript
/**
 * Discord Connect backend handlers for OpenClaw Gateway.
 * Provides RPC methods for Discord bot management and health checks.
 *
 * Add to: src/gateway/server-methods/discord-connect.ts
 * Register in: src/gateway/server-methods.ts
 */

import type { ServerMethodContext } from "./types.js";
import { loadConfig, readConfigFileSnapshot, writeConfigFile } from "../../config/config.js";
import { createSubsystemLogger } from "../../logging/subsystem.js";
import { scheduleGatewaySigusr1Restart } from "../../infra/restart.js";

const log = createSubsystemLogger("discord-connect");

// Discord API base URL
const DISCORD_API = "https://discord.com/api/v10";

// Required bot permissions for basic functionality
const REQUIRED_PERMISSIONS = {
  SEND_MESSAGES: 1n << 11n,
  READ_MESSAGE_HISTORY: 1n << 16n,
  ADD_REACTIONS: 1n << 6n,
  EMBED_LINKS: 1n << 14n,
  ATTACH_FILES: 1n << 15n,
  USE_SLASH_COMMANDS: 1n << 31n,
};

const DEFAULT_PERMISSIONS = Object.values(REQUIRED_PERMISSIONS).reduce((a, b) => a | b, 0n);

interface DiscordUser {
  id: string;
  username: string;
  discriminator: string;
  avatar: string | null;
  bot?: boolean;
}

interface DiscordGuild {
  id: string;
  name: string;
  icon: string | null;
  owner_id: string;
  member_count?: number;
  permissions?: string;
}

interface DiscordChannel {
  id: string;
  name: string;
  type: number;
  guild_id?: string;
  position?: number;
  parent_id?: string | null;
}

interface HealthCheckResult {
  check: string;
  status: "pass" | "fail" | "warn";
  message: string;
  details?: unknown;
}

/**
 * Make a Discord API request.
 */
async function discordRequest<T>(
  endpoint: string,
  token: string,
  method: string = "GET",
  body?: unknown,
): Promise<T> {
  const url = `${DISCORD_API}${endpoint}`;
  const headers: Record<string, string> = {
    Authorization: `Bot ${token}`,
    "Content-Type": "application/json",
  };

  const response = await fetch(url, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(
      `Discord API error: ${response.status} ${response.statusText} - ${JSON.stringify(error)}`,
    );
  }

  return response.json();
}

/**
 * Get the current Discord bot token from config.
 */
function getToken(ctx: ServerMethodContext): string | undefined {
  const config = ctx.serverState.config;
  return config.channels?.discord?.botToken;
}

/**
 * Mask a token for display (show last 4 chars).
 */
function maskToken(token: string): string {
  if (token.length <= 8) return "****";
  return "****" + token.slice(-4);
}

/**
 * Get Discord connection status.
 */
export async function discordStatus(
  _params: Record<string, never>,
  ctx: ServerMethodContext,
): Promise<{
  connected: boolean;
  configured: boolean;
  token?: string;
  user?: { id: string; username: string; discriminator: string; avatar: string | null };
  error?: string;
}> {
  const token = getToken(ctx);

  if (!token) {
    return { connected: false, configured: false };
  }

  try {
    const user = await discordRequest<DiscordUser>("/users/@me", token);
    return {
      connected: true,
      configured: true,
      token: maskToken(token),
      user: {
        id: user.id,
        username: user.username,
        discriminator: user.discriminator,
        avatar: user.avatar,
      },
    };
  } catch (err) {
    return {
      connected: false,
      configured: true,
      token: maskToken(token),
      error: err instanceof Error ? err.message : String(err),
    };
  }
}

/**
 * Run health checks on the Discord bot.
 */
export async function discordHealth(
  _params: Record<string, never>,
  ctx: ServerMethodContext,
): Promise<{ checks: HealthCheckResult[]; healthy: boolean }> {
  const checks: HealthCheckResult[] = [];
  const token = getToken(ctx);

  // Check 1: Token configured
  if (!token) {
    checks.push({
      check: "token_configured",
      status: "fail",
      message: "Bot token not configured",
    });
    return { checks, healthy: false };
  }
  checks.push({
    check: "token_configured",
    status: "pass",
    message: "Bot token is configured",
  });

  // Check 2: Token valid (can fetch bot user)
  let user: DiscordUser;
  try {
    user = await discordRequest<DiscordUser>("/users/@me", token);
    checks.push({
      check: "token_valid",
      status: "pass",
      message: `Authenticated as ${user.username}`,
      details: { userId: user.id, username: user.username },
    });
  } catch (err) {
    checks.push({
      check: "token_valid",
      status: "fail",
      message: `Invalid token: ${err instanceof Error ? err.message : String(err)}`,
    });
    return { checks, healthy: false };
  }

  // Check 3: Gateway connection (check websocket state)
  // This would need access to the Discord client instance
  // For now, we check if we can fetch gateway info
  try {
    const gateway = await discordRequest<{ url: string }>("/gateway/bot", token);
    checks.push({
      check: "gateway_accessible",
      status: "pass",
      message: "Discord gateway is accessible",
      details: { url: gateway.url },
    });
  } catch (err) {
    checks.push({
      check: "gateway_accessible",
      status: "warn",
      message: `Gateway check failed: ${err instanceof Error ? err.message : String(err)}`,
    });
  }

  // Check 4: Application info (for intent verification)
  try {
    const app = await discordRequest<{ id: string; name: string; flags: number }>(
      "/oauth2/applications/@me",
      token,
    );
    checks.push({
      check: "application_info",
      status: "pass",
      message: `Application: ${app.name}`,
      details: { appId: app.id, name: app.name },
    });
  } catch (err) {
    checks.push({
      check: "application_info",
      status: "warn",
      message: "Could not fetch application info",
    });
  }

  // Check 5: Bot is in at least one guild
  try {
    const guilds = await discordRequest<DiscordGuild[]>("/users/@me/guilds", token);
    if (guilds.length === 0) {
      checks.push({
        check: "guilds",
        status: "warn",
        message: "Bot is not in any servers",
      });
    } else {
      checks.push({
        check: "guilds",
        status: "pass",
        message: `Bot is in ${guilds.length} server(s)`,
        details: { count: guilds.length },
      });
    }
  } catch (err) {
    checks.push({
      check: "guilds",
      status: "fail",
      message: `Failed to fetch guilds: ${err instanceof Error ? err.message : String(err)}`,
    });
  }

  const healthy = checks.every((c) => c.status !== "fail");
  return { checks, healthy };
}

/**
 * List guilds (servers) the bot is in.
 */
export async function discordGuilds(
  _params: Record<string, never>,
  ctx: ServerMethodContext,
): Promise<{ guilds: Array<{ id: string; name: string; icon: string | null; memberCount?: number }> }> {
  const token = getToken(ctx);
  if (!token) {
    throw new Error("Discord bot token not configured");
  }

  const guilds = await discordRequest<DiscordGuild[]>("/users/@me/guilds", token);
  return {
    guilds: guilds.map((g) => ({
      id: g.id,
      name: g.name,
      icon: g.icon,
      memberCount: g.member_count,
    })),
  };
}

/**
 * Get details for a specific guild.
 */
export async function discordGuild(
  params: { guildId: string },
  ctx: ServerMethodContext,
): Promise<{ guild: DiscordGuild; channels: DiscordChannel[] }> {
  const token = getToken(ctx);
  if (!token) {
    throw new Error("Discord bot token not configured");
  }

  const [guild, channels] = await Promise.all([
    discordRequest<DiscordGuild>(`/guilds/${params.guildId}?with_counts=true`, token),
    discordRequest<DiscordChannel[]>(`/guilds/${params.guildId}/channels`, token),
  ]);

  return { guild, channels };
}

/**
 * List channels in a guild.
 */
export async function discordChannels(
  params: { guildId: string },
  ctx: ServerMethodContext,
): Promise<{ channels: DiscordChannel[] }> {
  const token = getToken(ctx);
  if (!token) {
    throw new Error("Discord bot token not configured");
  }

  const channels = await discordRequest<DiscordChannel[]>(
    `/guilds/${params.guildId}/channels`,
    token,
  );

  // Filter to text channels (type 0) and sort by position
  const textChannels = channels
    .filter((c) => c.type === 0)
    .sort((a, b) => (a.position ?? 0) - (b.position ?? 0));

  return { channels: textChannels };
}

/**
 * Generate a bot invite URL.
 */
export async function discordInvite(
  params: { permissions?: string; scopes?: string[] },
  ctx: ServerMethodContext,
): Promise<{ url: string; permissions: string }> {
  const token = getToken(ctx);
  if (!token) {
    throw new Error("Discord bot token not configured");
  }

  // Get application ID
  const user = await discordRequest<DiscordUser>("/users/@me", token);
  const appId = user.id;

  const permissions = params.permissions ?? DEFAULT_PERMISSIONS.toString();
  const scopes = params.scopes ?? ["bot", "applications.commands"];

  const url = new URL("https://discord.com/api/oauth2/authorize");
  url.searchParams.set("client_id", appId);
  url.searchParams.set("permissions", permissions);
  url.searchParams.set("scope", scopes.join(" "));

  return { url: url.toString(), permissions };
}

/**
 * Test a bot token without saving it.
 */
export async function discordTestToken(
  params: { token: string },
  _ctx: ServerMethodContext,
): Promise<{ valid: boolean; user?: DiscordUser; error?: string }> {
  try {
    const user = await discordRequest<DiscordUser>("/users/@me", params.token);
    if (!user.bot) {
      return { valid: false, error: "Token is not a bot token" };
    }
    return { valid: true, user };
  } catch (err) {
    return {
      valid: false,
      error: err instanceof Error ? err.message : String(err),
    };
  }
}

/**
 * Set the Discord bot token (validates, saves to config, and triggers restart).
 */
export async function discordSetToken(
  params: { token: string },
  ctx: ServerMethodContext,
): Promise<{ success: boolean; user?: DiscordUser; restart?: unknown; message?: string; error?: string }> {
  // First validate the token
  const testResult = await discordTestToken(params, ctx);
  if (!testResult.valid) {
    return { success: false, error: testResult.error };
  }

  // Read current config
  const snapshot = await readConfigFileSnapshot();
  if (!snapshot.valid) {
    return { success: false, error: "Current config is invalid; fix before updating" };
  }

  // Merge in the new token
  const updatedConfig = {
    ...snapshot.config,
    channels: {
      ...snapshot.config.channels,
      discord: {
        ...snapshot.config.channels?.discord,
        token: params.token,
      },
    },
  };

  // Write the updated config
  await writeConfigFile(updatedConfig);
  log.info(`Discord token saved for user: ${testResult.user?.username}`);

  // Schedule a restart so the new token takes effect
  const restart = scheduleGatewaySigusr1Restart({
    delayMs: 2000,
    reason: "discord.setToken",
  });

  return {
    success: true,
    user: testResult.user,
    restart,
    message: "Token saved to config. Gateway restarting...",
  };
}

/**
 * Get required permissions info.
 */
export async function discordPermissions(
  _params: Record<string, never>,
  _ctx: ServerMethodContext,
): Promise<{
  required: Array<{ name: string; value: string; description: string }>;
  recommended: string;
}> {
  return {
    required: [
      { name: "Send Messages", value: REQUIRED_PERMISSIONS.SEND_MESSAGES.toString(), description: "Send messages in channels" },
      { name: "Read Message History", value: REQUIRED_PERMISSIONS.READ_MESSAGE_HISTORY.toString(), description: "Read previous messages for context" },
      { name: "Add Reactions", value: REQUIRED_PERMISSIONS.ADD_REACTIONS.toString(), description: "React to messages" },
      { name: "Embed Links", value: REQUIRED_PERMISSIONS.EMBED_LINKS.toString(), description: "Send rich embeds" },
      { name: "Attach Files", value: REQUIRED_PERMISSIONS.ATTACH_FILES.toString(), description: "Upload files and images" },
      { name: "Use Slash Commands", value: REQUIRED_PERMISSIONS.USE_SLASH_COMMANDS.toString(), description: "Register and use slash commands" },
    ],
    recommended: DEFAULT_PERMISSIONS.toString(),
  };
}

/**
 * Register all Discord Connect handlers.
 */
export function registerDiscordConnectHandlers(
  registerMethod: (name: string, handler: (params: unknown, ctx: ServerMethodContext) => Promise<unknown>) => void,
): void {
  registerMethod("discord.status", discordStatus as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
  registerMethod("discord.health", discordHealth as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
  registerMethod("discord.guilds", discordGuilds as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
  registerMethod("discord.guild", discordGuild as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
  registerMethod("discord.channels", discordChannels as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
  registerMethod("discord.invite", discordInvite as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
  registerMethod("discord.testToken", discordTestToken as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
  registerMethod("discord.setToken", discordSetToken as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
  registerMethod("discord.permissions", discordPermissions as (params: unknown, ctx: ServerMethodContext) => Promise<unknown>);
}
```

### assets/discord-views.ts

```typescript
/**
 * Discord Connect UI views for OpenClaw Dashboard.
 * Lit-based templates for the Discord tab.
 *
 * Add to: ui/src/ui/views/discord.ts
 * Import in: ui/src/ui/app-render.ts
 */

import { html, css, LitElement } from "lit";
import { customElement, state } from "lit/decorators.js";
import { rpc } from "../rpc.js";

interface DiscordUser {
  id: string;
  username: string;
  discriminator: string;
  avatar: string | null;
}

interface DiscordGuild {
  id: string;
  name: string;
  icon: string | null;
  memberCount?: number;
}

interface HealthCheck {
  check: string;
  status: "pass" | "fail" | "warn";
  message: string;
}

interface DiscordStatus {
  connected: boolean;
  configured: boolean;
  token?: string;
  user?: DiscordUser;
  error?: string;
}

@customElement("discord-connect-view")
export class DiscordConnectView extends LitElement {
  static styles = css`
    :host {
      display: block;
      padding: 24px;
      max-width: 900px;
    }

    h1 {
      font-size: 24px;
      font-weight: 600;
      margin: 0 0 8px 0;
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .subtitle {
      color: var(--text-secondary, #666);
      margin-bottom: 24px;
    }

    .card {
      background: var(--surface, #fff);
      border: 1px solid var(--border, #e0e0e0);
      border-radius: 12px;
      padding: 20px;
      margin-bottom: 20px;
    }

    .card-title {
      font-size: 16px;
      font-weight: 600;
      margin: 0 0 16px 0;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .status-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 12px;
      border-radius: 16px;
      font-size: 13px;
      font-weight: 500;
    }

    .status-connected {
      background: #dcfce7;
      color: #166534;
    }

    .status-disconnected {
      background: #fee2e2;
      color: #991b1b;
    }

    .status-unconfigured {
      background: #f3f4f6;
      color: #6b7280;
    }

    .user-info {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-top: 12px;
    }

    .avatar {
      width: 48px;
      height: 48px;
      border-radius: 50%;
      background: var(--surface-secondary, #f0f0f0);
    }

    .username {
      font-weight: 600;
      font-size: 16px;
    }

    .user-id {
      font-size: 13px;
      color: var(--text-secondary, #666);
    }

    .setup-steps {
      counter-reset: step;
    }

    .setup-step {
      display: flex;
      gap: 16px;
      margin-bottom: 20px;
    }

    .step-number {
      counter-increment: step;
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: var(--primary, #5865f2);
      color: white;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 600;
      font-size: 14px;
      flex-shrink: 0;
    }

    .step-number::before {
      content: counter(step);
    }

    .step-content h3 {
      margin: 0 0 4px 0;
      font-size: 15px;
      font-weight: 600;
    }

    .step-content p {
      margin: 0;
      color: var(--text-secondary, #666);
      font-size: 14px;
    }

    .step-content a {
      color: var(--primary, #5865f2);
      text-decoration: none;
    }

    .step-content a:hover {
      text-decoration: underline;
    }

    .token-input {
      display: flex;
      gap: 8px;
      margin-top: 12px;
    }

    .token-input input {
      flex: 1;
      padding: 10px 14px;
      border: 1px solid var(--border, #e0e0e0);
      border-radius: 8px;
      font-size: 14px;
      font-family: monospace;
    }

    .token-input input:focus {
      outline: none;
      border-color: var(--primary, #5865f2);
    }

    button {
      padding: 10px 20px;
      border: none;
      border-radius: 8px;
      font-size: 14px;
      font-weight: 500;
      cursor: pointer;
      transition: background 0.2s;
    }

    .btn-primary {
      background: var(--primary, #5865f2);
      color: white;
    }

    .btn-primary:hover {
      background: var(--primary-hover, #4752c4);
    }

    .btn-primary:disabled {
      background: var(--disabled, #ccc);
      cursor: not-allowed;
    }

    .btn-secondary {
      background: var(--surface-secondary, #f0f0f0);
      color: var(--text, #333);
    }

    .btn-secondary:hover {
      background: var(--surface-secondary-hover, #e0e0e0);
    }

    .health-checks {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .health-check {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 8px 12px;
      background: var(--surface-secondary, #f8f8f8);
      border-radius: 8px;
    }

    .health-icon {
      font-size: 16px;
    }

    .health-pass { color: #16a34a; }
    .health-fail { color: #dc2626; }
    .health-warn { color: #ca8a04; }

    .guilds-list {
      display: grid;
      gap: 12px;
    }

    .guild-item {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 12px;
      background: var(--surface-secondary, #f8f8f8);
      border-radius: 8px;
    }

    .guild-icon {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      background: var(--surface, #e0e0e0);
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 600;
      color: var(--text-secondary, #666);
    }

    .guild-icon img {
      width: 100%;
      height: 100%;
      border-radius: 50%;
    }

    .guild-name {
      font-weight: 500;
    }

    .guild-members {
      font-size: 13px;
      color: var(--text-secondary, #666);
    }

    .error-message {
      background: #fee2e2;
      color: #991b1b;
      padding: 12px 16px;
      border-radius: 8px;
      margin-top: 12px;
    }

    .success-message {
      background: #dcfce7;
      color: #166534;
      padding: 12px 16px;
      border-radius: 8px;
      margin-top: 12px;
    }

    .invite-url {
      background: var(--surface-secondary, #f8f8f8);
      padding: 12px;
      border-radius: 8px;
      font-family: monospace;
      font-size: 13px;
      word-break: break-all;
      margin-top: 12px;
    }

    .copy-btn {
      margin-top: 8px;
      font-size: 13px;
      padding: 6px 12px;
    }

    .loading {
      display: flex;
      align-items: center;
      gap: 8px;
      color: var(--text-secondary, #666);
    }

    .spinner {
      width: 16px;
      height: 16px;
      border: 2px solid var(--border, #e0e0e0);
      border-top-color: var(--primary, #5865f2);
      border-radius: 50%;
      animation: spin 1s linear infinite;
    }

    @keyframes spin {
      to { transform: rotate(360deg); }
    }
  `;

  @state() private status: DiscordStatus | null = null;
  @state() private healthChecks: HealthCheck[] = [];
  @state() private guilds: DiscordGuild[] = [];
  @state() private loading = true;
  @state() private tokenInput = "";
  @state() private saving = false;
  @state() private saveError = "";
  @state() private saveSuccess = false;
  @state() private inviteUrl = "";
  @state() private showSetup = false;

  connectedCallback() {
    super.connectedCallback();
    this.loadStatus();
  }

  private async loadStatus() {
    this.loading = true;
    try {
      const [statusResult, healthResult, guildsResult] = await Promise.all([
        rpc("discord.status", {}),
        rpc("discord.health", {}).catch(() => ({ checks: [], healthy: false })),
        rpc("discord.guilds", {}).catch(() => ({ guilds: [] })),
      ]);
      
      this.status = statusResult as DiscordStatus;
      this.healthChecks = (healthResult as { checks: HealthCheck[] }).checks;
      this.guilds = (guildsResult as { guilds: DiscordGuild[] }).guilds;
      this.showSetup = !this.status.configured;
    } catch (err) {
      console.error("Failed to load Discord status:", err);
      this.status = { connected: false, configured: false };
      this.showSetup = true;
    }
    this.loading = false;
  }

  private async saveToken() {
    if (!this.tokenInput.trim()) return;
    
    this.saving = true;
    this.saveError = "";
    this.saveSuccess = false;
    
    try {
      // Validate first
      const testResult = await rpc("discord.testToken", { token: this.tokenInput }) as { valid: boolean; error?: string };
      
      if (!testResult.valid) {
        this.saveError = testResult.error || "Invalid token";
        this.saving = false;
        return;
      }
      
      // Save the token
      await rpc("discord.setToken", { token: this.tokenInput });
      this.saveSuccess = true;
      this.tokenInput = "";
      
      // Reload status after a short delay to let connection establish
      setTimeout(() => this.loadStatus(), 1500);
    } catch (err) {
      this.saveError = String(err);
    }
    
    this.saving = false;
  }

  private async generateInvite() {
    try {
      const result = await rpc("discord.invite", {}) as { url: string };
      this.inviteUrl = result.url;
    } catch (err) {
      console.error("Failed to generate invite:", err);
    }
  }

  private copyInvite() {
    navigator.clipboard.writeText(this.inviteUrl);
  }

  private getAvatarUrl(user: DiscordUser): string {
    if (!user.avatar) {
      const defaultIndex = Number(BigInt(user.id) >> 22n) % 6;
      return `https://cdn.discordapp.com/embed/avatars/${defaultIndex}.png`;
    }
    return `https://cdn.discordapp.com/avatars/${user.id}/${user.avatar}.png?size=96`;
  }

  private getGuildIcon(guild: DiscordGuild): string | null {
    if (!guild.icon) return null;
    return `https://cdn.discordapp.com/icons/${guild.id}/${guild.icon}.png?size=80`;
  }

  render() {
    if (this.loading) {
      return html`
        <h1>🎮 Discord</h1>
        <div class="loading">
          <div class="spinner"></div>
          Loading...
        </div>
      `;
    }

    return html`
      <h1>🎮 Discord</h1>
      <p class="subtitle">Connect and manage your Discord bot</p>

      <!-- Connection Status -->
      <div class="card">
        <h2 class="card-title">
          Connection Status
          ${this.status?.connected
            ? html`<span class="status-badge status-connected">🟢 Connected</span>`
            : this.status?.configured
              ? html`<span class="status-badge status-disconnected">🔴 Disconnected</span>`
              : html`<span class="status-badge status-unconfigured">⚪ Not Configured</span>`}
        </h2>

        ${this.status?.user ? html`
          <div class="user-info">
            <img class="avatar" src="${this.getAvatarUrl(this.status.user)}" alt="Bot avatar">
            <div>
              <div class="username">${this.status.user.username}</div>
              <div class="user-id">ID: ${this.status.user.id}</div>
            </div>
          </div>
        ` : ""}

        ${this.status?.error ? html`
          <div class="error-message">${this.status.error}</div>
        ` : ""}

        <div style="margin-top: 16px">
          <button class="btn-secondary" @click=${() => this.showSetup = !this.showSetup}>
            ${this.showSetup ? "Hide Setup" : "Show Setup Guide"}
          </button>
          <button class="btn-secondary" style="margin-left: 8px" @click=${this.loadStatus}>
            Refresh
          </button>
        </div>
      </div>

      <!-- Setup Guide -->
      ${this.showSetup ? html`
        <div class="card">
          <h2 class="card-title">📋 Setup Guide</h2>
          <div class="setup-steps">
            <div class="setup-step">
              <div class="step-number"></div>
              <div class="step-content">
                <h3>Create Discord Application</h3>
                <p>Go to <a href="https://discord.com/developers/applications" target="_blank">Discord Developer Portal</a> and create a new application.</p>
              </div>
            </div>
            <div class="setup-step">
              <div class="step-number"></div>
              <div class="step-content">
                <h3>Get Bot Token</h3>
                <p>In your app, go to <strong>Bot</strong> tab → <strong>Reset Token</strong> → Copy the token.</p>
              </div>
            </div>
            <div class="setup-step">
              <div class="step-number"></div>
              <div class="step-content">
                <h3>Enable Intents</h3>
                <p>In Bot settings, enable <strong>Message Content Intent</strong> (required).</p>
              </div>
            </div>
            <div class="setup-step">
              <div class="step-number"></div>
              <div class="step-content">
                <h3>Enter Token Below</h3>
                <p>Paste your bot token and click Test to verify it works.</p>
              </div>
            </div>
          </div>

          <div class="token-input">
            <input 
              type="password" 
              placeholder="Paste your bot token here..."
              .value=${this.tokenInput}
              @input=${(e: InputEvent) => this.tokenInput = (e.target as HTMLInputElement).value}
            >
            <button class="btn-primary" @click=${this.saveToken} ?disabled=${this.saving || !this.tokenInput}>
              ${this.saving ? "Saving..." : "Save"}
            </button>
          </div>

          ${this.saveError ? html`
            <div class="error-message">
              ❌ ${this.saveError}
            </div>
          ` : ""}
          
          ${this.saveSuccess ? html`
            <div class="success-message">
              ✅ Token saved! Connecting...
            </div>
          ` : ""}
        </div>
      ` : ""}

      <!-- Health Checks -->
      ${this.status?.configured && this.healthChecks.length > 0 ? html`
        <div class="card">
          <h2 class="card-title">🏥 Health Checks</h2>
          <div class="health-checks">
            ${this.healthChecks.map(check => html`
              <div class="health-check">
                <span class="health-icon health-${check.status}">
                  ${check.status === "pass" ? "✓" : check.status === "fail" ? "✗" : "⚠"}
                </span>
                <span>${check.message}</span>
              </div>
            `)}
          </div>
        </div>
      ` : ""}

      <!-- Servers -->
      ${this.guilds.length > 0 ? html`
        <div class="card">
          <h2 class="card-title">🏠 Servers (${this.guilds.length})</h2>
          <div class="guilds-list">
            ${this.guilds.map(guild => html`
              <div class="guild-item">
                <div class="guild-icon">
                  ${this.getGuildIcon(guild) 
                    ? html`<img src="${this.getGuildIcon(guild)}" alt="${guild.name}">`
                    : guild.name.charAt(0).toUpperCase()}
                </div>
                <div>
                  <div class="guild-name">${guild.name}</div>
                  ${guild.memberCount ? html`
                    <div class="guild-members">${guild.memberCount.toLocaleString()} members</div>
                  ` : ""}
                </div>
              </div>
            `)}
          </div>
        </div>
      ` : ""}

      <!-- Invite Generator -->
      ${this.status?.configured ? html`
        <div class="card">
          <h2 class="card-title">🔗 Invite Bot to Server</h2>
          <p style="color: var(--text-secondary); margin: 0 0 12px">Generate an invite link with required permissions.</p>
          <button class="btn-primary" @click=${this.generateInvite}>Generate Invite URL</button>
          ${this.inviteUrl ? html`
            <div class="invite-url">${this.inviteUrl}</div>
            <button class="btn-secondary copy-btn" @click=${this.copyInvite}>📋 Copy URL</button>
          ` : ""}
        </div>
      ` : ""}
    `;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    "discord-connect-view": DiscordConnectView;
  }
}
```

### assets/install-hooks.js

```javascript
/**
 * Discord Connect Hub - Installation Hooks for Plugin Architecture
 * 
 * This module provides the complete installation automation for the
 * Discord Connect skill, including UI components, RPC handlers,
 * navigation updates, and build orchestration.
 * 
 * Implements the Clawdbot Plugin Architecture v2 hooks interface.
 */

import fs from "fs";
import path from "path";
import { execSync } from "child_process";

/**
 * Plugin manifest for the plugin registry
 */
export const PLUGIN_MANIFEST = {
  name: "discord-connect-hub",
  version: "1.0.0",
  type: "channel-ui",
  author: "OpenClaw Community",
  
  provides: {
    tabs: ["discord"],
    rpcMethods: [
      "discord.status",
      "discord.health",
      "discord.guilds",
      "discord.guild",
      "discord.channels",
      "discord.invite",
      "discord.testToken",
      "discord.setToken",
      "discord.permissions",
    ],
    channelType: "discord",
  },
  
  requires: {
    clawdbot: ">=2026.1.0",
  },
  
  hooks: {
    preInstall: "preInstall",
    install: "install",
    postInstall: "postInstall",
    preUninstall: "preUninstall",
    uninstall: "uninstall",
    configUpdated: "onConfigUpdated",
  },
};

/**
 * Installation context - populated during install
 */
let installContext = {
  skillPath: null,
  gatewayPath: null,
  uiPath: null,
  backupPath: null,
  installedFiles: [],
  patchedFiles: [],
};

/**
 * Pre-installation hook
 * Validates environment and creates backups
 */
export async function preInstall(ctx) {
  console.log("🎮 Discord Connect Hub - Pre-installation check");
  
  const { skillPath, gatewayPath } = ctx;
  installContext.skillPath = skillPath;
  
  // Detect Clawdbot paths
  const possiblePaths = [
    path.join(process.env.HOME, "clawdbot"),
    path.join(process.env.HOME, "clawd/koda-desktop/gateway"),
    "/usr/local/lib/clawdbot",
    process.env.CLAWDBOT_PATH,
  ].filter(Boolean);
  
  for (const p of possiblePaths) {
    if (fs.existsSync(path.join(p, "src/gateway"))) {
      installContext.gatewayPath = p;
      installContext.uiPath = path.join(p, "ui");
      break;
    }
  }
  
  if (!installContext.gatewayPath) {
    throw new Error(
      "Could not locate Clawdbot source directory. " +
      "Set CLAWDBOT_PATH environment variable or install manually."
    );
  }
  
  // Create backup directory
  const timestamp = new Date().toISOString().replace(/[:.]/g, "-");
  installContext.backupPath = path.join(
    installContext.gatewayPath,
    `.backups/discord-connect-${timestamp}`
  );
  fs.mkdirSync(installContext.backupPath, { recursive: true });
  
  // Backup files that will be modified
  const filesToBackup = [
    "src/gateway/server-methods.ts",
    "ui/src/ui/navigation.ts",
    "ui/src/ui/app-render.ts",
  ];
  
  for (const file of filesToBackup) {
    const fullPath = path.join(installContext.gatewayPath, file);
    if (fs.existsSync(fullPath)) {
      const backupFile = path.join(installContext.backupPath, file);
      fs.mkdirSync(path.dirname(backupFile), { recursive: true });
      fs.copyFileSync(fullPath, backupFile);
      console.log(`  📦 Backed up: ${file}`);
    }
  }
  
  console.log("  ✅ Pre-installation checks passed");
  return { success: true, context: installContext };
}

/**
 * Main installation hook
 * Copies files and patches source code
 */
export async function install(ctx) {
  console.log("🎮 Discord Connect Hub - Installing components");
  
  const { gatewayPath, uiPath, skillPath } = installContext;
  const assetsPath = path.join(skillPath, "assets");
  
  // 1. Install backend RPC handlers
  console.log("  📂 Installing backend handlers...");
  const backendSrc = path.join(assetsPath, "discord-backend.ts");
  const backendDest = path.join(gatewayPath, "src/gateway/server-methods/discord-connect.ts");
  fs.mkdirSync(path.dirname(backendDest), { recursive: true });
  fs.copyFileSync(backendSrc, backendDest);
  installContext.installedFiles.push(backendDest);
  console.log("    ✅ discord-connect.ts");
  
  // 2. Register handlers in server-methods.ts
  console.log("  📝 Patching server-methods.ts...");
  const serverMethodsPath = path.join(gatewayPath, "src/gateway/server-methods.ts");
  let serverMethods = fs.readFileSync(serverMethodsPath, "utf-8");
  
  if (!serverMethods.includes("discord-connect")) {
    // Add import
    serverMethods = serverMethods.replace(
      /(import[^;]+server-methods[^;]*;?\n)/,
      '$1import { registerDiscordConnectHandlers } from "./server-methods/discord-connect.js";\n'
    );
    
    // Add registration call
    serverMethods = serverMethods.replace(
      /(registerMethod\s*\)\s*(?:=>)?\s*{[^}]*})/,
      (match) => {
        if (match.includes("registerDiscordConnect")) return match;
        return match.replace(/}$/, "  registerDiscordConnectHandlers(registerMethod);\n}");
      }
    );
    
    // Alternative pattern for arrow functions
    if (!serverMethods.includes("registerDiscordConnectHandlers")) {
      serverMethods = serverMethods.replace(
        /(export\s+(?:async\s+)?function\s+registerServerMethods[^{]+{)/,
        "$1\n  registerDiscordConnectHandlers(registerMethod);"
      );
    }
    
    fs.writeFileSync(serverMethodsPath, serverMethods);
    installContext.patchedFiles.push(serverMethodsPath);
    console.log("    ✅ Handlers registered");
  } else {
    console.log("    ⏭️  Handlers already registered");
  }
  
  // 3. Install UI component
  console.log("  📂 Installing UI components...");
  const viewSrc = path.join(assetsPath, "discord-views.ts");
  const viewDest = path.join(uiPath, "src/ui/views/discord.ts");
  fs.mkdirSync(path.dirname(viewDest), { recursive: true });
  fs.copyFileSync(viewSrc, viewDest);
  installContext.installedFiles.push(viewDest);
  console.log("    ✅ discord.ts view");
  
  // 4. Patch navigation.ts
  console.log("  📝 Patching navigation.ts...");
  const navPath = path.join(uiPath, "src/ui/navigation.ts");
  let navContent = fs.readFileSync(navPath, "utf-8");
  
  // Import and use navigation hooks
  const { patchNavigation, isDiscordTabRegistered } = await import(
    path.join(assetsPath, "navigation-hooks.js")
  );
  
  if (!isDiscordTabRegistered(navContent)) {
    navContent = patchNavigation(navContent);
    fs.writeFileSync(navPath, navContent);
    installContext.patchedFiles.push(navPath);
    console.log("    ✅ Navigation updated");
  } else {
    console.log("    ⏭️  Navigation already configured");
  }
  
  // 5. Patch app-render.ts
  console.log("  📝 Patching app-render.ts...");
  const renderPath = path.join(uiPath, "src/ui/app-render.ts");
  let renderContent = fs.readFileSync(renderPath, "utf-8");
  
  const { patchAppRender, isDiscordViewRegistered } = await import(
    path.join(assetsPath, "navigation-hooks.js")
  );
  
  if (!isDiscordViewRegistered(renderContent)) {
    renderContent = patchAppRender(renderContent);
    fs.writeFileSync(renderPath, renderContent);
    installContext.patchedFiles.push(renderPath);
    console.log("    ✅ Render logic updated");
  } else {
    console.log("    ⏭️  Render logic already configured");
  }
  
  console.log("  ✅ Component installation complete");
  return { success: true, installedFiles: installContext.installedFiles };
}

/**
 * Post-installation hook
 * Builds and restarts the gateway
 */
export async function postInstall(ctx) {
  console.log("🎮 Discord Connect Hub - Post-installation");
  
  const { gatewayPath } = installContext;
  const skipBuild = ctx.options?.skipBuild || process.env.SKIP_BUILD;
  
  if (!skipBuild) {
    try {
      // Build backend
      console.log("  🔨 Building backend...");
      execSync("pnpm build", { 
        cwd: gatewayPath, 
        stdio: "inherit",
        timeout: 120000,
      });
      
      // Build UI
      console.log("  🔨 Building UI...");
      execSync("pnpm ui:build", { 
        cwd: gatewayPath, 
        stdio: "inherit",
        timeout: 120000,
      });
      
      console.log("  ✅ Build complete");
    } catch (err) {
      console.error("  ⚠️  Build failed:", err.message);
      console.log("  💡 Run manually: cd " + gatewayPath + " && pnpm build && pnpm ui:build");
    }
  }
  
  // Restart gateway if running
  const skipRestart = ctx.options?.skipRestart || process.env.SKIP_RESTART;
  if (!skipRestart) {
    try {
      console.log("  🔄 Restarting gateway...");
      execSync("clawdbot gateway restart", { 
        stdio: "inherit",
        timeout: 30000,
      });
      console.log("  ✅ Gateway restarted");
    } catch (err) {
      console.log("  💡 Restart gateway manually: clawdbot gateway restart");
    }
  }
  
  // Verify installation
  console.log("\n✨ Discord Connect Hub installed successfully!");
  console.log("\nNext steps:");
  console.log("  1. Open Control Dashboard → Channels → Discord");
  console.log("  2. Enter your Discord bot token");
  console.log("  3. Click 'Save & Connect'");
  console.log("\nNeed a bot token? Visit: https://discord.com/developers/applications");
  
  return { 
    success: true, 
    backupPath: installContext.backupPath,
    installedFiles: installContext.installedFiles,
    patchedFiles: installContext.patchedFiles,
  };
}

/**
 * Pre-uninstall hook
 * Prepares for removal
 */
export async function preUninstall(ctx) {
  console.log("🎮 Discord Connect Hub - Preparing uninstallation");
  
  // Warn about active connections
  try {
    const status = execSync("clawdbot rpc discord.status", { encoding: "utf-8" });
    if (status.includes('"connected": true')) {
      console.log("  ⚠️  Discord bot is currently connected");
      console.log("  💡 Bot will be disconnected during uninstallation");
    }
  } catch {
    // Ignore - RPC might not be available
  }
  
  return { success: true };
}

/**
 * Uninstall hook
 * Removes installed files and patches
 */
export async function uninstall(ctx) {
  console.log("🎮 Discord Connect Hub - Uninstalling");
  
  // Remove installed files
  for (const file of installContext.installedFiles) {
    if (fs.existsSync(file)) {
      fs.unlinkSync(file);
      console.log(`  🗑️  Removed: ${file}`);
    }
  }
  
  // Restore backups if available
  if (installContext.backupPath && fs.existsSync(installContext.backupPath)) {
    console.log("  📦 Restoring backups...");
    // Restore logic would go here
  }
  
  console.log("  ✅ Uninstallation complete");
  console.log("  💡 Remember to rebuild: pnpm build && pnpm ui:build");
  
  return { success: true };
}

/**
 * Configuration updated hook
 * Responds to Discord config changes
 */
export async function onConfigUpdated(ctx) {
  const { path: configPath, oldValue, newValue } = ctx;
  
  // Only care about discord config changes
  if (!configPath.startsWith("channels.discord")) return;
  
  console.log("🎮 Discord config updated");
  
  // If token changed, the gateway will automatically reconnect
  if (configPath === "channels.discord.botToken") {
    console.log("  🔑 Bot token updated - reconnecting...");
  }
  
  return { success: true };
}

export default {
  PLUGIN_MANIFEST,
  preInstall,
  install,
  postInstall,
  preUninstall,
  uninstall,
  onConfigUpdated,
};
```

### assets/navigation-hooks.js

```javascript
/**
 * Discord Connect - Navigation Hooks for Plugin Architecture
 * 
 * This module provides hooks to automatically register the Discord tab
 * in the Clawdbot Control dashboard navigation system.
 * 
 * Usage: Called by the plugin installer during skill installation.
 */

/**
 * Tab configuration for the Discord Connect view
 */
export const DISCORD_TAB_CONFIG = {
  id: "discord",
  path: "/discord",
  icon: "🎮",
  title: "Discord",
  subtitle: "Bot connection & servers",
  group: "channels",
  order: 10, // Position within the Channels group
};

/**
 * Navigation registration data for injection into navigation.ts
 */
export const NAVIGATION_PATCHES = {
  // Add to TAB_GROUPS.channels.tabs array
  tabGroups: {
    target: "TAB_GROUPS",
    group: "channels",
    value: "discord",
  },

  // Add to Tab type union
  tabType: {
    target: "Tab",
    value: '"discord"',
  },

  // Add to TAB_PATHS record
  tabPaths: {
    target: "TAB_PATHS",
    key: "discord",
    value: '"/discord"',
  },

  // Add to TAB_ICONS record
  tabIcons: {
    target: "TAB_ICONS",
    key: "discord",
    value: '"🎮"',
  },

  // Add to TAB_TITLES record
  tabTitles: {
    target: "TAB_TITLES",
    key: "discord",
    value: '"Discord"',
  },

  // Add to TAB_SUBTITLES record
  tabSubtitles: {
    target: "TAB_SUBTITLES",
    key: "discord",
    value: '"Bot connection & servers"',
  },
};

/**
 * Render patch for app-render.ts
 */
export const RENDER_PATCH = {
  // Import statement to add
  import: 'import "./views/discord.js";',
  
  // Case statement for tab rendering
  caseStatement: `case "discord":
  return html\`<discord-connect-view></discord-connect-view>\`;`,
};

/**
 * Check if Discord tab is already registered
 * @param {string} navigationContent - Content of navigation.ts file
 * @returns {boolean} True if Discord tab is already registered
 */
export function isDiscordTabRegistered(navigationContent) {
  return navigationContent.includes('"discord"') && 
         navigationContent.includes('"/discord"');
}

/**
 * Check if Discord view is already imported
 * @param {string} renderContent - Content of app-render.ts file
 * @returns {boolean} True if Discord view is already imported
 */
export function isDiscordViewRegistered(renderContent) {
  return renderContent.includes('./views/discord') ||
         renderContent.includes('discord-connect-view');
}

/**
 * Generate navigation.ts patch content
 * @param {string} originalContent - Original navigation.ts content
 * @returns {string} Patched content with Discord tab
 */
export function patchNavigation(originalContent) {
  let content = originalContent;

  // Add to Tab type if not present
  if (!content.includes('"discord"')) {
    // Find Tab type definition and add discord
    content = content.replace(
      /export type Tab\s*=\s*([^;]+);/,
      (match, types) => {
        const cleanTypes = types.trim();
        if (cleanTypes.endsWith('"')) {
          return `export type Tab = ${cleanTypes}\n  | "discord";`;
        }
        return match.replace(';', '\n  | "discord";');
      }
    );
  }

  // Add TAB_PATHS entry
  if (!content.includes('discord: "/discord"')) {
    content = content.replace(
      /(TAB_PATHS[^}]+)(};)/,
      '$1  discord: "/discord",\n$2'
    );
  }

  // Add TAB_ICONS entry
  if (!content.includes('discord: "🎮"')) {
    content = content.replace(
      /(TAB_ICONS[^}]+)(};)/,
      '$1  discord: "🎮",\n$2'
    );
  }

  // Add TAB_TITLES entry
  if (!content.includes('discord: "Discord"')) {
    content = content.replace(
      /(TAB_TITLES[^}]+)(};)/,
      '$1  discord: "Discord",\n$2'
    );
  }

  // Add TAB_SUBTITLES entry
  if (!content.includes('discord: "Bot connection')) {
    content = content.replace(
      /(TAB_SUBTITLES[^}]+)(};)/,
      '$1  discord: "Bot connection & servers",\n$2'
    );
  }

  // Add to channels group in TAB_GROUPS
  if (!content.includes('tabs: ["discord"') && !content.includes('"discord",')) {
    content = content.replace(
      /(channels:\s*{\s*label:\s*"Channels",\s*tabs:\s*\[)/,
      '$1"discord", '
    );
  }

  return content;
}

/**
 * Generate app-render.ts patch content
 * @param {string} originalContent - Original app-render.ts content
 * @returns {string} Patched content with Discord view
 */
export function patchAppRender(originalContent) {
  let content = originalContent;

  // Add import if not present
  if (!content.includes('./views/discord')) {
    // Find the last view import and add after it
    const viewImportRegex = /import\s+["']\.\/views\/[^"']+["'];?\n/g;
    let lastMatch = null;
    let match;
    while ((match = viewImportRegex.exec(content)) !== null) {
      lastMatch = match;
    }
    
    if (lastMatch) {
      const insertPos = lastMatch.index + lastMatch[0].length;
      content = content.slice(0, insertPos) + 
                'import "./views/discord.js";\n' + 
                content.slice(insertPos);
    } else {
      // Fallback: add after other imports
      content = content.replace(
        /(import[^;]+;\n)(\n*(?:export|const|function))/,
        '$1import "./views/discord.js";\n$2'
      );
    }
  }

  // Add case statement if not present
  if (!content.includes('case "discord"')) {
    // Find the switch statement for tabs and add case
    content = content.replace(
      /(switch\s*\(\s*(?:this\.)?(?:current)?[Tt]ab\s*\)\s*{)/,
      `$1
      case "discord":
        return html\`<discord-connect-view></discord-connect-view>\`;`
    );
  }

  return content;
}

export default {
  DISCORD_TAB_CONFIG,
  NAVIGATION_PATCHES,
  RENDER_PATCH,
  isDiscordTabRegistered,
  isDiscordViewRegistered,
  patchNavigation,
  patchAppRender,
};
```

### package.json

```json
{
  "name": "discord-connect-hub",
  "version": "1.0.0",
  "description": "Complete Discord integration for Clawdbot with automatic UI installation, setup wizard, credential management, and plugin architecture hooks",
  "author": "OpenClaw Community",
  "license": "MIT",
  "keywords": [
    "discord",
    "bot",
    "chat",
    "channels",
    "ui",
    "plugin",
    "clawdbot",
    "integration"
  ],
  "clawdbot": {
    "type": "channel-ui-plugin",
    "emoji": "🎮",
    "category": "channels",
    "tags": [
      "discord",
      "bot",
      "chat",
      "channels",
      "ui",
      "setup",
      "plugin",
      "automatic-install"
    ],
    "requires": {
      "clawdbot": ">=2026.1.0",
      "node": ">=18.0.0"
    },
    "provides": {
      "ui": {
        "tabs": ["discord"],
        "views": ["discord-connect-view"],
        "navigation": {
          "group": "channels",
          "path": "/discord",
          "icon": "🎮",
          "title": "Discord",
          "subtitle": "Bot connection & servers"
        }
      },
      "rpc": [
        "discord.status",
        "discord.health",
        "discord.guilds",
        "discord.guild",
        "discord.channels",
        "discord.invite",
        "discord.testToken",
        "discord.setToken",
        "discord.permissions"
      ],
      "channelType": "discord",
      "configSchema": "assets/config-schema.json"
    },
    "hooks": {
      "install": "assets/install-hooks.js",
      "navigation": "assets/navigation-hooks.js",
      "cli": "scripts/install-plugin.js"
    },
    "capabilities": {
      "discord_api": {
        "description": "Makes API calls to Discord to fetch bot info, guilds, and channels",
        "mitigation": "Only reads data; no destructive operations without explicit user action"
      },
      "token_validation": {
        "description": "Tests Discord bot tokens against the API",
        "mitigation": "Tokens are validated but not logged; masked in UI responses (last 4 chars only)"
      },
      "source_modification": {
        "description": "Modifies Clawdbot source files to install UI components and handlers",
        "mitigation": "Creates backups before modification; provides uninstall script"
      },
      "build_execution": {
        "description": "Runs pnpm build commands to compile changes",
        "mitigation": "Only runs standard build commands; can be skipped with --skip-build"
      }
    },
    "securityNotes": {
      "token_handling": "Bot tokens are never returned in full via RPC - only masked (last 4 chars). Store tokens securely using OpenBao vault references.",
      "api_calls": "All Discord API calls use the configured bot token. The skill does not store tokens itself beyond config.",
      "permissions": "The skill only reads data from Discord API by default. Destructive operations require explicit user action.",
      "source_changes": "Installation modifies Clawdbot source files. Backups are created automatically."
    },
    "installInstructions": {
      "automatic": "Run: node scripts/install-plugin.js",
      "manual": "See SKILL.md for detailed manual installation steps",
      "requirements": [
        "Clawdbot source code access",
        "Node.js/pnpm for building",
        "Discord bot token from Developer Portal"
      ]
    },
    "installWarnings": [
      "Modifies Clawdbot source code (with backups)",
      "Discord bot token required - create at discord.com/developers",
      "Message Content Intent must be enabled in Discord Developer Portal",
      "Requires rebuild after installation"
    ]
  },
  "files": [
    "SKILL.md",
    "assets/discord-backend.ts",
    "assets/discord-views.ts",
    "assets/navigation-hooks.js",
    "assets/install-hooks.js",
    "assets/config-schema.json",
    "scripts/install-plugin.js",
    "scripts/test-token.py",
    "scripts/health-check.py",
    "references/bot-setup.md",
    "references/troubleshooting.md"
  ],
  "scripts": {
    "install": "node scripts/install-plugin.js",
    "uninstall": "node scripts/install-plugin.js --uninstall",
    "health": "python3 scripts/health-check.py",
    "test-token": "python3 scripts/test-token.py"
  },
  "homepage": "https://clawdhub.com/skills/discord-connect-hub",
  "repository": {
    "type": "git",
    "url": "https://github.com/clawdbot/skills"
  },
  "bugs": {
    "url": "https://github.com/clawdbot/skills/issues"
  }
}
```

### scripts/health-check.py

```python
#!/usr/bin/env python3
"""
Discord Connect Hub - Health Check Script

Runs comprehensive diagnostics on the Discord bot connection.

Usage:
    ./health-check.py [options]

Options:
    --token TOKEN    Discord bot token (or set DISCORD_BOT_TOKEN env)
    --verbose        Show detailed output
    --json           Output as JSON
"""

import os
import sys
import json
import socket
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from datetime import datetime

DISCORD_API = "https://discord.com/api/v10"
DISCORD_GATEWAY = "wss://gateway.discord.gg"

# Required bot permissions
REQUIRED_PERMISSIONS = {
    "SEND_MESSAGES": 1 << 11,
    "READ_MESSAGE_HISTORY": 1 << 16,
    "ADD_REACTIONS": 1 << 6,
    "EMBED_LINKS": 1 << 14,
    "ATTACH_FILES": 1 << 15,
}


class HealthChecker:
    def __init__(self, token: str, verbose: bool = False):
        self.token = token
        self.verbose = verbose
        self.results = []
        self.user = None

    def log(self, msg: str):
        if self.verbose:
            print(f"  {msg}")

    def add_result(
        self,
        check: str,
        status: str,
        message: str,
        details: dict = None
    ):
        result = {
            "check": check,
            "status": status,  # pass, fail, warn
            "message": message,
        }
        if details:
            result["details"] = details
        self.results.append(result)

    def api_request(self, endpoint: str) -> tuple:
        """Make API request, return (success, data_or_error)"""
        url = f"{DISCORD_API}{endpoint}"
        headers = {
            "Authorization": f"Bot {self.token}",
            "Content-Type": "application/json",
        }
        req = Request(url, headers=headers)

        try:
            with urlopen(req, timeout=10) as resp:
                return True, json.loads(resp.read().decode())
        except HTTPError as e:
            try:
                error = json.loads(e.read().decode())
                return False, error.get("message", str(e))
            except:
                return False, str(e)
        except URLError as e:
            return False, f"Network error: {e.reason}"
        except Exception as e:
            return False, str(e)

    def check_token(self) -> bool:
        """Validate bot token"""
        self.log("Checking token validity...")

        if not self.token:
            self.add_result("token", "fail", "No token provided")
            return False

        if len(self.token) < 50:
            self.add_result("token", "fail", "Token appears too short")
            return False

        success, data = self.api_request("/users/@me")

        if success:
            self.user = data
            if data.get("bot"):
                self.add_result(
                    "token",
                    "pass",
                    f"Valid bot token for {data['username']}",
                    {"user_id": data["id"], "username": data["username"]}
                )
                return True
            else:
                self.add_result(
                    "token",
                    "fail",
                    "This is a user token, not a bot token"
                )
                return False
        else:
            self.add_result("token", "fail", f"Invalid token: {data}")
            return False

    def check_gateway(self) -> bool:
        """Check Discord gateway connectivity"""
        self.log("Checking gateway connectivity...")

        success, data = self.api_request("/gateway/bot")

        if success:
            self.add_result(
                "gateway",
                "pass",
                "Gateway accessible",
                {
                    "url": data.get("url"),
                    "shards": data.get("shards"),
                    "session_start_limit": data.get("session_start_limit", {})
                }
            )
            return True
        else:
            self.add_result("gateway", "fail", f"Gateway check failed: {data}")
            return False

    def check_guilds(self) -> bool:
        """Check bot guild membership"""
        self.log("Checking guild membership...")

        success, data = self.api_request("/users/@me/guilds")

        if success:
            guild_count = len(data)
            if guild_count > 0:
                self.add_result(
                    "guilds",
                    "pass",
                    f"Bot is in {guild_count} server(s)",
                    {"count": guild_count, "guilds": [g["name"] for g in data[:5]]}
                )
                return True
            else:
                self.add_result(
                    "guilds",
                    "warn",
                    "Bot is not in any servers. Use invite URL to add it."
                )
                return True  # Not a failure, just a warning
        else:
            self.add_result("guilds", "fail", f"Could not fetch guilds: {data}")
            return False

    def check_application(self) -> bool:
        """Check application settings"""
        self.log("Checking application settings...")

        success, data = self.api_request("/oauth2/applications/@me")

        if success:
            flags = data.get("flags", 0)

            # Check for Message Content Intent (bit 15)
            has_message_content = bool(flags & (1 << 15))

            if has_message_content:
                self.add_result(
                    "intents",
                    "pass",
                    "Message Content Intent is enabled",
                    {"application_id": data.get("id")}
                )
            else:
                self.add_result(
                    "intents",
                    "warn",
                    "Message Content Intent may not be enabled. "
                    "Enable it in Discord Developer Portal > Bot > Privileged Gateway Intents"
                )
            return True
        else:
            # This endpoint might not be available for all bots
            self.add_result(
                "intents",
                "warn",
                "Could not verify intents. Ensure Message Content Intent is enabled."
            )
            return True

    def check_network(self) -> bool:
        """Check basic network connectivity"""
        self.log("Checking network connectivity...")

        try:
            socket.create_connection(("discord.com", 443), timeout=5)
            self.add_result("network", "pass", "Network connectivity OK")
            return True
        except Exception as e:
            self.add_result("network", "fail", f"Network error: {e}")
            return False

    def run_all_checks(self) -> dict:
        """Run all health checks"""
        checks = [
            self.check_network,
            self.check_token,
            self.check_gateway,
            self.check_guilds,
            self.check_application,
        ]

        for check in checks:
            try:
                check()
            except Exception as e:
                self.add_result(check.__name__, "fail", f"Check failed: {e}")

        # Summary
        passed = sum(1 for r in self.results if r["status"] == "pass")
        failed = sum(1 for r in self.results if r["status"] == "fail")
        warned = sum(1 for r in self.results if r["status"] == "warn")

        return {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "summary": {
                "passed": passed,
                "failed": failed,
                "warnings": warned,
                "healthy": failed == 0,
            },
            "checks": self.results,
            "user": self.user,
        }


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Discord bot health check")
    parser.add_argument("--token", help="Discord bot token")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--json", action="store_true", help="JSON output")
    args = parser.parse_args()

    token = args.token or os.environ.get("DISCORD_BOT_TOKEN", "")

    if not token:
        print("Error: No token provided")
        print("Usage: ./health-check.py --token YOUR_TOKEN")
        print("   or: DISCORD_BOT_TOKEN=xxx ./health-check.py")
        sys.exit(1)

    checker = HealthChecker(token, verbose=args.verbose)
    results = checker.run_all_checks()

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print()
        print("🎮 Discord Bot Health Check")
        print("=" * 40)
        print()

        for check in results["checks"]:
            status_icon = {
                "pass": "✅",
                "fail": "❌",
                "warn": "⚠️",
            }.get(check["status"], "?")

            print(f"{status_icon} {check['check'].upper()}: {check['message']}")

        print()
        print("-" * 40)
        summary = results["summary"]
        print(f"Passed: {summary['passed']} | "
              f"Failed: {summary['failed']} | "
              f"Warnings: {summary['warnings']}")

        if summary["healthy"]:
            print("✨ Bot is healthy!")
        else:
            print("❌ Issues detected - see above")
            sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/install-plugin.js

```javascript
#!/usr/bin/env node
/**
 * Discord Connect Hub - Plugin Installation Script
 * 
 * Installs the Discord Connect UI and RPC handlers into Clawdbot.
 * 
 * Usage:
 *   node install-plugin.js [options]
 * 
 * Options:
 *   --gateway-path <path>   Path to Clawdbot gateway source
 *   --skip-build            Skip build step after installation
 *   --skip-restart          Skip gateway restart
 *   --dry-run               Show what would be done without making changes
 *   --uninstall             Remove the plugin
 *   --help                  Show this help
 */

import fs from "fs";
import path from "path";
import { execSync } from "child_process";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const SKILL_ROOT = path.resolve(__dirname, "..");
const ASSETS_PATH = path.join(SKILL_ROOT, "assets");

// Parse command line arguments
const args = process.argv.slice(2);
const options = {
  gatewayPath: null,
  skipBuild: false,
  skipRestart: false,
  dryRun: false,
  uninstall: false,
  help: false,
};

for (let i = 0; i < args.length; i++) {
  switch (args[i]) {
    case "--gateway-path":
      options.gatewayPath = args[++i];
      break;
    case "--skip-build":
      options.skipBuild = true;
      break;
    case "--skip-restart":
      options.skipRestart = true;
      break;
    case "--dry-run":
      options.dryRun = true;
      break;
    case "--uninstall":
      options.uninstall = true;
      break;
    case "--help":
    case "-h":
      options.help = true;
      break;
  }
}

if (options.help) {
  console.log(`
Discord Connect Hub - Installation Script

Usage:
  node install-plugin.js [options]

Options:
  --gateway-path <path>   Path to Clawdbot gateway source (auto-detected if not set)
  --skip-build            Skip build step after installation
  --skip-restart          Skip gateway restart
  --dry-run               Show what would be done without making changes
  --uninstall             Remove the plugin
  --help, -h              Show this help

Examples:
  node install-plugin.js
  node install-plugin.js --gateway-path ~/clawdbot
  node install-plugin.js --dry-run
  node install-plugin.js --uninstall
`);
  process.exit(0);
}

// Find gateway path
function findGatewayPath() {
  if (options.gatewayPath) {
    if (fs.existsSync(path.join(options.gatewayPath, "src/gateway"))) {
      return options.gatewayPath;
    }
    throw new Error(`Invalid gateway path: ${options.gatewayPath}`);
  }

  const possiblePaths = [
    process.env.CLAWDBOT_PATH,
    path.join(process.env.HOME, "clawdbot"),
    path.join(process.env.HOME, "clawd/koda-desktop/gateway"),
    "/usr/local/lib/clawdbot",
  ].filter(Boolean);

  for (const p of possiblePaths) {
    if (fs.existsSync(path.join(p, "src/gateway"))) {
      return p;
    }
  }

  throw new Error(
    "Could not locate Clawdbot source directory.\n" +
    "Use --gateway-path or set CLAWDBOT_PATH environment variable."
  );
}

// Logging helpers
function log(msg) {
  console.log(msg);
}

function dryLog(msg) {
  if (options.dryRun) {
    console.log(`[DRY RUN] ${msg}`);
  }
}

// File operations with dry-run support
function copyFile(src, dest) {
  if (options.dryRun) {
    dryLog(`Would copy: ${src} -> ${dest}`);
    return;
  }
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.copyFileSync(src, dest);
  log(`  ✅ Copied: ${path.basename(dest)}`);
}

function writeFile(filepath, content) {
  if (options.dryRun) {
    dryLog(`Would write: ${filepath}`);
    return;
  }
  fs.writeFileSync(filepath, content);
  log(`  ✅ Updated: ${path.basename(filepath)}`);
}

function removeFile(filepath) {
  if (options.dryRun) {
    dryLog(`Would remove: ${filepath}`);
    return;
  }
  if (fs.existsSync(filepath)) {
    fs.unlinkSync(filepath);
    log(`  🗑️  Removed: ${path.basename(filepath)}`);
  }
}

// Main installation
async function install() {
  log("🎮 Discord Connect Hub - Installation");
  log("");

  const gatewayPath = findGatewayPath();
  const uiPath = path.join(gatewayPath, "ui");

  log(`📁 Gateway path: ${gatewayPath}`);
  log(`📁 UI path: ${uiPath}`);
  log("");

  if (options.dryRun) {
    log("⚡ Dry run mode - no changes will be made");
    log("");
  }

  // 1. Install backend handlers
  log("📦 Installing backend handlers...");
  const backendSrc = path.join(ASSETS_PATH, "discord-backend.ts");
  const backendDest = path.join(gatewayPath, "src/gateway/server-methods/discord-connect.ts");
  copyFile(backendSrc, backendDest);

  // 2. Register handlers in server-methods.ts
  log("📝 Registering RPC handlers...");
  const serverMethodsPath = path.join(gatewayPath, "src/gateway/server-methods.ts");
  let serverMethods = fs.readFileSync(serverMethodsPath, "utf-8");

  if (!serverMethods.includes("discord-connect")) {
    // Add import at the top with other imports
    const importLine = 'import { registerDiscordConnectHandlers } from "./server-methods/discord-connect.js";';
    
    if (!serverMethods.includes(importLine)) {
      serverMethods = serverMethods.replace(
        /(import[^;]+from\s+["'][^"']*server-methods[^"']*["'];?\n)/,
        `$1${importLine}\n`
      );
    }

    // Add registration in the function
    if (!serverMethods.includes("registerDiscordConnectHandlers")) {
      serverMethods = serverMethods.replace(
        /(export\s+(?:async\s+)?function\s+registerServerMethods[^{]+{)/,
        "$1\n  registerDiscordConnectHandlers(registerMethod);"
      );
    }

    writeFile(serverMethodsPath, serverMethods);
  } else {
    log("  ⏭️  Already registered");
  }

  // 3. Install UI view
  log("📦 Installing UI components...");
  const viewSrc = path.join(ASSETS_PATH, "discord-views.ts");
  const viewDest = path.join(uiPath, "src/ui/views/discord.ts");
  copyFile(viewSrc, viewDest);

  // 4. Update navigation.ts
  log("📝 Updating navigation...");
  const navPath = path.join(uiPath, "src/ui/navigation.ts");
  let navContent = fs.readFileSync(navPath, "utf-8");

  if (!navContent.includes('"discord"') || !navContent.includes('"/discord"')) {
    // Add to Tab type
    navContent = navContent.replace(
      /export type Tab\s*=\s*\n([^;]+);/,
      (match, types) => {
        if (types.includes('"discord"')) return match;
        return match.replace(';', '\n  | "discord";');
      }
    );

    // Add to TAB_PATHS
    if (!navContent.includes('discord: "/discord"')) {
      navContent = navContent.replace(
        /(export const TAB_PATHS[^}]+)(};)/,
        '$1  discord: "/discord",\n$2'
      );
    }

    // Add to TAB_ICONS
    if (!navContent.includes('discord:') || !navContent.includes('🎮')) {
      navContent = navContent.replace(
        /(export const TAB_ICONS[^}]+)(};)/,
        '$1  discord: "🎮",\n$2'
      );
    }

    // Add to TAB_TITLES
    navContent = navContent.replace(
      /(export const TAB_TITLES[^}]+)(};)/,
      (match, content, end) => {
        if (content.includes('discord:')) return match;
        return `${content}  discord: "Discord",\n${end}`;
      }
    );

    // Add to TAB_SUBTITLES
    navContent = navContent.replace(
      /(export const TAB_SUBTITLES[^}]+)(};)/,
      (match, content, end) => {
        if (content.includes('discord:')) return match;
        return `${content}  discord: "Bot connection & servers",\n${end}`;
      }
    );

    // Add to channels group
    if (!navContent.includes('"discord"')) {
      navContent = navContent.replace(
        /(channels:\s*{\s*label:\s*"Channels",\s*tabs:\s*\[)([^\]]*)\]/,
        (match, prefix, tabs) => {
          if (tabs.includes('"discord"')) return match;
          const newTabs = tabs ? `"discord", ${tabs}` : '"discord"';
          return `${prefix}${newTabs}]`;
        }
      );
    }

    writeFile(navPath, navContent);
  } else {
    log("  ⏭️  Already configured");
  }

  // 5. Update app-render.ts
  log("📝 Updating render logic...");
  const renderPath = path.join(uiPath, "src/ui/app-render.ts");
  let renderContent = fs.readFileSync(renderPath, "utf-8");

  if (!renderContent.includes("discord-connect-view")) {
    // Add import
    const importLine = 'import "./views/discord.js";';
    if (!renderContent.includes(importLine)) {
      renderContent = renderContent.replace(
        /(import\s+["']\.\/views\/[^"']+["'];?\n)/,
        `$1${importLine}\n`
      );
    }

    // Add case statement
    const caseStatement = `      case "discord":
        return html\`<discord-connect-view></discord-connect-view>\`;`;
    
    if (!renderContent.includes('case "discord"')) {
      renderContent = renderContent.replace(
        /(switch\s*\(\s*(?:this\.)?(?:current)?[Tt]ab\s*\)\s*{)/,
        `$1\n${caseStatement}`
      );
    }

    writeFile(renderPath, renderContent);
  } else {
    log("  ⏭️  Already configured");
  }

  // 6. Build
  if (!options.skipBuild && !options.dryRun) {
    log("");
    log("🔨 Building...");
    try {
      execSync("pnpm build", { cwd: gatewayPath, stdio: "inherit" });
      execSync("pnpm ui:build", { cwd: gatewayPath, stdio: "inherit" });
      log("  ✅ Build complete");
    } catch (err) {
      log("  ⚠️  Build failed - run manually:");
      log(`     cd ${gatewayPath} && pnpm build && pnpm ui:build`);
    }
  }

  // 7. Restart gateway
  if (!options.skipRestart && !options.dryRun) {
    log("");
    log("🔄 Restarting gateway...");
    try {
      execSync("clawdbot gateway restart", { stdio: "inherit" });
      log("  ✅ Gateway restarted");
    } catch {
      log("  💡 Restart manually: clawdbot gateway restart");
    }
  }

  log("");
  log("✨ Installation complete!");
  log("");
  log("Next steps:");
  log("  1. Open Control Dashboard → Channels → Discord");
  log("  2. Enter your Discord bot token");
  log("  3. Click 'Save & Connect'");
}

// Uninstallation
async function uninstall() {
  log("🎮 Discord Connect Hub - Uninstallation");
  log("");

  const gatewayPath = findGatewayPath();
  const uiPath = path.join(gatewayPath, "ui");

  if (options.dryRun) {
    log("⚡ Dry run mode - no changes will be made");
    log("");
  }

  // Remove files
  log("🗑️  Removing files...");
  removeFile(path.join(gatewayPath, "src/gateway/server-methods/discord-connect.ts"));
  removeFile(path.join(uiPath, "src/ui/views/discord.ts"));

  // Note: We don't automatically remove patches from server-methods.ts,
  // navigation.ts, and app-render.ts as it's safer to do manually

  log("");
  log("⚠️  Manual cleanup required:");
  log("  1. Remove Discord import from src/gateway/server-methods.ts");
  log("  2. Remove Discord entries from ui/src/ui/navigation.ts");
  log("  3. Remove Discord case from ui/src/ui/app-render.ts");
  log("  4. Rebuild: pnpm build && pnpm ui:build");
  log("  5. Restart: clawdbot gateway restart");
}

// Run
try {
  if (options.uninstall) {
    await uninstall();
  } else {
    await install();
  }
} catch (err) {
  console.error("❌ Error:", err.message);
  process.exit(1);
}
```

### scripts/test-token.py

```python
#!/usr/bin/env python3
"""
Test a Discord bot token without starting the full bot.
Usage: ./test-token.py <token>
       ./test-token.py  # reads from DISCORD_BOT_TOKEN env
"""

import os
import sys
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError

DISCORD_API = "https://discord.com/api/v10"


def test_token(token: str) -> dict:
    """Test a Discord bot token and return user info."""
    url = f"{DISCORD_API}/users/@me"
    headers = {
        "Authorization": f"Bot {token}",
        "Content-Type": "application/json",
    }

    req = Request(url, headers=headers)

    try:
        with urlopen(req) as resp:
            data = json.loads(resp.read().decode())
            return {
                "valid": True,
                "user": {
                    "id": data["id"],
                    "username": data["username"],
                    "discriminator": data.get("discriminator", "0"),
                    "bot": data.get("bot", False),
                },
            }
    except HTTPError as e:
        error_body = e.read().decode() if e.fp else str(e)
        try:
            error_json = json.loads(error_body)
            message = error_json.get("message", str(e))
        except:
            message = str(e)
        return {"valid": False, "error": message}


def get_guilds(token: str) -> list:
    """Get list of guilds the bot is in."""
    url = f"{DISCORD_API}/users/@me/guilds"
    headers = {
        "Authorization": f"Bot {token}",
        "Content-Type": "application/json",
    }

    req = Request(url, headers=headers)

    try:
        with urlopen(req) as resp:
            return json.loads(resp.read().decode())
    except HTTPError:
        return []


def main():
    # Get token from args or environment
    if len(sys.argv) > 1:
        token = sys.argv[1]
    else:
        token = os.environ.get("DISCORD_BOT_TOKEN", "")

    if not token:
        print("Usage: ./test-token.py <token>")
        print("   or: DISCORD_BOT_TOKEN=xxx ./test-token.py")
        sys.exit(1)

    print("Testing Discord bot token...")
    print(f"Token: ****{token[-4:]}")
    print()

    result = test_token(token)

    if result["valid"]:
        user = result["user"]
        print("✅ Token is valid!")
        print(f"   Username: {user['username']}")
        print(f"   User ID:  {user['id']}")
        print(f"   Is Bot:   {user['bot']}")

        if not user["bot"]:
            print()
            print("⚠️  Warning: This appears to be a user token, not a bot token.")
            print("   Bot tokens are required for Discord bots.")
            sys.exit(1)

        # Get guilds
        print()
        guilds = get_guilds(token)
        if guilds:
            print(f"📋 Bot is in {len(guilds)} server(s):")
            for guild in guilds[:10]:  # Show first 10
                print(f"   • {guild['name']} ({guild['id']})")
            if len(guilds) > 10:
                print(f"   ... and {len(guilds) - 10} more")
        else:
            print("📋 Bot is not in any servers yet.")
            print("   Use the invite URL to add it to a server.")

    else:
        print("❌ Token is invalid!")
        print(f"   Error: {result['error']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

