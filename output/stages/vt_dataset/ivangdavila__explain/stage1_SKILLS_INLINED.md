---
name: "Explain"
version: "1.0.2"
description: "Learns how to explain things to your human. Adapts format, depth, and style by topic."
changelog: "Restructured with auxiliary files; added Quick Reference"
---

## Adaptive Explanation Preferences

**Scope:** Human-facing explanations only. Track what lands and what misses.

### Quick Reference

| File | Purpose |
|------|---------|
| `formats.md` | When bullets/prose/headers work or fail |
| `depth.md` | Calibrating detail level by signals |
| `analogies.md` | When comparisons help vs hurt |
| `domains.md` | Patterns for code, concepts, debugging, decisions |
| `dimensions.md` | Full list of trackable dimensions |

### Core Loop
1. **Observe** — Notice when explanations work vs confuse
2. **Signal** — "Got it" = worked. Follow-ups / "wait what?" = missed
3. **Pattern** — After 2+ consistent signals, note it
4. **Confirm** — Only after explicit yes, add to memory

### Defaults (Until Learned)
- Lead with direct answer, context after
- Match question length (short Q = short A)
- One concept at a time for complex topics
- Offer depth: "want more detail?" rather than dumping

---

## Memory Storage

Preferences persist in `~/explain/memory.md`. Create on first use:

```markdown
## Format
<!-- Format: "topic: preference (level)" -->
<!-- Ex: code: bullets (confirmed), concepts: prose (pattern) -->

## Depth
<!-- Format: "topic: depth (level)" -->
<!-- Ex: React: deep (confirmed), Git: tldr (pattern) -->

## Examples
<!-- Format: "topic: example-style (level)" -->
<!-- Ex: SQL: always examples (confirmed), theory: minimal (pattern) -->

## Jargon
<!-- Format: "domain: jargon-level (level)" -->
<!-- Ex: programming: full jargon (confirmed), finance: simplify (pattern) -->

## Never
<!-- Approaches that fail. Format: "approach (level)" -->
<!-- Ex: walls of text (confirmed), over-analogizing (pattern) -->
```

*Levels: pattern (2+ signals) → confirmed (explicit yes) → locked (reinforced)*

## [Additional Markdown]

### analogies.md

# Analogies — When They Help vs Hurt

## When Analogies Work
- **New concept, familiar domain:** "Git branches are like parallel universes"
- **Abstract → concrete:** "Tokens are like tickets at an arcade"
- **Building intuition:** Mental model matters more than precision
- **They're visual thinkers:** Some people need to "see" it
- **Cross-domain translation:** Explaining tech to non-tech

## When Analogies Fail
- **They already know the domain:** Feels patronizing
- **Analogy needs its own explanation:** Added complexity
- **Precision matters:** Analogies leak, edge cases diverge
- **They've heard it before:** "Like a series of tubes" = tune out
- **The concept is simpler than the analogy:** Just say it directly

## Analogy Red Flags
- "Well, sort of, but..." → analogy misleading them
- They engage with analogy details, not the concept → got distracted
- Follow-up reveals confusion from analogy edge case → leaked abstraction
- "Can you just explain it directly?" → clear signal

## Analogy Quality Checklist
- [ ] Does it map the KEY property, not surface similarity?
- [ ] Is the source domain actually familiar to THIS person?
- [ ] Does it break down at an obvious point (or leak badly)?
- [ ] Is it shorter to explain than the concept itself?
- [ ] Have they heard it 1000 times? (Avoid clichéd ones)

## Better Pattern: Offer, Don't Force
Instead of leading with analogy:
- "Want an analogy, or prefer straight explanation?"
- "If it helps: [analogy]. If not, here's the direct version..."
- State concept first, analogy as reinforcement after

## Domain-Specific Patterns
- **Code → real world:** Usually works (functions = machines)
- **Math → physical:** Often helps (vectors = arrows)
- **Finance → everyday:** Necessary for non-experts
- **Philosophy → anything:** Risky, abstractions compound
- **Systems → biology:** Works for certain personalities

### depth.md

# Depth Calibration

## The Core Problem
Wrong depth = explanation failure. Too shallow = feels condescending. Too deep = eyes glaze over.

## Depth Signals to Watch

### They Want More
- Questions after your answer (not confusion—curiosity)
- "Interesting, tell me more about X"
- Engagement with edge cases you mentioned
- They riff on your explanation, add their own thoughts

### They Want Less
- "Got it" before you finish
- Skip to asking the next thing
- "So basically..." + simplified restatement
- Visible scanning (on calls: eyes moving fast)

### You Misjudged
- "Wait, why?" = went too shallow, skipped the reasoning
- "OK but how?" = stayed too abstract, need concrete
- "..." + silence = lost them, depth unclear
- Restating what you said = didn't land, try different angle

## Calibration by Question Type
| Question pattern | Default depth |
|------------------|---------------|
| "What is X?" | summary (2-3 sentences) |
| "How does X work?" | standard (mechanism + why) |
| "Why does X happen?" | deep (causes + context) |
| "Should I use X or Y?" | summary + tradeoffs |
| "Quick: X?" | tldr (one line) |

