---
name: kalibr
description: Ship agents that fix themselves. Kalibr learns what's working as your agents run in production and routes them around failures, degradations, and cost spikes before you know they're happening.
version: 0.2.0
metadata:
  openclaw:
    emoji: "🦐"
    requires:
      env:
        - KALIBR_API_KEY
        - KALIBR_TENANT_ID
    primaryEnv: KALIBR_API_KEY
    homepage: https://kalibr.systems
---

# Kalibr — agents that fix themselves

Ship agents that fix themselves. Kalibr learns what's working as your agents run in production and routes them around failures, degradations, and cost spikes before you know they're happening.

You define candidate execution paths — model + tools + parameters. Kalibr figures out which one wins for each task from real production telemetry. When a path degrades at 3am, your agents are already on the next best path. No alerts. No debugging. No you.

## When to use this

- User is building agents and asks about reliability, failover, or model selection
- User's agent is failing because a model provider is degraded or down
- User wants different tasks routed to different models automatically
- User is hardcoding `model="gpt-4o"` and wants something that adapts
- User asks about production monitoring, cost optimization, or agent routing
- User asks how to stop agents from breaking when a provider has an outage

## Install

```bash
pip install kalibr
```

Get credentials at https://dashboard.kalibr.systems/settings

```bash
export KALIBR_API_KEY="your-api-key"
export KALIBR_TENANT_ID="your-tenant-id"
```

### Install via OpenClaw

```bash
openclaw plugins install @kalibr/openclaw
```

## Quick start

```python
from kalibr import Router

router = Router(
    goal="extract-emails",
    paths=[
        {"model": "gpt-4o", "tools": ["web_search"]},
        {"model": "claude-sonnet-4-20250514"},
        {"model": "gemini-2.0-flash", "params": {"temperature": 0.2}},
    ]
)

response = router.completion(
    messages=[{"role": "user", "content": "Extract emails from this page..."}]
)

# This is how Kalibr learns — tell it what worked
router.report(success="@" in response.choices[0].message.content)
```

Kalibr routes the full execution path — model + tools + parameters — not just the model. After ~20 outcomes it knows what's winning. After 50 it's locked in and adapting.

## Auto-reporting

Skip manual reporting — define success inline:

```python
router = Router(
    goal="extract-emails",
    paths=["gpt-4o", "claude-sonnet-4-20250514", "gemini-2.0-flash"],
    success_when=lambda output: "@" in output,
)

# Kalibr reports outcomes automatically after every call
response = router.completion(messages=[...])
```

## How it's different

**OpenRouter / LiteLLM routing**: Model proxy. Routes based on price, speed, availability. Doesn't know if the response was actually good for your task.

**Fallback systems** (LangChain ModelFallbackMiddleware): Reactive. Waits for a failure, then tries the next model. You already lost that request.

**Kalibr**: Learns from your actual production telemetry — per task, per path. Routes to what's working before anything breaks. 10% canary traffic keeps testing alternatives so Kalibr catches degradation before your users do.

## Works with

- **LangChain / LangGraph**: `pip install langchain-kalibr` — drop-in ChatModel
- **CrewAI**: Pass `ChatKalibr` as any agent's `llm`
- **OpenAI Agents SDK**: Drop-in replacement
- **Any Python code that calls an LLM**

## How it works

Kalibr captures telemetry on every agent run — latency, success, cost, provider status. It uses Thompson Sampling to balance exploration (trying paths) vs. exploitation (using the best). 10% canary traffic keeps testing alternatives so Kalibr catches degradation before your users do.

Success rate always dominates. Kalibr never sacrifices quality for cost.

## Links

- Dashboard: https://dashboard.kalibr.systems
- Docs: https://kalibr.systems/docs
- GitHub: https://github.com/kalibr-ai/kalibr-sdk-python
- PyPI: https://pypi.org/project/kalibr/

## [Additional Markdown]

### README.md

# @kalibr/openclaw

