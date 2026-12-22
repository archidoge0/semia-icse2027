---
name: js-eyes
description: Browser automation for AI agents — control tabs, extract content, execute scripts and manage cookies via WebSocket.
version: 1.4.1
metadata:
  openclaw:
    emoji: "\U0001F441"
    homepage: https://github.com/imjszhang/js-eyes
    os:
      - windows
      - macos
      - linux
    requires:
      bins:
        - node
    install:
      - kind: node
        package: ws
        bins: []
---

# JS Eyes

Browser extension + WebSocket server that gives AI agents full browser automation capabilities.

## What it does

JS Eyes connects a browser extension (Chrome / Edge / Firefox) to an AI agent framework via WebSocket, enabling the agent to:

- List and manage browser tabs
- Open URLs and navigate pages
- Extract full HTML content from any tab
- Execute arbitrary JavaScript in page context
- Read cookies for any domain
- Monitor connected browser clients

## Architecture

```
Browser Extension  <── WebSocket ──>  JS-Eyes Server  <── WebSocket ──>  AI Agent (OpenClaw)
 (Chrome/Edge/FF)                     (Node.js)                         (Plugin: index.mjs)
```

The browser extension runs in the user's browser and maintains a persistent WebSocket connection to the JS-Eyes server. The OpenClaw plugin connects to the same server and exposes 7 AI tools + a background service + CLI commands.

## Provided AI Tools

| Tool | Description |
|------|-------------|
| `js_eyes_get_tabs` | List all open browser tabs with ID, URL, title |
| `js_eyes_list_clients` | List connected browser extension clients |
| `js_eyes_open_url` | Open a URL in new or existing tab |
| `js_eyes_close_tab` | Close a tab by ID |
| `js_eyes_get_html` | Get full HTML content of a tab |
| `js_eyes_execute_script` | Run JavaScript in a tab and return result |
| `js_eyes_get_cookies` | Get all cookies for a tab's domain |

## CLI Commands

```
openclaw js-eyes status          # Server connection status
openclaw js-eyes tabs            # List all browser tabs
openclaw js-eyes server start    # Start the built-in server
openclaw js-eyes server stop     # Stop the built-in server
```

## Plugin Files

This skill bundle contains the OpenClaw plugin source — these are the files OpenClaw needs to load and run the plugin:

| File | Role |
|------|------|
| `openclaw.plugin.json` | Plugin manifest — ID, description, config schema (JSON Schema) and UI hints for settings |
| `package.json` | Node.js package descriptor — declares ESM module type and the plugin entry point |
| `index.mjs` | Plugin logic — registers 7 AI tools, 1 background service (WebSocket server) and CLI commands with OpenClaw |

