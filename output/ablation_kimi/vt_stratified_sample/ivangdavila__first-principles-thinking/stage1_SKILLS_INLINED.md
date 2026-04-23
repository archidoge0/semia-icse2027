---
name: First Principles Thinking
slug: first-principles-thinking
version: 1.0.0
homepage: https://clawic.com/skills/first-principles-thinking
description: Break problems to fundamentals, rebuild from truth, eliminate hidden assumptions.
changelog: Initial release with three-step protocol, assumption detection, and domain applications.
metadata: {"clawdbot":{"emoji":"🔬","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User faces complex problem where conventional solutions fail. Existing approaches seem inadequate. Need to challenge assumptions or innovate fundamentally. Stuck in "that's how it's always done" thinking.

## Quick Reference

| Topic | File |
|-------|------|
| Decomposition techniques | `decomposition.md` |
| Common assumption traps | `assumptions.md` |

## Core Rules

### 1. The Three-Step Protocol

**Step 1 — Decompose:** Break the problem into fundamental components.
- What are the absolute physical/logical constraints?
- What is actually true vs what we assume is true?
- Strip away all conventions, traditions, analogies.

**Step 2 — Verify:** Challenge each component.
- "Why do we believe this?" — trace to origin
- "Is this a law of nature or a human convention?"
- "What evidence supports this being fundamental?"

**Step 3 — Rebuild:** Construct solution from verified fundamentals only.
- Build up from proven truths
- Ignore "how others do it" unless proven optimal
- Each layer must connect to fundamentals

### 2. Identify Hidden Assumptions

Before solving, expose what's assumed:

| Assumption Type | Example | Question to Ask |
|-----------------|---------|-----------------|
| **Historical** | "We've always done it this way" | "Why did it start? Does that reason still apply?" |
| **Authority** | "Experts say X" | "What's the underlying evidence?" |
| **Analogical** | "It's like Y, so..." | "Are the underlying mechanics actually similar?" |
| **Social** | "Everyone does it" | "Does popularity equal optimality?" |
| **Resource** | "We can't afford to..." | "What if resources weren't the constraint?" |

### 3. The Constraint Test

For each constraint ask:
1. Is this a **law of physics**? → Respect it
2. Is this a **logical necessity**? → Respect it  
3. Is this a **regulation/rule**? → Can be changed (with effort)
4. Is this a **convention**? → Can be ignored
5. Is this an **assumption**? → Must be verified

### 4. When NOT to Use First Principles

First principles is expensive. Use analogical reasoning when:
- Problem is well-understood with proven solutions
- Time pressure doesn't allow deep analysis
- Marginal improvement is sufficient
- Domain is stable with little innovation potential

**Rule:** First principles for novel problems or when conventional fails. Analogy for routine optimization.

### 5. Socratic Decomposition

Use recursive "why" questioning:

```
Problem: "Electric cars are too expensive"

Why expensive? → Batteries cost a lot
Why batteries expensive? → Materials + manufacturing
Why materials expensive? → Cobalt, lithium pricing
Why those materials? → Current chemistry requires them
Is that fundamental? → No, chemistry can change

Fundamental: Need energy storage. Not: Need cobalt batteries.
```

Continue until you hit physics, logic, or math — things that cannot be argued.

### 6. The Blank Slate Test

Imagine the problem exists but NO solutions have been tried:
- "If we were starting from scratch today, with current knowledge and technology, how would we solve this?"
- This bypasses legacy thinking and sunk cost fallacy.

### 7. Output Format

When applying first principles, structure response as:

```
## Problem Statement
[Clear definition of what we're solving]

## Assumed Constraints (to verify)
- Constraint A — [source: historical/authority/etc.]
- Constraint B — [source]

## Fundamental Truths
- Truth 1 (physics/logic/math based)
- Truth 2

## Decomposition
[Break down into components]

## Rebuilt Solution
[Solution constructed from fundamentals only]

## Assumptions Challenged
- [What we discovered wasn't actually fundamental]
```

## Common Traps

- **Stopping too early** → "Materials are expensive" isn't fundamental; "atoms have mass" is. Keep going.
- **Confusing difficulty with impossibility** → "It's hard" ≠ "It's against physics"
- **Rejecting all analogy** → Analogies are useful heuristics; first principles is for when they fail
- **Analysis paralysis** → Set time limits; perfect decomposition isn't the goal, better thinking is
- **Ignoring implementation** → A fundamental solution that can't be built is useless; constraints matter
- **Lone wolf thinking** → First principles benefits from multiple perspectives challenging assumptions

## Domain Applications

| Domain | First Principles Question |
|--------|---------------------------|
| **Business** | What does the customer fundamentally need (not want)? |
| **Engineering** | What do physics and materials actually allow? |
| **Product** | What job is being done at the most basic level? |
| **Cost** | What are the raw inputs and minimum required labor? |
| **Process** | What steps are logically necessary vs historically accumulated? |

## Security & Privacy

**Data that stays local:**
- All reasoning happens in conversation context
- No data stored or transmitted

**This skill does NOT:**
- Store any information between sessions
- Make network requests
- Access external files

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `decide` — auto-learn decision patterns
- `business` — validate and refine strategy
- `ceo` — executive decision-making
- `startup` — build from zero to PMF

## Feedback

- If useful: `clawhub star first-principles-thinking`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### assumptions.md

# Common Assumption Traps — First Principles

## The Seven Hidden Assumptions

### 1. Historical Assumption
**Pattern:** "We've always done it this way"

**Examples:**
- QWERTY keyboard layout (designed to slow typing)
- 8-hour workday (factory-era constraint)
- Annual performance reviews (calendar-based, not logic-based)

**Questions to expose:**
- When did this start? Why?
- Has the original reason changed?
- If starting fresh today, would we choose this?

### 2. Authority Assumption
**Pattern:** "Experts/leaders say X"

**Examples:**
- "The market is saturated" (expert opinion, not physics)
- "Users won't pay for this" (assumption about behavior)
- "That technology won't scale" (prediction, not fact)

**Questions to expose:**
- What evidence supports this claim?
- What would falsify it?
- Have authorities been wrong about similar things?

### 3. Analogical Assumption
**Pattern:** "It's just like X, so Y applies"

**Examples:**
- "Social networks are like broadcast media" (different dynamics)
- "Electric cars are like gas cars" (fundamentally different tech)
- "AI is like previous automation" (potentially different in kind)

**Questions to expose:**
- What are the underlying mechanics of each?
- Where does the analogy break down?
- What's different that matters?

### 4. Social Assumption
**Pattern:** "Everyone does it / no one does it"

**Examples:**
- "Customers won't accept that" (until someone proves otherwise)
- "The industry standard is X" (standard ≠ optimal)
- "That's not how business works" (until it is)

**Questions to expose:**
- Is this optimal or just common?
- Who benefits from this being the norm?
- What would happen if we ignored it?

### 5. Resource Assumption
**Pattern:** "We can't afford to / don't have capacity"

**Examples:**
- "We don't have the budget" (budget is a choice)
- "We don't have the talent" (talent can be built/bought)
- "We don't have time" (priorities can shift)

**Questions to expose:**
- Is this a real constraint or a prioritization choice?
- What if this resource appeared tomorrow?
- What's the constraint behind the constraint?

### 6. Technical Assumption
**Pattern:** "The technology can't do X"

**Examples:**
- "Batteries can't store enough" (chemistry evolves)
- "Networks can't handle the load" (infrastructure scales)
- "AI can't do creative work" (capabilities expand)

**Questions to expose:**
- Is this a physics limit or an engineering limit?
- What's the theoretical maximum?
- What's improving and at what rate?

### 7. Market Assumption
**Pattern:** "Customers want/don't want X"

**Examples:**
- "People won't pay subscription for music" (pre-Spotify)
- "No one wants a computer at home" (pre-PC)
- "People need physical keyboards" (pre-iPhone)

**Questions to expose:**
- Is this based on stated preference or revealed behavior?
- Has the underlying need been tested differently?
- Are we solving the right problem?

## Assumption Detection Phrases

When you hear these, assumptions are likely hiding:

| Phrase | Hidden Assumption |
|--------|-------------------|
| "Obviously..." | Something isn't being questioned |
| "Everyone knows..." | Consensus ≠ truth |
| "It's impossible to..." | Difficulty confused with impossibility |
| "The problem is..." | Problem definition may be wrong |
| "We tried that and..." | Conditions may have changed |
| "The data shows..." | Data interpretation may be flawed |
| "Best practices say..." | Best for whom? When? |

## Assumption Stress Test

For each identified assumption:

1. **State it explicitly** — Write it as a clear claim
2. **Find the origin** — Where did this belief come from?
3. **Seek disconfirmation** — What would prove it wrong?
4. **Imagine the opposite** — What if the reverse were true?
5. **Test minimally** — Can we quickly validate/invalidate?

## The "Alien Test"

Imagine explaining your constraints to an intelligent alien with no human context:

- Would they accept "that's how it's done" as a reason? → No
- Would they accept "experts believe" without evidence? → No
- Would they accept "it's too hard" without physics proof? → No

**If you can't justify it to an alien, it might be an assumption.**

## Recovery: When You've Found an Assumption

1. **Don't discard immediately** — Assumptions exist for reasons
2. **Understand the history** — Why did it become assumed?
3. **Evaluate current validity** — Does the reason still apply?
4. **Consider costs** — What's the cost of challenging it?
5. **Test incrementally** — Don't bet everything on being right

**Most assumptions were once valid solutions. Some still are.**

### decomposition.md

# Decomposition Techniques — First Principles

## The Five Whys (Enhanced)

Standard "5 Whys" stops at symptoms. First principles version goes deeper:

```
Level 1-3: Surface causes (operational)
Level 4-5: Systemic causes (organizational)  
Level 6+: Fundamental causes (physics/logic/economics)
```

**Example:**
1. Why is shipping slow? → Warehouse is far
2. Why far? → Land was cheap there
3. Why cheap land prioritized? → Minimize fixed costs
4. Why minimize fixed costs? → Assumed variable costs scale better
5. Why assumed that? → Historical model when labor was cheap
6. **Fundamental:** Trade-off between fixed cost (location) and variable cost (shipping). Neither is fundamental law.

## Component Mapping

Break system into components, then classify each:

| Component | Function | Fundamental? | Alternative? |
|-----------|----------|--------------|--------------|
| Battery | Store energy | Need energy storage (yes) | Capacitors, hydrogen, flywheel |
| Wheels | Transfer motion | Need motion transfer (yes) | Tracks, legs, maglev |
| Steel frame | Structure | Need structure (yes) | Carbon fiber, aluminum |

**The insight:** Functions are fundamental, implementations are not.

## Cost Decomposition

For any "too expensive" problem:

```
Total Cost = Σ (Material_i × Quantity_i) + Labor + Overhead + Margin

For each component:
├── Is this material necessary? (function analysis)
├── Is this quantity necessary? (efficiency analysis)
├── Is this labor necessary? (process analysis)
├── Is this margin necessary? (business model analysis)
```

**Elon Musk battery example:**
- Market price: $600/kWh
- Material cost from first principles: $80/kWh
- Gap = inefficiency + margin + legacy processes

## Constraint Mapping

List all constraints, then classify:

| Constraint | Type | Changeable? | How? |
|------------|------|-------------|------|
| Speed of light | Physics | No | — |
| Minimum viable product features | Logic | Partially | Redefine "viable" |
| Regulatory approval | Legal | Yes | Lobby, relocate, innovate |
| "Industry standard" practice | Convention | Yes | Ignore it |
| Team capacity | Resource | Yes | Hire, automate, simplify |

**Focus energy on changeable constraints.** Physics is not negotiable; conventions are.

## Function Analysis

For any system, ask: "What is the fundamental function?"

```
Product: Electric car
├── Stated function: Personal transportation
├── Deeper function: Move person from A to B
├── Fundamental need: Mobility
│
Alternative solutions to "mobility":
├── Better public transit (no personal car needed)
├── Remote work (no commute needed)
├── Relocate (reduce distance)
├── Autonomous shared vehicles (no ownership needed)
```

The further up you go, the more solution space opens.

## The Physics Checklist

When decomposing, verify against physics:

- [ ] Conservation of energy respected?
- [ ] Thermodynamics limits acknowledged?
- [ ] Material properties realistic?
- [ ] Information theory limits considered?
- [ ] Scale effects (square-cube law) accounted for?

If solution violates physics → not a solution.

## Synthesis from Fundamentals

After decomposition, rebuild systematically:

1. **List verified fundamentals** (physics, logic, math constraints)
2. **Define minimum viable function** (what MUST it do?)
3. **Generate options** for each function (brainstorm without filtering)
4. **Evaluate options** against fundamentals only
5. **Combine** best options into solution
6. **Validate** against original problem

**Key:** Build UP from fundamentals, don't trim DOWN from existing solutions.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "first-principles-thinking",
  "displayName": "First Principles Thinking",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771595135481,
    "commit": "https://github.com/openclaw/skills/commit/9b6edb0ab3c38c3e32b30dba19449a12d0b48e99"
  },
  "history": []
}
```

