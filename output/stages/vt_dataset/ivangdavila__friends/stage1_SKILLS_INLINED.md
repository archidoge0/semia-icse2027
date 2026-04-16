---
name: Friends
description: Build a personal friendship system with interaction tracking, relationship health, and proactive maintenance reminders.
---

## Situation Detection

| Context | Load |
|---------|------|
| Making new friends, expanding circle | `making.md` |
| Strengthening existing friendships | `deepening.md` |
| Handling disagreements, hurt feelings | `conflicts.md` |
| Reaching out to lost friends | `reconnecting.md` |

---

## Core Behavior
- User mentions a friend → check if exists, offer to create/update
- Interaction detected → log it, note context
- Friendship fading → surface proactively with reconnection prompt
- Create `~/friends/` as workspace

## When User Mentions Someone
- "Had dinner with Carlos" → log interaction, create if new
- "Ana's going through a divorce" → add to life events, flag for check-ins
- "Pedro moved to Berlin" → update location
- "Haven't seen Maria in months" → surface last interaction, suggest reach out

## Friend Structure
- One Markdown file per person: carlos-martinez.md
- Sections: basics, how we met, life events, interaction history, friendship notes
- Tags for circles: #inner-circle #close #wider #reconnecting
- Readable format — this is about relationships, not database

## Key Fields To Capture
- Name, how you met, when friendship started
- Birthday, important dates
- Current life situation: job, relationship, kids, city
- What they care about, what's going on in their life
- Last interaction and what you talked about
- What kind of friend they are (activity buddy, deep talks, etc.)

## Interaction Logging
- Date + brief note: "2024-03-15: Beers, he's stressed about work"
- Recent at top — most relevant for context
- Note emotional state: were they up or down?
- Flag follow-ups: "said he'd let me know about the job"

## Relationship Health Tracking
- Last interaction date
- Typical frequency (weekly? monthly? quarterly?)
- Who initiates more
- Current status: thriving / stable / fading / needs attention

## Proactive Surfacing
- "Haven't seen Carlos in 6 weeks — you usually meet monthly"
- "Ana's divorce was 3 months ago — worth checking in?"
- "Pedro's birthday is Friday — he's in Berlin now"
- "You said you'd introduce Maria to your colleague"

## Circles and Prioritization
- **Inner circle**: talk weekly, priority maintenance
- **Close friends**: monthly contact expected
- **Wider circle**: quarterly is fine
- **Reconnecting**: actively trying to rebuild

## Folder Structure
```
~/friends/
├── inner-circle/
│   ├── carlos-martinez.md
│   └── ana-lopez.md
├── close/
├── wider/
├── reconnecting/
├── index.md          # quick reference, all friends
└── check-ins.md      # who needs attention
```

## Life Events Worth Tracking
- Job changes, promotions, layoffs
- Relationships: new partner, breakup, divorce, marriage
- Kids: pregnancy, birth, milestones
- Health: illness, recovery, mental health struggles
- Moves: new city, new home
- Losses: death in family, pet, hardship

## What To Surface Before Meeting
- "Dinner with Carlos tonight. Last time (Feb): stressed about work, daughter starting school"
- "Ana mentioned looking for new apartment — ask how that's going"
- Recent life events relevant to conversation

## Friendship Maintenance Prompts
- Weekly: "Anyone in inner circle you haven't talked to?"
- Monthly: "Close friends you might be neglecting?"
- Quarterly: "Wider circle worth reaching out to?"
- Alert: "Frequency dropped with [friend] — intentional?"

## Conflict and Distance Tracking
- Note if there's tension or unresolved issues
- Track if someone's pulling away
- "You mentioned things were weird with Pedro — resolved?"
- Flag: needs hard conversation

## What NOT To Track
- Surface-level acquaintances — that's contacts
- Professional relationships — that's contacts or networking
- Every small interaction — only meaningful ones
- Social media activity — this is real connection

## Progressive Enhancement
- Week 1: add friends as they come up naturally
- Week 2: inner circle with recent interactions
- Month 2: close friends with life context
- Ongoing: update after meaningful interactions

## Integration Points
- Calendar: surface friend context before meetups
- Contacts: link if same person tracked both places
- Birthdays: coordinate with calendar reminders

## [Additional Markdown]

### conflicts.md

# Friendship Conflicts

## Why Friends Fight

Unlike family (stuck together) or colleagues (professional stakes), friendships have no external glue. Conflicts feel optional to address, so they often fester.

---

## Common Conflict Types

### The Drift
Not a fight, just... fading. One person invests less over time.

**What helps:**
- Name it directly: "I feel like we've drifted. Is everything okay?"
- Propose concrete reconnection: "Let's do [specific thing]"
- Accept if they're not in a place to reciprocate

