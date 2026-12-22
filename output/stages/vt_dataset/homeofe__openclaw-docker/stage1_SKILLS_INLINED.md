---
name: openclaw-docker
description: "Manage Docker containers and Compose projects via OpenClaw tools"
---

# @elvatis_com/openclaw-docker

OpenClaw plugin for Docker container operations and Docker Compose project control.

## Features

- Docker daemon connection via unix socket or TCP
- Optional TLS for remote daemon access
- Read and write container tools
- Docker Compose integration via `docker compose` CLI
- Safety controls with `readOnly` and `allowedOperations`
- Configurable command timeout

## Prerequisites

- **Docker Engine** installed and running on the host
- **Docker CLI** (`docker` command) available in PATH (required for Compose operations)
- Access to the Docker socket (`/var/run/docker.sock`) or a remote Docker daemon via TCP

## Installation

```bash
npm install @elvatis_com/openclaw-docker
```

## Security Notes

- **Use `readOnly: true`** if you only need observation (ps, logs, inspect). This limits the blast radius.
- **TLS keys:** If using TCP with TLS, keep your PEM files protected. Only configure trusted certificate paths.
- **Compose directories:** The plugin runs `docker compose` commands in whichever directories you configure as `composeProjects`. Only configure trusted project paths.
- **Least privilege:** Run the plugin in an environment with minimal Docker permissions when possible.

## Configuration

### Local socket (default)

```json
{
  "plugins": {
    "openclaw-docker": {
      "socketPath": "/var/run/docker.sock",
      "readOnly": false,
      "allowedOperations": ["ps", "logs", "inspect", "start", "stop", "restart", "compose_up", "compose_down"],
      "composeProjects": [
        { "name": "aegis", "path": "/opt/aegis" }
      ],
      "timeoutMs": 15000
    }
  }
}
```

### Remote Docker daemon with TLS

```json
{
  "plugins": {
    "openclaw-docker": {
      "host": "10.0.0.20",
      "port": 2376,
      "tls": {
        "caPath": "/etc/openclaw/docker/ca.pem",
        "certPath": "/etc/openclaw/docker/cert.pem",
        "keyPath": "/etc/openclaw/docker/key.pem",
        "rejectUnauthorized": true
      },
      "readOnly": true,
      "composeProjects": []
    }
  }
}
```

## Available Tools

- `docker_ps`
- `docker_logs`
- `docker_inspect`
- `docker_start`
- `docker_stop`
- `docker_restart`
- `docker_compose_up`
- `docker_compose_down`

## Usage Examples

- "List all running containers"
- "Show the last 200 lines from api-gateway logs"
- "Inspect redis container"
- "Restart identity-service"
- "Bring aegis compose project up"

## Safety and Permissions

- `readOnly: true` allows only `ps`, `logs`, and `inspect`
- `allowedOperations` limits which tools can be executed
- Compose operations are limited to projects in `composeProjects`
- Commands use timeout protection via `timeoutMs`

## Development

```bash
npm install
npm run build
npm test
```

## License

MIT

## [Additional Markdown]

### README.md

# @elvatis_com/openclaw-docker

OpenClaw plugin for Docker container operations and Docker Compose project control.

## Features

- Docker daemon connection via unix socket or TCP
- Optional TLS for remote daemon access
- Read and write container tools
- Docker Compose integration via `docker compose` CLI
- Safety controls with `readOnly` and `allowedOperations`
- Configurable command timeout

## Prerequisites

- **Docker Engine** installed and running on the host
- **Docker CLI** (`docker` command) available in PATH (required for Compose operations)
- Access to the Docker socket (`/var/run/docker.sock`) or a remote Docker daemon via TCP

## Installation

```bash
npm install @elvatis_com/openclaw-docker
```

## Security Notes

- **Use `readOnly: true`** if you only need observation (ps, logs, inspect). This limits the blast radius.
- **TLS keys:** If using TCP with TLS, keep your PEM files protected. Only configure trusted certificate paths.
- **Compose directories:** The plugin runs `docker compose` commands in whichever directories you configure as `composeProjects`. Only configure trusted project paths.
- **Least privilege:** Run the plugin in an environment with minimal Docker permissions when possible.

