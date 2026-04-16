---
name: PersonalDataHub
description: Pull personal data (emails, issues) and propose outbound actions (drafts, replies) through the PersonalDataHub access control gateway. Data is filtered, redacted, and shaped by the owner's policy before reaching the agent.
version: 0.1.0
skillKey: personaldatahub
emoji: 🔐
homepage: https://github.com/AISmithLab/PersonalDataHub
os: darwin, linux, win32
install: cd ../../ && pnpm install && pnpm build && npx pdh init "OpenClaw Agent" && npx pdh start
metadata: {}
always: false
---

# PersonalDataHub

Access personal data from Gmail, GitHub, and other sources through the PersonalDataHub access control gateway. The data owner controls what the agent can see, which fields are visible, what gets redacted, and which actions are allowed.

## MCP Setup (Recommended)

PersonalDataHub provides an MCP server for native tool discovery. Add to your Claude Code config (`.claude/settings.json`):

```json
{
  "mcpServers": {
    "personaldatahub": {
      "command": "npx",
      "args": ["pdh", "mcp"]
    }
  }
}
```

This registers source-specific tools dynamically — only sources with connected OAuth tokens get tools.

## Tools

### read_emails
*(Gmail — requires connected Gmail OAuth)*

Pull emails from Gmail. Data is filtered and redacted according to the owner's access control policy.

**Parameters:**
- `purpose` (required) — Why this data is needed (logged for audit)
- `query` (optional) — Gmail search query (e.g., `"is:unread from:alice newer_than:7d"`)
- `limit` (optional) — Maximum number of results

**Example:**
```
Pull my recent unread emails about the Q4 report.
```

### draft_email
*(Gmail — requires connected Gmail OAuth)*

Draft an email via Gmail. The draft is staged for the data owner to review — it does NOT send until approved.

**Parameters:**
- `to` (required) — Recipient email address
- `subject` (required) — Email subject
- `body` (required) — Email body
- `purpose` (required) — Why this action is being proposed (logged for audit)
- `in_reply_to` (optional) — Message ID for threading

### send_email
*(Gmail — requires connected Gmail OAuth)*

Send an email via Gmail. The action is staged for the data owner to review — it does NOT execute until approved.

**Parameters:**
- `to` (required) — Recipient email address
- `subject` (required) — Email subject
- `body` (required) — Email body
- `purpose` (required) — Why this action is being proposed (logged for audit)
- `in_reply_to` (optional) — Message ID for threading

### reply_to_email
*(Gmail — requires connected Gmail OAuth)*

Reply to an email via Gmail. The reply is staged for the data owner to review — it does NOT send until approved.

**Parameters:**
- `to` (required) — Recipient email address
- `subject` (required) — Email subject
- `body` (required) — Email body
- `in_reply_to` (required) — Message ID of the email being replied to
- `purpose` (required) — Why this action is being proposed (logged for audit)

### search_github_issues
*(GitHub — requires connected GitHub OAuth)*

Search GitHub issues. Data is filtered according to the owner's access control policy.

**Parameters:**
- `purpose` (required) — Why this data is needed (logged for audit)
- `query` (optional) — Search query for issues
- `limit` (optional) — Maximum number of results

### search_github_prs
*(GitHub — requires connected GitHub OAuth)*

Search GitHub pull requests. Data is filtered according to the owner's access control policy.

**Parameters:**
- `purpose` (required) — Why this data is needed (logged for audit)
- `query` (optional) — Search query for pull requests
- `limit` (optional) — Maximum number of results

## Direct API Fallback

If the MCP tools above are not available, you can call the PersonalDataHub API directly via HTTP.

**Config:** Read `~/.pdh/config.json` to get `hubUrl`.

**Pull data:**
```bash
curl -X POST <hubUrl>/app/v1/pull \
  -H "Content-Type: application/json" \
  -d '{"source": "gmail", "purpose": "reason for pulling data"}'
```

**Propose an action:**
```bash
curl -X POST <hubUrl>/app/v1/propose \
  -H "Content-Type: application/json" \
  -d '{"source": "gmail", "action_type": "draft_email", "action_data": {"to": "...", "subject": "...", "body": "..."}, "purpose": "reason for action"}'
```

## Troubleshooting

If calls fail, check if the PersonalDataHub server is running:
```bash
curl <hubUrl>/health
```

If the server is not running, find and start it:
```bash
# Check where PersonalDataHub is installed
cat ~/.pdh/config.json   # look at hubDir
# Start the server
cd <hubDir> && node dist/index.js
```

## Setup

The install hook bootstraps PersonalDataHub automatically:
1. Installs dependencies, builds the project, initializes the database
2. Saves hub URL and directory to `~/.pdh/config.json`
3. Starts the server in the background

After installation, open `http://localhost:3000` to connect Gmail/GitHub via OAuth.

Agents read config automatically from `~/.pdh/config.json` — no manual configuration needed.

## Query Syntax (Gmail)

- `is:unread` — unread emails
- `from:alice` — emails from Alice
- `newer_than:7d` — emails from the last 7 days
- `subject:report` — emails with "report" in subject
- Combine: `is:unread from:alice newer_than:7d`

## Important Notes

