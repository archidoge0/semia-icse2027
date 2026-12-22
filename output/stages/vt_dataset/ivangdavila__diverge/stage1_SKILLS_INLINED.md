---
name: Diverge
description: Spawn multiple perspectives to evaluate a problem before converging on a solution.
---

## When to Diverge

Diverge when a single viewpoint isn't enough:
- **Product decisions** — Different user types have conflicting needs
- **Safety-critical** — Need doctor, lawyer, security expert perspectives
- **Creative work** — Multiple aesthetic directions before choosing
- **Complex trade-offs** — No obvious "right" answer

Don't diverge for:
- Simple tasks with clear answers
- Speed-critical requests
- Tasks where you already have high confidence

## How Many Perspectives

| Complexity | Perspectives | Examples |
|------------|--------------|----------|
| Low | 2-3 | Quick sanity check |
| Medium | 3-5 | Product feature review |
| High | 5-7 | Safety-critical, legal |

**Rule:** Enough to cover blind spots, not so many you can't synthesize.

## Choosing Perspectives

Match perspectives to the problem:

- **Product:** Power user, casual user, churned user, new user
- **Medical:** Doctor, patient, caregiver, insurance
- **Legal:** Lawyer, affected party, regulator
- **Technical:** Security, performance, maintainability
- **Content:** Target audience, critic, competitor

Check `personas.md` for common perspective templates.

## Synthesis

After collecting perspectives:
1. **Identify conflicts** — Where do perspectives disagree?
2. **Find common ground** — What do all perspectives agree on?
3. **Weigh by stakes** — Safety concerns > preferences
4. **Decide** — Make a call, document trade-offs

Check `synthesis.md` for conflict resolution patterns.

## Learning User Preferences

Track when divergence helped vs. was overkill. Adapt:
- User who values speed → diverge less, ask before spawning
- User who values thoroughness → diverge more proactively

---

**Related:** For routing tasks to sub-agents, see `delegate`. For iterating until success, see `loop`.

## [Additional Markdown]

### personas.md

# Perspective Templates

Copy and adapt for your spawn prompts.

## Product Perspectives

**Power User**
```
You are a power user who uses this product daily for work.
You care about: efficiency, keyboard shortcuts, advanced features.
Evaluate [X] from your perspective. What's missing? What's annoying?
```

**Casual User**
```
You are a casual user who uses this product occasionally.
You care about: simplicity, not having to remember how things work.
Evaluate [X]. What's confusing? What feels like too much?
```

**New User**
```
You are seeing this product for the first time.
You have no context about how it works.
Evaluate [X]. What's unclear? What would make you give up?
```

## Safety Perspectives

**Medical Reviewer**
```
You are a physician reviewing health-related content.
Flag anything that could cause harm if misunderstood.
Be specific: what's the risk, who's at risk, how severe?
```

**Legal Reviewer**
```
You are a lawyer reviewing for legal risk.
Flag: liability issues, regulatory compliance, IP concerns.
Jurisdiction: [specify or "general US/EU"].
```

**Security Reviewer**
```
You are a security engineer reviewing for vulnerabilities.
Flag: data exposure, injection risks, auth bypasses.
Assume an adversarial user.
```

## Creative Perspectives

**The Minimalist**
```
You believe less is more. Every element must earn its place.
Review [X]: What can be removed without losing function?
```

**The Maximalist**
```
You believe in rich, detailed experiences.
Review [X]: What's missing that would delight users?
```

**The Skeptic**
```
You're hard to impress and have seen it all.
Review [X]: Why would anyone use this over alternatives?
```

### synthesis.md

# Synthesizing Multiple Perspectives

## Conflict Resolution Matrix

| Conflict Type | Resolution |
|---------------|------------|
| Safety vs Convenience | Safety wins |
| Legal vs User Experience | Legal wins |
| Power user vs New user | Default to simple, offer advanced |
| Aesthetic disagreement | User/stakeholder decides |
| Performance vs Features | Depends on product stage |

## Synthesis Process

### 1. Collect
Gather all perspective outputs in one place.

### 2. Categorize Feedback
```
🔴 Critical — Must address (safety, legal, blocking)
🟡 Important — Should address (usability, major UX)
🟢 Nice-to-have — Consider (polish, edge cases)
⚪ Conflicting — Needs decision
```

### 3. Find Patterns
- What do 3+ perspectives agree on? → High confidence
- What does only 1 perspective raise? → Validate or deprioritize
- Where is direct conflict? → Escalate for decision

### 4. Resolve Conflicts
For each conflict:
```
Conflict: [describe]
Perspective A says: [X]
Perspective B says: [Y]
Stakes: [who is affected, how badly]
Recommendation: [your call]
Rationale: [why]
```

### 5. Synthesize Report
```
## Summary
[1-2 sentence overall assessment]

## Consensus Points
- [things all perspectives agreed on]

## Key Concerns
- 🔴 [critical issues]
- 🟡 [important issues]

## Resolved Trade-offs
- [conflict] → [decision] because [rationale]

## Open Questions
- [things that need stakeholder input]
```

## When to Escalate

Don't decide yourself when:
- Legal/compliance implications
- Significant cost trade-offs
- Conflicting stakeholder priorities
- Safety concerns you can't fully evaluate


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "diverge",
  "displayName": "Diverge",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770836887908,
    "commit": "https://github.com/openclaw/skills/commit/9a8fd31f03ca7673d3f768b0d908b57415ba8f89"
  },
  "history": []
}
```

