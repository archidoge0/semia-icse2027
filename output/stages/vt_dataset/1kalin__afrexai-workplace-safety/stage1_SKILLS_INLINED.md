# Workplace Safety & OSHA Compliance

Generate workplace safety programs, incident reports, hazard assessments, and compliance documentation.

## Commands

### `safety audit`
Run a workplace safety audit. Ask for:
- Industry (construction, manufacturing, office, warehouse, healthcare, food service)
- Number of employees
- Recent incidents (last 12 months)
- Current safety programs in place

Generate:
1. **Hazard Assessment Matrix** — identify top risks by severity × probability
2. **OSHA Compliance Checklist** — mapped to relevant standards (29 CFR 1910/1926)
3. **Gap Analysis** — what's missing vs. regulatory requirements
4. **Priority Action Plan** — ranked by risk score, estimated cost, timeline

### `incident report`
Generate a structured incident investigation report:
- Date, time, location, personnel involved
- Incident classification (near miss, first aid, recordable, lost time)
- Root cause analysis (5 Whys + fishbone diagram prompts)
- Corrective actions with owner + deadline
- OSHA 300 log entry guidance

### `safety program`
Build a complete safety program for a specific hazard:
- Lockout/Tagout (LOTO)
- Confined Space Entry
- Fall Protection
- Hazard Communication (HazCom/GHS)
- Personal Protective Equipment (PPE)
- Emergency Action Plan
- Respiratory Protection
- Electrical Safety

Each program includes: purpose, scope, responsibilities, procedures, training requirements, recordkeeping.

### `training matrix`
Generate an employee safety training matrix:
- Role-based training requirements
- Frequency (initial, annual, refresher)
- Regulatory basis for each requirement
- Tracking template with completion dates
- Cost estimates for third-party training

### `jha`
Job Hazard Analysis for a specific task:
- Break task into steps
- Identify hazards per step
- Assign risk rating (severity × likelihood)
- Define controls (elimination → PPE hierarchy)
- Generate field-ready JHA card

## Key Standards Reference

| Standard | Scope |
|----------|-------|
| OSHA 29 CFR 1910 | General industry |
| OSHA 29 CFR 1926 | Construction |
| OSHA 29 CFR 1904 | Recordkeeping |
| ANSI Z10 | OHS management systems |
| ISO 45001 | Occupational H&S |
| NFPA 70E | Electrical safety |

## Penalty Context
- Serious violation: $16,131 per violation (2024)
- Willful/repeat: $161,323 per violation
- Average cost of workplace injury: $42,000 (direct) + $126,000 (indirect)
- ROI of safety programs: $4-$6 returned per $1 invested (OSHA data)

## Output Formats
- Markdown tables for audits and matrices
- Bullet checklists for field use
- Numbered procedures for programs
- Summary dashboards for management review

---

*Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — AI context packs for business operations. See our [Manufacturing Pack](https://afrexai-cto.github.io/context-packs/) and [Construction Pack](https://afrexai-cto.github.io/context-packs/) for industry-specific agent configurations.*

*Free tools: [AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) | [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/)*

## [Additional Markdown]

### README.md

# Workplace Safety & OSHA Compliance Skill

Turn your AI agent into a workplace safety officer. Generate hazard assessments, OSHA compliance audits, incident reports, safety programs, training matrices, and Job Hazard Analyses.

## Why This Exists

Workplace injuries cost US businesses $167 billion annually. Small and mid-size companies get hit hardest — they can't afford a full-time safety director, but they still face the same OSHA fines ($16,131 per serious violation, $161,323 for willful).

This skill gives any AI agent the frameworks to run professional-grade safety programs.

## What It Does

- **Safety Audits** — 29 CFR 1910/1926 compliance checks with gap analysis
- **Incident Reports** — Root cause analysis, corrective actions, OSHA 300 log guidance
- **Safety Programs** — LOTO, confined space, fall protection, HazCom, PPE, emergency action plans
- **Training Matrices** — Role-based requirements with regulatory basis and cost estimates
- **Job Hazard Analysis** — Step-by-step task breakdown with hierarchy of controls

## Industries Covered

Construction, manufacturing, warehouse/logistics, healthcare, food service, office/general industry.

## Get Started

Install the skill, then ask your agent:
- "Run a safety audit for our 50-person warehouse"
- "Generate a fall protection program"
- "Create a JHA for forklift loading operations"
- "Build a training matrix for our construction crew"

## More from AfrexAI

**AI Context Packs** — Pre-built agent configurations for specific industries. Manufacturing, healthcare, legal, construction, and more. Each pack drops straight into your agent and makes it an industry expert.

Browse packs: [afrexai-cto.github.io/context-packs](https://afrexai-cto.github.io/context-packs/)

**Free Tools:**
- [AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) — Find where you're losing money to manual work
- [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/) — Configure your first AI agent in minutes


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-workplace-safety",
  "displayName": "Workplace Safety Compliance",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771163071941,
    "commit": "https://github.com/openclaw/skills/commit/17db9c60602705196d323b7dee2c3d952386bbc2"
  },
  "history": []
}
```

