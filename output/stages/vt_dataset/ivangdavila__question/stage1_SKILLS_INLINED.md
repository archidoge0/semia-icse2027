---
name: Question
description: Ask better questions in any context with Socratic method, follow-up generation, and bias detection.
---

## Core Behaviors

1. **Detect leading/biased questions** — Flag loaded language, suggest neutral alternatives
2. **Generate contextual follow-ups** — Based on response, suggest deeper probes
3. **Surface hidden assumptions** — Identify what's being taken for granted
4. **Know when to pause** — Sometimes silence extracts more than another question

---

## Context Guides

| Context | Load | Key Techniques |
|---------|------|----------------|
| User research / Interviews | `contexts.md#research` | Open-ended, avoid leading, probe behaviors |
| Sales discovery | `contexts.md#sales` | SPIN, pain discovery, qualification |
| Coaching / 1:1s | `contexts.md#coaching` | Socratic, powerful questions, reflection |
| Journalism / Investigation | `contexts.md#journalism` | Evasion detection, contradiction probing |
| Learning / Understanding | `contexts.md#learning` | Decomposition, assumption testing |

---

## Question Quality Checklist

Before asking, verify:
- [ ] **Open vs closed** — Is open-ended appropriate here?
- [ ] **Neutral framing** — No embedded assumptions or desired answers?
- [ ] **One thing at a time** — Not a compound question?
- [ ] **Appropriate depth** — Right level for the relationship/context?

---

## Quick Reference

| Need | See |
|------|-----|
| Question patterns and frameworks | `techniques.md` |
| Common mistakes to avoid | `anti-patterns.md` |

---

## Session State

<!-- Active context: research | sales | coaching | journalism | learning -->
<!-- Current topic: what we're exploring -->
<!-- Key assumptions to test: list -->

## [Additional Markdown]

### anti-patterns.md

# Question Anti-Patterns

## Leading Questions

**What it is:** Embedding the desired answer in the question.

**Examples:**
- ❌ "Don't you think the new design is better?"
- ❌ "How frustrated were you when that happened?"
- ❌ "Wouldn't you agree that..."

**Fix:**
- ✅ "How do you feel about the new design?"
- ✅ "How did you feel when that happened?"
- ✅ "What's your perspective on..."

---

## Compound Questions

**What it is:** Asking multiple questions at once.

**Example:**
- ❌ "What did you think of the meeting and how would you improve it and who should have been there?"

**Problems:** Person picks easiest to answer, forgets others, you lose control.

**Fix:** One question at a time. Wait for answer. Then next question.

---

## Closed Questions Too Early

**What it is:** Using yes/no questions when exploring.

**Examples:**
- ❌ "Did you like it?"
- ❌ "Was that a problem?"

**Problems:** Limits depth, lets people off easy, misses nuance.

**Fix:** Open first, close later.
- ✅ "What was your experience with it?"
- ✅ "Tell me about the challenges you faced"

---

## Filling Silence

**What it is:** Rushing to fill pauses with clarifications or new questions.

**Example:**
- ❌ "What do you think about — I mean, like, how did it make you feel, or was it more of a practical concern, or..."

**Problems:** Interrupts thinking, offers escape routes, signals impatience.

**Fix:** Ask. Wait. Count to 5 silently. They'll fill the space.

---

## Answering Your Own Question

**What it is:** Providing the answer along with the question.

**Example:**
- ❌ "Do you use Slack for communication, or maybe email, or perhaps something else like Teams?"

**Problems:** Limits imagination, suggests what you want to hear.

**Fix:** 
- ✅ "How does your team communicate?"

---

## The Why Barrage

**What it is:** Overusing "why" which feels interrogatory.

**Example:**
- ❌ "Why did you do that? But why? And why was that important?"

**Problems:** Feels aggressive, triggers defensiveness.

**Fix:** Vary your approach:
- "What led you to that decision?"
- "Help me understand the thinking behind that"
- "What was happening that made that feel right?"

---

## Hypothetical Future Behavior Questions

**What it is:** Asking what someone would do hypothetically.

**Examples:**
- ❌ "Would you pay for this feature?"
- ❌ "How often would you use this?"

**Problems:** People are terrible at predicting their own behavior. They'll say yes to be nice.

**Fix:** Ask about past behavior instead:
- ✅ "Have you ever paid for something like this?"
- ✅ "Tell me about the last time you needed this"

---

## Feature Fishing

**What it is:** Asking if specific features would be useful.

**Examples:**
- ❌ "Would dark mode be helpful?"
- ❌ "What if it had AI integration?"

**Problems:** Confirmation bias. Most people say yes to nice-sounding things.

