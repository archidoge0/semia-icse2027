---
name: 1password-ui
description: 1Password UI tab for OpenClaw dashboard. Manage secrets, credential mappings, and auth state from the Control UI.
version: 1.1.0
author: OpenClaw Community
metadata: {"clawdbot":{"emoji":"🔐","requires":{"clawdbot":">=2026.1.0"},"category":"tools"}}
---

# 1Password UI Extension

Adds a **1Password** tab to the OpenClaw Control dashboard under the **Tools** group. Browse vaults, manage credential mappings for skills, and handle authentication — all from the web UI.

## Features

| Feature | Description |
|---------|-------------|
| **Dashboard Tab** | "1Password" under Tools in sidebar |
| **Connection Status** | See signed-in account, CLI/Connect mode |
| **Sign In Flow** | Authenticate directly from the UI |
| **Docker Support** | Works with 1Password Connect for containers |
| **Credential Mappings** | Map 1Password items to skill configs |

## Agent Installation Prompt

To install this skill, give your agent this prompt:

```
Install the 1password-ui skill from ClawHub.

The skill is at: ~/clawd/skills/1password-ui/
Follow INSTALL_INSTRUCTIONS.md step by step.

Summary of changes needed:
1. Copy 1password-backend.ts to src/gateway/server-methods/1password.ts
2. Register handlers in server-methods.ts
3. Add "1password" tab to navigation.ts (TAB_GROUPS, Tab type, TAB_PATHS, icon, title, subtitle)
4. Add state variables to app.ts
5. Copy 1password-views.ts to ui/src/ui/views/1password.ts
6. Add view rendering to app-render.ts
7. Add tab loading to app-settings.ts
8. Build and restart: pnpm build && pnpm ui:build && clawdbot gateway restart
```

## Prerequisites

### For Local Installations (Ubuntu/Windows/macOS)

1. **1Password CLI** (`op`):
   ```bash
   # macOS/Linux
   brew install 1password-cli
   
   # Or from https://1password.com/downloads/command-line/
   ```

2. **CLI Integration** enabled in 1Password app:
   - Settings → Developer → "Integrate with 1Password CLI" ✓

### For Docker Installations

