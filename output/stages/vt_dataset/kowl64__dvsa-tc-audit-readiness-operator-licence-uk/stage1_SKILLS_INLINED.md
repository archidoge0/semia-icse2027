---
name: dvsa-tc-audit-readiness-operator-licence-uk
description: Builds DVSA/Traffic Commissioner “show me” audit readiness checklists and evidence indexes. USE WHEN preparing for audits or operator licence scrutiny.
---

# DVSA & Traffic Commissioner Audit Readiness (UK)

## PURPOSE
Produce “show me” readiness materials: today’s checklist, an evidence index, and a gaps register aligned to operator-licence sensitivity and audit expectations.

## WHEN TO USE
- “Prep me for a DVSA visit and give me a checklist for today.”
- “Create a customer audit response pack for [CUSTOMER] and list gaps.”
- “Build an evidence index for operator licence compliance.”
- “What should we have ready to show an auditor today?”

DO NOT USE WHEN…
- The request is generic compliance chat with no artefact needed.
- Pure operations/customer service requests (routes/pricing/performance) not compliance-led.

## INPUTS
- REQUIRED:
  - Audit context (DVSA visit / TC inquiry readiness / customer audit) and date
  - Scope: which depot/operating centre/fleet, and period (e.g., last 28/90 days)
- OPTIONAL:
  - Your internal SOPs/policies (paste text) and retention rules
  - Prior audit findings/actions
- EXAMPLES:
  - “DVSA site visit today at Depot X; need show-me checklist and evidence index.”

## OUTPUTS
- `dvsa-visit-today-checklist.md`
- `audit-evidence-index.md` (Excel-ready table)
- `gaps-register.md`
- Success criteria:
  - Practical, checkable items
  - Clear “where to find it” references
  - Highlights operator licence sensitivities (without legal claims beyond your policy text)

## WORKFLOW
1. Confirm audit type and scope.
   - IF missing → **STOP AND ASK THE USER** for audit type, depot/fleet, and time period.
2. Generate today’s “show me” checklist using `assets/dvsa-visit-today-checklist-template.md`.
3. Build an evidence index (what, where stored, owner, retention, last updated) using `assets/audit-evidence-index-template.md`.
4. Identify likely gaps:
   - Mark unknowns as “Gap – confirm source/owner”.
   - Output `gaps-register.md` via `assets/gaps-register-template.md`.
5. Operator licence sensitivity:
   - Add a short section referencing `references/operator-licence-sensitivity-placeholders.md` and map to your internal policies.
6. If the user wants edits to existing files → **ASK FIRST**.

## OUTPUT FORMAT
```text
# dvsa-visit-today-checklist.md
Audit type:
Scope:
Date:

## Immediate readiness (today)
- …

## Documents to pull (and where)
- …

## People/process readiness (“show me”)
- …

## Known risks / sensitivities
- …
```

## SAFETY & EDGE CASES
- Don’t invent retention periods or legal duties; ask for internal policy text if needed.
- If asked for “is this legal?”, stop and request the precise records and desired output artefact.

## EXAMPLES
- Input: “DVSA visit today”
  - Output: checklist + evidence index + gaps register for rapid action

## [Additional Markdown]

### assets/audit-evidence-index-template.md

# Audit Evidence Index (Excel-ready)

| Evidence category | What it proves | Period | Owner | Storage location | Last updated | Retention rule (per policy) | Notes |
|------------------|----------------|--------|-------|------------------|--------------|-----------------------------|------|
| Tachograph analysis | Monitoring & action | | | | | | |
| WTD records | Working time compliance | | | | | | |
| Training matrix | Competence control | | | | | | |
| Investigations | Fair process evidence | | | | | | |
| Maintenance (if in scope) | Roadworthiness control | | | | | | |

### assets/dvsa-visit-today-checklist-template.md

# DVSA/TC “Show Me” Checklist (Today)

Audit type:
Depot / operating centre:
Scope period:
Named lead:

## Immediate readiness
- Key people available (TM/Compliance/Workshop/Planner)
- Document access (shared drive/filing) confirmed
- Latest downloads/reports accessible

## Evidence to hand (and where)
- Tachograph downloads & analysis summaries: [location]
- Driver defect reporting / walkaround checks: [location]
- Maintenance planner/PMI evidence: [location]
- Policies & briefings (drivers’ hours, WTD, disciplinary linkage): [location]
- Training records (CPC/MPQC/toolbox talks): [location]
- Previous actions/closure evidence: [location]

## Process readiness (“talk me through it”)
- How infringements are identified and actioned (workflow summary)
- How repeat issues escalate (RAG rule)
- How records are retained and audited internally

### assets/gaps-register-template.md

# Gaps Register

| Gap / question | Risk | Owner | Action | Due date | Status |
|----------------|------|-------|--------|----------|--------|
| | | | | | |

### references/operator-licence-sensitivity-placeholders.md

# Operator licence sensitivity notes (replace with your internal standards)

Use this section to paste your internal “operator licence sensitive” topics and evidence expectations:
- Governance: who is responsible and how oversight is shown
- Monitoring: how infringements are identified and corrected
- Escalation: how repeat issues move from coaching to formal steps
- Record keeping: what is retained, where, and for how long (per your policy)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kowl64",
  "slug": "dvsa-tc-audit-readiness-operator-licence-uk",
  "displayName": "DVSA & Traffic Commissioner Audit Readiness (UK)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768660388202,
    "commit": "https://github.com/clawdbot/skills/commit/67c36dcdd9bf7f015136a6bb294cd0d7bbc01a5d"
  },
  "history": []
}
```

