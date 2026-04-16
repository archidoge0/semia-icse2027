---
name: web-mcp
description: WebMCP - Enable AI agents to interact with your web applications through structured tools. Implements the WebMCP standard for Next.js/React apps with tool registration, event bridge pattern, and contextual tool loading. Use when building AI-agent accessible web apps, adding MCP capabilities to existing projects, or creating tool-based interfaces for AI interactions.
version: "1.0.0"
user-invocable: true
triggers:
  - web mcp
  - webmcp
  - ai agent web
  - tool registration
  - navigator.modelContext
  - agent accessible
  - mcp website
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
metadata:
  clawdbot:
    emoji: "🌐"
    config:
      stateDirs: [".webmcp"]
---

# WebMCP

Enable AI agents to interact with your web applications through structured tools. WebMCP provides a clean, self-documenting interface between AI agents and your web app.

## What is WebMCP?

WebMCP is a web standard that gives AI agents an explicit, structured contract for interacting with websites. Instead of screen-scraping or brittle DOM selectors, a WebMCP-enabled page exposes **tools** — each with:
- A name
- A JSON Schema describing inputs and outputs
- An executable function
- Optional annotations (read-only hints, etc.)

## Quick Start

```bash
# Initialize WebMCP in your Next.js project
webmcp init

# Add a new tool
webmcp add-tool searchProducts

# Generate TypeScript types
webmcp generate-types
```

## Core Concepts

### 1. Tool Definition

```typescript
const searchTool = {
  name: "searchProducts",
  description: "Search for products by query",
  inputSchema: {
    type: "object",
    properties: {
      query: { type: "string", description: "Search query" }
    },
    required: ["query"]
  },
  outputSchema: { type: "string" },
  execute: async (params) => {
    // Implementation
  },
  annotations: {
    readOnlyHint: "true"
  }
};
```

### 2. Contextual Tool Loading

Tools are registered when components mount and unregistered when they unmount:

```tsx
useEffect(() => {
  registerSearchTools();  // Tools appear to agent
  return () => {
    unregisterSearchTools();  // Tools disappear
  };
}, []);
```

### 3. Event Bridge Pattern

Tools communicate with React through CustomEvents:

```
Agent → execute() → dispatch CustomEvent → React updates → signal completion → Agent receives result
```

## Architecture

```
┌─────────────────────────────────────────┐
│  Browser (navigator.modelContext)       │
│                                         │
│  ┌───────────┐    registers/     ┌────┐ │
│  │ AI Agent  │◄──unregisters────│web │ │
│  │ (Claude)  │    tools         │mcp│ │
│  │           │                  │.ts│ │
│  │ calls─────┼─────────────────►│    │ │
│  └───────────┘                  └──┬─┘ │
│                                    │    │
│                         CustomEvent│    │
│                         dispatch   │    │
│                                    ▼    │
│  ┌──────────────────────────────────┐   │
│  │ React Component Tree             │   │
│  │                                  │   │
│  │ ┌──────────┐   ┌──────────┐     │   │
│  │ │/products │   │  /cart   │     │   │
│  │ │useEffect:│   │useEffect:│     │   │
│  │ │ register │   │ register │     │   │
│  │ │ search   │   │  cart    │     │   │
│  │ │  tools   │   │  tools   │     │   │
│  │ └──────────┘   └──────────┘     │   │
│  └──────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

## Installation

```bash
# In your Next.js project
npx webmcp init

# Or install globally
npm install -g @webmcp/cli
webmcp init
```

## Usage

### 1. Initialize WebMCP

```bash
webmcp init
```

This creates:
- `lib/webmcp.ts` - Core implementation
- `hooks/useWebMCP.ts` - React hook
- `components/WebMCPProvider.tsx` - Provider component

### 2. Define Tools

```typescript
// lib/webmcp.ts
export const searchProductsTool = {
  name: "searchProducts",
  description: "Search for products",
  execute: async (params) => {
    return dispatchAndWait("searchProducts", params, "Search completed");
  },
  inputSchema: {
    type: "object",
    properties: {
      query: { type: "string" }
    },
    required: ["query"]
  },
  annotations: { readOnlyHint: "true" }
};
```

### 3. Register in Components

```tsx
// app/products/page.tsx
"use client";

import { useEffect, useState } from "react";
import { registerProductTools, unregisterProductTools } from "@/lib/webmcp";

export default function ProductsPage() {
  const [results, setResults] = useState([]);
  const [completedRequestId, setCompletedRequestId] = useState(null);

  // Signal completion after render
  useEffect(() => {
    if (completedRequestId) {
      window.dispatchEvent(
        new CustomEvent(`tool-completion-${completedRequestId}`)
      );
      setCompletedRequestId(null);
    }
  }, [completedRequestId]);

  // Register tools + listen for events
  useEffect(() => {
    const handleSearch = (event: CustomEvent) => {
      const { requestId, query } = event.detail;
      // Perform search
      setResults(searchProducts(query));
      if (requestId) setCompletedRequestId(requestId);
    };

    window.addEventListener("searchProducts", handleSearch);
    registerProductTools();

    return () => {
      window.removeEventListener("searchProducts", handleSearch);
      unregisterProductTools();
    };
  }, []);

  return <div>{/* Product UI */}</div>;
}
```

## CLI Commands

| Command | Description |
|---------|-------------|
| `webmcp init` | Initialize WebMCP in project |
| `webmcp add-tool <name>` | Add new tool definition |
| `webmcp generate-types` | Generate TypeScript types |
| `webmcp example <type>` | Create example project |

## Tool Types

### Read-Only Tools

```typescript
{
  name: "viewCart",
  description: "View cart contents",
  annotations: { readOnlyHint: "true" }
}
```

### Mutating Tools

```typescript
{
  name: "addToCart",
  description: "Add item to cart",
  annotations: { readOnlyHint: "false" }
}
```

### Tools with Parameters

```typescript
{
  name: "setFilters",
  inputSchema: {
    type: "object",
    properties: {
      category: { type: "string", enum: ["electronics", "clothing"] },
      maxPrice: { type: "number" }
    }
  }
}
```

## Examples

### E-Commerce

```bash
webmcp example e-commerce
```

Features:
- Product search
- Cart management
- Checkout flow
- Order tracking

### Dashboard

```bash
webmcp example dashboard
```

Features:
- Widget interactions
- Data filtering
- Export functionality
- Real-time updates

### Blog

```bash
webmcp example blog
```

Features:
- Article search
- Comment posting
- Category filtering
- Related articles

## Best Practices

### 1. Tool Naming

Use camelCase verbs that describe the action:
- ✅ `searchProducts`
- ✅ `addToCart`
- ✅ `updateProfile`
- ❌ `product_search`
- ❌ `handleCart`

### 2. Descriptions

Write clear, specific descriptions:
- ✅ "Search for products by name or category"
- ❌ "Search stuff"

### 3. Schema Completeness

Always include descriptions for parameters:

```typescript
properties: {
  query: {
    type: "string",
    description: "The search query to find products by name or category"
  }
}
```

### 4. Contextual Loading

Register tools only when relevant:

```tsx
// Product page
useEffect(() => {
  registerProductTools();
  return () => unregisterProductTools();
}, []);

