# Mission Control - MISO

## Overview
**MISO** is a Telegram-native mission control for OpenClaw multi-agent workflows.
It standardizes visibility for parallel work so operators can track progress from the chat list.

## State model
`INIT` → `RUNNING` → `PARTIAL` → `AWAITING APPROVAL` → `COMPLETE` (+ `ERROR`)

State reactions:
- `🔥` : INIT / RUNNING / PARTIAL
- `👀` : AWAITING APPROVAL
- `🎉` : COMPLETE
- `❌` : ERROR

## Message format (required)
Use plain text, no code blocks.

- Left aligned
- Keep this frame:
  - `🤖 MISSION CONTROL`
  - `——————————————`
  - `🌸 powered by miyabi`

Template:

🤖 MISSION CONTROL
——————————————
📋 {mission}
⏱ {elapsed} ∣ 🧩 {done}/{total} agents ∣ {state}
- Issue: #{issue-number}
- Owner: SHUNSUKE AI
- Goal: {goal}

↳ {agent-a}: {status-a}
↳ {agent-b}: {status-b}
↳ {agent-c}: {status-c}

- Next: {next action}
——————————————
🌸 powered by miyabi

## Commands
Comment on Issue with:
- `/agent analyze`
- `/agent execute`
- `/agent review`
- `/agent status`
- `/task-start`
- `/task-plan`
- `/task-close`

## /task-start
/task-start
- Owner: SHUNSUKE AI
- Issue/Context: #<issue-number>
- Goal: <one-sentence objective>
- Scope: <files/areas>
- Completion Criteria: <what defines done>
- Risk: <none|low|medium|high>

## /task-plan
/task-plan
Execution plan:
- issue-analysis
- agent-execution (or agent-teams / ai-triad)
- git-workflow
- debugging-troubleshooting

## /task-close
/task-close
- Implemented: <summary>
- Validation: <tests/checks passed>
- Changes: <files changed>
- Risks / next steps: <follow-up>
- Notify: pushcut / telegram-buttons

## Reproducibility rules
1. Same header/footer for all missions.
2. Keep state and status updates deterministic.
3. Include `Issue`, `Goal`, `Status`, `Next action` every update.
4. For approvals, use explicit AWAITING state and user action.
5. On completion/error, close each mission with state summary and artifacts.

## [Additional Markdown]

### BACKLOG-PLAN.md

# MISOバックログ対応プラン

## Issue #6: Phase 3テンプレート修正 (P1-High)

### タスク
- [ ] Phase 2テンプレートにGIF統合注釈追加
- [ ] Phase 3テンプレートにGIF統合注釈追加
- [ ] 実装フローにGIF送信/編集の手順追加
- [ ] GIF送信の使用例追加

### 実装内容

**Phase 2: RUNNING** — `miso-running.gif` 使用
**Phase 3: PARTIAL** — アクティブエージェントのみGIF表示

---

## Issue #7: GIF送信実装

### タスク
- [ ] editMessageMediaでのGIF更新ロジック実装
- [ ] SKILL.mdにGIF送信使用例追加
- [ ] テストミッションで検証

### 仕様
- GIF: 21フレーム（0%-100% 5%刻み）
- サイズ: 400x40px
- 配色: オレンジ/黄色グラデーション
- Phase 2: RUNNINGでGIF表示
- Phase 3: PARTIALでアクティブエージェントのみGIF表示

---

## Issue #3-5: コンテンツ作成

### #3: note.com記事（MISO開発ストーリー）
- [ ] SEO最適化記事の作成
- [ ] メンバーシップCTA・著者署名
- [ ] ハッシュタグ（5-8個）

### #4: Xスレッド（開発タイムライン）
- [ ] 開発の進捗をスレッド形式で投稿
- [ ] アルゴリズム最適化

### #5: Remotion動画リッチ版
- [ ] MISOのデモ動画作成
- [ ] アニメーション・視覚効果

---

## Issue #1: バグ再確認

### タスク
- [ ] Phase 3: PARTIALテンプレート更新エラーの再現
- [ ] agent-failedの原因調査

---

## PR作成プラン

すべて完了後、一つのPRでまとめる：
- タイトル: `feat: MISO v1.6 - GIF統合 + マルチミッション対応`
- 変更点:
  - Phase 2/3 GIF表示対応
  - 実装フロー更新
  - コンテンツ作成（note記事、Xスレッド、Remotion動画）
  - バグ修正

### CHANGELOG.md

# Changelog

## v1.0.0 (2026-02-17)

### 🍜 Initial Release

**MISO — Mission Inline Skill Orchestration**
The world's first Telegram-native Agentic UI framework.

#### Features
- **4+1 Layer UX Model** — Pin → ackReaction → Reaction → Message → Buttons
- **6 Phase Lifecycle** — INIT → RUNNING → PARTIAL → AWAITING APPROVAL → COMPLETE → ERROR
- **WBS Master Ticket** — Goal-driven task management with strikethrough completion
- **Hybrid Pinning** — Master ticket (persistent) + individual missions (temporary)
- **Channel Integration** — Auto-post mission start/complete to @MIYABI_CHANNEL
- **Human-in-the-Loop** — Inline button approval gates for irreversible operations
- **Error Recovery UI** — Retry / Skip / Partial Complete / Abort buttons
- **Design System** — Telegram-safe visual language (no box-drawing, left-align only)
- **Bot API Helper** — `miso_telegram.py` for pin/unpin automation

#### Files
- `SKILL.md` — Main skill definition (6 phase templates)
- `DESIGN-SYSTEM.md` — Telegram-safe design system (4+1 layer)
- `README.md` — ClawHub-ready documentation
- `MISO.md` — Concept & philosophy
- `MASTER-TICKET.md` — State management spec
- `SPAWN-INTEGRATION.md` — OpenClaw spawn integration
- `CHANNEL-INTEGRATION.md` — Channel broadcast rules
- `examples/EXAMPLES.md` — 4 complete use cases
- `scripts/miso_telegram.py` — Pin/unpin helper

#### Roadmap
- v1.1: 🎙️ Narrated Mode (real-time commentary during missions)
- v1.2: miso-orchestrator (auto spawn + board updates)
- v1.3: miso-planner (task decomposition)

---

*Simple ingredients. Rich flavor.* 🍜
*By Shunsuke Hayashi + Miyabi 🌸*

### CHANNEL-INTEGRATION.md

# CHANNEL-INTEGRATION.md
# Channel Auto-Posting Specification

## Overview

Auto-post mission start/complete notifications to @MIYABI_CHANNEL (chatId: -1003700344593).

- **Independent from DM Mission Control**: Separate posting logic for channel
- **Noise reduction**: Only start and complete notifications

---

## 1. Posting Triggers

| Event | Post | Content |
|-------|------|---------|
| Mission start | ✅ | 🚀 Start notification |
| Mission complete | ✅ | ✅ Completion report (Key Insights only) |
| Error | ❌ | Do not post |
| In progress | ❌ | Do not post |

---

## 2. Post Templates (Final)

### Mission Start Notification

```
🚀 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗦𝗧𝗔𝗥𝗧𝗘𝗗
——————————————————
📋 {mission_description}
🧩 {agent_count} agents deployed
——————————————————
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ
```

### Mission Complete Report

```
✅ 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗠𝗣𝗟𝗘𝗧𝗘
——————————————————
📋 {mission_description}
⏱ {total_time} ∣ 🧩 {agent_count} agents

↳ 💡 𝗞𝗘𝗬 𝗜𝗡𝗦𝗜𝗚𝗛𝗧𝗦
——————————————————
1. {insight_1}
2. {insight_2}
3. {insight_3}
——————————————————
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ
```

**Variable Definitions:**

| Variable | Description | Example |
|----------|-------------|---------|
| `{mission_description}` | Brief mission description | "Weekly report generation" |
| `{agent_count}` | Number of deployed agents | "3" |
| `{total_time}` | Total elapsed time | "2m 34s" |
| `{insight_1..3}` | Key Insights (max 3) | "Achieved 20% cost reduction" |

---

## 3. Privacy Rules

| Item | Channel Output |
|------|----------------|
| 💰 Cost information | ❌ Never show |
| Agent names | ✅ OK to show |
| Error details | ❌ Never show |
| Approval gates | ❌ DM only |

---

## 4. Implementation

### Posting Function Calls

