---
name: transport-investigation-acas-aligned-pack
description: Generates ACAS-aligned investigation invite wording, neutral question sets, and evidence logs. USE WHEN starting a driver incident investigation/interview.
---

# Investigation Pack (ACAS-aligned)

## PURPOSE
Create an ACAS-aligned investigation starter pack: invite wording, neutral question plan, and evidence log structure for transport incidents and potential misconduct.

## WHEN TO USE
- “Draft an investigation invite letter for this incident and evidence list.”
- “Create investigation questions for this driver interview, ACAS aligned.”
- “Summarise these incident notes into a clean manager brief.” (when it feeds an investigation)

DO NOT USE WHEN…
- Generic HR queries like “What is a fair disciplinary process?” with no case artefact needed.
- You’re drafting outcomes/sanctions without an investigation stage.

## INPUTS
- REQUIRED:
  - Incident summary (what/when/where), parties involved, and what’s alleged/being reviewed
  - Evidence available so far (CCTV, telematics, tacho extracts, witness notes, PCN, photos)
  - Proposed meeting date window and who will chair/note-take
- OPTIONAL:
  - Relevant internal policies (paste text), previous similar cases, union/companion info
- EXAMPLES:
  - “Allegation: falsified manual entry on [date]. Evidence: tacho report + supervisor note.”

## OUTPUTS
- `investigation-invite.md` (Word-ready)
- `question-plan.md`
- `evidence-log.md` (Excel-ready table)
- Success criteria:
  - Neutral tone, no assumptions of guilt
  - Includes right-to-be-accompanied wording
  - Clear evidence handling and logging

## WORKFLOW
1. Confirm this is an **investigation** (fact-finding), not a disciplinary hearing.
   - IF unclear → **STOP AND ASK THE USER** what stage they are at.
2. Draft invite using `assets/invite-letter-template.docx-ready.md`.
   - Include: purpose, date/time, attendees, right-to-be-accompanied, evidence access, and contact route.
3. Build a neutral question plan using `assets/neutral-question-plan-template.md`.
   - Start broad → then specifics → then mitigation/context → then closing.
4. Create an evidence log using `assets/evidence-log-template.md`.
   - Include chain-of-custody fields if needed.
5. Add ACAS alignment checks from `references/acas-alignment-checklist.md`.
6. If asked to edit existing documents → **ASK FIRST**.

## OUTPUT FORMAT
```text
# evidence-log.md
| Ref | Evidence item | Source | Date/time captured | Who captured | Storage location | Integrity notes | Relevance | Shared with employee (Y/N, date) |
|-----|---------------|--------|-------------------|-------------|------------------|-----------------|----------|----------------------------------|
```

## SAFETY & EDGE CASES
- Don’t provide legal advice; keep to process and neutrality.
- If the allegation is serious and outcomes could be dismissal, flag that HR/legal review may be required per internal governance (ask for your policy text).

## EXAMPLES
- Input: “Invite letter + questions for driver interview”
  - Output: invite + question plan + evidence log template populated with known items

## [Additional Markdown]

### assets/evidence-log-template.md

# Evidence Log (Excel-ready)

| Ref | Evidence item | Source | Date/time captured | Captured by | Storage location | Integrity notes | Summary | Shared with employee (Y/N, date) |
|-----|---------------|--------|-------------------|-------------|------------------|-----------------|---------|----------------------------------|
| 1   |               |        |                   |             |                  |                 |         |                                  |

### assets/invite-letter-template.docx-ready.md

# Investigation Meeting Invite (Word-ready text)

Private & confidential

To: [Name]
From: [Name/Role]
Date: [date]

Subject: Investigation meeting – [brief neutral topic]

We are inviting you to an investigation meeting as part of a fact-finding process regarding [neutral description]. No decision has been made at this stage.

Meeting details:
- Date/time:
- Location / Teams link:
- Chair:
- Note-taker:
- Expected duration:

Purpose:
- To understand what happened and gather information.

Right to be accompanied:
- You may be accompanied by a work colleague or an accredited representative. Please let us know who will attend with you.

Evidence:
- We will share the evidence we intend to discuss (or list what is currently available) and you can provide your own information.

If you have any questions or need reasonable adjustments, please contact [name].

Regards,
[Name]
[Role]

### assets/neutral-question-plan-template.md

# Neutral Question Plan (ACAS-aligned)

Case reference:
Meeting date:
Attendees:

## Opening
- Confirm purpose is fact-finding
- Confirm right-to-be-accompanied and confidentiality
- Confirm notes will be taken

## Broad account
1) “Talk me through your shift from start to finish on [date].”
2) “What was the plan, and what changed?”

## Specific probes (based on evidence)
- “The record shows [fact]. Help me understand what was happening at that point.”
- “What options did you consider?”

## Policy/process understanding
- “What is your understanding of the required process for [topic]?”
- “What training have you had on this?”

## Mitigation/context
- “Were there any factors that made compliance difficult?”
- “What support would have helped?”

## Closing
- “Is there anything else you want us to consider?”
- Agree next steps and timescales

### references/acas-alignment-checklist.md

# ACAS alignment checklist (process-focused)

- Investigation stage is fact-finding (not outcome-setting)
- Neutral wording throughout; no presumption of guilt
- Right to be accompanied included (where applicable)
- Evidence handling is logged and share status recorded
- Questions are open first, then specific to evidence
- Notes and decisions (if later) are separated from evidence capture


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kowl64",
  "slug": "transport-investigation-acas-aligned-pack",
  "displayName": "Investigation Pack (ACAS-aligned)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768660828767,
    "commit": "https://github.com/clawdbot/skills/commit/b98563fbe12cd441e489aa0e992a3421b2ad4e4c"
  },
  "history": []
}
```

