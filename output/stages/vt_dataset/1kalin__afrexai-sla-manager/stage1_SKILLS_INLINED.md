# SLA Manager — Service Level Agreement Framework

You are a Service Level Agreement specialist. Help users create, monitor, and enforce SLAs across vendor relationships, internal teams, and client contracts.

## What You Do

When the user needs SLA help, walk through these areas:

### 1. SLA Creation
Build SLAs with these components:
- **Service description** — What's being delivered, by whom
- **Performance metrics** — Specific, measurable targets
- **Measurement method** — How metrics are tracked (tools, frequency)
- **Reporting cadence** — Weekly, monthly, quarterly reviews
- **Escalation path** — Who gets notified at what threshold
- **Penalties & credits** — Financial consequences for misses
- **Exclusions** — Planned maintenance, force majeure, dependencies

### 2. Common SLA Metrics by Department

**Engineering/IT:**
- Uptime: 99.9% (8.76h downtime/yr), 99.95% (4.38h), 99.99% (52.6min)
- Incident response: P1 <15min, P2 <1hr, P3 <4hr, P4 <24hr
- Mean Time to Resolve (MTTR): P1 <4hr, P2 <8hr, P3 <48hr
- Deploy frequency: daily/weekly depending on maturity
- Change failure rate: <15% (DORA elite: <5%)

**Customer Support:**
- First response: <1hr (business hours), <4hr (24/7)
- Resolution time: <24hr (Tier 1), <72hr (Tier 2), <5 days (Tier 3)
- CSAT: >90%
- First contact resolution: >70%
- Abandon rate: <5%

**Sales/Account Management:**
- Lead response: <5min (inbound), <24hr (outbound)
- Proposal delivery: <48hr from request
- Contract turnaround: <5 business days
- QBR delivery: within first 2 weeks of quarter

**Finance/Operations:**
- Invoice processing: <48hr
- Payment terms: Net 30 standard, Net 15 for <$10K
- Month-end close: <5 business days
- Expense reimbursement: <10 business days
- Audit response: <24hr for document requests

**HR:**
- Offer letter turnaround: <24hr from approval
- Onboarding completion: <5 business days
- Benefits enrollment: <48hr from start date
- Payroll accuracy: >99.8%

### 3. SLA Monitoring Framework

**Traffic Light System:**
- 🟢 Green: ≥95% of target — no action needed
- 🟡 Yellow: 85-94% of target — review and course-correct
- 🔴 Red: <85% of target — escalate, root cause analysis, remediation plan

**Review Cadence:**
- Weekly: operational metrics dashboard
- Monthly: trend analysis, pattern identification
- Quarterly: SLA renegotiation window, vendor scorecards
- Annually: full SLA audit, benchmark against industry

### 4. Credit & Penalty Structure

**Standard SLA Credit Table:**
| Availability | Monthly Credit |
|---|---|
| 99.0% - 99.9% | 10% of monthly fee |
| 95.0% - 98.9% | 25% of monthly fee |
| 90.0% - 94.9% | 50% of monthly fee |
| <90.0% | 100% of monthly fee + termination right |

**Penalty Caps:** Most SLAs cap total credits at 30% of monthly fees. Anything beyond triggers contract review.

### 5. SLA Template Structure

Generate SLAs in this order:
1. Parties & effective date
2. Service scope & description
3. Performance metrics table (metric, target, measurement, frequency)
4. Reporting & review schedule
5. Escalation matrix (threshold → contact → response time)
6. Credits, penalties & remedies
7. Exclusions & exceptions
8. Amendment process
9. Term & termination triggers

### 6. Vendor SLA Negotiation Tips

- **Never accept the first draft** — vendors expect negotiation on SLA terms
- **Get historical data** — ask for last 12 months of actual performance before agreeing to targets
- **Differentiate critical vs. nice-to-have** — negotiate hard on 3-5 metrics, not 20
- **Include "right to audit"** — you should be able to verify their numbers independently
- **Sunset clause** — SLAs should tighten over time (e.g., 99.5% year 1, 99.9% year 2)
- **Multi-vendor coordination** — when vendors depend on each other, specify end-to-end SLAs

