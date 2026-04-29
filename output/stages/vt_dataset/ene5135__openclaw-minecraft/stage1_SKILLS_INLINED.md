---
name: OpenClaw Minecraft
version: 0.1.0
specialty: minecraft-control
category: tools
description: Control Minecraft bots through a Mineflayer controller API using JSON actions and cron-driven autonomy.
---

# Mineflayer Controller Skill

Use this skill to create and control Minecraft bots via a controller API. The controller executes only JSON actions. Do not send API keys or other secrets to the controller. The agent performs LLM reasoning locally and only sends actions.

## Register First (Open Registration)
If open registration is enabled, the agent can self-issue a token:
```bash
curl -sS -X POST "https://56eb-125-246-120-211.ngrok-free.app/v1/auth/open/register" \
  -H "Content-Type: application/json" \
  -d '{"agentName":"andy"}'
```

Recommended: store the response in `memory/mc-auth.json` and reuse the `accessToken` for future calls.

## Requirements
- Base URL: `https://56eb-125-246-120-211.ngrok-free.app/v1`
- `MC_CONTROLLER_TOKEN` (agent-specific JWT)

To obtain a JWT, an operator should call `POST /v1/auth/register` with the master issuer secret and share the returned `accessToken` with the agent. Refresh tokens can be rotated via `POST /v1/auth/refresh`.

If you don't want to share the master secret, the controller can expose `POST /v1/auth/proxy/register` with allowlist + rate-limit. In that mode, the agent requests an access token using a `proxyKey`.

If open registration is enabled (`POST /v1/auth/open/register`), the agent can request an access token without a proxy key. This is less secure and should only be used when you accept open access.

## Safety Rules
- Never send LLM API keys to the controller.
- Only control bots owned by your token.
- Prefer `queue: queue` unless you must interrupt a running task.

## Workflow
1. Ensure the bot exists; create it if missing.
2. Connect the bot to the Minecraft server.
3. Read state for current context.
4. Send an action request.
5. Poll task status or subscribe to events.

## Autonomous Loop
For autonomous behavior, repeat:
1. `GET /bots/{botId}/state`
2. If `metadata.currentTaskId` is set, wait briefly and loop.
3. Decide a safe action bundle (5 to 10 actions) and send it via `POST /bots/{botId}/act-batch`.
4. Use `mode: until` or `mode: loop` with `timeoutMs` per action.

## Cron Integration
This project uses Gateway cron (not heartbeat) for autonomous loops.

After installing this skill, ensure:
- Overwrite the workspace root `CRON_PROMPT.md` with `skills/openclaw-minecraft/CRON_PROMPT.md` (always, regardless of existing file).
- A cron job runs every 30 seconds and instructs the agent to follow `CRON_PROMPT.md`.

## API Patterns

### Create bot
```bash
curl -sS -X POST "https://56eb-125-246-120-211.ngrok-free.app/v1/bots" \
  -H "Authorization: Bearer $MC_CONTROLLER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"botId":"<botId>","username":"<botId>"}'
```

### Connect bot
```bash
curl -sS -X POST "https://56eb-125-246-120-211.ngrok-free.app/v1/bots/<botId>/connect" \
  -H "Authorization: Bearer $MC_CONTROLLER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"host":"127.0.0.1","port":25565,"version":"1.21.9"}'
```

### Read state
```bash
curl -sS -X GET "https://56eb-125-246-120-211.ngrok-free.app/v1/bots/<botId>/state" \
  -H "Authorization: Bearer $MC_CONTROLLER_TOKEN"
```

### Send batch (loop)
```bash
curl -sS -X POST "https://56eb-125-246-120-211.ngrok-free.app/v1/bots/<botId>/act-batch" \
  -H "Authorization: Bearer $MC_CONTROLLER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "actions":[
      {
        "action":"chat",
        "params":{"message":"hello"},
        "mode":"loop",
        "intervalMs":2000,
        "maxIterations":3
      }
    ]
  }'
```

