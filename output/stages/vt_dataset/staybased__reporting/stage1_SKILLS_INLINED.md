---
name: reporting
description: |
  Standardized templates for periodic reports, system audits, revenue tracking, and progress logs.
  All output goes to workspace/artifacts/ directory.

  Use when: generating periodic reports, system audits, performance reviews, revenue tracking,
  weekly retrospectives, daily progress logs, full workspace audits.

  Don't use when: ad-hoc status updates in chat, quick summaries in Discord,
  one-off answers to "how's it going?", real-time dashboards.

  Negative examples:
  - "Give me a quick update" → No. Just answer in chat.
  - "What's the weather?" → No. This is for structured reports.
  - "Post a status to Discord" → No. Just send a message.

  Edge cases:
  - Mid-week report requested → Use weekly template but note partial week.
  - Audit requested for single subsystem → Use full audit template, mark other sections N/A.
  - Revenue snapshot with $0 revenue → Still generate it. Zeros are data.
version: "1.0"
---

# Reporting — Standardized Report Templates

All reports output to `workspace/artifacts/` with naming convention:
`{type}-{YYYY-MM-DD}.md`

---

## Report Types

### 1. Weekly Retrospective

**File:** `artifacts/weekly-retro-YYYY-MM-DD.md`
**Cadence:** Sunday evening
**Template:** `templates/weekly-retro.md`

Covers: revenue, agent economy, what shipped, what stalled, service uptime, next week priorities.

### 2. Full System Audit

**File:** `artifacts/full-audit-YYYY-MM-DD.md`
**Cadence:** Monthly or on-demand
**Template:** `templates/full-audit.md`

Covers: executive summary, revenue pipeline, workflow gaps, agent utilization, infrastructure efficiency, tool inventory, cron effectiveness, strategy assessment, content status, recommendations.

### 3. Daily Progress Log

**File:** `artifacts/daily-log-YYYY-MM-DD.md`
**Cadence:** End of day
**Template:** `templates/daily-log.md`

Covers: tasks completed, decisions made, blockers, tomorrow's priorities.

### 4. Revenue Snapshot

**File:** `artifacts/revenue-YYYY-MM-DD.md`
**Cadence:** Weekly or on-demand
**Template:** `templates/revenue-snapshot.md`

Covers: income by stream, expenses, net P&L, progress toward goals, trading performance.

---

## Templates

See `templates/` directory for each template file. All use `{{PLACEHOLDER}}` syntax for variable substitution.

---

## Output Standards

- All reports go to `workspace/artifacts/`
- Use ISO dates in filenames
- Include generation timestamp and author at bottom
- Include "Executive Summary" at top for reports >1 page
- Link to source data where possible

## [Additional Markdown]

### templates/daily-log.md

# 📝 Daily Progress — {{DATE}}

## Completed
- {{TASK_1}}
- {{TASK_2}}

## Decisions Made
- {{DECISION_1}}

## Blockers
- {{BLOCKER_1}}

## Revenue Impact
- Revenue generated today: ${{REV}}
- Trading P&L: ${{PL}}

## Tomorrow's Priorities
1. {{P1}}
2. {{P2}}
3. {{P3}}

---
_Generated: {{TIMESTAMP}}_

### templates/full-audit.md

# Full Workspace Audit — {{DATE}}

## Executive Summary
{{EXEC_SUMMARY}}

---

## 1. Revenue Pipeline Analysis
### Active Revenue Streams
| Stream | Status | Blocker | Realistic Revenue |
|--------|--------|---------|-------------------|
| {{STREAM}} | {{STATUS}} | {{BLOCKER}} | {{ESTIMATE}} |

### Realistic Path to Goal
{{PATH_ANALYSIS}}

## 2. Workflow Gaps
{{WORKFLOW_GAPS}}

## 3. Agent Family Utilization
| Agent | Jobs Done | Actually Used? | Assignment |
|-------|-----------|----------------|------------|
| {{AGENT}} | {{JOBS}} | {{USED}} | {{ASSIGNMENT}} |

## 4. Infrastructure Efficiency
{{INFRA_ASSESSMENT}}

## 5. Tool & Script Inventory
### Working & Useful
| Script | Purpose | Status |
|--------|---------|--------|
| {{SCRIPT}} | {{PURPOSE}} | {{STATUS}} |

### Dead Code / Low Value
{{DEAD_CODE}}

## 6. Cron Job Effectiveness
| Time | Job | Producing Value? |
|------|-----|-----------------|
| {{TIME}} | {{JOB}} | {{VALUE}} |

## 7. Strategy Assessment
{{STRATEGY}}

## 8. Content & Marketing Status
{{CONTENT_STATUS}}

## 9. Specific Recommendations (Ranked)
| # | Action | Expected Impact | Effort | Timeline |
|---|--------|----------------|--------|----------|
| {{N}} | {{ACTION}} | {{IMPACT}} | {{EFFORT}} | {{TIMELINE}} |

---
_Generated: {{TIMESTAMP}}_
_Auditor: {{AUTHOR}}_

### templates/revenue-snapshot.md

# 💰 Revenue Snapshot — {{DATE}}

## Income
| Stream | Amount | Notes |
|--------|--------|-------|
| Gumroad | ${{GUMROAD}} | |
| Trading | ${{TRADING}} | |
| Services | ${{SERVICES}} | |
| Other | ${{OTHER}} | |
| **Total** | **${{TOTAL}}** | |

## Expenses
| Item | Amount |
|------|--------|
| Twilio | ${{TWILIO}} |
| Cloud API | ${{API}} |
| Other | ${{OTHER_EXP}} |
| **Total** | **${{TOTAL_EXP}}** |

## Net P&L: ${{NET}}

## Progress
- Goal: ${{GOAL}}
- Current: ${{CURRENT}}
- Progress: {{PROGRESS}}%
- Runway: {{RUNWAY}}

## Trading Performance
- Trades executed: {{TRADES}}
- Win rate: {{WIN_RATE}}%
- Avg return per trade: {{AVG_RETURN}}%
- Total trading P&L: ${{TRADE_PL}}

---
_Generated: {{TIMESTAMP}}_

### templates/weekly-retro.md

# 📊 Weekly Report — {{WEEK}}

## Revenue
- Gumroad sales: ${{SALES}}
- Trading P&L: ${{TRADING_PL}}
- Service revenue: ${{SERVICE_REV}}
- Other income: ${{OTHER}}
- **Total: ${{TOTAL}}**
- Progress toward $1,800 goal: {{PROGRESS}}%

## Agent Economy
- Jobs run: {{JOBS}}
- Estimated tokens spent: {{TOKENS}}
- Shippable outputs: {{SHIPPABLE}}
- Research outputs: {{RESEARCH}}
- Waste: {{WASTE}}
- Cloud cost avoided (local routing): ${{AVOIDED}}

## What Shipped
{{SHIPPED_LIST}}

## What Stalled
{{STALLED_LIST}}

## Strike Alerts
{{STRIKES}}

## Services Uptime
- The Reef: {{REEF_UPTIME}}
- n8n: {{N8N_UPTIME}}
- Ollama: {{OLLAMA_UPTIME}}

## Next Week Priorities
1. {{P1}}
2. {{P2}}
3. {{P3}}

---
_Generated: {{TIMESTAMP}}_
_Author: {{AUTHOR}}_


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "staybased",
  "slug": "reporting",
  "displayName": "Reporting",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770927810984,
    "commit": "https://github.com/openclaw/skills/commit/d6d0cde1a3d3e5f76bd32a43420adbaa656f5726"
  },
  "history": []
}
```

