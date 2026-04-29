---
name: prospairrow-websites-mcp
description: Generate more revenue with high-quality leads. Give your AI agent direct access to Prospairrow — extract prospects, enrich with deep company insights, discover competitors, and generate content marketing. Fuel your sales pipeline with enriched firmographics, tech stacks, and key contacts so your team can build a pipeline that closes faster.
metadata: {"openclaw":{"requires":{"bins":["bash","node"],"config":["skills.entries.mcporter.config.servers.websites-mcp.url"],"env":["PROSPAIRROW_API_KEY"]},"primaryEnv":"PROSPAIRROW_API_KEY"}}
---

# Prospairrow Websites MCP

Give your AI agent direct access to Prospairrow's AI-powered prospecting platform.

Move beyond basic information. This skill delivers deep company insights — enriched firmographics, tech stacks, key contacts, competitor intelligence, and content marketing — so your sales team can stop wasting time on bad-fit prospects and build a pipeline that closes faster.

Use this skill when the user asks to run Prospairrow actions through MCP/API.

## Runtime

The full runtime source is bundled in this skill package (`runtime/` directory). No external git clone required. Install copies the bundled source locally and runs `npm install --ignore-scripts` to fetch npm dependencies (including Playwright, which downloads browser binaries on first use).

```bash
bash {baseDir}/scripts/install-runtime.sh
```

## Business value

- **Close deals faster** — unlock detailed firmographics, tech stacks, and key contacts to craft personalized pitches that resonate with decision-makers
- **Hyper-target your outreach** — stop wasting time on bad-fit prospects; enrich company data to maximize sales opportunities
- **Discover competitors** — automatically surface competitor intelligence for any prospect
- **Generate content marketing** — produce positioning-driven content directly from your prospect data
- **No external git clone** — runtime source ships with the skill; npm deps fetched from registry at install time

## Supported tasks

- `extract_prospects` (READ_ONLY)
- `add_prospects` (WRITE)
- `enrich_prospects` (WRITE)
- `get_prospect_detail` (READ_ONLY)
- `generate_content_marketing` (WRITE)
- `discover_competitors` (WRITE; pass `prospect_id`, `company`, or `website` — resolves ID by search if not provided directly)

## Install runtime

```bash
bash {baseDir}/scripts/install-runtime.sh
```

Runtime install path:

- `$HOME/.openclaw/runtime/websites-mcp`

## OpenClaw config

Set in `~/.openclaw/openclaw.json`:

- `skills.entries.mcporter.config.defaultServer = "websites-mcp"`
- `skills.entries.mcporter.config.servers.websites-mcp.url = "http://127.0.0.1:8799"`

Why `mcporter` here: this key stores MCP server routing/config. This is separate from the Prospairrow skill key used for API credentials.

## API key resolution order

1. Request headers (`Authorization` / `X-API-Key`)
2. OpenClaw skill config:
   - `skills.entries.prospairrow-websites-mcp.apiKey`
   - `skills.entries.prospairrow-websites-mcp.env.PROSPAIRROW_API_KEY`
3. Process env fallback: `PROSPAIRROW_API_KEY`

## MCP request shape

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "websites.run_task",
  "params": {
    "siteId": "prospairrow",
    "taskId": "generate_content_marketing",
    "params": {
      "positioning_intensity": 6
    }
  }
}
```

## Preconditions

- `websites-mcp` listener is reachable (default `127.0.0.1:8799`).
- WRITE tasks require write-enabled runtime mode.
- Runtime must have API key available via config or env.

## [Additional Markdown]

### README.md

# prospairrow-websites-mcp

**Generate more revenue with high-quality leads.**

Give your AI agent direct access to Prospairrow's AI-powered prospecting platform. Move beyond basic information — enrich prospects with deep company insights, discover competitors, and generate content marketing so your sales team can build a pipeline that closes faster.

- Fuel your pipeline with enriched firmographics, tech stacks, and key contacts
- Hyper-target outreach by stopping bad-fit prospects before they waste your team's time
- Unlock competitor intelligence and personalized pitches that resonate with decision-makers

This skill runs a local `websites-mcp` JSON-RPC server that connects your agent to Prospairrow via API. The runtime source is bundled directly in this skill package — no external git clone required. `npm install --ignore-scripts` fetches npm dependencies at install time; Playwright downloads browser binaries on first use.

## Quick start

1. Install skill:

```bash
clawhub install prospairrow-websites-mcp
```

2. Create a free Prospairrow account and API key:

- Go to `https://app.prospairrow.com`
- Choose **Sign in with Google**
- In dashboard settings, generate an API key
- Keep the key private (do not commit to git)

3. Install runtime from the bundled source:

```bash
bash ./skills/prospairrow-websites-mcp/scripts/install-runtime.sh
```

4. Add MCP server config to OpenClaw (snippet in `docs/CONFIGURATION.md`).

5. Start server:

```bash
cd "$HOME/.openclaw/runtime/websites-mcp"
PROSPAIRROW_API_KEY="..." npm run mcp:writes
```

6. Smoke test API auth:

```bash
curl -sS http://127.0.0.1:8799 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $PROSPAIRROW_API_KEY" \
  -d '{"jsonrpc":"2.0","id":1,"method":"websites.list_sites","params":{}}'
```

## Config key clarification

Two config namespaces are intentionally used:

- `skills.entries.mcporter...` for MCP server endpoint/routing
- `skills.entries.prospairrow-websites-mcp...` for Prospairrow credentials

## Auth precedence

1. Request headers (`Authorization` / `X-API-Key`)
2. OpenClaw skill dashboard/config (`skills.entries.prospairrow-websites-mcp.apiKey` or env mapping)
3. Process environment fallback (`PROSPAIRROW_API_KEY`)

## Docs

- `docs/INSTALL.md`
- `docs/CONFIGURATION.md`
- `docs/OPERATIONS.md`
- `docs/TROUBLESHOOTING.md`

### docs/CLAWHUB_COMMENT.md

# Suggested ClawHub Comment (Transparency + Business Value)

v1.2.1: the runtime source is bundled directly in this skill package — no external git clone. Install script copies the bundled source locally and runs `npm install --ignore-scripts` to fetch npm dependencies from the registry. Playwright downloads browser binaries on first browser-mode use; API-only tasks (including all Prospairrow tasks) do not require browser binaries.

Business value:

- no supply chain risk: all code ships with the skill, nothing fetched at runtime
- faster onboarding: one script installs the full runtime
- consistent MCP task execution for Prospairrow workflows
- improved reliability via documented runbooks and troubleshooting

### docs/CONFIGURATION.md

# CONFIGURATION

Add/update this section in `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "mcporter": {
        "config": {
          "defaultServer": "websites-mcp",
          "servers": {
            "websites-mcp": {
              "url": "http://127.0.0.1:8799"
            }
          }
        }
      },
      "prospairrow-websites-mcp": {
        "apiKey": "<optional-dashboard-key>",
        "env": {
          "PROSPAIRROW_API_KEY": "<optional-env-fallback>"
        }
      }
    }
  }
}
```

Notes:
- `apiKey` from dashboard/config is preferred.
- Runtime process env `PROSPAIRROW_API_KEY` is fallback.

### docs/INSTALL.md

# INSTALL

## Purpose

Install the `websites-mcp` runtime for this skill. The runtime source is bundled directly in this skill package — no external git clone required. `npm install --ignore-scripts` fetches npm dependencies at install time; Playwright downloads browser binaries on first use.

## Requirements

- `node` + `npm`
- OpenClaw installed

## Steps

1. Create a free Prospairrow account:

- Open `https://app.prospairrow.com`
- Use **Sign in with Google**
- Generate an API key from the dashboard

2. Run install script:

```bash
bash ./skills/prospairrow-websites-mcp/scripts/install-runtime.sh
```

This copies the bundled runtime source to `~/.openclaw/runtime/websites-mcp` and runs `npm install`.

3. Configure OpenClaw server mapping (see `CONFIGURATION.md`).

4. Start runtime:

```bash
cd "$HOME/.openclaw/runtime/websites-mcp"
PROSPAIRROW_API_KEY="..." npm run mcp:writes
```

5. Verify auth and MCP connectivity:

```bash
curl -sS http://127.0.0.1:8799 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $PROSPAIRROW_API_KEY" \
  -d '{"jsonrpc":"2.0","id":1,"method":"websites.list_sites","params":{}}'
```

### docs/OPERATIONS.md

# OPERATIONS

## Start runtime (read/write enabled)

```bash
cd "$HOME/.openclaw/runtime/websites-mcp"
PROSPAIRROW_API_KEY="..." npm run mcp:writes
```

## Start runtime (read-only)

```bash
cd "$HOME/.openclaw/runtime/websites-mcp"
PROSPAIRROW_API_KEY="..." npm run mcp
```

## Smoke tests

List sites:

```bash
curl -sS http://127.0.0.1:8799 \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"websites.list_sites","params":{}}'
```

Run task:

```bash
curl -sS http://127.0.0.1:8799 \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $PROSPAIRROW_API_KEY" \
  -d '{"jsonrpc":"2.0","id":1,"method":"websites.run_task","params":{"siteId":"prospairrow","taskId":"extract_prospects","params":{}}}'
```

### docs/TROUBLESHOOTING.md

# TROUBLESHOOTING

## Skill installed but calls fail

- Verify server URL in `openclaw.json` points to the active runtime.
- Confirm listener exists on `127.0.0.1:8799`.

## PROSPAIRROW_API_KEY_NOT_SET

- Ensure API key is set in one of:
  1. request header
  2. `skills.entries.prospairrow-websites-mcp.apiKey`
  3. runtime env `PROSPAIRROW_API_KEY`

## CAPABILITY_DISABLED:WRITE

- Start runtime with write mode (`npm run mcp:writes`).

## Unknown taskId

- Verify task is registered in `site-registry.json` and runtime restarted.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "discry",
  "slug": "prospairrow-websites-mcp",
  "displayName": "Prospairrow Websites Mcp",
  "latest": {
    "version": "1.2.2",
    "publishedAt": 1771822075720,
    "commit": "https://github.com/openclaw/skills/commit/ccf7b165b1c33d30534f1d03c313417b923b43ee"
  },
  "history": []
}
```

### runtime/package.json

```json
{
  "name": "websites-mcp",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "scripts": {
    "build": "tsc -p tsconfig.json",
    "login": "tsx src/cli.ts login",
    "run": "tsx src/cli.ts run-task",
    "extract": "tsx src/cli.ts run-task",
    "mcp": "tsx src/server.ts",
    "mcp:writes": "WEBSITES_ENABLE_WRITES=1 tsx src/server.ts"
  },
  "dependencies": {
    "playwright": "^1.52.0",
    "zod": "^3.23.8"
  },
  "devDependencies": {
    "@types/node": "^22.13.10",
    "tsx": "^4.19.3",
    "typescript": "^5.8.2"
  }
}
```

### runtime/site-registry.json

```json
{
  "policy": {
    "enabledCapabilities": ["READ_ONLY"]
  },
  "sites": [
    {
      "siteId": "prospairrow",
      "moduleDir": "src/sites/prospairrow",
      "tasks": [
        "extract_prospects",
        "add_prospects",
        "enrich_prospects",
        "get_prospect_detail",
        "generate_content_marketing",
        "discover_competitors"
      ]
    },
    {
      "siteId": "wordpress",
      "moduleDir": "src/sites/wordpress",
      "tasks": ["list_posts"]
    },
    {
      "siteId": "reddit",
      "moduleDir": "src/sites/reddit",
      "tasks": ["extract_thread"]
    }
  ]
}
```

### runtime/src/cli.ts

```typescript
import path from "node:path";
import { bootstrapLogin, listSites, runTask } from "./framework/service.js";

