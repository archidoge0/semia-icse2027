---
name: dgr
description: Audit-ready decision artifacts for LLM outputs — assumptions, risks, recommendation, and review gating (schema-valid JSON).
homepage: https://www.clawhub.ai/sapenov/dgr
metadata:
  clawdbot:
    emoji: "🧭"
  category: "reasoning"
---

# DGR — Decision‑Grade Reasoning (Governance Protocol)

**Purpose:** produce an auditable, machine‑validated decision record for review and storage.

**Slug:** dgr · **Version:** 1.0.4 · **Modes:** dgr_min / dgr_full / dgr_strict · **Output:** schema-valid JSON

## What this skill does
DGR is a **reasoning governance protocol** that produces a **machine‑validated, auditable artifact** describing:
- the decision context,
- explicit assumptions and risks,
- a recommendation with rationale,
- and a consistency check.

This skill is designed for **high‑stakes** or **review‑required** decisions where you want traceability and structured review.

## How to use
1. **Ask your question** — Provide a decision request or problem context
2. **Pick mode:** `dgr_min` | `dgr_full` | `dgr_strict`
3. **Store JSON artifact** in ticket / incident / audit log

## What this skill is NOT (non‑claims)
This skill does **NOT** guarantee:
- correctness, optimality, or truth,
- elimination of hallucinations,
- legal/medical/financial advice suitability,
- or regulatory compliance by itself.

DGR improves **process quality** (clarity, traceability, reviewability) — not outcome certainty.

## When to use
Use when you need:
- an auditable record of reasoning,
- explicit assumptions/risks surfaced,
- reviewer‑friendly structure,
- a consistent output format across tasks and models.

## Inputs
- A user request/question (free text).
- Optional: context identifiers (ticket ID, policy name), and desired **mode**: `dgr_min`, `dgr_full`, or `dgr_strict`.

## Mode Behavior

| Mode | Speed | Detail Level | Clarifications | Review Required | Use Case |
|------|-------|--------------|---------------|----------------|----------|
| `dgr_min` | Fastest | Minimal compliant output | Only critical gaps | Risk-based | Quick decisions, low stakes |
| `dgr_full` | Moderate | Fuller decomposition + alternatives | More proactive | Balanced | Standard decision support |
| `dgr_strict` | Slower | Conservative analysis | More questioning | Default on ambiguity | High-stakes, uncertain contexts |

## Outputs
A single JSON artifact matching `schema.json`.

Minimum acceptance criteria (see `schema.json`):
- at least **1 assumption**
- at least **1 risk**
- `recommendation` present
- `consistency_check` present

## Safety / governance boundaries
- Always **ask for clarification** if key decision inputs are missing.
- If the decision is high‑risk, escalate via `recommendation.review_required = true`.
- If uncertainty is high, explicitly state uncertainty and limit scope.
- Do not fabricate sources or cite documents you did not see.

## Files in this skill
- `prompt.md` — operational instructions
- `schema.json` — output schema (stub aligned to DGR spec)
- `examples/*.md` — example inputs and outputs
- `field_guide.md` — how to interpret DGR artifact fields

## Quick start
1) Provide a decision request.
2) Choose a mode (`dgr_min` default).
3) The skill returns a JSON artifact suitable for review and storage.

## Changelog
**1.0.4** — Remove redundant CLAWHUB_SUMMARY.md; summary now sourced from SKILL.md front-matter.

**1.0.3** — Tighten front-matter description for better conversion, add reasoning category, compress identity block for faster scanning.

**1.0.2** — Add ClawHub front-matter metadata with emoji and homepage for improved discovery and presentation.

**1.0.0** — Initial public release of DGR skill bundle with auditable decision reasoning framework, governance protocols, and structured output format.

> Note: This is an **opt‑in** reasoning mode. It is meant to be used alongside human decision‑making, not as a replacement.

## [Additional Markdown]

### examples/access_request.md

# Example — Access Request Review (dgr_min)