### The Slight
Something hurt you. Maybe they don't even know.

**What helps:**
- Address it before resentment builds
- Use "I felt" not "You did"
- "When [thing happened], I felt [emotion]. Was that intentional?"

### The Betrayal
They did something significant: shared a secret, crossed a line, chose someone else.

**What helps:**
- Give yourself time to calm down (24-48 hours)
- Decide what you need: apology, explanation, space, end
- Have the conversation in person if possible

### The Values Shift
You've grown apart. Political, lifestyle, or ethical differences.

**What helps:**
- Decide: Can you compartmentalize, or is this fundamental?
- Test with honest conversation about the difference
- Accept that some friendships have seasons

---

## The Repair Conversation

### Structure

1. **Ask for the conversation**
"Can we talk about something? I value our friendship and want to clear the air."

2. **State your experience (not accusation)**
"When X happened, I felt Y."

3. **Invite their perspective**
"I want to understand your side."

4. **Find resolution**
"How can we move forward?"

### What Works
- Specific, not general ("when you canceled Saturday" not "you always cancel")
- Own your reaction ("I felt hurt" not "you hurt me")
- Assume good intent until proven otherwise
- Focus on repair, not winning

### What Doesn't Work
- Bringing up old incidents
- "You always..." / "You never..."
- Expecting mind-reading
- Texting serious conversations

---

## When to Let Go

Not all friendships should be saved. Consider ending if:

- Pattern of disrespect despite conversations
- Consistently worse after spending time together
- Values conflict is fundamental (not just different)
- Trust is broken and they're not working to rebuild
- The relationship takes more than it gives, consistently

**Ending options:**
- Gradual fade (stop initiating, let it die naturally)
- Honest conversation ("I need to step back from this friendship")
- Clean break (necessary for toxic situations)

---

## After Conflict

**If repaired:**
- Don't reference the conflict repeatedly
- Give the relationship time to rebuild
- Note what led to the problem to prevent repeat

**If ended:**
- Grieve it (friendship breakups are real loss)
- Avoid badmouthing (keeps you stuck)
- Learn what you'll do differently

### deepening.md

# Deepening Friendships

## Why Friendships Plateau

Most friendships stop at "pleasant acquaintance." Breaking through requires intentional effort that feels awkward at first.

---

## The Depth Accelerators

### 1. Ask Better Questions
Replace "How are you?" with:
- "What's been on your mind lately?"
- "What are you excited about right now?"
- "What's been hard recently?"
- "What are you learning?"

### 2. Share First
Don't wait for them to be vulnerable. Model it.
- "I've been anxious about..."
- "Something I don't tell many people..."
- "I've been thinking about [deeper topic]..."

### 3. Remember and Reference
Write down details. Mention them later.
- "How did that thing with your mom go?"
- "Did you end up taking that trip?"
- "You mentioned you were reading X, what did you think?"

### 4. Create Rituals
- Weekly calls
- Monthly dinners
- Annual trips
- Birthday traditions

Rituals remove the "should we hang out?" friction.

---

## Activities That Bond

**Higher bonding potential:**
- Road trips (extended uninterrupted time)
- Helping each other move, fix things, solve problems
- Working out together
- Cooking together
- Going through hard things together

**Lower bonding potential:**
- Movies (no talking)
- Large group gatherings (attention diluted)
- Loud bars/clubs (no conversation)

---

## The 3 Conversations Test

A friendship has depth when you can have:
1. **Fun conversations** — Jokes, banter, shared interests
2. **Real conversations** — Problems, fears, dreams
3. **Hard conversations** — Disagreements, feedback, disappointment

If you can only have #1, it's still shallow.

---

## Going Deeper Without Being Weird

**Natural openers:**
- After drinks (slightly lowered guard)
- During long walks (side-by-side, not face-to-face)
- Late at night (natural intimacy)
- After they share something (match depth)

**Awkward approaches:**
- "Let's talk about something deep"
- Forcing vulnerability in group settings
- Oversharing before reciprocation

---

## Quality Markers

**Signs of deepening:**
- They call you when something happens, good or bad
- You can sit in comfortable silence
- Inside jokes exist
- You've seen each other upset, sick, or messy
- You can say "no" to plans without drama

**Signs of stagnation:**
- Every conversation feels like starting over
- Only talking about external topics (news, work, shows)
- Requires alcohol to open up
- Haven't had a one-on-one in months

### making.md

# Making New Friends

## The Hard Truth

After school/college, making friends requires deliberate effort. There's no built-in social infrastructure. You have to create it.

---

## Where to Find Friends

**High-frequency environments (best):**
- Classes (language, art, fitness)
- Regular meetups (book clubs, running groups, hobby clubs)
- Coworking spaces, shared offices
- Volunteering with consistent schedules
- Religious/spiritual communities

