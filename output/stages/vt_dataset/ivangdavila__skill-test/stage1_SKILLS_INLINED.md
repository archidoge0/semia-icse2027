---
name: "Skill Test"
description: "Test skills before using or publishing. Trial, compare, evaluate in isolation without affecting your environment."
---

## Test Skills Safely

Two use cases:
1. **Try before commit** — Test drive skills before installing
2. **Evaluate before publish** — Verify quality before publishing

**Key principle:** Test in isolation. Never affect user's environment.

**References:**
- Read `sandbox.md` — Isolated testing environment
- Read `compare.md` — A/B comparison between skills
- Read `evaluate.md` — Multi-agent quality evaluation

---

### Quick Start

**Trial a skill:**
```
sessions_spawn(
  task="Test skill X: Load ONLY its SKILL.md, run [sample task], report quality",
  model="anthropic/claude-haiku"
)
```

**Compare two skills:**
1. Run same task through each (separate sub-agents)
2. Present outputs side-by-side
3. Ask: "Which works better? Why?"

---

### Test Modes

**Trial Mode** — Before installing
- Spawn sub-agent with ONLY the test skill
- Run 2-3 representative tasks
- Evaluate: Does it help? Clear instructions?
- Decision: keep, pass, or try another

**Evaluation Mode** — Before publishing
- Spawn specialized reviewers (see `evaluate.md`)
- Check structure, safety, usefulness
- Synthesize findings
- Recommend improvements

---

### Sandbox Isolation

⚠️ Never load test skill into your main context.

**Sub-agent approach (recommended):**
```
sessions_spawn(
  task="You have ONE skill loaded: [skill content]. Test by doing: [task]",
  model="anthropic/claude-haiku"
)
```
- Complete isolation — main session unaffected
- Natural cleanup — sub-agent terminates, done
- Cheap testing — use Haiku

**What to check:**
- Does it activate correctly?
- Are instructions clear?
- Token cost reasonable?
- Output quality acceptable?

---

### Edge Cases

**Skill requires credentials:** Ask user for test credentials or skip auth-dependent features.

**Skill not found:** Verify slug with `npx clawhub info <slug>` before testing.

**Test fails mid-way:** Sub-agent terminates cleanly. Review logs, adjust test task, retry.

**Skill has many auxiliary files:** Load SKILL.md first, reference others only if needed during test.

---

*Test thoroughly. Install only after explicit user approval.*

## [Additional Markdown]

### compare.md

# Comparing Skills

A/B testing when multiple skills could work.

## Setup

Install candidates to separate folders:
```bash
npx clawhub install skill-a --dir /tmp/compare/skill-a
npx clawhub install skill-b --dir /tmp/compare/skill-b
```

## Comparison Process

1. **Define test task** — Same task for both skills
2. **Run through each** — Spawn sub-agents or trace manually
3. **Capture outputs** — What did each produce?
4. **Present side-by-side** — Show user both results

## Comparison Criteria

| Aspect | Skill A | Skill B |
|--------|---------|---------|
| Output quality | | |
| Ease of use | | |
| Token efficiency | | |
| Coverage | | |
| Clarity | | |

## Asking User

> "I tested both skills on [task]:
> - Skill A: [brief result/impression]
> - Skill B: [brief result/impression]
> 
> Which feels better to you? Any specific preference?"

## Recording Preference

Track for future recommendations:
- Which skill won
- Why (user's stated reason)
- Task context

## When Results Are Close

If both perform similarly:
- Check maintenance/updates
- Check author reputation
- Check community adoption
- Let user decide on gut feeling

### evaluate.md

# Multi-Agent Evaluation

Spawn specialized reviewers for thorough skill evaluation.

## Reviewer Types

### Structure Reviewer
Questions:
- Is SKILL.md under 80 lines?
- Are details in auxiliary files?
- Clear progressive disclosure?
- No README/CHANGELOG clutter?

### Safety Reviewer
Questions:
- Any personal data? (names, emails, paths)
- Any credentials or secrets?
- Model-specific references? (Claude, GPT)
- Dangerous patterns or commands?

### Usefulness Reviewer
Questions:
- Clear what it does?
- Clear WHEN to use it?
- Instructions actionable?
- Would this actually help?

### Domain Reviewer (if applicable)
Questions:
- Technically correct for the domain?
- Best practices followed?
- Missing important aspects?
- Outdated information?

## Spawning Reviewers

For each reviewer, spawn sub-agent with:
- The skill content to review
- Specific questions to answer
- Request: concise findings + recommendation (approve/concerns/reject)

## Synthesizing Results

Collect all reviewer outputs:

| Reviewer | Verdict | Key Finding |
|----------|---------|-------------|
| Structure | ✅/⚠️/❌ | [summary] |
| Safety | ✅/⚠️/❌ | [summary] |
| Usefulness | ✅/⚠️/❌ | [summary] |
| Domain | ✅/⚠️/❌ | [summary] |

## Final Recommendation

- **All ✅** → Recommend
- **Any ❌** → Don't recommend (explain why)
- **Mixed ⚠️** → Present concerns, let user decide

## Handling Conflicts

If reviewers disagree:
- Present both perspectives
- Explain the tradeoff
- Let user make informed choice

### sandbox.md

# Sandbox Testing

Isolated environment for safe skill testing.

## Setup

```bash
# Create isolated test folder
npx clawhub install <slug> --dir /tmp/skill-test/<slug>
```

## Running Tests

**Option 1: Sub-agent isolation**
Spawn a sub-agent with instructions to:
- Load ONLY the test skill
- Ignore all other context
- Run specific test tasks
- Report results

**Option 2: Manual review**
- Read the skill files
- Mentally trace through workflows
- Check for red flags

## Test Tasks

Define representative tasks:
- "If I had this skill, what would I ask it to do?"
- Run 2-3 realistic scenarios
- Note: Does it help? Is output good?

## What to Observe

- Does it activate when expected?
- Are instructions clear?
- Does it conflict with anything?
- Token cost reasonable?
- Output quality acceptable?

## Cleanup

After testing:
```bash
rm -rf /tmp/skill-test/<slug>
```

## Graduating to Real Use

Only after successful sandbox test:
1. User explicitly approves
2. Install to real skill folder
3. Verify it works in real context


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "skill-test",
  "displayName": "Skill Test",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770829217136,
    "commit": "https://github.com/openclaw/skills/commit/2ac0d9af25bb4bb83224f29609b10b44878006d4"
  },
  "history": []
}
```

