---
name: pr-ship
description: Pre-ship risk report for OpenClaw PRs. Dynamically explores the codebase to assess module risk, blast radius, and version-specific gotchas. Scores each finding by severity (🟢/🟡/🔴). Updated frequently with the latest OpenClaw version context — run `clawhub update pr-ship` regularly to stay current.
---

# pr-ship

## Overview

Pre-ship risk report for **[OpenClaw](https://github.com/openclaw/openclaw)** pull requests.

This skill is **updated frequently** to track OpenClaw releases. The version-specific context (gotchas, behavioral changes, active risk areas) is refreshed with each upstream release. Run `clawhub update pr-ship` periodically to get the latest context.

What it does:
- Diffs your current branch against `main` in the OpenClaw repository.
- Dynamically investigates each changed module using grep/find/git on the codebase itself.
- Produces a structured risk report with evidence-backed findings scored by severity (🟢/🟡/🔴).
- No approve/reject gate -- just information for you to decide what to fix before publishing.

## Reference Layers

Load these files from the `references/` directory. Each serves a distinct purpose:

1. **`STABLE-PRINCIPLES.md`** -- Timeless OpenClaw coding standards: testing guide, file naming, safety invariants, common pitfalls, PR practices.

2. **`ARCHITECTURE-MAP.md`** -- OpenClaw structural context: module hierarchy, risk tier definitions with calibrated thresholds, critical path patterns, cross-module coupling, change impact matrix.

3. **`CURRENT-CONTEXT.md`** *(optional)* -- Version-specific gotchas, recent behavioral changes, and active risk areas. If this file exists, load it. It tracks the current OpenClaw release.

4. **`EXPLORATION-PLAYBOOK.md`** -- Dynamic investigation procedures. Read-only commands (grep, find, ls, git) that discover the current state of the OpenClaw codebase.

STABLE-PRINCIPLES, ARCHITECTURE-MAP, and EXPLORATION-PLAYBOOK should always be present. CURRENT-CONTEXT is optional -- if missing, the skill still works but without version-specific gotcha awareness.

## Workflow

### 1. Load reference layers
- Read the four reference files listed above.

### 2. Collect diff against `main`
- Get current branch: `git branch --show-current`
- Gather file list: `git diff --name-only main...HEAD`
- Gather patch content: `git diff main...HEAD`

### 3. Classify changed modules
- For each changed file, identify its `src/<module>/` path.
- Look up the module's risk tier in ARCHITECTURE-MAP.md.
- If the module isn't listed or you want to verify, run the dynamic consumer count from EXPLORATION-PLAYBOOK.md "Dynamic Risk Classification" section.

### 4. Run dynamic exploration per changed module
- Follow EXPLORATION-PLAYBOOK.md "Blast Radius Discovery" for each changed file.
- Follow "Module-Specific Investigation Strategies" for each changed module type.
- Follow "Test Discovery" to identify relevant tests.
- Check "Red Flags Table" against the diff.

### 5. Evaluate findings
- Compare exploration evidence against:
  - Safety invariants and common pitfalls from STABLE-PRINCIPLES.md
  - Version-specific gotchas from CURRENT-CONTEXT.md (if loaded)
  - Architecture coupling patterns from ARCHITECTURE-MAP.md
- Every finding must include:
  - **Evidence** from the diff (file + snippet)
  - **Exploration evidence** (command output showing blast radius, consumers, or pattern match)
  - **Reference** to the specific principle, gotcha, or coupling pattern it relates to

### 6. Produce report
- Use the report format below.
- Do not output "approved/rejected".

## Severity and Alert Scoring

- 🟢 **Low Risk** (score 1-2)
  Minor observation, style preference, or informational note. Safe to ship as-is.

- 🟡 **Attention Needed** (score 3-6)
  Partial mismatch, ambiguity, missing hardening, or non-blocking inconsistency. Worth reviewing but unlikely to cause breakage.

- 🔴 **High Risk** (score 7-10)
  Clear conflict with OpenClaw coding standards, architecture patterns, or version-specific constraints. Likely to cause bugs, regressions, or policy violations.

Scoring:
- Score each finding individually (1-10).
- `final_alert_score = max(per_finding_scores)`. If no findings, `final_alert_score = 0`.

## Report Format

```markdown
## pr-ship report

- Branch: `<current-branch>`
- Base: `main`
- Files changed: `<N>`
- Modules touched: `<list with risk tiers>`
- Findings: `<N>`
- Final alert score: `<0-10>`

### Module Risk Summary

| Module | Risk Tier | Consumers | Files Changed |
| --- | --- | --- | --- |
| <module> | CRITICAL/HIGH/MEDIUM/LOW | <N> | <N> |

### Findings

1. 🟢/🟡/🔴 Title
   - Alert: `<1-10>`
   - Reference: `<principle, gotcha, or pattern from reference docs>`
   - Evidence in diff: `<file + short snippet/description>`
   - Exploration evidence: `<what dynamic investigation revealed>`
   - Why this matters: `<1-2 lines>`
   - Suggested fix: `<1-2 concrete actions>`

(repeat)

### Executive summary
- `<short practical summary for decision>`
- `<top 1-3 actions before publishing PR>`
```

## Constraints

- This skill is for the **OpenClaw repository only**. Do not use it on other projects.
- Review only the current branch diff against `main`.
- Do not review unrelated repository history.
- Do not auto-edit code unless explicitly asked.
- Do not convert the report into an approve/reject decision unless explicitly requested.
- Exploration commands are **read-only** (grep, find, ls, git diff). Never execute build, test, or code generation commands -- recommend them to the user in findings instead.

## Credits

Original DEVELOPER-REFERENCE.md format and approach adapted from [mudrii](https://github.com/mudrii)'s developer reference methodology. The dynamic exploration approach was designed based on feedback from the OpenClaw maintainer community.

## [Additional Markdown]

### references/ARCHITECTURE-MAP.md

# Architecture Map

> Structural context for understanding OpenClaw's module system, risk tiers, and critical paths.
> Describes concepts and patterns -- not specific file contents that drift with releases.

---

## 1. System Model: Hub-and-Spoke

OpenClaw follows a hub-and-spoke architecture:

- **Hub**: The gateway process orchestrates startup, configuration, routing, and agent execution
- **Spokes**: Channel implementations (Telegram, Discord, Slack, Signal, WhatsApp, iMessage, Line, Web) connect as leaf modules
- **Core**: Shared infrastructure (`config/`, `infra/`, `routing/`, `agents/`) is consumed by everything
- **Extensions**: Plugins, hooks, and skills extend behavior without modifying core

Messages flow inward from channel spokes through the routing hub to the agent runtime, then responses flow outward through the reply pipeline back to the originating channel.

---

## 2. Module Hierarchy

Modules are organized by dependency depth. Lower-level modules are more foundational and higher-risk.

| Level | Role | Modules |
| --- | --- | --- |
| 0 | **Foundation** -- pure types, config, utilities | `config/`, `shared/`, `utils/` |
| 1 | **Infrastructure** -- logging, process, errors | `infra/`, `logging/`, `process/` |
| 2 | **Routing layer** -- message routing, sessions, channels | `channels/`, `routing/`, `sessions/` |
| 3 | **Agent runtime** -- tool execution, model selection, streaming | `agents/` |
| 4 | **Reply pipeline** -- message orchestration, templating, thinking | `auto-reply/` |
| 5 | **Feature modules** -- memory, cron, hooks, plugins, security, browser, media, TTS | `memory/`, `cron/`, `hooks/`, `plugins/`, `security/`, `browser/`, `media/`, `tts/` |
| 6 | **Integration layer** -- gateway startup, protocol, server methods | `gateway/` |
| 7 | **Entry points** -- CLI, commands, TUI, daemon | `cli/`, `commands/`, `tui/`, `daemon/` |
| leaf | **Channel implementations** -- platform-specific SDK wrappers | `telegram/`, `discord/`, `slack/`, `signal/`, `whatsapp/`, `imessage/`, `line/`, `web/` |

---

## 3. Risk Tier Definitions

Risk tiers are determined by **production consumer count** -- how many files outside the module import from it.

| Tier | Threshold | Meaning | Required Validation |
| --- | --- | --- | --- |
| **CRITICAL** | 120+ prod consumers | Foundation modules. Breaking changes cascade to hundreds of files | Full test suite + all impacted subsystem tests |
| **HIGH** | 40-119 prod consumers | Heavily used infrastructure. Breaking changes affect dozens of files | Targeted subsystem tests + pre-PR checklist |
| **MEDIUM** | 10-39 prod consumers | Moderate reach. Changes affect specific subsystems | Module tests + caller verification |
| **LOW** | <10 prod consumers | Leaf/isolated modules. Changes are self-contained | Local tests + smoke checks |

### Dynamic Tier Discovery

To verify a module's current risk tier, count its external consumers:

```bash
# Count production files outside <module> that import from it
grep -r "from ['\"].*/<module>/" src/ --include="*.ts" -l | grep -v "/<module>/" | grep -v "\.test\." | wc -l
```

### Current Tier Assignments (calibrated Feb 2026)

| Tier | Modules |
| --- | --- |
| CRITICAL | `config` (666), `infra` (321), `agents` (247), `channels` (193), `routing` (149), `auto-reply` (132), top-level `runtime.ts` (309), `utils.ts` (205), `globals.ts` (160) |
| HIGH | `cli` (110), `logging` (93), `gateway` (79), `plugins` (59), `process` (55), `media` (48), `commands` (43), `shared` (40), `wizard` (40) |
| MEDIUM | `sessions` (30), `daemon` (29), `web` (25), `security` (24), `pairing` (23), `telegram` (23), `discord` (21), `markdown` (20), `slack` (18), `browser` (17), `hooks` (15), `signal` (12), `tts` (11), `imessage` (10) |
| LOW | `cron` (8), `plugin-sdk` (8), `compat` (7), `media-understanding` (7), `whatsapp` (7), `memory` (6), `canvas-host` (4), `line` (4), `providers` (4), all other leaf modules |

### High-Blast-Radius Files

These individual files have outsized impact. Changes to them affect many consumers.

| File | What It Exports |
| --- | --- |
| `config/config.ts` | `loadConfig()`, `OpenClawConfig`, `clearConfigCache()` |
| `config/types.ts` | All config type re-exports |
| `config/paths.ts` | `resolveStateDir()`, `resolveConfigPath()`, `resolveGatewayPort()` |
| `config/sessions.ts` | Session store CRUD |
| `infra/errors.ts` | Error utilities |
| `infra/json-file.ts` | `loadJsonFile()`, `saveJsonFile()` |
| `agents/agent-scope.ts` | `resolveDefaultAgentId()`, `resolveAgentWorkspaceDir()` |
| `channels/registry.ts` | `CHAT_CHANNEL_ORDER`, `normalizeChatChannelId()` |
| `routing/session-key.ts` | `buildAgentPeerSessionKey()`, `normalizeAgentId()` |
| `auto-reply/templating.ts` | `MsgContext`, `TemplateContext` types |
| `auto-reply/thinking.ts` | `ThinkLevel`, `VerboseLevel`, `normalizeVerboseLevel()` |
| `logging/subsystem.ts` | `createSubsystemLogger()` |

---

## 4. Critical Path Patterns

These are the core execution flows. Changes to files in these paths have amplified impact.

### Message Lifecycle: Inbound -> Response

```
Channel SDK event
-> channel bot-handlers / monitor
-> channel bot-message-context (normalize to MsgContext)
-> auto-reply/dispatch (dispatchInboundMessage)
-> routing/resolve-route (resolveAgentRoute)
-> auto-reply/reply pipeline (get-reply orchestrator)
   |- media understanding
   |- command auth
   |- session init
   |- directive parsing
   |- inline actions
   `- agent runner execution
-> agent runtime (system prompt, model selection, tools, streaming)
-> reply block pipeline (coalesce)
-> reply dispatcher (buffer + human delay)
-> channel outbound plugin (format + chunk)
-> channel send (API call)
```

### Tool Execution: Tool Call -> Result

```
LLM stream -> tool call extraction
-> tool registry lookup
-> pre-call hooks
-> tool policy pipeline (allow/deny/ask)
-> tool implementation
-> result truncation
-> result returned to LLM stream
```

### Config Loading: JSON -> Validated Object

```
Path resolution -> file read (JSON5, sync)
-> $include resolution -> env substitution
-> Zod validation -> legacy migration
-> defaults application -> runtime overrides
-> path normalization -> memory cache
```

---

## 5. Cross-Module Coupling Patterns

These coupling patterns are architectural -- they're not bugs but require awareness.

### Bidirectional Dependencies

- **`agents/` <-> `auto-reply/`**: By design. `agents/` provides runtime, `auto-reply/` orchestrates it. Changes to agent run result types affect reply delivery.
- **`config/` -> everything**: Config is imported by virtually every module. Config type changes have maximal blast radius.

### Hidden Coupling

- **`auto-reply/thinking.ts` -> `sessions/`**: `VerboseLevel` enum values are persisted in sessions. Changing enum values breaks session persistence.
- **`channels/dock.ts`**: Returns lightweight channel metadata without importing heavy channel code. Must stay in sync with channel capabilities.
- **`infra/outbound/deliver.ts`**: Used by both cron delivery AND message tool sends. Test both paths.
- **`routing/session-key.ts`**: Session key format is consumed by cron sessions, subagent sessions, and all route resolution. Format changes ripple everywhere.

### Barrel Export Amplification

Changes to `index.ts` barrel files amplify blast radius. A renamed or removed export from a barrel affects every consumer of that module, even if only one internal file changed.

### Change Impact Quick Reference

The highest-impact "if you change X, you MUST also check Y" mappings:

| If You Change... | You MUST Also Check... |
| --- | --- |
| `config/zod-schema*.ts` | ALL config validation tests, `config/defaults.ts`, JSON schema generation, every module reading the changed key |
| `config/types*.ts` | Every file importing the changed type (grep!), Zod schema must match |
| `routing/session-key.ts` | Session key parsing everywhere, cron sessions, subagent sessions |
| `agents/pi-tools.ts` | ALL tool tests, tool policy, tool display, sandbox tool policy |
| `agents/pi-embedded-runner/run/` | Entire agent execution path, fallback, compaction, streaming |
| `auto-reply/dispatch.ts` | All channel inbound paths |
| `auto-reply/reply/get-reply.ts` | The entire reply pipeline -- most impactful single file |
| `auto-reply/templating.ts` | `MsgContext` type used by 15+ files |
| `channels/registry.ts` | Channel normalization, routing, dock, all channel references |
| `gateway/protocol/schema/*.ts` | WS protocol compat, CLI client, TUI. User should run `pnpm protocol:gen:swift` before PR |
| Any `index.ts` barrel | All consumers of that module's exports |

For the full list, use EXPLORATION-PLAYBOOK.md's dynamic investigation commands.

---

## 6. Key Design Patterns

| Pattern | Where Used | Implication |
| --- | --- | --- |
| Zod schema + type file pairs | `config/` | Schema and types must stay in sync |
| Channel plugin contract | `channels/plugins/` | All channels implement `ChannelPlugin` interface |
| Hook frontmatter metadata | `hooks/bundled/` | `HOOK.md` frontmatter controls hook loading |
| Plugin discovery + manifest | `plugins/` | `openclaw.plugin.json` manifest drives discovery |
| Session key hierarchy | `routing/` | Hierarchical key format encodes agent/channel/peer |
| Tool policy pipeline | `agents/` | allow/deny/ask flow before tool execution |
| Config caching with `WeakMap` | `routing/` | Cache keyed on config object identity |
| Subsystem logger factory | `logging/` | All runtime logging through `createSubsystemLogger()` |
| File locking for stores | `sessions/`, `cron/` | Concurrent access serialized via lock wrappers |
| `locked()` serialization | `cron/service/` | Cron operations serialized to prevent races |
| Streaming state machine | `agents/pi-embedded-subscribe` | SSE chunk processing with stateful parsing |
| Extension factory pattern | `agents/pi-embedded-runner/` | Extensions loaded as factory functions, not file paths |
| Reply block coalescing | `auto-reply/reply/` | Multiple LLM outputs merged into delivery blocks |
| Outbound adapter pattern | `channels/plugins/outbound/` | Per-channel formatting + chunking |
| Gateway startup sequence | `gateway/` | Ordered subsystem initialization |

---

## 7. Config Architecture

Configuration uses a layered system:

1. **File**: `openclaw.json` (JSON5 format, supports comments and trailing commas)
2. **Includes**: `$include` directives (confined to config directory)
3. **Environment**: `${ENV_VAR}` substitution
4. **Validation**: Zod schemas enforce types
5. **Migration**: Legacy format auto-migration
6. **Defaults**: Module-specific defaults applied
7. **Runtime overrides**: Environment variable overrides
8. **Cache**: In-memory with `clearConfigCache()` invalidation

### Adding a Config Key

1. Add type to `config/types.*.ts`
2. Add Zod schema to `config/zod-schema.*.ts` (must match type)
3. Add default in `config/defaults.ts` if applicable
4. Update `config/schema.hints.ts` for UI labels
5. Add test in `config/config.*.test.ts`
6. If migrating: add rule in `config/legacy.migrations.part-*.ts`

### references/CURRENT-CONTEXT.md

# Current Context

<!--
  Version-specific gotchas, behavioral changes, and active risk areas.

  Keep this file updated when upgrading OpenClaw versions.
  You can update it manually by reading the top 2 version sections of CHANGELOG.md,
  or automate it via a cron/sync script that detects changelog changes.

  Retention: Keep the 4 most recent version sections. Drop older ones to control file size.
  The "Foundational Gotchas" section is permanent and must be manually maintained.

  Last updated: 2026-02-25 (fork-manager sync @ b3f46f0e2)
  Source: CHANGELOG.md versions Unreleased + 2026.2.25 + 2026.2.24
-->

---

## Active Version

- Current: 2026.2.25 (Unreleased)
- Previous stable: 2026.2.24

---

## Foundational Gotchas (Folk Knowledge)

These are architectural traps that have no CHANGELOG entry. They exist since early codebase design and must be manually maintained.

1. **`loadConfig()` is synchronous with caching** -- First call reads disk (`fs.readFileSync`). Never call in hot paths. Use `clearConfigCache()` to invalidate.
2. **Route resolution uses `WeakMap` cache on config object** -- Spreading/cloning config causes cache miss. Pass config by reference.
3. **Session keys are hierarchical** -- Format: `agent:<id>:<channel>:<kind>:<peerId>[:thread:<threadId>]`. Functions like `isSubagentSessionKey()` depend on exact format.
4. **`agents/` <-> `auto-reply/` is bidirectional by design** -- Not a circular dependency bug. `agents/` provides runtime, `auto-reply/` orchestrates it.
5. **`pi-embedded-subscribe.ts` is a streaming state machine** -- Adding/removing events can break tool call parsing, block chunking, or reasoning block extraction.
6. **`VerboseLevel` enum values are persisted in sessions** -- Changing enum values in `auto-reply/thinking.ts` breaks session persistence.
7. **`channels/dock.ts` returns lightweight metadata** -- Must be updated when channel capabilities change, even though it doesn't import heavy channel code.
8. **`infra/outbound/deliver.ts` is dual-use** -- Used by both cron delivery AND message tool sends. Test both paths.
9. **File locking is required for stores** -- `sessions/` and `cron/` use file locking. Removing lock wrappers causes race conditions and data corruption.
10. **JSON5 vs JSON parsers** -- Config files are JSON5 (comments, trailing commas). Session files, cron store, auth profiles are strict JSON. Don't mix parsers.
11. **`config.patch` nesting trap** -- Patching `{"telegram":{"streamMode":"off"}}` writes to an ignored top-level key. Correct: `{"channels":{"telegram":{"streamMode":"off"}}}`. Always verify full nested structure.
12. **Telegram HTML formatting** -- `telegram/format.ts` converts Markdown to Telegram's limited HTML subset. Broken HTML fails silently.
13. **Discord 2000 char limit** -- `discord/chunk.ts` enforces limits with fence-aware splitting. Don't bypass the chunker.
14. **Signal styled text uses byte positions** -- Not character positions. Multi-byte chars shift ranges.
15. **WhatsApp target normalization** -- Converts between E.164, JID (`@s.whatsapp.net`), and display formats. Wrong format = silent failure.

---

## Recent Behavioral Changes (Unreleased - v2026.2.25)

### From Unreleased (v2026.2.25) -- Security webhook hardening + Model fallback fixes + Discord improvements

**Security fixes (webhook hardening):**

- **Nextcloud Talk** -- Reject unsigned webhook traffic before full body reads, reducing unauthenticated request-body exposure. Stop treating DM pairing-store entries as group allowlist senders.
- **IRC** -- Keep pairing-store approvals DM-only and out of IRC group allowlist authorization.
- **Microsoft Teams** -- Isolate group allowlist and command authorization from DM pairing-store entries.
- **LINE** -- Cap unsigned webhook body reads before auth/signature handling.

**Key behavioral fixes:**

- **Agents/Model fallback** -- Keep explicit text + image fallback chains reachable even when `agents.defaults.models` allowlists are present. Classify `model_cooldown` / `cooling down` errors as `rate_limit` so failover continues.
- **Followups/Routing** -- Allow same-channel fallback dispatch when explicit origin routing fails (while still blocking cross-channel fallback).
- **Agents/Model fallback** -- Continue fallback traversal on unrecognized errors when candidates remain.
- **Telegram/Markdown spoilers** -- Keep valid `||spoiler||` pairs while leaving unmatched trailing `||` as literal text.
- **Hooks/Inbound metadata** -- Include `guildId` and `channelName` in `message_received` metadata.
- **Discord/Component auth** -- Evaluate guild component interactions with command-gating authorizers.
- **Discord/Typing indicator** -- Prevent stuck typing indicators by sealing channel typing keepalive callbacks after idle/cleanup.
- **Slack/Inbound media fallback** -- Deliver file-only messages even when Slack media downloads fail.

---

### From v2026.2.24 -- Security hardening wave + Docker breaking + macOS Voice fixes

**⚠️ BREAKING CHANGES:**

- **Docker namespace-join blocked** -- Security/Sandbox now blocks Docker `network: "container:<id>"` namespace-join mode by default. To keep that behavior intentionally, set `agents.defaults.sandbox.docker.dangerouslyAllowContainerNamespaceJoin: true` (break-glass).

**New features & changes:**

- **Auto-reply/Abort shortcuts** -- Further expanded to treat exact `do not do that` as a stop trigger while preserving strict standalone matching.
- **Security/Audit** -- Add `security.trust_model.multi_user_heuristic` to flag likely shared-user ingress.

**⚠️ Key behavioral fixes (watch for regressions):**

- **macOS/Voice wake routing** -- Default forwarded voice-wake transcripts to the `webchat` channel instead of ambiguous `last` routing.
- **macOS/Gateway launch** -- Prefer available `openclaw` binary before pnpm/node runtime fallback when resolving local gateway commands.
- **macOS/Voice input** -- Guard all audio-input startup paths against missing default microphones (Voice Wake, Talk Mode, Push-to-Talk, mic-level monitor, tester).
- **Gateway/Security** -- Enforce gateway auth for exact `/api/channels` plugin root path.
- **Security/Exec** -- Sanitize inherited host execution environment, canonicalize PATH handling, strip dangerous keys (`LD_*`, `DYLD_*`, `SSLKEYLOGFILE`).
- **Security/Hooks** -- Normalize hook session-key classification with trim/lowercase + Unicode NFKC folding.
- **Security/Voice Call** -- Add Telnyx webhook replay detection and canonicalize replay-key signature encoding.
- **Providers/OpenRouter/Auth profiles** -- Bypass auth-profile cooldown/disable windows for OpenRouter.
- **WhatsApp/Web reconnect** -- Treat close status `440` as non-retryable.
- **Onboarding/Telegram** -- Keep core-channel onboarding available when plugin registry population is missing.
- **Models/Bedrock auth** -- Normalize additional Bedrock provider aliases to canonical `amazon-bedrock`.
- **Subagent/Cron reliability** -- Honor `ANNOUNCE_SKIP` in `sessions_spawn` completion/direct announce flows, include `cron` in coding tool profile.
- **Discord/Proxy + reactions** -- Thread channel proxy fetch into inbound media/sticker downloads, wire `messages.statusReactions` into Discord reaction lifecycle.
- **Discord/Block streaming** -- Suppress only reasoning payloads instead of all `block` payloads.
- **Matrix/Read receipts** -- Send read receipts as soon as Matrix messages arrive.
- **Sandbox/FS bridge** -- Build canonical-path shell scripts with newline separators (not `; ` joins).
- **Routing/Session isolation** -- Harden followup routing, preserve queued overflow summary routing metadata.
- **Messaging tool dedupe** -- Treat originating channel metadata as authoritative for same-target sends.
- **Cron/Heartbeat delivery** -- Stop inheriting cached session `lastThreadId` for heartbeat-mode target resolution.
- **Security/Sandbox media** -- Restrict sandbox media tmp-path allowances to OpenClaw-managed tmp roots.
- **Config/Plugins** -- Treat stale removed `google-antigravity-auth` as compatibility warnings.
- **Security/Message actions** -- Enforce local media root checks for `sendAttachment` and `setGroupIcon`.
- **Zalo/Group policy** -- Enforce sender authorization, default runtime group behavior to fail-closed allowlist.
- **Security/Telegram** -- Enforce DM authorization before media download/write.
- **Security/Exec companion host** -- Forward canonical `system.run` display text to macOS exec host.
- **Security/Exec safe-bins** -- Limit default trusted directories to immutable system paths, require explicit opt-in for package-manager paths.

### From Unreleased (v2026.2.24) -- Security hardening wave + Telegram fixes + sessions resilience

**New features & changes:**

- **Auto-reply/Abort shortcuts** -- Expand standalone stop phrases (`stop openclaw`, `stop action`, `stop run`, `stop agent`, `please stop` and variants), accept trailing punctuation, add multilingual stop keywords (ES/FR/ZH/HI/AR/JP/DE/PT/RU) (#25103). Thanks @steipete and @vincentkoc.
- **Security/Audit** -- Add `security.trust_model.multi_user_heuristic` to flag likely shared-user ingress and clarify personal-assistant trust model with hardening guidance.

**⚠️ Key behavioral fixes (watch for regressions):**

- **Security/Workspace FS** -- Normalize `@`-prefixed paths before workspace-boundary checks, preventing path escape attempts.
- **Security/Native images** -- Enforce `tools.fs.workspaceOnly` for native prompt image auto-load.
- **Security/Exec approvals** -- Bind approval text to full argv, reject payload-only `rawCommand` mismatches.
- **Security/Sandbox** -- Canonicalize bind-mount source paths via existing-ancestor realpath.
- **Telegram/Media fetch** -- Prioritize IPv4 before IPv6 for broken IPv6 routing hosts.
- **Telegram/Replies** -- Retry with plain text when markdown renders empty, fail loud when both fail.
- **Sessions/Tool-result guard** -- Avoid synthetic entries for aborted/error turns.
- **Usage accounting** -- Parse Moonshot/Kimi `cached_tokens` fields.
- **Doctor/Sandbox** -- Clear actionable warning when Docker unavailable.
- **Config/Meta** -- Accept numeric `meta.lastTouchedAt` timestamps.
- **Auto-reply/Reset hooks** -- Guarantee /new and /reset emit hooks on early-return.
- **Hooks/Slug generator** -- Resolve from effective model.
- **Slack/DM routing** -- Treat D* as DM.
- **Models/Providers** -- Preserve explicit reasoning overrides.
- **Exec approvals** -- Bare allowlist `*` as true wildcard.
- **Gateway/Auth** -- Trusted-proxy can skip device pairing.
- **Agents/Tool dispatch** -- Await block-reply flush.
- **iOS/Signing** -- Improve scripts/ios-team-id.sh for Xcode 16+.
- **macOS/Menu bar** -- Prevent recursive submenu injection.
- **Control UI/Chat images** -- Safe open with opener isolation.
- **CLI/Doctor** -- Correct recovery hints.
- **Doctor/Plugins** -- Resolve by plugin manifest id.

### From v2026.2.23 -- Security hardening wave + Control UI origin enforcement + Kilocode provider

**⚠️ BREAKING CHANGES:**

- **Control UI origin enforcement** -- Non-loopback Control UI now requires explicit `gateway.controlUi.allowedOrigins` (full origins). Startup fails closed when missing unless `gateway.controlUi.dangerouslyAllowHostHeaderOriginFallback=true`.
- **Browser SSRF policy default change** -- Defaults to trusted-network mode (`browser.ssrfPolicy.dangerouslyAllowPrivateNetwork=true` when unset). Canonical config key changed to `browser.ssrfPolicy.dangerouslyAllowPrivateNetwork`. `openclaw doctor --fix` migrates legacy key.
- **Channel `allowFrom` ID-only matching** -- `allowFrom` matching is now ID-only by default across channels. Mutable name/tag/email matching requires explicit `channels.<channel>.dangerouslyAllowNameMatching=true` (#24907).

**New features & changes:**
- **Kilocode provider** -- First-class `kilocode` provider support (auth, onboarding, implicit provider detection, model defaults, transcript/cache-ttl handling), default model `kilocode/anthropic/claude-opus-4.6` (#20212).
- **Sessions/Cron cleanup** -- `openclaw sessions cleanup` with per-agent store targeting, disk-budget controls (`session.maintenance.maxDiskBytes` / `highWaterBytes`), and safer transcript/archive cleanup + run-log retention (#24753).
- **Vercel AI Gateway** -- Claude shorthand model refs (`vercel-ai-gateway/claude-*`) auto-normalized to canonical Anthropic model ids (#23985).
- **Prompt caching docs** -- Dedicated reference covering `cacheRetention`, per-agent `params` merge, Bedrock/OpenRouter behavior, cache-ttl tuning.
- **Gateway/HSTS** -- Optional `gateway.http.securityHeaders.strictTransportSecurity` for direct HTTPS deployments.
- **Subagent default timeout** -- `agents.defaults.subagents.runTimeoutSeconds` configurable so `sessions_spawn` inherits a default timeout when omitted (#24594).
- **Multilingual abort keywords** -- Stop phrases now include ES/FR/ZH/HI/AR/JP/DE/PT/RU forms for emergency stop messages.

**⚠️ Key behavioral fixes (watch for regressions):**

- **Browser control startup** -- `src/browser/server.js` now loaded during browser-control startup so control listener starts reliably (#23974).
- **Onboarding probe token budgets** -- Raised for OpenAI/Anthropic compatibility checks to avoid false negatives (#24743).
- **WhatsApp DM routing** -- Only updates main-session last-route state when DM is bound to main session, preserving `dmScope` (#24949).
- **OpenRouter reasoning off** -- When thinking explicitly off, avoids injecting `reasoning.effort` so reasoning-required models can use provider defaults (#24863).
- **Discord threading recovery** -- Refetches thread metadata before resolving parent channel context for missing parent IDs (#24897).
- **Web UI i18n hydration** -- Saved locale translations loaded at startup, apply immediately without toggling (#24795).
- **Legacy plugin schemas** -- Fallback to permissive object schema when `toJSONSchema()` missing (#24933).
- **Abort phrases expanded** -- `stop openclaw`, `stop action`, `stop run`, `stop agent`, `please stop` + trailing punctuation + multilingual variants now caught.
- **Cron isolated sessions** -- Full prompt mode used so skills/extensions available during cron execution (#24944).
- **Discord reasoning suppressed** -- Reasoning/thinking-only payload blocks suppressed from Discord delivery (#24969).
- **Sessions reasoning persistence** -- `reasoningLevel: "off"` persisted explicitly instead of deleted (#24406, #24559).
- **Plugin config keys** -- Uses plugin manifest `id` instead of npm package name for config entry keys (#24796).
- **Synology Chat webhooks** -- Stale webhook routes deregistered before re-registering on restart (#24971).
- **Prompt builder safety** -- Safely extracts text from mixed content arrays to avoid malformed payloads (#24946).
- **WhatsApp selfChatMode** -- Honored in inbound access-control checks (#24738).
- **Workspace paths hardened** -- Null bytes stripped, undefined `.trim()` guarded (#24876, #24875).
- **WhatsApp final-only delivery** -- Suppresses tool/block/reasoning payload leakage, forces block streaming off (#24962).
- **Telegram SSRF** -- RFC2544 `198.18.0.0/15` blocked, explicit SSRF-policy opt-in for media downloads (#24982).
- **Channels reasoning suppression** -- Non-Telegram channels (WhatsApp, Web, etc.) no longer emit reasoning blocks as user-visible replies (#24991).
- **Browser/Chrome extension options** -- Validates relay `/json/version` payload shape and content type, clarifies relay port derivation (`gateway + 3`) (#22252).
- **Sessions/Model overrides** -- Stored sub-agent model overrides preserved when `agents.defaults.models` is empty (allow-any mode) (#21088).
- **Subagents/Registry** -- Orphaned restored runs (missing session/sessionId) pruned before retry/announce resume (#24244).
- **Subagents/Announce queue** -- Exponential backoff when queue-drain delivery fails (#24783).
- **Agents/Tool warnings** -- `sessions_send` relay errors suppressed from chat-facing warning payloads (#24740).
- **CLI/Doctor** -- Corrected stale recovery hints to use valid commands (`openclaw gateway status --deep`, `openclaw configure --section model`) (#24485).
- **DashScope developer role** -- Sends `system` instead of unsupported `developer` role on Qwen/DashScope APIs (#19130).
- **WhatsApp enabled key** -- `channels.whatsapp.enabled` now accepted in config validation (#24263).
- **ACP client hardening** -- Requires trusted core tool IDs, ignores untrusted `toolCall.kind`, scopes read auto-approval to working dir.

**🔒 Security hardening (13+ fixes shipping next npm release):**

- iOS deep links: require local confirmation before forwarding `openclaw://agent` requests.
- Voice Call: Twilio webhook replay handling with bounded dedupe + per-call turn-token matching.
- Export HTML: escape HTML tokens, sanitize data-URL MIME types, prevent stored XSS.
- Image tool: enforce `tools.fs.workspaceOnly` in sandbox for `image` path resolution.
- Sandbox: enforce `applyPatch.workspaceOnly` + `fs.workspaceOnly` in sandbox-mounted paths.
- Commands: sender-only matching for `commands.allowFrom`, blocking conversation-shaped identities.
- Config writes: block prototype keys in account-id normalization, own-key lookups.
- Channels: unified `dangerouslyAllowNameMatching` policy checks, multi-account audit scanning.
- Exec approvals: node-bound approvals (nodeId), cross-node replay rejection.
- Exec approvals: two-phase approval registration + wait-decision to prevent orphaned /approve flows.
- Exec approvals: canonical wrapper execution plans, fail closed on `env` wrapper usage, reject unknown short safe-bin flags.
- Exec approvals: busybox/toybox applet recognition, persist inner executables instead of multiplexer wrappers.
- Exec approvals: `autoAllowSkills` requires pathless invocations + trusted resolved-path matches.
- Shell env: removed trusted-prefix shell-path fallback, only trusts login shells explicitly in `/etc/shells`, defaults to `/bin/sh`.
- Safe-bins: reject unknown/ambiguous GNU long-option abbreviations, deny sort filesystem-dependent flags (`--random-source`, `-T`).
- Exec approvals: `autoAllowSkills` requires pathless invocations + trusted resolved-path matches.
- Exec approvals: busybox/toybox shell applet recognition, persist inner executables instead of multiplexer wrappers.

### From v2026.2.23 (Unreleased) -- Provider hardening + Moonshot expansion + compaction resilience

**⚠️ Key behavioral fixes (watch for regressions):**

- **Cache-ttl eligibility expanded** -- Moonshot/Kimi and ZAI/GLM providers (including OpenRouter refs) now eligible for `contextPruning.mode: "cache-ttl"`. Previously silently skipped (#24497).
- **web_search gains Kimi provider** -- `provider: "kimi"` with two-step tool flow echoing results before synthesis (#16616, #18822).
- **Moonshot video provider added** -- Native video understanding + refactored video execution honoring entry/config/provider baseUrl+header precedence (#12063).
- **Session keys canonicalized to lowercase** -- Mixed-case inbound session keys normalized; legacy case-variant entries migrated to single lowercase key (#9561).
- **Telegram reactions soft-fail** -- Policy/token/emoji/API errors no longer crash; accepts snake_case `message_id`; falls back to inbound message-id context (#20236, #21001).
- **Telegram polling offsets scoped to bot identity** -- Prevents cross-token offset bleed and overlapping pollers during restart (#10850, #11347).
- **Telegram reasoning suppression** -- `/reasoning off` now suppresses reasoning-only segments and blocks raw fallback resend of `<think>` text (#24626, #24518).
- **Auto-reasoning leakage prevention** -- Model-default thinking (e.g. `thinking=low`) keeps auto-reasoning disabled unless explicitly enabled (#24335, #24290).
- **Reasoning errors no longer trigger compaction** -- Provider reasoning-required errors correctly classified, not treated as context overflows (#24593).
- **HTTP 502/503/504 now failover-eligible** -- Fallback chains switch providers during upstream outages instead of retrying same target (#20999).
- **Compaction resilience trio:** (1) `agentDir` passed to manual `/compact` (#24133), (2) model metadata passed through embedded runtime for safeguard summarization (#3479), (3) compaction cancelled when summary generation fails, preserving history (#10711).
- **Bootstrap file caching** -- Snapshots cached per session key, cleared on reset/delete, reducing prompt-cache invalidations from in-session writes (#22220).
- **Inbound flags moved to user-context** -- Dynamic flags (reply/forward/thread/history) no longer in system metadata, preventing turn-by-turn cache invalidation (#21785).
- **Session reset hides auth labels** -- `/new` and `/reset` no longer expose API key prefixes in chat (#24384, #24409).
- **Per-agent params overrides** -- `params` merged on top of model defaults (including `cacheRetention`) for per-agent cache tuning (#17470, #17112).
- **Overflow detection expanded** -- Additional provider error shapes including `input length` + `max_tokens` variants, plus Chinese error patterns (#9951, #22855).
- **Anthropic OAuth beta skip** -- `context-1m-*` beta injection skipped for `sk-ant-oat-*` tokens, avoiding 401 failures (#10647, #20354).
- **Bedrock cache retention scoped** -- Non-Anthropic Bedrock models excluded from cache metadata; Anthropic-Claude refs get proper cacheRetention defaults (#20866, #22303).
- **OpenRouter reasoning_effort dedup** -- Conflicting top-level `reasoning_effort` removed when nested `reasoning.effort` injected (#24120).
- **Groq TPM not classified as overflow** -- Throttling errors no longer trigger overflow recovery (#16176).
- **Gateway WS flood guard** -- Repeated unauthorized request floods per connection now closed with sampled logging (#20168).
- **Gateway restart health** -- Child listener PIDs treated as owned by service runtime PID, preventing false stale-process kills (#24696).
- **Config write immutability** -- `unsetPaths` no longer mutates caller objects; prototype-key traversal blocked (#24134).
- **Slack group policy inheritance** -- Per-account `groupPolicy` defaults from provider-level schema, not hardcoded `allowlist` (#17579).

### From v2026.2.22 -- Massive security wave + Mistral provider + Synology Chat + auto-updater

**⚠️ BREAKING CHANGES:**

- **Tool-failure replies now hide raw error details by default** -- Detailed error suffixes require `/verbose on` or `/verbose full`.
- **CLI local onboarding sets `session.dmScope` to `per-channel-peer` by default** (#23468).
- **Device-auth `v1` signature REMOVED** -- Must use `v2` with `connect.challenge` nonce.
- **Channel streaming config unified** -- `channels.<channel>.streaming` enum (`off | partial | block | progress`). Legacy `streamMode` migrated by `openclaw doctor --fix`.
- **Security/Exec env: `HOME`, `ZDOTDIR`, `SHELLOPTS`, `PS4` blocked** in host exec env.
- **Security/Exec approvals: `allow-always` persists inner executable patterns** (#23276).
- **Security/Exec: sandbox host fails closed** -- No sandbox runtime = hard fail (#23398).
- **Security/Exec: wrapper transparency** -- Policy checks match effective executable, not wrapper binary.
- **Security/Exec: safe-bin profiles required** -- Generic fallback removed.
- **Security/Hooks: symlink-safe containment** -- Module paths must resolve within root via realpath.
- **Security/Agents: `ownerDisplaySecret` for owner-ID hashing** -- Gateway token fallback removed.
- **Security/SSRF: IPv4 guard expanded** -- RFC special-use ranges, IPv6 transitions blocked.
- **Security/Group policy: fail closed** -- Defaults to `allowlist` when config absent (#23367).
- **Security/Channels: `toolsBySender` explicit key types** -- `id:`, `e164:`, `username:`, `name:` required.
- **WhatsApp: `allowFrom` enforced** for outbound targets (#20108).
- **Google Antigravity REMOVED** -- Migrate to `google-gemini-cli`.

---

## Recent Gotchas (v2026.2.20 - v2026.2.21)

### From v2026.2.21

- **Telegram streaming simplified** -- `channels.telegram.streaming` (boolean). Legacy `streamMode` auto-mapped.
- **Subagent spawn depth default** -- `maxSpawnDepth=2` shared. Depth-1 orchestrator enabled by default.
- **`tools.exec.host` routing** -- `gateway` default when no sandbox runtime.
- **`alsoAllow`/`allow` in subagent tool config respected** -- Previously blocked by deny defaults (#23359).
- **Cron `maxConcurrentRuns` honored** -- Previously always serial (#11595).
- **Config arrays structurally compared** -- No false restart-required reloads (#23185).
- **`✅ Done.` default reply** -- Tool-only completions without final text get acknowledgement (#22834).
- **Tool-call name validation** -- Malformed tool names rejected before persistence (#23324).

### From v2026.2.20

- **Gateway auth defaults to token mode.** Auto-generated `gateway.auth.token` persisted on first start.
- **`hooks.token` must differ from `gateway.auth.token`** -- Startup validation rejects identical values.
- **YAML 1.2 core schema** -- `on`/`off`/`yes`/`no` are strings, not booleans.
- **Cron webhook SSRF-guarded** -- Private addresses, metadata endpoints blocked.
- **Browser relay requires gateway-token auth** on `/extension` and `/cdp`.
- **Control-plane RPCs rate-limited** -- 3/min per device+IP.
- **Plaintext `ws://` to non-loopback hosts blocked** -- Only `wss://` for remote WS.

---

## Recently Active High-Risk Areas

Modules appearing frequently in Unreleased through v2026.2.22:

| Module | Recent Activity | Risk |
| --- | --- | --- |
| Security | 13+ exec approval hardening fixes, iOS deep link auth, Twilio replay dedupe, export HTML XSS, sandbox workspace-only enforcement, commands sender-only matching, prototype-key blocking, shell env trusted-prefix removal, safe-bin long-option validation | CRITICAL |
| Agents/Compaction | agentDir scoping, model metadata pass-through, cancel on failure, overflow detection expanded (Chinese + input-length patterns) | HIGH |
| Agents/Reasoning | Auto-reasoning leakage prevention, reasoning-error classification, Telegram + Discord reasoning suppression, session persistence of reasoningLevel:off | HIGH |
| Providers | Kilocode first-class support, Moonshot/Kimi expansion (video, cache-ttl, web_search), DashScope developer role fix, Anthropic OAuth beta skip, Bedrock scoped cache, OpenRouter dedup + reasoning off, Groq TPM, Vercel AI Gateway | HIGH |
| Telegram | SSRF media opt-in, reactions soft-fail, polling offset scoping, reasoning suppression, media download error replies | HIGH |
| Gateway | Control UI origin enforcement (BREAKING), browser control startup, WS flood guard, restart health, HSTS headers, prompt builder safety | HIGH |
| WhatsApp | DM routing dmScope, selfChatMode, final-only delivery (suppress reasoning leakage), logging redaction, enabled key validation | HIGH |
| Sessions | Cleanup command + disk-budget controls, key canonicalization, reasoning persistence, auth label removal | MEDIUM |
| Discord | Threading parent recovery, reasoning block suppression | MEDIUM |
| Browser | SSRF policy default change (BREAKING), navigation guard | MEDIUM |
| Config | Plugin manifest id keys, immutable unsetPaths, prototype-key blocking, per-agent params override | MEDIUM |
| Webchat | Final payload direct apply, session routing preservation, label across rollovers | MEDIUM |

---

## Pre-PR Checklist Additions (Version-Specific)

These supplement the stable checklist in STABLE-PRINCIPLES.md:

```
[] If touching gateway auth: verify gateway.auth.mode explicitly. Ensure hooks.token != gateway.auth.token.
[] If touching device-auth: use v2 signature (connect.challenge nonce + device.nonce). v1 is REMOVED.
[] If touching security: run `openclaw security audit` and triage all findings first.
[] If using YAML frontmatter: use explicit true/false, not on/off/yes/no.
[] If touching cron webhooks: verify targets are publicly reachable HTTPS.
[] If installing plugins: use --pin flag. Record name, version, spec, integrity.
[] If touching canvas/A2UI: use scoped session capability URLs, not shared-IP auth.
[] If touching protocol schemas: recommend user runs pnpm protocol:gen:swift && pnpm protocol:check.
[] If touching config loading: test negative path for out-of-root $include and symlink escape.
[] If touching cron schedules: verify both expression and persisted schedule.staggerMs.
[] If touching channel streaming config: use channels.<channel>.streaming enum (off/partial/block/progress), NOT legacy streamMode.
[] If touching exec approvals/safeBins: test wrapper transparency -- policy must match effective executable.
[] If touching hooks transforms: verify module path resolves within root via realpath (symlink-safe containment).
[] If touching subagent tools: check alsoAllow/allow entries are not blocked by built-in deny defaults.
[] If touching config merge/patch: ensure no __proto__/constructor/prototype key traversal.
[] If touching group policy: verify fail-closed behavior when channels.<provider> config is absent.
[] If touching toolsBySender: use explicit sender-key types (id:, e164:, username:, name:).
[] If touching Telegram send/reply: verify dedupe is scoped to same-target sends only.
[] If touching exec safe-bins: explicit safe-bin profiles required in allowlist mode.
[] If touching media sandbox: verify container-workdir paths map correctly to host workspace roots.
[] If touching session keys: verify lowercase canonicalization; test mixed-case inputs.
[] If touching compaction: pass agentDir, verify model metadata available for safeguard summarization.
[] If touching reasoning/thinking: verify auto-reasoning stays disabled when not explicitly enabled; verify Discord + Telegram suppress reasoning-only blocks.
[] If touching provider failover: verify 502/503/504 routes through failover, not retry-same.
[] If touching cache-ttl: verify eligibility includes Moonshot/Kimi/ZAI/GLM providers.
[] If touching inbound metadata: flags belong in user-context, NOT system metadata.
[] If touching bootstrap files: verify per-session-key caching and clear on reset/delete.
[] If touching Control UI: verify `gateway.controlUi.allowedOrigins` set for non-loopback access.
[] If touching browser SSRF: canonical key is `browser.ssrfPolicy.dangerouslyAllowPrivateNetwork`. Legacy `allowPrivateNetwork` migrated by doctor --fix.
[] If touching plugin config: use plugin manifest `id` for config entry keys, not npm package name.
[] If touching WhatsApp delivery: verify block streaming forced off; no reasoning/thinking leakage in output.
[] If touching Telegram media: respect SSRF-policy opt-in for media downloads; RFC2544 range blocked by default.
[] If touching abort/stop phrases: test expanded set (stop openclaw, stop action, stop run, please stop) + trailing punctuation.
[] If touching cron sessions: verify full prompt mode for isolated cron runs (skills/extensions available).
[] If touching session maintenance: verify disk-budget controls (maxDiskBytes, highWaterBytes) for cleanup.
[] If touching allowFrom: matching is ID-only by default; mutable name matching requires dangerouslyAllowNameMatching=true.
[] If touching subagent spawn: runTimeoutSeconds can now be inherited from agents.defaults.subagents.runTimeoutSeconds.
[] If touching channel delivery: reasoning/thinking segments must be suppressed in the shared dispatch path for non-Telegram channels.
[] If touching autoAllowSkills: pathless invocations + trusted resolved-path matches required in allowlist mode.
[] If touching sessions_send: relay errors should be suppressed from chat-facing tool warnings.
```

### references/EXPLORATION-PLAYBOOK.md

# Exploration Playbook

> Dynamic investigation procedures for PR review. These commands discover the current state
> of the codebase rather than relying on hardcoded file paths or static references.
> All discovery uses `grep`, `find`, `ls`, `wc`, and `git` -- never hardcoded file paths.

---

## 1. Module Identification

For each file in the diff, classify it by its `src/<module>/` path:

```bash
# List all changed files, grouped by module
git diff --name-only <base>...HEAD | grep '^src/' | sed 's|src/\([^/]*\)/.*|\1|' | sort -u
```

If a file is in a channel directory (e.g., `src/telegram/`, `src/discord/`), it's a **leaf module**.
If it's a top-level `src/*.ts` file (e.g., `runtime.ts`, `utils.ts`), treat it as **CRITICAL** -- these have 150-300+ consumers.

---

## 2. Dynamic Risk Classification

Don't rely on static risk tables. Count actual consumers to classify each changed module:

```bash
# Count production files outside <module> that import from it
grep -r "from ['\"].*/<module>/" src/ --include="*.ts" -l | grep -v "/<module>/" | grep -v "\.test\." | wc -l
```

### Risk Tier Thresholds

| Tier | Consumer Count | Action |
| --- | --- | --- |
| CRITICAL | 120+ | Full test suite required. Check all critical path flows. |
| HIGH | 40-119 | Targeted subsystem tests + pre-PR checklist. |
| MEDIUM | 10-39 | Module tests + verify direct callers. |
| LOW | <10 | Local tests + smoke check. |

### Quick Classification for Known Modules

Some modules are structurally stable in their tier. Use these as starting points, but verify with grep if the diff touches exports:

- **Always CRITICAL**: `config/`, `infra/`, `agents/`, `channels/`, `routing/`, `auto-reply/`
- **Always HIGH**: `cli/`, `logging/`, `gateway/`, `plugins/`, `process/`
- **Leaf/LOW to MEDIUM**: Individual channel implementations (`telegram/`, `discord/`, etc.). Most are MEDIUM by consumer count (10-39). Truly isolated ones (`whatsapp/`, `line/`) are LOW. Verify with grep if the diff touches shared types.

---

## 3. Blast Radius Discovery

For each changed file, determine what breaks if it changes:

### Step 1: Identify Exported Symbols

```bash
# Find all exports from the changed file
grep -n "^export " <changed-file>
```

### Step 2: Find Consumers

```bash
# Find all files that import from the changed file's module
grep -r "from ['\"].*/<module>/" src/ --include="*.ts" -l | grep -v "\.test\."
```

### Step 3: Check Barrel Exports

If the changed file's exports are re-exported through an `index.ts` barrel:

```bash
# Check if the module has a barrel
ls src/<module>/index.ts 2>/dev/null

# If yes, check what it re-exports from the changed file
grep "<changed-filename>" src/<module>/index.ts
```

**Barrel amplification**: If the changed export appears in the barrel, ALL consumers of that barrel are potentially affected, not just direct importers.

### Step 4: Cross-Module Dependencies

```bash
# Find which other modules import from this module
grep -r "from ['\"].*/<module>/" src/ --include="*.ts" -l | grep -v "/<module>/" | sed 's|src/\([^/]*\)/.*|\1|' | sort -u
```

---

## 4. Module-Specific Investigation Strategies

When a diff touches files in these modules, run the corresponding investigation:

### `config/`

```bash
# Find the Zod schema for a changed type
grep -r "Schema" src/config/zod-schema*.ts --include="*.ts" -l

# Check if a new config key has a matching Zod schema
# (type file and schema file must stay in sync)
grep -n "<key-name>" src/config/types.*.ts
grep -n "<key-name>" src/config/zod-schema.*.ts

# Check if defaults exist for the changed key
grep -n "<key-name>" src/config/defaults.ts

# Find all consumers of the changed config key
grep -r "<key-name>" src/ --include="*.ts" -l | grep -v "\.test\."
```

**Red flags**: Type without matching schema. Schema without matching type. Missing default. Changed key with no migration rule.

### `agents/`

```bash
# Check tool registration for changed tools
grep -n "registerTool\|defineTool\|openclaw-tools" src/agents/tools/*.ts

# Check tool policy for the changed tool
grep -rn "<tool-name>" src/agents/tool-policy*.ts

# Check system prompt impact
grep -rn "system-prompt\|systemPrompt" src/agents/ --include="*.ts" | head -20

# Check subagent depth/spawn constraints
grep -rn "maxSpawnDepth\|maxChildren\|subagent-depth" src/agents/ --include="*.ts"
```

**Red flags**: Tool registered but no policy. Changed tool not in policy pipeline. System prompt changes without LLM testing.

### `auto-reply/`

```bash
# Check bidirectional deps with agents/
grep -r "from ['\"].*agents/" src/auto-reply/ --include="*.ts" -l
grep -r "from ['\"].*auto-reply/" src/agents/ --include="*.ts" -l

# Check template context consumers
grep -r "MsgContext\|TemplateContext" src/ --include="*.ts" -l | grep -v "\.test\."

# Check thinking/verbose level consumers
grep -r "ThinkLevel\|VerboseLevel" src/ --include="*.ts" -l | grep -v "\.test\."
```

**Red flags**: Changed `MsgContext` type (15+ consumers). Changed `VerboseLevel` enum (breaks session persistence). Reply pipeline changes without fallback path testing.

### `channels/` (any channel module)

```bash
# Verify ChannelPlugin compliance
grep -n "ChannelPlugin\|implements.*Channel" src/<channel>/ --include="*.ts" -r

# Check outbound adapter
ls src/channels/plugins/outbound/<channel>*.ts 2>/dev/null

# Check channel registry
grep -n "<channel>" src/channels/registry.ts

# Check dock metadata
grep -n "<channel>" src/channels/dock.ts 2>/dev/null
```

**Red flags**: Channel capability change without dock update. Missing outbound adapter. Broken ChannelPlugin contract.

### `routing/`

```bash
# Check session key format consumers
grep -r "sessionKey\|session-key\|buildAgentPeerSessionKey\|normalizeAgentId" src/ --include="*.ts" -l | grep -v "\.test\."

# Check route resolution consumers
grep -r "resolveAgentRoute\|resolveRoute\|resolve-route" src/ --include="*.ts" -l | grep -v "\.test\."
```

**Red flags**: Session key format changes ripple to cron, subagents, and all route resolution.

### `gateway/`

```bash
# Check protocol schema for breaking changes
ls src/gateway/protocol/schema/*.ts

# Check startup sequence dependencies
grep -rn "server-startup\|serverStartup\|startGateway" src/gateway/ --include="*.ts" | head -10

# Check auth changes
grep -rn "gateway.auth\|auth.mode\|auth.token" src/ --include="*.ts" -l | head -20
```

**Red flags**: Protocol schema changes break CLI/TUI clients. Startup order changes can break subsystem initialization. Auth changes need `openclaw security audit`.

### `hooks/`

```bash
# Check hook loading pipeline
grep -rn "loadInternalHooks\|loadWorkspaceHookEntries\|registerInternalHook" src/ --include="*.ts" -l

# Check bundled hooks
ls src/hooks/bundled/*/handler.ts 2>/dev/null

# Check hook frontmatter parsing
grep -rn "frontmatter\|HOOK.md" src/hooks/ --include="*.ts"
```

**Red flags**: Hook loading order changes. Missing `HOOK.md` frontmatter. Changed hook registration interface.

### `plugins/`

```bash
# Check plugin discovery
grep -rn "discoverOpenClawPlugins\|openclaw.plugin.json" src/plugins/ --include="*.ts"

# Check plugin SDK contract
grep -rn "definePlugin\|PluginRegistry" src/plugins/ --include="*.ts"

# Check plugin loader
grep -rn "loadOpenClawPlugins\|jiti" src/plugins/ --include="*.ts"
```

**Red flags**: Changed plugin manifest format. Broken `definePlugin()` contract. Discovery path changes.

### `security/`

```bash
# Check SSRF guard patterns
grep -rn "ssrf\|SsrfGuard\|fetchWithSsrf" src/ --include="*.ts" -l

# Check audit patterns
grep -rn "security.*audit\|securityAudit" src/ --include="*.ts" -l

# Check sandbox patterns
grep -rn "sandbox\|safeBins\|trustedBin" src/ --include="*.ts" -l
```

**Red flags**: Any security change requires `openclaw security audit` before PR. SSRF guard bypass. Sandbox escape.

---

## 5. Test Discovery

Tests are co-located with source files. Use algorithmic discovery:

```bash
# Find unit tests for changed files
for f in $(git diff --name-only <base>...HEAD | grep '\.ts$' | grep -v '\.test\.'); do
  test_file="${f%.ts}.test.ts"
  [ -f "$test_file" ] && echo "$test_file"
done

# Find E2E tests for changed modules
for module in $(git diff --name-only <base>...HEAD | grep '^src/' | sed 's|src/\([^/]*\)/.*|\1|' | sort -u); do
  find "src/$module" -name "*.e2e.test.ts" 2>/dev/null
done

# Find test harnesses for the changed module
for module in $(git diff --name-only <base>...HEAD | grep '^src/' | sed 's|src/\([^/]*\)/.*|\1|' | sort -u); do
  find "src/$module" -name "*.test-harness.ts" 2>/dev/null
done

# Discover test helpers
ls src/test-helpers/ src/test-utils/ 2>/dev/null
```

### Test Execution Priority

1. Run co-located unit tests for changed files first
2. Run module-level tests for changed modules
3. For CRITICAL/HIGH modules: run full suite (`pnpm test`)
4. For config changes: run config-specific tests + read-back validation

---

## 6. Red Flags Table

Pattern-based signals that indicate elevated risk, regardless of module:

| Signal | Detection | Why It's Risky |
| --- | --- | --- |
| `async` keyword removed from exported function | `git diff` shows `-async` on export line | Changes return type from `Promise<T>` to `T`. All `await` callers break silently. |
| Barrel `index.ts` modified | `git diff --name-only` includes `index.ts` | All consumers of that module's exports are affected. |
| Cache/memoization pattern changed | Diff contains `WeakMap`, `cache`, `memoize`, `clearCache` | Cache invalidation bugs are subtle and hard to test. |
| Session key format touched | Diff contains `sessionKey`, `buildAgentPeer`, `normalizeAgentId` | Format changes ripple to cron, subagents, route resolution. |
| Enum value changed | Diff modifies `enum` or union literal type | Persisted enum values in sessions/config break on change. |
| `loadConfig()` added in hot path | Diff adds `loadConfig()` in `auto-reply/`, channel send, streaming | Sync disk I/O in hot path. Performance regression. |
| `console.log/warn/error` in runtime code | Diff adds `console.*` outside tests | Must use subsystem logger for runtime paths. |
| Try/catch on primary operation | Diff adds try/catch around core logic (not convenience wrapper) | Swallowing errors on critical paths hides bugs. |
| File locking removed | Diff removes `locked()`, `withLock`, lock wrappers | Race conditions in concurrent session/cron access. |
| `--force` in git operation | Diff or command uses `git push --force` | Data loss risk. Must use `--force-with-lease`. |
| New tool without policy entry | New tool file without matching policy configuration | Tool runs without access controls. |
| Protocol schema changed | Diff touches `gateway/protocol/schema/*.ts` | CLI/TUI client compatibility. Recommend running `pnpm protocol:gen:swift` + `pnpm protocol:check` before PR. |

---

## 7. Pre-PR Command Verification

**Never hardcode build/test commands.** Always source them from the project:

```bash
# Discover available commands from package.json
grep -A1 '"scripts"' package.json | head -30
# Or more specifically:
node -e "const p=require('./package.json'); Object.keys(p.scripts).forEach(k=>console.log(k+': '+p.scripts[k]))"

# Discover CI commands from workflow
grep -n "run:" .github/workflows/ci.yml | head -30
```

### Standard Commands (recommend to the user, do NOT execute)

These are commands the **user** should run before submitting a PR. List them in findings as suggested actions, but do not execute them -- they modify files or run long processes.

- `pnpm build` -- TypeScript compilation
- `pnpm check` -- Format + type check + lint
- `pnpm test` -- Full test suite
- `pnpm check:docs` -- Documentation validation
- `pnpm protocol:check` -- Protocol compatibility
- `pnpm protocol:gen:swift` -- Regenerate Swift protocol (after schema changes, generates files)

### Conditional Recommendations

Recommend these in findings when the corresponding files are in the diff:

- Protocol schema changes: recommend `pnpm protocol:gen:swift && pnpm protocol:check`
- Docs changes: recommend `pnpm check:docs && pnpm format:check -- <changed-doc>`
- Config changes: recommend `pnpm vitest run src/config/`

---

## 8. Cross-Reference Workflow

When investigation reveals a concerning pattern, cross-reference with:

1. **CURRENT-CONTEXT.md** -- Check if a recent release introduced new constraints or gotchas relevant to the changed module
2. **STABLE-PRINCIPLES.md** -- Verify the change doesn't violate safety invariants or common pitfall patterns
3. **ARCHITECTURE-MAP.md** -- Understand the module's position in the hierarchy and its coupling patterns

The exploration playbook produces **evidence**. The reference documents provide **judgment criteria**. The report combines both.

### references/STABLE-PRINCIPLES.md

# Stable Principles

> Timeless coding standards for OpenClaw contributions. These principles rarely change.
> Extracted from project conventions and contributor experience.

---

## 1. Testing Guide

### Running Tests

```bash
# Full suite (parallel runner, matches CI)
pnpm test

# Single module (direct vitest for targeted runs)
pnpm vitest run src/config/

# Single file
pnpm vitest run src/config/io.test.ts

# Watch mode
pnpm vitest src/config/io.test.ts

# With coverage
pnpm vitest run --coverage
```

### Test Framework: Vitest

- Config: `vitest.config.ts` at project root
- Mocking: `vi.mock()`, `vi.fn()`, `vi.spyOn()`
- Assertions: `expect()` with Vitest matchers

### Test Patterns

| Pattern      | Example                                |
| ------------ | -------------------------------------- |
| Unit test    | `src/config/io.test.ts`                |
| E2E test     | `src/cli/program.smoke.e2e.test.ts`    |
| Test harness | `src/cron/service.test-harness.ts`     |
| Test helpers | `src/test-helpers/`, `src/test-utils/` |
| Mock file    | `src/cron/isolated-agent.mocks.ts`     |

### CI Pipeline

- **Fail-fast scoping gates run first**: `docs-scope` and `changed-scope` determine whether heavy Node/macOS/Android jobs run.
- **Docs-only PRs skip heavy lanes** and run `check-docs` instead.
- **Node quality gate**: `pnpm check` remains the required type+lint+format gate.
- **Build artifact reuse**: `build-artifacts` builds `dist/` once and downstream jobs consume it.

---

## 2. File Naming Conventions

### Within Modules

```
src/<module>/
├── index.ts                    # Barrel re-exports (public API)
├── types.ts                    # Type definitions
├── *.ts                        # Implementation files
├── *.test.ts                   # Co-located unit tests
├── *.e2e.test.ts               # End-to-end tests
├── *.test-harness.ts           # Reusable test fixtures
├── *.mocks.ts                  # Test mocks
```

### Naming Patterns

| Pattern             | Meaning                             | Example                     |
| ------------------- | ----------------------------------- | --------------------------- |
| `*.test.ts`         | Unit test                           | `io.test.ts`                |
| `*.e2e.test.ts`     | End-to-end test                     | `program.smoke.e2e.test.ts` |
| `*.test-harness.ts` | Reusable test fixture               | `service.test-harness.ts`   |
| `*.mocks.ts`        | Test mock definitions               | `isolated-agent.mocks.ts`   |
| `*.impl.ts`         | Implementation (when barrel exists) | `auto-reply.impl.ts`        |
| `zod-schema.*.ts`   | Zod validation schema               | `zod-schema.agents.ts`      |
| `types.*.ts`        | Domain-specific types               | `types.telegram.ts`         |

### Where to Put New Files

| Adding a...            | Put it in...                                                           |
| ---------------------- | ---------------------------------------------------------------------- |
| New tool               | `src/agents/tools/<tool-name>.ts` + register in `openclaw-tools.ts`    |
| New channel            | `src/<channel>/` + `extensions/<channel>/` for plugin                  |
| New CLI command        | `src/cli/<command>-cli.ts` + `src/commands/<command>.ts`               |
| New config type        | `src/config/types.<section>.ts` + `src/config/zod-schema.<section>.ts` |
| New hook               | `src/hooks/bundled/<hook-name>/handler.ts` + `HOOK.md`                 |
| New gateway RPC method | `src/gateway/server-methods/<method>.ts`                               |
| New test               | Co-locate with source: `src/<module>/<file>.test.ts`                   |

---

## 3. Safety Invariants (Never Violate)

1. Never call `loadConfig()` in hot paths (`auto-reply/*`, channel send paths, streaming handlers).
2. Use subsystem logger instead of `console.*` in runtime paths.
3. Do exact identity checks (`a === b`), not truthy co-existence checks.
4. Treat primary operations as fail-fast (throw); only convenience wrappers should catch.
5. Keep file locking for sessions/cron stores; do not remove lock wrappers.
6. For security-sensitive changes (auth, SSRF, exec), run `openclaw security audit` before PR.
7. For config mutations, patch full nested path and verify by immediate read-back.

---

## 4. Common Pitfalls

1. **Never call `loadConfig()` in render/hot paths** - it does sync `fs.readFileSync`. Thread config through params.
2. **Verify function is actually `async` before adding `await`** - causes `await-thenable` lint errors.
3. **Removing `async` from exported functions is BREAKING** - changes return type from `Promise<T>` to `T`. All `await` callers break.
4. **Primary operations must throw; only convenience ops get try/catch** - don't swallow errors on critical paths.
5. **Guard numeric comparisons against NaN** - use `Number.isFinite()` before `>` / `<`.
6. **Normalize paths before string comparison** - `path.resolve()` before `===`.
7. **Derive context from parameters, not global state** - use explicit paths, not env var fallbacks.
8. **Run FULL `pnpm lint` before every push** - not just changed files. Type-aware linting catches cross-file issues.

---

## 5. Commit Message Conventions

- `feat:` - New feature
- `fix:` - Bug fix
- `perf:` - Performance improvement
- `refactor:` - Code restructuring
- `test:` - Test additions/changes
- `docs:` - Documentation

---

## 6. PR & Bug Filing Best Practices

### Multi-Model Review

- Use multiple models for PR review when complexity warrants it. Different models catch different classes of bugs.

### Test Matrices

- **Test across ALL config permutations.** A fix for one mode can break another. Build a test matrix covering every mode x every failure scenario.
- File bugs with full test matrices: reproduction steps, all root causes, gap matrix showing which PRs fix which scenarios.

### Issue & PR Workflow

- **Search existing issues before filing.** `gh issue list --search "<keywords>"` surfaces prior analysis.
- **Scope PRs to one logical change when possible.** Separate PRs are easier to review, revert, and bisect.
- **Call out behavior-default shifts explicitly in PR descriptions.** Include "old assumption vs new behavior" notes.

### Documentation Guardrails

- **Run doc checks before push, not after CI fails.** `pnpm check:docs`, `pnpm format:check`, `npx markdownlint-cli2`.
- **Verify command names against source, never memory.** Confirm in `package.json`, `CONTRIBUTING.md`, and `.github/workflows/ci.yml`.
- **Keep comments shell-safe when posting with `gh pr comment`.** Prefer single-quoted heredoc or escaped backticks.
- **After conflict resolution, run type checks.** Merge conflict fixes can drop `import type` lines.
- **Apply style rules to ALL locale variants.** Rules apply to `docs/zh-CN`, `docs/ja-JP`, etc.
- **Edit i18n docs via pipeline, not directly.** `docs/zh-CN/**` is generated by `scripts/docs-i18n`.

---

## 7. Debugging & Triage Workflow

1. Reproduce once with minimal scope.
2. Map symptom to module using the architecture map.
3. Check relevant gotchas in the current context document.
4. Run targeted tests first, then full suite if touching CRITICAL/HIGH-blast modules.
5. Confirm fix did not regress fallback paths (cron, channel send, subagent completion).

For ambiguous runtime failures: capture exact error string, check common errors table, then inspect nearest owning module.

### Common Errors -> First Fix

| Error / Symptom | First Check | First Fix |
| --- | --- | --- |
| `SQLITE_CANTOPEN` in daemon mode | LaunchAgent env (`TMPDIR`) | Reinstall/restart gateway service |
| `config.patch` "ok" but behavior unchanged | Wrong nesting path | Patch full nested key + read-back verify |
| Startup fails with token conflict | `hooks.token` equals `gateway.auth.token` | Set different values; restart gateway |
| SSRF block on webhook/browser URL | Target is private/metadata | Use public HTTPS endpoint |
| `await-thenable` lint error | Function is not async | Fix signature or remove incorrect `await` |

---

## 8. Pre-PR Checklist (Static Items)

> For the canonical command source, always check `CONTRIBUTING.md` + `.github/workflows/ci.yml`.

```
[] pnpm build                        # TypeScript compilation (always)
[] pnpm check                        # Format + type check + lint (always)
[] pnpm test                         # Full suite for high/blast changes
[] pnpm check:docs                   # Required when docs files changed
[] git diff --stat                   # Review staged scope
[] grep all callers                  # If changing exported signatures
[] Squash fix-on-fix commits         # Keep logical commits only

Conditional checks:
[] If `config/*` changed: run config-focused tests + read-back validation
[] If `routing/*` changed: verify session key parsing + cron + subagent routing
[] If `agents/pi-tools*` changed: run tool policy + tool execution paths
[] If `auto-reply/reply/get-reply.ts` changed: run reply pipeline checks across fallback paths
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "glucksberg",
  "slug": "pr-ship",
  "displayName": "pr-ship",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1772021393514,
    "commit": "https://github.com/openclaw/skills/commit/c40acad65a9a35796136da0fc82c182bfb3d5be0"
  },
  "history": [
    {
      "version": "1.0.9",
      "publishedAt": 1771756364947,
      "commit": "https://github.com/openclaw/skills/commit/0b6352b5654693af25d87b2d379dd20f8bfb2b75"
    },
    {
      "version": "2.0.3",
      "publishedAt": 1771653060962,
      "commit": "https://github.com/openclaw/skills/commit/8fe1388c7581248ed05ee6955c5f9700811368bb"
    },
    {
      "version": "2.0.1",
      "publishedAt": 1771651875661,
      "commit": "https://github.com/openclaw/skills/commit/598517874f9c4fdcf6b6845542290bed75d71999"
    }
  ]
}
```

### package.json

```json
{
  "name": "pr-ship",
  "version": "1.0.1",
  "description": "Pre-PR checklist and shipping workflow for OpenClaw",
  "main": "SKILL.md",
  "repository": {
    "type": "git",
    "url": "https://github.com/Glucksberg/pr-ship"
  },
  "keywords": ["openclaw", "pr", "checklist", "shipping"],
  "author": "Markus Glucksberg",
  "license": "MIT"
}
```

