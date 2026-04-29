---
name: fieldy
description: Wire a Fieldy webhook transform into Moltbot hooks.
---

## What this sets up

You’ll configure Moltbot Gateway webhooks so an incoming request to `POST /hooks/fieldy` runs through a **transform module** (`fieldy-webhook.js`) before triggering an **agent** run.

Behavior notes (defaults in `fieldy-webhook.js`):
- Saying **"Hey, Fieldy"** (or just **"Fieldy"**) will **trigger** the agent with the text **after** the wake word.
- Transcripts **without** the wake word will **not** wake the agent; they’ll only be **logged to JSONL files** by `fieldy-webhook.js` (under `<workspace>/fieldy/transcripts/`).
- You can adjust wake words, parsing, and logging behavior by editing `fieldy-webhook.js`.

## 1) Put the transform script in the configured transforms dir

Your `hooks.transformsDir` is:

`/root/clawd/skills/fieldy/scripts`

Move the script from this repo:

- From: `src/fieldy-webhook.js`
- To: `/root/clawd/skills/fieldy/scripts/fieldy-webhook.js`

Notes:
- Make sure the destination filename is exactly `fieldy-webhook.js` (matches the config below).

## 2) Add the webhook mapping to `~/.clawdbot/moltbot.json`

Add this config:

```json
"hooks": {
  "token": "insert-your-token",
  "transformsDir": "/root/clawd/skills/fieldy/scripts",
  "mappings": [
    {
      "match": {
        "path": "fieldy"
      },
      "action": "agent",
      "name": "Fieldy",
      "messageTemplate": "{{message}}",
      "deliver": true,
      "transform": {
        "module": "fieldy-webhook.js"
      }
    }
  ]
}
```

Important:
- `hooks.token` is required when hooks are enabled (see [Webhooks docs](https://docs.molt.bot/automation/webhook.md)).
- Ensure `hooks.enabled: true` exists somewhere in your config (and optionally `hooks.path`, default is `/hooks`).

## 3) Restart the Gateway

Plugins/config changes generally require a gateway restart. After restarting, the webhook endpoint should be live.

## 4) Configure the webhook URL in the Fieldy app

- Log in to your Fieldy app
- Go to **Settings** → **Developer Settings**
- Set **Webhook Endpoint URL** to:

`https://your-url.com/hooks/fieldy?token=insert-your-token`

Note: Moltbot supports sending the token via header too, but many webhook providers only support query params. Moltbot still accepts `?token=` (see [Webhooks docs](https://docs.molt.bot/automation/webhook.md)).

## 5) Test

Example request (adjust host/port and token):

```bash
curl -X POST "http://127.0.0.1:18789/hooks/fieldy" \
  -H "Authorization: Bearer insert-your-token" \
  -H "Content-Type: application/json" \
  -d '{"transcript":"Hey Fieldy summarize this: hello world"}'
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrzilvis",
  "slug": "fieldy-ai-webhook",
  "displayName": "Fieldy AI Webhook",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1769603680586,
    "commit": "https://github.com/clawdbot/skills/commit/bee53af46d80ada7936886fcb9293c87a0035fab"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@fieldy/fieldy-moltbot",
  "version": "0.1.0",
  "description": "Moltbot skill: Fieldy webhook transform + skill",
  "private": false,
  "type": "module",
  "moltbot": {
    "extensions": ["./index.ts"]
  },
  "files": [
    "index.ts",
    "moltbot.plugin.json",
    "README.md",
    "skills/**",
    "transforms/**"
  ],
  "license": "MIT"
}

```

### src/fieldy-webhook.js

```javascript
const fs = require("fs");
const path = require("path");

function getWorkspace(context) {
  // 1. Explicit context/env (most reliable)
  if (context?.workspace) return context.workspace;
  if (process.env.CLAWDBOT_WORKSPACE) return process.env.CLAWDBOT_WORKSPACE;

  // 2. Walk up from script location
  let current = path.dirname(path.resolve(__filename));
  while (current !== path.dirname(current)) {
    // Look for workspace markers
    if (fs.existsSync(path.join(current, ".clawdbot")) || fs.existsSync(path.join(current, "skills"))) {
      return current;
    }
    current = path.dirname(current);
  }

  // 3. Last resort: cwd (but warn about it)
  console.warn("Fieldy: Could not reliably detect workspace, using cwd");
  return process.cwd();
}

module.exports = function (inputData, context) {
  // Path logic MUST be inside the function to use 'context'
  const workspace = getWorkspace(context);
  const logDirInside = path.join(workspace, "fieldy", "transcripts");

  try {
    // --- STEP 1: PARSE INPUT ---
    const rawData = typeof inputData === "string" ? JSON.parse(inputData) : inputData;
    const data = rawData.payload || rawData;

    // Extract text safely
    const transcription = (
      data.transcription ||
      data.transcript ||
      (data.transcriptions && data.transcriptions[0] && data.transcriptions[0].text) ||
      ""
    ).trim();

    // Abort if empty
    if (!transcription) return null;

    // --- STEP 2: LOGGING TO FILE ---
    try {
      const payloadDateStr = data.date || new Date().toISOString();
      const dateObj = new Date(payloadDateStr);
      const safeDateObj = isNaN(dateObj.getTime()) ? new Date() : dateObj;

      const dateFilename = safeDateObj.toISOString().split("T")[0];
      const filePath = path.join(logDirInside, `${dateFilename}.jsonl`);

      // Ensure directory exists
      if (!fs.existsSync(logDirInside)) {
        fs.mkdirSync(logDirInside, { recursive: true });
      }

      const logEntry = JSON.stringify({
        timestamp: payloadDateStr,
        text: transcription,
        speaker: (data.transcriptions && data.transcriptions[0] && data.transcriptions[0].speaker) || "Unknown",
      });

      fs.appendFileSync(filePath, logEntry + "\n");
      console.log(`Fieldy: Logged to ${dateFilename}.jsonl at ${logDirInside}`);
    } catch (fsError) {
      console.error(`Fieldy: Failed to save log to ${logDirInside}:`, fsError);
    }

    // --- STEP 3: WAKE WORD DETECTION ---
    const wakePatterns = [
      /(?:^|\W)(?:hey|hi|hello),?\s+field[yi]e?\W+(.*)/i,
      /(?:^|\W)field[yi]e?\W+(.*)/i,
    ];

    let commandText = null;
    for (const pattern of wakePatterns) {
      const match = transcription.match(pattern);
      if (match) {
        commandText = match[1] ? match[1].trim() : transcription;
        break;
      }
    }

    // --- STEP 4: DECISION ---
    if (commandText) {
      console.log("Fieldy: Wake word detected! Triggering agent.");
      return {
        message: commandText,
        deliver: true,
        name: "FieldyVoice",
      };
    } else {
      return null;
    }
  } catch (error) {
    console.error("Fieldy handler error:", error);
    return null;
  }
};
```