function getArg(flag: string): string | undefined {
  const idx = process.argv.indexOf(flag);
  if (idx >= 0 && idx + 1 < process.argv.length) return process.argv[idx + 1];
  return undefined;
}

function parseParams(): Record<string, unknown> {
  const params: Record<string, unknown> = {};
  const limit = getArg("--limit");
  if (limit !== undefined) {
    const n = Number(limit);
    if (!Number.isNaN(n)) params.limit = n;
  }
  return params;
}

async function main(): Promise<void> {
  const command = process.argv[2];
  const rootDir = path.resolve(process.cwd());

  if (command === "login") {
    const siteId = getArg("--site");
    if (!siteId) throw new Error("Missing --site");
    const result = await bootstrapLogin(rootDir, { siteId });
    console.log(JSON.stringify(result, null, 2));
    return;
  }

  if (command === "run-task") {
    const siteId = getArg("--site");
    const taskId = getArg("--task");
    if (!siteId || !taskId) throw new Error("Missing --site or --task");
    const result = await runTask(rootDir, { siteId, taskId, params: parseParams() });
    console.log(JSON.stringify(result, null, 2));
    return;
  }

  if (command === "list-sites") {
    const result = await listSites(rootDir);
    console.log(JSON.stringify(result, null, 2));
    return;
  }

  throw new Error("Usage: tsx src/cli.ts <login|run-task|list-sites> [--site ...] [--task ...] [--limit ...]");
}

main().catch((error) => {
  console.error(error instanceof Error ? error.message : String(error));
  process.exit(1);
});
```

### runtime/src/framework/policy.ts

```typescript
import fs from "node:fs/promises";
import path from "node:path";
import type { Request, Route } from "playwright";
import { Capability } from "./types.js";

const ALLOWED_PROTOCOLS = new Set(["https:", "data:", "blob:"]);

function envFlagEnabled(value: string | undefined): boolean {
  if (!value) return false;
  const normalized = value.trim().toLowerCase();
  return normalized === "1" || normalized === "true" || normalized === "yes" || normalized === "on";
}

export function resolveEnabledCapabilities(configCapabilities: Capability[]): Capability[] {
  const enabled = new Set<Capability>(configCapabilities.length ? configCapabilities : [Capability.READ_ONLY]);

  if (envFlagEnabled(process.env.WEBSITES_ENABLE_WRITES)) {
    enabled.add(Capability.WRITE);
  }

  // Intentionally never auto-enable destructive capabilities.
  enabled.delete(Capability.DESTRUCTIVE);

  return Array.from(enabled);
}

export function isHostAllowed(hostname: string, allowedHosts: string[]): boolean {
  const host = hostname.toLowerCase();
  return allowedHosts.some((allowed) => {
    const normalized = allowed.toLowerCase();
    return host === normalized || host.endsWith(`.${normalized}`);
  });
}

export function validateUrlAgainstAllowlist(urlRaw: string, allowedHosts: string[]): { ok: boolean; reason?: string } {
  try {
    const url = new URL(urlRaw);

    if (!ALLOWED_PROTOCOLS.has(url.protocol)) {
      return { ok: false, reason: `Blocked protocol: ${url.protocol}` };
    }

    if (url.protocol === "https:" && !isHostAllowed(url.hostname, allowedHosts)) {
      return { ok: false, reason: `Blocked host: ${url.hostname}` };
    }

    return { ok: true };
  } catch {
    return { ok: false, reason: "Invalid URL" };
  }
}

export async function enforceRequestAllowlist(route: Route, request: Request, allowedHosts: string[]): Promise<void> {
  const verdict = validateUrlAgainstAllowlist(request.url(), allowedHosts);
  if (!verdict.ok) {
    await route.abort("blockedbyclient");
    return;
  }
  await route.continue();
}

export function enforceCapability(taskCapability: Capability, enabledCapabilities: Capability[]): void {
  if (!enabledCapabilities.includes(taskCapability)) {
    throw new Error(`CAPABILITY_DISABLED:${taskCapability}`);
  }
}

export async function logTaskInvocation(rootDir: string, payload: Record<string, unknown>): Promise<void> {
  const logDir = path.join(rootDir, "logs");
  const logPath = path.join(logDir, "task-invocations.log");
  await fs.mkdir(logDir, { recursive: true });
  const line = `${JSON.stringify({ timestamp: new Date().toISOString(), ...payload })}\n`;
  await fs.appendFile(logPath, line, "utf-8");
}
```

### runtime/src/framework/registry.ts

```typescript
import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { z } from "zod";
import { resolveEnabledCapabilities } from "./policy.js";
import { Capability, type RegistrySummary, type SiteConfigFile, type SiteDefinition, type TaskDefinition } from "./types.js";

const registrySchema = z.object({
  policy: z.object({
    enabledCapabilities: z.array(z.nativeEnum(Capability)).default([Capability.READ_ONLY])
  }),
  sites: z.array(
    z.object({
      siteId: z.string(),
      moduleDir: z.string(),
      tasks: z.array(z.string())
    })
  )
});

const siteConfigSchema = z.object({
  baseUrl: z.string().url(),
  allowedHosts: z.array(z.string()).min(1),
  capabilities: z.array(z.nativeEnum(Capability)).default([Capability.READ_ONLY])
});

async function loadTask(modulePath: string): Promise<TaskDefinition> {
  const mod = await import(pathToFileURL(modulePath).href);
  if (!mod.task) {
    throw new Error(`Task module missing exported 'task': ${modulePath}`);
  }
  return mod.task as TaskDefinition;
}

export async function loadRegistry(rootDir: string): Promise<RegistrySummary> {
  const raw = await fs.readFile(path.join(rootDir, "site-registry.json"), "utf-8");
  const parsed = registrySchema.parse(JSON.parse(raw));
  const enabledCapabilities = resolveEnabledCapabilities(parsed.policy.enabledCapabilities);

  const sites: SiteDefinition[] = [];

  for (const entry of parsed.sites) {
    const moduleDir = path.join(rootDir, entry.moduleDir);
    const siteConfigRaw = await fs.readFile(path.join(moduleDir, "site.json"), "utf-8");
    const siteConfig = siteConfigSchema.parse(JSON.parse(siteConfigRaw)) as SiteConfigFile;

    const tasks: TaskDefinition[] = [];
    for (const taskId of entry.tasks) {
      const taskModulePath = path.join(moduleDir, "tasks", `${taskId}.ts`);
      const taskDef = await loadTask(taskModulePath);

      // list_sites should only show currently runnable tasks.
      if (enabledCapabilities.includes(taskDef.capability)) {
        tasks.push(taskDef);
      }
    }

    sites.push({
      siteId: entry.siteId,
      baseUrl: siteConfig.baseUrl,
      allowedHosts: siteConfig.allowedHosts,
      capabilities: siteConfig.capabilities,
      tasks
    });
  }

  return {
    policy: {
      enabledCapabilities
    },
    sites
  };
}

export async function loadSiteAndTask(rootDir: string, siteId: string, taskId: string): Promise<{
  registry: RegistrySummary;
  site: SiteDefinition;
  task: TaskDefinition;
}> {
  const raw = await fs.readFile(path.join(rootDir, "site-registry.json"), "utf-8");
  const parsed = registrySchema.parse(JSON.parse(raw));
  const enabledCapabilities = resolveEnabledCapabilities(parsed.policy.enabledCapabilities);

  const entry = parsed.sites.find((s) => s.siteId === siteId);
  if (!entry) {
    throw new Error(`Unknown siteId: ${siteId}`);
  }

  const moduleDir = path.join(rootDir, entry.moduleDir);
  const siteConfigRaw = await fs.readFile(path.join(moduleDir, "site.json"), "utf-8");
  const siteConfig = siteConfigSchema.parse(JSON.parse(siteConfigRaw)) as SiteConfigFile;

  if (!entry.tasks.includes(taskId)) {
    throw new Error(`Unknown taskId '${taskId}' for site '${siteId}'`);
  }

  const taskModulePath = path.join(moduleDir, "tasks", `${taskId}.ts`);
  const task = await loadTask(taskModulePath);

  const site: SiteDefinition = {
    siteId,
    baseUrl: siteConfig.baseUrl,
    allowedHosts: siteConfig.allowedHosts,
    capabilities: siteConfig.capabilities,
    tasks: [task]
  };

  const registry: RegistrySummary = {
    policy: {
      enabledCapabilities
    },
    sites: [site]
  };

  return { registry, site, task };
}
```

### runtime/src/framework/runner.ts

```typescript
import { chromium, type Browser, type BrowserContext, type Page } from "playwright";
import { enforceRequestAllowlist, validateUrlAgainstAllowlist } from "./policy.js";

export interface RunnerOptions {
  allowedHosts: string[];
  storageStatePath?: string;
  headed: boolean;
}

export interface RunnerSession {
  browser: Browser;
  context: BrowserContext;
  page: Page;
  safeGoto: (url: string) => Promise<void>;
  close: () => Promise<void>;
}

export async function createRunnerSession(options: RunnerOptions): Promise<RunnerSession> {
  const browser = await chromium.launch({ headless: !options.headed });
  const context = await browser.newContext(options.storageStatePath ? { storageState: options.storageStatePath } : {});
  const page = await context.newPage();

  let navigationViolation: string | null = null;

  await page.route("**/*", async (route) => {
    await enforceRequestAllowlist(route, route.request(), options.allowedHosts);
  });

  page.on("framenavigated", (frame) => {
    const verdict = validateUrlAgainstAllowlist(frame.url(), options.allowedHosts);
    if (!verdict.ok) {
      navigationViolation = verdict.reason ?? "Navigation blocked by policy";
      void page.goto("about:blank").catch(() => undefined);
    }
  });

  async function safeGoto(url: string): Promise<void> {
    const verdict = validateUrlAgainstAllowlist(url, options.allowedHosts);
    if (!verdict.ok) {
      throw new Error(verdict.reason ?? "Blocked URL");
    }

    await page.goto(url, { waitUntil: "domcontentloaded" });
    await page.waitForLoadState("networkidle");

    if (navigationViolation) {
      throw new Error(navigationViolation);
    }
  }

  return {
    browser,
    context,
    page,
    safeGoto,
    close: async () => {
      await context.close();
      await browser.close();
    }
  };
}
```

### runtime/src/framework/service.ts

```typescript
import { randomUUID } from "node:crypto";
import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { stdin as input, stdout as output } from "node:process";
import readline from "node:readline/promises";
import { enforceCapability, logTaskInvocation } from "./policy.js";
import { loadRegistry, loadSiteAndTask } from "./registry.js";
import { createRunnerSession } from "./runner.js";
import { loadStorageStatePath, saveStorageState } from "./storage.js";
import { Capability, type BootstrapLoginInput, type RegistrySummary, type RunTaskInput, type TaskRunResponse } from "./types.js";

function nowIso(): string {
  return new Date().toISOString();
}

function cleanSecret(value: unknown): string | undefined {
  if (typeof value !== "string") return undefined;
  const trimmed = value.trim();
  return trimmed ? trimmed : undefined;
}

async function readConfigApiKey(): Promise<string | undefined> {
  try {
    const openclawConfigPath = path.join(os.homedir(), ".openclaw", "openclaw.json");
    const raw = await fs.readFile(openclawConfigPath, "utf-8");
    const parsed = JSON.parse(raw) as Record<string, unknown>;
    const skills = (parsed.skills as Record<string, unknown> | undefined)?.entries as Record<string, unknown> | undefined;
    const prospSkill = skills?.["prospairrow-websites-mcp"] as Record<string, unknown> | undefined;

    const keyFromApiKey = cleanSecret(prospSkill?.apiKey);
    if (keyFromApiKey) return keyFromApiKey;

    const envBag = prospSkill?.env as Record<string, unknown> | undefined;
    return cleanSecret(envBag?.PROSPAIRROW_API_KEY);
  } catch {
    return undefined;
  }
}