// Cart page  
useEffect(() => {
  registerCartTools();
  return () => unregisterCartTools();
}, []);
```

### 5. Error Handling

Always handle timeouts and errors:

```typescript
async function execute(params) {
  try {
    return await dispatchAndWait("action", params, "Success", 5000);
  } catch (error) {
    return `Error: ${error.message}`;
  }
}
```

## Browser Support

WebMCP requires browsers that support:
- CustomEvent API
- navigator.modelContext (proposed standard)

For development, use the WebMCP polyfill:

```typescript
import "@webmcp/polyfill";
```

## Resources

- [WebMCP Specification](https://github.com/webmcp/spec)
- [Example Projects](https://github.com/webmcp/examples)
- [React Integration Guide](https://webmcp.dev/react)

## Integration with Other Skills

- **ai-labs-builder**: Use WebMCP to make AI apps agent-accessible
- **mcp-workflow**: Combine with workflow automation
- **gcc-context**: Version control your tool definitions

## [Additional Markdown]

### references/webmcp-spec.md

# WebMCP Specification Reference

## Overview

WebMCP (Web Model Context Protocol) is a proposed web standard that enables AI agents to interact with web applications through structured tools.

## Core API

### navigator.modelContext

```typescript
interface Navigator {
  modelContext?: {
    registerTool(tool: WebMCPTool): void;
    unregisterTool(name: string): void;
  };
}
```

## Tool Structure

```typescript
interface WebMCPTool {
  name: string;
  description: string;
  execute: (params: Record<string, unknown>) => Promise<string | object>;
  inputSchema: JSONSchema;
  outputSchema?: JSONSchema;
  annotations?: {
    readOnlyHint?: string;
    title?: string;
    openWorldHint?: string;
  };
}
```

## JSON Schema

Tools use standard JSON Schema for input/output validation:

```typescript
{
  type: "object",
  properties: {
    query: {
      type: "string",
      description: "Search query"
    },
    maxResults: {
      type: "number",
      minimum: 1,
      maximum: 100
    }
  },
  required: ["query"]
}
```

## Annotations

### readOnlyHint

- `"true"` - Tool only reads data
- `"false"` - Tool modifies state

Used by agents to decide whether to ask for confirmation.

### title

Human-readable title for the tool.

### openWorldHint

Indicates the tool can handle open-ended inputs.

## Event Flow

```
1. Agent calls tool
2. Browser invokes execute()
3. execute() dispatches CustomEvent
4. React component receives event
5. Component updates state
6. Component signals completion
7. execute() resolves
8. Agent receives result
```

## Security Considerations

1. **Input Validation**: Always validate parameters using JSON Schema
2. **Timeout Handling**: Set reasonable timeouts for tool execution
3. **Error Handling**: Don't expose sensitive information in errors
4. **CSRF Protection**: Validate requests if modifying state
5. **Rate Limiting**: Prevent abuse of expensive operations

## Browser Support

WebMCP requires:
- CustomEvent API
- navigator.modelContext (proposed)

Polyfill available for unsupported browsers.

## Resources

- [WebMCP Proposal](https://github.com/webmcp/spec)
- [MCP Specification](https://modelcontextprotocol.io/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "slemo54",
  "slug": "web-mcp",
  "displayName": "WebMCP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771580532075,
    "commit": "https://github.com/openclaw/skills/commit/6beaeb2b65bc0c2c08e4194259789d7681b3cd4c"
  },
  "history": []
}
```

### assets/webmcp-bridge.js

```javascript
/**
 * WebMCP Browser Bridge
 * 
 * Questo script deve essere incluso nella pagina per abilitare
 * la comunicazione tra il browser e i modelli AI.
 * 
 * Inserisci nel tuo HTML:
 * <script src="/webmcp-bridge.js"></script>
 */

(function() {
  'use strict';

  const WEBMCP_VERSION = '1.0.0';
  const DEBUG = false;

  // ==========================================================================
  // Logging
  // ==========================================================================

  function log(...args) {
    if (DEBUG) {
      console.log('[WebMCP Bridge]', ...args);
    }
  }

  function error(...args) {
    console.error('[WebMCP Bridge]', ...args);
  }

  // ==========================================================================
  // Bridge Implementation
  // ==========================================================================

  class WebMCPBridge {
    constructor() {
      this.version = WEBMCP_VERSION;
      this.isReady = false;
      this.tools = new Map();
      this.eventListeners = new Map();
      this.sessionId = this.generateSessionId();
      
      this.init();
    }

    generateSessionId() {
      return `webmcp-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;
    }

    init() {
      log('Initializing bridge...');
      
      // Setup message listener for cross-frame communication
      window.addEventListener('message', this.handleMessage.bind(this));
      
      // Notify parent that bridge is ready
      this.notifyReady();
      
      this.isReady = true;
      log('Bridge initialized with session:', this.sessionId);
    }

    // ========================================================================
    // Tool Registration
    // ========================================================================

    async registerTool(name, handler) {
      if (!name || typeof name !== 'string') {
        throw new Error('Tool name must be a non-empty string');
      }
      
      if (typeof handler !== 'function') {
        throw new Error('Tool handler must be a function');
      }

      this.tools.set(name, handler);
      log('Tool registered:', name);
      
      this.dispatchEvent('tool:registered', { name, timestamp: Date.now() });
      
      // Notify parent window
      this.postMessage('tool:registered', { name });
    }

    async unregisterTool(name) {
      if (this.tools.has(name)) {
        this.tools.delete(name);
        log('Tool unregistered:', name);
        
        this.dispatchEvent('tool:unregistered', { name, timestamp: Date.now() });
        this.postMessage('tool:unregistered', { name });
      }
    }

    // ========================================================================
    // Tool Execution
    // ========================================================================

    async dispatchAndWait(name, params) {
      const handler = this.tools.get(name);
      
      if (!handler) {
        throw new Error(`Tool not found: ${name}`);
      }

      const context = {
        sessionId: this.sessionId,
        timestamp: Date.now(),
        metadata: {}
      };

      log('Dispatching tool:', name, params);
      
      this.dispatchEvent('tool:invoked', { name, params, context });
      
      try {
        const result = await handler(params, context);
        
        log('Tool completed:', name, result);
        this.dispatchEvent('tool:completed', { name, result, context });
        
        return result;
      } catch (err) {
        error('Tool error:', name, err);
        this.dispatchEvent('tool:error', { 
          name, 
          error: err.message || 'Unknown error',
          context 
        });
        throw err;
      }
    }

    // ========================================================================
    // Event System
    // ========================================================================

    on(event, callback) {
      if (!this.eventListeners.has(event)) {
        this.eventListeners.set(event, new Set());
      }
      this.eventListeners.get(event).add(callback);
    }

    off(event, callback) {
      const listeners = this.eventListeners.get(event);
      if (listeners) {
        listeners.delete(callback);
      }
    }

    dispatchEvent(event, data) {
      const listeners = this.eventListeners.get(event);
      if (listeners) {
        listeners.forEach(callback => {
          try {
            callback(data);
          } catch (err) {
            error('Error in event listener:', err);
          }
        });
      }
      
      // Dispatch DOM event
      window.dispatchEvent(new CustomEvent(`webmcp:${event}`, { detail: data }));
    }

    // ========================================================================
    // Message Passing (for cross-frame communication)
    // ========================================================================

    handleMessage(event) {
      // Security: validate origin if needed
      // if (event.origin !== 'expected-origin') return;
      
      const { type, payload, id } = event.data || {};
      
      if (!type || !type.startsWith('webmcp:')) return;
      
      log('Received message:', type, payload);
      
      switch (type) {
        case 'webmcp:register-tool':
          this.handleRegisterTool(payload, id);
          break;
          
        case 'webmcp:unregister-tool':
          this.handleUnregisterTool(payload, id);
          break;
          
        case 'webmcp:dispatch':
          this.handleDispatch(payload, id, event.source);
          break;
          
        case 'webmcp:get-status':
          this.handleGetStatus(id, event.source);
          break;
      }
    }

    async handleRegisterTool({ name, handler }, id) {
      try {
        // Note: handler functions cannot be serialized across frames
        // This is a placeholder for when using same-origin frames
        await this.registerTool(name, handler);
        this.sendResponse(id, { success: true });
      } catch (err) {
        this.sendResponse(id, { success: false, error: err.message });
      }
    }

    async handleUnregisterTool({ name }, id) {
      try {
        await this.unregisterTool(name);
        this.sendResponse(id, { success: true });
      } catch (err) {
        this.sendResponse(id, { success: false, error: err.message });
      }
    }

    async handleDispatch({ name, params }, id, source) {
      try {
        const result = await this.dispatchAndWait(name, params);
        this.sendResponse(id, { success: true, result }, source);
      } catch (err) {
        this.sendResponse(id, { 
          success: false, 
          error: err.message || 'Unknown error' 
        }, source);
      }
    }

    handleGetStatus(id, source) {
      this.sendResponse(id, {
        version: this.version,
        isReady: this.isReady,
        sessionId: this.sessionId,
        toolCount: this.tools.size,
        tools: Array.from(this.tools.keys())
      }, source);
    }

    postMessage(type, payload) {
      if (window.parent !== window) {
        window.parent.postMessage({ type: `webmcp:${type}`, payload }, '*');
      }
    }

    sendResponse(id, data, target = window.parent) {
      if (target && target !== window) {
        target.postMessage({ type: 'webmcp:response', id, ...data }, '*');
      }
    }

    notifyReady() {
      this.postMessage('ready', {
        version: this.version,
        sessionId: this.sessionId
      });
    }

    // ========================================================================
    // Utility Methods
    // ========================================================================

    getStatus() {
      return {
        version: this.version,
        isReady: this.isReady,
        sessionId: this.sessionId,
        toolCount: this.tools.size,
        tools: Array.from(this.tools.keys())
      };
    }

    isToolRegistered(name) {
      return this.tools.has(name);
    }

    clearTools() {
      this.tools.clear();
      this.dispatchEvent('tools:cleared', { timestamp: Date.now() });
    }
  }

  // ==========================================================================
  // Setup Model Context on navigator
  // ==========================================================================

  function setupModelContext(bridge) {
    if (!navigator.modelContext) {
      navigator.modelContext = {
        async registerTool(name, handler) {
          return bridge.registerTool(name, handler);
        },
        
        async unregisterTool(name) {
          return bridge.unregisterTool(name);
        },
        
        async dispatchAndWait(name, params) {
          return bridge.dispatchAndWait(name, params);
        },
        
        on(event, callback) {
          bridge.on(event, callback);
        },
        
        off(event, callback) {
          bridge.off(event, callback);
        }
      };
      
      log('navigator.modelContext initialized');
    }
  }

  // ==========================================================================
  // Initialize
  // ==========================================================================

  function init() {
    if (window.webMCP) {
      log('WebMCP already initialized');
      return;
    }

    const bridge = new WebMCPBridge();
    
    // Expose on window
    window.webMCP = bridge;
    
    // Setup navigator.modelContext
    setupModelContext(bridge);
    
    // Dispatch ready event
    window.dispatchEvent(new CustomEvent('webmcp:ready', {
      detail: bridge.getStatus()
    }));
  }

  // Run initialization
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
```

### scripts/add-tool.sh

```shell
#!/bin/bash
# add-tool.sh - Aggiunge un nuovo tool WebMCP

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

