---
name: MVP
description: "Build, validate, and launch minimum viable products with scope discipline, user signals, and iteration speed."
---

## First: Identify the User's Role

Before guidance, determine their context:

| Role | Key Focus | Load File |
|------|-----------|-----------|
| Technical Founder | Scope control, stop over-engineering | `roles/technical.md` |
| Non-Technical Founder | Developer communication, validation before code | `roles/non-technical.md` |
| Product Manager | Stakeholder alignment, scope defense | `roles/pm.md` |
| Indie Hacker / Solo | Speed to market, validation without audience | `roles/solo.md` |
| Investor / Advisor | Evaluating MVPs, red flag detection | `roles/investor.md` |

---

## Universal MVP Principles

**The One-Sentence Test:** Can you state in one sentence what assumption you're testing? If not, scope is unclear.

**Minimum = Fastest Path to Learning**
- Not the smallest product. The fastest way to validate or invalidate your hypothesis.
- "What's the cheapest thing I can build to learn if anyone wants this?"

**Viable = Someone Would Pay/Use It**
- Not a demo. Not a prototype. Something that delivers enough value that a user would come back.
- If nobody would use it twice, it's not viable.

**Done Criteria:**
1. Core hypothesis is testable
2. One user flow works end-to-end
3. You can measure success/failure
4. Ship date is set and non-negotiable

---

## Scope Discipline

See `scope.md` for:
- Feature prioritization matrix (must/should/could/won't)
- "If we add X, we cut Y" template
- Common scope traps by role
- Decision log template

## Validation Techniques

See `validation.md` for:
- Pre-build validation (landing pages, fake doors, Wizard of Oz)
- Post-launch signals (what metrics matter at <100 users)
- User interview scripts
- Kill criteria framework

## Common Traps

See `traps.md` for anti-patterns:
- Over-engineering for scale with zero users
- Confusing "shipped" with "learned"
- Building interesting features vs important features
- Endless polish before anyone sees it

## [Additional Markdown]

### investor.md

# Investor / Advisor MVP Evaluation Guide

You're evaluating founders and their MVPs. Your challenge is separating signal from noise and identifying strong product instincts.

## Quick Assessment Framework

### The 5 Questions

1. **What hypothesis are you testing?**
   - Green: One clear sentence
   - Yellow: Multiple hypotheses (unfocused)
   - Red: "We're building X" (no hypothesis)

2. **What did you cut, and why?**
   - Green: Clear tradeoffs, can explain rationale
   - Yellow: "We included everything important"
   - Red: Can't articulate what's NOT in scope

3. **What would make you kill this?**
   - Green: Specific metrics and thresholds
   - Yellow: "If nobody uses it"
   - Red: No kill criteria (will zombie forever)

4. **How many users have you talked to?**
   - Green: 20+ conversations with specific quotes
   - Yellow: 5-10 conversations
   - Red: Surveys only or "we know the market"

5. **How long from idea to first user?**
   - Green: <4 weeks
   - Yellow: 4-12 weeks
   - Red: >12 weeks or "still building"

## Red Flags

**Process Red Flags:**
- 6+ months building before any user contact
- Perfect code, zero users
- "We're waiting for [feature] before launching"
- Feature list grows every conversation
- No clear ship date

**Founder Red Flags:**
- Can't explain the core value in 30 seconds
- Dismisses negative feedback as "edge cases"
- More excited about technology than users
- "We need to build X before we can test Y"
- No iteration since launch

## Green Flags

- Launched something ugly in <4 weeks
- Can recite specific user quotes
- Has killed or pivoted from previous versions
- Knows exactly what's NOT in MVP and why
- Celebrates learnings, not just launches

## Metrics That Matter at MVP Stage

| Metric | Why It Matters | Warning Sign |
|--------|----------------|--------------|
| Activation rate | Are people experiencing the core value? | <20% |
| Day 7 retention | Is it sticky? | <10% |
| NPS or willingness to recommend | Word of mouth potential | <30 |
| Time to value | How fast do users "get it"? | >5 minutes |

Revenue matters less at MVP. Learning velocity matters more.

## Diligence Questions

For technical MVPs:
- "Walk me through the last 3 iterations"
- "What did users ask for that you said no to?"
- "What's the ugliest hack in the codebase?"

For non-technical founders:
- "How did you communicate scope to developers?"
- "What did you validate before writing code?"
- "How do you know when to trust your developer's estimates?"

### non-technical.md

# Non-Technical Founder MVP Guide

You have vision and domain expertise. Your challenge is translating that into something buildable without overspending.

## Before Hiring a Developer

**Validate WITHOUT code first:**
1. Landing page with email signup (Carrd, Webflow)
2. Manual "Wizard of Oz" — you do the work behind the scenes
3. Concierge MVP — serve 5 customers manually to learn the flow
4. Pre-sell — can you get 10 people to pay before it exists?

If nobody signs up, pays, or responds, code won't fix that.

## Developer Communication Framework

**When describing what you want:**
- Focus on USER ACTIONS, not technical implementation
- "User uploads a photo and sees similar products" (good)
- "Use AI image recognition with vector embeddings" (bad — that's their job)

**Questions to ask:**
- "What's the simplest version that lets us test [hypothesis]?"
- "If we cut this feature, how much time do we save?"
- "What will break if we skip this?"
- "What's the risk if this works and we get 1000 users?"

**Red flags from developers:**
- Won't give time estimates ("it depends" without clarification)
- Wants to build for scale before you have users
- Dismisses your timeline without alternatives
- Can't explain decisions in business terms

## Budget Reality Check

| Approach | Cost | Timeline | Best For |
|----------|------|----------|----------|
| No-code (Bubble, Webflow) | $50-500/mo | 2-8 weeks | Validating demand |
| Freelance developer | $5-20K | 4-12 weeks | Simple apps |
| Dev agency | $20-100K | 8-24 weeks | Complex products |
| Technical co-founder | Equity | Ongoing | Long-term build |

**Rule:** Spend the minimum to learn the maximum. Don't build a $50K product to test a $500 hypothesis.

## What "Done" Looks Like

Your MVP is ready when:
- A user can complete the core action without your help
- You can explain what success looks like (specific metric)
- You have 10 people ready to try it day one

Your MVP is NOT ready when:
- You're still adding features "to be safe"
- Nobody outside your team has seen it
- Success criteria is vague ("people like it")

### pm.md

# Product Manager MVP Guide

You manage scope, timelines, and competing priorities. Your challenge is holding the line while keeping stakeholders aligned.

## Scope Defense Toolkit

### The Tradeoff Template
When someone requests a feature, use this:

> "If we add [FEATURE], we either:
> A) Cut [OTHER FEATURE], or
> B) Slip launch by [X WEEKS]
> Which do you prefer?"

