---
name: comfyui-runner
description: Start/stop/status for a ComfyUI instance.
metadata: {"clawdbot":{"emoji":"🧩","requires":{"bins":["node","curl"]},"entry":"bin/cli.js"}}
---

# comfyui-runner

## Purpose
Start, stop, and check the status of a local ComfyUI instance.

## Configuration
- `COMFYUI_HOST`: Host/IP of the ComfyUI server (default `192.168.179.111`).
- `COMFYUI_PORT`: Port of the ComfyUI server (default `28188`).
- `COMFYUI_USER`: Optional username for basic auth.
- `COMFYUI_PASS`: Optional password for basic auth.

These can be set via environment variables or a `.env` file in the skill directory.

## Usage
```json
{
  "action": "run" | "stop" | "status"
}
```

- `run`: Starts the ComfyUI server if not already running.
- `stop`: Stops the ComfyUI server.
- `status`: Returns whether the server is reachable.

## Example
```json
{"action": "status"}
```

## Notes
This skill assumes the ComfyUI binary is available in the system PATH or in the same directory as the skill. It uses `curl` to ping the `/health` endpoint.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xtopher86",
  "slug": "comfyui-runner",
  "displayName": "comfyui-runner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769419595835,
    "commit": "https://github.com/clawdbot/skills/commit/adcf227b43316e04587463362eddf06e1a28a4ba"
  },
  "history": []
}
```

### bin/cli.js

```javascript
#!/usr/bin/env node
import process from "node:process";

function getEnv(k, d) { return process.env[k] || d; }

const host = getEnv("COMFYUI_HOST", "192.168.179.111");
const port = getEnv("COMFYUI_PORT", "28188");

async function readAllStdin() {
  const chunks = [];
  for await (const c of process.stdin) chunks.push(c);
  return Buffer.concat(chunks).toString("utf8");
}

async function main() {
  const arg = (process.argv[2] || "").trim();
  let input = null;

  if (arg) {
    try { input = JSON.parse(arg); } catch { input = { action: arg }; }
  } else {
    const s = (await readAllStdin()).trim();
    if (s) {
      try { input = JSON.parse(s); } catch { input = { action: s }; }
    }
  }

  input = input || { action: "status" };
  const action = String(input.action || "status").toLowerCase();

  if (action !== "status") {
    process.stdout.write(JSON.stringify({ ok: false, error: "only_status_supported_in_container" }) + "\n");
    return;
  }

  const url = "http://" + host + ":" + port + "/health";
  try {
    const res = await fetch(url, { method: "GET" });
    process.stdout.write(JSON.stringify({ ok: res.ok, status: res.status, host, port }) + "\n");
  } catch (e) {
    process.stdout.write(JSON.stringify({ ok: false, error: "unreachable", detail: String(e), host, port }) + "\n");
  }
}

main().catch(e => {
  process.stdout.write(JSON.stringify({ ok: false, error: String(e) }) + "\n");
  process.exit(1);
});
```

### package.json

```json
{
  "name": "@workspace/comfyui-runner",
  "version": "0.0.1",
  "private": true,
  "type": "module",
  "bin": {
    "comfyui-runner": "bin/cli.js"
  }
}
```

### skill.json

```json
{
  "name": "comfyui-runner",
  "kind": "cli",
  "bin": "comfyui-runner",
  "workdir": "/home/node/clawd/skills/comfyui-runner"
}
```