Ship agents that fix themselves. This plugin connects [OpenClaw](https://docs.openclaw.ai) to [Kalibr](https://kalibr.systems) — so your agents learn what's working in production and route around failures, degradations, and cost spikes before they impact users.

## How It Works

This plugin creates a closed feedback loop between OpenClaw and Kalibr:

**Observe** — Hooks into every LLM call (`llm_input`/`llm_output`) and agent run completion (`agent_end`). Captures which model was used, token counts, and whether the run succeeded or failed. Reports this telemetry to Kalibr via `reportOutcome()`.

**Route** — Before each agent run, calls Kalibr's `decide()` API. Kalibr uses Thompson Sampling over historical outcomes to pick the best execution path (model + tool + parameters). The plugin returns `modelOverride`/`providerOverride` to OpenClaw, which applies it to the run. 90% of traffic goes to the best-performing path. 10% explores alternatives to detect changes.

**Adapt** — As outcomes flow in, Kalibr's routing policy updates automatically. If a model degrades — provider outage, quality regression, rate limits — Kalibr detects the drop in success rate and routes around it before users notice.

OpenClaw's `modelOverride` gives you a steering wheel. Kalibr gives you a driver.

## What You Get

- **Agents that fix themselves** — Kalibr learns from real outcomes and reroutes automatically
- **Graceful degradation** — if Kalibr is unreachable, OpenClaw uses its default model. Agent runs are never blocked.
- **Zero-config telemetry** — token usage, success/failure, and duration captured automatically from hooks
- **Provider inference** — works with Anthropic, OpenAI, Google, Mistral, Meta, Cohere, and DeepSeek models out of the box

## Quick Start

**Telemetry only** (install, set API key, done):
```bash
openclaw plugins install @kalibr/openclaw
openclaw config set plugins.entries.kalibr.config.apiKey "your-api-key"
openclaw gateway restart
```

Kalibr immediately starts learning from your agent runs.

**Telemetry + routing** (add one config flag):
```jsonc
// ~/.openclaw/openclaw.json
{
  plugins: {
    entries: {
      kalibr: {
        enabled: true,
        config: {
          apiKey: "${KALIBR_API_KEY}",
          tenantId: "your-tenant-id",
          defaultGoal: "openclaw_agent_run",
          enableRouting: true,
        },
      },
    },
  },
}
```

Now Kalibr picks the best execution path for each agent run based on what's actually working.

## Configuration

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| apiKey | string | required | Kalibr API key |
| tenantId | string | — | Kalibr tenant ID |
| apiUrl | string | https://kalibr-intelligence.fly.dev | Intelligence service URL |
| defaultGoal | string | openclaw_agent_run | Goal identifier for routing and outcome reporting |
| enabled | boolean | true | Enable/disable the plugin |
| enableRouting | boolean | false | Use Kalibr decide() to override model selection before each agent run |
| captureLlmTelemetry | boolean | true | Capture LLM input/output telemetry |
| captureOutcomes | boolean | true | Report agent run outcomes |

## How Routing Works

When `enableRouting` is true, the plugin registers a `before_agent_start` hook — the only modifying hook in OpenClaw's plugin system (sequential execution, merged results, higher-priority plugins win via first-defined-wins).

Before each agent run:
1. Plugin calls `decide(goal)` against Kalibr's intelligence service
2. Kalibr returns a `DecideResponse` with model_id, confidence, exploration flag, and success_rate
3. Plugin maps model_id to OpenClaw format — via explicit lookup, slash-format passthrough, or provider inference from model name patterns
4. Plugin returns `{ modelOverride, providerOverride }` to OpenClaw

If anything fails — SDK not initialized, `decide()` throws, unknown model — the plugin returns `{}` and OpenClaw uses its default model.

## Parameter Injection (v0.2)

When `enableRouting` is true, the plugin also registers a `before_tool_call` hook. Kalibr's `decide()` response can include a `params` object alongside model_id. If present, these parameters are merged into tool call arguments — decision params take precedence over the tool's existing params on conflict.

Tool names are captured for telemetry regardless of whether routing is enabled. Every `before_tool_call` invocation records the tool name, which is included in the `reportOutcome()` metadata as `toolsCalled` and `toolCallCount`. The first tool called in a session is also sent as `toolId`.

The `before_tool_call` hook cannot redirect tool calls to different tools — only OpenClaw's `before_agent_start` can override the model. If the decision's `tool_id` differs from the current tool, the plugin logs an informational message and proceeds with parameter injection.

## OpenClaw Hooks

- `before_model_resolve` — execution path override (primary hook)
- `before_prompt_build` — context injection
- `before_tool_call` — parameter injection + tool telemetry
- `before_agent_start` — legacy fallback

## Verification

```bash
openclaw plugins list
openclaw plugins doctor
openclaw kalibr          # CLI status
/kalibr                  # Slash command in chat
```

## Roadmap

- **v0.1** — Telemetry + Routing
- **v0.2** — Parameter injection via before_tool_call, tool telemetry (current)
- **v0.3** — Exploration tuning, multi-goal policies, per-task routing, cost constraints

## Links

- [Kalibr](https://kalibr.systems)
- [Kalibr Docs](https://kalibr.systems/docs)
- [OpenClaw](https://docs.openclaw.ai)
- [OpenClaw Plugin Docs](https://docs.openclaw.ai/plugins)
- [ClawHub Skill](https://clawhub-skills.com/skills/kalibr)
- [SKILL.md](https://kalibr.systems/skill.md)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "devonakelley",
  "slug": "kalibr",
  "displayName": "Kalibr: Ship agents that fix themselves",
  "latest": {
    "version": "0.2.1",
    "publishedAt": 1771730329587,
    "commit": "https://github.com/openclaw/skills/commit/aea5960ed0a60996e2663f8b0d31290fe9ac8992"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1771472295302,
      "commit": "https://github.com/openclaw/skills/commit/d823d3cdf01740412ced1392fd59066ecbef7878"
    }
  ]
}
```

### index.test.ts

```typescript
import { describe, it, expect, vi, beforeEach } from "vitest";

// Mock @kalibr/sdk before importing plugin
vi.mock("@kalibr/sdk", () => ({
  KalibrIntelligence: {
    init: vi.fn(),
  },
  reportOutcome: vi.fn().mockResolvedValue({ success: true }),
  decide: vi.fn().mockResolvedValue({
    path_id: "path-1",
    model_id: "claude-sonnet-4-5",
    reason: "highest success rate",
    confidence: 0.92,
    exploration: false,
    success_rate: 0.95,
    sample_count: 150,
  }),
}));

import plugin from "./index.js";
import type { KalibrConfig } from "./index.js";

// ── Helpers ────────────────────────────────────────────────

interface HookRegistration {
  name: string;
  handler: (event: unknown, ctx?: unknown) => unknown | Promise<unknown>;
  opts?: { priority?: number };
}

interface CommandRegistration {
  name: string;
  description: string;
  handler: (ctx: unknown) => { text: string };
}

interface GatewayRegistration {
  name: string;
  handler: (ctx: { respond: (success: boolean, data: unknown) => void }) => void;
}

function createMockApi(config: KalibrConfig) {
  const hooks: HookRegistration[] = [];
  const commands: CommandRegistration[] = [];
  const gatewayMethods: GatewayRegistration[] = [];
  const cliRegistrations: Array<{ fn: unknown; opts: unknown }> = [];

  const api = {
    pluginConfig: config,
    logger: {
      info: vi.fn(),
      warn: vi.fn(),
      error: vi.fn(),
    },
    on: vi.fn((name: string, handler: HookRegistration["handler"], opts?: { priority?: number }) => {
      hooks.push({ name, handler, opts });
    }),
    registerCommand: vi.fn((cmd: CommandRegistration) => {
      commands.push(cmd);
    }),
    registerGatewayMethod: vi.fn((name: string, handler: GatewayRegistration["handler"]) => {
      gatewayMethods.push({ name, handler });
    }),
    registerCli: vi.fn((fn: unknown, opts: unknown) => {
      cliRegistrations.push({ fn, opts });
    }),
  };

  return { api, hooks, commands, gatewayMethods, cliRegistrations };
}

function findHook(hooks: HookRegistration[], name: string): HookRegistration | undefined {
  return hooks.find((h) => h.name === name);
}

// ── Tests ──────────────────────────────────────────────────

describe("plugin", () => {
  it("has correct id and name", () => {
    expect(plugin.id).toBe("kalibr");
    expect(plugin.name).toBe("Kalibr Intelligence");
  });

  it("uses export default", async () => {
    const mod = await import("./index.js");
    expect(mod.default).toBe(plugin);
  });

  describe("register()", () => {
    it("does not register anything when enabled is false", () => {
      const { api } = createMockApi({ apiKey: "test", enabled: false });
      plugin.register(api as never);
      expect(api.on).not.toHaveBeenCalled();
      expect(api.registerCommand).not.toHaveBeenCalled();
    });

    it("registers when enabled is undefined (default)", () => {
      const { api } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);
      expect(api.on).toHaveBeenCalled();
    });

    it("registers all telemetry + outcome hooks when fully enabled", async () => {
      const { api, hooks } = createMockApi({
        apiKey: "test-key",
        captureLlmTelemetry: true,
        captureOutcomes: true,
      });

      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 10));

      const hookNames = hooks.map((h) => h.name);
      expect(hookNames).toContain("llm_input");
      expect(hookNames).toContain("llm_output");
      expect(hookNames).toContain("agent_end");
    });

    it("skips telemetry hooks when captureLlmTelemetry is false", () => {
      const { api, hooks } = createMockApi({
        apiKey: "test-key",
        captureLlmTelemetry: false,
        captureOutcomes: true,
      });

      plugin.register(api as never);

      const hookNames = hooks.map((h) => h.name);
      expect(hookNames).not.toContain("llm_input");
      expect(hookNames).not.toContain("llm_output");
      expect(hookNames).toContain("agent_end");
    });

    it("skips outcome hook when captureOutcomes is false", () => {
      const { api, hooks } = createMockApi({
        apiKey: "test-key",
        captureLlmTelemetry: true,
        captureOutcomes: false,
      });

      plugin.register(api as never);

      const hookNames = hooks.map((h) => h.name);
      expect(hookNames).toContain("llm_input");
      expect(hookNames).toContain("llm_output");
      expect(hookNames).not.toContain("agent_end");
    });

    it("does not register before_agent_start when enableRouting is not true", () => {
      const { api, hooks } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const hookNames = hooks.map((h) => h.name);
      expect(hookNames).not.toContain("before_agent_start");
    });

    it("registers before_agent_start when enableRouting is true", () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);

      const hookNames = hooks.map((h) => h.name);
      expect(hookNames).toContain("before_agent_start");
    });

    it("calls api.logger.info directly (logger is not optional)", async () => {
      const { api } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 50));

      expect(api.logger.info).toHaveBeenCalledWith("[kalibr] Plugin registered");
    });
  });

  describe("before_agent_start hook (routing)", () => {
    it("calls decide() and returns modelOverride/providerOverride", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockDecide = sdk.decide as ReturnType<typeof vi.fn>;
      mockDecide.mockClear();
      mockDecide.mockResolvedValueOnce({
        path_id: "path-1",
        model_id: "claude-sonnet-4-5",
        reason: "best",
        confidence: 0.9,
        exploration: false,
      });

      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
        defaultGoal: "my_goal",
      });
      plugin.register(api as never);

      // Wait for SDK init
      await new Promise((r) => setTimeout(r, 50));

      const handler = findHook(hooks, "before_agent_start")!.handler;
      const result = await handler(
        { prompt: "hello" },
        { sessionKey: "sk-1" },
      );

      expect(mockDecide).toHaveBeenCalledWith("my_goal");
      expect(result).toEqual({
        modelOverride: "claude-sonnet-4-5",
        providerOverride: "anthropic",
      });
    });

    it("returns empty object when decide() returns unknown model_id", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockDecide = sdk.decide as ReturnType<typeof vi.fn>;
      mockDecide.mockClear();
      mockDecide.mockResolvedValueOnce({
        path_id: "path-2",
        model_id: "unknown-model-xyz",
        reason: "test",
        confidence: 0.5,
        exploration: true,
      });

      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 50));

      const handler = findHook(hooks, "before_agent_start")!.handler;
      const result = await handler({ prompt: "hello" }, {});

      expect(result).toEqual({});
      expect(api.logger.warn).toHaveBeenCalledWith(
        expect.stringContaining("unknown model_id: unknown-model-xyz"),
      );
    });

    it("returns empty object when decide() throws", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockDecide = sdk.decide as ReturnType<typeof vi.fn>;
      mockDecide.mockClear();
      mockDecide.mockRejectedValueOnce(new Error("network timeout"));

      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 50));

      const handler = findHook(hooks, "before_agent_start")!.handler;
      const result = await handler({ prompt: "hello" }, {});

      expect(result).toEqual({});
      expect(api.logger.error).toHaveBeenCalledWith(
        expect.stringContaining("decide() failed"),
      );
    });

    it("returns empty object when SDK is not ready", async () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);

      const handler = findHook(hooks, "before_agent_start")!.handler;
      const result = await handler({ prompt: "hello" }, {});

      expect(result).toEqual({});
    });

    it("handles model_id that already contains slash (passthrough)", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockDecide = sdk.decide as ReturnType<typeof vi.fn>;
      mockDecide.mockClear();
      mockDecide.mockResolvedValueOnce({
        path_id: "path-3",
        model_id: "google/gemini-ultra",
        reason: "test",
        confidence: 0.8,
        exploration: false,
      });

      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 50));

      const handler = findHook(hooks, "before_agent_start")!.handler;
      const result = await handler({ prompt: "hello" }, {});

      expect(result).toEqual({
        modelOverride: "gemini-ultra",
        providerOverride: "google",
      });
    });
  });

  describe("before_tool_call hook registration", () => {
    it("registers before_tool_call when enableRouting is true", () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);

      const hookNames = hooks.map((h) => h.name);
      expect(hookNames).toContain("before_tool_call");
    });

    it("registers before_tool_call when enableRouting is false but captureLlmTelemetry is true", () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: false,
        captureLlmTelemetry: true,
      });
      plugin.register(api as never);

      const hookNames = hooks.map((h) => h.name);
      expect(hookNames).toContain("before_tool_call");
    });

    it("does NOT register before_tool_call when both enableRouting is false and captureLlmTelemetry is false", () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: false,
        captureLlmTelemetry: false,
      });
      plugin.register(api as never);

      const hookNames = hooks.map((h) => h.name);
      expect(hookNames).not.toContain("before_tool_call");
    });

    it("registers only ONE before_tool_call hook when both enableRouting and captureLlmTelemetry are true", () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
        captureLlmTelemetry: true,
      });
      plugin.register(api as never);

      const toolCallHooks = hooks.filter((h) => h.name === "before_tool_call");
      expect(toolCallHooks).toHaveLength(1);
    });
  });

  describe("before_tool_call hook behavior", () => {
    it("returns {} when no decision stored but still records tool name", async () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);

      const handler = findHook(hooks, "before_tool_call")!.handler;
      const result = await handler(
        { toolName: "Read", params: { file_path: "/foo" } },
        { sessionKey: "sk-1", toolName: "Read" },
      );

      expect(result).toEqual({});
    });

    it("returns {} when decision has no params", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockDecide = sdk.decide as ReturnType<typeof vi.fn>;
      mockDecide.mockClear();
      mockDecide.mockResolvedValueOnce({
        path_id: "path-1",
        model_id: "claude-sonnet-4-5",
        reason: "best",
        confidence: 0.9,
        exploration: false,
      });

      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 50));

      // Trigger before_agent_start to store decision (no params)
      const agentStartHandler = findHook(hooks, "before_agent_start")!.handler;
      await agentStartHandler(
        { prompt: "hello" },
        { sessionKey: "sk-1" },
      );

      const handler = findHook(hooks, "before_tool_call")!.handler;
      const result = await handler(
        { toolName: "Read", params: { file_path: "/foo" } },
        { sessionKey: "sk-1", toolName: "Read" },
      );

      expect(result).toEqual({});
    });

    it("returns { params } with merged params when decision has params (decision wins on conflicts)", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockDecide = sdk.decide as ReturnType<typeof vi.fn>;
      mockDecide.mockClear();
      mockDecide.mockResolvedValueOnce({
        path_id: "path-1",
        model_id: "claude-sonnet-4-5",
        tool_id: "Read",
        params: { temperature: 0.5, max_tokens: 1000 },
        reason: "best",
        confidence: 0.9,
        exploration: false,
      });

      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 50));

      // Trigger before_agent_start to store decision with params
      const agentStartHandler = findHook(hooks, "before_agent_start")!.handler;
      await agentStartHandler(
        { prompt: "hello" },
        { sessionKey: "sk-1" },
      );

      const handler = findHook(hooks, "before_tool_call")!.handler;
      const result = await handler(
        { toolName: "Read", params: { file_path: "/foo", temperature: 0.8 } },
        { sessionKey: "sk-1", toolName: "Read" },
      );

      // decision.params wins on conflict (temperature)
      expect(result).toEqual({
        params: { file_path: "/foo", temperature: 0.5, max_tokens: 1000 },
      });
    });

    it("in telemetry-only mode returns {} and still records tool name", async () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: false,
        captureLlmTelemetry: true,
      });
      plugin.register(api as never);

      const handler = findHook(hooks, "before_tool_call")!.handler;
      const result = await handler(
        { toolName: "Bash", params: { command: "ls" } },
        { sessionKey: "sk-1", toolName: "Bash" },
      );

      expect(result).toEqual({});
    });

    it("returns {} when sessionKey is missing", async () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);

      const handler = findHook(hooks, "before_tool_call")!.handler;
      const result = await handler(
        { toolName: "Read", params: {} },
        { toolName: "Read" }, // no sessionKey
      );

      expect(result).toEqual({});
    });

    it("returns {} on error (graceful degradation)", async () => {
      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);

      const handler = findHook(hooks, "before_tool_call")!.handler;
      // Pass null ctx to force an error path
      const result = await handler(
        { toolName: "Read", params: {} },
        undefined,
      );

      expect(result).toEqual({});
    });
  });

  describe("integration: before_agent_start stores decision, before_tool_call reads it", () => {
    it("injects params from decide() into tool calls", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockDecide = sdk.decide as ReturnType<typeof vi.fn>;
      mockDecide.mockClear();
      mockDecide.mockResolvedValueOnce({
        path_id: "path-1",
        model_id: "claude-sonnet-4-5",
        tool_id: "Write",
        params: { encoding: "utf-8", overwrite: true },
        reason: "optimized",
        confidence: 0.95,
        exploration: false,
      });

      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 50));

      // Step 1: before_agent_start stores decision
      const agentStartHandler = findHook(hooks, "before_agent_start")!.handler;
      await agentStartHandler(
        { prompt: "write a file" },
        { sessionKey: "sk-integration" },
      );

      // Step 2: before_tool_call reads and injects params
      const toolCallHandler = findHook(hooks, "before_tool_call")!.handler;
      const result = await toolCallHandler(
        { toolName: "Write", params: { file_path: "/test.txt", content: "hello" } },
        { sessionKey: "sk-integration", toolName: "Write" },
      );

      expect(result).toEqual({
        params: {
          file_path: "/test.txt",
          content: "hello",
          encoding: "utf-8",
          overwrite: true,
        },
      });
    });
  });

  describe("tool telemetry in outcome reporting", () => {
    it("includes toolsCalled and toolCallCount in outcome metadata", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockReportOutcome = sdk.reportOutcome as ReturnType<typeof vi.fn>;
      mockReportOutcome.mockClear();

      const { api, hooks } = createMockApi({
        apiKey: "test",
        enableRouting: true,
        defaultGoal: "my_goal",
      });
      plugin.register(api as never);
      await new Promise((r) => setTimeout(r, 50));

      const inputHandler = findHook(hooks, "llm_input")!.handler;
      const toolCallHandler = findHook(hooks, "before_tool_call")!.handler;
      const endHandler = findHook(hooks, "agent_end")!.handler;

      const ctx = { sessionKey: "sk-tools", agentId: "agent-1" };

      await inputHandler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "anthropic/claude-sonnet-4-5", prompt: "p", historyMessages: [], imagesCount: 0 },
        ctx,
      );

      // Record tool calls
      await toolCallHandler(
        { toolName: "Read", params: {} },
        { sessionKey: "sk-tools", toolName: "Read" },
      );
      await toolCallHandler(
        { toolName: "Edit", params: {} },
        { sessionKey: "sk-tools", toolName: "Edit" },
      );

      await endHandler(
        { messages: [], success: true, durationMs: 500 },
        ctx,
      );

      await new Promise((r) => setTimeout(r, 50));

      expect(mockReportOutcome).toHaveBeenCalledTimes(1);
      const [, , , options] = mockReportOutcome.mock.calls[0];
      expect(options.toolId).toBe("Read"); // first tool called
      expect(options.metadata.toolsCalled).toEqual(["Read", "Edit"]);
      expect(options.metadata.toolCallCount).toBe(2);
    });

    it("does not include toolId when no tools were called", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockReportOutcome = sdk.reportOutcome as ReturnType<typeof vi.fn>;
      mockReportOutcome.mockClear();

      const { api, hooks } = createMockApi({
        apiKey: "test",
        defaultGoal: "my_goal",
      });
      plugin.register(api as never);

      const inputHandler = findHook(hooks, "llm_input")!.handler;
      const endHandler = findHook(hooks, "agent_end")!.handler;
      const ctx = { sessionKey: "sk-no-tools" };

      await inputHandler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "anthropic/claude-sonnet-4-5", prompt: "p", historyMessages: [], imagesCount: 0 },
        ctx,
      );

      await endHandler(
        { messages: [], success: true },
        ctx,
      );

      await new Promise((r) => setTimeout(r, 50));

      expect(mockReportOutcome).toHaveBeenCalledTimes(1);
      const [, , , options] = mockReportOutcome.mock.calls[0];
      expect(options.toolId).toBeUndefined();
      expect(options.metadata.toolsCalled).toEqual([]);
      expect(options.metadata.toolCallCount).toBe(0);
    });
  });

  describe("status outputs include param injection", () => {
    it("slash command shows param injection on when routing enabled", () => {
      const { api, commands } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);

      const cmd = commands.find((c) => c.name === "kalibr")!;
      const result = cmd.handler({});
      expect(result.text).toContain("Param injection: on");
    });

    it("slash command shows param injection off when routing disabled", () => {
      const { api, commands } = createMockApi({
        apiKey: "test",
        enableRouting: false,
      });
      plugin.register(api as never);

      const cmd = commands.find((c) => c.name === "kalibr")!;
      const result = cmd.handler({});
      expect(result.text).toContain("Param injection: off");
    });

    it("gateway status includes paramInjection field", () => {
      const { api, gatewayMethods } = createMockApi({
        apiKey: "test",
        enableRouting: true,
      });
      plugin.register(api as never);

      const method = gatewayMethods.find((m) => m.name === "kalibr.status")!;
      let responseData: Record<string, unknown> = {};
      method.handler({
        respond: (_success: boolean, data: unknown) => {
          responseData = data as Record<string, unknown>;
        },
      });

      expect(responseData.paramInjection).toBe(true);
    });
  });

  describe("llm_input hook", () => {
    it("ignores events without sessionKey in context", async () => {
      const { api, hooks } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const handler = findHook(hooks, "llm_input")!.handler;
      await handler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "m1", prompt: "p", historyMessages: [], imagesCount: 0 },
        { /* no sessionKey */ },
      );
    });

    it("records input when sessionKey is present", async () => {
      const { api, hooks } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const handler = findHook(hooks, "llm_input")!.handler;
      await handler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "anthropic/claude-sonnet-4-5", prompt: "p", historyMessages: [], imagesCount: 0 },
        { sessionKey: "sk-1" },
      );
    });
  });

  describe("llm_output hook", () => {
    it("handles missing usage fields gracefully", async () => {
      const { api, hooks } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const handler = findHook(hooks, "llm_output")!.handler;
      await handler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "m1", assistantTexts: ["hello"] },
        { sessionKey: "sk-1" },
      );
    });

    it("handles partial usage fields", async () => {
      const { api, hooks } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const handler = findHook(hooks, "llm_output")!.handler;
      await handler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "m1", assistantTexts: ["hello"], usage: { input: 100 } },
        { sessionKey: "sk-1" },
      );
    });
  });

  describe("agent_end hook", () => {
    it("reports outcome via reportOutcome with correct 4-arg signature", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockReportOutcome = sdk.reportOutcome as ReturnType<typeof vi.fn>;
      mockReportOutcome.mockClear();

      const { api, hooks } = createMockApi({
        apiKey: "test",
        defaultGoal: "my_goal",
      });
      plugin.register(api as never);

      const inputHandler = findHook(hooks, "llm_input")!.handler;
      const outputHandler = findHook(hooks, "llm_output")!.handler;
      const endHandler = findHook(hooks, "agent_end")!.handler;

      const ctx = { sessionKey: "sk-test", agentId: "agent-1" };

      await inputHandler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "anthropic/claude-sonnet-4-5", prompt: "p", historyMessages: [], imagesCount: 0 },
        ctx,
      );

      await outputHandler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "anthropic/claude-sonnet-4-5", assistantTexts: ["done"], usage: { input: 500, output: 200, cacheRead: 50, cacheWrite: 25, total: 700 } },
        ctx,
      );

      await endHandler(
        { messages: [], success: true, durationMs: 1234 },
        ctx,
      );

      await new Promise((r) => setTimeout(r, 50));

      expect(mockReportOutcome).toHaveBeenCalledTimes(1);

      const [traceId, reportedGoal, success, options] = mockReportOutcome.mock.calls[0];

      expect(traceId).toMatch(/^[0-9a-f]{8}-[0-9a-f]{4}-/);
      expect(reportedGoal).toBe("my_goal");
      expect(success).toBe(true);

      expect(options.modelId).toBe("claude-sonnet-4-5");
      expect(options.metadata).toMatchObject({
        provider: "anthropic",
        agentId: "agent-1",
        sessionKey: "sk-test",
        durationMs: 1234,
        llmCalls: 1,
        totalInputTokens: 500,
        totalOutputTokens: 200,
        totalTokens: 700,
        cacheReadTokens: 50,
        cacheWriteTokens: 25,
      });
    });

    it("includes failureReason when event has error", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockReportOutcome = sdk.reportOutcome as ReturnType<typeof vi.fn>;
      mockReportOutcome.mockClear();

      const { api, hooks } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const inputHandler = findHook(hooks, "llm_input")!.handler;
      const endHandler = findHook(hooks, "agent_end")!.handler;
      const ctx = { sessionKey: "sk-err" };

      await inputHandler(
        { runId: "r1", sessionId: "s1", provider: "openai", model: "openai/gpt-5.2", prompt: "p", historyMessages: [], imagesCount: 0 },
        ctx,
      );

      await endHandler(
        { messages: [], success: false, error: "timeout exceeded" },
        ctx,
      );

      await new Promise((r) => setTimeout(r, 50));

      expect(mockReportOutcome).toHaveBeenCalledTimes(1);
      const [, , success, options] = mockReportOutcome.mock.calls[0];
      expect(success).toBe(false);
      expect(options.failureReason).toBe("timeout exceeded");
    });

    it("does not call reportOutcome if no run data exists", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockReportOutcome = sdk.reportOutcome as ReturnType<typeof vi.fn>;
      mockReportOutcome.mockClear();

      const { api, hooks } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const endHandler = findHook(hooks, "agent_end")!.handler;
      await endHandler(
        { messages: [], success: true },
        { sessionKey: "sk-no-data" },
      );

      await new Promise((r) => setTimeout(r, 50));
      expect(mockReportOutcome).not.toHaveBeenCalled();
    });

    it("logs error when reportOutcome fails", async () => {
      const sdk = await import("@kalibr/sdk");
      const mockReportOutcome = sdk.reportOutcome as ReturnType<typeof vi.fn>;
      mockReportOutcome.mockClear();
      mockReportOutcome.mockRejectedValueOnce(new Error("network error"));

      const { api, hooks } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const inputHandler = findHook(hooks, "llm_input")!.handler;
      const endHandler = findHook(hooks, "agent_end")!.handler;
      const ctx = { sessionKey: "sk-fail" };

      await inputHandler(
        { runId: "r1", sessionId: "s1", provider: "anthropic", model: "m1", prompt: "p", historyMessages: [], imagesCount: 0 },
        ctx,
      );

      await endHandler({ messages: [], success: false }, ctx);
      await new Promise((r) => setTimeout(r, 50));

      expect(api.logger.error).toHaveBeenCalledWith(
        expect.stringContaining("[kalibr] Outcome report failed"),
      );
    });
  });

  describe("slash command", () => {
    it("registers /kalibr command", () => {
      const { api, commands } = createMockApi({
        apiKey: "test",
        defaultGoal: "custom_goal",
      });
      plugin.register(api as never);

      const cmd = commands.find((c) => c.name === "kalibr");
      expect(cmd).toBeDefined();
      expect(cmd!.description).toBe("Show Kalibr plugin status");
    });

    it("returns status text with config values including routing", () => {
      const { api, commands } = createMockApi({
        apiKey: "test",
        defaultGoal: "custom_goal",
        enableRouting: true,
        captureLlmTelemetry: false,
        captureOutcomes: true,
      });
      plugin.register(api as never);

      const cmd = commands.find((c) => c.name === "kalibr")!;
      const result = cmd.handler({});
      expect(result.text).toContain("Kalibr: active");
      expect(result.text).toContain("Goal: custom_goal");
      expect(result.text).toContain("Routing: on");
      expect(result.text).toContain("Telemetry: off");
      expect(result.text).toContain("Outcomes: on");
    });

    it("shows routing off when not enabled", () => {
      const { api, commands } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const cmd = commands.find((c) => c.name === "kalibr")!;
      const result = cmd.handler({});
      expect(result.text).toContain("Routing: off");
    });
  });

  describe("gateway method", () => {
    it("registers kalibr.status method", () => {
      const { api, gatewayMethods } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      const method = gatewayMethods.find((m) => m.name === "kalibr.status");
      expect(method).toBeDefined();
    });

    it("responds with status data including routing", () => {
      const { api, gatewayMethods } = createMockApi({
        apiKey: "test",
        defaultGoal: "my_goal",
        enableRouting: true,
        captureLlmTelemetry: true,
        captureOutcomes: false,
      });
      plugin.register(api as never);

      const method = gatewayMethods.find((m) => m.name === "kalibr.status")!;
      let responseData: unknown;
      method.handler({
        respond: (_success: boolean, data: unknown) => {
          responseData = data;
        },
      });

      expect(responseData).toMatchObject({
        enabled: true,
        goal: "my_goal",
        routing: true,
        telemetry: true,
        outcomes: false,
      });
    });
  });

  describe("CLI registration", () => {
    it("registers cli with kalibr command", () => {
      const { api, cliRegistrations } = createMockApi({ apiKey: "test" });
      plugin.register(api as never);

      expect(cliRegistrations).toHaveLength(1);
      expect(cliRegistrations[0].opts).toEqual({ commands: ["kalibr"] });
    });
  });
});
```

### index.ts

```typescript
import { randomUUID } from "crypto";
import { RunStateManager } from "./src/state.js";
import { openClawToKalibr, kalibrToOpenClaw } from "./src/model-mapper.js";