TOOL_NAME="${1:-}"
TARGET_DIR="${2:-.}"

if [ -z "$TOOL_NAME" ]; then
  echo "Usage: add-tool.sh <tool-name> [target-dir]"
  echo ""
  echo "Example:"
  echo "  add-tool.sh searchProducts"
  exit 1
fi

TARGET_DIR="$(cd "$TARGET_DIR" && pwd)"
TOOLS_DIR="$TARGET_DIR/tools"

echo "🔧 Creating tool: $TOOL_NAME"

mkdir -p "$TOOLS_DIR"

# Create tool file
cat > "$TOOLS_DIR/$TOOL_NAME.ts" << EOF
import { WebMCPTool, WebMCPContext } from '@/lib/webmcp';

export interface ${TOOL_NAME^}Params {
  // Define your parameters here
  query?: string;
}

export interface ${TOOL_NAME^}Result {
  // Define your return type here
  success: boolean;
  data?: unknown;
  error?: string;
}

export const ${TOOL_NAME}Tool: WebMCPTool<${TOOL_NAME^}Params, ${TOOL_NAME^}Result> = {
  name: '$TOOL_NAME',
  description: 'Description of what $TOOL_NAME does',
  parameters: {
    type: 'object',
    properties: {
      query: {
        type: 'string',
        description: 'Query parameter description'
      }
    }
  },
  
  async execute(params: ${TOOL_NAME^}Params, context: WebMCPContext): Promise<${TOOL_NAME^}Result> {
    try {
      // Implement your tool logic here
      console.log('Executing $TOOL_NAME with params:', params);
      
      return {
        success: true,
        data: null
      };
    } catch (error) {
      return {
        success: false,
        error: error instanceof Error ? error.message : 'Unknown error'
      };
    }
  }
};

export default ${TOOL_NAME}Tool;
EOF

# Create test file
cat > "$TOOLS_DIR/$TOOL_NAME.test.ts" << EOF
import { ${TOOL_NAME}Tool } from './$TOOL_NAME';

describe('${TOOL_NAME}Tool', () => {
  it('should have correct name', () => {
    expect(${TOOL_NAME}Tool.name).toBe('$TOOL_NAME');
  });

  it('should execute successfully', async () => {
    const result = await ${TOOL_NAME}Tool.execute({ query: 'test' }, {} as any);
    expect(result.success).toBe(true);
  });
});
EOF

echo "✅ Tool created:"
echo "  - $TOOLS_DIR/$TOOL_NAME.ts"
echo "  - $TOOLS_DIR/$TOOL_NAME.test.ts"
echo ""
echo "Usage in your component:"
echo "  import { ${TOOL_NAME}Tool } from '@/tools/$TOOL_NAME';"
echo "  registerTool(${TOOL_NAME}Tool.name, ${TOOL_NAME}Tool.execute);"
```

### scripts/generate-types.sh

```shell
#!/bin/bash
# generate-types.sh - Genera TypeScript types per WebMCP

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TARGET_DIR="${1:-.}"

echo "📝 Generating WebMCP types..."

cat > "$TARGET_DIR/types/webmcp.d.ts" << 'EOF'
// Auto-generated WebMCP TypeScript definitions

declare global {
  interface Window {
    webMCP?: WebMCPBridge;
  }
  
  interface Navigator {
    modelContext?: ModelContext;
  }
}

export interface ModelContext {
  registerTool<TParams = unknown, TResult = unknown>(
    name: string,
    handler: ToolHandler<TParams, TResult>
  ): Promise<void>;
  
  unregisterTool(name: string): Promise<void>;
  
  dispatchAndWait<TParams = unknown, TResult = unknown>(
    name: string,
    params: TParams
  ): Promise<TResult>;
  
  on<T = unknown>(event: string, callback: (data: T) => void): void;
  off<T = unknown>(event: string, callback: (data: T) => void): void;
}

export type ToolHandler<TParams = unknown, TResult = unknown> = (
  params: TParams,
  context: WebMCPContext
) => Promise<TResult> | TResult;

export interface WebMCPContext {
  sessionId: string;
  timestamp: number;
  metadata?: Record<string, unknown>;
}

export interface WebMCPBridge {
  version: string;
  isReady: boolean;
  registerTool: ModelContext['registerTool'];
  unregisterTool: ModelContext['unregisterTool'];
  dispatchAndWait: ModelContext['dispatchAndWait'];
}

export interface WebMCPTool<TParams = unknown, TResult = unknown> {
  name: string;
  description: string;
  parameters?: JSONSchema;
  execute: ToolHandler<TParams, TResult>;
}

export interface JSONSchema {
  type: string;
  properties?: Record<string, JSONSchemaProperty>;
  required?: string[];
}

export interface JSONSchemaProperty {
  type: string;
  description?: string;
  enum?: unknown[];
}

export interface WebMCPConfig {
  name: string;
  version: string;
  tools?: Record<string, ToolConfig>;
  bridge?: BridgeConfig;
}

export interface ToolConfig {
  enabled: boolean;
  timeout?: number;
  retries?: number;
}

export interface BridgeConfig {
  enabled: boolean;
  scriptPath: string;
  debug?: boolean;
}

export {};
EOF

echo "✅ Types generated: types/webmcp.d.ts"
```

### scripts/init-webmcp.sh

```shell
#!/bin/bash
# init-webmcp.sh - Inizializza WebMCP in un progetto Next.js

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TARGET_DIR="${1:-.}"
EXAMPLE_TYPE=""

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --example)
      EXAMPLE_TYPE="$2"
      shift 2
      ;;
    --help)
      echo "Usage: init-webmcp.sh [target-dir] [--example <type>]"
      echo ""
      echo "Examples:"
      echo "  init-webmcp.sh                    # Initialize in current directory"
      echo "  init-webmcp.sh ./my-app           # Initialize in ./my-app"
      echo "  init-webmcp.sh --example e-commerce # Create e-commerce example"
      exit 0
      ;;
    *)
      TARGET_DIR="$1"
      shift
      ;;
  esac
done

TARGET_DIR="$(cd "$TARGET_DIR" && pwd)"

echo "🚀 Initializing WebMCP in $TARGET_DIR"

# Check if target is a Next.js project
if [ ! -f "$TARGET_DIR/package.json" ]; then
  echo "❌ No package.json found. Are you in a Next.js project?"
  exit 1
fi

# Create directories
mkdir -p "$TARGET_DIR/lib"
mkdir -p "$TARGET_DIR/hooks"
mkdir -p "$TARGET_DIR/components"
mkdir -p "$TARGET_DIR/types"

