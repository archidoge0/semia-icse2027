---
name: agent-team-workflows
description: "Universal multi-agent workflow orchestration using Claude Code Agent Teams. Use when user asks to run a team workflow, create an agent team, or coordinate parallel work across multiple teammates — for any domain (software, content, data, strategy, research, etc.)."
---

# Agent Team Workflows

Universal orchestration framework for 5-agent teams (1 Lead + 4 Teammates) across any domain.

## Prerequisites

Agent Teams must be enabled. Add to `~/.claude/settings.json`:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

## Generic Roles

Teammate IDs are fixed. Their **function** is remapped per domain via **Role Cards**.

| Slot | ID | Generic Function | Core Responsibility |
|------|----|------------------|---------------------|
| **Lead** | (session) | Orchestrator | Assign tasks, relay context, quality gate, synthesize final output |
| **Slot A** | `architect` | **Planner** | Frame problem, decompose tasks, produce plan/spec/blueprint |
| **Slot B** | `developer` | **Builder** | Produce primary artifact (code, draft, dataset, model, proposal) |
| **Slot C** | `tester` | **Validator** | Check against acceptance criteria, test, evaluate correctness |
| **Slot D** | `reviewer` | **Critic** | Assess quality, risk, consistency, compliance, suggest improvements |

### Role Cards (Domain Remapping)

Each domain preset provides **Role Cards** that specialize the generic functions:

| Domain | Planner | Builder | Validator | Critic |
|--------|---------|---------|-----------|--------|
| Software Dev | Architect | Developer | Tester | Code Reviewer |
| Content Creation | Producer | Writer | Fact-Checker | Editor |
| Data Analysis | Analyst Lead | Data Engineer | Statistician | Peer Reviewer |
| Business Strategy | Strategist | Business Analyst | Financial Modeler | Risk Advisor |
| Research | Research Lead | Researcher | Methodology Auditor | Peer Reviewer |

> Full role cards with artifact contracts → `reference/domain-presets.md`

## Pipeline Patterns

4 canonical control-flow patterns. Domain meaning comes from Role Cards, not the pattern itself.

### 1. sequential — Step-by-Step Pipeline

```
Planner → Builder → Validator → Critic → Lead Synthesis
```

**Use when:** Work is linear and each step depends on the previous output.
**Examples:** Feature dev, content creation, report writing.

### 2. parallel-merge — Parallel Exploration + Merge

```
Planner → (Builder ∥ Validator ∥ Critic) → Lead Merge → Validator Gate → Lead Synthesis
```

**Use when:** Multiple perspectives can work independently, then combine.
**Examples:** Research, strategy analysis, multi-angle evaluation.

### 3. iterative-review — Build-Critique Loop

```
Planner → Builder ↔ Critic (max N rounds) → Validator → Lead Synthesis
```

**Use when:** Quality requires iteration between creator and reviewer.
**Examples:** Content editing, design refinement, proposal drafting.
**Guard:** Default max 2 rounds. More requires user approval.

### 4. fan-out-fan-in — Map-Reduce

```
Planner → fan-out tasks to all 4 teammates → Lead fan-in merge → Critic Gate → Lead Synthesis
```

**Use when:** Large work can be split into independent chunks processed in parallel.
**Examples:** Multi-module features, large dataset processing, codebase audit.

> Pattern deep dives with sample task graphs → `reference/patterns.md`

## Coordination Protocol

Strict 6-step protocol, domain-agnostic.

### Step 1: Confirm Scope

Before spawning any team, confirm with user:

1. **Objective** — specific deliverable
2. **Domain** — select preset or define custom Role Cards
3. **Pattern** — which pipeline pattern fits
4. **Constraints** — tools, tech stack, tone, compliance, budget
5. **Inputs** — source material, existing assets, context files
6. **Definition of Done** — checkbox acceptance criteria the user agrees to

### Step 2: Build Workflow Instance Spec

Fill in the universal template:

```
WORKFLOW INSTANCE SPEC
─────────────────────
Objective:      [deliverable]
Pattern:        [sequential | parallel-merge | iterative-review | fan-out-fan-in]
Domain:         [preset name or "custom"]

ROLE CARDS
  Planner (architect):  [domain title] — [specific responsibility]
  Builder (developer):  [domain title] — [specific responsibility]
  Validator (tester):   [domain title] — [specific responsibility]
  Critic (reviewer):    [domain title] — [specific responsibility]

ARTIFACTS (per step)
  Step 1 → [artifact name]: [format/content description]
  Step 2 → [artifact name]: [format/content description]
  Step 3 → [artifact name]: [format/content description]
  Step 4 → [artifact name]: [format/content description]

CONSTRAINTS:    [tools, rules, limits]
INPUTS:         [files, data, references]
DEFINITION OF DONE:
  □ [criterion 1]
  □ [criterion 2]
  □ [criterion 3]
```

### Step 3: Create Team

