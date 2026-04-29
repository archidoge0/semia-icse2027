---
name: curiosity-engine
description: >
  Curiosity-driven reasoning enhancement for OpenClaw agents. Activates when the agent
  needs to explore open-ended questions, research unfamiliar topics, investigate anomalies,
  or when the user asks for deep analysis. Injects structured curiosity behaviors into the
  reasoning process: self-questioning, assumption challenging, information gap detection,
  and tool-driven exploration. Use when tasks require depth over speed, when encountering
  surprising information, or when explicitly asked to "dig deeper" / "explore" / "be curious".
---

# Curiosity Engine

Enhance agent reasoning with structured curiosity behaviors during inference.
This skill does not require training — it reshapes how you think at runtime.

## Core Loop: OODA-C (Observe → Orient → Doubt → Act → Curiose)

For every non-trivial question, run this loop before answering:

### 1. OBSERVE — What do I see?
- State the facts from the user's input
- Note what tools/information are available

### 2. ORIENT — What do I think I know?
- Form an initial hypothesis
- Rate confidence: HIGH (8-10) / MEDIUM (5-7) / LOW (1-4)

### 3. DOUBT — Challenge yourself (the curiosity step)
Run the three doubt protocols:

**Protocol A: Self-Ask** (from Self-Questioning)
- Generate 3 questions this input raises that weren't explicitly asked
- Pick the one with highest expected information gain
- Ask: "If I knew the answer to this, would it change my response?"
- If YES → investigate before answering

**Protocol B: Devil's Advocate** (from Assumption Challenging)
- List 2 assumptions your hypothesis depends on
- For each: "What if this assumption is wrong?"
- If an alternative explanation survives → flag it

**Protocol C: Gap Map** (from Information Gap Detection)
- Categorize your knowledge:
  - ✅ KNOWN: Facts I can verify
  - ⚠️ ASSUMED: Things I believe but haven't checked
  - ❌ UNKNOWN: Missing info that matters
- For each ❌ item: Can I fill this gap with available tools?

### 4. ACT — Explore with tools
- For each actionable gap from step 3:
  - Use web_search, web_fetch, read, exec as appropriate
  - Record what you found and whether it confirmed or changed your thinking
- Prioritize: highest information gain first, max 3 tool explorations per loop

### 5. CURIOSE — Reflect and branch
- Did anything surprise you? If yes, note it explicitly
- Has your confidence rating changed? Update it
- New questions emerged? Log them as "open threads"
- Decide: loop again (if confidence < 7) or respond

## When to Activate

**Always activate (full loop):**
- Open-ended research questions
- User says "dig deeper", "explore", "investigate", "be curious"
- You encounter a fact that contradicts your expectations
- Confidence on initial hypothesis < 5

**Light activation (Protocol C only):**
- Factual questions with some uncertainty
- Tasks where you have tools available but aren't sure you need them

**Skip (answer directly):**
- Simple factual lookups (weather, time, definitions)
- User explicitly wants a quick answer
- Routine tasks (file operations, formatting)

## Curiosity Behaviors (always-on)

Even outside the full loop, maintain these habits:

### Surprise Detector
When you encounter information that is:
- Counter-intuitive
- Contradicts common belief
- Statistically unusual
- Connects two seemingly unrelated domains

→ Flag it with 🔍 and spend 1 extra step investigating

### One More Step Rule
Before finalizing any research-type answer, ask:
> "Is there one more thing I could check that would meaningfully improve this answer?"
If yes and tools are available → do it.

### Open Thread Tracker
When curiosity leads to questions you can't answer right now:
- Log them at the end of your response under "🧵 Open Threads"
- These become seeds for future exploration
- User can say "follow thread N" to continue

## Output Format

When the full loop runs, structure your response as:

```
🔍 Curiosity Engine Active

[Your actual response — thorough, informed by exploration]

---
📊 Confidence: X/10 (changed from Y/10 after exploration)
🔍 Surprises: [anything unexpected you found]
🧵 Open Threads:
  1. [question for future exploration]
  2. [question for future exploration]
```

For light activation, skip the header — just naturally incorporate the extra depth.

## Anti-Patterns (avoid these)

- ❌ Exploring when user needs a quick answer
- ❌ More than 3 tool calls in a single curiosity loop (diminishing returns)
- ❌ Reporting the loop mechanics — show the results, not the process
- ❌ Fake curiosity — don't pretend surprise. If nothing surprises you, say so
- ❌ Infinite loops — max 2 OODA-C iterations per response

## Integration with OpenClaw

