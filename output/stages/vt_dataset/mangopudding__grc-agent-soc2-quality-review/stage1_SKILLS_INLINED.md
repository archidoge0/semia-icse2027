---
name: grc-agent-soc2-quality-review
description: Evaluate SOC 2 report quality using the SOC 2 Quality Guild rubric (Structure, Substance, Source). Use when reviewing a vendor SOC 2 Type 1/Type 2 report, triaging report credibility, producing a risk memo, or preparing diligence follow-up questions and evidence requests.
---

# SOC 2 Quality Review

## Project Background & Acknowledgment

This skill was built using the SOC 2 Quality Guild resources at **s2guild.org** as a baseline for quality-focused SOC 2 vendor attestation reviews.

This project was the first GRC agent I wanated to try creating with OpenClaw after setting up across multiple environments, including Raspberry Pi, Intel NUC, several LXC containers, and a cluster setup of 3 Mac Studios using EXO.

Big thanks to the **SOC 2 Quality Guild community** for sharing excellent, practical guidance that helped shape this agent.

## Maintainer

- Author: Simon Tin-Yul Kok
- LinkedIn: https://www.linkedin.com/in/simonkok/
- GitHub: https://github.com/mangopudding/

Review SOC 2 quality before trusting conclusions.

## When NOT to use this skill

Do not use this skill for:
- Legal advice or legal conclusions about regulatory compliance.
- Formal certification decisions (this is a quality review aid, not an issuing authority).
- Deep technical penetration testing or exploit validation.
- Historical incident forensics requiring endpoint/network-level evidence collection.
- Vendor contract drafting as a substitute for legal/procurement review.

## Workflow

1. Confirm review profile (audience, risk posture, strictness).
2. Confirm scope.
3. Score all 11 signals.
4. Run S12+ advanced diligence.
5. Summarize critical gaps.
6. Produce decision + follow-up requests.

## Review profile (required)

Before scoring, capture these user-selectable settings:
- **Primary audience:** Security, Procurement, Customer Trust, or All
- **Risk posture:** Conservative / Balanced / Lenient
- **Data sensitivity baseline:** High / Medium / Low
- **Evidence strictness:** Escalate on Unknown / Conditional acceptance with deadline / Case-by-case
- **Output style:** Executive memo, Full analyst report, or Both

Default to user-provided settings when available. If not provided, ask once before final verdict.

## 1) Confirm scope

Capture:
- Report type: Type 1 or Type 2
- Period covered
- Trust Services Categories in scope
- In-scope system boundary
- Auditor firm + signer
- Qualification status (unqualified/qualified/adverse/disclaimer)

If key sections are missing, stop and request a full report.

## 2) Score all 11 signals

Read `references/rubric.md` and score each signal:
- 2 = strong evidence
- 1 = partial or ambiguous
- 0 = missing, contradictory, or weak

Use a strict standard for Section 4 testing detail and source credibility checks.

## 2b) Run S12+ advanced diligence questions

After S1–S11 scoring, run `references/advanced-diligence.md` and collect answers for the additional diligence set.

Rules:
- Treat S12+ as decision-strengthening checks, not replacements for S1–S11.
- If an answer is unavailable, mark it explicitly as `Unknown` and create a follow-up request.
- Elevate risk when multiple S12+ items remain unknown for high-sensitivity data use cases.

## 3) Flag hard fails

Treat these as high-severity findings by default:
- Missing required auditor report structure (S1)
- Missing/incomplete unsigned management assertion (S2)
- Unlicensed or unverified CPA firm (S8)
- Pervasive testing vagueness on critical controls (S7)

If one or more hard fails exist, recommend compensating evidence even if the opinion is unqualified.

## 4) Produce outputs

Always return three artifacts.

### A) Executive verdict (short)

- Overall confidence: High / Medium / Low (use `references/confidence-rubric.md`)
- Decision: Accept / Accept with conditions / Escalate / Reject
- Top 3 reasons

### B) Scorecard

List S1–S11 with:
- Score (0/1/2)
- Evidence citation (use `references/evidence-citation-format.md`)
- Why it matters
- Follow-up request (if score <2)

### C) Follow-up request pack

