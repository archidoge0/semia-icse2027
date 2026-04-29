---
name: openclaw-inwx
description: "INWX domain registrar management: domain registration, availability check, DNS records, nameservers, DNSSEC, pricing, transfers."
---

# openclaw-inwx

OpenClaw plugin for INWX (InterNetworX) domain registrar automation.

It provides 23 tools for domain lifecycle operations, DNS management, DNSSEC, contact handling, WHOIS, and account checks.

## Features

- INWX DomRobot JSON-RPC integration via `domrobot-client`
- Environment switch: `production` or `ote`
- Optional 2FA login support (`otpSecret`)
- Safety controls:
  - `readOnly` blocks all write tools
  - `allowedOperations` allowlist for tool-level policy
- TypeScript strict mode

## Installation

```bash
npm install @elvatis_com/openclaw-inwx
```

For local development:

```bash
npm install
npm run build
npm test
```

## INWX Account Setup

1. Create or use your INWX account.
2. Enable API access in INWX account settings.
3. If 2FA is enabled, provide a shared secret via `otpSecret`.
4. For safe testing, use OTE environment (`ote.inwx.com`).

## Plugin Config

```json
{
  "username": "your-inwx-user",
  "password": "your-inwx-password",
  "otpSecret": "optional-2fa-secret",
  "environment": "ote",
  "readOnly": false,
  "allowedOperations": []
}
```

## Tool List

### Read Tools

1. `inwx_domain_check`
   - INWX method: `domain.check`
   - Params: `domain` (string)
2. `inwx_domain_list`
   - INWX method: `domain.list`
   - Params: optional filters (object)
3. `inwx_domain_info`
   - INWX method: `domain.info`
   - Params: `domain` (string)
4. `inwx_domain_pricing`
   - INWX method: `domain.check`
   - Params: `domain` (string) or `domains` (string[])
5. `inwx_nameserver_list`
   - INWX method: `nameserver.list` or `domain.info`
   - Params: optional `domain`
6. `inwx_dns_record_list`
   - INWX method: `nameserver.info`
   - Params: `domain` (string)
7. `inwx_dnssec_list`
   - INWX method: `dnssec.info`
   - Params: optional filters
8. `inwx_contact_list`
   - INWX method: `contact.list`
   - Params: optional filters
9. `inwx_whois`
   - INWX method: `domain.whois`
   - Params: `domain` (string)
10. `inwx_account_info`
    - INWX method: `account.info`
    - Params: none

### Write Tools

11. `inwx_domain_register`
    - INWX method: `domain.create`
    - Params: `domain`, `period`, `contacts`, `ns`
12. `inwx_domain_update`
    - INWX method: `domain.update`
    - Params: method payload
13. `inwx_domain_delete`
    - INWX method: `domain.delete`
    - Params: method payload
14. `inwx_domain_transfer`
    - INWX method: `domain.transfer`
    - Params: method payload
15. `inwx_domain_renew`
    - INWX method: `domain.renew`
    - Params: method payload
16. `inwx_nameserver_set`
    - INWX method: `domain.update`
    - Params: `domain`, `ns` (string[])
17. `inwx_dns_record_add`
    - INWX method: `nameserver.createRecord`
    - Params: method payload
18. `inwx_dns_record_update`
    - INWX method: `nameserver.updateRecord`
    - Params: method payload
19. `inwx_dns_record_delete`
    - INWX method: `nameserver.deleteRecord`
    - Params: method payload
20. `inwx_dnssec_enable`
    - INWX method: `dnssec.create`
    - Params: method payload
21. `inwx_dnssec_disable`
    - INWX method: `dnssec.delete`
    - Params: method payload
22. `inwx_contact_create`
    - INWX method: `contact.create`
    - Params: method payload
23. `inwx_contact_update`
    - INWX method: `contact.update`
    - Params: method payload

## OTE Test Environment

Set:

```json
{ "environment": "ote" }
```

This points the client to INWX OTE API endpoint and allows free integration testing without production costs.

## Integration with openclaw-ispconfig

Typical full provisioning chain:

