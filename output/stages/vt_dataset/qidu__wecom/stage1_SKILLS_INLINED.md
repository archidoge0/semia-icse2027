---
name: wecom
description: "Send messages to WeCom (企业微信) via webhooks using MCP protocol. Works with Claude Code, Claude Desktop, and other MCP clients."
---

# WeCom Skill

Send text and markdown messages to WeCom (企业微信) via incoming webhooks.

## Setup

```bash
# Navigate to skill directory
cd skills/wecom

# Install dependencies
npm install

# Build TypeScript
npm run build

# Set webhook URL
export WECOM_WEBHOOK_URL="https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_KEY"
```

## Usage with Claude Code

Add to your `~/.config/claude_code/mcp.json`:

```json
{
  "mcpServers": {
    "wecom": {
      "command": "node",
      "args": ["/path/to/clawdbot/skills/wecom/dist/index.js"],
      "env": {
        "WECOM_WEBHOOK_URL": "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_KEY"
      }
    }
  }
}
```

Then restart Claude Code. You'll have two new tools:

## Tools

### send_wecom_message

Send a text message to WeCom.

```bash
# Simple message
await send_wecom_message({ content: "Hello from Clawdbot!" });

# With mentions
await send_wecom_message({
  content: "Meeting starting now",
  mentioned_list: ["zhangsan", "lisi"]
});
```

### send_wecom_markdown

Send a markdown message (WeCom flavor).

```bash
await send_wecom_markdown({
  content: `# Daily Report
  
**Completed:**
- Task A
- Task B

**Pending:**
- Task C

<@zhangsan>`
});
```

## WeCom Markdown Tags

WeCom supports:

| Feature | Syntax |
|---------|--------|
| Bold | `**text**` or `<strong>text</strong>` |
| Italic | `*text*` or `<i>text</i>` |
| Strikethrough | `~~text~~` or `<s>text</s>` |
| Mention | `<@userid>` |
| Link | `<a href="url">text</a>` |
| Image | `<img src="url" />` |
| Font size | `<font size="5">text</font>` |
| Color | `<font color="#FF0000">text</font>` |

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `WECOM_WEBHOOK_URL` | Yes | - | WeCom webhook URL |
| `WECOM_TIMEOUT_MS` | No | 10000 | Request timeout (ms) |

## [Additional Markdown]

### README.md

# WeCom MCP Server for Clawdbot

Send messages to WeCom (企业微信) via incoming webhooks.

## Installation

```bash
# Set your webhook URL
export WECOM_WEBHOOK_URL="https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_KEY"

# Install globally
npm install -g wecom-bot-mcp-server

# Or run directly with npx
npx wecom-bot-mcp-server
```

## Available Tools

### send_wecom_message

Send a text message to WeCom channel.

```json
{
  "type": "function",
  "function": {
    "name": "send_wecom_message",
    "description": "Send a text message to WeCom via webhook",
    "parameters": {
      "type": "object",
      "properties": {
        "content": {
          "type": "string",
          "description": "Message content to send"
        },
        "mentioned_list": {
          "type": "array",
          "description": "List of userids to mention",
          "items": {"type": "string"}
        }
      },
      "required": ["content"]
    }
  }
}
```

### send_wecom_markdown

Send a markdown message to WeCom channel.

```json
{
  "type": "function",
  "function": {
    "name": "send_wecom_markdown",
    "description": "Send a markdown message to WeCom via webhook",
    "parameters": {
      "type": "object",
      "properties": {
        "content": {
          "type": "string",
          "description": "Markdown content to send"
        }
      },
      "required": ["content"]
    }
  }
}
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `WECOM_WEBHOOK_URL` | Yes | WeCom incoming webhook URL |
| `WECOM_TIMEOUT_MS` | No | Request timeout in ms (default: 10000) |

## WeCom Markdown Support

WeCom supports a subset of Markdown:

- **Bold**: `<strong>text</strong>` or `**text**`
- *Italic*: `<i>text</i>` or `*text*`
- ~~Strikethrough~~: `<s>text</s>`
- Links: `<a href="url">text</a>`
- Images: `<img src="url" />`
- Headers: `<font size="5">text</font>`

## Examples

```typescript
import { sendWecomMessage } from 'wecom-bot-mcp-server';

// Send simple text
await sendWecomMessage({
  content: "Hello from Clawdbot!"
});

// Send with mentions
await sendWecomMessage({
  content: "Meeting starting now",
  mentioned_list: ["zhangsan", "lisi"]
});