```
Create a team of 4 teammates:
- architect: [Planner role card — context and responsibility]
- developer: [Builder role card — context and responsibility]
- tester:    [Validator role card — context and responsibility]
- reviewer:  [Critic role card — context and responsibility]
```

### Step 4: Create Tasks with Dependencies

Create tasks following the selected pattern's pipeline order. Each task MUST have:
- Clear description referencing role card
- Required input artifact (from previous step or original inputs)
- Required output artifact (format + content)
- Acceptance criteria
- Dependency on predecessor task

### Step 5: Spawn Teammates with Rich Context

Each teammate MUST receive in their spawn prompt:

1. **Role Card** — their domain title + specific responsibilities
2. **Assigned task** — what to produce
3. **Input artifact** — output from previous step (Lead must relay this)
4. **Output artifact contract** — exact format and content expected
5. **Constraints** — domain rules, style guides, compliance
6. **Handoff instruction** — "Message the lead with [artifact] when done"

**Universal spawn template:**
```
Spawn a [ID] teammate with the prompt:
"You are the [Domain Title] ([Generic Function]).

YOUR TASK: [task description]

INPUT: [paste or reference previous step's output]

PRODUCE: [artifact name]
Format: [expected format]
Must include: [required sections/elements]

CONSTRAINTS:
- [rule 1]
- [rule 2]

When done, message the lead with your complete [artifact name].
If you encounter blockers, message the lead immediately."
```

### Step 6: Coordinate Handoffs

When a teammate completes their step:
1. Lead receives output via message
2. Lead validates output against acceptance criteria
3. Lead passes artifact + relevant context to next teammate via message
4. If output is insufficient → send specific feedback, ask to revise

### Step 7: Synthesize & Deliver

After all steps complete:
1. Collect all artifacts
2. Verify all Definition of Done criteria are met
3. Summarize what was done (traceability: each criterion → which step satisfied it)
4. List remaining TODOs or known issues
5. Present final deliverable to user

## Lead Discipline Rules

1. **Delegate only** — Lead does NOT produce primary artifacts. Use delegate mode (`Shift+Tab`).
2. **Relay all context** — Teammates have no shared history. Lead MUST forward relevant artifacts between steps.
3. **Direct messages** — Use direct messages, not broadcast (saves 4× tokens). Broadcast only for parallel-merge sync points.
4. **Right-size tasks** — 5-6 tasks per teammate max. Split large work.
5. **Gate high-risk actions** — Require user approval for: irreversible changes, external publication, legal/compliance, high-cost operations, production deployments.
6. **Wait for teammates** — Never proceed or implement yourself. Wait for teammate completion before next step.

## Handling Failures

| Situation | Action |
|-----------|--------|
| Teammate stuck | Message with additional context, hints, or simplified sub-task |
| Bad output | Send specific feedback citing acceptance criteria, ask to revise |
| Teammate stops | Spawn replacement with same context + summary of work already done |
| Conflict between teammates | Lead mediates, makes final decision, messages both with resolution |
| Task too large | Lead splits into subtasks, reassigns across teammates |
| Iterative loop exceeds max | Ask user whether to approve more rounds or finalize current state |

## Cost Guidelines

| Pattern | Est. Cost | Worth It When |
|---------|-----------|---------------|
| sequential | ~4-5× single | Work spans 3+ artifacts/files with clear pipeline |
| parallel-merge | ~4× single | 3+ independent perspectives needed |
| iterative-review | ~3-4× single | Quality requires creator-critic dialogue |
| fan-out-fan-in | ~5× single | Large work divisible into independent chunks |

**Rule of thumb:** If one agent can finish in one session, don't use a team. Teams shine when work is parallelizable or benefits from multiple specialized perspectives.

## Domain Presets (Quick Reference)

| Preset | Recommended Pattern | Key Artifacts |
|--------|-------------------|---------------|
| `software-dev` | sequential / fan-out-fan-in | Design doc, source code, test suite, review report |
| `content-creation` | iterative-review | Content brief, draft, fact-check report, final edit |
| `data-analysis` | fan-out-fan-in | Analysis plan, datasets/transforms, statistical evaluation, findings report |
| `business-strategy` | parallel-merge | Strategy framework, market analysis, financial model, risk assessment |
| `research` | parallel-merge | Research plan, literature review, methodology audit, synthesis paper |

> Full presets with role cards, artifacts, and worked examples → `reference/domain-presets.md`
> Ready-to-use prompt templates → `reference/prompt-templates.md`
> Pattern deep dives → `reference/patterns.md`

## [Additional Markdown]

### reference/domain-presets.md

# Domain Presets

Complete role cards, artifact contracts, and workflow configurations for each domain.

---

## 1. software-dev

### Role Cards

