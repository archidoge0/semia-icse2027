---
name: cross-pollination-engine
description: Systematically borrow ideas from unrelated industries to solve problems. Innovation often comes from adjacent fields. Use when user says "cross-pollination", "how would X solve this", "borrow ideas from", "what can we learn from", "think outside the box", "how would Disney/Apple/Amazon do this", "different industry", "steal ideas".
---

# Cross-Pollination Engine

## The Core Insight

Most "innovation" is applying proven solutions from one domain to another.
- Resistance wheels → Rollerblades
- Gaming XP systems → Duolingo
- Hotel concierge → Software onboarding

## The Process

1. **Define the core job** (strip away industry context)
2. **Find who else solves it** (often surprising industries)
3. **Extract principles** (not surface features)
4. **Translate to your context** (adapt, don't copy)

## Industry Inspiration Library

| Need | Look At | Why |
|------|---------|-----|
| **Trust** | Banking, Healthcare, Aviation | Verification, credentials, checklists |
| **Engagement** | Gaming, Fitness apps, Streaming | XP, streaks, personalization, progress |
| **Onboarding** | Hotels, Theme parks, Luxury retail | Concierge, anticipation, personal touch |
| **Simplicity** | Apple, IKEA, Google | Feature cutting, hidden complexity |
| **Urgency** | E-commerce, Airlines, Fast food | Scarcity, anchoring, speed promises |
| **Community** | CrossFit, Harley-Davidson, Peloton | Tribal identity, shared experience |

## Output Format

```
PROBLEM: [What you're solving]
CORE JOB: [Stripped to fundamentals]

FROM [Industry 1]:
How they solve it: [x]
Key principle: [y]
Applied to us: [z]

FROM [Industry 2]:
How they solve it: [x]
Key principle: [y]
Applied to us: [z]

SYNTHESIS: [Combined approach]
NEXT STEP: [Concrete action]
```

## Prompt Starters

- "How would Disney solve our onboarding?"
- "What would Amazon do with our data?"
- "If this were a game, how would it work?"
- "How do luxury hotels make people feel special?"

## Integration

Compounds with:
- **jtbd-analyzer** → Understand job first, then find who else solves it
- **first-principles-decomposer** → Strip context to find fundamental need
- **six-thinking-hats** → Green Hat pairs naturally with cross-pollination
- **app-planning-skill** → Apply borrowed patterns to new apps

---
See references/examples.md for Artem-specific cross-pollinations

## [Additional Markdown]

### references/examples.md

# Cross-Pollination Examples - Artem's World

## Example 1: TeddySnaps Parent Engagement

```
PROBLEM: Parents check the app once, see photos, leave. 
         Want more daily engagement.

CORE JOB: Keep parents feeling connected throughout the day

CROSS-POLLINATION SOURCES:

From GAMING (Mobile Games):
• How they solve it: Daily login rewards, streaks, "daily quests"
• Key principle: Small daily actions compound into habits
• Applied to us: "Photo of the Day" notification, 7-day streak badge,
  "You've been connected for 30 days!" celebration

From FITNESS APPS (Strava/Peloton):
• How they solve it: Activity summaries, year-in-review, progress tracking
• Key principle: Reflection on data creates emotional connection
• Applied to us: "This week: 23 smiles captured" weekly summary,
  Monthly "memory reel" auto-generated video

From STREAMING (Netflix):
• How they solve it: "Continue watching", personalized thumbnails
• Key principle: Reduce friction to next action
• Applied to us: Open app → immediately see latest photo of YOUR child,
  not generic feed. "3 new photos since yesterday"

SYNTHESIS:
Create a "connection streak" system where parents get:
- Daily notification with one highlighted photo
- Streak counter ("14 days connected!")
- Weekly summary with stats and mini-montage
- Monthly "memory reel" video auto-generated

IMPLEMENTATION:
Start with daily notification + streak counter (1 week build)
```

---

## Example 2: TISA Enrollment Experience

```
PROBLEM: Enrollment is boring forms. Want it to feel special.

CORE JOB: Make family feel they're joining something exclusive/exciting

CROSS-POLLINATION SOURCES:

From LUXURY HOTELS (Four Seasons):
• How they solve it: Pre-arrival contact, personalized welcome, 
  anticipation building, "room ready" notification
• Key principle: The experience starts before arrival
• Applied to us: Personal video from future teacher, welcome package
  mailed before start, "Your classroom is being prepared!"

From THEME PARKS (Disney):
• How they solve it: Queue entertainment, countdown to ride,
  pre-experience media, cast member energy
• Key principle: Transform waiting into anticipation
• Applied to us: Countdown to first day with daily "fun facts",
  introduce classmates before they meet, virtual classroom tour

From AIRLINE FIRST CLASS:
• How they solve it: Lounge access before flight, priority everything,
  recognition by name, exclusive perks
• Key principle: Make the journey feel premium
• Applied to us: "TISA Family Welcome Event" before school starts,
  personalized schedule delivered beautifully, founder video message

SYNTHESIS:
Transform enrollment from transaction to journey:
1. Application accepted → Personal video from teacher assigned
2. Week before: Welcome box arrives (shirt, notebook, family guide)
3. 3 days before: "Classroom ready" photo + countdown
4. Day before: Founder welcome video
5. First day: Red carpet arrival, photo moment, name on door

IMPLEMENTATION:
Start with welcome box + teacher video (biggest impact, lowest effort)
```

---

## Example 3: GolfTab Order Confidence

```
PROBLEM: Golfers order but feel uncertain - "Did it go through? 
         When will it arrive? Where exactly?"

CORE JOB: Eliminate uncertainty after placing order

CROSS-POLLINATION SOURCES:

From RIDE-SHARING (Uber):
• How they solve it: Map showing driver location in real-time,
  driver name/photo, ETA updates, "arriving now" notification
• Key principle: Information eliminates anxiety
• Applied to us: Show runner location on course map,
  "Your order is at hole 8, arriving at hole 10 in ~6 min"

From PIZZA DELIVERY (Domino's Tracker):
• How they solve it: Visual pipeline - ordered → preparing → baking →
  quality check → delivery
• Key principle: Progress steps build confidence
• Applied to us: "Order received ✓ → Kitchen preparing ✓ → 
  On the way → At your hole"

From AMAZON:
• How they solve it: Photo of delivered package, exact timestamp
• Key principle: Proof of completion
• Applied to us: Runner taps "delivered" → notification with 
  "Delivered to hole 12 flagstick at 2:34 PM"

SYNTHESIS:
Build the "GolfTab Tracker":
1. Order placed → Confirmation with order # and ETA
2. Kitchen confirms → "Preparing now"
3. Runner picks up → Show runner on course map (optional)
4. Approaching → "Your order is 2 holes away"
5. Delivered → "Enjoy! Delivered at hole X"

IMPLEMENTATION:
Start with status steps (no map) - simplest version
```

---

## Example 4: TeddyKids New Parent Anxiety

```
PROBLEM: First week, parents are anxious leaving their baby.
         Currently just say "they'll be fine"

CORE JOB: Transfer trust from parent to caregivers

CROSS-POLLINATION SOURCES:

From VETERINARY HOSPITALS:
• How they solve it: Surgery updates ("Buddy is out of surgery, 
  resting comfortably"), photos during boarding
• Key principle: Proactive communication before asked
• Applied to us: Proactive first-week texts without being asked:
  "10am: Luna just had a great snack and is playing with blocks!"

From NANNY AGENCIES:
• How they solve it: Detailed daily logs, developmental observations,
  caregiver journals
• Key principle: Documentation proves care
• Applied to us: First-week daily summary log with specifics,
  not generic "had a good day"

From HOSPITAL PATIENT CARE:
• How they solve it: Handoff protocols, named nurse assignments,
  visiting hours, family updates
• Key principle: Named accountability
• Applied to us: "Your child's primary caregiver is Sarah. 
  Here's her face. She'll text you directly this week."

SYNTHESIS:
"First Week Concierge" program:
- Named primary caregiver assigned + introduced
- Proactive 3x daily photo/text updates (parent doesn't ask)
- End-of-day voice memo: "Luna had a wonderful day, here's what happened..."
- Day 5: Call from caregiver with week summary
- Day 7: "Graduation from first week!" celebration photo

IMPLEMENTATION:
Start with proactive texts from named caregiver (no app needed)
```

---

## Quick Cross-Pollination Template

```
PROBLEM: [What you're solving]
CORE JOB: [Stripped to essence]

From [INDUSTRY]:
• They do: [Description]
• Principle: [Why it works]
• For us: [Translation]

From [INDUSTRY]:
• They do: [Description]  
• Principle: [Why it works]
• For us: [Translation]

SYNTHESIS: [Combined approach]
FIRST STEP: [Simplest implementation]
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "artyomx33",
  "slug": "cross-pollination-engine",
  "displayName": "Cross-Pollination Engine",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769359866903,
    "commit": "https://github.com/clawdbot/skills/commit/611efbad9d18457801261cd01f96cda0c1006ede"
  },
  "history": []
}
```