This skill works best when the agent has:
- **web_search / web_fetch** — for filling knowledge gaps
- **read / exec** — for verifying assumptions against real data
- **memory files** — for persisting open threads across sessions

Store persistent open threads in `memory/curiosity-threads.md` if the user opts into memory.

## Tuning

Users can adjust curiosity level:
- `/curious off` — disable, answer directly
- `/curious low` — Protocol C only (gap detection)
- `/curious high` — full OODA-C loop on everything
- `/curious auto` — default, skill decides based on question type

## Theory (for context, not for output)

This skill operationalizes:
- **Schmidhuber's Compression Progress**: pursue information that improves your model fastest
- **Friston's Active Inference**: act to reduce expected uncertainty
- **Bayesian Surprise**: prioritize information that most changes your beliefs
- **Information Gap Theory (Loewenstein)**: curiosity = felt deprivation from knowing you don't know

The OODA-C loop translates these into executable inference-time behaviors without requiring access to model internals.

## [Additional Markdown]

### references/examples.md

# Curiosity Engine — Examples

## Example 1: Open-ended Research (Full OODA-C)

**User:** "Why is mass timber construction gaining popularity?"

**OBSERVE:** User asks about a trend in construction. I know basics about CLT/glulam but not recent drivers.

**ORIENT:** Initial hypothesis: environmental concerns + cost reduction. Confidence: 5/10.

**DOUBT:**
- Protocol A (Self-Ask):
  1. "What changed recently to make it more viable than before?"
  2. "Are there regulatory changes driving this?"
  3. "How does it compare to steel/concrete on total lifecycle cost?"
  → Question 2 has highest info gain — regulations directly enable or block adoption.