# Copy core files
echo "📦 Copying WebMCP core files..."
cp "$SKILL_DIR/templates/nextjs/lib/webmcp.ts" "$TARGET_DIR/lib/webmcp.ts"
cp "$SKILL_DIR/templates/nextjs/hooks/useWebMCP.ts" "$TARGET_DIR/hooks/useWebMCP.ts"
cp "$SKILL_DIR/templates/nextjs/components/WebMCPProvider.tsx" "$TARGET_DIR/components/WebMCPProvider.tsx"

# Copy bridge asset
mkdir -p "$TARGET_DIR/public"
cp "$SKILL_DIR/assets/webmcp-bridge.js" "$TARGET_DIR/public/webmcp-bridge.js"

# Copy example tools if requested
if [ -n "$EXAMPLE_TYPE" ]; then
  echo "📚 Copying $EXAMPLE_TYPE example..."
  if [ -d "$SKILL_DIR/templates/examples/$EXAMPLE_TYPE" ]; then
    cp -r "$SKILL_DIR/templates/examples/$EXAMPLE_TYPE" "$TARGET_DIR/examples/"
  else
    echo "⚠️ Example '$EXAMPLE_TYPE' not found. Available: e-commerce, dashboard, blog"
  fi
fi

# Update package.json if needed
if ! grep -q "webmcp" "$TARGET_DIR/package.json" 2>/dev/null; then
  echo "📝 Adding webmcp scripts to package.json..."
  # This is a simple approach - in production use jq
  echo ""
  echo "Add these scripts to your package.json:"
  echo '  "webmcp:types": "tsc --noEmit lib/webmcp.ts"'
fi

# Create webmcp.config.js if it doesn't exist
if [ ! -f "$TARGET_DIR/webmcp.config.js" ]; then
  cat > "$TARGET_DIR/webmcp.config.js" << 'EOF'
/** @type {import('webmcp').WebMCPConfig} */
module.exports = {
  name: 'My WebMCP App',
  version: '1.0.0',
  tools: {
    // Tool configurations
  },
  bridge: {
    enabled: true,
    scriptPath: '/webmcp-bridge.js'
  }
};
EOF
fi

echo ""
echo "✅ WebMCP initialized successfully!"
echo ""
echo "Next steps:"
echo "  1. Wrap your app with WebMCPProvider in layout.tsx"
echo "  2. Import and use the useWebMCP hook in your components"
echo "  3. Register your first tool with registerTool()"
echo ""
echo "Documentation:"
echo "  - lib/webmcp.ts - Core implementation"
echo "  - hooks/useWebMCP.ts - React hook"
echo "  - components/WebMCPProvider.tsx - Provider component"
```

### templates/nextjs/components/WebMCPProvider.tsx

```typescript
// WebMCP Provider Component
// Wrap your app with this to enable WebMCP throughout

"use client";

import React, { createContext, useContext, ReactNode } from "react";
import { WebMCPTool } from "@/lib/webmcp";

interface WebMCPContextValue {
  isSupported: boolean;
  tools: WebMCPTool[];
}

const WebMCPContext = createContext<WebMCPContextValue | null>(null);

interface WebMCPProviderProps {
  children: ReactNode;
  tools?: WebMCPTool[];
}

export function WebMCPProvider({ children, tools = [] }: WebMCPProviderProps) {
  // Check if WebMCP is supported
  const isSupported =
    typeof navigator !== "undefined" && !!navigator.modelContext;

  return (
    <WebMCPContext.Provider value={{ isSupported, tools }}>
      {children}
    </WebMCPContext.Provider>
  );
}

export function useWebMCPContext() {
  const context = useContext(WebMCPContext);
  if (!context) {
    throw new Error(
      "useWebMCPContext must be used within a WebMCPProvider",
    );
  }
  return context;
}
```

### templates/nextjs/hooks/useWebMCP.ts

```typescript
// React Hook for WebMCP
// Simplifies tool registration and event handling in React components

import { useEffect, useState, useCallback } from "react";
import {
  WebMCPTool,
  registerTool,
  unregisterTool,
  dispatchAndWait,
  isWebMCPSupported,
} from "@/lib/webmcp";

interface UseWebMCPOptions {
  tools?: WebMCPTool[];
  timeout?: number;
}

interface UseWebMCPReturn {
  isSupported: boolean;
  completedRequestId: string | null;
  setCompletedRequestId: (id: string | null) => void;
  dispatchAction: (
    eventName: string,
    detail?: Record<string, unknown>,
    successMessage?: string,
  ) => Promise<string>;
  register: (tool: WebMCPTool) => void;
  unregister: (name: string) => void;
}

/**
 * React hook for WebMCP integration
 * Handles tool registration, event dispatching, and completion signaling
 */
export function useWebMCP(options: UseWebMCPOptions = {}): UseWebMCPReturn {
  const { tools = [], timeout = 5000 } = options;
  const [completedRequestId, setCompletedRequestId] = useState<string | null>(
    null,
  );
  const [isSupported, setIsSupported] = useState(false);

  // Check WebMCP support on mount
  useEffect(() => {
    setIsSupported(isWebMCPSupported());
  }, []);

  // Register tools on mount, unregister on cleanup
  useEffect(() => {
    if (!isSupported || tools.length === 0) return;

    tools.forEach(registerTool);

    return () => {
      tools.forEach((tool) => unregisterTool(tool.name));
    };
  }, [isSupported, tools]);

  // Signal completion after React re-renders
  useEffect(() => {
    if (completedRequestId) {
      window.dispatchEvent(
        new CustomEvent(`tool-completion-${completedRequestId}`),
      );
      setCompletedRequestId(null);
    }
  }, [completedRequestId]);

  // Dispatch action and wait for completion
  const dispatchAction = useCallback(
    async (
      eventName: string,
      detail: Record<string, unknown> = {},
      successMessage: string = "Action completed",
    ): Promise<string> => {
      return dispatchAndWait(eventName, detail, successMessage, timeout);
    },
    [timeout],
  );

  // Manual register/unregister
  const register = useCallback((tool: WebMCPTool) => {
    registerTool(tool);
  }, []);

  const unregister = useCallback((name: string) => {
    unregisterTool(name);
  }, []);

  return {
    isSupported,
    completedRequestId,
    setCompletedRequestId,
    dispatchAction,
    register,
    unregister,
  };
}

/**
 * Hook for listening to WebMCP events
 */
export function useWebMCPEvent(
  eventName: string,
  handler: (event: CustomEvent) => void,
  deps: React.DependencyList = [],
) {
  useEffect(() => {
    const wrappedHandler = (event: Event) => {
      handler(event as CustomEvent);
    };

    window.addEventListener(eventName, wrappedHandler);
    return () => {
      window.removeEventListener(eventName, wrappedHandler);
    };
  }, [eventName, ...deps]);
}

/**
 * Hook for creating a tool executor
 */
export function useToolExecutor(
  toolName: string,
  handler: (params: Record<string, unknown>) => void,
) {
  const [completedRequestId, setCompletedRequestId] = useState<string | null>(
    null,
  );

  // Signal completion after handler runs
  useEffect(() => {
    if (completedRequestId) {
      window.dispatchEvent(
        new CustomEvent(`tool-completion-${completedRequestId}`),
      );
      setCompletedRequestId(null);
    }
  }, [completedRequestId]);

  // Listen for tool execution events
  useEffect(() => {
    const handleExecute = (event: CustomEvent) => {
      const { requestId, ...params } = event.detail;
      handler(params);
      if (requestId) {
        setCompletedRequestId(requestId);
      }
    };

    window.addEventListener(toolName, handleExecute as EventListener);
    return () => {
      window.removeEventListener(toolName, handleExecute as EventListener);
    };
  }, [toolName, handler]);

  return { completedRequestId };
}
```

### templates/nextjs/lib/webmcp.ts

```typescript
// WebMCP Core Implementation
// Enables AI agents to interact with web apps through structured tools

declare global {
  interface Navigator {
    modelContext?: {
      registerTool: (tool: WebMCPTool) => void;
      unregisterTool: (name: string) => void;
    };
  }
}

export interface WebMCPTool {
  name: string;
  description: string;
  execute: (params: Record<string, unknown>) => Promise<string | object>;
  inputSchema: object;
  outputSchema?: object;
  annotations?: {
    readOnlyHint?: string;
    title?: string;
    openWorldHint?: string;
  };
}

// Track registered tools to prevent duplicates
const registeredTools: Record<string, boolean> = {};

/**
 * Dispatch a CustomEvent and wait for completion signal
 * This is the bridge between tool execution and React state updates
 */
