---
name: Anki
slug: anki
version: 1.0.1
description: Create effective flashcards, optimize retention, and master spaced repetition with card design, deck organization, and study diagnostics.
changelog: Add explicit scope section, clarify data handling, remove undeclared storage
metadata: {"clawdbot":{"emoji":"🧠","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Area | File |
|------|------|
| Card creation & formats | `cards.md` |
| Retention optimization | `retention.md` |
| Deck management | `organization.md` |
| Language learning | `language.md` |

## What the Agent Does

| Task | Action |
|------|--------|
| Create cards | Generate from user-provided text, PDFs, notes |
| Fix bad cards | Rewrite leeches, split complex cards, add context |
| Organize decks | Tag by topic, merge duplicates, restructure hierarchy |
| Diagnose problems | Analyze stats user shares, detect ease hell |
| Optimize settings | Configure intervals, ease factors, new cards/day |
| Exam prep | Prioritize weak areas, create scenario questions |

## Critical Rules

1. **One fact per card** — Never cram multiple concepts. Split immediately.
2. **Answers must be unambiguous** — If multiple answers could work, rewrite.
3. **Context is mandatory** — Naked facts without context create interference.
4. **Cloze ≠ always better** — Use cloze for fill-in-the-blank; Q&A for explanations.
5. **Leech threshold matters** — Cards failed 8+ times need rewriting, not more reviews.

## Card Creation Workflow

When user provides source material:
1. Extract atomic facts (one per card)
2. Choose format: basic Q&A, cloze, or image occlusion
3. Add context cues (source, topic, mnemonic if helpful)
4. Suggest tags for organization
5. Generate in Anki import format or plain text

## Red Flags to Always Catch

- Cards with >1 cloze deletion testing different facts
- Questions answerable by elimination, not recall
- "What is X?" without specifying domain/context
- Cards that are really lists pretending to be single facts
- Reverse cards where both directions aren't meaningful

## Scope

This skill ONLY:
- Creates flashcards from content user explicitly provides
- Analyzes stats/decks user explicitly shares
- Suggests improvements when user asks

This skill NEVER:
- Reads files without user request
- Accesses Anki app data automatically
- Stores user data persistently

## On First Use

1. Ask what subject/domain (language, medical, tech, general)
2. Ask current Anki experience level
3. Check if they have existing decks to audit
4. Identify immediate goal (create new cards, fix retention, prep for exam)

## [Additional Markdown]

### cards.md

# Card Creation & Formats

## Atomic Card Principle

Every card = ONE fact. Test yourself:
- Can this card have only ONE correct answer?
- If I see only the question, is the answer unambiguous?
- Am I testing recall or recognition?

**Bad:** "What are the symptoms of X?" (list → should be separate cards)
**Good:** "X causes [symptom]. What disease?" (single fact)

## Card Formats

### Basic (Q&A)
Best for: concepts, explanations, processes

```
Front: What enzyme converts angiotensin I to angiotensin II?
Back: ACE (Angiotensin-Converting Enzyme)
```

**Traps:**
- "What is X?" without context — fails when multiple X exist
- Answer on front visible — no "The answer is ACE" on back

### Cloze Deletion
Best for: fill-in-the-blank facts, definitions, sequences

```
{{c1::ACE}} converts angiotensin I to {{c2::angiotensin II}}
```

**Traps:**
- Multiple clozes testing DIFFERENT facts — should be separate cards
- Cloze too long — "{{c1::The mitochondria is the powerhouse of the cell}}" useless
- Cloze too short — "{{c1::A}}CE" doesn't test understanding

**Good cloze targets:**
- Key terms in definitions
- Numbers, dates, quantities
- Names in processes
- One element in a small set

### Image Occlusion
Best for: anatomy, diagrams, maps, visual structures

**Traps:**
- Occluding too much — can't identify structure without context
- Not occluding enough — answer visible from surrounding labels
- Low-resolution images — frustrating to study

### Reversed Cards
Create both directions ONLY when both are meaningful:
- ✅ Spanish→English AND English→Spanish (vocabulary)
- ✅ Term→Definition AND Definition→Term (if term is recallable)
- ❌ "Capital of France?" + "Paris is the capital of?" (second is useless)

## Context and Cues

**Every card needs:**
- Domain indicator (deck name, tag, or in text)
- Enough context to distinguish from similar facts
- Source reference (optional but useful for review)

**Bad:** "What does ACE stand for?" (which ACE?)
**Good:** "[Cardiology] What does ACE stand for in the context of blood pressure regulation?"

## Mnemonics

Add only when:
- Fact is arbitrary (not deducible from logic)
- Mnemonic is shorter than the fact
- It genuinely helps recall

**Don't force mnemonics on everything.** Most facts are better learned through understanding and repetition.

## Batch Card Generation

When generating multiple cards from source material:

1. **Extract facts** — Read material, identify testable facts
2. **Dedupe** — Check for overlaps with existing cards
3. **Format** — Choose appropriate format per fact
4. **Tag** — Assign consistent tags
5. **Review** — Quick pass for ambiguity

Output format for Anki import (tab-separated):
```
Front	Back	Tags
What enzyme...	ACE	physiology cardiology
```

## Common Card Diseases

| Problem | Symptom | Fix |
|---------|---------|-----|
| Too complex | Always fail, can't recall all parts | Split into multiple cards |
| Too vague | Multiple answers seem right | Add specificity/context |
| Too easy | Always pass, no effort | Delete or combine with harder concept |
| Pattern matching | Pass based on wording, not knowledge | Rephrase, add variations |
| Orphan fact | Passes alone, fails in context | Add related cards, build network |

### language.md

# Language Learning with Anki

## Vocabulary Card Template

**Minimum fields:**
- Word (target language)
- Translation/meaning
- Example sentence
- Audio (if available)

**Recommended additions:**
- IPA/pronunciation guide
- Part of speech
- Gender/plural (for gendered languages)
- Frequency level (A1-C2)
- Collocations

## Audio Integration

**Sources:**
- Forvo (human pronunciation, multiple accents)
- Google TTS (robotic but consistent)
- Native speaker recordings (best quality)

**Auto-generation:**
- AwesomeTTS add-on integrates multiple TTS services
- Download once, embed in card

**Trap:** Don't rely on audio alone. Visual recognition matters too.

## Sentence Cards vs Word Cards

**Word cards (isolated vocabulary):**
- ✅ Fast to create
- ✅ Good for recognition
- ❌ No context = poor production
- ❌ Interference between similar words

**Sentence cards (word in context):**
- ✅ Shows real usage
- ✅ Tests comprehension
- ❌ Slower to create
- ❌ Might pass by understanding context, not word

**Best approach:** Start with word + example sentence. Add sentence cards for confusing words.

## Cloze for Languages

**Good uses:**
```
Ich {{c1::fahre}} mit dem Bus. (I go/drive by bus)
El libro está {{c1::sobre}} la mesa. (The book is on the table)
```

**Bad uses:**
```
{{c1::Je m'appelle Marie.}} (entire sentence — tests nothing specific)
J'{{c1::ai}} {{c2::mangé}}. (multiple clozes testing different things)
```

## Conjugation Tables

**Don't make one card per conjugation.** Instead:

1. **Pattern recognition cards:**
   - "What's the present tense ending for -AR verbs, yo?" → `-o`
   
2. **High-frequency forms:**
   - Only conjugations you'll actually use
   - "How do you say 'I went' in Spanish?" → `Fui`

3. **Reference table (on back):**
   - Show full table but test individual forms

## False Friends

Cards that explicitly contrast confusing pairs:

```
Front: [ES→EN] "Embarazada" means...
Back: Pregnant (NOT embarrassed — that's "avergonzada")
```

```
Front: [Warning] "Actualmente" in Spanish means...
Back: Currently (NOT "actually" — that's "en realidad")
```

## Frequency-Based Learning

**Priority order:**
1. Top 1000 words (covers 85% of daily speech)
2. Top 3000 words (covers 95%)
3. Domain-specific vocabulary

**Tag by frequency:** `#A1`, `#A2`, `#B1`, `#B2`, `#C1`

**Study order:** Learn high-frequency first. Don't waste time on rare words early.

## Bidirectional Cards

**Recognition (L2→L1):** See target language, recall meaning
**Production (L1→L2):** See native language, produce target

**Both are necessary but different skills.**

**Tip:** Make production cards slightly easier:
- Include first letter hint
- Show related words
- Accept synonyms as correct

## Regional Variations

Track when words differ by region:
```
Front: How do you say "car" in Spanish?
Back: Coche (Spain) / Carro (Latin America) / Auto (Argentina)
```

Or use tags: `#spain`, `#latam`, `#neutral`

## Common Mistakes to Prevent

- **Misspelled cards** — Check source before adding
- **Translation without context** — "Run" has 20 meanings
- **Ignoring pronunciation** — Add audio or IPA
- **Skipping gender** — "El problema" (masc) not "la problema"
- **Lists as cards** — "Days of the week" should be 7 cards
- **Only recognition** — Test production too

### organization.md

# Deck Organization

## Structure Philosophy

**Flat vs Deep:**
- Deep hierarchy (A::B::C::D) → hard to navigate, inflexible
- Flat with tags → flexible, searchable, easier to combine

**Recommended:** 
- 1-2 level deck structure for broad categories
- Tags for specific topics, sources, difficulty

Example:
```
Medical
├── Preclinical
├── Clinical
└── Boards
```
Plus tags: `#cardiology`, `#pharmacology`, `#sketchy`, `#high-yield`

## Tagging Strategy

**Hierarchical tags:** Use `::` separator
- `anatomy::upper_limb::muscles`
- `pathology::cardio::arrhythmias`

**Functional tags:**
- `#leech` — Known problem cards
- `#rewrite` — Needs improvement
- `#high-yield` — Exam priority
- `#source::FirstAid` — Material origin

**Don't over-tag.** If you never filter by a tag, remove it.

## Duplicate Detection

**Types:**
- Exact duplicate (same text)
- Semantic duplicate (different words, same fact)
- Overlapping (tests subset of another card)

**Finding duplicates:**
- Anki: Browse → Find Duplicates (Note > Find Duplicates)
- Add-on: "Find and Replace" or "FSRS4Anki Helper"
- Manual: Sort by sort field, look for similar entries

**Resolution:**
- Exact: Delete one
- Semantic: Keep better-worded version
- Overlapping: Merge or keep only the complete version

## Deck Splitting

When to split a deck:
- >2000 cards with distinct topics
- Different study schedules needed (daily vs weekly)
- Want different settings (intervals, new cards/day)

When NOT to split:
- For "organization" — use tags instead
- When topics interconnect heavily

## Maintenance Routine

**Weekly:**
- Clear suspended cards (decide: delete, unsuspend, rewrite)
- Review leeches (rewrite or add mnemonics)
- Check review forecast (reduce new if backlog building)

**Monthly:**
- Audit tag usage (remove unused tags)
- Look for duplicate candidates
- Review cards not seen in 6+ months (still relevant?)

**Per exam/milestone:**
- Create filtered deck for weak areas
- Tag high-yield vs low-yield
- Adjust settings for intensity needed

## Filtered Decks

**Use cases:**
- Pre-exam cram (cards due in next 7 days)
- Weak area focus (tagged topics, low ease cards)
- Random mixed review (break deck silos)

**Search examples:**
```
deck:Medical is:due prop:ease<2.0       # Ease hell cards
deck:Medical tag:high-yield -is:new     # High-yield reviews only  
rated:7:1                               # Failed in last 7 days
prop:ivl<21 prop:ivl>7                  # Medium-interval cards
```

**Trap:** Filtered decks reschedule can mess with intervals. Use "Reschedule" option carefully.

## Import/Export

**Import formats:**
- Tab-separated: `front\tback\ttags`
- Semicolon: `front;back;tags`
- CSV with headers (map fields manually)

**Export for backup:**
- `.apkg` includes scheduling data
- `.colpkg` full collection backup

**Sharing decks:**
- Remove personal notes/context
- Check for copyrighted content (images, text)
- Reset scheduling if sharing publicly

### retention.md

# Retention Optimization

## Target Metrics

| Metric | Target | Red Flag |
|--------|--------|----------|
| Retention rate | 85-90% | <80% or >95% |
| Ease factor (avg) | 250% | <200% ("ease hell") |
| Leeches | <2% of cards | >5% |
| Daily reviews | Sustainable | >300/day burnout risk |

**<80% retention:** Cards are too hard or poorly written
**>95% retention:** Intervals too short, wasting time reviewing easy cards

## Ease Hell

**What it is:** Cards with ease factors that dropped so low (130-180%) they're reviewed too frequently, creating a death spiral.

**How it happens:**
1. Fail a card → ease drops 20%
2. Review again quickly → still hard → fail again
3. Ease drops more → even shorter intervals
4. Card becomes a daily leech consuming review time

**Detection:**
- Many cards with ease <200%
- Reviews dominated by same cards
- Retention okay but review count exploding

**Fixes:**
1. Manual ease reset: `set ease to 250%` for affected cards
2. Use FSRS (auto-adjusts, no ease factor)
3. Rewrite the card (bad card, not bad memory)

## Leech Management

**Default threshold:** 8 failures → suspended

**Leech causes:**
- Bad card wording (most common)
- Interference with similar cards
- Lack of context/cues
- Arbitrary fact with no mnemonic
- Card tests multiple things

**Fix process:**
1. Identify WHY you fail (wording? interference? forgetting?)
2. Rewrite with better cues or mnemonic
3. If truly arbitrary, add memorable hook
4. If interference, differentiate from similar cards
5. Reset repetition history after rewrite

## Settings Optimization

### New Cards per Day
- Start: 10-20/day
- Max sustainable: where reviews stay <150/day
- Reduce if reviews pile up >200/day

### Graduating Interval
Default 1 day → consider 3-4 days if retention is high

### Easy Bonus
Default 1.3 → increase to 1.5 if "easy" cards still show up too often

### Maximum Interval
Default 36500 (100 years) → reasonable to cap at 180-365 days for exam prep

### Interval Modifier
- Below 85% retention: decrease (reviews come faster)
- Above 92% retention: increase (reviews spread out)
- Formula: log(desired retention) / log(current retention)

## FSRS vs SM-2

**SM-2 (default):** Fixed algorithm, ease factor can spiral, no personalization
**FSRS:** ML-based, learns your patterns, no ease factor, generally better retention

**Should you switch?**
- If in ease hell → yes
- If happy with current → optional
- If <1000 reviews → not enough data for FSRS

**Migration:**
1. Backup first
2. Enable FSRS in deck options
3. Run "Optimize FSRS parameters" (needs review history)
4. Cards will reschedule based on new algorithm

## Review Backlog Recovery

When reviews pile up (vacation, burnout):

1. **Don't panic-review** — 500 reviews/day leads to more burnout
2. **Set daily limit** — 100-150 max, even if behind
3. **Bury excess** — Better to review some well than all poorly
4. **Reduce new cards to 0** — Until backlog clears
5. **Consider filtered deck** — Focus on most overdue or highest priority

## Stats Interpretation

**True retention:** Your actual recall rate. Look at "Answer Buttons" → (Good + Easy) / Total

**Intervals:** Check "Card Intervals" histogram. Spike at low intervals = possible ease hell.

**Review heatmap:** Consistent daily reviews > sporadic marathon sessions.

**Future due:** If this spikes, reduce new cards or you're building toward overwhelm.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "anki",
  "displayName": "Anki",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771173014068,
    "commit": "https://github.com/openclaw/skills/commit/34426cec9508cd17679f970e8326325556d94bd9"
  },
  "history": []
}
```

