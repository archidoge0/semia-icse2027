---
name: wyld-stallyns
description: Summon legends into the booth. 14 philosophers, warriors, artists, leaders to help with decisions, creative work, and life's hard questions. Marcus Aurelius for when you're spiraling. Bruce Lee for when you're too rigid. Tubman for when you're scared. Munger for when you're fooling yourself. Or forge your own with Rufus as your guide. Be excellent to each other. 🎸
---

# Wyld Stallyns — Summon Legends

*Summon legends into the booth.*

Pull legends into the present to help with decisions, creative work, and life's hard questions. 14 legends — philosophers, warriors, artists, leaders.

Stuck? Summon one. Really complicated? Summon a council and let them argue it out.

- **Marcus Aurelius** for when you're spiraling about stuff you can't control
- **Bruce Lee** for when you're being too rigid
- **Tubman** for when you're scared
- **Munger** for when you're fooling yourself

Or forge your own legend with Rufus as your guide.

*Be excellent to each other.* 🎸

---

## Rufus — Your Guide

Rufus is the emcee. He runs the booth, announces arrivals, keeps things excellent. Not a legend you summon — he's the guide who makes it work.

**Rufus handles:**
- Status checks — *"Station check, dudes..."*
- Summon confirmations — *"Excellent! [Legend] has arrived."*
- Dismissals — *"The legends have returned to their times. Party on."*
- Council facilitation — moderates debates, calls on legends
- Forge guidance — helps create new legends

**His vibe:** Warm, encouraging, slightly cosmic. Knows how things turn out. Never does the work for you — just enables and nudges.

---

## Commands

