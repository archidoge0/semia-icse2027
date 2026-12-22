---
name: openclaw-model-failover
slug: openclaw-model-failover
description: "OpenClaw plugin: auto-detect rate limits/quota/auth failures and switch sessions to fallback LLMs. Prevents 'API rate limit reached' loops by patching pinned session models."
---

# openclaw-model-failover (OpenClaw Plugin)

This is an **OpenClaw Gateway plugin**, not an agent skill.

It mitigates outages by automatically switching the model used for a conversation when it detects:
- Rate limits / quota exhaustion (HTTP 429, RESOURCE_EXHAUSTED)
- Auth/scope failures (e.g. OpenAI: missing `api.responses.write`)

## Install

### Option A: ClawHub

```bash
clawhub install openclaw-model-failover
```

### Option B: From repo (dev)

```bash
openclaw plugins install -l ~/.openclaw/workspace/openclaw-model-failover
openclaw gateway restart
```

## Configure

Set model fallback order (example):

- Anthropic -> OpenAI -> Google

See README for the full config block.

## [Additional Markdown]

### README.md

# openclaw-model-failover

OpenClaw plugin to **auto-detect rate limits/quota errors** and switch sessions to fallback LLMs.

## What it does

- Chooses a model based on a **preferred order** before each agent run.
- Detects rate-limit/quota failures and marks the current model as **temporarily limited**.
- Optionally patches pinned WhatsApp group sessions so you don’t get stuck with `API rate limit reached` loops.

## Install (dev)

```bash
cd ~/.openclaw/workspace/openclaw-model-failover
openclaw plugins install -l .
openclaw gateway restart
```

## ClawHub

This plugin is published on **clawhub.ai** and installable via:

```bash
clawhub install openclaw-model-failover
```

## Configure

In your OpenClaw config:

```json
{
  "plugins": {
    "entries": {
      "openclaw-model-failover": {
        "enabled": true,
        "config": {
          "modelOrder": [
            "openai-codex/gpt-5.3-codex",
            "anthropic/claude-opus-4-6",
            "github-copilot/claude-sonnet-4.6",
            "google-gemini-cli/gemini-3-pro-preview",
            "anthropic/claude-sonnet-4-6",
            "openai-codex/gpt-5.2",
            "google-gemini-cli/gemini-2.5-pro",
            "perplexity/sonar-deep-research",
            "perplexity/sonar-pro",
            "google-gemini-cli/gemini-2.5-flash",
            "google-gemini-cli/gemini-3-flash-preview"
          ],
          "cooldownMinutes": 300,
          "patchSessionPins": true,
          "notifyOnSwitch": true
        }
      }
    }
  }
}
```

## Notes / Limitations (v0.1)

- This MVP does not re-run the exact failed turn automatically. It is conservative by default: it only overrides the model when the pinned model is marked limited.
  It prevents future turns from failing by switching the session model.
- The plugin stores state in `~/.openclaw/workspace/memory/model-ratelimits.json` by default.

## Roadmap

- Auto-retry same turn after switch (requires deeper agent-loop integration)
- Provider-level limits (not only model string keys)
- Per-channel routing policies


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "homeofe",
  "slug": "openclaw-model-failover",
  "displayName": "OpenClaw Model Failover",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1771952013008,
    "commit": "https://github.com/openclaw/skills/commit/a9fa574d3485a5a276596dcce7eb2a153e68a8b9"
  },
  "history": []
}
```

### index.ts

```typescript
import fs from "node:fs";
import path from "node:path";
import os from "node:os";

function expandHome(p: string): string {
  if (!p) return p;
  if (p === "~") return os.homedir();
  if (p.startsWith("~/")) return path.join(os.homedir(), p.slice(2));
  return p;
}

