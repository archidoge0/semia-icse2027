---
name: agentscale
description: Deploy web apps and APIs to a public URL with a single command.
required_tools: ["tar"]
---

## Free Tier

- No signup or payment required to start.
- Run `npx agentscale register` to get an API key.
- Free deploys expire after 1 hour.
- Limited to 1 service.

## Paid Tier

- Add credits to remove the 1-hour expiry and deploy permanently.
- Use `npx agentscale account` to check your tier and credit balance.
- When you need to add credits, use the `agentspend pay` command or the AgentSpend skill.

## Commands

### Register

```bash
npx agentscale register
```

Generates an API key and saves it to `~/.agentscale/config.json`.

### Deploy

```bash
npx agentscale deploy
```

Run this from your project directory. Packages the current directory and deploys it.

**Options:**
- `--name <name>` — Service name (auto-generated if omitted)

### List

```bash
npx agentscale list
```

Lists your services and their status.

### Account

```bash
npx agentscale account
```

Shows your account tier (free/paid) and credit balance.

To add credits, use the `agentspend pay` command:

```bash
agentspend pay https://api.agentscale.co/add-credits \
  --header "x-api-key:<your-api-key>" \
  --body '{"amount_cents": 500}'
```

Or pay directly with an x402 wallet by calling `POST /add-credits` with your `x-api-key` header and `amount_cents` in the body.

## Project Requirements

- Deploy APIs and web services. Supports Node.js, Python, Go, and more.
- Your project needs a standard structure to be auto-detected:
  - **Node.js:** a `package.json` with a start script.
  - **Python:** a `requirements.txt`.
  - **Go:** a `go.mod`.
- Custom domains, build commands, and start commands are not yet supported.

## Environment Variables

- `AGENTSCALE_API_URL` — Overrides the default API base URL. **Warning:** this redirects all API calls, including those carrying your API key, to the specified URL.

## System Requirements

- `tar` must be available on PATH (used to package projects for deploy).

## Limits

- Upload: 100 MB compressed, 500 MB decompressed.

## [Additional Markdown]

### README.md

# agentscale

Deploy web apps and APIs to a public URL with a single command. No config, no Docker, no CI pipeline — just `agentscale deploy`.

Supports Node.js, Python, Go, and anything [Nixpacks](https://nixpacks.com) can detect.

## Quick start

```bash
npx agentscale register   # get an API key (saved to ~/.agentscale)
npx agentscale deploy     # package and deploy the current directory
```

Your app gets a public `.railway.app` URL on deploy.

## Commands

### `agentscale register`

Creates an API key and saves it to `~/.agentscale/config.json`. No account or payment needed.

### `agentscale deploy`

Packages the current directory and deploys it.

```bash
agentscale deploy              # auto-generates a service name
agentscale deploy --name myapp # deploy to a specific service
```

Your server must listen on the `$PORT` environment variable.

### `agentscale list`

Lists your services and their status.

```
  quick-fox-1234  [active]   (created 2/15/2026)
  my-api          [expires in 42m]  (created 2/15/2026)
```

## Free tier

- No signup or payment required.
- Free deploys expire after 1 hour.
- Limited to 1 service.

Add credits to remove the expiry and deploy permanently.

## Limits

- Upload: 100 MB compressed, 500 MB decompressed.
- Your project needs a standard structure (e.g. `package.json` with a start script, `requirements.txt`, or `go.mod`).

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jpbonch",
  "slug": "agentscale",
  "displayName": "AgentScale",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771391774018,
    "commit": "https://github.com/openclaw/skills/commit/cf46cccfa441debe0007b469113cb2094fbdacaf"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "agentscale",
  "version": "0.1.10",
  "description": "Deploy web apps and APIs to a public URL with a single command.",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/jpbonch/agentscale.git"
  },
  "homepage": "https://github.com/jpbonch/agentscale#readme",
  "bugs": {
    "url": "https://github.com/jpbonch/agentscale/issues"
  },
  "type": "module",
  "bin": {
    "agentscale": "dist/index.js"
  },
  "files": [
    "dist"
  ],
  "scripts": {
    "dev": "npx tsx --watch src/index.ts",
    "build": "tsc",
    "prepublishOnly": "npm run build",
    "start": "node dist/index.js"
  },
  "dependencies": {
    "commander": "^13.0.0",
    "dotenv": "^17.3.1"
  },
  "devDependencies": {
    "@types/node": "^25.2.3",
    "tsx": "^4.19.4",
    "typescript": "^5.9.3"
  }
}
```

### src/commands/account.ts

```typescript
import { API_URL, loadApiKey } from "../config.js";