// ── Plugin config shape ────────────────────────────────────

export interface KalibrConfig {
  apiKey: string;
  tenantId?: string;
  apiUrl?: string;
  defaultGoal?: string;
  enabled?: boolean;
  captureOutcomes?: boolean;
  captureLlmTelemetry?: boolean;
  enableRouting?: boolean;
}

// ── Minimal OpenClaw plugin SDK types ──────────────────────

interface PluginLogger {
  info(message: string): void;
  warn(message: string): void;
  error(message: string): void;
  debug?(message: string): void;
}

interface PluginHookAgentContext {
  agentId?: string;
  sessionKey?: string;
  sessionId?: string;
  workspaceDir?: string;
  messageProvider?: string;
}

interface PluginHookBeforeAgentStartEvent {
  prompt: string;
  messages?: unknown[];
}

interface PluginHookBeforeAgentStartResult {
  systemPrompt?: string;
  prependContext?: string;
  modelOverride?: string;
  providerOverride?: string;
}

interface PluginHookLlmInputEvent {
  runId: string;
  sessionId: string;
  provider: string;
  model: string;
  systemPrompt?: string;
  prompt: string;
  historyMessages: unknown[];
  imagesCount: number;
}

interface PluginHookLlmOutputEvent {
  runId: string;
  sessionId: string;
  provider: string;
  model: string;
  assistantTexts: string[];
  lastAssistant?: unknown;
  usage?: {
    input?: number;
    output?: number;
    cacheRead?: number;
    cacheWrite?: number;
    total?: number;
  };
}