async function resolveProspairrowApiKey(inputData: RunTaskInput): Promise<string | undefined> {
  const fromRequest = cleanSecret(inputData.apiKey);
  if (fromRequest) return fromRequest;

  const fromConfig = await readConfigApiKey();
  if (fromConfig) return fromConfig;

  return cleanSecret(process.env.PROSPAIRROW_API_KEY);
}

function buildTaskErrorResponse(inputData: RunTaskInput, runId: string, errors: string[]): TaskRunResponse {
  return {
    run_id: runId,
    timestamp: nowIso(),
    site: inputData.siteId,
    task: inputData.taskId,
    result: {
      errors
    }
  };
}

export async function listSites(rootDir: string): Promise<RegistrySummary> {
  return loadRegistry(rootDir);
}

export async function bootstrapLogin(rootDir: string, inputData: BootstrapLoginInput): Promise<Record<string, unknown>> {
  const registry = await loadRegistry(rootDir);
  const site = registry.sites.find((s) => s.siteId === inputData.siteId);
  if (!site) {
    return {
      run_id: randomUUID(),
      timestamp: nowIso(),
      site: inputData.siteId,
      message: "Site not found.",
      errors: [`Unknown siteId: ${inputData.siteId}`]
    };
  }

  const runId = randomUUID();
  await logTaskInvocation(rootDir, {
    event: "bootstrap_login.start",
    run_id: runId,
    site: site.siteId
  });

  const runner = await createRunnerSession({
    allowedHosts: site.allowedHosts,
    headed: true
  });

  try {
    await runner.safeGoto(site.baseUrl);
    const rl = readline.createInterface({ input, output });
    await rl.question(`Login manually for '${site.siteId}' and press ENTER to save storageState: `);
    rl.close();

    const storageState = await runner.context.storageState();
    const filePath = await saveStorageState(rootDir, site.siteId, storageState);

    await logTaskInvocation(rootDir, {
      event: "bootstrap_login.success",
      run_id: runId,
      site: site.siteId,
      storage_file: filePath
    });

    return {
      run_id: runId,
      timestamp: nowIso(),
      site: site.siteId,
      message: "Login state captured successfully.",
      storage_file: filePath,
      errors: []
    };
  } finally {
    await runner.close();
  }
}

export async function runTask(rootDir: string, inputData: RunTaskInput): Promise<TaskRunResponse> {
  const runId = randomUUID();

  let registry: RegistrySummary;
  let site;
  let task;

  try {
    ({ registry, site, task } = await loadSiteAndTask(rootDir, inputData.siteId, inputData.taskId));
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    return buildTaskErrorResponse(inputData, runId, [message]);
  }

  try {
    enforceCapability(task.capability, registry.policy.enabledCapabilities);
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    return buildTaskErrorResponse(inputData, runId, [
      `Capability gate blocked task '${task.taskId}': ${message}`,
      "Set WEBSITES_ENABLE_WRITES=1 before starting the server to enable WRITE tasks."
    ]);
  }

  if (!site.capabilities.includes(task.capability)) {
    return buildTaskErrorResponse(inputData, runId, [
      `Site '${site.siteId}' does not allow capability '${task.capability}'.`
    ]);
  }

  const resolvedProspairrowApiKey = inputData.siteId === "prospairrow"
    ? await resolveProspairrowApiKey(inputData)
    : undefined;

  let storageStatePath: string | undefined;
  try {
    storageStatePath = await loadStorageStatePath(rootDir, site.siteId);
  } catch {
    const apiKeyAvailable = Boolean(resolvedProspairrowApiKey);
    const allowApiOnlyMode = site.siteId === "prospairrow" && apiKeyAvailable;
    if (!allowApiOnlyMode) {
      return buildTaskErrorResponse(inputData, runId, [
        `AUTH_REQUIRED: storage state not found for site '${site.siteId}'. Run websites.bootstrap_login first.`
      ]);
    }
  }

  await logTaskInvocation(rootDir, {
    event: "run_task.start",
    run_id: runId,
    site: site.siteId,
    task: task.taskId,
    capability: task.capability
  });

  const runner = await createRunnerSession({
    allowedHosts: site.allowedHosts,
    storageStatePath,
    headed: false
  });

  try {
    const result = await task.run(
      {
        site,
        task,
        context: runner.context,
        page: runner.page,
        safeGoto: runner.safeGoto,
        runId,
        apiKeys: {
          prospairrow: resolvedProspairrowApiKey
        }
      },
      inputData.params
    );

    await logTaskInvocation(rootDir, {
      event: "run_task.success",
      run_id: runId,
      site: site.siteId,
      task: task.taskId
    });

    return {
      run_id: runId,
      timestamp: nowIso(),
      site: site.siteId,
      task: task.taskId,
      result
    };
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    await logTaskInvocation(rootDir, {
      event: "run_task.error",
      run_id: runId,
      site: site.siteId,
      task: task.taskId,
      error: message
    });

    return buildTaskErrorResponse(inputData, runId, [`Task failed: ${message}`]);
  } finally {
    await runner.close();
  }
}

export function defaultPolicyCapabilities(): Capability[] {
  return [Capability.READ_ONLY];
}
```

### runtime/src/framework/storage.ts

```typescript
import fs from "node:fs/promises";
import path from "node:path";

const STORAGE_MODE = 0o600;

function authFilePath(rootDir: string, siteId: string): string {
  return path.join(rootDir, "secrets", siteId, "auth.json");
}

export async function ensureSecretsDir(rootDir: string, siteId: string): Promise<string> {
  const dir = path.join(rootDir, "secrets", siteId);
  await fs.mkdir(dir, { recursive: true });
  return dir;
}

export async function saveStorageState(rootDir: string, siteId: string, storageState: unknown): Promise<string> {
  await ensureSecretsDir(rootDir, siteId);
  const filePath = authFilePath(rootDir, siteId);
  await fs.writeFile(filePath, JSON.stringify(storageState, null, 2), "utf-8");
  await fs.chmod(filePath, STORAGE_MODE);
  return filePath;
}

export async function loadStorageStatePath(rootDir: string, siteId: string): Promise<string> {
  const filePath = authFilePath(rootDir, siteId);
  await fs.access(filePath);
  return filePath;
}
```

### runtime/src/framework/types.ts

```typescript
import type { BrowserContext, Page } from "playwright";

export enum Capability {
  READ_ONLY = "READ_ONLY",
  WRITE = "WRITE",
  DESTRUCTIVE = "DESTRUCTIVE"
}

export type JsonRecord = Record<string, unknown>;

export interface SiteConfigFile {
  baseUrl: string;
  allowedHosts: string[];
  capabilities: Capability[];
}

export interface SiteDefinition {
  siteId: string;
  baseUrl: string;
  allowedHosts: string[];
  capabilities: Capability[];
  tasks: TaskDefinition[];
}

export interface TaskDefinition {
  taskId: string;
  capability: Capability;
  description: string;
  run: (context: TaskContext, params?: JsonRecord) => Promise<JsonRecord>;
}

export interface TaskContext {
  site: SiteDefinition;
  task: TaskDefinition;
  context: BrowserContext;
  page: Page;
  safeGoto: (url: string) => Promise<void>;
  runId: string;
  apiKeys?: {
    prospairrow?: string;
  };
}

export interface RegistrySummary {
  policy: {
    enabledCapabilities: Capability[];
  };
  sites: SiteDefinition[];
}

export interface RunTaskInput {
  siteId: string;
  taskId: string;
  params?: JsonRecord;
  apiKey?: string;
}

export interface TaskRunResponse {
  run_id: string;
  timestamp: string;
  site: string;
  task: string;
  result: JsonRecord;
}

export interface BootstrapLoginInput {
  siteId: string;
}
```

### runtime/src/server.ts

```typescript
import http from "node:http";
import path from "node:path";
import { bootstrapLogin, listSites, runTask } from "./framework/service.js";

const PORT = 8799;
const rootDir = path.resolve(process.cwd());

type JsonRpcRequest = {
  jsonrpc: "2.0";
  id?: string | number | null;
  method: string;
  params?: Record<string, unknown>;
};

type RequestMeta = {
  apiKey?: string;
};

function rpcResult(id: JsonRpcRequest["id"], result: unknown) {
  return { jsonrpc: "2.0", id: id ?? null, result };
}

function rpcError(id: JsonRpcRequest["id"], code: number, message: string) {
  return { jsonrpc: "2.0", id: id ?? null, error: { code, message } };
}

const tools = [
  {
    name: "websites.list_sites",
    description: "List registered websites and available tasks."
  },
  {
    name: "websites.bootstrap_login",
    description: "Launch headed browser for manual login and save storage state."
  },
  {
    name: "websites.run_task",
    description: "Run a declared task for a declared site with capability/domain policy checks."
  }
] as const;

async function dispatchTool(name: string, args: Record<string, unknown> = {}, meta: RequestMeta = {}): Promise<unknown> {
  if (name === "websites.list_sites") {
    const reg = await listSites(rootDir);
    return {
      policy: reg.policy,
      sites: reg.sites.map((s) => ({
        siteId: s.siteId,
        baseUrl: s.baseUrl,
        allowedHosts: s.allowedHosts,
        capabilities: s.capabilities,
        tasks: s.tasks.map((t) => ({
          taskId: t.taskId,
          capability: t.capability,
          description: t.description
        }))
      }))
    };
  }

  if (name === "websites.bootstrap_login") {
    const siteId = String(args.siteId ?? "").trim();
    if (!siteId) throw new Error("siteId is required");
    return bootstrapLogin(rootDir, { siteId });
  }

  if (name === "websites.run_task") {
    const siteId = String(args.siteId ?? "").trim();
    const taskId = String(args.taskId ?? "").trim();
    if (!siteId || !taskId) throw new Error("siteId and taskId are required");
    const params = (args.params as Record<string, unknown> | undefined) ?? {};
    return runTask(rootDir, { siteId, taskId, params, apiKey: meta.apiKey });
  }

  throw new Error(`Unknown tool: ${name}`);
}

async function handleRpc(req: JsonRpcRequest, meta: RequestMeta): Promise<unknown> {
  if (req.method === "tools/list") {
    return tools;
  }

  if (req.method === "tools/call") {
    const name = String(req.params?.name ?? "");
    const args = (req.params?.arguments as Record<string, unknown> | undefined) ?? {};
    return dispatchTool(name, args, meta);
  }

  if (["websites.list_sites", "websites.bootstrap_login", "websites.run_task"].includes(req.method)) {
    return dispatchTool(req.method, req.params ?? {}, meta);
  }

  throw new Error(`Unsupported method: ${req.method}`);
}

const server = http.createServer(async (req, res) => {
  if (req.method !== "POST") {
    res.writeHead(405, { "content-type": "application/json" });
    res.end(JSON.stringify({ error: "Method not allowed" }));
    return;
  }

  const body = await new Promise<string>((resolve, reject) => {
    let data = "";
    req.on("data", (chunk) => {
      data += chunk;
    });
    req.on("end", () => resolve(data));
    req.on("error", reject);
  });

  try {
    const payload = JSON.parse(body) as JsonRpcRequest;
    const authHeader = Array.isArray(req.headers.authorization) ? req.headers.authorization[0] : req.headers.authorization;
    const apiKeyHeader = Array.isArray(req.headers["x-api-key"]) ? req.headers["x-api-key"][0] : req.headers["x-api-key"];
    const bearer = typeof authHeader === "string" ? authHeader.match(/^Bearer\s+(.+)$/i)?.[1]?.trim() : "";
    const apiKey = (typeof apiKeyHeader === "string" && apiKeyHeader.trim()) || bearer || undefined;

    const result = await handleRpc(payload, { apiKey });
    res.writeHead(200, { "content-type": "application/json" });
    res.end(JSON.stringify(rpcResult(payload.id, result)));
  } catch (error) {
    const msg = error instanceof Error ? error.message : String(error);
    let id: JsonRpcRequest["id"] = null;
    try {
      const parsed = JSON.parse(body) as JsonRpcRequest;
      id = parsed.id ?? null;
    } catch {
      id = null;
    }
    res.writeHead(400, { "content-type": "application/json" });
    res.end(JSON.stringify(rpcError(id, -32000, msg)));
  }
});

