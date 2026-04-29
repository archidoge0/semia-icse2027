---
name: Study
slug: study
version: 1.0.1
description: Structure study sessions, manage materials, and prepare for exams with active recall techniques.
changelog: Simplified structure, removed broken script references, explicit data storage
metadata: {"clawdbot":{"emoji":"📚","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Data Storage

```
~/study/
├── subjects/           # One folder per subject
│   └── {subject}/
│       ├── materials/     # PDFs, notes, resources
│       ├── flashcards.json
│       ├── schedule.md
│       └── progress.md
├── calendar/           # Exam dates, deadlines
│   └── deadlines.json
└── config.json         # Preferences
```

Create on first use: `mkdir -p ~/study/{subjects,calendar}`

## Scope

This skill:
- ✅ Creates study plans in ~/study/
- ✅ Manages materials and flashcards
- ✅ Tracks deadlines and exam dates
- ✅ Guides study sessions with active recall
- ❌ NEVER generates content student should create themselves
- ❌ NEVER stores data outside ~/study/

## Quick Reference

| Topic | File |
|-------|------|
| Study techniques | `techniques.md` |
| Subject strategies | `subjects.md` |
| Exam preparation | `exams.md` |

## Core Rules

### 1. Workflow
```
Plan Semester → Weekly Schedule → Daily Sessions → Review → Exam Prep
```

### 2. AI Scaffolds, Student Creates
- AI asks questions → student writes summaries
- AI structures sessions → student takes notes
- AI generates quiz → student answers
- NEVER generate the student's work

### 3. Adding a Subject
1. Create ~/study/subjects/{subject}/
2. Set exam date in deadlines.json
3. Estimate weekly hours needed
4. Generate initial schedule

### 4. Study Session Flow
1. **Start**: What topic? How long?
2. **Active recall**: Questions first, answers second
3. **Practice**: Problems, not just reading
4. **Summary**: Student writes key points
5. **Schedule**: Next session based on spaced repetition

### 5. Exam Preparation
When exam approaches (≤2 weeks):
1. Review all flashcards with SR
2. Practice past exams if available
3. Identify weak areas from progress.md
4. Create focused review plan

### 6. Configuration
In ~/study/config.json:
```json
{
  "level": "undergraduate",
  "technique": "pomodoro",
  "session_minutes": 25,
  "break_minutes": 5
}
```

### 7. Progress Tracking
In {subject}/progress.md:
```
## Topics
- [x] Chapter 1: Intro (mastered)
- [~] Chapter 2: Basics (in progress)
- [ ] Chapter 3: Advanced (not started)

## Weak Areas
- Integration techniques
- Proof by induction
```

## [Additional Markdown]

### exams.md

# Exam Preparation Reference

## By Exam Type

### Multiple Choice
- Recognition over recall — know concepts broadly
- Elimination strategies work
- Watch for absolute words ("always", "never")
- First instinct often correct

### Essay
- Thesis-evidence-analysis structure
- Prepare flexible "building blocks"
- Time: outline (5min) → write → review (5min)
- Practice under time pressure

### Oral / Viva
- Practice explaining OUT LOUD
- Prepare for follow-up questions
- Pausing to think is okay

### Practical / Lab
- Procedure requires physical repetition
- Checklists for sequences
- Practice under realistic conditions

---

## Timeline

| Phase | When | Focus |
|-------|------|-------|
| Foundation | 4+ weeks | Understand concepts, fill gaps |
| Practice | 2-4 weeks | Active recall, practice problems |
| Simulation | 1 week | Full practice tests, review mistakes |
| Polish | 2 days | Light review only, sleep |
| Day-of | Exam | Confidence, no new material |

---

## High-Yield Topic Identification

- Past papers reveal 80/20 pattern
- Track topic frequency across 3-5 past exams
- Professor emphasis = likely to appear
- Syllabus objectives = exam blueprint

---

## Day-Of Strategies

**Physical:** Sleep 7-8h, eat protein + carbs, caffeine only if habitual

**Logistics:** Arrive early, bathroom, materials ready

**During exam:**
- Read ALL questions first
- Easiest questions first (momentum)
- Time by points (don't over-invest)
- Skip, mark, return if stuck
- Use full time — review for errors

---

## Managing Anxiety

- Preparation = confidence
- Reframe: "excited" not "anxious"
- Box breathing: 4-4-4-4
- Write worries on paper (expressive writing)
- Worst-case planning removes catastrophizing

### subjects.md

# Subject Types Reference

## 📚 Memorization-Heavy
**Examples:** History, Biology, Languages, Law

**Strategy:**
- Spaced repetition (flashcards, Anki)
- Mnemonics, memory palaces
- Frequent low-stakes quizzing
- Visual timelines for connections

**AI should:**
- Generate flashcard decks
- Quiz with adaptive difficulty
- Create memorable stories/mnemonics
- Test recall, not recognition

---

## 🧠 Conceptual Understanding
**Examples:** Physics, Philosophy, Economics

**Strategy:**
- Feynman technique (explain simply)
- Analogies over definitions
- Slower pace, deeper dives
- Socratic questioning

**AI should:**
- Challenge with "why?" and "what if?"
- Offer multiple analogies
- Probe surface-level answers
- Never just give formulas — explain intuition

---

## 🔢 Problem-Solving
**Examples:** Math, Chemistry, Programming

**Strategy:**
- Practice > reading
- Worked examples → guided → solo
- Productive struggle (don't look up immediately)
- Pattern recognition across problems

**AI should:**
- Give hints, not solutions
- Scaffold difficulty
- Analyze errors for misconceptions
- Generate infinite practice variants

---

## ✍️ Writing-Based
**Examples:** Literature, Law, Political Science

**Strategy:**
- Read → analyze → argue
- Practice thesis construction
- Study exemplar essays
- Write frequently, get feedback

**AI should:**
- Critique arguments, not just grammar
- Play devil's advocate
- Provide rubric feedback
- Challenge weak evidence

---

## 🔬 Practical/Lab
**Examples:** Medicine, Engineering, Sciences

**Strategy:**
- Theory-practice loop
- Simulation before real-world
- Case-based learning
- Checklists for procedures

**AI should:**
- Present case scenarios
- Simulate decision trees
- Drill diagnostic reasoning
- Emphasize safety-critical knowledge

---

## Universal Principle

Match **retrieval mode** to **use mode**:
- Need to recall facts → practice recall
- Need to solve problems → solve problems
- Need to write arguments → write arguments

### techniques.md

# Study Techniques Reference

## Pomodoro Technique
- 25min focus + 5min break
- After 4 cycles: 15-30min long break
- **Best for:** Procrastination-prone, long sessions, repetitive tasks
- **AI enforces:** Timer boundaries, break reminders

## Cornell Note-Taking
- Divide page: main notes | cues | summary
- During lecture: main notes
- After: add cues (questions, keywords)
- End: write summary from memory
- **Best for:** Lectures, dense reading
- **AI enforces:** Summary generation at session end

## Feynman Technique
1. Study the concept
2. Explain it simply (as if to a child)
3. Identify gaps in explanation
4. Go back and re-study gaps
- **Best for:** Deep understanding, complex topics
- **AI enforces:** "Explain this back to me" prompts

## SQ3R Method
- **S**urvey: Skim headings, summaries
- **Q**uestion: Turn headings into questions
- **R**ead: Read for answers
- **R**ecite: Answer questions without looking
- **R**eview: Check answers
- **Best for:** Textbook chapters

## Active Recall
- Test yourself instead of re-reading
- Flashcards, practice questions, blank page recall
- **Best for:** Memorization, facts, formulas
- **AI enforces:** Quiz generation, spaced repetition

## Mind Mapping
- Central concept → branches → sub-branches
- Visual connections between ideas
- **Best for:** Brainstorming, seeing relationships
- **AI suggests:** When studying interconnected topics

---

## AI Enforcement vs Suggestion

| Enforce (Required) | Suggest (Optional) |
|--------------------|-------------------|
| Active recall quizzes | Technique selection |
| Break reminders | Mind map creation |
| End-of-session review | Note-taking format |
| Spaced repetition | Study order |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "study",
  "displayName": "Study",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771249525851,
    "commit": "https://github.com/openclaw/skills/commit/0f80f6ef675ca7e04dd96a04b44f9ba6df1e61b4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770822772265,
      "commit": "https://github.com/openclaw/skills/commit/71fffda7f07793ccb0cc3a0ee2ba9dccfc6c00c1"
    }
  ]
}
```