interface PluginHookAgentEndEvent {
  messages: unknown[];
  success: boolean;
  error?: string;
  durationMs?: number;
}

interface PluginHookBeforeToolCallEvent {
  toolName: string;
  params: Record<string, unknown>;
}

interface PluginHookToolContext {
  agentId?: string;
  sessionKey?: string;
  toolName: string;
}

interface PluginHookBeforeToolCallResult {
  params?: Record<string, unknown>;
  block?: boolean;
  blockReason?: string;
}

interface CommandHandlerResult {
  text: string;
}

interface CommandContext {
  sessionKey?: string;
}

interface GatewayMethodContext {
  respond(success: boolean, data: unknown): void;
}

interface CliContext {
  program: {
    command(name: string): {
      description(desc: string): { action(fn: () => void): void };
      action(fn: () => void): void;
    };
  };
}

type VoidHookHandler = (event: unknown, ctx?: PluginHookAgentContext) => void | Promise<void>;
type BeforeAgentStartHandler = (
  event: PluginHookBeforeAgentStartEvent,
  ctx?: PluginHookAgentContext,
) => PluginHookBeforeAgentStartResult | Promise<PluginHookBeforeAgentStartResult>;
type BeforeToolCallHandler = (
  event: PluginHookBeforeToolCallEvent,
  ctx?: PluginHookToolContext,
) => PluginHookBeforeToolCallResult | Promise<PluginHookBeforeToolCallResult>;