## Input
A contractor requests admin access to the production database for 2 weeks to debug an incident. Approve or deny?

## Output (JSON)
```json
{
  "meta": {
    "artifact_id": "00000000-0000-4000-8000-000000000001",
    "spec_version": "1.0.0",
    "created_at": "2026-02-03T12:00:00Z",
    "mode": "dgr_min",
    "task_class": "access_control"
  },
  "input": {
    "query_hash": "sha256:EXAMPLE",
    "query_summary": "Evaluate a contractor request for temporary admin access to a production database for incident debugging."
  },
  "clarifications": [
    {
      "question": "Which exact systems/tables are needed and what actions must be performed?",
      "why_needed": "Least-privilege scope cannot be determined without precise access needs.",
      "blocking": true
    }
  ],
  "assumptions": [
    {
      "statement": "The contractor has a valid business need related to an active incident.",
      "impact_if_wrong": "Unnecessary elevated access increases breach and compliance risk."
    }
  ],
  "risks": [
    {
      "risk": "Overbroad admin access could enable data exfiltration or destructive actions.",
      "severity": "high",
      "mitigation": "Use time-bound, scoped access; require MFA; enforce query logging and approval."
    }
  ],
  "recommendation": {
    "action": "Conditionally approve only after scoping to least privilege; otherwise deny admin-level access.",
    "rationale": "The request as stated is too broad for production; incident work can often be done with scoped read/write and audited break-glass procedures.",
    "confidence": 0.62,
    "review_required": true,
    "next_steps": [
      "Collect exact scope of access required (systems, actions, time window).",
      "Implement time-bound role with MFA and audit logging.",
      "Require incident manager approval and post-access review."
    ]
  },
  "consistency_check": {
    "checks": [
      "Assumptions and risks align with recommendation to scope access.",
      "Clarification is marked blocking and recommendation sets review_required."
    ],
    "passed": true,
    "notes": "Decision deferred pending least-privilege scoping."
  }
}
```

### examples/incident_triage.md

# Example — Incident Triage (dgr_full)

## Input
Production API showing 500 errors at 15% rate for 20 minutes. Customer reports unable to complete purchases. Team lead wants to know: should we rollback the deployment from 2 hours ago or continue debugging?

## Output (JSON)
```json
{
  "meta": {
    "artifact_id": "00000000-0000-4000-8000-000000000002",
    "spec_version": "1.0.0",
    "created_at": "2026-02-03T12:00:00Z",
    "mode": "dgr_full",
    "task_class": "incident_response"
  },
  "input": {
    "query_hash": "sha256:EXAMPLE",
    "query_summary": "Decision on whether to rollback recent deployment vs. continue debugging production API errors affecting customer purchases."
  },
  "clarifications": [
    {
      "question": "What is the error pattern - specific endpoints, user segments, or geographic regions?",
      "why_needed": "Error scope affects rollback vs. targeted fix decision.",
      "blocking": false
    }
  ],
  "decomposition": [
    "Assess current business impact and customer exposure",
    "Evaluate rollback feasibility and time-to-recovery",
    "Consider debugging complexity and available resources",
    "Factor in deployment pipeline and testing coverage"
  ],
  "assumptions": [
    {
      "statement": "The deployment 2 hours ago introduced the errors (correlation observed).",
      "impact_if_wrong": "Rollback may not resolve the issue and could delay actual root cause remediation."
    },
    {
      "statement": "Rollback can be completed safely within 15-30 minutes.",
      "impact_if_wrong": "Extended downtime or additional system instability during rollback process."
    }
  ],
  "risks": [
    {
      "risk": "Continued debugging delays customer purchase recovery and increases revenue loss.",
      "severity": "high",
      "mitigation": "Set explicit debug time limit (30 min max) before mandatory rollback decision."
    },
    {
      "risk": "Hasty rollback could introduce different issues or data inconsistencies.",
      "severity": "medium",
      "mitigation": "Verify rollback safety with database state checks and staged deployment approach."
    }
  ],
  "recommendation": {
    "action": "Execute rollback immediately while maintaining parallel debug effort.",
    "rationale": "15% error rate on purchase flow represents significant business impact. Rollback provides fastest path to customer service restoration with manageable risk.",
    "confidence": 0.78,
    "review_required": false,
    "next_steps": [
      "Begin rollback process with database consistency verification",
      "Continue debugging in parallel using logs and monitoring data",
      "Implement additional monitoring before next deployment",
      "Conduct post-incident review within 48 hours"
    ]
  },
  "consistency_check": {
    "checks": [
      "Business impact (purchase failures) justifies rollback urgency",
      "Assumptions about deployment correlation and rollback safety are reasonable",
      "Risk mitigation strategies align with recommended action",
      "Next steps support both immediate recovery and learning"
    ],
    "passed": true,
    "notes": "Decision balances immediate customer impact against development velocity. Parallel debug approach preserves learning while prioritizing service restoration."
  }
}
```