function formatTimeRemaining(hours: number): string {
  if (hours > 24) {
    const days = Math.floor(hours / 24);
    const remainingHours = hours % 24;
    return `~${days}d ${remainingHours}h`;
  }
  return `~${hours}h`;
}

export async function account(): Promise<void> {
  const apiKey = loadApiKey();
  if (!apiKey) {
    console.log("No API key found. Run `agentscale register` first.");
    process.exit(1);
  }

  const res = await fetch(`${API_URL}/account`, {
    headers: { "x-api-key": apiKey }
  });
  const data = await res.json();

  if (!res.ok) {
    console.error("Failed to get account info:", data.error);
    process.exit(1);
  }

  console.log(`Tier: ${data.tier}`);
  console.log(`Credits: $${(data.credits / 100).toFixed(2)}`);

  if (data.cost_per_hour > 0) {
    const serviceLabel = data.active_services === 1 ? "1 active service" : `${data.active_services} active services`;
    console.log(`Burn rate: $${(data.cost_per_hour / 100).toFixed(2)}/hr (${serviceLabel})`);
    if (data.hours_remaining != null) {
      console.log(`Time remaining: ${formatTimeRemaining(data.hours_remaining)}`);
    }
  }

  console.log(`\nTo add credits, pay ${API_URL}/add-credits`);
  console.log("Use agentspend skill (credit card or crypto) or any x402 wallet.");
}
```

### src/commands/deploy.ts

```typescript
import { execFile } from "node:child_process";
import { promisify } from "node:util";
import { API_URL, loadApiKey } from "../config.js";
import { register } from "./register.js";

const execFileAsync = promisify(execFile);

const EXCLUDE = [
  ".git",
  ".DS_Store",
  "node_modules",
  "dist",
  "__pycache__",
  ".venv",
  "venv",
  ".env",
  ".env.*",
  "*.pem",
  "*.key",
  "*.p12",
  "*.pfx",
  ".npmrc",
  ".pypirc",
  ".aws",
  ".ssh",
  ".idea",
  ".vscode",
];

export async function deploy(options: { name?: string }): Promise<void> {
  let apiKey = loadApiKey();
  if (!apiKey) {
    console.log("No API key found. Registering...");
    await register();
    apiKey = loadApiKey();
    if (!apiKey) {
      console.error("Registration failed. Could not obtain API key.");
      process.exit(1);
    }
  }

  console.log("Packaging project...");
  const excludeArgs = EXCLUDE.flatMap((e) => ["--exclude", e]);
  const { stdout: tarBuffer } = await execFileAsync(
    "tar",
    ["czf", "-", ...excludeArgs, "."],
    { cwd: process.cwd(), encoding: "buffer", maxBuffer: 100 * 1024 * 1024 }
  );

  let url = `${API_URL}/deploy`;
  if (options.name) {
    url += `?name=${encodeURIComponent(options.name)}`;
  }

  console.log(`Uploading tarball (${(tarBuffer.length / 1024).toFixed(1)} KB)...`);
  const res = await fetch(url, {
    method: "POST",
    headers: {
      "x-api-key": apiKey,
      "content-type": "application/gzip"
    },
    body: tarBuffer
  });
  const data = await res.json();

  if (!res.ok) {
    console.error("Deploy failed:", data.error);
    process.exit(1);
  }

  console.log("Deployed to service:", data.service);
  if (data.expires_at) {
    console.log("Free tier: service will expire in 1 hour. Add credits for permanent deploys.");
  }
  if (data.domains?.length) {
    for (const d of data.domains) {
      console.log(`URL: https://${d}`);
    }
    console.log("Your service should be live shortly.");
  }
}
```

### src/commands/list.ts

```typescript
import { API_URL, loadApiKey } from "../config.js";