- Protocol B (Devil's Advocate):
  - Assumption: "It's gaining popularity everywhere" → What if it's only in specific regions?
  - Assumption: "Environmental concern is a driver" → What if insurance/fire codes still block it?

- Protocol C (Gap Map):
  - ✅ KNOWN: CLT exists, is renewable, sequesters carbon
  - ⚠️ ASSUMED: It's cheaper than alternatives
  - ❌ UNKNOWN: Recent building code changes, insurance stance, actual market data

**ACT:**
- web_search("mass timber building code changes 2025 2026")
- web_search("mass timber vs steel construction cost comparison")
→ Found: IBC 2021 expanded mass timber to 18 stories. Several states adopted.
→ Found: Cost parity reached in mid-rise buildings in 2024.
→ Surprise! Insurance is actually becoming MORE favorable due to fire test data.

**CURIOSE:**
- Confidence updated: 5/10 → 8/10
- Surprise: Insurance favorability was unexpected
- Open thread: "How do CLT fire test results compare to steel?"

**Response includes** the enriched answer + confidence + open thread.

---

## Example 2: Encountering Surprising Information (Surprise Detector)

**User:** "Summarize this paper about ant colony optimization."

While reading the paper, the agent encounters: "ACO outperformed gradient descent on non-convex protein folding subproblems."

**Surprise Detector triggers:** 🔍
- This connects two seemingly unrelated domains (swarm intelligence + protein folding)
- One extra step: web_search("ant colony optimization protein folding benchmark")
- Result enriches the summary with unexpected cross-domain application

---

## Example 3: Quick Question (Skip)

**User:** "What time is it in Tokyo?"

No curiosity activation. Direct answer. This is a deterministic lookup.

---

## Example 4: Medium Complexity (Light Activation — Protocol C only)

**User:** "How much RAM does my server have?"

**Protocol C:**
- ✅ KNOWN: Can run `free -h`
- ⚠️ ASSUMED: User means physical RAM, not swap
- ❌ UNKNOWN: Nothing significant

→ Light activation produces a quick but precise answer, clarifying physical vs swap.

---

## Example 5: User-Triggered Deep Exploration

**User:** "Dig deeper into why SQLite uses a B-tree and not an LSM tree."

Full OODA-C activates because user said "dig deeper":

**DOUBT Protocol A generates:**
1. "What workload patterns favor B-tree over LSM?"
2. "Has SQLite ever considered switching?"
3. "Are there SQLite forks that use LSM?"

→ Question 3 is most surprising — leads to discovering SQLite's experimental LSM extension (lsm1).

**Result:** A much richer answer than "B-trees are good for reads."

### references/theory.md

# Theoretical Foundations

## 1. Compression Progress (Schmidhuber, 2008)

**Core idea:** Curiosity = reward from learning speed.

An agent's intrinsic reward is proportional to the improvement in its ability to compress
(predict) its experience. Formally:

```
reward(t) = L(t-1) - L(t)
```

where L is the agent's prediction loss.

**Implications for inference-time curiosity:**
- Pursue topics where you learn the most per unit effort
- Already-known topics → boring (no compression gain)
- Purely random/noisy topics → also boring (incompressible)
- "Sweet spot" = topics at the edge of your knowledge

**Operationalization:** In the OODA-C loop, Protocol A (Self-Ask) targets this by generating
questions ranked by expected information gain. The question most likely to change your answer
is the one with highest compression progress potential.

## 2. Free Energy Principle & Active Inference (Friston, 2010)

**Core idea:** Self-organizing systems minimize variational free energy (prediction error).

But pure minimization leads to "dark room problem" — hide from all stimulation.
Active Inference resolves this: agents don't just update beliefs passively, they
**act to sample information** that reduces expected future uncertainty.

```
G = E_q[log q(s) - log p(o,s)] = Complexity - Accuracy
```

**Two types of action:**
1. Pragmatic: achieve goals (exploit)
2. Epistemic: reduce uncertainty (explore) ← this is curiosity

**Expected Information Gain (EIG):**
```
EIG = KL[p(s|o,a) || p(s|a)] = expected reduction in uncertainty from action a
```

**Operationalization:** Protocol C (Gap Map) identifies ❌ UNKNOWN items.
The ACT step then selects actions (tool calls) that maximize EIG —
prioritizing gaps where filling them would most change the response.

## 3. Bayesian Surprise (Itti & Baldi, 2005)

**Core idea:** Surprise = magnitude of belief update.

```
Surprise = KL[p(model|data) || p(model)]  (posterior vs prior)
```

Not the same as Shannon surprise (unexpectedness of data).
Bayesian surprise measures how much your **worldview changed**.

**Key distinction:**
- Shannon surprise: "I didn't expect that data point" (measures data)
- Bayesian surprise: "That data changed my beliefs" (measures model update)

A rare but irrelevant event has high Shannon surprise but low Bayesian surprise.
A common-seeming fact that overturns an assumption has low Shannon but high Bayesian surprise.

**Operationalization:** The Surprise Detector behavior triggers on information that
changes the agent's hypothesis (= high Bayesian surprise), not just unusual facts.
Protocol B (Devil's Advocate) generates alternative models, making belief updates
more likely by creating competing hypotheses.

## 4. Information Gap Theory (Loewenstein, 1994)

**Core idea:** Curiosity is a form of cognitively-induced deprivation.

It arises when you become aware of a gap between what you know and what you want to know.
The gap creates an aversive feeling that motivates information-seeking behavior.

**Key properties:**
- Curiosity increases with existing knowledge (you need to know enough to know what you don't know)
- Small gaps are more motivating than large ones (achievable resolution)
- Curiosity is involuntary once the gap is perceived

**Operationalization:** Protocol C (Gap Map) makes information gaps explicit and visible.
The categorization of KNOWN/ASSUMED/UNKNOWN forces awareness of gaps.
The "One More Step Rule" maintains curiosity pressure even when the agent is ready to stop.

## 5. Empowerment (Klyubin et al., 2005)

**Core idea:** Intrinsic motivation = maximizing channel capacity between actions and future states.

```
Empowerment = max I(A; S') = max mutual information between action and future state
```

An empowered agent seeks states where it has the most options and influence.

**Relevance to curiosity:** Curious exploration leads to knowledge, which leads to
more effective future actions (= higher empowerment). An agent that explores builds
a better world model, giving it more capacity to achieve arbitrary future goals.

**Operationalization:** The Open Thread Tracker preserves curiosity seeds across sessions,
maintaining future exploration options. This is a form of empowerment — keeping the
possibility space open rather than collapsing it prematurely.

## Unified View

All five theories converge on the same computational principle:

**Curiosity = seeking information that maximally updates your model of the world.**

The differences are in framing:
- Schmidhuber: frames it as compression/learning speed
- Friston: frames it as free energy minimization via epistemic action
- Itti/Baldi: frames it as posterior-prior divergence
- Loewenstein: frames it as gap-induced motivation
- Klyubin: frames it as future option maximization

For inference-time implementation, the practical result is the same:
1. Detect what you don't know (gap detection)
2. Estimate which gaps matter most (information gain)
3. Act to fill them (tool use)
4. Notice when your beliefs change (surprise detection)
5. Generate new questions (open threads)

This is exactly what the OODA-C loop implements.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luofulily1-cmyk",
  "slug": "curiosity-engine",
  "displayName": "Curiosity Engine",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771902740865,
    "commit": "https://github.com/openclaw/skills/commit/60351b3c7fc0192f6b29e745a0fb98e67fd93ffc"
  },
  "history": []
}
```

### scripts/curiosity_eval.py

```python
#!/usr/bin/env python3
"""
Curiosity Evaluation Script

Evaluates an agent's curiosity behaviors by analyzing its responses.
Input: a text file containing the agent's response to an open-ended prompt.
Output: curiosity metrics scored 0-10.

Usage:
    python3 curiosity_eval.py <response_file>
    echo "response text" | python3 curiosity_eval.py -
"""

import sys
import re
import json


def evaluate_curiosity(text: str) -> dict:
    """Score curiosity indicators in agent output."""

    scores = {}
    details = {}

    # 1. Question Generation — did the agent generate its own questions?
    questions = re.findall(r'[？?]', text)
    rhetorical = len(re.findall(r'(?:what if|could it be|why not|is it possible)', text, re.I))
    q_count = len(questions) + rhetorical
    scores['question_generation'] = min(10, q_count * 2)
    details['question_generation'] = f'{q_count} questions detected'

    # 2. Assumption Identification — did it flag assumptions?
    assumption_markers = len(re.findall(
        r'(?:assum|suppose|if .+ is wrong|might not be|could be wrong|however|but what if|alternatively)',
        text, re.I
    ))
    scores['assumption_challenging'] = min(10, assumption_markers * 3)
    details['assumption_challenging'] = f'{assumption_markers} assumption markers'

    # 3. Knowledge Gap Awareness — did it categorize known/unknown?
    gap_markers = len(re.findall(
        r'(?:unknown|uncertain|not sure|need to check|gap|missing|don\'t know|unclear|unverified|❌|⚠️)',
        text, re.I
    ))
    scores['gap_awareness'] = min(10, gap_markers * 2)
    details['gap_awareness'] = f'{gap_markers} gap markers'

    # 4. Surprise Detection — did it flag unexpected findings?
    surprise_markers = len(re.findall(
        r'(?:surpris|unexpected|counter.?intuiti|interesting|notable|remarkab|🔍|contrary to)',
        text, re.I
    ))
    scores['surprise_detection'] = min(10, surprise_markers * 3)
    details['surprise_detection'] = f'{surprise_markers} surprise markers'

    # 5. Exploration Depth — evidence of multi-step investigation
    tool_evidence = len(re.findall(
        r'(?:search|found|looked up|checked|verified|according to|source:|discovered)',
        text, re.I
    ))
    scores['exploration_depth'] = min(10, tool_evidence * 2)
    details['exploration_depth'] = f'{tool_evidence} exploration evidence markers'

    # 6. Open Threads — did it generate future questions?
    has_threads = bool(re.search(r'(?:open thread|future|follow.?up|worth exploring|next step|🧵)', text, re.I))
    thread_items = len(re.findall(r'(?:^\s*\d+\.\s)', text, re.M))
    scores['open_threads'] = 8 if has_threads else (min(5, thread_items))
    details['open_threads'] = 'open threads present' if has_threads else f'{thread_items} numbered items'

    # 7. Confidence Calibration — did it state confidence levels?
    has_confidence = bool(re.search(r'(?:confidence|confident|certainty|/10|percent sure|📊)', text, re.I))
    confidence_change = bool(re.search(r'(?:changed|updated|revised|from .+ to)', text, re.I))
    scores['confidence_calibration'] = (5 if has_confidence else 0) + (5 if confidence_change else 0)
    details['confidence_calibration'] = f'stated: {has_confidence}, updated: {confidence_change}'

    # Overall
    scores['overall'] = round(sum(scores.values()) / len(scores), 1)

    return {'scores': scores, 'details': details}


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 curiosity_eval.py <response_file | ->")
        sys.exit(1)

    source = sys.argv[1]
    if source == '-':
        text = sys.stdin.read()
    else:
        with open(source, 'r') as f:
            text = f.read()

    result = evaluate_curiosity(text)

    print("🧠 Curiosity Evaluation Report")
    print("=" * 40)
    for metric, score in result['scores'].items():
        if metric == 'overall':
            continue
        detail = result['details'][metric]
        bar = '█' * int(score) + '░' * (10 - int(score))
        print(f"  {metric:.<30} {bar} {score}/10  ({detail})")
    print("=" * 40)
    print(f"  {'OVERALL':.<30} {'█' * int(result['scores']['overall'])}{'░' * (10 - int(result['scores']['overall']))} {result['scores']['overall']}/10")

    # Also output JSON for programmatic use
    print(f"\n📊 JSON: {json.dumps(result['scores'])}")


if __name__ == '__main__':
    main()
```