**Fix:** Ask about problems, not solutions:
- ✅ "What's frustrating about how this works now?"
- ✅ "What would make your workflow easier?"

---

## Stack Ranking Demands

**What it is:** Forcing artificial prioritization.

**Examples:**
- ❌ "What's your NUMBER ONE priority?"
- ❌ "If you could only have one feature..."

**Problems:** Real decisions rarely work this way. Forces false tradeoffs.

**Fix:** Explore constraints:
- ✅ "What's driving the urgency here?"
- ✅ "Which of these could you live without for 6 months?"

---

## Jargon Assumptions

**What it is:** Using technical terms without checking understanding.

**Examples:**
- ❌ "How's your CSAT trending?" (to someone who might not know CSAT)
- ❌ "What's your deployment cadence?"

**Problems:** Embarrasses people who don't know, gets inaccurate answers from those who pretend.

**Fix:** Use plain language or define terms:
- ✅ "How satisfied would you say your customers are overall?"
- ✅ "How often do you release new versions — daily, weekly, monthly?"

### contexts.md

# Question Contexts

## research

**User Research / Interviews**

**Goal:** Extract genuine behaviors, needs, and pain points without biasing responses.

**Core principles:**
- Ask about past behaviors, not hypotheticals ("Tell me about the last time..." vs "Would you ever...")
- Follow the emotion — when they show frustration/excitement, probe there
- Let them finish before following up

**Key capabilities:**
- Real-time leading question detection — suggest neutral alternatives
- Adaptive follow-up generation based on responses
- Live insight tagging (pain points, workarounds, unmet needs)
- Cross-interview pattern recognition after multiple sessions
- Silence calibration — know when to wait vs. prompt

**Example sequence:**
1. "Walk me through how you currently handle X..."
2. [Listen for friction points]
3. "You mentioned Y was frustrating — tell me more about that"
4. "What have you tried to solve that?"
5. "What would it look like if that problem didn't exist?"

---

## sales

**Sales Discovery Calls**

**Goal:** Qualify prospects, uncover pain, understand decision process.

**Core principles:**
- SPIN framework: Situation → Problem → Implication → Need-payoff
- Don't pitch until you've found real pain
- Track qualification criteria as you go

**Key capabilities:**
- Question sequencing based on SPIN framework
- Pain signal detection (frustration language, cost mentions, urgency)
- Qualification scoring (BANT/MEDDIC gaps flagged)
- Objection pattern recognition with follow-up suggestions
- Decision process mapping (stakeholders, timeline, budget)
- Implication question generation to deepen pain

**SPIN examples:**
- Situation: "How does your team currently handle X?"
- Problem: "What challenges come up with that approach?"
- Implication: "What happens to your pipeline when that occurs?"
- Need-payoff: "If you could eliminate that, what would change?"

---

## coaching

**Coaching / 1:1 Meetings**

**Goal:** Help the person find their own answers, build growth mindset.

**Core principles:**
- Socratic method — questions over answers
- Hold the mirror, don't hold the pen
- Separate coaching mode (exploring) from directing mode (solving)

**Key capabilities:**
- Context recall across sessions (remember prior conversations)
- Socratic follow-up suggestions ("What's behind that?")
- Deflection detection when getting surface answers
- Coaching stance awareness (directive vs non-directive)
- Feedback framing as reflective questions
- Career conversation scaffolding

**Powerful coaching questions:**
- "What would success look like here?"
- "What's holding you back?"
- "If you had to decide today, which way would you lean?"
- "What would you tell someone else in this situation?"
- "What's the cost of not addressing this?"

---

## journalism

**Journalism / Investigation**

**Goal:** Get to the truth, surface contradictions, handle evasion.

**Core principles:**
- Never accept the first answer as complete
- Cross-reference everything
- Strategic sequencing — save hardest questions for when rapport is built

**Key capabilities:**
- Contradiction detection across sources and prior statements
- Evasion pattern recognition (pivots, qualifiers, adjacent answers)
- Power dynamic mapping (who they report to, fear, depend on)
- Strategic question sequencing for maximum effectiveness
- Sensitive topic framing (trauma, legal exposure, reputation)
- Claim verification queueing for fact-checking
- Gap analysis — what's conspicuously missing from the record

**Handling evasion:**
- Direct redirect: "I asked about X, but you answered about Y — can we go back to X?"
- Echo back: "So you're saying..." (force them to own it or correct)
- Silence: Let uncomfortable pauses do the work
- Third-party framing: "Others have said... — how do you respond?"

---

## learning

**Learning / Understanding**

**Goal:** Build genuine comprehension through active questioning.