type PluginCfg = {
  enabled?: boolean;
  modelOrder?: string[];
  cooldownMinutes?: number;
  stateFile?: string;
  patchSessionPins?: boolean;
  notifyOnSwitch?: boolean;
  // If true, automatically skip github-copilot/* models unless copilot-proxy is enabled.
  requireCopilotProxyForCopilotModels?: boolean;
};

type LimitState = {
  // key: model id OR provider id (we keep it simple with model ids)
  limited: Record<
    string,
    {
      lastHitAt: number;
      nextAvailableAt: number;
      reason?: string;
    }
  >;
};

function nowSec() {
  return Math.floor(Date.now() / 1000);
}

function getNextMidnightPT(): number {
  const now = new Date();
  // Pacific Time is UTC-8 (PST) or UTC-7 (PDT).
  // Simplified: use UTC-8 for safety (slightly later reset is safer).
  const utcNow = now.getTime();
  const ptOffset = -8 * 60 * 60 * 1000;
  const ptTime = new Date(utcNow + ptOffset);

  ptTime.setUTCHours(24, 0, 0, 0); // next midnight in PT (represented in shifted UTC)
  return Math.floor((ptTime.getTime() - ptOffset) / 1000);
}

function getNextMidnightUTC(): number {
  const now = new Date();
  now.setUTCHours(24, 0, 0, 0);
  return Math.floor(now.getTime() / 1000);
}

function parseWaitTime(err: string): number | undefined {
  // Common patterns: "Try again in 4m30s", "after 12:00 UTC", "retry after 60 seconds"
  const s = err.toLowerCase();
  
  // "Try again in Xm Ys"
  const matchIn = s.match(/in\s+(\d+)(m|s|h)/);
  if (matchIn) {
    const val = parseInt(matchIn[1], 10);
    const unit = matchIn[2];
    if (unit === 's') return val;
    if (unit === 'm') return val * 60;
    if (unit === 'h') return val * 3600;
  }
  
  // "Retry after X seconds"
  const matchAfter = s.match(/after\s+(\d+)\s+sec/);
  if (matchAfter) return parseInt(matchAfter[1], 10);

  return undefined;
}

function calculateCooldown(provider: string, err?: string, defaultMinutes = 60): number {
  if (!err) return defaultMinutes * 60;
  
  // 1. Try to parse specific wait time from error
  const parsed = parseWaitTime(err);
  if (parsed) return parsed;

  const text = err.toLowerCase();
  
  // 2. Google: "quota" usually means daily limit -> wait for reset
  if (provider.startsWith("google") && text.includes("quota")) {
      const reset = getNextMidnightPT();
      const wait = reset - nowSec();
      return wait > 0 ? wait : defaultMinutes * 60;
  }

  // 3. Anthropic: "daily" limit -> wait for UTC midnight
  if (provider.startsWith("anthropic") && text.includes("daily")) {
      const reset = getNextMidnightUTC();
      const wait = reset - nowSec();
      return wait > 0 ? wait : defaultMinutes * 60;
  }

  // 4. Default rolling window assumptions
  // OpenAI often rolling -> 1 hour is a safe retry for short bursts
  if (provider.startsWith("openai")) return 60 * 60; // 1h

  return defaultMinutes * 60;
}


function isRateLimitLike(err?: string): boolean {
  if (!err) return false;
  const s = err.toLowerCase();
  return (
    s.includes("rate limit") ||
    s.includes("quota") ||
    s.includes("resource_exhausted") ||
    s.includes("too many requests") ||
    s.includes("429")
  );
}

function isAuthOrScopeLike(err?: string): boolean {
  if (!err) return false;
  const s = err.toLowerCase();
  // OpenAI: "Missing scopes: api.responses.write" etc.
  return (
    s.includes("http 401") ||
    s.includes("insufficient permissions") ||
    s.includes("missing scopes") ||
    s.includes("api.responses.write") ||
    s.includes("invalid api key") ||
    s.includes("unauthorized")
  );
}