1. Use `openclaw-inwx` to register domain and configure nameservers/DNS.
2. Use `openclaw-ispconfig` to provision website, mail, and database.
3. Result: End-to-end domain-to-hosting automation.

## Safety

- `readOnly=true` allows only:
  - domain check/list/info/pricing
  - nameserver list
  - dns record list
  - dnssec list
  - contact list
  - whois
  - account info
- `allowedOperations` can restrict to explicit tool names.

## Notes

- No live tests are included in this repository.
- Unit tests use mocks only.

## [Additional Markdown]

### README.md

# openclaw-inwx

OpenClaw plugin for INWX (InterNetworX) domain registrar automation.

It provides 23 tools for domain lifecycle operations, DNS management, DNSSEC, contact handling, WHOIS, and account checks.

## Features

- INWX DomRobot JSON-RPC integration via `domrobot-client`
- Environment switch: `production` or `ote`
- Optional 2FA login support (`otpSecret`)
- Safety controls:
  - `readOnly` blocks all write tools
  - `allowedOperations` allowlist for tool-level policy
- TypeScript strict mode

## Installation

```bash
npm install @elvatis_com/openclaw-inwx
```

For local development:

```bash
npm install
npm run build
npm test
```

## INWX Account Setup

1. Create or use your INWX account.
2. Enable API access in INWX account settings.
3. If 2FA is enabled, provide a shared secret via `otpSecret`.
4. For safe testing, use OTE environment (`ote.inwx.com`).

## Plugin Config

```json
{
  "username": "your-inwx-user",
  "password": "your-inwx-password",
  "otpSecret": "optional-2fa-secret",
  "environment": "ote",
  "readOnly": false,
  "allowedOperations": []
}
```

## Tool List

### Read Tools

1. `inwx_domain_check`
   - INWX method: `domain.check`
   - Params: `domain` (string)
2. `inwx_domain_list`
   - INWX method: `domain.list`
   - Params: optional filters (object)
3. `inwx_domain_info`
   - INWX method: `domain.info`
   - Params: `domain` (string)
4. `inwx_domain_pricing`
   - INWX method: `domain.check`
   - Params: `domain` (string) or `domains` (string[])
5. `inwx_nameserver_list`
   - INWX method: `nameserver.list` or `domain.info`
   - Params: optional `domain`
6. `inwx_dns_record_list`
   - INWX method: `nameserver.info`
   - Params: `domain` (string)
7. `inwx_dnssec_list`
   - INWX method: `dnssec.info`
   - Params: optional filters
8. `inwx_contact_list`
   - INWX method: `contact.list`
   - Params: optional filters
9. `inwx_whois`
   - INWX method: `domain.whois`
   - Params: `domain` (string)
10. `inwx_account_info`
    - INWX method: `account.info`
    - Params: none

### Write Tools

11. `inwx_domain_register`
    - INWX method: `domain.create`
    - Params: `domain`, `period`, `contacts`, `ns`
12. `inwx_domain_update`
    - INWX method: `domain.update`
    - Params: method payload
13. `inwx_domain_delete`
    - INWX method: `domain.delete`
    - Params: method payload
14. `inwx_domain_transfer`
    - INWX method: `domain.transfer`
    - Params: method payload
15. `inwx_domain_renew`
    - INWX method: `domain.renew`
    - Params: method payload
16. `inwx_nameserver_set`
    - INWX method: `domain.update`
    - Params: `domain`, `ns` (string[])
17. `inwx_dns_record_add`
    - INWX method: `nameserver.createRecord`
    - Params: method payload
18. `inwx_dns_record_update`
    - INWX method: `nameserver.updateRecord`
    - Params: method payload
19. `inwx_dns_record_delete`
    - INWX method: `nameserver.deleteRecord`
    - Params: method payload
20. `inwx_dnssec_enable`
    - INWX method: `dnssec.create`
    - Params: method payload
21. `inwx_dnssec_disable`
    - INWX method: `dnssec.delete`
    - Params: method payload
22. `inwx_contact_create`
    - INWX method: `contact.create`
    - Params: method payload
23. `inwx_contact_update`
    - INWX method: `contact.update`
    - Params: method payload

## OTE Test Environment

Set:

```json
{ "environment": "ote" }
```

This points the client to INWX OTE API endpoint and allows free integration testing without production costs.

## Integration with openclaw-ispconfig

Typical full provisioning chain:

1. Use `openclaw-inwx` to register domain and configure nameservers/DNS.
2. Use `openclaw-ispconfig` to provision website, mail, and database.
3. Result: End-to-end domain-to-hosting automation.

## Safety

- `readOnly=true` allows only:
  - domain check/list/info/pricing
  - nameserver list
  - dns record list
  - dnssec list
  - contact list
  - whois
  - account info
- `allowedOperations` can restrict to explicit tool names.

## Notes

- No live tests are included in this repository.
- Unit tests use mocks only.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "homeofe",
  "slug": "openclaw-inwx",
  "displayName": "OpenClaw INWX",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771953500601,
    "commit": "https://github.com/openclaw/skills/commit/694e696f497ff5d6adbc58e77e3fc0ed012e324a"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771857324661,
      "commit": "https://github.com/openclaw/skills/commit/712e4af75dddf48d264791ea5ff1913b901f1bd0"
    }
  ]
}
```

### jest.config.cjs

```
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  testMatch: ['**/tests/**/*.test.ts', '**/*.test.ts'],
};
```

### openclaw.plugin.json

```json
{
  "name": "INWX",
  "version": "0.1.2",
  "description": "INWX domain registrar management: domain registration, availability check, DNS records, nameservers, DNSSEC, pricing, transfers.",
  "config": {
    "username": {
      "type": "string",
      "description": "INWX account username",
      "required": true
    },
    "password": {
      "type": "string",
      "description": "INWX account password",
      "required": true,
      "secret": true
    },
    "otpSecret": {
      "type": "string",
      "description": "2FA TOTP secret (if enabled on account)",
      "secret": true
    },
    "environment": {
      "type": "string",
      "description": "API environment: 'production' (api.inwx.com) or 'ote' (ote.inwx.com) for testing",
      "default": "production",
      "enum": ["production", "ote"]
    },
    "readOnly": {
      "type": "boolean",
      "description": "If true, only read operations allowed (check, list, info, pricing)",
      "default": false
    },
    "allowedOperations": {
      "type": "array",
      "description": "Whitelist of allowed tool names. Empty = all allowed.",
      "items": { "type": "string" },
      "default": []
    }
  },
  "tools": [
    "inwx_domain_check",
    "inwx_domain_register",
    "inwx_domain_list",
    "inwx_domain_info",
    "inwx_domain_update",
    "inwx_domain_delete",
    "inwx_domain_transfer",
    "inwx_domain_renew",
    "inwx_domain_pricing",
    "inwx_nameserver_list",
    "inwx_nameserver_set",
    "inwx_dns_record_list",
    "inwx_dns_record_add",
    "inwx_dns_record_update",
    "inwx_dns_record_delete",
    "inwx_dnssec_list",
    "inwx_dnssec_enable",
    "inwx_dnssec_disable",
    "inwx_contact_list",
    "inwx_contact_create",
    "inwx_contact_update",
    "inwx_whois",
    "inwx_account_info"
  ]
}
```

### package.json

```json
{
  "name": "@elvatis_com/openclaw-inwx",
  "version": "0.1.2",
  "description": "OpenClaw plugin for INWX domain registrar — domain registration, DNS management, nameservers, DNSSEC, pricing",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "test": "jest",
    "prepublishOnly": "npm run build"
  },
  "files": ["dist", "openclaw.plugin.json", "README.md"],
  "keywords": ["openclaw", "inwx", "domain", "dns", "registrar", "dnssec", "nameserver"],
  "author": "Elvatis <info@example.invalid>",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/homeofe/openclaw-inwx.git"
  },
  "dependencies": {
    "domrobot-client": "^3.3.0"
  },
  "devDependencies": {
    "typescript": "^5.7.0",
    "@types/node": "^22.0.0",
    "jest": "^29.7.0",
    "ts-jest": "^29.2.0",
    "@types/jest": "^29.5.0"
  }
}
```

### src/client.ts

```typescript
import { ApiClient } from "domrobot-client";
import { PluginConfig } from "./types";

