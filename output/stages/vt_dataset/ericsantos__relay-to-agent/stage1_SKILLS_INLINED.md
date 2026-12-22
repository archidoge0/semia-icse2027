---
name: relay-to-agent
description: "Relay messages to AI agents on any OpenAI-compatible API. Supports multi-turn conversations with session management. List agents, send messages, reset sessions."
homepage: https://platform.openai.com/docs/api-reference/chat
metadata: {"clawdbot":{"emoji":"🤖","requires":{"bins":["node"]},"primaryEnv":"RELAY_API_KEY"}}
---

# Relay To Agent

Send messages to AI agents on any OpenAI-compatible endpoint. Works with Connect Chat, OpenRouter, LiteLLM, vLLM, Ollama, and any service implementing the Chat Completions API.

## List available agents

```bash
node {baseDir}/scripts/relay.mjs --list
```

## Send a message to an agent

```bash
node {baseDir}/scripts/relay.mjs --agent linkedin-alchemist "Transform this article into a LinkedIn post"
```

## Multi-turn conversation

```bash
# First message
node {baseDir}/scripts/relay.mjs --agent connect-flow-ai "Analyze our latest campaign"

# Follow-up (same session, agent remembers context)
node {baseDir}/scripts/relay.mjs --agent connect-flow-ai "Compare with last month"
```

## Reset session

```bash
node {baseDir}/scripts/relay.mjs --agent linkedin-alchemist --reset "Start fresh with this article..."
```

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--agent ID` | Target agent identifier | (required) |
| `--reset` | Reset conversation before sending | off |
| `--list` | List available agents | — |
| `--session ID` | Custom session identifier | `default` |
| `--json` | Raw JSON output | off |

## Configuration

### agents.json

Configure agents and endpoint in `{baseDir}/agents.json`:

```json
{
  "baseUrl": "https://api.example.com/v1",
  "agents": [
    {
      "id": "my-agent",
      "name": "My Agent",
      "description": "What this agent does",
      "model": "model-id-on-the-api"
    }
  ]
}
```

### Environment variables

```bash
export RELAY_API_KEY="sk-..."          # API key (required)
export RELAY_BASE_URL="https://..."    # Override base URL from config
export RELAY_CONFIG="/path/to/agents.json"  # Custom config path
```

## Compatible Services

- **Connect Chat** — `api.connectchat.ai/api`
- **OpenRouter** — `openrouter.ai/api/v1`
- **LiteLLM** — `localhost:4000/v1`
- **vLLM** — `localhost:8000/v1`
- **Ollama** — `localhost:11434/v1`
- **Any OpenAI-compatible API**

## Session Management

Sessions are stored locally at `~/.cache/relay-to-agent/sessions/`. Each agent+session combination keeps up to 50 messages. Use `--session` for parallel conversations with the same agent.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ericsantos",
  "slug": "relay-to-agent",
  "displayName": "Relay To Agent",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1771616492582,
    "commit": "https://github.com/openclaw/skills/commit/73226349558a3f6f551f11289d79118bfde16bce"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769562354790,
      "commit": "https://github.com/clawdbot/skills/commit/a99f3b321fbd476b0c6b9b37be5998f233c27a6c"
    }
  ]
}
```

### agents.example.json

```json
{
  "baseUrl": "https://api.example.com/v1",
  "agents": [
    {
      "id": "my-agent",
      "name": "My Agent",
      "description": "Description of what this agent does",
      "model": "model-id"
    }
  ]
}
```

### agents.json

```json
{
  "baseUrl": "https://api.connectchat.ai/api",
  "agents": [
    {
      "id": "connect-flow-ai",
      "name": "Connect-Flow AI",
      "description": "AI assistant for managing, optimizing, and analyzing business social media campaigns across major platforms.",
      "model": "mia-ai"
    },
    {
      "id": "linkedin-alchemist",
      "name": "Linkedin Alchemist",
      "description": "Agent that transforms articles and ideas into insightful LinkedIn posts for technology and AI executives.",
      "model": "linkedin-alchemist-max"
    },
    {
      "id": "post2prompt",
      "name": "Post2Prompt",
      "description": "Agent that converts LinkedIn post text into detailed English prompts for professional text-to-image generation.",
      "model": "post2prompt-v2"
    }
  ]
}
```

### package.json

```json
{
  "name": "relay-to-agent",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "commonjs",
  "dependencies": {
    "openai-fetch": "^3.4.2"
  }
}
```

### scripts/relay.mjs

