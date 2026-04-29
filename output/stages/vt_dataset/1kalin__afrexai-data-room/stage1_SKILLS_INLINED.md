# Data Room Builder

Build a structured virtual data room checklist and folder hierarchy for fundraising, M&A, or due diligence.

## When to Use
- Preparing to raise a funding round (Seed through Series C+)
- Selling a business or going through M&A due diligence
- Responding to investor or acquirer document requests
- Organizing company records for board governance

## How It Works

User provides: company stage, industry, round type (or M&A), and any specific investor requests.

You generate:

### 1. Folder Structure
A complete directory tree organized by category:
- **Corporate** — Articles of incorporation, bylaws, board minutes, cap table, shareholder agreements
- **Financial** — P&L (3 years + projections), balance sheet, cash flow, burn rate, revenue breakdown, tax returns
- **Legal** — IP assignments, employment agreements, NDAs, litigation history, regulatory filings
- **Commercial** — Customer contracts, pipeline, churn data, pricing history, partnership agreements
- **Product & Tech** — Architecture docs, security audit, uptime history, roadmap, tech stack summary
- **HR & Team** — Org chart, key employee bios, compensation summary, option pool, hiring plan
- **Compliance** — Data privacy (GDPR/CCPA), insurance certificates, permits, audit reports

### 2. Document Checklist
For each folder, a prioritized checklist:
- 🔴 **Must-have** — Deal won't close without it
- 🟡 **Should-have** — Expected, absence raises questions
- 🟢 **Nice-to-have** — Shows maturity, not required

### 3. Gap Analysis
Compare what the user has against the checklist. Flag missing documents with urgency level and estimated time to produce.

### 4. Access Control Recommendations
- Which documents go in the "teaser" (pre-NDA)
- Which require NDA
- Which are management-presentation-only
- Watermarking and download restrictions

## Rules
- Tailor depth to company stage — don't ask a pre-seed startup for 3 years of audited financials
- Flag documents that typically need legal review before sharing
- Include estimated prep time for each missing document
- Output as Markdown checklist (copy-paste into Notion, Google Docs, or actual data room platform)

## Output Format
Markdown with nested checklists. Each item: `- [ ] Document Name` with priority tag and notes.

## [Additional Markdown]

### README.md

# Data Room Builder

Generate a complete virtual data room structure, document checklist, and gap analysis for fundraising or M&A — in minutes, not weeks.

## What You Get
- Full folder hierarchy tailored to your stage and round type
- Prioritized document checklist (must-have / should-have / nice-to-have)
- Gap analysis with urgency flags and estimated prep time
- Access control recommendations (pre-NDA vs post-NDA vs management-only)

## Use Cases
- **Fundraising**: Seed to Series C+ — know exactly what investors expect before they ask
- **M&A**: Buyer-side or seller-side due diligence prep
- **Board governance**: Keep your house in order between rounds
- **Acqui-hire**: Lighter-weight checklist for team-focused deals

## Install
```
clawhub install afrexai-data-room
```

## Quick Start
Tell your agent:
> "Build a data room checklist for a Series A SaaS raise. We have 18 months of revenue, 12 employees, US-based."

---

**Running a SaaS company?** The [AfrexAI SaaS Context Pack](https://afrexai-cto.github.io/context-packs/) ($47) gives your AI agent deep knowledge of SaaS metrics, fundraising, churn analysis, and growth ops — so it works like a fractional COO.

**Find your biggest efficiency gaps first** → [AI Revenue Leak Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) (free, 2 minutes).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-data-room",
  "displayName": "Data Room Checklist",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771767781732,
    "commit": "https://github.com/openclaw/skills/commit/9202325bc1a23367da3ddb5740c2dcd64eba6b71"
  },
  "history": []
}
```