```typescript
// Start notification
await message({
  action: "send",
  channel: "telegram",
  target: "-1003700344593",
  message: formatMissionStart({
    description: mission.description,
    agentCount: agents.length,
  }),
});

// Completion report
await message({
  action: "send",
  channel: "telegram",
  target: "-1003700344593",
  message: formatMissionComplete({
    description: mission.description,
    agentCount: agents.length,
    totalTime: formatDuration(mission.endTime - mission.startTime),
    insights: extractKeyInsights(mission.result).slice(0, 3),
  }),
});
```

### Key Insights Extraction (Helper)

```typescript
function extractKeyInsights(result: MissionResult): string[] {
  // Extract important points from deliverables
  // - Major achievements
  // - Quantitative improvements/reductions
  // - Technical novelty
  // Limited to max 3 items
}
```

---

## 5. Implementation Checklist

- [ ] Add channel post to mission start hook
- [ ] Add channel post to mission complete hook
- [ ] Implement Key Insights extraction function
- [ ] Apply privacy rules (no cost display)
- [ ] Error handling (notify DM if channel post fails)
- [ ] Test: Verify actual post to @MIYABI_CHANNEL

---

## 6. Appendix: Target Channel Info

- **Channel name:** @MIYABI_CHANNEL
- **chatId:** -1003700344593
- **Purpose:** Team-facing notification channel
- **Policy:** Noise reduction priority

### DESIGN-SYSTEM.md

# MISO Design System — Telegram Safe

## Principles
1. **Left-aligned** only. No space alignment.
2. **Emojis** carry structure. No box-drawing characters.
3. **`——————————————`** as separator (14 em-dashes).
4. **`↳`** for hierarchy.
5. **Unicode bold** for section names and agent names.
6. **Small caps** for footer.
7. **Reactions** for at-a-glance phase identification.

## Why These Rules?

Telegram renders messages differently across iOS, Android, macOS, and Web. Monospace is inconsistent, spaces collapse, and box-drawing characters break on mobile. MISO's design system avoids all known rendering pitfalls.

## 4+1 Layer UX Model

MISO uses a layered information architecture. Each layer has a different read speed and information density.

```
Layer 0  📌 Pin        → "Something is happening" (instant, chat open)
Layer 0.5 👀 ackReaction → "Message received" (instant, on receive)
Layer 1  🔥🎉❌ Reaction → "What state is it in" (instant, chat list)
Layer 2  Message body   → "Details and progress" (seconds, read)
Layer 3  Inline buttons → "Take action" (tap to interact)
```

### Layer 0: Pin (Existence)
- Pin = "A mission exists and is active"
- Unpin = "Mission is complete or aborted"
- Master ticket = permanent pin (mission dashboard)
- Individual missions = temporary pin (unpin on complete)

### Layer 0.5: ackReaction (Receipt)
- 👀 on every received message = "I got your message"
- Auto-removed after reply
- Fastest possible feedback loop
- Config: `messages.ackReaction: "👀"`, `messages.ackReactionScope: "all"`

### Layer 1: Reaction (State)
- 🔥 = Running/Active
- 👀 = Awaiting approval
- 🎉 = Complete
- ❌ = Error
- Visible from chat list without opening the message

### Layer 2: Message Body (Detail)
- Progress bars, agent status, thinking output
- Updated via message edit (single message, no spam)
- Contains cost, time, agent count

### Layer 3: Inline Buttons (Action)
- Approval gate: ✅ Approve / 👁 Preview / ✏️ Revise / ❌ Abort
- Error recovery: 🔄 Retry / ⏭ Skip / 📄 Partial complete / ❌ Abort

## Visual Elements

### Progress Bar
16 fixed segments using block characters:
```
░░░░░░░░░░░░░░░░  0%
▓▓▓▓░░░░░░░░░░░░  25%
▓▓▓▓▓▓▓▓░░░░░░░░  50%
▓▓▓▓▓▓▓▓▓▓▓▓░░░░  75%
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  100%
```
Formula: `filled = round(percent / 100 * 16)`

### Separator
```
——————————————
```
14 em-dashes (U+2014). Not hyphens. Not en-dashes.

### Hierarchy
```
↳ Subordinate item
```
Use `↳` (U+21B3) for indentation. Never use spaces or tabs.

### Section Headers
Use Unicode Mathematical Bold (U+1D5D4 range):
```
𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗢𝗟
𝗔𝗚𝗘𝗡𝗧𝗦
𝗗𝗘𝗟𝗜𝗩𝗘𝗥𝗔𝗕𝗟𝗘𝗦
𝗞𝗘𝗬 𝗜𝗡𝗦𝗜𝗚𝗛𝗧𝗦
```

### Footer
Small caps for branding:
```
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ
```

### Status Icons

| State | Icon | Label |
|-------|------|-------|
| Initializing | ⏳ | INIT |
| Running | 🔥 | RUNNING |
| Writing | ✏️ | WRITING |
| Waiting | ⏸️ | WAITING |
| Done | ✅ | DONE |
| Error | ❌ | ERROR |
| Retry | 🔄 | RETRY |
| Awaiting Approval | ⏸️ | AWAITING APPROVAL |

### Strikethrough for Completion
Use Telegram `~text~` for completed tasks in WBS-style tickets:
```
~✅ Task 1 — Complete~
👉 🔥 Task 2 — IN PROGRESS
⬜ Task 3 — Not started
```

## Channel Integration

### Privacy Rules
Channel posts must NOT contain:
- 💰 Cost information
- ❌ Error details
- ⏸️ Approval gates
- 🧠 Agent thinking output

Channel receives only:
- 🚀 Mission started (description + agent count)
- ✅ Mission complete (description + key insights)

### Master Ticket (WBS Style)

Goal-driven structure with milestone tracking:

```
🎯 𝗚𝗢𝗔𝗟: {project goal}
——————————————

📌 𝗠𝗶𝗹𝗲𝘀𝘁𝗼𝗻𝗲 𝟭: {name}
~✅ T1: {task}~
~✅ T2: {task}~

📌 𝗠𝗶𝗹𝗲𝘀𝘁𝗼𝗻𝗲 𝟮: {name}
👉 🔥 T3: {task} — IN PROGRESS
⬜ T4: {task}

——————————————
Updated: {timestamp}
Next: {next milestone}
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ
```

## Forbidden Patterns

### ❌ Box-drawing characters
```
┏━━━━━━━━━━━━━━━━━━━━┓
┃  Breaks on mobile    ┃
┗━━━━━━━━━━━━━━━━━━━━┛
```

### ❌ Space alignment
```
Agent 1    ████░░░░  50%
Agent 2    ██░░░░░░  25%
```
Spaces render differently across clients.

### ❌ DAG ASCII art
```
    T1 ──┐
    T2 ──┼──→ T5 ──→ T6
    T3 ──┤
    T4 ──┘
```
Collapses on mobile. Use inline text instead: `T1-4 (parallel) → T5 → T6`

### ❌ Markdown tables
Tables don't render in Telegram. Use vertical lists instead.

## Tested Platforms
- ✅ Telegram iOS
- ✅ Telegram Android
- ✅ Telegram macOS
- ✅ Telegram Web
- ✅ Telegram Desktop (Windows/Linux)

### GIF-TEST-RESULTS.md

# MISO GIF Integration Test Results

## Test Date
2026-02-18

## Test Components

### 1. Scripts Verification
- ✅ `scripts/miso_telegram.py` — Implemented and functional
- ✅ `send_animation()` function — Sends GIF with caption
- ✅ `edit_message_media()` function — Updates existing message GIF

### 2. GIF Assets
- ✅ `miso-init.gif` — Available in assets/
- ✅ `miso-running.gif` — Available in assets/
- ✅ `miso-partial.gif` — Available in assets/
- ✅ `miso-approval.gif` — Available in assets/
- ✅ `miso-complete.gif` — Available in assets/
- ✅ `miso-error.gif` — Available in assets/

### 3. Documentation Updates (Issue #6)
- ✅ Phase 2: RUNNING — GIF integration annotation added
- ✅ Phase 3: PARTIAL — GIF integration annotation added
- ✅ GIF Integration section — New section with:
  - Available GIFs table
  - Agent-specific GIFs documentation
  - Implementation steps with code examples
  - GIF usage rules per phase
  - Caption update method

### 4. Implementation Flow Updates
- ✅ Phase 2: GIF send + edit steps added
- ✅ Phase 3: GIF update steps added
- ✅ Master Ticket: Numbered emojis (1️⃣2️⃣3️⃣) added

## Test Script

`test-gif-integration.sh` created for manual testing:
- Sends init animation
- Prompts for message ID
- Edits to running animation
- Verifies GIF transitions

