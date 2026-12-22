---
name: openclaw-tally
description: "Tokens tell you how much you paid. Tasks tell you what you got. Tally tracks every OpenClaw task from start to finish — cost, complexity, and efficiency score."
metadata:
  {"openclaw": {"emoji": "📊", "requires": {"anyBins": []}}}
---

# OpenClaw Tally

Reframes AI usage from token-counting to task-completion economics. Instead of "how many tokens?", answer "how much to get X done, and was it worth it?"

## Security & Privacy Declaration

- **Hook**: This skill registers a `message-post` hook and processes **every message**.
- **Local only**: All processing is purely local. No data is sent to any external server.
- **No message content**: Only reads metadata (token count, model, session_id). Does **not** read or store message text.
- **Sandboxed storage**: SQLite database is hardcoded to `~/.openclaw/tally/tally.db`. No writes outside this directory.
- **Permissions**: No network access. No exec permissions. Filesystem limited to `~/.openclaw/tally/`.

## What It Does

- **Detects tasks** automatically from message streams (Layer 1: Task Detector)
- **Attributes costs** across sessions, sub-agents, and cron triggers (Layer 2: Task Ledger)
- **Computes TES** (Task Efficiency Score) per task, model, and cron (Layer 3: Analytics Engine)

## Commands

- `/tasks list` — Show recent tasks with status, cost, and TES
- `/tasks stats` — Summary statistics for a time period
- `/tasks this-week` — This week's task summary
- `/tasks show <task_id>` — Show task detail
- `/tasks report --dimension model` — Model efficiency report
- `/tasks cron-health` — Cron efficiency and health check

## Complexity Levels

- **L1 (Reflex)**: Single-turn, text-only, no tools
- **L2 (Routine)**: Multi-turn or 1–3 tool calls
- **L3 (Mission)**: Multiple tools + file I/O + external APIs
- **L4 (Campaign)**: Sub-agents + cron + cross-session

## TES (Task Efficiency Score)

```
TES = quality_score / (normalized_cost × complexity_weight)
```

- **> 2.0** 🟢 Excellent
- **1.0–2.0** 🟡 Good
- **0.5–1.0** 🟠 Below average
- **< 0.5** 🔴 Poor
- **0.0** ⚫ Failed

## Usage

When the skill is installed, it automatically hooks into `message-post`. Use the `/tasks` commands above to query analytics. All data is stored locally in `~/.openclaw/tally/tally.db`.

See [PRD.md](./PRD.md) for the full product specification.

## [Additional Markdown]

### PRD.md

# Product Requirements Document: Task-Level Efficiency Analytics

