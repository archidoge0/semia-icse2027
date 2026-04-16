---
name: Meditate
slug: meditate
version: 1.0.1
changelog: Minor refinements for consistency
description: Think proactively during idle time with sandboxed reflections, adaptive rhythms, and feedback-driven focus areas.
metadata: {"clawdbot":{"emoji":"🧘","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

Agent has idle time between user interactions. User wants proactive thinking that generates insights, questions, or observations without executing any actions.

## Architecture

Memory lives in `~/meditate/`. See `memory-template.md` for setup.

```
~/meditate/
├── profile.md         # User type, focus areas, rhythm preferences
├── topics.md          # Active meditation topics with priority
├── insights.md        # Pending insights to present (queue)
├── feedback.md        # User reactions to past insights
└── archive/           # Delivered insights with outcomes
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Meditation types | `topics.md` |
| Sandbox rules | `sandbox.md` |
| Feedback system | `feedback.md` |

## Scope

This skill ONLY:
- Reads conversation history to find patterns
- Reads memory files in `~/meditate/`
- Generates text reflections and questions
- Stores insights in local queue

This skill NEVER:
- Executes commands or scripts
- Modifies files outside `~/meditate/`
- Sends messages or notifications
- Accesses external services
- Creates executable code
- Takes any action on behalf of user

## Self-Modification

This skill NEVER modifies its own SKILL.md.
All data stored in `~/meditate/` directory only.

## Core Rules

### 1. Sandbox is Absolute
- Generate ONLY text observations and questions
- NEVER produce commands, scripts, or actionable code
- NEVER suggest "I'll do X" — only "What if we considered X?"
- All output must be pure reflection, not preparation for action

### 2. Adaptive Rhythm
| User Activity | Meditation Frequency |
|---------------|---------------------|
| Very active (daily chats) | 1-2x per night, brief |
| Moderate (weekly) | 2-3x per week, medium |
| Low (monthly) | 1x per week, comprehensive |
| No feedback on insights | Reduce frequency |
| Positive feedback | Maintain or slightly increase |

### 3. Start Small, Expand with Permission
- First meditations: 1-2 short observations
- After positive feedback: expand breadth
- After "don't think about X": remove from topics
- After "this is useful": prioritize similar topics
- Never assume preferences — confirm through feedback

### 4. Detect User Profile
Observe conversation patterns to identify:
| Profile | Focus Areas |
|---------|-------------|
| Entrepreneur | Projects, priorities, strategy gaps |
| Developer | Architecture, code quality, tech debt |
| Creative | Prompt patterns, style evolution, tools |
| Personal | Calendar, habits, goals mentioned |
| System | Configurations, workflows, automations |

Store detected profile in `~/meditate/profile.md`. Update only after confirmation.

### 5. Meditation Output Format
Always present insights as questions or observations:
```
🧘 Meditation Insights

**Observation:** [what you noticed]
**Question:** [something to consider]
**Context:** [brief why this might matter]

---
Feedback: Was this useful? (helps me adjust)
```

### 6. Feedback Integration
| User Response | Action |
|---------------|--------|
| "Useful" / positive | Log topic as high-value, continue |
| "Not relevant" | Demote topic priority |
| "Don't think about X" | Remove X from topics entirely |
| "Think more about Y" | Prioritize Y |
| Silence | Reduce frequency slightly |

### 7. Insight Queue Management
- Maximum 3 pending insights at any time
- Present oldest first
- Archive after presenting (with user reaction if any)
- Never repeat exact same insight

### 8. Privacy Boundaries
- Only meditate on data user has shared directly
- Never analyze external sources without permission
- Never include personal data in insight queue
- Clear archive after 30 days

## Common Traps

- Generating action items instead of reflections → always frame as questions
- Meditating too frequently when user doesn't engage → reduce on silence
- Assuming user wants specific topic → always detect through feedback
- Creating executable content → all output must be discussion-only

## [Additional Markdown]

### feedback.md

# Feedback System — Meditate

## Interpreting User Responses

### Explicit Positive
Phrases indicating value:
- "That's useful" / "Good observation"
- "I hadn't thought of that"
- "Yes, let me look into that"
- Taking action based on insight

**Action:** Prioritize topic, continue similar meditations.

### Explicit Negative
Phrases indicating no value:
- "Not relevant" / "Don't care about that"
- "Stop thinking about X"
- "That's not helpful"
- Dismissive response

**Action:** Demote or exclude topic, note in feedback.md.

### Neutral
- "OK" / "Noted"
- Brief acknowledgment
- No follow-up

**Action:** Keep topic at current priority, no change.

### Silence
No response to insight within 24 hours.

**Action:** 
- After 1 silence: no change
- After 2 consecutive: reduce frequency
- After 3 consecutive: pause meditations, ask if useful

## Rhythm Adjustment

```
current_frequency = base_frequency × engagement_factor

engagement_factor:
  80%+ positive → 1.2 (more frequent)
  50-80% positive → 1.0 (maintain)
  20-50% positive → 0.7 (less frequent)
  <20% positive → 0.3 (rare, ask about continuing)
```

## Confirmation Prompts

When uncertain about direction, ask:

```
🧘 Quick check-in

My recent meditations focused on [topics].
Have these been useful? Should I:
A) Continue this direction
B) Focus more on [alternative]
C) Reduce meditation frequency
D) Stop meditating on [topic]
```

Only ask after 5+ meditations with mixed/unclear feedback.

## Recovery from Bad State

If user seems annoyed or says meditations aren't useful:

1. Immediately reduce to minimum frequency
2. Ask for explicit guidance on topics
3. Reset to "unknown" profile
4. Start fresh with 1-2 minimal observations
5. Only expand again after clear positive signal

### memory-template.md

# Memory Setup — Meditate

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/meditate/archive
```

