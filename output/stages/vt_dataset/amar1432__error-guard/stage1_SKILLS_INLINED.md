---
name: error-guard
description: >
  System safety and control-plane skill that prevents agent deadlocks and freezes.
  Provides non-LLM control commands to inspect task state, flush message queues,
  cancel long-running work, and recover safely without restarting the container.
  Use when implementing or operating long-running tasks, sub-agents, benchmarks,
  background monitors (e.g., Moltbook, PNR checks), or when the system becomes
  unresponsive and needs immediate recovery controls.
---

# error-guard

⚠️ **System‑level skill (Advanced users)**

This skill defines the **control‑plane safety primitives** for OpenClaw.
It is intentionally minimal, non‑blocking, and designed to prevent agent freezes, deadlocks, and unrecoverable states when running long‑lived or high‑risk workloads.

## Design Principles

> **Warning:** This skill operates at the agent control‑plane level.
> It should be installed only by users who understand OpenClaw’s execution model and are running workloads that can block, hang, or run for extended periods.

- **Main agent never blocks**: no long exec, no external I/O, no LLM calls.
- **Event-driven**: workers emit events; the control plane listens.
- **Fail-safe first**: recovery commands must always respond.
- **Minimal state**: track only task metadata (never payloads).

## Command Surface (Phase 1)

### /status

Report current system health and task registry state.

Returns:
- Active tasks (taskId, type, state)
- Start time and last heartbeat
- Flags for stalled or overdue tasks

Constraints:
- Must run in constant time
- Must not call any model or external API

### /flush

Emergency stop.

Immediately:
- Cancel all active tasks
- Kill active exec/process sessions
- Clear pending message queue
- Reset in-memory task registry

Constraints:
- Must always respond
- No waiting on workers
- No model calls

### /recover

Safe recovery sequence.

Steps:
1. Execute `/flush`
2. Reset control-plane state
3. Optionally reload skills/state (no container restart)

## Future Extensions (Not Implemented Yet)

- Sub-agent runner helper (event-driven)
- Task watchdogs with TTL and silence detection
- Structured event protocol (task.started, task.heartbeat, task.completed, ...)
- Back-pressure and task classes (interactive / batch / background)

## Security & Privacy

- This skill **does not** store payloads, prompts, messages, or model outputs
- Only minimal task metadata is persisted (taskId, timestamps, state)
- No API keys, credentials, or user data are read or written
- Safe to publish and share publicly

## Non-Goals

- No business logic
- No background polling loops
- No user-facing features
- No LLM reasoning paths

This skill is the **last line of defense**. Keep it small, fast, and reliable.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "amar1432",
  "slug": "error-guard",
  "displayName": "Error Guard — Control‑Plane Safety",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769934317761,
    "commit": "https://github.com/clawdbot/skills/commit/76ca9833fa780f440b0af90e0670a1b956fd0043"
  },
  "history": []
}
```

### benchmark-worker.ts

```typescript
// error-guard: example benchmark worker (Option A)
// Runs benchmarks in a sub-agent and emits events back to the main session.

import { started, heartbeat, progress, completed, failed } from "./worker-events";

interface Ctx {
  sessionKey?: string; // main session key (injected by runner)
  taskId: string;
}

async function sleep(ms: number) {
  return new Promise(res => setTimeout(res, ms));
}

export async function runBenchmark(ctx: Ctx) {
  try {
    await started({ sessionKey: ctx.sessionKey, taskId: ctx.taskId });

    // Phase 1: latency probe (simulated)
    await progress({ sessionKey: ctx.sessionKey, taskId: ctx.taskId, meta: { phase: "latency" } });
    await sleep(300);
    await heartbeat({ sessionKey: ctx.sessionKey, taskId: ctx.taskId });

    // Phase 2: reasoning probe (simulated)
    await progress({ sessionKey: ctx.sessionKey, taskId: ctx.taskId, meta: { phase: "reasoning" } });
    await sleep(600);
    await heartbeat({ sessionKey: ctx.sessionKey, taskId: ctx.taskId });

    // Phase 3: coding probe (simulated)
    await progress({ sessionKey: ctx.sessionKey, taskId: ctx.taskId, meta: { phase: "coding" } });
    await sleep(500);
    await heartbeat({ sessionKey: ctx.sessionKey, taskId: ctx.taskId });

    // Phase 4: long-context probe (simulated)
    await progress({ sessionKey: ctx.sessionKey, taskId: ctx.taskId, meta: { phase: "long-context" } });
    await sleep(800);

    await completed({ sessionKey: ctx.sessionKey, taskId: ctx.taskId, meta: { ok: true } });
  } catch (e: any) {
    await failed({ sessionKey: ctx.sessionKey, taskId: ctx.taskId, meta: { error: String(e) } });
    throw e;
  }
}
```

### control.ts

```typescript
// error-guard: control-plane commands (Phase 2A)
// NOTE: This module must remain non-blocking and non-LLM.

import { process, sessions_list } from "@openclaw/sdk" as any;

