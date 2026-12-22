---
name: pipedream-connect
description: Connect 2,000+ APIs with managed OAuth via Pipedream. Includes full UI integration for Clawdbot Gateway dashboard.
metadata: {"clawdbot":{"emoji":"🔌","requires":{"bins":["mcporter"],"clawdbot":">=2026.1.0"},"category":"integrations"}}
---

# Pipedream Connect

Connect your AI agent to 2,000+ APIs with managed OAuth via Pipedream. This skill provides:

- **Full UI Dashboard** — Configure credentials, connect apps, manage tokens
- **Automatic Token Refresh** — Cron job keeps tokens fresh
- **MCP Integration** — Apps become tools your agent can use via mcporter

## Overview

Pipedream Connect handles OAuth flows for thousands of APIs, so your agent can access Gmail, Google Calendar, Slack, GitHub, and more without managing tokens manually.

## Prerequisites

1. **Pipedream Account** — Sign up at [pipedream.com](https://pipedream.com)
2. **mcporter** — MCP tool runner (`npm install -g mcporter`)
3. **Clawdbot Gateway** — v2026.1.0 or later with UI enabled

## Quick Start

### Step 1: Create Pipedream OAuth Client

1. Go to [pipedream.com/settings/api](https://pipedream.com/settings/api)
2. Click **"New OAuth Client"**
3. Copy the **Client ID** and **Client Secret**

### Step 2: Create a Pipedream Project

1. Go to [pipedream.com/projects](https://pipedream.com/projects)
2. Create a new project (e.g., "clawdbot")
3. Copy the **Project ID** (starts with `proj_`)

### Step 3: Configure in Clawdbot UI

1. Open Clawdbot Dashboard → **Tools** → **Pipedream**
2. Click **Configure** and enter:
   - Client ID
   - Client Secret
   - Project ID
   - Environment (development/production)
   - External User ID (e.g., "clawdbot")
3. Click **Save Credentials**

### Step 4: Connect Apps

1. In the Pipedream UI, click **Connect** on any app (e.g., Gmail, Google Calendar)
2. Complete the OAuth flow in the popup
3. Click **Connect** again to finalize

### Step 5: Set Up Token Refresh (Recommended)

Pipedream tokens expire after 1 hour. Set up automatic refresh:

```bash
# Copy the token refresh script
cp ~/clawd/skills/pipedream-connect/scripts/pipedream-token-refresh.py ~/clawd/scripts/

# Set up cron job (runs every 45 minutes)
(crontab -l 2>/dev/null; echo "*/45 * * * * /usr/bin/python3 $HOME/clawd/scripts/pipedream-token-refresh.py >> $HOME/clawd/logs/pipedream-cron.log 2>&1") | crontab -
```

## Usage

Once connected, your agent can use app tools via mcporter:

```bash
# Gmail
mcporter call pipedream-clawdbot-gmail.gmail-find-email \
  instruction="Find unread emails from today"

mcporter call pipedream-clawdbot-gmail.gmail-send-email \
  instruction="Send email to bob@example.com with subject 'Hello' and body 'Hi there!'"

# Google Calendar
mcporter call pipedream-clawdbot-google-calendar.google_calendar-list-events \
  instruction="Show my events for this week"

mcporter call pipedream-clawdbot-google-calendar.google_calendar-create-event \
  instruction="Create a meeting tomorrow at 2pm called 'Team Standup'"

# Slack
mcporter call pipedream-clawdbot-slack.slack-send-message \
  instruction="Send 'Hello team!' to the #general channel"
```

## Architecture

### Files Created

| Location | Purpose |
|----------|---------|
| `~/clawd/config/pipedream-credentials.json` | Encrypted credential storage |
| `~/clawd/config/mcporter.json` | MCP server configurations |
| `~/clawd/scripts/pipedream-token-refresh.py` | Token refresh script |
| `~/clawd/logs/pipedream-token-refresh.log` | Refresh logs |

### Backend Endpoints

The skill adds these gateway RPC methods:

| Method | Purpose |
|--------|---------|
| `pipedream.status` | Get connection status and configured apps |
| `pipedream.saveCredentials` | Validate and store credentials |
| `pipedream.getToken` | Get fresh access token |
| `pipedream.getConnectUrl` | Get OAuth URL for an app |
| `pipedream.connectApp` | Save app config to mcporter |
| `pipedream.disconnectApp` | Remove app from mcporter |
| `pipedream.refreshToken` | Update stored token |

### UI Components

The Pipedream page in the Clawdbot dashboard provides:

- Credential configuration form
- Connected apps list with test/disconnect buttons
- App browser with 100+ popular apps
- Manual app slug entry for any Pipedream-supported app

## App Slug Reference

Find app slugs at [mcp.pipedream.com](https://mcp.pipedream.com). Common ones:

| App | Slug |
|-----|------|
| Gmail | `gmail` |
| Google Calendar | `google-calendar` |
| Google Sheets | `google-sheets` |
| Google Drive | `google-drive` |
| Slack | `slack` |
| Discord | `discord` |
| GitHub | `github` |
| Notion | `notion` |
| Linear | `linear` |
| Airtable | `airtable` |
| OpenAI | `openai` |
| Stripe | `stripe` |

## Troubleshooting

### "No tools available"
- The OAuth flow wasn't completed. Click Connect again and complete the popup.
- Check Pipedream dashboard → Connect → Users to verify the app is linked.

### "Token expired" / 401 errors
- Run the token refresh script manually: `python3 ~/clawd/scripts/pipedream-token-refresh.py`
- Verify cron job is running: `crontab -l | grep pipedream`

### "Failed to fetch" / CORS errors
- Ensure you're running Clawdbot v2026.1.0+ with the Pipedream backend fixes
- All API calls should go through the gateway backend, not browser

### App not showing in Pipedream dashboard
- Use `google_calendar` (underscore) format for MCP calls
- UI uses `google-calendar` (hyphen), backend converts automatically

### OAuth popup blocked
- Allow popups for localhost:18789 in your browser
- Or copy the connect URL and open manually

## Multi-Agent Setup

Each agent can have their own connected accounts using different `externalUserId` values:

```
User ID: koda      → Apps connected for Koda
User ID: assistant → Apps connected for Assistant
```

Each creates separate mcporter server entries:
- `pipedream-koda-gmail`
- `pipedream-assistant-gmail`

## Development Notes

### Token Expiry

Pipedream access tokens expire after **1 hour**. The refresh script should run at least every 50 minutes.

### MCP Endpoint

All MCP calls go to `https://remote.mcp.pipedream.net` with headers:
- `Authorization: Bearer <access_token>`
- `x-pd-project-id: <project_id>`
- `x-pd-environment: development|production`
- `x-pd-external-user-id: <user_id>`
- `x-pd-app-slug: <app_slug>` (underscores, not hyphens)
- `Accept: application/json, text/event-stream`

### SSE Responses

The MCP endpoint may return Server-Sent Events format:
```
event: message
data: {"result":{"tools":[...]},"jsonrpc":"2.0","id":1}
```

Parse the `data:` line to extract JSON.

## Reference Files

This skill includes reference implementations:

- `reference/pipedream-backend.ts` — Gateway RPC handlers
- `reference/pipedream-controller.ts` — UI controller logic
- `reference/pipedream-views.ts` — UI rendering (Lit)
- `scripts/pipedream-token-refresh.py` — Token refresh script

These are for reference when building custom integrations or debugging.

## Support

- **Pipedream Docs**: [pipedream.com/docs](https://pipedream.com/docs)
- **MCP Apps**: [mcp.pipedream.com](https://mcp.pipedream.com)
- **Clawdbot Discord**: [discord.com/invite/clawd](https://discord.com/invite/clawd)

## [Additional Markdown]

### INSTALL.md

# Installation Guide for Agents

This guide is for AI agents installing the Pipedream Connect skill into a Clawdbot instance.

## Prerequisites Check

Before installing, verify:

```bash
# Check Clawdbot version (need 2026.1.0+)
clawdbot --version

# Check mcporter is installed
which mcporter

# Check gateway is running
clawdbot gateway status
```

## Installation Steps

### Step 1: Copy Token Refresh Script

```bash
mkdir -p ~/clawd/scripts ~/clawd/logs
cp ~/clawd/skills/pipedream-connect/scripts/pipedream-token-refresh.py ~/clawd/scripts/
chmod +x ~/clawd/scripts/pipedream-token-refresh.py
```

### Step 2: Set Up Cron Job

```bash
# Option A: Use setup script
bash ~/clawd/skills/pipedream-connect/scripts/setup-cron.sh

# Option B: Manual setup
(crontab -l 2>/dev/null; echo "*/45 * * * * /usr/bin/python3 $HOME/clawd/scripts/pipedream-token-refresh.py --quiet >> $HOME/clawd/logs/pipedream-cron.log 2>&1") | crontab -
```

### Step 3: Verify Backend Integration

The Pipedream backend handlers are built into Clawdbot 2026.1.0+. Verify they're available:

```bash
# Test the RPC endpoint
curl -s http://localhost:18789/rpc \
  -H "Content-Type: application/json" \
  -d '{"method":"pipedream.status","params":{}}' | head -100
```

Should return `{"configured":false,...}` or similar.

### Step 4: Guide User Through Setup

Inform the user:

1. **Get Pipedream Credentials**
   - Create account at [pipedream.com](https://pipedream.com)
   - Get OAuth Client from [pipedream.com/settings/api](https://pipedream.com/settings/api)
   - Create Project at [pipedream.com/projects](https://pipedream.com/projects)

2. **Configure in UI**
   - Open Clawdbot Dashboard → Tools → Pipedream
   - Enter Client ID, Client Secret, Project ID
   - Click Save Credentials

3. **Connect Apps**
   - Click Connect on desired apps
   - Complete OAuth in popup
   - Click Connect again to finalize

## Verification

After setup, verify the integration works:

```bash
# List configured servers
cat ~/clawd/config/mcporter.json | grep -A2 '"pipedream'

# Test token refresh
python3 ~/clawd/scripts/pipedream-token-refresh.py

# If an app is connected, test it
mcporter call pipedream-clawdbot-gmail.gmail-list-labels instruction="List labels"
```

## Troubleshooting

### Backend Not Available

If `pipedream.status` returns "unknown method", the Clawdbot version may be too old:

```bash
# Update Clawdbot
cd ~/clawdbot && git pull && npm run build
clawdbot gateway restart
```

### UI Page Missing

If the Pipedream page doesn't appear in the dashboard:

```bash
# Rebuild UI
cd ~/clawdbot && npm run ui:build
clawdbot gateway restart
```

### Token Refresh Failing

Check credentials and logs:

```bash
# View logs
tail -20 ~/clawd/logs/pipedream-token-refresh.log

# Verify credentials exist
cat ~/clawd/config/pipedream-credentials.json

# Manual test
python3 ~/clawd/scripts/pipedream-token-refresh.py
```

## File Locations Reference

| File | Purpose |
|------|---------|
| `~/clawd/config/pipedream-credentials.json` | OAuth credentials (created by UI) |
| `~/clawd/config/mcporter.json` | MCP server configs (apps added here) |
| `~/clawd/scripts/pipedream-token-refresh.py` | Token refresh script |
| `~/clawd/logs/pipedream-token-refresh.log` | Refresh script logs |
| `~/clawd/logs/pipedream-cron.log` | Cron job output |

## Success Criteria

Installation is complete when:

- [ ] Token refresh script is in `~/clawd/scripts/`
- [ ] Cron job is running (check with `crontab -l`)
- [ ] User has configured credentials in UI
- [ ] At least one app is connected and testable
- [ ] `mcporter call` works for connected app

### reference/README.md

# Reference Implementation

These files are the actual Clawdbot source code for the Pipedream integration. They are included for reference when:

- Debugging issues with the integration
- Building custom integrations
- Understanding the OAuth flow
- Extending functionality

## Files

### pipedream-backend.ts

Gateway RPC handlers that run server-side. Key functions:

- `pipedream.status` — Returns connection status and configured apps
- `pipedream.saveCredentials` — Validates and stores OAuth credentials
- `pipedream.getToken` — Gets fresh access token from stored credentials
- `pipedream.getConnectUrl` — Creates Pipedream Connect token for OAuth flow
- `pipedream.connectApp` — Saves app config to mcporter.json
- `pipedream.disconnectApp` — Removes app from mcporter.json
- `pipedream.refreshToken` — Updates stored access token

**Important:** All Pipedream API calls are made server-side to avoid CORS issues.

### pipedream-controller.ts

UI controller logic that handles user interactions:

- `loadPipedreamState` — Fetches current state from backend
- `savePipedreamCredentials` — Validates and saves credentials via backend
- `connectPipedreamApp` — Handles the full OAuth flow:
  1. Check if app already has tools (OAuth done)
  2. If not, get connect URL and open popup
  3. After OAuth, save config
- `disconnectPipedreamApp` — Removes app connection
- `testPipedreamApp` — Tests if app tools are accessible
- `refreshPipedreamAppToken` — Manually refresh token

### pipedream-views.ts

Lit templates for the UI. Includes:

- Credentials form
- Connected apps list
- Available apps grid
- App browser modal with search
- Manual slug entry
- Setup guide

## Key Implementation Details

### App Slug Format

- **UI uses hyphens:** `google-calendar`
- **MCP uses underscores:** `google_calendar`
- Backend converts automatically

### SSE Response Handling

The MCP endpoint may return Server-Sent Events:

```
event: message
data: {"result":{...},"jsonrpc":"2.0","id":1}
```

Parse by finding lines starting with `data: ` and extracting JSON.

### OAuth Flow

1. User clicks Connect
2. Check `tools/list` — if empty, OAuth needed
3. Call `pipedream.getConnectUrl` to get OAuth URL
4. Open popup with URL including `&app=<slug>`
5. User completes OAuth in popup
6. User clicks Connect again
7. `tools/list` now returns tools
8. Save config to mcporter.json

### Token Refresh

Tokens expire after 1 hour. The refresh script:

1. Reads credentials from `pipedream-credentials.json` or mcporter.json
2. Calls Pipedream OAuth endpoint for new token
3. Updates all `pipedream-*` servers in mcporter.json

## Modifying

If you need to modify this integration:

1. The actual source is in `~/clawdbot/src/` and `~/clawdbot/ui/src/`
2. After changes, run `npm run build` and `npm run ui:build`
3. Restart gateway: `clawdbot gateway restart`

These reference files are snapshots and won't affect the running system.


## [Inlined Source Files]

### .metadata.json

```json
{
  "name": "pipedream-connect",
  "version": "1.0.0",
  "description": "Connect 2,000+ APIs with managed OAuth via Pipedream. Full UI integration for Clawdbot Gateway.",
  "author": "Clawdbot Community",
  "license": "MIT",
  "clawdbot": {
    "emoji": "🔌",
    "category": "integrations",
    "tags": ["oauth", "api", "gmail", "google", "slack", "github", "pipedream", "mcp"],
    "requires": {
      "bins": ["mcporter"],
      "clawdbot": ">=2026.1.0"
    },
    "provides": {
      "ui": ["pipedream"],
      "rpc": [
        "pipedream.status",
        "pipedream.saveCredentials",
        "pipedream.getToken",
        "pipedream.getConnectUrl",
        "pipedream.connectApp",
        "pipedream.disconnectApp",
        "pipedream.refreshToken"
      ]
    }
  },
  "files": [
    "SKILL.md",
    "scripts/pipedream-token-refresh.py",
    "scripts/setup-cron.sh",
    "reference/pipedream-backend.ts",
    "reference/pipedream-controller.ts",
    "reference/pipedream-views.ts"
  ],
  "homepage": "https://clawdhub.ai/skills/pipedream-connect",
  "repository": "https://github.com/clawdbot/skills"
}
```

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "pipedream-connect",
  "displayName": "Pipedream Connect Integration",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770799577807,
    "commit": "https://github.com/openclaw/skills/commit/b078a86f6abf8ce84843c87389508d6ab6400d4b"
  },
  "history": []
}
```

### reference/pipedream-backend.ts

```typescript
import * as fs from "node:fs";
import * as path from "node:path";
import * as os from "node:os";

import type { GatewayRequestHandlers } from "./types.js";

// Pipedream credentials storage path
function getPipedreamCredentialsPath(): string {
  return path.join(os.homedir(), "clawd", "config", "pipedream-credentials.json");
}

interface PipedreamCredentials {
  clientId: string;
  clientSecret: string;
  projectId: string;
  environment: string;
  externalUserId: string;
}

function readPipedreamCredentials(): PipedreamCredentials | null {
  const credPath = getPipedreamCredentialsPath();
  try {
    if (fs.existsSync(credPath)) {
      return JSON.parse(fs.readFileSync(credPath, "utf-8"));
    }
  } catch {
    // ignore
  }
  return null;
}

function writePipedreamCredentials(creds: PipedreamCredentials): boolean {
  const credPath = getPipedreamCredentialsPath();
  try {
    const dir = path.dirname(credPath);
    if (!fs.existsSync(dir)) {
      fs.mkdirSync(dir, { recursive: true });
    }
    fs.writeFileSync(credPath, JSON.stringify(creds, null, 2), { mode: 0o600 });
    return true;
  } catch {
    return false;
  }
}

// Get access token from Pipedream
async function getPipedreamAccessToken(clientId: string, clientSecret: string): Promise<string> {
  const response = await fetch("https://api.pipedream.com/v1/oauth/token", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      grant_type: "client_credentials",
      client_id: clientId,
      client_secret: clientSecret,
    }),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`Pipedream auth failed: ${errorText}`);
  }

  const data = await response.json();
  if (!data.access_token) {
    throw new Error("No access_token in Pipedream response");
  }

  return data.access_token;
}

// Find mcporter config file
function findMcporterConfig(): string | null {
  const candidates = [
    path.join(os.homedir(), "clawd", "config", "mcporter.json"),
    path.join(os.homedir(), "clawdbot", "config", "mcporter.json"),
    path.join(os.homedir(), ".config", "mcporter", "config.json"),
    path.join(os.homedir(), ".mcporter.json"),
  ];

  for (const configPath of candidates) {
    if (fs.existsSync(configPath)) {
      return configPath;
    }
  }
  return null;
}

function readMcporterConfig(): { servers: Record<string, unknown> } | null {
  const configPath = findMcporterConfig();
  if (!configPath) return null;

  try {
    const content = fs.readFileSync(configPath, "utf-8");
    const config = JSON.parse(content);
    return { servers: config.mcpServers || {} };
  } catch {
    return null;
  }
}

function writeMcporterConfig(servers: Record<string, unknown>): boolean {
  const configPath = findMcporterConfig();
  if (!configPath) {
    // Create default path
    const defaultPath = path.join(os.homedir(), "clawd", "config", "mcporter.json");
    const dir = path.dirname(defaultPath);
    if (!fs.existsSync(dir)) {
      fs.mkdirSync(dir, { recursive: true });
    }
    fs.writeFileSync(defaultPath, JSON.stringify({ mcpServers: servers, imports: [] }, null, 2));
    return true;
  }

  try {
    const content = fs.readFileSync(configPath, "utf-8");
    const config = JSON.parse(content);
    config.mcpServers = servers;
    fs.writeFileSync(configPath, JSON.stringify(config, null, 2));
    return true;
  } catch {
    return false;
  }
}

export const pipedreamHandlers: GatewayRequestHandlers = {
  "pipedream.status": async ({ respond }) => {
    try {
      const config = readMcporterConfig();

      const apps: Array<{
        slug: string;
        name: string;
        serverName: string;
      }> = [];

      // First check for stored credentials (from saveCredentials)
      let credentials = readPipedreamCredentials();

      // Also scan MCP servers for connected apps and legacy credentials
      if (config) {
        for (const [name, server] of Object.entries(config.servers)) {
          if (name.startsWith("pipedream-")) {
            const srv = server as {
              env?: Record<string, string>;
              headers?: Record<string, string>;
            };
            const env = srv.env || {};
            const headers = srv.headers || {};

            // Fallback: extract credentials from first pipedream server if not stored
            if (!credentials && env.PIPEDREAM_CLIENT_ID) {
              credentials = {
                clientId: env.PIPEDREAM_CLIENT_ID || "",
                clientSecret: env.PIPEDREAM_CLIENT_SECRET || "",
                projectId: env.PIPEDREAM_PROJECT_ID || "",
                environment: env.PIPEDREAM_ENVIRONMENT || "development",
                externalUserId:
                  env.PIPEDREAM_AGENT_ID || headers["x-pd-external-user-id"] || "clawdbot",
              };
            }

            // Extract app info
            const appSlug = env.PIPEDREAM_APP_SLUG || headers["x-pd-app-slug"];
            if (appSlug) {
              apps.push({
                slug: appSlug,
                name: appSlugToName(appSlug),
                serverName: name,
              });
            }
          }
        }
      }

      respond(
        true,
        {
          configured: !!credentials,
          credentials: credentials
            ? {
                clientId: credentials.clientId,
                // Don't expose full secret, just indicate it exists
                hasSecret: !!credentials.clientSecret,
                projectId: credentials.projectId,
                environment: credentials.environment,
                externalUserId: credentials.externalUserId,
              }
            : null,
          apps,
        },
        undefined,
      );
    } catch (e) {
      respond(true, { error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "pipedream.saveCredentials": async ({ params, respond }) => {
    try {
      const { clientId, clientSecret, projectId, environment, externalUserId } = params as {
        clientId: string;
        clientSecret: string;
        projectId: string;
        environment: string;
        externalUserId: string;
      };

      // Validate credentials by getting an access token from Pipedream
      let accessToken: string;
      try {
        accessToken = await getPipedreamAccessToken(clientId, clientSecret);
      } catch (e) {
        respond(
          true,
          { success: false, error: e instanceof Error ? e.message : String(e) },
          undefined,
        );
        return;
      }

      // Store credentials securely
      const stored = writePipedreamCredentials({
        clientId,
        clientSecret,
        projectId,
        environment,
        externalUserId,
      });

      if (!stored) {
        respond(true, { success: false, error: "Failed to store credentials" }, undefined);
        return;
      }

      // Credentials are valid and stored - return success with the access token
      respond(true, { success: true, accessToken }, undefined);
    } catch (e) {
      respond(
        true,
        { success: false, error: e instanceof Error ? e.message : String(e) },
        undefined,
      );
    }
  },

  "pipedream.getToken": async ({ respond }) => {
    try {
      const credentials = readPipedreamCredentials();
      if (!credentials) {
        respond(true, { success: false, error: "No credentials configured" }, undefined);
        return;
      }

      const accessToken = await getPipedreamAccessToken(
        credentials.clientId,
        credentials.clientSecret,
      );
      respond(
        true,
        {
          success: true,
          accessToken,
          credentials: {
            clientId: credentials.clientId,
            projectId: credentials.projectId,
            environment: credentials.environment,
            externalUserId: credentials.externalUserId,
          },
        },
        undefined,
      );
    } catch (e) {
      respond(
        true,
        { success: false, error: e instanceof Error ? e.message : String(e) },
        undefined,
      );
    }
  },

  "pipedream.getConnectUrl": async ({ params, respond }) => {
    try {
      const { appSlug } = params as { appSlug: string };

      const credentials = readPipedreamCredentials();
      if (!credentials) {
        respond(true, { success: false, error: "No credentials configured" }, undefined);
        return;
      }

      // Get access token
      const accessToken = await getPipedreamAccessToken(
        credentials.clientId,
        credentials.clientSecret,
      );

      // Create a connect token via Pipedream Connect API
      const connectResponse = await fetch(
        `https://api.pipedream.com/v1/connect/${credentials.projectId}/tokens`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${accessToken}`,
            "x-pd-environment": credentials.environment,
          },
          body: JSON.stringify({
            external_user_id: credentials.externalUserId,
            app: appSlug.replace(/-/g, "_"), // google-calendar -> google_calendar
          }),
        },
      );

      if (!connectResponse.ok) {
        const errorText = await connectResponse.text();
        respond(
          true,
          { success: false, error: `Failed to create connect token: ${errorText}` },
          undefined,
        );
        return;
      }

      const connectData = await connectResponse.json();

      // Append app parameter to the URL so it goes directly to that app's OAuth
      const appParam = appSlug.replace(/-/g, "_"); // google-calendar -> google_calendar
      const connectUrl = connectData.connect_link_url.includes("?")
        ? `${connectData.connect_link_url}&app=${appParam}`
        : `${connectData.connect_link_url}?app=${appParam}`;

      respond(
        true,
        {
          success: true,
          connectUrl,
          token: connectData.token,
          expiresAt: connectData.expires_at,
        },
        undefined,
      );
    } catch (e) {
      respond(
        true,
        { success: false, error: e instanceof Error ? e.message : String(e) },
        undefined,
      );
    }
  },

  "pipedream.connectApp": async ({ params, respond }) => {
    try {
      const { appSlug, accessToken } = params as {
        appSlug: string;
        accessToken: string;
      };

      // Read stored credentials (don't rely on UI to pass secrets)
      const credentials = readPipedreamCredentials();
      if (!credentials) {
        respond(true, { success: false, error: "No credentials configured" }, undefined);
        return;
      }

      const config = readMcporterConfig() || { servers: {} };
      const serverName = `pipedream-${credentials.externalUserId}-${appSlug}`.replace(
        /[^a-z0-9-]/g,
        "-",
      );

      // MCP endpoint uses underscores (google_calendar) not hyphens (google-calendar)
      const mcpAppSlug = appSlug.replace(/-/g, "_");

      const servers = config.servers as Record<string, unknown>;
      servers[serverName] = {
        baseUrl: "https://remote.mcp.pipedream.net",
        headers: {
          Authorization: `Bearer ${accessToken}`,
          "x-pd-project-id": credentials.projectId,
          "x-pd-environment": credentials.environment,
          "x-pd-external-user-id": credentials.externalUserId,
          "x-pd-app-slug": mcpAppSlug,
          Accept: "application/json, text/event-stream",
          "Content-Type": "application/json",
        },
        env: {
          PIPEDREAM_CLIENT_ID: credentials.clientId,
          PIPEDREAM_CLIENT_SECRET: credentials.clientSecret,
          PIPEDREAM_PROJECT_ID: credentials.projectId,
          PIPEDREAM_ENVIRONMENT: credentials.environment,
          PIPEDREAM_AGENT_ID: credentials.externalUserId,
          PIPEDREAM_APP_SLUG: mcpAppSlug,
        },
      };

      const success = writeMcporterConfig(servers);
      respond(true, { success, serverName }, undefined);
    } catch (e) {
      respond(
        true,
        { success: false, error: e instanceof Error ? e.message : String(e) },
        undefined,
      );
    }
  },

  "pipedream.disconnectApp": async ({ params, respond }) => {
    try {
      const { serverName } = params as { serverName: string };

      const config = readMcporterConfig();
      if (!config) {
        respond(true, { success: false, error: "No config found" }, undefined);
        return;
      }

      const servers = config.servers as Record<string, unknown>;
      delete servers[serverName];

      const success = writeMcporterConfig(servers);
      respond(true, { success }, undefined);
    } catch (e) {
      respond(
        true,
        { success: false, error: e instanceof Error ? e.message : String(e) },
        undefined,
      );
    }
  },

  "pipedream.refreshToken": async ({ params, respond }) => {
    try {
      const { serverName, accessToken } = params as {
        serverName: string;
        accessToken: string;
      };

      const config = readMcporterConfig();
      if (!config) {
        respond(true, { success: false, error: "No config found" }, undefined);
        return;
      }

      const servers = config.servers as Record<string, unknown>;
      const server = servers[serverName] as { headers?: Record<string, string> } | undefined;

      if (!server) {
        respond(true, { success: false, error: "Server not found" }, undefined);
        return;
      }

      if (!server.headers) server.headers = {};
      server.headers.Authorization = `Bearer ${accessToken}`;

      const success = writeMcporterConfig(servers);
      respond(true, { success }, undefined);
    } catch (e) {
      respond(
        true,
        { success: false, error: e instanceof Error ? e.message : String(e) },
        undefined,
      );
    }
  },
};

function appSlugToName(slug: string): string {
  const names: Record<string, string> = {
    gmail: "Gmail",
    "google-calendar": "Google Calendar",
    "google-sheets": "Google Sheets",
    "google-drive": "Google Drive",
    slack: "Slack",
    notion: "Notion",
    github: "GitHub",
    linear: "Linear",
    discord: "Discord",
    twitter: "Twitter/X",
    airtable: "Airtable",
    hubspot: "HubSpot",
    asana: "Asana",
    trello: "Trello",
    dropbox: "Dropbox",
    openai: "OpenAI",
  };
  return (
    names[slug] ||
    slug
      .split("-")
      .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
      .join(" ")
  );
}
```

### reference/pipedream-controller.ts

```typescript
import type { GatewayBrowserClient } from "../gateway";
import type { PipedreamState, PipedreamCredentials, PipedreamApp } from "../views/pipedream";

export function initialPipedreamState(): PipedreamState {
  return {
    loading: false,
    configured: false,
    credentials: {
      clientId: "",
      clientSecret: "",
      projectId: "",
      environment: "development",
    },
    showCredentialsForm: false,
    connectedApps: [],
    availableApps: [],
    error: null,
    success: null,
    testingApp: null,
    connectingApp: null,
    refreshingApp: null,
    externalUserId: "clawdbot",
    // App browser modal
    showAppBrowser: false,
    appBrowserSearch: "",
    allApps: [],
    loadingApps: false,
    manualSlug: "",
  };
}

type SetState = (fn: (prev: PipedreamState) => PipedreamState) => void;

async function getPipedreamAccessToken(
  clientId: string,
  clientSecret: string
): Promise<string> {
  const response = await fetch("https://api.pipedream.com/v1/oauth/token", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      grant_type: "client_credentials",
      client_id: clientId,
      client_secret: clientSecret,
    }),
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(`Failed to get Pipedream token: ${error}`);
  }

  const data = await response.json();
  if (!data.access_token) {
    throw new Error("No access_token in Pipedream response");
  }

  return data.access_token;
}

export async function loadPipedreamState(
  client: GatewayBrowserClient,
  setState: SetState
): Promise<void> {
  setState((prev) => ({ ...prev, loading: true, error: null }));

  try {
    const result = await client.request<{
      configured: boolean;
      credentials: {
        clientId: string;
        hasSecret: boolean;
        projectId: string;
        environment: string;
        externalUserId: string;
      } | null;
      apps: Array<{ slug: string; name: string; serverName: string }>;
      error?: string;
    }>("pipedream.status", {});

    if (result.error) {
      setState((prev) => ({ ...prev, loading: false, error: result.error }));
      return;
    }

    const connectedApps: PipedreamApp[] = result.apps.map((app) => ({
      slug: app.slug,
      name: app.name,
      icon: appSlugToIcon(app.slug),
      connected: true,
      serverName: app.serverName,
    }));

    setState((prev) => ({
      ...prev,
      loading: false,
      configured: result.configured,
      credentials: result.credentials
        ? {
            clientId: result.credentials.clientId,
            clientSecret: "", // Not returned for security
            projectId: result.credentials.projectId,
            environment: result.credentials.environment as "development" | "production",
          }
        : prev.credentials,
      externalUserId: result.credentials?.externalUserId || "clawdbot",
      connectedApps,
    }));
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      loading: false,
      error: `Failed to load Pipedream state: ${message}`,
    }));
  }
}

export async function savePipedreamCredentials(
  client: GatewayBrowserClient,
  state: PipedreamState,
  setState: SetState
): Promise<void> {
  const { credentials, externalUserId } = state;

  if (!credentials.clientId.trim() || !credentials.clientSecret.trim()) {
    setState((prev) => ({ ...prev, error: "Client ID and Secret are required" }));
    return;
  }

  if (!credentials.projectId.trim()) {
    setState((prev) => ({ ...prev, error: "Project ID is required" }));
    return;
  }

  setState((prev) => ({ ...prev, loading: true, error: null, success: null }));

  try {
    // Validate credentials via backend (avoids CORS issues with direct Pipedream API calls)
    const result = await client.request<{ success: boolean; error?: string; accessToken?: string }>(
      "pipedream.saveCredentials",
      {
        clientId: credentials.clientId,
        clientSecret: credentials.clientSecret,
        projectId: credentials.projectId,
        environment: credentials.environment,
        externalUserId,
      }
    );

    if (!result.success) {
      setState((prev) => ({
        ...prev,
        loading: false,
        error: result.error || "Failed to validate credentials",
      }));
      return;
    }

    setState((prev) => ({
      ...prev,
      loading: false,
      configured: true,
      showCredentialsForm: false,
      success: "Credentials validated! You can now connect apps.",
    }));

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      loading: false,
      error: `Failed to save credentials: ${message}`,
    }));
  }
}

export async function connectPipedreamApp(
  client: GatewayBrowserClient,
  appSlug: string,
  _state: PipedreamState,
  setState: SetState
): Promise<void> {
  console.log("[Pipedream] connectPipedreamApp called for:", appSlug);
  
  setState((prev) => ({ ...prev, connectingApp: appSlug, error: null, success: null }));

  try {
    // Get access token and credentials from backend
    const tokenResult = await client.request<{
      success: boolean;
      error?: string;
      accessToken?: string;
      credentials?: {
        clientId: string;
        projectId: string;
        environment: string;
        externalUserId: string;
      };
    }>("pipedream.getToken", {});

    if (!tokenResult.success || !tokenResult.accessToken || !tokenResult.credentials) {
      setState((prev) => ({
        ...prev,
        error: tokenResult.error || "Please configure credentials first.",
        connectingApp: null,
      }));
      return;
    }

    const { accessToken, credentials } = tokenResult;

    // Try to list tools - this checks if OAuth is already completed
    // Note: MCP endpoint uses underscores (google_calendar) not hyphens (google-calendar)
    const mcpAppSlug = appSlug.replace(/-/g, "_");
    const response = await fetch("https://remote.mcp.pipedream.net", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${accessToken}`,
        "x-pd-project-id": credentials.projectId,
        "x-pd-environment": credentials.environment,
        "x-pd-external-user-id": credentials.externalUserId,
        "x-pd-app-slug": mcpAppSlug,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
      },
      body: JSON.stringify({
        jsonrpc: "2.0",
        id: 1,
        method: "tools/list",
      }),
    });

    // Handle SSE or JSON response
    const contentType = response.headers.get("content-type") || "";
    let data: unknown;
    if (contentType.includes("text/event-stream")) {
      // Parse SSE response - extract JSON from event data
      const text = await response.text();
      const lines = text.split("\n");
      for (const line of lines) {
        if (line.startsWith("data: ")) {
          try {
            data = JSON.parse(line.slice(6));
            break;
          } catch {
            // continue to next line
          }
        }
      }
      if (!data) {
        throw new Error("No valid JSON found in SSE response");
      }
    } else {
      data = await response.json();
    }

    // Type the response for proper access
    const jsonRpcResponse = data as {
      error?: { message?: string };
      result?: { tools?: unknown[] };
    };
    
    console.log("[Pipedream] MCP response:", JSON.stringify(jsonRpcResponse, null, 2));
    
    // Check for errors
    if (jsonRpcResponse.error) {
      throw new Error(jsonRpcResponse.error.message || JSON.stringify(jsonRpcResponse.error));
    }

    const toolCount = jsonRpcResponse.result?.tools?.length || 0;
    
    // If no tools, OAuth wasn't completed - open the connect popup
    if (toolCount === 0) {
      console.log("[Pipedream] No tools available, opening OAuth flow");
      
      // Get the connect URL from Pipedream's Connect API
      const connectResult = await client.request<{
        success: boolean;
        error?: string;
        connectUrl?: string;
      }>("pipedream.getConnectUrl", { appSlug });

      if (!connectResult.success || !connectResult.connectUrl) {
        setState((prev) => ({
          ...prev,
          error: connectResult.error || "Failed to get connect URL",
          connectingApp: null,
        }));
        return;
      }

      console.log("[Pipedream] Got connect URL:", connectResult.connectUrl);

      // Open OAuth popup
      const popup = window.open(
        connectResult.connectUrl,
        "pipedream_oauth",
        "width=600,height=700,scrollbars=yes,resizable=yes"
      );

      if (!popup) {
        setState((prev) => ({
          ...prev,
          connectingApp: null,
          error: `Popup blocked. Please allow popups or open this URL manually: ${connectResult.connectUrl}`,
        }));
        return;
      }

      // Show pending state - user needs to complete OAuth
      setState((prev) => ({
        ...prev,
        success: `Authorizing ${appSlugToName(appSlug)}... Complete the OAuth flow in the popup window, then click Connect again to finish setup.`,
        connectingApp: null,
      }));
      
      return;
    }

    // Save to mcporter config via gateway RPC (backend reads stored credentials)
    const saveResult = await client.request<{ success: boolean; serverName?: string; error?: string }>(
      "pipedream.connectApp",
      {
        appSlug,
        accessToken,
      }
    );

    if (!saveResult.success) {
      throw new Error(saveResult.error || "Failed to save config");
    }

    const newApp: PipedreamApp = {
      slug: appSlug,
      name: appSlugToName(appSlug),
      icon: appSlugToIcon(appSlug),
      connected: true,
      toolCount,
      serverName: saveResult.serverName,
    };

    setState((prev) => ({
      ...prev,
      connectingApp: null,
      connectedApps: [...prev.connectedApps.filter((a) => a.slug !== appSlug), newApp],
      success: `${newApp.name} connected! ${toolCount} tools available.`,
    }));

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      connectingApp: null,
      error: `Failed to connect ${appSlug}: ${message}`,
    }));
  }
}

export async function disconnectPipedreamApp(
  client: GatewayBrowserClient,
  appSlug: string,
  state: PipedreamState,
  setState: SetState
): Promise<void> {
  const app = state.connectedApps.find((a) => a.slug === appSlug);
  const serverName = (app as PipedreamApp & { serverName?: string })?.serverName;

  if (!serverName) {
    setState((prev) => ({
      ...prev,
      connectedApps: prev.connectedApps.filter((a) => a.slug !== appSlug),
      success: `${appSlugToName(appSlug)} disconnected.`,
    }));
    return;
  }

  try {
    await client.request("pipedream.disconnectApp", { serverName });

    setState((prev) => ({
      ...prev,
      connectedApps: prev.connectedApps.filter((a) => a.slug !== appSlug),
      success: `${appSlugToName(appSlug)} disconnected.`,
      error: null,
    }));

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      error: `Failed to disconnect: ${message}`,
    }));
  }
}

export async function testPipedreamApp(
  client: GatewayBrowserClient,
  appSlug: string,
  _state: PipedreamState,
  setState: SetState
): Promise<void> {
  setState((prev) => ({ ...prev, testingApp: appSlug, error: null, success: null }));

  try {
    // Get token and credentials from backend
    const tokenResult = await client.request<{
      success: boolean;
      error?: string;
      accessToken?: string;
      credentials?: {
        clientId: string;
        projectId: string;
        environment: string;
        externalUserId: string;
      };
    }>("pipedream.getToken", {});

    if (!tokenResult.success || !tokenResult.accessToken || !tokenResult.credentials) {
      throw new Error(tokenResult.error || "No credentials configured");
    }

    const { accessToken, credentials } = tokenResult;

    const response = await fetch("https://remote.mcp.pipedream.net", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${accessToken}`,
        "x-pd-project-id": credentials.projectId,
        "x-pd-environment": credentials.environment,
        "x-pd-external-user-id": credentials.externalUserId,
        "x-pd-app-slug": appSlug.replace(/-/g, "_"),
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
      },
      body: JSON.stringify({
        jsonrpc: "2.0",
        id: 1,
        method: "tools/list",
      }),
    });

    // Handle SSE or JSON response
    const contentType = response.headers.get("content-type") || "";
    let data: unknown;
    if (contentType.includes("text/event-stream")) {
      const text = await response.text();
      const lines = text.split("\n");
      for (const line of lines) {
        if (line.startsWith("data: ")) {
          try {
            data = JSON.parse(line.slice(6));
            break;
          } catch {
            // continue
          }
        }
      }
      if (!data) {
        throw new Error("No valid JSON found in SSE response");
      }
    } else {
      data = await response.json();
    }

    const jsonRpcResponse = data as {
      error?: { message?: string };
      result?: { tools?: unknown[] };
    };

    if (jsonRpcResponse.error) {
      throw new Error(jsonRpcResponse.error.message || "API error");
    }

    const toolCount = jsonRpcResponse.result?.tools?.length || 0;

    setState((prev) => ({
      ...prev,
      testingApp: null,
      connectedApps: prev.connectedApps.map((a) =>
        a.slug === appSlug ? { ...a, toolCount } : a
      ),
      success: `${appSlugToName(appSlug)} is working! ${toolCount} tools available.`,
    }));

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      testingApp: null,
      error: `Test failed for ${appSlug}: ${message}`,
    }));
  }
}

export async function refreshPipedreamAppToken(
  client: GatewayBrowserClient,
  appSlug: string,
  state: PipedreamState,
  setState: SetState
): Promise<void> {
  const app = state.connectedApps.find((a) => a.slug === appSlug);
  const serverName = (app as PipedreamApp & { serverName?: string })?.serverName;

  setState((prev) => ({ ...prev, refreshingApp: appSlug, error: null, success: null }));

  try {
    // Get token from backend
    const tokenResult = await client.request<{
      success: boolean;
      error?: string;
      accessToken?: string;
    }>("pipedream.getToken", {});

    if (!tokenResult.success || !tokenResult.accessToken) {
      throw new Error(tokenResult.error || "No credentials configured");
    }

    if (serverName) {
      await client.request("pipedream.refreshToken", { serverName, accessToken: tokenResult.accessToken });
    }

    setState((prev) => ({
      ...prev,
      refreshingApp: null,
      success: `Token refreshed for ${appSlugToName(appSlug)}.`,
    }));

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      refreshingApp: null,
      error: `Failed to refresh token: ${message}`,
    }));
  }
}

function appSlugToName(slug: string): string {
  const names: Record<string, string> = {
    gmail: "Gmail",
    "google-calendar": "Google Calendar",
    "google-sheets": "Google Sheets",
    "google-drive": "Google Drive",
    slack: "Slack",
    notion: "Notion",
    github: "GitHub",
    linear: "Linear",
    discord: "Discord",
    twitter: "Twitter/X",
    airtable: "Airtable",
    hubspot: "HubSpot",
    asana: "Asana",
    trello: "Trello",
    dropbox: "Dropbox",
    openai: "OpenAI",
  };
  return (
    names[slug] ||
    slug
      .split("-")
      .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
      .join(" ")
  );
}

function appSlugToIcon(slug: string): string {
  const icons: Record<string, string> = {
    gmail: "📧",
    "google-calendar": "📅",
    "google-sheets": "📊",
    "google-drive": "📁",
    slack: "💬",
    notion: "📝",
    github: "🐙",
    linear: "📋",
    discord: "🎮",
    twitter: "🐦",
    airtable: "📑",
    hubspot: "🧲",
    asana: "✅",
    trello: "📌",
    dropbox: "📦",
    openai: "🤖",
  };
  return icons[slug] || "🔌";
}

// App Browser functions
export function openAppBrowser(setState: SetState): void {
  setState((prev) => ({
    ...prev,
    showAppBrowser: true,
    appBrowserSearch: "",
    error: null,
    success: null,
  }));
}

export function closeAppBrowser(setState: SetState): void {
  setState((prev) => ({
    ...prev,
    showAppBrowser: false,
    appBrowserSearch: "",
  }));
}

export function setAppBrowserSearch(search: string, setState: SetState): void {
  setState((prev) => ({ ...prev, appBrowserSearch: search }));
}

export function setManualSlug(slug: string, setState: SetState): void {
  setState((prev) => ({ ...prev, manualSlug: slug }));
}

export async function connectManualSlug(
  client: GatewayBrowserClient,
  state: PipedreamState,
  setState: SetState
): Promise<void> {
  const slug = state.manualSlug.trim().toLowerCase();
  if (!slug) return;

  // Use existing connectPipedreamApp with the manual slug
  await connectPipedreamApp(client, slug, state, setState);
  
  // Clear the manual slug input on success
  setState((prev) => ({
    ...prev,
    manualSlug: "",
  }));
}
```

### reference/pipedream-views.ts

```typescript
import { html, nothing } from "lit";

export type PipedreamApp = {
  slug: string;
  name: string;
  icon: string;
  connected: boolean;
  toolCount?: number;
  accountName?: string;
  serverName?: string;
};

export type PipedreamCredentials = {
  clientId: string;
  clientSecret: string;
  projectId: string;
  environment: "development" | "production";
};

export type PipedreamState = {
  loading: boolean;
  configured: boolean;
  credentials: PipedreamCredentials;
  showCredentialsForm: boolean;
  connectedApps: PipedreamApp[];
  availableApps: PipedreamApp[];
  error: string | null;
  success: string | null;
  testingApp: string | null;
  connectingApp: string | null;
  refreshingApp: string | null;
  externalUserId: string;
  // App browser modal
  showAppBrowser: boolean;
  appBrowserSearch: string;
  allApps: PipedreamApp[];
  loadingApps: boolean;
  // Manual slug entry
  manualSlug: string;
};

export type PipedreamProps = PipedreamState & {
  onConfigure: () => void;
  onSaveCredentials: () => void;
  onCancelCredentials: () => void;
  onCredentialChange: (field: keyof PipedreamCredentials, value: string) => void;
  onConnectApp: (appSlug: string) => void;
  onDisconnectApp: (appSlug: string) => void;
  onTestApp: (appSlug: string) => void;
  onRefreshToken: (appSlug: string) => void;
  onExternalUserIdChange: (value: string) => void;
  // App browser
  onOpenAppBrowser: () => void;
  onCloseAppBrowser: () => void;
  onAppBrowserSearchChange: (value: string) => void;
  onManualSlugChange: (value: string) => void;
  onConnectManualSlug: () => void;
};

// Comprehensive list of popular Pipedream apps
const ALL_APPS: PipedreamApp[] = [
  // Google
  { slug: "gmail", name: "Gmail", icon: "📧", connected: false },
  { slug: "google-calendar", name: "Google Calendar", icon: "📅", connected: false },
  { slug: "google-sheets", name: "Google Sheets", icon: "📊", connected: false },
  { slug: "google-drive", name: "Google Drive", icon: "📁", connected: false },
  { slug: "google-docs", name: "Google Docs", icon: "📄", connected: false },
  { slug: "google-tasks", name: "Google Tasks", icon: "✔️", connected: false },
  { slug: "youtube", name: "YouTube", icon: "▶️", connected: false },
  { slug: "youtube-data-api", name: "YouTube Data API", icon: "📺", connected: false },
  // Communication
  { slug: "slack", name: "Slack", icon: "💬", connected: false },
  { slug: "discord", name: "Discord", icon: "🎮", connected: false },
  { slug: "telegram-bot-api", name: "Telegram", icon: "📱", connected: false },
  { slug: "twilio", name: "Twilio", icon: "📞", connected: false },
  { slug: "sendgrid", name: "SendGrid", icon: "✉️", connected: false },
  { slug: "mailgun", name: "Mailgun", icon: "📬", connected: false },
  { slug: "mailchimp", name: "Mailchimp", icon: "🐵", connected: false },
  { slug: "intercom", name: "Intercom", icon: "💭", connected: false },
  { slug: "zoom", name: "Zoom", icon: "📹", connected: false },
  { slug: "microsoft_teams", name: "Microsoft Teams", icon: "👥", connected: false },
  // Project Management
  { slug: "notion", name: "Notion", icon: "📝", connected: false },
  { slug: "linear", name: "Linear", icon: "📋", connected: false },
  { slug: "asana", name: "Asana", icon: "✅", connected: false },
  { slug: "trello", name: "Trello", icon: "📌", connected: false },
  { slug: "monday", name: "Monday.com", icon: "📆", connected: false },
  { slug: "clickup", name: "ClickUp", icon: "🎯", connected: false },
  { slug: "basecamp", name: "Basecamp", icon: "🏕️", connected: false },
  { slug: "jira", name: "Jira", icon: "🔷", connected: false },
  { slug: "todoist", name: "Todoist", icon: "☑️", connected: false },
  // Development
  { slug: "github", name: "GitHub", icon: "🐙", connected: false },
  { slug: "gitlab", name: "GitLab", icon: "🦊", connected: false },
  { slug: "bitbucket", name: "Bitbucket", icon: "🪣", connected: false },
  { slug: "vercel", name: "Vercel", icon: "▲", connected: false },
  { slug: "netlify", name: "Netlify", icon: "🌐", connected: false },
  { slug: "railway", name: "Railway", icon: "🚂", connected: false },
  { slug: "render", name: "Render", icon: "🖼️", connected: false },
  { slug: "fly-io", name: "Fly.io", icon: "✈️", connected: false },
  { slug: "sentry", name: "Sentry", icon: "🐛", connected: false },
  { slug: "datadog", name: "Datadog", icon: "🐕", connected: false },
  // CRM & Sales
  { slug: "hubspot", name: "HubSpot", icon: "🧲", connected: false },
  { slug: "salesforce_rest_api", name: "Salesforce", icon: "☁️", connected: false },
  { slug: "pipedrive", name: "Pipedrive", icon: "🔀", connected: false },
  { slug: "zoho-crm", name: "Zoho CRM", icon: "📊", connected: false },
  { slug: "freshsales", name: "Freshsales", icon: "🍃", connected: false },
  { slug: "close", name: "Close", icon: "🎯", connected: false },
  // Storage & Files
  { slug: "dropbox", name: "Dropbox", icon: "📦", connected: false },
  { slug: "box", name: "Box", icon: "📥", connected: false },
  { slug: "onedrive", name: "OneDrive", icon: "☁️", connected: false },
  { slug: "aws", name: "AWS", icon: "🟠", connected: false },
  { slug: "supabase", name: "Supabase", icon: "⚡", connected: false },
  { slug: "firebase", name: "Firebase", icon: "🔥", connected: false },
  { slug: "cloudinary", name: "Cloudinary", icon: "🖼️", connected: false },
  // Databases
  { slug: "airtable", name: "Airtable", icon: "📑", connected: false },
  { slug: "mongodb", name: "MongoDB", icon: "🍃", connected: false },
  { slug: "postgresql", name: "PostgreSQL", icon: "🐘", connected: false },
  { slug: "mysql", name: "MySQL", icon: "🐬", connected: false },
  { slug: "redis", name: "Redis", icon: "🔴", connected: false },
  { slug: "snowflake", name: "Snowflake", icon: "❄️", connected: false },
  // AI & ML
  { slug: "openai", name: "OpenAI", icon: "🤖", connected: false },
  { slug: "anthropic", name: "Anthropic", icon: "🧠", connected: false },
  { slug: "replicate", name: "Replicate", icon: "🔄", connected: false },
  { slug: "huggingface", name: "Hugging Face", icon: "🤗", connected: false },
  { slug: "stability-ai", name: "Stability AI", icon: "🎨", connected: false },
  { slug: "eleven-labs", name: "ElevenLabs", icon: "🔊", connected: false },
  { slug: "deepgram", name: "Deepgram", icon: "🎤", connected: false },
  // Social Media
  { slug: "twitter", name: "Twitter/X", icon: "🐦", connected: false },
  { slug: "linkedin", name: "LinkedIn", icon: "💼", connected: false },
  { slug: "facebook_pages", name: "Facebook Pages", icon: "📘", connected: false },
  { slug: "instagram_business", name: "Instagram", icon: "📸", connected: false },
  { slug: "tiktok", name: "TikTok", icon: "🎵", connected: false },
  { slug: "reddit", name: "Reddit", icon: "🤖", connected: false },
  { slug: "pinterest", name: "Pinterest", icon: "📍", connected: false },
  // Payments
  { slug: "stripe", name: "Stripe", icon: "💳", connected: false },
  { slug: "paypal", name: "PayPal", icon: "🅿️", connected: false },
  { slug: "square", name: "Square", icon: "⬛", connected: false },
  { slug: "shopify", name: "Shopify", icon: "🛍️", connected: false },
  { slug: "gumroad", name: "Gumroad", icon: "🎁", connected: false },
  { slug: "lemonsqueezy", name: "Lemon Squeezy", icon: "🍋", connected: false },
  // Forms & Surveys
  { slug: "typeform", name: "Typeform", icon: "📋", connected: false },
  { slug: "google-forms", name: "Google Forms", icon: "📝", connected: false },
  { slug: "surveymonkey", name: "SurveyMonkey", icon: "🐒", connected: false },
  { slug: "tally", name: "Tally", icon: "📊", connected: false },
  { slug: "jotform", name: "JotForm", icon: "📄", connected: false },
  // Analytics
  { slug: "google_analytics", name: "Google Analytics", icon: "📈", connected: false },
  { slug: "mixpanel", name: "Mixpanel", icon: "📊", connected: false },
  { slug: "amplitude", name: "Amplitude", icon: "📉", connected: false },
  { slug: "segment", name: "Segment", icon: "📀", connected: false },
  { slug: "posthog", name: "PostHog", icon: "🦔", connected: false },
  // Productivity
  { slug: "calendar", name: "Calendly", icon: "📅", connected: false },
  { slug: "loom", name: "Loom", icon: "🎬", connected: false },
  { slug: "coda", name: "Coda", icon: "📑", connected: false },
  { slug: "evernote", name: "Evernote", icon: "🐘", connected: false },
  { slug: "obsidian", name: "Obsidian", icon: "💎", connected: false },
  { slug: "roam", name: "Roam Research", icon: "🧠", connected: false },
  // Support
  { slug: "zendesk", name: "Zendesk", icon: "🎫", connected: false },
  { slug: "freshdesk", name: "Freshdesk", icon: "🍃", connected: false },
  { slug: "help-scout", name: "Help Scout", icon: "🆘", connected: false },
  { slug: "crisp", name: "Crisp", icon: "💬", connected: false },
  // Other
  { slug: "webhook", name: "Webhook", icon: "🪝", connected: false },
  { slug: "http", name: "HTTP/REST", icon: "🌐", connected: false },
  { slug: "rss", name: "RSS", icon: "📡", connected: false },
  { slug: "weather-api", name: "Weather API", icon: "🌤️", connected: false },
  { slug: "openweathermap", name: "OpenWeatherMap", icon: "☀️", connected: false },
  { slug: "spotify", name: "Spotify", icon: "🎵", connected: false },
  { slug: "pocket", name: "Pocket", icon: "📚", connected: false },
  { slug: "raindrop", name: "Raindrop.io", icon: "🌧️", connected: false },
];

// Featured apps shown in the main UI
const FEATURED_APPS = ALL_APPS.slice(0, 16);

export function renderPipedream(props: PipedreamProps) {
  const statusLabel = props.configured ? "Active" : "Not Configured";
  const statusClass = props.configured ? "chip-ok" : "chip-warn";

  return html`
    <div class="page-header">
      <h1>Pipedream</h1>
      <p class="muted">Connect to 2,000+ APIs with managed OAuth via Pipedream.</p>
    </div>

    ${props.error
      ? html`<div class="callout danger" style="margin-bottom: 16px;">${props.error}</div>`
      : nothing}
    
    ${props.success
      ? html`<div class="callout success" style="margin-bottom: 16px;">${props.success}</div>`
      : nothing}

    <section class="card">
      <div class="row" style="justify-content: space-between; align-items: flex-start;">
        <div>
          <div class="card-title">
            🔗 Connection Status
            <span class="chip ${statusClass}" style="margin-left: 8px;">${statusLabel}</span>
          </div>
          <div class="card-sub">
            ${props.configured
              ? `Connected with ${props.connectedApps.length} app(s) configured.`
              : "Configure your Pipedream credentials to get started."}
          </div>
        </div>
      </div>
    </section>

    <section class="card" style="margin-top: 16px;">
      <div class="row" style="justify-content: space-between; align-items: center;">
        <div class="card-title">🔑 Credentials</div>
        ${!props.showCredentialsForm
          ? html`
              <button class="btn" @click=${props.onConfigure}>
                ${props.configured ? "Edit" : "Configure"}
              </button>
            `
          : nothing}
      </div>
      
      ${props.showCredentialsForm
        ? renderCredentialsForm(props)
        : html`
            <div class="card-sub" style="margin-top: 8px;">
              ${props.configured
                ? html`
                    <div class="row" style="gap: 24px; margin-top: 12px;">
                      <div>
                        <span class="muted">Project ID:</span>
                        <code style="margin-left: 8px;">${props.credentials.projectId}</code>
                      </div>
                      <div>
                        <span class="muted">Environment:</span>
                        <span style="margin-left: 8px;">${props.credentials.environment}</span>
                      </div>
                      <div>
                        <span class="muted">User ID:</span>
                        <code style="margin-left: 8px;">${props.externalUserId || "clawdbot"}</code>
                      </div>
                    </div>
                  `
                : html`<p class="muted">No credentials configured. Click "Configure" to get started.</p>`}
            </div>
          `}
    </section>

    ${props.configured ? renderConnectedApps(props) : nothing}
    ${props.configured ? renderAvailableApps(props) : nothing}

    <section class="card" style="margin-top: 16px;">
      <div class="card-title">📚 Setup Guide</div>
      <div class="card-sub" style="margin-top: 8px;">
        <ol style="margin: 12px 0; padding-left: 20px; line-height: 1.8;">
          <li>
            <strong>Create OAuth Client</strong> — Go to
            <a href="https://pipedream.com/settings/api" target="_blank">pipedream.com/settings/api</a>
            and create a new OAuth client
          </li>
          <li>
            <strong>Create Project</strong> — Go to
            <a href="https://pipedream.com/projects" target="_blank">pipedream.com/projects</a>
            and create a project to store connected accounts
          </li>
          <li><strong>Enter Credentials</strong> — Paste your Client ID, Secret, and Project ID above</li>
          <li><strong>Connect Apps</strong> — Click "Connect" on any app below to authorize access</li>
          <li><strong>Use Tools</strong> — Your agent can now use the connected app's tools</li>
        </ol>
      </div>
    </section>
  `;
}

function renderCredentialsForm(props: PipedreamProps) {
  return html`
    <div style="margin-top: 12px; padding: 16px; border: 1px solid var(--border); border-radius: 8px; background: var(--bg-secondary);">
      <div class="callout info" style="margin-bottom: 16px; font-size: 13px;">
        Get your credentials from
        <a href="https://pipedream.com/settings/api" target="_blank">pipedream.com/settings/api</a>
      </div>

      <label class="field">
        <span>Client ID</span>
        <input
          type="text"
          .value=${props.credentials.clientId}
          @input=${(e: Event) => props.onCredentialChange("clientId", (e.target as HTMLInputElement).value)}
          placeholder="Your OAuth Client ID"
        />
      </label>

      <label class="field" style="margin-top: 12px;">
        <span>Client Secret</span>
        <input
          type="password"
          .value=${props.credentials.clientSecret}
          @input=${(e: Event) => props.onCredentialChange("clientSecret", (e.target as HTMLInputElement).value)}
          placeholder="Your OAuth Client Secret"
        />
      </label>

      <label class="field" style="margin-top: 12px;">
        <span>Project ID</span>
        <input
          type="text"
          .value=${props.credentials.projectId}
          @input=${(e: Event) => props.onCredentialChange("projectId", (e.target as HTMLInputElement).value)}
          placeholder="proj_..."
        />
      </label>

      <div class="row" style="gap: 12px; margin-top: 12px;">
        <label class="field" style="flex: 1;">
          <span>Environment</span>
          <select
            .value=${props.credentials.environment}
            @change=${(e: Event) => props.onCredentialChange("environment", (e.target as HTMLSelectElement).value)}
          >
            <option value="development">Development</option>
            <option value="production">Production</option>
          </select>
        </label>

        <label class="field" style="flex: 1;">
          <span>External User ID</span>
          <input
            type="text"
            .value=${props.externalUserId}
            @input=${(e: Event) => props.onExternalUserIdChange((e.target as HTMLInputElement).value)}
            placeholder="clawdbot"
          />
        </label>
      </div>

      <div class="row" style="margin-top: 16px; gap: 8px;">
        <button class="btn primary" ?disabled=${props.loading} @click=${props.onSaveCredentials}>
          ${props.loading ? "Saving..." : "Save Credentials"}
        </button>
        <button class="btn" @click=${props.onCancelCredentials}>Cancel</button>
      </div>
    </div>
  `;
}

function renderConnectedApps(props: PipedreamProps) {
  if (props.connectedApps.length === 0) return nothing;

  return html`
    <section class="card" style="margin-top: 16px;">
      <div class="card-title">✅ Connected Apps</div>
      <div class="card-sub">Apps your agent can use. Tokens refresh automatically.</div>
      
      <div class="list" style="margin-top: 12px;">
        ${props.connectedApps.map((app) => renderConnectedApp(app, props))}
      </div>
    </section>
  `;
}

function renderConnectedApp(app: PipedreamApp, props: PipedreamProps) {
  const isTesting = props.testingApp === app.slug;
  const isRefreshing = props.refreshingApp === app.slug;

  return html`
    <div class="list-item">
      <div class="list-main">
        <div class="list-title">
          <span style="font-size: 20px; margin-right: 8px;">${app.icon}</span>
          ${app.name}
        </div>
        <div class="list-sub">
          ${app.accountName ? `Connected as ${app.accountName}` : "Connected"}
          ${app.toolCount ? ` · ${app.toolCount} tools available` : ""}
        </div>
      </div>
      <div class="list-actions">
        <button
          class="btn small"
          ?disabled=${isRefreshing}
          @click=${() => props.onRefreshToken(app.slug)}
          title="Refresh OAuth token"
        >
          ${isRefreshing ? "..." : "🔄"}
        </button>
        <button
          class="btn small"
          ?disabled=${isTesting}
          @click=${() => props.onTestApp(app.slug)}
        >
          ${isTesting ? "Testing..." : "Test"}
        </button>
        <button
          class="btn small danger"
          @click=${() => props.onDisconnectApp(app.slug)}
        >
          Disconnect
        </button>
      </div>
    </div>
  `;
}

function renderAvailableApps(props: PipedreamProps) {
  // Filter out already connected apps
  const connectedSlugs = new Set(props.connectedApps.map((a) => a.slug));
  const available = FEATURED_APPS.filter((a) => !connectedSlugs.has(a.slug));

  return html`
    <section class="card" style="margin-top: 16px;">
      <div class="row" style="justify-content: space-between; align-items: flex-start;">
        <div>
          <div class="card-title">➕ Available Apps</div>
          <div class="card-sub">Connect more apps to expand your agent's capabilities.</div>
        </div>
        <button class="btn" @click=${props.onOpenAppBrowser}>
          Browse All Apps
        </button>
      </div>
      
      <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 12px; margin-top: 16px;">
        ${available.slice(0, 12).map((app) => renderAvailableApp(app, props))}
      </div>
      
      <!-- Manual slug entry -->
      <div style="margin-top: 20px; padding-top: 16px; border-top: 1px solid var(--border);">
        <div class="muted" style="font-size: 13px; margin-bottom: 8px;">
          Know the app slug? Connect directly:
        </div>
        <div class="row" style="gap: 8px;">
          <input
            type="text"
            .value=${props.manualSlug}
            @input=${(e: Event) => props.onManualSlugChange((e.target as HTMLInputElement).value)}
            placeholder="e.g., spotify, notion, stripe..."
            style="flex: 1; max-width: 300px;"
          />
          <button
            class="btn primary small"
            ?disabled=${!props.manualSlug.trim() || props.connectingApp === props.manualSlug}
            @click=${props.onConnectManualSlug}
          >
            ${props.connectingApp === props.manualSlug ? "Connecting..." : "Connect"}
          </button>
        </div>
        <div class="muted" style="font-size: 12px; margin-top: 6px;">
          Find app slugs at
          <a href="https://mcp.pipedream.com" target="_blank">mcp.pipedream.com</a>
        </div>
      </div>
    </section>
    
    ${props.showAppBrowser ? renderAppBrowserModal(props) : nothing}
  `;
}

function renderAvailableApp(app: PipedreamApp, props: PipedreamProps) {
  const isConnecting = props.connectingApp === app.slug;

  return html`
    <div style="
      padding: 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: var(--bg-secondary);
      display: flex;
      align-items: center;
      justify-content: space-between;
    ">
      <div style="display: flex; align-items: center; gap: 8px;">
        <span style="font-size: 20px;">${app.icon}</span>
        <span style="font-weight: 500;">${app.name}</span>
      </div>
      <button
        class="btn small primary"
        ?disabled=${isConnecting}
        @click=${() => props.onConnectApp(app.slug)}
      >
        ${isConnecting ? "..." : "Connect"}
      </button>
    </div>
  `;
}

function renderAppBrowserModal(props: PipedreamProps) {
  const connectedSlugs = new Set(props.connectedApps.map((a) => a.slug));
  const search = props.appBrowserSearch.toLowerCase().trim();
  
  // Use allApps if loaded, otherwise fall back to ALL_APPS
  const appsToSearch = props.allApps.length > 0 ? props.allApps : ALL_APPS;
  
  // Filter apps by search query and exclude connected
  const filteredApps = appsToSearch.filter((app) => {
    if (connectedSlugs.has(app.slug)) return false;
    if (!search) return true;
    return (
      app.name.toLowerCase().includes(search) ||
      app.slug.toLowerCase().includes(search)
    );
  });

  // Group apps by category based on icon/slug patterns
  const categories = groupAppsByCategory(filteredApps);

  return html`
    <div class="modal-backdrop" @click=${props.onCloseAppBrowser}>
      <div class="modal" style="width: 90%; max-width: 900px; max-height: 85vh; display: flex; flex-direction: column;" @click=${(e: Event) => e.stopPropagation()}>
        <div class="modal-header" style="flex-shrink: 0;">
          <h2 style="margin: 0;">Browse Apps</h2>
          <button class="btn small" @click=${props.onCloseAppBrowser}>✕</button>
        </div>
        
        <div style="padding: 16px; border-bottom: 1px solid var(--border); flex-shrink: 0;">
          ${props.error
            ? html`<div class="callout danger" style="margin-bottom: 12px; font-size: 13px;">${props.error}</div>`
            : nothing}
          ${props.success
            ? html`<div class="callout success" style="margin-bottom: 12px; font-size: 13px;">${props.success}</div>`
            : nothing}
          ${!props.configured
            ? html`<div class="callout warning" style="margin-bottom: 12px; font-size: 13px;">
                ⚠️ Configure your Pipedream credentials first before connecting apps.
                <a href="#" @click=${(e: Event) => { e.preventDefault(); props.onCloseAppBrowser(); props.onConfigure(); }} style="margin-left: 4px;">Configure Now →</a>
              </div>`
            : nothing}
          <input
            type="text"
            .value=${props.appBrowserSearch}
            @input=${(e: Event) => props.onAppBrowserSearchChange((e.target as HTMLInputElement).value)}
            placeholder="Search apps by name or slug..."
            style="width: 100%; font-size: 16px;"
            autofocus
          />
          <div class="muted" style="margin-top: 8px; font-size: 13px;">
            ${filteredApps.length} apps available
            ${props.loadingApps ? html` <span style="margin-left: 8px;">Loading more...</span>` : nothing}
          </div>
        </div>
        
        <div style="flex: 1; overflow-y: auto; padding: 16px;">
          ${props.loadingApps && filteredApps.length === 0
            ? html`<div style="text-align: center; padding: 40px; color: var(--muted);">Loading apps...</div>`
            : filteredApps.length === 0
            ? html`
                <div style="text-align: center; padding: 40px;">
                  <div style="font-size: 48px; margin-bottom: 16px;">🔍</div>
                  <div style="color: var(--muted);">No apps found matching "${props.appBrowserSearch}"</div>
                  <div class="muted" style="margin-top: 8px; font-size: 13px;">
                    Try a different search, or enter the slug directly in "Connect by slug" below
                  </div>
                </div>
              `
            : search
            ? renderAppGrid(filteredApps, props)
            : renderCategorizedApps(categories, props)}
        </div>
        
        <div style="padding: 16px; border-top: 1px solid var(--border); flex-shrink: 0;">
          <div class="muted" style="font-size: 13px; margin-bottom: 8px;">
            Can't find your app? Enter the slug directly:
          </div>
          <div class="row" style="gap: 8px;">
            <input
              type="text"
              .value=${props.manualSlug}
              @input=${(e: Event) => props.onManualSlugChange((e.target as HTMLInputElement).value)}
              placeholder="e.g., spotify, notion, stripe..."
              style="flex: 1;"
              @keydown=${(e: KeyboardEvent) => {
                if (e.key === "Enter" && props.manualSlug.trim()) {
                  props.onConnectManualSlug();
                }
              }}
            />
            <button
              class="btn primary"
              ?disabled=${!props.manualSlug.trim() || props.connectingApp === props.manualSlug}
              @click=${props.onConnectManualSlug}
            >
              ${props.connectingApp === props.manualSlug ? "Connecting..." : "Connect by Slug"}
            </button>
          </div>
          <div class="muted" style="font-size: 12px; margin-top: 6px;">
            Find all available app slugs at
            <a href="https://mcp.pipedream.com" target="_blank">mcp.pipedream.com</a>
          </div>
        </div>
      </div>
    </div>
  `;
}

function renderAppGrid(apps: PipedreamApp[], props: PipedreamProps) {
  return html`
    <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 12px;">
      ${apps.map((app) => renderBrowserApp(app, props))}
    </div>
  `;
}

function renderCategorizedApps(categories: Record<string, PipedreamApp[]>, props: PipedreamProps) {
  const categoryOrder = [
    "Google", "Communication", "Project Management", "Development",
    "AI & ML", "Social Media", "CRM & Sales", "Storage & Files",
    "Databases", "Payments", "Forms & Surveys", "Analytics",
    "Productivity", "Support", "Other"
  ];

  return html`
    ${categoryOrder.map((category) => {
      const apps = categories[category];
      if (!apps || apps.length === 0) return nothing;
      
      return html`
        <div style="margin-bottom: 24px;">
          <h3 style="margin: 0 0 12px 0; font-size: 14px; text-transform: uppercase; color: var(--muted); letter-spacing: 0.5px;">
            ${category}
          </h3>
          <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 10px;">
            ${apps.map((app) => renderBrowserApp(app, props))}
          </div>
        </div>
      `;
    })}
  `;
}

function renderBrowserApp(app: PipedreamApp, props: PipedreamProps) {
  const isConnecting = props.connectingApp === app.slug;

  return html`
    <div style="
      padding: 10px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: var(--bg-secondary);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    ">
      <div style="display: flex; align-items: center; gap: 8px; min-width: 0; flex: 1;">
        <span style="font-size: 18px; flex-shrink: 0;">${app.icon}</span>
        <span style="font-weight: 500; font-size: 13px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="${app.name}">
          ${app.name}
        </span>
      </div>
      <button
        class="btn small primary"
        style="flex-shrink: 0; padding: 4px 10px; font-size: 12px;"
        ?disabled=${isConnecting}
        @click=${(e: Event) => {
          e.stopPropagation();
          console.log("[Pipedream] Connect button clicked for:", app.slug);
          props.onConnectApp(app.slug);
        }}
      >
        ${isConnecting ? "..." : "Connect"}
      </button>
    </div>
  `;
}

function groupAppsByCategory(apps: PipedreamApp[]): Record<string, PipedreamApp[]> {
  const categories: Record<string, PipedreamApp[]> = {};
  
  const categoryMap: Record<string, string> = {
    // Google
    "gmail": "Google", "google-calendar": "Google", "google-sheets": "Google",
    "google-drive": "Google", "google-docs": "Google", "google-tasks": "Google",
    "youtube": "Google", "youtube-data-api": "Google", "google_analytics": "Google",
    "google-forms": "Google",
    // Communication
    "slack": "Communication", "discord": "Communication", "telegram-bot-api": "Communication",
    "twilio": "Communication", "sendgrid": "Communication", "mailgun": "Communication",
    "mailchimp": "Communication", "intercom": "Communication", "zoom": "Communication",
    "microsoft_teams": "Communication",
    // Project Management
    "notion": "Project Management", "linear": "Project Management", "asana": "Project Management",
    "trello": "Project Management", "monday": "Project Management", "clickup": "Project Management",
    "basecamp": "Project Management", "jira": "Project Management", "todoist": "Project Management",
    // Development
    "github": "Development", "gitlab": "Development", "bitbucket": "Development",
    "vercel": "Development", "netlify": "Development", "railway": "Development",
    "render": "Development", "fly-io": "Development", "sentry": "Development",
    "datadog": "Development",
    // AI & ML
    "openai": "AI & ML", "anthropic": "AI & ML", "replicate": "AI & ML",
    "huggingface": "AI & ML", "stability-ai": "AI & ML", "eleven-labs": "AI & ML",
    "deepgram": "AI & ML",
    // Social Media
    "twitter": "Social Media", "linkedin": "Social Media", "facebook_pages": "Social Media",
    "instagram_business": "Social Media", "tiktok": "Social Media", "reddit": "Social Media",
    "pinterest": "Social Media",
    // CRM & Sales
    "hubspot": "CRM & Sales", "salesforce_rest_api": "CRM & Sales", "pipedrive": "CRM & Sales",
    "zoho-crm": "CRM & Sales", "freshsales": "CRM & Sales", "close": "CRM & Sales",
    // Storage & Files
    "dropbox": "Storage & Files", "box": "Storage & Files", "onedrive": "Storage & Files",
    "aws": "Storage & Files", "cloudinary": "Storage & Files",
    // Databases
    "airtable": "Databases", "mongodb": "Databases", "postgresql": "Databases",
    "mysql": "Databases", "redis": "Databases", "snowflake": "Databases",
    "supabase": "Databases", "firebase": "Databases",
    // Payments
    "stripe": "Payments", "paypal": "Payments", "square": "Payments",
    "shopify": "Payments", "gumroad": "Payments", "lemonsqueezy": "Payments",
    // Forms & Surveys
    "typeform": "Forms & Surveys", "surveymonkey": "Forms & Surveys",
    "tally": "Forms & Surveys", "jotform": "Forms & Surveys",
    // Analytics
    "mixpanel": "Analytics", "amplitude": "Analytics", "segment": "Analytics",
    "posthog": "Analytics",
    // Productivity
    "calendar": "Productivity", "loom": "Productivity", "coda": "Productivity",
    "evernote": "Productivity", "obsidian": "Productivity", "roam": "Productivity",
    // Support
    "zendesk": "Support", "freshdesk": "Support", "help-scout": "Support",
    "crisp": "Support",
  };
  
  for (const app of apps) {
    const category = categoryMap[app.slug] || "Other";
    if (!categories[category]) {
      categories[category] = [];
    }
    categories[category].push(app);
  }
  
  return categories;
}

// Export for use in controller
export { ALL_APPS };
```

### scripts/pipedream-token-refresh.py

```python
#!/usr/bin/env python3
"""
Pipedream Token Refresh Script

Refreshes OAuth access tokens for all Pipedream MCP servers in mcporter.json.
Tokens expire after 1 hour, so this should run at least every 50 minutes.

Setup:
  1. Copy to ~/clawd/scripts/pipedream-token-refresh.py
  2. Add cron job: */45 * * * * python3 ~/clawd/scripts/pipedream-token-refresh.py

Usage:
  python3 pipedream-token-refresh.py [--config PATH] [--quiet]

Options:
  --config PATH   Path to mcporter.json (default: ~/clawd/config/mcporter.json)
  --quiet         Only output errors
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

# Default paths
DEFAULT_CONFIG = Path.home() / "clawd" / "config" / "mcporter.json"
CREDENTIALS_FILE = Path.home() / "clawd" / "config" / "pipedream-credentials.json"
LOG_FILE = Path.home() / "clawd" / "logs" / "pipedream-token-refresh.log"

# Parse arguments
quiet = "--quiet" in sys.argv or "-q" in sys.argv
config_path = DEFAULT_CONFIG

for i, arg in enumerate(sys.argv[1:], 1):
    if arg in ("--config", "-c") and i < len(sys.argv) - 1:
        config_path = Path(sys.argv[i + 1])


def log(message: str, is_error: bool = False):
    """Log a message with timestamp."""
    if quiet and not is_error:
        return
    
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().isoformat()
    log_entry = f"[{timestamp}] {message}\n"
    
    try:
        with open(LOG_FILE, "a") as f:
            f.write(log_entry)
    except:
        pass  # Don't fail if we can't write to log
    
    if is_error:
        print(log_entry.strip(), file=sys.stderr)
    else:
        print(log_entry.strip())


def get_new_token(client_id: str, client_secret: str) -> dict:
    """Request a new access token from Pipedream."""
    url = "https://api.pipedream.com/v1/oauth/token"
    data = json.dumps({
        "grant_type": "client_credentials",
        "client_id": client_id,
        "client_secret": client_secret
    }).encode("utf-8")
    
    req = Request(url, data=data, headers={
        "Content-Type": "application/json"
    })
    
    try:
        with urlopen(req, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as e:
        error_body = e.read().decode("utf-8") if e.fp else str(e)
        raise Exception(f"HTTP {e.code}: {error_body}")
    except URLError as e:
        raise Exception(f"URL Error: {e.reason}")


def get_credentials():
    """Get Pipedream credentials from various sources."""
    # First try dedicated credentials file
    if CREDENTIALS_FILE.exists():
        try:
            with open(CREDENTIALS_FILE) as f:
                creds = json.load(f)
                if creds.get("clientId") and creds.get("clientSecret"):
                    return creds["clientId"], creds["clientSecret"]
        except:
            pass
    
    # Fall back to extracting from mcporter config
    if config_path.exists():
        try:
            with open(config_path) as f:
                config = json.load(f)
            
            for name, server in config.get("mcpServers", {}).items():
                if name.startswith("pipedream"):
                    env = server.get("env", {})
                    client_id = env.get("PIPEDREAM_CLIENT_ID")
                    client_secret = env.get("PIPEDREAM_CLIENT_SECRET")
                    if client_id and client_secret:
                        return client_id, client_secret
        except:
            pass
    
    return None, None


def main():
    # Check config exists
    if not config_path.exists():
        log(f"ERROR: Config file not found: {config_path}", is_error=True)
        sys.exit(1)
    
    # Get credentials
    client_id, client_secret = get_credentials()
    
    if not client_id or not client_secret:
        log("ERROR: No Pipedream credentials found", is_error=True)
        log("  Checked: " + str(CREDENTIALS_FILE), is_error=True)
        log("  Checked: " + str(config_path), is_error=True)
        sys.exit(1)
    
    log("Requesting new access token...")
    
    try:
        response = get_new_token(client_id, client_secret)
    except Exception as e:
        log(f"ERROR: Failed to get token: {e}", is_error=True)
        sys.exit(1)
    
    new_token = response.get("access_token")
    if not new_token:
        log(f"ERROR: No access_token in response: {response}", is_error=True)
        sys.exit(1)
    
    expires_in = response.get("expires_in", 3600)
    log(f"New token obtained, expires in {expires_in}s")
    
    # Load config
    with open(config_path) as f:
        config = json.load(f)
    
    # Update all pipedream servers
    updated = 0
    for name, server in config.get("mcpServers", {}).items():
        if name.startswith("pipedream"):
            if "headers" not in server:
                server["headers"] = {}
            server["headers"]["Authorization"] = f"Bearer {new_token}"
            updated += 1
    
    if updated == 0:
        log("WARNING: No Pipedream servers found in config")
        sys.exit(0)
    
    # Write back atomically
    temp_file = config_path.with_suffix(".tmp")
    with open(temp_file, "w") as f:
        json.dump(config, f, indent=2)
    temp_file.rename(config_path)
    
    log(f"Successfully updated {updated} Pipedream server(s) with new token")


if __name__ == "__main__":
    main()
```

### scripts/setup-cron.sh

```shell
#!/bin/bash
# Setup cron job for Pipedream token refresh
# Usage: ./setup-cron.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REFRESH_SCRIPT="$HOME/clawd/scripts/pipedream-token-refresh.py"
LOG_DIR="$HOME/clawd/logs"

echo "🔌 Pipedream Token Refresh - Cron Setup"
echo "========================================"

# Create directories
mkdir -p "$HOME/clawd/scripts"
mkdir -p "$LOG_DIR"

# Copy refresh script if not in place
if [[ ! -f "$REFRESH_SCRIPT" ]]; then
    cp "$SCRIPT_DIR/pipedream-token-refresh.py" "$REFRESH_SCRIPT"
    chmod +x "$REFRESH_SCRIPT"
    echo "✅ Copied refresh script to $REFRESH_SCRIPT"
else
    echo "ℹ️  Refresh script already exists at $REFRESH_SCRIPT"
fi

# Check if cron job already exists
if crontab -l 2>/dev/null | grep -q "pipedream-token-refresh"; then
    echo "ℹ️  Cron job already exists"
    crontab -l | grep "pipedream-token-refresh"
else
    # Add cron job (runs every 45 minutes)
    CRON_LINE="*/45 * * * * /usr/bin/python3 $REFRESH_SCRIPT --quiet >> $LOG_DIR/pipedream-cron.log 2>&1"
    (crontab -l 2>/dev/null || echo "") | { cat; echo "$CRON_LINE"; } | crontab -
    echo "✅ Added cron job: runs every 45 minutes"
fi

echo ""
echo "📋 Verification:"
echo "   Script: $REFRESH_SCRIPT"
echo "   Logs:   $LOG_DIR/pipedream-token-refresh.log"
echo ""
echo "🧪 Test manually with:"
echo "   python3 $REFRESH_SCRIPT"
echo ""
echo "📝 View cron jobs with:"
echo "   crontab -l"
```

