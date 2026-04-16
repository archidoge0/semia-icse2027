---
name: apikeys-ui
description: API Keys management UI tab for OpenClaw dashboard. Enter and save API keys directly in the browser without exposing them to the AI agent. Shows which keys are configured, which are missing, and provides secure input fields for each.
version: 1.1.0
author: OpenClaw Community
metadata: {"clawdbot":{"emoji":"🔑","requires":{"clawdbot":">=2026.1.0"},"category":"settings"}}
---

# API Keys UI

Adds an **API Keys** tab to the OpenClaw Control dashboard under **Settings**. Manage your API keys directly in the browser — your keys are saved to the config without ever being sent to the AI agent.

## Features

| Feature | Description |
|---------|-------------|
| **Dynamic Discovery** | Scans entire config for API keys — no hardcoded list |
| **Dashboard Tab** | "API Keys" under Settings in sidebar |
| **Key Status** | See which keys are configured (✓) or missing |
| **Secure Input** | Password fields — keys never displayed after saving |
| **Direct Save** | Keys go straight to config via `config.patch` RPC |
| **Provider Links** | "Get key ↗" buttons for known providers |
| **Clear Keys** | Remove keys from config with one click |
| **Auto-Grouping** | Keys grouped by Environment / Skills / Other |

## Dynamic Key Discovery

The UI **automatically scans your entire config** for API keys. No hardcoded list — if it looks like an API key, it shows up.

### Detection Patterns
Fields matching these patterns are discovered:
- `apiKey`, `api_key`
- `token`, `secret`
- `*_KEY`, `*_TOKEN`, `*_SECRET`

### Where It Looks
- `env.*` — Environment variables
- `skills.entries.*.apiKey` — Skill-specific keys
- `messages.tts.*.apiKey` — TTS provider keys
- Any nested config path

### Known Providers (Enhanced UX)
These get friendly names, descriptions, and "Get key" links:

| Provider | Env Key |
|----------|---------|
| Anthropic | `ANTHROPIC_API_KEY` |
| OpenAI | `OPENAI_API_KEY` |
| Brave Search | `BRAVE_API_KEY` |
| ElevenLabs | `ELEVENLABS_API_KEY` |
| Google | `GOOGLE_API_KEY` |
| Deepgram | `DEEPGRAM_API_KEY` |
| OpenRouter | `OPENROUTER_API_KEY` |
| Groq | `GROQ_API_KEY` |
| Fireworks | `FIREWORKS_API_KEY` |
| Mistral | `MISTRAL_API_KEY` |
| xAI | `XAI_API_KEY` |
| Perplexity | `PERPLEXITY_API_KEY` |
| GitHub | `GITHUB_TOKEN` |

Unknown keys still appear — they just get auto-generated names from their config path.

## Security Model

```
┌─────────────────────────────────────────────────────────┐
│  Browser                                                │
│  ┌─────────────────────────────────────────────────┐   │
│  │  API Keys Tab                                    │   │
│  │  ┌─────────────────────────────────────────┐    │   │
│  │  │ OpenAI: [••••••••••] [Save] [Clear]     │    │   │
│  │  │ Anthropic: [        ] [Save]            │    │   │
│  │  └─────────────────────────────────────────┘    │   │
│  └─────────────────────────────────────────────────┘   │
│                           │                             │
│                           ▼ (direct RPC, not via agent) │
└───────────────────────────┼─────────────────────────────┘
                            │
                    ┌───────▼───────┐
                    │   Gateway     │
                    │ config.patch  │
                    └───────┬───────┘
                            │
                    ┌───────▼───────┐
                    │ clawdbot.json │
                    └───────────────┘
```

**Key point:** The AI agent **never sees your API keys**. The browser talks directly to the gateway, which writes to the config file.

## Agent Installation Prompt

