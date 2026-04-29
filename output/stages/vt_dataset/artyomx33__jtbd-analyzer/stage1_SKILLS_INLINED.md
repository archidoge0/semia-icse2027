---
name: jtbd-analyzer
description: Uncover the real "job" customers hire your product to do. Goes beyond features to understand functional, emotional, and social motivations. Use when user says "jobs to be done", "jtbd", "why do customers", "what job", "customer motivation", "what problem", "user needs", "why do people buy".
---

# Jobs-To-Be-Done Analyzer

## The Core Concept

Customers don't buy products. They HIRE products to do a job.

"People don't want a quarter-inch drill. They want a quarter-inch hole."
Actually: They want a shelf → to display photos → to feel proud of family.

## The Three Job Dimensions

| Dimension | Question | Format |
|-----------|----------|--------|
| **Functional** | What task needs doing? | "Help me [verb] [object]" |
| **Emotional** | How do I want to feel? | "Make me feel [emotion]" |
| **Social** | How do I want to be seen? | "Help me be seen as [quality]" |

## The Process

1. **Job Statement:** "When [situation], I want to [motivation], so I can [outcome]"
2. **Map all 3 dimensions** for each user type
3. **Find real competition:** What ELSE could do this job?
4. **Prioritize:** Which jobs are most critical and underserved?

## Output Format

```
PRODUCT: [What you're analyzing]

For [User Type]:
JOB: "When [situation], I want [motivation], so I can [outcome]"

📋 FUNCTIONAL: [Task to accomplish]
💜 EMOTIONAL: [Feeling desired]
👥 SOCIAL: [Perception desired]

ALTERNATIVES: [What else could do this job?]
UNDERSERVED: [What part isn't done well?]
PRIORITY: Critical / Important / Nice-to-have
```

## Key Questions

1. "What were you trying to accomplish when you [action]?"
2. "Walk me through the last time you needed to [job]"
3. "What would you do if [product] didn't exist?"
4. "What's frustrating about how you currently [job]?"

## Integration

Compounds with:
- **first-principles-decomposer** → Decompose job to atomic need
- **cross-pollination-engine** → Find how others solve similar jobs
- **app-planning-skill** → Use JTBD to inform features

---
See references/examples.md for Artem-specific JTBD analyses

## [Additional Markdown]

### references/examples.md

# JTBD Examples - Artem's World

## Example 1: TeddySnaps

### User: Working Parent

**JOB STATEMENT:**
"When I'm at work and feeling disconnected from my toddler, I want to see visual proof they're happy and cared for, so I can focus on work without guilt"

📋 **FUNCTIONAL JOB:**
See photos of my specific child during their day

💜 **EMOTIONAL JOB:**
Feel like a good parent even though I'm physically absent
Release the low-grade anxiety of "are they okay?"
Feel connected despite distance

👥 **SOCIAL JOB:**
Have something to share with partner/grandparents
Prove to myself I made the right childcare choice
Have stories to ask about at pickup

**CURRENT ALTERNATIVES:**
- Text the daycare (disruptive, feels needy)
- Wait until pickup (builds anxiety all day)
- Check random Instagram posts (not MY child)
- Just trust and worry (current default)

