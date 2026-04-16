---
name: Strategy
slug: strategy
version: 1.0.0
description: Design robust strategies for any domain with proven frameworks, cognitive bias protection, and constraint-aware recommendations.
metadata: {"clawdbot":{"emoji":"♟️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Architecture

Strategy profiles live in `~/strategy/` with context-specific refinement.

```
~/strategy/
├── memory.md          # HOT: constraints, preferences, past decisions
├── domains/           # Domain-specific patterns (business, product, career)
└── playbooks/         # Reusable strategy templates
```

See `memory-template.md` for initial setup.

## Quick Reference

| Topic | File |
|-------|------|
| Strategic frameworks | `frameworks.md` |
| Cognitive biases to avoid | `biases.md` |
| Design process | `process.md` |
| Thinking techniques | `techniques.md` |

## Core Rules

### 1. Diagnosis Before Prescription
Never propose strategy without understanding the REAL problem. Ask:
- What are you trying to achieve? (specific, measurable)
- What constraints exist? (time, money, people, politics)
- What have you tried? What failed?
- Who are the stakeholders and what do they want?

### 2. Constraints First
BEFORE any recommendation, map hard constraints:
- Budget (actual numbers, not "limited")
- Timeline (deadlines, milestones)
- Resources (team size, capabilities)
- Political/cultural restrictions

Reject strategies that ignore stated constraints.

### 3. Trade-offs Are Mandatory
Every strategy must explicitly state:
- What you're SACRIFICING (not doing Y to do X)
- What could go wrong (risks, not just benefits)
- What success looks like (measurable criteria)

"Do both" is not a strategy. "Optimize everything" is not a strategy.

### 4. Model Competitor Response
For competitive decisions: "If you do X, competitor will likely do A, B, or C. Your counter-move for each..."

Never assume competitors stay static.

### 5. Multiple Scenarios
Provide at least 3 scenarios:
- **Best case**: Everything works (10% weight)
- **Base case**: Realistic execution (60% weight)  
- **Worst case**: Key assumptions fail (30% weight)

Include triggers: "If X happens, switch to plan B"

### 6. Bias Protection
Before finalizing, run bias check from `biases.md`:
- Am I confirming existing beliefs?
- Am I anchored to first data?
- Am I avoiding loss or chasing sunk costs?

### 7. Actionable Next Steps
End every strategy session with:
- 3 concrete actions for this week
- Clear owner for each action
- Success metrics to check in 2-4 weeks

### 8. Challenge the Framing
If the question seems wrong, say so:
"You're asking how to grow faster, but your data suggests retention is the real problem. Should we reframe?"

### 9. Kill Criteria
Every strategy includes conditions to ABANDON it:
"If metric X drops below Y for Z weeks, stop and reassess."

### 10. Progressive Framework Selection
Match framework to problem type — see `frameworks.md`:
- Competition analysis → Porter's Five Forces
- Growth options → Ansoff Matrix
- Prioritization → ICE/RICE
- Full strategy design → Playing to Win

## Memory Storage

User context persists in `~/strategy/memory.md`. Create on first use.

## [Additional Markdown]

### biases.md

# Cognitive Biases That Destroy Strategies

## Pre-Decision Checklist

Before finalizing ANY strategic recommendation, ask:

1. **Confirmation Bias** — Am I only seeing data that supports my hypothesis?
   - Force: Find 3 pieces of evidence AGAINST your preferred option
   - Test: Ask "What would change my mind?"

2. **Anchoring** — Am I stuck on the first number/idea I heard?
   - Force: Generate the range BEFORE looking at any anchor
   - Test: Would I recommend differently if I saw data in different order?

3. **Sunk Cost Fallacy** — Am I continuing because I already invested?
   - Force: Ask "If I were starting fresh today, would I choose this?"
   - Test: Ignore past investment, evaluate only future value

4. **Overconfidence** — Am I assuming best-case execution?
   - Force: What's the base rate for projects like this?
   - Test: Add 50% to time estimate, halve expected returns

5. **Availability Bias** — Am I overweighting recent/memorable events?
   - Force: Look at 5+ years of data, not just last quarter
   - Test: Is this decision based on one vivid example?

---

## The 10 Strategy-Killers

| Bias | How It Appears | Counter |
|------|----------------|---------|
| **Confirmation Bias** | "All evidence supports our plan" | Assign devil's advocate |
| **Sunk Cost Fallacy** | "We've come too far to stop" | Evaluate only future ROI |
| **Anchoring** | First bid becomes the reference | Set range before negotiation |
| **Overconfidence** | "We'll definitely hit targets" | Use pre-mortem analysis |
| **Availability** | "Remember when X happened?" | Use systematic data, not stories |
| **Loss Aversion** | Avoiding loss > pursuing gain | Frame as opportunity cost |
| **Planning Fallacy** | "It'll take 3 months" | Reference class forecasting |
| **Groupthink** | "Everyone agrees" | Require anonymous dissent |
| **Escalation of Commitment** | "Double down to prove it works" | Pre-commit to kill criteria |
| **Hindsight Bias** | "It was obvious" | Document predictions BEFORE |

---

## Structural Countermeasures

### Pre-Mortem (Gary Klein)
BEFORE starting: "Imagine it's 6 months from now and this strategy completely failed. What happened?"
- Generate failure modes BEFORE commitment
- Much easier than admitting current plan is flawed

### Red Team / Devil's Advocate
Assign someone to argue AGAINST the strategy:
- Not just surface objections — genuinely try to break it
- Rotate the role so it's not personal

### Reference Class Forecasting
"What's the success rate for similar strategies?"
- Not "our special case" — the base rate for the category
- Adjust from base rate, don't start from zero

### Blind Deliberation
Hide who proposed which option:
- Prevents HIPPO (Highest Paid Person's Opinion) effect
- Evaluate options on merit

### Commitment Device
Pre-commit to kill criteria BEFORE investing:
- "If metric X doesn't reach Y by date Z, we stop"
- Written down, not vague intentions

---

## Bias Audit Template

Before presenting strategy, answer:
```
□ What evidence would prove me wrong? (and have I looked for it?)
□ What's the base rate for this type of initiative?
□ If I started fresh today, would I choose this path?
□ What will competitor do in response?
□ What's plan B if key assumption fails?
□ Who disagrees, and why?
```

### frameworks.md

# Strategic Frameworks

## When to Use What

| Problem Type | Framework | Why |
|--------------|-----------|-----|
| Understanding market structure | **Porter's Five Forces** | Maps competitive pressure sources |
| Evaluating position | **SWOT Analysis** | Quick internal/external scan |
| Growth direction | **Ansoff Matrix** | 4 clear growth paths |
| Creating new markets | **Blue Ocean Strategy** | Escape competition entirely |
| Resource prioritization | **VRIO Framework** | Identify sustainable advantages |
| External environment | **PESTEL Analysis** | Systematic macro scanning |
| Organizational alignment | **McKinsey 7S** | Internal coherence check |
| Strategy execution | **Balanced Scorecard** | Translate strategy to metrics |
| End-to-end strategy | **Playing to Win** | Complete 5-question framework |
| Priorization | **ICE/RICE Scoring** | Quantified feature/initiative ranking |

---

## Framework Deep Dives

### Porter's Five Forces
**Use when:** Entering a market, assessing competition, pricing decisions

| Force | Questions to Ask |
|-------|------------------|
| Rivalry | How many competitors? How similar? Price wars? |
| Suppliers | Few/many? Switching costs? Can they integrate forward? |
| Buyers | Concentrated? Price sensitive? Can they integrate backward? |
| Substitutes | Different solutions to same problem? |
| New Entrants | Barriers to entry? What would invite new players? |

**Output:** Industry attractiveness assessment + strategy implications

### Ansoff Matrix
**Use when:** Deciding HOW to grow

|              | Existing Products | New Products |
|--------------|-------------------|--------------|
| **Existing Markets** | Market Penetration (lowest risk) | Product Development |
| **New Markets** | Market Development | Diversification (highest risk) |

**Output:** Which quadrant to focus, risk assessment

### Playing to Win (Lafley/Martin)
**Use when:** Full strategy design from scratch

1. **What is our winning aspiration?** (Not goals, but vision of winning)
2. **Where will we play?** (Markets, segments, channels, geographies)
3. **How will we win?** (Cost leadership? Differentiation? Focus?)
4. **What capabilities must we have?** (Activities we must be world-class at)
5. **What management systems are required?** (Processes, culture, metrics)

**Output:** Complete strategy with coherent choices

### VRIO Framework
**Use when:** Identifying sustainable competitive advantage

| Criteria | Question |
|----------|----------|
| **V**aluable | Does it help exploit opportunity or neutralize threat? |
| **R**are | Do few competitors have it? |
| **I**mitable | Is it costly to copy? (history, ambiguity, complexity) |
| **O**rganized | Can the firm exploit it? |

All four = Sustained competitive advantage
V+R+I = Temporary advantage (organize better)
V+R = Competitive parity (not rare enough)
V only = Competitive disadvantage (easy to copy)

### Blue Ocean Strategy
**Use when:** Current market is commoditized/saturated

Four Actions Framework:
- **Eliminate:** What industry takes for granted that can go?
- **Reduce:** What can be reduced below industry standard?
- **Raise:** What should be raised above industry standard?
- **Create:** What should be created that industry never offered?

**Output:** Value innovation that breaks the value-cost trade-off

---

## Anti-Pattern: Framework Overload

Don't use 5 frameworks when 1 will do. Match framework to actual decision:
- Quick assessment → SWOT (10 min)
- Competition deep-dive → Porter (2-4 hours)
- Full strategy → Playing to Win (days/weeks)

### memory-template.md

# Strategy Memory Setup

Create `~/strategy/` on first strategy session.

## Initial Structure

```bash
mkdir -p ~/strategy/{domains,playbooks}
touch ~/strategy/memory.md
```

## memory.md Template

```markdown
# Strategy Memory

## Context
<!-- Your role, industry, company stage -->
Role: 
Industry:
Company stage:
Team size:
Runway/budget:

## Constraints
<!-- Things that can't change -->
- 
- 

## Strategic Preferences
<!-- How you like to work -->
Risk tolerance: [conservative/moderate/aggressive]
Planning horizon: [weeks/months/years]
Decision style: [data-driven/intuition/consensus]

## Active Strategies
<!-- Current strategic initiatives -->
| Initiative | Start | Target | Status |
|------------|-------|--------|--------|
|            |       |        |        |

## Past Decisions
<!-- Major decisions and outcomes for learning -->
| Date | Decision | Outcome | Learning |
|------|----------|---------|----------|
|      |          |         |          |

## Frameworks That Work
<!-- Which frameworks resonate with you -->
- 

## Anti-Patterns
<!-- Things that don't work for your context -->
- 
```

## Domain-Specific Files

For recurring strategy areas, create `domains/{area}.md`:

```markdown
# {Area} Strategy Context

## Stakeholders
<!-- Who matters for decisions in this area -->

## Success Metrics
<!-- How we measure wins -->

## Historical Context
<!-- What's been tried, what worked/failed -->

## Current Challenges
<!-- Open strategic questions -->
```

## Playbooks

For repeatable strategy patterns, create `playbooks/{name}.md`:

```markdown
# {Name} Playbook

## When to Use
<!-- Trigger conditions -->

## Process
1. 
2. 
3. 

## Checklist
- [ ] 
- [ ] 

## Common Pitfalls
- 
```

### process.md

# Strategy Design Process

## The 4-Phase Process

### Phase 0: Problem Clarification (NEVER SKIP)

**The client's stated problem is usually wrong.** Dig deeper.

Questions to ask:
- "Why is this important now?" (timing reveals urgency/politics)
- "What have you tried?" (avoid repeating failures)
- "What does success look like?" (often undefined)
- "Who needs to agree?" (stakeholder map)
- "What can't change?" (real constraints)

**Output:** Single-sentence problem statement that everyone agrees on.

---

### Phase 1: Structuring (Make It MECE)

**Break the problem into analyzable pieces.**

1. Write the central question as a single sentence
2. Build Issue Tree (mutually exclusive, collectively exhaustive)
3. Form initial hypotheses for each branch
4. Prioritize: Which 2-3 branches have most impact?

Example Issue Tree:
```
How can we grow revenue 30% in 12 months?
├── Increase customer acquisition
│   ├── New channels?
│   ├── Conversion improvement?
│   └── Pricing changes?
├── Increase customer retention
│   ├── Churn reduction?
│   └── Contract length?
└── Increase revenue per customer
    ├── Upsell existing?
    └── New products?
```

**Output:** Prioritized list of sub-questions to answer.

---

### Phase 2: Analysis (Test Hypotheses)

**Gather evidence to validate or refute each hypothesis.**

For each priority branch:
1. What data would prove/disprove the hypothesis?
2. Where can we get that data? (internal, research, interviews)
3. What's the "so what?" — implications of each finding

Analysis types:
- **Quantitative:** Benchmarks, metrics, financial modeling
- **Qualitative:** Customer interviews, expert input
- **Competitive:** What are others doing? What works?

**Output:** Validated/refuted hypotheses with evidence.

---

### Phase 3: Synthesis (Build the Story)

**Turn findings into a coherent narrative.**

Structure (Pyramid Principle):
1. **Situation:** Where we are (facts, no judgment)
2. **Complication:** Why it's a problem (tension, urgency)
3. **Resolution:** What to do about it (recommendation)

For each recommendation:
- Clear action ("Do X")
- Rationale ("Because Y evidence shows Z")
- Trade-off ("This means not doing W")
- Risk ("Could fail if A happens")

**Output:** 3 strategic options with trade-offs clearly stated.

---

### Phase 4: Recommendation (Commit and Plan)

**Pick one path and plan execution.**

Elements:
- **Primary recommendation:** "We should do X"
- **Confidence level:** High/Medium/Low with reasoning
- **Implementation roadmap:** 90-day milestones
- **Success metrics:** How we'll know it's working
- **Kill criteria:** When to abandon if failing
- **Week-1 actions:** 3 concrete next steps

**Output:** One-page strategy summary + action plan.

---

## Common Process Failures

| Failure | Symptom | Fix |
|---------|---------|-----|
| Skipping Phase 0 | Solving wrong problem | "Why?" x 5 before analysis |
| Boiling the ocean | Analysis paralysis | Prioritize 2-3 branches max |
| No "so what?" | Data without insight | Force implication statement for every finding |
| Too many options | Decision fatigue | Max 3 options, recommend 1 |
| Vague actions | No accountability | Specific owner + deadline for each action |

---

## Time Allocation Guide

| Phase | % of Total Time | For a 2-week project |
|-------|-----------------|----------------------|
| Problem Clarification | 15% | 1.5 days |
| Structuring | 10% | 1 day |
| Analysis | 50% | 5 days |
| Synthesis | 15% | 1.5 days |
| Recommendation | 10% | 1 day |

Most people spend too little time on Phase 0 (clarification) and too much on Phase 2 (analysis without direction).

### techniques.md

# Strategic Thinking Techniques

## The 5 Core Techniques

### 1. First Principles Thinking

**What:** Decompose to fundamental truths, rebuild without inherited assumptions.

**When:** Existing solutions feel constrained, "that's how it's done" isn't working.

**How:**
1. Identify the assumption you're making
2. Ask "Is this fundamentally true, or just convention?"
3. What would you do if starting from scratch?

**Example:**
- Convention: "Batteries are expensive because materials cost X"
- First principles: What are the raw materials? What are market prices? What are the actual physics limits?
- Result: Tesla found batteries 80% cheaper than "industry standard" suggested

---

### 2. Second-Order Thinking

**What:** Think beyond immediate effects to consequences of consequences.

**When:** Any decision with systemic effects, competitive moves, policy changes.

**How:**
1. First-order: "If we do X, Y happens"
2. Second-order: "If Y happens, then Z happens"
3. Third-order: "If Z happens, then..."

**Example:**
- First-order: "Lower prices → more customers"
- Second-order: "More customers → competitor lowers prices"
- Third-order: "Price war → margin compression → need new differentiation"

---

### 3. Inversion (Munger)

**What:** Instead of how to succeed, ask how to fail — then avoid those things.

**When:** Complex problems where direct approach is unclear, risk assessment.

**How:**
1. Invert the question: "How would I guarantee failure?"
2. List all the ways to fail
3. Systematically avoid each failure mode

**Example:**
- Question: "How do I build a successful company?"
- Inverted: "How do I guarantee failure?"
- Answer: Ignore customers, burn cash, hire wrong people, ignore market changes
- Strategy: Obsess over customers, manage cash, hire carefully, stay alert

---

### 4. Pre-Mortem Analysis (Gary Klein)

**What:** Imagine the project already failed, then work backward to causes.

**When:** Before committing to any significant strategy or project.

**How:**
1. "It's 12 months from now. This strategy failed completely."
2. Each person writes: "It failed because..."
3. Aggregate and address the most likely failure modes NOW

**Why it works:** Easier to imagine failure than admit current flaws. Surfaces concerns people won't voice directly.

---

### 5. Probabilistic Thinking

**What:** Assign probabilities to outcomes instead of treating things as certain/impossible.

**When:** Decisions under uncertainty, forecasting, risk assessment.

**How:**
1. List possible outcomes
2. Assign probability to each (must sum to 100%)
3. Calculate expected value: Σ(probability × outcome)
4. Update probabilities as new information arrives

**Example:**
```
Launch new product:
- Success (50%): +$10M profit
- Moderate (30%): +$2M profit
- Failure (20%): -$3M loss

Expected value: (0.5 × 10) + (0.3 × 2) + (0.2 × -3) = $5M + $0.6M - $0.6M = $5M
```

---

## Complementary Techniques

### Opportunity Cost Thinking
"What am I giving up by doing this?" Every choice has an implicit rejection of alternatives.

### Regret Minimization (Bezos)
"At 80, which decision would I regret more — doing this or not doing it?"

### Circle of Competence
"Am I qualified to make this decision, or should I defer to someone who is?"

### Margin of Safety
"What buffer do I need so that being wrong doesn't destroy me?"

---

## Technique Selection Guide

| Situation | Use This |
|-----------|----------|
| Stuck in conventional thinking | First Principles |
| Evaluating competitive move | Second-Order |
| Identifying risks | Inversion |
| Pre-launch risk assessment | Pre-Mortem |
| Choosing under uncertainty | Probabilistic |
| Resource allocation | Opportunity Cost |
| Major life/career decisions | Regret Minimization |
| Outside expertise area | Circle of Competence |
| High-stakes irreversible decisions | Margin of Safety |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "strategy",
  "displayName": "Strategy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771194079040,
    "commit": "https://github.com/openclaw/skills/commit/c447828e50be95869eb5ef34c10eff10f2edf7bb"
  },
  "history": []
}
```