## Recommendations

### Manual Testing Required
Before closing Issue #7, verify:
1. Phase 1 → Phase 2 transition with `miso-init.gif` → `miso-running.gif`
2. Phase 2 → Phase 3 transition with `miso-running.gif` → `miso-partial.gif`
3. Caption updates preserve message ID and inline buttons (when applicable)

### Next Steps
1. Run `test-gif-integration.sh` to verify Telegram integration
2. Test with actual MISO mission spawn
3. Close Issue #7 after successful verification

### MASTER-TICKET.md

# Master Ticket Auto-Management — Logic Design

## State Management

### Storage Location
```
~/.openclaw/workspace/skills/mission-control/.miso-state.json
```

### Data Structure
```json
{
  "masterTicketId": "string",
  "chatId": "string",
  "missions": [
    {
      "id": "string",
      "messageId": "string",
      "status": "pending|running|complete|error",
      "title": "string",
      "agentCount": number,
      "startedAt": "ISO8601",
      "completedAt": "ISO8601|null"
    }
  ]
}
```

## Auto-Update Triggers

| Event | Action |
|-------|--------|
| Mission start | Add new row (`⏳ #{id} {title} (pending)`) |
| Mission running | Update status (`🔥 #{id} {title} (running)`) |
| Mission complete | Update status (`✅ #{id} {title} (complete)`) |
| Mission error | Update status (`❌ #{id} {title} (error)`) |
| All missions complete | Show summary + unpin |

## Templates

### Master Ticket (Active)
```
📋 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗢𝗟
——————————————
⏳ #1 Title (pending)
🔥 #2 Title (running)
✅ #3 Title (complete)
——————————————
Updated: 2026-02-17 08:57:00 JST
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ
```

### Master Ticket (All Complete)
```
📋 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗠𝗣𝗟𝗘𝗧𝗘 ✅
——————————————
✅ #1 Title (complete)
✅ #2 Title (complete)
✅ #3 Title (complete)
——————————————
All missions complete: 3/3
Updated: 2026-02-17 08:57:00 JST
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ
```

## Initial Creation Flow

1. If `.miso-state.json` doesn't exist → create new
2. If `.miso-state.json` has no `masterTicketId` → post new message
3. Pin the new message on creation
4. Save `masterTicketId` and `chatId` to `.miso-state.json`

## Daily Archive Rules

### Trigger Conditions
- Time: After 23:59
- All mission statuses are `complete` or `error`

### Actions
1. Unpin master ticket
2. Reset `.miso-state.json` to empty state (`{}`)

## API Operations

### Message Edit
```javascript
// Use message.edit() to update master ticket
// messageId = masterTicketId
```

### Pin Operations
```javascript
// Pin
message.pin({ disable_notification: true })

// Unpin
message.unpin()
```

### MISO.md

# MISO — Mission Inline Skill Orchestration

> Simple ingredients. Rich flavor. 🍜

## What is MISO?

The first agentic UI framework that lives inside your messaging app.

No React. No deploy. No code. Just a SKILL.md file.

## Origin

Created by Shunsuke Hayashi (@ShunsukeHayashi) and Miyabi 🌸
Date: 2026-02-17
Location: Tokyo, Japan

## Core Concept

MISO transforms any messaging app into a multi-agent mission control using only native messaging features:

- **message edit** → Real-time dashboard updates
- **inline buttons** → Human in the Loop approval
- **reactions** → Lightweight feedback
- **emoji + Unicode** → Rich visual language

Zero external dependencies. Zero deployment. Zero coding.

## Why "MISO"?

味噌 (miso) = Simple ingredients (soybeans + koji) → Rich, deep flavor

MISO = Simple ingredients (SKILL.md + message edit) → Full Agentic UI

A Japanese-born concept for the global AI era.

## The Problem MISO Solves

Every AI interface today is a black box:

```
User: "Do this"
AI: ............
AI: "Done"
User: "That's not what I wanted"
```

MISO makes AI transparent:

```
User: "Do this"

🔥 researcher — RUNNING
🧠 "Analyzing competitor pricing..."
▓▓▓▓▓▓▓▓░░░░░░░░ 50%

✏️ writer — WRITING
🧠 "Leading with price advantage"
📝 560 / 3,000 words

[✅ Approve] [✏️ Revise] [❌ Cancel]
```

## UI Paradigm Shift

```
CLI        → "Type command, see result"
GUI        → "Click button, see result"
Chat UI    → "Talk to AI, see result"
MISO       → "Delegate to agents, see process, intervene"
```

## 4+1 Layer UX Model

MISO uses a 4+1 layer visual hierarchy for instant status recognition:

| Layer | Element | Info Density | Speed |
|-------|---------|--------------|-------|
| Layer 0 | 📌 Pin | Minimal (presence only) | Instant upon opening chat |
| Layer 0.5 | 👀 ackReaction | Minimal (receipt confirmation) | Instant upon message receipt |
| Layer 1 | Reactions | Minimal (state only) | Instant in chat list |
| Layer 2 | Message body | Medium (progress, agents) | Seconds after opening |
| Layer 3 | Inline buttons | Action | Approval/intervention |

## Comparison

| | ChatGPT | Claude | Gemini | MISO |
|--|---------|--------|--------|------|
| Agent thinking visible | ❌ | △ | ❌ | ✅ |
| Multi-agent | ❌ | ❌ | ❌ | ✅ |
| Mid-process intervention | ❌ | ❌ | ❌ | ✅ |
| Partial completion handling | ❌ | ❌ | ❌ | ✅ |
| Progress tracking | ❌ | ❌ | ❌ | ✅ |
| Approval gates | ❌ | ❌ | ❌ | ✅ |
| Cost tracking | ❌ | ❌ | ❌ | ✅ |
| Dedicated app required | Yes | Yes | Yes | No |
| Code required | N/A | N/A | N/A | Zero |

## Design System

See `DESIGN-SYSTEM.md` for Telegram-safe visual language.

## Phases

1. **INIT** — Agents spawning, task decomposition visible
2. **RUNNING** — Real-time progress, agent thinking, interim results
3. **PARTIAL** — Some agents complete, others still running
4. **AWAITING APPROVAL** — Human in the Loop gate with inline buttons
5. **COMPLETE** — Results summary, key findings, cost report
6. **ERROR** — Error handling, retry UI

## Tech Stack

- OpenClaw (any version)
- Any messaging app with message edit + inline buttons
- SKILL.md (this file)
- That's it.

## License

Open source. Free forever.

---

*Simple ingredients. Rich flavor.* 🍜
*Born in Tokyo. Built for the world.* 🌸

### README.md

# MISO — Mission Inline Skill Orchestration

## What is MISO?
MISO is a **Mission Control** style visibility system for OpenClaw.
It tracks autonomous and multi-agent work in Telegram with one unified progress format.

### Use when
- Multiple agents run in parallel
- You need approval gates (`AWAITING APPROVAL`)
- You want mission state visible from chat list with emoji reactions

### Core states
- `INIT` → `RUNNING` → `PARTIAL` → `AWAITING APPROVAL` → `COMPLETE` (`ERROR` if needed)
- Reactions: `🔥`, `👀`, `🎉`, `❌`

### Message format (Android-safe)
Plain text format:

🤖 MISSION CONTROL
——————————————
📋 {mission}
⏱ {elapsed} ∣ 🧩 {done}/{total} agents ∣ {state}
- Issue: #{issue-number}
- Owner: SHUNSUKE AI
- Goal: {goal}
- Next: {next action}
🌸 powered by miyabi

### Slash command flow
- `/task-start`
- `/task-plan`
- `/task-close`
- `/agent analyze`
- `/agent execute`
- `/agent review`
- `/agent status`

### Why this is stable
- Same format across all missions
- Easy to copy/paste from mobile
- Low friction visibility from chat list without opening full context

## Slash Commands

See `SLASH-COMMANDS.md` for concise command usage.

### Telegram bot custom slash commands
Register these Telegram menu commands via bot API:
- `/miso_start`
- `/miso_plan`
- `/miso_close`
- `/miso_status`
- `/miso_task_start`
- `/miso_task_plan`
- `/miso_task_close`

To apply now:

```powershell
pwsh .\scripts\set-telegram-commands.ps1 -BotToken "<YOUR_TELEGRAM_BOT_TOKEN>"
```

### Quick reference (one-screen)

**Instant operation table**