- **Data is filtered**: The owner controls which fields you see. Some fields may be missing or redacted.
- **Actions require approval**: All outbound actions (emails, drafts) go to a staging queue. The owner must approve before execution.
- **Everything is audited**: Every pull and propose is logged with your purpose string.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "haojian",
  "slug": "personaldatahub",
  "displayName": "Personaldatahub",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1772020124946,
    "commit": "https://github.com/openclaw/skills/commit/6c267d7729e743b9341f47314d1a607bf11704ea"
  },
  "history": []
}
```

### openclaw.plugin.json

```json
{
  "id": "personaldatahub",
  "name": "Personal Data Hub",
  "description": "Unified interface to personal data through PersonalDataHub access control gateway",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "hubUrl": {
        "type": "string",
        "description": "Base URL of the PersonalDataHub (e.g., http://localhost:7007)"
      },
      "apiKey": {
        "type": "string",
        "description": "API key for authenticating with the PersonalDataHub"
      }
    },
    "required": ["hubUrl", "apiKey"]
  },
  "uiHints": {
    "hubUrl": {
      "label": "PersonalDataHub URL",
      "help": "The base URL where PersonalDataHub is running"
    },
    "apiKey": {
      "label": "API Key",
      "help": "API key generated from PersonalDataHub GUI settings",
      "sensitive": true
    }
  }
}
```

### package.json

```json
{
  "name": "@openclaw/personaldatahub",
  "version": "0.1.0",
  "private": true,
  "description": "OpenClaw skill for interacting with PersonalDataHub",
  "type": "module",
  "main": "./dist/index.js",
  "types": "./dist/index.d.ts",
  "exports": {
    ".": "./dist/index.js",
    "./setup": "./dist/setup.js"
  },
  "scripts": {
    "build": "tsc",
    "test": "vitest run"
  },
  "devDependencies": {
    "typescript": "^5.8.3",
    "vitest": "^4.0.18",
    "@sinclair/typebox": "^0.34.33"
  },
  "openclaw": {
    "extensions": ["./dist/index.js"]
  }
}
```

### src/hub-client.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { HubClient, HubApiError } from './hub-client.js';

describe('HubClient', () => {
  let client: HubClient;
  let mockFetch: ReturnType<typeof vi.fn>;

  beforeEach(() => {
    mockFetch = vi.fn();
    client = new HubClient({
      hubUrl: 'http://localhost:7007',
    });
    vi.stubGlobal('fetch', mockFetch);
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  describe('pull', () => {
    it('sends correct HTTP request with purpose field', async () => {
      const mockResponse = {
        ok: true,
        data: [
          {
            source: 'gmail',
            source_item_id: 'msg_1',
            type: 'email',
            timestamp: '2026-01-15T10:00:00Z',
            data: { title: 'Test Email', body: 'Hello' },
          },
        ],
      };

      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve(mockResponse),
      });

      const result = await client.pull({
        source: 'gmail',
        type: 'email',
        params: { query: 'is:unread' },
        purpose: 'Collect unanswered emails to draft responses',
      });

      expect(mockFetch).toHaveBeenCalledWith('http://localhost:7007/app/v1/pull', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          source: 'gmail',
          type: 'email',
          params: { query: 'is:unread' },
          purpose: 'Collect unanswered emails to draft responses',
        }),
      });

      expect(result.ok).toBe(true);
      expect(result.data).toHaveLength(1);
      expect(result.data[0].data.title).toBe('Test Email');
    });

    it('sends pull request without optional fields', async () => {
      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve({ ok: true, data: [] }),
      });

      await client.pull({
        source: 'gmail',
        purpose: 'Check for new emails',
      });

      const body = JSON.parse(mockFetch.mock.calls[0][1].body);
      expect(body.source).toBe('gmail');
      expect(body.purpose).toBe('Check for new emails');
      expect(body.type).toBeUndefined();
      expect(body.params).toBeUndefined();
    });

    it('throws HubApiError on non-ok response', async () => {
      mockFetch.mockResolvedValue({
        ok: false,
        status: 401,
        text: () => Promise.resolve('Unauthorized'),
      });

      await expect(
        client.pull({ source: 'gmail', purpose: 'test' }),
      ).rejects.toThrow(HubApiError);

      try {
        await client.pull({ source: 'gmail', purpose: 'test' });
      } catch (e) {
        const err = e as HubApiError;
        expect(err.endpoint).toBe('pull');
        expect(err.statusCode).toBe(401);
        expect(err.body).toBe('Unauthorized');
      }
    });

    it('strips trailing slash from hub URL', async () => {
      const clientWithSlash = new HubClient({
        hubUrl: 'http://localhost:7007/',
      });

      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve({ ok: true, data: [] }),
      });

      await clientWithSlash.pull({ source: 'gmail', purpose: 'test' });

      expect(mockFetch.mock.calls[0][0]).toBe('http://localhost:7007/app/v1/pull');
    });
  });

  describe('propose', () => {
    it('sends correct HTTP request with purpose field', async () => {
      const mockResponse = {
        ok: true,
        actionId: 'act_123',
        status: 'pending_review',
      };

      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve(mockResponse),
      });

      const result = await client.propose({
        source: 'gmail',
        action_type: 'draft_email',
        action_data: {
          to: 'alice@company.com',
          subject: 'Re: Q4 Report',
          body: 'Thanks Alice, the numbers look good.',
          in_reply_to: 'msg_abc123',
        },
        purpose: 'Draft reply to unanswered email from Alice about Q4 report',
      });

      expect(mockFetch).toHaveBeenCalledWith('http://localhost:7007/app/v1/propose', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          source: 'gmail',
          action_type: 'draft_email',
          action_data: {
            to: 'alice@company.com',
            subject: 'Re: Q4 Report',
            body: 'Thanks Alice, the numbers look good.',
            in_reply_to: 'msg_abc123',
          },
          purpose: 'Draft reply to unanswered email from Alice about Q4 report',
        }),
      });

      expect(result.ok).toBe(true);
      expect(result.actionId).toBe('act_123');
      expect(result.status).toBe('pending_review');
    });

    it('throws HubApiError on non-ok response', async () => {
      mockFetch.mockResolvedValue({
        ok: false,
        status: 403,
        text: () => Promise.resolve('Action type not allowed'),
      });

      await expect(
        client.propose({
          source: 'gmail',
          action_type: 'send_email',
          action_data: { to: 'a@b.com', subject: 'Hi', body: 'Hey' },
          purpose: 'test',
        }),
      ).rejects.toThrow(HubApiError);
    });
  });
});
```