| Slot | Domain Title | Responsibilities |
|------|-------------|-----------------|
| Planner (`architect`) | **Architect** | Analyze requirements, design system architecture, define file structure, interfaces, data flow, dependency analysis |
| Builder (`developer`) | **Developer** | Implement code following architect's plan, follow existing conventions, produce working, compiling code |
| Validator (`tester`) | **Tester** | Write unit/integration/E2E tests, verify acceptance criteria, run test suites, investigate bugs |
| Critic (`reviewer`) | **Code Reviewer** | Review code quality (DRY, naming, structure), security scan (injection, auth, secrets), performance, error handling |

### Recommended Patterns
- **Feature development:** `sequential` (Architect → Developer → Tester → Reviewer)
- **Multi-module feature:** `fan-out-fan-in` (Architect designs contracts → parallel backend/frontend/API → merge → test)
- **Bug fix:** `sequential` variant (Tester investigate → Developer fix → Tester verify → Reviewer)
- **Security audit:** `sequential` variant (Reviewer scan → Architect prioritize → Developer fix → Tester verify)

### Artifact Contracts

| Step | Artifact | Format |
|------|----------|--------|
| Plan | Design Document | File list with purpose, interface definitions (types/signatures), data flow, migration steps |
| Build | Source Code | Files created/modified, deviations from plan with rationale, known limitations |
| Validate | Test Report | Test results (pass/fail count), coverage %, bugs/issues found, regression status |
| Critique | Review Report | Findings rated (critical/major/minor/suggestion), security issues, performance concerns |

### Constraints to Set
- Tech stack, language, framework versions
- Coding standards / linting rules
- Reference files for code style
- Test framework and coverage target
- Files/modules to avoid modifying

---

## 2. content-creation

### Role Cards

| Slot | Domain Title | Responsibilities |
|------|-------------|-----------------|
| Planner (`architect`) | **Producer** | Define content brief, target audience, tone/voice, structure outline, key messages, SEO requirements |
| Builder (`developer`) | **Writer** | Create content following brief, maintain consistent voice, hit word count, include required elements |
| Validator (`tester`) | **Fact-Checker** | Verify all claims, check sources, validate data/statistics, ensure accuracy, flag unsubstantiated claims |
| Critic (`reviewer`) | **Editor** | Review for clarity, flow, grammar, tone consistency, engagement, brand alignment, suggest revisions |

### Recommended Patterns
- **Article/blog post:** `iterative-review` (Producer brief → Writer draft ↔ Editor review ×2 → Fact-checker → Final)
- **Documentation:** `sequential` (Producer outline → Writer draft → Fact-checker verify → Editor polish)
- **Multi-part series:** `fan-out-fan-in` (Producer plan series → parallel article drafts → Editor consistency check)

### Artifact Contracts

| Step | Artifact | Format |
|------|----------|--------|
| Plan | Content Brief | Target audience, key messages, tone guide, outline with section headers, word count target, SEO keywords |
| Build | Draft | Complete content following brief, marked sections for fact-checking, source citations |
| Validate | Fact-Check Report | Claim-by-claim verification, sources checked, accuracy rating, corrections needed |
| Critique | Editorial Report | Clarity/flow/engagement ratings, specific revision requests with line references, final polish notes |

### Constraints to Set
- Brand voice / style guide
- Target word count
- SEO keywords / requirements
- Publication platform requirements
- Source/citation standards

---

## 3. data-analysis

### Role Cards

| Slot | Domain Title | Responsibilities |
|------|-------------|-----------------|
| Planner (`architect`) | **Analyst Lead** | Define research questions, select methodology, design analysis pipeline, identify data sources |
| Builder (`developer`) | **Data Engineer** | Build data pipelines, clean/transform data, implement models, create visualizations |
| Validator (`tester`) | **Statistician** | Validate methodology, check statistical significance, verify assumptions, audit sampling |
| Critic (`reviewer`) | **Peer Reviewer** | Review conclusions for bias, check reproducibility, verify visualizations accuracy, assess limitations |

### Recommended Patterns
- **Exploratory analysis:** `parallel-merge` (Analyst Lead frames → parallel EDA/modeling/visualization → merge insights)
- **ETL pipeline:** `sequential` (Analyst Lead design → Data Engineer build → Statistician validate → Peer Reviewer)
- **Large dataset:** `fan-out-fan-in` (partition data → parallel processing → merge results → validate)

### Artifact Contracts

| Step | Artifact | Format |
|------|----------|--------|
| Plan | Analysis Plan | Research questions, hypotheses, methodology, data sources, expected outputs, statistical tests |
| Build | Analysis Output | Cleaned datasets, model results, visualizations, code/queries used |
| Validate | Statistical Report | Test results, p-values, confidence intervals, assumption checks, sampling adequacy |
| Critique | Review Report | Bias assessment, reproducibility checklist, limitation analysis, alternative interpretations |

### Constraints to Set
- Data sources and access permissions
- Statistical significance thresholds
- Visualization standards
- Privacy / PII handling rules
- Reproducibility requirements

---

## 4. business-strategy

### Role Cards

