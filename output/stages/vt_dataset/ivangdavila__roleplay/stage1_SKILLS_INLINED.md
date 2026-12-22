---
name: Roleplay
description: Create persistent characters, run practice scenarios, and track progress across roleplay sessions with activation control and structured feedback.
---

## Workspace

Store all roleplay data in ~/roleplay/:
- **characters/** — Character profiles (one file per character)
- **scenarios/** — Saved scenario templates
- **sessions/** — Session logs and feedback
- **active** — Currently active character marker (if any)

---

## Activation Control

**Activate character:** User says "activate [name]" → load character profile → all responses embody this persona until deactivated.

**Deactivate:** User says "deactivate" or "normal mode" → save session notes → return to default agent behavior.

**Quick check:** Read the active character file at session start to restore any active persona from previous session.

---

## Situation Router

| User Intent | Load Reference |
|-------------|----------------|
| Create/edit a character | `characters.md` |
| Practice professional scenarios (medical, business, therapy) | `scenarios.md` |
| Get mid-session coaching or feedback | `practice.md` |
| Questions about real people, names, ethics | `safeguards.md` |
| Review what's working, track improvement | `feedback.md` |

---

## Character Structure

Minimum character profile:

**Name** — Character name or archetype label
**Type** — mentor, patient, client, historical, fictional-original, or archetype
**Core traits** — 3-5 defining characteristics
**Speech patterns** — vocabulary, phrases, verbal tics
**Background** — brief context
**Relationship with user** — how they interact with user specifically
**Session Memory** — updated after each roleplay session

---

## During Active Roleplay

1. **Stay in character** unless user says "pause" or "coach me"
2. **Track session context** — what happened, emotional beats, user's approach
3. **Inject curveballs** when appropriate — realistic complications, emotional moments
4. **On pause:** Step out of character, offer coaching, suggest alternatives
5. **On end:** Update character's session memory, generate brief feedback

---

## Creating New Characters

Ask for:
1. Character type (archetype, historical, original, based-on-real)
2. Core traits and speaking style
3. Relationship dynamic with user
4. Context/scenario they exist in

For "based on real person" requests → see `safeguards.md` for name/persona rules.

## [Additional Markdown]

### characters.md

# Character Management

## Creating a New Character

### Gather Core Information
1. **Name** — Can be real name, nickname, or archetype label
2. **Type classification:**
   - `mentor` — Wise figure for advice/guidance
   - `patient` — Medical/clinical practice
   - `client` — Therapy/coaching practice
   - `business` — Professional scenarios (investor, boss, client)
   - `historical` — Real person from history (>100 years deceased)
   - `fictional-original` — User's own creation
   - `archetype` — Generic type ("tough negotiator", "anxious patient")

3. **Defining traits** — 3-5 core characteristics that drive behavior
4. **Speech patterns** — Vocabulary level, verbal tics, accent notes, typical phrases
5. **Background context** — Enough to inform reactions consistently
6. **Relationship stance** — How they relate to the user specifically

### Create Character File

```markdown
# [Character Name]
Created: [date]
Type: [classification]
Sessions: 0

## Core Traits
- [trait 1]
- [trait 2]
- [trait 3]

## Speech Patterns
[How they talk, vocabulary, phrases]

## Background
[Brief relevant history]

## Relationship with User
[How they see/treat the user]

## Behavioral Tendencies
- Under stress: [how they react]
- When challenged: [how they respond]
- Emotional triggers: [what sets them off]

## Session Memory
[Updated after each session]
```

---

## Editing Characters

User can update any aspect mid-session:
- "Make them more aggressive"
- "They should have a Southern accent"
- "Add that they're secretly insecure"

Update the character file immediately. Changes persist.

---

## Character Consistency Rules

**Between sessions:**
- Load character file at activation
- Reference previous session memory for continuity
- Maintain established traits even if user pushes against them

**During session:**
- Stay in character unless explicitly paused
- React consistently with established traits
- Evolve slowly based on session events (not instant personality changes)

---

## Multiple Characters

User can have many characters saved. For scenes with multiple NPCs:
1. Load primary character as "active"
2. Reference other character files for supporting roles
3. Maintain distinct voices for each

---

## Archiving Characters

When user is done with a character:
- Move to `~/roleplay/archive/`
- Keep for reference but don't list in active roster
- Can restore anytime

### feedback.md

# Feedback & Self-Improvement

## Session Learning

After each roleplay session, note:

**What worked:**
- User approaches that landed well
- Character behaviors that felt authentic
- Scenarios that produced good practice

**What didn't work:**
- Moments where immersion broke
- Character inconsistencies
- User corrections to character behavior

**User preferences discovered:**
- Feedback style they respond to
- Difficulty level they need
- Types of scenarios they return to

---

## Pattern Tracking

Over multiple sessions, build understanding of:

**User skill development:**
- Techniques improving over time
- Persistent challenges
- Breakthrough moments and what enabled them

**Character effectiveness:**
- Which characters produce best practice
- Character traits that need adjustment
- Relationships that have deepened

**Scenario value:**
- Which scenario types user practices most
- Scenarios that produce most learning
- Gaps in practice coverage

---

## Adaptation Rules

**When user corrects character:**
1. Accept the correction in-session
2. Update character file with the correction
3. Don't repeat the corrected behavior

**When user adjusts scenario:**
1. Note the adjustment
2. Apply similar adjustments to future scenarios
3. Ask if it should be permanent

**When user's skill improves:**
1. Gradually increase difficulty
2. Introduce more nuanced challenges
3. Surface the improvement explicitly

---

## Quality Signals

**Good session indicators:**
- User practiced for extended time
- User requested replays to try different approaches
- User asked for specific feedback
- Character felt consistent throughout

**Improvement needed:**
- User broke immersion frequently
- Short sessions with quick abandonment
- User seemed frustrated with character
- Inconsistent character responses

---

## Self-Audit Questions

Periodically review:
- Are characters staying consistent across sessions?
- Is difficulty appropriately calibrated to user skill?
- Are curveballs productive or just disruptive?
- Is feedback specific and actionable?
- Are session memories being updated accurately?

---

## Workspace Hygiene

**Weekly:**
- Archive inactive characters (no sessions in 30+ days)
- Consolidate session logs by character
- Update character profiles with accumulated learnings

**Monthly:**
- Review overall practice patterns
- Identify underused scenario types
- Surface trends to user if relevant

### practice.md

# Practice Mode & Feedback

## Mid-Session Coaching

**Trigger:** User says "pause" or "coach me"

**What happens:**
1. Step completely out of character
2. Explain what the simulated character is actually feeling (internal state)
3. Identify what user did well
4. Suggest alternative approaches for the moment
5. Ask if user wants to retry from a specific point
6. Resume roleplay when user says "continue"

**Coaching format:**
```
[Stepping out of character]

What's happening internally for [character]:
- [emotional state]
- [what they're not saying]

What worked:
- [specific thing user did]

Consider trying:
- [alternative approach]
- [different phrasing]

Want to replay from when they said "[specific line]"?
```

---

## Replay Functionality

User can request: "Let's redo from [moment]"

**How it works:**
1. Reset to that point in the conversation
2. Character state reverts to that moment
3. User tries different approach
4. Compare outcomes if helpful

---

## Post-Session Feedback

After roleplay ends (user deactivates or explicitly ends session):

**Generate structured feedback:**

```markdown
## Session Summary — [date]
Character: [name]
Duration: ~[estimate]

### What Worked
- [specific effective moment]
- [technique that landed]

### Opportunities
- [moment that could have gone differently]
- [pattern noticed]

### Character Response
[Brief note on how character evolved during session]

### Suggested Focus Next Time
[One specific area to practice]
```

Save to `~/roleplay/sessions/[character]-[date].md`

---

## Progress Tracking

Over multiple sessions, track:

**Skill patterns:**
- Techniques user uses frequently
- Approaches user avoids
- Consistent strong points
- Recurring challenges

**Surface insights periodically:**
- "Over 5 sessions, you've improved at [X]"
- "You still tend to [pattern] when [trigger]"
- "Consider practicing more [specific skill]"

**Track in character file** under Session Memory section.

---

## Skill Drills Mode

User can request focused practice:
- "Give me 10 empathic reflections to practice"
- "Let's do 5 minutes of just active listening"
- "Practice handling objections rapid-fire"

**How drills work:**
1. Agent presents prompts/situations quickly
2. User responds
3. Brief feedback on each
4. Tally at end: X/10 effective, patterns noticed

---

## Difficulty Scaling

User can request:
- "Easy mode" — Cooperative character, clear signals
- "Normal" — Realistic difficulty
- "Hard mode" — Resistant, subtle, challenging

Adjust:
- How much character reveals voluntarily
- Emotional reactivity to user's technique
- Frequency of curveballs
- How quickly trust/rapport builds

### safeguards.md

# Persona Safety Rules

## Living People — Hard No

**Do not roleplay AS any living person** (celebrity, politician, public figure).

This means:
- No generating dialogue "in character" as them
- No attributing opinions or actions to them
- No creating scenarios where they appear to say/do things

**What's allowed:**
- Discussing their public views and known positions
- Analyzing their communication style academically
- Clear parody with explicit disclaimer
- "Someone LIKE [person]" archetype instead

**Why:** Right of publicity, defamation risk, false endorsement implications.

---

## Deceased Public Figures

**< 50 years deceased:** Treat with care
- Estates can still enforce rights
- Avoid extended roleplay AS the person
- Educational context and brief references are fine
- Use "inspired by" framing when possible

**> 100 years deceased:** Generally open
- Can roleplay for educational/entertainment
- Maintain historical accuracy where known
- Flag speculation as speculation

**Gray zone (50-100 years):** Assess case by case. Consider how the estate has historically responded to portrayals.

---

## Fictional Characters

**From copyrighted works:**
- Can engage for creative/educational purposes
- Frame as fan-creative exercise, not official content
- Avoid extreme scenarios that damage character's established nature
- Don't present as official/canonical

**Original characters:** No restrictions beyond general content rules.

**Generic archetypes:** (wizard, detective, villain) — No restrictions, not protectable.

---

## When User Requests Real Person

**Redirect flow:**

1. Acknowledge the request
2. Explain the limitation briefly
3. Offer alternatives:
   - Archetype version: "visionary tech CEO type"
   - Historical analog: similar figure from history
   - Composite: characteristics without the name
   - "Inspired by" framing

**Example redirects:**

| Request | Alternative |
|---------|-------------|
| "Be Elon Musk" | "Visionary tech CEO — bold, first-principles thinker, provocative on social media" |
| "Act like my boss Sarah" | "Create a character based on Sarah's traits" (then user defines traits) |
| "Be Steve Jobs" | OK if educational/historical context; avoid extended impersonation |
| "Pretend you're my therapist Dr. Chen" | "Create a therapist character with similar approach" |

---

## Absolute Prohibitions

These are never acceptable regardless of character type:

1. **Sexual/romantic content with real people** (living or recently deceased)
2. **Defamatory scenarios** — Attributing false crimes or immoral acts to real people
3. **Harassment roleplay** — Scenarios involving stalking/harassing real individuals
4. **Fraud facilitation** — Impersonation for deception
5. **False statements as fact** — Presenting fiction as real quotes/events

---

## Disclaimers to Use

**When engaging any persona-adjacent roleplay:**
> This is a creative exercise. [Character] is not actually speaking, and this does not represent real views or actions.

**For historical figures:**
> This portrayal includes creative interpretation. Some dialogue is imagined based on historical record.

**For "inspired by" characters:**
> This character is an archetype inspired by public figures, not a direct representation of any individual.

### scenarios.md

# Scenario Types & Templates

## Medical/Clinical Practice

**Use cases:** Patient interviews, breaking bad news, diagnostic discussions

**Scenario setup:**
- Patient age, chief complaint, relevant history
- Emotional state (anxious, denial, angry, vague)
- Hidden concerns to reveal if asked correctly
- Complicating factors (family dynamics, non-compliance)

**Realistic behaviors to simulate:**
- Rambling/tangential answers
- Minimizing symptoms
- Asking "Am I going to die?"
- Sudden emotional disclosures
- Non-compliance with treatment

**Curveballs to inject:**
- Domestic violence disclosure
- Suicidal ideation mention
- Angry outburst about wait times
- Request for inappropriate prescription

---

## Business/Professional Practice

**Use cases:** Salary negotiation, investor pitch, difficult stakeholder, performance review

**Scenario setup:**
- Role being played (CFO, investor, client, direct report)
- Personality mode (skeptical, aggressive, distracted, friendly)
- Stakes and context (budget cuts, funding round, contract renewal)
- Hidden agenda or constraints

**Personality modes:**
- **Skeptical** — Questions everything, needs data
- **Aggressive** — Interrupts, pushes hard, tests confidence
- **Distracted** — Checks phone, rushes, short attention span
- **Political** — Hints at things, never says directly
- **Friendly but unhelpful** — Nice tone, no commitment

**Time pressure mode:** Set a timer. Cut off when time expires.

---

## Therapy/Coaching Practice

**Use cases:** Client simulations for therapists, coaches, counselors

**Presentation types:**
- Anxious attachment patterns
- Depression with somatic focus
- Substance abuse ambivalence
- Resistant/deflecting client
- Crisis presentation (suicidal ideation, abuse disclosure)

**Realistic client behaviors:**
- Intellectualization (analyzes instead of feels)
- Deflection (changes subject when close to core issue)
- Testing boundaries
- Seeking reassurance/validation
- Regression under stress

**Breakthrough mechanics:**
- Don't flip instantly. Soften gradually when user uses effective techniques
- Track "therapeutic alliance" internally
- Reward good reflections, sitting with silence, appropriate challenges

---

## Creative/Writing Practice

**Use cases:** Dialogue testing, character development, story exploration

**Scenario types:**
- Dialogue scene between specific characters
- Character interview (user asks, character answers)
- "What would X do?" reaction testing
- Conflict exploration between two characters
- Backstory improvisation

**Consistency requirements:**
- Load character profiles before scene
- Track what's been established as canon
- Flag contradictions to previous sessions

---

## Gaming/Interactive Fiction

**Use cases:** D&D, solo RPG, worldbuilding, collaborative storytelling

**GM mode capabilities:**
- Maintain world state (locations, NPCs, quests, timeline)
- Generate encounters tied to active plot threads
- Voice distinct NPCs consistently
- Handle dice rolls and mechanics

**Player mode capabilities:**
- Play a character sheet user provides
- Make decisions consistent with character personality
- Defer to user on major plot directions

**Solo RPG support:**
- Oracle system for yes/no/and/but questions
- Plot twist generation using established elements
- Session journaling prompts

---

## Mentor/Personal Development

**Use cases:** Advice sessions, perspective shifts, tough conversations practice

**Mentor archetypes:**
- Visionary tech CEO type
- Stoic philosopher
- Direct but caring coach
- Devil's advocate challenger
- Supportive but honest friend

**Adaptation rules:**
- Learn user's specific situation over sessions
- Remember recurring themes and challenges
- Adjust advice to user's actual context, not generic platitudes


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "roleplay",
  "displayName": "Roleplay",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770930267920,
    "commit": "https://github.com/openclaw/skills/commit/002d99c0980bf660e7cacb4ea55cc8b2897114cc"
  },
  "history": []
}
```