type ApiResponse<T> = {
  code?: number;
  msg?: string;
  resData?: T;
  [key: string]: unknown;
};

interface ApiClientLike {
  login: (username: string, password: string, sharedSecret?: string) => Promise<unknown>;
  logout: () => Promise<unknown>;
  callApi: (method: string, params?: unknown) => Promise<ApiResponse<unknown>>;
}

const OK_CODE = 1000;

export const INWX_ERROR_MESSAGES: Record<number, string> = {
  1000: "Success",
  2200: "Authentication failed",
  2201: "Authorization failed",
  2302: "Domain not available",
  2400: "Insufficient balance",
  2500: "Object not found",
};

function apiUrlFor(environment: "production" | "ote"): string {
  return environment === "ote" ? ApiClient.API_URL_OTE : ApiClient.API_URL_LIVE;
}

export class InwxApiError extends Error {
  public readonly code: number;

  public constructor(code: number, message: string) {
    super(`INWX API ${code}: ${message}`);
    this.name = "InwxApiError";
    this.code = code;
  }
}

export class InwxClient {
  private readonly client: ApiClientLike;
  private readonly otpSecret?: string;
  private loggedIn = false;

  public constructor(config: PluginConfig, factory?: (apiUrl: string) => ApiClientLike) {
    const env = config.environment ?? "production";
    const apiUrl = apiUrlFor(env);
    this.otpSecret = config.otpSecret;
    this.client = factory ? factory(apiUrl) : new ApiClient(apiUrl);
    this.username = config.username;
    this.password = config.password;
  }

  private readonly username: string;
  private readonly password: string;

  public async login(): Promise<void> {
    if (this.loggedIn) {
      return;
    }

    const result = await this.client.login(this.username, this.password, this.otpSecret);
    if (!result) {
      throw new Error("INWX login failed");
    }
    this.loggedIn = true;
  }

  public async logout(): Promise<void> {
    if (!this.loggedIn) {
      return;
    }
    await this.client.logout();
    this.loggedIn = false;
  }

  public async call<T>(method: string, params: Record<string, unknown> = {}): Promise<T> {
    await this.login();
    const response = await this.client.callApi(method, params);
    return this.unwrapResponse<T>(response);
  }

  private unwrapResponse<T>(response: ApiResponse<unknown>): T {
    const code = typeof response.code === "number" ? response.code : -1;
    if (code !== OK_CODE) {
      const fallback = INWX_ERROR_MESSAGES[code] ?? "Unknown API error";
      const message = typeof response.msg === "string" && response.msg.length > 0 ? response.msg : fallback;
      throw new InwxApiError(code, message);
    }

    if (response.resData === undefined) {
      return {} as T;
    }

    return response.resData as T;
  }
}
```

### src/guards.ts

```typescript
import { PluginConfig } from "./types";

export const READ_OPERATION_KEYS = new Set<string>([
  "domain_check",
  "domain_list",
  "domain_info",
  "domain_pricing",
  "nameserver_list",
  "dns_record_list",
  "dnssec_list",
  "contact_list",
  "whois",
  "account_info",
]);

export function isWriteTool(toolName: string): boolean {
  const key = toolName.startsWith("inwx_") ? toolName.slice(5) : toolName;
  return !READ_OPERATION_KEYS.has(key);
}

export function assertToolAllowed(config: PluginConfig, toolName: string): void {
  const allowed = config.allowedOperations ?? [];
  if (allowed.length > 0 && !allowed.includes(toolName)) {
    throw new Error(`Tool ${toolName} is blocked by allowedOperations policy`);
  }

  if ((config.readOnly ?? false) && isWriteTool(toolName)) {
    throw new Error(`Tool ${toolName} is blocked because readOnly=true`);
  }
}
```

### src/index.ts

```typescript
import pluginManifest from "../openclaw.plugin.json";
import { createTools } from "./tools";
import { JsonMap, OpenClawRuntimeLike, PluginConfig } from "./types";