**UNDERSERVED ASPECTS:**
- Real-time or near-real-time photos
- MY child specifically, not group shots
- Context (what activity, who they're with)

**FEATURE IMPLICATIONS:**
→ Face recognition is CRITICAL (not group shots)
→ Push notifications satisfy the "proof" need
→ Multiple daily photos beat one batch at end
→ Easy sharing to family extends social job

---

## Example 2: TISA International School

### User: Expat Parent in Netherlands

**JOB STATEMENT:**
"When we've relocated internationally and I'm worried about my child's education continuity, I want a school that combines global standards with local opportunity, so I can feel my child isn't falling behind AND is thriving"

📋 **FUNCTIONAL JOB:**
Provide quality education matching international standards
Teach both English and local language
Develop practical skills, not just academics

💜 **EMOTIONAL JOB:**
Feel I'm giving my child an advantage, not a compromise
Feel confident they'll adapt to any future country
Feel proud of choosing something innovative

👥 **SOCIAL JOB:**
Be seen as a parent who "gets" education
Have a school I'm proud to name
Feel part of a community of like-minded families

**CURRENT ALTERNATIVES:**
- Traditional international school (expensive, academic-only)
- Dutch public school (language barrier, different pedagogy)
- Homeschooling (huge parent time commitment)
- Move back to home country (nuclear option)

**UNDERSERVED ASPECTS:**
- Entrepreneurship + academics combination
- Bilingual from day one (not add-on)
- Practical skills (not just test prep)
- Community of international families

**FEATURE IMPLICATIONS:**
→ Entrepreneurship pillar is differentiator
→ Bilingual structure (not "English school with Dutch class")
→ Parent community building is part of the product
→ Small class sizes enable personalization

---

## Example 3: GolfTab

### User: Golfer (mid-round)

**JOB STATEMENT:**
"When I'm on hole 7 and getting hungry, I want to order food that arrives at the right moment without interrupting my round, so I can keep enjoying golf without hangry frustration"

📋 **FUNCTIONAL JOB:**
Order food that meets me at the right hole
Know when it's arriving
Pay without hassle

💜 **EMOTIONAL JOB:**
Feel like the course "gets" me
Feel smart for using efficient solution
Avoid the frustration of bad timing

👥 **SOCIAL JOB:**
Look organized to playing partners
Not be the one who "forgot to order"
Maybe be the hero who orders for the group

**CURRENT ALTERNATIVES:**
- Flag down beverage cart (unreliable timing)
- Wait until turn (hangry by hole 9)
- Bring snacks in bag (not hot food)
- Skip eating (suffer)

**UNDERSERVED ASPECTS:**
- Timing precision (not "in 20 minutes" but "at hole 10")
- Simplified ordering (don't need full menu mid-swing)
- Group ordering capability

**FEATURE IMPLICATIONS:**
→ Hole-based delivery is core UX, not address
→ Simplified menu (not full restaurant)
→ 5-tap maximum ordering flow
→ Group ordering for foursomes

---

## Example 4: TeddyKids (Daycare)

### User: First-Time Parent

**JOB STATEMENT:**
"When I'm returning to work after parental leave, I want to trust that strangers will care for my baby as well as I would, so I can work without constant fear"

📋 **FUNCTIONAL JOB:**
Safe, quality care during work hours
Developmental activities appropriate for age
Reliable schedule and pickup flexibility

💜 **EMOTIONAL JOB:**
Feel my baby is loved, not just "watched"
Feel I'm not abandoning them
Feel confident in the caregivers

👥 **SOCIAL JOB:**
Tell others I found a "great" daycare
Not feel judged for going back to work
Be part of a parent community

**CURRENT ALTERNATIVES:**
- Grandparents (not always available/capable)
- Nanny (expensive, single point of failure)
- Au pair (language/cultural challenges)
- Delay return to work (career impact)

**JOB PRIORITY:** CRITICAL - this is peak anxiety moment

**UNDERSERVED ASPECTS:**
- Trust building (transparency into the day)
- Communication quality (not just "fine")
- Transition support (first week is hardest)

**FEATURE IMPLICATIONS:**
→ TeddySnaps directly serves emotional job
→ Onboarding experience is product, not admin
→ Staff quality + communication = core value prop
→ Parent community building reduces isolation

---

## Quick JTBD Template

```
PRODUCT: [What you're analyzing]
USER: [Specific user type]

JOB STATEMENT:
"When [situation], I want to [motivation], so I can [outcome]"

📋 FUNCTIONAL JOB:
[What task?]

💜 EMOTIONAL JOB:
[How feel?]

👥 SOCIAL JOB:
[How perceived?]

CURRENT ALTERNATIVES:
• [Option 1]
• [Option 2]

UNDERSERVED ASPECTS:
• [Gap 1]
• [Gap 2]

FEATURE IMPLICATIONS:
→ [What this means for design]
```

### references/framework.md

# Jobs-To-Be-Done Framework - Detailed Methodology

## The Milkshake Story

Clayton Christensen's famous example:

**Surface Problem:** McDonald's wanted to sell more milkshakes

**Traditional Approach:** Improve flavor, make thicker, add toppings

**JTBD Approach:** What "job" are people hiring the milkshake for?

**Discovery:** 
- Morning buyers: "I need something to make my commute less boring and keep me full until lunch"
- Afternoon buyers: "I want to bond with my kid and feel like a good parent"

**Insight:** SAME product, DIFFERENT jobs, DIFFERENT competition

Morning milkshake competes with: bagels, bananas, boredom
Afternoon milkshake competes with: ice cream, toy stores, playground

## The Job Statement Formula

### Basic Structure
"When [situation/trigger], I want to [motivation], so I can [expected outcome]"

### Examples

**TeddySnaps Parent:**
"When I'm at work and missing my child, I want to see they're happy and engaged, so I can feel like a good parent even though I'm away"

**TISA Parent:**
"When I'm choosing a school, I want my child to develop real-world skills, so I can feel confident they'll succeed in life"

**GolfTab Golfer:**
"When I'm hungry on the course, I want food delivered without disrupting my game, so I can keep enjoying golf without hangry frustration"

## Forces of Progress

Four forces determine whether someone "switches" to your solution:

### Push of Current Situation
What's wrong with how they do it now?
- Pain points
- Frustrations
- Unmet needs

### Pull of New Solution
What's attractive about the alternative?
- Better outcomes
- New capabilities
- Emotional benefits

### Anxiety of New Solution
What fears prevent switching?
- Will it work?
- What if I lose X?
- Is it complicated?

### Habit of Current Situation
What makes staying comfortable?
- Familiarity
- Sunk costs
- "Good enough"

**Switch happens when:** Push + Pull > Anxiety + Habit

## Job Hierarchy

### Core Job
The fundamental thing they're trying to accomplish
"Get my child quality education"

### Related Jobs
Jobs that cluster around the core
- "Stay informed about my child's progress"
- "Connect with other parents"
- "Feel confident in school choice"

### Emotional Jobs
How they want to feel
- "Feel like an involved parent"
- "Feel my investment is worthwhile"
- "Feel my child is special"

### Social Jobs
How they want to be perceived
- "Be seen as caring about education"
- "Be seen as making smart choices"
- "Be seen as a good parent"

## Discovering Jobs

### Interview Techniques

**Timeline Interview:**
"Walk me through the last time you [action]..."
"What happened right before that?"
"What were you thinking at that moment?"

**Switch Interview:**
"Tell me about when you started using [product]"
"What weren't you happy with before?"
"What almost stopped you from switching?"

**Contrast Interview:**
"When does [solution] work great? When does it fall short?"
"Compare the best experience to the worst experience"

### What to Listen For

- "I need to..." (functional)
- "I want to feel..." (emotional)
- "People will think..." (social)
- "It frustrates me when..." (pain points)
- "I wish I could..." (unmet needs)

## Competition Through Job Lens

Traditional competition: same product category
JTBD competition: anything that could do the same job

**Netflix's real competitors aren't other streaming services:**
- Sleep
- Video games
- Social media
- Going out
- Reading

**TeddySnaps' real competitors:**
- Text messages from staff
- End-of-day verbal updates
- Worrying and imagining
- Calling the daycare
- Other parent apps

## Prioritizing Jobs

### Importance Matrix

|           | Well Served | Underserved |
|-----------|-------------|-------------|
| Important | Maintain    | OPPORTUNITY |
| Unimportant| Ignore    | Ignore      |

### Opportunity Score
Importance + (Importance - Satisfaction) = Opportunity

High importance + Low satisfaction = Biggest opportunity

## Integration with Other Skills

- **First Principles**: What's the atomic need behind this job?
- **Second-Order**: If we solve this job, what happens next?
- **Inversion**: What would make us terrible at this job?
- **Cross-Pollination**: Who else solves similar jobs well?


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "artyomx33",
  "slug": "jtbd-analyzer",
  "displayName": "Jobs To Be Done Analyzer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769359839597,
    "commit": "https://github.com/clawdbot/skills/commit/cf5b3e2069f1600fed4e133e72fc4a1e2f1e4076"
  },
  "history": []
}
```