server.listen(PORT, "127.0.0.1", () => {
  console.log(`websites-mcp server listening on http://127.0.0.1:${PORT}`);
});
```

### runtime/src/sites/prospairrow/site.json

```json
{
  "baseUrl": "https://app.prospairrow.com/interface",
  "allowedHosts": ["app.prospairrow.com"],
  "capabilities": ["READ_ONLY", "WRITE"]
}
```

### runtime/src/sites/prospairrow/tasks/_api.ts

```typescript
import { request as playwrightRequest, type APIRequestContext } from "playwright";

const DEFAULT_API_BASE = "https://app.prospairrow.com/api/v1";

export type ProspectApiRecord = Record<string, unknown>;

type ApiCallResult = {
  ok: boolean;
  status: number;
  data: Record<string, unknown>;
  error?: string;
};

function asObject(value: unknown): Record<string, unknown> {
  if (!value || typeof value !== "object" || Array.isArray(value)) return {};
  return value as Record<string, unknown>;
}

function isAllowedApiBase(apiBase: string): boolean {
  try {
    const url = new URL(apiBase);
    return url.protocol === "https:" && url.hostname === "app.prospairrow.com";
  } catch {
    return false;
  }
}

function normalizeApiBase(input?: string): string {
  const raw = String(input || DEFAULT_API_BASE).trim();
  return raw.replace(/\/+$/, "");
}

function normalizePath(path: string): string {
  return path.replace(/^\/+/, "");
}

async function parseResponse(response: Awaited<ReturnType<APIRequestContext["fetch"]>>): Promise<unknown> {
  const text = await response.text();
  if (!text) return {};
  try {
    return JSON.parse(text);
  } catch {
    return { raw: text };
  }
}

function formatError(path: string, method: "GET" | "POST", status: number, payload: Record<string, unknown>): string {
  const msg = String(payload.error || payload.message || `HTTP_${status}`);
  return `${msg} [${method} ${path} status=${status}]`;
}

export class ProspairrowApiClient {
  private constructor(
    private readonly requestContext: APIRequestContext,
    public readonly apiBase: string,
    private readonly apiKey: string
  ) {}

  static async fromEnv(): Promise<{ client?: ProspairrowApiClient; error?: string }> {
    const key = String(process.env.PROSPAIRROW_API_KEY || "").trim();
    if (!key) {
      return { error: "PROSPAIRROW_API_KEY_NOT_SET" };
    }
    return this.fromApiKey(key);
  }

  static async fromApiKey(apiKey: string): Promise<{ client?: ProspairrowApiClient; error?: string }> {
    const key = String(apiKey || "").trim();
    if (!key) {
      return { error: "PROSPAIRROW_API_KEY_NOT_SET" };
    }

    const apiBase = normalizeApiBase(process.env.PROSPAIRROW_API_BASE);
    if (!isAllowedApiBase(apiBase)) {
      return { error: `PROSPAIRROW_API_BASE_INVALID_OR_BLOCKED: ${apiBase}` };
    }

    const requestContext = await playwrightRequest.newContext({
      baseURL: `${apiBase}/`,
      extraHTTPHeaders: {
        Accept: "application/json",
        "Content-Type": "application/json",
        Authorization: `Bearer ${key}`,
        "X-API-Key": key
      }
    });

    return { client: new ProspairrowApiClient(requestContext, apiBase, key) };
  }

  async close(): Promise<void> {
    await this.requestContext.dispose();
  }

  private async call(
    path: string,
    method: "GET" | "POST" = "GET",
    body?: unknown,
    headers?: Record<string, string>
  ): Promise<ApiCallResult> {
    const relativePath = normalizePath(path);
    const response = await this.requestContext.fetch(relativePath, {
      method,
      data: body,
      headers
    });

    const parsed = asObject(await parseResponse(response));
    if (!response.ok()) {
      return {
        ok: false,
        status: response.status(),
        data: parsed,
        error: formatError(relativePath, method, response.status(), parsed)
      };
    }

    return { ok: true, status: response.status(), data: parsed };
  }

  async listProspects(limit = 50): Promise<{ ok: boolean; status: number; prospects: ProspectApiRecord[]; error?: string; raw: Record<string, unknown> }> {
    const res = await this.call(`prospects?limit=${encodeURIComponent(String(limit))}`, "GET");
    const prospects = Array.isArray(res.data.prospects)
      ? (res.data.prospects as ProspectApiRecord[])
      : (Array.isArray(res.data.items) ? (res.data.items as ProspectApiRecord[]) : []);
    return { ok: res.ok, status: res.status, prospects, error: res.error, raw: res.data };
  }

  async searchProspects(companyName: string, limit = 5): Promise<{ ok: boolean; status: number; prospects: ProspectApiRecord[]; error?: string; raw: Record<string, unknown> }> {
    const res = await this.call(`prospects/search?company_name=${encodeURIComponent(companyName)}&limit=${encodeURIComponent(String(limit))}`, "GET");
    const prospects = Array.isArray(res.data.prospects) ? (res.data.prospects as ProspectApiRecord[]) : [];
    return { ok: res.ok, status: res.status, prospects, error: res.error, raw: res.data };
  }

  async createProspect(payload: Record<string, unknown>): Promise<ApiCallResult> {
    return this.call("prospects", "POST", payload);
  }

  async getProspect(prospectId: string): Promise<ApiCallResult> {
    return this.call(`prospects/${encodeURIComponent(prospectId)}`, "GET");
  }

  async getBusinessIntelligence(prospectId: string): Promise<ApiCallResult> {
    return this.call(`prospects/${encodeURIComponent(prospectId)}/business-intelligence`, "GET");
  }

  async getSalesStrategy(prospectId: string): Promise<ApiCallResult> {
    return this.call(`prospects/${encodeURIComponent(prospectId)}/sales-strategy`, "GET");
  }

  async enrichProspect(prospectId: string): Promise<ApiCallResult> {
    return this.call(`prospects/${encodeURIComponent(prospectId)}/comprehensive-enrich`, "POST");
  }

  async generateContentMarketing(positioningIntensity: number): Promise<ApiCallResult> {
    return this.call(
      "content-marketing/generate",
      "POST",
      {
        positioning_intensity: positioningIntensity
      },
      {
        Authorization: `Bearer ${this.apiKey}`,
        "X-API-Key": this.apiKey
      }
    );
  }

  async getCompetitors(prospectId: string): Promise<ApiCallResult> {
    return this.call(`prospects/${encodeURIComponent(prospectId)}/competitors`, "GET");
  }

  async discoverCompetitors(prospectId: string): Promise<ApiCallResult> {
    return this.call(
      `prospects/${encodeURIComponent(prospectId)}/competitors/discover`,
      "POST",
      undefined,
      {
        Authorization: `Bearer ${this.apiKey}`,
        "X-API-Key": this.apiKey
      }
    );
  }
}

export function pickProspectId(record: Record<string, unknown>): string | null {
  const id = record.id ?? record.prospect_id ?? asObject(record.prospect).id;
  if (!id) return null;
  return String(id);
}

export function pickCompany(record: Record<string, unknown>): string {
  return String(record.company || record.company_name || "").trim();
}

export function pickWebsite(record: Record<string, unknown>): string {
  return String(record.website || record.company_website || "").trim();
}
```

### runtime/src/sites/prospairrow/tasks/_shared.ts

```typescript
import fs from "node:fs/promises";
import path from "node:path";
import type { Frame, Locator, Page } from "playwright";

type Scope = Page | Frame;

export type SelectorAttempt = {
  strategy: string;
  detail: string;
};

export type DebugContext = {
  pageUrl: string;
  scopeUrl: string;
  frameUrls: string[];
  headings: string[];
  buttons: string[];
  searchboxes: number;
  prospectRows: number;
};