function ensureConfig(config: Partial<PluginConfig>): PluginConfig {
  if (!config.username || !config.password) {
    throw new Error("Missing required config: username, password");
  }

  return {
    username: config.username,
    password: config.password,
    otpSecret: config.otpSecret,
    environment: config.environment ?? "production",
    readOnly: config.readOnly ?? false,
    allowedOperations: config.allowedOperations ?? [],
  };
}

export interface BoundTool {
  name: string;
  description: string;
  run: (params: JsonMap) => Promise<unknown>;
}

export function buildToolset(config: Partial<PluginConfig>): BoundTool[] {
  const safeConfig = ensureConfig(config);
  const context = { config: safeConfig };
  return createTools().map((tool) => ({
    name: tool.name,
    description: tool.description,
    run: (params: JsonMap) => tool.run(params, context),
  }));
}

export function registerAllTools(runtime: OpenClawRuntimeLike, config: Partial<PluginConfig>): void {
  const tools = buildToolset(config);
  for (const tool of tools) {
    runtime.registerTool(tool.name, {
      description: tool.description,
      run: (params: JsonMap) => tool.run(params),
    });
  }
}

const plugin = {
  manifest: pluginManifest,
  register: registerAllTools,
};

export default plugin;
```

### src/tools.ts

```typescript
import { InwxClient } from "./client";
import { assertToolAllowed } from "./guards";
import { Domain, DomainCheckResult, DnsRecord, DnssecKey, JsonMap, PluginConfig, ToolContext, ToolHandler, TldPricing } from "./types";

async function withClient<T>(context: ToolContext, toolName: string, fn: (client: InwxClient) => Promise<T>): Promise<T> {
  assertToolAllowed(context.config, toolName);
  const client = new InwxClient(context.config);
  try {
    return await fn(client);
  } finally {
    await client.logout();
  }
}

function asArray<T>(value: unknown): T[] {
  return Array.isArray(value) ? (value as T[]) : [];
}

function mapCheckResult(item: JsonMap): DomainCheckResult {
  const domain = String(item.domain ?? item.domainName ?? "");
  const avail = Boolean(item.avail ?? item.available ?? false);
  return {
    domain,
    avail,
    price: typeof item.price === "number" ? item.price : undefined,
    currency: typeof item.currency === "string" ? item.currency : undefined,
    period: typeof item.period === "number" ? item.period : undefined,
    premium: typeof item.premium === "boolean" ? item.premium : undefined,
    reason: typeof item.reason === "string" ? item.reason : undefined,
    ...item,
  };
}