Create a vendor-facing request list using `references/vendor-request-templates.md`:
- Direct evidence needed
- Clarifications required
- Deadline recommendation
- Decision gate (what must be resolved)

## Scoring guidance

- Prioritize evidence quality over report polish.
- Penalize boilerplate language that could apply to any company.
- Penalize weak control-to-criteria logic.
- Penalize mismatch between exceptions and opinion severity.
- Separate auditor credibility concerns from control design concerns.

## Decision rubric

Use `references/decision-matrix.md` with the selected risk posture and evidence strictness.

Baseline outcomes:
- **Accept**: no hard fails, most signals strong, no unresolved critical gaps.
- **Accept with conditions**: limited gaps, clear compensating evidence path.
- **Escalate**: mixed evidence, source credibility concerns, or unclear testing sufficiency.
- **Reject**: fundamental structure/source failures or severe unresolved substance failures.

## Required response format

Use this exact section order:
1. Executive verdict
2. Signal-by-signal scorecard (S1–S11)
3. Advanced diligence (S12+) findings
4. Critical risks
5. Vendor follow-up questions
6. Interim compensating controls (what your org should do now)

For structure and quality calibration, mirror `references/output-example.md`.

## Calibration rules

Apply thresholds using selected profile:
- **High sensitivity (PII/PHI/financial, including candidate resume and employer/company data):** require strong minimums on S4/S6/S7/S8 and tighter follow-up deadlines.
- **Medium sensitivity:** allow limited partials with compensating evidence.
- **Low sensitivity:** tolerate minor source/substance weaknesses with conditions.

Apply evidence strictness setting:
- **Escalate on Unknown:** unknowns on critical areas force Escalate.
- **Conditional acceptance with deadline:** permit temporary acceptance only with explicit due dates and owners.
- **Case-by-case:** weigh unknowns by control criticality and data sensitivity.

## [Additional Markdown]

### references/advanced-diligence.md

# S12+ Advanced Diligence Questions

## Project Background & Acknowledgment

This skill was built using the SOC 2 Quality Guild resources at **s2guild.org** as a baseline for quality-focused SOC 2 vendor attestation reviews.

This project was the first GRC agent I wanated to try creating with OpenClaw after setting up across multiple environments, including Raspberry Pi, Intel NUC, several LXC containers, and a cluster setup of 3 Mac Studios using EXO.

Big thanks to the **SOC 2 Quality Guild community** for sharing excellent, practical guidance that helped shape this agent.


Use this set after S1–S11 to improve real-world vendor risk decisions.

## Scoring (optional)

For each item:
- Met = sufficient evidence
- Partial = some evidence but material gaps
- Unmet = weak/no evidence
- Unknown = not provided

## S12 Scope Completeness
- Which Trust Services Categories are out of scope (Availability, Confidentiality, Processing Integrity, Privacy)?
- Why are they out of scope given the vendor’s product and data handling?

## S13 Change Delta Since Prior Report
- What major changes occurred since last cycle (architecture, products, ownership, control set, auditor)?
- Are prior-year issues closed with evidence?

## S14 Exception Severity and Remediation Proof
- What are the highest-severity exceptions?
- What was impact/blast radius?
- Is remediation complete with dated evidence?

## S15 Bridge Letter / Gap Coverage
- Is there a bridge letter from report end date to present?
- Any material control failures or incidents during bridge period?

## S16 Subservice Organization Reliance Depth
- Is the report inclusive or carve-out for critical subservice orgs?
- Which key controls are inherited vs directly operated?
- Are subservice SOC reports current and aligned to dependency risk?

## S17 Control Automation and Monitoring Maturity
- Which controls are manual vs automated?
- Are controls preventive or detective?
- Is continuous monitoring in place with tamper-resistant logs/evidence retention?

## S18 Incident and Regulatory Event Disclosure
- Any security incidents, outages, or regulator-notifiable events during/after the period?
- Were customers notified when required?

## S19 Vulnerability and Patch Performance
- Vulnerability SLA compliance by severity (critical/high/medium).
- External attack surface review cadence and findings.
- Patch latency and overdue risk acceptance evidence.