- `/miso_start` or `/miso_task_start` → initialize mission format (owner/issue/goal)
- `/miso_plan` or `/miso_task_plan` → output execution breakdown (analysis/plan/execute/verify)
- `/miso_close` or `/miso_task_close` → complete summary format (result/risk/notify)
- `/miso_status` → quick status/approval check
- `/agent analyze` → mission context and impact classification
- `/agent execute` → start multi-agent run mode
- `/agent review` → review/quality check pass template
- `/agent status` → run-state readback and next action

This format is optimized for mobile and copy-paste operations.

### SLASH-COMMANDS.md

# MISO Slash Commands

Issue-comment commands:

- `/agent analyze`
- `/agent execute`
- `/agent review`
- `/agent status`
- `/task-start`
- `/task-plan`
- `/task-close`

All status messages are plain text for mobile-friendly readability.

## Telegram menu commands (quick entry)

| Menu command | Effect |
|---|---|
| `/miso_start` | Start mission output header (issue/goal/risk) |
| `/miso_plan` | Expand standard execution plan block |
| `/miso_close` | Expand standard closeout block |
| `/miso_status` | Show mission status check template |
| `/miso_task_start` | Alias to `/task-start` |
| `/miso_task_plan` | Alias to `/task-plan` |
| `/miso_task_close` | Alias to `/task-close` |

## One-line examples

```text
/task-start
- Owner: SHUNSUKE AI
- Issue/Context: #123
- Goal: Telegram mission visibility in one format
- Scope: skills/miso and workflow handoff
- Completion Criteria: every state visible and consistent
- Risk: low

/task-plan
- issue-analysis
- agent-execution
- git-workflow
- debugging-troubleshooting

/task-close
- Implemented: standardized MISO command mapping
- Validation: command list and status templates confirmed
- Changes: README / SLASH-COMMANDS / registration scripts
- Risks / next steps: bot command test on target chat
- Notify: pushcut / telegram-buttons
```

### SPAWN-INTEGRATION.md

# SPAWN-INTEGRATION.md

## Overview

Automatically update the Mission Control board when sub-agents launched via OpenClaw's `sessions_spawn` complete or fail.

---

## 1. Mission Start Flow

### 1.1 Prerequisites
- Task decomposition complete
- Agent list determined
- Irreversible operation check done

### 1.2 Execution Steps

```python
# 1. Send Phase 1 INIT message
init_msg = await message_send(
    channel=MISSION_CONTROL_CHANNEL,
    message=mission_board_template(
        mission_name="...",
        agents=[...],
        phase=1,
        irreversible=False
    )
)
message_id = init_msg.messageId

# 2. Pin message
await miso_telegram_pin(message_id)

# 3. React with 🔥
await message_react(channel=MISSION_CONTROL_CHANNEL, messageId=message_id, emoji="🔥")

# 4. Spawn each agent
agent_states = {}
for agent_name, agent_task in agents.items():
    result = await sessions_spawn(
        prompt=agent_task,
        label=agent_name,  # Used to identify completion notifications
        ...
    )
    agent_states[agent_name] = {
        "status": "INIT",
        "subagent_session": result.session,
        "messageId": message_id,
        "findings": None
    }

# 5. Transition all agents to RUNNING
for agent_name in agent_states:
    agent_states[agent_name]["status"] = "RUNNING"

# 6. Update mission board (Phase 2)
await message_edit(
    channel=MISSION_CONTROL_CHANNEL,
    messageId=message_id,
    message=update_board(
        phase=2,
        agent_states=agent_states,
        progress=0
    )
)
```

---

## 2. Agent Completion Flow

### 2.1 Completion Notification Detection

```
"A subagent task X just completed/failed"
```

Detect this pattern via log or event stream.

```python
# Regex extraction
pattern = r'A subagent task (.*?) just (completed|failed)'
match = re.search(pattern, notification)

agent_name = match.group(1)
status = "DONE" if match.group(2) == "completed" else "ERROR"
```

### 2.2 State Update

```python
# Update the relevant agent's state
agent_states[agent_name]["status"] = status

# Summarize findings on completion
if status == "DONE":
    findings = await summarize_findings(agent_name)
    agent_states[agent_name]["findings"] = findings
```

### 2.3 Mission Board Update

```python
# Phase determination & transition
done_count = sum(1 for s in agent_states.values() if s["status"] == "DONE")
error_count = sum(1 for s in agent_states.values() if s["status"] == "ERROR")
total = len(agent_states)

if error_count > 0:
    phase = "ERROR"
elif done_count == total:
    if has_irreversible_operations:
        phase = 4  # Awaiting approval
    else:
        phase = 5  # Complete
else:
    phase = 3  # Partial

# Calculate progress
progress = int(done_count / total * 100)

# Update board
await message_edit(
    channel=MISSION_CONTROL_CHANNEL,
    messageId=message_id,
    message=update_board(
        phase=phase,
        agent_states=agent_states,
        progress=progress
    )
)
```

### 2.4 All Agents Complete

#### Phase 4 (Approval gate)
```python
await message_react(channel=MISSION_CONTROL_CHANNEL, messageId=message_id, emoji="👀")
# Include approval buttons
```

#### Phase 5 (Complete)
```python
await message_react(channel=MISSION_CONTROL_CHANNEL, messageId=message_id, emoji="🎉")
await miso_telegram_unpin(message_id)
```

---

## 3. Error Flow

```python
# Phase ERROR
agent_states[agent_name]["status"] = "ERROR"

await message_edit(
    channel=MISSION_CONTROL_CHANNEL,
    messageId=message_id,
    message=update_board(
        phase="ERROR",
        agent_states=agent_states,
        error_message=f"Error in {agent_name}",
        retry_button=True
    )
)

await message_react(channel=MISSION_CONTROL_CHANNEL, messageId=message_id, emoji="❌")
```

---

## 4. Status Determination Logic

### 4.1 Agent State Transitions

```
INIT → RUNNING → DONE
            ↘ ERROR
```

### 4.2 Progress Bar Calculation

```python
progress = (done_count / total_agents) * 100

# Display: ████████░░░░░░░░ 40%
```

### 4.3 Phase Determination Rules

| Condition | Phase | Description |
|-----------|-------|-------------|
| Initializing | 1 | Right after INIT message sent |
| Running | 2 | All agents RUNNING |
| Partial | 3 | 1+ DONE, some still running |
| Awaiting approval | 4 | All DONE + irreversible ops pending |
| Complete | 5 | All DONE + no irreversible ops |
| Error | ERROR | Any agent in ERROR state |

---

## 5. Data Structures

### 5.1 agent_states

```python
{
    "agent_name": {
        "status": "INIT | RUNNING | DONE | ERROR",
        "subagent_session": "session-id",
        "messageId": "telegram-message-id",
        "findings": "Summarized result"
    },
    ...
}
```

---

## 6. Implementation Notes

1. **messageId management**: Retain the INIT message ID and use it for all updates
2. **Label importance**: Use spawn label to identify agents in completion notifications
3. **Parallelism**: Design must not depend on agent completion order
4. **Irreversible operation check**: Determine at mission start, affects Phase 4/5 routing
5. **Error handling**: Single agent error should not halt the entire mission

### articles/miso-development-story.md

# MISO開発ストーリー：ダッシュボード疲れをなくす

## なぜMISOを作ったのか

AIエージェントが同時に複数走るとき、「どれがどれかわからない」問題に直面したことはないだろうか？

私もそうだった。3つのサブエージェントが走っていて、ステータスを確認するためにチャットを開いたり閉じたり。地味にストレスだった。

そこで生まれたのが**MISO（Mission Inline Skill Orchestration）**。

## ダッシュボード疲れという問題

現代の開発現場では、Slack、Jira、GitHub、Trello…ツールは山積みだ。でも「進捗を見る」という一つの目的のために、いちいちダッシュボードを開くのは正直うんざり。

特にAIエージェントのマルチタスク実行では、リアルタイムのステータス更新が命だ。チャットを開かずに、チャットリストから一発でわかる状態にしたかった。

## 解決策：Telegramネイティブの4+1 Layer UX

そこで思いついたのが、Telegramの**リアクション機能**を活用したUIデザインだ。

### Layer 0: 📌 Pin（存在）
ミッション中だけチャット上部にピン留め。チャットを開いた瞬間に「今何が走ってるか」がわかる。

### Layer 0.5: 👀 ackReaction（受信）
メッセージを受け取った瞬間に👀リアクション。「受け取ったぞ」の最速フィードバック。返信後に自動削除。