```
Install the apikeys-ui skill.

The skill is at: ~/clawd/skills/apikeys-ui/
Follow INSTALL_INSTRUCTIONS.md step by step.

Summary of changes needed:
1. Copy apikeys-views.ts to ui/src/ui/views/apikeys.ts
2. Copy apikeys-controller.ts to ui/src/ui/controllers/apikeys.ts
3. Add "apikeys" tab to navigation.ts (TAB_GROUPS, Tab type, TAB_PATHS, icon, title, subtitle)
4. Add state variables to app.ts
5. Add view rendering to app-render.ts
6. Add tab loading to app-settings.ts
7. Build and restart: pnpm ui:build && clawdbot gateway restart
```

## Files Included

```
apikeys-ui/
├── SKILL.md                      # This file
├── INSTALL_INSTRUCTIONS.md       # Step-by-step installation
└── reference/
    ├── apikeys-views.ts          # UI view (Lit templates)
    └── apikeys-controller.ts     # State management & RPC calls
```

## How It Works

1. **Controller** (`apikeys-controller.ts`):
   - `scanForKeys()` — recursively walks config, finds fields matching key patterns
   - `loadApiKeys()` — fetches config, scans it, adds common missing env keys
   - `saveApiKey()` — builds nested patch object, writes via `config.patch` RPC
   - `clearApiKey()` — patches key to `null`
   - `KNOWN_PROVIDERS` — metadata (names, descriptions, docs URLs) for recognized keys

2. **View** (`apikeys-views.ts`):
   - Groups keys by category (env / skills / other)
   - Renders password inputs with save/clear buttons
   - Shows masked preview for configured keys
   - "Get key ↗" links for known providers

3. **Security**:
   - Keys entered in browser go directly to gateway via WebSocket
   - AI agent never sees the key values
   - Only masked previews shown in UI (first 4 + last 4 chars)

## Changelog

### v1.1.0
- **Dynamic key discovery** — scans entire config instead of hardcoded list
- Auto-grouping by category (Environment / Skills / Other)
- Refresh button for full page reload
- Common env keys shown even if not configured

### v1.0.0
- Initial release
- Hardcoded provider slots
- Save/Clear functionality

## [Additional Markdown]

### INSTALL_INSTRUCTIONS.md

# API Keys UI - Installation Instructions

This skill adds an **API Keys** tab to the OpenClaw Control dashboard under **Settings**.

## Prerequisites

✅ **OpenClaw v2026.1.0+** with source access at `~/clawdbot`

---

## Installation Steps

### Step 1: Copy View File

**Copy to:** `ui/src/ui/views/apikeys.ts`

```bash
cp ~/clawd/skills/apikeys-ui/reference/apikeys-views.ts ~/clawdbot/ui/src/ui/views/apikeys.ts
```

### Step 2: Copy Controller File

**Copy to:** `ui/src/ui/controllers/apikeys.ts`

```bash
cp ~/clawd/skills/apikeys-ui/reference/apikeys-controller.ts ~/clawdbot/ui/src/ui/controllers/apikeys.ts
```

### Step 3: Add Navigation Tab

**File:** `ui/src/ui/navigation.ts`

1. Add to Settings group in `TAB_GROUPS` (put it first in Settings):
```typescript
  { label: "Settings", tabs: ["apikeys", "config", "debug", "logs"] },
```

2. Add to `Tab` type union:
```typescript
  | "apikeys"
```

3. Add to `TAB_PATHS`:
```typescript
  apikeys: "/apikeys",
```

4. Add to `iconForTab` switch:
```typescript
    case "apikeys":
      return "key";
```

5. Add to `titleForTab` switch:
```typescript
    case "apikeys":
      return "API Keys";
```

6. Add to `subtitleForTab` switch:
```typescript
    case "apikeys":
      return "Manage API keys for AI providers, search, TTS, and embeddings.";
```

### Step 4: Add App State

**File:** `ui/src/ui/app.ts`

Add these state variables in the ClawdApp class:

```typescript
  // API Keys state
  @state() apikeysLoading = false;
  @state() apikeysError: string | null = null;
  @state() apikeysKeys: import("./views/apikeys.js").ApiKeyStatus[] = [];
  @state() apikeysEdits: Record<string, string> = {};
  @state() apikeysBusyKey: string | null = null;
  @state() apikeysMessage: { kind: "success" | "error"; text: string } | null = null;
  @state() apikeysConfigHash: string | null = null;
```

### Step 5: Add View Rendering

**File:** `ui/src/ui/app-render.ts`

1. Add import near the top:
```typescript
import { renderApiKeys } from "./views/apikeys.js";
import {
  loadApiKeys,
  updateApiKeyEdit,
  saveApiKey,
  clearApiKey,
} from "./controllers/apikeys.js";
```

2. Add rendering in the main content area (look for similar tab conditionals):
```typescript
        ${state.tab === "apikeys"
          ? renderApiKeys({
              loading: state.apikeysLoading ?? false,
              error: state.apikeysError ?? null,
              keys: state.apikeysKeys ?? [],
              edits: state.apikeysEdits ?? {},
              busyKey: state.apikeysBusyKey ?? null,
              message: state.apikeysMessage ?? null,
              onRefresh: () => loadApiKeys(state),
              onEdit: (keyId, value) => updateApiKeyEdit(state, keyId, value),
              onSave: (keyId) => saveApiKey(state, keyId),
              onClear: (keyId) => clearApiKey(state, keyId),
            })
          : nothing}
```

### Step 6: Add Tab Loading

**File:** `ui/src/ui/app-settings.ts`

1. Add import:
```typescript
import { loadApiKeys } from "./controllers/apikeys.js";
```

2. Add the loading logic in `refreshActiveTab` function:
```typescript
  if (host.tab === "apikeys") {
    await loadApiKeys(host);
  }
```

### Step 7: Build and Test

```bash
cd ~/clawdbot

# Build UI
pnpm ui:build

# Restart gateway
clawdbot gateway restart
```

### Step 8: Verify Installation

1. Open the OpenClaw dashboard
2. Look in sidebar under **Settings**
3. Click **API Keys** tab
4. Should see list of 13 providers with status indicators

---

## Quick Copy Commands

```bash
# Step 1-2: Copy files
cp ~/clawd/skills/apikeys-ui/reference/apikeys-views.ts ~/clawdbot/ui/src/ui/views/apikeys.ts
cp ~/clawd/skills/apikeys-ui/reference/apikeys-controller.ts ~/clawdbot/ui/src/ui/controllers/apikeys.ts

# Step 7: Build
cd ~/clawdbot && pnpm ui:build && clawdbot gateway restart
```

Steps 3-6 require code edits as documented above.

---

## Troubleshooting

### Tab doesn't appear
- Check TAB_GROUPS includes "apikeys" in Settings group
- Hard refresh browser (Ctrl+Shift+R)
- Check browser console for errors

### Keys not loading
- Check that `config.get` RPC works: Debug → RPC → `config.get`
- Check browser console for errors

### Key not saving
- Check gateway logs: `clawdbot logs --follow`
- Try manual: `clawdbot config patch '{"env":{"TEST":"value"}}'`

### Build errors
- Check TypeScript errors in terminal
- Make sure all imports use `.js` extension
- Run `pnpm typecheck` to see all errors


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "api-key-ui-tab",
  "displayName": "API Key UI",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771170848211,
    "commit": "https://github.com/openclaw/skills/commit/2e24c4671ad7da9af8c4c15ffc91b79bffb1036f"
  },
  "history": []
}
```

### reference/apikeys-controller.ts

```typescript
import type { GatewayBrowserClient } from "../gateway";

export type DiscoveredKey = {
  id: string;
  path: string[];
  pathStr: string;
  name: string;
  description: string;
  configured: boolean;
  maskedValue?: string;
  docsUrl?: string;
  provider?: string;
};

export type ApiKeysState = {
  client: GatewayBrowserClient | null;
  connected: boolean;
  apikeysLoading?: boolean;
  apikeysError?: string | null;
  apikeysKeys?: DiscoveredKey[];
  apikeysEdits?: Record<string, string>;
  apikeysBusyKey?: string | null;
  apikeysMessage?: { kind: "success" | "error"; text: string } | null;
  apikeysConfigHash?: string | null;
  apikeysRefreshSuccess?: boolean;
};