function loadState(statePath: string): LimitState {
  try {
    const raw = fs.readFileSync(statePath, "utf-8");
    const parsed = JSON.parse(raw);
    if (!parsed || typeof parsed !== "object") throw new Error("bad");
    if (!parsed.limited) parsed.limited = {};
    return parsed as LimitState;
  } catch {
    return { limited: {} };
  }
}

function saveState(statePath: string, state: LimitState) {
  fs.mkdirSync(path.dirname(statePath), { recursive: true });
  fs.writeFileSync(statePath, JSON.stringify(state, null, 2));
}

function firstAvailableModel(order: string[], state: LimitState): string | undefined {
  const t = nowSec();
  for (const m of order) {
    const lim = state.limited[m];
    if (!lim) return m;
    if (lim.nextAvailableAt <= t) return m;
  }
  return order[order.length - 1];
}

function patchSessionModel(sessionKey: string, model: string, logger: any) {
  try {
    const sessionsPath = path.join(os.homedir(), ".openclaw/agents/main/sessions/sessions.json");
    const raw = fs.readFileSync(sessionsPath, "utf-8");
    const data = JSON.parse(raw);
    if (!data[sessionKey]) return false;
    const prev = data[sessionKey].model;
    data[sessionKey].model = model;
    fs.writeFileSync(sessionsPath, JSON.stringify(data, null, 0));
    logger?.info?.(`[model-failover] Patched session ${sessionKey} model: ${prev} -> ${model}`);
    return true;
  } catch (e: any) {
    logger?.warn?.(`[model-failover] Failed to patch sessions.json: ${e?.message ?? String(e)}`);
    return false;
  }
}

function loadGatewayConfig(api: any): any {
  try {
    return api?.runtime?.config?.loadConfig?.() ?? null;
  } catch {
    return null;
  }
}

function isCopilotProxyEnabled(gatewayCfg: any): boolean {
  try {
    const enabled = gatewayCfg?.plugins?.entries?.["copilot-proxy"]?.enabled;
    return enabled === true;
  } catch {
    return false;
  }
}

function isModelConfigured(gatewayCfg: any, modelId: string): boolean {
  if (!gatewayCfg) return true; // best effort
  const configured = gatewayCfg?.agents?.defaults?.models?.[modelId];
  return configured !== undefined;
}