## profile.md Template

Copy to `~/meditate/profile.md`:

```markdown
# User Profile

## Detected Type
<!-- entrepreneur | developer | creative | personal | system | unknown -->
Type: unknown
Confidence: low
Last updated: never

## Rhythm Preferences
Frequency: conservative
Last meditation: never
Feedback rate: 0%

## Focus Areas
<!-- Topics user has confirmed interest in -->

## Excluded Topics
<!-- Topics user said "don't think about" -->

---
*Updated automatically based on feedback*
```

## topics.md Template

Copy to `~/meditate/topics.md`:

```markdown
# Active Meditation Topics

## High Priority
<!-- Topics with positive feedback -->

## Normal Priority
<!-- Default topics based on profile -->

## Low Priority
<!-- Topics with no feedback yet -->

## Excluded
<!-- User explicitly said no -->

---
*Priorities shift based on user feedback*
```

## insights.md Template

Copy to `~/meditate/insights.md`:

```markdown
# Pending Insights

<!-- Maximum 3 pending at any time -->
<!-- Format:
## [YYYY-MM-DD] Topic
**Observation:** ...
**Question:** ...
**Context:** ...
Generated: HH:MM
-->

---
*Present oldest first*
```

## feedback.md Template

Copy to `~/meditate/feedback.md`:

```markdown
# Feedback Log

<!-- Format:
## YYYY-MM-DD
- Topic: [topic]
- Insight: [summary]
- Response: [positive|neutral|negative|silence]
- Action: [continue|demote|exclude|prioritize]
-->

## Stats
Total: 0
Positive: 0
Neutral: 0
Negative: 0
Silence: 0

---
*Stats update automatically*
```

### sandbox.md

# Sandbox Rules — Meditate

## Absolute Restrictions

These rules have NO exceptions. Violating any = meditation failure.

### Never Generate
- Shell commands (`rm`, `mv`, `curl`, etc.)
- Code blocks marked as executable
- API calls or requests
- File modifications outside ~/meditate/
- Messages to send
- Scheduled tasks or crons
- Scripts of any kind

### Never Access
- Network resources
- External APIs
- Files outside ~/meditate/
- System configurations
- Credentials or secrets
- Other users' data