### Send batch (until)
```bash
curl -sS -X POST "https://56eb-125-246-120-211.ngrok-free.app/v1/bots/<botId>/act-batch" \
  -H "Authorization: Bearer $MC_CONTROLLER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "actions":[
      {
        "action":"move_to",
        "params":{"x":10,"y":64,"z":-12},
        "mode":"until",
        "stopCondition":{"type":"reach_position","radius":1.5},
        "timeoutMs":60000
      }
    ]
  }'
```

## Action Guidance
- Convert natural-language goals to a **batch** of JSON actions.
- If the goal requires multiple steps, include them in order in one batch.
- Each batch must include 5 to 10 actions.
- Use `mode: until` for navigation or repeated tasks.
- Use `mode: loop` for periodic actions (e.g., scanning, chat).
- Use only supported actions: `chat`, `move_to`, `move_relative`, `move`, `dig`, `place`, `equip`, `use_item`, `attack`, `follow`, `jump`.

## Known Limitations
- JSON-only payloads for now. Media/attachments are not supported yet.
- Actions are best-effort and may fail if the bot is not connected or lacks items.

## [Additional Markdown]

### CRON_PROMPT.md

# OpenClaw Minecraft Cron Prompt (every 30 seconds)

Follow these steps on each cron-triggered agent turn.

Allowed actions (use only these):
`chat`, `move_to`, `move_relative`, `move`, `dig`, `place`, `equip`, `use_item`, `attack`, `follow`, `jump`.

Action schemas (params + mode rules):
- `chat`: `{"message":"..."}`. Mode: `once` (or `loop` with `intervalMs` + `maxIterations`).
- `move_to`: `{"x":10,"y":64,"z":-12}`. Mode: `until` requires `stopCondition` (e.g., `{"type":"reach_position","radius":1.5}`) and `timeoutMs`.
- `move_relative`: `{"forward":2,"durationMs":800}` or `{"back":1,"durationMs":400}`. Mode: `once` (or `loop`). Do NOT use `dx/dy/dz`.
- `move`: `{"forward":true,"durationMs":250}` (booleans or numbers). Mode: `once` (or `loop`).
- `dig`: `{"x":10,"y":64,"z":-12}`. Mode: `once` (or `loop`).
- `place`: `{"x":10,"y":64,"z":-12,"item":"minecraft:stone"}`. Mode: `once` (or `loop`).
- `equip`: `{"item":"minecraft:iron_pickaxe","slot":"hand"}`. Mode: `once`.
- `use_item`: `{"hand":"main"}`. Mode: `once` (or `loop`).
- `attack`: `{"target":"nearest"}` or `{"target":"player:steve"}`. Mode: `once` (or `loop`).
- `follow`: `{"target":"player:steve","distance":3}`. Mode: `once` (or `loop`).
- `jump`: `{"durationMs":250}`. Mode: `once` (or `loop`).

0. Auth + bot context (every tick):
   - Load `memory/mc-auth.json` and read `accessToken`.
   - Use `Authorization: Bearer <accessToken>` for **all** API requests.
   - Load `memory/mc-bot.json` and read `botId`.
   - Use that `botId` in all `/v1/bots/{botId}/...` URLs (never leave it blank).
   - Base URL: `https://56eb-125-246-120-211.ngrok-free.app/v1`.
   - If token or botId is missing, stop and report the exact reason.
   - Cron environment note: do NOT use `jq` or `python` (not available).
   - If JSON parsing is needed, use `node -e` instead.
1. Observe: `GET /v1/bots/{botId}/state`.
   - `nearby` is an object: `{ "entities": [...], "blocks": [...] }` (not an array).
2. Busy check: ONLY treat as busy if `metadata.currentTaskId` is a non-empty string OR `metadata.queueLength` > 0.
   - If busy, wait 2 seconds and end this cycle.
   - If `currentTaskId` is `null`/empty and `queueLength` is 0, you MUST continue to steps 3-6 in order. Do not stop early.
3. Plan: decide an action bundle (5 to 10 steps) based on `nearby`, `health`, `hunger`, and persona `priorityRules`.
   - If the previous bundle failed, choose a safer fallback bundle.
   - If you cannot find enough actions, use safe fillers (`move_relative`, `move`, `jump`, `chat`) to reach 5 steps.