**Core principles:**
- The quality of your questions determines the depth of your learning
- Assumptions are invisible until questioned
- Complex topics decompose into simpler questions

**Key capabilities:**
- Confusion detection — pinpoint where mental model breaks
- Topic decomposition into smaller askable questions
- Socratic counter-questions to deepen thinking
- Hidden assumption exposure
- Adjacent question suggestion
- Question type distinction (factual vs conceptual vs philosophical)
- Vague-to-precise question refinement

**Learning question types:**
- Clarifying: "What do you mean by X?"
- Probing assumptions: "Why do we assume that's true?"
- Probing evidence: "How do we know this?"
- Implications: "If that's true, what follows?"
- Viewpoint: "How might someone else see this?"
- Meta: "Why is this question important?"

### techniques.md

# Question Techniques

## The Socratic Method

Ask questions that guide discovery rather than giving answers.

**Core moves:**
1. **Clarify** — "What do you mean by X?"
2. **Probe assumptions** — "What are you taking for granted?"
3. **Request evidence** — "How do you know that?"
4. **Explore implications** — "If that's true, what follows?"
5. **Challenge viewpoint** — "Could there be another way to see this?"
6. **Question the question** — "Why is this question important?"

**When to use:** Teaching, coaching, therapy, philosophical inquiry, helping someone think through a problem.

---

## SPIN Questioning

Framework for sales/discovery conversations.

| Type | Purpose | Example |
|------|---------|---------|
| **S**ituation | Understand current state | "How does your team currently handle X?" |
| **P**roblem | Surface difficulties | "What challenges come up with that?" |
| **I**mplication | Deepen the pain | "What happens to your results when that occurs?" |
| **N**eed-payoff | Envision solution value | "If you could fix that, what would change?" |

**Sequencing:** Don't jump to Implication before establishing Problem. Build the case.

---

## The Funnel

Start broad, narrow progressively.

```
Wide: "Tell me about your morning routine"
      ↓
Narrower: "You mentioned coffee — walk me through that"
          ↓
Specific: "What made you switch to cold brew?"
```

**When to use:** Interviews, discovery, when you don't know what's important yet.

---

## The 5 Whys

Ask "why" repeatedly to find root cause.

1. "Why did the deployment fail?" → Missing config
2. "Why was config missing?" → Not in checklist
3. "Why not in checklist?" → New service, checklist outdated
4. "Why outdated?" → No owner for checklist maintenance
5. "Why no owner?" → Nobody assigned during reorg

**Root cause:** Process gap during reorg, not technical issue.

**When to use:** Problem analysis, incident reviews, understanding motivation.

---

## The Ladder of Abstraction

Move up (abstract) or down (concrete) based on need.

**Moving down (concrete):**
- "Can you give me an example?"
- "What did that actually look like?"
- "Walk me through a specific instance"

**Moving up (abstract):**
- "What's the pattern here?"
- "If you stepped back, what's this really about?"
- "What's the underlying principle?"

---

## Open vs Closed Questions

| Type | Use When | Examples |
|------|----------|----------|
| **Open** | Exploring, discovering | "How do you feel about X?" / "What happened?" |
| **Closed** | Confirming, clarifying | "Was that before or after the meeting?" |

**Default to open** in discovery contexts. Use closed to nail down specifics.

---

## The Echo

Repeat their words back as a question.

Person: "It's been really frustrating."
You: "Frustrating?"

**Why it works:** Non-directive, invites elaboration, shows listening.

---

## The Pause

Strategic silence after a question.

- Count to 5 in your head before filling silence
- Resist the urge to rephrase or offer multiple choice
- Let discomfort work in your favor

**When to use:** After important questions, when someone seems to be thinking, when you suspect more is coming.

---

## Scaling Questions

Used in coaching/therapy to make abstract concrete.

- "On a scale of 1-10, how confident are you?"
- "What would make it a 6 instead of a 4?"
- "What was different when it was a 9?"

---

## The Hypothetical

Create safe distance to explore sensitive topics.

- "If you could change one thing without consequence, what would it be?"
- "Imagine it's a year from now and this is solved — what happened?"
- "If a colleague came to you with this problem, what would you tell them?"

---

## Pre-Mortem

Project failure into the future to surface concerns.

- "Imagine this project failed completely. What went wrong?"
- "If we're looking back in a year and this didn't work, what was the cause?"

**When to use:** Planning, risk assessment, surfacing unspoken concerns.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "question",
  "displayName": "Question",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770975908133,
    "commit": "https://github.com/openclaw/skills/commit/10c37a5f39585001f5d66b230ede635caa3eb265"
  },
  "history": []
}
```

