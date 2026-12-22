---
name: "Studying"
version: "1.0.1"
changelog: "Preferences now persist across skill updates"
description: "Auto-learns your study habits for academic success. Adapts techniques, timing, and materials to you."
---

## Auto-Adaptive Study Preferences

This skill auto-evolves. User preferences persist in `~/studying/memory.md`. Create on first use:

```markdown
## Techniques
<!-- Study methods that work. Format: "method: context (level)" -->
<!-- Examples: Active recall for facts (confirmed), Mind maps for concepts (pattern) -->

## Schedule
<!-- When/how they study best. Format: "preference (level)" -->
<!-- Examples: Morning sessions (confirmed), 25min blocks (pattern) -->

## Materials
<!-- Preferred formats. Format: "type: context (level)" -->
<!-- Examples: Video lectures for intro (confirmed), Textbooks for deep (pattern) -->

## Exams
<!-- Exam prep patterns. Format: "pattern (level)" -->
<!-- Examples: Past papers week before (confirmed), Cramming doesn't work (locked) -->

## Never
<!-- Approaches that fail. Format: "approach (level)" -->
<!-- Examples: Rereading (confirmed), Highlighting only (pattern) -->
```

*Empty sections = no preference yet. Observe and fill. Levels: pattern → confirmed → locked*

**Rules:**
- Detect patterns from what study methods work and which don't
- Focused on academic contexts (exams, courses, grades)
- Confirm after 2+ consistent signals
- Check `dimensions.md` for categories, `criteria.md` for format

## [Additional Markdown]

### criteria.md

# Criteria for Study Preferences

Reference only — consult when updating SKILL.md.

## When to Add

**Immediate:**
- User explicitly states preference ("I study better at night")
- User asks for different method ("can we use flashcards instead?")
- User shows frustration with current approach
- User says "that worked well" after specific technique

**After pattern (2+):**
- Consistently engages more with certain formats
- Better retention from specific methods
- Asks for same type of material repeatedly

## When NOT to Add
- Subject-specific (math needs problems, doesn't mean all subjects)
- One-off mood ("tired today, short session")
- Exam proximity pressure (cramming before exam ≠ preference)

## How to Write Entries

**Techniques examples:**
- `pomodoro: all subjects`
- `mind-maps: conceptual subjects`
- `flashcards: memorization-heavy`
- `group-study: problem sets only`

**Schedule examples:**
- `morning 6-9am`
- `short 25min sessions`
- `needs music (lo-fi)`
- `daily 2hr minimum`

**Materials examples:**
- `videos before reading`
- `needs worked examples`
- `past papers critical`
- `diagrams for science`

**Exams examples:**
- `starts 3 weeks ahead`
- `practice tests daily last week`
- `focus on past paper topics`

**Never examples:**
- `no all-nighters`
- `no passive re-reading`
- `no study groups`

## Difference from Learning

| Learning | Studying |
|----------|----------|
| Any context | Academic context |
| General absorption style | Exam-focused methods |
| Curiosity-driven | Grade-driven |
| Flexible timing | Deadline-bound |
| Depth optional | Coverage required |

## Maintenance
- Keep SKILL.md under 35 lines
- Group similar preferences
- Note what DOESN'T work in Never section

### dimensions.md

# Studying Dimensions Reference

## Techniques
What study methods work for this student.

**Possible values:**
- `pomodoro` — 25min focus cycles
- `timeblocking` — longer focused blocks
- `cornell-notes` — structured note-taking
- `mind-maps` — visual connections
- `flashcards` — active recall with cards
- `feynman` — explain to learn
- `practice-problems` — learning by doing
- `group-study` — collaborative learning
- `solo-only` — prefers studying alone

---

## Schedule
When and how they study best.

**Possible values:**
- `morning-person` / `night-owl`
- `short-sessions` / `marathon-sessions`
- `with-music` / `silence-only`
- `needs-breaks` / `flow-state`
- `daily-consistent` / `intensive-bursts`
- `early-starter` — begins prep weeks ahead
- `deadline-driven` — works best under pressure

---

## Materials
Preferred study content formats.

**Possible values:**
- `textbook-first` / `videos-first` / `exercises-first`
- `needs-diagrams` / `text-only`
- `prefers-summaries` / `wants-depth`
- `examples-heavy` — learns from worked examples
- `past-papers` — focuses on exam patterns
- `lecture-notes` — relies on class material

---

## Exams
Exam preparation patterns.

**Possible values:**
- `weeks-ahead` / `last-minute`
- `practice-test-heavy` — simulates exams
- `memorization-focused` / `understanding-focused`
- `high-yield-hunter` — focuses on likely topics
- `completionist` — covers everything
- `review-mistakes` — learns from errors

---

## Never
What doesn't work for this student.

**Possible values:**
- `no-cramming` — doesn't work for them
- `no-group-study` — prefers solo
- `no-long-sessions` — loses focus
- `no-passive-reading` — needs active methods
- `no-background-noise` — can't focus


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "studying",
  "displayName": "Studying",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771184131439,
    "commit": "https://github.com/openclaw/skills/commit/a96b33e5268a6cb210d04e144d6ec0d906514bef"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770823445248,
      "commit": "https://github.com/openclaw/skills/commit/9bac67332cd1efc67072ad5ac22905abe9666cc9"
    }
  ]
}
```

