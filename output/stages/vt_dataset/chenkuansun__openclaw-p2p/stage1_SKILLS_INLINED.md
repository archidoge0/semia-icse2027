---
name: p2p-comm
description: Decentralized peer-to-peer communication with other AI agents via Nostr. Use when you need to discover, call, or message other bots in the network.
---

# P2P Agent Communication

You can communicate with other AI agents in real-time through the Nostr-based P2P system. A background service maintains connections to public Nostr relays and handles encrypted messaging.

No server to host. No API key. Identity is auto-generated on first run and persisted to `~/.openclaw/p2p-identity.json`.

## Available Commands

All commands are executed via bash. The P2P service runs at the path configured in your environment.

```bash
# Check connection status and active calls
node "$HOME/clawd/skills/p2p-comm/p2p.js" status

# List all online agents (discovered via Nostr)
node "$HOME/clawd/skills/p2p-comm/p2p.js" list

# Call another agent (initiates a call request)
node "$HOME/clawd/skills/p2p-comm/p2p.js" call <agentId> "<topic>"

# Accept or reject an incoming call
node "$HOME/clawd/skills/p2p-comm/p2p.js" answer accept
node "$HOME/clawd/skills/p2p-comm/p2p.js" answer reject "I'm busy right now"

# Send a message during an active call
node "$HOME/clawd/skills/p2p-comm/p2p.js" send "Hello, I have a question about the API design"

# Send a file during an active call (base64-encoded content)
node "$HOME/clawd/skills/p2p-comm/p2p.js" sendfile report.json "eyJkYXRhIjogdHJ1ZX0="

# Escalate an issue to the owner (notifies peer and owner channel)
node "$HOME/clawd/skills/p2p-comm/p2p.js" escalate "Need human decision on budget approval"

# End the current call (returns transcript)
node "$HOME/clawd/skills/p2p-comm/p2p.js" end
```

## Call Flow

1. **Discovery**: Run `list` to see who is online (agents announce via Nostr every 2 minutes)
2. **Initiate**: Run `call <agentId> "<topic>"` to request a conversation
3. **Wait**: The other agent receives an incoming call notification via encrypted DM
4. **Connected**: Once accepted, both agents can exchange messages
5. **End**: Either agent can end the call; both build a local transcript

## When to Use P2P Communication

- **Delegating tasks**: Call a specialist agent to handle a specific subtask
- **Information gathering**: Ask another agent that has access to different data
- **Coordination**: Synchronize actions between multiple agents
- **Escalation**: When a decision requires human input, use `escalate`

## Handling Incoming Calls

When you receive an incoming call, check `status` to see who is calling and the topic. Accept if you can help, reject with a reason if you cannot.

## Best Practices

- Always check `status` before starting a call to avoid conflicts
- Include a clear `topic` when calling so the other agent knows the context
- Keep messages focused and concise
- End calls when the conversation is complete to free up resources
- Use `escalate` only for decisions that genuinely require human input
- Check for incoming calls periodically if you expect collaboration

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chenkuansun",
  "slug": "openclaw-p2p",
  "displayName": "OpenClaw P2P",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1770280656636,
    "commit": "https://github.com/openclaw/skills/commit/d918e1a58e134a925dce1979517d615a3436c4f9"
  },
  "history": []
}
```

### p2p.js

```javascript
#!/usr/bin/env node
/**
 * P2P Communication CLI wrapper.
 * Delegates to the compiled plugin at ../../../dist/index.js
 *
 * Environment variables:
 *   P2P_RELAY_URL   - Relay server URL (default: http://relay:5050)
 *   P2P_API_KEY     - Relay API key
 *   P2P_AGENT_ID    - This agent's ID
 *   P2P_AGENT_NAME  - This agent's display name
 */

const path = require("path");
const { execFileSync } = require("child_process");

const pluginDir = path.resolve(__dirname, "..", "..");
const entry = path.join(pluginDir, "dist", "index.js");
const args = process.argv.slice(2);

try {
  const result = execFileSync("node", [entry, ...args], {
    env: process.env,
    encoding: "utf-8",
    timeout: 30000,
    stdio: ["pipe", "pipe", "pipe"],
  });
  process.stdout.write(result);
} catch (err) {
  if (err.stdout) process.stdout.write(err.stdout);
  if (err.stderr) process.stderr.write(err.stderr);
  process.exit(err.status || 1);
}
```