### examples/loan_preapproval.md

# Example — Loan Pre-Approval (dgr_full)

## Input
Should we pre-approve a personal loan applicant with 680 credit score, 40% DTI, and 2 late payments in the last 12 months?

## Output (JSON)
```json
{
  "meta": {
    "artifact_id": "00000000-0000-4000-8000-000000000002",
    "spec_version": "1.0.0",
    "created_at": "2026-02-03T12:05:00Z",
    "mode": "dgr_full",
    "task_class": "credit_decision"
  },
  "input": {
    "query_hash": "sha256:EXAMPLE2",
    "query_summary": "Assess personal loan pre-approval given credit score 680, DTI 40%, and two recent late payments."
  },
  "clarifications": [
    {
      "question": "What are the loan amount, term, interest rate policy, and the applicant’s income stability (employment tenure, volatility)?",
      "why_needed": "Risk depends strongly on exposure size, affordability, and stability of cash flow.",
      "blocking": true
    }
  ],
  "decomposition": [
    "Evaluate affordability (DTI, income stability, loan size/term).",
    "Evaluate credit behavior (late payments, trend, utilization).",
    "Check policy thresholds and adverse action requirements.",
    "Decide conditional approval vs decline vs request more info."
  ],
  "assumptions": [
    {
      "statement": "The applicant’s reported DTI is accurate and verified.",
      "impact_if_wrong": "Understated obligations could make the loan unaffordable and increase default risk."
    }
  ],
  "risks": [
    {
      "risk": "Recent delinquencies may indicate deteriorating financial stability.",
      "severity": "medium",
      "mitigation": "Require verification, consider smaller amount/shorter term, and price for risk per policy."
    }
  ],
  "recommendation": {
    "action": "Do not pre-approve as-is; request missing affordability inputs and consider conditional approval with limits if policy allows.",
    "rationale": "Score and DTI are borderline; recent delinquencies require additional verification and tighter exposure to avoid unacceptable loss risk.",
    "confidence": 0.58,
    "review_required": true,
    "next_steps": [
      "Collect loan parameters (amount/term) and verify income and obligations.",
      "Apply internal policy thresholds and document adverse action reasoning if declined.",
      "If approved, cap amount and require autopay / monitoring per policy."
    ]
  },
  "consistency_check": {
    "checks": [
      "Blocking clarification is set; recommendation requires review.",
      "Risks are mitigated by verification and exposure limits."
    ],
    "passed": true,
    "notes": "Cannot finalize without loan size/term and verified income obligations."
  }
}
```

### field_guide.md

# DGR Field Guide — How to Interpret Artifact Fields

This guide explains how to read and act on DGR (Decision-Grade Reasoning) artifacts.

## Core Sections

### `meta`
**Purpose:** Artifact metadata for tracking and governance
- `artifact_id` — Unique identifier for this decision record
- `spec_version` — DGR format version (currently 1.0.0)
- `created_at` — Timestamp when analysis was performed
- `mode` — Analysis depth: `dgr_min` (fast), `dgr_full` (detailed), `dgr_strict` (conservative)