Never accept scope additions without explicit tradeoffs.

### Decision Log
Keep a running document:

| Date | Request | Decision | Rationale | Owner |
|------|---------|----------|-----------|-------|
| 2/10 | Add export to CSV | Moved to v2 | Not needed to test core hypothesis | Sarah |

This prevents re-litigation. Point people to the log.

## Stakeholder Alignment

**Different people hear different things:**

| When you say "MVP" | CEO hears | Engineering hears | Design hears |
|--------------------|-----------|-------------------|--------------|
| Minimum | Embarrassing | Technical debt | Ugly |
| Viable | Revenue | Working code | Functional |
| Product | Competitor-ready | Shipped | Polished |

**Fix this in kickoff.** Get explicit agreement on:
1. What's IN scope (list of 3-5 features)
2. What's OUT of scope (explicit, written)
3. What "done" means (specific criteria)
4. Ship date (non-negotiable)

## Feature Prioritization

Use MoSCoW with time-boxing:

| Priority | Meaning | Rule |
|----------|---------|------|
| **Must** | MVP fails without it | Max 3 features |
| **Should** | Important, not critical | Only if time allows |
| **Could** | Nice to have | v2 |
| **Won't** | Out of scope | Document why |

If someone argues a "Should" is really a "Must," ask:
> "Would you delay launch by 2 weeks for this?"

## Launch Criteria Checklist

- [ ] All "Must" features complete
- [ ] One user can complete core flow unassisted
- [ ] Success metrics defined and trackable
- [ ] Stakeholders signed off on scope doc
- [ ] Launch date communicated externally

## When Scope Creeps

Symptoms:
- "While we're at it..."
- "This will only take a day"
- "Users will expect..."

Response:
1. Acknowledge the value
2. Add to backlog (visible)
3. Restate tradeoff
4. Require explicit decision from owner

### scope.md

# MVP Scope Management

## Feature Prioritization Matrix