/**
 * Known provider metadata for better UX on recognized keys
 */
const KNOWN_PROVIDERS: Record<string, { name: string; description: string; docsUrl?: string }> = {
  // env keys
  "ANTHROPIC_API_KEY": { name: "Anthropic", description: "Claude models", docsUrl: "https://console.anthropic.com/settings/keys" },
  "OPENAI_API_KEY": { name: "OpenAI", description: "GPT, Whisper, DALL-E, embeddings", docsUrl: "https://platform.openai.com/api-keys" },
  "BRAVE_API_KEY": { name: "Brave Search", description: "Web search API", docsUrl: "https://brave.com/search/api/" },
  "DEEPGRAM_API_KEY": { name: "Deepgram", description: "Speech-to-text", docsUrl: "https://console.deepgram.com/" },
  "GOOGLE_API_KEY": { name: "Google", description: "Gemini models, Google APIs", docsUrl: "https://aistudio.google.com/apikey" },
  "ELEVENLABS_API_KEY": { name: "ElevenLabs", description: "Text-to-speech", docsUrl: "https://elevenlabs.io/app/settings/api-keys" },
  "OPENROUTER_API_KEY": { name: "OpenRouter", description: "Multi-provider LLM access", docsUrl: "https://openrouter.ai/settings/keys" },
  "GROQ_API_KEY": { name: "Groq", description: "Fast Llama/Mixtral inference", docsUrl: "https://console.groq.com/keys" },
  "FIREWORKS_API_KEY": { name: "Fireworks AI", description: "Open-source model inference", docsUrl: "https://fireworks.ai/account/api-keys" },
  "MISTRAL_API_KEY": { name: "Mistral AI", description: "Mistral models", docsUrl: "https://console.mistral.ai/api-keys/" },
  "XAI_API_KEY": { name: "xAI (Grok)", description: "Grok models", docsUrl: "https://console.x.ai/" },
  "PERPLEXITY_API_KEY": { name: "Perplexity", description: "AI-powered search", docsUrl: "https://www.perplexity.ai/settings/api" },
  "GITHUB_TOKEN": { name: "GitHub", description: "GitHub API access", docsUrl: "https://github.com/settings/tokens" },
  // Common nested paths
  "elevenlabs": { name: "ElevenLabs", description: "Text-to-speech", docsUrl: "https://elevenlabs.io/app/settings/api-keys" },
  "openai": { name: "OpenAI", description: "GPT, Whisper, DALL-E", docsUrl: "https://platform.openai.com/api-keys" },
  "anthropic": { name: "Anthropic", description: "Claude models", docsUrl: "https://console.anthropic.com/settings/keys" },
  "deepgram": { name: "Deepgram", description: "Speech-to-text", docsUrl: "https://console.deepgram.com/" },
  "sag": { name: "ElevenLabs (sag)", description: "TTS skill", docsUrl: "https://elevenlabs.io/app/settings/api-keys" },
  "openai-whisper-api": { name: "OpenAI Whisper", description: "Transcription skill", docsUrl: "https://platform.openai.com/api-keys" },
  "openai-image-gen": { name: "OpenAI Images", description: "DALL-E skill", docsUrl: "https://platform.openai.com/api-keys" },
  "deepgram-streaming": { name: "Deepgram Streaming", description: "Live transcription", docsUrl: "https://console.deepgram.com/" },
};

/**
 * Patterns that indicate an API key field
 */
const KEY_PATTERNS = [
  /apiKey$/i,
  /api_key$/i,
  /^token$/i,
  /secret$/i,
  /_KEY$/,
  /_TOKEN$/,
  /_SECRET$/,
];

/**
 * Paths to skip when scanning (not API keys)
 */