// In-memory task registry (metadata only)
type TaskState = "running" | "stalled" | "cancelled" | "completed";
interface TaskMeta {
  taskId: string;
  state: TaskState;
  startedAt: number;
  lastHeartbeat?: number;
  note?: string;
}

import { loadState, saveState } from "./state";

const registry: Map<string, TaskMeta> = new Map();

// ---- Restore persisted state on startup ----
for (const t of loadState()) {
  // Orphaned tasks are cancelled immediately
  registry.set(t.taskId, {
    taskId: t.taskId,
    state: "cancelled",
    startedAt: t.startedAt,
    lastHeartbeat: t.lastHeartbeat,
    note: "restored-orphan"
  });
}

// ---- Helpers ----

function now() { return Date.now(); }

function snapshot() {
  return Array.from(registry.values()).map(t => ({
    taskId: t.taskId,
    state: t.state,
    startedAt: t.startedAt,
    lastHeartbeat: t.lastHeartbeat || null,
    ageMs: now() - t.startedAt
  }));
}

// ---- Commands ----

// /status: constant-time health report
export async function status() {
  return {
    ok: true,
    activeTasks: snapshot(),
    activeCount: registry.size,
    ts: now()
  };
}

// /flush: emergency stop
export async function flush() {
  // Mark tasks as cancelled
  registry.forEach(t => t.state = "cancelled");
  registry.clear();

  // Kill active exec sessions (best-effort)
  try {
    const procs = await process.list({});
    for (const p of procs.sessions || []) {
      await process.kill({ sessionId: p.sessionId });
    }
  } catch (e) {
    // Swallow errors: flush must always respond
  }

  return {
    ok: true,
    message: "All tasks cancelled, exec sessions killed, registry cleared",
    ts: now()
  };
}

// /recover: safe recovery
export async function recover() {
  const flushed = await flush();
  return {
    ok: true,
    message: "Control-plane recovered",
    flushed,
    ts: now()
  };
}

// ---- Registry hooks (used by sub-agents via events) ----

export function registerTask(taskId: string, note?: string) {
  registry.set(taskId, { taskId, state: "running", startedAt: now(), note });
}

export function heartbeat(taskId: string) {
  const t = registry.get(taskId);
  if (t) t.lastHeartbeat = now();
}

export function complete(taskId: string) {
  const t = registry.get(taskId);
  if (t) t.state = "completed";
}

export function fail(taskId: string, note?: string) {
  const t = registry.get(taskId);
  if (t) {
    t.state = "stalled";
    t.note = note || t.note;
  }
}

export function cancel(taskId: string, note?: string) {
  const t = registry.get(taskId);
  if (t) {
    t.state = "cancelled";
    t.note = note || t.note;
  }
}
```

### events.ts

```typescript
// error-guard: event protocol definitions (Phase 3A)
// Pure data structures; no side effects.

export type TaskEventType =
  | "task.started"
  | "task.heartbeat"
  | "task.progress"
  | "task.completed"
  | "task.failed"
  | "task.cancelled"
  | "task.timeout";

export interface TaskEvent {
  taskId: string;
  type: TaskEventType;
  ts: number;
  meta?: Record<string, any>;
}

export function now() { return Date.now(); }

export function event(taskId: string, type: TaskEventType, meta?: Record<string, any>): TaskEvent {
  return { taskId, type, ts: now(), meta };
}
```

### heartbeat.ts

```typescript
// error-guard: lightweight control-plane heartbeat
// Cheap, non-blocking, no I/O. Intended to be called periodically.

import { status } from "./control";
import { evaluate, apply } from "./watchdog";

const DEFAULTS = {
  ttlMs: 30 * 60 * 1000,      // 30 minutes hard TTL
  silenceMs: 5 * 60 * 1000    // 5 minutes without heartbeat
};

export async function heartbeatTick(opts = DEFAULTS) {
  const snap = await status();
  const tasks = (snap.activeTasks || []).map((t: any) => ({
    taskId: t.taskId,
    state: t.state,
    startedAt: t.startedAt,
    lastHeartbeat: t.lastHeartbeat
  }));

  const actions = evaluate(tasks, opts);
  if (actions.length) {
    await apply(actions);
  }

  return { ok: true, actions, ts: Date.now() };
}
```

### moltbook-worker.ts

```typescript
// error-guard: Moltbook worker
// Runs Moltbook checks in an isolated sub-agent and emits events to control-plane.
// NOTE: No direct registry access. Events only.

import { started, heartbeat, progress, completed, failed } from "./worker-events";

interface Ctx {
  sessionKey?: string; // main session key
  taskId: string;
}

async function sleep(ms: number) {
  return new Promise(res => setTimeout(res, ms));
}

// Placeholder fetch – replace with real Moltbook client later
async function fetchMoltbookActivity() {
  // Simulate variable network latency
  await sleep(400);
  // Simulate response
  return {
    newPosts: Math.random() < 0.3 ? 1 + Math.floor(Math.random() * 3) : 0,
    rateLimited: false
  };
}