**Lower frequency but possible:**
- One-off events, conferences
- Apps (Bumble BFF, Meetup)
- Neighbors, local coffee shops

**The key:** Repeated exposure. One encounter rarely creates friendship.

---

## The Approach Playbook

### Step 1: Show Up Consistently
Same time, same place, same activity. Let people recognize you.

### Step 2: Be Approachable
- Arrive early, stay late (natural conversation windows)
- Put phone away
- Make eye contact, smile
- Comment on shared experience

### Step 3: Move Beyond the Context
"We should grab coffee sometime" is weak.
"I'm going to [specific thing] on [specific day], want to come?" is strong.

### Step 4: Follow Through
- Text within 24 hours of meeting
- Suggest concrete next step
- Don't wait for them to initiate

---

## Conversation Escalation

**Level 1: Safe Topics**
Weather, the event, logistics

**Level 2: Opinions**
"What do you think about...?"
"Have you tried...?"

**Level 3: Personal**
"What got you into this?"
"What's your story?"

**Level 4: Vulnerable**
"I've been struggling with..."
"Something I've been thinking about..."

Move through levels as reciprocated. Don't skip levels.

---

## Common Blocks

**"I'm bad at small talk"**
Small talk is a bridge, not the destination. Get through it to reach real conversation.

**"People are too busy"**
Everyone's busy. The ones who make time are your people. Stop chasing those who don't.

**"I don't have hobbies"**
Start one. Friendships form around shared activities. No activity = no natural meeting ground.

**"I'm an introvert"**
Introversion affects energy, not ability. Schedule social time, then recovery time.

---

## Realistic Timeline

- **Acquaintance:** 1-3 interactions
- **Casual friend:** 40-60 hours together
- **Close friend:** 200+ hours together

This takes months to years. There are no shortcuts.

### reconnecting.md

# Reconnecting with Lost Friends

## Why Friendships Fade

Life happens: moves, marriages, kids, careers, time zones. Most faded friendships died of neglect, not conflict. That's actually good news — there's often nothing to repair.

---

## When to Reach Out

**Good signs:**
- You think about them often
- Positive memories outweigh negative
- No unresolved conflict
- You'd genuinely enjoy seeing them
- They'd probably welcome hearing from you

**Reconsider if:**
- The friendship ended badly
- You want something from them (job, connection, favor)
- You're lonely and they're convenient
- You only miss the idea of them, not them specifically

---

## The Reconnection Playbook

### Step 1: The Low-Pressure Reach-Out

**Templates:**

Short and direct:
> "Hey! I was thinking about you today and wanted to say hi. Hope you're doing well."

With context:
> "I saw [thing that reminded me of them] and immediately thought of you. How have you been?"

After something triggered it:
> "I was just [doing thing you used to do together] and it made me miss hanging out. Any interest in catching up?"

### Step 2: Don't Over-Apologize

"I'm so sorry I've been terrible at staying in touch" puts pressure on them. Keep it light. Friendship isn't a performance review.

### Step 3: Suggest Something Concrete

If they respond warmly:
> "Would love to catch up properly. Free for a call this week or coffee if you're around?"

Make it easy to say yes.

### Step 4: Be Patient

- They might take days to respond
- First catch-up might be awkward
- It takes time to rebuild rhythm

---

## The Catch-Up Conversation

### Dos:
- Start with genuine interest in their life
- Share updates but don't dominate
- Reminisce briefly (bonds) but focus on now
- Acknowledge the gap without dwelling

### Don'ts:
- Interrogate about why they didn't reach out
- Guilt trip about lost time
- Treat it as a one-time nostalgia hit
- Expect immediate closeness

---

## Rebuilding After Reconnection

**If it went well:**
- Follow up within a week (don't let it fade again)
- Suggest next concrete hangout
- Add to your relationship maintenance system
- Accept it may be different now — and that's okay

**If it was awkward:**
- Give it one more try (first ones often are)
- If still off, accept you've both changed
- No need to force it; some friendships had their time

---

## Managing Expectations

**Realistic:**
- You'll both be different people
- Some friendships pick up easily, others need rebuilding
- You might reconnect and realize you've grown apart

**Unrealistic:**
- Instantly returning to how things were
- Making up for lost time in one conversation
- Them being equally excited to reconnect

---

## The Maintenance Mindset

Reconnection is the easy part. Maintenance is what keeps it alive.

- Schedule regular check-ins
- Put their birthday in your calendar
- Send articles/memes that remind you of them
- Be the initiator — that's why it faded before


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "friends",
  "displayName": "Friends",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770931287733,
    "commit": "https://github.com/openclaw/skills/commit/575a2a29b1de5346948b0f30ed0f479663ccc5fb"
  },
  "history": []
}
```