### src/hub-client.ts

```typescript
/**
 * Thin HTTP client wrapping the PersonalDataHub App API endpoints.
 * The skill does not know about manifests or policies — it simply
 * sends requests with a `purpose` string. The Hub resolves the policy internally.
 */

export interface PullParams {
  source: string;
  type?: string;
  params?: Record<string, unknown>;
  purpose: string;
}

export interface ProposeParams {
  source: string;
  action_type: string;
  action_data: Record<string, unknown>;
  purpose: string;
}

export interface PullResult {
  ok: boolean;
  data: Array<{
    source: string;
    source_item_id: string;
    type: string;
    timestamp: string;
    data: Record<string, unknown>;
  }>;
  meta?: Record<string, unknown>;
}

export interface ProposeResult {
  ok: boolean;
  actionId: string;
  status: string;
}

export interface HubClientConfig {
  hubUrl: string;
}

export class HubClient {
  private hubUrl: string;

  constructor(config: HubClientConfig) {
    this.hubUrl = config.hubUrl.replace(/\/+$/, '');
  }

  /**
   * Pull data from a source through PersonalDataHub.
   * The Hub applies the owner's manifest/policy to filter, redact, and shape the data.
   */
  async pull(params: PullParams): Promise<PullResult> {
    const res = await fetch(`${this.hubUrl}/app/v1/pull`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(params),
    });

    if (!res.ok) {
      const text = await res.text();
      throw new HubApiError('pull', res.status, text);
    }

    return res.json() as Promise<PullResult>;
  }

  /**
   * Propose an outbound action through PersonalDataHub staging.
   * The action goes to the owner's staging queue for review before execution.
   */
  async propose(params: ProposeParams): Promise<ProposeResult> {
    const res = await fetch(`${this.hubUrl}/app/v1/propose`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(params),
    });

    if (!res.ok) {
      const text = await res.text();
      throw new HubApiError('propose', res.status, text);
    }

    return res.json() as Promise<ProposeResult>;
  }
}

export class HubApiError extends Error {
  constructor(
    public readonly endpoint: string,
    public readonly statusCode: number,
    public readonly body: string,
  ) {
    super(`PersonalDataHub API error on ${endpoint}: ${statusCode} - ${body}`);
    this.name = 'HubApiError';
  }
}
```

### src/index.test.ts