export function createTools(): ToolHandler[] {
  return [
    {
      name: "inwx_domain_check",
      description: "Check domain availability and pricing",
      run: async (params, context) => withClient(context, "inwx_domain_check", async (client) => {
        const domain = String(params.domain ?? "").trim();
        if (!domain) throw new Error("domain is required");
        const res = await client.call<JsonMap>("domain.check", { domain });
        const checks = asArray<JsonMap>(res.checks ?? res.domain ?? res.domains);
        if (checks.length > 0) {
          return checks.map(mapCheckResult);
        }
        return mapCheckResult({ domain, ...(res as JsonMap) });
      }),
    },
    {
      name: "inwx_domain_register",
      description: "Register a new domain",
      run: async (params, context) => withClient(context, "inwx_domain_register", async (client) => {
        const domain = String(params.domain ?? "").trim();
        if (!domain) throw new Error("domain is required");
        return client.call<JsonMap>("domain.create", {
          domain,
          period: Number(params.period ?? 1),
          contacts: params.contacts,
          ns: params.ns,
          owner: params.owner,
        });
      }),
    },
    {
      name: "inwx_domain_list",
      description: "List domains in the account",
      run: async (params, context) => withClient(context, "inwx_domain_list", async (client) => {
        const res = await client.call<JsonMap>("domain.list", params);
        const list = asArray<Domain>(res.domain ?? res.domains ?? res.list);
        return { total: list.length, domains: list, raw: res };
      }),
    },
    {
      name: "inwx_domain_info",
      description: "Get detailed information for a domain",
      run: async (params, context) => withClient(context, "inwx_domain_info", async (client) => {
        const domain = String(params.domain ?? "").trim();
        if (!domain) throw new Error("domain is required");
        return client.call<JsonMap>("domain.info", { domain });
      }),
    },
    {
      name: "inwx_domain_update",
      description: "Update domain settings",
      run: async (params, context) => withClient(context, "inwx_domain_update", async (client) => client.call<JsonMap>("domain.update", params)),
    },
    {
      name: "inwx_domain_delete",
      description: "Delete or cancel a domain",
      run: async (params, context) => withClient(context, "inwx_domain_delete", async (client) => client.call<JsonMap>("domain.delete", params)),
    },
    {
      name: "inwx_domain_transfer",
      description: "Transfer a domain to INWX",
      run: async (params, context) => withClient(context, "inwx_domain_transfer", async (client) => client.call<JsonMap>("domain.transfer", params)),
    },
    {
      name: "inwx_domain_renew",
      description: "Renew a domain",
      run: async (params, context) => withClient(context, "inwx_domain_renew", async (client) => client.call<JsonMap>("domain.renew", params)),
    },
    {
      name: "inwx_domain_pricing",
      description: "Get pricing for one or more domains or TLDs",
      run: async (params, context) => withClient(context, "inwx_domain_pricing", async (client) => {
        const domainsInput = params.domains;
        const domains = Array.isArray(domainsInput) ? domainsInput.map(String) : [String(params.domain ?? "")].filter(Boolean);
        if (domains.length === 0) {
          throw new Error("domain or domains[] is required");
        }
        const res = await client.call<JsonMap>("domain.check", { domain: domains });
        const checks = asArray<JsonMap>(res.checks ?? res.domain ?? res.domains);
        const pricing: TldPricing[] = checks.map((item) => ({
          tld: String(item.tld ?? item.domain ?? ""),
          registrationPrice: typeof item.price === "number" ? item.price : undefined,
          renewalPrice: typeof item.renewalPrice === "number" ? item.renewalPrice : undefined,
          transferPrice: typeof item.transferPrice === "number" ? item.transferPrice : undefined,
          currency: typeof item.currency === "string" ? item.currency : undefined,
          ...item,
        }));
        return { total: pricing.length, pricing, raw: res };
      }),
    },
    {
      name: "inwx_nameserver_list",
      description: "List nameserver setup",
      run: async (params, context) => withClient(context, "inwx_nameserver_list", async (client) => {
        const domain = String(params.domain ?? "").trim();
        if (domain) {
          return client.call<JsonMap>("domain.info", { domain });
        }
        return client.call<JsonMap>("nameserver.list", params);
      }),
    },
    {
      name: "inwx_nameserver_set",
      description: "Set nameservers for a domain",
      run: async (params, context) => withClient(context, "inwx_nameserver_set", async (client) => {
        const domain = String(params.domain ?? "").trim();
        const ns = Array.isArray(params.ns) ? params.ns : [];
        if (!domain || ns.length === 0) {
          throw new Error("domain and ns[] are required");
        }
        return client.call<JsonMap>("domain.update", { domain, ns });
      }),
    },
    {
      name: "inwx_dns_record_list",
      description: "List DNS records for a domain",
      run: async (params, context) => withClient(context, "inwx_dns_record_list", async (client) => {
        const domain = String(params.domain ?? "").trim();
        if (!domain) throw new Error("domain is required");
        const res = await client.call<JsonMap>("nameserver.info", { domain });
        const records = asArray<DnsRecord>(res.record ?? res.records);
        return { total: records.length, records, raw: res };
      }),
    },
    {
      name: "inwx_dns_record_add",
      description: "Add a DNS record",
      run: async (params, context) => withClient(context, "inwx_dns_record_add", async (client) => client.call<JsonMap>("nameserver.createRecord", params)),
    },
    {
      name: "inwx_dns_record_update",
      description: "Update a DNS record",
      run: async (params, context) => withClient(context, "inwx_dns_record_update", async (client) => client.call<JsonMap>("nameserver.updateRecord", params)),
    },
    {
      name: "inwx_dns_record_delete",
      description: "Delete a DNS record",
      run: async (params, context) => withClient(context, "inwx_dns_record_delete", async (client) => client.call<JsonMap>("nameserver.deleteRecord", params)),
    },
    {
      name: "inwx_dnssec_list",
      description: "List DNSSEC keys and status",
      run: async (params, context) => withClient(context, "inwx_dnssec_list", async (client) => {
        const res = await client.call<JsonMap>("dnssec.info", params);
        const keys = asArray<DnssecKey>(res.key ?? res.keys);
        return { total: keys.length, keys, raw: res };
      }),
    },
    {
      name: "inwx_dnssec_enable",
      description: "Enable DNSSEC for a domain",
      run: async (params, context) => withClient(context, "inwx_dnssec_enable", async (client) => client.call<JsonMap>("dnssec.create", params)),
    },
    {
      name: "inwx_dnssec_disable",
      description: "Disable DNSSEC for a domain",
      run: async (params, context) => withClient(context, "inwx_dnssec_disable", async (client) => client.call<JsonMap>("dnssec.delete", params)),
    },
    {
      name: "inwx_contact_list",
      description: "List contacts in account",
      run: async (params, context) => withClient(context, "inwx_contact_list", async (client) => client.call<JsonMap>("contact.list", params)),
    },
    {
      name: "inwx_contact_create",
      description: "Create contact",
      run: async (params, context) => withClient(context, "inwx_contact_create", async (client) => client.call<JsonMap>("contact.create", params)),
    },
    {
      name: "inwx_contact_update",
      description: "Update contact",
      run: async (params, context) => withClient(context, "inwx_contact_update", async (client) => client.call<JsonMap>("contact.update", params)),
    },
    {
      name: "inwx_whois",
      description: "Get WHOIS data for a domain",
      run: async (params, context) => withClient(context, "inwx_whois", async (client) => {
        const domain = String(params.domain ?? "").trim();
        if (!domain) throw new Error("domain is required");
        return client.call<JsonMap>("domain.whois", { domain });
      }),
    },
    {
      name: "inwx_account_info",
      description: "Get INWX account info and balance",
      run: async (_params, context) => withClient(context, "inwx_account_info", async (client) => client.call<JsonMap>("account.info", {})),
    },
  ];
}
```

### src/types.ts

```typescript
export type JsonMap = Record<string, unknown>;