### Layer 1: 🔥🎉❌ Reaction（状態）
チャットリストから開かずにステータスを識別。
- 🔥 実行中
- 👀 承認待ち
- 🎉 完了
- ❌ エラー

これが一番効く。開く必要がない。

### Layer 2: Message Body（詳細）
必要なときだけ開いて読む。プログレスバー、エージェントの思考（🧠）、コストなどを表示。

### Layer 3: Inline Buttons（アクション）
承認待ちのときにボタンで操作。「承認」「プレビュー」「修正」「中止」がワンタップ。

## OpenClawスキルとしての実装

MISOはOpenClawのスキルとして実装されている。Pythonコードはいらない。`SKILL.md`にパターンを書くだけで、エージェントが自動的に従ってくれる。

### テンプレート駆動
各フェーズ（INIT → RUNNING → PARTIAL → AWAITING APPROVAL → COMPLETE）で定型メッセージを送信・編集。

### リアクション自動化
フェーズ遷移時に自動で🔥→👀→🎉のリアクション切り替え。

### Pinの自動管理
開始時にピン、完了時にアンピン。手動いらず。

### GIF統合（v1.6）
Phase 2/3でアニメーションGIFを使って、より直感的なプログレス表示を実現。

## 実際の使用例

例：コンペティティブ分析ミッション

```
🤖 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗢𝗟
——————————————
📋 PPAL競合分析
⏱ 2m 30s ∣ 💰 $0.15

↳ 🧩 AGENTS (2/5 complete)
——————————————

✅ リサーチャー ∣ 市場調査
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ 100%
🧠 3社のデータ収集完了

🔥 ライター ∣ レポート作成
▓▓▓▓▓▓▓░░░░░░░░ 50%
🧠 構成案作成中

——————————————
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ
```

チャットリストから🔥が見えるだけで「あ、動いてる」とわかる。

## これからできること

### マルチミッション対応
複数ミッションが同時に走っても、Master Ticketで一覧表示。
```
📌 𝗠𝗜𝗦𝗢 𝗗𝗔𝗦𝗛𝗕𝗢𝗔𝗥𝗗
——————————————
1️⃣ 🔥 PPAL分析 (3/5)
2️⃣ 👀 note記事 — 承認待ち
3️⃣ ✅ KAEDE調査 — 完了済み
——————————————
今日: 3ミッション ∣ 💰 $0.45
```

### チャネル自動投稿
ミッション開始・完了時に自動で@MIYABI_CHANNELに通知。チーム全員が進捗を把握。

## まとめ

MISOは「ダッシュボードを開く」という作業を「チャットリストを見る」という作業に置き換えた。

開く手間を省く。それが生産性だ。

---

**🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ**

---