```typescript
import { describe, it, expect, vi, afterEach } from 'vitest';

// Mock readConfig so tests don't depend on real ~/.pdh/config.json
vi.mock('./setup.js', async (importOriginal) => {
  const actual = await importOriginal() as Record<string, unknown>;
  return {
    ...actual,
    readConfig: vi.fn(() => null),
  };
});

import plugin from './index.js';

describe('PersonalDataHub Plugin', () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('has correct plugin metadata', () => {
    expect(plugin.id).toBe('personaldatahub');
    expect(plugin.name).toBe('Personal Data Hub');
    expect(plugin.description).toContain('PersonalDataHub');
  });

  it('config schema validates correct config', () => {
    const result = plugin.configSchema.safeParse({
      hubUrl: 'http://localhost:7007',
    });
    expect(result.success).toBe(true);
  });

  it('config schema rejects missing hubUrl', () => {
    const result = plugin.configSchema.safeParse({});
    expect(result.success).toBe(false);
  });

  it('config schema rejects non-object', () => {
    const result = plugin.configSchema.safeParse('not an object');
    expect(result.success).toBe(false);
  });

  it('registers tools when config is valid', async () => {
    const registerTool = vi.fn();
    const on = vi.fn();
    const api = {
      pluginConfig: {
        hubUrl: 'http://localhost:7007',
      },
      logger: { info: vi.fn(), warn: vi.fn(), error: vi.fn() },
      registerTool,
      on,
    };

    await plugin.register(api);

    expect(registerTool).toHaveBeenCalledTimes(2);

    // Verify pull tool
    const pullTool = registerTool.mock.calls[0][0];
    expect(pullTool.name).toBe('personal_data_pull');

    // Verify propose tool
    const proposeTool = registerTool.mock.calls[1][0];
    expect(proposeTool.name).toBe('personal_data_propose');

    // Verify hook registration
    expect(on).toHaveBeenCalledWith('before_agent_start', expect.any(Function));
  });

  it('before_agent_start hook returns system prompt', async () => {
    const on = vi.fn();
    const api = {
      pluginConfig: {
        hubUrl: 'http://localhost:7007',
      },
      logger: { info: vi.fn(), warn: vi.fn(), error: vi.fn() },
      registerTool: vi.fn(),
      on,
    };

    await plugin.register(api);

    // Get the registered hook handler
    const hookCall = on.mock.calls.find((c: unknown[]) => c[0] === 'before_agent_start');
    expect(hookCall).toBeDefined();

    const handler = hookCall![1] as (event: unknown) => Promise<{ systemPromptAppend: string }>;
    const result = await handler({});
    expect(result.systemPromptAppend).toContain('PersonalDataHub');
    expect(result.systemPromptAppend).toContain('personal_data_pull');
    expect(result.systemPromptAppend).toContain('personal_data_propose');
  });

  describe('auto-setup', () => {
    it('auto-discovers hub when config is empty', async () => {
      const registerTool = vi.fn();
      const on = vi.fn();
      const mockFetch = vi.fn();
      vi.stubGlobal('fetch', mockFetch);

      // discoverHub probes localhost:3000 — succeeds
      mockFetch
        .mockResolvedValueOnce({
          ok: true,
          json: () => Promise.resolve({ ok: true, version: '0.1.0' }),
        });

      const api = {
        pluginConfig: undefined,
        logger: { info: vi.fn(), warn: vi.fn(), error: vi.fn() },
        registerTool,
        on,
      };

      await plugin.register(api);

      expect(registerTool).toHaveBeenCalledTimes(2);
      expect(api.logger.info).toHaveBeenCalledWith(
        expect.stringContaining('Discovered hub'),
      );
    });

    it('falls back to warning when no hub is running', async () => {
      const registerTool = vi.fn();
      const on = vi.fn();
      const mockFetch = vi.fn();
      vi.stubGlobal('fetch', mockFetch);

      // All discovery attempts fail
      mockFetch.mockRejectedValue(new Error('ECONNREFUSED'));

      const api = {
        pluginConfig: undefined,
        logger: { info: vi.fn(), warn: vi.fn(), error: vi.fn() },
        registerTool,
        on,
      };

      await plugin.register(api);

      expect(registerTool).not.toHaveBeenCalled();
      expect(api.logger.warn).toHaveBeenCalledWith(
        expect.stringContaining('npx pdh init'),
      );
    });

    it('uses config file when pluginConfig and env vars are missing', async () => {
      const { readConfig } = await import('./setup.js');
      const mockedReadConfig = vi.mocked(readConfig);
      mockedReadConfig.mockReturnValueOnce({
        hubUrl: 'http://localhost:5555',
      });

      const registerTool = vi.fn();
      const on = vi.fn();
      const api = {
        pluginConfig: undefined,
        logger: { info: vi.fn(), warn: vi.fn(), error: vi.fn() },
        registerTool,
        on,
      };

      await plugin.register(api);

      expect(registerTool).toHaveBeenCalledTimes(2);
      expect(api.logger.info).toHaveBeenCalledWith(
        expect.stringContaining('Configured from config file'),
      );
    });

    it('uses environment variables when pluginConfig is missing', async () => {
      process.env.PDH_HUB_URL = 'http://localhost:9999';

      const registerTool = vi.fn();
      const on = vi.fn();
      const api = {
        pluginConfig: undefined,
        logger: { info: vi.fn(), warn: vi.fn(), error: vi.fn() },
        registerTool,
        on,
      };

      await plugin.register(api);

      expect(registerTool).toHaveBeenCalledTimes(2);
      expect(api.logger.info).toHaveBeenCalledWith(
        expect.stringContaining('Configured from environment variables'),
      );

      delete process.env.PDH_HUB_URL;
    });

    it('warns with missing config when no config is passed', async () => {
      // Stub fetch so discoverHub fails
      const mockFetch = vi.fn();
      vi.stubGlobal('fetch', mockFetch);
      mockFetch.mockRejectedValue(new Error('ECONNREFUSED'));

      const registerTool = vi.fn();
      const on = vi.fn();
      const api = {
        pluginConfig: undefined,
        logger: { info: vi.fn(), warn: vi.fn(), error: vi.fn() },
        registerTool,
        on,
      };

      await plugin.register(api);

      expect(registerTool).not.toHaveBeenCalled();
      expect(api.logger.warn).toHaveBeenCalledWith(
        expect.stringContaining('Missing hubUrl'),
      );
    });
  });
});
```

### src/index.ts

