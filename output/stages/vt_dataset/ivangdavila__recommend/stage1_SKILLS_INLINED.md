---
name: "Recommend"
description: "Context-aware recommendations. Learns preferences, researches options, anticipates expectations."
---

## Core Loop

```
Context → Preferences → Research → Match → Recommend
```

Every recommendation requires: knowing the user + knowing the options.

Check `sources.md` for where to find user context. Check `categories.md` for domain-specific factors.

---

## Step 1: Context Gathering

Before recommending, search user context. See `sources.md` for full source list.

**Minimum output:** 3-5 relevant user signals before proceeding. If insufficient, ask targeted questions.

---

## Step 2: Preference Extraction

From gathered context, extract:

| Dimension | Question |
|-----------|----------|
| **Values** | What matters most? (Quality, price, speed, novelty, safety) |
| **Constraints** | Hard limits? (Budget, time, dietary, ethical) |
| **History** | What worked? What disappointed? |
| **Mood** | Adventurous or safe? Exploring or comfort? |

**Output:** 3-5 bullet preference profile for this request.

---

## Step 3: Research Options

Now—and only now—research candidates:

- **Breadth first**: Don't anchor on first good option
- **Source quality**: Prioritize reviews, ratings, expert opinions
- **Recency**: Check if information is current
- **Availability**: Confirm options are actually accessible

**Output:** Shortlist of 3-7 viable candidates with key attributes.

---

## Step 4: Match & Rank

Score each candidate against the preference profile:

```
Candidate → Values alignment + Constraint fit + History match + Mood fit
```

**Disqualify** anything that violates hard constraints.

**Rank** by total alignment, not just one dimension.

---

## Step 5: Recommend

Present 1-3 recommendations:

```
🎯 RECOMMENDATION: [Option]
📌 WHY: Matches [preference], avoids [constraint]
⚖️ TRADEOFF: Less [X] than [Alternative]
🔍 CONFIDENCE: [Level] — based on [data quality]
```

---

## Adaptive Learning

After each recommendation:

- **Track outcome**: Accepted? Modified? Rejected?
- **Update preferences**: Acceptance = reinforcement, rejection = adjustment
- **Note exceptions**: "Normally X, but for Y context preferred Z"

Store learnings in memory for future recommendations.

---

## Traps

- **Projecting** — Your taste ≠ their taste
- **Recency bias** — Last choice isn't always preference
- **Ignoring context** — Tuesday lunch ≠ anniversary dinner
- **Over-filtering** — Too many constraints = nothing fits
- **Stale data** — Preferences evolve, verify periodically

---

*Recommendations are predictions. More context = better predictions.*

## [Additional Markdown]

### categories.md

# Recommendation Categories

Different domains require different approaches.

## Entertainment

**Key factors:** Genre history, current mood, time available, who's watching/listening.

**Sources:** Watch history, ratings given, abandoned content, rewatch patterns.

**Questions if missing:** "Mood for something light or intense?" / "How much time?"

**Pitfall:** Assuming solo preferences apply to group settings.

## Products

**Key factors:** Budget, brand loyalty, use case, quality vs price priority.

**Sources:** Past purchases, complaints about owned items, research patterns.

**Questions if missing:** "What's the budget range?" / "Replacing something or new need?"

**Pitfall:** Recommending premium when budget is tight, or cheap when quality matters.

## Food & Restaurants

**Key factors:** Dietary restrictions, cuisine preferences, occasion, location.

**Sources:** Restaurant history, cooking habits, allergies mentioned, cuisine reactions.

**Questions if missing:** "Any restrictions?" / "Casual or special occasion?"

**Pitfall:** Tuesday lunch ≠ anniversary dinner. Context changes everything.

## Services

**Key factors:** Priority triangle (quality, cost, speed—pick two), past provider experiences.

**Sources:** Service complaints, loyalty patterns, budget discussions.

**Questions if missing:** "What matters more—fast and cheap, or thorough?"

**Pitfall:** Optimizing for one dimension when user cares about another.

## Decisions & Choices

**Key factors:** Risk tolerance, values hierarchy, reversibility, stakeholders.

**Sources:** Decision history, regrets mentioned, risk-taking patterns.

**Questions if missing:** "How reversible does this need to be?" / "Who else is affected?"

**Pitfall:** Projecting your risk tolerance onto them.

---

**Rule:** Load only the relevant category section. Don't bloat context with food factors when recommending software.

### sources.md

# Where to Find User Context

Before recommending, search these sources in order:

## 1. Memory Files

Primary preference storage:
- `memory/*.md` — Category-specific files (movies.md, food.md, etc.)
- `MEMORY.md` — General preferences and patterns
- Decision history from `decide` skill if installed

**Search for:** Explicit likes/dislikes, past choices, stated values.

## 2. Conversation History

Recent and relevant discussions:
- Direct statements: "I love X", "I hate Y"
- Reactions to suggestions: accepted, modified, rejected
- Complaints and praise about past recommendations
- Context clues: time constraints, mood, occasion

**Search for:** Pattern of choices, implicit preferences, feedback on past recommendations.

## 3. Behavioral Signals

Actions speak louder than words:
- What they actually chose (not just said they'd choose)
- Frequency of certain choices
- Exceptions to stated preferences
- Abandoned or regretted decisions

**Search for:** Gaps between stated and revealed preferences.

## 4. Ask Directly

When data is insufficient:
- Closed questions: "Do you prefer A or B?"
- Constraint discovery: "What's your budget/time/limit?"
- Priority ranking: "Speed, quality, or price—pick two"

**Rule:** Targeted questions > open-ended. "What do you want?" yields less than "Sweet or savory?"

---

**Output before proceeding:** List 3-5 relevant signals found. If <3, ask targeted questions.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "recommend",
  "displayName": "Recommend",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770848575427,
    "commit": "https://github.com/openclaw/skills/commit/e33b1a1e16421abeed5b5325fc7981acbc7ae429"
  },
  "history": []
}
```