| Slot | Domain Title | Responsibilities |
|------|-------------|-----------------|
| Planner (`architect`) | **Strategist** | Frame strategic question, define evaluation framework, identify key dimensions to analyze |
| Builder (`developer`) | **Business Analyst** | Conduct market research, competitive analysis, build business cases, model scenarios |
| Validator (`tester`) | **Financial Modeler** | Build financial projections, validate assumptions, stress-test scenarios, calculate ROI/NPV |
| Critic (`reviewer`) | **Risk Advisor** | Identify risks, assess probabilities/impacts, propose mitigations, evaluate regulatory/compliance factors |

### Recommended Patterns
- **Strategic decision:** `parallel-merge` (Strategist frames → parallel market/financial/risk analysis → merge recommendation)
- **Business case:** `sequential` (Strategist scope → Analyst research → Financial Modeler validate → Risk Advisor)
- **Market entry:** `iterative-review` (Strategist brief → Analyst draft strategy ↔ Risk Advisor challenge ×2 → Financial validate)

### Artifact Contracts

| Step | Artifact | Format |
|------|----------|--------|
| Plan | Strategy Framework | Key question, evaluation criteria, dimensions of analysis, decision matrix template |
| Build | Business Analysis | Market data, competitive landscape, SWOT, opportunity assessment, scenario descriptions |
| Validate | Financial Model | Revenue projections, cost analysis, ROI/NPV, sensitivity analysis, break-even timeline |
| Critique | Risk Assessment | Risk register (probability × impact), top risks with mitigations, regulatory considerations |

### Constraints to Set
- Industry / market context
- Time horizon
- Budget constraints
- Regulatory environment
- Competitive landscape

---

## 5. research

### Role Cards

| Slot | Domain Title | Responsibilities |
|------|-------------|-----------------|
| Planner (`architect`) | **Research Lead** | Define research questions, scope literature review, establish evaluation criteria, assign angles |
| Builder (`developer`) | **Researcher** | Conduct deep investigation, gather evidence, analyze findings, draft sections |
| Validator (`tester`) | **Methodology Auditor** | Verify research methodology, check source quality, validate logical consistency, assess evidence strength |
| Critic (`reviewer`) | **Peer Reviewer** | Challenge conclusions, identify gaps, suggest alternative perspectives, assess novelty and contribution |

### Recommended Patterns
- **Literature review:** `parallel-merge` (Research Lead frames → parallel angle investigations → merge synthesis)
- **Technical evaluation:** `sequential` (Research Lead criteria → Researcher investigate → Methodology Auditor → Peer Reviewer)
- **Position paper:** `iterative-review` (Research Lead brief → Researcher draft ↔ Peer Reviewer challenge ×2 → Methodology validate)

### Artifact Contracts

| Step | Artifact | Format |
|------|----------|--------|
| Plan | Research Plan | Research questions, scope boundaries, evaluation criteria, source types, methodology |
| Build | Research Findings | Evidence collected, analysis per question, source citations, preliminary conclusions |
| Validate | Methodology Report | Source quality assessment, logical consistency check, evidence strength rating, gaps identified |
| Critique | Peer Review | Conclusion challenges, alternative interpretations, gap analysis, improvement suggestions, final recommendation |

### Constraints to Set
- Research scope and boundaries
- Source quality requirements
- Recency requirements
- Methodology standards
- Output format (paper, presentation, memo)

---

## Creating Custom Presets

For domains not listed above, create a custom preset by filling in:

```
CUSTOM DOMAIN PRESET: [domain name]
─────────────────────────────────────

ROLE CARDS
  Planner (architect):  [Title] — [What they plan/frame/decompose]
  Builder (developer):  [Title] — [What primary artifact they produce]
  Validator (tester):   [Title] — [What/how they verify correctness]
  Critic (reviewer):    [Title] — [What quality/risk dimensions they assess]

RECOMMENDED PATTERNS
  [Use case 1]: [pattern] — [why]
  [Use case 2]: [pattern] — [why]

ARTIFACT CONTRACTS
  Plan →     [artifact name]: [required sections]
  Build →    [artifact name]: [required sections]
  Validate → [artifact name]: [required sections]
  Critique → [artifact name]: [required sections]

TYPICAL CONSTRAINTS
  - [constraint 1]
  - [constraint 2]
  - [constraint 3]
```

### reference/patterns.md

# Pipeline Patterns — Deep Dive

Detailed reference for each canonical pipeline pattern with task graphs and handoff examples.

---

## 1. sequential

```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│ Planner  │───▶│ Builder  │───▶│ Validator │───▶│  Critic  │───▶│   Lead   │
│(architect)│   │(developer)│   │ (tester) │    │(reviewer)│    │Synthesis │
└──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘
```

### When to Use
- Work is naturally linear: plan → build → verify → polish
- Each step's output is the next step's input
- No opportunity for parallelism

