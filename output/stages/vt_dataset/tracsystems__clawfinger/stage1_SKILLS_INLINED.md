---
name: clawfinger
description: OpenClaw plugin that bridges to the Clawfinger voice gateway. Provides tools for live call takeover, TTS injection, outbound dialing, hangup, context/knowledge injection, instruction management, and call policy configuration — all over a persistent WebSocket connection.
metadata:
  openclaw:
    emoji: "\U0001F4DE"
    skillKey: clawfinger
    pluginId: clawfinger
---

# Clawfinger — OpenClaw Voice Gateway Plugin

> **Requires**: [Trac-Systems/clawfinger](https://github.com/Trac-Systems/clawfinger) — the local voice gateway and Android phone app. Install and run the gateway before using this plugin.

OpenClaw plugin that gives agents full control over the Clawfinger local voice gateway and its active phone calls.

## What It Does

- **Call control**: Dial outbound calls, hang up, inject spoken messages into live calls
- **LLM takeover**: Replace the gateway's local LLM with agent-driven responses in real time
- **Context injection**: Push knowledge into the LLM context so the phone assistant has facts you provide
- **Instruction management**: Set system prompts at global, session, or one-shot turn scope
- **Call policy**: Read and update greetings, auto-answer, caller filtering, max duration
- **Observation**: Query session state, conversation history, and gateway health

## Dependencies

- **Gateway**: A running Clawfinger voice gateway (`app.py` on `127.0.0.1:8996`)
- **Node**: `@sinclair/typebox` (install via `npm install` in plugin directory)
- **Phone**: Android phone with the PhoneBridge app, connected via ADB reverse port forwarding

## Configuration

In `~/.openclaw/openclaw.json`:

```json
{
  "plugins": {
    "load": { "paths": ["/path/to/gateway/openclaw/clawfinger"] },
    "entries": {
      "clawfinger": {
        "enabled": true,
        "config": {
          "gatewayUrl": "http://127.0.0.1:8996",
          "bearerToken": "localdev"
        }
      }
    }
  }
}
```

## Tools

| Tool | Description |
|------|-------------|
| `clawfinger_status` | Gateway health, active sessions, bridge status |
| `clawfinger_sessions` | List active call session IDs |
| `clawfinger_call_state` | Full call state: history, instructions, takeover status |
| `clawfinger_dial` | Dial outbound call via ADB |
| `clawfinger_hangup` | Force hang up active call and end session |
| `clawfinger_inject` | Inject TTS message into a live call |
| `clawfinger_takeover` | Take over LLM control for a session |
| `clawfinger_turn_wait` | Wait for the next caller turn during takeover (returns transcript + request_id) |
| `clawfinger_turn_reply` | Send your reply text for a takeover turn (requires request_id) |
| `clawfinger_release` | Release LLM control back to local LLM |
| `clawfinger_context_set` | Inject knowledge into session LLM context |
| `clawfinger_context_clear` | Clear injected knowledge |
| `clawfinger_instructions_set` | Set LLM system instructions (global/session/turn) |
| `clawfinger_call_config_get` | Read call policy settings |
| `clawfinger_call_config_set` | Update call policy settings |

## Slash Commands

`/clawfinger status`, `/clawfinger dial <number>`, `/clawfinger hangup`, `/clawfinger inject <text>`, `/clawfinger takeover <sid>`, `/clawfinger release <sid>`, `/clawfinger end <sid>`, `/clawfinger context get|set|clear <sid>`, `/clawfinger config call|tts|llm`, `/clawfinger instructions <text>`.

## Related Skills

- **agent-takeover**: Full takeover lifecycle guide with timing model and test case
- **voice-gateway**: Gateway installation, API reference, and operations

## [Additional Markdown]

### skills/clawfinger/SKILL.md

---
name: clawfinger
description: Clawfinger voice gateway plugin — real-time call takeover, TTS injection, context injection, and live observation via the agent WebSocket bridge.
metadata:
  openclaw:
    emoji: "\U0001F4DE"
    skillKey: clawfinger
    requires:
      - plugin:clawfinger
---

# Clawfinger Plugin

Real-time bridge to the Clawfinger voice gateway. Gives you full control over active phone calls: take over the LLM, inject speech, push context, observe transcripts, and manage call policy.

## Available Tools

### Status and Observation

| Tool | Description |
|------|-------------|
| `clawfinger_status` | Gateway health, active sessions, bridge connection status |
| `clawfinger_sessions` | List active call session IDs |
| `clawfinger_call_state` | Full call state for a session: conversation history, instructions, takeover status |

### Call Control

| Tool | Description |
|------|-------------|
| `clawfinger_dial` | Dial an outbound phone call (phone must be connected via ADB) |
| `clawfinger_hangup` | Force hang up the active phone call via ADB and end the gateway session |
| `clawfinger_inject` | Inject a TTS message into the active call — text is synthesized and played to the caller |
| `clawfinger_takeover` | Take over LLM control for a session — then use turn_wait/turn_reply to handle turns |
| `clawfinger_turn_wait` | Wait for the next caller turn during takeover (returns transcript + request_id) |
| `clawfinger_turn_reply` | Send your reply text for a takeover turn (requires request_id from turn_wait) |
| `clawfinger_release` | Release LLM control back to the local gateway LLM |
| `clawfinger_session_end` | Mark a call session as ended (hung up) — moves it from active to ended state |

### Context and Instructions

| Tool | Description |
|------|-------------|
| `clawfinger_context_set` | Inject knowledge into a session — the LLM sees this before each user turn. Replaces existing context. |
| `clawfinger_context_clear` | Clear injected knowledge from a session |
| `clawfinger_instructions_set` | Set LLM system instructions. Scope: `global`, `session`, or `turn` (one-shot). |

### Configuration

| Tool | Description |
|------|-------------|
| `clawfinger_call_config_get` | Read call policy: auto-answer, greetings, caller filtering, max duration, auth |
| `clawfinger_call_config_set` | Update call policy settings (pass only fields to change). Allowed fields: `greeting_incoming`, `greeting_outgoing`, `greeting_owner`, `max_duration_sec`, `max_duration_message`, `call_auto_answer`, `call_auto_answer_delay_ms`, `keep_history`, `tts_voice`, `tts_speed`. **Not allowed**: `tts_lang` (language is control-center-only), `piper_*` settings. |

## WS Bridge

The plugin maintains a persistent WebSocket connection to the gateway at `/api/agent/ws`. The bridge:

- Auto-reconnects with exponential backoff (1s -> 30s max)
- Sends ping heartbeats every 15s
- Receives all gateway events (`turn.*`, `agent.*`, `config.*`, etc.)
- Handles `request_id` correlation for takeover turn replies

The bridge starts automatically when the plugin loads and stops when it unloads.

## WS Event Envelope Format

**All events from the gateway use a nested envelope.** The top-level JSON has `type`, `timestamp`, `session_id`, and a `data` object containing the event-specific fields:

```json
{
  "type": "turn.transcript",
  "timestamp": 1708700000.123,
  "session_id": "abc123def456",
  "data": {
    "transcript": "what the caller actually said"
  }
}
```

**Common event payloads** (fields inside `data`):

| Event | `data` fields |
|-------|---------------|
| `turn.started` | `session_id` |
| `turn.transcript` | `transcript` |
| `turn.reply` | `reply` |
| `turn.complete` | `metrics`, `transcript`, `reply`, `model` |
| `turn.request` | `session_id`, `transcript`, `request_id` (takeover only) |
| `turn.stale` | `session_id`, `reason` |
| `turn.error` | `error` |
| `turn.authenticated` | `session_id` |
| `turn.auth_failed` | `session_id`, `attempt` |
| `turn.caller_rejected` | `number`, `reason` |
| `agent.connected` | *(empty)* |
| `config.updated` | `key`, `value` |

**Important:** Always read event-specific fields from `event.data`, not from the top level. For example, to get the transcript text: `event.data.transcript`, **not** `event.transcript`.

## Takeover Lifecycle

1. **Observe** — Use `clawfinger_status` and `clawfinger_sessions` to see active calls.
2. **Inspect** — Use `clawfinger_call_state` to read conversation history and current instructions.
3. **Prepare** — Optionally use `clawfinger_context_set` to inject knowledge the LLM should have.
4. **Take over** — Call `clawfinger_takeover` with the session ID. The gateway will now route caller transcripts to you instead of the local LLM.
5. **Respond** — When you receive a `turn.request` event with a transcript, the bridge sends your reply back with `request_id` correlation for reliable matching.
6. **Release** — Call `clawfinger_release` to hand control back to the local LLM.

During takeover, if you fail to reply within 30 seconds, the gateway falls back to the local LLM for that turn.

## Example Workflows

### Monitor and inject context

```
1. clawfinger_status          -> check gateway is healthy
2. clawfinger_sessions        -> get active session IDs
3. clawfinger_call_state      -> read conversation history
4. clawfinger_context_set     -> push relevant knowledge
   (LLM now has your context for all subsequent turns)
```

### Full call takeover

```
1. clawfinger_sessions        -> find the active session
2. clawfinger_takeover        -> take LLM control
3. clawfinger_turn_wait       -> blocks until caller speaks, returns transcript + request_id
4. clawfinger_turn_reply      -> send your response with the request_id
   (repeat 3-4 for each turn)
5. clawfinger_release         -> hand back to local LLM
```

### Outbound call with greeting

```
1. clawfinger_instructions_set  -> set instructions for the call
2. clawfinger_dial              -> dial the number
3. clawfinger_sessions          -> find the new session
4. clawfinger_context_set       -> push context for the LLM
```

## Slash Command

All gateway operations are also available as direct `/clawfinger` subcommands that bypass the LLM:

| Command | Description |
|---------|-------------|
| `/clawfinger` | Show help with all subcommands |
| `/clawfinger status` | Gateway health, bridge connection, sessions, uptime, LLM status |
| `/clawfinger sessions` | List active session IDs |
| `/clawfinger state <session_id>` | Full call state: history, instructions, takeover status |
| `/clawfinger dial <number>` | Dial outbound call (e.g. `+49123456789`) |
| `/clawfinger hangup [session_id]` | Force hang up the active call and end gateway session |
| `/clawfinger inject <text>` | Inject TTS into active call (uses first session) |
| `/clawfinger inject <session_id> <text>` | Inject TTS into a specific session |
| `/clawfinger takeover <session_id>` | Take over LLM control for a session |
| `/clawfinger release <session_id>` | Release LLM control back to local LLM |
| `/clawfinger context get <session_id>` | Read injected knowledge for a session |
| `/clawfinger context set <session_id> <text>` | Inject/replace knowledge for a session |
| `/clawfinger context clear <session_id>` | Clear injected knowledge |
| `/clawfinger config call` | Show call policy settings (auto-answer, greetings, filtering) |
| `/clawfinger config tts` | Show TTS settings (voice, speed, language, Piper params if German) |
| `/clawfinger config llm` | Show LLM model and generation params |
| `/clawfinger instructions <text>` | Set global LLM system instructions |
| `/clawfinger instructions <session_id> <text>` | Set per-session LLM instructions |
| `/clawfinger end <session_id>` | Mark a session as ended (hung up) |

### skills/openclaw-ops/SKILL.md

---
name: openclaw-ops
description: Operational runbooks for OpenClaw skill-only automation of the Clawfinger voice gateway — scheduled health checks, webhook triggers, scripted REST operations. No plugin required.
metadata:
  openclaw:
    emoji: "\U0001F6E0"
    skillKey: openclaw-ops
---

# OpenClaw Ops — Gateway Automation Without a Plugin

Operational runbooks for automating the Clawfinger voice gateway using only OpenClaw skills and REST calls. No plugin installation required — just `curl` commands and OpenClaw's built-in scheduling/webhook features.

Use this when you want quick automation (health monitoring, scheduled policy changes, event-driven actions) without installing the full Clawfinger OpenClaw plugin.

> For full plugin-based automation with real-time WS bridge, takeover, and tool calling, see [OpenClaw Plugin](../openclaw-clawfinger/SKILL.md).
> For full API reference, see [Voice Gateway](../voice-gateway/SKILL.md).

## Prerequisites

- Clawfinger gateway running and reachable (default: `http://127.0.0.1:8996`)
- Bearer token configured (default: `localdev`)
- `curl` and `jq` available on the host

All examples below use these variables:

```bash
GW="http://127.0.0.1:8996"
TOKEN="localdev"
AUTH="-H 'Authorization: Bearer $TOKEN'"
```

## Health Monitoring

### Quick health check

```bash
curl -sf "$GW/api/status" | jq '{
  healthy: .mlx_audio.ok,
  llm_loaded: .llm.loaded,
  sessions: .active_sessions,
  uptime_min: (.uptime_s / 60 | floor),
  agents: (.agents | length)
}'
```

### Cron-based heartbeat (every 5 minutes)

```bash
# Add to crontab: */5 * * * * /path/to/gateway-health.sh
#!/bin/bash
GW="http://127.0.0.1:8996"
STATUS=$(curl -sf "$GW/api/status")
if [ $? -ne 0 ]; then
  echo "$(date): Gateway unreachable" >> /tmp/gateway-health.log
  exit 1
fi
MLX_OK=$(echo "$STATUS" | jq -r '.mlx_audio.ok')
LLM_OK=$(echo "$STATUS" | jq -r '.llm.loaded')
if [ "$MLX_OK" != "true" ] || [ "$LLM_OK" != "true" ]; then
  echo "$(date): Gateway degraded — mlx=$MLX_OK llm=$LLM_OK" >> /tmp/gateway-health.log
fi
```

## Call Operations

### Dial an outbound call

```bash
curl -s -X POST "$GW/api/call/dial" \
  -H "Content-Type: application/json" \
  -d '{"number": "+491234567890"}' | jq .
```

### Inject a TTS message into an active call

```bash
# Get active sessions first
SESSIONS=$(curl -s "$GW/api/agent/sessions")
SID=$(echo "$SESSIONS" | jq -r '.[0]')

# Inject speech
curl -s -X POST "$GW/api/agent/inject" \
  -H "Content-Type: application/json" \
  -d "{\"text\": \"Please hold, I am looking that up for you.\", \"session_id\": \"$SID\"}" | jq .
```

### Get full call state

```bash
curl -s "$GW/api/agent/call/$SID" | jq '{
  session: .session_id,
  turns: .turn_count,
  takeover: .agent_takeover,
  last_messages: [.history[-2:][] | "\(.role): \(.content[0:80])"]
}'
```

## Context Injection

### Push knowledge into a session

```bash
curl -s -X POST "$GW/api/agent/context/$SID" \
  -H "Content-Type: application/json" \
  -d '{"context": "Caller is John Smith, account #12345. Balance: EUR 1,234.56. Last payment: 2026-02-15."}' | jq .
```

### Read current context

```bash
curl -s "$GW/api/agent/context/$SID" | jq .
```

### Clear context

```bash
curl -s -X DELETE "$GW/api/agent/context/$SID" | jq .
```

## Policy Management

### Read current call policy

```bash
curl -s "$GW/api/config/call" | jq .
```

### Update greetings

```bash
curl -s -X POST "$GW/api/config/call" \
  -H "Content-Type: application/json" \
  -d '{
    "greeting_incoming": "Hello, I am {owner}'\''s assistant. How can I help you?",
    "greeting_owner": "Markus"
  }' | jq .
```

### Enable passphrase authentication

```bash
curl -s -X POST "$GW/api/config/call" \
  -H "Content-Type: application/json" \
  -d '{
    "auth_passphrase": "blue harvest",
    "auth_max_attempts": 3,
    "auth_reject_message": "Access denied. Goodbye."
  }' | jq .
```

### Block a caller

```bash
# Read current blocklist
BLOCKLIST=$(curl -s "$GW/api/config/call" | jq -c '.caller_blocklist')

# Add a number
curl -s -X POST "$GW/api/config/call" \
  -H "Content-Type: application/json" \
  -d "{\"caller_blocklist\": $(echo "$BLOCKLIST" | jq '. + [\"+491111111111\"]')}" | jq .caller_blocklist
```

### Scheduled policy change (business hours)

```bash
# Enable auto-answer during business hours, disable at night
# Cron: 0 8 * * 1-5  /path/to/business-hours-on.sh
# Cron: 0 18 * * 1-5 /path/to/business-hours-off.sh

# business-hours-on.sh
curl -s -X POST "$GW/api/config/call" \
  -H "Content-Type: application/json" \
  -d '{"call_auto_answer": true, "unknown_callers_allowed": true}'

# business-hours-off.sh
curl -s -X POST "$GW/api/config/call" \
  -H "Content-Type: application/json" \
  -d '{"call_auto_answer": false, "unknown_callers_allowed": false}'
```

## TTS and LLM Configuration

### Change TTS voice

```bash
curl -s -X POST "$GW/api/config/tts" \
  -H "Content-Type: application/json" \
  -d '{"voice": "am_michael", "speed": 1.0}' | jq .
```

### List available voices

```bash
curl -s "$GW/api/config/tts" | jq '.voices'
```

### Adjust LLM parameters

```bash
curl -s -X POST "$GW/api/config/llm" \
  -H "Content-Type: application/json" \
  -d '{"temperature": 0.3, "max_tokens": 300}' | jq .
```

### Switch to remote LLM

```bash
curl -s -X POST "$GW/api/config/llm" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o-mini",
    "base_url": "https://api.openai.com/v1",
    "api_key": "sk-..."
  }' | jq .
```

## Instructions Management

### Set global instructions

```bash
curl -s -X POST "$GW/api/instructions" \
  -H "Content-Type: application/json" \
  -d '{"text": "You are a concise, professional real-time voice assistant. Keep responses under 2 sentences."}' | jq .
```

### Set per-session instructions

```bash
curl -s -X POST "$GW/api/instructions/$SID" \
  -H "Content-Type: application/json" \
  -d '{"text": "This caller is a VIP customer. Be extra helpful and patient."}' | jq .
```

### Set one-shot turn instruction

```bash
curl -s -X POST "$GW/api/instructions/$SID/turn" \
  -H "Content-Type: application/json" \
  -d '{"text": "End this turn by asking the caller to confirm their email address."}' | jq .
```

## Session Management

### List all sessions

```bash
curl -s "$GW/api/sessions" | jq '.[] | {session_id, turn_count, created_at}'
```

### Reset a session

```bash
curl -s -X POST "$GW/api/session/reset" \
  -H "Authorization: Bearer $TOKEN" \
  -d "session_id=$SID" | jq .
```

## Combining with OpenClaw Skills

These REST operations can be composed into OpenClaw skills for more complex automation:

- **Pre-call setup**: Set instructions + dial + inject context in sequence
- **Post-call cleanup**: Read call state, save transcript, reset session
- **Escalation**: Monitor sessions, inject context when keywords detected, take over via plugin if needed
- **Reporting**: Periodic session listing + call state extraction for analytics

For real-time event-driven automation (reacting to `turn.complete`, `agent.takeover`, etc.), use the [OpenClaw Clawfinger Plugin](../openclaw-clawfinger/SKILL.md) which provides a persistent WebSocket bridge.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tracsystems",
  "slug": "clawfinger",
  "displayName": "Clawfinger",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1771978251358,
    "commit": "https://github.com/openclaw/skills/commit/fd1cc70d025c334f9360420ef414510a5782f653"
  },
  "history": []
}
```

### openclaw.plugin.json

```json
{
  "id": "clawfinger",
  "name": "Clawfinger",
  "description": "Bridge to the Clawfinger voice gateway — call takeover, inject, dial, context, observe.",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "gatewayUrl": { "type": "string", "default": "http://127.0.0.1:8996" },
      "bearerToken": { "type": "string" }
    }
  },
  "uiHints": {
    "gatewayUrl": { "label": "Gateway URL", "placeholder": "http://127.0.0.1:8996" },
    "bearerToken": { "label": "Bearer Token", "sensitive": true }
  }
}
```

### package.json

```json
{
  "name": "clawfinger",
  "version": "0.1.0",
  "openclaw": {
    "extensions": ["./src/index.ts"]
  },
  "dependencies": {
    "@sinclair/typebox": "^0.34.0"
  }
}
```

### src/gateway-client.ts

```typescript
/**
 * REST client for Clawfinger gateway endpoints.
 *
 * Thin wrapper around fetch() — every method corresponds to a gateway
 * REST endpoint documented in skills/voice-gateway/SKILL.md.
 */