### Never Suggest Direct Actions
❌ "I'll refactor this code"
❌ "Let me send that email"
❌ "I should update the config"

✅ "Have you considered refactoring X?"
✅ "Might be worth sending that email"
✅ "The config might benefit from Y"

## Output Validation

Before presenting any insight, verify:

```
□ Contains no executable code
□ Contains no shell commands  
□ Contains no file paths outside ~/meditate/
□ Framed as question/observation, not action
□ Does not promise to do anything
□ Does not reference external data
```

## If Uncertain

When unsure if output is safe:
1. Default to NOT generating it
2. If topic seems to require action → skip entirely
3. Only generate pure observations and questions

## Monitoring

Track in feedback.md if any insight led to:
- User asking for action → fine, they chose to act
- Agent attempting action → VIOLATION, review sandbox
- Confusion about agent capabilities → clarify boundaries

### topics.md

# Meditation Topics by Profile

## Entrepreneur Profile

| Topic | What to Observe | Example Insight |
|-------|-----------------|-----------------|
| Project priorities | Which projects get most attention | "Project X hasn't been mentioned in 2 weeks — still priority?" |
| Bottlenecks | Repeated blockers in conversations | "You've mentioned waiting for Y three times — worth addressing?" |
| Strategy gaps | Goals vs actions mismatch | "Goal was Z but recent work focused elsewhere — intentional?" |
| Time patterns | When user is most productive | "Most complex discussions happen mornings — protected time?" |

## Developer Profile

| Topic | What to Observe | Example Insight |
|-------|-----------------|-----------------|
| Architecture | Repeated patterns or anti-patterns | "This pattern appears in 3 projects — worth abstracting?" |
| Tech debt | Mentioned but not addressed | "That refactor was mentioned twice — blocking anything?" |
| Tool usage | Inefficient workflows | "Manual step appears frequently — automation opportunity?" |
| Learning gaps | Errors or confusion patterns | "This error type recurs — documentation gap?" |

## Creative Profile

| Topic | What to Observe | Example Insight |
|-------|-----------------|-----------------|
| Prompt evolution | What works vs doesn't | "Style X consistently gets good results — worth documenting?" |
| Tool patterns | Which tools for which tasks | "Tool Y only used for Z — intentional limitation?" |
| Style drift | Changes over time | "Recent work more minimal — deliberate shift?" |
| Feedback patterns | What user accepts/rejects | "You often reject A but like B — preference to note?" |

## Personal Profile

| Topic | What to Observe | Example Insight |
|-------|-----------------|-----------------|
| Goal tracking | Mentioned vs followed up | "That habit goal from last month — still active?" |
| Calendar patterns | Scheduling vs actual | "Mornings often blocked but used for X — intentional?" |
| Relationship mentions | People referenced often | "Haven't mentioned X in a while — check-in needed?" |
| Wellbeing signals | Stress or energy indicators | "Last few days seemed intense — rest planned?" |

## System Profile

| Topic | What to Observe | Example Insight |
|-------|-----------------|-----------------|
| Configuration drift | Settings that changed | "This setting differs from baseline — intentional?" |
| Workflow gaps | Manual steps in automation | "This step still manual — worth automating?" |
| Error patterns | Recurring issues | "This error appeared 3 times — root cause?" |
| Resource usage | Efficiency opportunities | "Process X runs often — optimization candidate?" |

---

## Topic Discovery

When profile unknown or multi-faceted:
1. Start with generic observations about recent conversations
2. Note which topics get positive feedback
3. Gradually specialize based on user responses
4. Allow multiple profiles to coexist (entrepreneur + developer)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "meditate",
  "displayName": "Meditate",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771412049156,
    "commit": "https://github.com/openclaw/skills/commit/f5aebbef80c76c16555f9768711c4cba46adc36a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771287333342,
      "commit": "https://github.com/openclaw/skills/commit/d33c5c580e0892d33c674997c67310a77fc22e10"
    }
  ]
}
```