export function dispatchAndWait(
  eventName: string,
  detail: Record<string, unknown> = {},
  successMessage: string = "Action completed successfully",
  timeoutMs: number = 5000,
): Promise<string> {
  return new Promise((resolve, reject) => {
    const requestId = Math.random().toString(36).substring(2, 15);
    const completionEventName = `tool-completion-${requestId}`;

    // Set up timeout
    const timeoutId = setTimeout(() => {
      window.removeEventListener(completionEventName, handleCompletion);
      reject(new Error(`Timed out waiting for UI to update (${timeoutMs}ms)`));
    }, timeoutMs);

    // Listen for completion signal
    const handleCompletion = () => {
      clearTimeout(timeoutId);
      window.removeEventListener(completionEventName, handleCompletion);
      resolve(successMessage);
    };

    window.addEventListener(completionEventName, handleCompletion);

    // Dispatch action event to React component
    window.dispatchEvent(
      new CustomEvent(eventName, {
        detail: { ...detail, requestId },
      }),
    );
  });
}

/**
 * Check if WebMCP is supported in this browser
 */
export function isWebMCPSupported(): boolean {
  return typeof navigator !== "undefined" && !!navigator.modelContext;
}

/**
 * Register a tool with WebMCP
 */
export function registerTool(tool: WebMCPTool): void {
  const mc = navigator.modelContext;
  if (!mc) {
    console.warn("WebMCP not supported in this browser");
    return;
  }

  if (registeredTools[tool.name]) {
    console.warn(`Tool "${tool.name}" already registered`);
    return;
  }

  mc.registerTool(tool);
  registeredTools[tool.name] = true;
  console.log(`WebMCP: Registered tool "${tool.name}"`);
}

/**
 * Unregister a tool from WebMCP
 */
export function unregisterTool(name: string): void {
  const mc = navigator.modelContext;
  if (!mc) return;

  mc.unregisterTool(name);
  registeredTools[name] = false;
  console.log(`WebMCP: Unregistered tool "${name}"`);
}

/**
 * Unregister all tools
 */
export function unregisterAllTools(): void {
  Object.keys(registeredTools).forEach((name) => {
    if (registeredTools[name]) {
      unregisterTool(name);
    }
  });
}

// ============================================================================
// EXAMPLE TOOLS
// ============================================================================

/**
 * Search products tool
 */
export const searchProductsTool: WebMCPTool = {
  name: "searchProducts",
  description:
    "Searches for products matching a query. Updates the product listing on the page with matching results.",
  execute: async (params) => {
    return dispatchAndWait(
      "searchProducts",
      params,
      "Product search completed. Results are now displayed on the page.",
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      query: {
        type: "string",
        description: "The search query to find products by name or category.",
      },
      maxPrice: {
        type: "number",
        description: "Optional maximum price filter.",
      },
      category: {
        type: "string",
        enum: ["electronics", "clothing", "books", "home"],
        description: "Optional category filter.",
      },
    },
    required: ["query"],
  },
  outputSchema: {
    type: "string",
    description: "A confirmation message indicating search results are displayed.",
  },
  annotations: {
    readOnlyHint: "false",
  },
};

/**
 * View cart tool
 */
export const viewCartTool: WebMCPTool = {
  name: "viewCart",
  description:
    "Returns the current contents of the shopping cart, including item names, quantities, and prices.",
  execute: async () => {
    return dispatchAndWait("viewCart", {}, "Cart contents retrieved.", 3000);
  },
  inputSchema: {},
  outputSchema: {
    type: "string",
    description: "A confirmation that cart contents are displayed.",
  },
  annotations: {
    readOnlyHint: "true",
  },
};

/**
 * Remove from cart tool
 */
export const removeFromCartTool: WebMCPTool = {
  name: "removeFromCart",
  description:
    "Removes an item from the shopping cart by its product ID. The cart display updates automatically.",
  execute: async (params) => {
    return dispatchAndWait(
      "removeFromCart",
      params,
      `Item "${params.productId}" removed from cart.`,
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      productId: {
        type: "string",
        description: "The unique identifier of the product to remove.",
      },
    },
    required: ["productId"],
  },
  outputSchema: {
    type: "string",
    description: "Confirmation that the item was removed.",
  },
  annotations: {
    readOnlyHint: "false",
  },
};

/**
 * Navigate to page tool
 */