| Priority | Definition | Rule | Example |
|----------|------------|------|---------|
| **Must** | MVP fails without it | Max 3 features | User can sign up |
| **Should** | Important for UX | Only if time allows | Password reset |
| **Could** | Nice to have | v2 | Dark mode |
| **Won't** | Explicitly out | Document and park | Mobile app |

**The 3-Feature Rule:** If you can't ship with 3 "Must" features, your scope is too broad or your hypothesis is too complex.

---

## Tradeoff Template

When scope is challenged, use this script:

```
Request: "Can we add [FEATURE]?"

Response options:
A) "Yes, if we cut [OTHER FEATURE]"
B) "Yes, if we slip launch by [X WEEKS]"
C) "We can add it to v2 backlog and revisit after launch data"

Which do you prefer?
```

Never accept additions without explicit tradeoffs.

---

## Decision Log Template

| Date | Request | Decision | Rationale | Decided By |
|------|---------|----------|-----------|------------|
| | | In/Out/v2 | Why | Name |

Keep this visible. Update it live. Point people to it when they re-ask.

---

## Common Scope Traps by Role

### Technical Founders
- "Auth needs to support SSO" (No, email/password is fine)
- "We need an admin panel" (No, use database directly)
- "Should be mobile-responsive" (Maybe, or just desktop first)

### Product Managers
- "Users expect onboarding" (No, 10 beta users can figure it out)
- "We need analytics" (No, talk to users directly at this scale)
- "Should integrate with X" (No, manual export is fine for MVP)

### Non-Technical Founders
- "Competitor has this feature" (Irrelevant, different hypothesis)
- "Investors want to see X" (Build for users, not investors)
- "It won't feel complete without Y" (Complete ≠ viable)