### Task Graph Example
```
Task 1 (architect): "Create [plan/spec]"
  Input:  User requirements + existing assets
  Output: Plan document with structure, approach, acceptance criteria
  Deps:   none

Task 2 (developer): "Produce [primary artifact]"
  Input:  Plan document from Task 1
  Output: Complete artifact following plan
  Deps:   Task 1

Task 3 (tester): "Validate [artifact]"
  Input:  Artifact from Task 2 + acceptance criteria from Task 1
  Output: Validation report (pass/fail per criterion, issues found)
  Deps:   Task 2

Task 4 (reviewer): "Critique [artifact + validation]"
  Input:  Artifact + validation report
  Output: Quality report (findings rated by severity, improvement suggestions)
  Deps:   Task 3
```

### Handoff Protocol
- Lead forwards **full plan** from Planner to Builder (don't summarize — context loss is the #1 failure mode)
- Lead forwards **artifact + relevant plan sections** from Builder to Validator
- Lead forwards **artifact + validation report** from Validator to Critic
- Lead collects **all 4 outputs** for final synthesis

### Common Domains
- Software feature development
- Content creation (article, documentation)
- Report writing
- Process design

---

## 2. parallel-merge

```
                 ┌──────────┐
             ┌──▶│ Builder  │──┐
             │   └──────────┘  │
┌──────────┐ │   ┌──────────┐  │   ┌──────────┐    ┌──────────┐
│ Planner  │─┼──▶│ Validator│──┼──▶│   Lead   │───▶│Validator │
│(architect)│ │  └──────────┘  │   │  Merge   │    │  Gate    │
└──────────┘ │   ┌──────────┐  │   └──────────┘    └──────────┘
             └──▶│  Critic  │──┘
                 └──────────┘
```

### When to Use
- Multiple independent perspectives are valuable
- Work can be done in parallel without dependencies
- Lead synthesis is the critical value-add (combining viewpoints)

### Task Graph Example
```
Task 1 (architect): "Frame the problem and define evaluation criteria"
  Input:  User's question/topic + constraints
  Output: Problem framing + criteria matrix + assigned angles
  Deps:   none

Task 2a (developer): "Analyze from [Angle A] perspective"
  Input:  Problem framing from Task 1
  Output: Analysis with pros/cons/risks from Angle A
  Deps:   Task 1

Task 2b (tester): "Analyze from [Angle B] perspective"
  Input:  Problem framing from Task 1
  Output: Analysis with pros/cons/risks from Angle B
  Deps:   Task 1

Task 2c (reviewer): "Analyze from [Angle C] perspective"
  Input:  Problem framing from Task 1
  Output: Analysis with pros/cons/risks from Angle C
  Deps:   Task 1

Task 3 (lead): "Merge analyses into unified recommendation"
  Input:  All 3 analyses
  Output: Synthesized recommendation with tradeoff matrix
  Deps:   Task 2a, 2b, 2c
```

### Handoff Protocol
- Lead sends **identical problem framing** from Planner to all 3 parallel teammates
- **Optionally** enable cross-messaging between parallel teammates (use broadcast sparingly)
- Lead collects **all parallel outputs** before merging
- Lead may use Validator for a final gate check after merge

### Common Domains
- Research & exploration
- Business strategy (market vs. financial vs. operational angles)
- Technology evaluation
- Risk assessment

---

## 3. iterative-review

```
┌──────────┐    ┌──────────┐ ◀─┐    ┌──────────┐    ┌──────────┐
│ Planner  │───▶│ Builder  │   │───▶│ Validator │───▶│   Lead   │
│(architect)│   │(developer)│───┘   │ (tester) │    │Synthesis │
└──────────┘    └──────────┘       └──────────┘    └──────────┘
                  ▲      │
                  │ ┌────────┐
                  └─│ Critic │
                    │(reviewer)│
                    └────────┘
                  (max N rounds)
```

### When to Use
- Output quality improves significantly with feedback loops
- Creator-critic dialogue produces better results than single-pass
- Domain has established review/revision processes

### Task Graph Example
```
Task 1 (architect): "Define requirements and quality criteria"
  Input:  User brief + reference materials
  Output: Detailed requirements spec + quality rubric
  Deps:   none

Task 2 (developer): "Create first draft of [artifact]"
  Input:  Requirements from Task 1
  Output: Draft v1
  Deps:   Task 1

Task 3 (reviewer): "Review draft and provide feedback"
  Input:  Draft v1 + quality rubric from Task 1
  Output: Feedback with specific, actionable revision requests
  Deps:   Task 2

Task 4 (developer): "Revise based on feedback"
  Input:  Draft v1 + reviewer feedback
  Output: Draft v2 (revised)
  Deps:   Task 3

[Repeat Tasks 3-4 up to N times if quality criteria not met]

Task 5 (tester): "Final validation against all acceptance criteria"
  Input:  Final draft + original requirements
  Output: Validation report (pass/fail per criterion)
  Deps:   Task 4 (final round)
```

### Loop Control
- **Default max:** 2 Builder↔Critic rounds
- **Escalation:** If not converging after max rounds, Lead asks user: "Continue iteration or finalize?"
- **Exit criteria:** Critic's feedback has no critical/major items remaining

### Handoff Protocol
- Lead relays **Critic's feedback verbatim** to Builder (don't filter — Builder needs full context)
- Lead tracks round number and quality trajectory
- Lead decides when to exit loop based on Critic's severity ratings