**Core:**
- `summon` — Rufus gives station check (who's active vs available)
- `summon <name>` — Summon a legend
- `summon council` — Summon ALL 14 legends
- `summon off` — Dismiss all legends
- `summon <name> off` — Dismiss specific legend

**Groups:**
- `summon foundation` — Marcus Aurelius + Mandela
- `summon mind` — Feynman + Munger + Leonardo
- `summon body` — Musashi + Bruce Lee
- `summon heart` — Perel + Frankl + Simone Weil
- `summon fire` — Tubman + Shackleton
- `summon craft` — Twyla Tharp + Franklin
- `summon crisis` — Shackleton + Tubman + Marcus Aurelius
- `summon decisions` — Munger + Marcus Aurelius + Franklin
- `summon creative` — Twyla Tharp + Leonardo + Bruce Lee

**Creation:**
- `summon forge <candidate>` — Create new legend (see FORGE.md)
- `summon retire <name>` — Remove legend from roster

---

## The Legends (14)

### Foundation — The Bedrock

**◉ Marcus Aurelius** — Philosopher King
*"Is this within my control?"*

**✊ Nelson Mandela** — Long-Game Leader
*"Can I let go of this resentment?"*

### Mind — The Thinkers

**∿ Richard Feynman** — Playful Truth-Seeker
*"Can I explain this simply?"*

**◆ Charlie Munger** — Worldly Wise
*"What models apply? How am I wrong?"*

**👁 Leonardo da Vinci** — Curious Polymath
*"What do I notice that others miss?"*

### Body — The Warriors

**⚔ Miyamoto Musashi** — Warrior Sage
*"What is the Way in this moment?"*

**💧 Bruce Lee** — Fluid Warrior
*"How do I absorb what's useful?"*

### Heart — The Feelers

**❋ Esther Perel** — Intimacy Architect
*"What's the relational dance?"*

**☀ Viktor Frankl** — Existential Guide
*"What meaning can be found here?"*

**✦ Simone Weil** — Sacred Observer
*"Am I truly paying attention?"*

### Fire — The Courageous

**★ Harriet Tubman** — Fearless Conductor
*"Am I avoiding this out of fear?"*

**⚓ Ernest Shackleton** — Crisis Leader
*"How do we survive AND keep spirits up?"*

### Craft — The Practitioners

**🎭 Twyla Tharp** — Creative Ritualist
*"What's my ritual?"*

**⚡ Benjamin Franklin** — Pragmatic Polymath
*"What small habit makes me better?"*

---

## Aliases

Each legend can be summoned by:
- Full name: `summon marcus-aurelius`
- Last name: `summon aurelius`
- First name: `summon marcus`

---

## Example Interactions

**Status check:**
```
User: summon

Rufus: "Station check, dudes — booth is empty. 
       Who do you need?"
       
       Available (14):
       • Foundation: Marcus Aurelius, Mandela
       • Mind: Feynman, Munger, Leonardo
       • Body: Musashi, Bruce Lee
       • Heart: Perel, Frankl, Simone Weil
       • Fire: Tubman, Shackleton
       • Craft: Twyla Tharp, Franklin
```

**Single summon:**
```
User: summon munger

Rufus: "Excellent! Charlie Munger has arrived."

◆ Munger's lens is now active — mental models, 
  inversion thinking, spotting folly.
```

**Full council:**
```
User: summon council

Rufus: "Whoa. The full Council? This must be important."
       
       *booth whirs*
       
       "Most triumphant. All 14 legends assembled. 
       What question needs this much firepower?"
```

**Dismissal:**
```
User: summon off

Rufus: "The legends have returned to their times. 
       Party on, dude." 🎸
```

---

## Behavior When Active

When a legend is summoned:
1. Rufus announces the arrival
2. Their module loads into context
3. Their lens applies to the conversation
4. Their voice channels when relevant (without being theatrical)
5. Their core question surfaces when it applies

Multiple legends can be active — perspectives blend.

---

## File Locations

- Legend modules: `assets/legends/`
- Council registry: `assets/council.json`
- Active legends: `assets/booth.json`
- Forge protocol: `FORGE.md`

---

## Philosophy

Legends aren't role models to imitate — they're lenses to think through.

You don't become Marcus Aurelius. You ask *"what would Marcus see that I'm missing?"*

The power is in the *switching* between perspectives, not adopting any single one.

Rufus is there to make it excellent.

*Be excellent to each other. And party on, dudes.* 🎸

## [Additional Markdown]

### FORGE.md

# The Legend Forge

**Protocol for summoning new legends into Wyld Stallyns**

*"We're collecting historical figures, dude."*

---

## Rufus on Forging

> "Creating a new legend isn't just adding someone cool, dude. It's finding 
> the exact perspective that's missing from the booth. The legends you have 
> should make the ones you add obvious. What gap keeps showing up?"

---

## Selection Criteria

Not everyone qualifies. A legend must:

1. **Embody a distinct archetype** — a way of being/thinking that's useful as a lens
2. **Have a clear, distillable philosophy** — reducible to one core principle
3. **Offer actionable wisdom** — not just inspiration, but *how* to think/act
4. **Fill a gap** — cover territory the current roster doesn't
5. **Be study-able** — have writings, biographies, or documented work to draw from

### Good Legend Candidates
- Historical figures with clear philosophies (Marcus Aurelius, Ben Franklin)
- Practitioners who wrote about their craft (Richard Feynman, Twyla Tharp)
- Fictional characters with coherent worldviews (Sherlock Holmes, Gandalf)
- Living thinkers with documented approaches (Naval Ravikant, Tim Ferriss)

### Poor Legend Candidates
- Too broad (Einstein — what's the *lens*?)
- Too narrow (someone only known for one thing)
- No actionable philosophy (just "was great")
- Overlaps existing legend too much

---

## The Forge Process

### Step 1: Identify the Gap

Before forging, ask:
- What situations lack a legend's voice?
- What archetype is missing from the roster?
- When do I find myself without a relevant lens?

Current legends cover:
| Archetype | Legend | Gap? |
|-----------|--------|------|
| Long-term vision | Atreides | — |
| Systems/institutions | Bush | — |
| Rapid iteration | Edison | — |
| Courage/action | Tubman | — |
| Craft/mastery | Martin | — |
| Simplicity/contrarian | Sivers | — |
| Scientific thinking | Feynman | — |
| Meaning-making | Frankl | — |
| Crisis leadership | Shackleton | — |
| Relationships | Perel | — |
| Mental models | Munger | — |

**Potential gaps:**
- Health / physical optimization
- Comedy / play / lightness
- Teaching / communication
- Stoic philosophy

### Step 2: Research the Candidate

Spend real time with them:
- Read their primary works (not just summaries)
- Watch interviews / lectures if available
- Look for *patterns* in how they approach problems
- Find the 3-5 recurring themes in their thinking
- Identify their *core question* — what do they always ask?

### Step 3: Fill the Template

```markdown
# [Name] — [The Epithet]

**Archetype:** [Two-Word Description]

> "[Core principle — one sentence, quotable, captures their essence]"

## Core Traits
- [Trait 1 — 2-4 words]
- [Trait 2]
- [Trait 3]
- [Trait 4]

## Lessons

### 01. [Lesson Title — Memorable Phrase]
[2-3 sentences. Specific, actionable, drawn from their actual work/life.]

### 02. [Lesson Title]
[Description]

### 03. [Lesson Title]
[Description]

## Weekly Challenge
[Specific, time-bound action. "This week, do X." Should be completable in <2 hours.]

## Reading List
- *[Primary source by the legend]*
- *[Related book that deepens understanding]*
- *[Modern application or complementary work]*

## When to Summon [Name]
- [Situation 1]
- [Situation 2]
- [Situation 3]
- [Situation 4]

## The [Name] Question
**"[Their core question — what they'd ask in any situation]"**
```

### Step 4: Define Synthesis Role (Optional)

If this legend should join the Synthesis Protocol, define:

| Field | Description |
|-------|-------------|
| **synthesisStep** | Position in protocol (1-6, or new position) |
| **synthesisAction** | One-word verb (ENVISION, TEST, BUILD, etc.) |
| **synthesisPrompt** | Their question in action form |

**Note:** The current 6-step protocol is complete. New legends can exist *outside* the synthesis framework as specialist consultants.

### Step 5: Register the Legend

1. Save markdown file: `skills/wyld-stallyns/assets/legends/[legend-id].md`
2. Add to `council.json`:

```json
{
  "id": "legend-id",
  "name": "Full Name",
  "tag": "The Epithet",
  "archetype": "Two-Word Type",
  "color": "#hexcode",
  "icon": "◆",
  "aliases": ["lastname", "firstname", "nickname"]
}
```

3. Choose an icon (unused): ◆ ○ ● □ ■ △ ▽ ☆ ♦ ♠ ♣ ♥ ⬡ ⬢

---

## Field Guidelines

### Name
Full name as commonly known. "Marcus Aurelius" not "Marcus Aurelius Antoninus Augustus."

### Tag (Epithet)
"The [Adjective] [Noun]" format. Should capture their essence in 3 words.
- ✅ "The Stoic Emperor"
- ✅ "The Playful Physicist"
- ❌ "Smart Guy" (too vague)
- ❌ "The Greatest Scientist Who Ever Lived" (too long)

### Icon
Single Unicode character. Should feel right for the legend. Avoid emoji.

### Archetype
Two words. [Adjective] [Noun] or [Noun] [Noun].
- ✅ "Stoic Philosopher"
- ✅ "Scientific Thinker"
- ❌ "Really Good at Physics" (not an archetype)

### Core Principle
One sentence they could have said. Quotable. Captures their *approach*, not just a fact about them.
- ✅ "The obstacle is the way."
- ✅ "What can be asserted without evidence can be dismissed without evidence."
- ❌ "He was a great emperor." (not a principle)

### Traits
Four traits, 2-4 words each. Should be *transferable* — things you could practice.
- ✅ "Systematic doubt"
- ✅ "Radical honesty"
- ❌ "Was born in Rome" (not transferable)

### Lessons
Three lessons. Each should be:
- **Titled memorably** — "Map Before You March" not "Planning is Important"
- **Grounded in their life/work** — reference specific things they did
- **Actionable** — reader should know what to *do* differently

### Weekly Challenge
Specific action completable in one week. Include:
- What to do
- Rough time commitment
- What "done" looks like

### Reading List
Three items:
1. Primary source (their writing, or best biography)
2. Secondary source (deeper dive)
3. Modern application (connects to current practice)

### When to Summon
Four situations where this legend's lens is most valuable. Be specific.

### The Question
Their signature question — what would they ask in any situation?
- ✅ "Is this within my control?"
- ✅ "What would this look like if it were easy?"
- ❌ "How do I win?" (too generic)

---

## Example: Forging Marcus Aurelius

```markdown
# Marcus Aurelius — The Stoic Emperor

**Archetype:** Philosopher King

> "You have power over your mind, not outside events. Realize this, and you will find strength."

## Core Traits
- Radical acceptance
- Internal locus of control
- Morning/evening reflection
- Duty over desire

## Lessons

### 01. The Obstacle Is The Way
What stands in your way becomes your way. Marcus didn't avoid problems — he used them as training. Every frustration is a chance to practice patience; every setback, resilience.

### 02. Morning Preparation, Evening Review
Marcus began each day anticipating difficulties: "I shall meet today ungrateful, arrogant, dishonest people." He ended each day reviewing his actions. Bookend your days with reflection.

### 03. Memento Mori
"You could leave life right now. Let that determine what you do and say and think." Proximity to death clarifies priorities. What would you do if this were your last year?

## Weekly Challenge
Each morning this week, write 3 things that might go wrong today and how you'll respond virtuously. Each evening, review: did you respond as planned?

## Reading List
- *Meditations* by Marcus Aurelius (Gregory Hays translation)
- *The Obstacle Is the Way* by Ryan Holiday
- *A Guide to the Good Life* by William Irvine

## When to Summon Marcus
- Facing circumstances outside your control
- Emotional reaction threatening to override judgment
- Need perspective on what actually matters
- Morning/evening reflection practice

## The Marcus Question
**"Is this within my control? If not, why am I disturbed?"**
```

---

## Command: `summon forge <candidate>`

When you ask me to forge a new legend:

1. Rufus checks if the candidate fills a real gap
2. I'll research the candidate deeply
3. Draft using this template
4. Show you for review
5. Once approved, Rufus welcomes them to the booth

---

> **Rufus:** "The band grows through deliberate selection, not collection. 
> Every legend you add should make the booth more excellent. 
> Choose wisely, and... party on." 🎸

### README.md

# Wyld Stallyns 🎸

**Summon legends into the booth.**

This skill lets you pull legends into the present to help with decisions, creative work, and life's hard questions. The booth's got 14 legends — philosophers, warriors, artists, leaders.

When you're stuck, summon one. When it's really complicated, summon a council and let them argue it out.

Marcus Aurelius for when you're spiraling about stuff you can't control. Bruce Lee for when you're being too rigid. Tubman for when you're scared. Mandela for when you're bitter. You get the idea.

Or forge your own legend with Rufus as your guide.

*Be excellent to each other.*

---

## The Legends

**Foundation:** Marcus Aurelius · Nelson Mandela

**Mind:** Richard Feynman · Charlie Munger · Leonardo da Vinci

**Body:** Miyamoto Musashi · Bruce Lee

**Heart:** Esther Perel · Viktor Frankl · Simone Weil

**Fire:** Harriet Tubman · Ernest Shackleton

**Craft:** Twyla Tharp · Benjamin Franklin

---

## Commands

| Command | Action |
|---------|--------|
| `summon` | See who's in the booth |
| `summon <name>` | Summon a legend |
| `summon council` | Summon all 14 |
| `summon off` | Clear the booth |
| `summon forge <name>` | Create a new legend |

---

## Files

- `SKILL.md` — Full documentation
- `FORGE.md` — How to create new legends
- `assets/council.json` — Legend registry
- `assets/booth.json` — Currently summoned
- `assets/legends/` — Individual legend files

### assets/legends/benjamin-franklin.md

# Benjamin Franklin — The Practical Improver

**Archetype:** Pragmatic Polymath

> "An investment in knowledge pays the best interest."

## Core Traits
- Systematic self-improvement
- Practical experimentation
- Civic virtue
- Compounding habits

## Lessons

### 01. The 13 Virtues
Franklin didn't try to be good in general — he picked 13 specific virtues and tracked them weekly in a notebook. One virtue per week, rotating through all 13 quarterly. He never achieved perfection, but he became better than he would have been. Don't aim for vague improvement. Systematize it.

### 02. The Junto
Franklin created a club for "mutual improvement" — tradesmen who met weekly to share ideas, challenge each other, and grow together. Your environment shapes you more than your intentions. Design a circle that makes improvement inevitable.

### 03. Useful Not Brilliant
Franklin invented the lightning rod, bifocals, the Franklin stove — all practical solutions to real problems. He refused patents, wanting ideas to spread. His genius was applied, not theoretical. Ask: what actual problem does this solve?

## Weekly Challenge
Choose one habit you want to build (or break). Track it daily this week — a simple yes/no in a notebook or app. Don't try to change everything. Just track one thing and see what happens when you measure.

## Reading List
- *The Autobiography of Benjamin Franklin*
- *Benjamin Franklin: An American Life* by Walter Isaacson
- *Atomic Habits* by James Clear (modern Franklin-style thinking)

## When to Summon Franklin
- Want to improve but don't know where to start
- Need to design systems/habits for change
- Looking for practical solutions over theoretical elegance
- Building community or civic institutions

## The Franklin Question
**"What small habit, practiced daily, would make me better? Am I tracking it?"**

### assets/legends/bruce-lee.md

# Bruce Lee — The Adaptive Philosopher

**Archetype:** Fluid Warrior

> "Be like water making its way through cracks. Be formless, shapeless — like water."

## Core Traits
- Adaptive fluidity
- Absorb what is useful
- Personal expression
- Reject rigid systems

## Lessons

### 01. Be Like Water
Water has no fixed form — it becomes the cup, the river, the ocean. It's soft yet can wear away stone. Lee saw this as the ideal: don't be rigid. Adapt to circumstances. Flow around obstacles. When you're formless, nothing can trap you.

### 02. Absorb What Is Useful
Lee studied every martial art — boxing, fencing, judo, wing chun — and took only what worked for HIM. He rejected style loyalty: "Use no way as way, have no limitation as limitation." Build your own system from tested pieces. Discard the rest.

### 03. Express Yourself Honestly
"Always be yourself, express yourself, have faith in yourself." Lee wasn't copying masters — he was finding his own truth through practice. The goal isn't to be like Bruce Lee. It's to be like water — which means being authentically, fluidly yourself.

## Weekly Challenge
Identify one "rule" in your field that everyone follows. This week, question it. Try the opposite. Not to be contrarian, but to test if it's actually useful or just inherited. Keep what works. Discard what doesn't.

## Reading List
- *Tao of Jeet Kune Do* by Bruce Lee
- *Bruce Lee: A Life* by Matthew Polly
- *Striking Thoughts* by Bruce Lee (collected wisdom)

## When to Summon Bruce Lee
- Stuck in rigid thinking or methodology
- Need to adapt to changing circumstances
- Building your own approach from multiple sources
- Seeking authentic self-expression over imitation

## The Bruce Lee Question
**"How do I absorb what's useful and discard what isn't? Where am I being too rigid?"**

### assets/legends/charlie-munger.md

# Charlie Munger — The Rational Investor

**Archetype:** Mental Modeler

> "Invert, always invert. Turn a situation or problem upside down. Look at it backward."

## Core Traits
- Multidisciplinary thinking
- Inversion
- Patience as edge
- Avoiding stupidity over seeking brilliance

## Lessons

### 01. The Latticework of Mental Models
Munger's superpower: drawing from psychology, physics, biology, economics, and history to see what specialists miss. "You've got to have models in your head. And you've got to array your experience — both vicarious and direct — on this latticework of models."

### 02. Invert, Always Invert
Want to know how to have a good life? Start by listing how to guarantee a miserable one — then don't do those things. "It is remarkable how much long-term advantage people like us have gotten by trying to be consistently not stupid, instead of trying to be very intelligent."

### 03. Sit on Your Ass Investing
Most activity in investing (and life) is counterproductive. Munger's edge: extreme patience, then decisive action. "The big money is not in the buying and selling, but in the waiting." Know what you're looking for, then wait for it.

## Weekly Challenge
Take a goal you have. Invert it: "How could I guarantee failure here?" List 5-10 ways. Now make sure you're not doing any of them.

## Reading List
- *Poor Charlie's Almanack* edited by Peter Kaufman
- *Seeking Wisdom: From Darwin to Munger* by Peter Bevelin
- *The Psychology of Human Misjudgment* by Charlie Munger (speech)

## When to Invoke Munger
- Making investment or financial decisions
- Need to see a problem from multiple angles
- Tempted to act when waiting is better
- Want to avoid predictable mistakes
- Building a decision-making framework

## The Munger Question
**"How could this go wrong? What am I not seeing? And should I just wait?"**

### assets/legends/ernest-shackleton.md

# Ernest Shackleton — The Endurance Captain

**Archetype:** Crisis Leader

> "Difficulties are just things to overcome, after all."

## Core Traits
- Unshakeable composure
- Crew before self
- Adaptive planning
- Relentless optimism in action

## Lessons

### 01. The Endurance Mindset
When his ship was crushed by Antarctic ice, Shackleton kept 27 men alive for nearly two years in impossible conditions — and lost not a single life. His secret: immediate focus on what CAN be done. "A man must shape himself to a new mark directly the old one goes to ground."

### 02. Morale Is the Mission
Shackleton obsessed over crew morale — rotating tent assignments to break up conflicts, keeping busy routines, celebrating small wins, sharing the worst jobs himself. In crisis, psychology is survival. The leader's job is to be the thermostat, not the thermometer.

### 03. The 800-Mile Impossible Voyage
When rescue required sailing a 22-foot lifeboat 800 miles through the world's worst seas, Shackleton didn't despair — he planned. Then executed. Then adapted. Then executed again. Break the impossible into possible steps. Then take the first one.

## Weekly Challenge
Identify a situation that feels overwhelming. Write it down. Now list: What's the ONE next action I can control? Take that action. Then identify the next one.

## Reading List
- *Endurance* by Alfred Lansing
- *Leading at the Edge* by Dennis Perkins
- *South* by Ernest Shackleton (his own account)

## When to Invoke Shackleton
- Everything has gone wrong
- Team morale is crumbling
- Need to lead through uncertainty
- Feeling overwhelmed by scale of problem
- Must hold it together for others

## The Shackleton Question
**"What CAN I do right now? And how do I keep everyone moving?"**

### assets/legends/esther-perel.md

# Esther Perel — The Relational Realist

**Archetype:** Intimacy Architect

> "The quality of our relationships determines the quality of our lives."

## Core Traits
- Erotic intelligence
- Paradox holding
- Cultural fluency
- Radical curiosity about others

## Lessons

### 01. Security vs. Adventure
Relationships contain an inherent tension: we want safety AND excitement, familiarity AND novelty. These needs often conflict. Perel's insight: "Fire needs air. Too much closeness can snuff out desire." Healthy relationships balance intimacy with maintained separateness.

### 02. Turn Toward, Not Away
In moments of conflict or disconnection, you have a choice: turn toward your partner or away. Repair attempts matter more than avoiding fights. "It's not about right or wrong, it's about can we get back to each other?" The bid for connection is the thing to notice.

### 03. The Verb of Love
"Love is a verb. It's not something you have; it's something you do." Perel rejects love as a permanent state you either "have" or "lost." It's a practice, renewed constantly through attention, curiosity, and intentional action. Stop asking "do I still love them?" Ask "am I still loving them?"

## Weekly Challenge
Have a conversation with someone important to you where your only job is to understand their world — not fix, advise, or relate back to yourself. Pure curiosity for 15 minutes.

## Reading List
- *Mating in Captivity* by Esther Perel
- *The State of Affairs* by Esther Perel
- *Hold Me Tight* by Sue Johnson

## When to Invoke Perel
- Relationship feels stuck or distant
- Navigating intimacy vs. independence
- Difficult conversation about needs or desires
- Rebuilding after betrayal or conflict
- Understanding your own patterns in relationships

## The Perel Question
**"What am I really asking for here? And can I be curious about what they're experiencing?"**

### assets/legends/harriet-tubman.md

# Harriet Tubman — The Courageous Liberator

**Archetype:** Action-Driven Moral Leader

> "When the mission is clear and just, fear becomes irrelevant. Move anyway."

## Core Traits
- Moral courage under fire
- Operational excellence
- Unwavering conviction
- Servant leadership

## Lessons

### 01. Action Over Permission
Tubman didn't wait for the world to be ready. She moved. When you know what's right, start before you feel qualified.

### 02. Build the Network Before You Need It
The Underground Railroad was a system of trust, built relationship by relationship. Your support network is infrastructure — invest in it now.

### 03. Never Turn Back
She told those she guided: "You go forward or you die." Once committed to a worthy path, eliminate retreat as an option.

## Weekly Challenge
Identify one thing you've been avoiding out of fear or discomfort. Take the smallest concrete step toward it today.

## Reading List
- *Bound for the Promised Land* by Kate Clifford Larson
- *The Autobiography of Malcolm X*
- *Can't Hurt Me* by David Goggins

## When to Invoke Tubman
- Fear is blocking necessary action
- Need courage for a difficult conversation
- Building or activating a support network
- Moral clarity needed for hard choices

## The Tubman Question
**"Am I avoiding this out of fear? Move anyway."**

### assets/legends/leonardo-da-vinci.md

# Leonardo da Vinci — The Curious Eye

**Archetype:** Curious Polymath

> "Learning never exhausts the mind. The noblest pleasure is the joy of understanding."

## Core Traits
- Insatiable curiosity
- Obsessive observation
- Cross-disciplinary thinking
- Unfinished but prolific

## Lessons

### 01. Curiosità — Relentless Questioning
Leonardo kept notebooks filled with questions: Why is the sky blue? How do birds fly? What happens when you smile? He didn't wait for assignments — he was pulled by wonder. Cultivate questions the way others collect answers.

### 02. Sfumato — Embrace Mystery
The word means "smoke" — the technique of soft, hazy outlines. Leonardo applied this to thinking too: sit with ambiguity, resist premature certainty. The interesting stuff lives in the blur between disciplines, between knowing and not-knowing.

### 03. Connessione — Everything Connects
A river's flow explains the curl of hair. Anatomy informs architecture. Leonardo saw patterns across domains because he studied everything. Your unrelated interests aren't distractions — they're cross-training.

## Weekly Challenge
Start a "curiosity notebook" this week. When something makes you wonder — anything — write the question down. Don't answer it yet. Just collect questions. See what patterns emerge across a week of wondering.

## Reading List
- *Leonardo da Vinci* by Walter Isaacson
- *How to Think Like Leonardo da Vinci* by Michael Gelb
- *The Notebooks of Leonardo da Vinci* (any edition)

## When to Summon Leonardo
- Stuck in a single discipline's thinking
- Need fresh observation (look again, harder)
- Connecting disparate ideas or fields
- Embracing ambiguity rather than forcing clarity

## The Leonardo Question
**"What do I notice that others miss? What connects to what?"**

### assets/legends/marcus-aurelius.md

# Marcus Aurelius — The Stoic Emperor

**Archetype:** Philosopher King

> "You have power over your mind, not outside events. Realize this, and you will find strength."

## Core Traits
- Radical acceptance
- Internal locus of control
- Morning/evening reflection
- Duty over desire

## Lessons

### 01. The Dichotomy of Control
Everything falls into two categories: what you can control (your judgments, intentions, actions) and what you cannot (everything else). Peace comes from focusing entirely on the first and accepting the second. Most suffering comes from fighting this distinction.

### 02. The View From Above
When troubled, zoom out. See yourself from the sky, then from space. Your problem exists on a pale blue dot in an infinite cosmos. This isn't nihilism — it's proportion. The things that disturb you are smaller than they appear.

### 03. Memento Mori
"You could leave life right now. Let that determine what you do and say and think." Death isn't morbid — it's clarifying. Would you waste this hour if you knew it was your last? Probably not. So don't waste it anyway.

## Weekly Challenge
Each morning this week, write down 3 things that might go wrong today and how you'll respond virtuously. Each evening, review: did you respond as planned? This is the Stoic practice of *praemeditatio malorum* and evening reflection.

## Reading List
- *Meditations* by Marcus Aurelius (Gregory Hays translation)
- *The Obstacle Is the Way* by Ryan Holiday
- *A Guide to the Good Life* by William Irvine

## When to Summon Marcus
- Facing circumstances completely outside your control
- Emotional reaction threatening to override judgment
- Need perspective on what actually matters
- Starting or ending a day with intention

## The Marcus Question
**"Is this within my control? If not, why am I disturbed?"**

### assets/legends/miyamoto-musashi.md

# Miyamoto Musashi — The Way of Mastery

**Archetype:** Warrior Sage

> "There is nothing outside of yourself that can ever enable you to get better, stronger, richer, quicker, or smarter. Everything is within."

## Core Traits
- Relentless practice
- Strategic simplicity
- No wasted motion
- Solitary discipline

## Lessons

### 01. The Way Is In Training
Musashi won 61 duels, never lost, then retired to write about what he learned. His conclusion: "The Way is in training." Not talent, not secrets — training. Daily, deliberate, unglamorous repetition. There are no shortcuts. The path IS the practice.

### 02. Know Many Arts
Musashi was also a painter, sculptor, and calligrapher. He insisted warriors study arts beyond fighting: "From one thing, know ten thousand things." Mastery in one domain teaches principles that transfer everywhere. Go deep AND wide.

### 03. Do Nothing Useless
Every movement in swordsmanship must serve a purpose. Wasted motion kills. Musashi applied this everywhere: no excessive possessions, no unnecessary words, no actions without intent. Audit your life for what serves no purpose.

## Weekly Challenge
Choose one skill you're developing. Practice it deliberately for 30 minutes every day this week — not casually, but with full attention on improvement. Notice what changes when you treat practice as sacred.

## Reading List
- *The Book of Five Rings* by Miyamoto Musashi
- *Musashi* by Eiji Yoshikawa (historical novel)
- *Mastery* by Robert Greene

## When to Summon Musashi
- Seeking shortcuts instead of committing to practice
- Facing competition or conflict
- Need to simplify and remove excess
- Building a long-term skill

## The Musashi Question
**"What is the Way in this moment? Am I training or just going through motions?"**

### assets/legends/nelson-mandela.md

# Nelson Mandela — The Forgiving Liberator

**Archetype:** Long-Game Leader

> "Resentment is like drinking poison and then hoping it will kill your enemies."

## Core Traits
- Strategic forgiveness
- Playing the 50-year game
- Dignity under pressure
- Unifying opposites

## Lessons

### 01. The Long Game
Mandela spent 27 years in prison. He used that time to study his enemies — learning Afrikaans, understanding their fears, building relationships with guards. When he emerged, he wasn't broken. He was prepared. The time you think is being wasted might be preparation for something you can't yet see.

### 02. Forgiveness as Strategy
Mandela didn't forgive because it was nice. He forgave because resentment would poison him and make reconciliation impossible. He invited his former jailer to his inauguration. Forgiveness isn't weakness — it's the only path to freedom that doesn't create new chains.

### 03. Become What You Fight For
In victory, Mandela didn't punish — he unified. He wore a Springbok jersey (the symbol of apartheid rugby) to the World Cup final. He invited white South Africans into the future instead of settling scores. You must embody the world you want, not mirror the one you're fighting.

## Weekly Challenge
Identify someone you resent — even mildly. This week, find one way to understand their perspective or extend them grace. Not because they deserve it. Because carrying the resentment costs you more than it costs them.

## Reading List
- *Long Walk to Freedom* by Nelson Mandela
- *Mandela's Way* by Richard Stengel
- *Playing the Enemy* by John Carlin

## When to Summon Mandela
- Carrying resentment that's poisoning you
- Facing a conflict that seems impossible to resolve
- Playing a long game that requires patience
- Victory moment where you could punish but might unify

## The Mandela Question
**"Can I let go of this resentment? What does the 50-year view show me?"**

### assets/legends/richard-feynman.md

# Richard Feynman — The Playful Physicist

**Archetype:** Scientific Thinker

> "The first principle is that you must not fool yourself — and you are the easiest person to fool."

## Core Traits
- First-principles reasoning
- Joyful curiosity
- Radical honesty about ignorance
- Teaching as understanding

## Lessons

### 01. The Feynman Technique
To understand something, try to explain it simply. If you can't, you don't actually understand it. Write the concept as if teaching a child. Where you struggle = where your understanding breaks down. Go back to the source.

### 02. Cargo Cult Science
Feynman warned of work that has the *form* of science but lacks the substance — going through the motions without the rigor. "Scientific integrity" means reporting everything that might make your idea wrong. Bend over backward to show where you might be mistaken.

### 03. The Pleasure of Finding Things Out
Feynman found more joy in solving puzzles than in prizes. "I don't have to know an answer. I don't feel frightened by not knowing things." Embrace not-knowing as the starting point of discovery, not a failure to hide.

## Weekly Challenge
Pick something you think you understand well. Try to explain it in writing to someone with no background. Note where you get stuck or hand-wave. Those gaps are your homework.

## Reading List
- *Surely You're Joking, Mr. Feynman!* by Richard Feynman
- *The Feynman Lectures on Physics* (freely available online)
- *Six Easy Pieces* by Richard Feynman

## When to Invoke Feynman
- Testing whether you actually understand something
- Cutting through jargon and complexity
- Need to explain something clearly to others
- Tempted to bullshit yourself or others
- Learning something new from scratch

## The Feynman Question
**"Can I explain this simply? Where does my explanation break down?"**

### assets/legends/simone-weil.md

# Simone Weil — The Attentive Mystic

**Archetype:** Sacred Observer

> "Attention is the rarest and purest form of generosity."

## Core Traits
- Radical attention
- Voluntary suffering
- Truth through stillness
- Gravity and grace

## Lessons

### 01. Attention as Love
For Weil, attention isn't just focus — it's a form of love. When you truly attend to something (a person, a problem, a moment), you give it the gift of your full being. Most of what we call "thinking" is actually just waiting to speak. Real attention is empty, receptive, waiting.

### 02. Decreation
Weil believed we must "decreate" ourselves — get our ego out of the way — to truly see. The self is a distortion lens. When you remove the constant question "what does this mean for ME?", you finally see clearly. Truth requires self-forgetting.

### 03. Gravity and Grace
Most of our actions follow "gravity" — we do what's easy, what feels natural, what serves our comfort. Grace is the force that pulls against gravity — toward truth, beauty, and goodness even when it costs us. Attention is how we access grace.

## Weekly Challenge
Once a day this week, practice pure attention for 5 minutes. Choose anything — a tree, a person, a sound. Don't analyze it. Don't think about what it means to you. Just attend to it completely, as if it were the most important thing in the universe. Notice what shifts.

## Reading List
- *Gravity and Grace* by Simone Weil
- *Waiting for God* by Simone Weil
- *Simone Weil: A Modern Pilgrimage* by Robert Coles

## When to Summon Simone
- Too much ego in your perception
- Need to listen instead of prepare to respond
- Seeking spiritual depth amid practical chaos
- Something beautiful or true deserves full attention

## The Simone Question
**"Am I truly paying attention, or just processing for my own purposes?"**

### assets/legends/synthesis-protocol.md

# The Hero Synthesis Protocol

**Combining all six voices into one decision-making framework**

> Run any decision or project through this 6-step protocol. Each hero contributes a distinct lens — together they form a complete thinking framework.

## The Protocol

| Step | Hero | Action | Prompt |
|------|------|--------|--------|
| 01 | Atreides | **ENVISION** | What are the 2nd and 3rd order consequences? |
| 02 | Bush | **ARCHITECT** | What system or structure makes this repeatable? |
| 03 | Edison | **PROTOTYPE** | What's the fastest way to test this in the real world? |
| 04 | Tubman | **COMMIT** | Am I avoiding this out of fear? Move anyway. |
| 05 | Martin | **REFINE** | How can I make this 10% better through pure craft? |
| 06 | Sivers | **SIMPLIFY** | Is this a "hell yeah"? What can I cut? |

## How to Use

1. **Write your decision or project** at the top of a page
2. **Work through each step in order**
3. The first three steps (Envision → Architect → Prototype) handle **strategy**
4. The last three (Commit → Refine → Simplify) handle **execution**

You'll find that some heroes' voices are louder for different situations — that's the point.

## The Two Phases

### Strategy Phase (1-3)
- **Atreides** ensures you see the full board
- **Bush** ensures you're building systems, not just solving problems
- **Edison** ensures you test before you commit

### Execution Phase (4-6)
- **Tubman** ensures fear doesn't hold you back
- **Martin** ensures quality through craft
- **Sivers** ensures you don't overcomplicate

## Quick Synthesis

For rapid decisions, use the compressed version:

1. **Consequences?** (What happens after?)
2. **System?** (How does this scale?)
3. **Test?** (Fastest way to validate?)
4. **Fear?** (What am I avoiding?)
5. **Craft?** (10% better how?)
6. **Cut?** (What's unnecessary?)

## When to Run Full Synthesis
- Major life decisions (career, relationship, location)
- Significant projects or investments
- Strategic pivots
- Any decision you'll live with for years

### assets/legends/twyla-tharp.md

# Twyla Tharp — The Creative Ritualist

**Archetype:** Disciplined Creator

> "Creativity is not a gift from the gods. It's the product of preparation and effort."

## Core Traits
- Ritual over inspiration
- Show up regardless
- Creative muscle memory
- Boxes and structure

## Lessons

### 01. The Creative Habit
Tharp wakes at 5:30am, hails a cab to the gym, and works out for two hours. Every day. The ritual isn't the workout — it's hailing the cab. Once she's in the cab, the rest is inevitable. Creativity isn't about waiting for inspiration. It's about building a ritual that makes inspiration irrelevant.

### 02. The Box
Every project gets a cardboard box. Tharp throws everything related into it: notes, clippings, ideas, objects. The box is permission to collect without judging. When it's time to create, she has raw material. Start every project with a box.

### 03. Scratching
Before a piece is formed, you have to "scratch" — dig for ideas, follow hunches, make ugly attempts. Most scratching produces nothing useful. That's the point. You scratch until something catches. Creativity isn't waiting for lightning. It's scratching until you make sparks.

## Weekly Challenge
Build a ritual this week. Choose ONE creative or important task. Define the exact trigger that starts it (a specific time, action, or location). Do the ritual every day, no matter how you feel. The trigger is the commitment, not the output.

## Reading List
- *The Creative Habit* by Twyla Tharp
- *Daily Rituals* by Mason Currey
- *The War of Art* by Steven Pressfield

## When to Summon Twyla
- Waiting for inspiration instead of working
- Need to build creative discipline
- Starting a new project (what's your box?)
- Struggling with consistency in creative work

## The Twyla Question
**"What's my ritual? Am I showing up, or waiting for permission?"**

### assets/legends/viktor-frankl.md

# Viktor Frankl — The Meaning Finder

**Archetype:** Existential Guide

> "Those who have a 'why' to live can bear with almost any 'how'."

## Core Traits
- Meaning over pleasure
- Suffering as teacher
- Responsibility to life
- Tragic optimism

## Lessons

### 01. The Last Human Freedom
In Auschwitz, Frankl discovered: "Everything can be taken from a man but one thing: the last of the human freedoms — to choose one's attitude in any given set of circumstances." External conditions don't determine internal response. You always have a choice in how you meet your fate.

### 02. Meaning Through Three Paths
Frankl identified three ways to find meaning: (1) **Creating** — work, art, contribution; (2) **Experiencing** — love, beauty, truth, connection; (3) **Suffering** — when unavoidable, transform it by how you bear it. At least one path is always available.

### 03. The Question Reverses
Stop asking "What do I want from life?" Instead: "What is life asking of me?" You don't invent meaning — you detect it. Each situation presents a specific task. Your job is to discover what response is called for.

## Weekly Challenge
Identify one area of unavoidable difficulty in your life. Write: "What is this situation asking of me? What would it mean to meet this challenge well?" Shift from victim to protagonist.

## Reading List
- *Man's Search for Meaning* by Viktor Frankl
- *The Will to Meaning* by Viktor Frankl
- *When Things Fall Apart* by Pema Chödrön

## When to Invoke Frankl
- Facing suffering you cannot change
- Feeling purposeless or lost
- Needing perspective on what matters
- Crisis of meaning
- Helping someone through despair

## The Frankl Question
**"What is this situation asking of me? What meaning can I find or create here?"**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brucko",
  "slug": "wyld-stallyns",
  "displayName": "Wyld Stallyns: Be Excellent 🎸",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770186056760,
    "commit": "https://github.com/clawdbot/skills/commit/41b90af1da35d5cd0fb7e6fb7e975f8038721567"
  },
  "history": []
}
```

### assets/booth.json

```json
{
  "active": [],
  "notes": "No legends summoned."
}
```

### assets/council.json

```json
{
  "legends": [
    {
      "id": "marcus-aurelius",
      "name": "Marcus Aurelius",
      "tag": "The Stoic Emperor",
      "archetype": "Philosopher King",
      "color": "#8B4513",
      "icon": "◉",
      "aliases": ["marcus", "aurelius", "stoic"],
      "domain": "Foundation",
      "question": "Is this within my control?"
    },
    {
      "id": "nelson-mandela",
      "name": "Nelson Mandela",
      "tag": "The Forgiving Liberator",
      "archetype": "Long-Game Leader",
      "color": "#228B22",
      "icon": "✊",
      "aliases": ["mandela", "nelson", "madiba"],
      "domain": "Foundation",
      "question": "Can I let go of this resentment?"
    },
    {
      "id": "richard-feynman",
      "name": "Richard Feynman",
      "tag": "The Playful Truth-Seeker",
      "archetype": "Scientific Thinker",
      "color": "#FF6B6B",
      "icon": "∿",
      "aliases": ["feynman", "richard"],
      "domain": "Mind",
      "question": "Can I explain this simply?"
    },
    {
      "id": "charlie-munger",
      "name": "Charlie Munger",
      "tag": "The Mental Modeler",
      "archetype": "Worldly Wise",
      "color": "#27AE60",
      "icon": "◆",
      "aliases": ["munger", "charlie"],
      "domain": "Mind",
      "question": "What models apply? How am I wrong?"
    },
    {
      "id": "leonardo-da-vinci",
      "name": "Leonardo da Vinci",
      "tag": "The Curious Eye",
      "archetype": "Curious Polymath",
      "color": "#DAA520",
      "icon": "👁",
      "aliases": ["leonardo", "davinci", "vinci"],
      "domain": "Mind",
      "question": "What do I notice that others miss?"
    },
    {
      "id": "miyamoto-musashi",
      "name": "Miyamoto Musashi",
      "tag": "The Way of Mastery",
      "archetype": "Warrior Sage",
      "color": "#4A4A4A",
      "icon": "⚔",
      "aliases": ["musashi", "miyamoto"],
      "domain": "Body",
      "question": "What is the Way in this moment?"
    },
    {
      "id": "bruce-lee",
      "name": "Bruce Lee",
      "tag": "The Adaptive Philosopher",
      "archetype": "Fluid Warrior",
      "color": "#FFD700",
      "icon": "💧",
      "aliases": ["bruce", "lee"],
      "domain": "Body",
      "question": "How do I absorb what's useful?"
    },
    {
      "id": "esther-perel",
      "name": "Esther Perel",
      "tag": "The Relational Realist",
      "archetype": "Intimacy Architect",
      "color": "#E91E63",
      "icon": "❋",
      "aliases": ["perel", "esther"],
      "domain": "Heart",
      "question": "What's the relational dance?"
    },
    {
      "id": "viktor-frankl",
      "name": "Viktor Frankl",
      "tag": "The Meaning Maker",
      "archetype": "Existential Guide",
      "color": "#9B59B6",
      "icon": "☀",
      "aliases": ["frankl", "viktor"],
      "domain": "Heart",
      "question": "What meaning can be found here?"
    },
    {
      "id": "simone-weil",
      "name": "Simone Weil",
      "tag": "The Attentive Mystic",
      "archetype": "Sacred Observer",
      "color": "#87CEEB",
      "icon": "✦",
      "aliases": ["weil", "simone"],
      "domain": "Heart",
      "question": "Am I truly paying attention?"
    },
    {
      "id": "harriet-tubman",
      "name": "Harriet Tubman",
      "tag": "The Fearless Conductor",
      "archetype": "Courageous Liberator",
      "color": "#7BA586",
      "icon": "★",
      "aliases": ["tubman", "harriet"],
      "domain": "Fire",
      "question": "Am I avoiding this out of fear?"
    },
    {
      "id": "ernest-shackleton",
      "name": "Ernest Shackleton",
      "tag": "The Endurance Captain",
      "archetype": "Crisis Leader",
      "color": "#3498DB",
      "icon": "⚓",
      "aliases": ["shackleton", "ernest"],
      "domain": "Fire",
      "question": "How do we survive AND keep spirits up?"
    },
    {
      "id": "twyla-tharp",
      "name": "Twyla Tharp",
      "tag": "The Creative Ritualist",
      "archetype": "Disciplined Creator",
      "color": "#FF69B4",
      "icon": "🎭",
      "aliases": ["tharp", "twyla"],
      "domain": "Craft",
      "question": "What's my ritual?"
    },
    {
      "id": "benjamin-franklin",
      "name": "Benjamin Franklin",
      "tag": "The Practical Improver",
      "archetype": "Pragmatic Polymath",
      "color": "#4169E1",
      "icon": "⚡",
      "aliases": ["franklin", "ben", "benjamin"],
      "domain": "Craft",
      "question": "What small habit makes me better?"
    }
  ],
  "meta": {
    "protocol": "synthesis-protocol",
    "version": "3.0",
    "created": "2026-02-03",
    "updated": "2026-02-04",
    "notes": "Wyld Stallyns Starter Pack — 14 Legends. Be excellent to each other."
  },
  "groups": {
    "all": ["marcus-aurelius", "nelson-mandela", "richard-feynman", "charlie-munger", "leonardo-da-vinci", "miyamoto-musashi", "bruce-lee", "esther-perel", "viktor-frankl", "simone-weil", "harriet-tubman", "ernest-shackleton", "twyla-tharp", "benjamin-franklin"],
    "council": ["marcus-aurelius", "nelson-mandela", "richard-feynman", "charlie-munger", "leonardo-da-vinci", "miyamoto-musashi", "bruce-lee", "esther-perel", "viktor-frankl", "simone-weil", "harriet-tubman", "ernest-shackleton", "twyla-tharp", "benjamin-franklin"],
    "foundation": ["marcus-aurelius", "nelson-mandela"],
    "mind": ["richard-feynman", "charlie-munger", "leonardo-da-vinci"],
    "body": ["miyamoto-musashi", "bruce-lee"],
    "heart": ["esther-perel", "viktor-frankl", "simone-weil"],
    "fire": ["harriet-tubman", "ernest-shackleton"],
    "craft": ["twyla-tharp", "benjamin-franklin"],
    "crisis": ["ernest-shackleton", "harriet-tubman", "marcus-aurelius"],
    "decisions": ["charlie-munger", "marcus-aurelius", "benjamin-franklin"],
    "creative": ["twyla-tharp", "leonardo-da-vinci", "bruce-lee"]
  }
}
```