> `index.mjs` imports the WebSocket server and client SDK from the parent repository (`../server/` and `../clients/`), so the full [js-eyes repo](https://github.com/imjszhang/js-eyes) must be cloned for the plugin to work. This directory alone is not self-contained.

## Prerequisites

- **Node.js** >= 14
- **Git**
- **A supported browser**: Chrome 88+ / Edge 88+ / Firefox 58+

## Setup

### Step 1: Install the browser extension

Download the latest version from [GitHub Releases](https://github.com/imjszhang/js-eyes/releases/latest):

- **Chrome/Edge**: download `js-eyes-chrome-vX.Y.Z.zip`, open `chrome://extensions/` (or `edge://extensions/`), enable Developer mode, click "Load unpacked" and select the extracted folder
- **Firefox**: download `js-eyes-firefox-vX.Y.Z.xpi`, drag and drop into the browser window

### Step 2: Clone and install

```bash
git clone https://github.com/imjszhang/js-eyes.git
cd js-eyes
npm install
```

### Step 3: Register the plugin in OpenClaw

Edit your OpenClaw config file (`~/.openclaw/openclaw.json`) and add the plugin:

```json
{
  "plugins": {
    "load": {
      "paths": ["~/projects/js-eyes/openclaw-plugin"]
    },
    "entries": {
      "js-eyes": {
        "enabled": true,
        "config": {
          "serverPort": 18080,
          "autoStartServer": true
        }
      }
    }
  }
}
```

> Replace `~/projects/js-eyes/openclaw-plugin` with the actual absolute path to the `openclaw-plugin` directory inside the cloned repository.

### Step 4: Connect the browser extension

1. Start OpenClaw — the built-in WebSocket server launches automatically on port 18080
2. Click the JS Eyes extension icon in the browser toolbar
3. Enter `http://localhost:18080` as the server address
4. Click "Connect" — the status should turn green ("Connected")

### Step 5: Verify

Run the following CLI command to confirm everything is working:

```bash
openclaw js-eyes status
```

Expected output:

```
=== JS-Eyes Server Status ===
  Uptime: ...s
  Browser extensions: 1
  Automation clients: ...
```

You can also ask the AI agent to list your browser tabs — it should invoke `js_eyes_get_tabs` and return the tab list.

## Plugin Configuration

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `serverHost` | string | `"localhost"` | Server listen address |
| `serverPort` | number | `18080` | Server port (must match extension config) |
| `autoStartServer` | boolean | `true` | Auto-start server when plugin loads |
| `requestTimeout` | number | `60` | Per-request timeout in seconds |

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| Extension shows "Disconnected" | Server not running | Check `openclaw js-eyes status`; ensure `autoStartServer` is `true` |
| `js_eyes_get_tabs` returns empty | No extension connected | Click extension icon, verify address is correct, click Connect |
| `Cannot find module 'ws'` | Dependencies not installed | Run `npm install` in the cloned `js-eyes` directory |
| Tools not appearing in OpenClaw | Plugin path wrong or not enabled | Double-check the path in `plugins.load.paths` points to the `openclaw-plugin` folder |

## Links

- Source: <https://github.com/imjszhang/js-eyes>
- Releases: <https://github.com/imjszhang/js-eyes/releases>
- Author: [@imjszhang](https://x.com/imjszhang)
- License: MIT

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "imjszhang",
  "slug": "js-eyes",
  "displayName": "JS Eyes",
  "latest": {
    "version": "1.4.2",
    "publishedAt": 1772018515835,
    "commit": "https://github.com/openclaw/skills/commit/bda67da347ad5a0c949761438ac49d37c05441f8"
  },
  "history": []
}
```

### index.mjs

```
import { createRequire } from "node:module";

/**
 * Patch child_process.spawn / execFile to default windowsHide: true on Windows.
 *
 * OpenClaw's runCommandWithTimeout (src/process/exec.ts) spawns git, npm, etc.
 * without windowsHide, causing visible CMD windows on every call.
 */
function patchWindowsHide() {
  if (process.platform !== "win32") return;
  try {
    const require = createRequire(import.meta.url);
    const cp = require("node:child_process");

    const _spawn = cp.spawn;
    cp.spawn = function patchedSpawn(cmd, args, opts) {
      if (args && typeof args === "object" && !Array.isArray(args)) {
        if (args.windowsHide === undefined) args.windowsHide = true;
        return _spawn.call(this, cmd, args);
      }
      if (!opts || typeof opts !== "object") opts = {};
      if (opts.windowsHide === undefined) opts.windowsHide = true;
      return _spawn.call(this, cmd, args, opts);
    };

    const _execFile = cp.execFile;
    cp.execFile = function patchedExecFile(file, args, opts, cb) {
      if (typeof args === "function") return _execFile.call(this, file, args);
      if (typeof opts === "function") {
        if (Array.isArray(args)) return _execFile.call(this, file, args, opts);
        if (args && typeof args === "object") {
          if (args.windowsHide === undefined) args.windowsHide = true;
        }
        return _execFile.call(this, file, args, opts);
      }
      if (opts && typeof opts === "object") {
        if (opts.windowsHide === undefined) opts.windowsHide = true;
      }
      return _execFile.call(this, file, args, opts, cb);
    };
  } catch {
    // Best-effort; swallow silently.
  }
}

patchWindowsHide();

const require = createRequire(import.meta.url);
const { BrowserAutomation } = require("../clients/js-eyes-client.js");
const { createServer } = require("../server/index.js");

export default function register(api) {
  const pluginCfg = api.pluginConfig ?? {};

  const serverHost = pluginCfg.serverHost || "localhost";
  const serverPort = pluginCfg.serverPort || 18080;
  const autoStart = pluginCfg.autoStartServer ?? true;
  const requestTimeout = pluginCfg.requestTimeout || 60;

  let bot = null;
  let server = null;

  function ensureBot() {
    if (!bot) {
      bot = new BrowserAutomation(`ws://${serverHost}:${serverPort}`, {
        defaultTimeout: requestTimeout,
        logger: {
          info: (msg) => api.logger.info(msg),
          warn: (msg) => api.logger.warn(msg),
          error: (msg) => api.logger.error(msg),
        },
      });
    }
    return bot;
  }

  function textResult(text) {
    return { content: [{ type: "text", text }] };
  }

  // ---------------------------------------------------------------------------
  // Service: js-eyes-server
  // ---------------------------------------------------------------------------

  api.registerService({
    id: "js-eyes-server",
    async start(ctx) {
      if (!autoStart) {
        ctx.logger.info("[js-eyes] autoStartServer=false, skipping server start");
        return;
      }
      try {
        server = createServer({
          port: serverPort,
          host: serverHost,
          logger: {
            info: (msg) => ctx.logger.info(msg),
            warn: (msg) => ctx.logger.warn(msg),
            error: (msg) => ctx.logger.error(msg),
          },
        });
        await server.start();
        ctx.logger.info(`[js-eyes] Server started on ws://${serverHost}:${serverPort}`);
      } catch (err) {
        ctx.logger.error(`[js-eyes] Failed to start server: ${err.message}`);
        server = null;
      }
    },
    async stop(ctx) {
      if (bot) {
        try { bot.disconnect(); } catch {}
        bot = null;
      }
      if (server) {
        try { await server.stop(); } catch {}
        server = null;
      }
      ctx.logger.info("[js-eyes] Service stopped");
    },
  });

  // ---------------------------------------------------------------------------
  // Tool: js_eyes_get_tabs
  // ---------------------------------------------------------------------------

  api.registerTool(
    {
      name: "js_eyes_get_tabs",
      label: "JS Eyes: Get Tabs",
      description:
        "获取浏览器中所有已打开的标签页列表，包含每个标签页的 ID、URL、标题等信息。",
      parameters: {
        type: "object",
        properties: {
          target: {
            type: "string",
            description:
              "目标浏览器的 clientId 或名称（如 'firefox'、'chrome'）。省略则返回所有浏览器的标签页。",
          },
        },
      },
      async execute(_toolCallId, params) {
        const b = ensureBot();
        const result = await b.getTabs({ target: params.target });
        const lines = [];
        if (result.browsers && result.browsers.length > 0) {
          for (const browser of result.browsers) {
            lines.push(`## ${browser.browserName} (${browser.clientId})`);
            for (const tab of browser.tabs) {
              const active = tab.id === result.activeTabId ? " [ACTIVE]" : "";
              lines.push(`  - [${tab.id}] ${tab.title || "(untitled)"}${active}`);
              lines.push(`    ${tab.url}`);
            }
          }
        } else {
          lines.push("当前没有浏览器扩展连接。");
        }
        return textResult(lines.join("\n"));
      },
    },
    { optional: true },
  );

  // ---------------------------------------------------------------------------
  // Tool: js_eyes_list_clients
  // ---------------------------------------------------------------------------

  api.registerTool(
    {
      name: "js_eyes_list_clients",
      label: "JS Eyes: List Clients",
      description: "获取当前已连接到 JS-Eyes 服务器的浏览器扩展客户端列表。",
      parameters: { type: "object", properties: {} },
      async execute() {
        const b = ensureBot();
        const clients = await b.listClients();
        if (clients.length === 0) {
          return textResult("当前没有浏览器扩展连接到服务器。");
        }
        const lines = clients.map(
          (c) => `- ${c.browserName} (clientId: ${c.clientId}, tabs: ${c.tabCount})`,
        );
        return textResult(lines.join("\n"));
      },
    },
    { optional: true },
  );

  // ---------------------------------------------------------------------------
  // Tool: js_eyes_open_url
  // ---------------------------------------------------------------------------

  api.registerTool(
    {
      name: "js_eyes_open_url",
      label: "JS Eyes: Open URL",
      description:
        "在浏览器中打开指定 URL。可以打开新标签页，也可以在已有标签页中导航。返回标签页 ID。",
      parameters: {
        type: "object",
        properties: {
          url: { type: "string", description: "要打开的 URL" },
          tabId: {
            type: "number",
            description: "已有标签页 ID（传入则在该标签页导航，省略则新开标签页）",
          },
          windowId: {
            type: "number",
            description: "窗口 ID（新开标签页时可指定窗口）",
          },
          target: { type: "string", description: "目标浏览器 clientId 或名称" },
        },
        required: ["url"],
      },
      async execute(_toolCallId, params) {
        const b = ensureBot();
        const tabId = await b.openUrl(
          params.url,
          params.tabId ?? null,
          params.windowId ?? null,
          { target: params.target },
        );
        return textResult(`已打开 ${params.url}，标签页 ID: ${tabId}`);
      },
    },
    { optional: true },
  );

  // ---------------------------------------------------------------------------
  // Tool: js_eyes_close_tab
  // ---------------------------------------------------------------------------

  api.registerTool(
    {
      name: "js_eyes_close_tab",
      label: "JS Eyes: Close Tab",
      description: "关闭浏览器中指定 ID 的标签页。",
      parameters: {
        type: "object",
        properties: {
          tabId: { type: "number", description: "要关闭的标签页 ID" },
          target: { type: "string", description: "目标浏览器 clientId 或名称" },
        },
        required: ["tabId"],
      },
      async execute(_toolCallId, params) {
        const b = ensureBot();
        await b.closeTab(params.tabId, { target: params.target });
        return textResult(`已关闭标签页 ${params.tabId}`);
      },
    },
    { optional: true },
  );

  // ---------------------------------------------------------------------------
  // Tool: js_eyes_get_html
  // ---------------------------------------------------------------------------

  api.registerTool(
    {
      name: "js_eyes_get_html",
      label: "JS Eyes: Get HTML",
      description: "获取指定标签页的完整 HTML 内容。",
      parameters: {
        type: "object",
        properties: {
          tabId: { type: "number", description: "标签页 ID" },
          target: { type: "string", description: "目标浏览器 clientId 或名称" },
        },
        required: ["tabId"],
      },
      async execute(_toolCallId, params) {
        const b = ensureBot();
        const html = await b.getTabHtml(params.tabId, { target: params.target });
        return textResult(html);
      },
    },
    { optional: true },
  );

  // ---------------------------------------------------------------------------
  // Tool: js_eyes_execute_script
  // ---------------------------------------------------------------------------

  api.registerTool(
    {
      name: "js_eyes_execute_script",
      label: "JS Eyes: Execute Script",
      description:
        "在指定标签页中执行 JavaScript 代码并返回执行结果。可用于提取页面数据、操作 DOM 等。",
      parameters: {
        type: "object",
        properties: {
          tabId: { type: "number", description: "标签页 ID" },
          code: { type: "string", description: "要执行的 JavaScript 代码" },
          target: { type: "string", description: "目标浏览器 clientId 或名称" },
        },
        required: ["tabId", "code"],
      },
      async execute(_toolCallId, params) {
        const b = ensureBot();
        const result = await b.executeScript(params.tabId, params.code, {
          target: params.target,
        });
        const text =
          typeof result === "string" ? result : JSON.stringify(result, null, 2);
        return textResult(text);
      },
    },
    { optional: true },
  );

  // ---------------------------------------------------------------------------
  // Tool: js_eyes_get_cookies
  // ---------------------------------------------------------------------------

  api.registerTool(
    {
      name: "js_eyes_get_cookies",
      label: "JS Eyes: Get Cookies",
      description: "获取指定标签页对应域名的所有 Cookie。",
      parameters: {
        type: "object",
        properties: {
          tabId: { type: "number", description: "标签页 ID" },
          target: { type: "string", description: "目标浏览器 clientId 或名称" },
        },
        required: ["tabId"],
      },
      async execute(_toolCallId, params) {
        const b = ensureBot();
        const cookies = await b.getCookies(params.tabId, {
          target: params.target,
        });
        if (cookies.length === 0) {
          return textResult("该标签页没有 Cookie。");
        }
        return textResult(JSON.stringify(cookies, null, 2));
      },
    },
    { optional: true },
  );

  // ---------------------------------------------------------------------------
  // CLI: openclaw js-eyes {status|tabs|server}
  // ---------------------------------------------------------------------------

  api.registerCli(
    ({ program }) => {
      const jsEyes = program
        .command("js-eyes")
        .description("JS Eyes — 浏览器自动化工具");

      jsEyes
        .command("status")
        .description("查看 JS-Eyes 服务器连接状态")
        .action(async () => {
          try {
            const url = `http://${serverHost}:${serverPort}/api/browser/status`;
            const resp = await fetch(url);
            const data = await resp.json();
            const d = data.data;
            console.log("\n=== JS-Eyes Server Status ===");
            console.log(`  运行时间: ${d.uptime}s`);
            console.log(`  浏览器扩展: ${d.connections.extensions.length} 个`);
            for (const ext of d.connections.extensions) {
              console.log(`    - ${ext.browserName} (${ext.clientId}), ${ext.tabCount} 个标签页`);
            }
            console.log(`  自动化客户端: ${d.connections.automationClients} 个`);
            console.log(`  标签页总数: ${d.tabs}`);
            console.log(`  待处理请求: ${d.pendingRequests}\n`);
          } catch (err) {
            console.error(`无法连接到服务器 (${serverHost}:${serverPort}): ${err.message}`);
          }
        });

      jsEyes
        .command("tabs")
        .description("列出所有浏览器标签页")
        .action(async () => {
          try {
            const url = `http://${serverHost}:${serverPort}/api/browser/tabs`;
            const resp = await fetch(url);
            const data = await resp.json();
            if (!data.browsers || data.browsers.length === 0) {
              console.log("\n当前没有浏览器扩展连接。\n");
              return;
            }
            console.log("");
            for (const browser of data.browsers) {
              console.log(`=== ${browser.browserName} (${browser.clientId}) ===`);
              for (const tab of browser.tabs) {
                const active = tab.id === data.activeTabId ? " [ACTIVE]" : "";
                console.log(`  [${tab.id}] ${tab.title || "(untitled)"}${active}`);
                console.log(`       ${tab.url}`);
              }
            }
            console.log("");
          } catch (err) {
            console.error(`无法连接到服务器 (${serverHost}:${serverPort}): ${err.message}`);
          }
        });

      const serverCmd = jsEyes
        .command("server")
        .description("管理 JS-Eyes 内置服务器");

      serverCmd
        .command("start")
        .description("启动内置服务器")
        .action(async () => {
          if (server) {
            console.log("服务器已在运行中。");
            return;
          }
          try {
            server = createServer({
              port: serverPort,
              host: serverHost,
              logger: console,
            });
            await server.start();
            console.log(`服务器已启动: ws://${serverHost}:${serverPort}`);
          } catch (err) {
            console.error(`启动失败: ${err.message}`);
            server = null;
          }
        });

      serverCmd
        .command("stop")
        .description("停止内置服务器")
        .action(async () => {
          if (!server) {
            console.log("服务器未在运行。");
            return;
          }
          await server.stop();
          server = null;
          if (bot) {
            try { bot.disconnect(); } catch {}
            bot = null;
          }
          console.log("服务器已停止。");
        });
    },
    { commands: ["js-eyes"] },
  );
}
```

### openclaw.plugin.json

```json
{
  "id": "js-eyes",
  "name": "JS Eyes",
  "description": "浏览器自动化工具 — 通过 WebSocket 为 AI Agent 提供远程浏览器控制能力（标签页管理、内容获取、脚本执行等）",
  "version": "1.4.0",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "serverHost": {
        "type": "string",
        "default": "localhost",
        "description": "JS-Eyes 服务器监听地址"
      },
      "serverPort": {
        "type": "number",
        "default": 18080,
        "description": "JS-Eyes 服务器端口"
      },
      "autoStartServer": {
        "type": "boolean",
        "default": true,
        "description": "是否随插件加载自动启动内置服务器"
      },
      "requestTimeout": {
        "type": "number",
        "default": 60,
        "description": "浏览器操作请求超时（秒）"
      }
    }
  },
  "uiHints": {
    "serverHost": {
      "label": "服务器地址",
      "placeholder": "localhost",
      "help": "JS-Eyes WebSocket/HTTP 服务器的监听地址"
    },
    "serverPort": {
      "label": "服务器端口",
      "placeholder": "18080",
      "help": "JS-Eyes 服务器监听端口，需与浏览器扩展中配置的端口一致"
    },
    "autoStartServer": {
      "label": "自动启动服务器",
      "help": "启用后 OpenClaw 启动时自动拉起 JS-Eyes 内置服务器；禁用则需手动启动"
    },
    "requestTimeout": {
      "label": "请求超时（秒）",
      "help": "单次浏览器操作的最大等待时间",
      "advanced": true
    }
  }
}
```

### package.json

```json
{
  "name": "js-eyes",
  "version": "1.4.0",
  "description": "OpenClaw plugin for JS Eyes — browser automation via WebSocket",
  "type": "module",
  "main": "index.mjs",
  "license": "MIT",
  "openclaw": {
    "extensions": ["./index.mjs"]
  }
}
```