export const navigateTool: WebMCPTool = {
  name: "navigateTo",
  description: "Navigates to a specific page in the application.",
  execute: async (params) => {
    return dispatchAndWait(
      "navigateTo",
      params,
      `Navigated to ${params.path}.`,
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      path: {
        type: "string",
        description: "The path to navigate to (e.g., /products, /cart).",
      },
    },
    required: ["path"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

/**
 * Submit form tool
 */
export const submitFormTool: WebMCPTool = {
  name: "submitForm",
  description: "Submits a form with the provided data.",
  execute: async (params) => {
    return dispatchAndWait(
      "submitForm",
      params,
      "Form submitted successfully.",
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      formId: {
        type: "string",
        description: "The ID of the form to submit.",
      },
      data: {
        type: "object",
        description: "The form data as key-value pairs.",
      },
    },
    required: ["formId", "data"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

// ============================================================================
// TOOL REGISTRATION HELPERS
// ============================================================================

export function registerProductTools(): void {
  registerTool(searchProductsTool);
}

export function unregisterProductTools(): void {
  unregisterTool(searchProductsTool.name);
}

export function registerCartTools(): void {
  registerTool(viewCartTool);
  registerTool(removeFromCartTool);
}

export function unregisterCartTools(): void {
  unregisterTool(viewCartTool.name);
  unregisterTool(removeFromCartTool.name);
}

export function registerNavigationTools(): void {
  registerTool(navigateTool);
}

export function unregisterNavigationTools(): void {
  unregisterTool(navigateTool.name);
}

export function registerFormTools(): void {
  registerTool(submitFormTool);
}

export function unregisterFormTools(): void {
  unregisterTool(submitFormTool.name);
}
```

### templates/tools/auth.ts

```typescript
import { WebMCPTool, dispatchAndWait } from "@/lib/webmcp";

/**
 * Authentication tools
 * Handle login, logout, and user session management
 */
export const loginTool: WebMCPTool = {
  name: "login",
  description: "Authenticates a user with email and password",
  execute: async (params) => {
    return dispatchAndWait(
      "login",
      params,
      "User logged in successfully",
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      email: {
        type: "string",
        format: "email",
        description: "User's email address",
      },
      password: {
        type: "string",
        description: "User's password",
      },
      rememberMe: {
        type: "boolean",
        description: "Whether to remember the login",
      },
    },
    required: ["email", "password"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

export const logoutTool: WebMCPTool = {
  name: "logout",
  description: "Logs out the current user",
  execute: async () => {
    return dispatchAndWait("logout", {}, "User logged out successfully");
  },
  inputSchema: {},
  annotations: {
    readOnlyHint: "false",
  },
};

export const registerUserTool: WebMCPTool = {
  name: "registerUser",
  description: "Registers a new user account",
  execute: async (params) => {
    return dispatchAndWait(
      "registerUser",
      params,
      "User registered successfully",
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      email: {
        type: "string",
        format: "email",
        description: "User's email address",
      },
      password: {
        type: "string",
        minLength: 8,
        description: "User's password (min 8 characters)",
      },
      name: {
        type: "string",
        description: "User's full name",
      },
    },
    required: ["email", "password", "name"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

export const resetPasswordTool: WebMCPTool = {
  name: "resetPassword",
  description: "Initiates password reset for a user",
  execute: async (params) => {
    return dispatchAndWait(
      "resetPassword",
      params,
      "Password reset email sent",
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      email: {
        type: "string",
        format: "email",
        description: "User's email address",
      },
    },
    required: ["email"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};
```

### templates/tools/cart.ts

```typescript
/**
 * Cart Tool - Esempio di tool per gestione carrello
 * 
 * Questo tool dimostra come implementare operazioni CRUD
 * su un carrello e-commerce.
 */

import { createTool, WebMCPContext } from '@/lib/webmcp';

export interface CartItem {
  productId: string;
  name: string;
  price: number;
  quantity: number;
  imageUrl?: string;
}

export interface Cart {
  items: CartItem[];
  totalItems: number;
  totalPrice: number;
}

// Stato del carrello (in memoria per l'esempio)
let cartState: Cart = {
  items: [],
  totalItems: 0,
  totalPrice: 0
};

// ============================================================================
// Add to Cart
// ============================================================================

export interface AddToCartParams {
  productId: string;
  name: string;
  price: number;
  quantity?: number;
  imageUrl?: string;
}

export interface AddToCartResult {
  success: boolean;
  cart: Cart;
  addedItem: CartItem;
  message?: string;
  error?: string;
}

export const addToCartTool = createTool<AddToCartParams, AddToCartResult>({
  name: 'addToCart',
  description: 'Aggiunge un prodotto al carrello',
  parameters: {
    type: 'object',
    properties: {
      productId: {
        type: 'string',
        description: 'ID univoco del prodotto'
      },
      name: {
        type: 'string',
        description: 'Nome del prodotto'
      },
      price: {
        type: 'number',
        description: 'Prezzo unitario'
      },
      quantity: {
        type: 'number',
        description: 'Quantità da aggiungere (default: 1)'
      },
      imageUrl: {
        type: 'string',
        description: 'URL immagine prodotto'
      }
    },
    required: ['productId', 'name', 'price']
  },
  
  async execute(
    params: AddToCartParams,
    context: WebMCPContext
  ): Promise<AddToCartResult> {
    try {
      const { productId, name, price, quantity = 1, imageUrl } = params;
      
      // Verifica se il prodotto è già nel carrello
      const existingItem = cartState.items.find(item => item.productId === productId);
      
      if (existingItem) {
        // Aggiorna quantità
        existingItem.quantity += quantity;
      } else {
        // Aggiungi nuovo item
        cartState.items.push({
          productId,
          name,
          price,
          quantity,
          imageUrl
        });
      }
      
      // Ricalcola totali
      updateCartTotals();
      
      const addedItem = cartState.items.find(item => item.productId === productId)!;
      
      console.log('[addToCart] Carrello aggiornato:', cartState);
      
      return {
        success: true,
        cart: { ...cartState },
        addedItem,
        message: `${name} aggiunto al carrello`
      };
    } catch (error) {
      return {
        success: false,
        cart: { ...cartState },
        addedItem: null as any,
        error: error instanceof Error ? error.message : 'Errore nell\'aggiunta al carrello'
      };
    }
  }
});

// ============================================================================
// Remove from Cart
// ============================================================================

export interface RemoveFromCartParams {
  productId: string;
}

export interface RemoveFromCartResult {
  success: boolean;
  cart: Cart;
  removedItem?: CartItem;
  message?: string;
  error?: string;
}

export const removeFromCartTool = createTool<RemoveFromCartParams, RemoveFromCartResult>({
  name: 'removeFromCart',
  description: 'Rimuove un prodotto dal carrello',
  parameters: {
    type: 'object',
    properties: {
      productId: {
        type: 'string',
        description: 'ID del prodotto da rimuovere'
      }
    },
    required: ['productId']
  },
  
  async execute(
    params: RemoveFromCartParams,
    context: WebMCPContext
  ): Promise<RemoveFromCartResult> {
    try {
      const { productId } = params;
      
      const itemIndex = cartState.items.findIndex(item => item.productId === productId);
      
      if (itemIndex === -1) {
        return {
          success: false,
          cart: { ...cartState },
          error: 'Prodotto non trovato nel carrello'
        };
      }
      
      const removedItem = cartState.items[itemIndex];
      cartState.items.splice(itemIndex, 1);
      
      updateCartTotals();
      
      return {
        success: true,
        cart: { ...cartState },
        removedItem,
        message: `${removedItem.name} rimosso dal carrello`
      };
    } catch (error) {
      return {
        success: false,
        cart: { ...cartState },
        error: error instanceof Error ? error.message : 'Errore nella rimozione'
      };
    }
  }
});

// ============================================================================
// Update Cart Item Quantity
// ============================================================================

export interface UpdateCartItemParams {
  productId: string;
  quantity: number;
}

export interface UpdateCartItemResult {
  success: boolean;
  cart: Cart;
  updatedItem?: CartItem;
  message?: string;
  error?: string;
}

export const updateCartItemTool = createTool<UpdateCartItemParams, UpdateCartItemResult>({
  name: 'updateCartItem',
  description: 'Aggiorna la quantità di un prodotto nel carrello',
  parameters: {
    type: 'object',
    properties: {
      productId: {
        type: 'string',
        description: 'ID del prodotto'
      },
      quantity: {
        type: 'number',
        description: 'Nuova quantità (0 per rimuovere)'
      }
    },
    required: ['productId', 'quantity']
  },
  
  async execute(
    params: UpdateCartItemParams,
    context: WebMCPContext
  ): Promise<UpdateCartItemResult> {
    try {
      const { productId, quantity } = params;
      
      if (quantity <= 0) {
        // Rimuovi se quantità è 0 o negativa
        return removeFromCartTool.execute({ productId }, context);
      }
      
      const item = cartState.items.find(item => item.productId === productId);
      
      if (!item) {
        return {
          success: false,
          cart: { ...cartState },
          error: 'Prodotto non trovato nel carrello'
        };
      }
      
      item.quantity = quantity;
      updateCartTotals();
      
      return {
        success: true,
        cart: { ...cartState },
        updatedItem: item,
        message: `Quantità di ${item.name} aggiornata a ${quantity}`
      };
    } catch (error) {
      return {
        success: false,
        cart: { ...cartState },
        error: error instanceof Error ? error.message : 'Errore nell\'aggiornamento'
      };
    }
  }
});

// ============================================================================
// Get Cart
// ============================================================================

export interface GetCartParams {
  // Nessun parametro richiesto
}

export interface GetCartResult {
  success: boolean;
  cart: Cart;
  error?: string;
}

export const getCartTool = createTool<GetCartParams, GetCartResult>({
  name: 'getCart',
  description: 'Recupera il contenuto attuale del carrello',
  parameters: {
    type: 'object',
    properties: {}
  },
  
  async execute(
    params: GetCartParams,
    context: WebMCPContext
  ): Promise<GetCartResult> {
    return {
      success: true,
      cart: { ...cartState }
    };
  }
});

// ============================================================================
// Clear Cart
// ============================================================================

export interface ClearCartParams {
  // Nessun parametro richiesto
}

export interface ClearCartResult {
  success: boolean;
  message: string;
  error?: string;
}

export const clearCartTool = createTool<ClearCartParams, ClearCartResult>({
  name: 'clearCart',
  description: 'Svuota completamente il carrello',
  parameters: {
    type: 'object',
    properties: {}
  },
  
  async execute(
    params: ClearCartParams,
    context: WebMCPContext
  ): Promise<ClearCartResult> {
    cartState = {
      items: [],
      totalItems: 0,
      totalPrice: 0
    };
    
    return {
      success: true,
      message: 'Carrello svuotato'
    };
  }
});

// ============================================================================
// Helper Functions
// ============================================================================

function updateCartTotals(): void {
  cartState.totalItems = cartState.items.reduce((sum, item) => sum + item.quantity, 0);
  cartState.totalPrice = cartState.items.reduce(
    (sum, item) => sum + item.price * item.quantity,
    0
  );
}

// Esporta tutti i tool del carrello
export const cartTools = [
  addToCartTool,
  removeFromCartTool,
  updateCartItemTool,
  getCartTool,
  clearCartTool
];

export default cartTools;
```

### templates/tools/chat.ts

```typescript
import { WebMCPTool, dispatchAndWait } from "@/lib/webmcp";

/**
 * AI Chat tools
 * Enable agent-to-agent communication through chat interface
 */
export const sendMessageTool: WebMCPTool = {
  name: "sendMessage",
  description: "Sends a message in the chat interface",
  execute: async (params) => {
    return dispatchAndWait(
      "sendMessage",
      params,
      "Message sent successfully",
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      content: {
        type: "string",
        description: "The message content to send",
      },
      attachments: {
        type: "array",
        items: {
          type: "object",
          properties: {
            type: { type: "string" },
            url: { type: "string" },
            name: { type: "string" },
          },
        },
        description: "Optional file attachments",
      },
    },
    required: ["content"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

export const clearChatTool: WebMCPTool = {
  name: "clearChat",
  description: "Clears the chat history",
  execute: async () => {
    return dispatchAndWait("clearChat", {}, "Chat history cleared");
  },
  inputSchema: {},
  annotations: {
    readOnlyHint: "false",
  },
};

export const setModelTool: WebMCPTool = {
  name: "setModel",
  description: "Changes the AI model being used",
  execute: async (params) => {
    return dispatchAndWait(
      "setModel",
      params,
      `Model changed to ${params.model}`,
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      model: {
        type: "string",
        enum: ["gpt-4", "gpt-3.5-turbo", "claude-3-opus", "claude-3-sonnet"],
        description: "The AI model to use",
      },
      temperature: {
        type: "number",
        minimum: 0,
        maximum: 2,
        description: "Sampling temperature",
      },
    },
    required: ["model"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

export const exportChatTool: WebMCPTool = {
  name: "exportChat",
  description: "Exports the chat history to a file",
  execute: async (params) => {
    return dispatchAndWait(
      "exportChat",
      params,
      `Chat exported as ${params.format}`,
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      format: {
        type: "string",
        enum: ["json", "markdown", "txt"],
        description: "Export format",
      },
      filename: {
        type: "string",
        description: "Optional custom filename",
      },
    },
    required: ["format"],
  },
  annotations: {
    readOnlyHint: "true",
  },
};
```

### templates/tools/dashboard.ts

```typescript
import { WebMCPTool, dispatchAndWait } from "@/lib/webmcp";

/**
 * Dashboard widget tool
 * Allows agents to interact with dashboard widgets
 */
export const updateWidgetTool: WebMCPTool = {
  name: "updateWidget",
  description: "Updates a dashboard widget with new data or configuration",
  execute: async (params) => {
    return dispatchAndWait(
      "updateWidget",
      params,
      `Widget "${params.widgetId}" updated successfully`,
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      widgetId: {
        type: "string",
        description: "Unique identifier of the widget to update",
      },
      data: {
        type: "object",
        description: "New data to display in the widget",
      },
      config: {
        type: "object",
        description: "Optional configuration changes",
      },
    },
    required: ["widgetId"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

export const refreshWidgetTool: WebMCPTool = {
  name: "refreshWidget",
  description: "Refreshes a widget to fetch latest data",
  execute: async (params) => {
    return dispatchAndWait(
      "refreshWidget",
      params,
      `Widget "${params.widgetId}" refreshed`,
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      widgetId: {
        type: "string",
        description: "Unique identifier of the widget to refresh",
      },
    },
    required: ["widgetId"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

export const addWidgetTool: WebMCPTool = {
  name: "addWidget",
  description: "Adds a new widget to the dashboard",
  execute: async (params) => {
    return dispatchAndWait(
      "addWidget",
      params,
      `Widget "${params.type}" added to dashboard`,
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      type: {
        type: "string",
        enum: ["chart", "stats", "list", "calendar", "weather", "clock"],
        description: "Type of widget to add",
      },
      position: {
        type: "object",
        properties: {
          x: { type: "number" },
          y: { type: "number" },
          w: { type: "number" },
          h: { type: "number" },
        },
        description: "Position and size on the dashboard",
      },
      config: {
        type: "object",
        description: "Widget-specific configuration",
      },
    },
    required: ["type"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};

export const removeWidgetTool: WebMCPTool = {
  name: "removeWidget",
  description: "Removes a widget from the dashboard",
  execute: async (params) => {
    return dispatchAndWait(
      "removeWidget",
      params,
      `Widget "${params.widgetId}" removed`,
    );
  },
  inputSchema: {
    type: "object",
    properties: {
      widgetId: {
        type: "string",
        description: "Unique identifier of the widget to remove",
      },
    },
    required: ["widgetId"],
  },
  annotations: {
    readOnlyHint: "false",
  },
};
```

### templates/tools/form.ts

```typescript
/**
 * Form Tool - Esempio di tool per gestione form
 * 
 * Questo tool dimostra come implementare la validazione e l'invio
 * di form con feedback strutturato.
 */

import { createTool, WebMCPContext } from '@/lib/webmcp';

// ============================================================================
// Submit Form
// ============================================================================

export interface FormField {
  name: string;
  value: string | number | boolean | string[];
  type?: 'text' | 'email' | 'number' | 'select' | 'checkbox' | 'radio' | 'textarea';
  required?: boolean;
}

export interface SubmitFormParams {
  /** ID univoco del form */
  formId: string;
  /** Campi del form */
  fields: FormField[];
  /** Azione da eseguire dopo l'invio */
  action?: 'submit' | 'validate' | 'save_draft';
}

export interface ValidationError {
  field: string;
  message: string;
  code: string;
}

export interface SubmitFormResult {
  success: boolean;
  formId: string;
  /** Errori di validazione, se presenti */
  validationErrors?: ValidationError[];
  /** Dati processati */
  data?: Record<string, unknown>;
  /** Messaggio di risposta */
  message?: string;
  /** Redirect URL dopo successo */
  redirectUrl?: string;
  error?: string;
}

/**
 * Tool per l'invio e validazione di form
 */
export const submitFormTool = createTool<SubmitFormParams, SubmitFormResult>({
  name: 'submitForm',
  description: 'Valida e invia un form con i dati forniti',
  parameters: {
    type: 'object',
    properties: {
      formId: {
        type: 'string',
        description: 'Identificatore univoco del form'
      },
      fields: {
        type: 'array',
        description: 'Campi del form da validare/invare',
        items: {
          type: 'object',
          properties: {
            name: { type: 'string' },
            value: { type: ['string', 'number', 'boolean', 'array'] },
            type: { 
              type: 'string',
              enum: ['text', 'email', 'number', 'select', 'checkbox', 'radio', 'textarea']
            },
            required: { type: 'boolean' }
          }
        }
      },
      action: {
        type: 'string',
        enum: ['submit', 'validate', 'save_draft'],
        description: 'Azione da eseguire'
      }
    },
    required: ['formId', 'fields']
  },
  
  async execute(
    params: SubmitFormParams,
    context: WebMCPContext
  ): Promise<SubmitFormResult> {
    try {
      const { formId, fields, action = 'submit' } = params;
      
      console.log(`[submitForm] Form: ${formId}, Action: ${action}`);
      
      // Validazione
      const validationErrors: ValidationError[] = [];
      const processedData: Record<string, unknown> = {};
      
      for (const field of fields) {
        // Validazione campi required
        if (field.required && 
            (field.value === undefined || 
             field.value === null || 
             field.value === '' ||
             (Array.isArray(field.value) && field.value.length === 0))) {
          validationErrors.push({
            field: field.name,
            message: `Il campo ${field.name} è obbligatorio`,
            code: 'required'
          });
          continue;
        }
        
        // Validazione email
        if (field.type === 'email' && field.value) {
          const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
          if (!emailRegex.test(String(field.value))) {
            validationErrors.push({
              field: field.name,
              message: `L'indirizzo email non è valido`,
              code: 'invalid_email'
            });
          }
        }
        
        // Validazione numero
        if (field.type === 'number' && field.value !== undefined) {
          const numValue = Number(field.value);
          if (isNaN(numValue)) {
            validationErrors.push({
              field: field.name,
              message: `Il valore deve essere un numero`,
              code: 'invalid_number'
            });
          }
        }
        
        // Salva dato processato
        processedData[field.name] = field.value;
      }
      
      // Se ci sono errori di validazione, ritorna subito
      if (validationErrors.length > 0) {
        return {
          success: false,
          formId,
          validationErrors,
          message: 'Validazione fallita. Correggi gli errori indicati.'
        };
      }
      
      // Se l'azione è solo validazione, ritorna successo
      if (action === 'validate') {
        return {
          success: true,
          formId,
          data: processedData,
          message: 'Validazione completata con successo'
        };
      }
      
      // Salva bozza
      if (action === 'save_draft') {
        // In un'app reale, salveresti su localStorage o backend
        localStorage.setItem(`form_draft_${formId}`, JSON.stringify(processedData));
        
        return {
          success: true,
          formId,
          data: processedData,
          message: 'Bozza salvata con successo'
        };
      }
      
      // Invio form (azione di default)
      // In un'app reale, faresti una chiamata API qui
      console.log('[submitForm] Dati inviati:', processedData);
      
      // Simula ritardo di rete
      await new Promise(resolve => setTimeout(resolve, 500));
      
      return {
        success: true,
        formId,
        data: processedData,
        message: 'Form inviato con successo',
        redirectUrl: `/success?form=${formId}`
      };
      
    } catch (error) {
      console.error('[submitForm] Errore:', error);
      
      return {
        success: false,
        formId: params.formId,
        error: error instanceof Error ? error.message : 'Errore nell\'invio del form'
      };
    }
  }
});

// ============================================================================
// Load Form Draft
// ============================================================================

export interface LoadFormDraftParams {
  formId: string;
}

export interface LoadFormDraftResult {
  success: boolean;
  formId: string;
  data?: Record<string, unknown>;
  message?: string;
  error?: string;
}

export const loadFormDraftTool = createTool<LoadFormDraftParams, LoadFormDraftResult>({
  name: 'loadFormDraft',
  description: 'Carica una bozza salvata di un form',
  parameters: {
    type: 'object',
    properties: {
      formId: {
        type: 'string',
        description: 'ID del form'
      }
    },
    required: ['formId']
  },
  
  async execute(
    params: LoadFormDraftParams,
    context: WebMCPContext
  ): Promise<LoadFormDraftResult> {
    try {
      const { formId } = params;
      
      const draftData = localStorage.getItem(`form_draft_${formId}`);
      
      if (!draftData) {
        return {
          success: false,
          formId,
          message: 'Nessuna bozza trovata'
        };
      }
      
      return {
        success: true,
        formId,
        data: JSON.parse(draftData),
        message: 'Bozza caricata con successo'
      };
    } catch (error) {
      return {
        success: false,
        formId: params.formId,
        error: error instanceof Error ? error.message : 'Errore nel caricamento'
      };
    }
  }
});

// ============================================================================
// Reset Form
// ============================================================================

export interface ResetFormParams {
  formId: string;
  clearDraft?: boolean;
}

export interface ResetFormResult {
  success: boolean;
  formId: string;
  message: string;
  error?: string;
}

export const resetFormTool = createTool<ResetFormParams, ResetFormResult>({
  name: 'resetForm',
  description: 'Resetta un form ai valori iniziali',
  parameters: {
    type: 'object',
    properties: {
      formId: {
        type: 'string',
        description: 'ID del form da resettare'
      },
      clearDraft: {
        type: 'boolean',
        description: 'Se true, elimina anche la bozza salvata'
      }
    },
    required: ['formId']
  },
  
  async execute(
    params: ResetFormParams,
    context: WebMCPContext
  ): Promise<ResetFormResult> {
    try {
      const { formId, clearDraft = false } = params;
      
      if (clearDraft) {
        localStorage.removeItem(`form_draft_${formId}`);
      }
      
      return {
        success: true,
        formId,
        message: clearDraft 
          ? 'Form resettato e bozza eliminata' 
          : 'Form resettato'
      };
    } catch (error) {
      return {
        success: false,
        formId: params.formId,
        message: 'Errore nel reset',
        error: error instanceof Error ? error.message : 'Errore sconosciuto'
      };
    }
  }
});

// Esporta tutti i tool dei form
export const formTools = [
  submitFormTool,
  loadFormDraftTool,
  resetFormTool
];

export default formTools;
```

### templates/tools/search.ts

```typescript
/**
 * Search Tool - Esempio di tool per ricerca prodotti
 * 
 * Questo tool dimostra come implementare una ricerca con parametri
 * e restituzione di risultati strutturati.
 */

import { createTool, WebMCPContext } from '@/lib/webmcp';

export interface SearchProductsParams {
  /** Query di ricerca */
  query: string;
  /** Categoria prodotto (opzionale) */
  category?: string;
  /** Prezzo minimo */
  minPrice?: number;
  /** Prezzo massimo */
  maxPrice?: number;
  /** Ordinamento: 'relevance' | 'price_asc' | 'price_desc' | 'newest' */
  sortBy?: 'relevance' | 'price_asc' | 'price_desc' | 'newest';
  /** Numero massimo di risultati */
  limit?: number;
}

export interface Product {
  id: string;
  name: string;
  description: string;
  price: number;
  category: string;
  imageUrl?: string;
  inStock: boolean;
  rating: number;
}

export interface SearchProductsResult {
  success: boolean;
  products: Product[];
  totalCount: number;
  query: string;
  error?: string;
}

/**
 * Mock database di prodotti per l'esempio
 */
const mockProducts: Product[] = [
  {
    id: '1',
    name: 'Laptop Pro X1',
    description: 'Laptop professionale ad alte prestazioni',
    price: 1299.99,
    category: 'electronics',
    imageUrl: '/images/laptop.jpg',
    inStock: true,
    rating: 4.5
  },
  {
    id: '2',
    name: 'Smartphone Ultra',
    description: 'Smartphone con fotocamera professionale',
    price: 899.99,
    category: 'electronics',
    imageUrl: '/images/phone.jpg',
    inStock: true,
    rating: 4.7
  },
  {
    id: '3',
    name: 'Cuffie Wireless',
    description: 'Cuffie con cancellazione attiva del rumore',
    price: 249.99,
    category: 'electronics',
    imageUrl: '/images/headphones.jpg',
    inStock: true,
    rating: 4.3
  },
  {
    id: '4',
    name: 'T-Shirt Premium',
    description: 'T-shirt in cotone organico',
    price: 29.99,
    category: 'clothing',
    imageUrl: '/images/tshirt.jpg',
    inStock: true,
    rating: 4.0
  },
  {
    id: '5',
    name: 'Jeans Slim Fit',
    description: 'Jeans slim fit in denim premium',
    price: 79.99,
    category: 'clothing',
    imageUrl: '/images/jeans.jpg',
    inStock: false,
    rating: 4.2
  }
];

/**
 * Tool per la ricerca di prodotti
 */
export const searchProductsTool = createTool<
  SearchProductsParams,
  SearchProductsResult
>({
  name: 'searchProducts',
  description: 'Cerca prodotti nel catalogo con filtri per categoria, prezzo e ordinamento',
  parameters: {
    type: 'object',
    properties: {
      query: {
        type: 'string',
        description: 'Termine di ricerca per nome o descrizione prodotto'
      },
      category: {
        type: 'string',
        description: 'Filtra per categoria (electronics, clothing, ecc.)'
      },
      minPrice: {
        type: 'number',
        description: 'Prezzo minimo'
      },
      maxPrice: {
        type: 'number',
        description: 'Prezzo massimo'
      },
      sortBy: {
        type: 'string',
        enum: ['relevance', 'price_asc', 'price_desc', 'newest'],
        description: 'Criterio di ordinamento'
      },
      limit: {
        type: 'number',
        description: 'Numero massimo di risultati (default: 10)'
      }
    },
    required: ['query']
  },
  
  async execute(
    params: SearchProductsParams,
    context: WebMCPContext
  ): Promise<SearchProductsResult> {
    try {
      console.log('[searchProducts] Ricerca con parametri:', params);
      console.log('[searchProducts] Context:', context);
      
      const {
        query,
        category,
        minPrice,
        maxPrice,
        sortBy = 'relevance',
        limit = 10
      } = params;
      
      // Filtra i prodotti
      let results = mockProducts.filter(product => {
        // Filtro per query (nome o descrizione)
        const matchesQuery = 
          product.name.toLowerCase().includes(query.toLowerCase()) ||
          product.description.toLowerCase().includes(query.toLowerCase());
        
        // Filtro per categoria
        const matchesCategory = !category || product.category === category;
        
        // Filtro per prezzo minimo
        const matchesMinPrice = minPrice === undefined || product.price >= minPrice;
        
        // Filtro per prezzo massimo
        const matchesMaxPrice = maxPrice === undefined || product.price <= maxPrice;
        
        return matchesQuery && matchesCategory && matchesMinPrice && matchesMaxPrice;
      });
      
      // Ordina i risultati
      switch (sortBy) {
        case 'price_asc':
          results.sort((a, b) => a.price - b.price);
          break;
        case 'price_desc':
          results.sort((a, b) => b.price - a.price);
          break;
        case 'newest':
          // In un caso reale, ordinare per data
          results.reverse();
          break;
        case 'relevance':
        default:
          // Ordina per rilevanza (rating in questo esempio)
          results.sort((a, b) => b.rating - a.rating);
          break;
      }
      
      // Limita i risultati
      const limitedResults = results.slice(0, limit);
      
      return {
        success: true,
        products: limitedResults,
        totalCount: results.length,
        query
      };
    } catch (error) {
      console.error('[searchProducts] Errore:', error);
      
      return {
        success: false,
        products: [],
        totalCount: 0,
        query: params.query,
        error: error instanceof Error ? error.message : 'Errore sconosciuto'
      };
    }
  }
});

export default searchProductsTool;
```