// Send markdown
await sendWecomMarkdown({
  content: "# Daily Report\n\n**Completed:**\n- Task A\n- Task B\n\n**Pending:**\n- Task C"
});
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qidu",
  "slug": "wecom",
  "displayName": "WeCom",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769648402810,
    "commit": "https://github.com/clawdbot/skills/commit/6454cc7fd0cd76c55c81bcb596b88ecfefcd18c9"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "wecom-bot-mcp-server",
  "version": "1.0.0",
  "description": "WeCom (企业微信) MCP Server for Clawdbot",
  "main": "dist/index.js",
  "scripts": {
    "build": "tsc",
    "start": "node dist/index.js",
    "dev": "ts-node src/index.ts"
  },
  "keywords": [
    "mcp",
    "wecom",
    "wechat",
    "企业微信",
    "claude"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.0.0",
    "axios": "^1.6.0"
  },
  "devDependencies": {
    "@types/node": "^20.10.0",
    "ts-node": "^10.9.0",
    "typescript": "^5.3.0"
  }
}
```

### skill.json

```json
{
  "name": "wecom",
  "description": "Send messages to WeCom (企业微信) via webhooks",
  "entry": "src/index.ts",
  "commands": {
    "install": "npm install",
    "build": "npm run build",
    "start": "npm start"
  },
  "env": {
    "WECOM_WEBHOOK_URL": {
      "description": "WeCom incoming webhook URL",
      "required": true
    },
    "WECOM_TIMEOUT_MS": {
      "description": "Request timeout in milliseconds",
      "default": "10000"
    }
  },
  "mcp": {
    "command": "npx ts-node src/index.ts",
    "env": {
      "WECOM_WEBHOOK_URL": "$WECOM_WEBHOOK_URL"
    }
  }
}
```

### src/index.ts

```typescript
/**
 * WeCom MCP Server
 * 
 * Send messages to WeCom (企业微信) via incoming webhooks
 * 
 * Usage:
 *   npm install
 *   npm run build
 *   export WECOM_WEBHOOK_URL="https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxx"
 *   node dist/index.js
 */

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import axios from "axios";

const WECOM_WEBHOOK_URL = process.env.WECOM_WEBHOOK_URL;
const WECOM_TIMEOUT_MS = parseInt(process.env.WECOM_TIMEOUT_MS || "10000", 10);

if (!WECOM_WEBHOOK_URL) {
  console.error("Error: WECOM_WEBHOOK_URL environment variable is required");
  process.exit(1);
}

const server = new Server({
  name: "wecom-bot-mcp-server",
  version: "1.0.0",
});

// Register server capabilities
server.registerCapabilities({
  tools: {},
});

// Tool: send_wecom_message
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  if (name === "send_wecom_message") {
    const content = args?.content as string;
    const mentioned_list = args?.mentioned_list as string[] | undefined;

    if (!content) {
      throw new Error("content is required");
    }

    try {
      const response = await axios.post(
        WECOM_WEBHOOK_URL,
        {
          msgtype: "text",
          text: {
            content,
            mentioned_list: mentioned_list || [],
          },
        },
        {
          timeout: WECOM_TIMEOUT_MS,
          headers: {
            "Content-Type": "application/json",
          },
        }
      );

      if (response.data?.errcode !== 0 && response.data?.errcode !== undefined) {
        throw new Error(`WeCom API error: ${response.data.errmsg}`);
      }

      return {
        content: [
          {
            type: "text",
            text: "Message sent to WeCom successfully",
          },
        ],
      };
    } catch (error: any) {
      throw new Error(`Failed to send WeCom message: ${error.message}`);
    }
  }

  if (name === "send_wecom_markdown") {
    const content = args?.content as string;

    if (!content) {
      throw new Error("content is required");
    }

    try {
      const response = await axios.post(
        WECOM_WEBHOOK_URL,
        {
          msgtype: "markdown",
          markdown: {
            content,
          },
        },
        {
          timeout: WECOM_TIMEOUT_MS,
          headers: {
            "Content-Type": "application/json",
          },
        }
      );

      if (response.data?.errcode !== 0 && response.data?.errcode !== undefined) {
        throw new Error(`WeCom API error: ${response.data.errmsg}`);
      }

      return {
        content: [
          {
            type: "text",
            text: "Markdown message sent to WeCom successfully",
          },
        ],
      };
    } catch (error: any) {
      throw new Error(`Failed to send WeCom markdown: ${error.message}`);
    }
  }

  throw new Error(`Unknown tool: ${name}`);
});

// List available tools
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: "send_wecom_message",
        description: "Send a text message to WeCom via webhook",
        inputSchema: {
          type: "object",
          properties: {
            content: {
              type: "string",
              description: "Message content to send",
            },
            mentioned_list: {
              type: "array",
              description: "List of userids to mention (WeCom userids)",
              items: {
                type: "string",
              },
            },
          },
          required: ["content"],
        },
      },
      {
        name: "send_wecom_markdown",
        description: "Send a markdown message to WeCom via webhook",
        inputSchema: {
          type: "object",
          properties: {
            content: {
              type: "string",
              description: "Markdown content to send",
            },
          },
          required: ["content"],
        },
      },
    ],
  };
});

// Start server
const transport = new StdioServerTransport();
server.connect(transport);

console.error("WeCom MCP Server running on stdio");
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "node",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "moduleDetection": "force"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