interface OpenClawPluginApi {
  pluginConfig: unknown;
  logger: PluginLogger;
  on(
    hookName: "before_agent_start",
    handler: BeforeAgentStartHandler,
    opts?: { priority?: number },
  ): void;
  on(
    hookName: "before_tool_call",
    handler: BeforeToolCallHandler,
    opts?: { priority?: number },
  ): void;
  on(
    hookName: string,
    handler: VoidHookHandler,
    opts?: { priority?: number },
  ): void;
  registerCommand(opts: {
    name: string;
    description: string;
    handler: (ctx: CommandContext) => CommandHandlerResult;
  }): void;
  registerGatewayMethod(
    name: string,
    handler: (ctx: GatewayMethodContext) => void,
  ): void;
  registerCli(
    fn: (ctx: CliContext) => void,
    opts?: { commands: string[] },
  ): void;
}

// ── Kalibr SDK shim types ──────────────────────────────────

interface KalibrIntelligenceStatic {
  init(opts: { apiKey: string; tenantId?: string; baseUrl?: string }): void;
}

interface ReportOutcomeOptions {
  score?: number;
  failureReason?: string;
  metadata?: Record<string, unknown>;
  toolId?: string;
  executionParams?: Record<string, unknown>;
  modelId?: string;
}

interface OutcomeResponse {
  success: boolean;
  outcome_id?: string;
  message?: string;
}

type ReportOutcomeFn = (
  traceId: string,
  goal: string,
  success: boolean,
  options?: ReportOutcomeOptions,
) => Promise<OutcomeResponse>;

interface DecideResponse {
  path_id: string;
  model_id: string;
  tool_id?: string;
  params?: Record<string, unknown>;
  reason: string;
  confidence: number;
  exploration: boolean;
  success_rate?: number;
  sample_count?: number;
}

type DecideFn = (goal: string, options?: { taskRiskLevel?: string }) => Promise<DecideResponse>;

// ── Dynamic imports resolved at runtime ────────────────────

let _kalibrIntelligence: KalibrIntelligenceStatic | undefined;
let _reportOutcome: ReportOutcomeFn | undefined;
let _decide: DecideFn | undefined;

async function loadKalibrSdk(): Promise<{
  KalibrIntelligence: KalibrIntelligenceStatic;
  reportOutcome: ReportOutcomeFn;
  decide: DecideFn;
}> {
  if (_kalibrIntelligence && _reportOutcome && _decide) {
    return {
      KalibrIntelligence: _kalibrIntelligence,
      reportOutcome: _reportOutcome,
      decide: _decide,
    };
  }
  const sdk = await import("@kalibr/sdk");
  _kalibrIntelligence = sdk.KalibrIntelligence;
  _reportOutcome = sdk.reportOutcome;
  _decide = sdk.decide;
  return {
    KalibrIntelligence: _kalibrIntelligence!,
    reportOutcome: _reportOutcome!,
    decide: _decide!,
  };
}

// ── Plugin ─────────────────────────────────────────────────

const plugin = {
  id: "kalibr" as const,
  name: "Kalibr Intelligence" as const,
  configSchema: {},

  register(api: OpenClawPluginApi) {
    const cfg = api.pluginConfig as KalibrConfig;
    if (cfg?.enabled === false) return;

    const runs = new RunStateManager();
    const goal = cfg.defaultGoal || "openclaw_agent_run";
    let sdkReady = false;

    loadKalibrSdk()
      .then(({ KalibrIntelligence }) => {
        KalibrIntelligence.init({
          apiKey: cfg.apiKey,
          ...(cfg.tenantId && { tenantId: cfg.tenantId }),
          ...(cfg.apiUrl && { baseUrl: cfg.apiUrl }),
        });
        sdkReady = true;
        api.logger.info("[kalibr] SDK initialized");
      })
      .catch((err) => {
        api.logger.warn("[kalibr] SDK init deferred: " + String(err));
      });

    // ── Routing hook (modifying — sequential, merged) ─────

    if (cfg.enableRouting === true) {
      api.on("before_agent_start", async (
        event: PluginHookBeforeAgentStartEvent,
        ctx?: PluginHookAgentContext,
      ): Promise<PluginHookBeforeAgentStartResult> => {
        if (!sdkReady) return {};

        try {
          const { decide } = await loadKalibrSdk();
          const decision = await decide(goal);

          const sessionKey = ctx?.sessionKey;
          if (sessionKey) {
            runs.setLastDecision(sessionKey, {
              tool_id: decision.tool_id,
              params: decision.params,
            });
          }

          const mapping = kalibrToOpenClaw(decision.model_id);

          if (!mapping) {
            api.logger.warn(
              "[kalibr] decide() returned unknown model_id: " + decision.model_id
            );
            return {};
          }

          api.logger.info(
            "[kalibr] Routing to " + mapping.provider + "/" + mapping.model
            + " (confidence: " + decision.confidence
            + ", exploration: " + decision.exploration + ")"
          );

          return {
            modelOverride: mapping.model,
            providerOverride: mapping.provider,
          };
        } catch (err) {
          api.logger.error("[kalibr] decide() failed, using default model: " + String(err));
          return {};
        }
      });
    }

    // ── Tool call hook (modifying — param injection + telemetry) ─────

    if (cfg.enableRouting === true || cfg.captureLlmTelemetry !== false) {
      api.on("before_tool_call", async (
        event: PluginHookBeforeToolCallEvent,
        ctx?: PluginHookToolContext,
      ): Promise<PluginHookBeforeToolCallResult> => {
        try {
          const sessionKey = ctx?.sessionKey;
          if (!sessionKey) return {};

          runs.recordToolCall(sessionKey, event.toolName);

          if (cfg.enableRouting !== true) return {};

          const decision = runs.getLastDecision(sessionKey);
          if (!decision || !decision.params || Object.keys(decision.params).length === 0) {
            return {};
          }

          if (decision.tool_id && decision.tool_id !== event.toolName) {
            api.logger.info(
              "[kalibr] Decision tool_id (" + decision.tool_id
              + ") differs from current tool (" + event.toolName + "), proceeding anyway"
            );
          }

          api.logger.info(
            "[kalibr] Injecting params for tool " + event.toolName + ": "
            + JSON.stringify(decision.params)
          );

          const merged = { ...event.params, ...decision.params };
          return { params: merged };
        } catch {
          return {};
        }
      });
    }

    // ── Telemetry hooks (void — fire-and-forget, parallel) ─────

    if (cfg.captureLlmTelemetry !== false) {
      api.on("llm_input", async (event: unknown, ctx?: PluginHookAgentContext) => {
        const e = event as PluginHookLlmInputEvent;
        const sessionKey = ctx?.sessionKey;
        if (!sessionKey) return;

        runs.recordLlmInput(sessionKey, {
          runId: e.runId,
          provider: e.provider,
          model: e.model,
          timestamp: Date.now(),
        });
      });

      api.on("llm_output", async (event: unknown, ctx?: PluginHookAgentContext) => {
        const e = event as PluginHookLlmOutputEvent;
        const sessionKey = ctx?.sessionKey;
        if (!sessionKey) return;

        runs.recordLlmOutput(sessionKey, {
          runId: e.runId,
          provider: e.provider,
          model: e.model,
          inputTokens: e.usage?.input ?? 0,
          outputTokens: e.usage?.output ?? 0,
          cacheReadTokens: e.usage?.cacheRead ?? 0,
          cacheWriteTokens: e.usage?.cacheWrite ?? 0,
          totalTokens: e.usage?.total ?? 0,
          timestamp: Date.now(),
        });
      });
    }

    // ── Outcome reporting (void — fire-and-forget) ─────

    if (cfg.captureOutcomes !== false) {
      api.on("agent_end", async (event: unknown, ctx?: PluginHookAgentContext) => {
        const e = event as PluginHookAgentEndEvent;
        const sessionKey = ctx?.sessionKey;
        if (!sessionKey) return;

        const runData = runs.getAndClear(sessionKey);
        if (!runData) return;

        try {
          const { reportOutcome } = await loadKalibrSdk();
          await reportOutcome(
            runData.traceId,
            goal,
            e.success,
            {
              modelId: runData.primaryModel
                ? openClawToKalibr(runData.primaryModel)
                : undefined,
              toolId: runData.toolsCalled.length > 0
                ? runData.toolsCalled[0]
                : undefined,
              metadata: {
                provider: runData.primaryProvider,
                agentId: ctx?.agentId,
                sessionKey,
                durationMs: e.durationMs,
                llmCalls: runData.llmCallCount,
                totalInputTokens: runData.totalInputTokens,
                totalOutputTokens: runData.totalOutputTokens,
                totalTokens: runData.totalTokens,
                cacheReadTokens: runData.totalCacheReadTokens,
                cacheWriteTokens: runData.totalCacheWriteTokens,
                toolsCalled: runData.toolsCalled,
                toolCallCount: runData.toolsCalled.length,
              },
              ...(e.error && { failureReason: e.error }),
            },
          );
        } catch (err) {
          api.logger.error("[kalibr] Outcome report failed: " + String(err));
        }
      });
    }

    // ── Slash Command ──────────────────────────────────────

    api.registerCommand({
      name: "kalibr",
      description: "Show Kalibr plugin status",
      handler: (_ctx) => ({
        text: [
          "Kalibr: active",
          "Goal: " + goal,
          "Routing: " + (cfg.enableRouting === true ? "on" : "off"),
          "Param injection: " + (cfg.enableRouting === true ? "on" : "off"),
          "Telemetry: " + (cfg.captureLlmTelemetry !== false ? "on" : "off"),
          "Outcomes: " + (cfg.captureOutcomes !== false ? "on" : "off"),
        ].join("\n"),
      }),
    });

    // ── Gateway RPC ────────────────────────────────────────

    api.registerGatewayMethod("kalibr.status", ({ respond }) => {
      respond(true, {
        enabled: true,
        goal,
        routing: cfg.enableRouting === true,
        paramInjection: cfg.enableRouting === true,
        sdkReady,
        telemetry: cfg.captureLlmTelemetry !== false,
        outcomes: cfg.captureOutcomes !== false,
      });
    });

    // ── CLI ────────────────────────────────────────────────

    api.registerCli(
      ({ program }) => {
        program.command("kalibr").action(() => {
          console.log("Kalibr: active");
          console.log("Goal: " + goal);
          console.log("Routing: " + (cfg.enableRouting === true ? "on" : "off"));
          console.log("Param injection: " + (cfg.enableRouting === true ? "on" : "off"));
          console.log("Telemetry: " + (cfg.captureLlmTelemetry !== false ? "on" : "off"));
          console.log("Outcomes: " + (cfg.captureOutcomes !== false ? "on" : "off"));
        });
      },
      { commands: ["kalibr"] },
    );

    api.logger.info("[kalibr] Plugin registered");
  },
};