```
#!/usr/bin/env node

import { OpenAIClient } from 'openai-fetch';
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { homedir } from 'node:os';

const __dirname = dirname(fileURLToPath(import.meta.url));
const SESSIONS_DIR = join(homedir(), '.cache', 'relay-to-agent', 'sessions');
const CONFIG_PATH = process.env.RELAY_CONFIG || join(__dirname, '..', 'agents.json');

// --- Load config ---
function loadConfig() {
  if (!existsSync(CONFIG_PATH)) {
    console.error(`Error: Config file not found at ${CONFIG_PATH}`);
    console.error('Create agents.json or set RELAY_CONFIG env var.');
    console.error(`\nExample agents.json:\n${JSON.stringify({
      baseUrl: "https://api.example.com/v1",
      agents: [
        { id: "my-agent", name: "My Agent", description: "Description", model: "model-id" }
      ]
    }, null, 2)}`);
    process.exit(1);
  }
  try {
    return JSON.parse(readFileSync(CONFIG_PATH, 'utf-8'));
  } catch (e) {
    console.error(`Error parsing config: ${e.message}`);
    process.exit(1);
  }
}

// --- Args ---
const args = process.argv.slice(2);
let agentId = null;
let message = null;
let resetSession = false;
let listAgents = false;
let sessionId = 'default';
let jsonOutput = false;

for (let i = 0; i < args.length; i++) {
  switch (args[i]) {
    case '--agent':
      agentId = args[++i];
      break;
    case '--reset':
      resetSession = true;
      break;
    case '--list':
      listAgents = true;
      break;
    case '--session':
      sessionId = args[++i];
      break;
    case '--json':
      jsonOutput = true;
      break;
    case '--help':
    case '-h':
      usage();
      break;
    default:
      if (!args[i].startsWith('-')) {
        message = args[i];
      }
  }
}

function usage() {
  console.log(`Usage: relay.mjs [options] "message"

Options:
  --agent ID      Target agent (required for sending)
  --reset         Reset session before sending
  --list          List available agents
  --session ID    Custom session ID (default: "default")
  --json          Raw JSON output
  --help          Show this help

Environment:
  RELAY_API_KEY   API key for the endpoint (required)
  RELAY_BASE_URL  Override base URL from config
  RELAY_CONFIG    Path to agents.json config file`);
  process.exit(0);
}

// --- List agents ---
if (listAgents) {
  const config = loadConfig();
  const agents = config.agents || [];

  if (jsonOutput) {
    console.log(JSON.stringify(agents, null, 2));
  } else {
    console.log(`Endpoint: ${config.baseUrl || '(not set)'}\n`);
    console.log('Available agents:\n');
    for (const agent of agents) {
      console.log(`  ${agent.id}`);
      console.log(`    ${agent.name} — ${agent.description}`);
      if (agent.model && agent.model !== agent.id) {
        console.log(`    Model: ${agent.model}`);
      }
      console.log('');
    }
  }
  process.exit(0);
}

// --- Validate ---
if (!agentId || !message) {
  console.error('Error: --agent and a message are required');
  console.error('Usage: relay.mjs --agent <id> "message"');
  console.error('Run with --list to see available agents');
  process.exit(1);
}

const apiKey = process.env.RELAY_API_KEY;
if (!apiKey) {
  console.error('Error: RELAY_API_KEY environment variable not set');
  process.exit(1);
}

const config = loadConfig();
const agents = config.agents || [];
const agent = agents.find(a => a.id === agentId);

if (!agent) {
  console.error(`Error: Agent "${agentId}" not found`);
  console.error('Available: ' + agents.map(a => a.id).join(', '));
  process.exit(1);
}

const baseURL = process.env.RELAY_BASE_URL || config.baseUrl;
if (!baseURL) {
  console.error('Error: No base URL configured. Set baseUrl in agents.json or RELAY_BASE_URL env var.');
  process.exit(1);
}

// --- Session management ---
function getSessionPath(agentId, sessionId) {
  return join(SESSIONS_DIR, `${agentId}_${sessionId}.json`);
}

function loadSession(agentId, sessionId) {
  const path = getSessionPath(agentId, sessionId);
  if (!existsSync(path)) return [];
  try {
    return JSON.parse(readFileSync(path, 'utf-8'));
  } catch {
    return [];
  }
}

function saveSession(agentId, sessionId, messages) {
  mkdirSync(SESSIONS_DIR, { recursive: true });
  const path = getSessionPath(agentId, sessionId);
  const trimmed = messages.slice(-50);
  writeFileSync(path, JSON.stringify(trimmed, null, 2));
}

function clearSession(agentId, sessionId) {
  const path = getSessionPath(agentId, sessionId);
  if (existsSync(path)) {
    writeFileSync(path, '[]');
  }
}

// --- Main ---
async function main() {
  const client = new OpenAIClient({
    apiKey,
    baseUrl: baseURL
  });

  let messages = resetSession ? [] : loadSession(agentId, sessionId);

  if (resetSession) {
    clearSession(agentId, sessionId);
  }

  messages.push({ role: 'user', content: message });

  try {
    const model = agent.model || agent.externalId || agent.id;

    const response = await client.createChatCompletion({
      model,
      messages
    });

    const reply = response.choices?.[0]?.message;

    if (!reply) {
      console.error('Error: No reply from agent');
      if (jsonOutput) console.log(JSON.stringify(response, null, 2));
      process.exit(1);
    }

    messages.push({ role: 'assistant', content: reply.content });
    saveSession(agentId, sessionId, messages);

    if (jsonOutput) {
      console.log(JSON.stringify({
        agent: agent.id,
        model: model,
        session: sessionId,
        reply: reply.content,
        messages_count: messages.length
      }, null, 2));
    } else {
      console.log(reply.content);
    }
  } catch (error) {
    const errMsg = error?.message || JSON.stringify(error);
    console.error(`Error: ${errMsg}`);
    if (error?.response) {
      try {
        const body = await error.response.text();
        console.error(`Response: ${body}`);
      } catch {}
    }
    process.exit(1);
  }
}

main();
```