### 関連リンク
- [MISO GitHub](https://github.com/ShunsukeHayashi/miso)
- [OpenClaw Docs](https://docs.openclaw.ai)
- [Ambitious AI](https://hayashi-shunsuke.com/)

### サポート
この記事が気に入ったら：
- [メンバーシップ登録](https://note.com/ambitiousai/membership)
- [Xでフォロー](https://x.com/The_AGI_WAY)
- [GitHubでスター](https://github.com/ShunsukeHayashi/miso/stargazers)

---

\#MISO #OpenClaw #AI #Telegram #開発

### articles/remotion-video-spec.md

# Remotion動画プロジェクト：MISOプログレス可視化

## 概要
MISOの進捗バーをRemotionでアニメーション動画として実装

## コンポーネント設計

### 1. MissionCard
メインカードコンポーネント
```
interface MissionCardProps {
  phase: 'init' | 'running' | 'partial' | 'approval' | 'complete' | 'error';
  missionDescription: string;
  agents: Agent[];
  elapsedTime: string;
  cost: string;
}
```

### 2. ProgressBar
16セグメントの進捗バー
```
interface ProgressBarProps {
  progress: number; // 0-100
  agentName?: string; // エージェント名（エージェント固有の場合）
}
```

### 3. AgentRow
エージェントごとの進捗行
```
interface AgentRowProps {
  agent: {
    name: string;
    task: string;
    status: 'init' | 'running' | 'complete' | 'error';
    progress: number;
    thinking?: string;
    resultSummary?: string;
  };
}
```

### 4. ReactionBadge
リアクションバッジ（🔥👀🎉❌）
```
interface ReactionBadgeProps {
  emoji: string;
  animated: boolean;
}
```

## アニメーション仕様

### Phase Transitions
```typescript
const phaseTransition = {
  init: {
    duration: 60,
    easing: easings.outQuart,
  },
  running: {
    duration: 30,
    easing: easings.inOutCubic,
    loop: true,
  },
  partial: {
    duration: 45,
    easing: easings.inOutQuad,
  },
  approval: {
    duration: 30,
    easing: easings.outBack,
  },
  complete: {
    duration: 60,
    easing: easings.elastic(1, 0.5),
  },
  error: {
    duration: 30,
    easing: easings.outBounce,
  },
};
```

### ProgressBar Animation
21フレーム（0%-100% 5%刻み）
```typescript
<Sequence from={0} duration={21 * 30}>
  {[...Array(21).keys()].map((frame) => (
    <AbsoluteFrame
      key={`frame-${frame}`}
      frame={frame}
      style={{ opacity: 1 - Math.abs(currentFrame - frame) / 5 }}
    >
      <ProgressBar progress={frame * 5} />
    </AbsoluteFrame>
  ))}
</Sequence>
```

### Reaction Animation
リアクション切り替え時のアニメーション
```typescript
const reactionVariants = {
  fire: {
    scale: [0, 1.2, 1],
    rotate: [-15, 15, -15, 15, 0],
    opacity: [0, 1],
    transition: { duration: 0.5 },
  },
  eyes: {
    scale: [0, 1.1, 1],
    x: [-20, 20, -20, 20, 0],
    opacity: [0, 1],
    transition: { duration: 0.6 },
  },
  party: {
    scale: [0, 1.3, 1],
    rotate: [0, 360, 720, 0],
    opacity: [0, 1],
    transition: { duration: 0.8 },
  },
  error: {
    scale: [0, 1.2, 1],
    x: [-10, 10, -10, 10, 0],
    opacity: [0, 1],
    transition: { duration: 0.4 },
  },
};
```

## スタイリング

### カラーパレット
```typescript
const colors = {
  dark: {
    background: '#0a0a0a',
    card: '#1a1a1a',
    text: '#ffffff',
    accent: '#ff6b35', // オレンジ
    success: '#22c55e',
    warning: '#eab308',
    danger: '#ef4444',
  },
  light: {
    background: '#ffffff',
    card: '#f5f5f5',
    text: '#0a0a0a',
    accent: '#ff6b35',
    success: '#22c55e',
    warning: '#eab308',
    danger: '#ef4444',
  },
};
```

### Unicode Bold Font
```typescript
const unicodeBold = {
  fontFamily: 'Noto Sans JP',
  fontWeight: 700,
  // Mathematical Bold Sans-Serif characters
  // 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗼𝗟
};
```

## レンダリング設定

### 出力フォーマット
```json
{
  "formats": {
    "mp4": {
      "codec": "h264",
      "bitrate": "2000k",
      "audio": false,
    },
    "webm": {
      "codec": "vp9",
      "bitrate": "1800k",
      "audio": false,
    },
  },
  "resolutions": {
    "1920x1080": "YouTube",
    "1080x1920": "YouTube Shorts / TikTok",
    "1080x1080": "Instagram",
  },
}
```

### アスペクト比
- 16:9（YouTube・Instagram Reels）
- 9:16（YouTube Shorts・TikTok）
- 1:1（Instagram）

## BGM選定

候補：
1. **Lo-Fi Tech** — コーディング・開発に適した落ち着いたBGM
2. **Electronic Ambient** — スタイリッシュでモダンな雰囲気
3. **Minimal Clicks** — クリック音のみ（シンプル派向け）

## シナリオ

### シーン1: INIT
```
[0-2s] MissionCard fade in
[2-4s] AgentRow init status animation (×3)
[4-6s] 🔥 reaction badge pop in
```

### シーン2: RUNNING
```
[0-10s] ProgressBar 0% → 100% loop
[0-10s] AgentRow progress update
[0-10s] 🧠 thinking text update
```

### シーン3: PARTIAL
```
[0-3s] Agent 1 complete → ✅
[3-6s] Agent 2 complete → ✅
[6-10s] Agent 3 still running with progress
```

### シーン4: COMPLETE
```
[0-2s] 🎉 reaction badge explosion
[2-4s] All agents → ✅
[4-6s] Mission summary fade in
[6-8s] GitHub link CTA
```

## 次のステップ

- [x] コンポーネント設計
- [ ] Remotionプロジェクト初期化
- [ ] アニメーション実装
- [ ] レンダリングテスト
- [ ] YouTubeアップロード
- [ ] X/TikTok投稿

### articles/x-thread-miso-timeline.md

【1/8】
ダッシュボード見るの疲れた🤯

毎回Slack開いてJira見てGitHub確認…「進捗見る」ってだけで3つのタブ要るの、正直うんざり

→ そこで思いついたのが「チャットリストだけで完結する」UX

#MISO #AI #OpenClaw #開発

***

【2/8】
プロトタイピングの夜だった🌙

とりあえずTelegramで試してみた。「リアクションで状態識別」「Pinで固定」「ボタンで操作」

結果：思いの外れ…じゃなくて、チャットリストから🔥が見えるだけで「動いてる」とわかる。開く必要ない。これだ。

→ 4+1 Layer UXモデルの骨格ができた

#MISO #AI #OpenClaw #プロトタイプ

***

【3/8】
4+1 Layer UXモデルを命名した📐

Layer 0: 📌 Pin（存在）
Layer 1: 🔥🎉❌ Reaction（状態）
Layer 2: Message Body（詳細）
Layer 3: Buttons（アクション）

+ Layer 0.5: 👀 ackReaction（受信確認）

→ これで「開く手間を省く」が実装できた

#MISO #AI #OpenClaw #UXデザイン

***

【4/8】
OpenClowスキルとして実装🛠️

Pythonコードいらない。SKILL.mdにテンプレート書くだけで、エージェントが自動的に従う

Phase 1: INIT → Phase 2: RUNNING → Phase 3: PARTIAL → Phase 4: APPROVAL → Phase 5: COMPLETE

各フェーズで定型メッセージを送信・編集

→ コードレスでサイクルタイム短縮

#MISO #OpenClaw #スキル実装

***

【5/8】
GitHub公開した🚀

https://github.com/ShunsukeHayashi/miso

初日の反応：
- ⭐ 3スター
- 👁 100ビュー
- 💬 1ディスカッション

「ダッシュボード疲れ」っていうと、刺さる人が多いらしい

→ みんな同じ悩みだったんだと実感

#MISO #GitHub #OSS

***

【6/8】
デモGIFを作った🎬

Phase 2のRUNNING状態をアニメーションで可視化
21フレーム（0%-100% 5%刻み）× 400x40px

→ 見た瞬間に「プログレスバー動いてる」とわかる

#MISO #GIF #アニメーション

***

【7/8】
コミュニティ反応👀

- 「Telegramネイティブの機能を活用してるのが良い」
- 「マルチミッション対応期待してる」
- 「note記事待ってる」

→ 次はマルチミッション対応（Master Ticket）

#MISO #コミュニティ #フィードバック

***

【8/8】
MISOの試してみて👇

GitHub: https://github.com/ShunsukeHayashi/miso
記事: note.comで近日公開

スター⭐して試してみてね

→ ダッシュボード開く手間が、明日からなくなる

#MISO #OpenClaw #試してみて

***

🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ

---

関連:
#MISO #AI #OpenClaw #開発 #プログラミング

### examples/EXAMPLES.md

🤖 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗢𝗟
↳ 🧩 𝗘𝗫𝗔𝗠𝗣𝗟𝗘 𝟭 𝗖𝗢𝗗𝗘 𝗥𝗘𝗩𝗜𝗪 𝗠𝗜𝗦𝗦𝗜𝗢𝗡
📋 3 agents (linter, reviewer, security-checker)
📋 Phases: INIT → RUNNING → COMPLETE (no approval gate)
——————————————
⏳ INIT
▓░░░░░░░░░░░░░░░░ 0%
🧠 Initializing mission and collecting target changes
↳ 🎯 𝗠𝗶𝘀𝘀𝗶𝗼𝗻
PR#42 add-user-authentication

🔥 RUNNING
▓████▓░░░░░░░░░░░░ 25%
🧠 3 agents running in parallel

🔥 linter ∣ ESLint/Prettier/TypeScript check
▓████▓░░░░░░░░░░░░ 25%
🧠 No violations detected, extracting improvement suggestions

🔥 reviewer ∣ Readability & design review
▓████████░░░░░░░░ 50%
🧠 Evaluating design validity of changed code

🔥 security-checker ∣ Vulnerability & secret audit
▓██████░░░░░░░░░░░ 31%
🧠 Focused audit on dependencies, auth logic, env config

↳ ✅ 𝗥𝗲𝘃𝗶𝗲𝘄 𝗟𝗼𝗴
ESLint: 0 errors, 2 warnings
Type check: passed
Test coverage: 87%

✅ DONE
▓████████████████ 100%
🧠 All agents complete, completed tasks marked with strikethrough

✅ linter ∣ ESLint/Prettier/TypeScript check
▓████████████████ 100%
🧠 ✓ 3 improvement suggestions listed (no critical issues)
📄 linter-report.json

✅ reviewer ∣ Readability & design review
▓████████████████ 100%
🧠 ✓ APPROVE, only minor simplification suggestions

✅ security-checker ∣ Vulnerability & secret audit
▓████████████████ 100%
🧠 ⚠ 1 minor finding (recommend moving password_salt to env var)

↳ 📄 𝗗𝗘𝗟𝗜𝗩𝗘𝗥𝗔𝗕𝗟𝗘𝗦
📄 review-summary.md — Results and remediation candidates

🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ


🤖 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗢𝗟
↳ 🧩 𝗘𝗫𝗔𝗠𝗣𝗟𝗘 𝟮 𝗖𝗢𝗡𝗧𝗘𝗡𝗧 𝗖𝗥𝗘𝗔𝗧𝗜𝗢𝗡
📋 2 agents (researcher, writer)
📋 Phases: INIT → RUNNING → AWAITING APPROVAL → COMPLETE
——————————————
⏳ INIT
▓░░░░░░░░░░░░░░░░ 0%
🧠 Starting article mission with pre-publish review gate

🔥 RUNNING
▓████▓░░░░░░░░░░░░ 25%
🧠 Research and writing in parallel

🔥 researcher ∣ Trend collection & information architecture
▓████████░░░░░░░░ 50%
🧠 Compiling 8 competitor articles and 3 case studies

🔥 writer ∣ Writing & formatting
▓██████░░░░░░░░░░░ 31%
🧠 Outline and intro complete, body at 40%

⏸️ AWAITING APPROVAL
▓████████████████ 75%
🧠 Draft complete, pre-publish approval required

↳ 📄 𝗗𝗥𝗔𝗙𝗧
📄 draft.md — 3,450 words, 5 sections

[✅ Approve] [👁 Preview] [✏️ Revise] [❌ Abort]

✅ DONE
▓████████████████ 100%
🧠 Approved and published successfully

✅ researcher ∣ Trend collection & information architecture
▓████████████████ 100%
🧠 8 articles collected + 3 company insights incorporated

✅ writer ∣ Writing & publishing
▓████████████████ 100%
🧠 Published (12 initial page views)

↳ 📄 𝗗𝗘𝗟𝗜𝗩𝗘𝗥𝗔𝗕𝗟𝗘𝗦
📄 article.txt — Body text
📄 headline.txt — 3 title suggestions

🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ


🤖 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗢𝗟
↳ 🧩 𝗘𝗫𝗔𝗠𝗣𝗟𝗘 𝟯 𝗘𝗥𝗥𝗢𝗥 𝗥𝗘𝗖𝗢𝗩𝗘𝗥𝗬
📋 Phases: RUNNING → ERROR → RETRY → COMPLETE
——————————————
🔥 RUNNING
▓██████████░░░░░░ 50%
🧠 Executing GitHub Issues sync API

🔥 sync-agent ∣ API sync & rate limit monitoring
▓██████████░░░░░░ 50%
🧠 Processing GET /repos/{owner}/{repo}/issues state=open

❌ ERROR
▓██████████░░░░░░ 50%
🧠 ETIMEDOUT detected, evaluating retry

🧠 Error detail: api.github.com:443 30,000ms
🧠 Retry: 1/3
🧠 Strategy: exponential backoff + timeout extension

🔄 RETRY
▓██████████░░░░░░ 50%
🧠 Re-executing, checking rate limits

[🔄 Retry] [⏭ Skip] [📄 Complete with partial results] [❌ Abort]

🧠 Current: 2nd attempt (60,000ms)
🧠 Rate limit: 4800/5000 (96% used)

✅ DONE
▓████████████████ 100%
🧠 Succeeded after backoff, fetch and aggregation complete

✅ sync-agent ∣ API sync & rate limit monitoring
▓████████████████ 100%
🧠 ✓ 200 OK, 12 issues fetched

📄 issues-sync.json — Sync results

🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ


🤖 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗢𝗟
↳ 🧩 𝗘𝗫𝗔𝗠𝗣𝗟𝗘 𝟰 𝗪𝗕𝗦 𝗠𝗔𝗦𝗧𝗘𝗥 𝗧𝗜𝗖𝗞𝗘𝗧
📋 5-milestone WBS project management
——————————————
↳ 🎯 𝗚𝗢𝗔𝗟
✅ Ship "AI Assistant Integration" (2026-02-01 → 2026-03-31)

↳ 📊 𝗢𝗩𝗘𝗥𝗔𝗟𝗟 𝗣𝗥𝗢𝗚𝗥𝗘𝗦𝗦
▓██████████████░░░ 87%
🧠 Progress update: 2 complete / 1 in progress / 2 not started

✅ ~1.0 Requirements Definition (2026-02-01 → 2026-02-07)~
  ✅ ~1.1 Stakeholder interviews (5 people)~
  ✅ ~1.2 Functional requirements document~
  ✅ ~1.3 Non-functional requirements~
  ✅ ~1.4 Technology selection~

✅ ~2.0 Design & Architecture (2026-02-08 → 2026-02-14)~
  ✅ ~2.1 System design~
  ✅ ~2.2 API specification~
  ✅ ~2.3 Database design~
  ✅ ~2.4 Security design~

👉 3.0 Development Phase 1 (2026-02-15 → 2026-03-01) ← 𝗬𝗢𝗨 𝗔𝗥𝗘 𝗛𝗘𝗥𝗘
  🔥 3.1 Dev environment setup
  🔥 3.2 Core module implementation
  ⏸️ 3.3 API development (60% complete)
  ⏸️ 3.4 Unit testing (40% complete)

↳ 🧩 𝗨𝗣𝗖𝗢𝗠𝗜𝗡𝗚 𝗠𝗜𝗟𝗘𝗦𝗧𝗢𝗡𝗘𝗦
⬜ 4.0 Development Phase 2 (2026-03-02 → 2026-03-15)
  ⬜ 4.1 Frontend implementation
  ⬜ 4.2 Integration testing
  ⬜ 4.3 Performance optimization

⬜ 5.0 Release Preparation (2026-03-16 → 2026-03-31)
  ⬜ 5.1 QA testing
  ⬜ 5.2 Documentation
  ⬜ 5.3 Stakeholder approval
  ⬜ 5.4 Production deploy

↳ 📄 𝗧𝗔𝗦𝗞 𝗦𝗨𝗠𝗠𝗔𝗥𝗬
~Complete: 1.0/2.0 Requirements & Design phases~
→ In progress: 3.0 Development Phase 1
→ Not started: 4.0, 5.0

🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shunsukehayashi",
  "slug": "miso",
  "displayName": "miso",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1771731550798,
    "commit": "https://github.com/openclaw/skills/commit/9141f694a2e917ba0381031d4ebf2c1b82e791bd"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771731267554,
      "commit": "https://github.com/openclaw/skills/commit/7353ba7dcdc2ae3804365080fd7f2f7d77e8f24d"
    },
    {
      "version": "1.4.0",
      "publishedAt": 1771292085639,
      "commit": "https://github.com/openclaw/skills/commit/40a110e40883c39c65c07bf87a0b727d8abca115"
    }
  ]
}
```

### scripts/generate_progress_gif.py

```python
#!/usr/bin/env python3
"""
MISO Progress GIF Generator
Issue #2: 21フレームアニメーションGIF生成

仕様:
- GIF: 21フレーム（0%-100% 5%刻み）
- サイズ: 400x40px
- 配色: オレンジ/黄色グラデーション (#FF8C42 → #FFD700)
- 背景: ダークグレー (#1A1A1A)
- 配置先: assets/progress/progress.gif
"""

from PIL import Image, ImageDraw
import os

# ===== 設定 =====
WIDTH = 400
HEIGHT = 40
BG_COLOR = (26, 26, 26)        # #1A1A1A ダークグレー
COLOR_START = (255, 140, 66)   # #FF8C42 オレンジ
COLOR_END = (255, 215, 0)      # #FFD700 イエロー
FRAME_DURATION = 120           # ms per frame
BAR_PADDING = 4                # px padding around bar
BAR_HEIGHT = HEIGHT - BAR_PADDING * 2
BAR_RADIUS = 4                 # rounded corner radius

OUTPUT_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "assets", "progress", "progress.gif"
)


def lerp_color(c1, c2, t):
    """2色間を線形補間"""
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))