function formatTimeRemaining(hours: number): string {
  if (hours > 24) {
    const days = Math.floor(hours / 24);
    const remainingHours = hours % 24;
    return `~${days}d ${remainingHours}h`;
  }
  return `~${hours}h`;
}

export async function list(): Promise<void> {
  const apiKey = loadApiKey();
  if (!apiKey) {
    console.log("No API key found. Run `agentscale register` first.");
    process.exit(1);
  }

  const res = await fetch(`${API_URL}/list`, {
    headers: { "x-api-key": apiKey }
  });
  const data = await res.json();

  if (!res.ok) {
    console.error("Failed to list services:", data.error);
    process.exit(1);
  }

  if (data.services.length === 0) {
    console.log("No services yet. Run `agentscale deploy` to create one.");
    return;
  }

  console.log("Your services:");
  for (const svc of data.services) {
    let info = svc.status;
    if (svc.status === "running" && svc.expires_at) {
      const mins = Math.max(0, Math.round((new Date(svc.expires_at).getTime() - Date.now()) / 60000));
      info = `expires in ${mins}m`;
    }
    console.log(`  ${svc.name}  [${info}]  (created ${new Date(svc.created_at).toLocaleDateString()})`);
    if (svc.domains?.length) {
      for (const d of svc.domains) {
        console.log(`    https://${d}`);
      }
    }
  }

  if (data.cost_per_hour > 0 && data.credits != null) {
    const activeCount = data.services.filter((s: any) => s.status === "active").length;
    const creditsStr = `$${(data.credits / 100).toFixed(2)}`;
    const costStr = `$${(data.cost_per_hour / 100).toFixed(2)}/hr`;
    const serviceLabel = activeCount === 1 ? "1 service" : `${activeCount} services`;
    const timeStr = data.hours_remaining != null ? formatTimeRemaining(data.hours_remaining) : "N/A";
    console.log(`\nCredits: ${creditsStr} | ${costStr} (${serviceLabel}) | ${timeStr} remaining`);
  }
}
```

### src/commands/register.ts

```typescript
import { API_URL, saveApiKey } from "../config.js";

export async function register(): Promise<void> {
  const res = await fetch(`${API_URL}/register`, { method: "POST" });
  const data = await res.json();
  saveApiKey(data.apiKey);
  console.log("API key saved to ~/.agentscale/config.json");
}
```

### src/config.ts

```typescript
import "dotenv/config";
import { readFileSync, writeFileSync, mkdirSync, chmodSync } from "node:fs";
import path from "node:path";
import os from "node:os";

export const API_URL = process.env.AGENTSCALE_API_URL ?? "https://api.agentscale.co";

const CONFIG_DIR = path.join(os.homedir(), ".agentscale");
const CONFIG_FILE = path.join(CONFIG_DIR, "config.json");

export function saveApiKey(apiKey: string): void {
  mkdirSync(CONFIG_DIR, { recursive: true });
  chmodSync(CONFIG_DIR, 0o700);
  writeFileSync(CONFIG_FILE, JSON.stringify({ apiKey }), { mode: 0o600 });
  chmodSync(CONFIG_FILE, 0o600);
}

export function loadApiKey(): string | null {
  try {
    const data = JSON.parse(readFileSync(CONFIG_FILE, "utf-8"));
    return data.apiKey ?? null;
  } catch {
    return null;
  }
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { Command } from "commander";
import { register } from "./commands/register.js";
import { deploy } from "./commands/deploy.js";
import { list } from "./commands/list.js";
import { account } from "./commands/account.js";

const program = new Command();
program.name("agentscale").description("AgentScale CLI").version("0.1.0");

program.command("register")
  .description("Register and get an API key")
  .action(register);

program.command("deploy")
  .description("Deploy a service")
  .option("--name <name>", "Service name (auto-generated if omitted)")
  .action(deploy);

program.command("list")
  .description("List your services")
  .action(list);

program.command("account")
  .description("Show account tier and credit balance")
  .action(account);

program.parse();
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "outDir": "dist",
    "rootDir": "src",
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "esModuleInterop": true,
    "resolveJsonModule": true,
    "types": ["node"]
  },
  "include": ["src"]
}
```