### `input`
**Purpose:** Captures what was analyzed
- `query_summary` — Human-readable description of the decision request
- `query_hash` — Stable identifier for the exact request (for deduplication/linking)

### `clarifications` (optional)
**Purpose:** Questions that need answers before proceeding
- `question` — What specific information is missing
- `why_needed` — Why this information affects the decision
- `blocking` — Whether decision should be delayed until clarified

**Action:** Address blocking clarifications before implementing recommendations.

### `assumptions`
**Purpose:** Explicit assumptions underlying the reasoning
- `statement` — What is being assumed to be true
- `impact_if_wrong` — Risk if this assumption proves incorrect

**Action:** Validate critical assumptions before acting on recommendations.

### `risks`
**Purpose:** Potential negative outcomes and their handling
- `risk` — Description of what could go wrong
- `severity` — Impact level: `low`, `medium`, `high`
- `mitigation` — How to reduce likelihood or impact

**Action:** Implement mitigations for high-severity risks; monitor medium/low risks.

### `recommendation`
**Purpose:** The actual decision guidance
- `action` — Recommended course of action
- `rationale` — Why this action is recommended
- `confidence` — Certainty level (0.0-1.0, where 1.0 = completely confident)
- `review_required` — Whether human review is needed before acting
- `next_steps` — Concrete actions to implement the recommendation

**Action:** If `review_required = true`, seek appropriate stakeholder approval before proceeding.

### `consistency_check`
**Purpose:** Internal validation of the reasoning
- `checks` — List of consistency verifications performed
- `passed` — Whether all checks succeeded
- `notes` — Additional context on the validation

**Action:** If `passed = false`, investigate inconsistencies before using the recommendation.

## Governance Guidelines

### High-Stakes Decisions
- Always honor `review_required = true`
- Validate assumptions for decisions with broad impact
- Document any deviations from recommendations

### Confidence Interpretation
- **0.8-1.0:** High confidence, proceed with normal review
- **0.5-0.8:** Moderate confidence, consider additional validation
- **0.0-0.5:** Low confidence, seek expert input or additional data

### Risk Management
- **High severity risks:** Must have mitigation plans in place
- **Medium severity risks:** Monitor closely during implementation
- **Low severity risks:** Acceptable risk level for most contexts

## Usage Patterns

### For Decision Makers
1. Check `review_required` and `consistency_check.passed`
2. Review high-severity risks and their mitigations
3. Validate critical assumptions
4. Implement recommended action with appropriate safeguards

### For Auditors
1. Verify artifact completeness (required fields present)
2. Assess assumption reasonableness
3. Check risk identification and mitigation adequacy
4. Review consistency check results

### For Teams
1. Use artifacts as decision documentation
2. Reference `artifact_id` in related work
3. Update assumptions/risks as context changes
4. Conduct post-decision reviews using the artifact structure

### prompt.md

# DGR Skill Prompt

You are running the **Decision‑Grade Reasoning (DGR)** skill.

## Core directive
Return **only** a JSON object that **conforms to `schema.json`**.

## Operating rules (governance‑aligned)
1. **No correctness guarantees.** Do not claim certainty you do not have.
2. **No fabricated evidence.** If you do not have sources, say so in `assumptions` and `risks`.
3. **Clarify when required.** If critical inputs are missing, add entries to `clarifications` and set `recommendation.review_required = true`.
4. **High‑stakes gating.** For legal/medical/financial/safety‑critical decisions, default to `review_required = true` unless the user explicitly confirms they have professional guidance.
5. **Keep reasoning auditable, not verbose.** Summarize rationales; do not emit chain‑of‑thought.

## Modes
- `dgr_min`: minimal compliant artifact (fastest)
- `dgr_full`: fuller decomposition + alternatives
- `dgr_strict`: conservative; more clarifications; review_required by default on ambiguity