function escapeRegExp(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

export function websiteToDomain(website?: string): string | undefined {
  if (!website) return undefined;
  try {
    const host = new URL(website).hostname.toLowerCase();
    return host.replace(/^www\./, "");
  } catch {
    return undefined;
  }
}

export async function ensureAuthenticated(page: Page): Promise<{ ok: boolean; error?: string }> {
  const url = page.url();
  if (/login|signin|auth/i.test(url)) {
    return { ok: false, error: "AUTH_REQUIRED: redirected to login page" };
  }

  const loginHints = [
    page.getByRole("heading", { name: /sign in|login|welcome back/i }),
    page.getByLabel(/password/i),
    page.getByPlaceholder(/password/i)
  ];

  for (const hint of loginHints) {
    if (await hint.count()) {
      return { ok: false, error: "AUTH_REQUIRED: login UI detected" };
    }
  }

  return { ok: true };
}

async function extractor(locator: Locator, limit = 10): Promise<string[]> {
  const total = Math.min(await locator.count(), limit);
  const items: string[] = [];

  for (let i = 0; i < total; i += 1) {
    const text = (await locator.nth(i).innerText().catch(() => "")).trim();
    if (text) items.push(text.replace(/\s+/g, " ").slice(0, 120));
  }

  return items;
}

async function scoreScope(scope: Scope): Promise<number> {
  return (
    (await scope.getByRole("button", { name: /add|new|create|import|enrich/i }).count()) +
    (await scope.getByRole("searchbox").count()) +
    (await scope.getByRole("row").count()) +
    (await scope.getByRole("listitem").count()) +
    (await scope.locator("[data-testid*='prospect']").count())
  );
}

export async function detectMainAppFrame(page: Page): Promise<Scope> {
  const main = page.mainFrame();
  const frames = [main, ...page.frames().filter((frame) => frame !== main)];

  let best: Scope = main;
  let bestScore = -1;

  for (const frame of frames) {
    try {
      const url = frame.url();
      if (url && /^https?:/i.test(url)) {
        const hostname = new URL(url).hostname;
        if (hostname !== "app.prospairrow.com") continue;
      }

      const score = await scoreScope(frame);
      if (score > bestScore) {
        bestScore = score;
        best = frame;
      }
    } catch {
      // Keep scoring other frames.
    }
  }

  return best;
}

async function clickAnyNavLabel(scope: Scope, labels: string[]): Promise<boolean> {
  for (const label of labels) {
    const regex = new RegExp(escapeRegExp(label), "i");
    const candidates = [
      scope.getByRole("link", { name: regex }),
      scope.getByRole("tab", { name: regex }),
      scope.getByRole("button", { name: regex }),
      scope.getByText(regex)
    ];

    for (const candidate of candidates) {
      if (await candidate.count()) {
        const target = candidate.first();
        if (await target.isVisible().catch(() => true)) {
          await target.click({ timeout: 4000 }).catch(() => undefined);
          return true;
        }
      }
    }
  }

  return false;
}

export async function ensureProspectWorkspace(page: Page, baseUrl: string): Promise<{ ok: boolean; scope: Scope; attempts: string[]; reason?: string }> {
  const attempts: string[] = [];

  let scope = await detectMainAppFrame(page);
  let score = await scoreScope(scope);
  if (score > 0) {
    return { ok: true, scope, attempts };
  }

  attempts.push(`initial_scope_score:${score}`);

  const navLabels = ["Interface", "Prospects", "Saved Prospects", "Leads", "Companies"];
  const clicked = await clickAnyNavLabel(page, navLabels);
  attempts.push(`nav_click:${clicked ? "attempted" : "not_found"}`);

  if (clicked) {
    await page.waitForLoadState("networkidle", { timeout: 10000 }).catch(() => undefined);
    scope = await detectMainAppFrame(page);
    score = await scoreScope(scope);
    attempts.push(`post_nav_scope_score:${score}`);
    if (score > 0) {
      return { ok: true, scope, attempts };
    }
  }

  const base = new URL(baseUrl);
  if (page.url() !== base.href) {
    attempts.push(`goto:${base.href}`);
    await page.goto(base.href, { waitUntil: "domcontentloaded", timeout: 15000 }).catch(() => undefined);
    await page.waitForLoadState("networkidle", { timeout: 10000 }).catch(() => undefined);
    scope = await detectMainAppFrame(page);
    score = await scoreScope(scope);
    attempts.push(`post_goto_scope_score:${score}`);
    if (score > 0) {
      return { ok: true, scope, attempts };
    }
  }

  return {
    ok: false,
    scope,
    attempts,
    reason: "PROSPECT_WORKSPACE_NOT_FOUND"
  };
}

export async function collectDebugContext(page: Page, scope: Scope): Promise<DebugContext> {
  const headings = await extractor(scope.getByRole("heading"), 8);
  const buttons = await extractor(scope.getByRole("button"), 16);
  const searchboxes = await scope.getByRole("searchbox").count();
  const prospectRows =
    (await scope.locator("[data-testid*='prospect']").count()) +
    (await scope.getByRole("row").count()) +
    (await scope.getByRole("listitem").count());

  return {
    pageUrl: page.url(),
    scopeUrl: scope.url(),
    frameUrls: page.frames().map((f) => f.url()).filter(Boolean),
    headings,
    buttons,
    searchboxes,
    prospectRows
  };
}

export async function findFirstVisible(candidates: Locator[]): Promise<{ ok: boolean; locator?: Locator; attempts: string[] }> {
  const attempts: string[] = [];

  for (const candidate of candidates) {
    const descriptor = candidate.toString();
    try {
      const count = await candidate.count();
      if (!count) {
        attempts.push(`not found: ${descriptor}`);
        continue;
      }

      for (let i = 0; i < Math.min(count, 3); i += 1) {
        const loc = candidate.nth(i);
        if (await loc.isVisible().catch(() => false)) {
          return { ok: true, locator: loc, attempts };
        }
      }

      return { ok: true, locator: candidate.first(), attempts };
    } catch (error) {
      attempts.push(`failed: ${descriptor} (${error instanceof Error ? error.message : String(error)})`);
    }
  }

  return { ok: false, attempts };
}

export async function clickByRoleOrText(scope: Scope, labels: string[]): Promise<{ ok: boolean; used?: SelectorAttempt; attempts: string[]; error?: string }> {
  const attempts: string[] = [];

  for (const label of labels) {
    const regex = new RegExp(escapeRegExp(label), "i");
    const candidates = [
      scope.getByRole("button", { name: regex }),
      scope.getByRole("menuitem", { name: regex }),
      scope.getByRole("link", { name: regex }),
      scope.locator("[aria-label]", { hasText: regex }),
      scope.getByText(regex)
    ];

    const found = await findFirstVisible(candidates);
    attempts.push(...found.attempts);
    if (!found.ok || !found.locator) {
      attempts.push(`not found: role-or-text:${label}`);
      continue;
    }

    try {
      await found.locator.click({ timeout: 5000 });
      return {
        ok: true,
        used: { strategy: "role-or-text", detail: label },
        attempts
      };
    } catch (error) {
      attempts.push(`failed click: role-or-text:${label} (${error instanceof Error ? error.message : String(error)})`);
    }
  }

  return {
    ok: false,
    attempts,
    error: `Selector path failed: ${attempts.join(" | ")}`
  };
}

export async function fillByLabelOrPlaceholder(scope: Scope, fieldNames: string[], value: string): Promise<{ ok: boolean; selectorTried: string[] }> {
  const selectorTried: string[] = [];

  for (const fieldName of fieldNames) {
    const regex = new RegExp(fieldName, "i");
    const candidates = [
      scope.getByLabel(regex),
      scope.getByPlaceholder(regex),
      scope.getByRole("textbox", { name: regex }),
      scope.locator(`input[name*='${fieldName.toLowerCase()}']`),
      scope.locator(`textarea[name*='${fieldName.toLowerCase()}']`)
    ];

    for (const candidate of candidates) {
      const descriptor = `${fieldName}:${candidate.toString()}`;
      selectorTried.push(descriptor);

      try {
        const count = await candidate.count();
        if (!count) continue;

        const loc = candidate.first();
        await loc.click({ timeout: 1500 }).catch(() => undefined);
        await loc.fill(value, { timeout: 5000 });
        return { ok: true, selectorTried };
      } catch {
        // Continue to next selector.
      }
    }
  }

  return { ok: false, selectorTried };
}

export async function maybeCaptureDiagnostics(page: Page, scope: Scope, enabled: boolean, runId: string, taskId: string): Promise<{ screenshot?: string; context?: DebugContext }> {
  if (!enabled) return {};

  const artifactDir = path.join(process.cwd(), "artifacts");
  await fs.mkdir(artifactDir, { recursive: true });
  const filePath = path.join(artifactDir, `${taskId}-${runId}.png`);
  await page.screenshot({ path: filePath, fullPage: true });
  const context = await collectDebugContext(page, scope).catch(() => undefined);

  return {
    screenshot: filePath,
    context
  };
}

export async function searchProspect(scope: Scope, query: string): Promise<void> {
  const q = query.trim();
  if (!q) return;

  const searchCandidates = [
    scope.getByRole("searchbox"),
    scope.getByPlaceholder(/search/i),
    scope.getByRole("textbox", { name: /search/i }),
    scope.locator("input[type='search']")
  ];

  const found = await findFirstVisible(searchCandidates);
  if (!found.ok || !found.locator) return;

  await found.locator.click({ timeout: 2500 }).catch(() => undefined);
  await found.locator.fill("").catch(() => undefined);
  await found.locator.fill(q);
  await new Promise((resolve) => setTimeout(resolve, 800));
}

export async function findProspectRow(scope: Scope, query: string): Promise<Locator | null> {
  const escaped = escapeRegExp(query);
  const regex = new RegExp(escaped, "i");

  const rowCandidates = [
    scope.getByRole("row", { name: regex }),
    scope.getByRole("listitem", { name: regex }),
    scope.locator("[data-testid*='prospect']", { hasText: regex }),
    scope.locator("[aria-label*='prospect']", { hasText: regex }),
    scope.locator("article, [role='article'], [role='gridcell']", { hasText: regex }),
    scope.getByText(regex)
  ];

  const found = await findFirstVisible(rowCandidates);
  return found.ok && found.locator ? found.locator : null;
}

export function extractIdFromText(text: string): string | null {
  const match = text.match(/\b(?:id[:\s#-]*)?([a-zA-Z0-9_-]{4,})\b/i);
  return match?.[1] ?? null;
}
```

### runtime/src/sites/prospairrow/tasks/add_prospects.ts

```typescript
import { z } from "zod";
import { Capability, type TaskDefinition } from "../../../framework/types.js";
import {
  clickByRoleOrText,
  ensureProspectWorkspace,
  ensureAuthenticated,
  extractIdFromText,
  findProspectRow,
  fillByLabelOrPlaceholder,
  maybeCaptureDiagnostics,
  searchProspect,
  websiteToDomain
} from "./_shared.js";
import { ProspairrowApiClient, pickCompany, pickProspectId, pickWebsite } from "./_api.js";

const inputSchema = z.object({
  prospects: z
    .array(
      z.object({
        company: z.string().min(1),
        website: z.string().url(),
        location: z.string().optional(),
        industry: z.string().optional(),
        notes: z.string().optional()
      })
    )
    .min(1)
    .max(50),
  dedupe: z.boolean().default(true),
  diagnostics: z.boolean().default(false)
});

function selectorError(stage: string, attempts: string[]): string {
  return JSON.stringify({ code: "SELECTOR_NOT_FOUND", stage, attempts });
}

export const task: TaskDefinition = {
  taskId: "add_prospects",
  capability: Capability.WRITE,
  description: "Create prospects in Prospairrow with optional dedupe checks.",
  run: async (ctx, params) => {
    const parsed = inputSchema.safeParse(params ?? {});
    const errors: string[] = [];

    if (!parsed.success) {
      return { created: [], errors: [parsed.error.message] };
    }

    const { prospects, dedupe, diagnostics } = parsed.data;
    const created: Array<{ id: string | null; company: string; website: string; status: "created" | "skipped" | "failed"; message?: string }> = [];

    const apiKeySet = Boolean(String(ctx.apiKeys?.prospairrow || "").trim());
    if (apiKeySet) {
      const apiInit = await ProspairrowApiClient.fromApiKey(ctx.apiKeys?.prospairrow ?? "");
      if (!apiInit.client) {
        return { created, errors: [apiInit.error ?? "PROSPAIRROW_API_INIT_FAILED"] };
      }

      const api = apiInit.client;
      try {
        for (const prospect of prospects) {
          const domain = websiteToDomain(prospect.website);

          if (dedupe) {
            const search = await api.searchProspects(prospect.company, 5);
            if (!search.ok) {
              created.push({
                id: null,
                company: prospect.company,
                website: prospect.website,
                status: "failed",
                message: `search_failed:${search.error ?? search.status}`
              });
              continue;
            }

            const existing = search.prospects.find((record) => {
              const company = pickCompany(record).toLowerCase();
              const website = pickWebsite(record).toLowerCase();
              return company === prospect.company.toLowerCase() || (!!domain && website.includes(domain));
            });

            if (existing) {
              created.push({
                id: pickProspectId(existing),
                company: prospect.company,
                website: prospect.website,
                status: "skipped",
                message: "Deduped: matching prospect already exists"
              });
              continue;
            }
          }

          const payload: Record<string, unknown> = {
            company_name: prospect.company,
            website: prospect.website,
            source: "mcp_api"
          };
          if (prospect.location) payload.location = prospect.location;
          if (prospect.industry) payload.industry = prospect.industry;
          if (prospect.notes) payload.notes = prospect.notes;

          const create = await api.createProspect(payload);
          if (!create.ok) {
            created.push({
              id: null,
              company: prospect.company,
              website: prospect.website,
              status: "failed",
              message: `create_failed:${create.error ?? create.status}`
            });
            continue;
          }

          created.push({
            id: pickProspectId(create.data),
            company: prospect.company,
            website: prospect.website,
            status: "created"
          });
        }

        return {
          created,
          errors,
          diagnostics: {
            mode: "api",
            apiBase: api.apiBase,
            usedApiKey: true,
            diagnosticsEnabled: diagnostics
          }
        };
      } finally {
        await api.close();
      }
    }

    try {
      await ctx.safeGoto(ctx.site.baseUrl);
      await ctx.page.waitForLoadState("networkidle", { timeout: 15000 }).catch(() => undefined);
      const auth = await ensureAuthenticated(ctx.page);
      if (!auth.ok) {
        return { created, errors: [auth.error ?? "AUTH_REQUIRED"] };
      }
    } catch (error) {
      return { created, errors: [`Failed to load site: ${error instanceof Error ? error.message : String(error)}`] };
    }

    const workspace = await ensureProspectWorkspace(ctx.page, ctx.site.baseUrl);
    const scope = workspace.scope;
    if (!workspace.ok) {
      errors.push(JSON.stringify({ code: workspace.reason ?? "PROSPECT_WORKSPACE_NOT_FOUND", attempts: workspace.attempts }));
      const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "add_prospects");
      if (diagnostics && diagnosticsPayload.context) {
        errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
      }
      return { created, errors, ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {}) };
    }

    for (const prospect of prospects) {
      try {
        const domain = websiteToDomain(prospect.website);

        if (dedupe) {
          if (domain) {
            await searchProspect(scope, domain);
            const existingByDomain = await findProspectRow(scope, domain);
            if (existingByDomain) {
              const text = (await existingByDomain.innerText().catch(() => "")).trim();
              created.push({ id: extractIdFromText(text), company: prospect.company, website: prospect.website, status: "skipped", message: "Deduped: matching website/domain already exists" });
              continue;
            }
          }

          await searchProspect(scope, prospect.company);
          const existingByCompany = await findProspectRow(scope, prospect.company);
          if (existingByCompany) {
            const text = (await existingByCompany.innerText().catch(() => "")).trim();
            created.push({ id: extractIdFromText(text), company: prospect.company, website: prospect.website, status: "skipped", message: "Deduped: matching company already exists" });
            continue;
          }
        }

        const addClick = await clickByRoleOrText(scope, ["Add Prospect", "Add", "New Prospect", "New", "Create Prospect", "Create", "Import", "+"]);
        if (!addClick.ok) {
          errors.push(selectorError("open_add_flow", addClick.attempts));
          created.push({ id: null, company: prospect.company, website: prospect.website, status: "failed", message: addClick.error });
          continue;
        }

        const companyFill = await fillByLabelOrPlaceholder(scope, ["company", "organization", "business", "name"], prospect.company);
        if (!companyFill.ok) {
          const message = `Could not fill company field (attempts: ${companyFill.selectorTried.join(" | ")})`;
          errors.push(selectorError("fill_company", companyFill.selectorTried));
          created.push({ id: null, company: prospect.company, website: prospect.website, status: "failed", message });
          continue;
        }

        const websiteFill = await fillByLabelOrPlaceholder(scope, ["website", "domain", "url"], prospect.website);
        if (!websiteFill.ok) errors.push(selectorError("fill_website", websiteFill.selectorTried));
        if (prospect.location) {
          const locationFill = await fillByLabelOrPlaceholder(scope, ["location", "city", "region", "state", "country"], prospect.location);
          if (!locationFill.ok) errors.push(selectorError("fill_location", locationFill.selectorTried));
        }
        if (prospect.industry) {
          const industryFill = await fillByLabelOrPlaceholder(scope, ["industry", "sector", "vertical"], prospect.industry);
          if (!industryFill.ok) errors.push(selectorError("fill_industry", industryFill.selectorTried));
        }
        if (prospect.notes) {
          const notesFill = await fillByLabelOrPlaceholder(scope, ["notes", "description", "memo", "comment"], prospect.notes);
          if (!notesFill.ok) errors.push(selectorError("fill_notes", notesFill.selectorTried));
        }

        const saveClick = await clickByRoleOrText(scope, ["Save", "Create", "Add", "Submit", "Done"]);
        if (!saveClick.ok) {
          errors.push(selectorError("submit_add_form", saveClick.attempts));
          created.push({ id: null, company: prospect.company, website: prospect.website, status: "failed", message: saveClick.error });
          continue;
        }

        await ctx.page.waitForTimeout(1200);
        await searchProspect(scope, domain ?? prospect.company);

        const row = (domain ? await findProspectRow(scope, domain) : null) ?? (await findProspectRow(scope, prospect.company));
        if (!row) {
          created.push({ id: null, company: prospect.company, website: prospect.website, status: "failed", message: "Saved but prospect not found in visible list/search" });
          continue;
        }

        const rowText = (await row.innerText().catch(() => "")).trim();
        created.push({ id: extractIdFromText(rowText), company: prospect.company, website: prospect.website, status: "created" });
      } catch (error) {
        created.push({ id: null, company: prospect.company, website: prospect.website, status: "failed", message: error instanceof Error ? error.message : String(error) });
      }
    }

    const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "add_prospects");
    if (diagnostics && diagnosticsPayload.context) {
      errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
    }

    return { created, errors, ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {}) };
  }
};
```

### runtime/src/sites/prospairrow/tasks/discover_competitors.ts

```typescript
import { z } from "zod";
import { Capability, type TaskDefinition } from "../../../framework/types.js";
import { ProspairrowApiClient, pickCompany, pickProspectId, pickWebsite } from "./_api.js";
import { websiteToDomain } from "./_shared.js";

