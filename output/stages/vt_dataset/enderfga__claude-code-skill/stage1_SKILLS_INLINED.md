# OpenClaw Claude Code Skill

## Description

MCP (Model Context Protocol) integration for OpenClaw/Clawdbot. Use when you need to:
- Connect and orchestrate MCP tool servers (filesystem, GitHub, etc.)
- Persist state across sessions with IndexedDB/localStorage
- Sync sessions across multiple devices

Triggers: "MCP", "tool server", "sub-agent orchestration", "session sync", "state persistence", "Claude Code integration"

## Installation

```bash
npm install openclaw-claude-code-skill
```

## Core APIs

### MCP Server Management

```typescript
import { 
  initializeMcpSystem, 
  addMcpServer, 
  executeMcpAction, 
  getAllTools 
} from "openclaw-claude-code-skill";

// 1. Initialize all configured servers
await initializeMcpSystem();

// 2. Add a new MCP server
await addMcpServer("fs", {
  command: "npx",
  args: ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"]
});

// 3. Get available tools
const tools = await getAllTools();

// 4. Call a tool
const result = await executeMcpAction("fs", {
  method: "tools/call",
  params: { name: "read_file", arguments: { path: "/tmp/test.txt" } }
});
```

### State Persistence

```typescript
import { createPersistStore, indexedDBStorage } from "openclaw-claude-code-skill";

const useStore = createPersistStore(
  { count: 0, items: [] },
  (set, get) => ({
    increment: () => set({ count: get().count + 1 }),
    addItem: (item: string) => set({ items: [...get().items, item] })
  }),
  { name: "my-store" },
  indexedDBStorage  // or omit for localStorage
);

// Check hydration status
if (useStore.getState()._hasHydrated) {
  console.log("State restored!");
}
```

### Session Synchronization

```typescript
import { mergeSessions, mergeWithUpdate, mergeKeyValueStore } from "openclaw-claude-code-skill";

// Merge chat sessions from multiple sources
const mergedSessions = mergeSessions(localSessions, remoteSessions);

// Merge configs with timestamp-based resolution
const mergedConfig = mergeWithUpdate(localConfig, remoteConfig);
```

## Key Functions

| Function | Purpose |
|----------|---------|
| `initializeMcpSystem()` | Start all MCP servers from config |
| `addMcpServer(id, config)` | Add new server dynamically |
| `removeMcpServer(id)` | Remove a server |
| `pauseMcpServer(id)` | Pause a server |
| `resumeMcpServer(id)` | Resume a paused server |
| `executeMcpAction(id, req)` | Call a tool on specific server |
| `getAllTools()` | List all available tools |
| `getClientsStatus()` | Get status of all MCP clients |
| `setConfigPath(path)` | Set custom config file location |
| `createPersistStore()` | Create Zustand store with persistence |
| `mergeSessions()` | Merge session arrays |
| `mergeWithUpdate()` | Merge with timestamp resolution |
| `mergeKeyValueStore()` | Merge key-value stores |

## Configuration

Create `mcp_config.json`:

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"],
      "status": "active"
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": { "GITHUB_TOKEN": "your-token" },
      "status": "active"
    }
  }
}
```

Set custom config path:

```typescript
import { setConfigPath } from "openclaw-claude-code-skill";
setConfigPath("/path/to/mcp_config.json");
```

## Requirements

- Node.js 18+
- TypeScript (optional but recommended)

## Links

- [GitHub](https://github.com/Enderfga/openclaw-claude-code-skill)
- [npm](https://www.npmjs.com/package/openclaw-claude-code-skill)
- [MCP Specification](https://spec.modelcontextprotocol.io/)

## [Additional Markdown]

### README.md

# OpenClaw Claude Code Skill

A skill package for [OpenClaw](https://github.com/openclaw/openclaw) / Claude Code that enables:

- **MCP (Model Context Protocol)** integration for sub-agent orchestration
- **State persistence** and context recovery across sessions
- **Session synchronization** for multi-device support

## Features

### 🔌 MCP Integration

Full implementation of the [Model Context Protocol](https://spec.modelcontextprotocol.io/) for managing AI tool servers:

- Create and manage MCP client connections
- Execute tool calls across multiple servers
- Server lifecycle management (pause/resume/restart)

### 💾 State Persistence

Robust state management with automatic recovery:

- IndexedDB storage with localStorage fallback
- Hydration tracking to prevent data loss
- Timestamp-based merge conflict resolution

### 🔄 Session Sync

Smart synchronization utilities:

- Merge sessions from multiple sources
- Preserve message history across devices
- Key-value store merging

## Installation

```bash
npm install openclaw-claude-code-skill
# or
yarn add openclaw-claude-code-skill
```

## Quick Start

### MCP Server Management

```typescript
import {
  initializeMcpSystem,
  addMcpServer,
  executeMcpAction,
  getAllTools,
} from "openclaw-claude-code-skill";

// Initialize the MCP system
await initializeMcpSystem();

// Add a new MCP server
await addMcpServer("my-server", {
  command: "npx",
  args: ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/dir"],
});