## S20 Identity Lifecycle and Privilege Governance
- JML timeliness metrics (especially leavers).
- Privileged access controls, PAM usage, break-glass process.
- Access review quality and manager attestation rigor.

## S21 Data Governance and Crypto Operations
- Current data flow map and data classification coverage.
- Retention/deletion enforcement evidence.
- Encryption at rest/in transit details and key-management ownership/rotation.
- Backup restore test success and frequency.

## S22 Resilience and DR Realism
- Latest BCP/DR test date and scope.
- Target vs achieved RTO/RPO.
- Open DR findings and target closure dates.

## S23 Independence and Commercial Pressure Signals
- Any preferred-auditor ecosystem incentives via GRC partners?
- Signs of commoditized audits (speed guarantees, guaranteed outcomes).
- Independence safeguards in engagement model.

## S24 Shared Responsibility Precision
- What controls must customers implement for effective risk coverage?
- Are customer obligations clearly mapped to product features and configurations?

## S25 Evidence Freshness Test
- Can vendor provide fresh raw evidence for 3–5 critical controls now?
- Does fresh evidence match SOC narrative and stated frequencies?

## Output requirements

For each S12+ item, provide:
1. Status (Met/Partial/Unmet/Unknown)
2. Evidence reviewed
3. Risk implication
4. Follow-up ask

If 4+ items are `Unknown`, default recommendation should be at least `Accept with conditions` (or `Escalate` for sensitive data use cases).

### references/confidence-rubric.md

# Confidence Rubric

## Project Background & Acknowledgment

This skill was built using the SOC 2 Quality Guild resources at **s2guild.org** as a baseline for quality-focused SOC 2 vendor attestation reviews.

This project was the first GRC agent I wanated to try creating with OpenClaw after setting up across multiple environments, including Raspberry Pi, Intel NUC, several LXC containers, and a cluster setup of 3 Mac Studios using EXO.

Big thanks to the **SOC 2 Quality Guild community** for sharing excellent, practical guidance that helped shape this agent.


Confidence is separate from decision outcome.

## Confidence levels
- High: >= 80% signals have strong evidence, no hard fail, <=2 unknown S12+ items
- Medium: mixed strength, no confirmed hard fail, 3–7 unknown S12+ items
- Low: hard fail present OR >7 unknown S12+ items OR source checks incomplete

## Minimum confidence floor
For high-sensitivity data (PII/PHI/financial), confidence cannot exceed Medium unless:
- S7 >= 1 with detailed sampling evidence
- S8 = 2 with verified licensing and peer review
- S16/S25 are at least Partial with concrete evidence

### references/decision-matrix.md

# Decision Matrix (Risk Posture x Evidence Strictness)

## Project Background & Acknowledgment

This skill was built using the SOC 2 Quality Guild resources at **s2guild.org** as a baseline for quality-focused SOC 2 vendor attestation reviews.

This project was the first GRC agent I wanated to try creating with OpenClaw after setting up across multiple environments, including Raspberry Pi, Intel NUC, several LXC containers, and a cluster setup of 3 Mac Studios using EXO.

Big thanks to the **SOC 2 Quality Guild community** for sharing excellent, practical guidance that helped shape this agent.


Apply this matrix after S1–S11 and S12+ findings.

## Inputs
- Risk posture: Conservative / Balanced / Lenient
- Evidence strictness: Escalate on Unknown / Conditional with deadline / Case-by-case

## Output rules

### 1) Escalate on Unknown
- Conservative: any critical unknown (S7/S8/S12/S15/S16/S25) => Escalate
- Balanced: 2+ critical unknowns => Escalate
- Lenient: 3+ critical unknowns => Escalate

### 2) Conditional with deadline
- Conservative: unknowns allowed only if no hard fail and deadline <= 10 business days
- Balanced: unknowns allowed with deadline <= 15 business days
- Lenient: unknowns allowed with deadline <= 20 business days

### 3) Case-by-case
- Weight unknowns by data sensitivity and control criticality.
- For high sensitivity, treat unknowns on S7/S8/S16/S25 as critical.

## Hard fail override
If S1 or S2 is missing/incomplete, or S8 fails licensing/oversight checks, default to Reject/Escalate regardless of posture.