See [Docker Setup](#docker-setup-1password-connect) below.

## Usage

### Sign In

1. Open OpenClaw Dashboard → **Tools** → **1Password**
2. Click **Sign In with 1Password**
3. Authorize in the 1Password app popup (or run `op signin` in terminal)
4. Status shows "Connected" with your account

### Credential Mappings

Once signed in, you can map 1Password items to skills:

1. Skills like Pipedream can read credentials from 1Password
2. Mappings are stored in `~/clawd/config/1password-mappings.json`
3. Format: `{ "skillId": { "item": "Item Name", "vault": "Private", "fields": {...} } }`

### Example: Pipedream with 1Password

```bash
# Store Pipedream credentials in 1Password
op item create --category="API Credential" --title="Pipedream Connect" \
  --vault="Private" \
  "client_id[text]=your_client_id" \
  "client_secret[password]=your_client_secret" \
  "project_id[text]=proj_xxxxx"

# Use in token refresh
PIPEDREAM_1PASSWORD_ITEM="Pipedream Connect" python3 ~/clawd/scripts/pipedream-token-refresh.py
```

## Gateway RPC Methods

| Method | Description |
|--------|-------------|
| `1password.status` | Get CLI/Connect status, signed-in account |
| `1password.signin` | Trigger sign-in flow |
| `1password.signout` | Sign out of current session |
| `1password.vaults` | List available vaults |
| `1password.items` | List items in a vault |
| `1password.getItem` | Get item field structure (not values) |
| `1password.readSecret` | Read a secret (backend only) |
| `1password.mappings.list` | Get skill → 1Password mappings |
| `1password.mappings.set` | Create/update a mapping |
| `1password.mappings.delete` | Remove a mapping |
| `1password.mappings.test` | Test if a mapping works |

## Docker Setup (1Password Connect)

For Docker-based OpenClaw installations, use 1Password Connect instead of the CLI.

### Step 1: Deploy 1Password Connect

```yaml
# docker-compose.yml
services:
  op-connect-api:
    image: 1password/connect-api:latest
    ports:
      - "8080:8080"
    volumes:
      - ./1password-credentials.json:/home/opuser/.op/1password-credentials.json:ro
      - op-data:/home/opuser/.op/data

  op-connect-sync:
    image: 1password/connect-sync:latest
    volumes:
      - ./1password-credentials.json:/home/opuser/.op/1password-credentials.json:ro
      - op-data:/home/opuser/.op/data

volumes:
  op-data:
```

### Step 2: Get Credentials

1. Go to [my.1password.com](https://my.1password.com) → Integrations → Secrets Automation
2. Create a Connect server
3. Download `1password-credentials.json`
4. Create an access token

### Step 3: Configure OpenClaw

```yaml
services:
  clawdbot:
    environment:
      - OP_CONNECT_HOST=http://op-connect-api:8080
      - OP_CONNECT_TOKEN=your-access-token
```

The UI automatically detects Connect mode.

## Files Included

```
1password-ui/
├── SKILL.md                      # This file
├── INSTALL_INSTRUCTIONS.md       # Step-by-step installation
├── CHANGELOG.md                  # Version history
├── package.json                  # Skill metadata
├── reference/
│   ├── 1password-backend.ts      # Gateway RPC handlers
│   ├── 1password-views.ts        # UI view (Lit template)
│   ├── 1password-settings.ts     # Tab loading logic
│   └── 1password-plugin.ts       # Plugin registration (optional)
└── scripts/
    └── op-helper.py              # CLI/Connect bridge for skills
```

## Security Considerations

### ✅ Safe by Design

| Aspect | Implementation |
|--------|----------------|
| **Secrets not in UI** | `getItem` and `items` return field names only, never values |
| **No network installers** | No `curl \| sh` or remote scripts — all code is local |
| **Manual installation** | Requires explicit code edits, no automated patching |
| **Mapping file perms** | `1password-mappings.json` should be 0600 (contains references, not secrets) |
| **CLI auth** | Uses 1Password app integration for biometric auth when available |

### ⚠️ Documented Risks

| Risk | Mitigation |
|------|------------|
| **`readSecret` RPC available** | The `1password.readSecret` method IS exposed via gateway RPC. This is intentional — skills need to read secrets. Security relies on: (1) 1Password requiring user auth, (2) gateway access control (loopback-only by default). |
| **Gateway exposure** | All `1password.*` methods are RPC calls. If you expose your gateway to the network, protect it with authentication. |
| **Connect token** | In Docker mode, `OP_CONNECT_TOKEN` grants vault access. Keep it secure like any API key. |

### File Security

```bash
# Recommended permissions for mapping file
chmod 600 ~/clawd/config/1password-mappings.json
```

## Troubleshooting

### "1Password CLI Not Found"
```bash
brew install 1password-cli
# or download from 1password.com/downloads/command-line/
```

### "Not signed in"
```bash
op signin
op whoami  # verify
```

### Sign-in fails / "authorization denied"
- Unlock the 1Password app
- Enable CLI integration: Settings → Developer → "Integrate with 1Password CLI"

### Docker: "connection refused"
```bash
docker ps | grep op-connect  # check containers running
```

### Docker: "401 unauthorized"
- Verify `OP_CONNECT_TOKEN` is set correctly
- Check token hasn't expired

## Support

- **ClawHub**: [clawhub.ai/skills/1password-ui](https://clawhub.ai/skills/1password-ui)
- **1Password CLI**: [developer.1password.com/docs/cli](https://developer.1password.com/docs/cli)
- **1Password Connect**: [developer.1password.com/docs/connect](https://developer.1password.com/docs/connect)
- **OpenClaw Discord**: [discord.com/invite/clawd](https://discord.com/invite/clawd)

## Changelog

### v1.1.0 (2025-02-11)
- Full working implementation with dashboard UI
- Sign-in flow from web interface
- CLI and Connect mode support
- Credential mapping system

### v1.0.0 (2025-02-11)
- Initial release with reference implementations

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the 1Password UI skill will be documented in this file.

## [1.1.0] - 2025-02-11

### Added
- **Full working implementation** with dashboard UI tab
- **Sign-in flow** directly from web interface
- **Connection status display** showing account, mode (CLI/Connect)
- **CLI mode support** for local installations
- **Connect mode support** for Docker installations
- **Credential mapping system** for skill integrations
- Complete reference implementations:
  - `1password-backend.ts` - Gateway RPC handlers (11 methods)
  - `1password-views.ts` - Lit template with sign-in UI
  - `1password-settings.ts` - Tab loading logic
- Detailed `INSTALL_INSTRUCTIONS.md` with exact code changes
- Agent installation prompt in SKILL.md

### Changed
- Skill now installs as a core tab (no plugin-architecture dependency)
- Updated all reference files with tested, working code
- Improved documentation with troubleshooting section

### Security
- Secrets never included in UI responses
- readSecret method is backend-only
- Mapping file contains references only, not actual secrets

## [1.0.0] - 2025-02-11

### Added
- Initial release with reference implementations
- Gateway RPC handlers design
- UI view templates
- Plugin registration (optional approach)
- Docker/Connect support documentation
- op-helper.py CLI bridge script

### INSTALL_INSTRUCTIONS.md

# 1Password UI - Installation Instructions

This skill adds a **1Password** tab to the OpenClaw Control dashboard under **Tools**.

> **Skill URL:** https://clawhub.ai/skills/1password-ui

## Prerequisites

✅ **OpenClaw v2026.1.0+** with source access at `~/clawdbot`

The plugin-architecture skill is **not required** — this skill adds 1Password as a core tab.

---

## Installation Steps

### Step 1: Copy Gateway Handlers

**Copy file to:** `src/gateway/server-methods/1password.ts`

```bash
cp ~/clawd/skills/1password-ui/reference/1password-backend.ts ~/clawdbot/src/gateway/server-methods/1password.ts
```

### Step 2: Register Gateway Handlers

**File:** `src/gateway/server-methods.ts`

Add import near the top:
```typescript
import { onePasswordHandlers } from "./server-methods/1password.js";
```

Add to `coreGatewayHandlers` object:
```typescript
  ...onePasswordHandlers,
```

### Step 3: Add Navigation Tab

**File:** `ui/src/ui/navigation.ts`

1. Add to Tools group in `TAB_GROUPS`:
```typescript
  { label: "Tools", tabs: ["pipedream", "zapier", "1password"] },
```

2. Add to `Tab` type:
```typescript
  | "1password"
```

3. Add to `TAB_PATHS`:
```typescript
  "1password": "/1password",
```

4. Add to `iconForTab` switch:
```typescript
    case "1password":
      return "key";
```

5. Add to `titleForTab` switch:
```typescript
    case "1password":
      return "1Password";
```

6. Add to `subtitleForTab` switch:
```typescript
    case "1password":
      return "Manage secrets and credential mappings with 1Password.";
```

### Step 4: Add App State

**File:** `ui/src/ui/app.ts`

Add these state variables (before `client: GatewayBrowserClient`):

```typescript
  // 1Password state
  @state() onePasswordLoading = false;
  @state() onePasswordMode: "cli" | "connect" | "unknown" = "unknown";
  @state() onePasswordStatus: {
    installed?: boolean;
    signedIn?: boolean;
    connected?: boolean;
    account?: string;
    email?: string;
    host?: string;
    error?: string;
  } = {};
  @state() onePasswordError: string | null = null;
  @state() onePasswordSigningIn = false;
```

### Step 5: Copy View File

**Copy file to:** `ui/src/ui/views/1password.ts`

```bash
cp ~/clawd/skills/1password-ui/reference/1password-views.ts ~/clawdbot/ui/src/ui/views/1password.ts
```

### Step 6: Add View Rendering

**File:** `ui/src/ui/app-render.ts`

1. Add import:
```typescript
import { renderOnePassword, loadOnePasswordStatus } from "./views/1password";
```

2. Add rendering (after the zapier view section, before apikeys):
```typescript
        ${state.tab === "1password"
          ? renderOnePassword({
              onePasswordLoading: state.onePasswordLoading,
              onePasswordMode: state.onePasswordMode,
              onePasswordStatus: state.onePasswordStatus,
              onePasswordError: state.onePasswordError,
              onePasswordSigningIn: state.onePasswordSigningIn,
              gatewayClient: state.client,
            })
          : nothing}
```

### Step 7: Add Tab Loading

**File:** `ui/src/ui/app-settings.ts`

1. Add import:
```typescript
import type { GatewayBrowserClient } from "./gateway";
```

2. Add the loading logic in `refreshActiveTab` function (after zapier section):
```typescript
  if (host.tab === "1password") {
    await load1PasswordStatus(host);
  }
```

3. Add the `load1PasswordStatus` function at the end of the file:
```typescript
// 1Password status loading
type OnePasswordHost = {
  onePasswordLoading: boolean;
  onePasswordMode: "cli" | "connect" | "unknown";
  onePasswordStatus: {
    installed?: boolean;
    signedIn?: boolean;
    connected?: boolean;
    account?: string;
    email?: string;
    host?: string;
    error?: string;
  };
  onePasswordError: string | null;
  client: GatewayBrowserClient | null;
};

export async function load1PasswordStatus(host: OnePasswordHost): Promise<void> {
  if (!host.client) return;

  host.onePasswordLoading = true;
  host.onePasswordError = null;

  try {
    const result = (await host.client.call("1password.status")) as {
      mode: string;
      installed?: boolean;
      signedIn?: boolean;
      connected?: boolean;
      account?: string;
      email?: string;
      host?: string;
      error?: string;
    };

    host.onePasswordMode = result.mode as "cli" | "connect" | "unknown";
    host.onePasswordStatus = {
      installed: result.installed,
      signedIn: result.signedIn,
      connected: result.connected,
      account: result.account,
      email: result.email,
      host: result.host,
      error: result.error,
    };
  } catch (e) {
    host.onePasswordError = e instanceof Error ? e.message : String(e);
  } finally {
    host.onePasswordLoading = false;
  }
}
```

### Step 8: Build and Test

```bash
cd ~/clawdbot

# Build backend
pnpm build

# Build UI
pnpm ui:build

# Restart gateway
clawdbot gateway restart
```

### Step 9: Verify Installation

1. Open the OpenClaw dashboard
2. Look in sidebar under **Tools**
3. Click **1Password** tab
4. Should see connection status (CLI not found / not signed in / connected)

---

## Quick Copy Commands

For agents, here's the full installation in copy-paste commands:

```bash
# Step 1: Copy backend
cp ~/clawd/skills/1password-ui/reference/1password-backend.ts ~/clawdbot/src/gateway/server-methods/1password.ts

# Step 5: Copy view
cp ~/clawd/skills/1password-ui/reference/1password-views.ts ~/clawdbot/ui/src/ui/views/1password.ts

# Step 8: Build
cd ~/clawdbot && pnpm build && pnpm ui:build && clawdbot gateway restart
```

Steps 2-4, 6-7 require code edits as documented above.

---

## Docker Support

For Docker installations using 1Password Connect, set these environment variables:

```yaml
services:
  clawdbot:
    environment:
      - OP_CONNECT_HOST=http://op-connect-api:8080
      - OP_CONNECT_TOKEN=your-connect-token
```

The backend automatically detects Connect mode and uses the API instead of CLI.

---

## Troubleshooting

### Tab doesn't appear
- Check TAB_GROUPS includes "1password"
- Hard refresh browser (Ctrl+Shift+R)
- Check browser console for errors

### "unknown method" error
- Ensure 1password.ts is in server-methods/
- Ensure import and spread added to server-methods.ts
- Rebuild backend: `pnpm build`

### CLI not working
- Install: `brew install 1password-cli`
- Enable CLI integration in 1Password app settings

### Sign-in fails
- Unlock 1Password app first
- Run `op signin` in terminal to authorize


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "1password-ui",
  "displayName": "1Password Web UI",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770829019431,
    "commit": "https://github.com/openclaw/skills/commit/cf8d4452c042d1f1c7238bf0df92bf8e60762a05"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "1password-ui",
  "version": "1.1.0",
  "description": "1Password UI tab for OpenClaw dashboard - manage secrets and credential mappings",
  "author": "OpenClaw Community",
  "license": "MIT",
  "clawdbot": {
    "type": "skill",
    "emoji": "🔐",
    "category": "tools",
    "tags": ["1password", "secrets", "vault", "credentials", "security", "oauth", "ui"],
    "requires": {
      "clawdbot": ">=2026.1.0"
    },
    "provides": {
      "ui": ["1password"],
      "rpc": [
        "1password.status",
        "1password.signin",
        "1password.signout",
        "1password.vaults",
        "1password.items",
        "1password.getItem",
        "1password.readSecret",
        "1password.mappings.list",
        "1password.mappings.set",
        "1password.mappings.delete",
        "1password.mappings.test"
      ]
    },
    "capabilities": {
      "credential_read": {
        "description": "Reads secrets from 1Password via CLI or Connect API when requested by skills",
        "mitigation": "Secrets only read on explicit request, never exposed to UI"
      },
      "mapping_storage": {
        "description": "Stores skill→1Password mappings in ~/clawd/config/1password-mappings.json",
        "paths": ["~/clawd/config/1password-mappings.json"],
        "mitigation": "File contains references only (item/vault names), not actual secrets"
      },
      "external_api": {
        "description": "Calls 1Password Connect API if configured (Docker mode)",
        "mitigation": "Only connects to user-configured OP_CONNECT_HOST"
      }
    },
    "securityNotes": {
      "secret_handling": "The UI never calls readSecret. However, readSecret IS available via gateway RPC for skill use. Security relies on: (1) user being signed into 1Password, (2) gateway being loopback-only.",
      "mapping_file": "Contains item/vault/field references, not actual credential values.",
      "cli_auth": "Uses 1Password app integration for biometric auth when available.",
      "gateway_exposure": "All 1password.* methods are gateway RPC calls. Protect your gateway accordingly."
    },
    "installWarnings": [
      "Requires code changes to OpenClaw source (see INSTALL_INSTRUCTIONS.md)",
      "CLI mode requires 1Password desktop app with CLI integration enabled",
      "Docker mode requires 1Password Connect server deployment"
    ]
  },
  "files": [
    "SKILL.md",
    "INSTALL_INSTRUCTIONS.md",
    "CHANGELOG.md",
    "reference/1password-backend.ts",
    "reference/1password-views.ts",
    "reference/1password-settings.ts",
    "reference/1password-plugin.ts",
    "scripts/op-helper.py"
  ],
  "homepage": "https://clawhub.ai/skills/1password-ui",
  "repository": "https://github.com/clawdbot/skills"
}
```

### reference/1password-backend.ts

```typescript
/**
 * 1Password UI - Gateway RPC Handlers
 * 
 * Provides backend methods for the 1Password UI tab.
 * Supports both CLI (op) and Connect API modes.
 * 
 * Place at: src/gateway/server-methods/1password.ts
 */

import { exec, spawn } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";
import * as os from "node:os";
import { promisify } from "node:util";

import type { GatewayRequestHandlers } from "./types.js";

const execAsync = promisify(exec);

// Config paths
const CONFIG_DIR = path.join(os.homedir(), "clawd", "config");
const MAPPINGS_FILE = path.join(CONFIG_DIR, "1password-mappings.json");

// Connect API config (for Docker mode)
const OP_CONNECT_HOST = process.env.OP_CONNECT_HOST;
const OP_CONNECT_TOKEN = process.env.OP_CONNECT_TOKEN;

// Session state (in-memory, per gateway process)
let sessionState: {
  signedIn: boolean;
  account?: string;
  email?: string;
  lastCheck?: number;
} = { signedIn: false };

// ============================================
// Helpers
// ============================================

function isConnectMode(): boolean {
  return !!(OP_CONNECT_HOST && OP_CONNECT_TOKEN);
}

function which(cmd: string): string | null {
  const paths = (process.env.PATH || "").split(path.delimiter);
  for (const dir of paths) {
    const fullPath = path.join(dir, cmd);
    try {
      fs.accessSync(fullPath, fs.constants.X_OK);
      return fullPath;
    } catch {
      // continue
    }
  }
  return null;
}

async function opCommand(args: string[], timeout = 30000): Promise<{ stdout: string; stderr: string }> {
  const opPath = which("op");
  if (!opPath) {
    throw new Error("1Password CLI (op) not found in PATH");
  }

  return execAsync(`"${opPath}" ${args.join(" ")}`, { timeout });
}

async function connectApiCall(
  method: string,
  endpoint: string,
  body?: unknown
): Promise<unknown> {
  if (!OP_CONNECT_HOST || !OP_CONNECT_TOKEN) {
    throw new Error("1Password Connect not configured");
  }

  const url = `${OP_CONNECT_HOST}/v1${endpoint}`;
  const response = await fetch(url, {
    method,
    headers: {
      Authorization: `Bearer ${OP_CONNECT_TOKEN}`,
      "Content-Type": "application/json",
    },
    body: body ? JSON.stringify(body) : undefined,
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(`Connect API error ${response.status}: ${text}`);
  }

  return response.json();
}

function readMappings(): Record<string, {
  item: string;
  vault: string;
  fields: Record<string, string>;
}> {
  try {
    if (fs.existsSync(MAPPINGS_FILE)) {
      return JSON.parse(fs.readFileSync(MAPPINGS_FILE, "utf-8"));
    }
  } catch {
    // ignore
  }
  return {};
}

function writeMappings(mappings: Record<string, unknown>): void {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true });
  }
  fs.writeFileSync(MAPPINGS_FILE, JSON.stringify(mappings, null, 2), { mode: 0o600 });
}

// ============================================
// CLI Mode Functions
// ============================================

async function checkCliStatus(): Promise<{
  installed: boolean;
  signedIn: boolean;
  account?: string;
  email?: string;
}> {
  const opPath = which("op");
  if (!opPath) {
    return { installed: false, signedIn: false };
  }

  try {
    const { stdout } = await opCommand(["whoami", "--format=json"], 5000);
    const info = JSON.parse(stdout);
    sessionState = {
      signedIn: true,
      account: info.account_uuid || info.url,
      email: info.email,
      lastCheck: Date.now(),
    };
    return {
      installed: true,
      signedIn: true,
      account: info.url || info.account_uuid,
      email: info.email,
    };
  } catch {
    sessionState = { signedIn: false };
    return { installed: true, signedIn: false };
  }
}

async function cliSignin(account?: string): Promise<{ success: boolean; error?: string }> {
  try {
    // Attempt non-interactive signin (relies on 1Password app integration)
    const args = ["signin"];
    if (account) args.push("--account", account);
    args.push("--force"); // Don't output eval script, just authenticate

    await opCommand(args, 60000);
    
    // Verify it worked
    const status = await checkCliStatus();
    if (status.signedIn) {
      return { success: true };
    }
    return { success: false, error: "Sign-in completed but verification failed" };
  } catch (e) {
    const msg = e instanceof Error ? e.message : String(e);
    
    // Check for specific error patterns
    if (msg.includes("authorization denied") || msg.includes("user interaction")) {
      return {
        success: false,
        error: "Authorization required. Please authorize in the 1Password app, or run 'op signin' in a terminal.",
      };
    }
    
    return { success: false, error: msg };
  }
}

async function cliSignout(): Promise<{ success: boolean }> {
  try {
    await opCommand(["signout"], 5000);
  } catch {
    // Ignore errors, just clear state
  }
  sessionState = { signedIn: false };
  return { success: true };
}

async function cliListVaults(): Promise<Array<{ id: string; name: string }>> {
  const { stdout } = await opCommand(["vault", "list", "--format=json"]);
  return JSON.parse(stdout);
}

async function cliListItems(vault?: string, category?: string): Promise<Array<{
  id: string;
  title: string;
  category: string;
  vault: { id: string; name: string };
}>> {
  const args = ["item", "list", "--format=json"];
  if (vault) args.push("--vault", vault);
  if (category) args.push("--categories", category);
  
  const { stdout } = await opCommand(args);
  return JSON.parse(stdout);
}

async function cliGetItem(itemRef: string, vault?: string): Promise<{
  id: string;
  title: string;
  category: string;
  fields: Array<{ id: string; label: string; type: string; value?: string }>;
}> {
  const args = ["item", "get", itemRef, "--format=json"];
  if (vault) args.push("--vault", vault);
  
  const { stdout } = await opCommand(args);
  const item = JSON.parse(stdout);
  
  // Strip values from fields for safety (only return structure)
  const safeFields = (item.fields || []).map((f: { id: string; label: string; type: string }) => ({
    id: f.id,
    label: f.label,
    type: f.type,
    // value intentionally omitted
  }));
  
  return {
    id: item.id,
    title: item.title,
    category: item.category,
    fields: safeFields,
  };
}

async function cliReadSecret(itemRef: string, field: string, vault?: string): Promise<string> {
  const args = ["read", `op://${vault || "Private"}/${itemRef}/${field}`];
  const { stdout } = await opCommand(args, 10000);
  return stdout.trim();
}

// ============================================
// Connect Mode Functions
// ============================================

async function connectListVaults(): Promise<Array<{ id: string; name: string }>> {
  const result = await connectApiCall("GET", "/vaults") as Array<{ id: string; name: string }>;
  return result;
}

async function connectListItems(vaultId: string): Promise<Array<{
  id: string;
  title: string;
  category: string;
  vault: { id: string };
}>> {
  const result = await connectApiCall("GET", `/vaults/${vaultId}/items`) as Array<{
    id: string;
    title: string;
    category: string;
    vault: { id: string };
  }>;
  return result;
}

async function connectGetItem(vaultId: string, itemId: string): Promise<{
  id: string;
  title: string;
  category: string;
  fields: Array<{ id: string; label: string; type: string }>;
}> {
  const result = await connectApiCall("GET", `/vaults/${vaultId}/items/${itemId}`) as {
    id: string;
    title: string;
    category: string;
    fields: Array<{ id: string; label: string; type: string; value?: string }>;
  };
  
  // Strip values
  const safeFields = (result.fields || []).map((f) => ({
    id: f.id,
    label: f.label,
    type: f.type,
  }));
  
  return { ...result, fields: safeFields };
}

async function connectReadSecret(vaultId: string, itemId: string, field: string): Promise<string> {
  const result = await connectApiCall("GET", `/vaults/${vaultId}/items/${itemId}`) as {
    fields: Array<{ id: string; label: string; value?: string }>;
  };
  
  const f = result.fields.find((f) => f.id === field || f.label === field);
  if (!f || !f.value) {
    throw new Error(`Field "${field}" not found or empty`);
  }
  return f.value;
}

// ============================================
// RPC Handlers
// ============================================

export const onePasswordHandlers: GatewayRequestHandlers = {
  "1password.status": async ({ respond }) => {
    try {
      if (isConnectMode()) {
        // Connect mode - just check if we can reach the API
        try {
          await connectListVaults();
          respond(true, {
            mode: "connect",
            connected: true,
            host: OP_CONNECT_HOST,
          }, undefined);
        } catch (e) {
          respond(true, {
            mode: "connect",
            connected: false,
            error: e instanceof Error ? e.message : String(e),
          }, undefined);
        }
        return;
      }

      // CLI mode
      const status = await checkCliStatus();
      respond(true, {
        mode: "cli",
        ...status,
      }, undefined);
    } catch (e) {
      respond(true, {
        mode: "cli",
        installed: false,
        signedIn: false,
        error: e instanceof Error ? e.message : String(e),
      }, undefined);
    }
  },

  "1password.signin": async ({ params, respond }) => {
    try {
      if (isConnectMode()) {
        respond(true, { success: true, message: "Connect mode - no sign-in required" }, undefined);
        return;
      }

      const { account } = params as { account?: string };
      const result = await cliSignin(account);
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.signout": async ({ respond }) => {
    try {
      if (isConnectMode()) {
        respond(true, { success: true, message: "Connect mode - no sign-out needed" }, undefined);
        return;
      }

      const result = await cliSignout();
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.vaults": async ({ respond }) => {
    try {
      let vaults: Array<{ id: string; name: string }>;
      
      if (isConnectMode()) {
        vaults = await connectListVaults();
      } else {
        vaults = await cliListVaults();
      }
      
      respond(true, { vaults }, undefined);
    } catch (e) {
      respond(true, { vaults: [], error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.items": async ({ params, respond }) => {
    try {
      const { vault, category } = params as { vault?: string; category?: string };
      
      let items: Array<{ id: string; title: string; category: string; vault: unknown }>;
      
      if (isConnectMode()) {
        if (!vault) {
          respond(true, { items: [], error: "vault required for Connect mode" }, undefined);
          return;
        }
        items = await connectListItems(vault);
      } else {
        items = await cliListItems(vault, category);
      }
      
      respond(true, { items }, undefined);
    } catch (e) {
      respond(true, { items: [], error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.getItem": async ({ params, respond }) => {
    try {
      const { item, vault } = params as { item: string; vault?: string };
      
      let result: { id: string; title: string; category: string; fields: unknown[] };
      
      if (isConnectMode()) {
        if (!vault) {
          respond(true, { error: "vault required for Connect mode" }, undefined);
          return;
        }
        result = await connectGetItem(vault, item);
      } else {
        result = await cliGetItem(item, vault);
      }
      
      respond(true, result, undefined);
    } catch (e) {
      respond(true, { error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.readSecret": async ({ params, respond }) => {
    // This is backend-only - used by skills, not exposed to UI directly
    try {
      const { item, field, vault } = params as { item: string; field: string; vault?: string };
      
      let value: string;
      
      if (isConnectMode()) {
        if (!vault) {
          respond(true, { error: "vault required for Connect mode" }, undefined);
          return;
        }
        value = await connectReadSecret(vault, item, field);
      } else {
        value = await cliReadSecret(item, field, vault);
      }
      
      respond(true, { value }, undefined);
    } catch (e) {
      respond(true, { error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.mappings.list": async ({ respond }) => {
    try {
      const mappings = readMappings();
      respond(true, { mappings }, undefined);
    } catch (e) {
      respond(true, { mappings: {}, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.mappings.set": async ({ params, respond }) => {
    try {
      const { skillId, item, vault, fields } = params as {
        skillId: string;
        item: string;
        vault: string;
        fields: Record<string, string>;
      };
      
      const mappings = readMappings();
      mappings[skillId] = { item, vault, fields };
      writeMappings(mappings);
      
      respond(true, { success: true }, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.mappings.delete": async ({ params, respond }) => {
    try {
      const { skillId } = params as { skillId: string };
      
      const mappings = readMappings();
      delete mappings[skillId];
      writeMappings(mappings);
      
      respond(true, { success: true }, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },

  "1password.mappings.test": async ({ params, respond }) => {
    try {
      const { skillId } = params as { skillId: string };
      
      const mappings = readMappings();
      const mapping = mappings[skillId];
      
      if (!mapping) {
        respond(true, { success: false, error: "No mapping found for skill" }, undefined);
        return;
      }
      
      // Try to read one field to verify it works
      const firstField = Object.values(mapping.fields)[0];
      if (!firstField) {
        respond(true, { success: false, error: "No fields in mapping" }, undefined);
        return;
      }
      
      if (isConnectMode()) {
        await connectReadSecret(mapping.vault, mapping.item, firstField);
      } else {
        await cliReadSecret(mapping.item, firstField, mapping.vault);
      }
      
      respond(true, { success: true, message: "Mapping verified successfully" }, undefined);
    } catch (e) {
      respond(true, { success: false, error: e instanceof Error ? e.message : String(e) }, undefined);
    }
  },
};
```

### reference/1password-plugin.ts

```typescript
/**
 * 1Password UI - Plugin Registration
 * 
 * Registers the 1Password UI tab using the plugin architecture.
 * 
 * Add this to your plugin's register() function, or create a new plugin.
 * 
 * Example: src/plugins/builtin/1password-ui.ts
 */

import type { ClawdbotPluginApi } from "../../plugins/types.js";

export function register1PasswordUI(api: ClawdbotPluginApi): void {
  // Only register if the API supports UI views
  if (typeof api.registerView !== "function") {
    console.warn("[1password-ui] Plugin architecture not installed - UI view not registered");
    return;
  }

  // Register the 1Password tab under Tools group
  api.registerView({
    id: "1password",
    label: "1Password",
    subtitle: "Manage secrets and credential mappings",
    icon: "key", // or use a custom icon
    group: "Tools",
    position: 10, // After other tool tabs
  });

  console.log("[1password-ui] Registered 1Password UI view");
}

/**
 * Standalone plugin definition (if not adding to existing plugin)
 */
export const onePasswordUIPlugin = {
  id: "1password-ui",
  name: "1Password UI",
  version: "1.0.0",
  description: "1Password integration for OpenClaw Control UI",
  
  register(api: ClawdbotPluginApi): void {
    register1PasswordUI(api);
  },
};
```

### reference/1password-settings.ts

```typescript
/**
 * 1Password UI - Settings/Loading Logic
 * 
 * Add this function to ui/src/ui/app-settings.ts
 * And import GatewayBrowserClient from "./gateway"
 */

import type { GatewayBrowserClient } from "./gateway";

// 1Password status loading
type OnePasswordHost = {
  onePasswordLoading: boolean;
  onePasswordMode: "cli" | "connect" | "unknown";
  onePasswordStatus: {
    installed?: boolean;
    signedIn?: boolean;
    connected?: boolean;
    account?: string;
    email?: string;
    host?: string;
    error?: string;
  };
  onePasswordError: string | null;
  client: GatewayBrowserClient | null;
};

export async function load1PasswordStatus(host: OnePasswordHost): Promise<void> {
  if (!host.client) return;

  host.onePasswordLoading = true;
  host.onePasswordError = null;

  try {
    const result = (await host.client.call("1password.status")) as {
      mode: string;
      installed?: boolean;
      signedIn?: boolean;
      connected?: boolean;
      account?: string;
      email?: string;
      host?: string;
      error?: string;
    };

    host.onePasswordMode = result.mode as "cli" | "connect" | "unknown";
    host.onePasswordStatus = {
      installed: result.installed,
      signedIn: result.signedIn,
      connected: result.connected,
      account: result.account,
      email: result.email,
      host: result.host,
      error: result.error,
    };
  } catch (e) {
    host.onePasswordError = e instanceof Error ? e.message : String(e);
  } finally {
    host.onePasswordLoading = false;
  }
}
```

### reference/1password-views.ts

```typescript
import { html, nothing, type TemplateResult } from "lit";

interface OnePasswordViewState {
  onePasswordLoading: boolean;
  onePasswordMode: "cli" | "connect" | "unknown";
  onePasswordStatus: {
    installed?: boolean;
    signedIn?: boolean;
    connected?: boolean;
    account?: string;
    email?: string;
    host?: string;
    error?: string;
  };
  onePasswordError: string | null;
  onePasswordSigningIn: boolean;
  gatewayClient: { call: (method: string, params?: unknown) => Promise<unknown> } | null;
}

export function renderOnePassword(state: OnePasswordViewState): TemplateResult {
  return html`
    <div class="page-content">
      <div class="section-header">
        <div class="header-info">
          <h2>🔐 1Password</h2>
          <span
            class="status-badge ${state.onePasswordStatus.signedIn || state.onePasswordStatus.connected ? "connected" : "disconnected"}"
          >
            ${state.onePasswordStatus.signedIn || state.onePasswordStatus.connected ? "Connected" : "Not Connected"}
          </span>
          ${state.onePasswordMode === "connect"
            ? html`<span class="mode-badge">Docker/Connect</span>`
            : state.onePasswordMode === "cli"
              ? html`<span class="mode-badge">CLI</span>`
              : nothing}
        </div>
        <div class="header-actions">
          <button @click=${() => loadOnePasswordStatus(state)} ?disabled=${state.onePasswordLoading}>
            Refresh
          </button>
        </div>
      </div>

      ${state.onePasswordLoading
        ? html`<div class="loading">Loading...</div>`
        : renderContent(state)}

      ${state.onePasswordError ? html`<div class="error-banner">${state.onePasswordError}</div>` : nothing}
    </div>
  `;
}

function renderContent(state: OnePasswordViewState): TemplateResult {
  if (state.onePasswordMode === "cli" && state.onePasswordStatus.installed === false) {
    return html`
      <div class="setup-panel">
        <h3>1Password CLI Not Found</h3>
        <p>Install the 1Password CLI to continue:</p>
        <pre><code>brew install 1password-cli</code></pre>
        <p>
          Or download from
          <a href="https://1password.com/downloads/command-line/" target="_blank">1password.com</a>
        </p>
        <button @click=${() => loadOnePasswordStatus(state)}>Check Again</button>
      </div>
    `;
  }

  if (!state.onePasswordStatus.signedIn && !state.onePasswordStatus.connected) {
    return html`
      <div class="setup-panel">
        <h3>Sign In to 1Password</h3>
        <p>Connect your 1Password account to securely manage credentials.</p>

        ${state.onePasswordStatus.error
          ? html`
              <div class="error-message">
                ${state.onePasswordStatus.error}
                ${state.onePasswordStatus.error.includes("authorization")
                  ? html`<p class="hint">Make sure the 1Password app is unlocked and CLI integration is enabled.</p>`
                  : nothing}
              </div>
            `
          : nothing}

        <div class="signin-form">
          <button
            @click=${() => signInOnePassword(state)}
            ?disabled=${state.onePasswordSigningIn}
            class="btn btn--primary"
          >
            ${state.onePasswordSigningIn ? "Signing in..." : "Sign In with 1Password"}
          </button>
        </div>

        <div class="help-text">
          <h4>Requirements</h4>
          <ul>
            <li>1Password desktop app installed and running</li>
            <li>CLI integration enabled: Settings → Developer → "Integrate with 1Password CLI"</li>
          </ul>
        </div>
      </div>
    `;
  }

  return html`
    <div class="connected-content">
      <div class="account-info">
        ${state.onePasswordMode === "connect"
          ? html`
              <span class="label">Connect Server:</span>
              <span class="value">${state.onePasswordStatus.host}</span>
            `
          : html`
              <span class="label">Account:</span>
              <span class="value">${state.onePasswordStatus.account || "Unknown"}</span>
              ${state.onePasswordStatus.email
                ? html`<span class="email">(${state.onePasswordStatus.email})</span>`
                : nothing}
            `}
      </div>

      <div class="section">
        <h3>Credential Mappings</h3>
        <p>Map 1Password items to skill configurations.</p>
        <p class="text-muted">
          Mapping UI coming soon. For now, use the CLI:
          <code>python3 ~/clawd/skills/1password-ui/scripts/op-helper.py status</code>
        </p>
      </div>
    </div>
  `;
}

async function loadOnePasswordStatus(state: OnePasswordViewState): Promise<void> {
  if (!state.gatewayClient) return;

  state.onePasswordLoading = true;
  state.onePasswordError = null;

  try {
    const result = (await state.gatewayClient.call("1password.status")) as {
      mode: string;
      installed?: boolean;
      signedIn?: boolean;
      connected?: boolean;
      account?: string;
      email?: string;
      host?: string;
      error?: string;
    };

    state.onePasswordMode = result.mode as "cli" | "connect" | "unknown";
    state.onePasswordStatus = {
      installed: result.installed,
      signedIn: result.signedIn,
      connected: result.connected,
      account: result.account,
      email: result.email,
      host: result.host,
      error: result.error,
    };
  } catch (e) {
    state.onePasswordError = e instanceof Error ? e.message : String(e);
  } finally {
    state.onePasswordLoading = false;
  }
}

async function signInOnePassword(state: OnePasswordViewState): Promise<void> {
  if (!state.gatewayClient) return;

  state.onePasswordSigningIn = true;
  state.onePasswordError = null;

  try {
    const result = (await state.gatewayClient.call("1password.signin")) as {
      success: boolean;
      error?: string;
    };

    if (result.success) {
      await loadOnePasswordStatus(state);
    } else {
      state.onePasswordError = result.error || "Sign-in failed";
    }
  } catch (e) {
    state.onePasswordError = e instanceof Error ? e.message : String(e);
  } finally {
    state.onePasswordSigningIn = false;
  }
}

export { loadOnePasswordStatus };
```

### scripts/op-helper.py

```python
#!/usr/bin/env python3
"""
1Password Helper Script

Provides a Python bridge for 1Password operations, used by skills
that need to read credentials from 1Password.

Usage:
    # Check status
    python3 op-helper.py status
    
    # Read a secret
    python3 op-helper.py read "Pipedream Connect" "client_secret" --vault Private
    
    # Read with Connect API
    OP_CONNECT_HOST=http://localhost:8080 OP_CONNECT_TOKEN=xxx python3 op-helper.py read ...

Supports both CLI (op) and Connect API modes automatically.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def is_connect_mode() -> bool:
    """Check if 1Password Connect is configured."""
    return bool(os.environ.get("OP_CONNECT_HOST") and os.environ.get("OP_CONNECT_TOKEN"))


def connect_api_call(method: str, endpoint: str, body=None):
    """Make a call to 1Password Connect API."""
    host = os.environ["OP_CONNECT_HOST"].rstrip("/")
    token = os.environ["OP_CONNECT_TOKEN"]
    
    url = f"{host}/v1{endpoint}"
    data = json.dumps(body).encode("utf-8") if body else None
    
    req = Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Content-Type", "application/json")
    
    try:
        with urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except HTTPError as e:
        error_body = e.read().decode("utf-8") if e.fp else str(e)
        raise Exception(f"Connect API error {e.code}: {error_body}")


def op_command(args: list, timeout: int = 30) -> str:
    """Run an op CLI command."""
    op_path = shutil.which("op")
    if not op_path:
        raise Exception("1Password CLI (op) not found in PATH")
    
    result = subprocess.run(
        [op_path] + args,
        capture_output=True,
        text=True,
        timeout=timeout
    )
    
    if result.returncode != 0:
        raise Exception(result.stderr.strip() or f"Command failed with code {result.returncode}")
    
    return result.stdout.strip()


def cmd_status():
    """Check 1Password status."""
    if is_connect_mode():
        try:
            vaults = connect_api_call("GET", "/vaults")
            print(json.dumps({
                "mode": "connect",
                "connected": True,
                "host": os.environ["OP_CONNECT_HOST"],
                "vaults": len(vaults)
            }))
        except Exception as e:
            print(json.dumps({
                "mode": "connect",
                "connected": False,
                "error": str(e)
            }))
    else:
        op_path = shutil.which("op")
        if not op_path:
            print(json.dumps({"mode": "cli", "installed": False, "signedIn": False}))
            return
        
        try:
            output = op_command(["whoami", "--format=json"])
            info = json.loads(output)
            print(json.dumps({
                "mode": "cli",
                "installed": True,
                "signedIn": True,
                "account": info.get("url") or info.get("account_uuid"),
                "email": info.get("email")
            }))
        except Exception as e:
            print(json.dumps({
                "mode": "cli",
                "installed": True,
                "signedIn": False,
                "error": str(e)
            }))


def cmd_read(item: str, field: str, vault: str = None):
    """Read a secret from 1Password."""
    if is_connect_mode():
        # Need to resolve vault and item IDs
        # For simplicity, assume vault is ID and item is title
        if not vault:
            raise Exception("--vault required for Connect mode")
        
        # List items to find by title
        items = connect_api_call("GET", f"/vaults/{vault}/items")
        item_match = next((i for i in items if i["title"] == item), None)
        if not item_match:
            raise Exception(f"Item '{item}' not found in vault")
        
        # Get full item with fields
        full_item = connect_api_call("GET", f"/vaults/{vault}/items/{item_match['id']}")
        
        # Find field
        field_match = next(
            (f for f in full_item.get("fields", []) if f.get("label") == field or f.get("id") == field),
            None
        )
        if not field_match or not field_match.get("value"):
            raise Exception(f"Field '{field}' not found or empty")
        
        print(field_match["value"])
    else:
        vault_path = vault or "Private"
        output = op_command(["read", f"op://{vault_path}/{item}/{field}"])
        print(output)


def cmd_list_vaults():
    """List available vaults."""
    if is_connect_mode():
        vaults = connect_api_call("GET", "/vaults")
        print(json.dumps(vaults))
    else:
        output = op_command(["vault", "list", "--format=json"])
        print(output)


def cmd_list_items(vault: str = None):
    """List items in a vault."""
    if is_connect_mode():
        if not vault:
            raise Exception("--vault required for Connect mode")
        items = connect_api_call("GET", f"/vaults/{vault}/items")
        print(json.dumps(items))
    else:
        args = ["item", "list", "--format=json"]
        if vault:
            args.extend(["--vault", vault])
        output = op_command(args)
        print(output)


def main():
    parser = argparse.ArgumentParser(description="1Password helper for OpenClaw skills")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # status
    subparsers.add_parser("status", help="Check 1Password status")
    
    # read
    read_parser = subparsers.add_parser("read", help="Read a secret")
    read_parser.add_argument("item", help="Item name or ID")
    read_parser.add_argument("field", help="Field name or ID")
    read_parser.add_argument("--vault", "-v", help="Vault name or ID")
    
    # vaults
    subparsers.add_parser("vaults", help="List vaults")
    
    # items
    items_parser = subparsers.add_parser("items", help="List items")
    items_parser.add_argument("--vault", "-v", help="Vault name or ID")
    
    args = parser.parse_args()
    
    try:
        if args.command == "status":
            cmd_status()
        elif args.command == "read":
            cmd_read(args.item, args.field, args.vault)
        elif args.command == "vaults":
            cmd_list_vaults()
        elif args.command == "items":
            cmd_list_items(args.vault)
    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