const SKIP_PATHS = [
  "meta",
  "wizard",
  "update",
  "browser",
  "auth.profiles",
  "gateway.auth.token", // Gateway auth token is not an API key
  "channels.telegram.botToken", // Bot tokens handled separately
  "channels.discord.token",
];

/**
 * Check if a field name looks like an API key
 */
function isKeyField(fieldName: string): boolean {
  return KEY_PATTERNS.some(pattern => pattern.test(fieldName));
}

/**
 * Check if a path should be skipped
 */
function shouldSkipPath(path: string[]): boolean {
  const pathStr = path.join(".");
  return SKIP_PATHS.some(skip => pathStr.startsWith(skip));
}

/**
 * Mask an API key for display
 */
function maskKey(key: string): string {
  if (!key || key.length <= 8) return "••••••••";
  return `${key.slice(0, 4)}...${key.slice(-4)}`;
}

/**
 * Generate a human-readable name from a path
 */
function generateName(path: string[]): string {
  // Check for known provider in path
  for (const segment of path) {
    const known = KNOWN_PROVIDERS[segment];
    if (known) return known.name;
  }
  
  // For env keys like ANTHROPIC_API_KEY
  if (path[0] === "env" && path[1]) {
    const known = KNOWN_PROVIDERS[path[1]];
    if (known) return known.name;
    // Convert SOME_API_KEY to "Some"
    return path[1].replace(/_API_KEY$|_KEY$|_TOKEN$|_SECRET$/i, "").split("_").map(
      w => w.charAt(0).toUpperCase() + w.slice(1).toLowerCase()
    ).join(" ");
  }
  
  // For skill keys like skills.entries.sag.apiKey
  if (path[0] === "skills" && path[1] === "entries" && path[2]) {
    const known = KNOWN_PROVIDERS[path[2]];
    if (known) return known.name;
    return `Skill: ${path[2]}`;
  }
  
  // For nested paths like messages.tts.elevenlabs.apiKey
  const secondToLast = path[path.length - 2];
  if (secondToLast) {
    const known = KNOWN_PROVIDERS[secondToLast];
    if (known) return known.name;
    return secondToLast.charAt(0).toUpperCase() + secondToLast.slice(1);
  }
  
  return path.join(".");
}

/**
 * Generate description from path
 */
function generateDescription(path: string[]): string {
  // Check known providers
  for (const segment of path) {
    const known = KNOWN_PROVIDERS[segment];
    if (known) return known.description;
  }
  if (path[0] === "env" && path[1]) {
    const known = KNOWN_PROVIDERS[path[1]];
    if (known) return known.description;
  }
  
  // Generate from path
  if (path[0] === "skills" && path[1] === "entries") {
    return `API key for ${path[2]} skill`;
  }
  if (path[0] === "env") {
    return `Environment variable`;
  }
  return `Config: ${path.slice(0, -1).join(".")}`;
}

/**
 * Get docs URL if known
 */
function getDocsUrl(path: string[]): string | undefined {
  for (const segment of path) {
    const known = KNOWN_PROVIDERS[segment];
    if (known?.docsUrl) return known.docsUrl;
  }
  if (path[0] === "env" && path[1]) {
    const known = KNOWN_PROVIDERS[path[1]];
    if (known?.docsUrl) return known.docsUrl;
  }
  return undefined;
}

/**
 * Recursively scan config for API keys
 */
function scanForKeys(
  obj: Record<string, unknown>,
  path: string[] = [],
  results: DiscoveredKey[] = []
): DiscoveredKey[] {
  if (!obj || typeof obj !== "object") return results;
  
  for (const [key, value] of Object.entries(obj)) {
    const currentPath = [...path, key];
    
    // Skip certain paths
    if (shouldSkipPath(currentPath)) continue;
    
    // Check if this field is an API key
    if (isKeyField(key)) {
      const pathStr = currentPath.join(".");
      const hasValue = typeof value === "string" && value.length > 0;
      
      results.push({
        id: pathStr,
        path: currentPath,
        pathStr,
        name: generateName(currentPath),
        description: generateDescription(currentPath),
        configured: hasValue,
        maskedValue: hasValue ? maskKey(value as string) : undefined,
        docsUrl: getDocsUrl(currentPath),
      });
    }
    
    // Recurse into objects (but not arrays)
    if (value && typeof value === "object" && !Array.isArray(value)) {
      scanForKeys(value as Record<string, unknown>, currentPath, results);
    }
  }
  
  return results;
}