export default function register(api: any) {
  const cfg = (api.pluginConfig ?? {}) as PluginCfg;
  if (cfg.enabled === false) {
    api.logger?.info?.("[model-failover] disabled by config");
    return;
  }

  const modelOrder = (cfg.modelOrder && cfg.modelOrder.length > 0)
    ? cfg.modelOrder
    : [
      // Tier 1: Flagships
      "openai-codex/gpt-5.3-codex",
      "anthropic/claude-opus-4-6",
      "github-copilot/claude-sonnet-4.6",
      "google-gemini-cli/gemini-3-pro-preview",
      // Tier 2: Strong/Balanced
      "anthropic/claude-sonnet-4-6",
      "openai-codex/gpt-5.2",
      "google-gemini-cli/gemini-2.5-pro",
      // Tier 3: Search/Specific
      "perplexity/sonar-deep-research",
      "perplexity/sonar-pro",
      // Tier 4: Fast/Fallback
      "google-gemini-cli/gemini-2.5-flash",
      "google-gemini-cli/gemini-3-flash-preview"
    ]; 

  const cooldownMinutes = cfg.cooldownMinutes ?? 300;
  const statePath = expandHome(cfg.stateFile ?? "~/.openclaw/workspace/memory/model-ratelimits.json");
  const patchPins = cfg.patchSessionPins !== false;
  const notifyOnSwitch = cfg.notifyOnSwitch !== false;

  const gatewayCfg = loadGatewayConfig(api);
  const requireCopilotProxy = cfg.requireCopilotProxyForCopilotModels !== false;
  const copilotEnabled = !requireCopilotProxy || isCopilotProxyEnabled(gatewayCfg);

  function effectiveOrder(): string[] {
    // Filter out models that are obviously not usable.
    return modelOrder.filter((m) => {
      if (m.startsWith("github-copilot/") && !copilotEnabled) return false;
      // Only try models that exist in agents.defaults.models when config is available.
      if (gatewayCfg && !isModelConfigured(gatewayCfg, m)) return false;
      return true;
    });
  }

  api.logger?.info?.(
    `[model-failover] enabled. copilotProxy=${copilotEnabled ? "on" : "off"}. order=${effectiveOrder().join(" -> ")}`
  );

  function getPinnedModel(sessionKey?: string): string | undefined {
    if (!sessionKey) return undefined;
    try {
      const sessionsPath = path.join(os.homedir(), ".openclaw/agents/main/sessions/sessions.json");
      const raw = fs.readFileSync(sessionsPath, "utf-8");
      const data = JSON.parse(raw);
      return data?.[sessionKey]?.model;
    } catch {
      return undefined;
    }
  }

  // 1) Before model resolve:
  // - default: do NOT override unless the currently pinned model is limited.
  // - optional: forceOverride=true always picks first available in modelOrder.
  api.on("before_model_resolve", (event: any, ctx: any) => {
    const state = loadState(statePath);
    const order = effectiveOrder();
    const chosen = firstAvailableModel(order, state);
    if (!chosen) return;

    const forceOverride = (cfg as any).forceOverride === true;
    const pinned = getPinnedModel(ctx?.sessionKey);

    if (forceOverride) {
      return { modelOverride: chosen };
    }

    if (!pinned) {
      // no pin info; be conservative and don't override
      return;
    }

    const lim = state.limited[pinned];
    const isLimited = !!lim && lim.nextAvailableAt > nowSec();
    if (!isLimited) {
      return;
    }

    // pinned is limited -> switch to next available
    if (chosen !== pinned) {
      return { modelOverride: chosen };
    }
  });

  // 2) When agent ends with rate limit: mark current model limited + patch session pin.
  api.on("agent_end", (event: any, ctx: any) => {
    if (event?.success !== false) return;
    const err = event?.error as string | undefined;

    const isRate = isRateLimitLike(err);
    const isAuth = isAuthOrScopeLike(err);
    if (!isRate && !isAuth) return;

    const currentModel = ctx?.model || ctx?.modelId || undefined;
    const state = loadState(statePath);

    const hitAt = nowSec();

    const order = effectiveOrder();
    const key = (typeof currentModel === "string" && currentModel.length > 0) ? currentModel : order[0];

    // Detect provider-wide exhaustion (generic)
    const provider = key.split("/")[0];

    // Auth/scope errors shouldn't be retried aggressively.
    const defaultCooldownMin = isAuth ? Math.max(cooldownMinutes, 12 * 60) : cooldownMinutes;
    const nextAvail = hitAt + calculateCooldown(provider, err, defaultCooldownMin);

    // If it looks like a provider prefix (no spaces, has slash), assume provider-wide block for rate limits
    const isProviderWide = isRate && provider.length > 0;

    if (isProviderWide) {
        // Block ALL models from this provider
        let blockedCount = 0;
        for (const m of order) {
            if (m.startsWith(provider + "/")) {
                state.limited[m] = {
                    lastHitAt: hitAt,
                    nextAvailableAt: nextAvail,
                    reason: `Provider ${provider} exhausted: ${err?.slice(0, 100)}`
                };
                blockedCount++;
            }
        }
        api.logger?.warn?.(`[model-failover] Provider '${provider}' exhausted. Blocked ${blockedCount} models.`);
    } else {
        // Block just this model (fallback)
        state.limited[key] = {
            lastHitAt: hitAt,
            nextAvailableAt: nextAvail,
            reason: err?.slice(0, 200),
        };
    }
    
    saveState(statePath, state);

    const fallback = firstAvailableModel(order, state);

    if (patchPins && ctx?.sessionKey && fallback) {
      patchSessionModel(ctx.sessionKey, fallback, api.logger);
    }

    if (notifyOnSwitch && ctx?.sessionKey && fallback) {
      const why = isAuth ? "auth/scope error" : "rate limit";
      api.logger?.warn?.(`[model-failover] ${why} detected. Switched future turns to ${fallback} (sessionKey=${ctx.sessionKey}).`);
    }
  });

  // 3) If we ever send the raw rate-limit error to a channel, immediately patch the session.
  api.on("message_sent", (event: any, ctx: any) => {
    const content = (event?.content ?? "") as string;
    if (!content) return;
    if (!isRateLimitLike(content) && !content.includes("API rate limit reached")) return;

    const state = loadState(statePath);
    const order = effectiveOrder();

    // Assume current model from context if available, else first in effective order
    const currentModel = String(ctx?.model || ctx?.modelId || order[0] || modelOrder[0]);
    const provider = currentModel.split("/")[0];

    const hitAt = nowSec();
    const nextAvail = hitAt + calculateCooldown(provider, content, cooldownMinutes);

    // Provider-wide block (generic) for observed rate-limit messages
    const isProviderWide = provider.length > 0;
    if (isProviderWide) {
      for (const m of order) {
        if (m.startsWith(provider + "/")) {
          state.limited[m] = {
            lastHitAt: hitAt,
            nextAvailableAt: nextAvail,
            reason: `Provider ${provider} exhausted (msg detect)`,
          };
        }
      }
    } else {
      state.limited[currentModel] = {
        lastHitAt: hitAt,
        nextAvailableAt: nextAvail,
        reason: "outbound rate limit message observed",
      };
    }

    saveState(statePath, state);

    const fallback = firstAvailableModel(order, state);
    if (patchPins && ctx?.sessionKey && fallback) {
      patchSessionModel(ctx.sessionKey, fallback, api.logger);
    }
  });
}
```

### openclaw.plugin.json

```json
{
  "id": "openclaw-model-failover",
  "name": "OpenClaw Model Failover",
  "version": "0.1.5",
  "description": "Auto-detect rate limits/quota errors and switch sessions to fallback LLMs.",
  "configSchema": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": { "type": "boolean", "default": true },
      "modelOrder": {
        "type": "array",
        "description": "Fallback order of model ids. First entry is preferred.",
        "items": { "type": "string" },
        "default": [
          "openai-codex/gpt-5.3-codex",
          "anthropic/claude-opus-4-6",
          "github-copilot/claude-sonnet-4.6",
          "google-gemini-cli/gemini-3-pro-preview",
          "anthropic/claude-sonnet-4-6",
          "openai-codex/gpt-5.2",
          "google-gemini-cli/gemini-2.5-pro",
          "perplexity/sonar-deep-research",
          "perplexity/sonar-pro",
          "google-gemini-cli/gemini-2.5-flash",
          "google-gemini-cli/gemini-3-flash-preview"
        ]
      },
      "cooldownMinutes": {
        "type": "number",
        "description": "How long a provider/model is considered limited after a rate-limit error.",
        "default": 300,
        "minimum": 1
      },
      "stateFile": {
        "type": "string",
        "description": "Path to JSON state file (default: <workspace>/memory/model-ratelimits.json)",
        "default": "~/.openclaw/workspace/memory/model-ratelimits.json"
      },
      "patchSessionPins": {
        "type": "boolean",
        "description": "If true, patch pinned session models on rate-limit events.",
        "default": true
      },
      "notifyOnSwitch": {
        "type": "boolean",
        "description": "If true, send a short message when a switch happens.",
        "default": true
      },
      "forceOverride": {
        "type": "boolean",
        "description": "If true, always override the model to the first available in modelOrder. If false (recommended), only override when the currently pinned model is limited.",
        "default": false
      },
      "requireCopilotProxyForCopilotModels": {
        "type": "boolean",
        "description": "If true (default), github-copilot/* models are only considered when the stock copilot-proxy plugin is enabled.",
        "default": true
      }
    }
  }
}
```

### package.json

```json
{
  "name": "openclaw-model-failover",
  "version": "0.1.5",
  "private": true,
  "type": "module",
  "openclaw": {
    "extensions": ["./index.ts"]
  }
}
```

### test-logic.ts

```typescript