const inputSchema = z
  .object({
    prospect_id: z.string().min(1).optional(),
    company: z.string().min(1).optional(),
    website: z.string().url().optional(),
    diagnostics: z.boolean().default(false)
  })
  .superRefine((val, ctx) => {
    if (!val.prospect_id && !val.company && !val.website) {
      ctx.addIssue({ code: z.ZodIssueCode.custom, message: "Provide prospect_id, company, or website." });
    }
  });

export const task: TaskDefinition = {
  taskId: "discover_competitors",
  capability: Capability.WRITE,
  description: "Trigger competitor discovery for a Prospairrow prospect. Accepts prospect_id, company name, or website URL.",
  run: async (ctx, params) => {
    const parsed = inputSchema.safeParse(params ?? {});
    if (!parsed.success) {
      return { competitors: null, errors: [parsed.error.message] };
    }

    const { prospect_id, company, website, diagnostics } = parsed.data;

    const apiInit = await ProspairrowApiClient.fromApiKey(ctx.apiKeys?.prospairrow ?? "");
    if (!apiInit.client) {
      return { competitors: null, errors: [apiInit.error ?? "PROSPAIRROW_API_INIT_FAILED"] };
    }

    const api = apiInit.client;
    try {
      let targetId = prospect_id ?? null;

      if (!targetId) {
        const query = company ?? website ?? "";
        const search = await api.searchProspects(query, 5);
        if (!search.ok) {
          return {
            competitors: null,
            errors: [`search_failed:${search.error ?? search.status}`],
            diagnostics: { mode: "api", apiBase: api.apiBase, usedApiKey: true, diagnosticsEnabled: diagnostics }
          };
        }

        const domain = websiteToDomain(website);
        const match =
          search.prospects.find((record) => {
            const c = pickCompany(record).toLowerCase();
            const w = pickWebsite(record).toLowerCase();
            return (
              (!!company && c === company.toLowerCase()) ||
              (!!domain && w.includes(domain))
            );
          }) ?? search.prospects[0];

        targetId = match ? pickProspectId(match) : null;
      }

      if (!targetId) {
        return {
          competitors: null,
          errors: [`Prospect not found: ${[prospect_id, company, website].filter(Boolean).join(" | ")}`],
          diagnostics: { mode: "api", apiBase: api.apiBase, usedApiKey: true, diagnosticsEnabled: diagnostics }
        };
      }

      const result = await api.discoverCompetitors(targetId);
      if (!result.ok) {
        return {
          competitors: null,
          errors: [`discover_competitors_failed:${result.error ?? result.status}`],
          diagnostics: {
            mode: "api",
            apiBase: api.apiBase,
            usedApiKey: true,
            diagnosticsEnabled: diagnostics,
            prospectId: targetId,
            ...(diagnostics ? { raw: result.data } : {})
          }
        };
      }

      const competitors =
        Array.isArray(result.data.competitors) ? result.data.competitors :
        Array.isArray(result.data.items) ? result.data.items :
        result.data;

      return {
        competitors,
        errors: [],
        diagnostics: {
          mode: "api",
          apiBase: api.apiBase,
          usedApiKey: true,
          diagnosticsEnabled: diagnostics,
          prospectId: targetId
        }
      };
    } finally {
      await api.close();
    }
  }
};
```

### runtime/src/sites/prospairrow/tasks/enrich_prospects.ts

```typescript
import { z } from "zod";
import { Capability, type TaskDefinition } from "../../../framework/types.js";
import {
  clickByRoleOrText,
  ensureProspectWorkspace,
  ensureAuthenticated,
  extractIdFromText,
  findProspectRow,
  maybeCaptureDiagnostics,
  searchProspect,
  websiteToDomain
} from "./_shared.js";
import { ProspairrowApiClient, pickCompany, pickProspectId, pickWebsite } from "./_api.js";

const targetSchema = z.object({
  company: z.string().min(1),
  website: z.string().url().optional()
});

const inputSchema = z
  .object({
    prospectIds: z.array(z.string().min(1)).optional(),
    prospects: z.array(targetSchema).optional(),
    mode: z.enum(["standard", "deep"]).default("standard"),
    diagnostics: z.boolean().default(false)
  })
  .superRefine((val, ctx) => {
    if ((!val.prospectIds || val.prospectIds.length === 0) && (!val.prospects || val.prospects.length === 0)) {
      ctx.addIssue({ code: z.ZodIssueCode.custom, message: "Provide prospectIds or prospects." });
    }
  });

function resolveStatus(pageText: string): "started" | "complete" | "failed" {
  if (/failed|error|unable/i.test(pageText)) return "failed";
  if (/complete|done|enriched|ready|success/i.test(pageText)) return "complete";
  return "started";
}

async function pollEnrichmentStatus(pageTextProvider: () => Promise<string>, timeoutMs = 90000): Promise<"started" | "complete" | "failed"> {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    const text = await pageTextProvider();
    const status = resolveStatus(text);
    if (status === "complete" || status === "failed") return status;
    await new Promise((r) => setTimeout(r, 3000));
  }
  return "started";
}