/**
 * Add common env keys that might not exist yet
 */
function addMissingCommonKeys(keys: DiscoveredKey[], config: Record<string, unknown>): DiscoveredKey[] {
  const existingEnvKeys = new Set(
    keys.filter(k => k.path[0] === "env").map(k => k.path[1])
  );
  
  const commonEnvKeys = [
    "ANTHROPIC_API_KEY",
    "OPENAI_API_KEY", 
    "BRAVE_API_KEY",
    "DEEPGRAM_API_KEY",
    "GOOGLE_API_KEY",
    "ELEVENLABS_API_KEY",
    "GITHUB_TOKEN",
  ];
  
  for (const envKey of commonEnvKeys) {
    if (!existingEnvKeys.has(envKey)) {
      const path = ["env", envKey];
      const known = KNOWN_PROVIDERS[envKey];
      keys.push({
        id: path.join("."),
        path,
        pathStr: path.join("."),
        name: known?.name || envKey,
        description: known?.description || "Not configured",
        configured: false,
        docsUrl: known?.docsUrl,
      });
    }
  }
  
  return keys;
}

/**
 * Sort keys: configured first, then by name
 */
function sortKeys(keys: DiscoveredKey[]): DiscoveredKey[] {
  return keys.sort((a, b) => {
    // Env keys first
    const aIsEnv = a.path[0] === "env" ? 0 : 1;
    const bIsEnv = b.path[0] === "env" ? 0 : 1;
    if (aIsEnv !== bIsEnv) return aIsEnv - bIsEnv;
    
    // Then by name
    return a.name.localeCompare(b.name);
  });
}

/**
 * Load API keys by scanning the config
 */
export async function loadApiKeys(state: ApiKeysState): Promise<void> {
  if (!state.client || !state.connected) return;

  state.apikeysError = null;

  try {
    const configRes = (await state.client.request("config.get", {})) as {
      config?: Record<string, unknown>;
      hash?: string;
    } | null;

    const config = configRes?.config ?? {};
    state.apikeysConfigHash = configRes?.hash || null;

    // Scan config for all API keys
    let keys = scanForKeys(config);
    
    // Add common keys that might not exist
    keys = addMissingCommonKeys(keys, config);
    
    // Sort keys
    keys = sortKeys(keys);

    state.apikeysKeys = keys;
    state.apikeysError = null;
    state.apikeysLoading = false;
    state.apikeysRefreshSuccess = true;
    
    // Clear success indicator after 2 seconds
    setTimeout(() => {
      state.apikeysRefreshSuccess = false;
    }, 2000);
  } catch (err) {
    state.apikeysError = err instanceof Error ? err.message : String(err);
    state.apikeysLoading = false;
  }
}

/**
 * Update edit buffer
 */
export function updateApiKeyEdit(
  state: ApiKeysState,
  keyId: string,
  value: string
): void {
  state.apikeysEdits = { ...(state.apikeysEdits ?? {}), [keyId]: value };
}

/**
 * Build nested patch object from path
 */
function buildPatch(path: string[], value: unknown): Record<string, unknown> {
  if (path.length === 0) return {};
  if (path.length === 1) return { [path[0]]: value };

  const result: Record<string, unknown> = {};
  let current = result;

  for (let i = 0; i < path.length - 1; i++) {
    current[path[i]] = {};
    current = current[path[i]] as Record<string, unknown>;
  }

  current[path[path.length - 1]] = value;
  return result;
}

/**
 * Save an API key
 */