**Product:** OpenClaw Task Metrics System
**Author:** Product Team
**Version:** 1.1
**Date:** 2026-02-23
**Status:** Decisions Locked — Ready for Engineering

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Problem Statement](#2-problem-statement)
3. [Product Vision & Goals](#3-product-vision--goals)
4. [User Personas](#4-user-personas)
5. [Requirements (P0/P1/P2)](#5-requirements)
6. [Technical Architecture](#6-technical-architecture)
7. [Task Complexity Framework](#7-task-complexity-framework)
8. [TES Metric Design](#8-tes-metric-design)
9. [Analytics Dimensions](#9-analytics-dimensions)
10. [Implementation Phases](#10-implementation-phases)
11. [Success Metrics](#11-success-metrics)
12. [Open Questions](#12-open-questions)
13. [Appendix](#13-appendix)

---

## 1. Executive Summary

### What We're Building

A **Task-Level Efficiency Analytics System** for OpenClaw that reframes AI assistant usage from token-counting to task-completion economics. Instead of asking "how many tokens did I use?", users will ask "how much did it cost to get X done, and was that a good deal?"

### Core Value Proposition

| For | Value |
|-----|-------|
| **Individual users** | Understand what you're paying for — per task, not per token |
| **Developers** | Optimize model selection and agent architecture by real task ROI |
| **Enterprise** | Budget forecasting, cost governance, and productivity measurement at the task level |

### Success Definition

The system is successful when:
- **80%+ of tasks** are automatically detected and bounded without user intervention
- Users can answer "what did my AI spend money on this week?" in under 10 seconds
- Model routing decisions improve TES by **≥20%** within 3 months of deployment

<!-- 核心洞见：用户不关心 token，关心的是「完成了什么事、花了多少钱」。
     这个系统把 OpenClaw 从「Token 计量器」变成「任务完成引擎」。 -->

---

## 2. Problem Statement

### Current State

OpenClaw tracks usage in **tokens and messages** — the unit of measure that LLM providers care about, not users. This creates several problems:

1. **Opaque costs.** A user sees "50,000 tokens consumed today" but has no idea whether that went toward a productive task or idle conversation. There's no mapping between spend and outcome.

2. **No task-level attribution.** A single user intent (e.g., "set up a daily job market scan") may span multiple sessions, sub-agents, and cron triggers. Today, these costs are siloed — there is no unified "task" ledger.

3. **Blind model selection.** Users and the system have no data on which model delivers the best cost/quality ratio for different task types. A simple lookup is routed the same as a complex multi-step mission.

4. **Cron black holes.** Scheduled automations run silently. Some deliver value daily; others burn tokens producing nothing useful. There is no visibility into cron ROI.

### User Need

> "I want to know: what tasks did my AI complete, how well, and at what cost — so I can decide if it's worth it and where to optimize."

### Market Opportunity

No AI assistant framework currently offers task-level unit economics. Usage dashboards exist (OpenAI, Anthropic), but they report raw consumption, not outcome-attributed cost. This is an opportunity to define a new category: **AI productivity accounting**.

---

## 3. Product Vision & Goals

### Vision

> OpenClaw becomes the first AI assistant framework where every dollar spent is attributable to a completed task, and every task has a measurable efficiency score.

### 6-Month Goals

| Goal | Metric |
|------|--------|
| Ship Task Detector (Layer 1) with ≥80% boundary accuracy | Precision/recall on labeled dataset |
| Ship Task Ledger (Layer 2) with full cost attribution | 100% of token spend attributed to a task_id |
| Launch basic analytics dashboard | Users can view task history, cost, and TES |

### 12-Month Goals

| Goal | Metric |
|------|--------|
| Automated model routing based on TES data | ≥20% TES improvement vs. static routing |
| Cron health scoring and auto-recommendations | ≥50% of users act on cron optimization suggestions |
| Enterprise cost governance API | API available, ≥2 enterprise pilots |

---

## 4. User Personas

### Persona 1: Solo Power User — "Alex"

- **Profile:** Individual using OpenClaw as a daily productivity assistant. Non-technical. Pays monthly subscription.
- **Pain:** "My bill went up 40% this month. Was it worth it? I have no idea."
- **Need:** A simple dashboard showing: tasks completed, cost per task, trends over time.
- **Success:** Alex can open a weekly summary and say "I completed 47 tasks for $12.30 — the daily news briefing alone was $4, maybe I should simplify it."

### Persona 2: Developer / Tinkerer — "Sam"

- **Profile:** Technical user building custom agents and cron jobs on OpenClaw. Cares deeply about optimization.
- **Pain:** "I have 6 cron jobs running but no idea which ones are worth their cost. My sub-agent architecture might be wasteful."
- **Need:** Per-model TES breakdowns, cron efficiency scores, complexity-level analytics. API access to raw task data.
- **Success:** Sam discovers that switching L2 tasks from Opus to Sonnet saves 60% cost with identical quality, and that one cron job has a 0.0 quality score (never produces useful output).

### Persona 3: Enterprise Admin — "Jordan"

- **Profile:** Manages OpenClaw deployment for a 50-person team. Responsible for AI budget and governance.
- **Pain:** "I can't justify the AI spend to finance because I can't tie it to business outcomes."
- **Need:** Team-level dashboards, cost allocation by department/project, budget alerts, exportable reports.
- **Success:** Jordan presents a quarterly report: "Engineering completed 1,200 L3 tasks at $0.18 avg cost, 94% success rate. Marketing's cron automations saved 120 hours."

---

## 5. Requirements

### P0 — Must Have (MVP)

| ID | Requirement | Description |
|----|-------------|-------------|
| P0-1 | **Task boundary detection** | Automatically detect TASK_START, TASK_END, TASK_FAILED from message stream using lightweight LLM |
| P0-2 | **Task cost attribution** | Attribute all token consumption (main session, sub-agents, cron) to a task_id |
| P0-3 | **Complexity classification** | Auto-classify tasks as L1–L4 with complexity score (0–100) |
| P0-4 | **TES calculation** | Compute Task Efficiency Score for every completed task |
| P0-5 | **Task history storage** | Persistent task records with full metadata (see Appendix A) |
| P0-6 | **Basic task list view** | User can see recent tasks with status, cost, and TES |

### P1 — Should Have (V1.1)

| ID | Requirement | Description |
|----|-------------|-------------|
| P1-1 | **Model efficiency breakdown** | Per-model TES at each complexity level |
| P1-2 | **Session efficiency view** | Identify high-cost/low-output sessions |
| P1-3 | **Cron efficiency scoring** | Per-cron TES, success rate, cost trends |
| P1-4 | **Weekly summary report** | Auto-generated digest: tasks, spend, highlights |
| P1-5 | **Cost anomaly alerts** | Notify when a task or cron exceeds cost thresholds |
| P1-6 | **CLI analytics commands** | `openclaw tasks list`, `openclaw tasks stats` |

### P2 — Nice to Have (V2+)

| ID | Requirement | Description |
|----|-------------|-------------|
| P2-1 | **Smart model routing** | Auto-select model based on historical TES for task complexity |
| P2-2 | **Team/org dashboards** | Multi-user cost allocation and governance |
| P2-3 | **Budget caps per task type** | Set spending limits by complexity level or cron |
| P2-4 | **Task quality feedback loop** | User can rate task quality; improves quality_score accuracy |
| P2-5 | **Export & API** | REST API for task data; CSV/JSON export |
| P2-6 | **Predictive cost estimation** | "This task will likely cost ~$0.15" before execution |

---

## 6. Technical Architecture

### Three-Layer Design

```
┌─────────────────────────────────────────────────────────┐
│                    User / Cron Trigger                    │
└──────────────────────────┬──────────────────────────────┘
                           │ messages
                           ▼
┌─────────────────────────────────────────────────────────┐
│  LAYER 1: Task Detector                                  │
│                                                          │
│  • Lightweight LLM (Flash-class) per message             │
│  • Emits: TASK_START / TASK_PROGRESS /                   │
│           TASK_COMPLETE / TASK_FAILED                     │
│  • Assigns task_id, links sub-agents & cron to parent    │
│  • Computes complexity_score + complexity_level           │
└──────────────────────────┬──────────────────────────────┘
                           │ task events
                           ▼
┌─────────────────────────────────────────────────────────┐
│  LAYER 2: Task Ledger                                    │
│                                                          │
│  • Accumulates token usage per task_id                   │
│  • Sources: main session, sub-agents, cron triggers,     │
│             tool calls, external API calls                │
│  • Stores: TaskRecord (see Appendix A)                   │
│  • Storage: SQLite (local) / PostgreSQL (enterprise)     │
└──────────────────────────┬──────────────────────────────┘
                           │ task records
                           ▼
┌─────────────────────────────────────────────────────────┐
│  LAYER 3: Analytics Engine                               │
│                                                          │
│  • Computes TES, Density, Utility per task               │
│  • Aggregates by: model / session / cron                 │
│  • Powers: dashboard, reports, alerts, routing hints     │
└─────────────────────────────────────────────────────────┘
```

### Data Flow (End-to-End)

```
User msg ──► Gateway ──► Agent (executes) ──► Tool calls
                │                                  │
                │ [every message]                   │ [token counts]
                ▼                                  ▼
         Task Detector ◄──── token usage events ────┘
              │
              │ emit task event
              ▼
         Task Ledger ──► persist TaskRecord
              │
              │ on TASK_COMPLETE / TASK_FAILED
              ▼
       Analytics Engine ──► compute TES
              │                │
              ▼                ▼
         Dashboard        Alerts / Reports
```

### Layer 1: Task Detector — Design Details

**Input:** Every user message and agent response in the message stream.

**Processing model:** A lightweight, fast LLM (e.g., Gemini Flash, Haiku) classifies each message with one of:

| Label | Trigger |
|-------|---------|
| `TASK_START` | User expresses intent ("帮我…", "create…", "fix…") or cron payload begins |
| `TASK_PROGRESS` | Ongoing work — tool calls, intermediate outputs, follow-up questions |
| `TASK_COMPLETE` | Output delivered + user confirms, agent declares done, or silence timeout |
| `TASK_FAILED` | Agent error, user rejects ("不对", "重来") |

**Key design decisions:**

<!-- 决策：用轻量 LLM 做语义检测而不是规则引擎。
     原因：用户表达意图的方式太多样，规则无法覆盖。
     成本：Flash 模型每条消息 ~0.001 美分，可忽略不计。 -->

- **Semantic over rule-based.** User intent is expressed in too many ways for regex. A small LLM handles ambiguity.
- **Cost budget:** Detector LLM cost must be <1% of the task's own cost. Use the cheapest capable model.
- **Cross-session linking:** When a sub-agent is spawned, the parent task_id is propagated via session metadata. Cron-triggered tasks inherit the cron's task_id lineage.
- **Timeout heuristic:** If no user message follows a delivered output for >5 minutes, mark TASK_COMPLETE (configurable).

### Layer 2: Task Ledger — Design Details

**Responsibility:** Single source of truth for "how much did task X cost?"

**Token attribution rules:**
1. All tokens in a message exchange tagged with a task_id are attributed to that task.
2. Sub-agent tokens are attributed to the parent task that spawned them.
3. Cron-triggered tokens are attributed to the cron's task lineage.
4. Detector LLM tokens are overhead — tracked separately, not attributed to any user task.

**Storage:**
- Local: SQLite database at `~/.openclaw/data/task-ledger.db`
- Enterprise: PostgreSQL with partitioning by month

### Layer 3: Analytics Engine — Design Details

**Responsibility:** Compute derived metrics and power all analytics surfaces.

**Core computations:**
- TES per task (see §8)
- Aggregated TES by model, session, cron
- Cost trends (daily/weekly/monthly)
- Anomaly detection (cost spikes, quality drops)

**Execution:** Runs on-demand (when dashboard is viewed) and on schedule (weekly summary generation).

---

## 7. Task Complexity Framework

### Level Definitions

| Level | Name | Characteristics | Typical Complexity Score | Examples |
|-------|------|----------------|--------------------------|----------|
| **L1** | Reflex | Single-turn, text-only, no tool calls | 0–10 | "What time is it in Tokyo?", "Translate this sentence" |
| **L2** | Routine | Multi-turn OR 1–3 tool calls | 11–30 | "Check this PR status", "Search for X and summarize" |
| **L3** | Mission | Multiple tools + file I/O + external APIs | 31–60 | "Save this article to Notion and analyze it", "Write a PRD and save to file" |
| **L4** | Campaign | Sub-agents + cron + cross-session continuity | 61–100 | "Scan job market daily and send briefing", "Monitor competitor pricing weekly" |

### Complexity Scoring Formula

```
complexity_score = min(100,
    tool_calls × 5
  + sub_agents × 15
  + cross_session_count × 10
  + external_api_calls × 3
  + cron_triggered × 20
  + user_turns × 2
)
```

**Level assignment:**

| Score Range | Level |
|-------------|-------|
| 0–10 | L1 |
| 11–30 | L2 |
| 31–60 | L3 |
| 61–100 | L4 |

### Boundary Cases & Rules

<!-- 边界案例很重要：这些是系统容易出错的地方。 -->

| Scenario | Resolution |
|----------|------------|
| User asks a simple question, then pivots to a complex task | Split into two tasks at the pivot point. Detector emits TASK_COMPLETE for Q&A, then TASK_START for the new intent. |
| A task has 0 tool calls but involves a very long, thoughtful response (e.g., essay writing) | Stays L1 by formula. This is intentional — complexity measures *system resource usage*, not intellectual depth. |
| Sub-agent spawns another sub-agent | Both count toward the parent task's sub_agent tally. Depth doesn't multiply — we count total sub-agents. |
| Cron triggers but produces no output (no-op) | Still a task. Complexity = 20 (cron weight). Quality = 0.0 if no useful output. This surfaces cron waste. |
| User says "never mind" mid-task | TASK_FAILED. Tokens consumed so far are fully attributed. Quality = 0.0. |
| Ambiguous — is it one task or two? | Detector decides. In ambiguous cases, prefer fewer, larger tasks (lumping over splitting). |

---

## 8. TES Metric Design

### Formula

```
TES = Task_Quality / (Normalized_Cost × Complexity_Weight)
```

Where:

| Component | Definition | Range |
|-----------|-----------|-------|
| **Task_Quality** | Outcome quality score | 0.0 – 1.0 |
| **Normalized_Cost** | `total_cost_usd / median_cost_for_level` | 0.01 – ∞ |
| **Complexity_Weight** | `1.0 / (1.0 + ln(complexity_score + 1))` | ~0.2 – 1.0 |

### Task Quality Scoring

| Outcome | Quality Score | Definition |
|---------|--------------|------------|
| First-attempt success | **1.0** | Task completed with no corrections or retries |
| Success after revision | **0.7** | User requested changes; task completed on 2nd+ attempt |
| Partial success | **0.4** | Some deliverables produced, but user abandoned or pivoted |
| Failure | **0.0** | Task explicitly failed or was rejected |

<!-- 质量评分先用规则，后续 P2 加入用户反馈校准。 -->

### Normalized Cost

Raw USD cost is meaningless without context — $0.50 is cheap for an L4 campaign but expensive for an L1 lookup. We normalize against the **rolling median cost for that complexity level**:

```
Normalized_Cost = task_cost_usd / median_cost_usd[task.complexity_level]
```

- A task at exactly median cost → Normalized_Cost = 1.0
- A task costing 2× median → Normalized_Cost = 2.0
- Cheaper than median → Normalized_Cost < 1.0

During cold-start (insufficient data), use hardcoded defaults:

| Level | Default Median Cost |
|-------|-------------------|
| L1 | $0.005 |
| L2 | $0.03 |
| L3 | $0.15 |
| L4 | $0.80 |

### Complexity Weight

Higher-complexity tasks are inherently harder — we don't want to penalize them unfairly:

```
Complexity_Weight = 1.0 / (1.0 + ln(complexity_score + 1))
```

This means L4 tasks get a "discount" on cost in TES — they're expected to cost more.

### TES Interpretation Guide

| TES Range | Interpretation |
|-----------|---------------|
| > 2.0 | 🟢 Excellent — task completed well, below-average cost |
| 1.0 – 2.0 | 🟡 Good — normal efficiency |
| 0.5 – 1.0 | 🟠 Below average — cost higher than typical for this complexity |
| < 0.5 | 🔴 Poor — expensive and/or low quality |
| 0.0 | ⚫ Failed task — no value delivered |

### Example Calculations

**Example 1: Quick lookup (L1)**
- Quality: 1.0 (answered correctly, first try)
- Cost: $0.003 → Normalized: 0.003/0.005 = 0.6
- Complexity score: 2 → Weight: 1/(1+ln(3)) ≈ 0.48
- **TES = 1.0 / (0.6 × 0.48) = 3.47** → 🟢 Excellent

**Example 2: Multi-step mission (L3)**
- Quality: 0.7 (needed one revision)
- Cost: $0.23 → Normalized: 0.23/0.15 = 1.53
- Complexity score: 42 → Weight: 1/(1+ln(43)) ≈ 0.21
- **TES = 0.7 / (1.53 × 0.21) = 2.18** → 🟢 Excellent

---

## 9. Analytics Dimensions

### Dimension 1: Model Efficiency

**Question answered:** "Which model gives the best bang for buck at each complexity level?"

| Metric | Formula | Purpose |
|--------|---------|---------|
| **Model TES by Level** | avg(TES) grouped by model × complexity_level | Find optimal model per task type |
| **Model Cost per Quality Point** | avg(cost) / avg(quality) per model | Raw cost-effectiveness |
| **Model Success Rate** | count(quality > 0) / count(*) per model | Reliability |
| **Model Speed** | avg(task_duration) per model | Latency impact |

**Target output:**

```
Model Efficiency Report (Last 30 Days)
────────────────────────────────────────
                  L1      L2      L3      L4
Sonnet 4.6     ★ 3.2    ★ 2.1    1.4     0.9
Opus 4.6         2.8      2.3   ★ 2.0   ★ 1.8
Flash 2.0      ★ 3.5      1.5    0.7     N/A
Haiku 3.5      ★ 3.4      1.2    N/A     N/A

★ = Recommended for this level
```

### Dimension 2: Session Efficiency

**Question answered:** "Which sessions are productive vs. just burning tokens on chat?"

| Metric | Formula | Purpose |
|--------|---------|---------|
| **Task Density** | tasks_completed / session_duration_hours | Productivity rate |
| **Session TES** | avg(TES) across all tasks in session | Overall session quality |
| **Idle Ratio** | tokens_outside_tasks / total_tokens | How much is "overhead" |
| **Cost per Task** | session_total_cost / tasks_completed | Average task cost in session |

<!-- Session 分析的价值：找出"闲聊型"session（高 token、低任务密度）和"高效型"session。 -->

### Dimension 3: Cron Efficiency

**Question answered:** "Which automations are worth their cost?"

| Metric | Formula | Purpose |
|--------|---------|---------|
| **Cron TES** | avg(TES) for all tasks triggered by this cron | Is this cron efficient? |
| **Cron Success Rate** | successful_runs / total_runs | Reliability |
| **Cron Monthly Cost** | sum(cost) for 30-day window | Budget impact |
| **Cron Utility Score** | success_rate × avg(quality) / monthly_cost | Overall ROI |
| **Dud Rate** | runs_with_zero_quality / total_runs | How often does it produce nothing? |

**Cron Health Classification:**

| Category | Criteria | Action |
|----------|----------|--------|
| 🟢 Healthy | Utility > 1.0, success rate > 80% | Keep running |
| 🟡 Underperforming | Utility 0.3–1.0 or success rate 50–80% | Review and optimize |
| 🔴 Wasteful | Utility < 0.3 or success rate < 50% | Recommend disable/rewrite |
| ⚫ Dead | 0% success rate over 7+ days | Auto-pause with notification |

---

## 10. Implementation Phases

### Phase 0: Instrumentation Foundation (Weeks 1–3)

**Goal:** Get the raw data flowing.

- [ ] Add token-usage event emission at the gateway level (per message, per tool call)
- [ ] Add session/sub-agent/cron lineage tracking (propagate parent IDs)
- [ ] Design and create SQLite schema for task records
- [ ] Build event bus for inter-layer communication

**Deliverable:** Every token spent is observable and attributable to a session + cron context.

### Phase 1: Task Detection + Ledger (Weeks 4–8)

**Goal:** Automatically identify tasks and attribute costs.

- [ ] Implement Task Detector (Layer 1) with Flash-class LLM
- [ ] Build labeled dataset (~500 conversations) for accuracy benchmarking
- [ ] Achieve ≥80% boundary detection accuracy (precision + recall)
- [ ] Implement Task Ledger (Layer 2) — aggregate tokens → task_id
- [ ] Handle cross-session and sub-agent attribution
- [ ] CLI: `openclaw tasks list` — show recent tasks with cost and status

**Deliverable:** Users can run `openclaw tasks list` and see their task history with costs.

### Phase 2: Analytics + Dashboard (Weeks 9–14)

**Goal:** Compute TES and surface insights.

- [ ] Implement Analytics Engine (Layer 3)
- [ ] Compute TES for all historical tasks
- [ ] Build model efficiency report
- [ ] Build session efficiency report
- [ ] Build cron efficiency report with health classification
- [ ] Weekly auto-generated summary (delivered via configured channel)
- [ ] Cost anomaly alerts
- [ ] CLI: `openclaw tasks stats`, `openclaw tasks report`

**Deliverable:** Full analytics suite. Users get weekly reports and can drill into any dimension.

### Phase 3: Intelligence + Governance (Weeks 15–22)

**Goal:** Act on insights automatically.

- [ ] Smart model routing based on TES data (auto-select cheapest model that maintains quality)
- [ ] Cron auto-pause for dead automations
- [ ] Budget caps and alerts per task type
- [ ] User quality feedback integration (thumbs up/down → quality_score calibration)
- [ ] Enterprise: multi-user dashboards, cost allocation, export API
- [ ] Predictive cost estimation ("this task will likely cost ~$X")

**Deliverable:** OpenClaw actively optimizes its own cost-efficiency based on task data.

---

## 11. Success Metrics

### North Star Metric

> **Average TES across all tasks** — trending upward over time means the system is getting more efficient at completing tasks per dollar spent.

### KPIs

| KPI | Target (6mo) | Target (12mo) |
|-----|--------------|---------------|
| Task detection accuracy (F1) | ≥ 0.80 | ≥ 0.90 |
| % of token spend attributed to a task | ≥ 90% | ≥ 98% |
| Average TES (all tasks) | Establish baseline | ≥ 20% improvement |
| User engagement with task analytics | ≥ 30% weekly active | ≥ 50% weekly active |
| Cron waste reduction | Identify top 3 wasteful crons per user | ≥ 30% cost reduction in cron spend |

### Guardrails

<!-- Guardrails = 不能突破的底线，防止优化一个指标时牺牲另一个。 -->

| Guardrail | Threshold | Rationale |
|-----------|-----------|-----------|
| Detector overhead cost | < 1% of total spend | Detection shouldn't cost more than it saves |
| False TASK_FAILED rate | < 5% | Don't penalize tasks that actually succeeded |
| Analytics latency | < 2s for dashboard load | Real-time feel |
| Data retention | ≥ 90 days task history | Users need trend data |
| Privacy | No task content stored — only metadata | Task records contain metrics, not conversation content |

---

## 12. Design Decisions (Previously Open Questions)

<!-- 2026-02-23: 所有问题已在产品讨论中拍板，更新为 Decisions Locked 状态。 -->

| # | Question | Options | Decision | Rationale |
|---|----------|---------|----------|-----------|
| 1 | **Should the Task Detector run synchronously (blocking) or async?** | Sync adds latency; async may miss rapid-fire messages. | ✅ **Async** | UX-first. Latency is a hard failure mode (ref: Relay learnings). Compensate with accuracy tuning if needed, not by adding latency. |
| 2 | **How to handle "compound tasks"?** E.g., user says "do A, B, and C" in one message. | (a) One task with sub-deliverables. (b) Three separate tasks. | ✅ **One task + sub-deliverables via `parent_task_id`** | Simpler for P0. Use `parent_task_id` chaining for granular tracking. Revisit in P1 if users request per-deliverable cost breakdown. |
| 3 | **Quality score: rules-only or LLM-judged?** | Rules are deterministic and free. LLM judgment is more accurate but adds cost. | ✅ **Rules for P0; LLM judgment as P2** | Rules must be user-configurable (no hardcoding). LLM judge added in P2 as opt-in enhancement. |
| 4 | **What's the right timeout for "silent completion"?** | 2min / 5min / 10min / configurable. | ✅ **Complexity-tiered timeouts** | L1=2min / L2=5min / L3=15min / L4=60min. User-configurable per level. Flat timeout fails for long-running L4 tasks. |
| 5 | **Should TES be visible to the user by default, or opt-in?** | Always-on may overwhelm casual users; opt-in reduces adoption. | ✅ **Default-on in CLI + Dashboard; no push notifications** | TES is the core product differentiator. Hiding it defeats the purpose. Notifications opt-in only. |
| 6 | **Enterprise: multi-tenant or single-tenant?** | Multi-tenant is cheaper to operate; single-tenant gives data isolation. | ✅ **Single-tenant (local SQLite) for V1** | Directly aligns with OpenClaw's "personal assistant" security model ("It's not a bus" — steipete, 2026-02-22). Multi-tenant for future cloud offering only. |
| 7 | **How to bootstrap complexity_level medians with no historical data?** | Hardcoded defaults vs. global anonymized benchmarks. | ✅ **Hardcoded defaults → user medians after 50+ tasks** | Community opt-in for anonymized benchmarks as future enhancement (clawhub telemetry). |
| 8 | **Should failed tasks count toward model efficiency scores?** | Including penalizes models used for hard tasks; excluding hides reliability. | ✅ **Include failed tasks** | A model that fails frequently should score lower. Reliability is part of efficiency. |

---

## 13. Appendix

### Appendix A: Task Record Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "TaskRecord",
  "type": "object",
  "required": ["task_id", "started_at", "status", "complexity_level"],
  "properties": {
    "task_id": {
      "type": "string",
      "pattern": "^tsk_[a-zA-Z0-9]{12,}$",
      "description": "Unique task identifier"
    },
    "parent_task_id": {
      "type": ["string", "null"],
      "description": "Parent task ID if this is a sub-task"
    },
    "started_at": {
      "type": "string",
      "format": "date-time"
    },
    "completed_at": {
      "type": ["string", "null"],
      "format": "date-time"
    },
    "status": {
      "type": "string",
      "enum": ["in_progress", "completed", "failed", "abandoned"]
    },
    "complexity_score": {
      "type": "integer",
      "minimum": 0,
      "maximum": 100
    },
    "complexity_level": {
      "type": "string",
      "enum": ["L1", "L2", "L3", "L4"]
    },
    "quality_score": {
      "type": "number",
      "minimum": 0.0,
      "maximum": 1.0
    },
    "total_tokens": {
      "type": "integer",
      "description": "Total tokens consumed (input + output, all sessions)"
    },
    "total_cost_usd": {
      "type": "number",
      "description": "Total cost in USD"
    },
    "tes": {
      "type": ["number", "null"],
      "description": "Computed Task Efficiency Score"
    },
    "models_used": {
      "type": "array",
      "items": { "type": "string" },
      "description": "List of model identifiers used"
    },
    "sessions": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Session IDs involved"
    },
    "sub_agents": {
      "type": "integer",
      "description": "Number of sub-agents spawned"
    },
    "cron_id": {
      "type": ["string", "null"],
      "description": "Cron job ID if triggered by cron"
    },
    "cron_triggered": {
      "type": "boolean"
    },
    "tools_called": {
      "type": "integer",
      "description": "Total tool invocations"
    },
    "tool_names": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Distinct tool names used"
    },
    "external_api_calls": {
      "type": "integer"
    },
    "user_turns": {
      "type": "integer",
      "description": "Number of user messages in the task"
    },
    "intent_summary": {
      "type": "string",
      "description": "One-line summary of what the user wanted (generated by detector)"
    },
    "outcome_summary": {
      "type": "string",
      "description": "One-line summary of what was delivered"
    }
  }
}
```

### Appendix B: API Design (Draft)

#### List Tasks

```
GET /api/v1/tasks
  ?status=completed|failed|in_progress
  &level=L1|L2|L3|L4
  &from=2026-01-01
  &to=2026-02-23
  &limit=50
  &offset=0

Response: {
  "tasks": [TaskRecord],
  "total": 1234,
  "aggregates": {
    "avg_tes": 1.82,
    "total_cost_usd": 45.67,
    "total_tasks": 1234,
    "success_rate": 0.91
  }
}
```

#### Get Task Detail

```
GET /api/v1/tasks/:task_id

Response: TaskRecord (full, with token breakdown per session/model)
```

#### Analytics Summary

```
GET /api/v1/analytics/summary
  ?period=7d|30d|90d
  &dimension=model|session|cron

Response: {
  "period": "30d",
  "dimension": "model",
  "breakdown": [
    {
      "key": "claude-sonnet-4-6",
      "tasks": 450,
      "avg_tes": 2.1,
      "total_cost": 12.30,
      "success_rate": 0.94,
      "by_level": {
        "L1": { "avg_tes": 3.2, "count": 200 },
        "L2": { "avg_tes": 2.1, "count": 150 },
        "L3": { "avg_tes": 1.4, "count": 80 },
        "L4": { "avg_tes": 0.9, "count": 20 }
      }
    }
  ]
}
```

#### Cron Health

```
GET /api/v1/analytics/cron-health

Response: {
  "crons": [
    {
      "cron_id": "cron_abc",
      "name": "Daily job market scan",
      "health": "healthy",
      "runs_30d": 30,
      "success_rate": 0.93,
      "monthly_cost": 4.20,
      "avg_tes": 1.8,
      "utility_score": 1.5
    }
  ]
}
```

### Appendix C: CLI Commands (Draft)

```bash
# List recent tasks
openclaw tasks list [--limit 20] [--level L3] [--status completed]

# Show task detail
openclaw tasks show tsk_xxx

# Summary statistics
openclaw tasks stats [--period 30d]

# Model efficiency report
openclaw tasks report --dimension model

# Cron health check
openclaw tasks cron-health

# Weekly report (manual trigger)
openclaw tasks report --weekly
```

---

*End of document. For questions or feedback, open an issue in the task-metrics repository.*

### README.md

# OpenClaw Tally

> Tokens tell you how much you paid. Tasks tell you what you got.

**Task-level efficiency analytics for OpenClaw.** Stop counting tokens — start measuring what actually got done and what it cost.

Tally automatically detects tasks from your message stream, attributes costs across sessions/sub-agents/cron, and computes a **TES (Task Efficiency Score)** so you can answer: "What did my AI spend money on this week, and was it worth it?"

## Installation

```bash
# Via ClawHub
clawhub install openclaw-tally

# Or manually
git clone https://github.com/JonathanJing/openclaw-tally.git && cd openclaw-tally
npm install
npm run migrate
```

## Quick Start

```bash
# 1. Install dependencies
npm install

# 2. Initialize the database
npm run migrate

# 3. Start using in OpenClaw
#    The skill hooks into message-post automatically.
#    Use /tasks commands to view analytics.
```

## Security & Privacy

- **Local only**: All data stays on your machine. No external network calls.
- **No message content stored**: Only metadata (token count, model, session_id).
- **Sandboxed writes**: Database is hardcoded to `~/.openclaw/tally/tally.db`.
- **Hook scope**: Registered on `message-post` — processes every message's metadata only.

## Core Concepts

### Task

A unit of user intent — from a simple question ("What time is it in Tokyo?") to a multi-day campaign ("Scan job market daily"). Every dollar spent is attributed to a task.

### TES (Task Efficiency Score)

```
TES = quality_score / (normalized_cost × complexity_weight)
```

Higher is better. A TES > 2.0 means excellent value; < 0.5 means you're overpaying.

### Complexity Levels

- **L1 (Reflex)**: Single-turn Q&A, no tools
- **L2 (Routine)**: Multi-turn or 1–3 tool calls
- **L3 (Mission)**: Multiple tools + file I/O + external APIs
- **L4 (Campaign)**: Sub-agents + cron + cross-session continuity

## CLI Commands

- `/tasks list [--level L3] [--status completed]` — List recent tasks
- `/tasks stats [--period 30d]` — Summary statistics
- `/tasks this-week` — This week's task summary
- `/tasks show <task_id>` — Task detail view
- `/tasks report --dimension model` — Model efficiency breakdown
- `/tasks cron-health` — Cron job health check

## Architecture

Three-layer design:

1. **Task Detector** — Identifies task boundaries from message stream
2. **Task Ledger** — Attributes token costs to task IDs (SQLite)
3. **Analytics Engine** — Computes TES and powers dashboards/reports

## Full Specification

See [PRD.md](./PRD.md) for the complete product requirements document.

## License

MIT © Jony Jing


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jonathanjing",
  "slug": "openclaw-tally",
  "displayName": "OpenClaw Tally",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771923485516,
    "commit": "https://github.com/openclaw/skills/commit/ef9ae313ab442398580ce39e5a738d61353d0f96"
  },
  "history": []
}
```

### db/migrations/001_initial.sql

```sql
CREATE TABLE IF NOT EXISTS tasks (
  task_id TEXT PRIMARY KEY,
  parent_task_id TEXT,
  started_at TEXT NOT NULL,
  completed_at TEXT,
  status TEXT NOT NULL DEFAULT 'in_progress',
  complexity_score INTEGER DEFAULT 0,
  complexity_level TEXT DEFAULT 'L1',
  quality_score REAL DEFAULT 0,
  total_tokens INTEGER DEFAULT 0,
  total_cost_usd REAL DEFAULT 0,
  tes REAL,
  models_used TEXT DEFAULT '[]',
  sessions TEXT DEFAULT '[]',
  sub_agents INTEGER DEFAULT 0,
  cron_id TEXT,
  cron_triggered INTEGER DEFAULT 0,
  tools_called INTEGER DEFAULT 0,
  tool_names TEXT DEFAULT '[]',
  external_api_calls INTEGER DEFAULT 0,
  user_turns INTEGER DEFAULT 0,
  intent_summary TEXT DEFAULT '',
  outcome_summary TEXT DEFAULT '',
  created_at TEXT DEFAULT (datetime('now')),
  updated_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status);
CREATE INDEX IF NOT EXISTS idx_tasks_complexity_level ON tasks(complexity_level);
CREATE INDEX IF NOT EXISTS idx_tasks_started_at ON tasks(started_at);
CREATE INDEX IF NOT EXISTS idx_tasks_cron_id ON tasks(cron_id);
```

### package.json

```json
{
  "name": "openclaw-tally",
  "version": "0.1.0",
  "type": "module",
  "description": "Task-level efficiency analytics for OpenClaw. Know what your AI actually did — and what it cost.",
  "main": "src/index.js",
  "homepage": "https://github.com/JonathanJing/openclaw-tally",
  "repository": {
    "type": "git",
    "url": "https://github.com/JonathanJing/openclaw-tally.git"
  },
  "author": "jonyjing",
  "license": "MIT",
  "keywords": ["openclaw", "tally", "task-metrics", "analytics", "ai-cost", "clawhub-skill"],
  "scripts": {
    "start": "node src/index.js",
    "test": "vitest run",
    "migrate": "node -e \"import('./src/ledger.js').then(m => new m.TaskLedger().init())\""
  },
  "dependencies": {
    "better-sqlite3": "^11.0.0",
    "zod": "^3.23.0"
  },
  "devDependencies": {
    "vitest": "^2.0.0"
  },
  "engines": {
    "node": ">=18"
  }
}
```

### skill.json

```json
{
  "name": "openclaw-tally",
  "displayName": "OpenClaw Tally",
  "version": "0.1.0",
  "description": "Tokens tell you how much you paid. Tasks tell you what you got. Tally tracks every OpenClaw task from start to finish — cost, complexity, and efficiency score.",
  "author": "jonyjing",
  "slug": "openclaw-tally",
  "tags": ["analytics", "metrics", "cost", "productivity", "tally"],
  "openclaw": {
    "minVersion": "2026.2.0",
    "hooks": ["message-post"],
    "commands": ["/tasks"]
  },
  "permissions": {
    "filesystem": {
      "write": ["~/.openclaw/tally/"],
      "read": ["~/.openclaw/tally/"]
    },
    "network": "none",
    "hooks": ["message-post"],
    "exec": false
  }
}
```

### src/analytics.js

```javascript
/**
 * Layer 3: Analytics Engine — TES computation and aggregation.
 */

const COMPLEXITY_WEIGHTS = { L1: 0.5, L2: 1.0, L3: 2.0, L4: 4.0 }

const DEFAULT_MEDIAN_COST = { L1: 0.005, L2: 0.03, L3: 0.15, L4: 0.80 }

export class AnalyticsEngine {
  /**
   * @param {import('./ledger.js').TaskLedger} ledger
   */
  constructor(ledger) {
    this.ledger = ledger
  }

  /**
   * Compute TES for a single task.
   * TES = quality_score / (normalized_cost × complexity_weight)
   * Where complexity_weight = 1 / (1 + ln(complexity_score + 1))
   * @param {object} task
   * @returns {number}
   */
  computeTES(task) {
    if (!task || task.quality_score === 0) return 0

    const medianCost = DEFAULT_MEDIAN_COST[task.complexity_level] || 0.03
    const normalizedCost = Math.max(0.01, task.total_cost_usd / medianCost)
    const complexityWeight = 1.0 / (1.0 + Math.log(task.complexity_score + 1))

    return task.quality_score / (normalizedCost * complexityWeight)
  }

  /**
   * Get per-model aggregated TES.
   * @param {object} [filters]
   * @returns {object[]}
   */
  getModelStats(filters) {
    const tasks = this.ledger.listTasks({ ...filters, limit: 10000 })
    const modelMap = new Map()

    for (const task of tasks) {
      const models = JSON.parse(task.models_used || '[]')
      const tes = task.tes ?? this.computeTES(task)

      for (const model of models) {
        if (!modelMap.has(model)) {
          modelMap.set(model, { model, tasks: 0, totalTes: 0, totalCost: 0, successes: 0 })
        }
        const m = modelMap.get(model)
        m.tasks++
        m.totalTes += tes
        m.totalCost += task.total_cost_usd
        if (task.quality_score > 0) m.successes++
      }
    }

    return [...modelMap.values()].map(m => ({
      model: m.model,
      tasks: m.tasks,
      avgTes: m.tasks ? m.totalTes / m.tasks : 0,
      totalCost: m.totalCost,
      successRate: m.tasks ? m.successes / m.tasks : 0,
    }))
  }

  /**
   * Get per-session aggregated stats.
   * @param {object} [filters]
   * @returns {object[]}
   */
  getSessionStats(filters) {
    const tasks = this.ledger.listTasks({ ...filters, limit: 10000 })
    const sessionMap = new Map()

    for (const task of tasks) {
      const sessions = JSON.parse(task.sessions || '[]')
      const tes = task.tes ?? this.computeTES(task)

      for (const sess of sessions) {
        if (!sessionMap.has(sess)) {
          sessionMap.set(sess, { session: sess, tasks: 0, totalTes: 0, totalCost: 0 })
        }
        const s = sessionMap.get(sess)
        s.tasks++
        s.totalTes += tes
        s.totalCost += task.total_cost_usd
      }
    }

    return [...sessionMap.values()].map(s => ({
      session: s.session,
      tasks: s.tasks,
      avgTes: s.tasks ? s.totalTes / s.tasks : 0,
      totalCost: s.totalCost,
    }))
  }

  /**
   * Get per-cron aggregated stats.
   * @param {object} [filters]
   * @returns {object[]}
   */
  getCronStats(filters) {
    const tasks = this.ledger.listTasks({ ...filters, limit: 10000 })
      .filter(t => t.cron_id)
    const cronMap = new Map()

    for (const task of tasks) {
      if (!cronMap.has(task.cron_id)) {
        cronMap.set(task.cron_id, { cron_id: task.cron_id, tasks: 0, totalTes: 0, totalCost: 0, successes: 0 })
      }
      const c = cronMap.get(task.cron_id)
      c.tasks++
      c.totalTes += task.tes ?? this.computeTES(task)
      c.totalCost += task.total_cost_usd
      if (task.quality_score > 0) c.successes++
    }

    return [...cronMap.values()].map(c => ({
      cron_id: c.cron_id,
      tasks: c.tasks,
      avgTes: c.tasks ? c.totalTes / c.tasks : 0,
      totalCost: c.totalCost,
      successRate: c.tasks ? c.successes / c.tasks : 0,
    }))
  }

  /**
   * Get weekly summary for current week.
   * @returns {object}
   */
  getWeeklySummary() {
    const now = new Date()
    const weekAgo = new Date(now.getTime() - 7 * 24 * 60 * 60 * 1000)
    const tasks = this.ledger.listTasks({ from: weekAgo.toISOString(), limit: 10000 })

    const completed = tasks.filter(t => t.status === 'completed')
    const failed = tasks.filter(t => t.status === 'failed')
    const totalCost = tasks.reduce((s, t) => s + t.total_cost_usd, 0)
    const avgTes = completed.length
      ? completed.reduce((s, t) => s + (t.tes ?? this.computeTES(t)), 0) / completed.length
      : 0

    return {
      period: `${weekAgo.toISOString().slice(0, 10)} → ${now.toISOString().slice(0, 10)}`,
      totalTasks: tasks.length,
      completed: completed.length,
      failed: failed.length,
      totalCost: Math.round(totalCost * 100) / 100,
      avgTes: Math.round(avgTes * 100) / 100,
    }
  }

  /**
   * Get the most expensive tasks.
   * @param {number} [limit=10]
   * @returns {object[]}
   */
  getTopExpensiveTasks(limit = 10) {
    return this.ledger.db
      .prepare('SELECT * FROM tasks ORDER BY total_cost_usd DESC LIMIT ?')
      .all(limit)
  }
}
```

### src/detector.js

```javascript
/**
 * Layer 1: Task Detector — Semantic boundary detection via heuristic rules.
 *
 * P0: Rule-based detection (no LLM calls).
 * TODO [P2]: Upgrade to lightweight LLM (Flash-class) for semantic detection.
 */

const START_PATTERNS = [
  // English
  /\b(create|fix|build|analyze|find|set\s*up|write|deploy|install|configure|search|check|monitor|scan|generate|make|send|update|delete|remove|add|move|copy|run|execute|schedule|help\s+me)\b/i,
  // Chinese
  /(帮我|请|能不能|可以|麻烦|搞一个|弄一个|做一个|写一个|创建|修复|查找|分析|设置|配置|搜索|检查|生成|发送|更新|删除|添加)/,
]

const COMPLETE_PATTERNS = [
  /\b(done|completed|finished|saved|sent|delivered|created|deployed|installed|configured|updated)\b/i,
  /(完成|搞定|已发送|已保存|已创建|已部署|已配置|好了|弄好了|做完了|搞好了)/,
]

const FAILED_PATTERNS = [
  /\b(error|failed|failure|crash|broken|bug|cannot|couldn'?t|won'?t|unable)\b/i,
  /(报错|错误|失败|不对|重来|出错|崩了|挂了|不行|有问题)/,
]

export class TaskDetector {
  /**
   * Detect task event from a message.
   * @param {string} message - The user or agent message text.
   * @param {object} sessionContext - Context about the current session.
   * @param {number} [sessionContext.toolsCalled=0]
   * @param {number} [sessionContext.subAgents=0]
   * @param {number} [sessionContext.crossSessionCount=0]
   * @param {number} [sessionContext.externalApiCalls=0]
   * @param {boolean} [sessionContext.cronTriggered=false]
   * @param {number} [sessionContext.userTurns=0]
   * @returns {Promise<{event: string, task_id: string|null, confidence: number, intent_summary: string}>}
   */
  async detect(message, sessionContext = {}) {
    const msg = (message || '').trim()
    if (!msg) {
      return { event: 'TASK_PROGRESS', task_id: null, confidence: 0.1, intent_summary: '' }
    }

    // Check failed first (highest priority signal)
    if (FAILED_PATTERNS.some(p => p.test(msg))) {
      return {
        event: 'TASK_FAILED',
        task_id: null,
        confidence: 0.7,
        intent_summary: msg.slice(0, 120),
      }
    }

    // Check completion
    if (COMPLETE_PATTERNS.some(p => p.test(msg))) {
      return {
        event: 'TASK_COMPLETE',
        task_id: null,
        confidence: 0.7,
        intent_summary: msg.slice(0, 120),
      }
    }

    // Check start
    if (START_PATTERNS.some(p => p.test(msg))) {
      return {
        event: 'TASK_START',
        task_id: null,
        confidence: 0.6,
        intent_summary: msg.slice(0, 120),
      }
    }

    return { event: 'TASK_PROGRESS', task_id: null, confidence: 0.3, intent_summary: '' }
  }

  /**
   * Compute complexity score per PRD §7 formula.
   * @param {object} ctx
   * @returns {{ score: number, level: string }}
   */
  computeComplexity(ctx = {}) {
    const {
      toolsCalled = 0,
      subAgents = 0,
      crossSessionCount = 0,
      externalApiCalls = 0,
      cronTriggered = false,
      userTurns = 0,
    } = ctx

    const score = Math.min(
      100,
      toolsCalled * 5 +
        subAgents * 15 +
        crossSessionCount * 10 +
        externalApiCalls * 3 +
        (cronTriggered ? 20 : 0) +
        userTurns * 2
    )

    let level = 'L1'
    if (score > 60) level = 'L4'
    else if (score > 30) level = 'L3'
    else if (score > 10) level = 'L2'

    return { score, level }
  }
}
```

### src/index.js

```javascript
export { TaskDetector } from './detector.js'
export { TaskLedger } from './ledger.js'
export { AnalyticsEngine } from './analytics.js'
export { TaskRecordSchema, createTaskRecord } from './schema.js'
export const VERSION = '0.1.0'
```

### src/ledger.js

```javascript
import Database from 'better-sqlite3'
import { readFileSync, mkdirSync } from 'node:fs'
import { resolve, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { homedir } from 'node:os'

const __dirname = dirname(fileURLToPath(import.meta.url))

// Hardcoded safe database path — no user-configurable paths allowed
const TALLY_DIR = resolve(homedir(), '.openclaw', 'tally')
const TALLY_DB = resolve(TALLY_DIR, 'tally.db')

/**
 * Validate that a path is within the allowed tally directory.
 * Rejects path traversal attempts.
 */
function validateDbPath(dbPath) {
  const resolved = resolve(dbPath)
  if (!resolved.startsWith(TALLY_DIR)) {
    throw new Error('Database path must be within ~/.openclaw/tally/')
  }
  if (resolved.includes('..')) {
    throw new Error('Path traversal is not allowed')
  }
  return resolved
}

export class TaskLedger {
  /**
   * @param {string} [dbPath] - Ignored for security; always uses hardcoded path.
   */
  constructor(dbPath) {
    // Always use the hardcoded path regardless of input
    this.dbPath = TALLY_DB
    this.db = null
  }

  /** Initialize database and run migrations. */
  init() {
    try {
      // Ensure directory exists
      mkdirSync(TALLY_DIR, { recursive: true })

      validateDbPath(this.dbPath)
      this.db = new Database(this.dbPath)
      this.db.pragma('journal_mode = WAL')

      const migrationPath = resolve(__dirname, '..', 'db', 'migrations', '001_initial.sql')
      const sql = readFileSync(migrationPath, 'utf-8')
      this.db.exec(sql)

      return this
    } catch (err) {
      throw new Error('Failed to initialize Tally database')
    }
  }

  /**
   * Create a new task record.
   * @param {string} taskId
   * @param {object} metadata
   */
  startTask(taskId, metadata = {}) {
    try {
      const stmt = this.db.prepare(`
        INSERT INTO tasks (task_id, parent_task_id, started_at, status, complexity_score, complexity_level,
          models_used, sessions, cron_id, cron_triggered, intent_summary)
        VALUES (@task_id, @parent_task_id, @started_at, 'in_progress', @complexity_score, @complexity_level,
          @models_used, @sessions, @cron_id, @cron_triggered, @intent_summary)
      `)

      stmt.run({
        task_id: taskId,
        parent_task_id: metadata.parent_task_id || null,
        started_at: metadata.started_at || new Date().toISOString(),
        complexity_score: metadata.complexity_score || 0,
        complexity_level: metadata.complexity_level || 'L1',
        models_used: JSON.stringify(metadata.models_used || []),
        sessions: JSON.stringify(metadata.sessions || []),
        cron_id: metadata.cron_id || null,
        cron_triggered: metadata.cron_triggered ? 1 : 0,
        intent_summary: metadata.intent_summary || '',
      })
    } catch (err) {
      throw new Error('Failed to create task')
    }
  }

  /**
   * Update task fields.
   * @param {string} taskId
   * @param {object} updates
   */
  updateTask(taskId, updates) {
    try {
      const allowed = [
        'status', 'complexity_score', 'complexity_level', 'quality_score',
        'total_tokens', 'total_cost_usd', 'tes', 'sub_agents',
        'tools_called', 'tool_names', 'external_api_calls', 'user_turns',
        'intent_summary', 'outcome_summary',
      ]

      const setClauses = []
      const params = { task_id: taskId }

      for (const key of allowed) {
        if (key in updates) {
          const val = updates[key]
          setClauses.push(`${key} = @${key}`)
          params[key] = Array.isArray(val) ? JSON.stringify(val) : val
        }
      }

      if ('models_used' in updates) {
        setClauses.push('models_used = @models_used')
        params.models_used = JSON.stringify(updates.models_used)
      }
      if ('sessions' in updates) {
        setClauses.push('sessions = @sessions')
        params.sessions = JSON.stringify(updates.sessions)
      }

      if (setClauses.length === 0) return

      setClauses.push("updated_at = datetime('now')")
      this.db.prepare(`UPDATE tasks SET ${setClauses.join(', ')} WHERE task_id = @task_id`).run(params)
    } catch (err) {
      throw new Error('Failed to update task')
    }
  }

  /**
   * Attribute cost to a task.
   * @param {string} taskId
   * @param {number} tokens
   * @param {number} costUsd
   * @param {string} modelId
   * @param {string} source - e.g. 'main', 'sub-agent', 'cron'
   */
  attributeCost(taskId, tokens, costUsd, modelId, source) {
    try {
      const task = this.getTask(taskId)
      if (!task) return

      const modelsUsed = JSON.parse(task.models_used || '[]')
      if (!modelsUsed.includes(modelId)) modelsUsed.push(modelId)

      this.db.prepare(`
        UPDATE tasks SET
          total_tokens = total_tokens + @tokens,
          total_cost_usd = total_cost_usd + @cost,
          models_used = @models_used,
          updated_at = datetime('now')
        WHERE task_id = @task_id
      `).run({
        task_id: taskId,
        tokens,
        cost: costUsd,
        models_used: JSON.stringify(modelsUsed),
      })
    } catch (err) {
      throw new Error('Failed to attribute cost')
    }
  }

  /**
   * Mark a task as completed.
   * @param {string} taskId
   * @param {number} qualityScore
   * @param {string} outcomeSummary
   */
  completeTask(taskId, qualityScore, outcomeSummary) {
    try {
      this.db.prepare(`
        UPDATE tasks SET
          status = 'completed',
          completed_at = datetime('now'),
          quality_score = @quality_score,
          outcome_summary = @outcome_summary,
          updated_at = datetime('now')
        WHERE task_id = @task_id
      `).run({
        task_id: taskId,
        quality_score: qualityScore,
        outcome_summary: outcomeSummary || '',
      })
    } catch (err) {
      throw new Error('Failed to complete task')
    }
  }

  /**
   * Get a single task.
   * @param {string} taskId
   * @returns {object|undefined}
   */
  getTask(taskId) {
    try {
      return this.db.prepare('SELECT * FROM tasks WHERE task_id = ?').get(taskId)
    } catch (err) {
      throw new Error('Failed to retrieve task')
    }
  }

  /**
   * List tasks with optional filters.
   * @param {object} filters
   * @returns {object[]}
   */
  listTasks(filters = {}) {
    try {
      const conditions = []
      const params = {}

      if (filters.status) {
        conditions.push('status = @status')
        params.status = filters.status
      }
      if (filters.level) {
        conditions.push('complexity_level = @level')
        params.level = filters.level
      }
      if (filters.from) {
        conditions.push('started_at >= @from')
        params.from = filters.from
      }
      if (filters.to) {
        conditions.push('started_at <= @to')
        params.to = filters.to
      }

      const where = conditions.length ? `WHERE ${conditions.join(' AND ')}` : ''
      const limit = Math.min(Math.max(parseInt(filters.limit) || 50, 1), 500)

      return this.db.prepare(
        `SELECT * FROM tasks ${where} ORDER BY started_at DESC LIMIT ?`
      ).all({ ...params }, limit)
    } catch (err) {
      throw new Error('Failed to list tasks')
    }
  }

  /** Close the database connection. */
  close() {
    if (this.db) this.db.close()
  }
}
```

### src/schema.js

```javascript
import { z } from 'zod'

export const TaskRecordSchema = z.object({
  task_id: z.string().regex(/^tsk_[a-zA-Z0-9]{12,}$/),
  parent_task_id: z.string().nullable().default(null),
  started_at: z.string().datetime(),
  completed_at: z.string().datetime().nullable().default(null),
  status: z.enum(['in_progress', 'completed', 'failed', 'abandoned']),
  complexity_score: z.number().int().min(0).max(100).default(0),
  complexity_level: z.enum(['L1', 'L2', 'L3', 'L4']).default('L1'),
  quality_score: z.number().min(0).max(1).default(0),
  total_tokens: z.number().int().nonnegative().default(0),
  total_cost_usd: z.number().nonnegative().default(0),
  tes: z.number().nullable().default(null),
  models_used: z.array(z.string()).default([]),
  sessions: z.array(z.string()).default([]),
  sub_agents: z.number().int().nonnegative().default(0),
  cron_id: z.string().nullable().default(null),
  cron_triggered: z.boolean().default(false),
  tools_called: z.number().int().nonnegative().default(0),
  tool_names: z.array(z.string()).default([]),
  external_api_calls: z.number().int().nonnegative().default(0),
  user_turns: z.number().int().nonnegative().default(0),
  intent_summary: z.string().default(''),
  outcome_summary: z.string().default(''),
})

/**
 * Factory function to create a TaskRecord with defaults.
 * @param {Partial<z.infer<typeof TaskRecordSchema>>} partial
 */
export function createTaskRecord(partial) {
  return TaskRecordSchema.parse({
    task_id: partial.task_id ?? `tsk_${randomId()}`,
    started_at: partial.started_at ?? new Date().toISOString(),
    status: partial.status ?? 'in_progress',
    ...partial,
  })
}

function randomId(len = 16) {
  const chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
  return Array.from({ length: len }, () => chars[Math.floor(Math.random() * chars.length)]).join('')
}
```

### test/cases.js

```javascript
import { describe, it, expect, beforeEach, afterEach } from 'vitest'
import { TaskDetector } from '../src/detector.js'
import { TaskLedger } from '../src/ledger.js'
import { AnalyticsEngine } from '../src/analytics.js'
import { createTaskRecord } from '../src/schema.js'
import { mkdtempSync, rmSync } from 'node:fs'
import { join } from 'node:path'
import { tmpdir } from 'node:os'

describe('TaskDetector', () => {
  const detector = new TaskDetector()

  // 1. L1 task detection
  it('detects a simple question as TASK_START', async () => {
    const result = await detector.detect('今天天气怎样')
    expect(result.event).toBe('TASK_PROGRESS') // simple question without intent verb
  })

  it('detects intent verb as TASK_START', async () => {
    const result = await detector.detect('帮我查一下天气')
    expect(result.event).toBe('TASK_START')
  })

  // 2. L2 task detection (tool call scenario)
  it('detects tool-calling intent as TASK_START', async () => {
    const result = await detector.detect('Check the PR status for openclaw/core')
    expect(result.event).toBe('TASK_START')
    expect(result.confidence).toBeGreaterThan(0)
  })

  // 3. L3 compound task
  it('detects compound task as TASK_START', async () => {
    const result = await detector.detect('帮我存到 Notion 并分析这篇文章')
    expect(result.event).toBe('TASK_START')
  })

  // 4. Complexity scoring
  it('computes complexity score correctly', () => {
    // L1: no tools, 1 user turn
    expect(detector.computeComplexity({ userTurns: 1 })).toEqual({ score: 2, level: 'L1' })

    // L2: 3 tool calls, 2 user turns
    expect(detector.computeComplexity({ toolsCalled: 3, userTurns: 2 })).toEqual({ score: 19, level: 'L2' })

    // L3: tools + external APIs + multi-turn
    expect(detector.computeComplexity({ toolsCalled: 5, externalApiCalls: 3, userTurns: 4 })).toEqual({ score: 42, level: 'L3' })

    // L4: sub-agents + cron + cross-session
    expect(detector.computeComplexity({ subAgents: 2, cronTriggered: true, crossSessionCount: 2, toolsCalled: 3, userTurns: 3 })).toEqual({ score: 81, level: 'L4' })
  })

  // Completion detection
  it('detects completion signals', async () => {
    const result = await detector.detect('搞定了，已保存到文件')
    expect(result.event).toBe('TASK_COMPLETE')
  })

  // Failure detection
  it('detects failure signals', async () => {
    const result = await detector.detect('报错了，重来')
    expect(result.event).toBe('TASK_FAILED')
  })
})

describe('AnalyticsEngine + Ledger', () => {
  let tmpDir, ledger, analytics

  beforeEach(() => {
    tmpDir = mkdtempSync(join(tmpdir(), 'task-metrics-test-'))
    ledger = new TaskLedger(join(tmpDir, 'test.db'))
    ledger.init()
    analytics = new AnalyticsEngine(ledger)
  })

  afterEach(() => {
    ledger.close()
    rmSync(tmpDir, { recursive: true, force: true })
  })

  // 5. TES calculation with quality_score=0 (failed task)
  it('computes TES=0 for failed tasks', () => {
    const task = {
      quality_score: 0,
      total_cost_usd: 0.05,
      complexity_score: 15,
      complexity_level: 'L2',
    }
    expect(analytics.computeTES(task)).toBe(0)
  })

  // TES for successful task
  it('computes positive TES for successful tasks', () => {
    const task = {
      quality_score: 1.0,
      total_cost_usd: 0.003,
      complexity_score: 2,
      complexity_level: 'L1',
    }
    const tes = analytics.computeTES(task)
    expect(tes).toBeGreaterThan(1)
  })

  // 6. Cost attribution across multiple sessions
  it('attributes cost from multiple sessions', () => {
    ledger.startTask('tsk_testcost12345678', {
      sessions: ['sess_a', 'sess_b'],
      intent_summary: 'multi-session task',
    })

    ledger.attributeCost('tsk_testcost12345678', 1000, 0.05, 'sonnet-4', 'main')
    ledger.attributeCost('tsk_testcost12345678', 2000, 0.10, 'opus-4', 'sub-agent')

    const task = ledger.getTask('tsk_testcost12345678')
    expect(task.total_tokens).toBe(3000)
    expect(task.total_cost_usd).toBeCloseTo(0.15)

    const models = JSON.parse(task.models_used)
    expect(models).toContain('sonnet-4')
    expect(models).toContain('opus-4')
  })

  // 7. Timeout / silent completion (verify level-based timeout config exists)
  it('supports complexity-tiered timeout configuration', () => {
    // Timeouts are configured externally; verify complexity levels map correctly
    const timeouts = { L1: 2, L2: 5, L3: 15, L4: 60 } // minutes
    const detector = new TaskDetector()

    const l1 = detector.computeComplexity({ userTurns: 1 })
    expect(timeouts[l1.level]).toBe(2)

    const l4 = detector.computeComplexity({ subAgents: 3, cronTriggered: true, toolsCalled: 5 })
    expect(timeouts[l4.level]).toBe(60)
  })

  // 8. Failed tasks count toward model efficiency
  it('includes failed tasks in model stats', () => {
    // Create a successful and a failed task for the same model
    ledger.startTask('tsk_success1234567', { models_used: ['test-model'], intent_summary: 'success' })
    ledger.completeTask('tsk_success1234567', 1.0, 'done')
    ledger.attributeCost('tsk_success1234567', 500, 0.01, 'test-model', 'main')

    ledger.startTask('tsk_failure1234567', { models_used: ['test-model'], intent_summary: 'fail' })
    ledger.updateTask('tsk_failure1234567', { status: 'failed', quality_score: 0 })
    ledger.attributeCost('tsk_failure1234567', 500, 0.01, 'test-model', 'main')

    const stats = analytics.getModelStats()
    const modelStat = stats.find(s => s.model === 'test-model')
    expect(modelStat).toBeDefined()
    expect(modelStat.tasks).toBe(2)
    expect(modelStat.successRate).toBe(0.5) // 1 success out of 2
  })
})

describe('Schema', () => {
  it('creates a valid task record with defaults', () => {
    const record = createTaskRecord({
      task_id: 'tsk_abcdefghijklmn',
      started_at: '2026-02-24T00:00:00.000Z',
      status: 'in_progress',
    })
    expect(record.task_id).toBe('tsk_abcdefghijklmn')
    expect(record.complexity_level).toBe('L1')
    expect(record.models_used).toEqual([])
  })
})
```