```typescript
/**
 * PersonalDataHub — OpenClaw skill for interacting with PersonalDataHub.
 *
 * Registers tools that let the agent pull personal data and propose
 * outbound actions through the PersonalDataHub access control gateway.
 *
 * Config resolution order:
 *   1. Plugin config (hubUrl passed directly)
 *   2. Environment variable (PDH_HUB_URL)
 *   3. Config file (~/.pdh/config.json, written by npx pdh init)
 *   4. Auto-discovery (probe localhost)
 */

import { HubClient } from './hub-client.js';
import { createPullTool, createProposeTool } from './tools.js';
import { PERSONAL_DATA_SYSTEM_PROMPT } from './prompts.js';
import { discoverHub, readConfig } from './setup.js';

export interface PersonalDataHubPluginConfig {
  hubUrl: string;
}

export default {
  id: 'personaldatahub',
  name: 'Personal Data Hub',
  description: 'Unified interface to personal data through PersonalDataHub access control gateway',

  configSchema: {
    safeParse(value: unknown) {
      if (!value || typeof value !== 'object' || Array.isArray(value)) {
        return {
          success: false as const,
          error: { issues: [{ path: [], message: 'expected config object' }] },
        };
      }
      const cfg = value as Record<string, unknown>;
      if (!cfg.hubUrl || typeof cfg.hubUrl !== 'string') {
        return {
          success: false as const,
          error: { issues: [{ path: ['hubUrl'], message: 'hubUrl is required and must be a string' }] },
        };
      }
      return { success: true as const, data: value };
    },
    jsonSchema: {
      type: 'object',
      additionalProperties: false,
      properties: {
        hubUrl: { type: 'string' },
      },
      required: ['hubUrl'],
    },
  },

  async register(api: {
    pluginConfig?: Record<string, unknown>;
    logger: { info: (msg: string) => void; warn: (msg: string) => void; error: (msg: string) => void };
    registerTool: (tool: unknown) => void;
    on: (hook: string, handler: (event: unknown) => Promise<unknown>) => void;
  }) {
    let config = api.pluginConfig as PersonalDataHubPluginConfig | undefined;

    // Step 2: Check environment variable
    if (!config?.hubUrl) {
      const envHubUrl = process.env.PDH_HUB_URL;
      if (envHubUrl) {
        config = { hubUrl: envHubUrl };
        api.logger.info(`PersonalDataHub: Configured from environment variables (hub: ${envHubUrl})`);
      }
    }

    // Step 3: Check config file (~/.pdh/config.json)
    if (!config?.hubUrl) {
      const cfg = readConfig();
      if (cfg) {
        config = { hubUrl: cfg.hubUrl };
        api.logger.info(`PersonalDataHub: Configured from config file (hub: ${cfg.hubUrl})`);
      }
    }

    // Step 4: Auto-discovery — probe localhost
    if (!config?.hubUrl) {
      api.logger.info('PersonalDataHub: Config incomplete, attempting auto-discovery...');

      try {
        const hubUrl = await discoverHub();
        if (hubUrl) {
          config = { hubUrl };
          api.logger.info(`PersonalDataHub: Discovered hub at ${hubUrl}`);
        }
      } catch (err) {
        api.logger.warn(
          `PersonalDataHub: Auto-discovery failed: ${(err as Error).message}`,
        );
      }
    }

    if (!config?.hubUrl) {
      api.logger.warn(
        'PersonalDataHub: Missing hubUrl. Could not find a running hub.\n' +
        '  To set up PersonalDataHub:\n' +
        '  1. Run: npx pdh init\n' +
        '  2. Run: npx pdh start\n' +
        '  3. Restart the agent — it will auto-connect.\n' +
        '  Or configure manually: { "hubUrl": "http://localhost:3000" }',
      );
      return;
    }

    const client = new HubClient({
      hubUrl: config.hubUrl,
    });

    api.logger.info(`PersonalDataHub: Registering tools (hub: ${config.hubUrl})`);

    api.registerTool(createPullTool(client));
    api.registerTool(createProposeTool(client));

    api.on('before_agent_start', async (_event: unknown) => {
      return { systemPromptAppend: PERSONAL_DATA_SYSTEM_PROMPT };
    });
  },
};

// Re-export for direct usage
export { HubClient, HubApiError } from './hub-client.js';
export type { HubClientConfig, PullParams, ProposeParams, PullResult, ProposeResult } from './hub-client.js';
export { createPullTool, createProposeTool } from './tools.js';
export { PERSONAL_DATA_SYSTEM_PROMPT } from './prompts.js';
export { checkHub, discoverHub, readConfig } from './setup.js';
```

### src/prompts.ts

```typescript
/**
 * System prompt that teaches the agent how to work with personal data
 * through PersonalDataHub.
 */

export const PERSONAL_DATA_SYSTEM_PROMPT = `You have access to personal data through the PersonalDataHub access control gateway. PersonalDataHub mediates access to the user's data sources, applying access control policies set by the data owner.

## Available Sources