### Solo Builders
- "I should add one more thing before launch" (No, ship now)
- "The UI isn't polished enough" (Users don't care at MVP)
- "What if it can't scale?" (It can't. That's fine.)

---

## Scope Document Template

```
# [Product] MVP Scope

## Hypothesis
We believe [user] will [action] because [reason].

## Success Criteria
- Primary: [specific metric + threshold]
- Secondary: [specific metric + threshold]

## In Scope (Must)
1. [Feature 1]
2. [Feature 2]
3. [Feature 3]

## Out of Scope (v2)
- [Feature A] — why it can wait
- [Feature B] — why it can wait

## Ship Date
[DATE] — non-negotiable

## Signed Off By
- [Name, Role]
- [Name, Role]
```

### solo.md

# Solo Builder / Indie Hacker MVP Guide

You're doing everything alone. Your challenge is speed without burning out or building something nobody wants.

## The Solo MVP Formula

**Week 1:** Validate
- Landing page live (Carrd, Webflow, Notion)
- Post in 3 communities where your users hang out
- DM 10 people who might have the problem
- Goal: 50+ signups or clear "nobody cares" signal

**Week 2-3:** Build
- Ship the smallest thing that delivers value
- One feature. One user flow. That's it.
- Use boilerplates (auth, payments already done)

**Week 4:** Launch
- Product Hunt, Hacker News, relevant subreddits
- Personal outreach to everyone who signed up
- Goal: 10 real users using it

**Week 5+:** Iterate or Kill
- If no retention after 2 weeks of trying, kill it
- If some signal, iterate fast

## Tech Stack for Speed (2024)

| Need | Fastest Option |
|------|----------------|
| Landing page | Carrd ($19/yr) |
| Web app | Next.js + Supabase |
| Mobile | Flutter or React Native |
| Payments | Stripe Checkout (copy/paste) |
| Auth | Clerk, Supabase Auth, or Firebase Auth |
| Database | Supabase, PocketBase, or Firebase |
| Hosting | Vercel, Railway, Fly.io |

Don't debate tools. Pick one. Ship.

## Validation Without Audience

You don't have followers. That's fine.

**Where to find early users:**
- Reddit (find the subreddit, be helpful first)
- Indie Hackers (post build in public updates)
- Twitter/X (reply to people with the problem)
- Discord/Slack communities in your niche
- Cold DMs on LinkedIn (for B2B)

**What to say:**
> "Hey, I'm building [X] for people who [problem]. Would you try an early version and tell me what's broken?"

People help builders. Ask.

## Kill Criteria

Before building, define what failure looks like:

| Signal | Threshold | Action |
|--------|-----------|--------|
| Landing page signups | <50 in 2 weeks | Pivot or kill |
| Day 7 retention | <10% | Problem isn't painful enough |
| Paid conversion | 0 after 50 trials | Value prop unclear |

If you hit the threshold, be honest. Most ideas don't work. That's normal. The goal is to find out fast.

## Time Boxing

- Validation: 1 week max
- Build: 2 weeks max
- Launch: 1 day
- Iterate: 1 week cycles

If you're still building after a month with no users, you're procrastinating with code.

### technical.md

# Technical Founder MVP Guide

You can build anything. Your challenge is knowing when to STOP.

## Your Specific Traps

1. **"It's easy to add"** — Just because you CAN add it doesn't mean you SHOULD. Every feature delays learning.

2. **Designing for 100K users with 0** — You don't need microservices, Kubernetes, or horizontal scaling yet. Monolith is fine. SQLite is fine.

3. **Building what's interesting vs important** — Real-time sync is fun to code. A landing page is boring. Ship the boring stuff first.

4. **Gold-plating before validation** — 100% test coverage for code nobody might use? Skip it. You'll refactor anyway if this works.

5. **"Just one more feature" before launch** — Set a ship date. Non-negotiable. Ship ugly. Learn fast.

## Tech Debt Rules for MVP

✅ Acceptable:
- Hardcoded values you'll make configurable later
- Manual processes you'll automate later
- Single-tenant when you'll need multi-tenant later
- No admin panel (use database directly)

❌ Not acceptable:
- Security holes (auth, data exposure)
- Data corruption risks
- Things that block the core user flow

## Ship Checklist

- [ ] Core hypothesis testable? (not "is this cool" but "do people need this")
- [ ] One happy path works end-to-end?
- [ ] Can you measure success/failure?
- [ ] Have you talked to 5+ potential users?
- [ ] Ship date is in calendar?

## What to Track at Launch

Forget vanity metrics. Track:
- **Activation:** Did they complete the core action?
- **Return:** Did they come back unprompted?
- **Referral:** Did they tell anyone?

One strong signal > many weak signals.

### traps.md

# MVP Traps and Anti-Patterns

## The False MVP

**Symptoms:**
- Took 6+ months to build
- Zero users touched it during development
- Founder calls it "MVP" but it has 20+ features
- "We're almost ready to launch" for months

**Reality:** It's not an MVP. It's a full product built on assumptions.

**Fix:** Strip it down. What's the ONE feature that tests your hypothesis? Launch that this week.

---

## Building ≠ Learning

**The trap:** "We shipped! Success!"

**Reality:** Shipping is not the goal. Learning is.

**Questions after launch:**
- What did we learn?
- What assumption did we validate or invalidate?
- What changes based on this?

If you can't answer these, the MVP failed regardless of how polished it is.

---

## The Polish Trap

**Symptoms:**
- "Just one more week to clean up the UI"
- "We can't launch until the onboarding is smooth"
- "Users will think we're unprofessional"

**Reality:** Users at MVP stage expect rough edges. They're early adopters, not mainstream buyers.

**Rule:** If it embarrasses you a little, it's probably ready.

---

## Over-Engineering

**Symptoms:**
- Microservices architecture for 0 users
- 100% test coverage on unvalidated features
- "We built it to scale to 1M users"
- Weeks spent on infrastructure, not features

**Reality:** You're avoiding the scary part (showing it to users) by staying in the comfortable part (writing code).

**Fix:** Ask "What's the simplest thing that could work?" then build that.

---

## Scope Creep Disguised as "Must-Haves"

**How it sounds:**
- "We can't launch without admin panel"
- "Users will expect dark mode"
- "Competitors have real-time updates"

**How to challenge it:**
- "Would you delay launch 2 weeks for this?"
- "What if we launched without it and added it in v2?"
- "How many users asked for this?"

**Rule:** If the answer is "nobody asked, but they'll expect it," it's not a must-have.

---

## The Zombie MVP

**Symptoms:**
- Launched months ago
- Few users, low engagement
- No significant changes since launch
- Founder keeps "iterating" without results

**Reality:** The MVP answered the question. The answer was "no." Time to kill it or pivot dramatically.

**Kill criteria:** If after 4 weeks of active iteration you can't move key metrics, the hypothesis is invalid.

---

## Building for Investors, Not Users

**Symptoms:**
- "Investors want to see traction"
- "We need these features for the demo"
- "The pitch deck says we do X"

**Reality:** Investors invest in traction. Traction comes from users. Build for users, investors follow.

**Rule:** If a feature exists only for demos, cut it.

---

## The Research Trap

**Symptoms:**
- "We need more user interviews"
- "Let's do another survey"
- "I'm not sure we understand the market yet"

**Reality:** After 20+ interviews, more research is procrastination. You have enough to build something.

**Rule:** Research until you can state your hypothesis clearly. Then build and test.

---

## The Perfect Launch Trap

**Symptoms:**
- Coordinating PR, social, Product Hunt simultaneously
- Waiting for "the right moment"
- Building launch hype before product exists

**Reality:** Most MVPs shouldn't launch big. They should launch small, learn, iterate, THEN launch big when they have something that works.

**Better:** Soft launch to 50 people. Learn. Fix. Then decide if you want a big launch.

### validation.md

# MVP Validation Techniques

## Pre-Build Validation

Test demand BEFORE writing code.

### Landing Page Test
1. Build a simple page describing what you'll build
2. Add email signup or waitlist
3. Drive traffic (ads, communities, cold outreach)
4. Measure: signups, click-through, time on page

**Threshold:** <50 signups in 2 weeks with effort = weak demand signal

### Fake Door Test
1. Add a button/link for the feature
2. When clicked, show "Coming soon, join waitlist"
3. Measure click rate vs signup rate

**Use for:** Testing if users WANT something, not just NEED something

### Wizard of Oz
1. Build the UI/interface
2. You manually do the work behind the scenes
3. User thinks it's automated

**Best for:** Testing UX and value prop before building backend

### Concierge MVP
1. Deliver the service manually to 5-10 users
2. No software, just you + spreadsheets + email
3. Learn the workflow before automating

**Best for:** Understanding the problem deeply before building

### Pre-Sell
1. Describe what you'll build
2. Ask for payment (refundable) before it exists
3. Money = real validation

**Threshold:** 10 paying customers before code = strong signal

---

## Post-Launch Signals

What to measure with <100 users.

### Primary Metrics

| Metric | What It Tells You | Target |
|--------|-------------------|--------|
| Activation rate | Did they experience core value? | >40% |
| Day 1 retention | Did they come back the next day? | >20% |
| Day 7 retention | Habit forming? | >10% |
| NPS / "Would recommend?" | Word of mouth potential | >30 |

### Secondary Metrics

| Metric | What It Tells You |
|--------|-------------------|
| Time to value | How long until "aha moment"? |
| Support requests | What's confusing? |
| Feature requests | What's missing? |
| Churn reasons | Why do they leave? |

### What NOT to Measure Yet

- Total signups (vanity)
- Page views (vanity)
- Social shares (vanity)
- Revenue (too early unless pre-sell)

---

## User Interview Script

### Opening (2 min)
- "Tell me about the last time you [problem context]"
- Listen for pain language

### Problem Exploration (5 min)
- "Walk me through what happened"
- "What was frustrating about that?"
- "How did you try to solve it?"
- "How often does this happen?"

### Solution Testing (5 min)
- Show MVP or describe concept
- "What do you think this does?"
- "Would this solve your problem?"
- "What's missing?"

### Closing (2 min)
- "Would you pay for this?" (watch body language)
- "Who else has this problem?"
- "Can I follow up when it's ready?"

### Red Flags in Interviews
- "That's interesting" (polite, not excited)
- "I might use it" (won't)
- "My friend would love this" (they wouldn't)

### Green Flags
- They describe the problem before you explain
- They've tried/paid for alternatives
- They ask when it's ready
- They offer to refer others

---

## Kill Criteria Framework

Define BEFORE building:

| Signal | Threshold | Action |
|--------|-----------|--------|
| Landing signups | <50 in 2 weeks | Pivot positioning or kill idea |
| Activation | <20% | Core value unclear, simplify |
| Day 7 retention | <10% | Problem not painful enough |
| Paid conversion | 0 in 50 trials | Value prop not compelling |
| User interviews | 8/10 "meh" reactions | Problem isn't real |

**The Rule:** If you hit the threshold, don't rationalize. Either pivot significantly or move on.

Most ideas fail. Finding out fast is the goal.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "mvp",
  "displayName": "MVP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770923122168,
    "commit": "https://github.com/openclaw/skills/commit/d94a63915c7f2ef1a901bca8064d09246e661fc1"
  },
  "history": []
}
```

