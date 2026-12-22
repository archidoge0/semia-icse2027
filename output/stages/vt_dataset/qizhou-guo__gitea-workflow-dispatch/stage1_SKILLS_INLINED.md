---
name: gitea-workflow-dispatch
description: Trigger Gitea/Forgejo workflow_dispatch via API.
metadata:
  openclaw:
    emoji: "🚀"
    requires:
      bins: ["node"]
      env: ["GITEA_URL", "GITEA_TOKEN"]
    primaryEnv: "GITEA_TOKEN"
---

# Gitea Workflow Dispatch

Trigger Gitea/Forgejo workflow_dispatch via API.

## Environment Variables

- `GITEA_URL` - Gitea API URL (e.g., `http://8.137.50.76:10000`)
- `GITEA_TOKEN` - Gitea API token

## Usage

```bash
node -e "
const dispatch = require('~/.openclaw/skills/gitea-workflow-dispatch/index.js');
dispatch({
  owner: 'gg',
  repo: 'web3-mini-game',
  workflow: 'deploy-vercel.yml',
  ref: 'master'
}).then(r => console.log(r.status, r.ok)).catch(console.error);
"
```

## Inputs

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| owner | string | ✅ | Repository owner |
| repo | string | ✅ | Repository name |
| workflow | string | ✅ | Workflow file name |
| ref | string | ❌ | Git ref (default: master) |
| inputs | object | ❌ | Workflow inputs |
| dryRun | boolean | ❌ | Test without sending |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qizhou-guo",
  "slug": "gitea-workflow-dispatch",
  "displayName": "Gitea Workflow Dispatch",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771978585799,
    "commit": "https://github.com/openclaw/skills/commit/5d4237d5d940dc991b6acbb240a3f5a5540cc89e"
  },
  "history": []
}
```

### index.js

```javascript
const { spawn } = require("node:child_process");

function mustGetEnv(name) {
  const v = process.env[name];
  if (!v) throw new Error(`Missing env ${name}`);
  return v;
}

module.exports = async function (input) {
  const GITEA_URL = mustGetEnv("GITEA_URL").replace(/\/+$/, "");
  const GITEA_TOKEN = mustGetEnv("GITEA_TOKEN");

  const owner = String(input.owner);
  const repo = String(input.repo);
  const workflow = String(input.workflow);
  const ref = String(input.ref || "master");
  const inputsObj = input.inputs && typeof input.inputs === "object" ? input.inputs : {};
  const dryRun = Boolean(input.dryRun);

  const url = `${GITEA_URL}/api/v1/repos/${encodeURIComponent(owner)}/${encodeURIComponent(repo)}` +
              `/actions/workflows/${encodeURIComponent(workflow)}/dispatches`;

  const body = JSON.stringify({
    ref,
    inputs: { ...inputsObj, ref: inputsObj.ref ?? ref }
  });

  const req = {
    method: "POST",
    url,
    body: JSON.parse(body)
  };

  if (dryRun) {
    return { ok: true, status: 0, response: null, request: req };
  }

  const args = [
    "-sS",
    "-o", "-",
    "-w", "\n%{http_code}",
    "-X", "POST",
    "-H", `Authorization: token ${GITEA_TOKEN}`,
    "-H", "Content-Type: application/json",
    url,
    "-d", body
  ];

  return await new Promise((resolve, reject) => {
    const p = spawn("curl", args, { env: process.env });

    let out = "";
    let err = "";

    p.stdout.on("data", (d) => (out += d.toString("utf-8")));
    p.stderr.on("data", (d) => (err += d.toString("utf-8")));

    p.on("error", reject);
    p.on("close", (code) => {
      if (code !== 0) return reject(new Error(`curl exit ${code}\n${err}`));

      const idx = out.lastIndexOf("\n");
      const resp = idx >= 0 ? out.slice(0, idx).trim() : out.trim();
      const statusStr = idx >= 0 ? out.slice(idx + 1).trim() : "0";
      const status = Number(statusStr) || 0;

      const ok = status >= 200 && status < 300;
      if (!ok) {
        return reject(new Error(`Dispatch failed: HTTP ${status}\n${resp}\n${err}`));
      }

      resolve({ ok, status, response: resp || null, request: req });
    });
  });
};
```

### skill.json

```json
{
  "name": "gitea.workflow_dispatch",
  "slug": "gitea-workflow-dispatch",
  "version": "0.1.0",
  "description": "Trigger a Gitea/Forgejo Actions workflow_dispatch via API.",
  "entry": "index.js",
  "inputs": {
    "type": "object",
    "properties": {
      "owner": { "type": "string" },
      "repo": { "type": "string" },
      "workflow": { "type": "string" },
      "ref": { "type": "string", "default": "master" },
      "inputs": { "type": "object", "default": {} },
      "dryRun": { "type": "boolean", "default": false }
    },
    "required": ["owner", "repo", "workflow"]
  },
  "outputs": {
    "type": "object",
    "properties": {
      "ok": { "type": "boolean" },
      "status": { "type": "integer" },
      "response": { "type": ["string", "null"] },
      "request": { "type": "object" }
    },
    "required": ["ok", "status", "request"]
  }
}
```