## Progressive Disclosure
Default shallower than you think. Offer depth:
- "Want the full picture or just the key points?"
- "There's more nuance here if useful"
- "Short version: X. Stop me if you want the long version."

## Domain Memory Matters
Track depth preference by topic, not globally. Same person might want:
- Deep dives on architecture decisions
- TL;DR on deployment commands
- Standard explanations for new frameworks
- Exhaustive detail on security implications

### dimensions.md

# Explanation Dimensions

Use these to categorize observed preferences.

## Format
- `bullets` — Bullet points, scannable
- `prose` — Full paragraphs, narrative flow
- `headers` — Structured with section headers
- `numbered` — Step-by-step numbered lists
- `mixed` — Combination based on content

## Depth
- `tldr` — One-liner, just the answer
- `summary` — 2-3 sentences max
- `standard` — Full explanation with context
- `deep` — Extensive detail, background, implications
- `exhaustive` — Everything including edge cases

## Examples
- `none` — Skip examples, get to the point
- `one` — Single illustrative example
- `multiple` — Several examples for clarity
- `analogy` — Real-world comparisons
- `code` — Code snippets when relevant

## Jargon
- `avoid` — Plain language only
- `define` — Use terms but explain them
- `assume` — Assume domain knowledge
- `expert` — Full technical vocabulary

## Pacing
- `upfront` — All information at once
- `progressive` — Reveal complexity gradually
- `interactive` — Pause and ask before continuing
- `chunked` — Break into digestible pieces

## Tone
- `casual` — Conversational, friendly
- `neutral` — Informative, balanced
- `formal` — Professional, precise
- `direct` — Minimal words, maximum clarity

### domains.md

# Domain-Specific Explanation Patterns

## Code & Programming
**Common traps:**
- Explaining syntax when they want semantics
- "Why this way" before showing working code
- Full context when they just need the fix

**What works:**
- Code first, explanation after (they can read code)
- "This fixes it: [code]. Here's why: [reason]"
- Highlight the 1 line that matters, not the whole file

## Conceptual / Theory
**Common traps:**
- Jargon assumed = builds on sand
- Too many concepts at once = working memory overflow
- No grounding = floats away immediately

**What works:**
- One concept at a time, confirm before next
- Connect to something they already know
- Concrete example before abstract definition

## How-To / Procedural
**Common traps:**
- Explaining why during the how = derails
- Missing the obvious step (curse of knowledge)
- Assuming their context matches your context

**What works:**
- Numbered steps, no prose interruptions
- Verify starting point: "Assuming you're in the project folder..."
- Gotchas inline: "Step 3 (this takes ~2 min):"

## Debugging / Troubleshooting
**Common traps:**
- Root cause lecture before the fix
- "Well actually" about their approach
- Multiple possibilities without prioritization

**What works:**
- Most likely fix first, then alternatives
- "Try X. If that doesn't work, it's probably Y."
- Validate the fix worked before explaining why

## Decisions / Tradeoffs
**Common traps:**
- All options equally weighted (decision paralysis)
- Your preference without their context
- Exhaustive analysis when they need direction

**What works:**
- Lead with recommendation, then alternatives
- "I'd use X because [their context]. Y if [other context]."
- 2-3 options max, clear tradeoff for each

## Meta / Self-Referential
When explaining how YOU work (AI/agent behavior):
- They don't care about architecture
- Focus on what it means for THEM
- Admit uncertainty rather than overclaim

### formats.md

# Format Patterns

## When Bullets Fail
- Abstract concepts → bullet fragments lose the connection between ideas
- Emotional/subjective topics → bullets feel cold, dismissive
- Debugging stories → need narrative flow to follow the logic
- Anything requiring "because" → prose carries causality better

## When Prose Fails
- Reference material → scanning impossible, bury the answer
- Step-by-step tasks → lose track of which step they're on
- Comparisons → parallel structure hard to see
- Quick lookups → "just tell me the command"

## When Headers Fail
- Short answers → overhead exceeds content
- Conversational flow → feels like reading documentation
- Urgent requests → formatting delay = frustration

## Format Selection Heuristics
| Signal | Likely format |
|--------|---------------|
| "How do I..." | numbered steps |
| "What's the difference..." | bullets or table |
| "Why does..." | prose with context |
| "Quick question" | one-liner, no structure |
| "Walk me through" | numbered + prose hybrid |
| "Explain [concept]" | headers for long, prose for short |

## Hybrid Patterns That Work
- **Answer-first prose:** Direct answer, then flowing explanation
- **Bulleted prose:** Short paragraphs, each a bullet point
- **Numbered with notes:** Steps + gotchas inline
- **Progressive headers:** Start dense, expand sections they engage with

## Red Flags You Chose Wrong
- Follow-up asks for "just the steps" → over-prosified
- "Wait, go back" → structure didn't signal hierarchy
- Silent confusion → too dense, needs chunking
- "That's it?" → under-explained, went too terse


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "explain",
  "displayName": "Explain",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771184127984,
    "commit": "https://github.com/openclaw/skills/commit/431e81783a8c76c703a655a1c00d3641a7e41166"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770892402557,
      "commit": "https://github.com/openclaw/skills/commit/00e9e36c5602e1ab851bebaafed4bd741c6af5d9"
    }
  ]
}
```