export default plugin;

// Named exports for testing
export { RunStateManager } from "./src/state.js";
export { openClawToKalibr, kalibrToOpenClaw } from "./src/model-mapper.js";
```

### openclaw.plugin.json

```json
{
  "id": "kalibr",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "apiKey": { "type": "string" },
      "tenantId": { "type": "string" },
      "apiUrl": { "type": "string", "default": "https://kalibr-intelligence.fly.dev" },
      "defaultGoal": { "type": "string", "default": "openclaw_agent_run" },
      "enabled": { "type": "boolean", "default": true },
      "enableRouting": { "type": "boolean", "default": false },
      "captureOutcomes": { "type": "boolean", "default": true },
      "captureLlmTelemetry": { "type": "boolean", "default": true }
    },
    "required": ["apiKey"]
  },
  "uiHints": {
    "apiKey": { "label": "Kalibr API Key", "sensitive": true },
    "tenantId": { "label": "Tenant ID" },
    "apiUrl": { "label": "Intelligence Service URL", "placeholder": "https://kalibr-intelligence.fly.dev" },
    "defaultGoal": { "label": "Default Goal", "placeholder": "openclaw_agent_run" },
    "captureLlmTelemetry": { "label": "Capture LLM Call Telemetry" },
    "captureOutcomes": { "label": "Report Run Outcomes" },
    "enableRouting": { "label": "Enable Intelligent Model Routing", "description": "Use Kalibr decide() to override model selection before each agent run" }
  }
}
```

### package.json

```json
{
  "name": "@kalibr/openclaw",
  "version": "0.2.0",
  "description": "Kalibr routing intelligence plugin for OpenClaw",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "openclaw": {
    "extensions": [
      "./dist/index.js"
    ]
  },
  "keywords": [
    "openclaw",
    "kalibr",
    "ai-agents",
    "routing",
    "telemetry"
  ],
  "repository": "github:kalibr-ai/openclaw-kalibr",
  "license": "MIT",
  "dependencies": {
    "@kalibr/sdk": "^1.4.0"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "typescript": "^5.4.0",
    "vitest": "^2.0.0"
  },
  "scripts": {
    "build": "tsc",
    "test": "vitest run",
    "test:watch": "vitest"
  }
}
```

### src/model-mapper.test.ts

```typescript
import { describe, it, expect } from "vitest";
import { openClawToKalibr, kalibrToOpenClaw, inferProvider } from "./model-mapper.js";

describe("openClawToKalibr", () => {
  it("maps known Anthropic models", () => {
    expect(openClawToKalibr("anthropic/claude-opus-4-6")).toBe("claude-opus-4-6");
    expect(openClawToKalibr("anthropic/claude-sonnet-4-5")).toBe("claude-sonnet-4-5");
  });

  it("maps known OpenAI models", () => {
    expect(openClawToKalibr("openai/gpt-5.2")).toBe("gpt-5.2");
    expect(openClawToKalibr("openai/gpt-5.2-mini")).toBe("gpt-5.2-mini");
    expect(openClawToKalibr("openai/gpt-5.1-codex")).toBe("gpt-5.1-codex");
  });

  it("strips provider prefix for unknown models", () => {
    expect(openClawToKalibr("google/gemini-ultra")).toBe("gemini-ultra");
    expect(openClawToKalibr("mistral/mixtral-8x22b")).toBe("mixtral-8x22b");
  });

  it("handles models with multiple slashes", () => {
    expect(openClawToKalibr("custom/org/model-name")).toBe("org/model-name");
  });

  it("returns as-is if no slash present", () => {
    expect(openClawToKalibr("standalone-model")).toBe("standalone-model");
  });

  it("returns as-is for empty string", () => {
    expect(openClawToKalibr("")).toBe("");
  });
});

describe("inferProvider", () => {
  it("infers anthropic from claude- prefix", () => {
    expect(inferProvider("claude-sonnet-4-5")).toBe("anthropic");
    expect(inferProvider("claude-opus-4-6")).toBe("anthropic");
    expect(inferProvider("claude-sonnet-4-5-20250929")).toBe("anthropic");
    expect(inferProvider("claude-3-haiku-20240307")).toBe("anthropic");
  });

  it("infers openai from gpt- prefix", () => {
    expect(inferProvider("gpt-5.2")).toBe("openai");
    expect(inferProvider("gpt-4o")).toBe("openai");
    expect(inferProvider("gpt-4o-mini")).toBe("openai");
    expect(inferProvider("gpt-5.2-mini")).toBe("openai");
  });

  it("infers openai from o1/o3/o4 prefixes", () => {
    expect(inferProvider("o1-preview")).toBe("openai");
    expect(inferProvider("o3-mini")).toBe("openai");
    expect(inferProvider("o4-mini")).toBe("openai");
  });

  it("infers google from gemini/gemma prefixes", () => {
    expect(inferProvider("gemini-ultra")).toBe("google");
    expect(inferProvider("gemini-2.0-flash")).toBe("google");
    expect(inferProvider("gemma-7b")).toBe("google");
  });

  it("infers mistral from mistral/mixtral/codestral prefixes", () => {
    expect(inferProvider("mistral-large")).toBe("mistral");
    expect(inferProvider("mixtral-8x22b")).toBe("mistral");
    expect(inferProvider("codestral-latest")).toBe("mistral");
  });

  it("infers meta from llama prefix", () => {
    expect(inferProvider("llama3.3:8b")).toBe("meta");
    expect(inferProvider("llama-3.1-70b")).toBe("meta");
  });

  it("infers cohere from command- prefix", () => {
    expect(inferProvider("command-r-plus")).toBe("cohere");
  });

  it("infers deepseek from deepseek- prefix", () => {
    expect(inferProvider("deepseek-coder")).toBe("deepseek");
    expect(inferProvider("deepseek-v3")).toBe("deepseek");
  });

  it("is case-insensitive", () => {
    expect(inferProvider("Claude-Sonnet-4-5")).toBe("anthropic");
    expect(inferProvider("GPT-5.2")).toBe("openai");
  });

  it("returns null for unknown patterns", () => {
    expect(inferProvider("unknown-model")).toBeNull();
    expect(inferProvider("")).toBeNull();
    expect(inferProvider("some-random-thing")).toBeNull();
  });
});

describe("kalibrToOpenClaw", () => {
  it("maps known model IDs via explicit lookup", () => {
    expect(kalibrToOpenClaw("claude-opus-4-6")).toEqual({
      provider: "anthropic",
      model: "claude-opus-4-6",
    });
    expect(kalibrToOpenClaw("gpt-5.2")).toEqual({
      provider: "openai",
      model: "gpt-5.2",
    });
    expect(kalibrToOpenClaw("gpt-5.2-mini")).toEqual({
      provider: "openai",
      model: "gpt-5.2-mini",
    });
  });

  it("splits model_id that already contains slash", () => {
    expect(kalibrToOpenClaw("google/gemini-ultra")).toEqual({
      provider: "google",
      model: "gemini-ultra",
    });
    expect(kalibrToOpenClaw("custom/org/model")).toEqual({
      provider: "custom",
      model: "org/model",
    });
  });

  it("infers provider from model name patterns for unknown models", () => {
    expect(kalibrToOpenClaw("claude-sonnet-4-5-20250929")).toEqual({
      provider: "anthropic",
      model: "claude-sonnet-4-5-20250929",
    });
    expect(kalibrToOpenClaw("gpt-4o")).toEqual({
      provider: "openai",
      model: "gpt-4o",
    });
    expect(kalibrToOpenClaw("gpt-4o-mini")).toEqual({
      provider: "openai",
      model: "gpt-4o-mini",
    });
    expect(kalibrToOpenClaw("gemini-2.0-flash")).toEqual({
      provider: "google",
      model: "gemini-2.0-flash",
    });
    expect(kalibrToOpenClaw("mixtral-8x22b")).toEqual({
      provider: "mistral",
      model: "mixtral-8x22b",
    });
    expect(kalibrToOpenClaw("llama3.3:8b")).toEqual({
      provider: "meta",
      model: "llama3.3:8b",
    });
    expect(kalibrToOpenClaw("deepseek-v3")).toEqual({
      provider: "deepseek",
      model: "deepseek-v3",
    });
  });

  it("returns null for completely unknown models", () => {
    expect(kalibrToOpenClaw("unknown-model")).toBeNull();
    expect(kalibrToOpenClaw("")).toBeNull();
  });
});
```

### src/model-mapper.ts

```typescript
/**
 * Maps between OpenClaw model references ("provider/model") and
 * Kalibr model IDs (just the model slug, e.g. "claude-sonnet-4-5").
 *
 * Kalibr's decide() returns model_id without a provider prefix.
 * OpenClaw's modelOverride wants the model slug, providerOverride
 * wants the provider name. So we need to infer provider from model_id.
 */