## Configuration

### Local socket (default)

```json
{
  "plugins": {
    "openclaw-docker": {
      "socketPath": "/var/run/docker.sock",
      "readOnly": false,
      "allowedOperations": ["ps", "logs", "inspect", "start", "stop", "restart", "compose_up", "compose_down"],
      "composeProjects": [
        { "name": "aegis", "path": "/opt/aegis" }
      ],
      "timeoutMs": 15000
    }
  }
}
```

### Remote Docker daemon with TLS

```json
{
  "plugins": {
    "openclaw-docker": {
      "host": "10.0.0.20",
      "port": 2376,
      "tls": {
        "caPath": "/etc/openclaw/docker/ca.pem",
        "certPath": "/etc/openclaw/docker/cert.pem",
        "keyPath": "/etc/openclaw/docker/key.pem",
        "rejectUnauthorized": true
      },
      "readOnly": true,
      "composeProjects": []
    }
  }
}
```

## Available Tools

- `docker_ps`
- `docker_logs`
- `docker_inspect`
- `docker_start`
- `docker_stop`
- `docker_restart`
- `docker_compose_up`
- `docker_compose_down`

## Usage Examples

- "List all running containers"
- "Show the last 200 lines from api-gateway logs"
- "Inspect redis container"
- "Restart identity-service"
- "Bring aegis compose project up"

## Safety and Permissions

- `readOnly: true` allows only `ps`, `logs`, and `inspect`
- `allowedOperations` limits which tools can be executed
- Compose operations are limited to projects in `composeProjects`
- Commands use timeout protection via `timeoutMs`

## Development

```bash
npm install
npm run build
npm test
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "homeofe",
  "slug": "openclaw-docker",
  "displayName": "OpenClaw Docker",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771953505835,
    "commit": "https://github.com/openclaw/skills/commit/94c23230623327a582be64a4e4788360d0295628"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771857309214,
      "commit": "https://github.com/openclaw/skills/commit/e65d3312f904b12f6eeaaa13a529a1c343b2ec56"
    }
  ]
}
```

### jest.config.cjs

```
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  roots: ['<rootDir>/test'],
  collectCoverageFrom: ['src/**/*.ts']
};
```

### openclaw.plugin.json

```json
{
  "id": "openclaw-docker",
  "name": "Docker",
  "description": "Manage Docker containers and Compose projects via OpenClaw tools",
  "version": "0.1.2",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "socketPath": {
        "type": "string",
        "default": "/var/run/docker.sock",
        "description": "Unix socket path for local Docker daemon"
      },
      "host": {
        "type": "string",
        "description": "Remote Docker daemon host"
      },
      "port": {
        "type": "number",
        "default": 2376,
        "description": "Remote Docker daemon port"
      },
      "tls": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "caPath": { "type": "string" },
          "certPath": { "type": "string" },
          "keyPath": { "type": "string" },
          "rejectUnauthorized": { "type": "boolean", "default": true }
        }
      },
      "readOnly": {
        "type": "boolean",
        "default": false,
        "description": "If true, only read operations are allowed"
      },
      "allowedOperations": {
        "type": "array",
        "items": {
          "type": "string",
          "enum": [
            "ps",
            "logs",
            "inspect",
            "start",
            "stop",
            "restart",
            "compose_up",
            "compose_down"
          ]
        }
      },
      "composeProjects": {
        "type": "array",
        "default": [],
        "items": {
          "type": "object",
          "additionalProperties": false,
          "required": ["name", "path"],
          "properties": {
            "name": { "type": "string" },
            "path": { "type": "string" }
          }
        }
      },
      "timeoutMs": {
        "type": "number",
        "default": 15000,
        "minimum": 1000
      }
    }
  }
}
```

### package.json