export class GatewayClient {
  private baseUrl: string;
  private bearerToken: string;

  constructor(baseUrl: string, bearerToken: string) {
    this.baseUrl = baseUrl.replace(/\/+$/, "");
    this.bearerToken = bearerToken;
  }

  private headers(): Record<string, string> {
    const h: Record<string, string> = { "Content-Type": "application/json" };
    if (this.bearerToken) {
      h["Authorization"] = `Bearer ${this.bearerToken}`;
    }
    return h;
  }

  private async get(path: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}${path}`, {
      method: "GET",
      headers: this.headers(),
    });
    return res.json();
  }

  private async post(path: string, body?: any): Promise<any> {
    const res = await fetch(`${this.baseUrl}${path}`, {
      method: "POST",
      headers: this.headers(),
      body: body !== undefined ? JSON.stringify(body) : undefined,
    });
    return res.json();
  }

  private async del(path: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}${path}`, {
      method: "DELETE",
      headers: this.headers(),
    });
    return res.json();
  }

  // --- Health / status ---

  async status(): Promise<any> {
    return this.get("/api/status");
  }

  // --- Call control ---

  async dial(number: string): Promise<any> {
    return this.post("/api/call/dial", { number });
  }

  async hangup(sessionId?: string): Promise<any> {
    return this.post("/api/call/hangup", { session_id: sessionId || "" });
  }

  async inject(text: string, sessionId?: string): Promise<any> {
    return this.post("/api/agent/inject", { text, session_id: sessionId || "" });
  }

  // --- Sessions ---

  async getSessions(): Promise<string[]> {
    return this.get("/api/agent/sessions");
  }

  async getCallState(sessionId: string): Promise<any> {
    return this.get(`/api/agent/call/${sessionId}`);
  }

  async endSession(sessionId: string): Promise<any> {
    return this.post("/api/session/end", { session_id: sessionId });
  }

  // --- Context ---

  async getContext(sessionId: string): Promise<any> {
    return this.get(`/api/agent/context/${sessionId}`);
  }

  async setContext(sessionId: string, text: string): Promise<any> {
    return this.post(`/api/agent/context/${sessionId}`, { context: text });
  }

  async clearContext(sessionId: string): Promise<any> {
    return this.del(`/api/agent/context/${sessionId}`);
  }

  // --- Config: Call ---

  async getCallConfig(): Promise<any> {
    return this.get("/api/config/call");
  }

  async setCallConfig(patch: Record<string, unknown>): Promise<any> {
    return this.post("/api/config/call", patch);
  }

  // --- Config: TTS ---

  async getTtsConfig(): Promise<any> {
    return this.get("/api/config/tts");
  }

  async setTtsConfig(patch: Record<string, unknown>): Promise<any> {
    return this.post("/api/config/tts", patch);
  }

  // --- Config: LLM ---

  async getLlmConfig(): Promise<any> {
    return this.get("/api/config/llm");
  }

  async setLlmConfig(patch: Record<string, unknown>): Promise<any> {
    return this.post("/api/config/llm", patch);
  }
}
```

### src/index.ts

```typescript
/**
 * Clawfinger OpenClaw plugin entry point.
 *
 * Registers a background WS bridge service, LLM-callable tools for
 * call control/observation, and a /clawfinger slash command.
 */

