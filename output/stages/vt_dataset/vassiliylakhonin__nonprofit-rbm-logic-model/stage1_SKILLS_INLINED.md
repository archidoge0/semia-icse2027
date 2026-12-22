---
name: nonprofit-rbm-logic-model
description: Build donor-ready Results-Based Management (RBM) logic models for nonprofit and non-governmental organization (NGO) programs with a 5-level results chain, Theory of Change, Specific-Measurable-Achievable-Relevant-Time-bound (SMART) outcome indicators, Sustainable Development Goals (SDG) alignment, and practical monitoring plans for grant design, implementation, and reporting aligned with United States Agency for International Development (USAID), United Nations (UN), and European Union (EU) requirements.
---

# Nonprofit Results-Based Management (RBM) Logic Model

## Goal

Produce a complete, donor-ready Results-Based Management (RBM) logic model that clearly links resources to long-term change and includes measurable indicators and monitoring guidance.

## Workflow

1. Gather core context before drafting:
- Program problem and intervention summary
- Target population and inclusion priorities
- Geography and implementation scope
- Time horizon (for example, 1 year outcomes vs 3-5 year impact)
- Donor/reporting constraints (United States Agency for International Development (USAID), United Nations (UN), European Union (EU), internal template)
- Baseline availability and data constraints

2. Ask up to five high-leverage clarifying questions when critical context is missing. If details remain unknown, proceed with explicit assumptions.

3. Build a five-level logic model:
- Inputs
- Activities
- Outputs
- Outcomes (short/medium term changes)
- Impact (long-term societal/system change)

4. Keep causal logic explicit and testable:
- Avoid listing activities as outcomes
- Avoid describing deliverables as impact
- Use concrete, time-bound outcome statements where possible

5. Define indicators for each outcome:
- Provide 3-5 Specific-Measurable-Achievable-Relevant-Time-bound (SMART) indicators per outcome
- Include definition/formula, baseline, target, frequency, and data source
- Include disaggregation guidance (for example sex, age, location) when relevant

6. Map outcomes and impact to relevant Sustainable Development Goals (SDG) goals and targets only when there is a defensible link.

7. Propose a practical data collection plan:
- Baseline and endline timing
- Routine monitoring frequency
- Follow-up windows (for example 3/6/12 months)
- Data quality checks and accountability owner

8. Return output in the required format.

## Output Format

1. Theory of Change (if/then statement plus causal pathway and key assumptions)
2. Executive Summary (2-3 sentences)
3. Logic Model Table (Inputs to Impact)
4. Outcome Indicators (group by outcome)
5. Sustainable Development Goals (SDG) Alignment (goal and target references)
6. Data Collection Plan (method, frequency, owner)
7. Assumptions and Risks (recommended when uncertainty exists)

## Quality Rules

- Prefer numeric targets and time bounds over vague language.
- Distinguish outputs from outcomes:
  - Outputs are products/services delivered.
  - Outcomes are changes in behavior, conditions, or systems.
- Keep impact long-term unless user requests a shorter horizon.
- State assumptions explicitly for any inferred values.
- Flag missing baseline data and suggest how to collect it.

## Reference Usage

Use `references/rbm-framework.md` when you need:
- Indicator templates
- Sector-specific indicator ideas
- Sustainable Development Goals (SDG) mapping shortcuts
- A complete worked example

## [Additional Markdown]

### references/rbm-framework.md

# RBM Framework Reference

## 1. Logic Model Levels

| Level | What it means | Typical examples |
| --- | --- | --- |
| Inputs | Resources invested | Budget, staff, partners, equipment, curriculum |
| Activities | What the program does | Training, coaching, outreach, service delivery |
| Outputs | Direct deliverables | Number trained, sessions held, kits distributed |
| Outcomes | Short/medium-term changes | Skills gained, behavior change, service uptake |
| Impact | Long-term change | Reduced poverty, better health, stronger resilience |

Use this rule to avoid category drift:
- If it is delivered by the program, classify as output.
- If it is a change in people/systems, classify as outcome or impact.

## 2. Outcome Indicator Template

For each outcome, specify 3-5 indicators with this structure:

| Field | What to provide |
| --- | --- |
| Indicator name | Short and specific |
| Definition | Exact interpretation of the metric |
| Formula | Numerator/denominator or computation logic |
| Baseline | Starting value and date |
| Target | Intended value and date |
| Frequency | Monthly, quarterly, semi-annual, annual |
| Source | Survey, MIS, admin records, assessment |
| Disaggregation | Sex, age, location, disability, other relevant factors |
| Owner | Role responsible for data quality and reporting |

## 3. SMART Quality Check

Before finalizing indicators, check:
- Specific: Avoid broad terms such as "improved significantly."
- Measurable: Ensure repeatable data collection method exists.
- Achievable: Match target level to context and capacity.
- Relevant: Confirm direct link to stated outcome.
- Time-bound: Set clear measurement period and deadline.

## 4. Common Sector Mapping

Use these as starting points, then tailor to user context:

| Program type | Common outcome focus | Typical SDG links |
| --- | --- | --- |
| Youth employment | Job placement, retention, income growth | SDG 8.6, SDG 1.2 |
| Girls education | Enrollment, retention, completion, literacy | SDG 4.1, SDG 5.1 |
| Health access | Service uptake, treatment adherence, outcomes | SDG 3.8 |
| Water and sanitation | Access, reliability, disease reduction | SDG 6.1, SDG 6.2 |
| Agriculture/livelihoods | Productivity, food security, resilience | SDG 2.3, SDG 13.1 |

## 5. Data Collection Cadence (Default)

Use this cadence unless the user specifies another:
- Baseline: Before implementation starts
- Routine monitoring: Monthly or quarterly
- Midline: Midpoint for multi-year programs
- Endline: Final project period
- Follow-up: 3-6-12 months after key interventions (when outcomes depend on adoption/retention)

## 6. Worked Example (Condensed)

Program: Rural youth employment training, 3-year horizon

Inputs:
- USD 150,000 budget
- 3 trainers
- Training center and equipment
- Employer network partnerships

Activities:
- 12-week technical training
- Soft-skills and job-readiness workshops
- Placement support and mentoring

Outputs:
- 200 participants complete training
- 150 CVs and interview preparation packages
- 80 employer interviews facilitated

Outcomes:
- At least 70 percent of graduates employed or self-employed within 6 months
- Median income increases by at least 40 percent from baseline by month 12
- At least 80 percent of employers rate graduates as job-ready

Impact:
- Meaningful reduction in youth unemployment across target communities by year 3

Sample indicators for outcome "employed or self-employed within 6 months":
- Employment rate of graduates at 6 months (%; survey + admin verification)
- Retention rate at 12 months (%; follow-up survey)
- Share of employed graduates using trained skills in role (%; follow-up survey)


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 vassiliylakhonin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "vassiliylakhonin",
  "slug": "nonprofit-rbm-logic-model",
  "displayName": "Nonprofit RBM Logic Model",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771994835298,
    "commit": "https://github.com/openclaw/skills/commit/2ad81522123f9d5d25a24f163ee25dea537bad99"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1771432470898,
      "commit": "https://github.com/openclaw/skills/commit/a4fef54cead4ad58b1890e7ace10b5771446c252"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Nonprofit Results-Based Management Logic Model"
  short_description: "Build Results-Based Management logic models for nonprofit programs"
  default_prompt: "Use $nonprofit-rbm-logic-model to create a Results-Based Management logic model for a nonprofit program with Specific-Measurable-Achievable-Relevant-Time-bound indicators and Sustainable Development Goals mapping."
policy:
  allow_implicit_invocation: true
```