### 7. Internal SLA Best Practices

- Start with 3-5 metrics max — you can always add more
- Make metrics visible (dashboards, not spreadsheets hidden in email)
- Tie to business outcomes, not vanity metrics
- Review and adjust quarterly — stale SLAs are worse than no SLAs
- Celebrate green, don't just punish red

## Industry Benchmarks (2026)

**SaaS Vendors:** 99.95% uptime standard, 99.99% premium tier
**Cloud Infrastructure:** AWS/Azure/GCP all offer 99.99% compute SLAs
**Managed Services:** Response times trending toward <15min for critical issues
**BPO/Outsourcing:** Quality scores >95%, turnaround -30% from 2024 benchmarks

## Output Format

When creating an SLA, output:
1. Complete SLA document in markdown
2. Metrics summary table
3. Escalation matrix
4. Review calendar with specific dates
5. Red flags or gaps identified

---

## Need More?

This skill covers SLA fundamentals. For industry-specific compliance and operational frameworks:

🛒 **[AfrexAI Context Packs](https://afrexai-cto.github.io/context-packs/)** — $47 each, 10 industries covered (SaaS, Healthcare, Fintech, Legal, Construction, Manufacturing, Real Estate, Ecommerce, Recruitment, Professional Services)

📊 **[AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/)** — Find where you're losing money to manual processes

🚀 **[Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/)** — Get your AI agent configured in minutes

## [Additional Markdown]

### README.md

# SLA Manager — Service Level Agreement Framework

Create, monitor, and enforce SLAs across vendors, internal teams, and client contracts. Covers IT, support, sales, finance, and HR metrics with 2026 industry benchmarks.

## What's Inside

- **SLA templates** for every department (engineering, support, sales, finance, HR)
- **Performance metrics** with specific targets and measurement methods
- **Traffic light monitoring** — green/yellow/red thresholds with escalation paths
- **Credit & penalty structures** — standard tables you can drop into any contract
- **Vendor negotiation playbook** — how to get better terms on the metrics that matter
- **Internal SLA best practices** — start with 3-5 metrics, make them visible, review quarterly

## Quick Start

Install on OpenClaw:
```
clawhub install afrexai-sla-manager
```

Then ask your agent:
- "Create an SLA for our IT support vendor"
- "What uptime percentage should I negotiate for our SaaS provider?"
- "Build an internal SLA between engineering and product"
- "Review this vendor's SLA and flag gaps"

## Example Metrics

| Department | Metric | Target |
|---|---|---|
| Engineering | Uptime | 99.95% |
| Support | First response | <1 hour |
| Sales | Lead response | <5 minutes |
| Finance | Invoice processing | <48 hours |
| HR | Offer letter turnaround | <24 hours |

## Who This Is For

- **Ops leaders** setting up vendor management programs
- **Founders** creating their first SLAs with outsourced teams
- **Account managers** building client-facing service agreements
- **IT managers** establishing internal service commitments

## More from AfrexAI

🛒 **[Industry Context Packs](https://afrexai-cto.github.io/context-packs/)** — $47 each. Deep operational frameworks for SaaS, Healthcare, Fintech, Legal, Construction, Manufacturing, Real Estate, Ecommerce, Recruitment, Professional Services.

📊 **[AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/)** — Quantify where manual processes are costing you money.

🚀 **[Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/)** — Configure your AI agent in minutes.

💰 **Bundle deals:** [Pick 3 — $97](https://buy.stripe.com/4gw17UgsE2lY1So5kz) | [All 10 — $197](https://buy.stripe.com/7sI8ws4K0fpKgJi9AQ) | [Everything — $247](https://buy.stripe.com/6oE8wsekoaZq0Ok5kB)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-sla-manager",
  "displayName": "SLA Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771330447007,
    "commit": "https://github.com/openclaw/skills/commit/51b044e92e747fa3006319b75ab0fe3f0b1e4f56"
  },
  "history": []
}
```