export async function saveApiKey(state: ApiKeysState, keyId: string): Promise<void> {
  if (!state.client || !state.connected) return;

  const key = state.apikeysKeys?.find(k => k.id === keyId);
  if (!key) return;

  const value = state.apikeysEdits?.[keyId];
  if (!value || value.trim().length === 0) return;

  state.apikeysBusyKey = keyId;
  state.apikeysError = null;
  state.apikeysMessage = null;

  try {
    const patch = buildPatch(key.path, value.trim());

    await state.client.request("config.patch", {
      raw: JSON.stringify(patch),
      baseHash: state.apikeysConfigHash || undefined,
    });

    // Clear edit buffer
    const edits = { ...(state.apikeysEdits ?? {}) };
    delete edits[keyId];
    state.apikeysEdits = edits;

    state.apikeysMessage = {
      kind: "success",
      text: `${key.name} saved successfully.`,
    };

    // Reload after gateway restart
    setTimeout(() => loadApiKeys(state), 2500);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    state.apikeysError = message;
    state.apikeysMessage = {
      kind: "error",
      text: `Failed to save ${key.name}: ${message}`,
    };
  } finally {
    state.apikeysBusyKey = null;
  }
}

/**
 * Clear an API key
 */
export async function clearApiKey(state: ApiKeysState, keyId: string): Promise<void> {
  if (!state.client || !state.connected) return;

  const key = state.apikeysKeys?.find(k => k.id === keyId);
  if (!key) return;

  state.apikeysBusyKey = keyId;
  state.apikeysError = null;
  state.apikeysMessage = null;

  try {
    const patch = buildPatch(key.path, null);

    await state.client.request("config.patch", {
      raw: JSON.stringify(patch),
      baseHash: state.apikeysConfigHash || undefined,
    });

    state.apikeysMessage = {
      kind: "success",
      text: `${key.name} removed.`,
    };

    // Reload after gateway restart
    setTimeout(() => loadApiKeys(state), 2500);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    state.apikeysError = message;
    state.apikeysMessage = {
      kind: "error",
      text: `Failed to clear ${key.name}: ${message}`,
    };
  } finally {
    state.apikeysBusyKey = null;
  }
}
```

### reference/apikeys-views.ts

```typescript
import { html, nothing } from "lit";
import type { DiscoveredKey } from "../controllers/apikeys.js";

export type ApiKeysProps = {
  error: string | null;
  keys: DiscoveredKey[];
  edits: Record<string, string>;
  busyKey: string | null;
  message: { kind: "success" | "error"; text: string } | null;
  loading?: boolean;
  onEdit: (keyId: string, value: string) => void;
  onSave: (keyId: string) => void;
  onClear: (keyId: string) => void;
  onRefresh?: () => void;
};