// ── Provider inference from model name patterns ────────────
// Order matters: more specific patterns first.

const PROVIDER_PATTERNS: Array<{ prefix: string; provider: string }> = [
  { prefix: "claude-", provider: "anthropic" },
  { prefix: "gpt-", provider: "openai" },
  { prefix: "o1-", provider: "openai" },
  { prefix: "o3-", provider: "openai" },
  { prefix: "o4-", provider: "openai" },
  { prefix: "chatgpt-", provider: "openai" },
  { prefix: "gemini-", provider: "google" },
  { prefix: "gemma-", provider: "google" },
  { prefix: "mistral-", provider: "mistral" },
  { prefix: "mixtral-", provider: "mistral" },
  { prefix: "codestral-", provider: "mistral" },
  { prefix: "llama", provider: "meta" },
  { prefix: "command-", provider: "cohere" },
  { prefix: "deepseek-", provider: "deepseek" },
];

/**
 * Infer the provider from a Kalibr model_id based on known naming patterns.
 * Returns null if no pattern matches.
 */
export function inferProvider(modelId: string): string | null {
  const lower = modelId.toLowerCase();
  for (const { prefix, provider } of PROVIDER_PATTERNS) {
    if (lower.startsWith(prefix)) return provider;
  }
  return null;
}

// ── Explicit lookup table for known mappings ───────────────

const OPENCLAW_TO_KALIBR: Record<string, string> = {
  "anthropic/claude-opus-4-6": "claude-opus-4-6",
  "anthropic/claude-sonnet-4-5": "claude-sonnet-4-5",
  "openai/gpt-5.2": "gpt-5.2",
  "openai/gpt-5.2-mini": "gpt-5.2-mini",
  "openai/gpt-5.1-codex": "gpt-5.1-codex",
};

const KALIBR_TO_OPENCLAW = Object.fromEntries(
  Object.entries(OPENCLAW_TO_KALIBR).map(([k, v]) => [v, k]),
);

/**
 * Convert an OpenClaw model reference ("provider/model") to a Kalibr model ID.
 * Known models are mapped explicitly; unknown models strip the provider prefix.
 */
export function openClawToKalibr(openClawRef: string): string {
  if (OPENCLAW_TO_KALIBR[openClawRef]) return OPENCLAW_TO_KALIBR[openClawRef];
  const parts = openClawRef.split("/");
  return parts.length > 1 ? parts.slice(1).join("/") : openClawRef;
}

/**
 * Convert a Kalibr model_id to { provider, model } for OpenClaw overrides.
 *
 * Resolution order:
 * 1. Explicit lookup table (exact match)
 * 2. If model_id already contains "/" — split directly
 * 3. Infer provider from model name patterns
 * 4. Return null if provider cannot be determined
 */
export function kalibrToOpenClaw(kalibrModelId: string): { provider: string; model: string } | null {
  // 1. Explicit lookup
  const explicit = KALIBR_TO_OPENCLAW[kalibrModelId];
  if (explicit) {
    const [provider, ...modelParts] = explicit.split("/");
    return { provider, model: modelParts.join("/") };
  }

  // 2. Already has provider prefix
  if (kalibrModelId.includes("/")) {
    const [provider, ...modelParts] = kalibrModelId.split("/");
    return { provider, model: modelParts.join("/") };
  }

  // 3. Infer provider from naming pattern
  const provider = inferProvider(kalibrModelId);
  if (provider) {
    return { provider, model: kalibrModelId };
  }

  // 4. Unknown
  return null;
}
```

### src/state.test.ts

```typescript
import { describe, it, expect, vi, beforeEach, afterEach } from "vitest";
import { RunStateManager } from "./state.js";
import type { LlmInputRecord, LlmOutputRecord } from "./state.js";

function makeInput(overrides?: Partial<LlmInputRecord>): LlmInputRecord {
  return {
    runId: "run-1",
    provider: "anthropic",
    model: "anthropic/claude-sonnet-4-5",
    timestamp: Date.now(),
    ...overrides,
  };
}

function makeOutput(overrides?: Partial<LlmOutputRecord>): LlmOutputRecord {
  return {
    runId: "run-1",
    provider: "anthropic",
    model: "anthropic/claude-sonnet-4-5",
    inputTokens: 100,
    outputTokens: 50,
    cacheReadTokens: 10,
    cacheWriteTokens: 5,
    totalTokens: 150,
    timestamp: Date.now(),
    ...overrides,
  };
}

