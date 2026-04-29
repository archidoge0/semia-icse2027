# Stakeholder Report Generator

Generate executive-ready stakeholder reports from raw project data. Covers status updates, risk flags, milestone tracking, budget variance, and next-period outlook.

## When to Use
- Weekly/monthly stakeholder updates
- Board meeting prep
- Investor updates
- Client project status reports
- Internal leadership briefings

## How It Works

The agent structures your raw inputs into a polished report with these sections:

### 1. Executive Summary (3-5 sentences)
- What happened this period
- Key wins and blockers
- Overall health: 🟢 On Track | 🟡 At Risk | 🔴 Off Track

### 2. Milestone Tracker
| Milestone | Target Date | Status | Notes |
|-----------|------------|--------|-------|
| (filled from your input) | | | |

### 3. Budget & Resource Snapshot
- Spend vs. budget (% variance)
- Burn rate trend
- Resource utilization highlights

### 4. Risk Register
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| (identified from your input) | H/M/L | H/M/L | Action plan |

### 5. Key Decisions Needed
- Decisions that require stakeholder input this period
- Deadlines for each decision

### 6. Next Period Outlook
- Planned deliverables
- Upcoming milestones
- Known dependencies

## Usage

Tell the agent:
```
Generate a stakeholder report for [project name].
Period: [date range]
Key updates: [paste raw notes, metrics, or bullet points]
Audience: [board / investors / client / internal leadership]
```

The agent adapts tone and detail level based on audience:
- **Board/Investors**: High-level, financial focus, strategic framing
- **Client**: Deliverable-focused, professional, no internal details
- **Internal leadership**: Candid, operational detail, resource asks

## Tips
- Feed it messy notes — the agent structures them for you
- Include numbers whenever possible (hours, dollars, percentages)
- Mention blockers explicitly — the agent will flag them in the risk register
- Run it weekly to build a paper trail of project health over time

## Output Format
Markdown by default. Ask for "slide-ready" to get condensed bullet points suitable for presentation decks.

---

Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — AI Context Packs for business teams that ship.

## [Additional Markdown]

### README.md

# Stakeholder Report Generator

Turn messy project notes into executive-ready stakeholder reports in seconds.

Covers: executive summary, milestone tracking, budget variance, risk register, decision log, and next-period outlook. Adapts tone for board, investors, clients, or internal leadership.

## Why This Exists

Writing stakeholder reports eats 2-4 hours per week for most project leads. This skill turns raw bullet points into a structured report your CFO would approve.

## What You Get

- **Executive Summary** with health indicator (🟢🟡🔴)
- **Milestone Tracker** with status and dates
- **Budget Snapshot** with variance and burn rate
- **Risk Register** with likelihood, impact, and mitigations
- **Decision Log** for items needing stakeholder input
- **Next Period Outlook** with planned deliverables

## Quick Start

Install in OpenClaw:
```
clawhub install afrexai-stakeholder-report
```

Then tell your agent:
```
Generate a stakeholder report for Project Atlas.
Period: Feb 3-14, 2026
Updates: Shipped auth module, 2 days behind on API integration,
budget at 78% with 60% of scope complete, need decision on
vendor switch by Feb 20.
Audience: board
```

## Need More?

This skill handles the reporting layer. For the full operational toolkit — financial modeling, compliance frameworks, capacity planning, and 10 industry-specific context packs:

**[Browse AfrexAI Context Packs →](https://afrexai-cto.github.io/context-packs/)**

- 10 Industry Packs — $47 each
- Pick 3 Bundle — $97
- All 10 — $197
- Everything Bundle — $247

**[Free AI Revenue Calculator →](https://afrexai-cto.github.io/ai-revenue-calculator/)** — Find where your business is leaking money to manual processes.

**[Agent Setup Wizard →](https://afrexai-cto.github.io/agent-setup/)** — Configure your AI agent stack in 5 minutes.

---

Built by AfrexAI 🖤💛


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-stakeholder-report",
  "displayName": "Stakeholder Report Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770977600728,
    "commit": "https://github.com/openclaw/skills/commit/fc1a7cb41ac2ddee5370404848b2500718899d2d"
  },
  "history": []
}
```