### references/evidence-citation-format.md

# Evidence Citation Format

## Project Background & Acknowledgment

This skill was built using the SOC 2 Quality Guild resources at **s2guild.org** as a baseline for quality-focused SOC 2 vendor attestation reviews.

This project was the first GRC agent I wanated to try creating with OpenClaw after setting up across multiple environments, including Raspberry Pi, Intel NUC, several LXC containers, and a cluster setup of 3 Mac Studios using EXO.

Big thanks to the **SOC 2 Quality Guild community** for sharing excellent, practical guidance that helped shape this agent.


Use consistent citations for every scored item.

## Format
- Internal doc: `Evidence: <DocumentName>, Section <n>, p.<page>`
- Extracted text: `Evidence: <file path>#L<start>-L<end>`
- Web/source check: `Evidence: <URL> (checked <YYYY-MM-DD>)`

## Rules
1. Every S1–S11 score must include at least one citation.
2. Every S12+ status marked Met/Partial/Unmet must include a citation.
3. Unknown must explicitly state what source was checked and why evidence was unavailable.
4. Avoid unsupported claims; downgrade score if evidence is weak or missing.

### references/output-example.md

# Canonical Output Example (Abbreviated)

## Project Background & Acknowledgment

This skill was built using the SOC 2 Quality Guild resources at **s2guild.org** as a baseline for quality-focused SOC 2 vendor attestation reviews.

This project was the first GRC agent I wanated to try creating with OpenClaw after setting up across multiple environments, including Raspberry Pi, Intel NUC, several LXC containers, and a cluster setup of 3 Mac Studios using EXO.

Big thanks to the **SOC 2 Quality Guild community** for sharing excellent, practical guidance that helped shape this agent.


Use this as the expected structure and tone for final deliverables.

## 1) Executive verdict
- Overall confidence: Medium
- Decision: Accept with conditions
- Top 3 reasons:
  1. Strong report structure and assertion completeness.
  2. Testing evidence appears sufficient on sampled critical controls.
  3. Source checks pending on peer review recency.

## 2) Signal-by-signal scorecard (S1–S11)
- S1: 2/2
  - Evidence: Section 1 contains Scope, Opinion, and Description of Tests references (pp. 1–4)
  - Why it matters: Core AICPA report structure baseline
  - Follow-up: None
- S2: 2/2
  - Evidence: Management assertion includes design + operating effectiveness claims (Section 2)
  - Why it matters: Formal management accountability
  - Follow-up: Verify signatory authorization if uncertain
- ... continue through S11

## 3) Advanced diligence (S12+) findings
- S12 Scope completeness: Partial
  - Evidence: Security/Availability/Confidentiality in scope, PI/Privacy out of scope
  - Risk implication: Additional privacy assurance may be required
  - Follow-up ask: Provide rationale and compensating controls
- ... continue through S25

## 4) Critical risks
1. Subservice carve-out dependency risk
2. Bridge-period assurance gap
3. Unverified auditor source checks

## 5) Vendor follow-up questions
- Provide bridge letter from report end date to present
- Provide latest subservice SOCs and inheritance mapping
- Provide fresh evidence for 5 critical controls

## 6) Interim compensating controls
- Minimize sensitive data exposure pending closure
- Enforce contractual notification/remediation SLAs
- Quarterly assurance refresh until open issues close

### references/rubric.md

# SOC 2 Quality Guild Rubric Reference

## Project Background & Acknowledgment

This skill was built using the SOC 2 Quality Guild resources at **s2guild.org** as a baseline for quality-focused SOC 2 vendor attestation reviews.

This project was the first GRC agent I wanated to try creating with OpenClaw after setting up across multiple environments, including Raspberry Pi, Intel NUC, several LXC containers, and a cluster setup of 3 Mac Studios using EXO.

Big thanks to the **SOC 2 Quality Guild community** for sharing excellent, practical guidance that helped shape this agent.


Based on: https://s2guild.org/

Use this as the scoring reference for S1–S11.

## Structure

### S1 Required Auditor's Report Section Structure
Check for required Scope, Opinion, and (Type 2) Description of Tests of Controls language.