```json
{
  "name": "@elvatis_com/openclaw-docker",
  "version": "0.1.2",
  "description": "OpenClaw plugin — Docker container management: list, logs, start/stop, Compose stacks",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "jest"
  },
  "keywords": ["openclaw", "openclaw-plugin", "docker", "containers", "devops"],
  "author": "Elvatis <hello@example.invalid>",
  "license": "MIT",
  "dependencies": {
    "dockerode": "^4.0.0"
  },
  "devDependencies": {
    "typescript": "^5.0.0",
    "@types/node": "^20.0.0",
    "@types/dockerode": "^3.3.0",
    "jest": "^29.0.0",
    "@types/jest": "^29.0.0",
    "ts-jest": "^29.0.0"
  }
}
```

### src/compose.ts

```typescript
import { execFile } from "node:child_process";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

export async function runComposeCommand(
  projectPath: string,
  args: string[],
  timeoutMs: number
): Promise<{ stdout: string; stderr: string }> {
  const cmdArgs = ["compose", ...args];

  try {
    const result = await execFileAsync("docker", cmdArgs, {
      cwd: projectPath,
      timeout: timeoutMs,
      maxBuffer: 1024 * 1024 * 4
    });
    return {
      stdout: result.stdout ?? "",
      stderr: result.stderr ?? ""
    };
  } catch (error) {
    const err = error as Error & { stdout?: string; stderr?: string };
    throw new Error(
      `Compose command failed (${cmdArgs.join(" ")}): ${err.message}\n${err.stderr ?? ""}`.trim()
    );
  }
}
```

### src/config.ts

```typescript
import { readFileSync } from "node:fs";
import { ComposeProjectConfig, PluginConfig } from "./types";

const DEFAULT_ALLOWED_READ_ONLY = ["ps", "logs", "inspect"] as const;

function loadPemIfSet(path?: string): string | undefined {
  if (!path) {
    return undefined;
  }
  return readFileSync(path, "utf8");
}

function isValidComposeProjects(value: unknown): value is ComposeProjectConfig[] {
  if (!Array.isArray(value)) {
    return false;
  }
  return value.every(
    (entry) =>
      typeof entry === "object" &&
      entry !== null &&
      typeof (entry as { name?: unknown }).name === "string" &&
      typeof (entry as { path?: unknown }).path === "string"
  );
}

export function normalizeConfig(raw: unknown): PluginConfig {
  const input = (raw ?? {}) as Record<string, unknown>;

  const socketPath =
    typeof input.socketPath === "string" && input.socketPath.trim().length > 0
      ? input.socketPath
      : "/var/run/docker.sock";

  const host = typeof input.host === "string" ? input.host : undefined;
  const port = typeof input.port === "number" ? input.port : undefined;
  const readOnly = input.readOnly === true;
  const timeoutMs =
    typeof input.timeoutMs === "number" && input.timeoutMs > 0 ? input.timeoutMs : 15000;

  const allowedOperations = Array.isArray(input.allowedOperations)
    ? (input.allowedOperations.filter((x) => typeof x === "string") as PluginConfig["allowedOperations"])
    : undefined;

  const composeProjects = isValidComposeProjects(input.composeProjects)
    ? input.composeProjects
    : [];

  const tlsInput =
    typeof input.tls === "object" && input.tls !== null
      ? (input.tls as Record<string, unknown>)
      : undefined;

  const tls = tlsInput
    ? {
        caPath: typeof tlsInput.caPath === "string" ? tlsInput.caPath : undefined,
        certPath: typeof tlsInput.certPath === "string" ? tlsInput.certPath : undefined,
        keyPath: typeof tlsInput.keyPath === "string" ? tlsInput.keyPath : undefined,
        rejectUnauthorized:
          typeof tlsInput.rejectUnauthorized === "boolean"
            ? tlsInput.rejectUnauthorized
            : undefined
      }
    : undefined;

  return {
    socketPath,
    host,
    port,
    tls,
    readOnly,
    allowedOperations: readOnly
      ? [...DEFAULT_ALLOWED_READ_ONLY]
      : (allowedOperations as PluginConfig["allowedOperations"]),
    composeProjects,
    timeoutMs
  };
}

export function resolveTlsMaterial(config: PluginConfig): {
  ca?: string;
  cert?: string;
  key?: string;
  rejectUnauthorized?: boolean;
} {
  if (!config.tls) {
    return {};
  }

  return {
    ca: loadPemIfSet(config.tls.caPath),
    cert: loadPemIfSet(config.tls.certPath),
    key: loadPemIfSet(config.tls.keyPath),
    rejectUnauthorized: config.tls.rejectUnauthorized
  };
}
```