import type { OpenClawPluginApi } from "openclaw/plugin-sdk";
import { Type } from "@sinclair/typebox";
import { GatewayClient } from "./gateway-client.js";
import { WsBridge } from "./ws-bridge.js";

export default function register(api: OpenClawPluginApi) {
  const cfg = api.pluginConfig as
    | { gatewayUrl?: string; bearerToken?: string }
    | undefined;
  const gatewayUrl = cfg?.gatewayUrl || "http://127.0.0.1:8996";
  const bearerToken = cfg?.bearerToken || "";

  const client = new GatewayClient(gatewayUrl, bearerToken);
  const bridge = new WsBridge(gatewayUrl, api.logger);

  // --- Background service: persistent WS bridge ---

  api.registerService({
    id: "clawfinger-bridge",
    start: async () => {
      await bridge.connect();
      api.logger.info(`Clawfinger bridge connected to ${gatewayUrl}`);
    },
    stop: async () => {
      await bridge.disconnect();
      api.logger.info("Clawfinger bridge disconnected");
    },
  });

  // --- Tools (available to LLM agents) ---

  api.registerTool({
    name: "clawfinger_status",
    label: "Clawfinger Status",
    description:
      "Check Clawfinger gateway health, active sessions, and bridge connection status.",
    parameters: Type.Object({}),
    async execute() {
      const status = await client.status();
      return {
        content: [{ type: "text", text: JSON.stringify(status) }],
        details: status,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_sessions",
    label: "Clawfinger Sessions",
    description: "List active call sessions on the Clawfinger gateway.",
    parameters: Type.Object({}),
    async execute() {
      const sessions = await client.getSessions();
      return {
        content: [{ type: "text", text: JSON.stringify(sessions) }],
        details: { sessions },
      };
    },
  });

  api.registerTool({
    name: "clawfinger_call_state",
    label: "Clawfinger Call State",
    description:
      "Get full call state for a session: conversation history, instructions, takeover status.",
    parameters: Type.Object({
      session_id: Type.String({ description: "Session ID" }),
    }),
    async execute(_id: string, params: { session_id: string }) {
      const state = await client.getCallState(params.session_id);
      return {
        content: [{ type: "text", text: JSON.stringify(state) }],
        details: state,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_dial",
    label: "Clawfinger Dial",
    description:
      "Dial an outbound phone call. The phone must be connected via ADB.",
    parameters: Type.Object({
      number: Type.String({
        description: "Phone number to dial (e.g., +49123456789)",
      }),
    }),
    async execute(_id: string, params: { number: string }) {
      const result = await client.dial(params.number);
      return {
        content: [{ type: "text", text: JSON.stringify(result) }],
        details: result,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_hangup",
    label: "Clawfinger Hangup",
    description:
      "Force hang up the active phone call via ADB and end the gateway session.",
    parameters: Type.Object({
      session_id: Type.Optional(
        Type.String({
          description:
            "Session ID to end (optional — auto-detects if only one active)",
        }),
      ),
    }),
    async execute(
      _id: string,
      params: { session_id?: string },
    ) {
      const result = await client.hangup(params.session_id);
      return {
        content: [
          {
            type: "text",
            text: result.ok
              ? "Call hung up."
              : `Hangup failed: ${JSON.stringify(result)}`,
          },
        ],
        details: result,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_inject",
    label: "Clawfinger Inject TTS",
    description:
      "Inject a TTS message into the active call. The text is synthesized and played to the caller.",
    parameters: Type.Object({
      text: Type.String({ description: "Text to synthesize and play" }),
      session_id: Type.Optional(
        Type.String({ description: "Session ID (optional)" }),
      ),
    }),
    async execute(
      _id: string,
      params: { text: string; session_id?: string },
    ) {
      const result = await client.inject(params.text, params.session_id);
      return {
        content: [{ type: "text", text: JSON.stringify(result) }],
        details: result,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_takeover",
    label: "Clawfinger Takeover",
    description:
      "Take over LLM control for a call session. After takeover, use clawfinger_turn_wait to receive caller transcripts, then clawfinger_turn_reply to respond. Call clawfinger_release when done.",
    parameters: Type.Object({
      session_id: Type.String({ description: "Session ID to take over" }),
    }),
    async execute(_id: string, params: { session_id: string }) {
      const ok = await bridge.takeover(params.session_id);
      return {
        content: [
          { type: "text", text: ok ? "Takeover active. Use clawfinger_turn_wait to receive the next caller turn." : "Takeover failed." },
        ],
        details: { ok },
      };
    },
  });

  api.registerTool({
    name: "clawfinger_turn_wait",
    label: "Clawfinger Wait for Turn",
    description:
      "Wait for the next caller turn during takeover. Returns the caller's transcript and a request_id. You MUST then call clawfinger_turn_reply with that request_id and your response text. Times out after 30 seconds if no turn arrives.",
    parameters: Type.Object({
      timeout_ms: Type.Optional(
        Type.Number({ description: "Timeout in ms (default: 30000)", default: 30000 }),
      ),
    }),
    async execute(_id: string, params: { timeout_ms?: number }) {
      const turn = await bridge.popTurnRequest(params.timeout_ms || 30000);
      if (!turn) {
        return {
          content: [
            { type: "text", text: "No turn arrived within timeout. The caller may have hung up or is still speaking. You can call clawfinger_turn_wait again to keep waiting, or clawfinger_release to hand back control." },
          ],
        };
      }
      return {
        content: [
          { type: "text", text: `Caller said: "${turn.transcript}"\n\nrequest_id: ${turn.request_id}\n\nYou MUST now call clawfinger_turn_reply with this request_id and your response.` },
        ],
        details: turn,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_turn_reply",
    label: "Clawfinger Turn Reply",
    description:
      "Send your reply to the caller and wait for their next turn. Returns the next caller transcript + request_id (same as turn_wait). If no next turn arrives within 45s, returns a timeout notice. Call this in a loop for multi-turn conversations.",
    parameters: Type.Object({
      request_id: Type.String({ description: "The request_id from clawfinger_turn_wait or previous turn_reply" }),
      reply: Type.String({ description: "Your response text (will be spoken to the caller via TTS)" }),
    }),
    async execute(_id: string, params: { request_id: string; reply: string }) {
      bridge.sendTurnReply(params.request_id, params.reply);

      // Immediately start waiting for the next turn — eliminates the
      // LLM think-time gap between turn_reply and the next turn_wait
      const next = await bridge.popTurnRequest(45_000);
      if (!next) {
        return {
          content: [
            { type: "text", text: `Reply sent: "${params.reply}"\n\nNo next turn arrived within 45s. The caller may have hung up. Call clawfinger_turn_wait to keep waiting, or clawfinger_release to hand back control.` },
          ],
        };
      }
      return {
        content: [
          { type: "text", text: `Reply sent: "${params.reply}"\n\nNext turn — Caller said: "${next.transcript}"\n\nrequest_id: ${next.request_id}\n\nCall clawfinger_turn_reply again with this request_id and your response.` },
        ],
        details: next,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_release",
    label: "Clawfinger Release",
    description:
      "Release LLM control for a call session back to the local gateway LLM.",
    parameters: Type.Object({
      session_id: Type.String({ description: "Session ID to release" }),
    }),
    async execute(_id: string, params: { session_id: string }) {
      const ok = await bridge.release(params.session_id);
      return {
        content: [
          { type: "text", text: ok ? "Released." : "Release failed." },
        ],
        details: { ok },
      };
    },
  });

  api.registerTool({
    name: "clawfinger_context_set",
    label: "Clawfinger Set Context",
    description:
      "Inject knowledge into a call session. The LLM sees this as context before each user turn. Replaces any existing context.",
    parameters: Type.Object({
      session_id: Type.String({ description: "Session ID" }),
      context: Type.String({ description: "Knowledge text to inject" }),
    }),
    async execute(
      _id: string,
      params: { session_id: string; context: string },
    ) {
      const result = await client.setContext(
        params.session_id,
        params.context,
      );
      return {
        content: [{ type: "text", text: JSON.stringify(result) }],
        details: result,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_context_clear",
    label: "Clawfinger Clear Context",
    description: "Clear injected knowledge from a call session.",
    parameters: Type.Object({
      session_id: Type.String({ description: "Session ID" }),
    }),
    async execute(_id: string, params: { session_id: string }) {
      const result = await client.clearContext(params.session_id);
      return {
        content: [{ type: "text", text: JSON.stringify(result) }],
        details: result,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_call_config_get",
    label: "Clawfinger Get Call Config",
    description:
      "Read current call policy settings: auto-answer, greetings, caller filtering, max duration, auth.",
    parameters: Type.Object({}),
    async execute() {
      const config = await client.getCallConfig();
      return {
        content: [{ type: "text", text: JSON.stringify(config) }],
        details: config,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_call_config_set",
    label: "Clawfinger Set Call Config",
    description:
      "Update call policy settings. Pass only the fields you want to change.",
    parameters: Type.Object({
      config: Type.Record(Type.String(), Type.Unknown(), {
        description: "Config fields to update",
      }),
    }),
    async execute(
      _id: string,
      params: { config: Record<string, unknown> },
    ) {
      const result = await client.setCallConfig(params.config);
      return {
        content: [{ type: "text", text: JSON.stringify(result) }],
        details: result,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_session_end",
    label: "Clawfinger End Session",
    description:
      "Mark a call session as ended (hung up). Moves it from active to ended state.",
    parameters: Type.Object({
      session_id: Type.String({ description: "Session ID to end" }),
    }),
    async execute(_id: string, params: { session_id: string }) {
      const result = await client.endSession(params.session_id);
      return {
        content: [
          {
            type: "text",
            text: result.ok
              ? `Session ${params.session_id} ended.`
              : `Failed to end session: ${JSON.stringify(result)}`,
          },
        ],
        details: result,
      };
    },
  });

  api.registerTool({
    name: "clawfinger_instructions_set",
    label: "Clawfinger Set Instructions",
    description:
      "Set the LLM system instructions. Scope: 'global' (all sessions), 'session' (one session), or 'turn' (consumed after one turn).",
    parameters: Type.Object({
      text: Type.String({ description: "Instruction text" }),
      scope: Type.Optional(
        Type.Union(
          [
            Type.Literal("global"),
            Type.Literal("session"),
            Type.Literal("turn"),
          ],
          {
            description: "Scope: session or turn (default: session). Global scope is disabled.",
            default: "session",
          },
        ),
      ),
      session_id: Type.Optional(
        Type.String({
          description: "Session ID (required for session/turn scope)",
        }),
      ),
    }),
    async execute(
      _id: string,
      params: { text: string; scope?: string; session_id?: string },
    ) {
      const scope = params.scope === "turn" ? "turn" : "session";
      if (!params.session_id) {
        return {
          content: [{ type: "text", text: "Error: session_id is required." }],
          details: { ok: false },
        };
      }
      bridge.sendRaw({
        type: "set_instructions",
        instructions: params.text,
        scope,
        session_id: params.session_id,
      });
      return {
        content: [{ type: "text", text: "Instructions set." }],
        details: { ok: true },
      };
    },
  });

  // --- Slash command ---

  const HELP_TEXT = [
    "Clawfinger commands:",
    "",
    "/clawfinger                                  — this help",
    "/clawfinger status                           — gateway health, bridge, sessions, uptime",
    "/clawfinger sessions                         — list active session IDs",
    "/clawfinger state <session_id>               — full call state (history, instructions, takeover)",
    "/clawfinger dial <number>                    — dial outbound call (e.g. +49123456789)",
    "/clawfinger hangup [session_id]              — force hang up the active call",
    "/clawfinger inject <text>                    — inject TTS into active call (first session)",
    "/clawfinger inject <session_id> <text>       — inject TTS into specific session",
    "/clawfinger takeover <session_id>            — take over LLM control for a session",
    "/clawfinger release <session_id>             — release LLM control back to local LLM",
    "/clawfinger context get <session_id>         — read injected knowledge",
    "/clawfinger context set <session_id> <text>  — inject/replace knowledge",
    "/clawfinger context clear <session_id>       — clear injected knowledge",
    "/clawfinger config call                      — show call policy settings",
    "/clawfinger config tts                       — show TTS voice and speed",
    "/clawfinger config llm                       — show LLM model and params",
    "/clawfinger instructions <text>              — set global LLM instructions",
    "/clawfinger instructions <session_id> <text> — set per-session instructions",
    "/clawfinger end <session_id>                 — mark a session as ended (hung up)",
  ].join("\n");

  api.registerCommand({
    name: "clawfinger",
    description: "Clawfinger gateway control — status, dial, inject, takeover, context, config.",
    acceptsArgs: true,
    handler: async (ctx: { args?: string }) => {
      const args = ctx.args?.trim() || "";
      const tokens = args.split(/\s+/).filter(Boolean);
      const action = (tokens[0] || "help").toLowerCase();

      try {
        // --- status ---
        if (action === "status") {
          const s = await client.status();
          const bridgeOk = bridge.isConnected ? "connected" : "disconnected";
          const agents = s.agents?.length || 0;
          const takenOver = bridge.takenOverSessions.size;
          return {
            text: [
              `Gateway: ${s.mlx_audio?.ok ? "healthy" : "degraded"}`,
              `Bridge: ${bridgeOk}`,
              `Sessions: ${s.active_sessions || 0}`,
              `Agents: ${agents}`,
              `Takeovers: ${takenOver}`,
              `Uptime: ${Math.floor((s.uptime_s || 0) / 60)}m`,
              `LLM: ${s.llm?.model || "unknown"} (${s.llm?.loaded ? "loaded" : "not loaded"})`,
            ].join("\n"),
          };
        }

        // --- sessions ---
        if (action === "sessions") {
          const sessions = await client.getSessions();
          if (!sessions.length) return { text: "No active sessions." };
          return { text: `Active sessions (${sessions.length}):\n${sessions.map((s: string) => `  ${s}`).join("\n")}` };
        }

        // --- state <session_id> ---
        if (action === "state") {
          if (!tokens[1]) return { text: "Usage: /clawfinger state <session_id>" };
          const state = await client.getCallState(tokens[1]);
          const lines = [
            `Session: ${state.session_id}`,
            `Turns: ${state.turn_count}`,
            `Takeover: ${state.agent_takeover ? "yes" : "no"}`,
          ];
          if (state.history?.length) {
            lines.push("", "Recent:");
            for (const msg of state.history.slice(-4)) {
              const preview = String(msg.content || "").slice(0, 80);
              lines.push(`  ${msg.role}: ${preview}`);
            }
          }
          return { text: lines.join("\n") };
        }

        // --- dial <number> ---
        if (action === "dial") {
          if (!tokens[1]) return { text: "Usage: /clawfinger dial <number>" };
          const result = await client.dial(tokens[1]);
          return { text: result.ok ? `Dialing ${tokens[1]}...` : `Dial failed: ${result.detail}` };
        }

        // --- hangup [session_id] ---
        if (action === "hangup") {
          const result = await client.hangup(tokens[1]);
          return { text: result.ok ? `Call hung up.${result.session_id ? ` Session: ${result.session_id}` : ''}` : `Hangup failed: ${JSON.stringify(result)}` };
        }

        // --- inject [session_id] <text> ---
        if (action === "inject") {
          if (!tokens[1]) return { text: "Usage: /clawfinger inject <text>  or  /clawfinger inject <session_id> <text>" };
          // If first arg looks like a session ID (hex, 20+ chars) and there's more text, use it as session_id
          let sid: string | undefined;
          let text: string;
          if (tokens[1].length >= 20 && /^[a-f0-9]+$/i.test(tokens[1]) && tokens[2]) {
            sid = tokens[1];
            text = tokens.slice(2).join(" ");
          } else {
            text = tokens.slice(1).join(" ");
          }
          const result = await client.inject(text, sid);
          return { text: result.ok ? `Injected: "${text}"` : `Inject failed: ${JSON.stringify(result)}` };
        }

        // --- takeover <session_id> ---
        if (action === "takeover") {
          if (!tokens[1]) return { text: "Usage: /clawfinger takeover <session_id>" };
          const ok = await bridge.takeover(tokens[1]);
          return { text: ok ? `Takeover active for ${tokens[1]}` : `Takeover failed for ${tokens[1]}` };
        }

        // --- release <session_id> ---
        if (action === "release") {
          if (!tokens[1]) return { text: "Usage: /clawfinger release <session_id>" };
          const ok = await bridge.release(tokens[1]);
          return { text: ok ? `Released ${tokens[1]}` : `Release failed for ${tokens[1]}` };
        }

        // --- end <session_id> ---
        if (action === "end") {
          if (!tokens[1]) return { text: "Usage: /clawfinger end <session_id>" };
          const result = await client.endSession(tokens[1]);
          return { text: result.ok ? `Session ${tokens[1]} ended.` : `End failed: ${JSON.stringify(result)}` };
        }

        // --- context get|set|clear <session_id> [text] ---
        if (action === "context") {
          const sub = (tokens[1] || "").toLowerCase();
          const sid = tokens[2] || "";

          if (sub === "get" && sid) {
            const ctx = await client.getContext(sid);
            return { text: ctx.has_knowledge ? `Context for ${sid}:\n${ctx.knowledge}` : `No context for ${sid}.` };
          }
          if (sub === "set" && sid && tokens[3]) {
            const text = tokens.slice(3).join(" ");
            await client.setContext(sid, text);
            return { text: `Context set for ${sid}.` };
          }
          if (sub === "clear" && sid) {
            await client.clearContext(sid);
            return { text: `Context cleared for ${sid}.` };
          }
          return { text: "Usage:\n  /clawfinger context get <session_id>\n  /clawfinger context set <session_id> <text>\n  /clawfinger context clear <session_id>" };
        }

        // --- config call|tts|llm ---
        if (action === "config") {
          const sub = (tokens[1] || "call").toLowerCase();
          if (sub === "call") {
            const cfg = await client.getCallConfig();
            return { text: JSON.stringify(cfg, null, 2) };
          }
          if (sub === "tts") {
            const cfg = await client.getTtsConfig();
            return { text: JSON.stringify(cfg, null, 2) };
          }
          if (sub === "llm") {
            const cfg = await client.getLlmConfig();
            return { text: JSON.stringify(cfg, null, 2) };
          }
          return { text: "Usage: /clawfinger config call|tts|llm" };
        }

        // --- instructions <session_id> <text> ---
        if (action === "instructions") {
          if (!tokens[1] || !tokens[2]) return { text: "Usage: /clawfinger instructions <session_id> <text>" };
          const sid = tokens[1];
          const text = tokens.slice(2).join(" ");
          bridge.sendRaw({ type: "set_instructions", instructions: text, scope: "session", session_id: sid });
          return { text: `Instructions set for session ${sid}.` };
        }

        // --- help (default) ---
        return { text: HELP_TEXT };

      } catch (e) {
        return { text: `Error: ${e}` };
      }
    },
  });
}
```

### src/ws-bridge.ts

```typescript
/**
 * Persistent WebSocket bridge to the Clawfinger gateway agent endpoint.
 *
 * - Auto-reconnect with exponential backoff (1s -> 30s max)
 * - Ping/pong heartbeat every 15s
 * - request_id correlation for takeover replies
 * - Event dispatch to registered listeners
 */

type EventCallback = (event: any) => void;

interface PendingRequest {
  resolve: (value: boolean) => void;
  timer: ReturnType<typeof setTimeout>;
}

interface Logger {
  info(msg: string): void;
  warn(msg: string): void;
  error(msg: string): void;
}

interface TurnRequest {
  session_id: string;
  transcript: string;
  request_id: string;
}

interface TurnWaiter {
  resolve: (value: TurnRequest | null) => void;
  timer: ReturnType<typeof setTimeout>;
}

export class WsBridge {
  private gatewayUrl: string;
  private logger: Logger;
  private ws: WebSocket | null = null;
  private listeners: EventCallback[] = [];
  private pendingAcks: Map<string, PendingRequest> = new Map();
  private reconnectDelay = 1000;
  private maxReconnectDelay = 30_000;
  private heartbeatInterval: ReturnType<typeof setInterval> | null = null;
  private shouldConnect = false;
  private turnQueue: TurnRequest[] = [];
  private turnWaiters: TurnWaiter[] = [];

  isConnected = false;
  takenOverSessions: Set<string> = new Set();

  constructor(gatewayUrl: string, logger: Logger) {
    this.gatewayUrl = gatewayUrl.replace(/\/+$/, "");
    this.logger = logger;
  }

  async connect(): Promise<void> {
    this.shouldConnect = true;
    await this.doConnect();
  }

  async disconnect(): Promise<void> {
    this.shouldConnect = false;
    this.stopHeartbeat();
    if (this.ws) {
      this.ws.close();
      this.ws = null;
    }
    this.isConnected = false;
    this.takenOverSessions.clear();
    this.turnQueue.length = 0;
    for (const w of this.turnWaiters) {
      clearTimeout(w.timer);
      w.resolve(null);
    }
    this.turnWaiters.length = 0;
  }

  onEvent(callback: EventCallback): void {
    this.listeners.push(callback);
  }

  /**
   * Take over LLM control for a session.
   * Sends takeover message and waits for ack.
   */
  async takeover(sessionId: string): Promise<boolean> {
    if (!this.ws || !this.isConnected) return false;
    const ok = await this.sendAndWaitAck("takeover", { session_id: sessionId }, "takeover.ack");
    if (ok) this.takenOverSessions.add(sessionId);
    return ok;
  }

  /**
   * Release LLM control for a session back to local gateway.
   */
  async release(sessionId: string): Promise<boolean> {
    if (!this.ws || !this.isConnected) return false;
    const ok = await this.sendAndWaitAck("release", { session_id: sessionId }, "release.ack");
    if (ok) this.takenOverSessions.delete(sessionId);
    return ok;
  }

  /**
   * Send a turn reply with request_id correlation (matches A1 protocol).
   */
  sendTurnReply(requestId: string, reply: string): void {
    this.sendRaw({ reply, request_id: requestId });
  }

  /**
   * Wait for the next turn.request to arrive in the queue.
   * Returns null if timeout expires before a request arrives.
   */
  popTurnRequest(timeoutMs: number): Promise<TurnRequest | null> {
    // If there's already a queued request, return it immediately
    if (this.turnQueue.length > 0) {
      return Promise.resolve(this.turnQueue.shift()!);
    }

    // Otherwise, wait for one to arrive
    return new Promise<TurnRequest | null>((resolve) => {
      const timer = setTimeout(() => {
        const idx = this.turnWaiters.findIndex((w) => w.resolve === resolve);
        if (idx !== -1) this.turnWaiters.splice(idx, 1);
        resolve(null);
      }, timeoutMs);

      this.turnWaiters.push({ resolve, timer });
    });
  }

  /**
   * Inject context into a session via WS.
   */
  async injectContext(sessionId: string, text: string): Promise<boolean> {
    return this.sendAndWaitAck(
      "inject_context",
      { session_id: sessionId, context: text },
      "inject_context.ack",
    );
  }

  /**
   * Clear context for a session via WS.
   */
  async clearContext(sessionId: string): Promise<boolean> {
    return this.sendAndWaitAck(
      "clear_context",
      { session_id: sessionId },
      "clear_context.ack",
    );
  }

  /**
   * Send a raw JSON message on the WebSocket.
   */
  sendRaw(msg: Record<string, unknown>): void {
    if (this.ws && this.isConnected) {
      this.ws.send(JSON.stringify(msg));
    }
  }

  // --- Internal ---

  private async doConnect(): Promise<void> {
    const wsUrl = this.gatewayUrl.replace(/^http/, "ws") + "/api/agent/ws";
    return new Promise<void>((resolve) => {
      try {
        this.ws = new WebSocket(wsUrl);
      } catch (err) {
        this.logger.error(`WS connect error: ${err}`);
        this.scheduleReconnect();
        resolve();
        return;
      }

      this.ws.onopen = () => {
        this.isConnected = true;
        this.reconnectDelay = 1000;
        this.startHeartbeat();
        this.logger.info("WS bridge connected");
        resolve();
      };

      this.ws.onmessage = (event: MessageEvent) => {
        try {
          const msg = JSON.parse(String(event.data));
          this.handleMessage(msg);
        } catch {
          // ignore non-JSON
        }
      };

      this.ws.onclose = () => {
        this.isConnected = false;
        this.stopHeartbeat();
        this.takenOverSessions.clear();
        this.turnQueue.length = 0;
        for (const w of this.turnWaiters) {
          clearTimeout(w.timer);
          w.resolve(null);
        }
        this.turnWaiters.length = 0;
        if (this.shouldConnect) {
          this.scheduleReconnect();
        }
      };

      this.ws.onerror = (err: Event) => {
        this.logger.warn(`WS error: ${err}`);
      };
    });
  }

  private handleMessage(msg: any): void {
    const msgType = String(msg.type || "");

    // Check for pending ack resolution
    if (msgType && this.pendingAcks.has(msgType)) {
      const pending = this.pendingAcks.get(msgType)!;
      clearTimeout(pending.timer);
      this.pendingAcks.delete(msgType);
      pending.resolve(msg.ok !== false);
    }

    // Dispatch to listeners
    for (const cb of this.listeners) {
      try {
        cb(msg);
      } catch {
        // listener errors should not break the bridge
      }
    }

    // Queue turn.request events for popTurnRequest consumers
    if (msgType === "turn.request") {
      // Fields may be at top level or nested in msg.data
      const d = msg.data || msg;
      const request_id = d.request_id || msg.request_id;
      if (request_id) {
        const turn: TurnRequest = {
          session_id: d.session_id || msg.session_id || "",
          transcript: d.transcript || msg.transcript || "",
          request_id,
        };

        // Discard any older requests for the same session — they're stale
        // (gateway already timed out and fell back to local LLM)
        this.turnQueue = this.turnQueue.filter(
          (t) => t.session_id !== turn.session_id,
        );

        // If someone is waiting, deliver directly; otherwise queue
        if (this.turnWaiters.length > 0) {
          const waiter = this.turnWaiters.shift()!;
          clearTimeout(waiter.timer);
          waiter.resolve(turn);
        } else {
          this.turnQueue.push(turn);
        }
      }
    }
  }

  private async sendAndWaitAck(
    type: string,
    payload: Record<string, unknown>,
    ackType: string,
    timeout = 10_000,
  ): Promise<boolean> {
    if (!this.ws || !this.isConnected) return false;

    return new Promise<boolean>((resolve) => {
      const timer = setTimeout(() => {
        this.pendingAcks.delete(ackType);
        resolve(false);
      }, timeout);

      this.pendingAcks.set(ackType, { resolve, timer });
      this.ws!.send(JSON.stringify({ type, ...payload }));
    });
  }

  private startHeartbeat(): void {
    this.stopHeartbeat();
    this.heartbeatInterval = setInterval(() => {
      if (this.ws && this.isConnected) {
        this.ws.send(JSON.stringify({ type: "ping" }));
      }
    }, 15_000);
  }

  private stopHeartbeat(): void {
    if (this.heartbeatInterval) {
      clearInterval(this.heartbeatInterval);
      this.heartbeatInterval = null;
    }
  }

  private scheduleReconnect(): void {
    if (!this.shouldConnect) return;
    const delay = this.reconnectDelay;
    this.reconnectDelay = Math.min(this.reconnectDelay * 2, this.maxReconnectDelay);
    this.logger.info(`WS reconnecting in ${delay}ms...`);
    setTimeout(() => {
      if (this.shouldConnect) this.doConnect();
    }, delay);
  }
}
```