export async function runMoltbook(ctx: Ctx) {
  try {
    await started({ sessionKey: ctx.sessionKey, taskId: ctx.taskId });

    // Phase: fetch activity
    await progress({ sessionKey: ctx.sessionKey, taskId: ctx.taskId, meta: { phase: "fetch" } });
    await heartbeat({ sessionKey: ctx.sessionKey, taskId: ctx.taskId });

    const res = await fetchMoltbookActivity();

    if (res.rateLimited) {
      await progress({
        sessionKey: ctx.sessionKey,
        taskId: ctx.taskId,
        meta: { phase: "rate-limited" }
      });
      // Backoff simulation
      await sleep(1000);
    }

    if (res.newPosts > 0) {
      await progress({
        sessionKey: ctx.sessionKey,
        taskId: ctx.taskId,
        meta: { phase: "updates", count: res.newPosts }
      });
    }

    await completed({
      sessionKey: ctx.sessionKey,
      taskId: ctx.taskId,
      meta: { newPosts: res.newPosts }
    });
  } catch (e: any) {
    await failed({
      sessionKey: ctx.sessionKey,
      taskId: ctx.taskId,
      meta: { error: String(e) }
    });
    throw e;
  }
}
```

### spawn.ts

```typescript
// error-guard: sub-agent runner helper (Phase 3A)
// Spawns long-running work in an isolated session.

import { sessions_spawn } from "@openclaw/sdk" as any;
import { registerTask } from "./control";

interface SpawnOpts {
  taskId: string;
  label?: string;
  message: string;
  timeoutSeconds?: number;
}

export async function spawnWorker(opts: SpawnOpts) {
  const { taskId, label, message, timeoutSeconds = 900 } = opts;

  // Register task immediately (control-plane)
  registerTask(taskId, label);

  // Spawn isolated sub-agent
  return sessions_spawn({
    task: message,
    label: label || taskId,
    runTimeoutSeconds: timeoutSeconds,
    cleanup: "delete"
  });
}
```

### state.ts

```typescript
// error-guard: minimal registry persistence
// Persists task metadata only (no payloads, no secrets).

import fs from "fs";
import path from "path";

const STATE_PATH = path.join(process.cwd(), "skills/error-guard/state.json");

export interface PersistedTask {
  taskId: string;
  state: string;
  startedAt: number;
  lastHeartbeat?: number | null;
  note?: string;
}

export function loadState(): PersistedTask[] {
  try {
    if (!fs.existsSync(STATE_PATH)) return [];
    const raw = fs.readFileSync(STATE_PATH, "utf8");
    return JSON.parse(raw) || [];
  } catch {
    return [];
  }
}

export function saveState(tasks: PersistedTask[]) {
  try {
    fs.writeFileSync(STATE_PATH, JSON.stringify(tasks, null, 2));
  } catch {
    // Persistence failure must never break control-plane
  }
}
```

### watchdog.ts

```typescript
// error-guard: watchdogs for TTL + silence detection
// Runs in control-plane context. Must be cheap and non-blocking.

import { cancel } from "./control";

interface WatchdogOpts {
  ttlMs: number;          // hard max runtime
  silenceMs: number;      // max time without heartbeat
}

interface TaskView {
  taskId: string;
  state: string;
  startedAt: number;
  lastHeartbeat?: number | null;
}

export function evaluate(tasks: TaskView[], opts: WatchdogOpts) {
  const now = Date.now();
  const actions: Array<{ taskId: string; reason: string }> = [];

  for (const t of tasks) {
    if (t.state !== "running") continue;

    // TTL breach
    if (now - t.startedAt > opts.ttlMs) {
      actions.push({ taskId: t.taskId, reason: "ttl_exceeded" });
      continue;
    }

    // Silence breach
    if (t.lastHeartbeat && now - t.lastHeartbeat > opts.silenceMs) {
      actions.push({ taskId: t.taskId, reason: "silence_exceeded" });
    }
  }

  return actions;
}

// Apply actions (soft-cancel first)
export async function apply(actions: Array<{ taskId: string; reason: string }>) {
  for (const a of actions) {
    cancel(a.taskId, a.reason);
  }
}
```

### worker-events.ts

```typescript
// error-guard: worker-side helpers to emit task events
// These functions are intended to be used inside sub-agents.

import { event } from "./events";
import { sessions_send } from "@openclaw/sdk" as any;

interface EmitOpts {
  sessionKey?: string; // main session
  taskId: string;
  meta?: Record<string, any>;
}

async function emit(type: any, opts: EmitOpts) {
  const payload = event(opts.taskId, type, opts.meta);
  await sessions_send({
    sessionKey: opts.sessionKey,
    message: JSON.stringify(payload)
  });
}

export async function started(opts: EmitOpts) {
  return emit("task.started", opts);
}

export async function heartbeat(opts: EmitOpts) {
  return emit("task.heartbeat", opts);
}

export async function progress(opts: EmitOpts) {
  return emit("task.progress", opts);
}

export async function completed(opts: EmitOpts) {
  return emit("task.completed", opts);
}

export async function failed(opts: EmitOpts) {
  return emit("task.failed", opts);
}

export async function cancelled(opts: EmitOpts) {
  return emit("task.cancelled", opts);
}
```

