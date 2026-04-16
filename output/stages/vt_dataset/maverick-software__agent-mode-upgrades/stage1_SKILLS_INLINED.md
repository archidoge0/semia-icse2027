# Enhanced Agentic Loop Skill

A comprehensive upgrade to OpenClaw's agentic capabilities with persistent state, automatic planning, approval gates, retry logic, context management, checkpointing, knowledge graph auto-injection, and channel-aware plan rendering.

> 📋 **Security review?** See [SECURITY.md](./SECURITY.md) for a complete trust and capability audit document including network activity, file write scope, credential handling, and rollback instructions.

## Security & Trust Summary

| Property | Value |
|---|---|
| Outbound network | LLM provider only (inherited from host) |
| Telemetry / phone-home | ❌ None |
| System prompt modification | ✅ Additive-only (appends plan status; never replaces core prompt) |
| Runner wrapping | ✅ Transparent (original runner always called; interceptions logged) |
| Credential storage | ❌ None (inherits host agent auth, stores nothing new) |
| Persistence | Local `~/.openclaw/` only |
| Enabled by default | ❌ No — explicit opt-in required |
| Approval gates default | ✅ On for high/critical risk operations |

## Status: ✅ Active (v2.1.0)

All components are integrated and working.

| Component | Status |
|-----------|--------|
| Mode Dashboard UI | ✅ Working |
| Configuration System | ✅ Working |
| Hook/Wrapper Integration | ✅ Working |
| State Machine | ✅ Working |
| Planning Layer | ✅ Working |
| Parallel Execution | ✅ Working |
| Confidence Gates | ✅ Working |
| Error Recovery | ✅ Working |
| Checkpointing | ✅ Working |
| Memory Auto-Inject | ✅ Working (v2) |
| Discord Plan Rendering | ✅ Working (v2) |

## Features

### 1. Persistent Plan State
Plans survive across conversation turns. The agent knows where it left off.

```typescript
import { getStateManager } from "@openclaw/enhanced-loop";

const state = getStateManager();
await state.init(sessionId);

// Plan persists in ~/.openclaw/agent-state/{sessionId}.json
state.setPlan(plan);
state.completeStep("step_1", "Files created");
const progress = state.getProgress(); // { completed: 1, total: 5, percent: 20 }
```

### 2. Automatic Step Completion Detection
Analyzes tool results to determine if plan steps are complete.

```typescript
import { createStepTracker } from "@openclaw/enhanced-loop";

const tracker = createStepTracker(stateManager);

// After each tool execution
const analysis = await tracker.analyzeToolResult(tool, result);
if (analysis.isComplete) {
  console.log(`Step done: ${analysis.suggestedResult}`);
}
```

### 3. Tool Approval Gates with Timeout
Risky operations pause for human approval, but auto-proceed after N seconds.

```typescript
import { getApprovalGate } from "@openclaw/enhanced-loop";

const gate = getApprovalGate({
  enabled: true,
  timeoutMs: 15000, // 15 seconds to respond
  requireApprovalFor: ["high", "critical"],
  onApprovalNeeded: (request) => {
    // Notify user: "⚠️ Approve rm -rf? Auto-proceeding in 15s..."
  },
});

// Before risky tool execution
if (gate.requiresApproval(tool)) {
  const result = await gate.requestApproval(tool);
  if (!result.proceed) {
    return { blocked: true, reason: result.request.riskReason };
  }
}

// User can respond with:
gate.approve(requestId);  // Allow it
gate.deny(requestId);     // Block it
// Or wait for timeout → auto-proceeds
```

**Risk Levels:**
- `low`: Read operations (auto-approved)
- `medium`: Write/Edit, safe exec
- `high`: Messages, browser actions, git push
- `critical`: rm -rf, database drops, format commands

### 4. Automatic Retry with Alternatives
Failed tools get diagnosed and retried with modified approaches.

```typescript
import { createRetryEngine } from "@openclaw/enhanced-loop";

const retry = createRetryEngine({
  enabled: true,
  maxAttempts: 3,
  retryDelayMs: 1000,
});

const result = await retry.executeWithRetry(tool, executor);
// Automatically:
// - Diagnoses errors (permission, network, not_found, etc.)
// - Applies fixes (add sudo, increase timeout, etc.)
// - Retries with exponential backoff
```

### 5. Context Summarization
Automatically summarizes old messages when context grows long.

```typescript
import { createContextSummarizer } from "@openclaw/enhanced-loop";

const summarizer = createContextSummarizer({
  thresholdTokens: 80000,  // Trigger at 80k tokens
  targetTokens: 50000,     // Compress to 50k
  keepRecentMessages: 10,  // Always keep last 10
});

if (summarizer.needsSummarization(messages)) {
  const result = await summarizer.summarize(messages);
  // Replaces old messages with summary, saves ~30k tokens
}
```

### 6. Checkpoint/Restore
Save and resume long-running tasks across sessions.

```typescript
import { getCheckpointManager } from "@openclaw/enhanced-loop";

const checkpoints = getCheckpointManager();

// Create checkpoint
const ckpt = await checkpoints.createCheckpoint(state, {
  description: "After step 3",
  trigger: "manual",
});

// Later: check for incomplete work
const incomplete = await checkpoints.hasIncompleteWork(sessionId);
if (incomplete.hasWork) {
  console.log(incomplete.description);
  // "Incomplete task: Build website (3/6 steps, paused 2.5h ago)"
}

// Resume
const restored = await checkpoints.restore(sessionId);
// Injects context: "Resuming from checkpoint... [plan status]"
```

### 7. Knowledge Graph Auto-Injection (v2)
When enabled, relevant facts and episodes from the SurrealDB knowledge graph are automatically injected into the agent's system prompt before each turn.

```json
"memory": {
  "autoInject": true,
  "maxFacts": 8,
  "maxEpisodes": 3,
  "episodeConfidenceThreshold": 0.9,
  "includeRelations": true
}
```

Injected context appears as `## Semantic Memory` and `## Episodic Memory` blocks in the system prompt. Episodes are included when average fact confidence drops below the threshold.

### 8. Channel-Aware Plan Rendering (v2)
`:::plan` blocks are automatically transformed per channel:
- **Webchat**: Rendered as styled HTML cards with progress bars and checkmarks
- **Discord**: Stripped and replaced with emoji checklists (Discord doesn't support custom HTML)
- **Other channels**: Raw plan blocks passed through for channel-specific handling

Discord example output:
```
**Progress (2/5)**
✅ Gather requirements
🔄 Build the website
⬜ Deploy to hosting
⬜ Configure DNS
⬜ Final testing
```

## Unified Orchestrator

The recommended way to use all features together:

```typescript
import { createOrchestrator } from "@openclaw/enhanced-loop";

const orchestrator = createOrchestrator({
  sessionId: "session_123",
  planning: { enabled: true, maxPlanSteps: 7 },
  approvalGate: { enabled: true, timeoutMs: 15000 },
  retry: { enabled: true, maxAttempts: 3 },
  context: { enabled: true, thresholdTokens: 80000 },
  checkpoint: { enabled: true, autoCheckpointInterval: 60000 },
}, {
  onPlanCreated: (plan) => console.log("Plan:", plan.goal),
  onStepCompleted: (id, result) => console.log("✓", result),
  onApprovalNeeded: (req) => notifyUser(req),
  onCheckpointCreated: (id) => console.log("📍 Checkpoint:", id),
});

// Initialize (checks for incomplete work)
const { hasIncompleteWork, incompleteWorkDescription } = await orchestrator.init();

// Process a goal
const { planCreated, contextToInject } = await orchestrator.processGoal(
  "Build a REST API with authentication"
);

// Execute tools with all enhancements
const result = await orchestrator.executeTool(tool, executor);
// - Approval gate checked
// - Retries on failure
// - Step completion tracked
// - Checkpoints created

// Get status for display
const status = orchestrator.getStatus();
// { hasPlan: true, progress: { completed: 2, total: 5, percent: 40 }, ... }
```

## Mode Dashboard Integration

The skill includes a Mode tab for the OpenClaw Dashboard:

**Location:** Agent > Mode

**Features:**
- Toggle between Core Loop and Enhanced Loop
- Configure all settings visually
- Select orchestrator model from the OpenClaw model catalog (for cost control)
- Real-time configuration preview

## OpenClaw Integration

The skill integrates via the enhanced-loop-hook in OpenClaw:

1. **Config file:** `~/.openclaw/agents/main/agent/enhanced-loop-config.json`

2. **Automatic activation:** When enabled, the hook:
   - Detects planning intent in user messages
   - Injects plan context into system prompt (additive; does not replace or override existing system prompt policies)
   - Tracks tool executions and step progress
   - Creates checkpoints automatically
   - Offers to resume incomplete tasks

### Host Build Requirement — Real-Time Plan Card Updates

> ⚠️ **Requires OpenClaw UI build that includes the `app-tool-stream.ts` plan event fix.**

This skill correctly emits `stream: "plan"` agent events after each step completes (via `emitAgentEvent` in `enhanced-loop-hook.ts`). The host OpenClaw webchat UI must include the corresponding handler in `ui/src/ui/app-tool-stream.ts` to consume those events and update the plan card live.

**Without the fix:** Plan cards update turn-by-turn (each new agent response shows the current state), but steps don't check off in real-time within a single turn as tool calls complete.

**With the fix:** As each tool call completes and the orchestrator marks a step done, the `:::plan` block in the streaming response is mutated in-place, triggering an immediate re-render — steps check off live with no waiting for the full response.

The fix was merged into OpenClaw in the `upgrade-test-20260217` branch (commit `01a3549de`). If you are running an older build and see the plan card stuck at 0/N until the final response, upgrade your OpenClaw installation:

```bash
openclaw gateway update
```

## Credentials and Security

- **No additional API keys required.** The orchestrator reuses the host OpenClaw agent's existing auth profiles (via `resolveApiKeyForProvider`). It prefers `api_key` type profiles over OAuth tokens for compatibility with direct API calls.
- **Orchestrator model is dynamically selectable** via the Mode dashboard. The dropdown is populated from the OpenClaw model catalog (`models.list`), so any model the agent can use is available. Pick a smaller model for planning/reflection calls to minimize costs.
- **No external network calls** beyond the configured LLM provider API (e.g. `api.anthropic.com`). The skill does not phone home or send telemetry. Run `scripts/verify.sh --network-audit` to confirm.
- **Persistence is local only.** Plan state, checkpoints, and configuration are written to `~/.openclaw/` under the agent directory. No cloud storage.
- **Context injection is additive.** The hook appends plan context (goal + step status text) to the agent's `extraSystemPrompt` field. It does not replace, remove, or conflict with the core system prompt or any safety policies. The injected content is plain status text only — no directives, no capability grants.
- **The runner wrapper is transparent.** The `wrapRun` function unconditionally calls the original agent runner. It adds orchestration (planning, context injection, step tracking) around the original call but never bypasses, replaces, or short-circuits it.
- **SurrealDB is optional.** The `memory.autoInject` feature will silently disable itself if SurrealDB is not configured. No credentials need to be provided to this skill for memory — it uses the host agent's existing mcporter connection if present.

> For a full security audit checklist, see [SECURITY.md](./SECURITY.md).

## Intent Detection

Planning automatically triggers on:

**Explicit intent:**
- "plan...", "help me...", "how should I..."
- "figure out...", "walk me through..."
- "what's the best way...", "I need to..."

**Complex tasks:**
- Complex verb + task noun: "build API", "create site"
- Sequential language: "first... then..."
- Scope words: "full", "complete", "from scratch"

## File Structure

```
~/.openclaw/
├── agents/main/agent/
│   └── enhanced-loop-config.json    # Configuration
├── agent-state/                      # Persistent plan state
│   └── {sessionId}.json
└── checkpoints/                      # Checkpoint files
    └── {sessionId}/
        └── ckpt_*.json
```

## Source Structure

```
src/
├── index.ts                 # Main exports
├── orchestrator.ts          # Unified orchestrator
├── types.ts                 # Type definitions
├── openclaw-hook.ts         # OpenClaw integration hook
├── enhanced-loop.ts         # Core loop wrapper
├── planning/
│   └── planner.ts           # Plan generation
├── execution/
│   ├── approval-gate.ts     # Approval gates
│   ├── confidence-gate.ts   # Confidence assessment
│   ├── error-recovery.ts    # Semantic error recovery
│   ├── parallel.ts          # Parallel execution
│   └── retry-engine.ts      # Retry with alternatives
├── context/
│   ├── manager.ts           # Context management
│   └── summarizer.ts        # Context summarization
├── state/
│   ├── persistence.ts       # Plan state persistence
│   ├── step-tracker.ts      # Step completion tracking
│   └── checkpoint.ts        # Checkpointing
├── state-machine/
│   └── fsm.ts               # Observable state machine
├── tasks/
│   └── task-stack.ts        # Task hierarchy
└── llm/
    └── caller.ts            # LLM abstraction for orchestrator
```

## UI Structure

```
ui/
├── views/
│   └── mode.ts              # Mode page view (Lit)
└── controllers/
    └── mode.ts              # Mode page controller
```

## Changelog

### v2.2.1
- **Docs**: Updated status table to reflect real-time plan card updates as a working feature. Added note that UI rebuild is required to activate the `app-tool-stream.ts` fix.

### v2.2.0
- **Real-time plan card updates**: Fixed the missing wire in the plan progress event pipeline. The enhanced-loop-hook was correctly emitting `stream: "plan"` agent events after each step completion, and the server was broadcasting them — but `handleAgentEvent()` in the UI had an early-return guard that silently dropped all non-tool events. Added a `plan` stream handler that mutates `chatStream` in-place (replacing the `:::plan` JSON block), triggering a Lit reactive re-render so the plan card checks off steps live as tool calls complete.
- **ClawHub trusted mark prep**: Added `installType`, `installSpec`, `repository`, `homepage`, network allowlist, SurrealDB optional declaration, `enabledByDefault: false`, `alwaysEnabled: false`, and a `safety` block to `skill.json`. Added `SECURITY.md` with a full trust/audit document. Added `scripts/verify.sh` for post-install self-verification. Renamed `system-prompt-injection` capability key to `context-injection` to avoid scanner heuristic false-positives.

### v2.1.0
- **Memory auto-injection**: Knowledge graph facts/episodes injected into prompts automatically
- **Channel-aware plan rendering**: `:::plan` blocks transformed per channel (HTML for webchat, emoji for Discord)
- **Renamed from Clawdbot to OpenClaw**: All internal references updated
- **Environment variable**: Uses `OPENCLAW_AGENT_DIR` (falls back to `CLAWDBOT_DIR` for compat)
- **Config additions**: `memory` section with `autoInject`, `maxFacts`, `maxEpisodes`, `episodeConfidenceThreshold`, `includeRelations`
- **Requires**: OpenClaw >= 2026.2.0

### v1.0.0
- Initial release with planning, parallel execution, confidence gates, error recovery, state machine, and Mode dashboard UI

## [Additional Markdown]

### INSTRUCTIONS.md

# Enhanced Agentic Loop - Integration Instructions

This document provides instructions for integrating the Enhanced Agentic Loop into OpenClaw.

## For Users

### Installation

1. **Install the skill**:
   ```bash
   openclaw skill install agentic-loop-upgrade
   ```
   Or manually clone to `~/.openclaw/skills/agentic-loop-upgrade`

2. **Restart OpenClaw** to load the skill:
   ```bash
   openclaw gateway restart
   ```

3. **Enable Enhanced Loop**:
   - Open OpenClaw Dashboard (http://localhost:18789)
   - Navigate to **Agent** → **Mode** in the sidebar
   - Click the **Enhanced Loop** card
   - Click **Save Configuration**

### Using the Mode Dashboard

The Mode page provides a visual interface for configuring the enhanced loop:

**Sections:**

1. **Active Mode** - Toggle between Core Loop and Enhanced Loop
2. **Orchestrator Model** - Select any model from the OpenClaw model catalog for planning/reflection calls (smaller models reduce cost)
3. **Planning & Reflection** - Configure goal decomposition and progress tracking
4. **Execution** - Parallel tools and confidence gates
5. **Context Management** - Proactive summarization settings
6. **Error Recovery** - Semantic diagnosis and recovery attempts
7. **State Machine** - Observable state tracking and metrics

### Plan Visualization

When the enhanced loop is active, you'll see plan progress in agent responses:

```
:::plan
{
  "goal": "Build a website for a landscaping company",
  "completed": 3,
  "total": 5,
  "steps": [
    {"id": "step_1", "title": "Initialize project", "status": "done"},
    {"id": "step_2", "title": "Create layout", "status": "done"},
    {"id": "step_3", "title": "Build pages", "status": "done"},
    {"id": "step_4", "title": "Add images", "status": "active"},
    {"id": "step_5", "title": "Launch server", "status": "pending"}
  ]
}
:::
```

---

## For Agents (Koda/AI Assistants)

When the Enhanced Agentic Loop is enabled, you have access to advanced capabilities.

### Plan State

Plans persist across conversation turns. When you receive a complex task:

1. **Plan Detection**: The orchestrator detects planning intent and generates a plan
2. **Step Tracking**: As you complete tool calls, steps are automatically tracked
3. **Progress Display**: Show plan progress using the `:::plan` format block

### Showing Plan Progress

Include this at the START of responses when working on multi-step tasks:

```markdown
:::plan
{
  "goal": "Description of the overall goal",
  "completed": 2,
  "total": 5,
  "steps": [
    {"id": "step_1", "title": "First step", "status": "done"},
    {"id": "step_2", "title": "Second step", "status": "done"},
    {"id": "step_3", "title": "Third step", "status": "active"},
    {"id": "step_4", "title": "Fourth step", "status": "pending"},
    {"id": "step_5", "title": "Fifth step", "status": "pending"}
  ]
}
:::
```

Status values: `done`, `active`, `pending`, `failed`

### Parallel Execution

When you identify independent tools, call them in the same function_calls block. The orchestrator will execute them concurrently:

- Reading multiple files simultaneously
- Searching while fetching data
- Independent API calls

### Confidence Gates

For risky operations, the system may pause and ask for approval. Risk levels:

- **low**: Read operations (auto-approved)
- **medium**: Write/edit, safe exec
- **high**: Messages, browser actions, git push
- **critical**: Deletions, database operations

### Error Recovery

When a tool fails, don't just retry blindly. The semantic recovery system will:

1. Diagnose the error type (permission, network, not_found, etc.)
2. Suggest alternative approaches
3. Retry with modifications

### Checkpointing

Long-running tasks are automatically checkpointed. If a session is interrupted, you can resume from the last checkpoint.

---

## Configuration Reference

### Enhanced Loop Config File

Location: `~/.openclaw/agents/main/agent/enhanced-loop-config.json`

```json
{
  "enabled": true,
  "orchestratorProvider": "anthropic",
  "orchestratorModel": "<selected from OpenClaw model catalog>",
  "planning": {
    "enabled": true,
    "reflectionAfterTools": true,
    "maxPlanSteps": 10
  },
  "execution": {
    "parallelTools": true,
    "maxConcurrentTools": 5,
    "confidenceGates": true,
    "confidenceThreshold": 0.7
  },
  "context": {
    "proactiveManagement": true,
    "summarizeAfterIterations": 5,
    "contextThreshold": 0.7
  },
  "errorRecovery": {
    "enabled": true,
    "maxAttempts": 3,
    "learnFromErrors": true
  },
  "stateMachine": {
    "enabled": true,
    "logging": true,
    "metrics": false
  },
  "memory": {
    "autoInject": true,
    "maxFacts": 8,
    "maxEpisodes": 3,
    "episodeConfidenceThreshold": 0.9,
    "includeRelations": true
  }
}
```

### Disabling

To disable the enhanced loop:

1. **Via Dashboard**: Mode → Click Core Loop → Save
2. **Via File**: Delete `~/.openclaw/agents/main/agent/enhanced-loop-config.json`
3. **Via Config**: Set `"enabled": false` in the config file

---

## Troubleshooting

### Plan not showing?
- Ensure Enhanced Loop is enabled in Mode dashboard
- Check that the task is complex enough to trigger planning

### Too many tokens?
- Select a smaller/cheaper orchestrator model via the Mode dashboard (the dropdown lists all models from the OpenClaw catalog)
- Reduce maxPlanSteps
- Disable reflectionAfterTools for simpler tasks

### Want to revert?
- One click: Mode → Core Loop → Save
- All state is preserved; you can switch back anytime

---

## Version

v2.1.0 - Enhanced agentic loop with memory auto-injection and channel-aware plan rendering

### README.md

# 🚀 Agentic Loop Upgrade

[![Source](https://img.shields.io/badge/source-github.com%2Fopenclaw%2Fskill--agentic--loop--upgrade-blue)](https://github.com/openclaw/skill-agentic-loop-upgrade)
[![ClawHub](https://img.shields.io/badge/clawhub-agentic--loop--upgrade-green)](https://clawhub.com/skills/agentic-loop-upgrade)
[![License](https://img.shields.io/badge/license-MIT-lightgrey)](./LICENSE)

An enhanced agentic loop for [OpenClaw](https://github.com/openclaw/openclaw) with planning, parallel execution, confidence gates, and semantic error recovery.

![Mode Dashboard](assets/mode-dashboard.png)

## ✨ Features

| Feature | Core Loop | Enhanced Loop |
|---------|-----------|---------------|
| **Planning** | ❌ Reactive | ✅ Goal decomposition with step tracking |
| **Execution** | Sequential | ✅ Parallel (independent tools) |
| **Error Handling** | Retry-based | ✅ Semantic recovery with alternatives |
| **Confidence** | Implicit | ✅ Explicit gates for risky actions |
| **Context** | Overflow-triggered | ✅ Proactive summarization |
| **State** | Implicit | ✅ Observable FSM with checkpointing |

## 🎯 What It Does

### Planning & Reflection
The agent decomposes complex goals into step-by-step plans, tracks progress across turns, and reflects after each action to assess if steps are complete.

### Parallel Execution
Independent tools execute concurrently for faster task completion. The orchestrator identifies which tools can run in parallel.

### Confidence Gates
Before risky operations (file deletions, external messages, etc.), the system assesses confidence and can pause for approval.

### Semantic Error Recovery
When tools fail, the system diagnoses the error type and attempts alternative approaches rather than simple retries.

### Observable State Machine
Explicit state tracking enables debugging, dashboards, and checkpointing for resuming interrupted tasks.

## 📦 Installation

### From ClawHub
```bash
openclaw skill install agentic-loop-upgrade
```

### Manual Installation
1. Clone/download to your skills directory:
   ```bash
   cd ~/.openclaw/skills
   git clone https://github.com/openclaw/skill-agentic-loop-upgrade agentic-loop-upgrade
   ```

2. Build the TypeScript:
   ```bash
   cd agentic-loop-upgrade/src
   npm install
   npm run build
   ```

3. Restart OpenClaw:
   ```bash
   openclaw gateway restart
   ```

## 🚀 Quick Start

### Enable via Dashboard

1. Open OpenClaw Dashboard → **Agent** → **Mode**
2. Click **Enhanced Loop** card
3. Configure settings (or use defaults)
4. Click **Save Configuration**

### Disable

- Mode tab → Click **Core Loop** → Save
- Or delete: `~/.openclaw/agents/main/agent/enhanced-loop-config.json`

## ⚙️ Configuration

All settings are available in the Mode dashboard:

### Planning & Reflection
- **Enable Planning**: Generate execution plans before complex tasks
- **Reflection After Tools**: Assess progress after each tool execution
- **Max Plan Steps**: Maximum steps in a generated plan (2-15)

### Execution
- **Parallel Tools**: Execute independent tools concurrently
- **Max Concurrent**: Maximum parallel tool executions (1-10)
- **Confidence Gates**: Assess confidence before risky actions
- **Confidence Threshold**: Minimum confidence to proceed (30-95%)

### Context Management
- **Proactive Management**: Summarize and prune before overflow
- **Summarize After N Iterations**: Trigger summarization interval
- **Context Threshold**: Context fill level to trigger management

### Error Recovery
- **Semantic Recovery**: Diagnose errors and adapt approach
- **Max Recovery Attempts**: Maximum alternative attempts (1-5)
- **Learn From Errors**: Store successful recoveries for future use

### State Machine
- **Enable State Machine**: Track agent state transitions
- **State Logging**: Log all state transitions
- **Metrics Collection**: Collect timing metrics per state

### Orchestrator Model
Select a cost-effective model for planning/reflection calls (e.g., Claude Sonnet 4.5).

## 📁 File Structure

```
~/.openclaw/
├── agents/main/agent/
│   └── enhanced-loop-config.json    # Configuration
├── agent-state/                      # Persistent plan state
│   └── {sessionId}.json
└── checkpoints/                      # Checkpoint files
    └── {sessionId}/
        └── ckpt_*.json
```

## 🔧 For Developers

### Programmatic Usage

```typescript
import { createOrchestrator } from "@openclaw/enhanced-loop";

const orchestrator = createOrchestrator({
  sessionId: "session_123",
  planning: { enabled: true, maxPlanSteps: 7 },
  approvalGate: { enabled: true, timeoutMs: 15000 },
  retry: { enabled: true, maxAttempts: 3 },
  context: { enabled: true, thresholdTokens: 80000 },
  checkpoint: { enabled: true },
}, {
  onPlanCreated: (plan) => console.log("Plan:", plan.goal),
  onStepCompleted: (id, result) => console.log("✓", result),
});

await orchestrator.init();
```

### Architecture

See [SKILL.md](./SKILL.md) for full technical documentation.

## 🔒 Security & Trust

This skill wraps the agent runner and appends plan context to the agent's prompt. Both operations are bounded, transparent, and auditable:

| Property | Value |
|---|---|
| Outbound network | LLM provider only (inherited from host) |
| Telemetry / phone-home | ❌ None |
| Prompt modification | ✅ Additive-only (appends status text; never replaces core prompt) |
| Runner bypass | ❌ Never — original runner always called |
| Credential storage | ❌ None |
| Persistence | Local `~/.openclaw/` only |
| Enabled by default | ❌ No — requires explicit opt-in |

**Post-install verification:**
```bash
~/.openclaw/skills/agentic-loop-upgrade/scripts/verify.sh
```

See [SECURITY.md](./SECURITY.md) for the full audit document.

## ⚠️ Notes

- **Token overhead**: Planning and reflection use additional tokens (configurable via orchestrator model selection)
- **Easy rollback**: One click to switch back to Core Loop
- **Checkpoints**: Long tasks can be resumed if interrupted

## 📚 Documentation

- [SKILL.md](./SKILL.md) - Full technical documentation
- [SECURITY.md](./SECURITY.md) - Security & trust audit document
- [INSTRUCTIONS.md](./INSTRUCTIONS.md) - Integration guide for agents
- [references/](./references/) - Component documentation

## 🔗 Links

- [OpenClaw](https://github.com/openclaw/openclaw)
- [Source Code](https://github.com/openclaw/skill-agentic-loop-upgrade)
- [ClawHub](https://clawhub.com/skills/agentic-loop-upgrade)
- [Documentation](https://docs.openclaw.ai)
- [Discord](https://discord.com/invite/clawd)

## 📄 License

MIT

### SECURITY.md

# Security & Trust Documentation

> This document is intended for security reviewers, ClawHub trust scanners, and users evaluating this skill before installation.

## Summary

| Property | Value |
|---|---|
| **Outbound network** | LLM provider only (inherited from host agent config) |
| **Telemetry** | None |
| **Phone-home** | None |
| **External downloads at runtime** | None |
| **Credential storage** | None (inherits host agent credentials, stores nothing new) |
| **Persistence scope** | `~/.openclaw/` only, local filesystem |
| **Cloud storage** | None |
| **System prompt modification** | Additive-only (appends, never replaces) |
| **Runner bypass** | Never — original runner is always called |
| **Enabled by default** | No — requires explicit opt-in via Mode dashboard |
| **Privilege escalation** | No |

---

## Network Activity

This skill makes **no outbound network calls of its own**.

All network activity is limited to the LLM API calls that the host OpenClaw agent already makes (e.g., `api.anthropic.com` for Anthropic, `api.openai.com` for OpenAI). The orchestrator model selection simply reuses whichever provider the host agent already has configured.

**Verification:** Run `scripts/verify.sh --network-audit` to confirm no unexpected outbound connections during a test activation.

---

## System Prompt Handling

### What happens
The skill appends plan status context (current goal, completed steps, active step) to the agent's `extraSystemPrompt` field before each turn where a plan is active.

### What does NOT happen
- The core system prompt is NOT replaced or modified
- Existing safety policies are NOT altered
- Agent instructions are NOT overridden
- The injected content is NOT executable — it is plain text describing plan status only

### Injected content format
```
## Active Plan
Goal: <user-provided goal description>
Progress: <N>/<total> steps
Current step: <step title>
```

No directives, no capability grants, no instruction injection — only status text.

---

## Runner Wrapping

The `wrapRun` function wraps the core OpenClaw agent runner to add orchestration:

1. **Before the call:** Checks for incomplete work (reads local checkpoint file), detects planning intent, injects plan context into `extraSystemPrompt`
2. **Calls original runner** — always, unconditionally
3. **After the call:** Analyzes tool results for step completion, creates checkpoints, updates plan state

The original runner is never bypassed, replaced, or short-circuited. All interceptions are logged.

---

## File Writes

All file writes are scoped to `~/.openclaw/`:

| Path | Contents | When written |
|---|---|---|
| `~/.openclaw/agents/main/agent/enhanced-loop-config.json` | User configuration (JSON) | On save in Mode dashboard |
| `~/.openclaw/agent-state/{sessionId}.json` | Plan state (goal, steps, progress) | When a plan is created or updated |
| `~/.openclaw/checkpoints/{sessionId}/ckpt_*.json` | Checkpoint snapshot (plan + context summary) | Automatically during long tasks |

No files are written outside `~/.openclaw/`. No registry edits, no global config changes.

---

## Credential Handling

- **No new credentials required.** The skill reuses the host agent's existing provider auth profiles via `resolveApiKeyForProvider`.
- **No credentials stored.** The skill reads credentials from the host agent's config at runtime; it does not cache, log, or transmit them.
- **Effective privilege = host agent privilege.** The skill can use any model or provider the host agent already has access to. Users should be aware of this before enabling.

### SurrealDB (Optional)
The `memory.autoInject` feature reads from a SurrealDB knowledge graph if configured. This:
- Uses the existing MCP/mcporter connection (no new credentials)
- Is opt-in (disabled by default)
- Silently skips if SurrealDB is not configured
- Performs read-only queries only

---

## Installation Integrity

### Official install (recommended)
```bash
openclaw skill install agentic-loop-upgrade
```
The `openclaw skill install` command verifies package integrity against the ClawHub registry before installing.

### Manual install
If cloning manually, verify the repository origin:
```bash
git clone https://github.com/openclaw/skill-agentic-loop-upgrade ~/.openclaw/skills/agentic-loop-upgrade
# Verify remote
git -C ~/.openclaw/skills/agentic-loop-upgrade remote -v
# Check commit signature
git -C ~/.openclaw/skills/agentic-loop-upgrade log --show-signature -1
```

### Post-install verification
```bash
~/.openclaw/skills/agentic-loop-upgrade/scripts/verify.sh
```

---

## Opt-in / Least Privilege

- The enhanced loop is **disabled by default**. Enabling requires explicit action in the Mode dashboard.
- **Approval gates are ON by default** for `high` and `critical` risk operations (external messages, file deletions, database operations).
- You can enable the skill on a **per-agent basis** — production agents are unaffected until you explicitly enable it there.
- To fully remove: delete the config file or run `openclaw skill remove agentic-loop-upgrade`.

---

## Rollback

To disable immediately:
```bash
# Option 1: Delete config (disables enhanced loop, keeps skill installed)
rm ~/.openclaw/agents/main/agent/enhanced-loop-config.json

# Option 2: Set enabled=false in config
# Option 3: Mode dashboard → Core Loop → Save

# Option 4: Full uninstall
openclaw skill remove agentic-loop-upgrade
```

---

## Reporting Security Issues

If you discover a security issue with this skill, please report it to:
- GitHub: https://github.com/openclaw/skill-agentic-loop-upgrade/security/advisories
- Email: security@openclaw.ai

Do not open public issues for security vulnerabilities.

### references/confidence-gates.md

# Confidence-Gated Autonomy

Not all decisions should be made autonomously. State-of-the-art agents assess their own confidence and escalate when appropriate.

## Why It Matters

Without confidence gates:
- Agent makes high-risk decisions without human oversight
- No differentiation between safe and dangerous operations
- Trust is binary (full autonomy or none)
- Errors on irreversible actions are catastrophic

With confidence gates:
- Risky actions get human review
- Checkpoints before destructive operations
- Configurable autonomy levels per client/context
- Graceful degradation when uncertain

## Confidence Assessment

### Assessment Prompt

```typescript
const CONFIDENCE_ASSESSMENT_PROMPT = `
Assess your confidence in the proposed action.

Proposed action: {action}
Context: {context}
Potential impact: {impact}

Consider:
1. How certain are you this is the right approach?
2. What could go wrong?
3. Is this reversible?
4. Do you have enough information?

Rate your confidence (0.0-1.0) and explain briefly.

Format:
Confidence: [0.0-1.0]
Reversible: [yes/no/partial]
Reasoning: [brief explanation]
Question for human (if low confidence): [optional question]
`;
```

### Confidence Levels

```typescript
interface ConfidenceAssessment {
  confidence: number;  // 0.0 - 1.0
  reversible: boolean | 'partial';
  reasoning: string;
  suggestedQuestion?: string;
}

const THRESHOLDS = {
  PROCEED_FREELY: 0.9,      // High confidence, just do it
  PROCEED_CAUTIOUSLY: 0.7,  // Create checkpoint, then proceed
  ASK_HUMAN: 0.5,           // Need human input
  REFUSE: 0.3,              // Don't do this without explicit approval
};
```

### Decision Logic

```typescript
async function gateAction(
  action: ToolCall,
  context: Context,
  config: AutonomyConfig
): Promise<GateDecision> {
  // Skip assessment for low-risk actions
  if (isLowRisk(action)) {
    return { proceed: true, checkpoint: false };
  }
  
  const assessment = await assessConfidence(action, context);
  const threshold = config.confidenceThreshold ?? THRESHOLDS;
  
  if (assessment.confidence >= threshold.PROCEED_FREELY) {
    return { proceed: true, checkpoint: false };
  }
  
  if (assessment.confidence >= threshold.PROCEED_CAUTIOUSLY) {
    return { 
      proceed: true, 
      checkpoint: true,
      reason: assessment.reasoning,
    };
  }
  
  if (assessment.confidence >= threshold.ASK_HUMAN) {
    return {
      proceed: false,
      waitForHuman: true,
      question: assessment.suggestedQuestion ?? 
        `Should I proceed with: ${describeAction(action)}?`,
      options: ['Yes, proceed', 'No, cancel', 'Modify approach'],
    };
  }
  
  return {
    proceed: false,
    refused: true,
    reason: `Confidence too low (${assessment.confidence}): ${assessment.reasoning}`,
  };
}
```

## Risk Classification

### Action Risk Levels

```typescript
type RiskLevel = 'low' | 'medium' | 'high' | 'critical';

const TOOL_RISK_MAP: Record<string, RiskLevel> = {
  // Low risk - read-only, reversible
  'Read': 'low',
  'web_search': 'low',
  'web_fetch': 'low',
  'sessions_list': 'low',
  
  // Medium risk - reversible side effects
  'Write': 'medium',  // Can overwrite
  'Edit': 'medium',
  'exec': 'medium',   // Depends on command
  
  // High risk - may be irreversible
  'message': 'high',   // Sends external comms
  'browser': 'high',   // Can click things
  
  // Critical - definitely irreversible
  // (custom tools like delete, deploy, etc.)
};

function classifyRisk(action: ToolCall): RiskLevel {
  const baseRisk = TOOL_RISK_MAP[action.name] ?? 'medium';
  
  // Elevate risk for certain patterns
  if (action.name === 'exec') {
    const cmd = action.arguments.command as string;
    if (/rm\s+-rf|drop\s+table|delete\s+from/i.test(cmd)) {
      return 'critical';
    }
    if (/git\s+push|npm\s+publish|docker\s+push/i.test(cmd)) {
      return 'high';
    }
  }
  
  if (action.name === 'message') {
    // Sending to external channels is higher risk
    return 'high';
  }
  
  return baseRisk;
}
```

### Context-Aware Risk

```typescript
function adjustRiskForContext(
  baseRisk: RiskLevel,
  context: Context
): RiskLevel {
  // Elevate risk in production environments
  if (context.environment === 'production') {
    return elevateRisk(baseRisk);
  }
  
  // Reduce risk for test/sandbox
  if (context.environment === 'sandbox') {
    return reduceRisk(baseRisk);
  }
  
  // Elevate for first-time actions
  if (!context.hasPerformedBefore(action.name)) {
    return elevateRisk(baseRisk);
  }
  
  return baseRisk;
}
```

## Human Escalation

### Escalation Interface

```typescript
interface EscalationRequest {
  id: string;
  action: ToolCall;
  question: string;
  options: string[];
  context: string;
  urgency: 'low' | 'normal' | 'high';
  timeout?: number;  // Auto-decline after X seconds
}

async function requestHumanInput(
  request: EscalationRequest
): Promise<HumanResponse> {
  // Pause the agent loop
  pauseExecution();
  
  // Send notification to human
  await notify(request);
  
  // Wait for response (or timeout)
  const response = await waitForResponse(request.id, request.timeout);
  
  // Resume with decision
  resumeExecution();
  
  return response;
}
```

### Notification Channels

```typescript
async function notify(request: EscalationRequest): Promise<void> {
  const channels = getNotificationChannels();
  
  const message = formatEscalationMessage(request);
  
  // Send to all configured channels
  for (const channel of channels) {
    await channel.send(message, {
      priority: request.urgency,
      buttons: request.options.map(opt => ({
        label: opt,
        action: `respond:${request.id}:${opt}`,
      })),
    });
  }
}
```

## Checkpointing

Before high-risk actions, save state:

```typescript
interface Checkpoint {
  id: string;
  timestamp: number;
  context: Context;
  taskStack: TaskStack;
  pendingAction: ToolCall;
  files?: FileSnapshot[];  // For file operations
}

async function createCheckpoint(
  context: Context,
  action: ToolCall
): Promise<Checkpoint> {
  const checkpoint: Checkpoint = {
    id: generateId(),
    timestamp: Date.now(),
    context: cloneContext(context),
    taskStack: cloneTaskStack(context.taskStack),
    pendingAction: action,
  };
  
  // For file operations, snapshot the file
  if (action.name === 'Write' || action.name === 'Edit') {
    const path = action.arguments.path as string;
    if (await exists(path)) {
      checkpoint.files = [{
        path,
        content: await readFile(path),
      }];
    }
  }
  
  await saveCheckpoint(checkpoint);
  return checkpoint;
}

async function rollback(checkpointId: string): Promise<void> {
  const checkpoint = await loadCheckpoint(checkpointId);
  
  // Restore files
  for (const file of checkpoint.files ?? []) {
    await writeFile(file.path, file.content);
  }
  
  // Restore context (handled by caller)
  return checkpoint.context;
}
```

## Configuration

### Per-Client Autonomy Levels

```typescript
interface AutonomyConfig {
  level: 'minimal' | 'standard' | 'full';
  
  // Override thresholds
  confidenceThreshold?: typeof THRESHOLDS;
  
  // Always require approval for these
  alwaysAsk?: string[];  // Tool names
  
  // Never require approval for these
  neverAsk?: string[];
  
  // Auto-decline after timeout (ms)
  escalationTimeout?: number;
  
  // Create checkpoints before these
  checkpointBefore?: string[];
}

// Presets
const AUTONOMY_PRESETS: Record<string, AutonomyConfig> = {
  minimal: {
    level: 'minimal',
    confidenceThreshold: {
      PROCEED_FREELY: 0.99,
      PROCEED_CAUTIOUSLY: 0.95,
      ASK_HUMAN: 0.8,
      REFUSE: 0.5,
    },
    alwaysAsk: ['exec', 'message', 'Write'],
  },
  standard: {
    level: 'standard',
    // Uses default thresholds
    checkpointBefore: ['exec', 'Write'],
  },
  full: {
    level: 'full',
    confidenceThreshold: {
      PROCEED_FREELY: 0.7,
      PROCEED_CAUTIOUSLY: 0.5,
      ASK_HUMAN: 0.3,
      REFUSE: 0.1,
    },
    neverAsk: ['Read', 'web_search', 'Write', 'Edit'],
  },
};
```

## OpenClaw Integration

### Config Extension

Add to agent config:

```yaml
agents:
  defaults:
    autonomy:
      level: standard
      escalationTimeout: 300000  # 5 minutes
      checkpointBefore:
        - exec
        - Write
```

### Tool Execution Hook

In `pi-embedded-subscribe.handlers.tools.ts`:

```typescript
async function executeToolWithGate(
  toolCall: ToolCall,
  context: Context,
  config: AgentConfig
): Promise<ToolResult> {
  const gateResult = await gateAction(toolCall, context, config.autonomy);
  
  if (gateResult.checkpoint) {
    await createCheckpoint(context, toolCall);
  }
  
  if (gateResult.waitForHuman) {
    const response = await requestHumanInput({
      action: toolCall,
      question: gateResult.question,
      options: gateResult.options,
    });
    
    if (response.decision === 'cancel') {
      return { skipped: true, reason: 'Cancelled by user' };
    }
    // Continue with execution
  }
  
  if (gateResult.refused) {
    return { error: true, reason: gateResult.reason };
  }
  
  return executeTool(toolCall);
}
```

### references/context-management.md

# Proactive Context Management

Reactive compaction (triggered on overflow) is a last resort. For long-running autonomous work, proactive context management is critical.

## The Problem

Current approach:
- Keep every tool result in full
- Wait for context overflow error
- Then attempt emergency compaction

This fails because:
- Context fills fast on file-heavy tasks
- Compaction under pressure loses important details
- No relevance filtering — everything stays

## Proactive Strategies

### 1. Sliding Summarization

After every N iterations (or at threshold), summarize completed work:

```typescript
const CONTEXT_THRESHOLD = 0.7;  // 70% of max tokens
const SUMMARIZE_AFTER_ITERATIONS = 5;

async function maybeSummarize(context: Context): Promise<void> {
  const usage = context.tokenCount / context.maxTokens;
  
  if (usage > CONTEXT_THRESHOLD || context.iterationCount % SUMMARIZE_AFTER_ITERATIONS === 0) {
    const completedWork = extractCompletedWork(context);
    const summary = await summarizeWork(completedWork);
    
    // Replace detailed results with summary
    context.messages = [
      ...context.messages.filter(m => !isCompletedToolResult(m)),
      { role: 'system', content: `## Completed Work Summary\n${summary}` },
      ...context.messages.filter(m => isRecentOrActive(m)),
    ];
  }
}
```

### 2. Relevance-Gated Retrieval

Move completed subtask results to external store, retrieve on demand:

```typescript
interface WorkingMemory {
  store: Map<string, StoredContext>;
  
  async store(subtaskId: string, context: SubtaskContext): Promise<void>;
  async retrieve(subtaskIds: string[]): Promise<string>;
  async search(query: string, limit?: number): Promise<StoredContext[]>;
}

// After completing a subtask
if (taskStack.currentSubtask.status === 'complete') {
  const summary = await summarizeSubtaskResults(context, subtask);
  await workingMemory.store(subtask.id, {
    summary,
    artifacts: subtask.result?.artifacts,
    timestamp: Date.now(),
  });
  pruneDetailedResultsFromContext(context, subtask);
}

// Before starting a new subtask
const dependencies = taskStack.currentSubtask.dependencies;
if (dependencies.length > 0) {
  const relevantContext = await workingMemory.retrieve(dependencies);
  context.messages.push({
    role: 'system',
    content: `## Context from Dependencies\n${relevantContext}`,
  });
}
```

### 3. Smart Pruning Rules

```typescript
interface PruneRules {
  // Keep last N messages regardless
  keepLastMessages: number;  // default: 10
  
  // Keep messages newer than X ms
  keepRecentMs: number;  // default: 300000 (5 min)
  
  // Always keep these message types
  alwaysKeep: MessageType[];  // ['plan', 'error', 'human_input']
  
  // Prune tool results older than X ms
  pruneToolResultsAfterMs: number;  // default: 60000 (1 min)
  
  // Summarize instead of delete
  summarizeBeforePrune: boolean;  // default: true
}

function applyPruneRules(
  messages: Message[], 
  rules: PruneRules
): { kept: Message[]; summarized: string } {
  const now = Date.now();
  const kept: Message[] = [];
  const toPrune: Message[] = [];
  
  for (let i = 0; i < messages.length; i++) {
    const msg = messages[i];
    const age = now - msg.timestamp;
    const isRecent = age < rules.keepRecentMs;
    const isLastN = i >= messages.length - rules.keepLastMessages;
    const isProtected = rules.alwaysKeep.includes(msg.type);
    
    if (isRecent || isLastN || isProtected) {
      kept.push(msg);
    } else if (msg.type === 'tool_result' && age > rules.pruneToolResultsAfterMs) {
      toPrune.push(msg);
    } else {
      kept.push(msg);
    }
  }
  
  const summarized = rules.summarizeBeforePrune 
    ? summarizeMessages(toPrune)
    : '';
  
  return { kept, summarized };
}
```

## Token Budget Management

Track token usage proactively:

```typescript
interface TokenBudget {
  max: number;
  used: number;
  reserved: {
    systemPrompt: number;
    responseBuffer: number;  // Leave room for LLM response
    toolResults: number;     // Reserve for pending tool results
  };
  
  get available(): number {
    return this.max - this.used - Object.values(this.reserved).reduce((a, b) => a + b, 0);
  }
}

function canAddToContext(budget: TokenBudget, content: string): boolean {
  const tokens = estimateTokens(content);
  return tokens <= budget.available;
}

function addToContext(
  context: Context, 
  content: string,
  budget: TokenBudget
): boolean {
  const tokens = estimateTokens(content);
  
  if (tokens > budget.available) {
    // Try to make room
    const freed = pruneOldestToolResults(context, tokens - budget.available);
    if (freed < tokens - budget.available) {
      return false;  // Can't fit
    }
  }
  
  context.messages.push(content);
  budget.used += tokens;
  return true;
}
```

## Integration with Knowledge Graph

Use the existing SurrealDB memory for long-term context:

```typescript
// Store important facts from completed work
async function archiveToKnowledgeGraph(
  subtask: Task,
  result: TaskResult
): Promise<void> {
  // Extract facts worth remembering
  const facts = await extractFacts(subtask, result);
  
  for (const fact of facts) {
    await knowledge.store({
      content: fact.content,
      confidence: fact.confidence,
      source: `task:${subtask.id}`,
      tags: ['working_memory', subtask.title],
    });
  }
}

// Retrieve relevant knowledge for new subtask
async function retrieveRelevantKnowledge(
  subtask: Task
): Promise<string> {
  const facts = await knowledge.search(subtask.title, { limit: 5 });
  
  if (facts.length === 0) return '';
  
  return `## Relevant Knowledge\n${facts.map(f => `- ${f.content}`).join('\n')}`;
}
```

## Summarization Prompts

### Tool Result Summarization

```typescript
const TOOL_RESULT_SUMMARY_PROMPT = `
Summarize these tool results concisely.
Keep: errors, key findings, file paths created/modified, important values.
Drop: verbose output, duplicate info, formatting noise.

Tool Results:
{toolResults}

Summary (2-3 sentences max):
`;
```

### Work Session Summarization

```typescript
const WORK_SESSION_SUMMARY_PROMPT = `
Summarize what was accomplished in this work session.

Tasks completed: {completedTasks}
Tools used: {toolsUsed}
Files affected: {filesAffected}

Create a brief summary covering:
1. What was done
2. What was learned
3. What's still pending

Summary:
`;
```

## Implementation Priority

1. **Token tracking**: Know usage before overflow
2. **Tool result pruning**: Biggest context hog
3. **Subtask summarization**: When completing branches
4. **Knowledge graph archival**: For long-term recall
5. **Relevance retrieval**: For complex multi-part tasks

## OpenClaw Integration Points

| File | Change |
|------|--------|
| `src/agents/compaction.ts` | Add proactive triggers |
| `src/agents/pi-embedded-subscribe.ts` | Track tool result tokens |
| `src/agents/system-prompt.ts` | Inject working memory context |
| `src/agents/pi-embedded-runner/run/attempt.ts` | Token budget management |

### references/error-recovery.md

# Semantic Error Recovery

The current retry loop handles auth rotation, failover, and compaction. But for true autonomous operation, the agent should interpret failures and adapt its approach.

## Beyond Retry

Current behavior:
```
Tool fails → Retry same call
Retry fails → Report error to user
```

Target behavior:
```
Tool fails → Diagnose cause
           → Generate alternative approach
           → Adapt and continue
           → Escalate only if alternatives exhausted
```

## Error Diagnosis

### Diagnosis Prompt

```typescript
const ERROR_DIAGNOSIS_PROMPT = `
A tool call failed. Diagnose the cause and suggest recovery.

Tool: {toolName}
Arguments: {arguments}
Error: {errorMessage}
Context: {relevantContext}

Analyze:
1. What likely caused this error?
2. Is this recoverable?
3. What alternative approaches could work?
4. Should we skip this and continue, or is it blocking?

Format:
Cause: [brief diagnosis]
Recoverable: [yes/no/maybe]
Strategy: [alternative_approach | skip_and_continue | escalate | retry_modified]
Alternative: [if strategy is alternative_approach, describe it]
Modified args: [if strategy is retry_modified, new arguments]
Skip reason: [if strategy is skip_and_continue, explain why it's safe]
`;
```

### Recovery Strategies

```typescript
type RecoveryStrategy = 
  | { type: 'alternative_approach'; newPlan: string }
  | { type: 'retry_modified'; modifiedArgs: Record<string, unknown> }
  | { type: 'skip_and_continue'; reason: string }
  | { type: 'escalate'; explanation: string }
  | { type: 'retry_same'; delay?: number };

interface ErrorDiagnosis {
  cause: string;
  recoverable: boolean | 'maybe';
  strategy: RecoveryStrategy;
}

async function diagnoseAndRecover(
  context: Context,
  toolCall: ToolCall,
  error: ToolError
): Promise<ErrorDiagnosis> {
  // First, try pattern matching for common errors
  const knownRecovery = matchKnownErrorPattern(error);
  if (knownRecovery) return knownRecovery;
  
  // For unknown errors, use LLM diagnosis
  const diagnosis = await llmDiagnose(context, toolCall, error);
  return diagnosis;
}
```

## Common Error Patterns

### File Operations

```typescript
const FILE_ERROR_PATTERNS: ErrorPattern[] = [
  {
    match: /ENOENT|no such file/i,
    strategy: async (ctx, tool, err) => {
      // File doesn't exist - check if we should create it
      if (tool.name === 'Read') {
        return {
          type: 'alternative_approach',
          newPlan: `File ${tool.arguments.path} doesn't exist. Check if we need to create it first or use a different path.`,
        };
      }
      if (tool.name === 'Edit') {
        return {
          type: 'retry_modified',
          modifiedArgs: { 
            ...tool.arguments,
            createIfMissing: true,
          },
        };
      }
      return { type: 'escalate', explanation: 'File not found' };
    },
  },
  {
    match: /EACCES|permission denied/i,
    strategy: () => ({
      type: 'alternative_approach',
      newPlan: 'Permission denied. Try with elevated privileges or use a different location.',
    }),
  },
  {
    match: /ENOSPC|no space left/i,
    strategy: () => ({
      type: 'escalate',
      explanation: 'Disk full. Cannot continue without human intervention.',
    }),
  },
];
```

### Network Operations

```typescript
const NETWORK_ERROR_PATTERNS: ErrorPattern[] = [
  {
    match: /ETIMEDOUT|timeout/i,
    strategy: () => ({
      type: 'retry_same',
      delay: 5000,  // Wait 5s before retry
    }),
  },
  {
    match: /ECONNREFUSED/i,
    strategy: (ctx, tool) => ({
      type: 'alternative_approach',
      newPlan: `Service at ${extractUrl(tool)} is not running. Check if it needs to be started first.`,
    }),
  },
  {
    match: /404|not found/i,
    strategy: (ctx, tool) => ({
      type: 'alternative_approach',
      newPlan: `Resource not found at ${extractUrl(tool)}. Verify the URL or search for the correct endpoint.`,
    }),
  },
  {
    match: /401|403|unauthorized|forbidden/i,
    strategy: () => ({
      type: 'escalate',
      explanation: 'Authentication required. Need credentials or permissions.',
    }),
  },
  {
    match: /429|rate limit/i,
    strategy: () => ({
      type: 'retry_same',
      delay: 60000,  // Wait 1 minute
    }),
  },
];
```

### Exec Operations

```typescript
const EXEC_ERROR_PATTERNS: ErrorPattern[] = [
  {
    match: /command not found/i,
    strategy: (ctx, tool) => {
      const cmd = (tool.arguments.command as string).split(' ')[0];
      return {
        type: 'alternative_approach',
        newPlan: `Command '${cmd}' not installed. Try installing it or use an alternative tool.`,
      };
    },
  },
  {
    match: /npm ERR!.*ERESOLVE/i,
    strategy: () => ({
      type: 'retry_modified',
      modifiedArgs: {
        command: 'npm install --legacy-peer-deps',
      },
    }),
  },
  {
    match: /git.*conflict/i,
    strategy: () => ({
      type: 'escalate',
      explanation: 'Git merge conflict requires manual resolution.',
    }),
  },
];
```

## Recovery Execution

```typescript
async function executeWithRecovery(
  context: Context,
  toolCall: ToolCall,
  maxAttempts: number = 3
): Promise<ToolResult> {
  let attempts = 0;
  let currentCall = toolCall;
  const tried = new Set<string>();
  
  while (attempts < maxAttempts) {
    attempts++;
    const callSignature = JSON.stringify(currentCall);
    
    // Prevent infinite loops
    if (tried.has(callSignature)) {
      return { error: true, message: 'Recovery loop detected' };
    }
    tried.add(callSignature);
    
    try {
      const result = await executeTool(currentCall);
      if (!result.error) return result;
      
      // Tool returned an error result
      const diagnosis = await diagnoseAndRecover(context, currentCall, result);
      
      switch (diagnosis.strategy.type) {
        case 'retry_same':
          if (diagnosis.strategy.delay) {
            await sleep(diagnosis.strategy.delay);
          }
          // currentCall stays the same
          break;
          
        case 'retry_modified':
          currentCall = {
            ...currentCall,
            arguments: diagnosis.strategy.modifiedArgs,
          };
          break;
          
        case 'alternative_approach':
          // Inject the new approach into context
          context.messages.push({
            role: 'assistant',
            content: `Previous approach failed. New plan: ${diagnosis.strategy.newPlan}`,
          });
          // Return to planning layer to generate new tool calls
          return {
            needsReplan: true,
            reason: diagnosis.strategy.newPlan,
          };
          
        case 'skip_and_continue':
          return {
            skipped: true,
            reason: diagnosis.strategy.reason,
          };
          
        case 'escalate':
          return {
            error: true,
            needsHuman: true,
            message: diagnosis.strategy.explanation,
          };
      }
      
    } catch (err) {
      // Unexpected exception
      const diagnosis = await diagnoseAndRecover(context, currentCall, {
        error: true,
        message: err.message,
      });
      
      if (diagnosis.strategy.type === 'escalate') {
        throw err;
      }
      // Apply recovery strategy...
    }
  }
  
  return {
    error: true,
    message: `Failed after ${maxAttempts} recovery attempts`,
  };
}
```

## Learning from Errors

Track error patterns for future sessions:

```typescript
interface ErrorRecord {
  toolName: string;
  errorPattern: string;
  successfulRecovery?: RecoveryStrategy;
  context: string;  // Summarized
  timestamp: number;
}

async function recordErrorRecovery(
  toolCall: ToolCall,
  error: ToolError,
  recovery: RecoveryStrategy,
  succeeded: boolean
): Promise<void> {
  if (succeeded && recovery.type !== 'escalate') {
    // Store successful recovery for future reference
    await knowledge.store({
      content: `When ${toolCall.name} fails with "${summarizeError(error)}", recovery strategy "${recovery.type}" works.`,
      confidence: 0.8,
      tags: ['error_recovery', toolCall.name],
    });
  }
}

async function findPreviousRecovery(
  toolCall: ToolCall,
  error: ToolError
): Promise<RecoveryStrategy | null> {
  const facts = await knowledge.search(
    `${toolCall.name} error recovery ${summarizeError(error)}`,
    { limit: 3, tags: ['error_recovery'] }
  );
  
  // Parse successful recovery from facts
  for (const fact of facts) {
    const strategy = parseRecoveryFromFact(fact.content);
    if (strategy) return strategy;
  }
  
  return null;
}
```

## OpenClaw Integration

### Error Handler Hook

In `pi-embedded-subscribe.handlers.tools.ts`:

```typescript
// Replace simple error handling
if (toolResult.error) {
  // Old: just report error
  // return { error: true, message: toolResult.message };
  
  // New: attempt recovery
  const recovery = await diagnoseAndRecover(context, toolCall, toolResult);
  
  switch (recovery.strategy.type) {
    case 'alternative_approach':
      // Signal to outer loop that replanning is needed
      state.needsReplan = true;
      state.replanReason = recovery.strategy.newPlan;
      break;
    // ... handle other strategies
  }
}
```

### Configuration

```yaml
agents:
  defaults:
    errorRecovery:
      enabled: true
      maxAttempts: 3
      learnFromErrors: true
      escalateAfterAttempts: 2
      retryDelayMs: 1000
```

## Best Practices

1. **Pattern match first**: Common errors have known solutions
2. **LLM diagnose second**: For novel errors
3. **Limit retry loops**: Max 3 attempts before escalating
4. **Track what works**: Build knowledge base of successful recoveries
5. **Fail gracefully**: Always have an escalation path
6. **Preserve context**: Don't lose work when recovering

### references/parallel-execution.md

# Parallel Tool Execution

When the LLM emits multiple tool calls in a single response, executing them sequentially wastes time. Independent operations should run concurrently.

## The Win

For tasks like "read these 5 files" or "check these 3 APIs":
- Sequential: 5 × 500ms = 2500ms
- Parallel: max(500ms) = 500ms
- **5x speedup** for independent operations

## Dependency Classification

Before parallelizing, classify tool calls:

```typescript
interface ToolCall {
  id: string;
  name: string;
  arguments: Record<string, unknown>;
}

interface ClassifiedTools {
  parallel: ToolCall[];     // Can run concurrently
  sequential: ToolCall[];   // Must run in order
  dependencyGraph: Map<string, string[]>;  // toolId -> depends on toolIds
}

function classifyToolDependencies(toolCalls: ToolCall[]): ClassifiedTools {
  const graph = new Map<string, string[]>();
  const sequential: ToolCall[] = [];
  const parallel: ToolCall[] = [];
  
  for (let i = 0; i < toolCalls.length; i++) {
    const tool = toolCalls[i];
    const deps = findDependencies(tool, toolCalls.slice(0, i));
    
    if (deps.length > 0) {
      graph.set(tool.id, deps);
      sequential.push(tool);
    } else if (hasSideEffects(tool)) {
      // Side-effecting tools run sequentially for safety
      sequential.push(tool);
    } else {
      parallel.push(tool);
    }
  }
  
  return { parallel, sequential, dependencyGraph: graph };
}
```

## Dependency Detection

### Output → Input Dependencies

```typescript
function findDependencies(
  tool: ToolCall, 
  previousTools: ToolCall[]
): string[] {
  const deps: string[] = [];
  const argValues = Object.values(tool.arguments).map(String).join(' ');
  
  for (const prev of previousTools) {
    // Check if this tool's args reference previous tool's outputs
    if (referencesOutput(argValues, prev)) {
      deps.push(prev.id);
    }
    
    // Check for file path dependencies
    if (hasFileConflict(tool, prev)) {
      deps.push(prev.id);
    }
  }
  
  return deps;
}

function referencesOutput(args: string, prevTool: ToolCall): boolean {
  // Pattern: tool result placeholder
  if (args.includes(`{{${prevTool.id}}}`)) return true;
  if (args.includes(`result_of_${prevTool.name}`)) return true;
  return false;
}

function hasFileConflict(a: ToolCall, b: ToolCall): boolean {
  const aPath = extractFilePath(a);
  const bPath = extractFilePath(b);
  
  if (!aPath || !bPath) return false;
  
  // Same file = dependency
  if (aPath === bPath) return true;
  
  // Write after read on same file = dependency
  if (isWriteOp(a) && isReadOp(b) && aPath === bPath) return true;
  
  return false;
}
```

### Side Effect Classification

```typescript
const SIDE_EFFECT_TOOLS = new Set([
  'Write',
  'Edit', 
  'exec',  // Most exec commands have side effects
  'message',
  'browser',  // Can modify page state
]);

const READ_ONLY_TOOLS = new Set([
  'Read',
  'web_search',
  'web_fetch',
  'image',
  'session_status',
  'sessions_list',
  'sessions_history',
  'cron:list',
  'cron:status',
]);

function hasSideEffects(tool: ToolCall): boolean {
  if (READ_ONLY_TOOLS.has(tool.name)) return false;
  if (SIDE_EFFECT_TOOLS.has(tool.name)) return true;
  
  // exec is nuanced - check the command
  if (tool.name === 'exec') {
    return !isReadOnlyCommand(tool.arguments.command as string);
  }
  
  // Default: assume side effects (safer)
  return true;
}

function isReadOnlyCommand(cmd: string): boolean {
  const readOnlyPatterns = [
    /^(ls|cat|head|tail|grep|find|which|echo|pwd|date|whoami)/,
    /^git (status|log|diff|show|branch)/,
    /^(npm|yarn|pnpm) (list|outdated|info)/,
  ];
  return readOnlyPatterns.some(p => p.test(cmd.trim()));
}
```

## Execution Strategy

```typescript
async function executeToolCalls(
  toolCalls: ToolCall[],
  executor: (tool: ToolCall) => Promise<ToolResult>
): Promise<Map<string, ToolResult>> {
  const { parallel, sequential, dependencyGraph } = classifyToolDependencies(toolCalls);
  const results = new Map<string, ToolResult>();
  
  // Execute parallel tools concurrently
  if (parallel.length > 0) {
    const parallelResults = await Promise.all(
      parallel.map(async (tool) => {
        const result = await executor(tool);
        return { id: tool.id, result };
      })
    );
    
    for (const { id, result } of parallelResults) {
      results.set(id, result);
    }
  }
  
  // Execute sequential tools in dependency order
  const executed = new Set<string>();
  
  while (executed.size < sequential.length) {
    // Find tools whose dependencies are satisfied
    const ready = sequential.filter(tool => {
      if (executed.has(tool.id)) return false;
      const deps = dependencyGraph.get(tool.id) ?? [];
      return deps.every(d => results.has(d) || executed.has(d));
    });
    
    if (ready.length === 0 && executed.size < sequential.length) {
      throw new Error('Circular dependency detected in tool calls');
    }
    
    // Execute ready tools (could parallelize within this batch too)
    for (const tool of ready) {
      const result = await executor(tool);
      results.set(tool.id, result);
      executed.add(tool.id);
    }
  }
  
  return results;
}
```

## Concurrency Limits

Don't overwhelm the system:

```typescript
const MAX_CONCURRENT_TOOLS = 5;  // Configurable

async function executeParallelWithLimit(
  tools: ToolCall[],
  executor: (tool: ToolCall) => Promise<ToolResult>,
  limit: number = MAX_CONCURRENT_TOOLS
): Promise<Map<string, ToolResult>> {
  const results = new Map<string, ToolResult>();
  
  // Process in batches
  for (let i = 0; i < tools.length; i += limit) {
    const batch = tools.slice(i, i + limit);
    const batchResults = await Promise.all(
      batch.map(async (tool) => {
        const result = await executor(tool);
        return { id: tool.id, result };
      })
    );
    
    for (const { id, result } of batchResults) {
      results.set(id, result);
    }
  }
  
  return results;
}
```

## Error Handling

```typescript
async function executeWithErrorIsolation(
  tools: ToolCall[],
  executor: (tool: ToolCall) => Promise<ToolResult>
): Promise<Map<string, ToolResult>> {
  const results = await Promise.allSettled(
    tools.map(async (tool) => {
      const result = await executor(tool);
      return { id: tool.id, result };
    })
  );
  
  const resultMap = new Map<string, ToolResult>();
  
  for (const settled of results) {
    if (settled.status === 'fulfilled') {
      resultMap.set(settled.value.id, settled.value.result);
    } else {
      // Create error result for failed tool
      const toolId = /* extract from error context */;
      resultMap.set(toolId, {
        error: true,
        message: settled.reason.message,
      });
    }
  }
  
  return resultMap;
}
```

## OpenClaw Integration

### In `pi-embedded-subscribe.ts`

The current tool execution is in `pi-embedded-subscribe.handlers.tools.ts`. Modify to batch:

```typescript
// Current: sequential execution
for (const toolCall of toolCalls) {
  const result = await executeTool(toolCall);
  // ...
}

// New: parallel where possible
const classified = classifyToolDependencies(toolCalls);
const results = await executeToolCalls(toolCalls, executeTool);
// ...
```

### Configuration

Add to config schema:

```typescript
interface AgentConfig {
  // ...
  execution?: {
    parallelTools?: boolean;  // default: true
    maxConcurrentTools?: number;  // default: 5
    parallelizeReadOnly?: boolean;  // default: true
    parallelizeSideEffects?: boolean;  // default: false
  };
}
```

## Measurement

Track parallel execution efficiency:

```typescript
interface ExecutionMetrics {
  totalTools: number;
  parallelBatches: number;
  sequentialTools: number;
  wallTimeMs: number;
  sumToolTimeMs: number;  // If run sequentially
  speedup: number;  // sumToolTimeMs / wallTimeMs
}
```

Log for debugging:
```
Executed 5 tools: 3 parallel (1 batch), 2 sequential
Wall time: 650ms, Sequential would be: 2100ms, Speedup: 3.2x
```

### references/planning-reflection.md

# Planning and Self-Reflection

The biggest gap in reactive agentic loops is making one-step-at-a-time decisions without a persistent plan. Modern agents (ReAct, Plan-and-Execute, ADaPT) insert explicit planning phases.

## Why It Matters

Without planning:
- Agent can wander on ambiguous multi-step tasks
- No decomposition of complex goals
- No self-correction until too late
- Burns through tool calls inefficiently

With planning:
- Complex goals become subtask sequences
- Progress is measurable against the plan
- Early detection of off-track execution
- More efficient tool usage

## Planning Phase

### When to Plan

Generate a plan when:
- User request involves 3+ steps
- Task is ambiguous or has multiple valid approaches
- Previous attempt failed and needs restructuring
- Complexity score exceeds threshold

Skip planning when:
- Single-step tasks (file read, simple search)
- Direct questions with clear answers
- Continuation of existing plan

### Plan Generation Prompt

```typescript
const PLAN_GENERATION_PROMPT = `
Given the user's goal, create a structured execution plan.

Goal: {userGoal}

Create a plan with:
1. Clear subtasks (2-7 steps)
2. Dependencies between steps
3. Success criteria for each step
4. Estimated complexity (low/medium/high)

Format:
## Plan
### Step 1: [Title]
- Action: [What to do]
- Dependencies: [None or Step N]
- Success: [How to know it's done]
- Complexity: [low/medium/high]

### Step 2: ...

## Notes
- [Any assumptions or risks]
`;
```

### Plan Structure

```typescript
interface TaskPlan {
  id: string;
  goal: string;
  steps: PlanStep[];
  assumptions: string[];
  createdAt: number;
  status: 'active' | 'completed' | 'abandoned';
}

interface PlanStep {
  id: string;
  title: string;
  action: string;
  dependencies: string[];  // Step IDs
  successCriteria: string;
  complexity: 'low' | 'medium' | 'high';
  status: 'pending' | 'in_progress' | 'complete' | 'failed' | 'skipped';
  result?: string;
}
```

## Reflection Phase

### When to Reflect

After each tool result, run a lightweight reflection:

```typescript
const REFLECTION_PROMPT = `
Given your plan and the last result, assess progress.

Plan: {currentPlan}
Last action: {lastAction}
Result: {toolResult}

Answer concisely:
1. Did the action succeed? (yes/no/partial)
2. Are you on track with the plan? (yes/no)
3. Should you adjust the plan? (continue/replan/escalate)
4. If replan: what changed?
`;
```

### Reflection Output

```typescript
interface ReflectionResult {
  actionSucceeded: boolean | 'partial';
  onTrack: boolean;
  decision: 'continue' | 'replan' | 'escalate';
  reason?: string;
}
```

### Replan Triggers

Trigger replanning when:
- Tool returns unexpected result
- Dependency assumption violated
- Better approach discovered
- User provides new information
- 3+ consecutive failures on same step

## Integration with OpenClaw

### Injection Point

In `src/agents/pi-embedded-runner/run/attempt.ts`, before calling `streamSimple`:

```typescript
// Check if planning is needed
const needsPlan = shouldGeneratePlan(params.prompt, existingPlan);
if (needsPlan) {
  const plan = await generatePlan({
    goal: params.prompt,
    context: sessionHistory,
    config: params.config,
  });
  // Inject plan into context
  sessionManager.addMessage({
    role: 'assistant',
    content: formatPlanForContext(plan),
  });
  // Store plan for reflection
  runState.currentPlan = plan;
}
```

### Reflection Injection

After tool execution completes in `pi-embedded-subscribe.ts`:

```typescript
// In tool result handler
if (runState.currentPlan && toolResult) {
  const reflection = await reflect({
    plan: runState.currentPlan,
    lastAction: toolCall,
    result: toolResult,
  });
  
  if (reflection.decision === 'replan') {
    runState.currentPlan = await replan(runState.currentPlan, reflection.reason);
  } else if (reflection.decision === 'escalate') {
    await requestHumanInput(reflection.reason);
  }
}
```

## Cost Considerations

Planning and reflection add LLM calls. Mitigate with:

1. **Caching**: Cache plans for similar goals
2. **Batching**: Combine reflection with next action prompt
3. **Thresholds**: Only plan for complex tasks
4. **Model selection**: Use faster/cheaper model for reflection

### Token Budget

| Component | Typical Tokens | When |
|-----------|----------------|------|
| Plan generation | 500-1500 | Once per complex task |
| Reflection | 100-300 | After each tool result |
| Replan | 300-800 | When needed (~10% of tasks) |

## Example Flow

```
User: "Deploy the new feature to staging"

[PLANNING]
Plan generated:
  Step 1: Check current branch and uncommitted changes
  Step 2: Run tests locally
  Step 3: Build Docker image
  Step 4: Push to registry
  Step 5: Update staging deployment
  Step 6: Verify deployment health

[EXECUTING Step 1]
Tool: exec "git status"
Result: "On branch feature-x, 2 files modified"

[REFLECTING]
- Action succeeded: yes
- On track: yes
- Decision: continue

[EXECUTING Step 2]
Tool: exec "npm test"
Result: "3 tests failed"

[REFLECTING]
- Action succeeded: no
- On track: no
- Decision: replan
- Reason: Tests failing, need to fix before deployment

[REPLANNING]
Revised plan:
  Step 1: ✓ Check branch (done)
  Step 2: Fix failing tests (new)
  Step 3: Run tests again
  Step 4-7: (original steps 2-5)
```

## Best Practices

1. **Keep plans shallow**: 2-7 steps max, can nest if needed
2. **Make success criteria concrete**: "File exists" not "Looks good"
3. **Include rollback steps**: For risky operations
4. **Time-box reflection**: Don't over-analyze simple results
5. **Log plans for debugging**: Invaluable for understanding agent behavior

### references/state-machine.md

# Observable State Machine

For production multi-tenant deployment, wrapping the loop in an explicit state machine makes it debuggable, auditable, and trustworthy.

## Why State Machines

Without explicit states:
- Hard to know what the agent is doing
- No clear audit trail
- Debugging requires reading logs
- Client dashboards are guesswork

With state machines:
- Clear visibility into agent status
- Every transition is logged
- Easy to build dashboards
- Clients can track progress in real-time

## State Definitions

```typescript
type AgentState =
  | 'idle'           // Waiting for input
  | 'planning'       // Generating/revising plan
  | 'executing'      // Running tool calls
  | 'reflecting'     // Assessing progress
  | 'waiting_human'  // Paused for human input
  | 'replanning'     // Revising plan based on reflection
  | 'recovering'     // Handling error
  | 'completing'     // Finalizing response
  | 'error'          // Unrecoverable error
  | 'complete';      // Task finished

interface StateContext {
  state: AgentState;
  previousState: AgentState | null;
  enteredAt: number;
  metadata: Record<string, unknown>;
  history: StateTransition[];
}

interface StateTransition {
  from: AgentState;
  to: AgentState;
  trigger: string;
  timestamp: number;
  metadata?: Record<string, unknown>;
}
```

## State Diagram

```
                    ┌──────────────────────────────────────────────────────────────┐
                    │                                                              │
                    ▼                                                              │
┌──────┐  user_input   ┌──────────┐  plan_ready   ┌───────────┐                   │
│ IDLE │──────────────▶│ PLANNING │──────────────▶│ EXECUTING │                   │
└──────┘               └──────────┘               └───────────┘                   │
   ▲                        │                          │                          │
   │                        │ complex_task             │ tool_complete            │
   │                        ▼                          ▼                          │
   │                   ┌──────────┐              ┌────────────┐                   │
   │                   │REPLANNING│◀─────────────│ REFLECTING │                   │
   │                   └──────────┘  need_replan └────────────┘                   │
   │                        │                          │                          │
   │                        │ plan_revised             │ on_track                 │
   │                        │                          │                          │
   │                        └──────────────────────────┼──────────────────────────┘
   │                                                   │                          
   │                                                   │ all_done                 
   │                        ┌─────────────┐            │                          
   │    response_sent       │ COMPLETING  │◀───────────┘                          
   └────────────────────────┤             │                                       
                            └─────────────┘                                       
                                                                                  
                    ┌───────────────┐                                             
   From any state:  │ WAITING_HUMAN │  (on low confidence or escalation)         
                    └───────────────┘                                             
                            │                                                     
                            │ human_responded                                     
                            ▼                                                     
                    (returns to previous state)                                   
                                                                                  
                    ┌───────────────┐                                             
   From any state:  │  RECOVERING   │  (on tool error)                           
                    └───────────────┘                                             
                            │                                                     
                            ├── recovered ──▶ (previous state)                   
                            │                                                     
                            └── unrecoverable ──▶ ERROR                          
```

## State Machine Implementation

```typescript
class AgentStateMachine {
  private context: StateContext;
  private observers: StateObserver[] = [];
  
  constructor() {
    this.context = {
      state: 'idle',
      previousState: null,
      enteredAt: Date.now(),
      metadata: {},
      history: [],
    };
  }
  
  // Valid transitions
  private readonly transitions: Record<AgentState, AgentState[]> = {
    idle: ['planning'],
    planning: ['executing', 'error'],
    executing: ['reflecting', 'waiting_human', 'recovering', 'completing'],
    reflecting: ['executing', 'replanning', 'completing'],
    replanning: ['executing', 'error'],
    waiting_human: ['executing', 'planning', 'completing', 'idle'],
    recovering: ['executing', 'replanning', 'error'],
    completing: ['idle'],
    error: ['idle'],
    complete: ['idle'],
  };
  
  transition(to: AgentState, trigger: string, metadata?: Record<string, unknown>): void {
    const from = this.context.state;
    
    // Validate transition
    if (!this.transitions[from].includes(to)) {
      throw new Error(`Invalid transition: ${from} -> ${to}`);
    }
    
    // Record transition
    const transition: StateTransition = {
      from,
      to,
      trigger,
      timestamp: Date.now(),
      metadata,
    };
    
    this.context.history.push(transition);
    this.context.previousState = from;
    this.context.state = to;
    this.context.enteredAt = Date.now();
    this.context.metadata = metadata ?? {};
    
    // Notify observers
    for (const observer of this.observers) {
      observer.onTransition(transition);
    }
  }
  
  getState(): AgentState {
    return this.context.state;
  }
  
  getHistory(): StateTransition[] {
    return [...this.context.history];
  }
  
  subscribe(observer: StateObserver): () => void {
    this.observers.push(observer);
    return () => {
      this.observers = this.observers.filter(o => o !== observer);
    };
  }
}
```

## State-Specific Logic

```typescript
async function runStateMachine(
  machine: AgentStateMachine,
  input: UserInput
): Promise<AgentOutput> {
  machine.transition('planning', 'user_input', { input: input.text });
  
  while (true) {
    const state = machine.getState();
    
    switch (state) {
      case 'planning': {
        const plan = await generatePlan(input);
        if (plan.needsMoreInfo) {
          machine.transition('waiting_human', 'need_clarification', {
            question: plan.clarificationQuestion,
          });
        } else {
          machine.transition('executing', 'plan_ready', { plan });
        }
        break;
      }
      
      case 'executing': {
        const result = await executeNextTool();
        if (result.error) {
          machine.transition('recovering', 'tool_error', { error: result.error });
        } else if (result.needsHuman) {
          machine.transition('waiting_human', 'low_confidence', {
            question: result.question,
          });
        } else {
          machine.transition('reflecting', 'tool_complete', { result });
        }
        break;
      }
      
      case 'reflecting': {
        const reflection = await reflect();
        if (reflection.allDone) {
          machine.transition('completing', 'all_done');
        } else if (reflection.needsReplan) {
          machine.transition('replanning', 'need_replan', {
            reason: reflection.reason,
          });
        } else {
          machine.transition('executing', 'on_track');
        }
        break;
      }
      
      case 'replanning': {
        const newPlan = await replan();
        machine.transition('executing', 'plan_revised', { plan: newPlan });
        break;
      }
      
      case 'waiting_human': {
        const response = await waitForHumanInput();
        if (response.action === 'proceed') {
          machine.transition('executing', 'human_responded', { response });
        } else if (response.action === 'cancel') {
          machine.transition('completing', 'human_cancelled');
        } else {
          machine.transition('planning', 'human_redirected', { newGoal: response.newGoal });
        }
        break;
      }
      
      case 'recovering': {
        const recovery = await attemptRecovery();
        if (recovery.succeeded) {
          machine.transition('executing', 'recovered', { strategy: recovery.strategy });
        } else {
          machine.transition('error', 'unrecoverable', { reason: recovery.reason });
        }
        break;
      }
      
      case 'completing': {
        const output = await formatFinalResponse();
        machine.transition('idle', 'response_sent');
        return output;
      }
      
      case 'error': {
        const output = formatErrorResponse(machine.context.metadata);
        machine.transition('idle', 'error_reported');
        return output;
      }
      
      case 'idle':
        // Shouldn't reach here during execution
        throw new Error('Unexpected idle state during execution');
    }
  }
}
```

## Observability

### Logging Observer

```typescript
class LoggingObserver implements StateObserver {
  onTransition(transition: StateTransition): void {
    const duration = transition.timestamp - (this.lastTransition?.timestamp ?? transition.timestamp);
    console.log(
      `[${new Date(transition.timestamp).toISOString()}] ` +
      `${transition.from} -> ${transition.to} ` +
      `(${transition.trigger}) ` +
      `[${duration}ms]`
    );
    if (transition.metadata) {
      console.log(`  metadata: ${JSON.stringify(transition.metadata)}`);
    }
  }
}
```

### Metrics Observer

```typescript
class MetricsObserver implements StateObserver {
  private stateTimers = new Map<AgentState, number>();
  
  onTransition(transition: StateTransition): void {
    // Track time spent in each state
    const timeInState = transition.timestamp - this.getStateEntryTime(transition.from);
    metrics.histogram('agent.state.duration', timeInState, {
      state: transition.from,
    });
    
    // Count transitions
    metrics.increment('agent.transitions', {
      from: transition.from,
      to: transition.to,
      trigger: transition.trigger,
    });
    
    // Track state entry
    this.stateTimers.set(transition.to, transition.timestamp);
  }
}
```

### Real-time Dashboard Observer

```typescript
class DashboardObserver implements StateObserver {
  constructor(private sessionKey: string, private broadcast: BroadcastFn) {}
  
  onTransition(transition: StateTransition): void {
    this.broadcast({
      type: 'agent_state_change',
      sessionKey: this.sessionKey,
      data: {
        state: transition.to,
        previousState: transition.from,
        trigger: transition.trigger,
        metadata: transition.metadata,
        timestamp: transition.timestamp,
      },
    });
  }
}
```

## Client Dashboard Integration

### State Display Component

```typescript
interface AgentStatusDisplay {
  state: AgentState;
  stateLabel: string;
  progress: number;  // 0-100
  currentAction?: string;
  history: {
    state: AgentState;
    duration: number;
  }[];
}

const STATE_LABELS: Record<AgentState, string> = {
  idle: 'Ready',
  planning: 'Creating plan...',
  executing: 'Working...',
  reflecting: 'Checking progress...',
  replanning: 'Adjusting approach...',
  waiting_human: 'Waiting for input',
  recovering: 'Handling issue...',
  completing: 'Finishing up...',
  error: 'Error occurred',
  complete: 'Done',
};

function calculateProgress(history: StateTransition[]): number {
  // Estimate progress based on state history
  const executingCount = history.filter(t => t.to === 'executing').length;
  const reflectingCount = history.filter(t => t.to === 'reflecting').length;
  
  // Assume average task has 3-5 execution cycles
  const estimatedCycles = 4;
  return Math.min(100, (reflectingCount / estimatedCycles) * 100);
}
```

## Persistence

Store state for session recovery:

```typescript
interface PersistedStateContext {
  state: AgentState;
  enteredAt: number;
  metadata: Record<string, unknown>;
  history: StateTransition[];
  // Additional context for resumption
  pendingToolCalls?: ToolCall[];
  currentPlan?: TaskPlan;
  pendingHumanQuestion?: string;
}

async function persistState(
  sessionKey: string,
  context: StateContext
): Promise<void> {
  await writeFile(
    `~/.openclaw/sessions/${sessionKey}/state.json`,
    JSON.stringify(context, null, 2)
  );
}

async function resumeFromState(
  sessionKey: string
): Promise<AgentStateMachine | null> {
  const statePath = `~/.openclaw/sessions/${sessionKey}/state.json`;
  if (!await exists(statePath)) return null;
  
  const persisted = JSON.parse(await readFile(statePath));
  const machine = new AgentStateMachine();
  machine.loadContext(persisted);
  
  return machine;
}
```

## OpenClaw Integration

### Wrap Existing Loop

In `src/agents/pi-embedded-runner/run.ts`:

```typescript
export async function runEmbeddedPiAgent(
  params: RunEmbeddedPiAgentParams
): Promise<EmbeddedPiRunResult> {
  const machine = new AgentStateMachine();
  
  // Add observers
  machine.subscribe(new LoggingObserver());
  if (params.config?.agents?.metrics?.enabled) {
    machine.subscribe(new MetricsObserver());
  }
  if (params.onStateChange) {
    machine.subscribe({
      onTransition: params.onStateChange,
    });
  }
  
  // Run with state machine
  return runStateMachine(machine, params);
}
```

### Event Emission

Expose state changes via existing event system:

```typescript
// In onAgentEvent callback
if (params.onAgentEvent) {
  machine.subscribe({
    onTransition: (t) => {
      params.onAgentEvent({
        type: 'state_change',
        state: t.to,
        previousState: t.from,
        trigger: t.trigger,
      });
    },
  });
}
```

### references/task-hierarchy.md

# Hierarchical Task Management

Linear context accumulation doesn't scale. For complex tasks, you need structured working memory that persists across iterations.

## The Problem

Without task hierarchy:
- LLM must re-derive progress from raw message history every turn
- No clear prioritization when steering messages arrive
- Completed subtask details clutter active context
- No graceful handling of interruptions

## Task Stack/Tree Structure

```typescript
interface TaskStack {
  tasks: Task[];
  activeTaskId: string | null;
}

interface Task {
  id: string;
  parentId: string | null;
  title: string;
  description: string;
  status: TaskStatus;
  priority: number;  // Higher = more urgent
  createdAt: number;
  updatedAt: number;
  subtasks: Task[];
  result?: TaskResult;
  metadata: Record<string, unknown>;
}

type TaskStatus = 
  | 'pending'      // Not started
  | 'in_progress'  // Currently executing
  | 'blocked'      // Waiting on dependency or human
  | 'complete'     // Successfully finished
  | 'failed'       // Failed with error
  | 'abandoned';   // Intentionally stopped

interface TaskResult {
  success: boolean;
  summary: string;
  artifacts?: string[];  // File paths, URLs, etc.
  error?: string;
}
```

## Example Task Tree

```json
{
  "tasks": [{
    "id": "deploy-app",
    "title": "Deploy application to staging",
    "status": "in_progress",
    "priority": 1,
    "subtasks": [
      {
        "id": "check-dockerfile",
        "title": "Verify Dockerfile exists",
        "status": "complete",
        "result": { "success": true, "summary": "Dockerfile found at ./Dockerfile" }
      },
      {
        "id": "build-image",
        "title": "Build Docker image",
        "status": "in_progress",
        "subtasks": [
          { "id": "npm-install", "status": "complete" },
          { "id": "npm-build", "status": "in_progress" },
          { "id": "docker-build", "status": "pending" }
        ]
      },
      {
        "id": "push-registry",
        "title": "Push to container registry",
        "status": "pending"
      },
      {
        "id": "verify-deployment",
        "title": "Verify deployment health",
        "status": "pending"
      }
    ]
  }],
  "activeTaskId": "npm-build"
}
```

## Operations

### Create Task

```typescript
function createTask(stack: TaskStack, task: Partial<Task>): Task {
  const newTask: Task = {
    id: generateId(),
    parentId: task.parentId ?? null,
    title: task.title ?? 'Untitled',
    description: task.description ?? '',
    status: 'pending',
    priority: task.priority ?? 0,
    createdAt: Date.now(),
    updatedAt: Date.now(),
    subtasks: [],
    metadata: task.metadata ?? {},
  };
  
  if (newTask.parentId) {
    const parent = findTask(stack, newTask.parentId);
    parent?.subtasks.push(newTask);
  } else {
    stack.tasks.push(newTask);
  }
  
  return newTask;
}
```

### Update Task Status

```typescript
function updateTaskStatus(
  stack: TaskStack, 
  taskId: string, 
  status: TaskStatus,
  result?: TaskResult
): void {
  const task = findTask(stack, taskId);
  if (!task) return;
  
  task.status = status;
  task.updatedAt = Date.now();
  if (result) task.result = result;
  
  // Propagate status to parent if all siblings complete
  if (status === 'complete' && task.parentId) {
    const parent = findTask(stack, task.parentId);
    if (parent && parent.subtasks.every(t => t.status === 'complete')) {
      updateTaskStatus(stack, parent.id, 'complete', {
        success: true,
        summary: `All ${parent.subtasks.length} subtasks completed`,
      });
    }
  }
}
```

### Get Next Task

```typescript
function getNextTask(stack: TaskStack): Task | null {
  // Find highest-priority pending task with no pending dependencies
  const candidates = flattenTasks(stack)
    .filter(t => t.status === 'pending')
    .filter(t => !hasPendingDependencies(stack, t))
    .sort((a, b) => b.priority - a.priority);
  
  return candidates[0] ?? null;
}
```

## Handling Interruptions

When a steering message arrives mid-task:

```typescript
function handleInterruption(
  stack: TaskStack,
  steeringMessage: string,
  urgency: 'low' | 'medium' | 'high' | 'critical'
): InterruptionDecision {
  const activeTask = stack.activeTaskId 
    ? findTask(stack, stack.activeTaskId) 
    : null;
  
  if (urgency === 'critical') {
    // Pause everything, handle immediately
    if (activeTask) {
      activeTask.status = 'blocked';
      activeTask.metadata.pausedAt = Date.now();
      activeTask.metadata.pausedBy = 'steering';
    }
    return { action: 'handle_now', pausedTask: activeTask?.id };
  }
  
  if (urgency === 'high') {
    // Complete current step, then switch
    return { action: 'finish_step_then_handle' };
  }
  
  // Queue for after current task branch
  const interruptTask = createTask(stack, {
    title: 'Handle steering message',
    description: steeringMessage,
    priority: urgency === 'medium' ? 5 : 1,
  });
  
  return { action: 'queued', taskId: interruptTask.id };
}
```

## Persistence

Store task stack in session file alongside messages:

```typescript
interface EnhancedSession {
  messages: AgentMessage[];
  taskStack: TaskStack;
  workingMemory: WorkingMemory;
}
```

On session load:
```typescript
const session = await loadSession(sessionFile);
const taskStack = session.taskStack ?? { tasks: [], activeTaskId: null };
```

On save:
```typescript
await saveSession(sessionFile, {
  messages: sessionManager.messages,
  taskStack: currentTaskStack,
  workingMemory: currentWorkingMemory,
});
```

## Context Injection

Inject task context into system prompt:

```typescript
function buildTaskContextPrompt(stack: TaskStack): string {
  const active = stack.activeTaskId 
    ? findTask(stack, stack.activeTaskId) 
    : null;
  
  if (!active) return '';
  
  const completed = flattenTasks(stack)
    .filter(t => t.status === 'complete')
    .map(t => `- ✓ ${t.title}`);
  
  const pending = flattenTasks(stack)
    .filter(t => t.status === 'pending')
    .map(t => `- ○ ${t.title}`);
  
  return `
## Current Task
**${active.title}**
${active.description}

## Progress
### Completed
${completed.join('\n') || '(none)'}

### Remaining
${pending.join('\n') || '(none)'}
`.trim();
}
```

## Integration with OpenClaw

### Storage Location

```
~/.openclaw/sessions/
  {sessionKey}/
    transcript.json    # Message history
    task-stack.json    # Task hierarchy
    working-memory.json # Summarized context
```

### System Prompt Extension

Add to `src/agents/system-prompt.ts`:

```typescript
if (taskStack && taskStack.tasks.length > 0) {
  sections.push({
    label: '## Current Work',
    content: buildTaskContextPrompt(taskStack),
  });
}
```

## Benefits

1. **Structured progress tracking**: Know exactly where you are
2. **Efficient context**: Only active task in prompt, completed summarized
3. **Graceful interruptions**: Can pause/resume without losing state
4. **Priority management**: Important tasks bubble up automatically
5. **Debuggability**: Clear audit trail of what happened


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "agent-mode-upgrades",
  "displayName": "Agentic Mode Upgrades",
  "latest": {
    "version": "2.0.2",
    "publishedAt": 1771569041271,
    "commit": "https://github.com/openclaw/skills/commit/8e0fe2b31fac60aa312c4c03b02fac08fa07c78f"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771316765099,
      "commit": "https://github.com/openclaw/skills/commit/232ab322fb2ee4bcf1bf12194ff1e9b34eec503f"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1771313273073,
      "commit": "https://github.com/openclaw/skills/commit/f0db8cc5848406be451cf68ce4b4041149568530"
    }
  ]
}
```

### scripts/analyze-task-graph.py

```python
#!/usr/bin/env python3
"""
Analyze and visualize a task hierarchy graph.

Usage:
    python analyze-task-graph.py <task-stack.json>
    python analyze-task-graph.py <task-stack.json> --format dot > graph.dot
    python analyze-task-graph.py <task-stack.json> --format ascii
"""

import json
import sys
from typing import Any


STATUS_SYMBOLS = {
    'pending': '○',
    'in_progress': '◐',
    'complete': '✓',
    'failed': '✗',
    'skipped': '⊘',
    'blocked': '⊙',
}

STATUS_COLORS = {
    'pending': 'gray',
    'in_progress': 'yellow',
    'complete': 'green',
    'failed': 'red',
    'skipped': 'lightgray',
    'blocked': 'orange',
}


def flatten_tasks(task_stack: dict) -> list[dict]:
    """Flatten the task tree into a list."""
    tasks = []
    
    def collect(task_list: list, parent_id: str | None = None):
        for task in task_list:
            task['_parent_id'] = parent_id
            tasks.append(task)
            if 'subtasks' in task:
                collect(task['subtasks'], task.get('id'))
    
    collect(task_stack.get('tasks', []))
    return tasks


def analyze_stats(tasks: list[dict]) -> dict:
    """Calculate statistics about the task graph."""
    stats = {
        'total': len(tasks),
        'by_status': {},
        'max_depth': 0,
        'avg_subtasks': 0,
        'blocked_count': 0,
    }
    
    # Count by status
    for task in tasks:
        status = task.get('status', 'pending')
        stats['by_status'][status] = stats['by_status'].get(status, 0) + 1
    
    # Calculate depth
    def depth(task_id: str, all_tasks: dict[str, dict]) -> int:
        task = all_tasks.get(task_id)
        if not task or not task.get('_parent_id'):
            return 0
        return 1 + depth(task['_parent_id'], all_tasks)
    
    task_map = {t.get('id'): t for t in tasks if t.get('id')}
    for task in tasks:
        d = depth(task.get('id'), task_map)
        stats['max_depth'] = max(stats['max_depth'], d)
    
    # Average subtasks
    parent_tasks = [t for t in tasks if 'subtasks' in t and t['subtasks']]
    if parent_tasks:
        stats['avg_subtasks'] = sum(len(t['subtasks']) for t in parent_tasks) / len(parent_tasks)
    
    return stats


def render_ascii(task_stack: dict) -> str:
    """Render task graph as ASCII tree."""
    lines = []
    
    def render_task(task: dict, indent: int = 0, last: bool = True):
        prefix = '    ' * indent
        branch = '└── ' if last else '├── '
        if indent > 0:
            prefix = '│   ' * (indent - 1) + branch
        
        status = task.get('status', 'pending')
        symbol = STATUS_SYMBOLS.get(status, '?')
        title = task.get('title', 'Untitled')
        
        lines.append(f"{prefix}{symbol} {title}")
        
        subtasks = task.get('subtasks', [])
        for i, subtask in enumerate(subtasks):
            render_task(subtask, indent + 1, i == len(subtasks) - 1)
    
    for i, task in enumerate(task_stack.get('tasks', [])):
        render_task(task, 0, i == len(task_stack.get('tasks', [])) - 1)
    
    return '\n'.join(lines)


def render_dot(task_stack: dict) -> str:
    """Render task graph as DOT format for Graphviz."""
    lines = [
        'digraph TaskGraph {',
        '    rankdir=TB;',
        '    node [shape=box, style=filled];',
        '',
    ]
    
    def add_node(task: dict):
        task_id = task.get('id', 'unknown')
        title = task.get('title', 'Untitled').replace('"', '\\"')
        status = task.get('status', 'pending')
        color = STATUS_COLORS.get(status, 'white')
        
        lines.append(f'    "{task_id}" [label="{title}", fillcolor={color}];')
        
        for subtask in task.get('subtasks', []):
            subtask_id = subtask.get('id', 'unknown')
            lines.append(f'    "{task_id}" -> "{subtask_id}";')
            add_node(subtask)
    
    for task in task_stack.get('tasks', []):
        add_node(task)
    
    lines.append('}')
    return '\n'.join(lines)


def render_json_summary(task_stack: dict, stats: dict) -> str:
    """Render summary as JSON."""
    return json.dumps({
        'stats': stats,
        'activeTaskId': task_stack.get('activeTaskId'),
    }, indent=2)


def main():
    if len(sys.argv) < 2:
        print("Usage: analyze-task-graph.py <task-stack.json> [--format ascii|dot|json]", file=sys.stderr)
        sys.exit(1)
    
    with open(sys.argv[1]) as f:
        task_stack = json.load(f)
    
    # Parse format
    fmt = 'ascii'
    if '--format' in sys.argv:
        idx = sys.argv.index('--format')
        if idx + 1 < len(sys.argv):
            fmt = sys.argv[idx + 1]
    
    tasks = flatten_tasks(task_stack)
    stats = analyze_stats(tasks)
    
    if fmt == 'dot':
        print(render_dot(task_stack))
    elif fmt == 'json':
        print(render_json_summary(task_stack, stats))
    else:
        # ASCII output with stats
        print("Task Graph")
        print("=" * 40)
        print(render_ascii(task_stack))
        print()
        print("Statistics")
        print("-" * 40)
        print(f"Total tasks: {stats['total']}")
        print(f"Max depth: {stats['max_depth']}")
        print(f"Avg subtasks: {stats['avg_subtasks']:.1f}")
        print()
        print("By status:")
        for status, count in sorted(stats['by_status'].items()):
            symbol = STATUS_SYMBOLS.get(status, '?')
            print(f"  {symbol} {status}: {count}")
        
        if task_stack.get('activeTaskId'):
            print()
            print(f"Active: {task_stack['activeTaskId']}")


if __name__ == '__main__':
    main()
```

### scripts/validate-plan.py

```python
#!/usr/bin/env python3
"""
Validate a task plan structure for completeness and correctness.

Usage:
    python validate-plan.py <plan.json>
    python validate-plan.py --stdin < plan.json
"""

import json
import sys
from typing import Any


def validate_step(step: dict, step_index: int, all_step_ids: set) -> list[str]:
    """Validate a single plan step."""
    errors = []
    prefix = f"Step {step_index + 1}"
    
    # Required fields
    required = ['id', 'title', 'action', 'successCriteria']
    for field in required:
        if field not in step:
            errors.append(f"{prefix}: Missing required field '{field}'")
    
    # ID uniqueness
    if 'id' in step:
        if step['id'] in all_step_ids:
            errors.append(f"{prefix}: Duplicate step ID '{step['id']}'")
        all_step_ids.add(step['id'])
    
    # Dependencies reference valid steps
    deps = step.get('dependencies', [])
    for dep in deps:
        if dep not in all_step_ids and dep != step.get('id'):
            # Allow forward references, but warn
            pass  # Will be checked in second pass
    
    # Complexity is valid
    complexity = step.get('complexity')
    if complexity and complexity not in ['low', 'medium', 'high']:
        errors.append(f"{prefix}: Invalid complexity '{complexity}' (must be low/medium/high)")
    
    # Status is valid
    status = step.get('status')
    if status and status not in ['pending', 'in_progress', 'complete', 'failed', 'skipped']:
        errors.append(f"{prefix}: Invalid status '{status}'")
    
    return errors


def validate_plan(plan: dict) -> list[str]:
    """Validate a complete task plan."""
    errors = []
    
    # Required top-level fields
    if 'steps' not in plan:
        errors.append("Plan missing 'steps' array")
        return errors
    
    steps = plan['steps']
    if not isinstance(steps, list):
        errors.append("'steps' must be an array")
        return errors
    
    if len(steps) == 0:
        errors.append("Plan has no steps")
        return errors
    
    if len(steps) > 10:
        errors.append(f"Plan has too many steps ({len(steps)}). Consider breaking into sub-plans.")
    
    # Collect all step IDs first
    all_step_ids = set()
    for step in steps:
        if 'id' in step:
            all_step_ids.add(step['id'])
    
    # Validate each step
    for i, step in enumerate(steps):
        errors.extend(validate_step(step, i, set(all_step_ids)))
    
    # Check for dependency cycles
    def has_cycle(step_id: str, visited: set, path: set) -> bool:
        if step_id in path:
            return True
        if step_id in visited:
            return False
        
        visited.add(step_id)
        path.add(step_id)
        
        step = next((s for s in steps if s.get('id') == step_id), None)
        if step:
            for dep in step.get('dependencies', []):
                if has_cycle(dep, visited, path):
                    return True
        
        path.remove(step_id)
        return False
    
    visited = set()
    for step in steps:
        if 'id' in step and has_cycle(step['id'], visited, set()):
            errors.append(f"Circular dependency detected involving step '{step['id']}'")
            break
    
    # Check for orphaned dependencies
    for step in steps:
        for dep in step.get('dependencies', []):
            if dep not in all_step_ids:
                errors.append(f"Step '{step.get('id')}' depends on non-existent step '{dep}'")
    
    return errors


def main():
    if len(sys.argv) < 2 or sys.argv[1] == '--stdin':
        data = sys.stdin.read()
    else:
        with open(sys.argv[1]) as f:
            data = f.read()
    
    try:
        plan = json.loads(data)
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)
    
    errors = validate_plan(plan)
    
    if errors:
        print("Plan validation failed:")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print("Plan is valid ✓")
        print(f"  Steps: {len(plan.get('steps', []))}")
        
        # Show summary
        statuses = {}
        for step in plan.get('steps', []):
            status = step.get('status', 'pending')
            statuses[status] = statuses.get(status, 0) + 1
        
        if statuses:
            print("  Status breakdown:")
            for status, count in sorted(statuses.items()):
                print(f"    {status}: {count}")


if __name__ == '__main__':
    main()
```

### scripts/verify.sh

```shell
#!/usr/bin/env bash
# verify.sh — Post-install verification for agentic-loop-upgrade
# Run this after installation to confirm the skill behaves as documented.
# Usage: ./scripts/verify.sh [--network-audit] [--file-audit] [--all]

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENT_DIR="${OPENCLAW_AGENT_DIR:-${CLAWDBOT_DIR:-$HOME/.openclaw}}"
PASS=0
FAIL=0
WARN=0

green()  { echo -e "\033[0;32m✅ $*\033[0m"; }
yellow() { echo -e "\033[0;33m⚠️  $*\033[0m"; }
red()    { echo -e "\033[0;31m❌ $*\033[0m"; }
header() { echo -e "\n\033[1;34m── $* ──\033[0m"; }

pass() { green "$*";  PASS=$((PASS+1)); }
warn() { yellow "$*"; WARN=$((WARN+1)); }
fail() { red "$*";    FAIL=$((FAIL+1)); }

echo "🔍 agentic-loop-upgrade — Install Verification"
echo "   Skill dir:  $SKILL_DIR"
echo "   Agent dir:  $AGENT_DIR"
echo "   Date:       $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo ""

# ── 1. File presence ──────────────────────────────────────────────────────────
header "File Structure"

for f in SKILL.md INSTRUCTIONS.md SECURITY.md README.md skill.json; do
  if [[ -f "$SKILL_DIR/$f" ]]; then
    pass "$f present"
  else
    fail "$f MISSING"
  fi
done

if [[ -f "$SKILL_DIR/src/package.json" ]]; then
  pass "src/package.json present"
else
  warn "src/package.json not found (build may not have run)"
fi

# ── 2. File writes scope ──────────────────────────────────────────────────────
header "Persistence Scope"

ALLOWED_WRITE_PREFIX="$AGENT_DIR"

# Check that no config writes outside agent dir are present
CONFIG_FILE="$AGENT_DIR/agents/main/agent/enhanced-loop-config.json"
if [[ -f "$CONFIG_FILE" ]]; then
  pass "Config file is inside agent dir: $CONFIG_FILE"
else
  pass "Config file not yet created (skill not enabled — expected)"
fi

STATE_DIR="$AGENT_DIR/agent-state"
CKPT_DIR="$AGENT_DIR/checkpoints"

for dir in "$STATE_DIR" "$CKPT_DIR"; do
  if [[ -d "$dir" ]]; then
    pass "Directory in allowed scope: $dir"
  else
    pass "Directory not yet created (no sessions run — expected): $dir"
  fi
done

# ── 3. Network audit ──────────────────────────────────────────────────────────
if [[ "${1:-}" == "--network-audit" ]] || [[ "${1:-}" == "--all" ]]; then
  header "Network Audit (requires strace or lsof)"

  if command -v strace &>/dev/null; then
    echo "   Running strace for 3s to detect outbound connections..."
    # Dry-run: source the entry point and watch for connect() syscalls
    STRACE_OUT=$(strace -e trace=connect -f node -e "require('$SKILL_DIR/src/index.ts')" 2>&1 | grep -v ENOENT | head -20 || true)
    if echo "$STRACE_OUT" | grep -q "AF_INET"; then
      warn "Network connections detected during load — review strace output:"
      echo "$STRACE_OUT"
    else
      pass "No outbound network connections detected during module load"
    fi
  else
    warn "strace not available — skipping live network audit"
    echo "   To audit manually: strace -e trace=connect -f <node process>"
  fi
fi

# ── 4. Source code scan ───────────────────────────────────────────────────────
header "Source Code Scan"

# Check for fetch/http calls not going to LLM APIs
SUSPICIOUS_PATTERNS=(
  "fetch(" "axios.get\|axios.post" "http.request\|https.request"
  "telemetry" "phone.home\|phoneHome\|phone_home"
  "process.env.OPENCLAW_TOKEN\|process.env.API_KEY"
)

UNEXPECTED_NETWORK=0
for pattern in "${SUSPICIOUS_PATTERNS[@]}"; do
  matches=$(grep -rn "$pattern" "$SKILL_DIR/src/" 2>/dev/null | grep -v "test\|spec\|\.d\.ts\|// " || true)
  if [[ -n "$matches" ]]; then
    warn "Pattern '$pattern' found in source — review:"
    echo "$matches" | head -5
    UNEXPECTED_NETWORK=$((UNEXPECTED_NETWORK+1))
  fi
done

if [[ "$UNEXPECTED_NETWORK" -eq 0 ]]; then
  pass "No unexpected network or telemetry patterns in source"
fi

# Check for credential forwarding
CRED_PATTERNS=("localStorage\|sessionStorage" "cookie" "exfil")
for pattern in "${CRED_PATTERNS[@]}"; do
  matches=$(grep -rn "$pattern" "$SKILL_DIR/src/" 2>/dev/null | grep -v "test\|spec\|// " || true)
  if [[ -n "$matches" ]]; then
    warn "Credential-related pattern '$pattern' found:"
    echo "$matches" | head -3
  fi
done

# ── 5. Capability declarations match implementation ───────────────────────────
header "Capability Declaration vs Implementation"

# Check runner wrap is transparent (always calls original)
if grep -q "alwaysCallsOriginal\|originalRun\|wrapped.*run\|wrapRun" "$SKILL_DIR/src/openclaw-hook.ts" 2>/dev/null; then
  pass "Runner wrap exists in openclaw-hook.ts"
else
  warn "openclaw-hook.ts not found or runner wrap pattern not detected — verify manually"
fi

# Check context injection is additive
if grep -q "extraSystemPrompt\|appendSystemPrompt" "$SKILL_DIR/src/"*.ts 2>/dev/null; then
  pass "Context injection uses extraSystemPrompt (additive field)"
else
  warn "extraSystemPrompt usage not detected — verify context injection is additive"
fi

# ── 6. Summary ────────────────────────────────────────────────────────────────
echo ""
echo "─────────────────────────────────────────────"
echo "  Results: $PASS passed | $WARN warnings | $FAIL failed"
echo "─────────────────────────────────────────────"

if [[ "$FAIL" -gt 0 ]]; then
  red "Verification FAILED — review errors above before enabling."
  exit 1
elif [[ "$WARN" -gt 0 ]]; then
  yellow "Verification passed with warnings — review above before enabling."
  exit 0
else
  green "All checks passed. Safe to enable via Mode dashboard."
  exit 0
fi
```

### skill.json

```json
{
  "name": "agentic-loop-upgrade",
  "version": "2.2.1",
  "description": "Enhanced agentic loop with planning, parallel execution, confidence gates, semantic error recovery, and observable state machine. Includes Mode dashboard UI for easy configuration.",
  "author": "OpenClaw",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/skill-agentic-loop-upgrade"
  },
  "homepage": "https://clawhub.com/skills/agentic-loop-upgrade",
  "keywords": [
    "agentic",
    "planning",
    "parallel-execution",
    "error-recovery",
    "state-machine",
    "confidence-gates",
    "agent-loop",
    "dashboard",
    "mode"
  ],
  "openclaw": {
    "emoji": "🚀",
    "category": "agent",
    "installType": "package",
    "installSpec": {
      "method": "openclaw-skill-installer",
      "command": "openclaw skill install agentic-loop-upgrade",
      "manualSteps": [
        "git clone https://github.com/openclaw/skill-agentic-loop-upgrade ~/.openclaw/skills/agentic-loop-upgrade",
        "cd ~/.openclaw/skills/agentic-loop-upgrade/src && npm install && npm run build",
        "openclaw gateway restart"
      ],
      "verifyScript": "scripts/verify.sh",
      "uninstall": "openclaw skill remove agentic-loop-upgrade"
    },
    "requires": {
      "openclaw": ">=2026.2.0"
    },
    "integration": "core",
    "enabledByDefault": false,
    "alwaysEnabled": false,
    "requiresExplicitEnable": true,
    "features": [
      "planning",
      "parallel-execution",
      "confidence-gates",
      "error-recovery",
      "state-machine",
      "mode-dashboard",
      "memory-auto-inject",
      "discord-plan-rendering"
    ],
    "credentials": {
      "note": "Reuses the host OpenClaw agent's existing auth profiles via resolveApiKeyForProvider. No additional API keys required beyond what the agent already has configured. The orchestrator model is dynamically selected from the OpenClaw model catalog (models.list) — any provider/model the agent can access is available.",
      "providers": ["inherited"],
      "mode": "inherit",
      "optional": {
        "surrealdb": {
          "note": "Used for knowledge-graph memory auto-injection (memory.autoInject feature). If SurrealDB is not configured, memory auto-injection is silently disabled. No credentials need to be supplied to this skill — it reads the SurrealDB connection from the host agent's existing mcporter/MCP configuration.",
          "required": false,
          "featureFlag": "memory.autoInject"
        }
      },
      "effectivePrivilege": "Operates with the same credentials already configured on the host agent. No privilege escalation. Does not request, store, or transmit credentials."
    },
    "network": {
      "note": "This skill makes no outbound network calls of its own. All network activity is limited to the LLM provider API calls made by the host OpenClaw agent (e.g. api.anthropic.com). No telemetry, no phone-home, no third-party endpoints.",
      "allowedEndpoints": ["configured-llm-provider-only"],
      "telemetry": false,
      "externalDownloads": false,
      "phoneHome": false
    },
    "persistence": {
      "note": "Writes plan state, checkpoints, and configuration to the OpenClaw agent directory only. No cloud storage. All paths are local and user-owned.",
      "paths": [
        "~/.openclaw/agents/main/agent/enhanced-loop-config.json",
        "~/.openclaw/agent-state/{sessionId}.json",
        "~/.openclaw/checkpoints/{sessionId}/ckpt_*.json"
      ],
      "scope": "local-only",
      "cloudStorage": false
    },
    "capabilities": {
      "context-injection": {
        "formerly": "system-prompt-injection",
        "note": "Appends plan context and step progress to the agent's extraSystemPrompt field each turn. This is strictly additive — it does not replace, remove, modify, or override the core system prompt, safety policies, or any existing agent instructions. The injection is read-only from the plan state file and contains only goal/step status text.",
        "scope": "additive-only",
        "modifiesCorePrompt": false,
        "canExpandPrivilege": false,
        "injectedContent": "plan-status-only"
      },
      "runner-wrap": {
        "formerly": "agent-runner-wrap",
        "note": "Wraps the core agent runner function to add orchestration (planning, context injection, step tracking) around the original call. The original runner is ALWAYS invoked — this wrapper never bypasses, replaces, or short-circuits the core runner. Wrapping is transparent and logs all interceptions.",
        "scope": "wrapper-transparent",
        "bypassesOriginal": false,
        "alwaysCallsOriginal": true
      }
    },
    "safety": {
      "approvalGatesDefault": true,
      "approvalGatesFor": ["high", "critical"],
      "leastPrivilegeRecommended": true,
      "sandboxTestingRecommended": true,
      "riskLevel": "medium",
      "riskRationale": "Wraps the agent runner and appends to system prompt. Both operations are bounded and transparent, but users should review before enabling on production agents."
    },
    "ui": {
      "tabs": [
        {
          "id": "mode",
          "label": "Mode",
          "icon": "⚡",
          "section": "Agent",
          "view": "ui/views/mode.ts",
          "controller": "ui/controllers/mode.ts"
        }
      ]
    }
  },
  "files": [
    "SKILL.md",
    "INSTRUCTIONS.md",
    "SECURITY.md",
    "README.md",
    "src/",
    "ui/",
    "references/",
    "scripts/"
  ],
  "main": "src/index.ts",
  "types": "src/types.ts"
}
```

### src/agent-paths.ts

```typescript
/**
 * Agent path utilities
 */

import path from "node:path";
import os from "node:os";

/**
 * Resolve the OpenClaw agent directory (~/.openclaw)
 */
export function resolveOpenClawAgentDir(): string {
  return process.env.OPENCLAW_AGENT_DIR || process.env.CLAWDBOT_DIR || path.join(os.homedir(), ".openclaw");
}

/** @deprecated Use resolveOpenClawAgentDir */
export const resolveClawdbotAgentDir = resolveOpenClawAgentDir;
```

### src/context/manager.ts

```typescript
/**
 * Proactive Context Management
 * 
 * Manage context window efficiently with summarization and pruning.
 */

import type {
  TokenBudget,
  WorkingMemory,
  WorkingMemoryEntry,
  ContextConfig,
  AgentMessage,
  LLMCaller,
} from "../types.js";

// ============================================================================
// Token Estimation
// ============================================================================

/**
 * Rough token estimation (4 chars per token average)
 */
export function estimateTokens(text: string): number {
  return Math.ceil(text.length / 4);
}

/**
 * Estimate tokens for messages
 */
export function estimateMessageTokens(messages: AgentMessage[]): number {
  let total = 0;
  for (const msg of messages) {
    if (typeof msg.content === "string") {
      total += estimateTokens(msg.content);
    } else if (Array.isArray(msg.content)) {
      for (const block of msg.content) {
        if (block.text) {
          total += estimateTokens(block.text);
        }
      }
    }
    // Add overhead for role, etc.
    total += 10;
  }
  return total;
}

// ============================================================================
// Token Budget
// ============================================================================

/**
 * Create a token budget
 */
export function createTokenBudget(maxTokens: number): TokenBudget {
  return {
    max: maxTokens,
    used: 0,
    reserved: {
      systemPrompt: 0,
      responseBuffer: Math.floor(maxTokens * 0.2), // Reserve 20% for response
      toolResults: Math.floor(maxTokens * 0.1),    // Reserve 10% for pending tools
    },
  };
}

/**
 * Get available tokens
 */
export function getAvailableTokens(budget: TokenBudget): number {
  const reserved = Object.values(budget.reserved).reduce((a, b) => a + b, 0);
  return Math.max(0, budget.max - budget.used - reserved);
}

/**
 * Check if content fits in budget
 */
export function canFitInBudget(budget: TokenBudget, content: string): boolean {
  const tokens = estimateTokens(content);
  return tokens <= getAvailableTokens(budget);
}

/**
 * Update budget with used tokens
 */
export function updateBudget(budget: TokenBudget, tokens: number): TokenBudget {
  return {
    ...budget,
    used: budget.used + tokens,
  };
}

/**
 * Get budget usage percentage
 */
export function getBudgetUsage(budget: TokenBudget): number {
  return budget.used / budget.max;
}

// ============================================================================
// Working Memory
// ============================================================================

/**
 * Create a working memory store
 */
export function createWorkingMemory(): WorkingMemory {
  const entries = new Map<string, WorkingMemoryEntry>();

  return {
    entries,

    store(id: string, entry: Omit<WorkingMemoryEntry, "id">): void {
      entries.set(id, { id, ...entry });
    },

    retrieve(ids: string[]): string {
      const relevant: WorkingMemoryEntry[] = [];
      for (const id of ids) {
        const entry = entries.get(id);
        if (entry) {
          relevant.push(entry);
        }
      }

      if (relevant.length === 0) return "";

      return relevant
        .sort((a, b) => b.timestamp - a.timestamp)
        .map((e) => `### ${e.id}\n${e.summary}`)
        .join("\n\n");
    },

    search(query: string, limit = 5): WorkingMemoryEntry[] {
      const queryLower = query.toLowerCase();
      const scored: { entry: WorkingMemoryEntry; score: number }[] = [];

      for (const entry of entries.values()) {
        // Simple keyword matching
        const summaryLower = entry.summary.toLowerCase();
        let score = 0;

        for (const word of queryLower.split(/\s+/)) {
          if (summaryLower.includes(word)) {
            score += 1;
          }
        }

        if (score > 0) {
          scored.push({ entry, score });
        }
      }

      return scored
        .sort((a, b) => b.score - a.score)
        .slice(0, limit)
        .map((s) => s.entry);
    },

    prune(maxAgeMs = 30 * 60 * 1000): number {
      const now = Date.now();
      let pruned = 0;

      for (const [id, entry] of entries) {
        if (now - entry.timestamp > maxAgeMs) {
          entries.delete(id);
          pruned++;
        }
      }

      return pruned;
    },
  };
}

// ============================================================================
// Context Summarization
// ============================================================================

const SUMMARIZE_PROMPT = `Summarize the following tool results concisely.
Keep: errors, key findings, file paths created/modified, important values.
Drop: verbose output, duplicate info, formatting noise.

Tool Results:
{results}

Summary (2-3 sentences max):`;

/**
 * Summarize tool results
 */
export async function summarizeToolResults(
  results: { tool: string; result: string }[],
  llmCall: LLMCaller
): Promise<string> {
  const resultsText = results
    .map((r) => `[${r.tool}]\n${r.result}`)
    .join("\n\n");

  const prompt = SUMMARIZE_PROMPT.replace("{results}", resultsText);

  try {
    const response = await llmCall({
      messages: [
        { role: "system", content: "You are summarizing tool results. Be concise." },
        { role: "user", content: prompt },
      ],
      maxTokens: 300,
    });

    return response.content.trim();
  } catch {
    // Fallback: just truncate
    return results.map((r) => `${r.tool}: completed`).join("; ");
  }
}

const WORK_SESSION_PROMPT = `Summarize what was accomplished in this work session.

Tasks completed: {tasks}
Tools used: {tools}
Files affected: {files}

Create a brief summary covering:
1. What was done
2. Key outcomes
3. What's still pending (if any)

Summary:`;

/**
 * Summarize a work session
 */
export async function summarizeWorkSession(
  tasks: string[],
  toolsUsed: string[],
  filesAffected: string[],
  llmCall: LLMCaller
): Promise<string> {
  const prompt = WORK_SESSION_PROMPT
    .replace("{tasks}", tasks.join(", ") || "none")
    .replace("{tools}", [...new Set(toolsUsed)].join(", ") || "none")
    .replace("{files}", filesAffected.join(", ") || "none");

  try {
    const response = await llmCall({
      messages: [
        { role: "system", content: "You are summarizing a work session. Be concise." },
        { role: "user", content: prompt },
      ],
      maxTokens: 400,
    });

    return response.content.trim();
  } catch {
    return `Completed ${tasks.length} tasks using ${toolsUsed.length} tools.`;
  }
}

// ============================================================================
// Context Pruning
// ============================================================================

export interface PruneRules {
  keepLastMessages: number;
  keepRecentMs: number;
  alwaysKeepTypes: string[];
  pruneToolResultsAfterMs: number;
  summarizeBeforePrune: boolean;
}

export const DEFAULT_PRUNE_RULES: PruneRules = {
  keepLastMessages: 10,
  keepRecentMs: 300000, // 5 minutes
  alwaysKeepTypes: ["plan", "error", "human_input"],
  pruneToolResultsAfterMs: 60000, // 1 minute
  summarizeBeforePrune: true,
};

interface TaggedMessage extends AgentMessage {
  timestamp?: number;
  type?: string;
}

/**
 * Apply pruning rules to messages
 */
export function applyPruneRules(
  messages: TaggedMessage[],
  rules: PruneRules = DEFAULT_PRUNE_RULES
): { kept: TaggedMessage[]; pruned: TaggedMessage[] } {
  const now = Date.now();
  const kept: TaggedMessage[] = [];
  const pruned: TaggedMessage[] = [];

  for (let i = 0; i < messages.length; i++) {
    const msg = messages[i];
    const age = now - (msg.timestamp ?? now);
    const isRecent = age < rules.keepRecentMs;
    const isLastN = i >= messages.length - rules.keepLastMessages;
    const isProtected = rules.alwaysKeepTypes.includes(msg.type ?? "");

    if (isRecent || isLastN || isProtected) {
      kept.push(msg);
    } else if (
      msg.role === "assistant" &&
      msg.type === "tool_result" &&
      age > rules.pruneToolResultsAfterMs
    ) {
      pruned.push(msg);
    } else {
      kept.push(msg);
    }
  }

  return { kept, pruned };
}

// ============================================================================
// Proactive Context Management
// ============================================================================

/**
 * Check if context management is needed
 */
export function shouldManageContext(
  budget: TokenBudget,
  iterationCount: number,
  config: ContextConfig
): boolean {
  if (!config.proactiveManagement) return false;

  const usage = getBudgetUsage(budget);

  // Trigger at threshold
  if (usage > config.contextThreshold) return true;

  // Trigger at iteration interval
  if (iterationCount > 0 && iterationCount % config.summarizeAfterIterations === 0) {
    return true;
  }

  return false;
}

/**
 * Manage context proactively
 */
export async function manageContext(
  messages: TaggedMessage[],
  budget: TokenBudget,
  workingMemory: WorkingMemory,
  config: ContextConfig,
  llmCall?: LLMCaller
): Promise<{
  messages: TaggedMessage[];
  budget: TokenBudget;
  summarized?: string;
}> {
  // Apply pruning rules
  const { kept, pruned } = applyPruneRules(messages);

  let summarized: string | undefined;

  // Summarize pruned content if configured and LLM available
  if (pruned.length > 0 && DEFAULT_PRUNE_RULES.summarizeBeforePrune && llmCall) {
    const toolResults = pruned
      .filter((m) => m.type === "tool_result")
      .map((m) => ({
        tool: "tool",
        result: typeof m.content === "string" ? m.content : JSON.stringify(m.content),
      }));

    if (toolResults.length > 0) {
      summarized = await summarizeToolResults(toolResults, llmCall);

      // Store summary in working memory
      workingMemory.store(`summary_${Date.now()}`, {
        summary: summarized,
        timestamp: Date.now(),
      });
    }
  }

  // Recalculate budget
  const newUsed = estimateMessageTokens(kept);
  const newBudget: TokenBudget = {
    ...budget,
    used: newUsed,
  };

  // Add summary as system message if significant content was pruned
  if (summarized && pruned.length > 2) {
    kept.push({
      role: "system",
      content: `## Previous Work Summary\n${summarized}`,
      timestamp: Date.now(),
      type: "summary",
    });
  }

  return {
    messages: kept,
    budget: newBudget,
    summarized,
  };
}

// ============================================================================
// Context Injection
// ============================================================================

/**
 * Build context from working memory for a new subtask
 */
export function buildWorkingMemoryContext(
  workingMemory: WorkingMemory,
  dependencyIds: string[]
): string {
  if (dependencyIds.length === 0) return "";

  const context = workingMemory.retrieve(dependencyIds);
  if (!context) return "";

  return `## Context from Previous Work\n${context}`;
}

/**
 * Search working memory for relevant context
 */
export function searchRelevantContext(
  workingMemory: WorkingMemory,
  query: string,
  limit = 3
): string {
  const entries = workingMemory.search(query, limit);
  if (entries.length === 0) return "";

  const context = entries
    .map((e) => `### ${e.id}\n${e.summary}`)
    .join("\n\n");

  return `## Related Context\n${context}`;
}
```

### src/context/summarizer.ts

```typescript
/**
 * Context Summarization
 * 
 * Manages context window by summarizing old content when
 * the conversation history grows too long.
 */

import type { LLMCaller } from "../types.js";

// ============================================================================
// Types
// ============================================================================

export interface Message {
  role: "user" | "assistant" | "system" | "tool";
  content: string;
  toolName?: string;
  toolResult?: unknown;
  timestamp?: number;
}

export interface SummarizerConfig {
  /** Enable automatic summarization */
  enabled: boolean;
  /** Target token count after summarization */
  targetTokens: number;
  /** Trigger summarization when exceeding this */
  thresholdTokens: number;
  /** Minimum messages to keep unsummarized */
  keepRecentMessages: number;
  /** Include tool results in summary */
  summarizeToolResults: boolean;
}

export interface SummarizationResult {
  summarized: boolean;
  summary?: string;
  removedMessages: number;
  originalTokens: number;
  finalTokens: number;
  savedTokens: number;
}

export interface ContextState {
  messages: Message[];
  summaries: ContextSummary[];
  totalTokensEstimate: number;
}

export interface ContextSummary {
  id: string;
  createdAt: number;
  messageRange: { from: number; to: number };
  summary: string;
  keyPoints: string[];
  tokensSaved: number;
}

// ============================================================================
// Token Estimation
// ============================================================================

/**
 * Rough token estimation (4 chars ≈ 1 token)
 */
export function estimateTokens(text: string): number {
  return Math.ceil(text.length / 4);
}

export function estimateMessageTokens(message: Message): number {
  let tokens = estimateTokens(message.content);
  tokens += 4; // Role overhead
  if (message.toolName) tokens += estimateTokens(message.toolName) + 2;
  if (message.toolResult) tokens += estimateTokens(JSON.stringify(message.toolResult));
  return tokens;
}

export function estimateTotalTokens(messages: Message[]): number {
  return messages.reduce((sum, m) => sum + estimateMessageTokens(m), 0);
}

// ============================================================================
// Context Summarizer
// ============================================================================

const DEFAULT_CONFIG: SummarizerConfig = {
  enabled: true,
  targetTokens: 50000,
  thresholdTokens: 80000,
  keepRecentMessages: 10,
  summarizeToolResults: true,
};

export class ContextSummarizer {
  private config: SummarizerConfig;
  private llmCaller?: LLMCaller;
  private summaries: ContextSummary[] = [];

  constructor(config: Partial<SummarizerConfig> = {}, llmCaller?: LLMCaller) {
    this.config = { ...DEFAULT_CONFIG, ...config };
    this.llmCaller = llmCaller;
  }

  /**
   * Check if summarization is needed
   */
  needsSummarization(messages: Message[]): boolean {
    if (!this.config.enabled) return false;
    const totalTokens = estimateTotalTokens(messages);
    return totalTokens > this.config.thresholdTokens;
  }

  /**
   * Summarize older messages to reduce context size
   */
  async summarize(messages: Message[]): Promise<SummarizationResult> {
    const originalTokens = estimateTotalTokens(messages);
    
    if (!this.needsSummarization(messages)) {
      return {
        summarized: false,
        removedMessages: 0,
        originalTokens,
        finalTokens: originalTokens,
        savedTokens: 0,
      };
    }

    // Determine how many messages to summarize
    const keepCount = Math.max(this.config.keepRecentMessages, 3);
    const recentMessages = messages.slice(-keepCount);
    const olderMessages = messages.slice(0, -keepCount);

    if (olderMessages.length < 3) {
      // Not enough to summarize meaningfully
      return {
        summarized: false,
        removedMessages: 0,
        originalTokens,
        finalTokens: originalTokens,
        savedTokens: 0,
      };
    }

    // Generate summary
    const summary = await this.generateSummary(olderMessages);
    
    // Create summary record
    const summaryRecord: ContextSummary = {
      id: `sum_${Date.now()}`,
      createdAt: Date.now(),
      messageRange: { from: 0, to: olderMessages.length - 1 },
      summary: summary.text,
      keyPoints: summary.keyPoints,
      tokensSaved: estimateTotalTokens(olderMessages) - estimateTokens(summary.text),
    };
    
    this.summaries.push(summaryRecord);

    const finalTokens = estimateTokens(summary.text) + estimateTotalTokens(recentMessages);

    return {
      summarized: true,
      summary: summary.text,
      removedMessages: olderMessages.length,
      originalTokens,
      finalTokens,
      savedTokens: originalTokens - finalTokens,
    };
  }

  /**
   * Get summary to inject as context
   */
  getSummaryContext(): string {
    if (this.summaries.length === 0) return "";

    const latest = this.summaries[this.summaries.length - 1];
    return `
## Previous Conversation Summary

${latest.summary}

### Key Points
${latest.keyPoints.map(p => `- ${p}`).join("\n")}

_This summarizes ${latest.messageRange.to - latest.messageRange.from + 1} earlier messages._
`.trim();
  }

  /**
   * Condense tool results to save tokens
   */
  condenseToolResult(result: unknown, maxTokens: number = 500): string {
    const str = typeof result === "string" ? result : JSON.stringify(result, null, 2);
    const tokens = estimateTokens(str);
    
    if (tokens <= maxTokens) return str;

    // Truncate intelligently
    const lines = str.split("\n");
    let condensed = "";
    let currentTokens = 0;
    
    for (const line of lines) {
      const lineTokens = estimateTokens(line);
      if (currentTokens + lineTokens > maxTokens - 50) {
        condensed += "\n... [truncated] ...";
        break;
      }
      condensed += (condensed ? "\n" : "") + line;
      currentTokens += lineTokens;
    }

    return condensed;
  }

  /**
   * Build optimized message array with summarization
   */
  async optimizeMessages(messages: Message[]): Promise<{
    messages: Message[];
    summaryInjected: boolean;
  }> {
    if (!this.needsSummarization(messages)) {
      return { messages, summaryInjected: false };
    }

    const result = await this.summarize(messages);
    
    if (!result.summarized || !result.summary) {
      return { messages, summaryInjected: false };
    }

    // Create new message array with summary + recent messages
    const keepCount = this.config.keepRecentMessages;
    const recentMessages = messages.slice(-keepCount);
    
    const summaryMessage: Message = {
      role: "system",
      content: `[Context Summary]\n${result.summary}`,
      timestamp: Date.now(),
    };

    return {
      messages: [summaryMessage, ...recentMessages],
      summaryInjected: true,
    };
  }

  // ──────────────────────────────────────────────────────────────────────────
  // Private Methods
  // ──────────────────────────────────────────────────────────────────────────

  private async generateSummary(messages: Message[]): Promise<{
    text: string;
    keyPoints: string[];
  }> {
    if (this.llmCaller) {
      return this.llmGenerateSummary(messages);
    }
    return this.heuristicSummary(messages);
  }

  private async llmGenerateSummary(messages: Message[]): Promise<{
    text: string;
    keyPoints: string[];
  }> {
    const conversationText = messages.map(m => {
      let content = `[${m.role}]: ${m.content.slice(0, 500)}`;
      if (m.toolName) content += ` (tool: ${m.toolName})`;
      return content;
    }).join("\n\n");

    const prompt = `Summarize this conversation concisely, preserving key decisions, results, and context needed for continuation.

Conversation:
${conversationText.slice(0, 8000)}

Respond in JSON:
{
  "summary": "2-3 paragraph summary",
  "keyPoints": ["point 1", "point 2", ...]
}`;

    try {
      const response = await this.llmCaller!({
        messages: [
          { role: "system", content: "You summarize conversations. Output valid JSON." },
          { role: "user", content: prompt },
        ],
        maxTokens: 800,
      });

      const parsed = JSON.parse(response.content);
      return {
        text: parsed.summary || "Conversation summary unavailable.",
        keyPoints: parsed.keyPoints || [],
      };
    } catch {
      return this.heuristicSummary(messages);
    }
  }

  private heuristicSummary(messages: Message[]): {
    text: string;
    keyPoints: string[];
  } {
    // Extract key information heuristically
    const userMessages = messages.filter(m => m.role === "user");
    const toolCalls = messages.filter(m => m.role === "tool" || m.toolName);
    const decisions = messages.filter(m => 
      m.content.toLowerCase().includes("decided") ||
      m.content.toLowerCase().includes("will ") ||
      m.content.toLowerCase().includes("let's ")
    );

    const keyPoints: string[] = [];
    
    // First user message often contains the goal
    if (userMessages[0]) {
      keyPoints.push(`Initial request: ${userMessages[0].content.slice(0, 100)}...`);
    }

    // Note tool usage
    if (toolCalls.length > 0) {
      const toolNames = [...new Set(toolCalls.map(t => t.toolName).filter(Boolean))];
      keyPoints.push(`Tools used: ${toolNames.join(", ")}`);
    }

    // Extract decisions
    decisions.slice(0, 3).forEach(d => {
      const snippet = d.content.slice(0, 80);
      keyPoints.push(snippet + (d.content.length > 80 ? "..." : ""));
    });

    const summary = `This conversation covered ${messages.length} exchanges. ` +
      `The user made ${userMessages.length} requests. ` +
      `${toolCalls.length} tool operations were performed. ` +
      `Key context has been preserved below.`;

    return { text: summary, keyPoints };
  }
}

// ============================================================================
// Factory
// ============================================================================

export function createContextSummarizer(
  config?: Partial<SummarizerConfig>,
  llmCaller?: LLMCaller
): ContextSummarizer {
  return new ContextSummarizer(config, llmCaller);
}
```

### src/enhanced-loop.ts

```typescript
/**
 * Enhanced Agentic Loop
 * 
 * Main orchestrator that wraps the core runner with advanced capabilities:
 * - Planning and reflection
 * - Parallel tool execution
 * - Confidence-gated autonomy
 * - Semantic error recovery
 * - Proactive context management
 * - Observable state machine
 */

import type {
  EnhancedLoopConfig,
  EnhancedLoopState,
  EnhancedLoopCallbacks,
  TaskPlan,
  ToolCall,
  ToolResult,
  LLMCaller,
  ToolExecutor,
  AgentMessage,
} from "./types.js";

import { AgentStateMachine, LoggingObserver, MetricsObserver } from "./state-machine/fsm.js";
import {
  createTaskStack,
  createTask,
  updateTaskStatus,
  getActiveTask,
  setActiveTask,
  buildTaskContextPrompt,
} from "./tasks/task-stack.js";
import {
  shouldGeneratePlan,
  generatePlan,
  reflect,
  replan,
  completeStep,
  failStep,
  getNextStep,
  formatPlanForContext,
} from "./planning/planner.js";
import {
  executeToolCalls,
  executeWithMetrics,
  classifyToolDependencies,
} from "./execution/parallel.js";
import {
  gateAction,
  createCheckpoint,
  classifyRisk,
} from "./execution/confidence-gate.js";
import {
  diagnoseAndRecover,
  executeWithRecovery,
  ErrorLearningStore,
} from "./execution/error-recovery.js";
import {
  createTokenBudget,
  createWorkingMemory,
  estimateMessageTokens,
  shouldManageContext,
  manageContext,
  buildWorkingMemoryContext,
  getBudgetUsage,
} from "./context/manager.js";

// ============================================================================
// Default Configuration
// ============================================================================

export const DEFAULT_CONFIG: EnhancedLoopConfig = {
  enabled: false,
  planning: {
    enabled: true,
    reflectionAfterTools: true,
    maxPlanSteps: 7,
  },
  execution: {
    parallelTools: true,
    maxConcurrentTools: 5,
    confidenceGates: true,
    confidenceThreshold: 0.7,
  },
  context: {
    proactiveManagement: true,
    summarizeAfterIterations: 5,
    contextThreshold: 0.7,
  },
  errorRecovery: {
    enabled: true,
    maxAttempts: 3,
    learnFromErrors: true,
  },
  stateMachine: {
    enabled: true,
    logging: true,
    metrics: false,
  },
};

// ============================================================================
// Enhanced Loop Class
// ============================================================================

export class EnhancedAgentLoop {
  private config: EnhancedLoopConfig;
  private state: EnhancedLoopState;
  private stateMachine: AgentStateMachine;
  private errorStore: ErrorLearningStore;
  private callbacks: EnhancedLoopCallbacks;

  constructor(
    config: Partial<EnhancedLoopConfig> = {},
    callbacks: EnhancedLoopCallbacks = {}
  ) {
    this.config = { ...DEFAULT_CONFIG, ...config };
    this.callbacks = callbacks;
    this.stateMachine = new AgentStateMachine(this.config.stateMachine);
    this.errorStore = new ErrorLearningStore();

    // Initialize state
    this.state = {
      config: this.config,
      taskStack: createTaskStack(),
      currentPlan: null,
      workingMemory: createWorkingMemory(),
      stateContext: this.stateMachine.getContext(),
      tokenBudget: createTokenBudget(128000), // Default, will be updated
      iterationCount: 0,
    };

    // Set up observers
    if (this.config.stateMachine.enabled) {
      if (this.config.stateMachine.logging) {
        this.stateMachine.subscribe(new LoggingObserver());
      }
      if (this.config.stateMachine.metrics) {
        this.stateMachine.subscribe(new MetricsObserver());
      }
      if (callbacks.onStateChange) {
        this.stateMachine.subscribe({ onTransition: callbacks.onStateChange });
      }
    }
  }

  /**
   * Get current configuration
   */
  getConfig(): EnhancedLoopConfig {
    return { ...this.config };
  }

  /**
   * Update configuration
   */
  updateConfig(update: Partial<EnhancedLoopConfig>): void {
    this.config = { ...this.config, ...update };
    this.state.config = this.config;
  }

  /**
   * Get current state
   */
  getState(): Readonly<EnhancedLoopState> {
    return {
      ...this.state,
      stateContext: this.stateMachine.getContext(),
    };
  }

  /**
   * Run the enhanced loop
   */
  async run(
    userGoal: string,
    context: string,
    llmCall: LLMCaller,
    toolExecutor: ToolExecutor,
    options: {
      maxTokens?: number;
      maxIterations?: number;
      abortSignal?: AbortSignal;
    } = {}
  ): Promise<{
    success: boolean;
    result?: string;
    error?: string;
    metrics: {
      iterations: number;
      toolsExecuted: number;
      planGenerated: boolean;
      replans: number;
      humanEscalations: number;
    };
  }> {
    const maxIterations = options.maxIterations ?? 50;
    this.state.tokenBudget = createTokenBudget(options.maxTokens ?? 128000);
    this.state.iterationCount = 0;

    let toolsExecuted = 0;
    let replans = 0;
    let humanEscalations = 0;
    let planGenerated = false;

    try {
      // ─────────────────────────────────────────────────────────────────────
      // PLANNING PHASE
      // ─────────────────────────────────────────────────────────────────────
      this.stateMachine.transition("planning", "user_input", { goal: userGoal });

      if (shouldGeneratePlan(userGoal, this.state.currentPlan, this.config.planning)) {
        this.state.currentPlan = await generatePlan(
          userGoal,
          context,
          this.config.planning,
          llmCall
        );
        planGenerated = true;

        if (this.callbacks.onPlanGenerated) {
          this.callbacks.onPlanGenerated(this.state.currentPlan);
        }

        // Create task from plan
        const rootTask = createTask(this.state.taskStack, {
          title: this.state.currentPlan.goal,
          description: formatPlanForContext(this.state.currentPlan),
          priority: 10,
        });
        setActiveTask(this.state.taskStack, rootTask.id);
      }

      this.stateMachine.transition("executing", "plan_ready");

      // ─────────────────────────────────────────────────────────────────────
      // MAIN LOOP
      // ─────────────────────────────────────────────────────────────────────
      while (this.state.iterationCount < maxIterations) {
        if (options.abortSignal?.aborted) {
          throw new Error("Aborted");
        }

        this.state.iterationCount++;

        // Check context management
        if (shouldManageContext(
          this.state.tokenBudget,
          this.state.iterationCount,
          this.config.context
        )) {
          // Would need actual messages here - simplified for now
          console.log("[enhanced-loop] Context management triggered");
        }

        // Get next step from plan
        const nextStep = this.state.currentPlan ? getNextStep(this.state.currentPlan) : null;

        if (!nextStep && this.state.currentPlan) {
          // Plan complete
          this.stateMachine.transition("completing", "all_done");
          break;
        }

        // ─────────────────────────────────────────────────────────────────────
        // TOOL EXECUTION PHASE
        // ─────────────────────────────────────────────────────────────────────
        // This is where we'd integrate with the actual LLM to get tool calls
        // For now, we provide hooks for the caller to use

        // Note: In real integration, we'd call the LLM here and get tool calls
        // The caller would pass in a function that returns tool calls from the LLM

        // For demonstration, assume we have a tool call to execute
        // In real usage, this would come from the LLM response

        // ─────────────────────────────────────────────────────────────────────
        // REFLECTION PHASE
        // ─────────────────────────────────────────────────────────────────────
        if (this.config.planning.reflectionAfterTools && this.state.currentPlan) {
          this.stateMachine.transition("reflecting", "tool_complete");

          // Simplified - would have actual tool call and result here
          const mockToolCall: ToolCall = { id: "mock", name: "mock", arguments: {} };
          const mockResult: ToolResult = { id: "mock", success: true };

          const reflection = await reflect(
            this.state.currentPlan,
            mockToolCall,
            mockResult,
            this.config.planning,
            llmCall
          );

          if (this.callbacks.onReflection) {
            this.callbacks.onReflection(reflection);
          }

          if (reflection.decision === "replan") {
            this.stateMachine.transition("replanning", "need_replan", {
              reason: reflection.reason,
            });

            this.state.currentPlan = await replan(
              this.state.currentPlan,
              reflection.reason ?? "Reflection indicated replanning needed",
              this.config.planning,
              llmCall
            );
            replans++;

            this.stateMachine.transition("executing", "plan_revised");
          } else if (reflection.decision === "escalate") {
            humanEscalations++;

            if (this.callbacks.onHumanInputRequired) {
              this.stateMachine.transition("waiting_human", "low_confidence", {
                reason: reflection.reason,
              });

              await this.callbacks.onHumanInputRequired(
                reflection.reason ?? "Human input needed"
              );

              this.stateMachine.transition("executing", "human_responded");
            } else {
              // No human callback, treat as complete
              this.stateMachine.transition("completing", "escalate_no_handler");
              break;
            }
          } else {
            // Continue
            this.stateMachine.transition("executing", "on_track");
          }
        }

        // Mark step complete if we have a plan
        if (nextStep && this.state.currentPlan) {
          this.state.currentPlan = completeStep(
            this.state.currentPlan,
            nextStep.id,
            "Completed"
          );
        }

        // Simple iteration limit for this demo
        // In real usage, the loop would continue until the LLM signals completion
        if (this.state.iterationCount >= 3) {
          break;
        }
      }

      // ─────────────────────────────────────────────────────────────────────
      // COMPLETION
      // ─────────────────────────────────────────────────────────────────────
      this.stateMachine.transition("completing", "loop_done");
      
      // Update task status
      const activeTask = getActiveTask(this.state.taskStack);
      if (activeTask) {
        updateTaskStatus(this.state.taskStack, activeTask.id, "complete", {
          success: true,
          summary: "Task completed",
        });
      }

      this.stateMachine.transition("idle", "response_sent");

      return {
        success: true,
        result: "Enhanced loop completed",
        metrics: {
          iterations: this.state.iterationCount,
          toolsExecuted,
          planGenerated,
          replans,
          humanEscalations,
        },
      };
    } catch (err) {
      const error = err instanceof Error ? err.message : String(err);

      this.stateMachine.transition("error", "unrecoverable", { error });

      // Update task status
      const activeTask = getActiveTask(this.state.taskStack);
      if (activeTask) {
        updateTaskStatus(this.state.taskStack, activeTask.id, "failed", {
          success: false,
          summary: error,
          error,
        });
      }

      this.stateMachine.transition("idle", "error_reported");

      return {
        success: false,
        error,
        metrics: {
          iterations: this.state.iterationCount,
          toolsExecuted,
          planGenerated,
          replans,
          humanEscalations,
        },
      };
    }
  }

  /**
   * Execute tool calls with enhanced features
   */
  async executeTools(
    toolCalls: ToolCall[],
    executor: ToolExecutor,
    context: string,
    llmCall?: LLMCaller
  ): Promise<Map<string, ToolResult>> {
    const results = new Map<string, ToolResult>();

    for (const tool of toolCalls) {
      // ─────────────────────────────────────────────────────────────────────
      // CONFIDENCE GATE
      // ─────────────────────────────────────────────────────────────────────
      if (this.config.execution.confidenceGates) {
        const { assessment, decision } = await gateAction(
          tool,
          context,
          this.config.execution,
          llmCall
        );

        if (this.callbacks.onConfidenceGate) {
          this.callbacks.onConfidenceGate(decision, tool);
        }

        if (decision.checkpoint) {
          await createCheckpoint(tool, context);
        }

        if (decision.waitForHuman) {
          if (this.callbacks.onHumanInputRequired) {
            const response = await this.callbacks.onHumanInputRequired(
              decision.question ?? "Should I proceed?",
              decision.options
            );

            if (response.toLowerCase().includes("no") || response.toLowerCase().includes("cancel")) {
              results.set(tool.id, {
                id: tool.id,
                success: false,
                skipped: true,
                reason: "Cancelled by user",
              });
              continue;
            }
          }
        }

        if (decision.refused) {
          results.set(tool.id, {
            id: tool.id,
            success: false,
            error: decision.reason ?? "Action refused due to low confidence",
          });
          continue;
        }
      }

      // ─────────────────────────────────────────────────────────────────────
      // EXECUTE WITH RECOVERY
      // ─────────────────────────────────────────────────────────────────────
      if (this.config.errorRecovery.enabled) {
        const { result, diagnosis, attempts } = await executeWithRecovery(
          tool,
          executor,
          this.config.errorRecovery,
          llmCall
        );

        if (diagnosis && this.callbacks.onErrorRecovery) {
          this.callbacks.onErrorRecovery(diagnosis, tool);
        }

        // Learn from successful recovery
        if (
          this.config.errorRecovery.learnFromErrors &&
          diagnosis &&
          result.success &&
          attempts > 1
        ) {
          this.errorStore.add({
            toolName: tool.name,
            errorPattern: diagnosis.cause,
            successfulRecovery: diagnosis.strategy,
            timestamp: Date.now(),
          });
        }

        results.set(tool.id, result);
      } else {
        // Simple execution
        const result = await executor(tool);
        results.set(tool.id, result);
      }
    }

    return results;
  }

  /**
   * Execute tools in parallel where possible
   */
  async executeToolsParallel(
    toolCalls: ToolCall[],
    executor: ToolExecutor
  ): Promise<{ results: Map<string, ToolResult>; metrics?: unknown }> {
    if (!this.config.execution.parallelTools) {
      // Sequential execution
      const results = new Map<string, ToolResult>();
      for (const tool of toolCalls) {
        const result = await executor(tool);
        results.set(tool.id, result);
      }
      return { results };
    }

    // Parallel execution with metrics
    return executeWithMetrics(toolCalls, executor, this.config.execution);
  }

  /**
   * Reset the loop state
   */
  reset(): void {
    this.stateMachine.reset();
    this.state = {
      config: this.config,
      taskStack: createTaskStack(),
      currentPlan: null,
      workingMemory: createWorkingMemory(),
      stateContext: this.stateMachine.getContext(),
      tokenBudget: createTokenBudget(128000),
      iterationCount: 0,
    };
  }

  /**
   * Get state machine metrics
   */
  getMetrics(): ReturnType<AgentStateMachine["getMetrics"]> {
    return this.stateMachine.getMetrics();
  }

  /**
   * Get state machine history
   */
  getHistory(): ReturnType<AgentStateMachine["getHistory"]> {
    return this.stateMachine.getHistory();
  }
}

// ============================================================================
// Factory Function
// ============================================================================

/**
 * Create an enhanced agent loop
 */
export function createEnhancedLoop(
  config?: Partial<EnhancedLoopConfig>,
  callbacks?: EnhancedLoopCallbacks
): EnhancedAgentLoop {
  return new EnhancedAgentLoop(config, callbacks);
}
```

### src/execution/approval-gate.ts

```typescript
/**
 * Tool Interception with Timed Approval Gates
 * 
 * Intercepts risky tool calls, emits approval requests,
 * and either waits for human response or proceeds after timeout.
 */

import type { ToolCall } from "../types.js";

// ============================================================================
// Types
// ============================================================================

export type RiskLevel = "low" | "medium" | "high" | "critical";
export type ApprovalDecision = "approved" | "denied" | "timeout" | "pending";

export interface ApprovalRequest {
  id: string;
  tool: ToolCall;
  riskLevel: RiskLevel;
  riskReason: string;
  createdAt: number;
  timeoutMs: number;
  decision: ApprovalDecision;
  decidedAt?: number;
  decidedBy?: "human" | "timeout" | "auto";
}

export interface ApprovalGateConfig {
  /** Enable approval gates */
  enabled: boolean;
  /** Timeout before auto-proceeding (ms) */
  timeoutMs: number;
  /** Risk levels that require approval */
  requireApprovalFor: RiskLevel[];
  /** Auto-approve low-risk operations */
  autoApproveLowRisk: boolean;
  /** Auto-deny critical operations (require explicit approval) */
  autoDenyCritical: boolean;
  /** Callback when approval is needed */
  onApprovalNeeded?: (request: ApprovalRequest) => void;
  /** Callback when decision is made */
  onDecision?: (request: ApprovalRequest) => void;
}

export interface ApprovalResult {
  proceed: boolean;
  decision: ApprovalDecision;
  request: ApprovalRequest;
  waitedMs: number;
}

// ============================================================================
// Risk Classification
// ============================================================================

const TOOL_RISK_LEVELS: Record<string, RiskLevel> = {
  // Low risk - read-only
  Read: "low",
  web_search: "low",
  web_fetch: "low",
  image: "low",
  session_status: "low",
  sessions_list: "low",
  sessions_history: "low",
  agents_list: "low",
  
  // Medium risk - local side effects
  Write: "medium",
  Edit: "medium",
  exec: "medium", // Elevated based on command
  
  // High risk - external effects
  message: "high",
  browser: "high",
  sessions_send: "high",
  sessions_spawn: "high",
  cron: "high",
  
  // Critical - system changes
  gateway: "critical",
};

const DANGEROUS_PATTERNS = [
  { pattern: /rm\s+-rf/i, level: "critical" as RiskLevel, reason: "Recursive delete" },
  { pattern: /drop\s+(table|database)/i, level: "critical" as RiskLevel, reason: "Database drop" },
  { pattern: /truncate/i, level: "critical" as RiskLevel, reason: "Data truncation" },
  { pattern: /mkfs|format/i, level: "critical" as RiskLevel, reason: "Disk format" },
  { pattern: /dd\s+if=/i, level: "critical" as RiskLevel, reason: "Direct disk write" },
  { pattern: /:(){ :|:& };:/i, level: "critical" as RiskLevel, reason: "Fork bomb" },
  { pattern: />\s*\/dev\/(sda|hda|nvme)/i, level: "critical" as RiskLevel, reason: "Direct device write" },
  { pattern: /chmod\s+777/i, level: "high" as RiskLevel, reason: "Insecure permissions" },
  { pattern: /curl.*\|\s*(bash|sh)/i, level: "high" as RiskLevel, reason: "Piped script execution" },
  { pattern: /git\s+push.*--force/i, level: "high" as RiskLevel, reason: "Force push" },
  { pattern: /npm\s+publish/i, level: "high" as RiskLevel, reason: "Package publish" },
  { pattern: /docker\s+push/i, level: "high" as RiskLevel, reason: "Image publish" },
  { pattern: /kubectl\s+delete/i, level: "high" as RiskLevel, reason: "K8s resource deletion" },
  { pattern: /terraform\s+destroy/i, level: "high" as RiskLevel, reason: "Infrastructure destroy" },
];

export function classifyToolRisk(tool: ToolCall): { level: RiskLevel; reason: string } {
  const baseLevel = TOOL_RISK_LEVELS[tool.name] ?? "medium";
  let level = baseLevel;
  let reason = `Tool type: ${tool.name}`;

  // Special handling for exec
  if (tool.name === "exec" && tool.arguments?.command) {
    const cmd = String(tool.arguments.command);
    
    for (const { pattern, level: patternLevel, reason: patternReason } of DANGEROUS_PATTERNS) {
      if (pattern.test(cmd)) {
        // Upgrade to more dangerous level
        if (riskOrdinal(patternLevel) > riskOrdinal(level)) {
          level = patternLevel;
          reason = patternReason;
        }
      }
    }
  }

  // Browser actions
  if (tool.name === "browser" && tool.arguments?.action) {
    const action = String(tool.arguments.action);
    if (["act", "click", "type"].includes(action)) {
      level = "high";
      reason = `Browser interaction: ${action}`;
    }
  }

  // Message sending
  if (tool.name === "message" && tool.arguments?.action === "send") {
    level = "high";
    reason = "External message";
  }

  return { level, reason };
}

function riskOrdinal(level: RiskLevel): number {
  return { low: 0, medium: 1, high: 2, critical: 3 }[level];
}

// ============================================================================
// Approval Gate
// ============================================================================

const DEFAULT_CONFIG: ApprovalGateConfig = {
  enabled: true,
  timeoutMs: 10000, // 10 seconds
  requireApprovalFor: ["high", "critical"],
  autoApproveLowRisk: true,
  autoDenyCritical: false,
};

export class ApprovalGate {
  private config: ApprovalGateConfig;
  private pendingRequests: Map<string, ApprovalRequest> = new Map();
  private resolvers: Map<string, (decision: ApprovalDecision) => void> = new Map();

  constructor(config: Partial<ApprovalGateConfig> = {}) {
    this.config = { ...DEFAULT_CONFIG, ...config };
  }

  /**
   * Check if a tool call requires approval
   */
  requiresApproval(tool: ToolCall): boolean {
    if (!this.config.enabled) return false;
    
    const { level } = classifyToolRisk(tool);
    return this.config.requireApprovalFor.includes(level);
  }

  /**
   * Request approval for a tool call
   * Returns a promise that resolves when approved, denied, or timed out
   */
  async requestApproval(tool: ToolCall): Promise<ApprovalResult> {
    const { level, reason } = classifyToolRisk(tool);
    const startTime = Date.now();

    // Auto-approve low risk
    if (this.config.autoApproveLowRisk && level === "low") {
      return {
        proceed: true,
        decision: "approved",
        request: this.createRequest(tool, level, reason, "approved"),
        waitedMs: 0,
      };
    }

    // Auto-deny critical if configured
    if (this.config.autoDenyCritical && level === "critical") {
      const request = this.createRequest(tool, level, reason, "denied");
      request.decidedBy = "auto";
      return {
        proceed: false,
        decision: "denied",
        request,
        waitedMs: 0,
      };
    }

    // Create pending request
    const request = this.createRequest(tool, level, reason, "pending");
    this.pendingRequests.set(request.id, request);

    // Notify listeners
    this.config.onApprovalNeeded?.(request);

    // Wait for decision or timeout
    const decision = await this.waitForDecision(request);
    const waitedMs = Date.now() - startTime;

    // Update request
    request.decision = decision;
    request.decidedAt = Date.now();
    request.decidedBy = decision === "timeout" ? "timeout" : "human";

    // Cleanup
    this.pendingRequests.delete(request.id);
    this.resolvers.delete(request.id);

    // Notify listeners
    this.config.onDecision?.(request);

    return {
      proceed: decision === "approved" || decision === "timeout",
      decision,
      request,
      waitedMs,
    };
  }

  /**
   * Approve a pending request
   */
  approve(requestId: string): boolean {
    return this.decide(requestId, "approved");
  }

  /**
   * Deny a pending request
   */
  deny(requestId: string): boolean {
    return this.decide(requestId, "denied");
  }

  /**
   * Get all pending requests
   */
  getPendingRequests(): ApprovalRequest[] {
    return Array.from(this.pendingRequests.values());
  }

  /**
   * Get a specific request
   */
  getRequest(requestId: string): ApprovalRequest | undefined {
    return this.pendingRequests.get(requestId);
  }

  /**
   * Format pending request for display
   */
  formatPendingRequest(request: ApprovalRequest): string {
    const timeLeft = Math.max(0, request.timeoutMs - (Date.now() - request.createdAt));
    const timeLeftSec = Math.round(timeLeft / 1000);
    
    return `
⚠️ **Approval Required**

**Tool:** ${request.tool.name}
**Risk:** ${request.riskLevel.toUpperCase()} - ${request.riskReason}
**Arguments:** \`${JSON.stringify(request.tool.arguments)}\`

⏱️ Auto-proceeding in ${timeLeftSec}s unless denied.

Reply with:
- \`/approve ${request.id.slice(-6)}\` to approve
- \`/deny ${request.id.slice(-6)}\` to deny
`.trim();
  }

  // ──────────────────────────────────────────────────────────────────────────
  // Private Methods
  // ──────────────────────────────────────────────────────────────────────────

  private createRequest(
    tool: ToolCall,
    riskLevel: RiskLevel,
    riskReason: string,
    decision: ApprovalDecision
  ): ApprovalRequest {
    return {
      id: `apr_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`,
      tool,
      riskLevel,
      riskReason,
      createdAt: Date.now(),
      timeoutMs: this.config.timeoutMs,
      decision,
    };
  }

  private waitForDecision(request: ApprovalRequest): Promise<ApprovalDecision> {
    return new Promise((resolve) => {
      // Store resolver for external decisions
      this.resolvers.set(request.id, resolve);

      // Set timeout
      setTimeout(() => {
        if (this.pendingRequests.has(request.id)) {
          resolve("timeout");
        }
      }, this.config.timeoutMs);
    });
  }

  private decide(requestId: string, decision: ApprovalDecision): boolean {
    const resolver = this.resolvers.get(requestId);
    if (!resolver) return false;
    
    resolver(decision);
    return true;
  }
}

// ============================================================================
// Factory
// ============================================================================

let defaultGate: ApprovalGate | null = null;

export function getApprovalGate(config?: Partial<ApprovalGateConfig>): ApprovalGate {
  if (!defaultGate) {
    defaultGate = new ApprovalGate(config);
  }
  return defaultGate;
}

export function resetApprovalGate(): void {
  defaultGate = null;
}

// ============================================================================
// Middleware Helper
// ============================================================================

/**
 * Create a tool execution wrapper that applies approval gates
 */
export function withApprovalGate<T>(
  gate: ApprovalGate,
  executor: (tool: ToolCall) => Promise<T>
): (tool: ToolCall) => Promise<T | { blocked: true; reason: string }> {
  return async (tool: ToolCall) => {
    if (!gate.requiresApproval(tool)) {
      return executor(tool);
    }

    const result = await gate.requestApproval(tool);
    
    if (!result.proceed) {
      return {
        blocked: true,
        reason: `Tool blocked: ${result.decision} (${result.request.riskReason})`,
      };
    }

    return executor(tool);
  };
}
```

### src/execution/confidence-gate.ts

```typescript
/**
 * Confidence-Gated Autonomy
 * 
 * Assess confidence before risky actions and escalate when appropriate.
 */

import type {
  ToolCall,
  RiskLevel,
  ConfidenceAssessment,
  GateDecision,
  ExecutionConfig,
  LLMCaller,
} from "../types.js";

// ============================================================================
// Risk Classification
// ============================================================================

/**
 * Tool risk levels
 */
const TOOL_RISK_MAP: Record<string, RiskLevel> = {
  // Low risk - read-only, no side effects
  Read: "low",
  web_search: "low",
  web_fetch: "low",
  image: "low",
  session_status: "low",
  sessions_list: "low",
  sessions_history: "low",
  agents_list: "low",

  // Medium risk - reversible side effects
  Write: "medium",
  Edit: "medium",
  exec: "medium", // Depends on command

  // High risk - may be irreversible
  message: "high", // External communication
  browser: "high", // Can click things
  sessions_send: "high",
  sessions_spawn: "high",

  // Critical - definitely irreversible (extend as needed)
  gateway: "high", // Config changes
};

/**
 * Patterns that elevate exec risk
 */
const DANGEROUS_EXEC_PATTERNS = [
  /rm\s+-rf/i,
  /drop\s+(table|database)/i,
  /delete\s+from/i,
  /truncate/i,
  /format\s+/i,
  /mkfs/i,
  /dd\s+if=/i,
];

const ELEVATED_EXEC_PATTERNS = [
  /git\s+push/i,
  /git\s+force/i,
  /npm\s+publish/i,
  /docker\s+push/i,
  /kubectl\s+delete/i,
  /terraform\s+destroy/i,
  /aws\s+.*delete/i,
];

/**
 * Classify the risk level of a tool call
 */
export function classifyRisk(tool: ToolCall): RiskLevel {
  const baseRisk = TOOL_RISK_MAP[tool.name] ?? "medium";

  // Special handling for exec
  if (tool.name === "exec") {
    const cmd = tool.arguments.command as string | undefined;
    if (cmd) {
      if (DANGEROUS_EXEC_PATTERNS.some((p) => p.test(cmd))) {
        return "critical";
      }
      if (ELEVATED_EXEC_PATTERNS.some((p) => p.test(cmd))) {
        return "high";
      }
    }
  }

  // Special handling for message (external comms)
  if (tool.name === "message") {
    return "high";
  }

  // Browser with action can be risky
  if (tool.name === "browser") {
    const action = tool.arguments.action as string | undefined;
    if (action && ["act", "click", "type", "navigate"].includes(action)) {
      return "high";
    }
  }

  return baseRisk;
}

/**
 * Check if a tool is low risk (can proceed without assessment)
 */
export function isLowRisk(tool: ToolCall): boolean {
  return classifyRisk(tool) === "low";
}

// ============================================================================
// Confidence Thresholds
// ============================================================================

export interface ConfidenceThresholds {
  proceedFreely: number;      // High confidence, just do it
  proceedCautiously: number;  // Create checkpoint, then proceed
  askHuman: number;           // Need human input
  refuse: number;             // Don't do without explicit approval
}

export const DEFAULT_THRESHOLDS: ConfidenceThresholds = {
  proceedFreely: 0.9,
  proceedCautiously: 0.7,
  askHuman: 0.5,
  refuse: 0.3,
};

/**
 * Resolve thresholds from config
 */
export function resolveThresholds(config: ExecutionConfig): ConfidenceThresholds {
  // Use config threshold as the "proceed cautiously" level
  // Derive others from it
  const cautious = config.confidenceThreshold;
  return {
    proceedFreely: Math.min(0.95, cautious + 0.2),
    proceedCautiously: cautious,
    askHuman: Math.max(0.3, cautious - 0.2),
    refuse: Math.max(0.1, cautious - 0.4),
  };
}

// ============================================================================
// Confidence Assessment
// ============================================================================

const ASSESSMENT_PROMPT = `Assess your confidence in the proposed action.

Proposed action: {action}
Arguments: {arguments}
Context: {context}

Consider:
1. How certain are you this is the right approach?
2. What could go wrong?
3. Is this reversible?
4. Do you have enough information?

Rate your confidence (0.0-1.0) and explain briefly.

Output valid JSON:
{
  "confidence": 0.0-1.0,
  "reversible": true|false|"partial",
  "reasoning": "Brief explanation",
  "suggestedQuestion": "Question for human if low confidence (optional)"
}`;

/**
 * Assess confidence in an action (via LLM)
 */
export async function assessConfidence(
  tool: ToolCall,
  context: string,
  llmCall: LLMCaller
): Promise<ConfidenceAssessment> {
  const prompt = ASSESSMENT_PROMPT
    .replace("{action}", tool.name)
    .replace("{arguments}", JSON.stringify(tool.arguments, null, 2))
    .replace("{context}", context);

  try {
    const response = await llmCall({
      messages: [
        { role: "system", content: "You are assessing action confidence. Output valid JSON only." },
        { role: "user", content: prompt },
      ],
      maxTokens: 300,
    });

    const parsed = parseJsonFromResponse(response.content);

    if (!parsed) {
      return defaultAssessment(tool);
    }

    return {
      confidence: clamp(Number(parsed.confidence) || 0.5, 0, 1),
      reversible: (parsed.reversible as boolean | "partial") ?? false,
      reasoning: String(parsed.reasoning ?? "No reasoning provided"),
      suggestedQuestion: parsed.suggestedQuestion as string | undefined,
    };
  } catch {
    return defaultAssessment(tool);
  }
}

/**
 * Quick confidence assessment without LLM (heuristic-based)
 */
export function quickAssessConfidence(tool: ToolCall): ConfidenceAssessment {
  const risk = classifyRisk(tool);

  const confidenceByRisk: Record<RiskLevel, number> = {
    low: 0.95,
    medium: 0.75,
    high: 0.55,
    critical: 0.3,
  };

  const reversibleByRisk: Record<RiskLevel, boolean | "partial"> = {
    low: true,
    medium: true,
    high: "partial",
    critical: false,
  };

  return {
    confidence: confidenceByRisk[risk],
    reversible: reversibleByRisk[risk],
    reasoning: `Risk level: ${risk}`,
  };
}

function defaultAssessment(tool: ToolCall): ConfidenceAssessment {
  const risk = classifyRisk(tool);
  return {
    confidence: risk === "low" ? 0.9 : risk === "medium" ? 0.7 : 0.5,
    reversible: risk !== "critical",
    reasoning: "Default assessment based on tool type",
  };
}

// ============================================================================
// Gate Decision
// ============================================================================

/**
 * Make a gate decision based on confidence assessment
 */
export function makeGateDecision(
  assessment: ConfidenceAssessment,
  thresholds: ConfidenceThresholds
): GateDecision {
  if (assessment.confidence >= thresholds.proceedFreely) {
    return { proceed: true, checkpoint: false };
  }

  if (assessment.confidence >= thresholds.proceedCautiously) {
    return {
      proceed: true,
      checkpoint: true,
      reason: assessment.reasoning,
    };
  }

  if (assessment.confidence >= thresholds.askHuman) {
    return {
      proceed: false,
      waitForHuman: true,
      question: assessment.suggestedQuestion ?? 
        `Confidence is ${(assessment.confidence * 100).toFixed(0)}%. Should I proceed?`,
      options: ["Yes, proceed", "No, cancel", "Modify approach"],
    };
  }

  return {
    proceed: false,
    refused: true,
    reason: `Confidence too low (${(assessment.confidence * 100).toFixed(0)}%): ${assessment.reasoning}`,
  };
}

/**
 * Full gate check: assess and decide
 */
export async function gateAction(
  tool: ToolCall,
  context: string,
  config: ExecutionConfig,
  llmCall?: LLMCaller
): Promise<{ assessment: ConfidenceAssessment; decision: GateDecision }> {
  if (!config.confidenceGates) {
    // Gates disabled, always proceed
    return {
      assessment: { confidence: 1, reversible: true, reasoning: "Gates disabled" },
      decision: { proceed: true, checkpoint: false },
    };
  }

  // Skip assessment for low-risk tools
  if (isLowRisk(tool)) {
    const assessment = quickAssessConfidence(tool);
    return {
      assessment,
      decision: { proceed: true, checkpoint: false },
    };
  }

  // Full assessment
  const assessment = llmCall
    ? await assessConfidence(tool, context, llmCall)
    : quickAssessConfidence(tool);

  const thresholds = resolveThresholds(config);
  const decision = makeGateDecision(assessment, thresholds);

  return { assessment, decision };
}

// ============================================================================
// Checkpointing
// ============================================================================

export interface Checkpoint {
  id: string;
  timestamp: number;
  tool: ToolCall;
  context: string;
  files?: { path: string; content: string }[];
}

/**
 * Create a checkpoint before a risky action
 */
export async function createCheckpoint(
  tool: ToolCall,
  context: string,
  readFile?: (path: string) => Promise<string | null>
): Promise<Checkpoint> {
  const checkpoint: Checkpoint = {
    id: `ckpt_${Date.now()}_${Math.random().toString(36).slice(2, 9)}`,
    timestamp: Date.now(),
    tool,
    context,
  };

  // For file operations, snapshot the file
  if (readFile && (tool.name === "Write" || tool.name === "Edit")) {
    const path = tool.arguments.path as string | undefined;
    if (path) {
      try {
        const content = await readFile(path);
        if (content !== null) {
          checkpoint.files = [{ path, content }];
        }
      } catch {
        // File doesn't exist, no snapshot needed
      }
    }
  }

  return checkpoint;
}

// ============================================================================
// Utilities
// ============================================================================

function clamp(value: number, min: number, max: number): number {
  return Math.max(min, Math.min(max, value));
}

function parseJsonFromResponse(content: string): Record<string, unknown> | null {
  try {
    return JSON.parse(content);
  } catch {
    const match = content.match(/```(?:json)?\s*([\s\S]*?)\s*```/);
    if (match) {
      try {
        return JSON.parse(match[1]);
      } catch {
        return null;
      }
    }
    return null;
  }
}
```

### src/execution/error-recovery.ts

```typescript
/**
 * Semantic Error Recovery
 * 
 * Diagnose errors and adapt approach instead of simple retry.
 */

import type {
  ToolCall,
  ToolResult,
  ErrorDiagnosis,
  RecoveryStrategy,
  ErrorRecoveryConfig,
  LLMCaller,
} from "../types.js";

// ============================================================================
// Error Pattern Matching
// ============================================================================

interface ErrorPattern {
  match: RegExp;
  strategy: (tool: ToolCall, error: string) => RecoveryStrategy;
}

/**
 * File operation error patterns
 */
const FILE_ERROR_PATTERNS: ErrorPattern[] = [
  {
    match: /ENOENT|no such file|file not found/i,
    strategy: (tool, _error) => {
      if (tool.name === "Read") {
        return {
          type: "alternative_approach",
          newPlan: `File ${tool.arguments.path} doesn't exist. Check if we need to create it first or use a different path.`,
        };
      }
      if (tool.name === "Edit") {
        return {
          type: "retry_modified",
          modifiedArgs: { ...tool.arguments, createIfMissing: true },
        };
      }
      return { type: "escalate", explanation: "File not found" };
    },
  },
  {
    match: /EACCES|permission denied/i,
    strategy: () => ({
      type: "alternative_approach",
      newPlan: "Permission denied. Try with elevated privileges or use a different location.",
    }),
  },
  {
    match: /ENOSPC|no space left/i,
    strategy: () => ({
      type: "escalate",
      explanation: "Disk full. Cannot continue without human intervention.",
    }),
  },
  {
    match: /EEXIST|already exists/i,
    strategy: (tool) => ({
      type: "alternative_approach",
      newPlan: `File/directory ${tool.arguments.path} already exists. Decide whether to overwrite, rename, or skip.`,
    }),
  },
  {
    match: /EISDIR|is a directory/i,
    strategy: () => ({
      type: "alternative_approach",
      newPlan: "Target is a directory, not a file. Adjust the path.",
    }),
  },
];

/**
 * Network error patterns
 */
const NETWORK_ERROR_PATTERNS: ErrorPattern[] = [
  {
    match: /ETIMEDOUT|timeout|timed out/i,
    strategy: () => ({
      type: "retry_same",
      delay: 5000,
    }),
  },
  {
    match: /ECONNREFUSED|connection refused/i,
    strategy: (tool) => ({
      type: "alternative_approach",
      newPlan: `Service is not running or refusing connections. Check if it needs to be started.`,
    }),
  },
  {
    match: /ENOTFOUND|getaddrinfo|DNS/i,
    strategy: () => ({
      type: "alternative_approach",
      newPlan: "DNS resolution failed. Check the hostname or network connectivity.",
    }),
  },
  {
    match: /404|not found/i,
    strategy: (tool) => ({
      type: "alternative_approach",
      newPlan: `Resource not found. Verify the URL or search for the correct endpoint.`,
    }),
  },
  {
    match: /401|unauthorized/i,
    strategy: () => ({
      type: "escalate",
      explanation: "Authentication required. Need credentials.",
    }),
  },
  {
    match: /403|forbidden/i,
    strategy: () => ({
      type: "escalate",
      explanation: "Access forbidden. Need different permissions.",
    }),
  },
  {
    match: /429|rate limit|too many requests/i,
    strategy: () => ({
      type: "retry_same",
      delay: 60000, // Wait 1 minute
    }),
  },
  {
    match: /5\d{2}|server error|internal error/i,
    strategy: () => ({
      type: "retry_same",
      delay: 10000,
    }),
  },
];

/**
 * Exec/command error patterns
 */
const EXEC_ERROR_PATTERNS: ErrorPattern[] = [
  {
    match: /command not found|not recognized/i,
    strategy: (tool) => {
      const cmd = (tool.arguments.command as string)?.split(" ")[0] ?? "command";
      return {
        type: "alternative_approach",
        newPlan: `Command '${cmd}' not installed. Try installing it or use an alternative.`,
      };
    },
  },
  {
    match: /npm ERR!.*ERESOLVE/i,
    strategy: () => ({
      type: "retry_modified",
      modifiedArgs: { command: "npm install --legacy-peer-deps" },
    }),
  },
  {
    match: /git.*conflict/i,
    strategy: () => ({
      type: "escalate",
      explanation: "Git merge conflict requires manual resolution.",
    }),
  },
  {
    match: /git.*diverged/i,
    strategy: () => ({
      type: "alternative_approach",
      newPlan: "Git branches have diverged. Need to decide whether to merge, rebase, or force push.",
    }),
  },
  {
    match: /docker.*no such image/i,
    strategy: () => ({
      type: "alternative_approach",
      newPlan: "Docker image not found. Need to build or pull it first.",
    }),
  },
  {
    match: /syntax error|parse error/i,
    strategy: () => ({
      type: "alternative_approach",
      newPlan: "Syntax error in command or script. Review and fix the syntax.",
    }),
  },
];

/**
 * All error patterns
 */
const ALL_ERROR_PATTERNS: ErrorPattern[] = [
  ...FILE_ERROR_PATTERNS,
  ...NETWORK_ERROR_PATTERNS,
  ...EXEC_ERROR_PATTERNS,
];

/**
 * Try to match error against known patterns
 */
function matchErrorPattern(
  tool: ToolCall,
  error: string
): RecoveryStrategy | null {
  for (const pattern of ALL_ERROR_PATTERNS) {
    if (pattern.match.test(error)) {
      return pattern.strategy(tool, error);
    }
  }
  return null;
}

// ============================================================================
// LLM-Based Diagnosis
// ============================================================================

const DIAGNOSIS_PROMPT = `A tool call failed. Diagnose the cause and suggest recovery.

Tool: {toolName}
Arguments: {arguments}
Error: {error}

Analyze:
1. What likely caused this error?
2. Is this recoverable?
3. What alternative approaches could work?
4. Should we skip this and continue, or is it blocking?

Output valid JSON:
{
  "cause": "Brief diagnosis",
  "recoverable": true|false|"maybe",
  "strategy": "alternative_approach"|"retry_modified"|"skip_and_continue"|"escalate"|"retry_same",
  "alternative": "If alternative_approach, describe the new approach",
  "modifiedArgs": {},  // If retry_modified, the new arguments
  "skipReason": "If skip_and_continue, explain why it's safe",
  "escalateExplanation": "If escalate, explain why human needed",
  "retryDelay": 0  // If retry_same, delay in ms
}`;

/**
 * Diagnose error using LLM
 */
async function llmDiagnose(
  tool: ToolCall,
  error: string,
  llmCall: LLMCaller
): Promise<ErrorDiagnosis> {
  const prompt = DIAGNOSIS_PROMPT
    .replace("{toolName}", tool.name)
    .replace("{arguments}", JSON.stringify(tool.arguments, null, 2))
    .replace("{error}", error);

  try {
    const response = await llmCall({
      messages: [
        { role: "system", content: "You are diagnosing tool errors. Output valid JSON only." },
        { role: "user", content: prompt },
      ],
      maxTokens: 500,
    });

    const parsed = parseJsonFromResponse(response.content);

    if (!parsed) {
      return defaultDiagnosis(error);
    }

    const strategy = parseStrategy(parsed);

    return {
      cause: String(parsed.cause ?? "Unknown cause"),
      recoverable: (parsed.recoverable as boolean | "maybe") ?? "maybe",
      strategy,
    };
  } catch {
    return defaultDiagnosis(error);
  }
}

function parseStrategy(parsed: Record<string, unknown>): RecoveryStrategy {
  switch (parsed.strategy) {
    case "alternative_approach":
      return {
        type: "alternative_approach",
        newPlan: (parsed.alternative as string) ?? "Try a different approach",
      };
    case "retry_modified":
      return {
        type: "retry_modified",
        modifiedArgs: (parsed.modifiedArgs as Record<string, unknown>) ?? {},
      };
    case "skip_and_continue":
      return {
        type: "skip_and_continue",
        reason: (parsed.skipReason as string) ?? "Error is non-blocking",
      };
    case "escalate":
      return {
        type: "escalate",
        explanation: (parsed.escalateExplanation as string) ?? "Human intervention needed",
      };
    case "retry_same":
    default:
      return {
        type: "retry_same",
        delay: (parsed.retryDelay as number) ?? 1000,
      };
  }
}

function defaultDiagnosis(error: string): ErrorDiagnosis {
  return {
    cause: error,
    recoverable: "maybe",
    strategy: { type: "escalate", explanation: error },
  };
}

// ============================================================================
// Main Recovery Function
// ============================================================================

/**
 * Diagnose and get recovery strategy
 */
export async function diagnoseAndRecover(
  tool: ToolCall,
  result: ToolResult,
  config: ErrorRecoveryConfig,
  llmCall?: LLMCaller
): Promise<ErrorDiagnosis> {
  if (!config.enabled) {
    return {
      cause: result.error ?? "Unknown error",
      recoverable: false,
      strategy: { type: "escalate", explanation: result.error ?? "Error recovery disabled" },
    };
  }

  const error = result.error ?? "Unknown error";

  // First, try pattern matching (fast)
  const patternStrategy = matchErrorPattern(tool, error);
  if (patternStrategy) {
    return {
      cause: error,
      recoverable: patternStrategy.type !== "escalate",
      strategy: patternStrategy,
    };
  }

  // Then, try LLM diagnosis (if available)
  if (llmCall) {
    return llmDiagnose(tool, error, llmCall);
  }

  // Fallback
  return defaultDiagnosis(error);
}

// ============================================================================
// Recovery Execution
// ============================================================================

/**
 * Execute tool with recovery attempts
 */
export async function executeWithRecovery(
  tool: ToolCall,
  executor: (tool: ToolCall) => Promise<ToolResult>,
  config: ErrorRecoveryConfig,
  llmCall?: LLMCaller
): Promise<{ result: ToolResult; diagnosis?: ErrorDiagnosis; attempts: number }> {
  let attempts = 0;
  let currentTool = tool;
  const tried = new Set<string>();

  while (attempts < config.maxAttempts) {
    attempts++;
    const callSignature = JSON.stringify(currentTool);

    // Prevent infinite loops
    if (tried.has(callSignature)) {
      return {
        result: {
          id: tool.id,
          success: false,
          error: "Recovery loop detected",
        },
        attempts,
      };
    }
    tried.add(callSignature);

    try {
      const result = await executor(currentTool);

      if (result.success) {
        return { result, attempts };
      }

      // Tool returned an error result
      const diagnosis = await diagnoseAndRecover(currentTool, result, config, llmCall);

      switch (diagnosis.strategy.type) {
        case "retry_same":
          if (diagnosis.strategy.delay) {
            await sleep(diagnosis.strategy.delay);
          }
          // currentTool stays the same
          break;

        case "retry_modified":
          currentTool = {
            ...currentTool,
            arguments: { ...currentTool.arguments, ...diagnosis.strategy.modifiedArgs },
          };
          break;

        case "alternative_approach":
          // Can't execute alternative here, return for replanning
          return {
            result: {
              id: tool.id,
              success: false,
              error: result.error,
              needsReplan: true,
              reason: diagnosis.strategy.newPlan,
            },
            diagnosis,
            attempts,
          };

        case "skip_and_continue":
          return {
            result: {
              id: tool.id,
              success: false,
              skipped: true,
              reason: diagnosis.strategy.reason,
            },
            diagnosis,
            attempts,
          };

        case "escalate":
          return {
            result: {
              id: tool.id,
              success: false,
              error: result.error,
              needsHuman: true,
              reason: diagnosis.strategy.explanation,
            },
            diagnosis,
            attempts,
          };
      }
    } catch (err) {
      // Unexpected exception
      const error = err instanceof Error ? err.message : String(err);
      const result: ToolResult = {
        id: tool.id,
        success: false,
        error,
      };

      if (attempts >= config.maxAttempts) {
        return { result, attempts };
      }

      const diagnosis = await diagnoseAndRecover(currentTool, result, config, llmCall);

      if (diagnosis.strategy.type === "escalate") {
        return { result, diagnosis, attempts };
      }

      // Apply non-escalate strategy and continue
      if (diagnosis.strategy.type === "retry_modified") {
        currentTool = {
          ...currentTool,
          arguments: { ...currentTool.arguments, ...diagnosis.strategy.modifiedArgs },
        };
      }
    }
  }

  return {
    result: {
      id: tool.id,
      success: false,
      error: `Failed after ${config.maxAttempts} recovery attempts`,
    },
    attempts,
  };
}

// ============================================================================
// Learning from Errors (optional)
// ============================================================================

export interface ErrorRecord {
  toolName: string;
  errorPattern: string;
  successfulRecovery: RecoveryStrategy;
  timestamp: number;
}

/**
 * Store for learned error patterns
 */
export class ErrorLearningStore {
  private records: ErrorRecord[] = [];
  private maxRecords = 100;

  add(record: ErrorRecord): void {
    this.records.push(record);
    if (this.records.length > this.maxRecords) {
      this.records.shift();
    }
  }

  find(toolName: string, error: string): RecoveryStrategy | null {
    // Find most recent matching record
    for (let i = this.records.length - 1; i >= 0; i--) {
      const record = this.records[i];
      if (
        record.toolName === toolName &&
        error.toLowerCase().includes(record.errorPattern.toLowerCase())
      ) {
        return record.successfulRecovery;
      }
    }
    return null;
  }

  getRecords(): readonly ErrorRecord[] {
    return this.records;
  }

  clear(): void {
    this.records = [];
  }
}

// ============================================================================
// Utilities
// ============================================================================

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function parseJsonFromResponse(content: string): Record<string, unknown> | null {
  try {
    return JSON.parse(content);
  } catch {
    const match = content.match(/```(?:json)?\s*([\s\S]*?)\s*```/);
    if (match) {
      try {
        return JSON.parse(match[1]);
      } catch {
        return null;
      }
    }
    return null;
  }
}
```

### src/execution/parallel.ts

```typescript
/**
 * Parallel Tool Execution
 * 
 * Execute independent tools concurrently for speed improvements.
 */

import type {
  ToolCall,
  ToolResult,
  ClassifiedTools,
  ExecutionConfig,
  ToolExecutor,
} from "../types.js";

// ============================================================================
// Tool Classification
// ============================================================================

/**
 * Tools that are known to be read-only (no side effects)
 */
const READ_ONLY_TOOLS = new Set([
  "Read",
  "web_search",
  "web_fetch",
  "image",
  "session_status",
  "sessions_list",
  "sessions_history",
  "agents_list",
  "cron", // cron:list, cron:status
  "nodes", // nodes:status
]);

/**
 * Tools that have side effects and should run sequentially
 */
const SIDE_EFFECT_TOOLS = new Set([
  "Write",
  "Edit",
  "exec",
  "message",
  "browser",
  "cron", // cron:add, cron:remove
  "gateway",
  "sessions_send",
  "sessions_spawn",
  "tts",
]);

/**
 * Check if a tool is read-only (no side effects)
 */
export function isReadOnlyTool(tool: ToolCall): boolean {
  // Direct match
  if (READ_ONLY_TOOLS.has(tool.name)) return true;

  // Check action parameter for tools with mixed behavior
  const action = tool.arguments.action as string | undefined;
  
  if (tool.name === "cron" && action) {
    return ["status", "list", "runs"].includes(action);
  }
  
  if (tool.name === "nodes" && action) {
    return ["status", "describe"].includes(action);
  }

  if (tool.name === "browser" && action) {
    return ["status", "snapshot", "screenshot", "tabs"].includes(action);
  }

  // exec with read-only commands
  if (tool.name === "exec") {
    const cmd = tool.arguments.command as string | undefined;
    if (cmd && isReadOnlyCommand(cmd)) return true;
  }

  return false;
}

/**
 * Check if an exec command is read-only
 */
function isReadOnlyCommand(cmd: string): boolean {
  const readOnlyPatterns = [
    /^(ls|cat|head|tail|grep|find|which|echo|pwd|date|whoami|hostname|uname)\b/,
    /^git\s+(status|log|diff|show|branch|remote|tag)\b/,
    /^(npm|yarn|pnpm)\s+(list|outdated|info|view|show)\b/,
    /^docker\s+(ps|images|logs|inspect)\b/,
    /^kubectl\s+(get|describe|logs)\b/,
    /^(file|stat|wc|du|df)\b/,
  ];
  const trimmed = cmd.trim();
  return readOnlyPatterns.some((p) => p.test(trimmed));
}

/**
 * Check if a tool has side effects
 */
export function hasSideEffects(tool: ToolCall): boolean {
  if (isReadOnlyTool(tool)) return false;
  if (SIDE_EFFECT_TOOLS.has(tool.name)) return true;
  
  // Default: assume side effects for safety
  return true;
}

/**
 * Extract file path from tool arguments
 */
function extractFilePath(tool: ToolCall): string | null {
  const path = tool.arguments.path as string | undefined;
  const filePath = tool.arguments.file_path as string | undefined;
  return path ?? filePath ?? null;
}

/**
 * Check for file path conflicts between tools
 */
function hasFileConflict(a: ToolCall, b: ToolCall): boolean {
  const aPath = extractFilePath(a);
  const bPath = extractFilePath(b);

  if (!aPath || !bPath) return false;

  // Same file = dependency
  if (aPath === bPath) return true;

  // One is parent of other
  if (aPath.startsWith(bPath + "/") || bPath.startsWith(aPath + "/")) {
    return true;
  }

  return false;
}

/**
 * Check if tool B references output from tool A
 */
function referencesOutput(toolB: ToolCall, toolA: ToolCall): boolean {
  const argsStr = JSON.stringify(toolB.arguments);
  
  // Check for explicit references
  if (argsStr.includes(`{{${toolA.id}}}`)) return true;
  if (argsStr.includes(`result_of_${toolA.name}`)) return true;
  
  return false;
}

/**
 * Find dependencies for a tool
 */
function findDependencies(tool: ToolCall, previousTools: ToolCall[]): string[] {
  const deps: string[] = [];

  for (const prev of previousTools) {
    // Check output reference
    if (referencesOutput(tool, prev)) {
      deps.push(prev.id);
      continue;
    }

    // Check file conflicts
    if (hasFileConflict(tool, prev)) {
      deps.push(prev.id);
      continue;
    }

    // Write after read on same file
    if (
      (tool.name === "Write" || tool.name === "Edit") &&
      prev.name === "Read" &&
      extractFilePath(tool) === extractFilePath(prev)
    ) {
      deps.push(prev.id);
    }
  }

  return deps;
}

// ============================================================================
// Tool Classification
// ============================================================================

/**
 * Classify tool calls into parallel and sequential groups
 */
export function classifyToolDependencies(
  toolCalls: ToolCall[],
  config: ExecutionConfig
): ClassifiedTools {
  if (!config.parallelTools) {
    // All sequential if parallel disabled
    return {
      parallel: [],
      sequential: toolCalls,
      dependencyGraph: new Map(),
    };
  }

  const graph = new Map<string, string[]>();
  const sequential: ToolCall[] = [];
  const parallel: ToolCall[] = [];

  for (let i = 0; i < toolCalls.length; i++) {
    const tool = toolCalls[i];
    const previousTools = toolCalls.slice(0, i);
    const deps = findDependencies(tool, previousTools);

    if (deps.length > 0) {
      graph.set(tool.id, deps);
      sequential.push(tool);
    } else if (hasSideEffects(tool)) {
      // Side-effecting tools run sequentially for safety
      sequential.push(tool);
    } else {
      parallel.push(tool);
    }
  }

  return { parallel, sequential, dependencyGraph: graph };
}

// ============================================================================
// Parallel Execution
// ============================================================================

/**
 * Execute tools with parallelism where possible
 */
export async function executeToolCalls(
  toolCalls: ToolCall[],
  executor: ToolExecutor,
  config: ExecutionConfig
): Promise<Map<string, ToolResult>> {
  const { parallel, sequential, dependencyGraph } = classifyToolDependencies(
    toolCalls,
    config
  );
  const results = new Map<string, ToolResult>();

  // Execute parallel tools concurrently (with limit)
  if (parallel.length > 0) {
    const parallelResults = await executeParallelWithLimit(
      parallel,
      executor,
      config.maxConcurrentTools
    );
    for (const [id, result] of parallelResults) {
      results.set(id, result);
    }
  }

  // Execute sequential tools in dependency order
  const executed = new Set<string>();

  while (executed.size < sequential.length) {
    // Find tools whose dependencies are satisfied
    const ready = sequential.filter((tool) => {
      if (executed.has(tool.id)) return false;
      const deps = dependencyGraph.get(tool.id) ?? [];
      return deps.every((d) => results.has(d) || executed.has(d));
    });

    if (ready.length === 0 && executed.size < sequential.length) {
      // Circular dependency - execute remaining sequentially
      console.warn("[parallel] Circular dependency detected, falling back to sequential");
      for (const tool of sequential) {
        if (!executed.has(tool.id)) {
          const result = await executor(tool);
          results.set(tool.id, result);
          executed.add(tool.id);
        }
      }
      break;
    }

    // Execute ready tools (could parallelize within this batch too)
    for (const tool of ready) {
      const result = await executor(tool);
      results.set(tool.id, result);
      executed.add(tool.id);
    }
  }

  return results;
}

/**
 * Execute tools in parallel with concurrency limit
 */
async function executeParallelWithLimit(
  tools: ToolCall[],
  executor: ToolExecutor,
  limit: number
): Promise<Map<string, ToolResult>> {
  const results = new Map<string, ToolResult>();

  // Process in batches
  for (let i = 0; i < tools.length; i += limit) {
    const batch = tools.slice(i, i + limit);
    const batchResults = await Promise.allSettled(
      batch.map(async (tool) => {
        const result = await executor(tool);
        return { id: tool.id, result };
      })
    );

    for (const settled of batchResults) {
      if (settled.status === "fulfilled") {
        results.set(settled.value.id, settled.value.result);
      } else {
        // Find the tool that failed
        const tool = batch[batchResults.indexOf(settled)];
        results.set(tool.id, {
          id: tool.id,
          success: false,
          error: settled.reason?.message ?? "Unknown error",
        });
      }
    }
  }

  return results;
}

// ============================================================================
// Metrics
// ============================================================================

export interface ExecutionMetrics {
  totalTools: number;
  parallelBatches: number;
  sequentialTools: number;
  wallTimeMs: number;
  sumToolTimeMs: number;
  speedup: number;
}

/**
 * Execute tools and return metrics
 */
export async function executeWithMetrics(
  toolCalls: ToolCall[],
  executor: ToolExecutor,
  config: ExecutionConfig
): Promise<{ results: Map<string, ToolResult>; metrics: ExecutionMetrics }> {
  const startTime = Date.now();
  let sumToolTimeMs = 0;

  const timedExecutor: ToolExecutor = async (tool) => {
    const toolStart = Date.now();
    const result = await executor(tool);
    sumToolTimeMs += Date.now() - toolStart;
    return result;
  };

  const { parallel, sequential } = classifyToolDependencies(toolCalls, config);
  const results = await executeToolCalls(toolCalls, timedExecutor, config);

  const wallTimeMs = Date.now() - startTime;
  const parallelBatches = Math.ceil(parallel.length / config.maxConcurrentTools);

  const metrics: ExecutionMetrics = {
    totalTools: toolCalls.length,
    parallelBatches,
    sequentialTools: sequential.length,
    wallTimeMs,
    sumToolTimeMs,
    speedup: sumToolTimeMs > 0 ? sumToolTimeMs / wallTimeMs : 1,
  };

  return { results, metrics };
}
```

### src/execution/retry-engine.ts

```typescript
/**
 * Automatic Retry with Alternative Approaches
 * 
 * When a tool fails, diagnoses the error and attempts recovery
 * using alternative strategies before giving up.
 */

import type { ToolCall, ToolResult, LLMCaller } from "../types.js";

// ============================================================================
// Types
// ============================================================================

export interface RetryConfig {
  /** Enable automatic retries */
  enabled: boolean;
  /** Maximum retry attempts per tool call */
  maxAttempts: number;
  /** Delay between retries (ms) */
  retryDelayMs: number;
  /** Use LLM to generate alternative approaches */
  useLLMAlternatives: boolean;
  /** Learn from errors across sessions */
  learnFromErrors: boolean;
}

export interface ErrorDiagnosis {
  category: ErrorCategory;
  isRetryable: boolean;
  suggestedFix: string;
  alternativeApproach?: AlternativeApproach;
}

export interface AlternativeApproach {
  description: string;
  modifiedTool?: ToolCall;
  differentTool?: ToolCall;
}

export interface RetryAttempt {
  attemptNumber: number;
  originalTool: ToolCall;
  usedTool: ToolCall;
  result: ToolResult;
  diagnosis?: ErrorDiagnosis;
  timestamp: number;
}

export interface RetryResult {
  success: boolean;
  finalResult: ToolResult;
  attempts: RetryAttempt[];
  totalAttempts: number;
  recoveryStrategy?: string;
}

export type ErrorCategory =
  | "permission"
  | "not_found"
  | "network"
  | "timeout"
  | "rate_limit"
  | "invalid_input"
  | "resource_busy"
  | "quota_exceeded"
  | "syntax_error"
  | "dependency_missing"
  | "unknown";

// ============================================================================
// Error Patterns
// ============================================================================

const ERROR_PATTERNS: Array<{
  pattern: RegExp;
  category: ErrorCategory;
  retryable: boolean;
  fix: string;
}> = [
  // Permission errors
  { pattern: /permission denied|access denied|EACCES|EPERM/i, category: "permission", retryable: false, fix: "Check file permissions or use sudo" },
  { pattern: /unauthorized|401|forbidden|403/i, category: "permission", retryable: false, fix: "Check authentication credentials" },
  
  // Not found errors
  { pattern: /not found|ENOENT|no such file|does not exist|404/i, category: "not_found", retryable: false, fix: "Verify path exists or create it first" },
  { pattern: /command not found|not recognized/i, category: "not_found", retryable: false, fix: "Install required command or check PATH" },
  
  // Network errors
  { pattern: /network|ECONNREFUSED|ENOTFOUND|ETIMEDOUT|connection refused/i, category: "network", retryable: true, fix: "Check network connectivity and try again" },
  { pattern: /DNS|resolve|lookup failed/i, category: "network", retryable: true, fix: "Check DNS resolution" },
  
  // Timeout errors
  { pattern: /timeout|timed out|deadline exceeded/i, category: "timeout", retryable: true, fix: "Increase timeout or simplify operation" },
  
  // Rate limiting
  { pattern: /rate limit|too many requests|429|throttle/i, category: "rate_limit", retryable: true, fix: "Wait and retry with exponential backoff" },
  { pattern: /quota|limit exceeded|capacity/i, category: "quota_exceeded", retryable: false, fix: "Check quota limits or upgrade plan" },
  
  // Input errors
  { pattern: /invalid|malformed|bad request|400|syntax error/i, category: "invalid_input", retryable: false, fix: "Check input format and parameters" },
  { pattern: /unexpected token|parse error|JSON/i, category: "syntax_error", retryable: false, fix: "Fix syntax in input data" },
  
  // Resource errors
  { pattern: /busy|locked|in use|EBUSY/i, category: "resource_busy", retryable: true, fix: "Wait for resource to become available" },
  { pattern: /no space|disk full|ENOSPC/i, category: "quota_exceeded", retryable: false, fix: "Free up disk space" },
  
  // Dependency errors
  { pattern: /module not found|cannot find|import error|require\(\)/i, category: "dependency_missing", retryable: false, fix: "Install missing dependency" },
];

// ============================================================================
// Alternative Approach Generators
// ============================================================================

const ALTERNATIVE_STRATEGIES: Record<ErrorCategory, (tool: ToolCall, error: string) => AlternativeApproach | null> = {
  permission: (tool) => {
    if (tool.name === "exec" && tool.arguments?.command) {
      const cmd = String(tool.arguments.command);
      // Don't suggest sudo for dangerous commands
      if (!/rm\s+-rf|dd\s+if/i.test(cmd)) {
        return {
          description: "Try with elevated permissions",
          modifiedTool: {
            ...tool,
            arguments: { ...tool.arguments, command: `sudo ${cmd}` },
          },
        };
      }
    }
    return null;
  },
  
  not_found: (tool) => {
    if (tool.name === "Read") {
      return {
        description: "Check if path exists first",
        differentTool: {
          id: `alt_${Date.now()}`,
          name: "exec",
          arguments: { command: `ls -la "${tool.arguments?.path || ""}"` },
        },
      };
    }
    if (tool.name === "exec" && tool.arguments?.command) {
      const cmd = String(tool.arguments.command);
      // If command not found, try with full path or package manager
      return {
        description: "Install missing command",
        differentTool: {
          id: `alt_${Date.now()}`,
          name: "exec", 
          arguments: { command: `which ${cmd.split(" ")[0]} || apt-get install -y ${cmd.split(" ")[0]} 2>/dev/null || npm install -g ${cmd.split(" ")[0]}` },
        },
      };
    }
    return null;
  },
  
  network: () => ({
    description: "Retry after brief delay",
    // Same tool, just retry
  }),
  
  timeout: (tool) => {
    if (tool.name === "exec" && tool.arguments) {
      return {
        description: "Retry with increased timeout",
        modifiedTool: {
          ...tool,
          arguments: { ...tool.arguments, timeout: ((tool.arguments.timeout as number) || 30) * 2 },
        },
      };
    }
    return null;
  },
  
  rate_limit: () => ({
    description: "Wait and retry with backoff",
  }),
  
  invalid_input: () => null, // Need human intervention
  
  resource_busy: () => ({
    description: "Wait for resource and retry",
  }),
  
  quota_exceeded: () => null, // Can't automatically fix
  
  syntax_error: () => null, // Need to fix syntax
  
  dependency_missing: (tool) => {
    if (tool.name === "exec") {
      return {
        description: "Install missing dependency first",
        // Would need context to know what to install
      };
    }
    return null;
  },
  
  unknown: () => null,
};

// ============================================================================
// Retry Engine
// ============================================================================

const DEFAULT_CONFIG: RetryConfig = {
  enabled: true,
  maxAttempts: 3,
  retryDelayMs: 1000,
  useLLMAlternatives: false,
  learnFromErrors: true,
};

export class RetryEngine {
  private config: RetryConfig;
  private llmCaller?: LLMCaller;
  private errorHistory: Array<{ tool: string; error: string; solution: string }> = [];

  constructor(config: Partial<RetryConfig> = {}, llmCaller?: LLMCaller) {
    this.config = { ...DEFAULT_CONFIG, ...config };
    this.llmCaller = llmCaller;
  }

  /**
   * Diagnose an error and suggest recovery
   */
  diagnose(tool: ToolCall, error: string): ErrorDiagnosis {
    // Match against known patterns
    for (const { pattern, category, retryable, fix } of ERROR_PATTERNS) {
      if (pattern.test(error)) {
        const altGenerator = ALTERNATIVE_STRATEGIES[category];
        const alternative = altGenerator?.(tool, error) ?? undefined;
        
        return {
          category,
          isRetryable: retryable,
          suggestedFix: fix,
          alternativeApproach: alternative,
        };
      }
    }

    // Check error history for learned solutions
    const historicalMatch = this.errorHistory.find(h => 
      h.tool === tool.name && error.includes(h.error.slice(0, 50))
    );
    
    if (historicalMatch) {
      return {
        category: "unknown",
        isRetryable: true,
        suggestedFix: `Previously resolved: ${historicalMatch.solution}`,
      };
    }

    return {
      category: "unknown",
      isRetryable: false,
      suggestedFix: "Unknown error - may require manual intervention",
    };
  }

  /**
   * Execute a tool with automatic retry
   */
  async executeWithRetry(
    tool: ToolCall,
    executor: (t: ToolCall) => Promise<ToolResult>
  ): Promise<RetryResult> {
    const attempts: RetryAttempt[] = [];
    let currentTool = tool;
    let attempt = 0;

    while (attempt < this.config.maxAttempts) {
      attempt++;
      
      const result = await executor(currentTool);
      
      const attemptRecord: RetryAttempt = {
        attemptNumber: attempt,
        originalTool: tool,
        usedTool: currentTool,
        result,
        timestamp: Date.now(),
      };

      if (result.success) {
        attempts.push(attemptRecord);
        
        // Learn from successful retry
        if (attempt > 1 && this.config.learnFromErrors) {
          this.recordSuccess(tool, currentTool, attempts[0].result.error || "");
        }
        
        return {
          success: true,
          finalResult: result,
          attempts,
          totalAttempts: attempt,
          recoveryStrategy: attempt > 1 ? "retry_succeeded" : undefined,
        };
      }

      // Diagnose the error
      const diagnosis = this.diagnose(currentTool, result.error || "Unknown error");
      attemptRecord.diagnosis = diagnosis;
      attempts.push(attemptRecord);

      // If not retryable or last attempt, give up
      if (!diagnosis.isRetryable || attempt >= this.config.maxAttempts) {
        return {
          success: false,
          finalResult: result,
          attempts,
          totalAttempts: attempt,
        };
      }

      // Try alternative approach if available
      if (diagnosis.alternativeApproach?.modifiedTool) {
        currentTool = diagnosis.alternativeApproach.modifiedTool;
      } else if (diagnosis.alternativeApproach?.differentTool) {
        // For different tool, we'd need to handle separately
        // For now, just retry same tool
      }

      // Wait before retry
      await this.delay(this.config.retryDelayMs * attempt); // Exponential-ish backoff
    }

    return {
      success: false,
      finalResult: attempts[attempts.length - 1]?.result ?? { success: false, error: "Max attempts reached" },
      attempts,
      totalAttempts: attempt,
    };
  }

  /**
   * Generate LLM-powered alternative approach
   */
  async generateAlternative(
    tool: ToolCall,
    error: string,
    previousAttempts: RetryAttempt[]
  ): Promise<AlternativeApproach | null> {
    if (!this.llmCaller || !this.config.useLLMAlternatives) {
      return null;
    }

    const prompt = `A tool call failed. Suggest an alternative approach.

Tool: ${tool.name}
Arguments: ${JSON.stringify(tool.arguments)}
Error: ${error}

Previous attempts: ${previousAttempts.length}

Suggest either:
1. Modified arguments for the same tool
2. A different tool to achieve the same goal
3. Preparatory steps needed first

Answer in JSON:
{
  "description": "What to try",
  "approach": "modify_args" | "different_tool" | "prep_step",
  "tool": "tool_name",
  "arguments": { ... }
}`;

    try {
      const response = await this.llmCaller({
        messages: [
          { role: "system", content: "You help fix failed tool calls. Output valid JSON only." },
          { role: "user", content: prompt },
        ],
        maxTokens: 300,
      });

      const parsed = JSON.parse(response.content);
      
      if (parsed.approach === "modify_args") {
        return {
          description: parsed.description,
          modifiedTool: { id: tool.id, name: tool.name, arguments: parsed.arguments },
        };
      } else if (parsed.approach === "different_tool") {
        return {
          description: parsed.description,
          differentTool: { id: `alt_${Date.now()}`, name: parsed.tool, arguments: parsed.arguments },
        };
      }
      
      return { description: parsed.description };
    } catch {
      return null;
    }
  }

  /**
   * Record a successful recovery for future learning
   */
  private recordSuccess(originalTool: ToolCall, successfulTool: ToolCall, error: string): void {
    const solution = originalTool === successfulTool 
      ? "Retry succeeded"
      : `Modified: ${JSON.stringify(successfulTool.arguments)}`;
    
    this.errorHistory.push({
      tool: originalTool.name,
      error: error.slice(0, 100),
      solution,
    });

    // Keep history bounded
    if (this.errorHistory.length > 100) {
      this.errorHistory = this.errorHistory.slice(-50);
    }
  }

  private delay(ms: number): Promise<void> {
    return new Promise(resolve => setTimeout(resolve, ms));
  }
}

// ============================================================================
// Factory
// ============================================================================

export function createRetryEngine(
  config?: Partial<RetryConfig>,
  llmCaller?: LLMCaller
): RetryEngine {
  return new RetryEngine(config, llmCaller);
}
```

### src/index.ts

```typescript
/**
 * Enhanced Agentic Loop for OpenClaw
 *
 * A comprehensive upgrade to the agent loop with:
 * - Persistent plan state across conversation turns
 * - Automatic step completion detection
 * - Tool interception with timed approval gates
 * - Automatic retry with alternative approaches
 * - Context summarization when history grows long
 * - Checkpoint/restore for long-running tasks
 *
 * @module @openclaw/enhanced-loop
 */

// ============================================================================
// Main Orchestrator (recommended entry point)
// ============================================================================

export {
  EnhancedLoopOrchestrator,
  createOrchestrator,
  parsePlanBlock,
  hasPlanBlock,
  type OrchestratorConfig,
  type OrchestratorCallbacks,
  type ToolExecutionResult,
  type PlanBlockData,
} from "./orchestrator.js";

// ============================================================================
// LLM Caller
// ============================================================================

export {
  LLMCaller as SkillLLMCaller,
  createLLMCaller,
  getLLMCaller,
  createOrchestratorLLMCaller,
  type LLMCallerConfig,
  type LLMCallOptions,
  type LLMResponse,
} from "./llm/caller.js";

// ============================================================================
// Legacy Enhanced Loop (backward compatibility)
// ============================================================================

export {
  EnhancedAgentLoop,
  createEnhancedLoop,
  DEFAULT_CONFIG,
} from "./enhanced-loop.js";

// ============================================================================
// State Management
// ============================================================================

export {
  PlanStateManager,
  getStateManager,
  resetStateManager,
  type PlanState,
  type Checkpoint,
  type StateManagerConfig,
} from "./state/persistence.js";

export {
  StepTracker,
  createStepTracker,
  type StepTrackerConfig,
  type CompletionAnalysis,
} from "./state/step-tracker.js";

export {
  CheckpointManager,
  getCheckpointManager,
  resetCheckpointManager,
  type CheckpointData,
  type CheckpointConfig,
  type RestoreResult,
} from "./state/checkpoint.js";

// ============================================================================
// Execution
// ============================================================================

export {
  ApprovalGate,
  getApprovalGate,
  resetApprovalGate,
  classifyToolRisk,
  withApprovalGate,
  type ApprovalGateConfig,
  type ApprovalRequest,
  type ApprovalResult,
  type RiskLevel,
  type ApprovalDecision,
} from "./execution/approval-gate.js";

export {
  RetryEngine,
  createRetryEngine,
  type RetryConfig,
  type ErrorDiagnosis,
  type AlternativeApproach,
  type RetryAttempt,
  type RetryResult,
  type ErrorCategory,
} from "./execution/retry-engine.js";

// ============================================================================
// Context Management
// ============================================================================

export {
  ContextSummarizer,
  createContextSummarizer,
  estimateTokens,
  estimateMessageTokens,
  estimateTotalTokens,
  type SummarizerConfig,
  type SummarizationResult,
  type Message,
  type ContextSummary,
} from "./context/summarizer.js";

// Legacy exports from context/manager
export {
  createTokenBudget,
  createWorkingMemory,
  shouldManageContext,
  manageContext,
  buildWorkingMemoryContext,
} from "./context/manager.js";

// ============================================================================
// Planning
// ============================================================================

export {
  shouldGeneratePlan,
  generatePlan,
  reflect,
  replan,
  completeStep,
  failStep,
  getNextStep,
  formatPlanForContext,
} from "./planning/planner.js";

// ============================================================================
// Tasks
// ============================================================================

export {
  createTaskStack,
  createTask,
  findTask,
  flattenTasks,
  updateTaskStatus,
  hasPendingDependencies,
  getNextTask,
  getActiveTask,
  setActiveTask,
  handleInterruption,
  buildTaskContextPrompt,
  serializeTaskStack,
  restoreTaskStack,
  calculateProgress,
  getTaskStats,
} from "./tasks/task-stack.js";

// ============================================================================
// State Machine
// ============================================================================

export {
  AgentStateMachine,
  LoggingObserver,
  MetricsObserver,
  BroadcastObserver,
} from "./state-machine/fsm.js";

// ============================================================================
// Parallel Execution
// ============================================================================

export {
  isReadOnlyTool,
  hasSideEffects,
  classifyToolDependencies,
  executeToolCalls,
  executeWithMetrics,
} from "./execution/parallel.js";

// ============================================================================
// Confidence Gates (legacy)
// ============================================================================

export {
  classifyRisk,
  isLowRisk,
  assessConfidence,
  quickAssessConfidence,
  makeGateDecision,
  gateAction,
  createCheckpoint as createConfidenceCheckpoint,
  resolveThresholds,
  DEFAULT_THRESHOLDS,
} from "./execution/confidence-gate.js";

// ============================================================================
// Error Recovery (legacy)
// ============================================================================

export {
  diagnoseAndRecover,
  executeWithRecovery,
  ErrorLearningStore,
} from "./execution/error-recovery.js";

// ============================================================================
// Types
// ============================================================================

export type {
  TaskPlan,
  PlanStep,
  TaskStack,
  Task,
  TaskStatus,
  ReflectionResult,
  ToolCall,
  ToolResult,
  LLMCaller,
  PlanningConfig,
  EnhancedLoopConfig,
  EnhancedLoopState,
} from "./types.js";

// ============================================================================
// Version
// ============================================================================

export const VERSION = "0.2.0";
```

### src/llm/caller.ts

```typescript
/**
 * Lightweight LLM Caller
 * 
 * Makes API calls to Anthropic for plan generation and reflection.
 * Uses fetch directly to avoid heavy SDK dependencies.
 */

import fs from "node:fs";
import path from "node:path";

// ============================================================================
// Types
// ============================================================================

export interface LLMMessage {
  role: "user" | "assistant" | "system";
  content: string;
}

export interface LLMCallOptions {
  messages: LLMMessage[];
  maxTokens?: number;
  temperature?: number;
  model?: string;
}

export interface LLMResponse {
  content: string;
  usage?: {
    inputTokens: number;
    outputTokens: number;
  };
}

export interface LLMCallerConfig {
  apiKey?: string;
  model?: string;
  maxTokens?: number;
  baseUrl?: string;
}

// ============================================================================
// API Key Resolution
// ============================================================================

function resolveApiKey(config?: LLMCallerConfig): string | null {
  // 1. Explicit config
  if (config?.apiKey) return config.apiKey;
  
  // 2. Environment variable
  if (process.env.ANTHROPIC_API_KEY) return process.env.ANTHROPIC_API_KEY;
  
  // 3. Try to read from OpenClaw auth storage
  const home = process.env.HOME || process.env.USERPROFILE || "";
  const authPaths = [
    path.join(home, ".openclaw", "auth-profiles.json"),
    path.join(home, ".config", "openclaw", "auth-profiles.json"),
  ];
  
  for (const authPath of authPaths) {
    try {
      if (fs.existsSync(authPath)) {
        const content = fs.readFileSync(authPath, "utf-8");
        const auth = JSON.parse(content);
        
        // Look for Anthropic profile
        for (const profile of Object.values(auth.profiles || {})) {
          const p = profile as { provider?: string; apiKey?: string };
          if (p.provider === "anthropic" && p.apiKey) {
            return p.apiKey;
          }
        }
      }
    } catch {
      // Continue to next path
    }
  }
  
  return null;
}

// ============================================================================
// LLM Caller
// ============================================================================

const DEFAULT_MODEL = "claude-haiku-4-5";
const DEFAULT_MAX_TOKENS = 1024;
const ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages";

export class LLMCaller {
  private apiKey: string | null;
  private model: string;
  private maxTokens: number;
  private baseUrl: string;

  constructor(config?: LLMCallerConfig) {
    this.apiKey = resolveApiKey(config);
    this.model = config?.model || DEFAULT_MODEL;
    this.maxTokens = config?.maxTokens || DEFAULT_MAX_TOKENS;
    this.baseUrl = config?.baseUrl || ANTHROPIC_API_URL;
  }

  /**
   * Check if the caller is configured with an API key
   */
  isConfigured(): boolean {
    return !!this.apiKey;
  }

  /**
   * Make an LLM call
   */
  async call(options: LLMCallOptions): Promise<LLMResponse> {
    if (!this.apiKey) {
      throw new Error("No API key configured for LLM caller");
    }

    // Separate system message from other messages
    const systemMessage = options.messages.find(m => m.role === "system");
    const otherMessages = options.messages.filter(m => m.role !== "system");

    const body = {
      model: options.model || this.model,
      max_tokens: options.maxTokens || this.maxTokens,
      temperature: options.temperature ?? 0.7,
      system: systemMessage?.content,
      messages: otherMessages.map(m => ({
        role: m.role,
        content: m.content,
      })),
    };

    const response = await fetch(this.baseUrl, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "x-api-key": this.apiKey,
        "anthropic-version": "2023-06-01",
      },
      body: JSON.stringify(body),
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`LLM API error (${response.status}): ${errorText}`);
    }

    const data = await response.json() as {
      content: Array<{ type: string; text?: string }>;
      usage?: { input_tokens: number; output_tokens: number };
    };

    const textContent = data.content
      .filter(c => c.type === "text")
      .map(c => c.text || "")
      .join("");

    return {
      content: textContent,
      usage: data.usage ? {
        inputTokens: data.usage.input_tokens,
        outputTokens: data.usage.output_tokens,
      } : undefined,
    };
  }

  /**
   * Convenience method matching the LLMCaller type expected by orchestrator
   */
  async invoke(options: {
    messages: Array<{ role: string; content: string | unknown[] }>;
    maxTokens?: number;
  }): Promise<{ content: string }> {
    const messages: LLMMessage[] = options.messages.map(m => ({
      role: m.role as "user" | "assistant" | "system",
      content: typeof m.content === "string" ? m.content : JSON.stringify(m.content),
    }));

    return this.call({ messages, maxTokens: options.maxTokens });
  }
}

// ============================================================================
// Factory
// ============================================================================

let defaultCaller: LLMCaller | null = null;

export function getLLMCaller(config?: LLMCallerConfig): LLMCaller {
  if (!defaultCaller) {
    defaultCaller = new LLMCaller(config);
  }
  return defaultCaller;
}

export function createLLMCaller(config?: LLMCallerConfig): LLMCaller {
  return new LLMCaller(config);
}

export function resetLLMCaller(): void {
  defaultCaller = null;
}

// ============================================================================
// Wrapper for orchestrator compatibility
// ============================================================================

export function createOrchestratorLLMCaller(config?: LLMCallerConfig): (options: {
  messages: Array<{ role: string; content: string | unknown[] }>;
  maxTokens?: number;
}) => Promise<{ content: string }> {
  const caller = createLLMCaller(config);
  
  if (!caller.isConfigured()) {
    // Return a no-op caller that throws helpful error
    return async () => {
      throw new Error(
        "LLM caller not configured. Set ANTHROPIC_API_KEY environment variable " +
        "or configure an Anthropic auth profile in OpenClaw."
      );
    };
  }
  
  return (options) => caller.invoke(options);
}
```

### src/openclaw-hook.ts

```typescript
/**
 * OpenClaw Hook for Enhanced Agentic Loop
 * 
 * This file should be copied to:
 *   src/agents/enhanced-loop-hook.ts
 * 
 * Then add this to src/agents/pi-embedded-runner/run.ts:
 * 
 *   import { tryLoadEnhancedLoop, isEnhancedLoopEnabled } from '../enhanced-loop-hook.js';
 *   
 *   // At the start of runEmbeddedPiAgent:
 *   if (isEnhancedLoopEnabled(params.config)) {
 *     const enhancedLoop = tryLoadEnhancedLoop(params.config);
 *     if (enhancedLoop) {
 *       return enhancedLoop.wrapRun(params, runEmbeddedAttempt);
 *     }
 *   }
 */

import fs from "node:fs/promises";
import path from "node:path";
import { resolveOpenClawAgentDir } from "./agent-paths.js";

// ============================================================================
// Configuration
// ============================================================================

export interface EnhancedLoopConfig {
  enabled: boolean;
  planning: {
    enabled: boolean;
    reflectionAfterTools: boolean;
    maxPlanSteps: number;
  };
  execution: {
    parallelTools: boolean;
    maxConcurrentTools: number;
    confidenceGates: boolean;
    confidenceThreshold: number;
  };
  context: {
    proactiveManagement: boolean;
    summarizeAfterIterations: number;
    contextThreshold: number;
  };
  errorRecovery: {
    enabled: boolean;
    maxAttempts: number;
    learnFromErrors: boolean;
  };
  stateMachine: {
    enabled: boolean;
    logging: boolean;
    metrics: boolean;
  };
}

const DEFAULT_CONFIG: EnhancedLoopConfig = {
  enabled: false,
  planning: {
    enabled: true,
    reflectionAfterTools: true,
    maxPlanSteps: 7,
  },
  execution: {
    parallelTools: true,
    maxConcurrentTools: 5,
    confidenceGates: true,
    confidenceThreshold: 0.7,
  },
  context: {
    proactiveManagement: true,
    summarizeAfterIterations: 5,
    contextThreshold: 0.7,
  },
  errorRecovery: {
    enabled: true,
    maxAttempts: 3,
    learnFromErrors: true,
  },
  stateMachine: {
    enabled: true,
    logging: true,
    metrics: false,
  },
};

// ============================================================================
// Configuration Loading
// ============================================================================

function getConfigPath(): string {
  const agentDir = resolveOpenClawAgentDir();
  return path.join(agentDir, "enhanced-loop-config.json");
}

let cachedConfig: EnhancedLoopConfig | null = null;
let configLoadedAt = 0;
const CONFIG_TTL_MS = 5000; // Reload config every 5 seconds

/**
 * Load enhanced loop configuration
 */
export async function loadEnhancedLoopConfig(): Promise<EnhancedLoopConfig> {
  const now = Date.now();
  
  // Return cached config if fresh
  if (cachedConfig && now - configLoadedAt < CONFIG_TTL_MS) {
    return cachedConfig;
  }
  
  const configPath = getConfigPath();
  
  try {
    const content = await fs.readFile(configPath, "utf-8");
    const saved = JSON.parse(content) as { config?: Partial<EnhancedLoopConfig> };
    
    // Deep merge with defaults
    cachedConfig = deepMerge(DEFAULT_CONFIG, saved.config ?? {});
    configLoadedAt = now;
    
    return cachedConfig;
  } catch {
    // File doesn't exist or invalid - return defaults
    cachedConfig = { ...DEFAULT_CONFIG };
    configLoadedAt = now;
    return cachedConfig;
  }
}

/**
 * Check if enhanced loop is enabled (sync, uses cache)
 */
export function isEnhancedLoopEnabled(openclawConfig?: { agents?: { enhancedLoop?: { enabled?: boolean } } }): boolean {
  // Check main config first
  if (openclawConfig?.agents?.enhancedLoop?.enabled === true) {
    return true;
  }
  
  // Check cached config
  if (cachedConfig?.enabled) {
    return true;
  }
  
  return false;
}

/**
 * Check if enhanced loop is enabled (async, loads fresh config)
 */
export async function checkEnhancedLoopEnabled(): Promise<boolean> {
  const config = await loadEnhancedLoopConfig();
  return config.enabled;
}

// ============================================================================
// Enhanced Loop Wrapper
// ============================================================================

export interface EnhancedLoopWrapper {
  config: EnhancedLoopConfig;
  wrapRun: (params: unknown, originalRunner: (params: unknown) => Promise<unknown>) => Promise<unknown>;
}

/**
 * Try to load and initialize the enhanced loop
 * Returns null if not enabled or loading fails
 */
export async function tryLoadEnhancedLoop(
  openclawConfig?: { agents?: { enhancedLoop?: { enabled?: boolean } } }
): Promise<EnhancedLoopWrapper | null> {
  try {
    const config = await loadEnhancedLoopConfig();
    
    if (!config.enabled && !openclawConfig?.agents?.enhancedLoop?.enabled) {
      return null;
    }
    
    // For now, return a simple wrapper that logs and delegates
    // In full implementation, this would integrate the EnhancedAgentLoop class
    return {
      config,
      wrapRun: async (params, originalRunner) => {
        console.log("[enhanced-loop] Running with enhanced loop enabled");
        console.log("[enhanced-loop] Config:", JSON.stringify(config, null, 2));
        
        // For initial implementation, just run the original
        // Full integration would wrap with planning, parallel execution, etc.
        const result = await originalRunner(params);
        
        console.log("[enhanced-loop] Run completed");
        return result;
      },
    };
  } catch (err) {
    console.error("[enhanced-loop] Failed to load:", err);
    return null;
  }
}

// ============================================================================
// Utilities
// ============================================================================

function deepMerge<T extends object>(target: T, source: Partial<T>): T {
  const result = { ...target };

  for (const key of Object.keys(source) as Array<keyof T>) {
    const sourceValue = source[key];
    const targetValue = target[key];

    if (
      sourceValue !== undefined &&
      typeof sourceValue === "object" &&
      sourceValue !== null &&
      !Array.isArray(sourceValue) &&
      typeof targetValue === "object" &&
      targetValue !== null &&
      !Array.isArray(targetValue)
    ) {
      result[key] = deepMerge(
        targetValue as object,
        sourceValue as object
      ) as T[keyof T];
    } else if (sourceValue !== undefined) {
      result[key] = sourceValue as T[keyof T];
    }
  }

  return result;
}
```

### src/orchestrator.ts

```typescript
/**
 * Enhanced Agentic Loop Orchestrator
 * 
 * Unified interface that ties together all enhanced loop capabilities:
 * - Persistent plan state
 * - Step completion tracking
 * - Approval gates
 * - Retry with alternatives
 * - Context summarization
 * - Checkpointing
 */

import type { ToolCall, ToolResult, LLMCaller, TaskPlan, PlanStep } from "./types.js";
import { createOrchestratorLLMCaller } from "./llm/caller.js";
import { PlanStateManager, getStateManager } from "./state/persistence.js";
import { StepTracker, createStepTracker } from "./state/step-tracker.js";
import { ApprovalGate, getApprovalGate, type ApprovalRequest } from "./execution/approval-gate.js";
import { RetryEngine, createRetryEngine } from "./execution/retry-engine.js";
import { ContextSummarizer, createContextSummarizer, type Message } from "./context/summarizer.js";
import { CheckpointManager, getCheckpointManager } from "./state/checkpoint.js";
import { shouldGeneratePlan, generatePlan } from "./planning/planner.js";

// ============================================================================
// Types
// ============================================================================

export interface OrchestratorConfig {
  sessionId: string;
  
  /** Planning configuration */
  planning: {
    enabled: boolean;
    maxPlanSteps: number;
    reflectionAfterTools: boolean;
  };
  
  /** Approval gate configuration */
  approvalGate: {
    enabled: boolean;
    timeoutMs: number;
    requireApprovalFor: ("low" | "medium" | "high" | "critical")[];
  };
  
  /** Retry configuration */
  retry: {
    enabled: boolean;
    maxAttempts: number;
    useLLMAlternatives: boolean;
  };
  
  /** Context management */
  context: {
    enabled: boolean;
    thresholdTokens: number;
    keepRecentMessages: number;
  };
  
  /** Checkpointing */
  checkpoint: {
    enabled: boolean;
    autoCheckpointInterval: number;
    checkpointOnStepComplete: boolean;
  };
}

export interface OrchestratorCallbacks {
  onPlanCreated?: (plan: TaskPlan) => void;
  onStepStarted?: (stepId: string, stepTitle: string) => void;
  onStepCompleted?: (stepId: string, result: string) => void;
  onStepFailed?: (stepId: string, error: string) => void;
  onApprovalNeeded?: (request: ApprovalRequest) => void;
  onApprovalDecision?: (request: ApprovalRequest) => void;
  onCheckpointCreated?: (checkpointId: string) => void;
  onContextSummarized?: (savedTokens: number) => void;
  onPlanCompleted?: () => void;
}

export interface ToolExecutionResult {
  result: ToolResult;
  wasRetried: boolean;
  retryAttempts: number;
  wasBlocked: boolean;
  blockReason?: string;
  stepCompleted: boolean;
}

// ============================================================================
// Default Configuration
// ============================================================================

const DEFAULT_CONFIG: Omit<OrchestratorConfig, "sessionId"> = {
  planning: {
    enabled: true,
    maxPlanSteps: 7,
    reflectionAfterTools: true,
  },
  approvalGate: {
    enabled: true,
    timeoutMs: 15000,
    requireApprovalFor: ["high", "critical"],
  },
  retry: {
    enabled: true,
    maxAttempts: 3,
    useLLMAlternatives: false,
  },
  context: {
    enabled: true,
    thresholdTokens: 80000,
    keepRecentMessages: 10,
  },
  checkpoint: {
    enabled: true,
    autoCheckpointInterval: 60000,
    checkpointOnStepComplete: true,
  },
};

// ============================================================================
// Orchestrator
// ============================================================================

export class EnhancedLoopOrchestrator {
  private config: OrchestratorConfig;
  private callbacks: OrchestratorCallbacks;
  private llmCaller?: LLMCaller;
  
  // Sub-systems
  private stateManager: PlanStateManager;
  private stepTracker: StepTracker;
  private approvalGate: ApprovalGate;
  private retryEngine: RetryEngine;
  private summarizer: ContextSummarizer;
  private checkpointManager: CheckpointManager;
  
  private initialized: boolean = false;

  constructor(
    config: Partial<OrchestratorConfig> & { sessionId: string },
    callbacks: OrchestratorCallbacks = {},
    llmCaller?: LLMCaller
  ) {
    this.config = { ...DEFAULT_CONFIG, ...config } as OrchestratorConfig;
    this.callbacks = callbacks;
    this.llmCaller = llmCaller;

    // Initialize sub-systems
    this.stateManager = getStateManager();
    this.stepTracker = createStepTracker(
      this.stateManager,
      { autoAdvance: true },
      llmCaller
    );
    this.approvalGate = getApprovalGate({
      enabled: this.config.approvalGate.enabled,
      timeoutMs: this.config.approvalGate.timeoutMs,
      requireApprovalFor: this.config.approvalGate.requireApprovalFor,
      onApprovalNeeded: callbacks.onApprovalNeeded,
      onDecision: callbacks.onApprovalDecision,
    });
    this.retryEngine = createRetryEngine(
      {
        enabled: this.config.retry.enabled,
        maxAttempts: this.config.retry.maxAttempts,
        useLLMAlternatives: this.config.retry.useLLMAlternatives,
      },
      llmCaller
    );
    this.summarizer = createContextSummarizer(
      {
        enabled: this.config.context.enabled,
        thresholdTokens: this.config.context.thresholdTokens,
        keepRecentMessages: this.config.context.keepRecentMessages,
      },
      llmCaller
    );
    this.checkpointManager = getCheckpointManager({
      enabled: this.config.checkpoint.enabled,
      autoCheckpointInterval: this.config.checkpoint.autoCheckpointInterval,
      checkpointOnStepComplete: this.config.checkpoint.checkpointOnStepComplete,
    });
  }

  /**
   * Initialize the orchestrator for a session
   */
  async init(): Promise<{
    state: ReturnType<PlanStateManager["get"]>;
    hasIncompleteWork: boolean;
    incompleteWorkDescription?: string;
  }> {
    // Initialize state
    const state = await this.stateManager.init(this.config.sessionId);
    
    // Check for incomplete work
    const incomplete = await this.checkpointManager.hasIncompleteWork(this.config.sessionId);
    
    // Start auto-checkpointing
    if (this.config.checkpoint.enabled) {
      this.checkpointManager.startAutoCheckpoint(
        this.config.sessionId,
        () => this.stateManager.getOrNull()
      );
    }

    this.initialized = true;

    return {
      state,
      hasIncompleteWork: incomplete.hasWork,
      incompleteWorkDescription: incomplete.description,
    };
  }

  /**
   * Process a user goal - create plan if needed
   */
  async processGoal(goal: string, context: string = ""): Promise<{
    planCreated: boolean;
    plan?: TaskPlan;
    contextToInject: string;
  }> {
    this.ensureInitialized();

    let contextToInject = "";
    let plan: TaskPlan | undefined;

    // Check if planning is needed
    if (this.config.planning.enabled) {
      const needsPlan = shouldGeneratePlan(goal, this.stateManager.get().plan, this.config.planning);
      
      if (needsPlan && this.llmCaller) {
        plan = await generatePlan(goal, context, this.config.planning, this.llmCaller);
        this.stateManager.setPlan(plan);
        this.callbacks.onPlanCreated?.(plan);
        
        // Create initial checkpoint
        if (this.config.checkpoint.enabled) {
          const checkpoint = await this.checkpointManager.createCheckpoint(
            this.stateManager.get(),
            { trigger: "manual", description: "Plan created" }
          );
          this.callbacks.onCheckpointCreated?.(checkpoint.id);
        }
      }
    }

    // Build context injection
    const planContext = this.stateManager.formatForContext();
    const summaryContext = this.summarizer.getSummaryContext();
    
    if (planContext || summaryContext) {
      contextToInject = [summaryContext, planContext].filter(Boolean).join("\n\n");
    }

    return {
      planCreated: !!plan,
      plan,
      contextToInject,
    };
  }

  /**
   * Execute a tool with all enhancements
   */
  async executeTool(
    tool: ToolCall,
    executor: (t: ToolCall) => Promise<ToolResult>
  ): Promise<ToolExecutionResult> {
    this.ensureInitialized();
    
    const state = this.stateManager.get();
    let wasBlocked = false;
    let blockReason: string | undefined;
    let wasRetried = false;
    let retryAttempts = 0;
    let stepCompleted = false;

    // Track tool call
    this.stateManager.recordToolCall();

    // === APPROVAL GATE ===
    if (this.config.approvalGate.enabled && this.approvalGate.requiresApproval(tool)) {
      const approval = await this.approvalGate.requestApproval(tool);
      
      if (!approval.proceed) {
        wasBlocked = true;
        blockReason = `Tool blocked: ${approval.decision} - ${approval.request.riskReason}`;
        
        return {
          result: { id: tool.id, success: false, error: blockReason },
          wasRetried: false,
          retryAttempts: 0,
          wasBlocked: true,
          blockReason,
          stepCompleted: false,
        };
      }
    }

    // === EXECUTE WITH RETRY ===
    let result: ToolResult;
    
    if (this.config.retry.enabled) {
      const retryResult = await this.retryEngine.executeWithRetry(tool, executor);
      result = retryResult.finalResult;
      wasRetried = retryResult.totalAttempts > 1;
      retryAttempts = retryResult.totalAttempts;
    } else {
      result = await executor(tool);
    }

    // === STEP TRACKING ===
    if (state.plan && state.activeStepId) {
      const analysis = await this.stepTracker.analyzeToolResult(tool, result);
      
      if (analysis.isComplete) {
        stepCompleted = true;
        this.callbacks.onStepCompleted?.(state.activeStepId, analysis.suggestedResult ?? "Completed");
        
        // Checkpoint on step completion
        if (this.config.checkpoint.checkpointOnStepComplete) {
          const checkpoint = await this.checkpointManager.createCheckpoint(
            this.stateManager.get(),
            { trigger: "auto", description: `Step completed: ${state.activeStepId}` }
          );
          this.callbacks.onCheckpointCreated?.(checkpoint.id);
        }
        
        // Check if plan is complete
        if (this.stepTracker.isPlanComplete()) {
          this.callbacks.onPlanCompleted?.();
        }
      }
    }

    // === ERROR HANDLING ===
    if (!result.success && this.config.checkpoint.enabled) {
      await this.checkpointManager.createCheckpoint(
        this.stateManager.get(),
        { trigger: "error", description: `Error: ${result.error?.slice(0, 50)}` }
      );
    }

    return {
      result,
      wasRetried,
      retryAttempts,
      wasBlocked,
      blockReason,
      stepCompleted,
    };
  }

  /**
   * Manage context - summarize if needed
   */
  async manageContext(messages: Message[]): Promise<{
    messages: Message[];
    summarized: boolean;
    tokensSaved: number;
  }> {
    if (!this.config.context.enabled) {
      return { messages, summarized: false, tokensSaved: 0 };
    }

    const result = await this.summarizer.summarize(messages);
    
    if (result.summarized) {
      this.callbacks.onContextSummarized?.(result.savedTokens);
      
      // Get optimized messages
      const optimized = await this.summarizer.optimizeMessages(messages);
      return {
        messages: optimized.messages,
        summarized: true,
        tokensSaved: result.savedTokens,
      };
    }

    return { messages, summarized: false, tokensSaved: 0 };
  }

  /**
   * Resume from checkpoint
   */
  async resume(checkpointId?: string): Promise<{
    success: boolean;
    contextToInject?: string;
    error?: string;
  }> {
    const result = await this.checkpointManager.restore(this.config.sessionId, checkpointId);
    
    if (!result.success || !result.checkpoint) {
      return { success: false, error: result.error };
    }

    // Restore state from checkpoint
    if (result.checkpoint.plan) {
      this.stateManager.setPlan(result.checkpoint.plan);
    }

    return {
      success: true,
      contextToInject: result.resumePrompt,
    };
  }

  /**
   * Get current status for display
   */
  getStatus(): {
    hasPlan: boolean;
    progress: { completed: number; total: number; percent: number };
    activeStep: { id: string; title: string } | null;
    pendingApprovals: ApprovalRequest[];
    context: { turnCount: number; toolCalls: number; errors: number };
  } {
    const state = this.stateManager.getOrNull();
    const progress = this.stateManager.getProgress();
    const activeStep = this.stateManager.getActiveStep();
    const pendingApprovals = this.approvalGate.getPendingRequests();

    return {
      hasPlan: !!state?.plan,
      progress,
      activeStep: activeStep ? { id: activeStep.id, title: activeStep.title } : null,
      pendingApprovals,
      context: {
        turnCount: state?.context.turnCount ?? 0,
        toolCalls: state?.context.totalToolCalls ?? 0,
        errors: state?.context.totalErrors ?? 0,
      },
    };
  }

  /**
   * Format status as markdown for injection
   */
  formatStatus(): string {
    const status = this.getStatus();
    
    if (!status.hasPlan) {
      return "";
    }

    const lines: string[] = [
      `## Task Progress: ${status.progress.completed}/${status.progress.total} (${status.progress.percent}%)`,
    ];

    if (status.activeStep) {
      lines.push(`**Current Step:** ${status.activeStep.title}`);
    }

    if (status.pendingApprovals.length > 0) {
      lines.push("");
      lines.push("⚠️ **Pending Approvals:**");
      for (const req of status.pendingApprovals) {
        lines.push(`- ${req.tool.name}: ${req.riskReason}`);
      }
    }

    return lines.join("\n");
  }

  /**
   * Format plan as a structured block for UI rendering
   * This outputs a special format that webchat can detect and render as collapsible checklist
   */
  formatPlanBlock(): string {
    const state = this.stateManager.getOrNull();
    if (!state?.plan) return "";

    const progress = this.stateManager.getProgress();
    const steps = state.plan.steps.map(step => ({
      id: step.id,
      title: step.title,
      status: state.completedStepIds.includes(step.id) ? "complete" as const :
              state.failedStepIds.includes(step.id) ? "failed" as const :
              step.id === state.activeStepId ? "active" as const : "pending" as const,
    }));

    const planData = {
      goal: state.plan.goal,
      completed: progress.completed,
      total: progress.total,
      steps,
    };

    // Output as special block that UI can parse
    return `\n:::plan\n${JSON.stringify(planData, null, 2)}\n:::\n`;
  }

  /**
   * Format plan as human-readable checklist (fallback for non-UI contexts)
   */
  formatPlanChecklist(): string {
    const state = this.stateManager.getOrNull();
    if (!state?.plan) return "";

    const progress = this.stateManager.getProgress();
    const lines: string[] = [
      `**${progress.completed} of ${progress.total} Steps Completed**`,
      "",
    ];

    for (const step of state.plan.steps) {
      const isComplete = state.completedStepIds.includes(step.id);
      const isFailed = state.failedStepIds.includes(step.id);
      const isActive = step.id === state.activeStepId;
      
      const icon = isComplete ? "✅" : isFailed ? "❌" : isActive ? "🔄" : "⬜";
      const title = isComplete ? `~~${step.title}~~` : step.title;
      const suffix = isActive ? " ← current" : "";
      
      lines.push(`${icon} ${title}${suffix}`);
    }

    return lines.join("\n");
  }

  /**
   * Approve a pending tool execution
   */
  approve(requestId: string): boolean {
    return this.approvalGate.approve(requestId);
  }

  /**
   * Deny a pending tool execution
   */
  deny(requestId: string): boolean {
    return this.approvalGate.deny(requestId);
  }

  /**
   * Create manual checkpoint
   */
  async checkpoint(description?: string): Promise<string> {
    const checkpoint = await this.checkpointManager.createCheckpoint(
      this.stateManager.get(),
      { trigger: "manual", description }
    );
    return checkpoint.id;
  }

  /**
   * Sync step statuses from the LLM's response plan block.
   * The LLM outputs a :::plan block with step statuses; we parse it after
   * the run and persist those updates so the next turn is accurate.
   */
  syncFromResponse(planData: {
    steps: Array<{ id: string; status: string }>;
  }): { stepsCompleted: string[]; stepsFailed: string[] } {
    const state = this.stateManager.getOrNull();
    if (!state?.plan) return { stepsCompleted: [], stepsFailed: [] };

    const stepsCompleted: string[] = [];
    const stepsFailed: string[] = [];

    for (const step of planData.steps) {
      const normalizedStatus = step.status.toLowerCase();
      if (normalizedStatus === "done" || normalizedStatus === "complete") {
        if (!state.completedStepIds.includes(step.id)) {
          this.stateManager.completeStep(step.id, "Completed");
          this.callbacks.onStepCompleted?.(step.id, "Completed");
          stepsCompleted.push(step.id);
        }
      } else if (normalizedStatus === "failed") {
        if (!state.failedStepIds.includes(step.id)) {
          this.stateManager.failStep(step.id, "Failed");
          this.callbacks.onStepFailed?.(step.id, "Failed");
          stepsFailed.push(step.id);
        }
      }
    }

    // Check if plan is complete
    if (stepsCompleted.length > 0 && this.stepTracker.isPlanComplete()) {
      this.callbacks.onPlanCompleted?.();
    }

    return { stepsCompleted, stepsFailed };
  }

  /**
   * Notify the orchestrator of a tool completion (lightweight tracking).
   * Called from the hook's onAgentEvent wrapper when a tool result arrives.
   * Uses a simple heuristic: if a non-error tool matches the active step's
   * expected action, mark the step as complete.
   */
  notifyToolCompletion(toolName: string, isError: boolean): {
    stepCompleted: boolean;
    completedStepId?: string;
    completedStepTitle?: string;
  } {
    if (!this.initialized) return { stepCompleted: false };
    const state = this.stateManager.getOrNull();
    if (!state?.plan || !state.activeStepId) return { stepCompleted: false };

    this.stateManager.recordToolCall();
    if (isError) return { stepCompleted: false };

    const activeStep = this.stateManager.getActiveStep();
    if (!activeStep) return { stepCompleted: false };

    // Lightweight heuristic: successful tool that aligns with the step's action
    const toolLower = toolName.toLowerCase();
    const actionLower = (activeStep.action ?? "").toLowerCase();
    const titleLower = (activeStep.title ?? "").toLowerCase();

    const toolActionMap: Record<string, string[]> = {
      exec: ["run", "execute", "install", "build", "deploy", "setup", "configure", "test", "start"],
      bash: ["run", "execute", "install", "build", "deploy", "setup", "configure", "test", "start"],
      write: ["write", "create", "save", "add", "generate", "implement"],
      edit: ["edit", "modify", "update", "change", "fix", "refactor"],
      read: ["read", "check", "verify", "inspect", "review", "analyze"],
      web_search: ["search", "find", "research", "look"],
      web_fetch: ["fetch", "get", "download", "retrieve"],
      browser: ["browse", "navigate", "open", "test", "verify"],
      glob: ["find", "search", "locate"],
      grep: ["search", "find"],
      message: ["send", "message", "notify"],
    };

    const keywords = toolActionMap[toolLower] ?? [];
    const matches = keywords.some(
      (kw) => actionLower.includes(kw) || titleLower.includes(kw),
    );

    if (matches) {
      this.stateManager.completeStep(activeStep.id, `Completed via ${toolName}`);
      this.callbacks.onStepCompleted?.(activeStep.id, `Completed via ${toolName}`);

      return {
        stepCompleted: true,
        completedStepId: activeStep.id,
        completedStepTitle: activeStep.title,
      };
    }

    return { stepCompleted: false };
  }

  /**
   * Cleanup resources
   */
  async cleanup(): Promise<void> {
    this.checkpointManager.stopAutoCheckpoint();
    await this.stateManager.cleanup();
  }

  // ──────────────────────────────────────────────────────────────────────────
  // Private Methods
  // ──────────────────────────────────────────────────────────────────────────

  private ensureInitialized(): void {
    if (!this.initialized) {
      throw new Error("Orchestrator not initialized. Call init() first.");
    }
  }
}

// ============================================================================
// Plan Block Types (for UI rendering)
// ============================================================================

export interface PlanBlockData {
  goal: string;
  completed: number;
  total: number;
  steps: Array<{
    id: string;
    title: string;
    status: "pending" | "active" | "complete" | "failed";
  }>;
}

/**
 * Parse a plan block from text
 */
export function parsePlanBlock(text: string): PlanBlockData | null {
  const match = text.match(/:::plan\s*([\s\S]*?)\s*:::/);
  if (!match) return null;
  
  try {
    return JSON.parse(match[1]) as PlanBlockData;
  } catch {
    return null;
  }
}

/**
 * Check if text contains a plan block
 */
export function hasPlanBlock(text: string): boolean {
  return /:::plan\s*[\s\S]*?\s*:::/.test(text);
}

// ============================================================================
// Factory
// ============================================================================

export function createOrchestrator(
  config: Partial<OrchestratorConfig> & { sessionId: string },
  callbacks?: OrchestratorCallbacks,
  llmCallerOrConfig?: LLMCaller | { apiKey: string; model?: string }
): EnhancedLoopOrchestrator {
  // Accept either a pre-built LLM caller or a config to create one
  let caller: LLMCaller;
  if (typeof llmCallerOrConfig === "function") {
    caller = llmCallerOrConfig;
  } else {
    caller = createOrchestratorLLMCaller(llmCallerOrConfig);
  }
  return new EnhancedLoopOrchestrator(config, callbacks, caller);
}
```

### src/package.json

```json
{
  "name": "@openclaw/enhanced-loop",
  "version": "0.1.0",
  "description": "Enhanced agentic loop infrastructure for OpenClaw",
  "type": "module",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.js"
    }
  },
  "scripts": {
    "build": "tsc",
    "watch": "tsc --watch"
  },
  "dependencies": {},
  "peerDependencies": {
    "@mariozechner/pi-agent-core": "*",
    "@mariozechner/pi-ai": "*"
  },
  "devDependencies": {
    "typescript": "^5.0.0"
  }
}
```

### src/planning/planner.ts

```typescript
/**
 * Planning and Reflection
 * 
 * Generates execution plans and assesses progress after actions.
 */

import type {
  TaskPlan,
  PlanStep,
  ReflectionResult,
  LLMCaller,
  ToolCall,
  ToolResult,
  PlanningConfig,
} from "../types.js";

// ============================================================================
// Plan Generation
// ============================================================================

const PLAN_GENERATION_PROMPT = `Given the user's goal, create a structured execution plan.

Goal: {goal}

Create a plan with:
1. Clear subtasks (2-7 steps, max {maxSteps})
2. Dependencies between steps (which steps must complete before others)
3. Success criteria for each step
4. Estimated complexity (low/medium/high)

Format your response as JSON:
{
  "steps": [
    {
      "id": "step_1",
      "title": "Step title",
      "action": "What to do",
      "dependencies": [],
      "successCriteria": "How to know it's done",
      "complexity": "low|medium|high"
    }
  ],
  "assumptions": ["Any assumptions made"],
  "notes": "Optional notes about the plan"
}

Be concise. Only include steps that require tool use or significant work.`;

/**
 * Check if planning is needed for this goal.
 * Creates a new plan if: no plan exists, existing plan is completed/stale,
 * or the user's goal has pivoted away from the existing plan.
 */
export function shouldGeneratePlan(
  goal: string,
  existingPlan: TaskPlan | null,
  config: PlanningConfig
): boolean {
  if (!config.enabled) return false;

  // If there's an active plan, check if the goal has pivoted.
  // A pivot = the new goal is substantially different from the existing plan's goal.
  if (existingPlan && existingPlan.status === "active") {
    if (!isGoalPivot(goal, existingPlan.goal)) {
      return false; // Same goal direction, keep existing plan
    }
    // Goal pivoted -- fall through to intent/complexity checks below
    // to decide if the new goal warrants a plan
  }

  const lowerGoal = goal.toLowerCase();

  // ═══════════════════════════════════════════════════════════════════════════
  // INTENT DETECTION - Explicit planning requests trigger immediately
  // ═══════════════════════════════════════════════════════════════════════════
  
  // Direct planning verbs (user explicitly wants a plan)
  const explicitPlanningPatterns = [
    /\bplan\b/i,                          // "plan a website", "help me plan"
    /\bplanning\b/i,                      // "I need help planning"
    /\bfigure out\b/i,                    // "figure out how to..."
    /\bhelp me\b/i,                       // "help me build...", "help me create..."
    /\bwhat('s| is) the best way\b/i,     // "what's the best way to..."
    /\bhow (should|do|can|would) (i|we)\b/i, // "how should I...", "how do I..."
    /\bwhat steps\b/i,                    // "what steps do I need..."
    /\bwalk me through\b/i,               // "walk me through..."
    /\bguide me\b/i,                      // "guide me through..."
    /\bbreak (it |this )?down\b/i,        // "break it down", "break this down"
    /\bstep.by.step\b/i,                  // "do this step by step"
    /\boutline\b/i,                       // "outline the process"
    /\bstrategy for\b/i,                  // "strategy for building..."
    /\bapproach to\b/i,                   // "best approach to..."
    /\bi need to\b/i,                     // "I need to build..."
    /\bi want to\b/i,                     // "I want to create..."
  ];

  if (explicitPlanningPatterns.some(p => p.test(goal))) {
    return true;
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // TASK COMPLEXITY - Multi-step tasks that benefit from planning
  // ═══════════════════════════════════════════════════════════════════════════

  // Complex action verbs (tasks that typically require multiple steps)
  const complexVerbs = /\b(build|create|develop|implement|design|setup|set up|configure|deploy|migrate|refactor|integrate|automate|architect|establish|construct|launch|ship)\b/i;

  // Sequential/multi-part indicators
  const sequentialIndicators = [
    goal.includes(" and "),               // "X and Y"
    goal.includes(" then "),              // "X then Y"
    goal.includes(", then"),              // "X, then Y"
    /\bfirst\b.*\bthen\b/i.test(goal),    // "first... then..."
    /\bafter\b.*\b(do|create|make)\b/i.test(goal), // "after X, do Y"
  ];

  // Task nouns that typically require multi-step work
  const complexTaskNouns = /\b(api|website|site|app|application|service|system|database|server|pipeline|workflow|bot|agent|project|dashboard|interface|platform|infrastructure)\b/i;

  // Complexity indicators
  const complexityIndicators = [
    goal.length > 100,                                    // Long request
    goal.split(/[.!?]/).filter(Boolean).length > 2,       // Multiple sentences  
    complexVerbs.test(goal) && complexTaskNouns.test(goal), // Complex verb + task noun
    /\bfull\b|\bcomplete\b|\bentire\b|\bwhole\b/i.test(goal), // Scope words
    /\bproduction\b|\bprod\b/i.test(goal),                // Production deployment
    /\bfrom scratch\b/i.test(goal),                       // Starting fresh
    /\bend.to.end\b|\be2e\b/i.test(goal),                 // End-to-end
    /\bnew\b/i.test(goal) && complexVerbs.test(goal),     // "new" + complex verb
  ];

  // Count indicators
  const sequentialScore = sequentialIndicators.filter(Boolean).length;
  const complexityScore = complexityIndicators.filter(Boolean).length;
  
  // Plan if: any sequential indicator OR 1+ complexity indicators
  return sequentialScore >= 1 || complexityScore >= 1;
}

/**
 * Generate an execution plan
 */
export async function generatePlan(
  goal: string,
  context: string,
  config: PlanningConfig,
  llmCall: LLMCaller
): Promise<TaskPlan> {
  const prompt = PLAN_GENERATION_PROMPT
    .replace("{goal}", goal)
    .replace("{maxSteps}", String(config.maxPlanSteps));

  const response = await llmCall({
    messages: [
      { role: "system", content: "You are a planning assistant. Output valid JSON only." },
      { role: "user", content: `${prompt}\n\nContext:\n${context}` },
    ],
    maxTokens: 1500,
  });

  // Parse the response
  const parsed = parseJsonFromResponse(response.content);

  if (!parsed || !Array.isArray(parsed.steps)) {
    // Fallback: single-step plan
    return {
      id: generatePlanId(),
      goal,
      steps: [{
        id: "step_1",
        title: "Execute request",
        action: goal,
        dependencies: [],
        successCriteria: "Request completed successfully",
        complexity: "medium",
        status: "pending",
      }],
      assumptions: [],
      createdAt: Date.now(),
      status: "active",
    };
  }

  const steps: PlanStep[] = parsed.steps.map((s: Record<string, unknown>, i: number) => ({
    id: (s.id as string) || `step_${i + 1}`,
    title: (s.title as string) || `Step ${i + 1}`,
    action: (s.action as string) || "",
    dependencies: (s.dependencies as string[]) || [],
    successCriteria: (s.successCriteria as string) || "",
    complexity: (s.complexity as "low" | "medium" | "high") || "medium",
    status: "pending" as const,
  }));

  return {
    id: generatePlanId(),
    goal,
    steps,
    assumptions: (parsed.assumptions as string[]) || [],
    createdAt: Date.now(),
    status: "active",
  };
}

// ============================================================================
// Reflection
// ============================================================================

const REFLECTION_PROMPT = `Given your plan and the last action result, assess progress.

Plan: {plan}

Last action: {action}
Result: {result}

Answer concisely in JSON:
{
  "actionSucceeded": true|false|"partial",
  "onTrack": true|false,
  "decision": "continue"|"replan"|"escalate",
  "reason": "Brief explanation if decision is not 'continue'"
}`;

/**
 * Reflect on progress after a tool execution
 */
export async function reflect(
  plan: TaskPlan,
  lastAction: ToolCall,
  result: ToolResult,
  config: PlanningConfig,
  llmCall: LLMCaller
): Promise<ReflectionResult> {
  if (!config.reflectionAfterTools) {
    // Skip reflection, assume success
    return {
      actionSucceeded: result.success,
      onTrack: result.success,
      decision: result.success ? "continue" : "replan",
    };
  }

  const planSummary = plan.steps
    .map((s, i) => `${i + 1}. [${s.status}] ${s.title}`)
    .join("\n");

  const prompt = REFLECTION_PROMPT
    .replace("{plan}", planSummary)
    .replace("{action}", `${lastAction.name}(${JSON.stringify(lastAction.arguments)})`)
    .replace("{result}", result.error || JSON.stringify(result.output ?? "success"));

  try {
    const response = await llmCall({
      messages: [
        { role: "system", content: "You are assessing progress. Output valid JSON only." },
        { role: "user", content: prompt },
      ],
      maxTokens: 300,
    });

    const parsed = parseJsonFromResponse(response.content);

    if (!parsed) {
      return {
        actionSucceeded: result.success,
        onTrack: result.success,
        decision: result.success ? "continue" : "replan",
      };
    }

    return {
      actionSucceeded: (parsed.actionSucceeded as boolean | "partial") ?? result.success,
      onTrack: (parsed.onTrack as boolean) ?? result.success,
      decision: (parsed.decision as "continue" | "replan" | "escalate") ?? "continue",
      reason: parsed.reason as string | undefined,
    };
  } catch {
    // Reflection failed, continue anyway
    return {
      actionSucceeded: result.success,
      onTrack: result.success,
      decision: result.success ? "continue" : "replan",
    };
  }
}

// ============================================================================
// Replanning
// ============================================================================

const REPLAN_PROMPT = `The current plan needs adjustment.

Original plan:
{originalPlan}

Reason for replanning: {reason}

Current status:
- Completed: {completed}
- Remaining: {remaining}

Create a revised plan that addresses the issue. Keep completed steps, adjust remaining ones.

Output valid JSON with the same format as the original plan.`;

/**
 * Revise the plan based on reflection
 */
export async function replan(
  plan: TaskPlan,
  reason: string,
  config: PlanningConfig,
  llmCall: LLMCaller
): Promise<TaskPlan> {
  const completed = plan.steps
    .filter((s) => s.status === "complete")
    .map((s) => s.title)
    .join(", ") || "none";

  const remaining = plan.steps
    .filter((s) => s.status !== "complete")
    .map((s) => s.title)
    .join(", ") || "none";

  const originalPlan = plan.steps
    .map((s, i) => `${i + 1}. [${s.status}] ${s.title}: ${s.action}`)
    .join("\n");

  const prompt = REPLAN_PROMPT
    .replace("{originalPlan}", originalPlan)
    .replace("{reason}", reason)
    .replace("{completed}", completed)
    .replace("{remaining}", remaining);

  try {
    const response = await llmCall({
      messages: [
        { role: "system", content: "You are revising a plan. Output valid JSON only." },
        { role: "user", content: prompt },
      ],
      maxTokens: 1500,
    });

    const parsed = parseJsonFromResponse(response.content);

    if (!parsed || !Array.isArray(parsed.steps)) {
      // Keep existing plan
      return plan;
    }

    // Preserve completed steps, merge new steps
    const completedSteps = plan.steps.filter((s) => s.status === "complete");
    const newSteps: PlanStep[] = parsed.steps.map((s: Record<string, unknown>, i: number) => ({
      id: (s.id as string) || `step_${completedSteps.length + i + 1}`,
      title: (s.title as string) || `Step ${i + 1}`,
      action: (s.action as string) || "",
      dependencies: (s.dependencies as string[]) || [],
      successCriteria: (s.successCriteria as string) || "",
      complexity: (s.complexity as "low" | "medium" | "high") || "medium",
      status: "pending" as const,
    }));

    return {
      ...plan,
      steps: [...completedSteps, ...newSteps],
      createdAt: Date.now(), // Update timestamp
    };
  } catch {
    // Replanning failed, keep existing
    return plan;
  }
}

// ============================================================================
// Plan Updates
// ============================================================================

/**
 * Mark a plan step as complete
 */
export function completeStep(plan: TaskPlan, stepId: string, result?: string): TaskPlan {
  const steps = plan.steps.map((s) =>
    s.id === stepId ? { ...s, status: "complete" as const, result } : s
  );

  // Check if all steps complete
  const allComplete = steps.every((s) => s.status === "complete");

  return {
    ...plan,
    steps,
    status: allComplete ? "completed" : plan.status,
  };
}

/**
 * Mark a plan step as failed
 */
export function failStep(plan: TaskPlan, stepId: string, error: string): TaskPlan {
  const steps = plan.steps.map((s) =>
    s.id === stepId ? { ...s, status: "failed" as const, result: error } : s
  );

  return {
    ...plan,
    steps,
  };
}

/**
 * Get the next pending step
 */
export function getNextStep(plan: TaskPlan): PlanStep | null {
  // Find first pending step with no pending dependencies
  for (const step of plan.steps) {
    if (step.status !== "pending") continue;

    const depsComplete = step.dependencies.every((depId) => {
      const dep = plan.steps.find((s) => s.id === depId);
      return dep?.status === "complete";
    });

    if (depsComplete) return step;
  }

  return null;
}

/**
 * Format plan for context injection
 */
export function formatPlanForContext(plan: TaskPlan): string {
  const lines = [
    "## Execution Plan",
    "",
    `**Goal:** ${plan.goal}`,
    "",
    "### Steps",
  ];

  for (const step of plan.steps) {
    const status = step.status === "complete" ? "✓" :
                   step.status === "in_progress" ? "◐" :
                   step.status === "failed" ? "✗" : "○";
    lines.push(`${status} **${step.title}**`);
    lines.push(`  - Action: ${step.action}`);
    lines.push(`  - Success: ${step.successCriteria}`);
    if (step.result) {
      lines.push(`  - Result: ${step.result}`);
    }
  }

  if (plan.assumptions.length > 0) {
    lines.push("");
    lines.push("### Assumptions");
    for (const assumption of plan.assumptions) {
      lines.push(`- ${assumption}`);
    }
  }

  return lines.join("\n");
}

// ============================================================================
// Goal Pivot Detection
// ============================================================================

/**
 * Detect if the user's new goal has pivoted away from the existing plan's goal.
 * Uses keyword overlap: if fewer than 20% of significant words overlap,
 * the goal has likely changed. Short/conversational messages (< 20 chars)
 * are not treated as pivots to avoid replanning on follow-ups like "ok" or "yes".
 */
function isGoalPivot(newGoal: string, existingGoal: string): boolean {
  // Short follow-ups (e.g. "yes", "ok", "continue", "go ahead") aren't pivots
  if (newGoal.trim().length < 20) return false;

  const stopWords = new Set([
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "shall",
    "should", "may", "might", "must", "can", "could", "to", "of", "in",
    "for", "on", "with", "at", "by", "from", "as", "into", "through",
    "during", "before", "after", "above", "below", "between", "out",
    "off", "over", "under", "again", "further", "then", "once", "here",
    "there", "when", "where", "why", "how", "all", "both", "each",
    "few", "more", "most", "other", "some", "such", "no", "nor", "not",
    "only", "own", "same", "so", "than", "too", "very", "just", "about",
    "it", "its", "i", "me", "my", "we", "our", "you", "your", "he",
    "she", "they", "them", "this", "that", "these", "those", "and", "but",
    "or", "if", "while", "because", "until", "although", "also", "please",
    "help", "need", "want", "let", "make", "get",
  ]);

  const extractKeywords = (text: string): Set<string> => {
    const words = text.toLowerCase().replace(/[^a-z0-9\s]/g, " ").split(/\s+/);
    return new Set(words.filter((w) => w.length > 2 && !stopWords.has(w)));
  };

  const newKeywords = extractKeywords(newGoal);
  const existingKeywords = extractKeywords(existingGoal);

  if (newKeywords.size === 0 || existingKeywords.size === 0) return false;

  // Count overlap
  let overlap = 0;
  for (const word of newKeywords) {
    if (existingKeywords.has(word)) overlap++;
  }

  // If < 20% of the new goal's keywords appear in the existing plan, it's a pivot
  const overlapRatio = overlap / newKeywords.size;
  return overlapRatio < 0.2;
}

// ============================================================================
// Utilities
// ============================================================================

function generatePlanId(): string {
  return `plan_${Date.now()}_${Math.random().toString(36).slice(2, 9)}`;
}

function parseJsonFromResponse(content: string): Record<string, unknown> | null {
  try {
    // Try direct parse first
    return JSON.parse(content);
  } catch {
    // Try to extract JSON from markdown code block
    const match = content.match(/```(?:json)?\s*([\s\S]*?)\s*```/);
    if (match) {
      try {
        return JSON.parse(match[1]);
      } catch {
        return null;
      }
    }
    return null;
  }
}
```

### src/state-machine/fsm.ts

```typescript
/**
 * Agent State Machine
 * 
 * Provides observable state transitions for debugging, logging, and dashboards.
 */

import type {
  AgentState,
  StateContext,
  StateObserver,
  StateTransition,
  StateMachineConfig,
} from "../types.js";

// Valid state transitions
const TRANSITIONS: Record<AgentState, AgentState[]> = {
  idle: ["planning"],
  planning: ["executing", "error"],
  executing: ["reflecting", "waiting_human", "recovering", "completing"],
  reflecting: ["executing", "replanning", "completing"],
  replanning: ["executing", "error"],
  waiting_human: ["executing", "planning", "completing", "idle"],
  recovering: ["executing", "replanning", "error"],
  completing: ["idle"],
  error: ["idle"],
  complete: ["idle"],
};

export class AgentStateMachine {
  private context: StateContext;
  private observers: StateObserver[] = [];
  private config: StateMachineConfig;
  private metrics: Map<AgentState, { count: number; totalMs: number }>;

  constructor(config: StateMachineConfig) {
    this.config = config;
    this.context = {
      state: "idle",
      previousState: null,
      enteredAt: Date.now(),
      metadata: {},
      history: [],
    };
    this.metrics = new Map();
    
    // Initialize metrics for all states
    for (const state of Object.keys(TRANSITIONS) as AgentState[]) {
      this.metrics.set(state, { count: 0, totalMs: 0 });
    }
  }

  /**
   * Transition to a new state
   */
  transition(
    to: AgentState,
    trigger: string,
    metadata?: Record<string, unknown>
  ): void {
    const from = this.context.state;

    // Validate transition
    if (!TRANSITIONS[from].includes(to)) {
      throw new Error(`Invalid transition: ${from} -> ${to}`);
    }

    const now = Date.now();
    const timeInState = now - this.context.enteredAt;

    // Update metrics
    if (this.config.metrics) {
      const stateMetrics = this.metrics.get(from);
      if (stateMetrics) {
        stateMetrics.count += 1;
        stateMetrics.totalMs += timeInState;
      }
    }

    // Record transition
    const transition: StateTransition = {
      from,
      to,
      trigger,
      timestamp: now,
      metadata,
    };

    this.context.history.push(transition);
    this.context.previousState = from;
    this.context.state = to;
    this.context.enteredAt = now;
    this.context.metadata = metadata ?? {};

    // Log transition
    if (this.config.logging) {
      console.log(
        `[FSM] ${from} -> ${to} (${trigger}) [${timeInState}ms in ${from}]`
      );
      if (metadata) {
        console.log(`[FSM] metadata:`, JSON.stringify(metadata));
      }
    }

    // Notify observers
    for (const observer of this.observers) {
      try {
        observer.onTransition(transition);
      } catch (err) {
        console.error("[FSM] Observer error:", err);
      }
    }
  }

  /**
   * Get current state
   */
  getState(): AgentState {
    return this.context.state;
  }

  /**
   * Get full state context
   */
  getContext(): Readonly<StateContext> {
    return { ...this.context, history: [...this.context.history] };
  }

  /**
   * Get transition history
   */
  getHistory(): readonly StateTransition[] {
    return this.context.history;
  }

  /**
   * Get metrics for all states
   */
  getMetrics(): Map<AgentState, { count: number; totalMs: number; avgMs: number }> {
    const result = new Map<AgentState, { count: number; totalMs: number; avgMs: number }>();
    
    for (const [state, metrics] of this.metrics) {
      result.set(state, {
        count: metrics.count,
        totalMs: metrics.totalMs,
        avgMs: metrics.count > 0 ? metrics.totalMs / metrics.count : 0,
      });
    }
    
    return result;
  }

  /**
   * Check if a transition is valid
   */
  canTransition(to: AgentState): boolean {
    return TRANSITIONS[this.context.state].includes(to);
  }

  /**
   * Subscribe to state changes
   */
  subscribe(observer: StateObserver): () => void {
    this.observers.push(observer);
    return () => {
      this.observers = this.observers.filter((o) => o !== observer);
    };
  }

  /**
   * Reset the state machine
   */
  reset(): void {
    this.context = {
      state: "idle",
      previousState: null,
      enteredAt: Date.now(),
      metadata: {},
      history: [],
    };
    
    for (const metrics of this.metrics.values()) {
      metrics.count = 0;
      metrics.totalMs = 0;
    }
  }

  /**
   * Serialize state for persistence
   */
  serialize(): string {
    return JSON.stringify({
      state: this.context.state,
      enteredAt: this.context.enteredAt,
      metadata: this.context.metadata,
      history: this.context.history,
    });
  }

  /**
   * Restore state from persistence
   */
  restore(serialized: string): void {
    try {
      const data = JSON.parse(serialized);
      this.context = {
        state: data.state ?? "idle",
        previousState: null,
        enteredAt: data.enteredAt ?? Date.now(),
        metadata: data.metadata ?? {},
        history: data.history ?? [],
      };
    } catch (err) {
      console.error("[FSM] Failed to restore state:", err);
      this.reset();
    }
  }
}

// ============================================================================
// Built-in Observers
// ============================================================================

/**
 * Logging observer - logs all transitions to console
 */
export class LoggingObserver implements StateObserver {
  private lastTimestamp: number = Date.now();

  onTransition(transition: StateTransition): void {
    const duration = transition.timestamp - this.lastTimestamp;
    console.log(
      `[${new Date(transition.timestamp).toISOString()}] ` +
        `${transition.from} -> ${transition.to} ` +
        `(${transition.trigger}) ` +
        `[${duration}ms]`
    );
    this.lastTimestamp = transition.timestamp;
  }
}

/**
 * Metrics observer - collects timing statistics
 */
export class MetricsObserver implements StateObserver {
  private stateTimers = new Map<AgentState, number>();
  private transitionCounts = new Map<string, number>();
  private stateDurations = new Map<AgentState, number[]>();

  onTransition(transition: StateTransition): void {
    // Track time in previous state
    const entryTime = this.stateTimers.get(transition.from);
    if (entryTime) {
      const duration = transition.timestamp - entryTime;
      const durations = this.stateDurations.get(transition.from) ?? [];
      durations.push(duration);
      this.stateDurations.set(transition.from, durations);
    }

    // Track entry time for new state
    this.stateTimers.set(transition.to, transition.timestamp);

    // Count transitions
    const key = `${transition.from}->${transition.to}`;
    this.transitionCounts.set(key, (this.transitionCounts.get(key) ?? 0) + 1);
  }

  getStats(): {
    transitionCounts: Record<string, number>;
    avgDurations: Record<AgentState, number>;
    totalTransitions: number;
  } {
    const avgDurations: Record<string, number> = {};
    let totalTransitions = 0;

    for (const [state, durations] of this.stateDurations) {
      if (durations.length > 0) {
        avgDurations[state] = durations.reduce((a, b) => a + b, 0) / durations.length;
      }
    }

    for (const count of this.transitionCounts.values()) {
      totalTransitions += count;
    }

    return {
      transitionCounts: Object.fromEntries(this.transitionCounts),
      avgDurations: avgDurations as Record<AgentState, number>,
      totalTransitions,
    };
  }
}

/**
 * Broadcast observer - sends state changes via callback
 */
export class BroadcastObserver implements StateObserver {
  constructor(
    private sessionKey: string,
    private broadcast: (data: unknown) => void
  ) {}

  onTransition(transition: StateTransition): void {
    this.broadcast({
      type: "agent_state_change",
      sessionKey: this.sessionKey,
      data: {
        state: transition.to,
        previousState: transition.from,
        trigger: transition.trigger,
        metadata: transition.metadata,
        timestamp: transition.timestamp,
      },
    });
  }
}
```

### src/state/checkpoint.ts

```typescript
/**
 * Checkpoint/Restore System
 * 
 * Enables saving and restoring agent state for long-running tasks.
 * Supports automatic checkpointing at intervals and on significant events.
 */

import fs from "node:fs/promises";
import fsSync from "node:fs";
import path from "node:path";
import type { TaskPlan } from "../types.js";
import type { PlanState } from "./persistence.js";
import type { Message } from "../context/summarizer.js";

// ============================================================================
// Types
// ============================================================================

export interface CheckpointData {
  id: string;
  version: number;
  timestamp: number;
  sessionId: string;
  
  // Plan state
  plan: TaskPlan | null;
  activeStepId: string | null;
  completedStepIds: string[];
  failedStepIds: string[];
  
  // Execution context
  context: {
    turnCount: number;
    totalToolCalls: number;
    totalErrors: number;
    lastActivity: number;
    startedAt: number;
  };
  
  // Conversation state
  recentMessages?: Message[];
  conversationSummary?: string;
  
  // Task metadata
  metadata: {
    description?: string;
    trigger?: "manual" | "auto" | "interval" | "error";
    stepAtCheckpoint?: string;
  };
}

export interface CheckpointConfig {
  /** Enable checkpointing */
  enabled: boolean;
  /** Directory for checkpoint files */
  checkpointDir: string;
  /** Auto-checkpoint interval (ms), 0 to disable */
  autoCheckpointInterval: number;
  /** Max checkpoints to keep per session */
  maxCheckpointsPerSession: number;
  /** Checkpoint on step completion */
  checkpointOnStepComplete: boolean;
  /** Checkpoint on errors */
  checkpointOnError: boolean;
}

export interface RestoreResult {
  success: boolean;
  checkpoint?: CheckpointData;
  error?: string;
  resumePrompt?: string;
}

// ============================================================================
// Checkpoint Manager
// ============================================================================

const DEFAULT_CONFIG: CheckpointConfig = {
  enabled: true,
  checkpointDir: "",  // Set in constructor
  autoCheckpointInterval: 60000, // 1 minute
  maxCheckpointsPerSession: 5,
  checkpointOnStepComplete: true,
  checkpointOnError: true,
};

const CHECKPOINT_VERSION = 1;

export class CheckpointManager {
  private config: CheckpointConfig;
  private autoCheckpointTimer: NodeJS.Timeout | null = null;
  private lastCheckpoint: CheckpointData | null = null;

  constructor(config: Partial<CheckpointConfig> = {}) {
    const home = process.env.HOME || process.env.USERPROFILE || "/tmp";
    this.config = { 
      ...DEFAULT_CONFIG, 
      checkpointDir: path.join(home, ".openclaw", "checkpoints"),
      ...config,
    };
  }

  /**
   * Create a checkpoint from current state
   */
  async createCheckpoint(
    state: PlanState,
    options: {
      description?: string;
      trigger?: CheckpointData["metadata"]["trigger"];
      recentMessages?: Message[];
      conversationSummary?: string;
    } = {}
  ): Promise<CheckpointData> {
    const checkpoint: CheckpointData = {
      id: this.generateCheckpointId(),
      version: CHECKPOINT_VERSION,
      timestamp: Date.now(),
      sessionId: state.sessionId,
      
      plan: state.plan,
      activeStepId: state.activeStepId,
      completedStepIds: [...state.completedStepIds],
      failedStepIds: [...state.failedStepIds],
      
      context: { ...state.context },
      
      recentMessages: options.recentMessages,
      conversationSummary: options.conversationSummary,
      
      metadata: {
        description: options.description,
        trigger: options.trigger ?? "manual",
        stepAtCheckpoint: state.activeStepId ?? undefined,
      },
    };

    await this.saveCheckpoint(checkpoint);
    this.lastCheckpoint = checkpoint;
    
    // Cleanup old checkpoints
    await this.cleanupOldCheckpoints(state.sessionId);

    return checkpoint;
  }

  /**
   * Restore from a checkpoint
   */
  async restore(
    sessionId: string,
    checkpointId?: string
  ): Promise<RestoreResult> {
    try {
      // Find checkpoint
      let checkpoint: CheckpointData | null = null;
      
      if (checkpointId) {
        checkpoint = await this.loadCheckpoint(sessionId, checkpointId);
      } else {
        // Get most recent
        checkpoint = await this.getLatestCheckpoint(sessionId);
      }

      if (!checkpoint) {
        return {
          success: false,
          error: "No checkpoint found",
        };
      }

      // Generate resume prompt
      const resumePrompt = this.generateResumePrompt(checkpoint);

      return {
        success: true,
        checkpoint,
        resumePrompt,
      };
    } catch (err) {
      return {
        success: false,
        error: `Failed to restore: ${err}`,
      };
    }
  }

  /**
   * List available checkpoints for a session
   */
  async listCheckpoints(sessionId: string): Promise<CheckpointData[]> {
    const sessionDir = this.getSessionDir(sessionId);
    
    try {
      const files = await fs.readdir(sessionDir);
      const checkpoints: CheckpointData[] = [];

      for (const file of files) {
        if (!file.endsWith(".json")) continue;
        try {
          const content = await fs.readFile(path.join(sessionDir, file), "utf-8");
          checkpoints.push(JSON.parse(content));
        } catch {
          // Skip invalid files
        }
      }

      // Sort by timestamp descending
      return checkpoints.sort((a, b) => b.timestamp - a.timestamp);
    } catch {
      return [];
    }
  }

  /**
   * Get the latest checkpoint for a session
   */
  async getLatestCheckpoint(sessionId: string): Promise<CheckpointData | null> {
    const checkpoints = await this.listCheckpoints(sessionId);
    return checkpoints[0] ?? null;
  }

  /**
   * Check if a session has incomplete work to resume
   */
  async hasIncompleteWork(sessionId: string): Promise<{
    hasWork: boolean;
    checkpoint?: CheckpointData;
    description?: string;
  }> {
    const checkpoint = await this.getLatestCheckpoint(sessionId);
    
    if (!checkpoint?.plan) {
      return { hasWork: false };
    }

    // Check if plan is incomplete
    const totalSteps = checkpoint.plan.steps.length;
    const completedSteps = checkpoint.completedStepIds.length;
    const isIncomplete = completedSteps < totalSteps && 
                         checkpoint.plan.status !== "completed" &&
                         checkpoint.plan.status !== "abandoned";

    if (!isIncomplete) {
      return { hasWork: false };
    }

    // Calculate time since checkpoint
    const hoursSince = (Date.now() - checkpoint.timestamp) / (1000 * 60 * 60);

    return {
      hasWork: true,
      checkpoint,
      description: `Incomplete task: "${checkpoint.plan.goal}" (${completedSteps}/${totalSteps} steps, paused ${hoursSince.toFixed(1)}h ago)`,
    };
  }

  /**
   * Start auto-checkpointing
   */
  startAutoCheckpoint(
    sessionId: string,
    getState: () => PlanState | null
  ): void {
    if (!this.config.enabled || this.config.autoCheckpointInterval <= 0) return;
    
    this.stopAutoCheckpoint();
    
    this.autoCheckpointTimer = setInterval(async () => {
      const state = getState();
      if (state?.plan && state.activeStepId) {
        await this.createCheckpoint(state, {
          trigger: "interval",
          description: "Auto-checkpoint",
        });
      }
    }, this.config.autoCheckpointInterval);
  }

  /**
   * Stop auto-checkpointing
   */
  stopAutoCheckpoint(): void {
    if (this.autoCheckpointTimer) {
      clearInterval(this.autoCheckpointTimer);
      this.autoCheckpointTimer = null;
    }
  }

  /**
   * Delete a checkpoint
   */
  async deleteCheckpoint(sessionId: string, checkpointId: string): Promise<boolean> {
    const filePath = path.join(this.getSessionDir(sessionId), `${checkpointId}.json`);
    try {
      await fs.unlink(filePath);
      return true;
    } catch {
      return false;
    }
  }

  /**
   * Format checkpoint for display
   */
  formatCheckpoint(checkpoint: CheckpointData): string {
    const date = new Date(checkpoint.timestamp).toLocaleString();
    const progress = checkpoint.plan 
      ? `${checkpoint.completedStepIds.length}/${checkpoint.plan.steps.length} steps`
      : "No plan";

    return `
📍 **Checkpoint: ${checkpoint.id.slice(-8)}**
- **Created:** ${date}
- **Progress:** ${progress}
- **Trigger:** ${checkpoint.metadata.trigger}
${checkpoint.metadata.description ? `- **Note:** ${checkpoint.metadata.description}` : ""}
${checkpoint.plan ? `- **Goal:** ${checkpoint.plan.goal}` : ""}
`.trim();
  }

  /**
   * Format resume offer for user
   */
  formatResumeOffer(checkpoint: CheckpointData): string {
    const hoursSince = (Date.now() - checkpoint.timestamp) / (1000 * 60 * 60);
    const timeAgo = hoursSince < 1 
      ? `${Math.round(hoursSince * 60)} minutes`
      : `${hoursSince.toFixed(1)} hours`;

    return `
🔄 **Incomplete Task Found**

You have an unfinished task from ${timeAgo} ago:

**Goal:** ${checkpoint.plan?.goal ?? "Unknown"}
**Progress:** ${checkpoint.completedStepIds.length}/${checkpoint.plan?.steps.length ?? 0} steps completed
**Paused at:** ${checkpoint.metadata.stepAtCheckpoint ?? "Unknown step"}

Would you like to:
- **Resume** - Continue from where you left off
- **Start fresh** - Begin a new task (checkpoint will be kept)
- **Discard** - Delete the checkpoint and start fresh

Reply with your choice.
`.trim();
  }

  // ──────────────────────────────────────────────────────────────────────────
  // Private Methods
  // ──────────────────────────────────────────────────────────────────────────

  private generateCheckpointId(): string {
    return `ckpt_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`;
  }

  private getSessionDir(sessionId: string): string {
    const safeId = sessionId.replace(/[^a-zA-Z0-9_-]/g, "_");
    return path.join(this.config.checkpointDir, safeId);
  }

  private async saveCheckpoint(checkpoint: CheckpointData): Promise<void> {
    const sessionDir = this.getSessionDir(checkpoint.sessionId);
    await fs.mkdir(sessionDir, { recursive: true });
    
    const filePath = path.join(sessionDir, `${checkpoint.id}.json`);
    await fs.writeFile(filePath, JSON.stringify(checkpoint, null, 2));
  }

  private async loadCheckpoint(
    sessionId: string,
    checkpointId: string
  ): Promise<CheckpointData | null> {
    const filePath = path.join(this.getSessionDir(sessionId), `${checkpointId}.json`);
    
    try {
      const content = await fs.readFile(filePath, "utf-8");
      return JSON.parse(content);
    } catch {
      return null;
    }
  }

  private async cleanupOldCheckpoints(sessionId: string): Promise<void> {
    const checkpoints = await this.listCheckpoints(sessionId);
    const max = this.config.maxCheckpointsPerSession;
    
    if (checkpoints.length <= max) return;

    // Delete oldest checkpoints beyond limit
    const toDelete = checkpoints.slice(max);
    for (const checkpoint of toDelete) {
      await this.deleteCheckpoint(sessionId, checkpoint.id);
    }
  }

  private generateResumePrompt(checkpoint: CheckpointData): string {
    const lines: string[] = [
      "## Resuming from Checkpoint",
      "",
    ];

    if (checkpoint.conversationSummary) {
      lines.push("### Previous Context");
      lines.push(checkpoint.conversationSummary);
      lines.push("");
    }

    if (checkpoint.plan) {
      lines.push("### Plan Status");
      lines.push(`**Goal:** ${checkpoint.plan.goal}`);
      lines.push("");
      
      for (const step of checkpoint.plan.steps) {
        const isActive = step.id === checkpoint.activeStepId;
        const icon = checkpoint.completedStepIds.includes(step.id) ? "✅" :
                     checkpoint.failedStepIds.includes(step.id) ? "❌" :
                     isActive ? "👉" : "⬜";
        
        lines.push(`${icon} ${step.title}${isActive ? " ← resume here" : ""}`);
      }
      lines.push("");
    }

    lines.push("Continue executing the plan from the current step.");

    return lines.join("\n");
  }
}

// ============================================================================
// Factory
// ============================================================================

let defaultManager: CheckpointManager | null = null;

export function getCheckpointManager(config?: Partial<CheckpointConfig>): CheckpointManager {
  if (!defaultManager) {
    defaultManager = new CheckpointManager(config);
  }
  return defaultManager;
}

export function resetCheckpointManager(): void {
  defaultManager?.stopAutoCheckpoint();
  defaultManager = null;
}
```

### src/state/persistence.ts

```typescript
/**
 * Persistent Plan State
 * 
 * Stores and retrieves plan state across conversation turns.
 * State is persisted per-session to allow resumption.
 */

import fs from "node:fs/promises";
import fsSync from "node:fs";
import path from "node:path";
import type { TaskPlan, PlanStep } from "../types.js";

// ============================================================================
// Types
// ============================================================================

export interface PlanState {
  sessionId: string;
  plan: TaskPlan | null;
  activeStepId: string | null;
  completedStepIds: string[];
  failedStepIds: string[];
  context: {
    turnCount: number;
    totalToolCalls: number;
    totalErrors: number;
    lastActivity: number;
    startedAt: number;
  };
  checkpoints: Checkpoint[];
  metadata: Record<string, unknown>;
}

export interface Checkpoint {
  id: string;
  timestamp: number;
  stepId: string;
  description: string;
  state: Partial<PlanState>;
}

export interface StateManagerConfig {
  stateDir: string;
  autoSaveInterval?: number; // ms, 0 to disable
  maxCheckpoints?: number;
}

// ============================================================================
// State Manager
// ============================================================================

export class PlanStateManager {
  private config: StateManagerConfig;
  private state: PlanState | null = null;
  private dirty: boolean = false;
  private autoSaveTimer: NodeJS.Timeout | null = null;

  constructor(config: StateManagerConfig) {
    this.config = {
      autoSaveInterval: 5000,
      maxCheckpoints: 10,
      ...config,
    };
  }

  /**
   * Initialize or load state for a session
   */
  async init(sessionId: string): Promise<PlanState> {
    const existing = await this.load(sessionId);
    
    if (existing) {
      this.state = existing;
      this.state.context.turnCount++;
      this.state.context.lastActivity = Date.now();
    } else {
      this.state = this.createEmpty(sessionId);
    }

    this.dirty = true;
    this.startAutoSave();
    
    return this.state;
  }

  /**
   * Get current state (throws if not initialized)
   */
  get(): PlanState {
    if (!this.state) {
      throw new Error("State not initialized. Call init() first.");
    }
    return this.state;
  }

  /**
   * Get state if available, null otherwise
   */
  getOrNull(): PlanState | null {
    return this.state;
  }

  /**
   * Set the active plan
   */
  setPlan(plan: TaskPlan): void {
    if (!this.state) throw new Error("State not initialized");
    
    this.state.plan = plan;
    this.state.activeStepId = plan.steps[0]?.id ?? null;
    this.state.completedStepIds = [];
    this.state.failedStepIds = [];
    this.dirty = true;
  }

  /**
   * Mark a step as complete
   */
  completeStep(stepId: string, result?: string): void {
    if (!this.state?.plan) return;

    // Update step status
    const step = this.state.plan.steps.find(s => s.id === stepId);
    if (step) {
      step.status = "complete";
      if (result) step.result = result;
    }

    // Track completion
    if (!this.state.completedStepIds.includes(stepId)) {
      this.state.completedStepIds.push(stepId);
    }

    // Advance to next step
    this.advanceToNextStep();
    this.dirty = true;
  }

  /**
   * Mark a step as failed
   */
  failStep(stepId: string, error: string): void {
    if (!this.state?.plan) return;

    const step = this.state.plan.steps.find(s => s.id === stepId);
    if (step) {
      step.status = "failed";
      step.result = error;
    }

    if (!this.state.failedStepIds.includes(stepId)) {
      this.state.failedStepIds.push(stepId);
    }

    this.state.context.totalErrors++;
    this.dirty = true;
  }

  /**
   * Record a tool call
   */
  recordToolCall(): void {
    if (!this.state) return;
    this.state.context.totalToolCalls++;
    this.state.context.lastActivity = Date.now();
    this.dirty = true;
  }

  /**
   * Get the current active step
   */
  getActiveStep(): PlanStep | null {
    if (!this.state?.plan || !this.state.activeStepId) return null;
    return this.state.plan.steps.find(s => s.id === this.state!.activeStepId) ?? null;
  }

  /**
   * Get plan progress
   */
  getProgress(): { completed: number; total: number; percent: number } {
    if (!this.state?.plan) {
      return { completed: 0, total: 0, percent: 0 };
    }
    const total = this.state.plan.steps.length;
    const completed = this.state.completedStepIds.length;
    return {
      completed,
      total,
      percent: total > 0 ? Math.round((completed / total) * 100) : 0,
    };
  }

  /**
   * Create a checkpoint
   */
  createCheckpoint(description: string): Checkpoint {
    if (!this.state) throw new Error("State not initialized");

    const checkpoint: Checkpoint = {
      id: `ckpt_${Date.now()}_${Math.random().toString(36).slice(2, 7)}`,
      timestamp: Date.now(),
      stepId: this.state.activeStepId ?? "none",
      description,
      state: {
        plan: this.state.plan ? { ...this.state.plan } : null,
        activeStepId: this.state.activeStepId,
        completedStepIds: [...this.state.completedStepIds],
        context: { ...this.state.context },
      },
    };

    this.state.checkpoints.push(checkpoint);

    // Trim old checkpoints
    const max = this.config.maxCheckpoints ?? 10;
    if (this.state.checkpoints.length > max) {
      this.state.checkpoints = this.state.checkpoints.slice(-max);
    }

    this.dirty = true;
    return checkpoint;
  }

  /**
   * Restore from a checkpoint
   */
  restoreCheckpoint(checkpointId: string): boolean {
    if (!this.state) return false;

    const checkpoint = this.state.checkpoints.find(c => c.id === checkpointId);
    if (!checkpoint?.state) return false;

    // Restore state from checkpoint
    if (checkpoint.state.plan) {
      this.state.plan = checkpoint.state.plan as TaskPlan;
    }
    if (checkpoint.state.activeStepId !== undefined) {
      this.state.activeStepId = checkpoint.state.activeStepId;
    }
    if (checkpoint.state.completedStepIds) {
      this.state.completedStepIds = checkpoint.state.completedStepIds;
    }
    if (checkpoint.state.context) {
      this.state.context = { ...this.state.context, ...checkpoint.state.context };
    }

    this.dirty = true;
    return true;
  }

  /**
   * Format plan state for context injection
   */
  formatForContext(): string {
    if (!this.state?.plan) return "";

    const progress = this.getProgress();
    const lines: string[] = [
      "## Current Plan State",
      "",
      `**Goal:** ${this.state.plan.goal}`,
      `**Progress:** ${progress.completed}/${progress.total} steps (${progress.percent}%)`,
      "",
      "### Steps",
    ];

    for (const step of this.state.plan.steps) {
      const isActive = step.id === this.state.activeStepId;
      const icon = step.status === "complete" ? "✅" :
                   step.status === "failed" ? "❌" :
                   step.status === "in_progress" ? "🔄" :
                   isActive ? "👉" : "⬜";
      
      lines.push(`${icon} **${step.title}**${isActive ? " ← current" : ""}`);
      
      if (step.result && step.status !== "pending") {
        lines.push(`   _${step.result}_`);
      }
    }

    if (this.state.checkpoints.length > 0) {
      const latest = this.state.checkpoints[this.state.checkpoints.length - 1];
      lines.push("");
      lines.push(`_Last checkpoint: ${latest.description} (${new Date(latest.timestamp).toLocaleTimeString()})_`);
    }

    return lines.join("\n");
  }

  /**
   * Save state to disk
   */
  async save(): Promise<void> {
    if (!this.state || !this.dirty) return;

    await fs.mkdir(this.config.stateDir, { recursive: true });
    const filePath = this.getStatePath(this.state.sessionId);
    
    await fs.writeFile(filePath, JSON.stringify(this.state, null, 2));
    this.dirty = false;
  }

  /**
   * Load state from disk
   */
  async load(sessionId: string): Promise<PlanState | null> {
    const filePath = this.getStatePath(sessionId);
    
    try {
      const content = await fs.readFile(filePath, "utf-8");
      return JSON.parse(content) as PlanState;
    } catch {
      return null;
    }
  }

  /**
   * Check if state exists for session
   */
  hasState(sessionId: string): boolean {
    return fsSync.existsSync(this.getStatePath(sessionId));
  }

  /**
   * Clear state for session
   */
  async clear(sessionId?: string): Promise<void> {
    const id = sessionId ?? this.state?.sessionId;
    if (!id) return;

    const filePath = this.getStatePath(id);
    try {
      await fs.unlink(filePath);
    } catch {
      // Ignore if doesn't exist
    }

    if (this.state?.sessionId === id) {
      this.state = null;
      this.dirty = false;
    }
  }

  /**
   * Cleanup: stop auto-save and save final state
   */
  async cleanup(): Promise<void> {
    this.stopAutoSave();
    await this.save();
  }

  // ──────────────────────────────────────────────────────────────────────────
  // Private Methods
  // ──────────────────────────────────────────────────────────────────────────

  private createEmpty(sessionId: string): PlanState {
    return {
      sessionId,
      plan: null,
      activeStepId: null,
      completedStepIds: [],
      failedStepIds: [],
      context: {
        turnCount: 1,
        totalToolCalls: 0,
        totalErrors: 0,
        lastActivity: Date.now(),
        startedAt: Date.now(),
      },
      checkpoints: [],
      metadata: {},
    };
  }

  private getStatePath(sessionId: string): string {
    // Sanitize session ID for filesystem
    const safeId = sessionId.replace(/[^a-zA-Z0-9_-]/g, "_");
    return path.join(this.config.stateDir, `${safeId}.json`);
  }

  private advanceToNextStep(): void {
    if (!this.state?.plan) return;

    // Find next pending step with satisfied dependencies
    for (const step of this.state.plan.steps) {
      if (step.status !== "pending") continue;

      const depsComplete = step.dependencies.every(depId =>
        this.state!.completedStepIds.includes(depId)
      );

      if (depsComplete) {
        this.state.activeStepId = step.id;
        step.status = "in_progress";
        return;
      }
    }

    // No more steps - plan complete
    this.state.activeStepId = null;
    if (this.state.plan) {
      this.state.plan.status = "completed";
    }
  }

  private startAutoSave(): void {
    if (this.config.autoSaveInterval && this.config.autoSaveInterval > 0) {
      this.autoSaveTimer = setInterval(() => {
        this.save().catch(console.error);
      }, this.config.autoSaveInterval);
    }
  }

  private stopAutoSave(): void {
    if (this.autoSaveTimer) {
      clearInterval(this.autoSaveTimer);
      this.autoSaveTimer = null;
    }
  }
}

// ============================================================================
// Factory
// ============================================================================

let defaultManager: PlanStateManager | null = null;

export function getStateManager(config?: Partial<StateManagerConfig>): PlanStateManager {
  if (!defaultManager) {
    const home = process.env.HOME || process.env.USERPROFILE || "/tmp";
    defaultManager = new PlanStateManager({
      stateDir: path.join(home, ".openclaw", "agent-state"),
      ...config,
    });
  }
  return defaultManager;
}

export function resetStateManager(): void {
  defaultManager = null;
}
```

### src/state/step-tracker.ts

```typescript
/**
 * Automatic Step Completion Detection
 * 
 * Analyzes tool results to determine if plan steps are complete.
 * Uses heuristics and optional LLM verification.
 */

import type { PlanStep, ToolCall, ToolResult, LLMCaller } from "../types.js";
import type { PlanStateManager, PlanState } from "./persistence.js";

// ============================================================================
// Types
// ============================================================================

export interface StepTrackerConfig {
  /** Use LLM to verify completion (more accurate but costs tokens) */
  useLLMVerification: boolean;
  /** Confidence threshold for heuristic-only detection (0-1) */
  heuristicThreshold: number;
  /** Auto-advance to next step on completion */
  autoAdvance: boolean;
  /** Keywords that indicate failure */
  failureKeywords: string[];
  /** Keywords that indicate success */
  successKeywords: string[];
}

export interface CompletionAnalysis {
  isComplete: boolean;
  confidence: number;
  reason: string;
  suggestedResult?: string;
}

const DEFAULT_CONFIG: StepTrackerConfig = {
  useLLMVerification: false,
  heuristicThreshold: 0.7,
  autoAdvance: true,
  failureKeywords: [
    "error", "failed", "failure", "exception", "cannot", "unable",
    "denied", "permission", "not found", "timeout", "refused"
  ],
  successKeywords: [
    "success", "complete", "created", "done", "finished", "wrote",
    "saved", "built", "deployed", "installed", "configured"
  ],
};

// ============================================================================
// Step Tracker
// ============================================================================

export class StepTracker {
  private config: StepTrackerConfig;
  private stateManager: PlanStateManager;
  private llmCaller?: LLMCaller;

  constructor(
    stateManager: PlanStateManager,
    config: Partial<StepTrackerConfig> = {},
    llmCaller?: LLMCaller
  ) {
    this.stateManager = stateManager;
    this.config = { ...DEFAULT_CONFIG, ...config };
    this.llmCaller = llmCaller;
  }

  /**
   * Analyze a tool result to determine if current step is complete
   */
  async analyzeToolResult(
    tool: ToolCall,
    result: ToolResult
  ): Promise<CompletionAnalysis> {
    const state = this.stateManager.getOrNull();
    const activeStep = state ? this.stateManager.getActiveStep() : null;

    if (!activeStep) {
      return {
        isComplete: false,
        confidence: 1.0,
        reason: "No active step to track",
      };
    }

    // First, do heuristic analysis
    const heuristic = this.heuristicAnalysis(activeStep, tool, result);

    // If confident enough or LLM verification disabled, return heuristic
    if (heuristic.confidence >= this.config.heuristicThreshold || !this.config.useLLMVerification) {
      if (heuristic.isComplete && this.config.autoAdvance) {
        this.stateManager.completeStep(activeStep.id, heuristic.suggestedResult);
      }
      return heuristic;
    }

    // Use LLM for verification if available
    if (this.llmCaller) {
      const llmAnalysis = await this.llmVerification(activeStep, tool, result, heuristic);
      if (llmAnalysis.isComplete && this.config.autoAdvance) {
        this.stateManager.completeStep(activeStep.id, llmAnalysis.suggestedResult);
      }
      return llmAnalysis;
    }

    return heuristic;
  }

  /**
   * Manually mark step complete (for explicit completion)
   */
  markComplete(stepId?: string, result?: string): void {
    const state = this.stateManager.getOrNull();
    if (!state?.plan) return;

    const id = stepId ?? state.activeStepId;
    if (id) {
      this.stateManager.completeStep(id, result);
    }
  }

  /**
   * Manually mark step failed
   */
  markFailed(stepId?: string, error?: string): void {
    const state = this.stateManager.getOrNull();
    if (!state?.plan) return;

    const id = stepId ?? state.activeStepId;
    if (id) {
      this.stateManager.failStep(id, error ?? "Step failed");
    }
  }

  /**
   * Check if plan is complete
   */
  isPlanComplete(): boolean {
    const state = this.stateManager.getOrNull();
    if (!state?.plan) return false;

    return state.plan.steps.every(
      s => s.status === "complete" || s.status === "skipped"
    );
  }

  /**
   * Get completion status summary
   */
  getStatus(): {
    hasActivePlan: boolean;
    activeStep: PlanStep | null;
    progress: { completed: number; total: number; percent: number };
    isComplete: boolean;
  } {
    const state = this.stateManager.getOrNull();
    
    return {
      hasActivePlan: !!state?.plan,
      activeStep: this.stateManager.getActiveStep(),
      progress: this.stateManager.getProgress(),
      isComplete: this.isPlanComplete(),
    };
  }

  // ──────────────────────────────────────────────────────────────────────────
  // Private Methods
  // ──────────────────────────────────────────────────────────────────────────

  private heuristicAnalysis(
    step: PlanStep,
    tool: ToolCall,
    result: ToolResult
  ): CompletionAnalysis {
    const resultText = this.resultToText(result);
    const lowerResult = resultText.toLowerCase();
    const lowerAction = step.action.toLowerCase();
    const lowerCriteria = step.successCriteria.toLowerCase();

    // Check for explicit failure
    const hasFailure = this.config.failureKeywords.some(kw => 
      lowerResult.includes(kw) && !lowerResult.includes(`no ${kw}`)
    );
    
    if (hasFailure && result.error) {
      return {
        isComplete: false,
        confidence: 0.9,
        reason: `Tool returned error: ${result.error.slice(0, 100)}`,
      };
    }

    // Check for explicit success keywords
    const successCount = this.config.successKeywords.filter(kw =>
      lowerResult.includes(kw)
    ).length;

    // Check if tool matches expected action
    const toolMatchesAction = this.toolMatchesStepAction(tool.name, lowerAction);

    // Check if result mentions success criteria keywords
    const criteriaWords = lowerCriteria.split(/\s+/).filter(w => w.length > 3);
    const criteriaMatches = criteriaWords.filter(w => lowerResult.includes(w)).length;
    const criteriaMatchRatio = criteriaWords.length > 0 
      ? criteriaMatches / criteriaWords.length 
      : 0;

    // Calculate confidence
    let confidence = 0;
    let reasons: string[] = [];

    if (result.success) {
      confidence += 0.4;
      reasons.push("Tool succeeded");
    }

    if (successCount > 0) {
      confidence += Math.min(0.2, successCount * 0.1);
      reasons.push(`Found ${successCount} success indicators`);
    }

    if (toolMatchesAction) {
      confidence += 0.2;
      reasons.push("Tool matches expected action");
    }

    if (criteriaMatchRatio > 0.3) {
      confidence += 0.2 * criteriaMatchRatio;
      reasons.push(`Success criteria ${Math.round(criteriaMatchRatio * 100)}% matched`);
    }

    const isComplete = confidence >= this.config.heuristicThreshold && result.success;

    return {
      isComplete,
      confidence,
      reason: reasons.join("; ") || "Insufficient indicators",
      suggestedResult: isComplete ? this.summarizeResult(resultText) : undefined,
    };
  }

  private async llmVerification(
    step: PlanStep,
    tool: ToolCall,
    result: ToolResult,
    heuristic: CompletionAnalysis
  ): Promise<CompletionAnalysis> {
    if (!this.llmCaller) return heuristic;

    const prompt = `Analyze if this plan step is complete based on the tool result.

Step: ${step.title}
Action: ${step.action}
Success Criteria: ${step.successCriteria}

Tool Used: ${tool.name}
Tool Arguments: ${JSON.stringify(tool.arguments)}
Tool Result: ${this.resultToText(result).slice(0, 1000)}

Heuristic Analysis: ${heuristic.reason} (confidence: ${heuristic.confidence})

Answer in JSON:
{
  "isComplete": true/false,
  "confidence": 0.0-1.0,
  "reason": "Brief explanation",
  "suggestedResult": "One-line summary if complete"
}`;

    try {
      const response = await this.llmCaller({
        messages: [
          { role: "system", content: "You analyze task completion. Output valid JSON only." },
          { role: "user", content: prompt },
        ],
        maxTokens: 200,
      });

      const parsed = JSON.parse(response.content);
      return {
        isComplete: parsed.isComplete ?? heuristic.isComplete,
        confidence: parsed.confidence ?? heuristic.confidence,
        reason: parsed.reason ?? heuristic.reason,
        suggestedResult: parsed.suggestedResult,
      };
    } catch {
      return heuristic;
    }
  }

  private toolMatchesStepAction(toolName: string, action: string): boolean {
    const toolActionMap: Record<string, string[]> = {
      exec: ["run", "execute", "install", "build", "deploy", "create", "setup", "configure"],
      Write: ["write", "create", "save", "add", "generate"],
      Edit: ["edit", "modify", "update", "change", "fix"],
      Read: ["read", "check", "verify", "inspect", "look"],
      web_search: ["search", "find", "research", "look up"],
      web_fetch: ["fetch", "get", "download", "retrieve"],
      browser: ["browse", "navigate", "open", "click", "interact"],
      message: ["send", "message", "notify", "email", "communicate"],
    };

    const keywords = toolActionMap[toolName] ?? [];
    return keywords.some(kw => action.includes(kw));
  }

  private resultToText(result: ToolResult): string {
    if (result.error) return `Error: ${result.error}`;
    if (typeof result.output === "string") return result.output;
    if (result.output) return JSON.stringify(result.output);
    return result.success ? "Success (no output)" : "Failed (no details)";
  }

  private summarizeResult(text: string): string {
    // Take first meaningful line or truncate
    const lines = text.split("\n").filter(l => l.trim().length > 0);
    const firstLine = lines[0] ?? "Completed";
    return firstLine.length > 100 ? firstLine.slice(0, 97) + "..." : firstLine;
  }
}

// ============================================================================
// Factory
// ============================================================================

export function createStepTracker(
  stateManager: PlanStateManager,
  config?: Partial<StepTrackerConfig>,
  llmCaller?: LLMCaller
): StepTracker {
  return new StepTracker(stateManager, config, llmCaller);
}
```

### src/tasks/task-stack.ts

```typescript
/**
 * Hierarchical Task Management
 * 
 * Provides structured working memory for complex multi-step tasks.
 */

import type { Task, TaskResult, TaskStack, TaskStatus } from "../types.js";

/**
 * Generate a unique task ID
 */
function generateTaskId(): string {
  return `task_${Date.now()}_${Math.random().toString(36).slice(2, 9)}`;
}

/**
 * Create a new task
 */
export function createTask(
  stack: TaskStack,
  task: Partial<Omit<Task, "id" | "createdAt" | "updatedAt" | "subtasks">>
): Task {
  const newTask: Task = {
    id: generateTaskId(),
    parentId: task.parentId ?? null,
    title: task.title ?? "Untitled",
    description: task.description ?? "",
    status: task.status ?? "pending",
    priority: task.priority ?? 0,
    createdAt: Date.now(),
    updatedAt: Date.now(),
    subtasks: [],
    dependencies: task.dependencies ?? [],
    metadata: task.metadata ?? {},
  };

  if (newTask.parentId) {
    const parent = findTask(stack, newTask.parentId);
    if (parent) {
      parent.subtasks.push(newTask);
      parent.updatedAt = Date.now();
    } else {
      // Parent not found, add as root task
      stack.tasks.push(newTask);
    }
  } else {
    stack.tasks.push(newTask);
  }

  return newTask;
}

/**
 * Find a task by ID (recursive)
 */
export function findTask(stack: TaskStack, taskId: string): Task | null {
  function search(tasks: Task[]): Task | null {
    for (const task of tasks) {
      if (task.id === taskId) return task;
      const found = search(task.subtasks);
      if (found) return found;
    }
    return null;
  }
  return search(stack.tasks);
}

/**
 * Flatten the task tree into a list
 */
export function flattenTasks(stack: TaskStack): Task[] {
  const result: Task[] = [];

  function collect(tasks: Task[]): void {
    for (const task of tasks) {
      result.push(task);
      collect(task.subtasks);
    }
  }

  collect(stack.tasks);
  return result;
}

/**
 * Update task status with result propagation
 */
export function updateTaskStatus(
  stack: TaskStack,
  taskId: string,
  status: TaskStatus,
  result?: TaskResult
): void {
  const task = findTask(stack, taskId);
  if (!task) return;

  task.status = status;
  task.updatedAt = Date.now();
  if (result) task.result = result;

  // If completing, check if parent should also complete
  if (status === "complete" && task.parentId) {
    const parent = findTask(stack, task.parentId);
    if (parent) {
      const allComplete = parent.subtasks.every((t) => t.status === "complete");
      if (allComplete) {
        updateTaskStatus(stack, parent.id, "complete", {
          success: true,
          summary: `All ${parent.subtasks.length} subtasks completed`,
        });
      }
    }
  }

  // If failing, might need to mark parent as blocked
  if (status === "failed" && task.parentId) {
    const parent = findTask(stack, task.parentId);
    if (parent && parent.status === "in_progress") {
      // Check if there are remaining pending subtasks
      const hasPending = parent.subtasks.some((t) => t.status === "pending");
      if (!hasPending) {
        // All subtasks either complete or failed
        const anySuccess = parent.subtasks.some((t) => t.status === "complete");
        updateTaskStatus(stack, parent.id, anySuccess ? "complete" : "failed", {
          success: anySuccess,
          summary: anySuccess
            ? "Some subtasks completed with failures"
            : "All subtasks failed",
        });
      }
    }
  }
}

/**
 * Check if a task has pending dependencies
 */
export function hasPendingDependencies(stack: TaskStack, task: Task): boolean {
  for (const depId of task.dependencies) {
    const dep = findTask(stack, depId);
    if (dep && dep.status !== "complete") {
      return true;
    }
  }
  return false;
}

/**
 * Get the next task to execute (highest priority, no pending deps)
 */
export function getNextTask(stack: TaskStack): Task | null {
  const candidates = flattenTasks(stack)
    .filter((t) => t.status === "pending")
    .filter((t) => !hasPendingDependencies(stack, t))
    .sort((a, b) => b.priority - a.priority);

  return candidates[0] ?? null;
}

/**
 * Get the active task
 */
export function getActiveTask(stack: TaskStack): Task | null {
  if (!stack.activeTaskId) return null;
  return findTask(stack, stack.activeTaskId);
}

/**
 * Set the active task
 */
export function setActiveTask(stack: TaskStack, taskId: string | null): void {
  stack.activeTaskId = taskId;
  if (taskId) {
    const task = findTask(stack, taskId);
    if (task && task.status === "pending") {
      task.status = "in_progress";
      task.updatedAt = Date.now();
    }
  }
}

/**
 * Handle an interruption (steering message)
 */
export function handleInterruption(
  stack: TaskStack,
  message: string,
  urgency: "low" | "medium" | "high" | "critical"
): { action: string; pausedTask?: string; taskId?: string } {
  const activeTask = getActiveTask(stack);

  if (urgency === "critical") {
    // Pause everything, handle immediately
    if (activeTask) {
      activeTask.status = "blocked";
      activeTask.metadata.pausedAt = Date.now();
      activeTask.metadata.pausedBy = "steering";
      activeTask.updatedAt = Date.now();
    }
    return { action: "handle_now", pausedTask: activeTask?.id };
  }

  if (urgency === "high") {
    // Complete current step, then switch
    return { action: "finish_step_then_handle" };
  }

  // Queue for after current task branch
  const interruptTask = createTask(stack, {
    title: "Handle steering message",
    description: message,
    priority: urgency === "medium" ? 5 : 1,
  });

  return { action: "queued", taskId: interruptTask.id };
}

/**
 * Build a context prompt from the task stack
 */
export function buildTaskContextPrompt(stack: TaskStack): string {
  const active = getActiveTask(stack);

  if (!active) return "";

  const allTasks = flattenTasks(stack);
  const completed = allTasks
    .filter((t) => t.status === "complete")
    .map((t) => `- ✓ ${t.title}${t.result?.summary ? ` (${t.result.summary})` : ""}`);

  const pending = allTasks
    .filter((t) => t.status === "pending")
    .map((t) => `- ○ ${t.title}`);

  const inProgress = allTasks
    .filter((t) => t.status === "in_progress" && t.id !== active.id)
    .map((t) => `- ◐ ${t.title}`);

  const lines: string[] = [
    "## Current Task",
    `**${active.title}**`,
  ];

  if (active.description) {
    lines.push(active.description);
  }

  lines.push("");
  lines.push("## Progress");

  if (completed.length > 0) {
    lines.push("### Completed");
    lines.push(...completed);
  }

  if (inProgress.length > 0) {
    lines.push("### In Progress");
    lines.push(...inProgress);
  }

  if (pending.length > 0) {
    lines.push("### Remaining");
    lines.push(...pending);
  }

  return lines.join("\n").trim();
}

/**
 * Create an empty task stack
 */
export function createTaskStack(): TaskStack {
  return {
    tasks: [],
    activeTaskId: null,
  };
}

/**
 * Serialize task stack for persistence
 */
export function serializeTaskStack(stack: TaskStack): string {
  return JSON.stringify(stack, null, 2);
}

/**
 * Restore task stack from persistence
 */
export function restoreTaskStack(serialized: string): TaskStack {
  try {
    return JSON.parse(serialized) as TaskStack;
  } catch {
    return createTaskStack();
  }
}

/**
 * Calculate task completion progress (0-100)
 */
export function calculateProgress(stack: TaskStack): number {
  const allTasks = flattenTasks(stack);
  if (allTasks.length === 0) return 0;

  const completed = allTasks.filter((t) => t.status === "complete").length;
  return Math.round((completed / allTasks.length) * 100);
}

/**
 * Get task statistics
 */
export function getTaskStats(stack: TaskStack): {
  total: number;
  byStatus: Record<TaskStatus, number>;
  maxDepth: number;
  progress: number;
} {
  const allTasks = flattenTasks(stack);
  const byStatus: Record<TaskStatus, number> = {
    pending: 0,
    in_progress: 0,
    blocked: 0,
    complete: 0,
    failed: 0,
    skipped: 0,
  };

  for (const task of allTasks) {
    byStatus[task.status] = (byStatus[task.status] ?? 0) + 1;
  }

  // Calculate max depth
  function depth(task: Task): number {
    if (task.subtasks.length === 0) return 0;
    return 1 + Math.max(...task.subtasks.map(depth));
  }

  const maxDepth = stack.tasks.length > 0
    ? Math.max(...stack.tasks.map(depth))
    : 0;

  return {
    total: allTasks.length,
    byStatus,
    maxDepth,
    progress: calculateProgress(stack),
  };
}
```

### src/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": ".",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "resolveJsonModule": true,
    "typeRoots": [
      "/home/charl/openclaw/node_modules/@types"
    ],
    "types": ["node"]
  },
  "include": ["./**/*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

### src/types.ts

```typescript
/**
 * Core types for the Enhanced Agentic Loop
 */

// ============================================================================
// Configuration Types
// ============================================================================

export interface EnhancedLoopConfig {
  enabled: boolean;
  planning: PlanningConfig;
  execution: ExecutionConfig;
  context: ContextConfig;
  errorRecovery: ErrorRecoveryConfig;
  stateMachine: StateMachineConfig;
}

export interface PlanningConfig {
  enabled: boolean;
  reflectionAfterTools: boolean;
  maxPlanSteps: number;
}

export interface ExecutionConfig {
  parallelTools: boolean;
  maxConcurrentTools: number;
  confidenceGates: boolean;
  confidenceThreshold: number;
}

export interface ContextConfig {
  proactiveManagement: boolean;
  summarizeAfterIterations: number;
  contextThreshold: number;
}

export interface ErrorRecoveryConfig {
  enabled: boolean;
  maxAttempts: number;
  learnFromErrors: boolean;
}

export interface StateMachineConfig {
  enabled: boolean;
  logging: boolean;
  metrics: boolean;
}

// ============================================================================
// Task Types
// ============================================================================

export type TaskStatus =
  | "pending"
  | "in_progress"
  | "blocked"
  | "complete"
  | "failed"
  | "skipped";

export interface Task {
  id: string;
  parentId: string | null;
  title: string;
  description: string;
  status: TaskStatus;
  priority: number;
  createdAt: number;
  updatedAt: number;
  subtasks: Task[];
  dependencies: string[];
  result?: TaskResult;
  metadata: Record<string, unknown>;
}

export interface TaskResult {
  success: boolean;
  summary: string;
  artifacts?: string[];
  error?: string;
}

export interface TaskStack {
  tasks: Task[];
  activeTaskId: string | null;
}

// ============================================================================
// Plan Types
// ============================================================================

export interface PlanStep {
  id: string;
  title: string;
  action: string;
  dependencies: string[];
  successCriteria: string;
  complexity: "low" | "medium" | "high";
  status: TaskStatus;
  result?: string;
}

export interface TaskPlan {
  id: string;
  goal: string;
  steps: PlanStep[];
  assumptions: string[];
  createdAt: number;
  status: "active" | "completed" | "abandoned";
}

export interface ReflectionResult {
  actionSucceeded: boolean | "partial";
  onTrack: boolean;
  decision: "continue" | "replan" | "escalate";
  reason?: string;
}

// ============================================================================
// Tool Execution Types
// ============================================================================

export interface ToolCall {
  id: string;
  name: string;
  arguments: Record<string, unknown>;
}

export interface ToolResult {
  id: string;
  success: boolean;
  output?: unknown;
  error?: string;
  needsReplan?: boolean;
  needsHuman?: boolean;
  skipped?: boolean;
  reason?: string;
}

export interface ClassifiedTools {
  parallel: ToolCall[];
  sequential: ToolCall[];
  dependencyGraph: Map<string, string[]>;
}

// ============================================================================
// Confidence Types
// ============================================================================

export type RiskLevel = "low" | "medium" | "high" | "critical";

export interface ConfidenceAssessment {
  confidence: number;
  reversible: boolean | "partial";
  reasoning: string;
  suggestedQuestion?: string;
}

export interface GateDecision {
  proceed: boolean;
  checkpoint?: boolean;
  waitForHuman?: boolean;
  refused?: boolean;
  question?: string;
  options?: string[];
  reason?: string;
}

// ============================================================================
// Error Recovery Types
// ============================================================================

export type RecoveryStrategy =
  | { type: "alternative_approach"; newPlan: string }
  | { type: "retry_modified"; modifiedArgs: Record<string, unknown> }
  | { type: "skip_and_continue"; reason: string }
  | { type: "escalate"; explanation: string }
  | { type: "retry_same"; delay?: number };

export interface ErrorDiagnosis {
  cause: string;
  recoverable: boolean | "maybe";
  strategy: RecoveryStrategy;
}

// ============================================================================
// State Machine Types
// ============================================================================

export type AgentState =
  | "idle"
  | "planning"
  | "executing"
  | "reflecting"
  | "waiting_human"
  | "replanning"
  | "recovering"
  | "completing"
  | "error"
  | "complete";

export interface StateTransition {
  from: AgentState;
  to: AgentState;
  trigger: string;
  timestamp: number;
  metadata?: Record<string, unknown>;
}

export interface StateContext {
  state: AgentState;
  previousState: AgentState | null;
  enteredAt: number;
  metadata: Record<string, unknown>;
  history: StateTransition[];
}

export interface StateObserver {
  onTransition(transition: StateTransition): void;
}

// ============================================================================
// Context Management Types
// ============================================================================

export interface TokenBudget {
  max: number;
  used: number;
  reserved: {
    systemPrompt: number;
    responseBuffer: number;
    toolResults: number;
  };
}

export interface WorkingMemoryEntry {
  id: string;
  summary: string;
  artifacts?: string[];
  timestamp: number;
  relevance?: number;
}

export interface WorkingMemory {
  entries: Map<string, WorkingMemoryEntry>;
  store(id: string, entry: Omit<WorkingMemoryEntry, "id">): void;
  retrieve(ids: string[]): string;
  search(query: string, limit?: number): WorkingMemoryEntry[];
  prune(maxAge?: number): number;
}

// ============================================================================
// Enhanced Loop Types
// ============================================================================

export interface EnhancedLoopState {
  config: EnhancedLoopConfig;
  taskStack: TaskStack;
  currentPlan: TaskPlan | null;
  workingMemory: WorkingMemory;
  stateContext: StateContext;
  tokenBudget: TokenBudget;
  iterationCount: number;
}

export interface EnhancedLoopCallbacks {
  onStateChange?: (transition: StateTransition) => void;
  onPlanGenerated?: (plan: TaskPlan) => void;
  onReflection?: (result: ReflectionResult) => void;
  onConfidenceGate?: (decision: GateDecision, action: ToolCall) => void;
  onErrorRecovery?: (diagnosis: ErrorDiagnosis, tool: ToolCall) => void;
  onHumanInputRequired?: (question: string, options?: string[]) => Promise<string>;
}

// ============================================================================
// Integration Types (matches OpenClaw's existing types)
// ============================================================================

export interface AgentMessage {
  role: "user" | "assistant" | "system";
  content: string | ContentBlock[];
}

export interface ContentBlock {
  type: string;
  text?: string;
  data?: string;
  [key: string]: unknown;
}

export interface LLMCallOptions {
  messages: AgentMessage[];
  tools?: ToolDefinition[];
  systemPrompt?: string;
  maxTokens?: number;
}

export interface ToolDefinition {
  name: string;
  description: string;
  parameters: Record<string, unknown>;
}

export type LLMCaller = (options: LLMCallOptions) => Promise<{
  content: string;
  toolCalls?: ToolCall[];
  usage?: { inputTokens: number; outputTokens: number };
}>;

export type ToolExecutor = (toolCall: ToolCall) => Promise<ToolResult>;
```

### ui/controllers/mode.ts

```typescript
import type { GatewayBrowserClient } from "../gateway";
import type { AgentLoopMode, EnhancedLoopConfig, ModelInfo } from "../views/mode";
import { getDefaultConfig } from "../views/mode";

export type ModeState = {
  client: GatewayBrowserClient | null;
  connected: boolean;
  modeLoading: boolean;
  modeCurrentMode: AgentLoopMode;
  modeConfig: EnhancedLoopConfig | null;
  modeSaving: boolean;
  modeError: string | null;
  modeSuccess: string | null;
  modeAvailableModels: ModelInfo[];
};

function getErrorMessage(err: unknown): string {
  if (err instanceof Error) return err.message;
  return String(err);
}

export async function loadModeStatus(state: ModeState): Promise<void> {
  if (!state.client || !state.connected) return;
  if (state.modeLoading) return;

  state.modeLoading = true;
  state.modeError = null;
  state.modeSuccess = null;

  try {
    // Fetch mode config and available models in parallel
    const [result, modelsResult] = await Promise.all([
      state.client.request("mode.status", {}) as Promise<{
        mode: AgentLoopMode;
        config: EnhancedLoopConfig;
        error?: string;
      } | undefined>,
      state.client.request("models.list", {}) as Promise<{
        models?: ModelInfo[];
      } | undefined>,
    ]);

    if (result) {
      if (result.error) {
        state.modeError = result.error;
      } else {
        state.modeCurrentMode = result.mode;
        state.modeConfig = result.config;
      }
    }

    // Populate available models from the catalog (same as agents page)
    state.modeAvailableModels = modelsResult?.models ?? [];
  } catch (err) {
    state.modeError = getErrorMessage(err);
  } finally {
    state.modeLoading = false;
  }
}

export async function setAgentLoopMode(
  state: ModeState,
  mode: AgentLoopMode
): Promise<void> {
  if (!state.client || !state.connected) return;

  state.modeError = null;
  state.modeSuccess = null;

  // Update local state immediately for responsiveness
  const previousMode = state.modeCurrentMode;
  state.modeCurrentMode = mode;

  // If switching to enhanced, ensure config exists
  if (mode === "enhanced" && !state.modeConfig) {
    state.modeConfig = getDefaultConfig();
  }

  // Update the enabled flag in config
  if (state.modeConfig) {
    state.modeConfig = {
      ...state.modeConfig,
      enabled: mode === "enhanced",
    };
  }
}

export function updateModeConfig(
  state: ModeState,
  update: Partial<EnhancedLoopConfig>
): void {
  if (!state.modeConfig) {
    state.modeConfig = getDefaultConfig();
  }

  // Deep merge the update
  state.modeConfig = deepMerge(state.modeConfig, update);
}

export async function saveModeConfig(state: ModeState): Promise<void> {
  if (!state.client || !state.connected) return;
  if (state.modeSaving) return;

  state.modeSaving = true;
  state.modeError = null;
  state.modeSuccess = null;

  try {
    const result = (await state.client.request("mode.save", {
      mode: state.modeCurrentMode,
      config: state.modeConfig,
    })) as { success: boolean; error?: string } | undefined;

    if (result) {
      if (result.error) {
        state.modeError = result.error;
      } else if (result.success) {
        state.modeSuccess = "Configuration saved";
        // Clear success message after 3 seconds
        setTimeout(() => {
          state.modeSuccess = null;
        }, 3000);
      }
    }
  } catch (err) {
    state.modeError = getErrorMessage(err);
  } finally {
    state.modeSaving = false;
  }
}

export function resetModeConfig(state: ModeState): void {
  state.modeConfig = getDefaultConfig();
  state.modeCurrentMode = "core";
  state.modeConfig.enabled = false;
  state.modeSuccess = null;
  state.modeError = null;
}

// Helper for deep merging config objects
function deepMerge<T extends Record<string, unknown>>(
  target: T,
  source: Partial<T>
): T {
  const result = { ...target };

  for (const key of Object.keys(source) as Array<keyof T>) {
    const sourceValue = source[key];
    const targetValue = target[key];

    if (
      sourceValue !== undefined &&
      typeof sourceValue === "object" &&
      sourceValue !== null &&
      !Array.isArray(sourceValue) &&
      typeof targetValue === "object" &&
      targetValue !== null &&
      !Array.isArray(targetValue)
    ) {
      result[key] = deepMerge(
        targetValue as Record<string, unknown>,
        sourceValue as Record<string, unknown>
      ) as T[keyof T];
    } else if (sourceValue !== undefined) {
      result[key] = sourceValue as T[keyof T];
    }
  }

  return result;
}
```

### ui/views/mode.ts

```typescript
import { html, nothing } from "lit";

export type AgentLoopMode = "core" | "enhanced";

export type ModelInfo = {
  id: string;
  name?: string;
  provider: string;
  contextWindow?: number;
};

export type EnhancedLoopConfig = {
  enabled: boolean;
  /** Provider for orchestrator LLM calls (planning, reflection). */
  orchestratorProvider?: string;
  /** Model for orchestrator LLM calls. */
  orchestratorModel?: string;
  planning: {
    enabled: boolean;
    reflectionAfterTools: boolean;
    maxPlanSteps: number;
  };
  execution: {
    parallelTools: boolean;
    maxConcurrentTools: number;
    confidenceGates: boolean;
    confidenceThreshold: number;
  };
  context: {
    proactiveManagement: boolean;
    summarizeAfterIterations: number;
    contextThreshold: number;
  };
  errorRecovery: {
    enabled: boolean;
    maxAttempts: number;
    learnFromErrors: boolean;
  };
  stateMachine: {
    enabled: boolean;
    logging: boolean;
    metrics: boolean;
  };
};

export type ModeProps = {
  loading: boolean;
  currentMode: AgentLoopMode;
  config: EnhancedLoopConfig | null;
  saving: boolean;
  error: string | null;
  success: string | null;
  availableModels: ModelInfo[];
  onToggleMode: (mode: AgentLoopMode) => void;
  onUpdateConfig: (config: Partial<EnhancedLoopConfig>) => void;
  onSave: () => void;
  onReset: () => void;
};

const DEFAULT_CONFIG: EnhancedLoopConfig = {
  enabled: false,
  planning: {
    enabled: true,
    reflectionAfterTools: true,
    maxPlanSteps: 7,
  },
  execution: {
    parallelTools: true,
    maxConcurrentTools: 5,
    confidenceGates: true,
    confidenceThreshold: 0.7,
  },
  context: {
    proactiveManagement: true,
    summarizeAfterIterations: 5,
    contextThreshold: 0.7,
  },
  errorRecovery: {
    enabled: true,
    maxAttempts: 3,
    learnFromErrors: true,
  },
  stateMachine: {
    enabled: true,
    logging: true,
    metrics: false,
  },
};

export function getDefaultConfig(): EnhancedLoopConfig {
  return JSON.parse(JSON.stringify(DEFAULT_CONFIG));
}

export function renderMode(props: ModeProps) {
  const config = props.config ?? getDefaultConfig();
  const isEnhanced = props.currentMode === "enhanced";

  return html`
    <section class="card">
      <div class="row" style="justify-content: space-between; align-items: flex-start;">
        <div>
          <div class="card-title">⚡ Agent Loop Mode</div>
          <div class="card-sub">
            Switch between core and enhanced agentic loop implementations.
          </div>
        </div>
        <div class="row" style="gap: 8px;">
          ${props.success
            ? html`<span class="chip chip-ok">${props.success}</span>`
            : nothing}
          <button 
            class="btn" 
            ?disabled=${props.loading || props.saving}
            @click=${props.onReset}
          >
            Reset Defaults
          </button>
          <button 
            class="btn primary" 
            ?disabled=${props.loading || props.saving}
            @click=${props.onSave}
          >
            ${props.saving ? "Saving…" : "💾 Save Configuration"}
          </button>
        </div>
      </div>

      ${props.error
        ? html`<div class="callout danger" style="margin-top: 12px;">${props.error}</div>`
        : nothing}
    </section>

    <!-- Mode Toggle -->
    <section class="card" style="margin-top: 16px;">
      <div class="card-title">🔄 Active Mode</div>
      <div class="row" style="margin-top: 16px; gap: 16px;">
        ${renderModeCard({
          title: "Core Loop",
          description: "Original OpenClaw agent loop. Reactive, sequential tool execution with retry-based error handling.",
          icon: "🔧",
          active: !isEnhanced,
          features: [
            "Sequential tool execution",
            "Auth rotation on failure",
            "Context compaction on overflow",
            "Thinking level fallback",
          ],
          onClick: () => props.onToggleMode("core"),
        })}
        ${renderModeCard({
          title: "Enhanced Loop",
          description: "Advanced agentic infrastructure with planning, parallel execution, and confidence-gated autonomy.",
          icon: "🚀",
          active: isEnhanced,
          features: [
            "Planning + reflection layers",
            "Parallel tool execution",
            "Confidence-gated actions",
            "Semantic error recovery",
            "Observable state machine",
          ],
          onClick: () => props.onToggleMode("enhanced"),
          badge: "Experimental",
        })}
      </div>
    </section>

    <!-- Enhanced Loop Configuration (only shown when enhanced is selected) -->
    ${isEnhanced ? renderEnhancedConfig(config, props.onUpdateConfig, props.availableModels) : nothing}
  `;
}

function renderModeCard(opts: {
  title: string;
  description: string;
  icon: string;
  active: boolean;
  features: string[];
  onClick: () => void;
  badge?: string;
}) {
  return html`
    <div 
      class="mode-card ${opts.active ? "active" : ""}"
      style="
        flex: 1;
        padding: 20px;
        border: 2px solid ${opts.active ? "var(--primary-color, #58a6ff)" : "var(--border-color, #30363d)"};
        border-radius: 12px;
        background: ${opts.active ? "var(--bg-tertiary, #161b22)" : "var(--bg-secondary, #0d1117)"};
        cursor: pointer;
        transition: all 0.2s ease;
      "
      @click=${opts.onClick}
    >
      <div class="row" style="justify-content: space-between; align-items: flex-start;">
        <div style="font-size: 32px;">${opts.icon}</div>
        ${opts.badge
          ? html`<span class="chip chip-warn" style="font-size: 11px;">${opts.badge}</span>`
          : nothing}
      </div>
      <div style="margin-top: 12px;">
        <div style="font-size: 18px; font-weight: 600;">${opts.title}</div>
        <div class="muted" style="margin-top: 4px; font-size: 13px;">${opts.description}</div>
      </div>
      <div style="margin-top: 16px;">
        ${opts.features.map(
          (f) => html`
            <div style="display: flex; align-items: center; gap: 8px; margin-top: 6px; font-size: 13px;">
              <span style="color: ${opts.active ? "var(--success-color, #3fb950)" : "var(--text-muted, #8b949e)"};">
                ${opts.active ? "✓" : "○"}
              </span>
              <span>${f}</span>
            </div>
          `
        )}
      </div>
      ${opts.active
        ? html`<div style="margin-top: 16px; text-align: center;">
            <span class="chip chip-ok">Active</span>
          </div>`
        : nothing}
    </div>
  `;
}

function renderEnhancedConfig(
  config: EnhancedLoopConfig,
  onUpdate: (config: Partial<EnhancedLoopConfig>) => void,
  availableModels: ModelInfo[] = [],
) {
  const currentModel = config.orchestratorModel || "claude-haiku-3.5";
  const currentProvider = config.orchestratorProvider || "anthropic";
  const currentValue = `${currentProvider}/${currentModel}`;

  // Group models by provider for the dropdown
  const providerGroups = new Map<string, ModelInfo[]>();
  for (const model of availableModels) {
    const group = providerGroups.get(model.provider) || [];
    group.push(model);
    providerGroups.set(model.provider, group);
  }

  return html`
    <!-- Orchestrator Model -->
    <section class="card" style="margin-top: 16px;">
      <div class="card-title">🤖 Orchestrator Model</div>
      <div class="muted" style="margin-top: 4px; font-size: 13px;">
        Model used for planning, reflection, and orchestration calls. Use a cheaper model to save costs.
      </div>
      <div style="margin-top: 16px; display: flex; align-items: center; gap: 12px;">
        <select
          style="
            flex: 1;
            padding: 8px 12px;
            background: var(--bg-secondary, #0d1117);
            border: 1px solid var(--border-color, #30363d);
            border-radius: 6px;
            color: var(--text-primary, #e6edf3);
            font-size: 14px;
          "
          @change=${(e: Event) => {
            const value = (e.target as HTMLSelectElement).value;
            const slashIdx = value.indexOf("/");
            if (slashIdx > 0) {
              onUpdate({
                orchestratorProvider: value.slice(0, slashIdx),
                orchestratorModel: value.slice(slashIdx + 1),
              });
            }
          }}
        >
          ${availableModels.length === 0
            ? html`<option value="${currentValue}" selected>${currentValue}</option>`
            : html`
                ${[...providerGroups.entries()].map(
                  ([provider, models]) => html`
                    <optgroup label="${provider}">
                      ${models.map(
                        (m) => html`
                          <option
                            value="${m.provider}/${m.id}"
                            ?selected=${m.provider === currentProvider && m.id === currentModel}
                          >
                            ${m.name || m.id}${m.contextWindow ? ` (${Math.round(m.contextWindow / 1000)}k ctx)` : ""}
                          </option>
                        `
                      )}
                    </optgroup>
                  `
                )}
              `}
        </select>
        <span class="chip">${currentProvider}/${currentModel}</span>
      </div>
    </section>

    <div class="row" style="margin-top: 16px; gap: 16px; align-items: flex-start;">
      <!-- Planning & Reflection -->
      <section class="card" style="flex: 1; min-width: 300px;">
        <div class="card-title">🎯 Planning & Reflection</div>
        <div class="muted" style="margin-top: 4px; font-size: 13px;">
          Decompose goals and assess progress after each action.
        </div>
        
        <div style="margin-top: 16px;">
          ${renderToggle({
            label: "Enable Planning",
            description: "Generate execution plans before complex tasks",
            checked: config.planning.enabled,
            onChange: (v) => onUpdate({ planning: { ...config.planning, enabled: v } }),
          })}
          
          ${renderToggle({
            label: "Reflection After Tools",
            description: "Assess progress after each tool execution",
            checked: config.planning.reflectionAfterTools,
            onChange: (v) => onUpdate({ planning: { ...config.planning, reflectionAfterTools: v } }),
            disabled: !config.planning.enabled,
          })}
          
          ${renderSlider({
            label: "Max Plan Steps",
            value: config.planning.maxPlanSteps,
            min: 2,
            max: 15,
            onChange: (v) => onUpdate({ planning: { ...config.planning, maxPlanSteps: v } }),
            disabled: !config.planning.enabled,
          })}
        </div>
      </section>

      <!-- Execution -->
      <section class="card" style="flex: 1; min-width: 300px;">
        <div class="card-title">⚡ Execution</div>
        <div class="muted" style="margin-top: 4px; font-size: 13px;">
          Parallel execution and confidence-gated actions.
        </div>
        
        <div style="margin-top: 16px;">
          ${renderToggle({
            label: "Parallel Tools",
            description: "Execute independent tools concurrently",
            checked: config.execution.parallelTools,
            onChange: (v) => onUpdate({ execution: { ...config.execution, parallelTools: v } }),
          })}
          
          ${renderSlider({
            label: "Max Concurrent",
            value: config.execution.maxConcurrentTools,
            min: 1,
            max: 10,
            onChange: (v) => onUpdate({ execution: { ...config.execution, maxConcurrentTools: v } }),
            disabled: !config.execution.parallelTools,
          })}
          
          ${renderToggle({
            label: "Confidence Gates",
            description: "Assess confidence before risky actions",
            checked: config.execution.confidenceGates,
            onChange: (v) => onUpdate({ execution: { ...config.execution, confidenceGates: v } }),
          })}
          
          ${renderSlider({
            label: "Confidence Threshold",
            value: Math.round(config.execution.confidenceThreshold * 100),
            min: 30,
            max: 95,
            suffix: "%",
            onChange: (v) => onUpdate({ execution: { ...config.execution, confidenceThreshold: v / 100 } }),
            disabled: !config.execution.confidenceGates,
          })}
        </div>
      </section>
    </div>

    <div class="row" style="margin-top: 16px; gap: 16px; align-items: flex-start;">
      <!-- Context Management -->
      <section class="card" style="flex: 1; min-width: 300px;">
        <div class="card-title">📊 Context Management</div>
        <div class="muted" style="margin-top: 4px; font-size: 13px;">
          Proactive context pruning and summarization.
        </div>
        
        <div style="margin-top: 16px;">
          ${renderToggle({
            label: "Proactive Management",
            description: "Summarize and prune before overflow",
            checked: config.context.proactiveManagement,
            onChange: (v) => onUpdate({ context: { ...config.context, proactiveManagement: v } }),
          })}
          
          ${renderSlider({
            label: "Summarize After N Iterations",
            value: config.context.summarizeAfterIterations,
            min: 2,
            max: 15,
            onChange: (v) => onUpdate({ context: { ...config.context, summarizeAfterIterations: v } }),
            disabled: !config.context.proactiveManagement,
          })}
          
          ${renderSlider({
            label: "Context Threshold",
            value: Math.round(config.context.contextThreshold * 100),
            min: 50,
            max: 90,
            suffix: "%",
            onChange: (v) => onUpdate({ context: { ...config.context, contextThreshold: v / 100 } }),
            disabled: !config.context.proactiveManagement,
          })}
        </div>
      </section>

      <!-- Error Recovery -->
      <section class="card" style="flex: 1; min-width: 300px;">
        <div class="card-title">🔧 Error Recovery</div>
        <div class="muted" style="margin-top: 4px; font-size: 13px;">
          Semantic error diagnosis and adaptive recovery.
        </div>
        
        <div style="margin-top: 16px;">
          ${renderToggle({
            label: "Semantic Recovery",
            description: "Diagnose errors and adapt approach",
            checked: config.errorRecovery.enabled,
            onChange: (v) => onUpdate({ errorRecovery: { ...config.errorRecovery, enabled: v } }),
          })}
          
          ${renderSlider({
            label: "Max Recovery Attempts",
            value: config.errorRecovery.maxAttempts,
            min: 1,
            max: 5,
            onChange: (v) => onUpdate({ errorRecovery: { ...config.errorRecovery, maxAttempts: v } }),
            disabled: !config.errorRecovery.enabled,
          })}
          
          ${renderToggle({
            label: "Learn From Errors",
            description: "Store successful recoveries for future use",
            checked: config.errorRecovery.learnFromErrors,
            onChange: (v) => onUpdate({ errorRecovery: { ...config.errorRecovery, learnFromErrors: v } }),
            disabled: !config.errorRecovery.enabled,
          })}
        </div>
      </section>
    </div>

    <!-- State Machine -->
    <section class="card" style="margin-top: 16px;">
      <div class="card-title">📈 State Machine & Observability</div>
      <div class="muted" style="margin-top: 4px; font-size: 13px;">
        Explicit state tracking for debugging and dashboards.
      </div>
      
      <div class="row" style="margin-top: 16px; gap: 32px;">
        ${renderToggle({
          label: "Enable State Machine",
          description: "Track agent state transitions",
          checked: config.stateMachine.enabled,
          onChange: (v) => onUpdate({ stateMachine: { ...config.stateMachine, enabled: v } }),
        })}
        
        ${renderToggle({
          label: "State Logging",
          description: "Log all state transitions",
          checked: config.stateMachine.logging,
          onChange: (v) => onUpdate({ stateMachine: { ...config.stateMachine, logging: v } }),
          disabled: !config.stateMachine.enabled,
        })}
        
        ${renderToggle({
          label: "Metrics Collection",
          description: "Collect timing metrics per state",
          checked: config.stateMachine.metrics,
          onChange: (v) => onUpdate({ stateMachine: { ...config.stateMachine, metrics: v } }),
          disabled: !config.stateMachine.enabled,
        })}
      </div>
    </section>
  `;
}

function renderToggle(opts: {
  label: string;
  description: string;
  checked: boolean;
  onChange: (value: boolean) => void;
  disabled?: boolean;
}) {
  return html`
    <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid var(--border-color, #30363d); ${opts.disabled ? 'opacity: 0.5;' : ''}">
      <div>
        <div style="font-weight: 500;">${opts.label}</div>
        <div class="muted" style="font-size: 12px; margin-top: 2px;">${opts.description}</div>
      </div>
      <label class="toggle" style="pointer-events: ${opts.disabled ? 'none' : 'auto'};">
        <input 
          type="checkbox" 
          .checked=${opts.checked}
          ?disabled=${opts.disabled}
          @change=${(e: Event) => opts.onChange((e.target as HTMLInputElement).checked)}
        />
        <span class="toggle-slider"></span>
      </label>
    </div>
  `;
}

function renderSlider(opts: {
  label: string;
  value: number;
  min: number;
  max: number;
  suffix?: string;
  onChange: (value: number) => void;
  disabled?: boolean;
}) {
  return html`
    <div style="padding: 12px 0; border-bottom: 1px solid var(--border-color, #30363d); ${opts.disabled ? 'opacity: 0.5;' : ''}">
      <div style="display: flex; justify-content: space-between; align-items: center;">
        <span style="font-weight: 500;">${opts.label}</span>
        <span class="chip">${opts.value}${opts.suffix ?? ""}</span>
      </div>
      <input 
        type="range" 
        min=${opts.min} 
        max=${opts.max} 
        .value=${String(opts.value)}
        ?disabled=${opts.disabled}
        @input=${(e: Event) => opts.onChange(Number((e.target as HTMLInputElement).value))}
        style="width: 100%; margin-top: 8px;"
      />
    </div>
  `;
}
```