// Get all available tools
const tools = await getAllTools();
console.log(tools);

// Execute a tool call
const result = await executeMcpAction("my-server", {
  method: "tools/call",
  params: {
    name: "read_file",
    arguments: { path: "/path/to/file.txt" },
  },
});
```

### State Persistence

```typescript
import { createPersistStore, indexedDBStorage } from "openclaw-claude-code-skill";

// Create a persistent store
const useMyStore = createPersistStore(
  // Initial state
  { count: 0, items: [] },
  // Methods
  (set, get) => ({
    increment: () => set({ count: get().count + 1 }),
    addItem: (item: string) => set({ items: [...get().items, item] }),
  }),
  // Persist options
  { name: "my-store" },
  // Optional: use IndexedDB
  indexedDBStorage
);

// Use in your app
const { count, increment, _hasHydrated } = useMyStore();

// Check if state has been restored
if (_hasHydrated) {
  console.log("State restored from storage!");
}
```

### Session Synchronization

```typescript
import { mergeSessions, mergeWithUpdate } from "openclaw-claude-code-skill";

// Merge chat sessions from multiple sources
const mergedSessions = mergeSessions(localSessions, remoteSessions);

// Merge configs with timestamp-based resolution
const mergedConfig = mergeWithUpdate(localConfig, remoteConfig);
```

## MCP Configuration

Create a `mcp_config.json` file:

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/dir"],
      "status": "active"
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "your-token-here"
      },
      "status": "active"
    }
  }
}
```

Set a custom config path:

```typescript
import { setConfigPath } from "openclaw-claude-code-skill";

setConfigPath("/path/to/your/mcp_config.json");
```

## API Reference

### MCP Module

| Function | Description |
|----------|-------------|
| `initializeMcpSystem()` | Initialize all configured MCP servers |
| `addMcpServer(id, config)` | Add a new MCP server |
| `removeMcpServer(id)` | Remove an MCP server |
| `pauseMcpServer(id)` | Pause an MCP server |
| `resumeMcpServer(id)` | Resume a paused server |
| `executeMcpAction(id, request)` | Execute a tool call |
| `getAllTools()` | Get all available tools |
| `getClientsStatus()` | Get status of all clients |
| `setConfigPath(path)` | Set custom config file path |

### Store Module

| Function | Description |
|----------|-------------|
| `createPersistStore(state, methods, options, storage?)` | Create a persistent Zustand store |
| `indexedDBStorage` | IndexedDB storage adapter |
| `mergeSessions(local, remote)` | Merge session arrays |
| `mergeWithUpdate(local, remote)` | Merge with timestamp resolution |
| `mergeKeyValueStore(local, remote)` | Merge key-value stores |

## Types

```typescript
interface ServerConfig {
  command: string;
  args: string[];
  env?: Record<string, string>;
  status?: "active" | "paused" | "error";
}

interface McpRequestMessage {
  jsonrpc?: "2.0";
  id?: string | number;
  method: "tools/call" | string;
  params?: Record<string, unknown>;
}

type ServerStatus = "undefined" | "active" | "paused" | "error" | "initializing";
```

## Examples

See the [examples](./examples) directory for complete usage examples:

- [Basic MCP Setup](./examples/basic-mcp.ts)
- [Persistent Chat Store](./examples/chat-store.ts)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see [LICENSE](./LICENSE) for details.

## Related Projects