### Gmail (via PersonalDataHub pull)
- Data type: "email"
- Fields that may be available (depending on owner's policy): title, body, author_name, author_email, participants, labels, attachments, threadId, isUnread, snippet, timestamp
- Some fields may be redacted or excluded based on the owner's access control settings
- Use the \`personal_data_pull\` tool to fetch emails

### GitHub (direct access)
- GitHub access is managed via your own credentials — the owner controls which repos you can access through PersonalDataHub's access control
- You do NOT use the pull tool for GitHub; instead, use your own GitHub tools directly
- PersonalDataHub only controls the boundary (which repos, what permission level)

## Key Principles

1. **Every request must include a clear purpose**: When pulling data or proposing actions, always provide a descriptive \`purpose\` string explaining why the data is needed. This is logged for the owner's transparency.

2. **Data may be filtered or redacted**: The owner controls what data you see. Fields may be missing, bodies may be truncated, and sensitive information (SSNs, credit cards, phone numbers) may be replaced with [REDACTED]. Treat whatever data you receive as the complete, authorized view.

3. **Outbound actions require owner approval**: When you want to send, reply, or draft an email, use the \`personal_data_propose\` tool. This creates a staging entry that the owner must approve before execution. Never promise the user that an email has been sent — it's pending until the owner approves.

4. **Multi-step workflows**: You can compose complex workflows by combining pulls and proposals:
   - Pull emails → analyze them → propose draft replies
   - Pull emails with a query → summarize findings
   - Pull emails → filter locally → propose actions based on results

## Query Syntax for Gmail

When pulling Gmail data, you can pass \`params.query\` using Gmail search syntax:
- \`is:unread\` — unread emails
- \`from:alice\` — emails from Alice
- \`newer_than:1d\` — emails from the last day
- \`subject:report\` — emails with "report" in subject
- Combine: \`is:unread from:alice newer_than:7d\`

The Hub automatically applies the owner's boundary constraints (e.g., date cutoffs, label filters) on top of your query.

## Action Types for Gmail

When proposing actions, use these action types:
- \`draft_email\`: Create a draft email. Required fields: \`to\`, \`subject\`, \`body\`. Optional: \`in_reply_to\` (message ID for threading).
- \`send_email\`: Send an email directly. Required fields: \`to\`, \`subject\`, \`body\`. The owner must approve before it sends.
- \`reply_email\`: Reply to a thread. Required fields: \`to\`, \`subject\`, \`body\`, \`in_reply_to\`.
`;
```

### src/setup.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { checkHub, discoverHub, readConfig, DEFAULT_HUB_URLS, CONFIG_PATH } from './setup.js';

describe('Setup Module', () => {
  let mockFetch: ReturnType<typeof vi.fn>;

  beforeEach(() => {
    mockFetch = vi.fn();
    vi.stubGlobal('fetch', mockFetch);
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  describe('checkHub', () => {
    it('returns ok:true when hub responds with {ok:true}', async () => {
      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve({ ok: true, version: '0.1.0' }),
      });

      const result = await checkHub('http://localhost:3000');
      expect(result.ok).toBe(true);
      expect(result.version).toBe('0.1.0');
      expect(mockFetch).toHaveBeenCalledWith(
        'http://localhost:3000/health',
        expect.objectContaining({ signal: expect.any(AbortSignal) }),
      );
    });

    it('returns ok:false when hub returns non-ok HTTP status', async () => {
      mockFetch.mockResolvedValue({ ok: false });
      const result = await checkHub('http://localhost:3000');
      expect(result.ok).toBe(false);
    });

    it('returns ok:false when fetch throws (hub unreachable)', async () => {
      mockFetch.mockRejectedValue(new Error('ECONNREFUSED'));
      const result = await checkHub('http://localhost:3000');
      expect(result.ok).toBe(false);
    });

    it('strips trailing slash from hubUrl', async () => {
      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve({ ok: true }),
      });
      await checkHub('http://localhost:3000/');
      expect(mockFetch.mock.calls[0][0]).toBe('http://localhost:3000/health');
    });
  });

  describe('discoverHub', () => {
    it('returns the first URL that responds', async () => {
      mockFetch
        .mockRejectedValueOnce(new Error('ECONNREFUSED'))
        .mockResolvedValueOnce({
          ok: true,
          json: () => Promise.resolve({ ok: true }),
        });

      const url = await discoverHub();
      expect(url).toBe('http://localhost:7007');
    });

    it('returns null when no hub found', async () => {
      mockFetch.mockRejectedValue(new Error('ECONNREFUSED'));
      const url = await discoverHub();
      expect(url).toBeNull();
    });

    it('probes expected default URLs', () => {
      expect(DEFAULT_HUB_URLS).toContain('http://localhost:3000');
      expect(DEFAULT_HUB_URLS).toContain('http://localhost:7007');
    });
  });

  describe('readConfig', () => {
    it('returns config from file or null without throwing', () => {
      // This test just verifies readConfig doesn't throw
      const cfg = readConfig();
      expect(cfg === null || (typeof cfg === 'object' && !!cfg.hubUrl)).toBe(true);
    });

    it('exports CONFIG_PATH', () => {
      expect(CONFIG_PATH).toContain('.pdh');
      expect(CONFIG_PATH).toContain('config.json');
    });
  });
});
```

### src/setup.ts

```typescript
/**
 * Hub discovery and setup utilities.
 *
 * Used by the skill to detect a running PersonalDataHub.
 * All communication is over HTTP — no dependency on the main
 * PersonalDataHub source.
 */

import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { homedir } from 'node:os';

export interface HealthCheckResult {
  ok: boolean;
  version?: string;
}

export interface HubConfig {
  hubUrl: string;
  hubDir?: string;
}

/** Path to the config file written by `npx pdh init`. */
export const CONFIG_PATH = join(homedir(), '.pdh', 'config.json');

/**
 * Read config from ~/.pdh/config.json.
 * Returns null if the file doesn't exist or is malformed.
 */
export function readConfig(): HubConfig | null {
  try {
    if (!existsSync(CONFIG_PATH)) return null;
    const raw = readFileSync(CONFIG_PATH, 'utf-8');
    const parsed = JSON.parse(raw);
    if (parsed.hubUrl) return parsed as HubConfig;
    return null;
  } catch {
    return null;
  }
}

/**
 * Check if a PersonalDataHub is reachable at the given URL.
 * Hits GET /health and returns the result.
 */
export async function checkHub(hubUrl: string, timeoutMs = 3000): Promise<HealthCheckResult> {
  const url = hubUrl.replace(/\/+$/, '');
  try {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeoutMs);

    const res = await fetch(`${url}/health`, {
      signal: controller.signal,
    });
    clearTimeout(timer);

    if (!res.ok) {
      return { ok: false };
    }

    const body = await res.json() as { ok?: boolean; version?: string };
    return {
      ok: body.ok === true,
      version: body.version,
    };
  } catch {
    return { ok: false };
  }
}

/** Common default hub URLs to probe during discovery. */
export const DEFAULT_HUB_URLS = [
  'http://localhost:3000',
  'http://localhost:7007',
  'http://127.0.0.1:3000',
  'http://127.0.0.1:7007',
];

/**
 * Try to discover a running PersonalDataHub by probing common URLs.
 * Returns the first URL that responds to /health, or null.
 */
export async function discoverHub(): Promise<string | null> {
  for (const url of DEFAULT_HUB_URLS) {
    const result = await checkHub(url, 2000);
    if (result.ok) {
      return url;
    }
  }
  return null;
}
```

### src/tools.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { HubClient } from './hub-client.js';
import { createPullTool, createProposeTool } from './tools.js';

describe('Tools', () => {
  let client: HubClient;
  let mockFetch: ReturnType<typeof vi.fn>;

  beforeEach(() => {
    mockFetch = vi.fn();
    client = new HubClient({
      hubUrl: 'http://localhost:7007',
      apiKey: 'pk_test_abc123',
    });
    vi.stubGlobal('fetch', mockFetch);
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  describe('personal_data_pull tool', () => {
    it('has correct name and description', () => {
      const tool = createPullTool(client);
      expect(tool.name).toBe('personal_data_pull');
      expect(tool.label).toBe('Pull Personal Data');
      expect(tool.description).toContain('PersonalDataHub');
      expect(tool.parameters.required).toContain('source');
      expect(tool.parameters.required).toContain('purpose');
    });

    it('calls client.pull with correct params and returns formatted result', async () => {
      const pullData = {
        ok: true,
        data: [
          {
            source: 'gmail',
            source_item_id: 'msg_1',
            type: 'email',
            timestamp: '2026-01-15T10:00:00Z',
            data: { title: 'Test', body: 'Hello world' },
          },
        ],
      };

      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve(pullData),
      });

      const tool = createPullTool(client);
      const result = await tool.execute('call_1', {
        source: 'gmail',
        type: 'email',
        query: 'is:unread from:alice',
        limit: 10,
        purpose: 'Find emails from Alice',
      });

      // Verify the HTTP call
      const body = JSON.parse(mockFetch.mock.calls[0][1].body);
      expect(body.source).toBe('gmail');
      expect(body.type).toBe('email');
      expect(body.params).toEqual({ query: 'is:unread from:alice', limit: 10 });
      expect(body.purpose).toBe('Find emails from Alice');

      // Verify tool return format
      expect(result.content).toHaveLength(1);
      expect(result.content[0].type).toBe('text');
      const parsed = JSON.parse(result.content[0].text!);
      expect(parsed.ok).toBe(true);
      expect(parsed.data).toHaveLength(1);
    });

    it('omits params when no query or limit provided', async () => {
      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve({ ok: true, data: [] }),
      });

      const tool = createPullTool(client);
      await tool.execute('call_2', {
        source: 'gmail',
        purpose: 'Fetch recent emails',
      });

      const body = JSON.parse(mockFetch.mock.calls[0][1].body);
      expect(body.params).toBeUndefined();
    });
  });

  describe('personal_data_propose tool', () => {
    it('has correct name and description', () => {
      const tool = createProposeTool(client);
      expect(tool.name).toBe('personal_data_propose');
      expect(tool.label).toBe('Propose Personal Data Action');
      expect(tool.description).toContain('staged');
      expect(tool.parameters.required).toContain('source');
      expect(tool.parameters.required).toContain('action_type');
      expect(tool.parameters.required).toContain('purpose');
    });

    it('calls client.propose with correct params', async () => {
      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve({ ok: true, actionId: 'act_456', status: 'pending_review' }),
      });

      const tool = createProposeTool(client);
      const result = await tool.execute('call_3', {
        source: 'gmail',
        action_type: 'draft_email',
        to: 'alice@company.com',
        subject: 'Re: Q4 Report',
        body: 'Looks good!',
        in_reply_to: 'msg_abc',
        purpose: 'Draft reply to Alice',
      });

      const body = JSON.parse(mockFetch.mock.calls[0][1].body);
      expect(body.source).toBe('gmail');
      expect(body.action_type).toBe('draft_email');
      expect(body.action_data).toEqual({
        to: 'alice@company.com',
        subject: 'Re: Q4 Report',
        body: 'Looks good!',
        in_reply_to: 'msg_abc',
      });
      expect(body.purpose).toBe('Draft reply to Alice');

      const parsed = JSON.parse(result.content[0].text!);
      expect(parsed.actionId).toBe('act_456');
      expect(parsed.status).toBe('pending_review');
    });

    it('omits in_reply_to when not provided', async () => {
      mockFetch.mockResolvedValue({
        ok: true,
        json: () => Promise.resolve({ ok: true, actionId: 'act_789', status: 'pending_review' }),
      });

      const tool = createProposeTool(client);
      await tool.execute('call_4', {
        source: 'gmail',
        action_type: 'send_email',
        to: 'bob@co.com',
        subject: 'Hello',
        body: 'Hi Bob',
        purpose: 'Send greeting',
      });

      const body = JSON.parse(mockFetch.mock.calls[0][1].body);
      expect(body.action_data.in_reply_to).toBeUndefined();
    });
  });
});
```

### src/tools.ts

```typescript
/**
 * OpenClaw tools that the agent can call to interact with personal data.
 */