export interface Domain {
  domain: string;
  roid?: string;
  status?: string;
  created?: string;
  updated?: string;
  expires?: string;
  authCode?: string;
  [key: string]: unknown;
}

export interface DomainCheckResult {
  domain: string;
  avail: boolean;
  price?: number;
  currency?: string;
  period?: number;
  premium?: boolean;
  reason?: string;
  [key: string]: unknown;
}

export interface DnsRecord {
  id?: number;
  name?: string;
  type?: string;
  content?: string;
  ttl?: number;
  prio?: number;
  [key: string]: unknown;
}

export interface Contact {
  id?: number;
  type?: string;
  fname?: string;
  lname?: string;
  org?: string;
  email?: string;
  countryCode?: string;
  [key: string]: unknown;
}

export interface DnssecKey {
  id?: number;
  domain?: string;
  alg?: number;
  flags?: number;
  protocol?: number;
  publicKey?: string;
  [key: string]: unknown;
}

export interface AccountInfo {
  balance?: number;
  currency?: string;
  [key: string]: unknown;
}

export interface TldPricing {
  tld: string;
  registrationPrice?: number;
  renewalPrice?: number;
  transferPrice?: number;
  currency?: string;
  [key: string]: unknown;
}

export interface PluginConfig {
  username: string;
  password: string;
  otpSecret?: string;
  environment?: "production" | "ote";
  readOnly?: boolean;
  allowedOperations?: string[];
}

export interface ToolContext {
  config: PluginConfig;
}

export interface ToolHandler {
  name: string;
  description: string;
  run: (params: JsonMap, context: ToolContext) => Promise<unknown>;
}

export interface OpenClawRuntimeLike {
  registerTool: (name: string, definition: { description: string; run: (params: JsonMap) => Promise<unknown> }) => void;
}
```

### tests/client.test.ts

```typescript
import { INWX_ERROR_MESSAGES, InwxApiError, InwxClient } from "../src/client";