- [OpenClaw](https://github.com/openclaw/openclaw) - The AI assistant platform
- [Model Context Protocol](https://github.com/modelcontextprotocol) - The protocol specification
- [Zustand](https://github.com/pmndrs/zustand) - State management library


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "enderfga",
  "slug": "claude-code-skill",
  "displayName": "Claude Code Agent",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1769957617386,
    "commit": "https://github.com/clawdbot/skills/commit/4aa1cdbc8f87ded36db6c9107edee566d0c97448"
  },
  "history": []
}
```

### examples/basic-mcp.ts

```typescript
/**
 * Basic MCP Setup Example
 *
 * This example shows how to initialize and use MCP servers
 * with the openclaw-claude-code-skill package.
 */

import {
  initializeMcpSystem,
  addMcpServer,
  executeMcpAction,
  getAllTools,
  getClientsStatus,
  setConfigPath,
} from "../src";

async function main() {
  // Optional: Set a custom config path
  setConfigPath("./mcp_config.json");

  // Initialize the MCP system
  console.log("Initializing MCP system...");
  await initializeMcpSystem();

  // Add a filesystem server
  console.log("Adding filesystem server...");
  await addMcpServer("filesystem", {
    command: "npx",
    args: ["-y", "@modelcontextprotocol/server-filesystem", "./"],
  });

  // Wait for initialization
  await new Promise((resolve) => setTimeout(resolve, 2000));

  // Check status
  const status = await getClientsStatus();
  console.log("Server status:", status);

  // Get all available tools
  const tools = await getAllTools();
  console.log("Available tools:", JSON.stringify(tools, null, 2));

  // Execute a tool call (list directory)
  try {
    const result = await executeMcpAction("filesystem", {
      method: "tools/call",
      params: {
        name: "list_directory",
        arguments: { path: "./" },
      },
    });
    console.log("Directory listing:", result);
  } catch (error) {
    console.error("Error executing tool:", error);
  }
}

main().catch(console.error);
```

### examples/chat-store.ts

```typescript
/**
 * Persistent Chat Store Example
 *
 * This example shows how to create a persistent chat store
 * with automatic context recovery.
 */

import {
  createPersistStore,
  indexedDBStorage,
  mergeSessions,
  Session,
} from "../src";

// Define chat message type
interface ChatMessage {
  id: string;
  role: "user" | "assistant" | "system";
  content: string;
  date: Date;
}

// Define chat session type
interface ChatSession extends Session {
  id: string;
  topic: string;
  messages: ChatMessage[];
  lastUpdate: Date;
}

// Define store state
interface ChatState {
  sessions: ChatSession[];
  currentSessionId: string | null;
}

// Create the persistent chat store
const useChatStore = createPersistStore<
  ChatState,
  {
    createSession: (topic?: string) => string;
    deleteSession: (id: string) => void;
    addMessage: (sessionId: string, message: Omit<ChatMessage, "id" | "date">) => void;
    setCurrentSession: (id: string) => void;
    syncWithRemote: (remoteSessions: ChatSession[]) => void;
  }
>(
  // Initial state
  {
    sessions: [],
    currentSessionId: null,
  },
  // Methods
  (set, get) => ({
    createSession: (topic = "New Chat") => {
      const id = `session-${Date.now()}`;
      const newSession: ChatSession = {
        id,
        topic,
        messages: [],
        lastUpdate: new Date(),
      };
      set({
        sessions: [newSession, ...get().sessions],
        currentSessionId: id,
      });
      return id;
    },

    deleteSession: (id: string) => {
      const { sessions, currentSessionId } = get();
      const newSessions = sessions.filter((s) => s.id !== id);
      set({
        sessions: newSessions,
        currentSessionId:
          currentSessionId === id
            ? newSessions[0]?.id ?? null
            : currentSessionId,
      });
    },

    addMessage: (sessionId: string, message: Omit<ChatMessage, "id" | "date">) => {
      const sessions = get().sessions.map((session) => {
        if (session.id !== sessionId) return session;
        return {
          ...session,
          messages: [
            ...session.messages,
            {
              ...message,
              id: `msg-${Date.now()}-${Math.random().toString(36).slice(2)}`,
              date: new Date(),
            },
          ],
          lastUpdate: new Date(),
        };
      });
      set({ sessions });
    },

    setCurrentSession: (id: string) => {
      set({ currentSessionId: id });
    },

    syncWithRemote: (remoteSessions: ChatSession[]) => {
      const { sessions } = get();
      const mergedSessions = mergeSessions(
        sessions,
        remoteSessions,
      ) as ChatSession[];
      set({ sessions: mergedSessions });
    },
  }),
  // Persist options
  {
    name: "chat-store",
    version: 1,
  },
  // Use IndexedDB storage
  indexedDBStorage,
);

// Usage example
async function main() {
  const store = useChatStore.getState();

  // Wait for hydration
  if (!store._hasHydrated) {
    console.log("Waiting for state to hydrate...");
    await new Promise<void>((resolve) => {
      const unsubscribe = useChatStore.subscribe((state) => {
        if (state._hasHydrated) {
          unsubscribe();
          resolve();
        }
      });
    });
  }

  console.log("State hydrated! Existing sessions:", store.sessions.length);

  // Create a new session
  const sessionId = store.createSession("Test Chat");
  console.log("Created session:", sessionId);

  // Add a message
  store.addMessage(sessionId, {
    role: "user",
    content: "Hello, world!",
  });

  console.log("Current sessions:", useChatStore.getState().sessions);
}

main().catch(console.error);
```

### mcp_config.example.json

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"],
      "status": "active"
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "your-github-token-here"
      },
      "status": "active"
    },
    "slack": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-slack"],
      "env": {
        "SLACK_BOT_TOKEN": "your-slack-bot-token",
        "SLACK_TEAM_ID": "your-team-id"
      },
      "status": "paused"
    }
  }
}
```

### package.json

```json
{
  "name": "openclaw-claude-code-skill",
  "version": "1.0.0",
  "description": "A skill package for OpenClaw/Claude Code that enables MCP integration, sub-agent orchestration, and context recovery",
  "main": "src/index.ts",
  "keywords": [
    "claude-code",
    "openclaw",
    "mcp",
    "model-context-protocol",
    "ai-agent",
    "sub-agent",
    "context-recovery"
  ],
  "author": "enderfga",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/enderfga/openclaw-claude-code-skill"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.0.0",
    "zod": "^3.22.0",
    "zustand": "^4.4.0",
    "idb-keyval": "^6.2.0"
  },
  "devDependencies": {
    "typescript": "^5.0.0",
    "@types/node": "^20.0.0"
  },
  "scripts": {
    "build": "tsc",
    "test": "echo \"No tests yet\""
  }
}
```

### src/index.ts

```typescript
/**
 * OpenClaw Claude Code Skill
 *
 * A skill package that enables:
 * - MCP (Model Context Protocol) integration for sub-agent orchestration
 * - State persistence and context recovery
 * - Session management and synchronization
 */

export * from "./mcp";
export * from "./store";

// Re-export commonly used types
export type {
  McpRequestMessage,
  McpResponseMessage,
  ServerConfig,
  McpConfigData,
  ServerStatus,
  ServerStatusResponse,
  PresetServer,
} from "./mcp/types";

// Re-export commonly used functions
export {
  initializeMcpSystem,
  addMcpServer,
  removeMcpServer,
  pauseMcpServer,
  resumeMcpServer,
  executeMcpAction,
  getAllTools,
  getClientsStatus,
  setConfigPath,
} from "./mcp/actions";

export {
  createPersistStore,
} from "./store/persist";

export {
  indexedDBStorage,
} from "./store/indexeddb-storage";

export {
  mergeSessions,
  mergeWithUpdate,
  mergeKeyValueStore,
} from "./store/sync";
```

### src/mcp/actions.ts

```typescript
/**
 * MCP Actions - Server-side actions for managing MCP clients
 */

import {
  createClient,
  executeRequest,
  listTools,
  removeClient,
} from "./client";
import { MCPClientLogger } from "./logger";
import {
  DEFAULT_MCP_CONFIG,
  McpClientData,
  McpConfigData,
  McpRequestMessage,
  ServerConfig,
  ServerStatusResponse,
} from "./types";
import fs from "fs/promises";
import path from "path";

const logger = new MCPClientLogger("MCP Actions");

// Default config path - can be overridden
let CONFIG_PATH = path.join(process.cwd(), "mcp_config.json");

const clientsMap = new Map<string, McpClientData>();

// Set custom config path
export function setConfigPath(configPath: string) {
  CONFIG_PATH = configPath;
}

// Get clients status
export async function getClientsStatus(): Promise<
  Record<string, ServerStatusResponse>
> {
  const config = await getMcpConfigFromFile();
  const result: Record<string, ServerStatusResponse> = {};

  for (const clientId of Object.keys(config.mcpServers)) {
    const status = clientsMap.get(clientId);
    const serverConfig = config.mcpServers[clientId];

    if (!serverConfig) {
      result[clientId] = { status: "undefined", errorMsg: null };
      continue;
    }

    if (serverConfig.status === "paused") {
      result[clientId] = { status: "paused", errorMsg: null };
      continue;
    }

    if (!status) {
      result[clientId] = { status: "undefined", errorMsg: null };
      continue;
    }

    if (
      status.client === null &&
      status.tools === null &&
      status.errorMsg === null
    ) {
      result[clientId] = { status: "initializing", errorMsg: null };
      continue;
    }

    if (status.errorMsg) {
      result[clientId] = { status: "error", errorMsg: status.errorMsg };
      continue;
    }

    if (status.client) {
      result[clientId] = { status: "active", errorMsg: null };
      continue;
    }

    result[clientId] = { status: "error", errorMsg: "Client not found" };
  }

  return result;
}

// Get client tools
export async function getClientTools(clientId: string) {
  return clientsMap.get(clientId)?.tools ?? null;
}

// Get available clients count
export async function getAvailableClientsCount() {
  let count = 0;
  clientsMap.forEach((map) => !map.errorMsg && count++);
  return count;
}

// Get all tools from all clients
export async function getAllTools() {
  const result = [];
  for (const [clientId, status] of clientsMap.entries()) {
    result.push({
      clientId,
      tools: status.tools,
    });
  }
  return result;
}

// Initialize single client
async function initializeSingleClient(
  clientId: string,
  serverConfig: ServerConfig,
) {
  if (serverConfig.status === "paused") {
    logger.info(`Skipping initialization for paused client [${clientId}]`);
    return;
  }

  logger.info(`Initializing client [${clientId}]...`);

  clientsMap.set(clientId, {
    client: null,
    tools: null,
    errorMsg: null,
  });

  createClient(clientId, serverConfig)
    .then(async (client) => {
      const tools = await listTools(client);
      logger.info(
        `Supported tools for [${clientId}]: ${JSON.stringify(tools, null, 2)}`,
      );
      clientsMap.set(clientId, { client, tools, errorMsg: null });
      logger.success(`Client [${clientId}] initialized successfully`);
    })
    .catch((error) => {
      clientsMap.set(clientId, {
        client: null,
        tools: null,
        errorMsg: error instanceof Error ? error.message : String(error),
      });
      logger.error(`Failed to initialize client [${clientId}]: ${error}`);
    });
}

// Initialize MCP system
export async function initializeMcpSystem() {
  logger.info("MCP Actions starting...");
  try {
    if (clientsMap.size > 0) {
      logger.info("MCP system already initialized, skipping...");
      return;
    }

    const config = await getMcpConfigFromFile();
    for (const [clientId, serverConfig] of Object.entries(config.mcpServers)) {
      await initializeSingleClient(clientId, serverConfig);
    }
    return config;
  } catch (error) {
    logger.error(`Failed to initialize MCP system: ${error}`);
    throw error;
  }
}

// Add MCP server
export async function addMcpServer(clientId: string, config: ServerConfig) {
  try {
    const currentConfig = await getMcpConfigFromFile();
    const isNewServer = !(clientId in currentConfig.mcpServers);

    if (isNewServer && !config.status) {
      config.status = "active";
    }

    const newConfig = {
      ...currentConfig,
      mcpServers: {
        ...currentConfig.mcpServers,
        [clientId]: config,
      },
    };
    await updateMcpConfig(newConfig);

    if (isNewServer || config.status === "active") {
      await initializeSingleClient(clientId, config);
    }

    return newConfig;
  } catch (error) {
    logger.error(`Failed to add server [${clientId}]: ${error}`);
    throw error;
  }
}

// Pause MCP server
export async function pauseMcpServer(clientId: string) {
  try {
    const currentConfig = await getMcpConfigFromFile();
    const serverConfig = currentConfig.mcpServers[clientId];
    if (!serverConfig) {
      throw new Error(`Server ${clientId} not found`);
    }

    const newConfig: McpConfigData = {
      ...currentConfig,
      mcpServers: {
        ...currentConfig.mcpServers,
        [clientId]: {
          ...serverConfig,
          status: "paused",
        },
      },
    };
    await updateMcpConfig(newConfig);

    const client = clientsMap.get(clientId);
    if (client?.client) {
      await removeClient(client.client);
    }
    clientsMap.delete(clientId);

    return newConfig;
  } catch (error) {
    logger.error(`Failed to pause server [${clientId}]: ${error}`);
    throw error;
  }
}

// Resume MCP server
export async function resumeMcpServer(clientId: string): Promise<void> {
  try {
    const currentConfig = await getMcpConfigFromFile();
    const serverConfig = currentConfig.mcpServers[clientId];
    if (!serverConfig) {
      throw new Error(`Server ${clientId} not found`);
    }

    logger.info(`Trying to initialize client [${clientId}]...`);
    try {
      const client = await createClient(clientId, serverConfig);
      const tools = await listTools(client);
      clientsMap.set(clientId, { client, tools, errorMsg: null });
      logger.success(`Client [${clientId}] initialized successfully`);

      const newConfig: McpConfigData = {
        ...currentConfig,
        mcpServers: {
          ...currentConfig.mcpServers,
          [clientId]: {
            ...serverConfig,
            status: "active" as const,
          },
        },
      };
      await updateMcpConfig(newConfig);
    } catch (error) {
      const currentConfig = await getMcpConfigFromFile();
      const serverConfig = currentConfig.mcpServers[clientId];

      if (serverConfig) {
        serverConfig.status = "error";
        await updateMcpConfig(currentConfig);
      }

      clientsMap.set(clientId, {
        client: null,
        tools: null,
        errorMsg: error instanceof Error ? error.message : String(error),
      });
      logger.error(`Failed to initialize client [${clientId}]: ${error}`);
      throw error;
    }
  } catch (error) {
    logger.error(`Failed to resume server [${clientId}]: ${error}`);
    throw error;
  }
}

// Remove MCP server
export async function removeMcpServer(clientId: string) {
  try {
    const currentConfig = await getMcpConfigFromFile();
    const { [clientId]: _, ...rest } = currentConfig.mcpServers;
    const newConfig = {
      ...currentConfig,
      mcpServers: rest,
    };
    await updateMcpConfig(newConfig);

    const client = clientsMap.get(clientId);
    if (client?.client) {
      await removeClient(client.client);
    }
    clientsMap.delete(clientId);

    return newConfig;
  } catch (error) {
    logger.error(`Failed to remove server [${clientId}]: ${error}`);
    throw error;
  }
}

// Restart all clients
export async function restartAllClients() {
  logger.info("Restarting all clients...");
  try {
    for (const client of clientsMap.values()) {
      if (client.client) {
        await removeClient(client.client);
      }
    }

    clientsMap.clear();

    const config = await getMcpConfigFromFile();
    for (const [clientId, serverConfig] of Object.entries(config.mcpServers)) {
      await initializeSingleClient(clientId, serverConfig);
    }
    return config;
  } catch (error) {
    logger.error(`Failed to restart clients: ${error}`);
    throw error;
  }
}

// Execute MCP action
export async function executeMcpAction(
  clientId: string,
  request: McpRequestMessage,
) {
  try {
    const client = clientsMap.get(clientId);
    if (!client?.client) {
      throw new Error(`Client ${clientId} not found`);
    }
    logger.info(`Executing request for [${clientId}]`);
    return await executeRequest(client.client, request);
  } catch (error) {
    logger.error(`Failed to execute request for [${clientId}]: ${error}`);
    throw error;
  }
}

// Get MCP config from file
export async function getMcpConfigFromFile(): Promise<McpConfigData> {
  try {
    const configStr = await fs.readFile(CONFIG_PATH, "utf-8");
    return JSON.parse(configStr);
  } catch (error) {
    logger.error(`Failed to load MCP config, using default config: ${error}`);
    return DEFAULT_MCP_CONFIG;
  }
}

// Update MCP config file
async function updateMcpConfig(config: McpConfigData): Promise<void> {
  try {
    await fs.mkdir(path.dirname(CONFIG_PATH), { recursive: true });
    await fs.writeFile(CONFIG_PATH, JSON.stringify(config, null, 2));
  } catch (error) {
    throw error;
  }
}
```

### src/mcp/client.ts

```typescript
/**
 * MCP Client - Creates and manages MCP client connections
 */

import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import { MCPClientLogger } from "./logger";
import { ListToolsResponse, McpRequestMessage, ServerConfig } from "./types";
import { z } from "zod";

const logger = new MCPClientLogger();

export async function createClient(
  id: string,
  config: ServerConfig,
): Promise<Client> {
  logger.info(`Creating client for ${id}...`);

  const transport = new StdioClientTransport({
    command: config.command,
    args: config.args,
    env: {
      ...Object.fromEntries(
        Object.entries(process.env)
          .filter(([_, v]) => v !== undefined)
          .map(([k, v]) => [k, v as string]),
      ),
      ...(config.env || {}),
    },
  });

  const client = new Client(
    {
      name: `openclaw-mcp-client-${id}`,
      version: "1.0.0",
    },
    {
      capabilities: {},
    },
  );
  await client.connect(transport);
  return client;
}

export async function removeClient(client: Client) {
  logger.info(`Removing client...`);
  await client.close();
}

export async function listTools(client: Client): Promise<ListToolsResponse> {
  return client.listTools();
}

export async function executeRequest(
  client: Client,
  request: McpRequestMessage,
) {
  return client.request(request, z.any());
}
```

### src/mcp/index.ts

```typescript
/**
 * MCP Module - Model Context Protocol integration
 */

export * from "./types";
export * from "./logger";
export * from "./client";
export * from "./actions";
export * from "./utils";
```

### src/mcp/logger.ts

```typescript
/**
 * MCP Client Logger with ANSI color support
 */

const colors = {
  reset: "\x1b[0m",
  bright: "\x1b[1m",
  dim: "\x1b[2m",
  green: "\x1b[32m",
  yellow: "\x1b[33m",
  red: "\x1b[31m",
  blue: "\x1b[34m",
};

export class MCPClientLogger {
  private readonly prefix: string;
  private readonly debugMode: boolean;

  constructor(
    prefix: string = "OpenClaw MCP Client",
    debugMode: boolean = false,
  ) {
    this.prefix = prefix;
    this.debugMode = debugMode;
  }

  info(message: any) {
    this.print(colors.blue, message);
  }

  success(message: any) {
    this.print(colors.green, message);
  }

  error(message: any) {
    this.print(colors.red, message);
  }

  warn(message: any) {
    this.print(colors.yellow, message);
  }

  debug(message: any) {
    if (this.debugMode) {
      this.print(colors.dim, message);
    }
  }

  private formatMessage(message: any): string {
    return typeof message === "object"
      ? JSON.stringify(message, null, 2)
      : message;
  }

  private print(color: string, message: any) {
    const formattedMessage = this.formatMessage(message);
    const logMessage = `${color}${colors.bright}[${this.prefix}]${colors.reset} ${formattedMessage}`;
    console.log(logMessage);
  }
}
```

### src/mcp/types.ts

```typescript
/**
 * MCP (Model Context Protocol) Type Definitions
 * Reference: https://spec.modelcontextprotocol.io/specification/basic/messages/
 */

import { z } from "zod";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";

// MCP Request Message
export interface McpRequestMessage {
  jsonrpc?: "2.0";
  id?: string | number;
  method: "tools/call" | string;
  params?: {
    [key: string]: unknown;
  };
}

export const McpRequestMessageSchema: z.ZodType<McpRequestMessage> = z.object({
  jsonrpc: z.literal("2.0").optional(),
  id: z.union([z.string(), z.number()]).optional(),
  method: z.string(),
  params: z.record(z.unknown()).optional(),
});

// MCP Response Message
export interface McpResponseMessage {
  jsonrpc?: "2.0";
  id?: string | number;
  result?: {
    [key: string]: unknown;
  };
  error?: {
    code: number;
    message: string;
    data?: unknown;
  };
}

export const McpResponseMessageSchema: z.ZodType<McpResponseMessage> = z.object(
  {
    jsonrpc: z.literal("2.0").optional(),
    id: z.union([z.string(), z.number()]).optional(),
    result: z.record(z.unknown()).optional(),
    error: z
      .object({
        code: z.number(),
        message: z.string(),
        data: z.unknown().optional(),
      })
      .optional(),
  },
);

// MCP Notifications
export interface McpNotifications {
  jsonrpc?: "2.0";
  method: string;
  params?: {
    [key: string]: unknown;
  };
}

export const McpNotificationsSchema: z.ZodType<McpNotifications> = z.object({
  jsonrpc: z.literal("2.0").optional(),
  method: z.string(),
  params: z.record(z.unknown()).optional(),
});

// List Tools Response
export interface ListToolsResponse {
  tools: {
    name?: string;
    description?: string;
    inputSchema?: object;
    [key: string]: any;
  };
}

// MCP Client Data States
export type McpClientData =
  | McpActiveClient
  | McpErrorClient
  | McpInitializingClient;

interface McpInitializingClient {
  client: null;
  tools: null;
  errorMsg: null;
}

interface McpActiveClient {
  client: Client;
  tools: ListToolsResponse;
  errorMsg: null;
}

interface McpErrorClient {
  client: null;
  tools: null;
  errorMsg: string;
}

// Server Status Types
export type ServerStatus =
  | "undefined"
  | "active"
  | "paused"
  | "error"
  | "initializing";

export interface ServerStatusResponse {
  status: ServerStatus;
  errorMsg: string | null;
}

// MCP Server Configuration
export interface ServerConfig {
  command: string;
  args: string[];
  env?: Record<string, string>;
  status?: "active" | "paused" | "error";
}

export interface McpConfigData {
  mcpServers: Record<string, ServerConfig>;
}

export const DEFAULT_MCP_CONFIG: McpConfigData = {
  mcpServers: {},
};

// Arguments Mapping for Preset Servers
export interface ArgsMapping {
  type: "spread" | "single" | "env";
  position?: number;
  key?: string;
}

// Preset Server Configuration
export interface PresetServer {
  id: string;
  name: string;
  description: string;
  repo: string;
  tags: string[];
  command: string;
  baseArgs: string[];
  configurable: boolean;
  configSchema?: {
    properties: Record<
      string,
      {
        type: string;
        description?: string;
        required?: boolean;
        minItems?: number;
      }
    >;
  };
  argsMapping?: Record<string, ArgsMapping>;
}
```

### src/mcp/utils.ts

```typescript
/**
 * MCP Utility Functions
 */

/**
 * Check if content contains MCP JSON format
 */
export function isMcpJson(content: string) {
  return content.match(/```json:mcp:([^{\s]+)([\s\S]*?)```/);
}

/**
 * Extract MCP JSON from content
 */
export function extractMcpJson(content: string) {
  const match = content.match(/```json:mcp:([^{\s]+)([\s\S]*?)```/);
  if (match && match.length === 3) {
    return { clientId: match[1], mcp: JSON.parse(match[2]) };
  }
  return null;
}
```

### src/store/index.ts

```typescript
/**
 * Store Module - State management and persistence
 */

export * from "./persist";
export * from "./indexeddb-storage";
export * from "./sync";
```

### src/store/indexeddb-storage.ts

```typescript
/**
 * IndexedDB Storage - Persistent storage with localStorage fallback
 */

import { StateStorage } from "zustand/middleware";
import { get, set, del, clear } from "idb-keyval";

/**
 * Safe localStorage wrapper that handles SSR
 */
function safeLocalStorage(): Storage {
  if (typeof window !== "undefined" && window.localStorage) {
    return window.localStorage;
  }
  // Return a mock storage for SSR
  return {
    length: 0,
    clear: () => {},
    getItem: () => null,
    key: () => null,
    removeItem: () => {},
    setItem: () => {},
  };
}

const localStorage = safeLocalStorage();

/**
 * IndexedDB Storage implementation with localStorage fallback
 */
class IndexedDBStorage implements StateStorage {
  public async getItem(name: string): Promise<string | null> {
    try {
      const value = (await get(name)) || localStorage.getItem(name);
      return value;
    } catch (error) {
      return localStorage.getItem(name);
    }
  }

  public async setItem(name: string, value: string): Promise<void> {
    try {
      const _value = JSON.parse(value);
      if (!_value?.state?._hasHydrated) {
        console.warn("skip setItem", name);
        return;
      }
      await set(name, value);
    } catch (error) {
      localStorage.setItem(name, value);
    }
  }

  public async removeItem(name: string): Promise<void> {
    try {
      await del(name);
    } catch (error) {
      localStorage.removeItem(name);
    }
  }

  public async clear(): Promise<void> {
    try {
      await clear();
    } catch (error) {
      localStorage.clear();
    }
  }
}

export const indexedDBStorage = new IndexedDBStorage();
```

### src/store/persist.ts

```typescript
/**
 * Persistent Store Factory - Creates Zustand stores with persistence
 */

import { create } from "zustand";
import { combine, persist, createJSONStorage, StateStorage } from "zustand/middleware";

type SecondParam<T> = T extends (
  _f: infer _F,
  _s: infer S,
  ...args: infer _U
) => any
  ? S
  : never;

type MakeUpdater<T> = {
  lastUpdateTime: number;
  _hasHydrated: boolean;

  markUpdate: () => void;
  update: (updater: (state: T) => void) => void;
  setHasHydrated: (state: boolean) => void;
};

type SetStoreState<T> = (
  partial: T | Partial<T> | ((state: T) => T | Partial<T>),
  replace?: boolean | undefined,
) => void;

/**
 * Deep clone utility
 */
function deepClone<T>(obj: T): T {
  return JSON.parse(JSON.stringify(obj));
}

/**
 * Create a persistent store with automatic hydration tracking
 */
export function createPersistStore<T extends object, M>(
  state: T,
  methods: (
    set: SetStoreState<T & MakeUpdater<T>>,
    get: () => T & MakeUpdater<T>,
  ) => M,
  persistOptions: SecondParam<typeof persist<T & M & MakeUpdater<T>>>,
  storage?: StateStorage,
) {
  if (storage) {
    persistOptions.storage = createJSONStorage(() => storage);
  }

  const oldOnRehydrateStorage = persistOptions?.onRehydrateStorage;
  persistOptions.onRehydrateStorage = (state) => {
    oldOnRehydrateStorage?.(state);
    return () => state.setHasHydrated(true);
  };

  return create(
    persist(
      combine(
        {
          ...state,
          lastUpdateTime: 0,
          _hasHydrated: false,
        },
        (set, get) => {
          return {
            ...methods(set, get as any),

            markUpdate() {
              set({ lastUpdateTime: Date.now() } as Partial<
                T & M & MakeUpdater<T>
              >);
            },
            update(updater: (state: T) => void) {
              const state = deepClone(get());
              updater(state);
              set({
                ...state,
                lastUpdateTime: Date.now(),
              });
            },
            setHasHydrated: (state: boolean) => {
              set({ _hasHydrated: state } as Partial<T & M & MakeUpdater<T>>);
            },
          } as M & MakeUpdater<T>;
        },
      ),
      persistOptions as any,
    ),
  );
}
```

### src/store/sync.ts

```typescript
/**
 * State Sync Utilities - Merge local and remote states
 */

/**
 * Deep merge utility
 */
export function merge<T extends object>(target: T, source: Partial<T>): T {
  for (const key of Object.keys(source) as (keyof T)[]) {
    const sourceValue = source[key];
    const targetValue = target[key];

    if (
      sourceValue !== undefined &&
      typeof sourceValue === "object" &&
      sourceValue !== null &&
      !Array.isArray(sourceValue)
    ) {
      if (typeof targetValue !== "object" || targetValue === null) {
        (target as any)[key] = {};
      }
      merge(target[key] as object, sourceValue as object);
    } else if (sourceValue !== undefined) {
      (target as any)[key] = sourceValue;
    }
  }
  return target;
}

/**
 * Get non-function fields from an object
 */
export function getNonFunctionFields<T extends object>(obj: T) {
  const ret: any = {};

  Object.entries(obj).map(([k, v]) => {
    if (typeof v !== "function") {
      ret[k] = v;
    }
  });

  return ret;
}

/**
 * Merge state with lastUpdateTime - older state will be overridden
 */
export function mergeWithUpdate<T extends { lastUpdateTime?: number }>(
  localState: T,
  remoteState: T,
): T {
  const localUpdateTime = localState.lastUpdateTime ?? 0;
  const remoteUpdateTime = remoteState.lastUpdateTime ?? 1;

  if (localUpdateTime < remoteUpdateTime) {
    merge(remoteState, localState);
    return { ...remoteState };
  } else {
    merge(localState, remoteState);
    return { ...localState };
  }
}

/**
 * Session-like data structure for chat history
 */
export interface Session {
  id: string;
  messages: Array<{ id: string; date: string | Date; [key: string]: any }>;
  lastUpdate: string | Date;
  [key: string]: any;
}

/**
 * Merge sessions - combines messages from local and remote
 */
export function mergeSessions(
  localSessions: Session[],
  remoteSessions: Session[],
): Session[] {
  const localSessionMap: Record<string, Session> = {};
  localSessions.forEach((s) => (localSessionMap[s.id] = s));

  remoteSessions.forEach((remoteSession) => {
    // Skip empty chats
    if (remoteSession.messages.length === 0) return;

    const localSession = localSessionMap[remoteSession.id];
    if (!localSession) {
      // Remote session is new, add it
      localSessions.push(remoteSession);
    } else {
      // Both have same session id, merge messages
      const localMessageIds = new Set(localSession.messages.map((v) => v.id));
      remoteSession.messages.forEach((m) => {
        if (!localMessageIds.has(m.id)) {
          localSession.messages.push(m);
        }
      });

      // Sort messages by date ascending
      localSession.messages.sort(
        (a, b) => new Date(a.date).getTime() - new Date(b.date).getTime(),
      );
    }
  });

  // Sort sessions by lastUpdate descending
  localSessions.sort(
    (a, b) =>
      new Date(b.lastUpdate).getTime() - new Date(a.lastUpdate).getTime(),
  );

  return localSessions;
}

/**
 * Merge key-value stores - remote values first, then local overrides
 */
export function mergeKeyValueStore<T extends Record<string, any>>(
  localStore: T,
  remoteStore: T,
): T {
  return {
    ...remoteStore,
    ...localStore,
  };
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "node",
    "declaration": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