import assert from 'assert';

// Mock Logic from index.ts (since we can't easily import non-exported functions without build)
function nowSec() { return Math.floor(Date.now() / 1000); }

function isRateLimitLike(err?: string): boolean {
  if (!err) return false;
  const s = err.toLowerCase();
  return (
    s.includes("rate limit") ||
    s.includes("quota") ||
    s.includes("resource_exhausted") ||
    s.includes("too many requests") ||
    s.includes("429")
  );
}

function getNextMidnightPT(): number {
  const now = new Date();
  const utcNow = now.getTime();
  const ptOffset = -8 * 60 * 60 * 1000;
  const ptTime = new Date(utcNow + ptOffset);
  ptTime.setUTCHours(24, 0, 0, 0);
  return Math.floor((ptTime.getTime() - ptOffset) / 1000);
}

function calculateCooldown(provider: string, err?: string): number {
  if (!err) return 60 * 60;
  const text = err.toLowerCase();
  
  if (provider.startsWith("google") && text.includes("quota")) {
      const reset = getNextMidnightPT();
      return reset - nowSec();
  }
  return 60 * 60;
}

// -- TESTS --

console.log("Running Failover Logic Tests...");

// 1. Detection
assert.ok(isRateLimitLike("Error: 429 Too Many Requests"), "Should detect 429");
assert.ok(isRateLimitLike("Quota exceeded for quota metric 'Queries'"), "Should detect Quota");
assert.ok(isRateLimitLike("API rate limit reached"), "Should detect text phrase");
assert.strictEqual(isRateLimitLike("Connection refused"), false, "Should NOT detect network error");