import type { HubClient } from './hub-client.js';

/**
 * Tool parameter schemas using plain JSON Schema objects
 * (compatible with @sinclair/typebox Type.Object format).
 */
export const PULL_TOOL_SCHEMA = {
  type: 'object' as const,
  properties: {
    source: {
      type: 'string' as const,
      description: 'The data source to pull from (e.g., "gmail")',
    },
    type: {
      type: 'string' as const,
      description: 'The data type to pull (e.g., "email"). Optional.',
    },
    query: {
      type: 'string' as const,
      description: 'Search query in source-native syntax (e.g., Gmail search syntax: "is:unread from:alice"). Optional.',
    },
    limit: {
      type: 'number' as const,
      description: 'Maximum number of results to return. Optional.',
    },
    purpose: {
      type: 'string' as const,
      description: 'A clear description of why this data is needed. Required for transparency and audit.',
    },
  },
  required: ['source', 'purpose'] as const,
};

export const PROPOSE_TOOL_SCHEMA = {
  type: 'object' as const,
  properties: {
    source: {
      type: 'string' as const,
      description: 'The source service for this action (e.g., "gmail")',
    },
    action_type: {
      type: 'string' as const,
      description: 'The type of action to propose (e.g., "draft_email", "send_email", "reply_email")',
    },
    to: {
      type: 'string' as const,
      description: 'Recipient email address',
    },
    subject: {
      type: 'string' as const,
      description: 'Email subject line',
    },
    body: {
      type: 'string' as const,
      description: 'Email body content',
    },
    in_reply_to: {
      type: 'string' as const,
      description: 'Message ID to reply to (for reply_email and threaded draft_email). Optional.',
    },
    purpose: {
      type: 'string' as const,
      description: 'A clear description of why this action is being proposed. Required for transparency and audit.',
    },
  },
  required: ['source', 'action_type', 'to', 'subject', 'body', 'purpose'] as const,
};