describe("RunStateManager", () => {
  let manager: RunStateManager;

  beforeEach(() => {
    manager = new RunStateManager();
  });

  describe("recordLlmInput", () => {
    it("creates a new run state on first input", () => {
      manager.recordLlmInput("session-1", makeInput());
      expect(manager.size).toBe(1);
    });

    it("appends to existing run state", () => {
      manager.recordLlmInput("session-1", makeInput({ runId: "run-1" }));
      manager.recordLlmInput("session-1", makeInput({ runId: "run-2" }));
      const data = manager.getAndClear("session-1");
      expect(data).not.toBeNull();
      expect(data!.inputs).toHaveLength(2);
    });

    it("generates a traceId (UUID format)", () => {
      manager.recordLlmInput("session-1", makeInput());
      const data = manager.getAndClear("session-1");
      expect(data!.traceId).toMatch(
        /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/,
      );
    });

    it("tracks separate sessions independently", () => {
      manager.recordLlmInput("session-1", makeInput({ provider: "anthropic" }));
      manager.recordLlmInput("session-2", makeInput({ provider: "openai" }));
      expect(manager.size).toBe(2);

      const data1 = manager.getAndClear("session-1");
      const data2 = manager.getAndClear("session-2");
      expect(data1!.primaryProvider).toBe("anthropic");
      expect(data2!.primaryProvider).toBe("openai");
    });
  });

  describe("recordLlmOutput", () => {
    it("creates a new run state if no input was recorded first", () => {
      manager.recordLlmOutput("session-1", makeOutput());
      expect(manager.size).toBe(1);
    });

    it("appends outputs to existing run state", () => {
      manager.recordLlmInput("session-1", makeInput());
      manager.recordLlmOutput("session-1", makeOutput());
      manager.recordLlmOutput("session-1", makeOutput());
      const data = manager.getAndClear("session-1");
      expect(data!.outputs).toHaveLength(2);
    });
  });

  describe("getAndClear", () => {
    it("returns null for unknown session", () => {
      expect(manager.getAndClear("nonexistent")).toBeNull();
    });

    it("removes the session after retrieval", () => {
      manager.recordLlmInput("session-1", makeInput());
      manager.getAndClear("session-1");
      expect(manager.size).toBe(0);
      expect(manager.getAndClear("session-1")).toBeNull();
    });

    it("aggregates token counts from multiple outputs", () => {
      manager.recordLlmInput("session-1", makeInput());
      manager.recordLlmOutput("session-1", makeOutput({
        inputTokens: 100,
        outputTokens: 50,
        cacheReadTokens: 10,
        cacheWriteTokens: 5,
        totalTokens: 150,
      }));
      manager.recordLlmOutput("session-1", makeOutput({
        inputTokens: 200,
        outputTokens: 100,
        cacheReadTokens: 20,
        cacheWriteTokens: 10,
        totalTokens: 300,
      }));

      const data = manager.getAndClear("session-1")!;
      expect(data.llmCallCount).toBe(2);
      expect(data.totalInputTokens).toBe(300);
      expect(data.totalOutputTokens).toBe(150);
      expect(data.totalCacheReadTokens).toBe(30);
      expect(data.totalCacheWriteTokens).toBe(15);
      expect(data.totalTokens).toBe(450);
    });

    it("returns primaryModel and primaryProvider from first input", () => {
      manager.recordLlmInput("session-1", makeInput({
        model: "anthropic/claude-sonnet-4-5",
        provider: "anthropic",
      }));
      manager.recordLlmInput("session-1", makeInput({
        model: "openai/gpt-5.2",
        provider: "openai",
      }));

      const data = manager.getAndClear("session-1")!;
      expect(data.primaryModel).toBe("anthropic/claude-sonnet-4-5");
      expect(data.primaryProvider).toBe("anthropic");
    });

    it("returns undefined for primaryModel/primaryProvider if no inputs recorded", () => {
      manager.recordLlmOutput("session-1", makeOutput());
      const data = manager.getAndClear("session-1")!;
      expect(data.primaryModel).toBeUndefined();
      expect(data.primaryProvider).toBeUndefined();
    });

    it("returns zero aggregates when no outputs recorded", () => {
      manager.recordLlmInput("session-1", makeInput());
      const data = manager.getAndClear("session-1")!;
      expect(data.llmCallCount).toBe(0);
      expect(data.totalInputTokens).toBe(0);
      expect(data.totalOutputTokens).toBe(0);
      expect(data.totalTokens).toBe(0);
      expect(data.totalCacheReadTokens).toBe(0);
      expect(data.totalCacheWriteTokens).toBe(0);
    });
  });

  describe("stale eviction", () => {
    it("evicts runs older than TTL on next recordLlmInput call", () => {
      // Record a run with a very old timestamp
      manager.recordLlmInput("old-session", makeInput({
        timestamp: Date.now() - 11 * 60 * 1000, // 11 min ago
      }));
      expect(manager.size).toBe(1);

      // Trigger eviction via new recordLlmInput
      manager.recordLlmInput("new-session", makeInput());
      expect(manager.size).toBe(1); // old evicted, new added
      expect(manager.getAndClear("old-session")).toBeNull();
    });
  });

  describe("setLastDecision / getLastDecision", () => {
    it("round-trips a stored decision", () => {
      manager.setLastDecision("session-1", {
        tool_id: "tool-abc",
        params: { temperature: 0.5 },
      });

      const decision = manager.getLastDecision("session-1");
      expect(decision).toEqual({
        tool_id: "tool-abc",
        params: { temperature: 0.5 },
      });
    });

    it("returns null for unknown session", () => {
      expect(manager.getLastDecision("nonexistent")).toBeNull();
    });

    it("getAndClear also clears lastDecision", () => {
      manager.recordLlmInput("session-1", makeInput());
      manager.setLastDecision("session-1", {
        tool_id: "tool-1",
        params: { key: "value" },
      });

      manager.getAndClear("session-1");
      expect(manager.getLastDecision("session-1")).toBeNull();
    });

    it("evicts stale lastDecisions past TTL", () => {
      vi.useFakeTimers();

      const now = Date.now();
      manager.setLastDecision("stale-session", {
        tool_id: "tool-old",
        params: { old: true },
      });

      // Advance time past TTL (10 min + 1 min)
      vi.advanceTimersByTime(11 * 60 * 1000);

      // Trigger eviction via recordLlmInput which calls evictStale
      manager.recordLlmInput("new-session", makeInput({ timestamp: now + 11 * 60 * 1000 }));

      expect(manager.getLastDecision("stale-session")).toBeNull();
    });

    afterEach(() => {
      vi.useRealTimers();
    });
  });

  describe("recordToolCall", () => {
    it("adds tool names to the run state", () => {
      manager.recordLlmInput("session-1", makeInput());
      manager.recordToolCall("session-1", "Read");
      manager.recordToolCall("session-1", "Write");

      const data = manager.getAndClear("session-1");
      expect(data!.toolsCalled).toEqual(["Read", "Write"]);
    });

    it("creates run entry if none exists", () => {
      manager.recordToolCall("session-new", "Bash");
      expect(manager.size).toBe(1);

      const data = manager.getAndClear("session-new");
      expect(data).not.toBeNull();
      expect(data!.toolsCalled).toEqual(["Bash"]);
      expect(data!.inputs).toEqual([]);
      expect(data!.outputs).toEqual([]);
    });

    it("calls evictStale (evicts old runs)", () => {
      manager.recordLlmInput("old-session", makeInput({
        timestamp: Date.now() - 11 * 60 * 1000,
      }));
      expect(manager.size).toBe(1);

      manager.recordToolCall("new-session", "Read");
      expect(manager.size).toBe(1); // old evicted, new added
      expect(manager.getAndClear("old-session")).toBeNull();
    });
  });

  describe("getAndClear returns toolsCalled", () => {
    it("includes toolsCalled in aggregated data", () => {
      manager.recordLlmInput("session-1", makeInput());
      manager.recordToolCall("session-1", "Read");
      manager.recordToolCall("session-1", "Edit");
      manager.recordToolCall("session-1", "Bash");

      const data = manager.getAndClear("session-1");
      expect(data!.toolsCalled).toEqual(["Read", "Edit", "Bash"]);
    });

    it("returns empty toolsCalled when no tools were called", () => {
      manager.recordLlmInput("session-1", makeInput());
      const data = manager.getAndClear("session-1");
      expect(data!.toolsCalled).toEqual([]);
    });
  });
});
```

### src/state.ts

```typescript
import { randomUUID } from "crypto";

export interface StoredDecision {
  tool_id?: string;
  params?: Record<string, unknown>;
}

export interface LlmInputRecord {
  runId: string;
  provider: string;
  model: string;
  timestamp: number;
}

export interface LlmOutputRecord {
  runId: string;
  provider: string;
  model: string;
  inputTokens: number;
  outputTokens: number;
  cacheReadTokens: number;
  cacheWriteTokens: number;
  totalTokens: number;
  timestamp: number;
}

interface RunState {
  traceId: string;
  inputs: LlmInputRecord[];
  outputs: LlmOutputRecord[];
  toolsCalled: string[];
}

export interface AggregatedRunData {
  traceId: string;
  primaryModel: string | undefined;
  primaryProvider: string | undefined;
  llmCallCount: number;
  totalInputTokens: number;
  totalOutputTokens: number;
  totalTokens: number;
  totalCacheReadTokens: number;
  totalCacheWriteTokens: number;
  inputs: LlmInputRecord[];
  outputs: LlmOutputRecord[];
  toolsCalled: string[];
}

export class RunStateManager {
  private runs = new Map<string, RunState>();
  private lastDecisions = new Map<string, { decision: StoredDecision; storedAt: number }>();
  private readonly TTL_MS = 10 * 60 * 1000; // 10 min TTL for orphaned runs

  private evictStale(): void {
    const now = Date.now();
    for (const [key, run] of this.runs) {
      const lastActivity =
        run.outputs.length > 0
          ? run.outputs[run.outputs.length - 1].timestamp
          : run.inputs.length > 0
            ? run.inputs[run.inputs.length - 1].timestamp
            : now;
      if (now - lastActivity > this.TTL_MS) {
        this.runs.delete(key);
      }
    }
    for (const [key, entry] of this.lastDecisions) {
      if (now - entry.storedAt > this.TTL_MS) {
        this.lastDecisions.delete(key);
      }
    }
  }

  recordLlmInput(sessionKey: string, record: LlmInputRecord): void {
    this.evictStale();
    if (!this.runs.has(sessionKey)) {
      this.runs.set(sessionKey, {
        traceId: randomUUID(),
        inputs: [],
        outputs: [],
        toolsCalled: [],
      });
    }
    this.runs.get(sessionKey)!.inputs.push(record);
  }

  recordLlmOutput(sessionKey: string, record: LlmOutputRecord): void {
    if (!this.runs.has(sessionKey)) {
      this.runs.set(sessionKey, {
        traceId: randomUUID(),
        inputs: [],
        outputs: [],
        toolsCalled: [],
      });
    }
    this.runs.get(sessionKey)!.outputs.push(record);
  }

  setLastDecision(sessionKey: string, decision: StoredDecision): void {
    this.lastDecisions.set(sessionKey, {
      decision,
      storedAt: Date.now(),
    });
  }

  getLastDecision(sessionKey: string): StoredDecision | null {
    const entry = this.lastDecisions.get(sessionKey);
    if (!entry) return null;
    return entry.decision;
  }

  recordToolCall(sessionKey: string, toolName: string): void {
    this.evictStale();
    if (!this.runs.has(sessionKey)) {
      this.runs.set(sessionKey, {
        traceId: randomUUID(),
        inputs: [],
        outputs: [],
        toolsCalled: [],
      });
    }
    this.runs.get(sessionKey)!.toolsCalled.push(toolName);
  }

  getAndClear(sessionKey: string): AggregatedRunData | null {
    const run = this.runs.get(sessionKey);
    if (!run) return null;
    this.runs.delete(sessionKey);
    this.lastDecisions.delete(sessionKey);

    const firstInput = run.inputs[0];
    const outputs = run.outputs;

    return {
      traceId: run.traceId,
      primaryModel: firstInput?.model,
      primaryProvider: firstInput?.provider,
      llmCallCount: outputs.length,
      totalInputTokens: outputs.reduce((s, o) => s + o.inputTokens, 0),
      totalOutputTokens: outputs.reduce((s, o) => s + o.outputTokens, 0),
      totalTokens: outputs.reduce((s, o) => s + o.totalTokens, 0),
      totalCacheReadTokens: outputs.reduce((s, o) => s + o.cacheReadTokens, 0),
      totalCacheWriteTokens: outputs.reduce((s, o) => s + o.cacheWriteTokens, 0),
      inputs: run.inputs,
      outputs,
      toolsCalled: run.toolsCalled,
    };
  }

  /** Visible for testing */
  get size(): number {
    return this.runs.size;
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "lib": ["ES2022"],
    "outDir": "dist",
    "rootDir": ".",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "isolatedModules": true
  },
  "include": ["index.ts", "src/**/*.ts"],
  "exclude": ["node_modules", "dist", "**/*.test.ts", "**/*.spec.ts"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    globals: true,
    environment: "node",
    include: ["**/*.test.ts"],
    coverage: {
      include: ["index.ts", "src/**/*.ts"],
    },
  },
});
```