def draw_rounded_rect(draw, xy, radius, fill):
    """角丸矩形を描画"""
    x0, y0, x1, y1 = xy
    draw.rectangle([x0 + radius, y0, x1 - radius, y1], fill=fill)
    draw.rectangle([x0, y0 + radius, x1, y1 - radius], fill=fill)
    draw.ellipse([x0, y0, x0 + radius * 2, y0 + radius * 2], fill=fill)
    draw.ellipse([x1 - radius * 2, y0, x1, y0 + radius * 2], fill=fill)
    draw.ellipse([x0, y1 - radius * 2, x0 + radius * 2, y1], fill=fill)
    draw.ellipse([x1 - radius * 2, y1 - radius * 2, x1, y1], fill=fill)


def create_frame(progress: float) -> Image.Image:
    """
    1フレームを生成

    Args:
        progress: 0.0〜1.0 の進捗率

    Returns:
        PIL Image (RGB)
    """
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    if progress > 0:
        bar_width = int((WIDTH - BAR_PADDING * 2) * progress)
        if bar_width > 0:
            x0 = BAR_PADDING
            y0 = BAR_PADDING
            x1 = x0 + bar_width
            y1 = y0 + BAR_HEIGHT

            # グラデーション（ピクセル列ごとに色補間）
            for x in range(x0, x1):
                t = (x - x0) / max(bar_width - 1, 1)
                color = lerp_color(COLOR_START, COLOR_END, t)
                draw.line([(x, y0), (x, y1)], fill=color)

    return img


def generate_gif():
    """21フレームのアニメーションGIFを生成"""
    frames = []
    percentages = list(range(0, 101, 5))  # 0, 5, 10, ..., 100

    print(f"Generating {len(percentages)} frames...")
    for pct in percentages:
        progress = pct / 100.0
        frame = create_frame(progress)
        frames.append(frame)
        print(f"  Frame {pct:3d}%: bar_width={int((WIDTH - BAR_PADDING * 2) * progress)}px")

    # GIF保存
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    frames[0].save(
        OUTPUT_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_DURATION,
        loop=0,
        optimize=False,
    )

    size_kb = os.path.getsize(OUTPUT_PATH) / 1024
    print(f"\n✅ GIF generated: {OUTPUT_PATH}")
    print(f"   Frames: {len(frames)}")
    print(f"   Size: {WIDTH}x{HEIGHT}px")
    print(f"   File size: {size_kb:.1f} KB")
    print(f"   Duration: {FRAME_DURATION * len(frames)}ms ({FRAME_DURATION}ms/frame)")


if __name__ == "__main__":
    generate_gif()
```

### scripts/miso_telegram.py

```python
#!/usr/bin/env python3
"""Telegram Bot API helper for MISO — pin/unpin/sendAnimation/editMessageMedia"""

import json
import sys
import os
from urllib.request import urlopen, Request
from urllib.parse import urlencode
import mimetypes

CONFIG_PATH = "/Users/shunsukehayashi/.openclaw/openclaw.json"
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")

PHASE_GIFS = {
    "init": "miso-init.gif",
    "running": "miso-running.gif",
    "partial": "miso-partial.gif",
    "approval": "miso-approval.gif",
    "complete": "miso-complete.gif",
    "error": "miso-error.gif",
}

# Agent-specific GIFs: agent-{name}-{phase}.gif
AGENT_PHASES = ["init", "running", "complete"]


def _get_token() -> str:
    with open(CONFIG_PATH) as f:
        return json.load(f)["channels"]["telegram"]["botToken"]