export function renderApiKeys(props: ApiKeysProps) {
  // Group keys by category
  const envKeys = props.keys.filter(k => k.path[0] === "env");
  const skillKeys = props.keys.filter(k => k.path[0] === "skills");
  const otherKeys = props.keys.filter(k => k.path[0] !== "env" && k.path[0] !== "skills");

  const configuredCount = props.keys.filter(k => k.configured).length;
  const totalCount = props.keys.length;

  return html`
    <section class="card">
      <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 12px;">
        <div style="flex: 1; min-width: 200px;">
          <div class="card-title">API Keys</div>
          <div class="card-sub">
            Dynamically discovered from your config. ${configuredCount}/${totalCount} configured.
          </div>
        </div>
        <button
          class="btn"
          @click=${() => window.location.reload()}
          title="Refresh page"
        >
          ↻ Refresh
        </button>
      </div>

      ${props.error
        ? html`<div class="callout danger" style="margin-top: 12px;">${props.error}</div>`
        : nothing}

      ${props.message
        ? html`<div class="callout ${props.message.kind === "error" ? "danger" : "success"}" style="margin-top: 12px;">
            ${props.message.text}
          </div>`
        : nothing}

      ${props.loading
        ? html`<div style="padding: 24px; text-align: center; opacity: 0.6;">Scanning config for API keys...</div>`
        : html`
            ${envKeys.length > 0 ? html`
              <div style="margin-top: 20px;">
                <div class="section-label">Environment Keys</div>
                <div class="list">
                  ${envKeys.map((key) => renderKeyCard(key, props))}
                </div>
              </div>
            ` : nothing}

            ${skillKeys.length > 0 ? html`
              <div style="margin-top: 20px;">
                <div class="section-label">Skill Keys</div>
                <div class="list">
                  ${skillKeys.map((key) => renderKeyCard(key, props))}
                </div>
              </div>
            ` : nothing}

            ${otherKeys.length > 0 ? html`
              <div style="margin-top: 20px;">
                <div class="section-label">Other Keys</div>
                <div class="list">
                  ${otherKeys.map((key) => renderKeyCard(key, props))}
                </div>
              </div>
            ` : nothing}
          `}
    </section>

    <section class="card" style="margin-top: 24px;">
      <div class="card-title">About API Keys</div>
      <div class="card-sub" style="margin-top: 8px;">
        <p>This page automatically scans your config file for API keys, tokens, and secrets.</p>
        <p style="margin-top: 8px;">Keys are stored in <code>~/.clawdbot/clawdbot.json</code> and are never transmitted outside your machine except to their respective providers.</p>
        <p style="margin-top: 8px;">The AI agent <strong>never sees your keys</strong> — this UI writes directly to the config file.</p>
      </div>
    </section>

    <style>
      .section-label {
        font-size: 12px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        opacity: 0.6;
        margin-bottom: 8px;
        padding-left: 4px;
      }
    </style>
  `;
}

function renderKeyCard(key: DiscoveredKey, props: ApiKeysProps) {
  const busy = props.busyKey === key.id;
  const editValue = props.edits[key.id] ?? "";
  const hasEdit = editValue.length > 0;

  return html`
    <div class="list-item" style="flex-direction: column; align-items: stretch; gap: 12px;">
      <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 8px; width: 100%;">
        <div style="flex: 1; min-width: 200px;">
          <div class="list-title">${key.name}</div>
          <div class="list-sub" style="margin-top: 4px;">${key.description}</div>
          <div class="chip-row" style="margin-top: 8px; flex-wrap: wrap; gap: 6px;">
            <span class="chip ${key.configured ? "chip-ok" : "chip-warn"}">
              ${key.configured ? "Configured" : "Not configured"}
            </span>
          </div>
          <div class="muted" style="margin-top: 8px; font-size: 11px; font-family: monospace; opacity: 0.5;">
            ${key.pathStr}
          </div>
        </div>
        <div style="display: flex; gap: 8px; align-items: center; flex-shrink: 0;">
          ${key.docsUrl
            ? html`<a
                class="btn"
                href=${key.docsUrl}
                target="_blank"
                rel="noopener noreferrer"
                title="Get API key"
                style="white-space: nowrap;"
              >
                Get key ↗
              </a>`
            : nothing}
        </div>
      </div>

      <div style="width: 100%;">
        <div class="field">
          <span>API Key</span>
          <div style="display: flex; gap: 8px; flex-wrap: wrap;">
            <input
              type="password"
              style="flex: 1; min-width: 200px;"
              .value=${editValue}
              placeholder=${key.configured
                ? key.maskedValue ?? "••••••••"
                : "Enter API key..."}
              @input=${(e: Event) =>
                props.onEdit(key.id, (e.target as HTMLInputElement).value)}
            />
            <div style="display: flex; gap: 8px; flex-shrink: 0;">
              <button
                class="btn primary"
                ?disabled=${busy || !hasEdit}
                @click=${() => props.onSave(key.id)}
              >
                ${busy ? "Saving…" : "Save"}
              </button>
              ${key.configured
                ? html`<button
                    class="btn danger"
                    ?disabled=${busy}
                    @click=${() => props.onClear(key.id)}
                    title="Remove this API key"
                  >
                    Clear
                  </button>`
                : nothing}
            </div>
          </div>
        </div>
      </div>
    </div>
  `;
}
```