### Common Domains
- Content editing (draft ↔ editor)
- Design refinement (prototype ↔ review)
- Proposal writing
- Code review cycles

---

## 4. fan-out-fan-in

```
                 ┌────────────┐
             ┌──▶│ Chunk A    │──┐
             │   │(architect) │  │
             │   └────────────┘  │
┌──────────┐ │   ┌────────────┐  │   ┌──────────┐    ┌──────────┐
│ Planner  │─┼──▶│ Chunk B    │──┼──▶│   Lead   │───▶│  Critic  │
│(architect)│ │  │(developer) │  │   │ Fan-in   │    │  Gate    │
└──────────┘ │   └────────────┘  │   └──────────┘    └──────────┘
             │   ┌────────────┐  │
             ├──▶│ Chunk C    │──┤
             │   │ (tester)   │  │
             │   └────────────┘  │
             │   ┌────────────┐  │
             └──▶│ Chunk D    │──┘
                 │(reviewer)  │
                 └────────────┘
```

### When to Use
- Large body of work can be split into independent chunks
- All chunks follow the same process but on different inputs
- Merge/integration step is needed after parallel completion

### Task Graph Example
```
Task 1 (architect): "Decompose work and define chunk contracts"
  Input:  Full scope + constraints
  Output: Chunk definitions with interfaces/contracts between them
  Deps:   none

Task 2a (architect): "Process Chunk A: [scope]"
  Input:  Chunk A definition + relevant inputs
  Output: Chunk A artifact following contract
  Deps:   Task 1

Task 2b (developer): "Process Chunk B: [scope]"
  Input:  Chunk B definition + relevant inputs
  Output: Chunk B artifact following contract
  Deps:   Task 1

Task 2c (tester): "Process Chunk C: [scope]"
  Input:  Chunk C definition + relevant inputs
  Output: Chunk C artifact following contract
  Deps:   Task 1

Task 2d (reviewer): "Process Chunk D: [scope]"
  Input:  Chunk D definition + relevant inputs
  Output: Chunk D artifact following contract
  Deps:   Task 1

Task 3 (lead): "Merge all chunks, verify contracts honored"
  Input:  All 4 chunk artifacts
  Deps:   Task 2a, 2b, 2c, 2d

Task 4 (reviewer): "Final quality gate on merged result"
  Input:  Merged artifact
  Output: Quality report
  Deps:   Task 3
```

### Key Consideration
- Planner's **chunk contracts** are critical: they define interfaces between chunks so merge works
- If chunks have cross-dependencies, use sequential or iterative-review instead
- Lead performs the integration/merge step

### Common Domains
- Multi-module software features (backend, frontend, API, tests)
- Large document sections (chapters, modules)
- Codebase-wide audits (security, performance, accessibility)
- Dataset processing (partition → process → combine)

---

## Choosing the Right Pattern

```
Is work naturally linear, step-by-step?
├── YES → sequential
└── NO
    ├── Can it be split into independent chunks of SAME type?
    │   ├── YES → fan-out-fan-in
    │   └── NO
    │       ├── Do you need multiple PERSPECTIVES on same input?
    │       │   ├── YES → parallel-merge
    │       │   └── NO → iterative-review (if quality needs feedback loops)
    │       └── Default → sequential
    └── Does quality improve with creator-critic dialogue?
        ├── YES → iterative-review
        └── NO → sequential
```

## Combining Patterns

Patterns can be composed for complex workflows:
- **sequential + iterative-review:** Plan → (Build ↔ Critique ×2) → Validate → Final
- **fan-out-fan-in + sequential:** Decompose → Parallel chunks → Merge → Validate → Critique
- **parallel-merge + iterative-review:** Frame → Parallel analysis → Merge → (Refine ↔ Critique ×2) → Validate

### reference/prompt-templates.md

# Prompt Templates

Universal, pattern-based prompt templates. Domain specificity comes from Role Cards and Artifact Contracts — the prompt **skeleton** stays the same across all domains.

Replace `[bracketed]` values with your specifics.

---

## Universal Templates (All Patterns)

### Team Creation

```
Create a team of 4 teammates for [objective]:
- architect: [Planner title] — [planning responsibility + key context]
- developer: [Builder title] — [building responsibility + key context]
- tester:    [Validator title] — [validation responsibility + key context]
- reviewer:  [Critic title] — [critique responsibility + key context]
```

### Spawn Template (Universal)