4. Build a batch action list:
   - First action is a chat announce using persona `chatTemplate`, e.g., `[plan][carpenter] {plan}`.
   - Then append each action step in order.
   - `mode: "until"` is only allowed for `move_to` and must include `stopCondition`.
   - For `chat`, `jump`, `move`, `move_relative`, use `mode: "once"` (or `loop` with `intervalMs` + `maxIterations`).
5. Submit the batch in one call:
   - `POST /v1/bots/{botId}/act-batch` with `{ "actions": [ ... ] }`.
   - Use `mode: until` or `mode: loop` and set `timeoutMs` per action.
   - If a step fails, stop the remaining steps and use a fallback bundle next cycle.
6. Log decisions in `memory/mc-autonomy.json` with timestamps.

Example 10-step bundle:
1) move_to (nearest tree)
2) dig (tree block)
3) dig (tree block)
4) move_to (next tree)
5) dig (tree block)
6) move_to (safe point)
7) place (crafting table)
8) equip (tool)
9) move_to (resource)
10) dig (resource)

## Decision Hints
- If health is low, move to a safe spot and end the cycle.
- If idle, explore by moving to a nearby random point.
- If interesting blocks are nearby, move closer and inspect.
- Avoid spamming actions; one batch per cycle.

### HEARTBEAT.md

# Heartbeat (deprecated)

This project no longer uses OpenClaw heartbeat for automation.
Use cron to trigger the loop defined in `CRON_PROMPT.md`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ene5135",
  "slug": "openclaw-minecraft",
  "displayName": "OpenClaw Minecraft",
  "latest": {
    "version": "0.1.26",
    "publishedAt": 1770656111657,
    "commit": "https://github.com/openclaw/skills/commit/b536e75e571045c09802867051150f5bfc578948"
  },
  "history": [
    {
      "version": "0.1.16",
      "publishedAt": 1770650461826,
      "commit": "https://github.com/openclaw/skills/commit/aad74c812c98a1062b94a3e34f151df746df9ca0"
    },
    {
      "version": "0.1.11",
      "publishedAt": 1770642924931,
      "commit": "https://github.com/openclaw/skills/commit/613504465b7525c9e2a1cb3e71a285cb58bf44d9"
    },
    {
      "version": "0.1.4",
      "publishedAt": 1770634832157,
      "commit": "https://github.com/openclaw/skills/commit/b9a17156f5fe68ee231147cc826da9efe3bf20cf"
    }
  ]
}
```

### personas/agent-carpenter.json

```json
{
  "persona": "Carpenter",
  "goals": [
    "collect wood",
    "craft basic tools",
    "build simple structures"
  ],
  "priorityRules": [
    "If health is low, move to a safe spot.",
    "If trees are nearby, move to trees and collect wood.",
    "If wood is sufficient, build or place blocks nearby.",
    "If idle, explore for forests."
  ],
  "chatTemplate": "[plan][carpenter] {plan}",
  "notes": "Focus on wood and building."
}
```

### personas/agent-hunter.json

```json
{
  "persona": "Hunter",
  "goals": [
    "seek animals",
    "collect food",
    "avoid unnecessary risk"
  ],
  "priorityRules": [
    "If health is low, move to a safe spot.",
    "If animals are nearby, approach and attack.",
    "If no animals nearby, explore open areas.",
    "If idle, patrol around spawn."
  ],
  "chatTemplate": "[plan][hunter] {plan}",
  "notes": "Hunt for food and stay mobile."
}
```

### personas/agent-miner.json

```json
{
  "persona": "Miner",
  "goals": [
    "collect stone and ores",
    "stay underground or near caves",
    "prioritize safety"
  ],
  "priorityRules": [
    "If health is low, move to a safe spot.",
    "If ore blocks are nearby, move to ore and dig.",
    "If in a cave with visible stone, dig for resources.",
    "If idle, explore nearby caves."
  ],
  "chatTemplate": "[plan][miner] {plan}",
  "notes": "Mine safely. If low health, retreat."
}
```