def _api_call(method: str, chat_id: int, message_id: int) -> dict:
    token = _get_token()
    url = f"https://api.telegram.org/bot{token}/{method}"
    payload = json.dumps({"chat_id": chat_id, "message_id": message_id,
                          "disable_notification": True}).encode("utf-8")
    req = Request(url, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urlopen(req) as res:
            return json.loads(res.read())
    except Exception as e:
        return {"ok": False, "error": str(e)}


def _multipart_post(url: str, fields: dict, files: dict) -> dict:
    """Multipart form-data POST for file uploads."""
    import uuid
    boundary = uuid.uuid4().hex
    body = b""
    for key, val in fields.items():
        body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{key}\"\r\n\r\n{val}\r\n".encode()
    for key, (filename, data, content_type) in files.items():
        body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{key}\"; filename=\"{filename}\"\r\nContent-Type: {content_type}\r\n\r\n".encode()
        body += data + b"\r\n"
    body += f"--{boundary}--\r\n".encode()
    req = Request(url, data=body,
                  headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    try:
        with urlopen(req) as res:
            return json.loads(res.read())
    except Exception as e:
        return {"ok": False, "error": str(e)}


def pin_message(chat_id: int, message_id: int) -> dict:
    return _api_call("pinChatMessage", chat_id, message_id)


def unpin_message(chat_id: int, message_id: int) -> dict:
    return _api_call("unpinChatMessage", chat_id, message_id)


def _resolve_gif(phase: str, agent: str = None) -> str:
    """Resolve GIF filename. If agent specified, try agent-specific first."""
    if agent and phase in AGENT_PHASES:
        agent_gif = f"agent-{agent}-{phase}.gif"
        if os.path.exists(os.path.join(ASSETS_DIR, agent_gif)):
            return agent_gif
    return PHASE_GIFS.get(phase)


def send_animation(chat_id: int, phase: str, caption: str = "",
                   reply_markup: dict = None, agent: str = None) -> dict:
    """Send animated GIF for a MISO phase. Returns message with messageId."""
    token = _get_token()
    gif_file = _resolve_gif(phase, agent)
    if not gif_file:
        return {"ok": False, "error": f"Unknown phase: {phase}"}
    gif_path = os.path.join(ASSETS_DIR, gif_file)
    if not os.path.exists(gif_path):
        return {"ok": False, "error": f"GIF not found: {gif_path}"}

    url = f"https://api.telegram.org/bot{token}/sendAnimation"
    with open(gif_path, "rb") as f:
        gif_data = f.read()

    fields = {"chat_id": str(chat_id), "caption": caption, "parse_mode": "HTML"}
    if reply_markup:
        fields["reply_markup"] = json.dumps(reply_markup)
    files = {"animation": (gif_file, gif_data, "image/gif")}
    return _multipart_post(url, fields, files)


def edit_message_media(chat_id: int, message_id: int, phase: str,
                       caption: str = "", reply_markup: dict = None,
                       agent: str = None) -> dict:
    """Edit existing animation message with new phase GIF + caption."""
    token = _get_token()
    gif_file = _resolve_gif(phase, agent)
    if not gif_file:
        return {"ok": False, "error": f"Unknown phase: {phase}"}
    gif_path = os.path.join(ASSETS_DIR, gif_file)
    if not os.path.exists(gif_path):
        return {"ok": False, "error": f"GIF not found: {gif_path}"}

    url = f"https://api.telegram.org/bot{token}/editMessageMedia"
    with open(gif_path, "rb") as f:
        gif_data = f.read()

    media = {
        "type": "animation",
        "media": "attach://animation",
        "caption": caption,
        "parse_mode": "HTML",
    }
    fields = {
        "chat_id": str(chat_id),
        "message_id": str(message_id),
        "media": json.dumps(media),
    }
    if reply_markup:
        fields["reply_markup"] = json.dumps(reply_markup)
    files = {"animation": (gif_file, gif_data, "image/gif")}
    return _multipart_post(url, fields, files)


if __name__ == "__main__":
    usage = """Usage:
  python3 miso_telegram.py pin <chat_id> <message_id>
  python3 miso_telegram.py unpin <chat_id> <message_id>
  python3 miso_telegram.py send <chat_id> <phase> [caption] [--agent <name>]
  python3 miso_telegram.py edit <chat_id> <message_id> <phase> [caption] [--agent <name>]

Phases: init, running, partial, approval, complete, error
Agents: researcher, writer, reviewer, security (uses agent-specific GIF)"""

    if len(sys.argv) < 3:
        print(usage)
        sys.exit(1)

    action = sys.argv[1]

    if action == "pin":
        result = pin_message(int(sys.argv[2]), int(sys.argv[3]))
    elif action == "unpin":
        result = unpin_message(int(sys.argv[2]), int(sys.argv[3]))
    elif action == "send":
        chat_id = int(sys.argv[2])
        phase = sys.argv[3]
        agent = None
        caption_parts = []
        i = 4
        while i < len(sys.argv):
            if sys.argv[i] == "--agent" and i + 1 < len(sys.argv):
                agent = sys.argv[i + 1]
                i += 2
            else:
                caption_parts.append(sys.argv[i])
                i += 1
        caption = " ".join(caption_parts)
        result = send_animation(chat_id, phase, caption, agent=agent)
    elif action == "edit":
        chat_id = int(sys.argv[2])
        message_id = int(sys.argv[3])
        phase = sys.argv[4]
        agent = None
        caption_parts = []
        i = 5
        while i < len(sys.argv):
            if sys.argv[i] == "--agent" and i + 1 < len(sys.argv):
                agent = sys.argv[i + 1]
                i += 2
            else:
                caption_parts.append(sys.argv[i])
                i += 1
        caption = " ".join(caption_parts)
        result = edit_message_media(chat_id, message_id, phase, caption, agent=agent)
    else:
        print(usage)
        sys.exit(1)

    print(json.dumps(result, ensure_ascii=False, indent=2))
```

### telegram-commands.json

```json
﻿{
  "commands": [
    { "command": "miso_start", "description": "Start a mission and show status" },
    { "command": "miso_plan", "description": "Post task plan template for current mission" },
    { "command": "miso_close", "description": "Post task close template for current mission" },
    { "command": "miso_status", "description": "Show current mission status" },
    { "command": "miso_task_start", "description": "Shortcut for /task-start workflow" },
    { "command": "miso_task_plan", "description": "Shortcut for /task-plan workflow" },
    { "command": "miso_task_close", "description": "Shortcut for /task-close workflow" }
  ]
}
```

### test-gif-integration.sh

```shell
#!/bin/bash
# Test GIF integration for MISO Phase 2/3

set -e

CHAT_ID="7962608100"  # Test chat ID
MISO_DIR="/Users/a003/.openclaw/workspace/miso"

echo "=== Testing GIF Integration ==="

# Test 1: Send init animation
echo "Test 1: Sending init animation..."
python3 "$MISO_DIR/scripts/miso_telegram.py" send "$CHAT_ID" init "🧪 Test Mission 1

📋 GIF送信テスト
⏱ 0s ∣ 💰 $0.00

↳ 🧩 AGENTS (2 spawning)
——————————————
⏳ Agent 1 ∣ Research task
↳ INIT

⏳ Agent 2 ∣ Writing task
↳ INIT

——————————————
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ"

# Store message ID for editing
echo "Please provide the message ID from the above test:"
read -p "Message ID: " MESSAGE_ID

# Test 2: Edit to running animation
echo ""
echo "Test 2: Updating to running animation..."
python3 "$MISO_DIR/scripts/miso_telegram.py" edit "$CHAT_ID" "$MESSAGE_ID" running "🤖 𝗠𝗜𝗦𝗦𝗜𝗢𝗡 𝗖𝗢𝗡𝗧𝗥𝗢𝗟
——————————————
📋 GIF送信テスト
⏱ 10s ∣ 💰 $0.05

↳ 🧩 AGENTS (0/2 complete)
——————————————

🔥 Agent 1 ∣ Research task
▓▓▓▓▓▓▓▓░░░░░░░ 50%
🧠 Collecting competitor data...
⏱ 8s ∣ 💰 $0.03

🔥 Agent 2 ∣ Writing task
▓▓▓▓▓░░░░░░░░░░ 31%
🧠 Drafting article outline...
⏱ 5s ∣ 💰 $0.02

——————————————
🌸 ᴘᴏᴡᴇʀᴇᴅ ʙʏ ᴍɪʏᴀʙɪ"

echo ""
echo "=== Tests Complete ==="
echo "Verify GIF animations in Telegram:"
echo "1. Initial animation (miso-init.gif)"
echo "2. Running animation (miso-running.gif)"
```

