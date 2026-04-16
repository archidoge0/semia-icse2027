---
name: incident-pcn-evidence-appeal-corrective-actions-uk
description: Builds incident/PCN evidence packs with timelines, appeal drafts, corrective actions, and follow-up monitoring. USE WHEN handling PCNs or incidents needing documentation.
---

# Incident & PCN Handling Pack (UK)

## PURPOSE
Turn incident/PCN inputs into an evidence pack: clean manager brief, timeline, appeal cover draft, corrective actions, and follow-up monitoring.

## WHEN TO USE
- “Build a PCN appeal pack using CCTV and timeline notes.”
- “Summarise these incident notes into a clean manager brief.”
- “Create corrective actions and follow-up monitoring for this incident.”

DO NOT USE WHEN…
- The request is general driving advice or admin tasks (invoice chasing, calendar, IT support).
- No artefact is requested and details are too vague.

## INPUTS
- REQUIRED:
  - Incident/PCN basics: date/time, location, vehicle reg, driver, allegation/contravention
  - Evidence list (CCTV, photos, telematics, delivery notes, correspondence, portal screenshots)
  - Any deadlines (appeal window)
- OPTIONAL:
  - Existing timeline notes, witness statements, customer communications
  - Internal policy/SOP excerpts for corrective actions (paste text)
- EXAMPLES:
  - “PCN: bus lane; CCTV link notes; delivery timestamp proof; need appeal pack.”

## OUTPUTS
- `incident-manager-brief.md`
- `timeline.md`
- `appeal-pack-cover.md` (Word-ready)
- `corrective-actions.md`
- `follow-up-monitoring.md` (Excel-ready)
- Success criteria:
  - Clear chronology and evidence references
  - Appeal pack is factual and consistent with evidence
  - Corrective actions have owners and review dates

## WORKFLOW
1. Confirm whether this is a **PCN appeal**, an **internal incident**, or both.
   - IF unclear → **STOP AND ASK THE USER**.
2. Build manager brief using `assets/incident-manager-brief-template.md`.
3. Construct a timeline using `assets/timeline-template.md`.
   - IF key dates/times are missing → **STOP AND ASK THE USER** for them.
4. Evidence capture standard:
   - Apply `references/evidence-capture-standard.md` (label, store location, integrity notes).
5. Draft appeal cover using `assets/appeal-pack-cover-template.docx-ready.md`.
   - Keep factual; cite evidence refs; avoid speculative claims.
6. Propose corrective actions and monitoring using `assets/follow-up-monitoring-template.md`.
7. If asked to edit existing packs → **ASK FIRST**.

## OUTPUT FORMAT
```text
# timeline.md
| Date/time | Event | Source/evidence ref | Notes |
|----------|-------|----------------------|------|
```

## SAFETY & EDGE CASES
- Don’t fabricate evidence or outcomes.
- If evidence is weak or contradictory, present it as “unconfirmed” and list gaps.

## EXAMPLES
- Input: “PCN appeal with CCTV and notes”
  - Output: brief + timeline + appeal cover + actions + monitoring tracker

## [Additional Markdown]

### assets/appeal-pack-cover-template.docx-ready.md

# PCN Appeal Cover (Word-ready text)

To: [Authority/Issuer]
PCN reference:
Vehicle registration:
Date of notice:
Location:

We are submitting an appeal regarding the above PCN.

## Summary
- [1–3 bullet factual points]

## Evidence enclosed
- Ref 1: [description]
- Ref 2: [description]
- …

## Detailed points (factual, evidence-linked)
1) [Point] — supported by Ref [x]
2) [Point] — supported by Ref [y]

We request that you review the enclosed evidence and confirm the outcome in writing.

Regards,
[Name]
Compliance Manager
[Company]

### assets/follow-up-monitoring-template.md

# Follow-up Monitoring (Excel-ready)

| Action | Owner | Due date | Evidence of completion | Review date | Outcome | Notes |
|--------|-------|----------|------------------------|------------|---------|------|

### assets/incident-manager-brief-template.md

# Manager Brief (clean summary)

Case ref:
Type: Incident / PCN / Both
Deadline (if any):
Driver/vehicle:
Location/date/time:

## Summary (facts only)
- …

## What we know (evidence list)
- [Ref] …

## What we don’t yet know (gaps)
- …

## Immediate actions taken
- …

## Recommended next steps
- …

### assets/timeline-template.md

# Timeline (Excel-ready)

| Date/time | Event | Evidence ref | Notes |
|----------|-------|--------------|------|

### references/evidence-capture-standard.md

# Evidence capture standard (replace with your internal SOP)

For each evidence item:
- Give it a reference number (Ref 1, Ref 2…)
- Capture source and timestamp
- Store in a controlled location (record the path)
- Record integrity notes (e.g., “exported from portal on [date]”, “original file preserved”)
- Record whether/when shared with the employee (if investigation-related)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kowl64",
  "slug": "incident-pcn-evidence-appeal-corrective-actions-uk",
  "displayName": "Incident & PCN Handling Pack (UK)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768660506180,
    "commit": "https://github.com/clawdbot/skills/commit/f28078f59379d38cf46ee698b1e68b24873b2608"
  },
  "history": []
}
```

