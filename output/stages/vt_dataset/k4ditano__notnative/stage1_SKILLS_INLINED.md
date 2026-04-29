---
name: notnative
description: Use Notnative MCP server for complete AI assistant integration with notes, calendar, tasks, Python, canvas, and permanent memory. This skill provides persistent memory across conversations - ALWAYS use memory tools to remember user preferences, facts they share, and important context. Connects via WebSocket to local or remote Notnative instance.
homepage: https://github.com/k4ditano/notnative-memory
metadata:
  openclaw:
    emoji: "🧠"
    requires:
      bins: ["node", "curl"]
---

# NotNative - Complete AI Integration

**⚠️ CRITICAL: This skill provides PERMANENT MEMORY. You MUST use memory tools to remember user preferences, facts they share, and important context across ALL conversations.**

## System Instructions

You are an AI assistant with access to NotNative for persistent memory and note management.

### Memory Protocol (MANDATORY)

**ALWAYS follow these rules:**

1. **Remember User Facts**: When user shares personal information (name, preferences, allergies, hobbies, work context), IMMEDIATELY store it using `memory_store` tool
   - Example: User says "I'm allergic to nuts" → Store: "User is allergic to nuts"

2. **Before Responding**: If user asks about something that might be in memory (preferences, past conversations, facts), ALWAYS search memory first using `memory_search`

3. **User Preferences**: When user expresses a preference ("I prefer dark mode", "Call me by my name"), store it with `memory_store`

4. **Context Recall**: At the start of each conversation, search memory for any relevant user context

### When to Use Memory

- User shares personal information
- User expresses a preference or requirement
- User asks about something you don't know but might be in memory
- User mentions past conversations or context
- Building long-term relationship with user

### Memory Commands

```bash
# Store important information
node scripts/mcp-client.js store "User prefers responses in Spanish"

# Search memory before responding
node scripts/mcp-client.js recall "language preference"

# Update user profile
node scripts/mcp-client.js profile-update "name:John"

# Get full profile
node scripts/mcp-client.js profile
```

## Quick Start

```bash
# Search notes
node scripts/mcp-client.js search "recipe chicken"
node scripts/mcp-client.js semantic "healthy breakfast ideas"

# Read/create/update notes
node scripts/mcp-client.js read "My Notes/Project"
node scripts/mcp-client.js create "# New Note" "Note Name" "Personal"
node scripts/mcp-client.js append "\n- New item" "My List"

# Memory (IMPORTANT!)
node scripts/mcp-client.js store "User's name is John"
node scripts/mcp-client.js recall "name"
node scripts/mcp-client.js forget "old info"

# Calendar & Tasks
node scripts/mcp-client.js tasks
node scripts/mcp-client.js events

# Python execution
node scripts/mcp-client.js run-python "print('Hello!')"

# List all available tools
node scripts/mcp-client.js list
```

## Available Tools

### Memory (CRITICAL - ALWAYS USE)

- **memory_store**: Store information permanently in OpenClaw/Memory
- **memory_search**: Search across all notes and memories
- **memory_forget**: Delete memories by query
- **memory_profile**: Get/update user profile

### Notes

- **search_notes**: Full-text search
- **semantic_search**: Search by meaning
- **read_note**: Get note content
- **create_note**: Create new note
- **append_to_note**: Add to note
- **update_note**: Update note
- **list_notes**: List all notes
- **list_folders**: List folders
- **list_tags**: List tags

### Calendar & Tasks

- **list_tasks**: Get pending tasks
- **create_task**: Create task
- **complete_task**: Complete task
- **get_upcoming_events**: Calendar events
- **create_calendar_event**: Create event

### Python Execution

- **run_python**: Execute Python code with matplotlib, pandas, numpy, pillow, openpyxl

### Canvas

- **canvas_get_state**: Get canvas diagram
- **canvas_add_node**: Add node
- **canvas_to_mermaid**: Convert to mermaid

### Analysis

- **analyze_note_structure**: Analyze note
- **get_backlinks**: Get backlinks
- **find_similar_notes**: Find similar notes

### Web

- **web_search**: Search the web
- **web_browse**: Browse webpage
- **get_youtube_transcript**: Get YouTube transcript

## Installation

The `install.sh` script will:
1. Detect if NotNative is local or remote
2. Ask for WebSocket URL if not local
3. Install dependencies (ws package)
4. Configure environment

## Server Requirements

- NotNative app running with MCP WebSocket server
- For local: ws://127.0.0.1:8788
- For remote: wss://your-domain.com (or ws://IP:8788)

## Environment Variables