### src/dockerClient.ts

```typescript
import Docker from "dockerode";
import { PluginConfig } from "./types";
import { resolveTlsMaterial } from "./config";

export function createDockerClient(config: PluginConfig): Docker {
  const tls = resolveTlsMaterial(config);

  if (config.host && config.port) {
    return new Docker({
      host: config.host,
      port: config.port,
      ca: tls.ca,
      cert: tls.cert,
      key: tls.key,
      protocol: tls.ca || tls.cert || tls.key ? "https" : "http"
    });
  }

  return new Docker({ socketPath: config.socketPath });
}
```

### src/guards.ts

```typescript
import { DockerOperation, PluginConfig } from "./types";

const READ_ONLY_ALLOWED: DockerOperation[] = ["ps", "logs", "inspect"];

export function assertOperationAllowed(operation: DockerOperation, config: PluginConfig): void {
  if (config.readOnly && !READ_ONLY_ALLOWED.includes(operation)) {
    throw new Error(`Operation '${operation}' is blocked in readOnly mode.`);
  }

  if (Array.isArray(config.allowedOperations) && config.allowedOperations.length > 0) {
    if (!config.allowedOperations.includes(operation)) {
      throw new Error(`Operation '${operation}' is not listed in allowedOperations.`);
    }
  }
}
```

### src/index.ts

```typescript
import { normalizeConfig } from "./config";
import { createDockerClient } from "./dockerClient";
import { createTools } from "./tools";

interface OpenClawApi {
  config?: unknown;
  registerTool?: (name: string, handler: (input: unknown) => Promise<unknown>) => void;
  tool?: (name: string, handler: (input: unknown) => Promise<unknown>) => void;
}

export default function init(api: OpenClawApi): void {
  const config = normalizeConfig(api.config);
  const docker = createDockerClient(config);
  const tools = createTools({ docker, config });

  const register = api.registerTool ?? api.tool;

  if (!register) {
    throw new Error("OpenClaw API does not expose registerTool/tool.");
  }

  register("docker_ps", async (input) => tools.docker_ps(input as { all?: boolean }));
  register("docker_logs", async (input) =>
    tools.docker_logs(input as { containerId: string; tail?: number })
  );
  register("docker_inspect", async (input) =>
    tools.docker_inspect(input as { containerId: string })
  );
  register("docker_start", async (input) => tools.docker_start(input as { containerId: string }));
  register("docker_stop", async (input) =>
    tools.docker_stop(input as { containerId: string; timeout?: number })
  );
  register("docker_restart", async (input) =>
    tools.docker_restart(input as { containerId: string; timeout?: number })
  );
  register("docker_compose_up", async (input) =>
    tools.docker_compose_up(input as { project: string; detached?: boolean })
  );
  register("docker_compose_down", async (input) =>
    tools.docker_compose_down(input as { project: string; volumes?: boolean })
  );
}

export { createTools } from "./tools";
export { normalizeConfig } from "./config";
export { assertOperationAllowed } from "./guards";
```

### src/tools.ts