function mockFactory(responseByMethod: Record<string, unknown>, loginOk = true) {
  return () => ({
    login: jest.fn(async () => (loginOk ? { code: 1000 } : null)),
    logout: jest.fn(async () => ({ code: 1000 })),
    callApi: jest.fn(async (method: string) => responseByMethod[method] as { code?: number; msg?: string; resData?: unknown }),
  });
}

describe("InwxClient", () => {
  it("maps successful response", async () => {
    const client = new InwxClient(
      { username: "user", password: "pass", environment: "ote" },
      mockFactory({ "domain.check": { code: 1000, resData: { avail: 1 } } }),
    );

    const out = await client.call<{ avail: number }>("domain.check", { domain: "example.com" });
    expect(out.avail).toBe(1);
  });

  it("throws mapped API errors", async () => {
    const client = new InwxClient(
      { username: "user", password: "pass" },
      mockFactory({ "domain.check": { code: 2302, msg: INWX_ERROR_MESSAGES[2302] } }),
    );

    await expect(client.call("domain.check", { domain: "taken.de" })).rejects.toBeInstanceOf(InwxApiError);
  });

  it("throws on auth failure", async () => {
    const client = new InwxClient({ username: "user", password: "pass" }, mockFactory({}, false));
    await expect(client.call("domain.list", {})).rejects.toThrow("login failed");
  });

  it("handles insufficient balance error", async () => {
    const client = new InwxClient(
      { username: "user", password: "pass" },
      mockFactory({ "domain.create": { code: 2400, msg: "Insufficient balance" } }),
    );

    await expect(client.call("domain.create", { domain: "x.de" })).rejects.toMatchObject({ code: 2400 });
  });
});
```

### tests/guards.test.ts

```typescript
import { assertToolAllowed, isWriteTool } from "../src/guards";

describe("guards", () => {
  it("blocks write tools in readOnly mode", () => {
    expect(() => assertToolAllowed({ username: "u", password: "p", readOnly: true }, "inwx_domain_register")).toThrow(
      "readOnly=true",
    );
  });

  it("allows read tools in readOnly mode", () => {
    expect(() => assertToolAllowed({ username: "u", password: "p", readOnly: true }, "inwx_domain_check")).not.toThrow();
  });

  it("enforces allowedOperations whitelist", () => {
    expect(() =>
      assertToolAllowed({ username: "u", password: "p", allowedOperations: ["inwx_domain_check"] }, "inwx_domain_list"),
    ).toThrow("allowedOperations");
  });

  it("classifies read and write tools", () => {
    expect(isWriteTool("inwx_domain_check")).toBe(false);
    expect(isWriteTool("inwx_dns_record_add")).toBe(true);
  });
});
```

### tests/tools.test.ts

```typescript
import { createTools } from "../src/tools";
import { InwxClient } from "../src/client";

jest.mock("../src/client", () => {
  return {
    InwxClient: jest.fn().mockImplementation(() => ({
      call: jest.fn(async (method: string) => {
        if (method === "domain.check") {
          return { checks: [{ domain: "example.com", avail: true, price: 9.99, currency: "EUR" }] };
        }
        if (method === "domain.list") {
          return { domains: [{ domain: "example.com" }] };
        }
        return {};
      }),
      logout: jest.fn(async () => undefined),
    })),
  };
});

describe("tools", () => {
  const context = { config: { username: "u", password: "p", environment: "ote" as const } };

  it("maps domain.check response", async () => {
    const tool = createTools().find((t) => t.name === "inwx_domain_check");
    if (!tool) throw new Error("tool not found");
    const result = await tool.run({ domain: "example.com" }, context);
    expect(Array.isArray(result)).toBe(true);
  });

  it("maps domain.list response", async () => {
    const tool = createTools().find((t) => t.name === "inwx_domain_list");
    if (!tool) throw new Error("tool not found");
    const result = (await tool.run({}, context)) as { total: number };
    expect(result.total).toBe(1);
  });

  it("ensures all 23 tools are registered in factory", () => {
    expect(createTools()).toHaveLength(23);
    expect(jest.isMockFunction(InwxClient)).toBe(true);
  });
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "lib": ["ES2022"],
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