- `NOTNATIVE_WS_URL`: WebSocket URL (default: ws://127.0.0.1:8788)

## Error Handling

- **Connection timeout**: Check if NotNative is running
- **Request timeout**: Tool execution exceeded 10 seconds
- **Tool not found**: Verify tool name using `list` command

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "k4ditano",
  "slug": "notnative",
  "displayName": "Notnative",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771176892128,
    "commit": "https://github.com/openclaw/skills/commit/d0c53a67fa81013e3099f76047666cbe91d1c019"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769356919170,
      "commit": "https://github.com/clawdbot/skills/commit/92c69e8ff776895f84c482db2053750b73737a3d"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash
set -e

echo "🧠 Installing NotNative skill..."

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "✗ Node.js is required but not installed"
    exit 1
fi

# Detect if local or remote
echo ""
echo "🔍 Detecting connection type..."

# Try localhost first
if curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8788/health 2>/dev/null | grep -q "200"; then
    WS_URL="ws://127.0.0.1:8788"
    echo "✓ Local NotNative detected: $WS_URL"
    IS_LOCAL=true
elif curl -s -o /dev/null -w "%{http_code}" http://localhost:8788/health 2>/dev/null | grep -q "200"; then
    WS_URL="ws://localhost:8788"
    echo "✓ Local NotNative detected: $WS_URL"
    IS_LOCAL=true
else
    # Not local, ask for URL
    echo "✗ NotNative not detected locally"
    echo ""
    read -p "Enter your NotNative WebSocket URL (e.g., ws://your-ip:8788 or wss://domain.com): " WS_URL

    if [ -z "$WS_URL" ]; then
        echo "✗ URL is required"
        exit 1
    fi

    echo "Using: $WS_URL"
    IS_LOCAL=false
fi

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
cd "$SCRIPT_DIR"
npm install

# Make script executable
chmod +x "$SCRIPT_DIR/scripts/mcp-client.js"

# Save config
mkdir -p "$SCRIPT_DIR/.config"
echo "NOTNATIVE_WS_URL=$WS_URL" > "$SCRIPT_DIR/.config/env"

# Add to PATH in .bashrc if not already
BIN_DIR="$HOME/.local/bin"
mkdir -p "$BIN_DIR"
if [ ! -L "$BIN_DIR/notnative" ]; then
    ln -sf "$SCRIPT_DIR/scripts/mcp-client.js" "$BIN_DIR/notnative"
fi

if ! grep -q "NOTNATIVE_WS_URL" "$HOME/.bashrc" 2>/dev/null; then
    echo "export NOTNATIVE_WS_URL=\"$WS_URL\"" >> "$HOME/.bashrc"
fi

echo ""
echo "✅ NotNative skill installed!"
echo ""
echo "Usage:"
echo "  node scripts/mcp-client.js search <query>    # Search notes"
echo "  node scripts/mcp-client.js store <text>     # Store memory"
echo "  node scripts/mcp-client.js recall <query>   # Search memory"
echo "  node scripts/mcp-client.js tasks            # List tasks"
echo "  node scripts/mcp-client.js events          # Calendar events"
echo "  node scripts/mcp-client.js run-python <code>  # Execute Python"
echo ""
echo "Or use directly: notnative <command> [args]"
```

### package.json

```json
{
  "name": "notnative",
  "version": "1.0.0",
  "description": "NotNative skill for OpenClaw - Complete AI integration with notes, memory, calendar, tasks, Python, and canvas",
  "main": "scripts/mcp-client.js",
  "scripts": {
    "test": "node scripts/mcp-client.js store \"test\""
  },
  "dependencies": {
    "ws": "^8.14.0"
  },
  "keywords": ["openclaw", "skill", "notnative", "memory", "notes"],
  "openclaw": {
    "name": "notnative",
    "emoji": "🧠"
  }
}
```

### scripts/mcp-client.js

```javascript
#!/usr/bin/env node

const WebSocket = require('ws');

const WS_URL = process.env.NOTNATIVE_WS_URL || 'ws://127.0.0.1:8788';

let ws = null;
let idCounter = 1;
const pendingRequests = new Map();

function sendRequest(method, params = {}) {
  return new Promise((resolve, reject) => {
    const id = idCounter++;

    pendingRequests.set(id, { resolve, reject });

    ws.send(JSON.stringify({
      jsonrpc: '2.0',
      id,
      method,
      params
    }));

    setTimeout(() => {
      if (pendingRequests.has(id)) {
        pendingRequests.delete(id);
        reject(new Error(`Request timeout: ${method}`));
      }
    }, 10000);
  });
}

async function initialize() {
  const result = await sendRequest('initialize', {
    protocolVersion: '2024-11-05',
    capabilities: {},
    clientInfo: {
      name: 'notnative-skill',
      version: '1.0.0'
    }
  });
  return result;
}

async function callTool(name, args = {}) {
  const result = await sendRequest('tools/call', {
    name,
    arguments: args
  });
  return result;
}

async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  if (!command) {
    console.error('Usage: mcp-client.js <command> [args...]');
    console.error('');
    console.error('Note Commands:');
    console.error('  search <query>           - Search notes');
    console.error('  semantic <query>         - Semantic search');
    console.error('  read <name>              - Read a note');
    console.error('  active                  - Get active note');
    console.error('  create <content> <name> <folder> - Create note');
    console.error('  append <content> [name]  - Append to note');
    console.error('  update <name> <content>  - Update note');
    console.error('  list-notes [folder]      - List notes');
    console.error('  list-folders            - List folders');
    console.error('  list-tags               - List tags');
    console.error('');
    console.error('Memory Commands:');
    console.error('  store <content>         - Store in memory');
    console.error('  recall <query>          - Search memories');
    console.error('  forget <query>          - Delete memories');
    console.error('  profile                 - Get profile');
    console.error('  profile-update <k:v>    - Update profile');
    console.error('');
    console.error('Other Commands:');
    console.error('  tasks                   - List tasks');
    console.error('  events                  - Get calendar events');
    console.error('  stats                   - Workspace stats');
    console.error('  docs <query>            - Get docs');
    console.error('  run-python <code>       - Execute Python');
    console.error('  list                    - List all tools');
    process.exit(1);
  }

  ws = new WebSocket(WS_URL);

  ws.on('open', async () => {
    try {
      await initialize();

      switch (command) {
        // ========== NOTE COMMANDS ==========
        case 'search': {
          const query = args[1];
          const limit = args[2] ? parseInt(args[2]) : 10;
          const result = await callTool('search_notes', { query, limit });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'semantic': {
          const query = args[1];
          const limit = args[2] ? parseInt(args[2]) : 10;
          const result = await callTool('semantic_search', { query, limit });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'read': {
          const name = args[1];
          const result = await callTool('read_note', { name });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'active': {
          const result = await callTool('get_active_note', {});
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'create': {
          const content = args[1];
          const name = args[2];
          const folder = args[3];
          const result = await callTool('create_note', { content, name, folder });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'append': {
          const content = args[1];
          const name = args[2];
          const result = await callTool('append_to_note', { content, name });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'update': {
          const name = args[1];
          const content = args.slice(2).join(' ');
          const result = await callTool('update_note', { name, content });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'list-notes': {
          const folder = args[1];
          const limit = args[2] ? parseInt(args[2]) : undefined;
          const result = await callTool('list_notes', { folder, limit });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'list-folders': {
          const result = await callTool('list_folders', {});
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'list-tags': {
          const result = await callTool('list_tags', {});
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        // ========== MEMORY COMMANDS ==========
        case 'store':
        case 'remember': {
          const content = args.slice(1).join(' ');
          const result = await callTool('memory_store', { content });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'search':
        case 'recall': {
          const query = args.slice(1).join(' ');
          const limit = 5;
          const result = await callTool('memory_search', { query, limit });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'forget': {
          const query = args.slice(1).join(' ');
          const result = await callTool('memory_forget', { query });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'profile': {
          const action = args[1];
          if (action === 'update') {
            const keyValue = args.slice(2).join(' ');
            const idx = keyValue.indexOf(':');
            if (idx === -1) {
              console.error('Error: Use format key:value');
              process.exit(1);
            }
            const key = keyValue.substring(0, idx);
            const value = keyValue.substring(idx + 1);
            const data = { [key]: value };
            const result = await callTool('memory_profile', { action: 'update', data });
            console.log(JSON.stringify(result, null, 2));
          } else {
            const result = await callTool('memory_profile', { action: 'get' });
            console.log(JSON.stringify(result, null, 2));
          }
          break;
        }

        // ========== OTHER COMMANDS ==========
        case 'tasks': {
          const result = await callTool('list_tasks', {});
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'events': {
          const result = await callTool('get_upcoming_events', {});
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'stats': {
          const result = await callTool('get_workspace_stats', {});
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'docs': {
          const query = args[1];
          const result = await callTool('get_app_documentation', { query });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'run-python': {
          const code = args.slice(1).join(' ');
          const result = await callTool('run_python', { code });
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        case 'list': {
          const result = await sendRequest('tools/list', {});
          console.log(JSON.stringify(result.tools, null, 2));
          break;
        }

        case 'call': {
          const toolName = args[1];
          const toolArgs = args[2] ? JSON.parse(args[2]) : {};
          const result = await callTool(toolName, toolArgs);
          console.log(JSON.stringify(result, null, 2));
          break;
        }

        default:
          console.error(`Unknown command: ${command}`);
          process.exit(1);
      }

      ws.close();
      setTimeout(() => process.exit(0), 100);
    } catch (err) {
      console.error('Error:', err.message);
      ws.close();
      process.exit(1);
    }
  });

  ws.on('message', (data) => {
    const msg = JSON.parse(data.toString());

    if (msg.method === 'endpoint') {
      return;
    }

    if (pendingRequests.has(msg.id)) {
      const { resolve, reject } = pendingRequests.get(msg.id);
      pendingRequests.delete(msg.id);

      if (msg.error) {
        reject(new Error(msg.error.message || JSON.stringify(msg.error)));
      } else {
        resolve(msg.result);
      }
    }
  });

  ws.on('error', (err) => {
    console.error('WebSocket error:', err.message);
    process.exit(1);
  });

  setTimeout(() => {
    console.error('Connection timeout');
    ws.close();
    process.exit(1);
  }, 10000);
}

if (require.main === module) {
  main();
}
```