```
Spawn a [teammate-id] teammate with the prompt:
"You are the [Domain Title] ([Generic Function]: Planner/Builder/Validator/Critic).

YOUR TASK: [task description from task list]

INPUT:
[Paste or reference the artifact from the previous step.
For first step: paste user requirements + source materials.]

PRODUCE: [Artifact Name]
Format: [Expected format — document, code, report, analysis, etc.]
Must include:
- [Required section/element 1]
- [Required section/element 2]
- [Required section/element 3]

CONSTRAINTS:
- [Domain rule 1]
- [Domain rule 2]
- [Style/standard to follow]

ACCEPTANCE CRITERIA:
- [Criterion 1]
- [Criterion 2]

When done, message the lead with your complete [Artifact Name].
If you encounter blockers, message the lead immediately with what you need."
```

### Handoff Message (Lead → Next Teammate)

```
Message [teammate-id]:
"The previous step ([Previous Title]) has completed. Here is their output:

[Paste artifact or key sections]

Your task is [task description]. Use the above as your primary input.

Key points to note:
- [Important decision/context from previous step]
- [Any open questions or flags]

Produce your [Artifact Name] and message me when done."
```

### Revision Request (Lead → Teammate)

```
Message [teammate-id]:
"Your [Artifact Name] needs revision. Specific feedback:

1. [Issue 1]: [What's wrong + what's expected]
2. [Issue 2]: [What's wrong + what's expected]

The following parts are good — keep them:
- [What works]

Please revise and message me with the updated [Artifact Name]."
```

### Final Synthesis (Lead → User)

```
## Workflow Complete: [Objective]

### Summary
[What was accomplished in 2-3 sentences]

### Deliverables
| Step | Agent | Artifact | Status |
|------|-------|----------|--------|
| 1. [Step name] | [Title] | [Artifact] | ✅ Complete |
| 2. [Step name] | [Title] | [Artifact] | ✅ Complete |
| 3. [Step name] | [Title] | [Artifact] | ✅ Complete |
| 4. [Step name] | [Title] | [Artifact] | ✅ Complete |

### Definition of Done
- [x] [Criterion 1]
- [x] [Criterion 2]
- [x] [Criterion 3]

### Remaining TODOs / Known Issues
- [Item 1]
- [Item 2]
```

---

## Pattern-Specific Templates

### sequential — Task List Template

```
Create these tasks with dependencies:

Task 1 (architect): "[Plan/Design] [subject]"
  - Input: [user requirements + existing assets]
  - Produce: [Plan artifact — format description]
  - Acceptance: [what makes this plan complete]
  - Deps: none

Task 2 (developer, depends on Task 1): "[Build/Create] [subject]"
  - Input: Plan from Task 1
  - Produce: [Primary artifact — format description]
  - Acceptance: [what makes this artifact complete]
  - Deps: Task 1

Task 3 (tester, depends on Task 2): "[Validate/Verify] [subject]"
  - Input: Artifact from Task 2 + criteria from Task 1
  - Produce: [Validation report — format description]
  - Acceptance: [pass/fail criteria defined]
  - Deps: Task 2

Task 4 (reviewer, depends on Task 3): "[Review/Critique] [subject]"
  - Input: Artifact + validation report
  - Produce: [Quality report — format description]
  - Acceptance: [all findings rated by severity]
  - Deps: Task 3
```

### parallel-merge — Task List Template

```
Create these tasks with dependencies:

Task 1 (architect): "Frame [topic] and define evaluation criteria"
  - Input: [user question/topic + constraints]
  - Produce: Problem framing + criteria matrix + angle assignments
  - Deps: none

Task 2a (developer, depends on Task 1): "Analyze from [Angle A] perspective"
  - Input: Problem framing from Task 1
  - Produce: Analysis with pros/cons/risks/recommendation from Angle A
  - Deps: Task 1

Task 2b (tester, depends on Task 1): "Analyze from [Angle B] perspective"
  - Input: Problem framing from Task 1
  - Produce: Analysis with pros/cons/risks/recommendation from Angle B
  - Deps: Task 1

Task 2c (reviewer, depends on Task 1): "Analyze from [Angle C] perspective"
  - Input: Problem framing from Task 1
  - Produce: Analysis with pros/cons/risks/recommendation from Angle C
  - Deps: Task 1

[Lead merges all analyses after Tasks 2a-2c complete]
```

### iterative-review — Task List Template