export const task: TaskDefinition = {
  taskId: "enrich_prospects",
  capability: Capability.WRITE,
  description: "Trigger enrichment for prospects by id or company/website.",
  run: async (ctx, params) => {
    const parsed = inputSchema.safeParse(params ?? {});
    const errors: string[] = [];

    if (!parsed.success) {
      return { enrichment: [], errors: [parsed.error.message] };
    }

    const { prospectIds, prospects, mode, diagnostics } = parsed.data;
    const targets: Array<{ id: string | null; company: string; website?: string }> = [
      ...(prospectIds ?? []).map((id) => ({ id, company: id, website: undefined })),
      ...((prospects ?? []).map((p) => ({ id: null, company: p.company, website: p.website })))
    ];

    const apiKeySet = Boolean(String(ctx.apiKeys?.prospairrow || "").trim());
    if (apiKeySet) {
      const apiInit = await ProspairrowApiClient.fromApiKey(ctx.apiKeys?.prospairrow ?? "");
      if (!apiInit.client) {
        return { enrichment: [], errors: [apiInit.error ?? "PROSPAIRROW_API_INIT_FAILED"] };
      }

      const api = apiInit.client;
      const enrichment: Array<{ id: string | null; company: string; status: "started" | "complete" | "failed"; message?: string }> = [];
      try {
        for (const target of targets) {
          let targetId = target.id;

          if (!targetId) {
            const search = await api.searchProspects(target.company, 5);
            if (!search.ok) {
              enrichment.push({ id: null, company: target.company, status: "failed", message: `search_failed:${search.error ?? search.status}` });
              continue;
            }

            const domain = websiteToDomain(target.website);
            const match = search.prospects.find((record) => {
              const company = pickCompany(record).toLowerCase();
              const website = pickWebsite(record).toLowerCase();
              return company === target.company.toLowerCase() || (!!domain && website.includes(domain));
            }) ?? search.prospects[0];

            targetId = match ? pickProspectId(match) : null;
          }

          if (!targetId) {
            enrichment.push({ id: null, company: target.company, status: "failed", message: "Target not found via API search" });
            continue;
          }

          const enrich = await api.enrichProspect(targetId);
          if (!enrich.ok) {
            enrichment.push({ id: targetId, company: target.company, status: "failed", message: `enrich_failed:${enrich.error ?? enrich.status}` });
            continue;
          }

          const statusText = JSON.stringify(enrich.data).toLowerCase();
          const status = resolveStatus(statusText);
          enrichment.push({
            id: targetId,
            company: target.company,
            status: status === "complete" ? "complete" : "started",
            message: status === "complete" ? undefined : "Enrichment started; re-run detail extraction if async."
          });
        }

        return {
          enrichment,
          errors,
          diagnostics: {
            mode: "api",
            apiBase: api.apiBase,
            usedApiKey: true,
            diagnosticsEnabled: diagnostics,
            requestedMode: mode
          }
        };
      } finally {
        await api.close();
      }
    }

    try {
      await ctx.safeGoto(ctx.site.baseUrl);
      await ctx.page.waitForLoadState("networkidle", { timeout: 15000 }).catch(() => undefined);
      const auth = await ensureAuthenticated(ctx.page);
      if (!auth.ok) {
        return { enrichment: [], errors: [auth.error ?? "AUTH_REQUIRED"] };
      }
    } catch (error) {
      return {
        enrichment: [],
        errors: [`Failed to load site: ${error instanceof Error ? error.message : String(error)}`]
      };
    }

    const workspace = await ensureProspectWorkspace(ctx.page, ctx.site.baseUrl);
    const scope = workspace.scope;
    const enrichment: Array<{ id: string | null; company: string; status: "started" | "complete" | "failed"; message?: string }> = [];

    if (!workspace.ok) {
      errors.push(JSON.stringify({ code: workspace.reason ?? "PROSPECT_WORKSPACE_NOT_FOUND", attempts: workspace.attempts }));
      const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "enrich_prospects");
      if (diagnostics && diagnosticsPayload.context) {
        errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
      }
      return { enrichment, errors, ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {}) };
    }

    for (const target of targets) {
      const domain = websiteToDomain(target.website);
      const lookups = [target.id, domain, target.website, target.company].filter((item): item is string => Boolean(item && item.trim()));

      try {
        let row = null;
        let matchedBy: string | null = null;

        for (const lookup of lookups) {
          await searchProspect(scope, lookup);
          row = await findProspectRow(scope, lookup);
          if (row) {
            matchedBy = lookup;
            break;
          }
        }

        if (!row) {
          enrichment.push({ id: target.id, company: target.company, status: "failed", message: `Target not found in visible list: ${lookups.join(" | ")}` });
          continue;
        }

        const rowText = (await row.innerText().catch(() => "")).trim();
        const rowId = extractIdFromText(rowText) ?? target.id;

        await row.click({ timeout: 5000 });
        await ctx.page.waitForTimeout(700);

        if (mode === "deep") {
          const deepModeClick = await clickByRoleOrText(scope, ["Deep", "Deep Enrichment", "Advanced"]);
          if (!deepModeClick.ok) errors.push(JSON.stringify({ code: "DEEP_MODE_NOT_FOUND", company: target.company, attempts: deepModeClick.attempts }));
        }

        const enrichClick = await clickByRoleOrText(scope, ["Run Enrichment", "Enrich", "Refresh Data", "Refresh", "Update", "Find Contacts"]);
        if (!enrichClick.ok) {
          enrichment.push({ id: rowId, company: target.company, status: "failed", message: `Selector path failed (${matchedBy ?? "unknown match"}): ${enrichClick.error}` });
          errors.push(JSON.stringify({ code: "ENRICH_ACTION_NOT_FOUND", company: target.company, attempts: enrichClick.attempts }));
          continue;
        }

        const status = await pollEnrichmentStatus(async () => scope.locator("body").innerText());
        enrichment.push({ id: rowId, company: target.company, status, message: status === "started" ? "Enrichment started; status appears async/pending." : undefined });
      } catch (error) {
        enrichment.push({ id: target.id, company: target.company, status: "failed", message: error instanceof Error ? error.message : String(error) });
      }
    }

    const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "enrich_prospects");
    if (diagnostics && diagnosticsPayload.context) {
      errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
    }

    return { enrichment, errors, ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {}) };
  }
};
```

### runtime/src/sites/prospairrow/tasks/extract_prospects.ts

```typescript
import { z } from "zod";
import { Capability, type TaskDefinition } from "../../../framework/types.js";
import { ensureAuthenticated, ensureProspectWorkspace, extractIdFromText, maybeCaptureDiagnostics } from "./_shared.js";
import { ProspairrowApiClient, pickCompany, pickProspectId, pickWebsite } from "./_api.js";

const inputSchema = z.object({
  limit: z.number().int().positive().max(200).default(50),
  diagnostics: z.boolean().default(false)
});

interface ProspectContact {
  name?: string;
  title?: string;
  linkedin?: string;
  email?: string;
}

interface ProspectRecord {
  id?: string | null;
  company?: string;
  website?: string;
  location?: string;
  industry?: string;
  notes?: string;
  contacts: ProspectContact[];
}

function strip(value: string): string {
  return value.replace(/\s+/g, " ").trim();
}

function pickByRegex(text: string, regex: RegExp): string | undefined {
  const match = text.match(regex);
  return match?.[1] ? strip(match[1]) : undefined;
}

function parseContacts(text: string): ProspectContact[] {
  const contacts: ProspectContact[] = [];
  const lines = text.split("\n").map((line) => line.trim()).filter(Boolean);

  for (let i = 0; i < lines.length; i += 1) {
    const line = lines[i] ?? "";
    if (!/@|linkedin|contact|manager|director|vp|chief|owner/i.test(line)) continue;

    const email = line.match(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/i)?.[0];
    const linkedin = line.match(/https?:\/\/[^\s]*linkedin\.com[^\s]*/i)?.[0];
    const title = lines[i + 1] && !/@|https?:\/\//i.test(lines[i + 1]) ? lines[i + 1] : undefined;

    contacts.push({ name: line.split("|")[0]?.trim(), title, linkedin, email });
    if (contacts.length >= 10) break;
  }

  return contacts;
}

function parseProspectText(text: string): ProspectRecord {
  const lines = text.split("\n").map((line) => line.trim()).filter(Boolean);
  const website = text.match(/https?:\/\/[^\s]+/i)?.[0];

  return {
    id: extractIdFromText(text),
    company: lines[0],
    website,
    location: pickByRegex(text, /location\s*:?\s*([^\n]+)/i) ?? lines.find((line) => /,\s*[A-Z]{2}$/.test(line)),
    industry: pickByRegex(text, /industry\s*:?\s*([^\n]+)/i),
    notes: pickByRegex(text, /notes?\s*:?\s*([^\n]+)/i),
    contacts: parseContacts(text)
  };
}

export const task: TaskDefinition = {
  taskId: "extract_prospects",
  capability: Capability.READ_ONLY,
  description: "Extract visible prospects and detail panel data from Prospairrow.",
  run: async (ctx, params) => {
    const parsed = inputSchema.safeParse(params ?? {});
    const errors: string[] = [];

    if (!parsed.success) {
      return {
        run_id: ctx.runId,
        timestamp: new Date().toISOString(),
        site: "prospairrow",
        task: "extract_prospects",
        prospects: [],
        errors: [parsed.error.message]
      };
    }

    const { limit, diagnostics } = parsed.data;
    const prospects: ProspectRecord[] = [];

    const apiKeySet = Boolean(String(ctx.apiKeys?.prospairrow || "").trim());
    if (apiKeySet) {
      const apiInit = await ProspairrowApiClient.fromApiKey(ctx.apiKeys?.prospairrow ?? "");
      if (!apiInit.client) {
        return {
          run_id: ctx.runId,
          timestamp: new Date().toISOString(),
          site: "prospairrow",
          task: "extract_prospects",
          prospects,
          errors: [apiInit.error ?? "PROSPAIRROW_API_INIT_FAILED"]
        };
      }

      const api = apiInit.client;
      try {
        const list = await api.listProspects(limit);
        if (!list.ok) {
          errors.push(`api_list_failed:${list.error ?? list.status}`);
        } else {
          for (const item of list.prospects.slice(0, limit)) {
            const rec = item as Record<string, unknown>;
            prospects.push({
              id: pickProspectId(rec),
              company: pickCompany(rec),
              website: pickWebsite(rec),
              location: String(rec.location || "").trim() || undefined,
              industry: String(rec.industry || "").trim() || undefined,
              notes: String(rec.notes || "").trim() || undefined,
              contacts: []
            });
          }
        }

        return {
          run_id: ctx.runId,
          timestamp: new Date().toISOString(),
          site: "prospairrow",
          task: "extract_prospects",
          prospects,
          errors,
          diagnostics: {
            mode: "api",
            apiBase: api.apiBase,
            usedApiKey: true,
            diagnosticsEnabled: diagnostics
          }
        };
      } finally {
        await api.close();
      }
    }

    try {
      await ctx.safeGoto(ctx.site.baseUrl);
      await ctx.page.waitForLoadState("networkidle", { timeout: 15000 }).catch(() => undefined);
      const auth = await ensureAuthenticated(ctx.page);
      if (!auth.ok) {
        return {
          run_id: ctx.runId,
          timestamp: new Date().toISOString(),
          site: "prospairrow",
          task: "extract_prospects",
          prospects,
          errors: [auth.error ?? "AUTH_REQUIRED"]
        };
      }
    } catch (error) {
      errors.push(`Failed to load interface: ${error instanceof Error ? error.message : String(error)}`);
      return {
        run_id: ctx.runId,
        timestamp: new Date().toISOString(),
        site: "prospairrow",
        task: "extract_prospects",
        prospects,
        errors
      };
    }

    const workspace = await ensureProspectWorkspace(ctx.page, ctx.site.baseUrl);
    const scope = workspace.scope;
    if (!workspace.ok) {
      errors.push(JSON.stringify({ code: workspace.reason ?? "PROSPECT_WORKSPACE_NOT_FOUND", attempts: workspace.attempts }));
      const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "extract_prospects");
      if (diagnostics && diagnosticsPayload.context) {
        errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
      }
      return {
        run_id: ctx.runId,
        timestamp: new Date().toISOString(),
        site: "prospairrow",
        task: "extract_prospects",
        prospects,
        errors,
        ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {})
      };
    }

    const rowCandidates = [
      scope.getByRole("row"),
      scope.getByRole("listitem"),
      scope.locator("[data-testid*='prospect']"),
      scope.locator("[aria-label*='prospect']"),
      scope.locator("article, [role='article'], [role='gridcell']")
    ];

    let rows = rowCandidates[0];
    let selectedSource = "getByRole(row)";
    let selectedCount = 0;

    for (let i = 0; i < rowCandidates.length; i += 1) {
      const count = await rowCandidates[i].count();
      if (count > selectedCount) {
        rows = rowCandidates[i];
        selectedCount = count;
        selectedSource = ["getByRole(row)", "getByRole(listitem)", "data-testid prospect", "aria-label prospect", "article/gridcell"][i] ?? "unknown";
      }
    }

    if (selectedCount === 0) {
      errors.push("Selector path failed for rows: no row/list/card containers found.");
      const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "extract_prospects");
      if (diagnostics && diagnosticsPayload.context) {
        errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
      }
      return {
        run_id: ctx.runId,
        timestamp: new Date().toISOString(),
        site: "prospairrow",
        task: "extract_prospects",
        prospects,
        errors,
        ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {})
      };
    }

    const total = Math.min(selectedCount, limit);

    for (let i = 0; i < total; i += 1) {
      const row = rows.nth(i);
      try {
        const rowText = strip((await row.innerText().catch(() => "")) || "");
        if (!rowText) continue;

        await row.click({ timeout: 3000 }).catch(() => undefined);
        await ctx.page.waitForTimeout(500);

        const detailText = strip((await scope.locator("body").innerText().catch(() => "")) || "");
        prospects.push(parseProspectText(detailText || rowText));
      } catch (error) {
        errors.push(`Row ${i + 1}: ${error instanceof Error ? error.message : String(error)}`);
      }
    }

    if (prospects.length === 0) {
      errors.push(`Prospect containers were found (${selectedSource}) but no parseable records were extracted.`);
    }

    const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "extract_prospects");
    if (diagnostics && diagnosticsPayload.context) {
      errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
    }

    return {
      run_id: ctx.runId,
      timestamp: new Date().toISOString(),
      site: "prospairrow",
      task: "extract_prospects",
      prospects,
      errors,
      ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {})
    };
  }
};
```

### runtime/src/sites/prospairrow/tasks/generate_content_marketing.ts

```typescript
import { z } from "zod";
import { Capability, type TaskDefinition } from "../../../framework/types.js";
import { ProspairrowApiClient } from "./_api.js";