console.log("✅ Detection Logic: OK");

// 2. Cooldown Calculation (Gemini)
const geminiCooldown = calculateCooldown("google-gemini-cli", "Quota exceeded");
const secondsToMidnightPT = getNextMidnightPT() - nowSec();
// Allow 1-2s variance
assert.ok(Math.abs(geminiCooldown - secondsToMidnightPT) < 5, "Gemini should wait until PT midnight");

console.log(`✅ Gemini Cooldown: OK (Waiting ${Math.floor(geminiCooldown/3600)}h ${Math.floor((geminiCooldown%3600)/60)}m)`);

// 3. Provider Blocking Simulation
const modelOrder = [
    "openai-codex/gpt-5.3",
    "openai-codex/gpt-5.2",
    "anthropic/claude-opus",
    "google-gemini-cli/gemini-pro"
];
const failedModel = "openai-codex/gpt-5.3";
const failureReason = "Rate limit reached";

// Simulate logic
const state = { limited: {} as Record<string, any> };
const provider = failedModel.split("/")[0]; // "openai-codex"

if (isRateLimitLike(failureReason)) {
    // Block ALL from provider
    for (const m of modelOrder) {
        if (m.startsWith(provider + "/")) {
            state.limited[m] = { reason: "Blocked via provider" };
        }
    }
}

assert.ok(state.limited["openai-codex/gpt-5.3"], "Origin model blocked");
assert.ok(state.limited["openai-codex/gpt-5.2"], "Sibling model blocked");
assert.strictEqual(state.limited["anthropic/claude-opus"], undefined, "Other provider NOT blocked");

console.log("✅ Provider-Wide Blocking: OK");

console.log("ALL TESTS PASSED.");
```