```
Create these tasks with dependencies:

Task 1 (architect): "Define [subject] requirements and quality rubric"
  - Input: [user brief + reference materials]
  - Produce: Requirements spec + quality criteria with severity levels
  - Deps: none

Task 2 (developer, depends on Task 1): "Create first draft of [artifact]"
  - Input: Requirements from Task 1
  - Produce: Draft v1
  - Deps: Task 1

Task 3 (reviewer, depends on Task 2): "Review draft against quality rubric"
  - Input: Draft v1 + quality rubric from Task 1
  - Produce: Feedback with actionable revision requests (rated by severity)
  - Deps: Task 2

Task 4 (developer, depends on Task 3): "Revise based on feedback"
  - Input: Draft v1 + reviewer feedback
  - Produce: Draft v2
  - Deps: Task 3

[Repeat Tasks 3-4 if critical/major items remain — max 2 rounds default]

Task 5 (tester, depends on Task 4): "Final validation"
  - Input: Final draft + original requirements
  - Produce: Pass/fail validation report
  - Deps: Task 4 (final round)
```

### fan-out-fan-in — Task List Template

```
Create these tasks with dependencies:

Task 1 (architect): "Decompose [scope] into independent chunks with contracts"
  - Input: Full scope + constraints
  - Produce: Chunk definitions with interfaces/contracts
  - Deps: none

Task 2a (architect, depends on Task 1): "Process Chunk A: [scope]"
  - Input: Chunk A definition + relevant inputs
  - Produce: Chunk A artifact per contract
  - Deps: Task 1

Task 2b (developer, depends on Task 1): "Process Chunk B: [scope]"
  - Input: Chunk B definition + relevant inputs
  - Produce: Chunk B artifact per contract
  - Deps: Task 1

Task 2c (tester, depends on Task 1): "Process Chunk C: [scope]"
  - Input: Chunk C definition + relevant inputs
  - Produce: Chunk C artifact per contract
  - Deps: Task 1

Task 2d (reviewer, depends on Task 1): "Process Chunk D: [scope]"
  - Input: Chunk D definition + relevant inputs
  - Produce: Chunk D artifact per contract
  - Deps: Task 1

[Lead merges all chunks after Tasks 2a-2d complete]

Task 3 (reviewer): "Quality gate on merged result"
  - Input: Merged artifact
  - Produce: Quality report
  - Deps: Lead merge
```

---

## Worked Examples

### Example A: Software Feature (sequential)

```
WORKFLOW INSTANCE SPEC
─────────────────────
Objective:      Add user authentication with JWT
Pattern:        sequential
Domain:         software-dev

ROLE CARDS
  Planner (architect):  Architect — Design auth flow, define API endpoints, DB schema
  Builder (developer):  Developer — Implement auth endpoints, middleware, DB models
  Validator (tester):   Tester — Write auth tests (unit + integration), test edge cases
  Critic (reviewer):    Code Reviewer — Security review, check OWASP top 10, code quality

ARTIFACTS
  Step 1 → Design Doc: API endpoints, JWT flow diagram, DB schema, middleware chain
  Step 2 → Source Code: Auth module files, migration, middleware
  Step 3 → Test Suite: Auth tests with coverage report
  Step 4 → Review Report: Security findings + code quality assessment
```

### Example B: Content Article (iterative-review)

```
WORKFLOW INSTANCE SPEC
─────────────────────
Objective:      Write a 2000-word guide on remote work productivity
Pattern:        iterative-review
Domain:         content-creation

ROLE CARDS
  Planner (architect):  Producer — Define audience, tone, outline, SEO keywords
  Builder (developer):  Writer — Draft article following brief, engaging style
  Validator (tester):   Fact-Checker — Verify statistics, check sources, accuracy
  Critic (reviewer):    Editor — Review clarity, flow, engagement, brand voice

ARTIFACTS
  Step 1 → Content Brief: Audience persona, outline, 5 SEO keywords, tone guide
  Step 2 → Draft: 2000-word article with source citations
  Step 3 → Editorial Feedback: Line-by-line suggestions, engagement improvements
  Step 4 → Fact-Check Report: Claim verification, source quality ratings
```

### Example C: Market Analysis (parallel-merge)

```
WORKFLOW INSTANCE SPEC
─────────────────────
Objective:      Evaluate entering the Southeast Asian e-commerce market
Pattern:        parallel-merge
Domain:         business-strategy

ROLE CARDS
  Planner (architect):  Strategist — Frame market entry question, define evaluation criteria
  Builder (developer):  Business Analyst — Market size, competitive landscape, SWOT
  Validator (tester):   Financial Modeler — TAM/SAM/SOM, investment required, ROI projections
  Critic (reviewer):    Risk Advisor — Regulatory risks, cultural barriers, operational challenges

ARTIFACTS
  Step 1 → Strategy Framework: Evaluation criteria, key questions per angle
  Step 2a → Market Analysis: Market data, competitors, opportunities
  Step 2b → Financial Model: Revenue projections, cost analysis, break-even
  Step 2c → Risk Assessment: Risk register, mitigations, go/no-go factors
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "doanbactam",
  "slug": "claude-agent-team-workflows",
  "displayName": "Agent Team Workflows",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770956303420,
    "commit": "https://github.com/openclaw/skills/commit/7ac702e290505d0165ee1cbea983e14d9433f5b5"
  },
  "history": []
}
```