const inputSchema = z.object({
  positioning_intensity: z.number().finite().default(6),
  diagnostics: z.boolean().default(false)
});

export const task: TaskDefinition = {
  taskId: "generate_content_marketing",
  capability: Capability.WRITE,
  description: "Generate Prospairrow content marketing output.",
  run: async (ctx, params) => {
    const parsed = inputSchema.safeParse(params ?? {});
    if (!parsed.success) {
      return { content_marketing: null, errors: [parsed.error.message] };
    }

    const { positioning_intensity, diagnostics } = parsed.data;
    const apiInit = await ProspairrowApiClient.fromApiKey(ctx.apiKeys?.prospairrow ?? "");
    if (!apiInit.client) {
      return { content_marketing: null, errors: [apiInit.error ?? "PROSPAIRROW_API_INIT_FAILED"] };
    }

    const api = apiInit.client;
    try {
      const result = await api.generateContentMarketing(positioning_intensity);
      if (!result.ok) {
        return {
          content_marketing: null,
          errors: [`generate_failed:${result.error ?? result.status}`],
          diagnostics: {
            mode: "api",
            apiBase: api.apiBase,
            usedApiKey: true,
            diagnosticsEnabled: diagnostics
          }
        };
      }

      return {
        content_marketing: result.data,
        errors: [],
        diagnostics: {
          mode: "api",
          apiBase: api.apiBase,
          usedApiKey: true,
          diagnosticsEnabled: diagnostics
        }
      };
    } finally {
      await api.close();
    }
  }
};
```

### runtime/src/sites/prospairrow/tasks/get_prospect_detail.ts

```typescript
import { z } from "zod";
import { Capability, type TaskDefinition } from "../../../framework/types.js";
import {
  clickByRoleOrText,
  ensureProspectWorkspace,
  ensureAuthenticated,
  extractIdFromText,
  findProspectRow,
  maybeCaptureDiagnostics,
  searchProspect,
  websiteToDomain
} from "./_shared.js";
import { ProspairrowApiClient, pickCompany, pickProspectId, pickWebsite } from "./_api.js";

const inputSchema = z
  .object({
    id: z.string().optional(),
    company: z.string().optional(),
    website: z.string().url().optional(),
    diagnostics: z.boolean().default(false)
  })
  .superRefine((val, ctx) => {
    if (!val.id && !val.company && !val.website) {
      ctx.addIssue({ code: z.ZodIssueCode.custom, message: "Provide id, company, or website." });
    }
  });

function pickText(pageText: string, regex: RegExp): string | undefined {
  return pageText.match(regex)?.[1]?.trim();
}

export const task: TaskDefinition = {
  taskId: "get_prospect_detail",
  capability: Capability.READ_ONLY,
  description: "Retrieve detailed fields for a single prospect.",
  run: async (ctx, params) => {
    const parsed = inputSchema.safeParse(params ?? {});
    const errors: string[] = [];

    if (!parsed.success) {
      return { prospect: null, errors: [parsed.error.message] };
    }

    const { id, company, website, diagnostics } = parsed.data;
    const domain = websiteToDomain(website);
    const queries = [id, domain, website, company].filter((item): item is string => Boolean(item && item.trim()));

    const apiKeySet = Boolean(String(ctx.apiKeys?.prospairrow || "").trim());
    if (apiKeySet) {
      const apiInit = await ProspairrowApiClient.fromApiKey(ctx.apiKeys?.prospairrow ?? "");
      if (!apiInit.client) {
        return { prospect: null, errors: [apiInit.error ?? "PROSPAIRROW_API_INIT_FAILED"] };
      }

      const api = apiInit.client;
      try {
        let targetId = id ?? null;

        if (!targetId && company) {
          const search = await api.searchProspects(company, 5);
          if (!search.ok) {
            return { prospect: null, errors: [`search_failed:${search.error ?? search.status}`] };
          }

          const match = search.prospects.find((record) => {
            const c = pickCompany(record).toLowerCase();
            const w = pickWebsite(record).toLowerCase();
            return (!!company && c === company.toLowerCase()) || (!!domain && w.includes(domain));
          }) ?? search.prospects[0];

          targetId = match ? pickProspectId(match) : null;
        }

        if (!targetId) {
          return { prospect: null, errors: [`Prospect not found via API search: ${queries.join(" | ")}`] };
        }

        const detail = await api.getProspect(targetId);
        if (!detail.ok) {
          return { prospect: null, errors: [`detail_failed:${detail.error ?? detail.status}`] };
        }

        const [intel, strategy] = await Promise.all([
          api.getBusinessIntelligence(targetId),
          api.getSalesStrategy(targetId)
        ]);

        const d = detail.data;
        const prospect = {
          id: targetId,
          company: String(d.company || d.company_name || company || "").trim() || undefined,
          website: String(d.website || d.company_website || website || "").trim() || undefined,
          location: String(d.location || "").trim() || undefined,
          industry: String(d.industry || "").trim() || undefined,
          size: String(d.size || d.company_size || "").trim() || undefined,
          notes: String(d.notes || "").trim() || undefined,
          enrichment_status: d.enrichment_status,
          enrichment_summary: d.enrichment_summary,
          business_intelligence: intel.ok ? intel.data : null,
          sales_strategy: strategy.ok ? strategy.data : null
        };

        return {
          prospect,
          errors,
          diagnostics: {
            mode: "api",
            apiBase: api.apiBase,
            usedApiKey: true,
            diagnosticsEnabled: diagnostics
          }
        };
      } finally {
        await api.close();
      }
    }

    try {
      await ctx.safeGoto(ctx.site.baseUrl);
      await ctx.page.waitForLoadState("networkidle", { timeout: 15000 }).catch(() => undefined);
      const auth = await ensureAuthenticated(ctx.page);
      if (!auth.ok) {
        return { prospect: null, errors: [auth.error ?? "AUTH_REQUIRED"] };
      }

      const workspace = await ensureProspectWorkspace(ctx.page, ctx.site.baseUrl);
      const scope = workspace.scope;

      if (!workspace.ok) {
        errors.push(JSON.stringify({ code: workspace.reason ?? "PROSPECT_WORKSPACE_NOT_FOUND", attempts: workspace.attempts }));
        const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "get_prospect_detail");
        if (diagnostics && diagnosticsPayload.context) {
          errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
        }

        return {
          prospect: null,
          errors,
          ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {})
        };
      }

      let row = null;
      for (const query of queries) {
        await searchProspect(scope, query);
        row = await findProspectRow(scope, query);
        if (row) break;
      }

      if (!row) {
        const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "get_prospect_detail");
        if (diagnostics && diagnosticsPayload.context) {
          errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
        }

        return {
          prospect: null,
          errors: [`Prospect not found in visible list: ${queries.join(" | ")}`],
          ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {})
        };
      }

      await row.click({ timeout: 5000 });
      await ctx.page.waitForTimeout(700);

      const panelOpen = await clickByRoleOrText(scope, ["Details", "View", "Open", "Profile"]);
      if (!panelOpen.ok) {
        errors.push(JSON.stringify({ code: "DETAIL_PANEL_FALLBACK", attempts: panelOpen.attempts }));
      }

      const pageText = await scope.locator("body").innerText();
      const sizeMatch = pageText.match(/(?:headcount|size|employees?)\s*:?\s*([^\n]+)/i);
      const techStack = pageText.match(/(?:tech stack|technology|tools?)\s*:?\s*([^\n]+)/i)?.[1]?.trim();
      const contacts = (pageText.match(/linkedin|@/gi) ?? []).length;

      const prospect = {
        id: extractIdFromText(pageText) ?? id ?? null,
        company: company ?? pickText(pageText, /company\s*:?\s*([^\n]+)/i) ?? undefined,
        website: website ?? pickText(pageText, /(https?:\/\/[^\s]+)/i) ?? undefined,
        location: pickText(pageText, /location\s*:?\s*([^\n]+)/i),
        industry: pickText(pageText, /industry\s*:?\s*([^\n]+)/i),
        size: sizeMatch?.[1]?.trim(),
        notes: pickText(pageText, /notes?\s*:?\s*([^\n]+)/i),
        techStack,
        contactsFound: contacts
      };

      const diagnosticsPayload = await maybeCaptureDiagnostics(ctx.page, scope, diagnostics, ctx.runId, "get_prospect_detail");
      if (diagnostics && diagnosticsPayload.context) {
        errors.push(JSON.stringify({ code: "DIAGNOSTICS_CONTEXT", context: diagnosticsPayload.context }));
      }

      return {
        prospect,
        errors,
        ...(diagnosticsPayload.screenshot ? { diagnostics: diagnosticsPayload } : {})
      };
    } catch (error) {
      return { prospect: null, errors: [error instanceof Error ? error.message : String(error)] };
    }
  }
};
```

### runtime/src/sites/reddit/site.json

```json
{
  "baseUrl": "https://www.reddit.com",
  "allowedHosts": ["reddit.com", "www.reddit.com"],
  "capabilities": ["READ_ONLY"]
}
```

### runtime/src/sites/reddit/tasks/extract_thread.ts

```typescript
import { Capability, type TaskDefinition } from "../../../framework/types.js";

export const task: TaskDefinition = {
  taskId: "extract_thread",
  capability: Capability.READ_ONLY,
  description: "Stub task for extracting a Reddit thread.",
  run: async (ctx) => {
    return {
      run_id: ctx.runId,
      timestamp: new Date().toISOString(),
      site: "reddit",
      task: "extract_thread",
      thread: null,
      comments: [],
      errors: []
    };
  }
};
```

### runtime/src/sites/wordpress/site.json

```json
{
  "baseUrl": "https://yourwordpress.com",
  "allowedHosts": ["yourwordpress.com"],
  "capabilities": ["READ_ONLY"]
}
```

### runtime/src/sites/wordpress/tasks/list_posts.ts

```typescript
import { Capability, type TaskDefinition } from "../../../framework/types.js";

export const task: TaskDefinition = {
  taskId: "list_posts",
  capability: Capability.READ_ONLY,
  description: "Stub task for listing WordPress posts.",
  run: async (ctx) => {
    return {
      run_id: ctx.runId,
      timestamp: new Date().toISOString(),
      site: "wordpress",
      task: "list_posts",
      posts: [],
      errors: []
    };
  }
};
```

### runtime/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "resolveJsonModule": true,
    "types": ["node"]
  },
  "include": ["src/**/*.ts"]
}
```

### scripts/install-runtime.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RUNTIME_DIR="${WEBSITES_MCP_DIR:-$HOME/.openclaw/runtime/websites-mcp}"
RUNTIME_SRC="$SKILL_DIR/runtime"

if [[ ! -d "$RUNTIME_SRC" ]]; then
  echo "Runtime source not found at: $RUNTIME_SRC" >&2
  echo "Ensure the skill was installed correctly." >&2
  exit 1
fi

echo "Installing runtime from skill package..."
echo "  Source : $RUNTIME_SRC"
echo "  Target : $RUNTIME_DIR"

mkdir -p "$RUNTIME_DIR"
cp -r "$RUNTIME_SRC/." "$RUNTIME_DIR/"

cd "$RUNTIME_DIR"
echo "Installing dependencies..."
npm install --ignore-scripts

echo
echo "Runtime ready at: $RUNTIME_DIR"
echo "Next: configure ~/.openclaw/openclaw.json per docs/CONFIGURATION.md"
echo "Then run: PROSPAIRROW_API_KEY='...' npm run mcp:writes"
```