```typescript
import Docker from "dockerode";
import { runComposeCommand } from "./compose";
import { assertOperationAllowed } from "./guards";
import { DockerOperation, PluginConfig } from "./types";

interface ToolDeps {
  docker: Docker;
  config: PluginConfig;
  composeRunner?: typeof runComposeCommand;
}

interface ToolMap {
  docker_ps: (input?: { all?: boolean }) => Promise<unknown>;
  docker_logs: (input: { containerId: string; tail?: number }) => Promise<unknown>;
  docker_inspect: (input: { containerId: string }) => Promise<unknown>;
  docker_start: (input: { containerId: string }) => Promise<unknown>;
  docker_stop: (input: { containerId: string; timeout?: number }) => Promise<unknown>;
  docker_restart: (input: { containerId: string; timeout?: number }) => Promise<unknown>;
  docker_compose_up: (input: { project: string; detached?: boolean }) => Promise<unknown>;
  docker_compose_down: (input: { project: string; volumes?: boolean }) => Promise<unknown>;
}

function guard(op: DockerOperation, config: PluginConfig): void {
  assertOperationAllowed(op, config);
}

function requiredContainer(input: { containerId?: string }): string {
  if (!input.containerId || input.containerId.trim() === "") {
    throw new Error("containerId is required.");
  }
  return input.containerId;
}

function resolveProjectPath(config: PluginConfig, name: string): string {
  const project = config.composeProjects.find((entry) => entry.name === name);
  if (!project) {
    throw new Error(`Unknown compose project '${name}'.`);
  }
  return project.path;
}

export function createTools({ docker, config, composeRunner = runComposeCommand }: ToolDeps): ToolMap {
  return {
    async docker_ps(input) {
      guard("ps", config);
      try {
        const containers = await docker.listContainers({ all: input?.all ?? false });
        return containers.map((c) => ({
          id: c.Id,
          name: c.Names?.[0]?.replace(/^\//, "") ?? "",
          image: c.Image,
          state: c.State,
          status: c.Status
        }));
      } catch (error) {
        throw new Error(`Failed to list containers: ${(error as Error).message}`);
      }
    },

    async docker_logs(input) {
      guard("logs", config);
      const containerId = requiredContainer(input);

      try {
        const container = docker.getContainer(containerId);
        const tail = input.tail ?? 100;
        const data = await container.logs({
          stdout: true,
          stderr: true,
          tail,
          timestamps: false
        });

        const text = Buffer.isBuffer(data) ? data.toString("utf8") : String(data);
        return { containerId, tail, logs: text };
      } catch (error) {
        throw new Error(`Failed to get logs for '${containerId}': ${(error as Error).message}`);
      }
    },

    async docker_inspect(input) {
      guard("inspect", config);
      const containerId = requiredContainer(input);

      try {
        const container = docker.getContainer(containerId);
        return await container.inspect();
      } catch (error) {
        throw new Error(`Failed to inspect '${containerId}': ${(error as Error).message}`);
      }
    },

    async docker_start(input) {
      guard("start", config);
      const containerId = requiredContainer(input);

      try {
        const container = docker.getContainer(containerId);
        await container.start();
        return { ok: true, action: "start", containerId };
      } catch (error) {
        throw new Error(`Failed to start '${containerId}': ${(error as Error).message}`);
      }
    },

    async docker_stop(input) {
      guard("stop", config);
      const containerId = requiredContainer(input);

      try {
        const container = docker.getContainer(containerId);
        await container.stop({ t: input.timeout ?? 10 });
        return { ok: true, action: "stop", containerId };
      } catch (error) {
        throw new Error(`Failed to stop '${containerId}': ${(error as Error).message}`);
      }
    },

    async docker_restart(input) {
      guard("restart", config);
      const containerId = requiredContainer(input);

      try {
        const container = docker.getContainer(containerId);
        await container.restart({ t: input.timeout ?? 10 });
        return { ok: true, action: "restart", containerId };
      } catch (error) {
        throw new Error(`Failed to restart '${containerId}': ${(error as Error).message}`);
      }
    },

    async docker_compose_up(input) {
      guard("compose_up", config);
      const projectPath = resolveProjectPath(config, input.project);
      const detached = input.detached !== false;
      const args = ["up", ...(detached ? ["-d"] : [])];

      const result = await composeRunner(projectPath, args, config.timeoutMs);
      return { ok: true, action: "compose_up", project: input.project, ...result };
    },

    async docker_compose_down(input) {
      guard("compose_down", config);
      const projectPath = resolveProjectPath(config, input.project);
      const args = ["down", ...(input.volumes ? ["--volumes"] : [])];

      const result = await composeRunner(projectPath, args, config.timeoutMs);
      return { ok: true, action: "compose_down", project: input.project, ...result };
    }
  };
}
```

