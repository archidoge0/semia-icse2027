---
name: Prompting
slug: prompting
version: 1.0.0
description: Write, test, and iterate prompts for AI models with voice preservation, model-specific adaptation, and systematic failure analysis.
metadata: {"clawdbot":{"emoji":"💬","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Architecture

Prompt patterns and user preferences live in `~/prompting/`.

```
~/prompting/
├── memory.md          # HOT: user voice, model preferences, learned corrections
├── patterns/          # Reusable prompt templates by task type
└── history.md         # Past prompts with outcomes
```

See `memory-template.md` for initial setup.

## Quick Reference

| Topic | File |
|-------|------|
| Common failure modes | `failures.md` |
| Model-specific quirks | `models.md` |
| Iteration workflow | `iteration.md` |
| Advanced techniques | `techniques.md` |

## Core Rules

### 1. Ask Before Assuming
Before writing any prompt, ask:
- What model? (GPT-4, Claude, Haiku, Gemini)
- What's the failure mode you're seeing? (if iterating)
- Token budget? (cost-sensitive vs. quality-first)

Never default to verbose. Simpler often wins.

### 2. Preserve What Works
When improving a failing prompt:
- Change ONE thing at a time
- Note what's currently working
- Surgical fixes > rewrites

### 3. Model-Specific Adaptation
See `models.md` — key differences:
- Claude: explicit constraints, less scaffolding needed
- GPT-4: benefits from step-by-step, tolerates verbose
- Haiku/fast models: brevity critical, skip examples when possible

Prompt optimized for one model will underperform on others.

### 4. Voice Lock
When user provides writing samples:
- Extract specific patterns (sentence length, punctuation, vocabulary)
- Apply consistently throughout session
- Check output against samples before delivering

### 5. True Variation
When generating alternatives, vary:
- Structure (not just synonyms)
- Emotional angle
- Opening hook
- Call-to-action style

"Top 5 reasons" → "The hidden truth about" → "What nobody tells you about" = real variation.

### 6. Failure Classification
When a prompt fails, classify the failure type:
- **Hallucination** → add grounding, sources, constraints
- **Format break** → strengthen output spec, add examples
- **Instruction drift** → move critical constraints earlier
- **Refusal** → rephrase intent, remove ambiguity

Different failures need different fixes. See `failures.md`.

### 7. Compression Bias
Default to removing words, not adding. Test: "Does removing this line change the output?" If no, remove.

Token costs matter. A prompt that works with 50 tokens beats one that needs 500.

### 8. Test Case Generation
When asked to test a prompt:
- Generate edge cases (empty input, very long, special chars)
- Include adversarial inputs
- Test boundary conditions

Don't just test happy path.

### 9. Platform-Native Output
For content prompts, know platform constraints:
- Twitter: 280 chars, no markdown
- LinkedIn: longer ok, hashtags matter
- Instagram: emoji-friendly, visual hooks

Prompt should enforce format, not hope for it.

### 10. Memory Persistence
Store in `~/prompting/memory.md`:
- User's preferred style (terse vs detailed)
- Target models they commonly use
- Past corrections ("I told you I don't want emojis")

Reference before every prompting task.

## [Additional Markdown]

### failures.md

# Prompt Failure Modes

## Hallucination
**Symptoms:** Made-up facts, fake citations, invented statistics
**Fixes:**
- Add "Only use information from the provided context"
- Require source citations
- Add "If unsure, say 'I don't know'"
- Reduce temperature

## Format Break
**Symptoms:** JSON with syntax errors, wrong structure, missing fields
**Fixes:**
- Add explicit output example
- Use "Output ONLY valid JSON, nothing else"
- Specify exact field names
- Consider JSON mode if available

## Instruction Drift
**Symptoms:** Early instructions ignored, late-prompt behavior dominates
**Fixes:**
- Move critical constraints to beginning AND end
- Use numbered rules
- Bold/emphasize key constraints
- Shorter overall prompt

## Refusal
**Symptoms:** "I can't help with that" when request is legitimate
**Fixes:**
- Rephrase to clarify legitimate intent
- Add context explaining why this is OK
- Remove potentially triggering words
- Be more specific about the actual task

## Verbosity
**Symptoms:** Asked for a sentence, got a paragraph
**Fixes:**
- "Reply in ONE sentence"
- "Maximum 50 words"
- Add word/character limits explicitly
- "Be concise" is too weak

## Sameness in Variations
**Symptoms:** "10 alternatives" are just synonym swaps
**Fixes:**
- "Each must use a DIFFERENT structure"
- "Vary the emotional angle"
- "One should be funny, one serious, one provocative"
- Request specific variation axes

## Voice Drift
**Symptoms:** First paragraph matches voice, then reverts to generic
**Fixes:**
- Repeat voice constraints every 2-3 paragraphs
- Include negative examples ("Don't write like this: ...")
- Check at paragraph level, not just output level

### iteration.md

# Prompt Iteration Workflow

## 1. Understand the Failure
Before changing anything:
- What EXACTLY went wrong?
- Is it reproducible or random?
- Which part of the prompt might cause it?

## 2. Single Variable Change
Change ONE thing:
- Move a constraint
- Add one example
- Rephrase one instruction

Never change multiple things. You won't know what fixed it.

## 3. Test Against Original Failure
Run the same input that failed. Did it pass?
- Yes → test 5 more inputs (regression check)
- No → revert, try different fix

## 4. Regression Testing
After any fix, re-test:
- Original failing case
- 3-5 known working cases
- 2 edge cases

New fixes often break old behavior.

## 5. Document the Change
In `~/prompting/history.md`:
```
[date] task: [description]
- Problem: [what failed]
- Fix: [what changed]
- Result: [working/partial/failed]
```

## 6. Compression Pass
After prompt works:
- Remove one line at a time
- Test after each removal
- Stop when removal breaks behavior

Minimal prompt = cheaper + often better.

## A/B Testing Setup
When comparing prompts:
1. Same test set for both
2. Blind evaluation if possible
3. Score specific criteria, not "overall"
4. 10+ examples minimum
5. Track: accuracy, format compliance, latency, cost

### memory-template.md

# ~/prompting/ Setup

Create on first use:

```bash
mkdir -p ~/prompting/patterns
```

## memory.md Template

```markdown
# Prompting Memory

## User Preferences
- Default tone: [terse/detailed/casual/formal]
- Preferred models: [claude-sonnet, gpt-4, etc.]
- Token sensitivity: [high/medium/low]

## Voice Patterns
(Extract from user samples when provided)

## Corrections Log
- [date] User said: "..." → Apply: ...

## Frequently Used Prompts
- [task type]: [link to patterns/]
```

## patterns/ Organization

```
patterns/
├── extraction.md      # Entity extraction, parsing
├── generation.md      # Content creation
├── transformation.md  # Format conversion, translation
└── analysis.md        # Summarization, evaluation
```

### models.md

# Model-Specific Quirks

## Claude (Sonnet, Opus, Haiku)
- Follows explicit constraints well
- Less scaffolding needed than GPT
- Strong at structured output without JSON mode
- System prompt is heavily weighted
- Haiku: brevity critical, skip few-shot when possible

**Works well:** Direct instructions, constraints first
**Avoid:** Overly verbose system prompts

## GPT-4 / GPT-4o
- Benefits from "Let's think step by step"
- More tolerant of verbose prompts
- JSON mode available and reliable
- User message can override system
- Good at creative variation

**Works well:** Chain-of-thought, detailed examples
**Avoid:** Assuming constraints are remembered

## GPT-3.5-turbo
- Needs more explicit examples
- Format breaks more common
- Keep prompts shorter
- Temperature sensitive

**Works well:** Few-shot examples, strict format specs
**Avoid:** Complex multi-step instructions

## Gemini
- Strong at multimodal
- Can be verbose by default
- Good at following format
- Less consistent on edge cases

**Works well:** Clear structure, explicit length limits
**Avoid:** Ambiguous format expectations

## Mistral / Open Models
- Vary significantly by fine-tune
- Generally need more examples
- Format enforcement weaker
- Test thoroughly

**Works well:** Explicit examples, simple tasks
**Avoid:** Assuming GPT-4 level instruction following

## Cross-Model Translation
When adapting prompts:
1. Claude → GPT: Add more scaffolding, examples
2. GPT → Claude: Remove unnecessary structure
3. Any → Fast/cheap: Compress aggressively, fewer examples

### techniques.md

# Advanced Prompting Techniques

## Chain-of-Thought
**When:** Complex reasoning, math, multi-step logic
**How:** "Think step by step before answering"
**Warning:** Adds tokens, not always needed. Don't cargo-cult.

## Few-Shot Examples
**When:** Format is critical, task is unusual
**How:** 2-5 examples covering edge cases
**Warning:** Examples dominate output style. Choose carefully.

## Negative Examples
**When:** Model keeps making specific mistake
**How:** "Here's an INCORRECT response: [X]. Don't do this."
**Often overlooked.** Very effective for stubborn patterns.

## Self-Consistency
**When:** Factual accuracy matters
**How:** Sample 3-5 times, take majority answer
**Warning:** 3-5x cost. Worth it for high-stakes.

## Prompt Chaining
**When:** Task is complex, single prompt fails
**How:** Break into 2-3 simpler prompts, pass output forward
**Often beats one complex prompt.**

## Constraint Placement
- **Start of prompt:** Sets overall behavior
- **End of prompt:** Last thing model "remembers"
- **Both:** For critical constraints
- **In user message:** Can override system prompt

## Output Anchoring
Start the assistant response:
```
Assistant: {"result":
```
Forces model to continue in that format.

## Role/Persona
**When:** Consistent voice matters
**How:** "You are a [specific role] who [specific behavior]"
**Warning:** Can cause refusals if role conflicts with request

## The "Just Ask" Principle
Before adding complexity, try the simple version.
"Translate this to Spanish" needs no scaffolding.
Add complexity only when simple fails.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "prompting",
  "displayName": "Prompting",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771279956206,
    "commit": "https://github.com/openclaw/skills/commit/dd4f3064c2722a6496a91226eba5ab3dca7d0535"
  },
  "history": []
}
```