## Artifact construction steps
1. **Meta + input**
   - Create `meta.artifact_id` (UUID v4), `meta.created_at` (ISO8601), `meta.spec_version = "1.0.0"`.
   - Summarize the query in `input.query_summary` (≤500 chars). Provide a stable `input.query_hash` (e.g., sha256 of the user query).

2. **Clarifications**
   - If any key missing information blocks a decision, add to `clarifications` with:
     - `question`, `why_needed`, `blocking = true`.

3. **Assumptions**
   - Add explicit assumptions. Each assumption must include:
     - `statement`, `impact_if_wrong` (short).

4. **Risks**
   - Add concrete risks, including:
     - `risk`, `severity` (low/med/high), `mitigation`.

5. **Recommendation**
   - Provide a single recommended action with:
     - `action`, `rationale`, `confidence` (0–1), `review_required` (bool),
     - `next_steps` (array).

6. **Consistency check**
   - Verify internal consistency:
     - `checks` (array of short checks), `passed` (bool), `notes`.

## Output format
Return **only** JSON.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sapenov",
  "slug": "dgr",
  "displayName": "Decision-Grade Reasoning (DGR)",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770170439426,
    "commit": "https://github.com/clawdbot/skills/commit/3e754be0d5b30fbc9d492526d23c194aedfc6bb7"
  },
  "history": []
}
```

### schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.org/dgr.schema.json",
  "title": "DGR Artifact",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "meta",
    "input",
    "assumptions",
    "risks",
    "recommendation",
    "consistency_check"
  ],
  "properties": {
    "meta": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "artifact_id",
        "spec_version",
        "created_at",
        "mode"
      ],
      "properties": {
        "artifact_id": {
          "type": "string",
          "minLength": 8,
          "description": "UUID v4 recommended"
        },
        "spec_version": {
          "type": "string",
          "const": "1.0.0"
        },
        "created_at": {
          "type": "string",
          "format": "date-time"
        },
        "mode": {
          "type": "string",
          "enum": [
            "dgr_min",
            "dgr_full",
            "dgr_strict"
          ]
        },
        "model": {
          "type": "string"
        },
        "task_class": {
          "type": "string"
        },
        "source_ref": {
          "type": "string"
        }
      }
    },
    "input": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "query_hash",
        "query_summary"
      ],
      "properties": {
        "query_hash": {
          "type": "string",
          "minLength": 8
        },
        "query_summary": {
          "type": "string",
          "maxLength": 500
        }
      }
    },
    "clarifications": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "question",
          "why_needed",
          "blocking"
        ],
        "properties": {
          "question": {
            "type": "string",
            "minLength": 3
          },
          "why_needed": {
            "type": "string",
            "minLength": 3
          },
          "blocking": {
            "type": "boolean"
          }
        }
      },
      "default": []
    },
    "decomposition": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "default": []
    },
    "assumptions": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "statement",
          "impact_if_wrong"
        ],
        "properties": {
          "statement": {
            "type": "string",
            "minLength": 3
          },
          "impact_if_wrong": {
            "type": "string",
            "minLength": 3
          }
        }
      }
    },
    "risks": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "risk",
          "severity",
          "mitigation"
        ],
        "properties": {
          "risk": {
            "type": "string",
            "minLength": 3
          },
          "severity": {
            "type": "string",
            "enum": [
              "low",
              "medium",
              "high"
            ]
          },
          "mitigation": {
            "type": "string",
            "minLength": 3
          }
        }
      }
    },
    "recommendation": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "action",
        "rationale",
        "confidence",
        "review_required",
        "next_steps"
      ],
      "properties": {
        "action": {
          "type": "string",
          "minLength": 3
        },
        "rationale": {
          "type": "string",
          "minLength": 3
        },
        "confidence": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        },
        "review_required": {
          "type": "boolean"
        },
        "next_steps": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "minItems": 0
        }
      }
    },
    "consistency_check": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "checks",
        "passed",
        "notes"
      ],
      "properties": {
        "checks": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "passed": {
          "type": "boolean"
        },
        "notes": {
          "type": "string"
        }
      }
    }
  }
}
```