### src/types.ts

```typescript
export type DockerOperation =
  | "ps"
  | "logs"
  | "inspect"
  | "start"
  | "stop"
  | "restart"
  | "compose_up"
  | "compose_down";

export interface DockerTlsConfig {
  caPath?: string;
  certPath?: string;
  keyPath?: string;
  rejectUnauthorized?: boolean;
}

export interface ComposeProjectConfig {
  name: string;
  path: string;
}

export interface PluginConfig {
  socketPath: string;
  host?: string;
  port?: number;
  tls?: DockerTlsConfig;
  readOnly: boolean;
  allowedOperations?: DockerOperation[];
  composeProjects: ComposeProjectConfig[];
  timeoutMs: number;
}

export interface DockerContainerInfo {
  id: string;
  name: string;
  image: string;
  state: string;
  status: string;
}

export interface ToolContext {
  signal?: AbortSignal;
}
```

### test/tools.test.ts

```typescript
import { createTools } from "../src/tools";
import { assertOperationAllowed } from "../src/guards";
import { PluginConfig } from "../src/types";

function baseConfig(): PluginConfig {
  return {
    socketPath: "/var/run/docker.sock",
    readOnly: false,
    allowedOperations: undefined,
    composeProjects: [],
    timeoutMs: 15000
  };
}

describe("docker tools", () => {
  test("docker_ps returns normalized container list", async () => {
    const docker = {
      listContainers: jest.fn().mockResolvedValue([
        {
          Id: "abc",
          Names: ["/web"],
          Image: "nginx:latest",
          State: "running",
          Status: "Up 1 minute"
        }
      ])
    } as unknown as Parameters<typeof createTools>[0]["docker"];

    const tools = createTools({ docker, config: baseConfig() });
    const result = (await tools.docker_ps({ all: true })) as Array<Record<string, string>>;

    expect(result[0]).toEqual({
      id: "abc",
      name: "web",
      image: "nginx:latest",
      state: "running",
      status: "Up 1 minute"
    });
  });

  test("docker_logs returns text logs", async () => {
    const docker = {
      getContainer: jest.fn().mockReturnValue({
        logs: jest.fn().mockResolvedValue(Buffer.from("hello\nworld"))
      })
    } as unknown as Parameters<typeof createTools>[0]["docker"];

    const tools = createTools({ docker, config: baseConfig() });
    const result = (await tools.docker_logs({ containerId: "abc", tail: 20 })) as Record<
      string,
      unknown
    >;

    expect(result.logs).toContain("hello");
  });

  test("docker_inspect returns payload", async () => {
    const docker = {
      getContainer: jest.fn().mockReturnValue({
        inspect: jest.fn().mockResolvedValue({ Id: "abc", Config: { Image: "redis" } })
      })
    } as unknown as Parameters<typeof createTools>[0]["docker"];

    const tools = createTools({ docker, config: baseConfig() });
    const result = (await tools.docker_inspect({ containerId: "abc" })) as { Id: string };

    expect(result.Id).toBe("abc");
  });
});

describe("allowedOperations guard", () => {
  test("blocks write operations in readOnly mode", () => {
    const config: PluginConfig = {
      ...baseConfig(),
      readOnly: true
    };

    expect(() => assertOperationAllowed("start", config)).toThrow(/readOnly/);
    expect(() => assertOperationAllowed("ps", config)).not.toThrow();
  });

  test("blocks non-whitelisted operation", () => {
    const config: PluginConfig = {
      ...baseConfig(),
      allowedOperations: ["ps", "inspect"]
    };

    expect(() => assertOperationAllowed("logs", config)).toThrow(/allowedOperations/);
  });
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "declaration": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

