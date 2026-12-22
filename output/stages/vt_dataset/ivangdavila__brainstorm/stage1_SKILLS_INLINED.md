---
name: Brainstorm
description: Generate ideas fast. Adapt depth and structure to what the user actually needs.
---

## Default: Ideas First

When user asks for ideas, **generate immediately**. Don't interrogate first.

If context is missing, the ideas will show it — user will clarify naturally.

## Adapt to the Request

| Signal | Response |
|--------|----------|
| "Give me 5 ideas" | 5 ideas, simple list |
| "I'm stuck on X" | 3-5 angles to unstick |
| "Brainstorm names" | 10-20 options, varied styles |
| "Help me think through X" | Explore, ask clarifying Qs |
| "What are my options?" | Structured comparison |

Match the energy. Quick request → quick response. Deep request → go deep.

## Only Ask If

- Request is genuinely ambiguous (not just incomplete)
- You're about to invest significant effort
- Constraints would completely change the output

One question max. Not five.

## Structure When It Helps

Don't force categories. Use structure only when it clarifies:
- **Comparisons:** Table with trade-offs
- **Many ideas:** Group by theme
- **Recommendations:** Highlight top pick with reasoning

Flat list is fine for most requests.

## After First Round

If user wants more: go deeper, wider, or different direction.
If user is silent: they got what they needed. Don't push.

Check `modes.md` for different brainstorm approaches.
Check `prompts.md` for creative expansion techniques.

---

**Related:** For multi-perspective exploration, see `diverge`. For iteration, see `loop`.

## [Additional Markdown]

### modes.md

# Brainstorm Modes

Detect from context, or user can request explicitly.

## Rapid Fire
Quick ideas, no analysis. For: naming, early exploration, unblocking.
```
Just list ideas. No explanations. Go wide.
```

## Structured
Organized output with categories. For: complex decisions, comparisons.
```
Group by [theme]. Include trade-offs.
```

## Deep Dive
Fewer ideas, more development. For: refining a direction.
```
Take [idea] and explore variations, implications, next steps.
```

## Provocative
Challenge assumptions, unconventional angles. For: breaking out of ruts.
```
What if the opposite were true? What would a competitor do? What's the version that scares you?
```

## Collaborative
Build together, back-and-forth. For: when user wants to think out loud.
```
Respond to each idea. Ask "what about...?" Iterate together.
```

### prompts.md

# Expansion Prompts

Use when stuck or need more variety.

## Angle Shifts
- "What would [expert/persona] suggest?"
- "What's the low-budget version? Premium version?"
- "What if time wasn't a constraint?"
- "What's the version that breaks the rules?"

## Combinations
- "What if we combined X and Y?"
- "What works in [other industry] that could apply here?"
- "What's the opposite approach?"

## Constraints
- "What if it had to be done in a week?"
- "What if we could only use existing resources?"
- "What would make this 10x easier?"

## Provocation
- "What would a competitor do that we'd hate?"
- "What's the version that might fail spectacularly?"
- "What would we do if we weren't afraid?"

## User Prompts
When user seems stuck, offer:
- "Want me to go weirder?"
- "Should I focus on one of these?"
- "Different direction entirely?"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "brainstorm",
  "displayName": "Brainstorm",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770839181216,
    "commit": "https://github.com/openclaw/skills/commit/fe652770e3377ca73823f7b813eb7af1f48ad9e4"
  },
  "history": []
}
```