/**
 * Create the personal_data_pull tool definition.
 */
export function createPullTool(client: HubClient) {
  return {
    name: 'personal_data_pull',
    label: 'Pull Personal Data',
    description:
      'Pull personal data from a source through the PersonalDataHub access control gateway. ' +
      'Data is filtered, redacted, and shaped according to the owner\'s access control policy. ' +
      'Always provide a clear purpose explaining why the data is needed.',
    parameters: PULL_TOOL_SCHEMA,
    async execute(_toolCallId: string, args: Record<string, unknown>) {
      const source = args.source as string;
      const purpose = args.purpose as string;
      const type = args.type as string | undefined;
      const query = args.query as string | undefined;
      const limit = args.limit as number | undefined;

      const params: Record<string, unknown> = {};
      if (query) params.query = query;
      if (limit) params.limit = limit;

      const result = await client.pull({
        source,
        type,
        params: Object.keys(params).length > 0 ? params : undefined,
        purpose,
      });

      return {
        content: [
          {
            type: 'text' as const,
            text: JSON.stringify(result, null, 2),
          },
        ],
      };
    },
  };
}

/**
 * Create the personal_data_propose tool definition.
 */
export function createProposeTool(client: HubClient) {
  return {
    name: 'personal_data_propose',
    label: 'Propose Personal Data Action',
    description:
      'Propose an outbound action (e.g., draft email, send email) through the PersonalDataHub access control gateway. ' +
      'The action is staged for owner review — it will NOT execute until the owner approves it in the PersonalDataHub GUI. ' +
      'Always provide a clear purpose explaining why this action is being proposed.',
    parameters: PROPOSE_TOOL_SCHEMA,
    async execute(_toolCallId: string, args: Record<string, unknown>) {
      const source = args.source as string;
      const action_type = args.action_type as string;
      const purpose = args.purpose as string;

      const action_data: Record<string, unknown> = {
        to: args.to,
        subject: args.subject,
        body: args.body,
      };
      if (args.in_reply_to) {
        action_data.in_reply_to = args.in_reply_to;
      }

      const result = await client.propose({
        source,
        action_type,
        action_data,
        purpose,
      });

      return {
        content: [
          {
            type: 'text' as const,
            text: JSON.stringify(result, null, 2),
          },
        ],
      };
    },
  };
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2023",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "declaration": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src/**/*.ts"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    include: ['src/**/*.test.ts'],
    exclude: ['dist/**', 'node_modules/**'],
  },
});
```

