---
name: maton
description: Connect to SaaS tools via Maton AI. Includes full UI integration for Clawdbot Gateway dashboard. Use when setting up Maton integration, connecting apps (Gmail, Slack, Notion, HubSpot, etc.), or managing OAuth connections.
metadata: {"clawdbot":{"emoji":"🔗","requires":{"clawdbot":">=2026.1.0"},"category":"integrations"}}
---

# Maton AI

Connect your AI agent to SaaS tools via Maton's OAuth connection management. This skill provides:

- **Full UI Dashboard** — Configure API key, view connections, initiate OAuth flows
- **Multi-App Support** — Gmail, Slack, Notion, HubSpot, Jira, Google Workspace, and more
- **Connection Management** — Create, monitor, and delete app connections
- **API Keys Integration** — Maton API key appears in the API Keys tab for easy configuration

## Overview

Maton provides a unified API for connecting to SaaS tools via OAuth. Once connected, you can interact with these tools through Maton's AI capabilities or directly via their API.

## Prerequisites

1. **Maton Account** — Sign up at [maton.ai](https://maton.ai)
2. **API Key** — Get your API key from the Maton dashboard
3. **Clawdbot Gateway** — v2026.1.0 or later with UI enabled

## Quick Start

### Step 1: Get Your API Key

1. Go to [maton.ai](https://maton.ai) and sign in
2. Navigate to Settings → API Keys
3. Create or copy your API key

### Step 2: Configure in Clawdbot UI

**Option A: Via API Keys tab**
1. Open Clawdbot Dashboard → **Settings** → **API Keys**
2. Find "Maton" in the Environment Keys section
3. Enter your API key and click Save

**Option B: Via Maton tab**
1. Open Clawdbot Dashboard → **Tools** → **Maton**
2. Click **Configure**
3. Paste your API key
4. Click **Save**

### Step 3: Connect Apps

1. Go to **Tools** → **Maton**
2. Click **Connect App** and select an app (e.g., Gmail, Slack)
3. Complete the OAuth flow in the popup window
4. Once status shows **ACTIVE**, the connection is ready

## Supported Apps

Maton supports 50+ SaaS applications including:

| Category | Apps |
|----------|------|
| **Google Workspace** | Gmail, Calendar, Docs, Sheets, Drive, Slides, Ads, Analytics |
| **Productivity** | Notion, Airtable, Jira, Calendly |
| **Communication** | Slack, Outlook |
| **CRM** | HubSpot, Apollo |
| **Media** | YouTube |

## API Reference

### Base URL
```
https://ctrl.maton.ai
```

### Authentication
All requests require a Bearer token:
```bash
curl https://ctrl.maton.ai/connections \
  -H "Authorization: Bearer YOUR_API_KEY"
```

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/connections` | List all connections |
| POST | `/connections` | Create new connection |
| GET | `/connections/{id}` | Get connection details |
| DELETE | `/connections/{id}` | Delete connection |

### Connection Status

| Status | Description |
|--------|-------------|
| `PENDING` | OAuth flow not completed; `url` contains OAuth link |
| `ACTIVE` | Connection established and ready to use |
| `FAILED` | Connection failed; reconnection required |

## Architecture

### Configuration Storage

The Maton API key is stored in the main Clawdbot config file:

```json
{
  "env": {
    "MATON_API_KEY": "your-api-key-here"
  }
}
```

This integrates with the API Keys tab for centralized key management.

### Backend RPC Methods

| Method | Purpose |
|--------|---------|
| `maton.status` | Get API key status and connection count |
| `maton.save` | Validate and store API key |
| `maton.test` | Test the API key |
| `maton.disconnect` | Remove API key |
| `maton.connections` | List all connections |
| `maton.connect` | Create a new connection (returns OAuth URL) |
| `maton.delete` | Delete a connection |
| `maton.apps` | List supported apps |

### UI Components

| File | Purpose |
|------|---------|
| `maton-backend.ts` | Gateway RPC handlers |
| `maton-controller.ts` | UI state management |
| `maton-views.ts` | Lit HTML templates |

## Installation

See `reference/README.md` for detailed integration instructions.

### Quick Integration

1. Copy backend handler to `src/gateway/server-methods/maton.ts`
2. Copy UI files to `ui/src/ui/views/` and `ui/src/ui/controllers/`
3. Add "maton" tab to navigation
4. Add `MATON_API_KEY` to API keys discovery
5. Rebuild and restart

## UI Features

### Maton Tab (Tools → Maton)
- Connection status with active/pending counts
- API key configuration form
- Connected apps list with status badges
- App picker modal for new connections
- One-click OAuth flow initiation

### API Keys Tab Integration
- Shows "Maton" in Environment Keys section
- Direct input field for API key
- Save/Clear functionality

## Security

| Aspect | Implementation |
|--------|----------------|
| **Key Storage** | Main config file (`~/.clawdbot/clawdbot.json`) |
| **Key Access** | Never exposed to AI agent |
| **OAuth Tokens** | Managed by Maton (automatic refresh) |

**Best practices:**
- Rotate API keys periodically
- Review connected apps regularly
- Disconnect unused connections

## Troubleshooting

### "Unauthorized" error
- Verify your API key is correct
- Check that the key hasn't been revoked
- Regenerate in Maton dashboard if needed

### Connection stuck in PENDING
- OAuth flow wasn't completed
- Try the OAuth URL again
- Delete and recreate if URL expired

### Connection shows FAILED
- OAuth token may have expired
- Delete the connection and create new one

### Maton not in API Keys tab
- Ensure you're on Clawdbot v2026.1.0+
- Refresh the page after gateway restart

## Reference Files

- `reference/maton-backend.ts` — Gateway RPC handlers
- `reference/maton-controller.ts` — UI controller logic  
- `reference/maton-views.ts` — UI rendering (Lit)
- `reference/README.md` — Installation guide

## Support

- **Maton**: [maton.ai](https://maton.ai)
- **ClawdHub**: [clawdhub.com/skills/maton](https://clawdhub.com/skills/maton)
- **Discord**: [discord.com/invite/clawd](https://discord.com/invite/clawd)

## [Additional Markdown]

### reference/README.md

# Maton Reference Implementation

This folder contains reference implementations for integrating Maton into Clawdbot Gateway and UI.

## Files

| File | Purpose |
|------|---------|
| `maton-backend.ts` | Gateway RPC handlers for Maton API |
| `maton-controller.ts` | UI state management and async operations |
| `maton-views.ts` | Lit HTML templates for the Maton UI page |

## Installation

### 1. Backend Integration

Copy `maton-backend.ts` to `src/gateway/server-methods/maton.ts`.

Add to `src/gateway/server-methods.ts`:

```typescript
import { matonHandlers } from "./server-methods/maton.js";

export const coreGatewayHandlers: GatewayRequestHandlers = {
  // ...existing handlers...
  ...matonHandlers,
};
```

### 2. UI Integration

Copy files to the UI:

```bash
cp maton-views.ts      /path/to/clawdbot/ui/src/ui/views/maton.ts
cp maton-controller.ts /path/to/clawdbot/ui/src/ui/controllers/maton.ts
```

### 3. Navigation

Update `ui/src/ui/navigation.ts`:

```typescript
// Add to TAB_GROUPS (Tools section):
{ label: "Tools", tabs: ["pipedream", "zapier", "maton", "1password"] },

// Add to Tab type:
| "maton"

// Add to TAB_PATHS:
maton: "/maton",

// Add to iconForTab:
case "maton":
  return "link";

// Add to titleForTab:
case "maton":
  return "Maton";

// Add to subtitleForTab:
case "maton":
  return "Connect to SaaS tools via Maton AI.";
```

### 4. View State

Add to `ui/src/ui/app-view-state.ts`:

```typescript
// Maton state
matonLoading?: boolean;
matonConfigured?: boolean;
matonApiKey?: string;
matonShowForm?: boolean;
matonConnectionCount?: number;
matonError?: string | null;
matonSuccess?: string | null;
matonTesting?: boolean;
matonConnections?: Array<{
  connection_id: string;
  status: "ACTIVE" | "PENDING" | "FAILED";
  creation_time: string;
  last_updated_time: string;
  url: string | null;
  app: string;
  metadata: Record<string, unknown>;
}>;
matonApps?: Array<{ id: string; name: string }>;
matonConnectingApp?: string | null;
matonDeletingConnection?: string | null;
matonShowAppPicker?: boolean;
```

### 5. App Render

Add imports to `ui/src/ui/app-render.ts`:

```typescript
import { renderMaton } from "./views/maton";
import {
  loadMatonState,
  saveMatonApiKey,
  testMaton,
  disconnectMaton,
  loadMatonConnections,
  connectMatonApp,
  deleteMatonConnection,
  loadMatonApps,
} from "./controllers/maton";
```

Add helper functions:

```typescript
function getMatonState(state: AppViewState) {
  return {
    loading: state.matonLoading ?? false,
    configured: state.matonConfigured ?? false,
    apiKey: state.matonApiKey ?? "",
    showForm: state.matonShowForm ?? false,
    connectionCount: state.matonConnectionCount ?? 0,
    error: state.matonError ?? null,
    success: state.matonSuccess ?? null,
    testing: state.matonTesting ?? false,
    connections: state.matonConnections ?? [],
    apps: state.matonApps ?? [],
    connectingApp: state.matonConnectingApp ?? null,
    deletingConnection: state.matonDeletingConnection ?? null,
    showAppPicker: state.matonShowAppPicker ?? false,
  };
}

function applyMatonResult(state: AppViewState, result: ReturnType<typeof getMatonState>) {
  Object.assign(state, {
    matonLoading: result.loading,
    matonConfigured: result.configured,
    matonApiKey: result.apiKey,
    matonShowForm: result.showForm,
    matonConnectionCount: result.connectionCount,
    matonError: result.error,
    matonSuccess: result.success,
    matonTesting: result.testing,
    matonConnections: result.connections,
    matonApps: result.apps,
    matonConnectingApp: result.connectingApp,
    matonDeletingConnection: result.deletingConnection,
    matonShowAppPicker: result.showAppPicker,
  });
}
```

Add tab rendering in `renderApp()` (between zapier and 1password). Include handler for `onShowAppPicker` that loads apps:

```typescript
onShowAppPicker: () => {
  state.matonShowAppPicker = true;
  // Load apps if not already loaded
  if (!state.matonApps || state.matonApps.length === 0) {
    loadMatonApps(state.client!, (fn) => {
      const result = fn(getMatonState(state));
      applyMatonResult(state, result);
    });
  }
},
```

### 6. App Settings (Tab Loading) — IMPORTANT

Update `ui/src/ui/app-settings.ts` to load Maton state when the tab is visited:

```typescript
// Add import at top of file
import { loadMatonState } from "./controllers/maton";

// Add after the zapier loading block (around line 233):
if (host.tab === "maton") await loadMatonState(host.client, (fn) => {
  const result = fn({
    loading: host.matonLoading ?? false,
    configured: host.matonConfigured ?? false,
    apiKey: host.matonApiKey ?? "",
    showForm: host.matonShowForm ?? false,
    connectionCount: host.matonConnectionCount ?? 0,
    error: host.matonError ?? null,
    success: host.matonSuccess ?? null,
    testing: host.matonTesting ?? false,
    connections: host.matonConnections ?? [],
    apps: host.matonApps ?? [],
    connectingApp: host.matonConnectingApp ?? null,
    deletingConnection: host.matonDeletingConnection ?? null,
    showAppPicker: host.matonShowAppPicker ?? false,
  });
  Object.assign(host, {
    matonLoading: result.loading,
    matonConfigured: result.configured,
    matonApiKey: result.apiKey,
    matonShowForm: result.showForm,
    matonConnectionCount: result.connectionCount,
    matonError: result.error,
    matonSuccess: result.success,
    matonTesting: result.testing,
    matonConnections: result.connections,
    matonApps: result.apps,
    matonConnectingApp: result.connectingApp,
    matonDeletingConnection: result.deletingConnection,
    matonShowAppPicker: result.showAppPicker,
  });
});
```

**Note:** This step is critical! Without it, the Maton state (including the apps list) won't load when navigating to the tab.

### 7. API Keys Integration

Update `ui/src/ui/controllers/apikeys.ts`:

```typescript
// Add to KNOWN_PROVIDERS:
"MATON_API_KEY": { 
  name: "Maton", 
  description: "SaaS tools integration", 
  docsUrl: "https://maton.ai" 
},

// Add to commonEnvKeys array:
"MATON_API_KEY",
```

## Build & Test

```bash
# Build gateway
cd /path/to/clawdbot
pnpm build

# Build UI
cd ui
pnpm build

# Restart gateway
clawdbot gateway restart
```

Access the Maton page at `/maton` in the dashboard.

## Troubleshooting

### App picker is empty
- Ensure `loadMatonState` is called in `app-settings.ts` (step 6)
- The apps list is loaded when the tab first opens

### API key not saving
- Check that the config file is writable
- Gateway restarts after saving to pick up new config

### Connection status stuck on PENDING
- User needs to complete OAuth flow via the provided URL
- Click "Authorize" button or the OAuth link


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "maton-agent-tools",
  "displayName": "Maton MCP Tools",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771184297798,
    "commit": "https://github.com/openclaw/skills/commit/27122f7900c68de45dc801115e019293f616a142"
  },
  "history": []
}
```

### reference/maton-backend.ts

```typescript
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

import type { GatewayRequestHandlers } from "./types.js";
import {
  readConfigFileSnapshot,
  writeConfigFile,
} from "../../config/io.js";
import { applyMergePatch } from "../../config/merge-patch.js";
import { scheduleGatewaySigusr1Restart } from "../../infra/restart.js";

const MATON_BASE_URL = "https://ctrl.maton.ai";

// Supported Maton apps (partial list based on docs)
const SUPPORTED_APPS = [
  "airtable",
  "apollo",
  "calendly",
  "chargebee",
  "gmail",
  "google-ads",
  "google-analytics-admin",
  "google-analytics-data",
  "google-calendar",
  "google-docs",
  "google-drive",
  "google-search-console",
  "google-sheets",
  "google-slides",
  "hubspot",
  "jira",
  "notion",
  "outlook",
  "slack",
  "youtube",
] as const;

type MatonConnection = {
  connection_id: string;
  status: "ACTIVE" | "PENDING" | "FAILED";
  creation_time: string;
  last_updated_time: string;
  url: string | null;
  app: string;
  metadata: Record<string, unknown>;
};

type MatonConnectionsResponse = {
  connections: MatonConnection[];
};

type MatonCreateResponse = {
  connection_Id: string;
  url?: string;
};

type MatonErrorResponse = {
  error?: {
    message?: string;
    type?: string;
    code?: number;
  };
};

/**
 * Read the Maton API key from the config file
 */
async function getMatonApiKey(): Promise<string | null> {
  try {
    const snapshot = await readConfigFileSnapshot();
    if (!snapshot.exists || !snapshot.config) return null;
    
    const env = (snapshot.config as { env?: Record<string, string> })?.env;
    return env?.MATON_API_KEY ?? null;
  } catch {
    return null;
  }
}

/**
 * Save the Maton API key to the config file
 */
async function setMatonApiKey(apiKey: string | null): Promise<boolean> {
  try {
    const snapshot = await readConfigFileSnapshot();
    const existingConfig = snapshot.config ?? {};
    
    // Apply merge patch to set env.MATON_API_KEY
    const patch = { env: { MATON_API_KEY: apiKey } };
    const newConfig = applyMergePatch(existingConfig as Record<string, unknown>, patch);
    
    // Write the config back
    await writeConfigFile(newConfig as Parameters<typeof writeConfigFile>[0]);
    
    // Schedule restart to pick up the new config
    scheduleGatewaySigusr1Restart({ delayMs: 2000, reason: "Maton API key update" });
    
    return true;
  } catch {
    return false;
  }
}

async function matonRequest<T>(
  endpoint: string,
  apiKey: string,
  options: RequestInit = {},
): Promise<{ data?: T; error?: string }> {
  try {
    const response = await fetch(`${MATON_BASE_URL}${endpoint}`, {
      ...options,
      headers: {
        Authorization: `Bearer ${apiKey}`,
        "Content-Type": "application/json",
        ...options.headers,
      },
    });

    const text = await response.text();
    let data: T | MatonErrorResponse;

    try {
      data = JSON.parse(text) as T | MatonErrorResponse;
    } catch {
      return { error: `Invalid JSON response: ${text.slice(0, 200)}` };
    }

    if (!response.ok) {
      const errorData = data as MatonErrorResponse;
      return {
        error: errorData.error?.message || `HTTP ${response.status}: ${response.statusText}`,
      };
    }

    return { data: data as T };
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    return { error: message };
  }
}

async function testApiKey(apiKey: string): Promise<{ success: boolean; connectionCount?: number; error?: string }> {
  const result = await matonRequest<MatonConnectionsResponse>("/connections", apiKey);

  if (result.error) {
    return { success: false, error: result.error };
  }

  const connectionCount = result.data?.connections?.length ?? 0;
  return { success: true, connectionCount };
}

function formatAppName(app: string): string {
  return app
    .split("-")
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");
}

export const matonHandlers: GatewayRequestHandlers = {
  "maton.status": async ({ respond }) => {
    try {
      const apiKey = await getMatonApiKey();

      if (!apiKey) {
        respond(true, {
          configured: false,
          connectionCount: 0,
          error: null,
        });
        return;
      }

      const testResult = await testApiKey(apiKey);

      respond(true, {
        configured: true,
        connectionCount: testResult.connectionCount ?? 0,
        testError: testResult.error ?? null,
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { configured: false, error: message });
    }
  },

  "maton.save": async ({ respond, params }) => {
    try {
      const apiKey = typeof params?.apiKey === "string" ? params.apiKey.trim() : "";

      if (!apiKey) {
        respond(true, { success: false, error: "API key is required" });
        return;
      }

      // Test the API key first
      const testResult = await testApiKey(apiKey);
      if (!testResult.success) {
        respond(true, { success: false, error: `Invalid API key: ${testResult.error}` });
        return;
      }

      // Save the API key
      const saved = await setMatonApiKey(apiKey);
      if (!saved) {
        respond(true, { success: false, error: "Failed to save API key" });
        return;
      }

      respond(true, {
        success: true,
        connectionCount: testResult.connectionCount,
        message: `Maton configured with ${testResult.connectionCount} connections`,
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { success: false, error: message });
    }
  },

  "maton.test": async ({ respond }) => {
    try {
      const apiKey = await getMatonApiKey();

      if (!apiKey) {
        respond(true, { success: false, error: "Not configured" });
        return;
      }

      const testResult = await testApiKey(apiKey);
      respond(true, testResult);
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { success: false, error: message });
    }
  },

  "maton.disconnect": async ({ respond }) => {
    try {
      const saved = await setMatonApiKey(null);
      if (!saved) {
        respond(true, { success: false, error: "Failed to remove API key" });
        return;
      }

      respond(true, { success: true, message: "Maton disconnected" });
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { success: false, error: message });
    }
  },

  "maton.connections": async ({ respond, params }) => {
    try {
      const apiKey = await getMatonApiKey();

      if (!apiKey) {
        respond(true, { success: false, error: "Not configured", connections: [] });
        return;
      }

      // Build query string
      const queryParams = new URLSearchParams();
      if (params?.app && typeof params.app === "string") {
        queryParams.set("app", params.app);
      }
      if (params?.status && typeof params.status === "string") {
        queryParams.set("status", params.status);
      }

      const queryString = queryParams.toString();
      const endpoint = queryString ? `/connections?${queryString}` : "/connections";

      const result = await matonRequest<MatonConnectionsResponse>(endpoint, apiKey);

      if (result.error) {
        respond(true, { success: false, error: result.error, connections: [] });
        return;
      }

      respond(true, {
        success: true,
        connections: result.data?.connections ?? [],
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { success: false, error: message, connections: [] });
    }
  },

  "maton.connect": async ({ respond, params }) => {
    try {
      const apiKey = await getMatonApiKey();

      if (!apiKey) {
        respond(true, { success: false, error: "Not configured" });
        return;
      }

      const app = typeof params?.app === "string" ? params.app : "";
      if (!app) {
        respond(true, { success: false, error: "App name is required" });
        return;
      }

      const result = await matonRequest<MatonCreateResponse>("/connections", apiKey, {
        method: "POST",
        body: JSON.stringify({ app }),
      });

      if (result.error) {
        respond(true, { success: false, error: result.error });
        return;
      }

      respond(true, {
        success: true,
        connectionId: result.data?.connection_Id,
        oauthUrl: result.data?.url,
        message: result.data?.url
          ? "Complete the OAuth flow at the provided URL"
          : "Connection created",
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { success: false, error: message });
    }
  },

  "maton.delete": async ({ respond, params }) => {
    try {
      const apiKey = await getMatonApiKey();

      if (!apiKey) {
        respond(true, { success: false, error: "Not configured" });
        return;
      }

      const connectionId = typeof params?.connectionId === "string" ? params.connectionId : "";
      if (!connectionId) {
        respond(true, { success: false, error: "Connection ID is required" });
        return;
      }

      const result = await matonRequest<Record<string, unknown>>(
        `/connections/${encodeURIComponent(connectionId)}`,
        apiKey,
        { method: "DELETE" },
      );

      if (result.error) {
        respond(true, { success: false, error: result.error });
        return;
      }

      respond(true, { success: true, message: "Connection deleted" });
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { success: false, error: message });
    }
  },

  "maton.apps": async ({ respond }) => {
    try {
      // Return the list of supported apps
      respond(true, {
        success: true,
        apps: SUPPORTED_APPS.map((app) => ({
          id: app,
          name: formatAppName(app),
        })),
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { success: false, error: message, apps: [] });
    }
  },

  "maton.refresh": async ({ respond, params }) => {
    try {
      const apiKey = await getMatonApiKey();

      if (!apiKey) {
        respond(true, { success: false, error: "Not configured" });
        return;
      }

      const connectionId = typeof params?.connectionId === "string" ? params.connectionId : "";
      if (!connectionId) {
        respond(true, { success: false, error: "Connection ID is required" });
        return;
      }

      // Fetch the specific connection to get its current status
      const result = await matonRequest<{ connection: MatonConnection }>(
        `/connections/${encodeURIComponent(connectionId)}`,
        apiKey,
      );

      if (result.error) {
        respond(true, { success: false, error: result.error });
        return;
      }

      respond(true, {
        success: true,
        connection: result.data?.connection,
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      respond(true, { success: false, error: message });
    }
  },
};
```

### reference/maton-controller.ts

```typescript
import type { GatewayBrowserClient } from "../gateway";
import type { MatonState, MatonConnection, MatonApp } from "../views/maton";

export function initialMatonState(): MatonState {
  return {
    loading: false,
    configured: false,
    apiKey: "",
    showForm: false,
    connectionCount: 0,
    error: null,
    success: null,
    testing: false,
    connections: [],
    apps: [],
    connectingApp: null,
    deletingConnection: null,
    showAppPicker: false,
  };
}

type SetState = (fn: (prev: MatonState) => MatonState) => void;

export async function loadMatonState(
  client: GatewayBrowserClient,
  setState: SetState,
): Promise<void> {
  setState((prev) => ({ ...prev, loading: true, error: null }));

  try {
    // Load status and connections in parallel
    const [statusResult, connectionsResult, appsResult] = await Promise.all([
      client.request("maton.status", {}) as Promise<{
        configured?: boolean;
        connectionCount?: number;
        testError?: string;
        error?: string;
      }>,
      client.request("maton.connections", {}) as Promise<{
        success?: boolean;
        connections?: MatonConnection[];
        error?: string;
      }>,
      client.request("maton.apps", {}) as Promise<{
        success?: boolean;
        apps?: MatonApp[];
        error?: string;
      }>,
    ]);

    if (statusResult.error) {
      setState((prev) => ({
        ...prev,
        loading: false,
        error: statusResult.error ?? "Unknown error",
      }));
      return;
    }

    setState((prev) => ({
      ...prev,
      loading: false,
      configured: statusResult.configured ?? false,
      connectionCount: statusResult.connectionCount ?? 0,
      error: statusResult.testError ?? null,
      connections: connectionsResult.connections ?? [],
      apps: appsResult.apps ?? [],
    }));
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      loading: false,
      error: `Failed to load status: ${message}`,
    }));
  }
}

export async function saveMatonApiKey(
  client: GatewayBrowserClient,
  state: MatonState,
  setState: SetState,
): Promise<void> {
  if (!state.apiKey.trim()) {
    setState((prev) => ({ ...prev, error: "API key is required" }));
    return;
  }

  setState((prev) => ({ ...prev, loading: true, error: null, success: null }));

  try {
    const result = (await client.request("maton.save", { apiKey: state.apiKey })) as {
      success?: boolean;
      connectionCount?: number;
      message?: string;
      error?: string;
    };

    if (!result.success) {
      setState((prev) => ({
        ...prev,
        loading: false,
        error: result.error ?? "Failed to save",
      }));
      return;
    }

    setState((prev) => ({
      ...prev,
      loading: false,
      configured: true,
      showForm: false,
      connectionCount: result.connectionCount ?? 0,
      success: result.message ?? "Maton configured!",
    }));

    // Clear success after a delay
    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);

    // Reload connections
    await loadMatonConnections(client, setState);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      loading: false,
      error: `Failed to save: ${message}`,
    }));
  }
}

export async function testMaton(
  client: GatewayBrowserClient,
  setState: SetState,
): Promise<void> {
  setState((prev) => ({ ...prev, testing: true, error: null, success: null }));

  try {
    const result = (await client.request("maton.test", {})) as {
      success?: boolean;
      connectionCount?: number;
      error?: string;
    };

    if (!result.success) {
      setState((prev) => ({
        ...prev,
        testing: false,
        error: `Test failed: ${result.error ?? "Unknown error"}`,
      }));
      return;
    }

    setState((prev) => ({
      ...prev,
      testing: false,
      connectionCount: result.connectionCount ?? prev.connectionCount,
      success: `Connection working! ${result.connectionCount} connections.`,
    }));

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      testing: false,
      error: `Test failed: ${message}`,
    }));
  }
}

export async function disconnectMaton(
  client: GatewayBrowserClient,
  setState: SetState,
): Promise<void> {
  setState((prev) => ({ ...prev, loading: true, error: null }));

  try {
    const result = (await client.request("maton.disconnect", {})) as {
      success?: boolean;
      message?: string;
      error?: string;
    };

    if (!result.success) {
      setState((prev) => ({
        ...prev,
        loading: false,
        error: result.error ?? "Failed to disconnect",
      }));
      return;
    }

    setState((prev) => ({
      ...prev,
      loading: false,
      configured: false,
      apiKey: "",
      connectionCount: 0,
      connections: [],
      success: result.message ?? "Disconnected",
    }));

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      loading: false,
      error: `Failed to disconnect: ${message}`,
    }));
  }
}

export async function loadMatonConnections(
  client: GatewayBrowserClient,
  setState: SetState,
): Promise<void> {
  try {
    const result = (await client.request("maton.connections", {})) as {
      success?: boolean;
      connections?: MatonConnection[];
      error?: string;
    };

    if (!result.success) {
      return;
    }

    setState((prev) => ({
      ...prev,
      connections: result.connections ?? [],
      connectionCount: result.connections?.filter((c) => c.status === "ACTIVE").length ?? 0,
    }));
  } catch {
    // Silently fail - connections list is optional
  }
}

export async function connectMatonApp(
  client: GatewayBrowserClient,
  appId: string,
  setState: SetState,
): Promise<void> {
  setState((prev) => ({ ...prev, connectingApp: appId, error: null }));

  try {
    const result = (await client.request("maton.connect", { app: appId })) as {
      success?: boolean;
      connectionId?: string;
      oauthUrl?: string;
      message?: string;
      error?: string;
    };

    if (!result.success) {
      setState((prev) => ({
        ...prev,
        connectingApp: null,
        error: result.error ?? "Failed to create connection",
      }));
      return;
    }

    // If there's an OAuth URL, open it
    if (result.oauthUrl) {
      window.open(result.oauthUrl, "_blank");
      setState((prev) => ({
        ...prev,
        connectingApp: null,
        showAppPicker: false,
        success: "OAuth window opened. Complete the authorization flow.",
      }));
    } else {
      setState((prev) => ({
        ...prev,
        connectingApp: null,
        showAppPicker: false,
        success: result.message ?? "Connection created",
      }));
    }

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 5000);

    // Reload connections after a short delay
    setTimeout(async () => {
      await loadMatonConnections(client, setState);
    }, 1000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      connectingApp: null,
      error: `Failed to connect: ${message}`,
    }));
  }
}

export async function deleteMatonConnection(
  client: GatewayBrowserClient,
  connectionId: string,
  setState: SetState,
): Promise<void> {
  setState((prev) => ({ ...prev, deletingConnection: connectionId, error: null }));

  try {
    const result = (await client.request("maton.delete", { connectionId })) as {
      success?: boolean;
      message?: string;
      error?: string;
    };

    if (!result.success) {
      setState((prev) => ({
        ...prev,
        deletingConnection: null,
        error: result.error ?? "Failed to delete connection",
      }));
      return;
    }

    // Remove the connection from state
    setState((prev) => ({
      ...prev,
      deletingConnection: null,
      connections: prev.connections.filter((c) => c.connection_id !== connectionId),
      connectionCount: prev.connections.filter(
        (c) => c.connection_id !== connectionId && c.status === "ACTIVE",
      ).length,
      success: result.message ?? "Connection deleted",
    }));

    setTimeout(() => {
      setState((prev) => ({ ...prev, success: null }));
    }, 3000);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    setState((prev) => ({
      ...prev,
      deletingConnection: null,
      error: `Failed to delete: ${message}`,
    }));
  }
}

export async function loadMatonApps(
  client: GatewayBrowserClient,
  setState: SetState,
): Promise<void> {
  try {
    const result = (await client.request("maton.apps", {})) as {
      success?: boolean;
      apps?: MatonApp[];
      error?: string;
    };

    if (!result.success) {
      return;
    }

    setState((prev) => ({
      ...prev,
      apps: result.apps ?? [],
    }));
  } catch {
    // Silently fail
  }
}
```

### reference/maton-views.ts

```typescript
import { html, nothing } from "lit";

export type MatonConnection = {
  connection_id: string;
  status: "ACTIVE" | "PENDING" | "FAILED";
  creation_time: string;
  last_updated_time: string;
  url: string | null;
  app: string;
  metadata: Record<string, unknown>;
};

export type MatonApp = {
  id: string;
  name: string;
};

export type MatonState = {
  loading: boolean;
  configured: boolean;
  apiKey: string;
  showForm: boolean;
  connectionCount: number;
  error: string | null;
  success: string | null;
  testing: boolean;
  connections: MatonConnection[];
  apps: MatonApp[];
  connectingApp: string | null;
  deletingConnection: string | null;
  showAppPicker: boolean;
};

export type MatonProps = MatonState & {
  onConfigure: () => void;
  onSave: () => void;
  onCancel: () => void;
  onApiKeyChange: (value: string) => void;
  onTest: () => void;
  onDisconnect: () => void;
  onRefresh: () => void;
  onLoadConnections: () => void;
  onShowAppPicker: () => void;
  onHideAppPicker: () => void;
  onConnectApp: (appId: string) => void;
  onDeleteConnection: (connectionId: string) => void;
  onOpenOAuthUrl: (url: string) => void;
};

function formatAppName(app: string): string {
  return app
    .split("-")
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");
}

function formatDate(dateString: string): string {
  try {
    const date = new Date(dateString);
    return date.toLocaleDateString(undefined, {
      month: "short",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  } catch {
    return dateString;
  }
}

function getStatusChipClass(status: string): string {
  switch (status) {
    case "ACTIVE":
      return "chip-ok";
    case "PENDING":
      return "chip-warn";
    case "FAILED":
      return "chip-danger";
    default:
      return "";
  }
}

function getAppEmoji(app: string): string {
  const emojiMap: Record<string, string> = {
    gmail: "📧",
    "google-calendar": "📅",
    "google-docs": "📄",
    "google-sheets": "📊",
    "google-drive": "💾",
    "google-slides": "🎨",
    "google-ads": "📢",
    "google-analytics-admin": "📈",
    "google-analytics-data": "📈",
    "google-search-console": "🔍",
    slack: "💬",
    notion: "📝",
    airtable: "🗂️",
    hubspot: "🎯",
    jira: "🎫",
    youtube: "▶️",
    calendly: "📆",
    outlook: "📬",
    apollo: "🚀",
    chargebee: "💳",
  };
  return emojiMap[app] ?? "🔗";
}

function renderConnectionCard(
  connection: MatonConnection,
  props: MatonProps,
) {
  const { connection_id, status, app, last_updated_time, url } = connection;
  const isDeleting = props.deletingConnection === connection_id;

  return html`
    <div
      class="card"
      style="margin-bottom: 12px; padding: 16px;"
    >
      <div style="display: flex; justify-content: space-between; align-items: flex-start;">
        <div style="display: flex; align-items: center; gap: 12px;">
          <span style="font-size: 24px;">${getAppEmoji(app)}</span>
          <div>
            <div style="font-weight: 600; font-size: 14px;">
              ${formatAppName(app)}
            </div>
            <div style="font-size: 12px; opacity: 0.7;">
              Updated ${formatDate(last_updated_time)}
            </div>
          </div>
        </div>
        <span class="chip ${getStatusChipClass(status)}">${status}</span>
      </div>

      ${status === "PENDING" && url
        ? html`
            <div class="callout info" style="margin-top: 12px; font-size: 13px;">
              OAuth flow not completed.
              <a
                href="${url}"
                target="_blank"
                rel="noopener noreferrer"
                @click=${() => props.onOpenOAuthUrl(url)}
              >
                Click here to authorize
              </a>
            </div>
          `
        : nothing}

      <div class="row" style="margin-top: 12px; gap: 8px;">
        ${status === "PENDING" && url
          ? html`
              <button
                class="btn small primary"
                @click=${() => window.open(url, "_blank")}
              >
                Authorize
              </button>
            `
          : nothing}
        <button
          class="btn small danger"
          ?disabled=${isDeleting}
          @click=${() => props.onDeleteConnection(connection_id)}
        >
          ${isDeleting ? "Deleting..." : "Delete"}
        </button>
      </div>
    </div>
  `;
}

function renderAppPicker(props: MatonProps) {
  if (!props.showAppPicker) return nothing;

  const connectedAppIds = new Set(props.connections.map((c) => c.app));

  return html`
    <div
      class="modal-backdrop"
      style="
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0, 0, 0, 0.5);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 1000;
      "
      @click=${(e: Event) => {
        if (e.target === e.currentTarget) props.onHideAppPicker();
      }}
    >
      <div
        class="card"
        style="
          max-width: 500px;
          max-height: 80vh;
          overflow: auto;
          padding: 24px;
        "
      >
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px;">
          <div class="card-title">Connect an App</div>
          <button class="btn small" @click=${props.onHideAppPicker}>×</button>
        </div>

        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;">
          ${props.apps.map((app) => {
            const isConnected = connectedAppIds.has(app.id);
            const isConnecting = props.connectingApp === app.id;

            return html`
              <button
                class="btn"
                style="
                  display: flex;
                  align-items: center;
                  gap: 8px;
                  justify-content: flex-start;
                  padding: 12px;
                  ${isConnected ? "opacity: 0.5;" : ""}
                "
                ?disabled=${isConnected || isConnecting}
                @click=${() => props.onConnectApp(app.id)}
              >
                <span style="font-size: 20px;">${getAppEmoji(app.id)}</span>
                <span style="flex: 1; text-align: left;">
                  ${app.name}
                  ${isConnected ? html`<span style="font-size: 11px; opacity: 0.7;"> (connected)</span>` : nothing}
                </span>
                ${isConnecting ? html`<span style="font-size: 11px;">...</span>` : nothing}
              </button>
            `;
          })}
        </div>
      </div>
    </div>
  `;
}

export function renderMaton(props: MatonProps) {
  const statusLabel = props.configured ? "Active" : "Not Configured";
  const statusClass = props.configured ? "chip-ok" : "chip-warn";

  const activeConnections = props.connections.filter((c) => c.status === "ACTIVE").length;
  const pendingConnections = props.connections.filter((c) => c.status === "PENDING").length;

  return html`
    <div class="page-header" style="display: flex; justify-content: space-between; align-items: flex-start;">
      <div>
        <h1>Maton</h1>
        <p class="muted">Connect to your SaaS tools via Maton AI.</p>
      </div>
      <button
        class="btn"
        ?disabled=${props.loading}
        @click=${props.onRefresh}
        title="Refresh status"
      >
        ${props.loading ? "Loading..." : "↻ Refresh"}
      </button>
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
              ? html`
                  ${activeConnections} active connection${activeConnections !== 1 ? "s" : ""}
                  ${pendingConnections > 0
                    ? html`, ${pendingConnections} pending`
                    : nothing}
                `
              : "Configure your Maton API key to get started."}
          </div>
        </div>
      </div>
    </section>

    <section class="card" style="margin-top: 16px;">
      <div class="row" style="justify-content: space-between; align-items: center;">
        <div class="card-title">🔑 API Key</div>
        ${!props.showForm
          ? html`
              <button class="btn" @click=${props.onConfigure}>
                ${props.configured ? "Edit" : "Configure"}
              </button>
            `
          : nothing}
      </div>

      ${props.showForm
        ? html`
            <div style="margin-top: 12px; padding: 16px; border: 1px solid var(--border); border-radius: 8px; background: var(--bg-secondary);">
              <div class="callout info" style="margin-bottom: 16px; font-size: 13px;">
                Get your API key from your
                <a href="https://maton.ai" target="_blank">Maton dashboard</a>
              </div>

              <label class="field">
                <span>Maton API Key</span>
                <input
                  type="password"
                  .value=${props.apiKey}
                  @input=${(e: Event) => props.onApiKeyChange((e.target as HTMLInputElement).value)}
                  placeholder="maton_..."
                />
              </label>

              <div class="row" style="margin-top: 16px; gap: 8px;">
                <button class="btn primary" ?disabled=${props.loading} @click=${props.onSave}>
                  ${props.loading ? "Saving..." : "Save"}
                </button>
                <button class="btn" @click=${props.onCancel}>Cancel</button>
              </div>
            </div>
          `
        : html`
            <div class="card-sub" style="margin-top: 8px;">
              ${props.configured
                ? html`
                    <div style="margin-top: 12px;">
                      <code>••••••••••••••••</code>
                    </div>
                    <div class="row" style="margin-top: 16px; gap: 8px;">
                      <button
                        class="btn small"
                        ?disabled=${props.testing}
                        @click=${props.onTest}
                      >
                        ${props.testing ? "Testing..." : "Test Connection"}
                      </button>
                      <button class="btn small danger" @click=${props.onDisconnect}>
                        Disconnect
                      </button>
                    </div>
                  `
                : html`<p class="muted">No API key configured. Click "Configure" to get started.</p>`}
            </div>
          `}
    </section>

    ${props.configured
      ? html`
          <section class="card" style="margin-top: 16px;">
            <div class="row" style="justify-content: space-between; align-items: center;">
              <div class="card-title">📱 Connected Apps</div>
              <div class="row" style="gap: 8px;">
                <button class="btn small" @click=${props.onLoadConnections}>
                  Refresh
                </button>
                <button class="btn small primary" @click=${props.onShowAppPicker}>
                  + Connect App
                </button>
              </div>
            </div>

            ${props.connections.length > 0
              ? html`
                  <div style="margin-top: 16px;">
                    ${props.connections.map((conn) => renderConnectionCard(conn, props))}
                  </div>
                `
              : html`
                  <div class="card-sub" style="margin-top: 12px;">
                    <p class="muted">No apps connected yet. Click "Connect App" to get started.</p>
                  </div>
                `}
          </section>
        `
      : nothing}

    <section class="card" style="margin-top: 16px;">
      <div class="card-title">📚 Setup Guide</div>
      <div class="card-sub" style="margin-top: 8px;">
        <ol style="margin: 12px 0; padding-left: 20px; line-height: 1.8;">
          <li>
            <strong>Get your API key</strong> — Sign up at
            <a href="https://maton.ai" target="_blank">maton.ai</a>
            and create an API key
          </li>
          <li><strong>Enter key above</strong> — Paste your API key in the form above</li>
          <li>
            <strong>Connect apps</strong> — Click "Connect App" and complete the OAuth flow
          </li>
          <li>
            <strong>Use naturally</strong> — Your agent can now interact with connected apps
          </li>
        </ol>
      </div>
    </section>

    <section class="card" style="margin-top: 16px;">
      <div class="card-title">🔧 Supported Apps</div>
      <div class="card-sub" style="margin-top: 8px;">
        <div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px;">
          ${["gmail", "google-calendar", "slack", "notion", "hubspot", "jira", "airtable", "youtube"].map(
            (app) => html`
              <span class="chip">
                ${getAppEmoji(app)} ${formatAppName(app)}
              </span>
            `,
          )}
          <span class="chip">+ many more</span>
        </div>
      </div>
    </section>

    ${renderAppPicker(props)}
  `;
}
```