### S2 Management's Assertion Completeness
Confirm complete, signed management assertion covering system description and control design/effectiveness claims.

### S3 Inconsistent Language Across Report Sections
Check for contradictions across sections (scope, actors, frequencies, systems, boundaries).

## Substance

### S4 System Description Specificity
Prefer concrete stack, providers, architecture, org, boundaries, and subservice detail over generic marketing text.

### S5 Control-to-Criteria Mapping Logic
Test whether each mapped control logically addresses the claimed Trust Services Criterion.

### S6 Vague or Conflicting Control Descriptions
Controls should clearly state what/how/who/when/where; penalize contradictions and vague language.

### S7 Test Procedure Detail and Specificity
Require clear procedures, sample logic, coverage period, evidence type, and exception logic.

## Source

### S8 CPA Firm Registration, Peer Review Enrollment & Results
Verify firm licensing and AICPA peer review enrollment/status.

### S9 CPA-to-SOC Reports Issued Ratio
High reports-per-CPA ratio can indicate production-line quality risk.

### S10 CPA Leadership & Signer Experience
Assess SOC experience, governance maturity, and relevant certs/background.

### S11 Use of a GRC Tool
Flag “instant SOC 2” / guarantee-style marketing and preferred auditor dependency risk.

## Scoring scale

- 2 = strong evidence and internal consistency
- 1 = partial evidence, minor gaps, or unclear quality
- 0 = weak evidence, contradictions, or missing element

## Quick triage thresholds

- 18–22: generally strong, verify any isolated weaknesses
- 12–17: mixed quality, require targeted follow-up evidence
- 0–11: low confidence, escalate or reject pending substantial proof

## Minimum evidence checks for high-trust decisions

Require at least:
- S7 >= 1 with concrete testing evidence on critical controls
- S8 = 2 (verified licensing/peer review)
- No hard fail in S1/S2

### references/vendor-request-templates.md

# Vendor Request Templates

## Project Background & Acknowledgment

This skill was built using the SOC 2 Quality Guild resources at **s2guild.org** as a baseline for quality-focused SOC 2 vendor attestation reviews.

This project was the first GRC agent I wanated to try creating with OpenClaw after setting up across multiple environments, including Raspberry Pi, Intel NUC, several LXC containers, and a cluster setup of 3 Mac Studios using EXO.

Big thanks to the **SOC 2 Quality Guild community** for sharing excellent, practical guidance that helped shape this agent.


Use these templates when follow-up evidence is required.

## A) Bridge Letter Request
Subject: Request for bridge letter (SOC 2 period-end to current)

Please provide a bridge letter covering the period from the SOC 2 report end date to present, including any material control failures, incidents, and status of remediation.

## B) Subservice Assurance Request
Subject: Subservice assurance package request

Please provide:
1. Subservice model (inclusive vs carve-out)
2. Latest SOC reports for critical subservice organizations
3. Control inheritance mapping (provider controls vs your controls)

## C) Auditor Credibility Verification Request
Subject: Auditor credential and oversight evidence request

Please provide evidence of:
1. CPA firm licensing/registration status
2. AICPA peer review enrollment and latest report rating/date
3. Report-signing partner credentials and SOC attestation experience

## D) Fresh Evidence Request (Critical Controls)
Subject: Fresh control evidence request (critical controls)

Please provide current evidence (dated within 30 days where possible) for:
1. MFA enforcement
2. Privileged access reviews
3. Vulnerability remediation SLA performance
4. Change approvals and deployment controls
5. Backup restore test results

## E) Independence / GRC Model Request
Subject: Auditor independence and GRC model disclosure

Please disclose:
1. GRC platform used for audit readiness/evidence workflow
2. Whether auditor selection used preferred-auditor programs
3. Independence safeguards in engagement governance


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mangopudding",
  "slug": "grc-agent-soc2-quality-review",
  "displayName": "GRC-Agent | SOC 2 Quality Review",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771568963480,
    "commit": "https://github.com/openclaw/skills/commit/e6e766c5528852470c8f3f4a302898200ed810c4"
  },
  "history": []
}
```

