---
name: "Landing Page"
description: "Build high-converting landing pages with proven structure, persuasive copy, and conversion optimization."
---

## Triggers

Activate on: "create landing page", "write landing copy", "improve conversion", "page not converting", "hero section help".

## Core Structure

Every landing page follows the same spine:

| Section | Purpose | Height |
|---------|---------|--------|
| Hero | Hook + CTA | 100vh |
| Problem | Agitate pain | Short |
| Solution | Your answer | Medium |
| Benefits | What they get | Medium |
| Social proof | Trust signals | Variable |
| CTA | Convert | Compact |

See `sections.md` for detailed requirements per section.

## Hero Formula

```
[Headline: Outcome they want]
[Subhead: How you deliver it]
[CTA button] [Secondary action]
[Visual: Product/result]
```

**Headline test:** Would they screenshot and send to a friend?

## Copy Rules

- **You > We.** Talk about them, not yourself.
- **Specific > Vague.** "Save 4 hours/week" beats "Save time"
- **One CTA.** Everything else is distraction.
- **Objection handling.** Answer "why not?" before they ask.

See `copy.md` for formulas and examples by page type.

## Conversion Checklist

Before launch:

- [ ] CTA visible without scrolling
- [ ] Load time <3s
- [ ] Mobile-first (60%+ traffic)
- [ ] Single goal, single action
- [ ] Social proof near CTA
- [ ] Friction removed (minimal form fields)

See `optimization.md` for A/B testing and analytics setup.

## Red Flags

Stop and fix:
- Multiple competing CTAs → Pick one
- Features without benefits → Translate to outcomes
- No social proof → Add testimonials, logos, numbers
- Wall of text → Break into scannable sections
- Generic stock photos → Use product/real images

## By Page Type

Different goals need different emphasis:

| Type | Lead with | CTA |
|------|-----------|-----|
| SaaS | Demo/trial | Start free |
| eCommerce | Product + offer | Buy now |
| Lead gen | Value prop + form | Get [resource] |
| Event | Date + speakers | Register |

See `templates.md` for page-type specific structures.

## [Additional Markdown]

### copy.md

# Landing Page Copywriting

## Headline Formulas

### Outcome-First
```
[Get/Achieve] [desired outcome] [without common pain]
```
- "Get more leads without cold calling"
- "Build muscle without living at the gym"

### Transformation
```
[From current state] to [desired state] [in timeframe]
```
- "From idea to launched product in one weekend"
- "Zero to 10K followers in 90 days"

### Specific Number
```
[Number] [thing] to [achieve outcome]
```
- "The 3-step system to double your revenue"
- "7 templates that convert at 40%+"

### Question Hook
```
[Question that identifies problem]?
```
- "Tired of spreadsheets that break?"
- "Still writing code that nobody reads?"

### Direct Benefit
```
[Verb] [their goal]
```
- "Ship faster"
- "Close more deals"
- "Write copy that sells"

---

## Subheadline Formulas

The subheadline explains HOW after the headline says WHAT.

### Method
```
[Product type] that helps [audience] [achieve headline promise]
```
- "A scheduling tool that helps freelancers get paid on time"

### Mechanism
```
Using [method/technology], [product] [delivers benefit]
```
- "Using AI, we analyze your code and catch bugs before production"

### Contrast
```
[Get benefit]. Without [common sacrifice].
```
- "Automate your workflow. Without learning to code."

---

## CTA Copy

### Button Text

**Structure:** [Action verb] + [What they get]

| Good | Bad |
|------|-----|
| Start my free trial | Submit |
| Get the template | Download |
| Book a demo | Contact us |
| See pricing | Learn more |

### Reinforcement Copy (Below Button)

Address the objection they're thinking:
- "Free for 14 days. No credit card needed."
- "Setup takes under 2 minutes."
- "Cancel anytime. No questions asked."
- "Join 5,000+ marketers already using [Product]"

---

## Voice & Tone

### Rules

1. **Second person.** "You" and "your", not "we" and "our"
2. **Active voice.** "Analyze your data" not "Your data is analyzed"
3. **Present tense.** "Get results" not "You will get results"
4. **Specific > abstract.** Numbers, timeframes, tangible outcomes
5. **Short sentences.** Under 20 words. Ideally under 12.

### Before/After Examples

| Before | After |
|--------|-------|
| Our software solution enables organizations to optimize their workflow processes | Finish work in half the time |
| We have helped numerous clients achieve their business objectives | 500+ teams ship faster with us |
| Users benefit from our intuitive interface | Start using it in minutes, no training needed |

---

## Objection Handling

Identify objections and answer them in copy:

| Objection | Copy response |
|-----------|---------------|
| Too expensive | "Pays for itself in week one" |
| Too complex | "Setup in 5 minutes" |
| Not sure it works | "Join 10,000 happy users" or guarantee |
| Not ready to commit | "Start free, upgrade when ready" |
| Need approval | "Teams love it—share with your manager" |

### Where to Place

- Hero: Handle biggest objection in subheadline
- Benefits: Address 2-3 objections indirectly
- CTA section: Risk reversal (guarantee, free trial)
- FAQ: Catch remaining objections explicitly

---

## Social Proof Copy

### Testimonial Format
```
"[Specific result or transformation]. [Optional: how it happened]."
— [Full name], [Title/Company] or [Relatable identifier]
```

**Good:**
> "We cut onboarding from 3 weeks to 2 days. The templates saved us."
> — Sarah Chen, Head of HR at Acme Corp

**Bad:**
> "Great product, highly recommend!"
> — John D.

### Stats Format
```
[Big number]+ [thing]
```
- "50,000+ businesses trust us"
- "10M+ emails sent daily"
- "4.9★ from 2,000+ reviews"

---

## Page-Type Copy Angles

### SaaS
- Lead with productivity/efficiency gain
- Demo or video of product in hero
- Free trial as primary CTA

### eCommerce
- Lead with product + offer
- Price and scarcity visible early
- Buy now, not "learn more"

### Lead Generation
- Lead with value of the resource
- Minimize form fields
- "Get [resource]" not "Submit"

### Event/Webinar
- Date, time, speakers prominent
- FOMO elements (limited seats)
- "Register" or "Save my spot"

### optimization.md

# Landing Page Optimization

## Pre-Launch Checklist

### Performance
- [ ] Page loads in <3 seconds (test: PageSpeed Insights)
- [ ] Images compressed and lazy-loaded
- [ ] No render-blocking resources
- [ ] Core Web Vitals passing

### Mobile
- [ ] Fully responsive (test at 375px width)
- [ ] Tap targets minimum 44px
- [ ] CTA visible without scrolling on mobile
- [ ] Text readable without zooming

### Accessibility
- [ ] Sufficient color contrast (4.5:1 for text)
- [ ] Alt text on all images
- [ ] Focusable interactive elements
- [ ] Keyboard navigation works

### Tracking
- [ ] Analytics installed (GA4, Plausible, or similar)
- [ ] CTA button click events tracked
- [ ] Form submission events tracked
- [ ] UTM parameters preserved

---

## Analytics Setup

### Essential Events

| Event | When to fire | What to track |
|-------|--------------|---------------|
| page_view | On load | Source, device, location |
| cta_click | CTA button click | Button text, position |
| form_start | First field interaction | Form ID |
| form_submit | Form completed | Form ID, time to complete |
| scroll_depth | 25%, 50%, 75%, 100% | Percentage |

### Key Metrics

| Metric | Good | Great |
|--------|------|-------|
| Bounce rate | <60% | <40% |
| Avg time on page | >30s | >60s |
| Scroll depth (50%+) | >40% | >60% |
| CTA click rate | >3% | >8% |
| Form conversion | >10% | >25% |

---

## A/B Testing

### What to Test (High Impact)

1. **Headline** — Different angles, specificity
2. **CTA copy** — Button text and surrounding copy
3. **Hero image** — Product vs outcome vs human
4. **Social proof** — Testimonials vs stats vs logos
5. **Form length** — Fields required vs optional

### Testing Rules

- One variable at a time
- Run until statistical significance (use calculator)
- Minimum 100 conversions per variant
- Test during consistent traffic periods
- Document everything

### Minimum Sample Size

| Baseline Rate | Detectable Lift | Sample per Variant |
|---------------|-----------------|-------------------|
| 2% | 20% | ~10,000 |
| 5% | 20% | ~4,000 |
| 10% | 20% | ~2,000 |
| 20% | 20% | ~1,000 |

---

## Common Problems & Fixes

### High Bounce Rate

| Cause | Fix |
|-------|-----|
| Slow load time | Compress images, defer scripts |
| Mismatch with ad/source | Align messaging |
| Confusing hero | Clearer headline, simpler layout |
| Wrong traffic | Review targeting, keyword match |

### Low CTA Clicks

| Cause | Fix |
|-------|-----|
| CTA not visible | Move above fold |
| Weak CTA copy | Action verb + benefit |
| Too many options | Single CTA per section |
| No urgency | Add scarcity or incentive |

### High Form Abandonment

| Cause | Fix |
|-------|-----|
| Too many fields | Remove non-essential |
| Privacy concerns | Add trust signals |
| Confusing labels | Test with real users |
| Mobile issues | Larger inputs, auto-complete |

---

## Iteration Cycle

1. **Baseline** — Run current page for 1-2 weeks, establish metrics
2. **Hypothesize** — "If we change X, metric Y will improve because Z"
3. **Test** — A/B test single change
4. **Analyze** — Wait for significance, review segments
5. **Implement** — Winner becomes new baseline
6. **Repeat** — Never stop testing

### Prioritization Matrix

| Impact | Effort | Priority |
|--------|--------|----------|
| High | Low | Do first |
| High | High | Plan carefully |
| Low | Low | Quick wins |
| Low | High | Skip |

---

## Tools

### Analytics
- Google Analytics 4 (free, comprehensive)
- Plausible (privacy-focused, simple)
- Mixpanel (event-based, funnels)

### A/B Testing
- Google Optimize (deprecated, but alternatives exist)
- Optimizely (enterprise)
- VWO (mid-market)
- PostHog (open source)

### Heatmaps & Session Recording
- Hotjar (freemium)
- FullStory (enterprise)
- Microsoft Clarity (free)

### Performance
- PageSpeed Insights (free)
- GTmetrix (free)
- WebPageTest (free, detailed)

### sections.md

# Landing Page Sections

## Hero Section

The hero has 3 seconds to hook. Every element must earn its place.

### Required Elements
- **Headline:** Clear outcome, no jargon. 6-12 words.
- **Subheadline:** How you deliver. 15-25 words max.
- **Primary CTA:** One button, action verb ("Start free trial", "Get started")
- **Visual:** Product screenshot, demo, or outcome image

### Optional Elements
- Secondary CTA (lower commitment: "See how it works")
- Social proof snippet ("Trusted by 10,000+ teams")
- Micro-copy under CTA ("No credit card required")

### Anti-patterns
- Logo sliders in hero (wasted prime real estate)
- Autoplay video (annoying, slows load)
- "Welcome to our website" headlines (says nothing)

---

## Problem Section

Agitate the pain they're trying to solve. Make them feel understood.

### Structure
1. **Name the problem** they're facing
2. **Show consequences** of not solving it
3. **Empathize** (we've been there / we talked to 100 people like you)

### Techniques
- List specific frustrations (bullet points)
- Use their exact words (from research/reviews)
- Before/after contrast

### Length
Short. 50-150 words. Don't dwell—move to solution.

---

## Solution Section

Your product as the answer. Bridge from problem to how you fix it.

### Structure
1. Introduce your solution (one sentence)
2. Show how it works (3 steps or features)
3. Visual of the product in action

### The 3-Step Pattern
Works for almost anything:
1. Sign up / Install / Connect
2. [Core action of your product]
3. Get [desired outcome]

---

## Benefits Section

Features tell, benefits sell. Translate what it does → what they get.

### Format Options
- **Icon + title + description** (3-4 items)
- **Two-column with visuals** (alternating)
- **Comparison table** (vs alternatives or vs without)

### Feature → Benefit Translation
| Feature | Benefit |
|---------|---------|
| AI-powered | Get results in seconds, not hours |
| 256-bit encryption | Your data stays private |
| Mobile app | Access from anywhere |

### Rules
- Lead with benefit, mention feature as support
- Quantify when possible ("Save 4 hours/week")
- Address objections implicitly

---

## Social Proof Section

Prove others trust you. Types by strength:

| Type | Strength | When to use |
|------|----------|-------------|
| Named testimonials with photo | Strongest | B2B, high-ticket |
| Video testimonials | Very strong | Any |
| Star ratings + review count | Strong | Consumer products |
| Logo wall | Medium | B2B |
| Numbers ("10,000 users") | Medium | Volume play |
| Press mentions | Situational | If recognizable outlets |

### Placement
- Snippet in hero (one strong line)
- Dedicated section after benefits
- Near CTA (reinforcement)

### Rules
- Real names > "John D."
- Specific results > generic praise
- 3-5 testimonials max (quality over quantity)

---

## CTA Section

The close. Remove all friction, reinforce value.

### Structure
1. Restate value prop (slightly different angle)
2. Handle final objection
3. CTA button (same as hero)
4. Risk reversal (guarantee, free trial, cancel anytime)

### CTA Button Copy
| Weak | Strong |
|------|--------|
| Submit | Get my free guide |
| Sign up | Start saving time |
| Learn more | See how it works |

### Micro-copy
Small text under button that reduces friction:
- "No credit card required"
- "Setup takes 2 minutes"
- "Cancel anytime"
- "Join 5,000+ marketers"

---

## Footer

Minimal. Don't distract from CTA.

- Links: Privacy, Terms, Contact
- Secondary nav if needed
- © and company info
- NO competing CTAs, NO newsletter signup

### templates.md

# Landing Page Templates

## SaaS Product Page

### Structure
```
Hero (product demo + free trial CTA)
↓
Problem (pain they're trying to solve)
↓
Solution (3-step "how it works")
↓
Features/Benefits (3-4 key differentiators)
↓
Integrations (if applicable)
↓
Social Proof (testimonials + logos)
↓
Pricing (optional - or link to pricing page)
↓
CTA (free trial + demo option)
↓
FAQ (3-5 common questions)
```

### Hero Formula
```
[Product] helps [audience] [achieve outcome]
[Subheadline with mechanism]
[Start free trial] [Watch demo]
[Product screenshot or video]
```

### Example
```
Ship code without breaking things
AI-powered code review that catches bugs before your users do.
[Start free trial] [See how it works]
[Dashboard screenshot with key metric highlighted]
```

---

## Lead Generation Page

### Structure
```
Hero (value prop + form or CTA)
↓
What's Inside (bullet points of value)
↓
Social Proof (quick wins)
↓
About Author/Company (credibility)
↓
CTA (form with minimal fields)
```

### Hero Formula
```
Get [specific resource]
[What they'll learn/get in 2-3 bullets]
[Form: Name, Email] [Get free access]
```

### Form Rules
- Maximum 3 fields for cold traffic
- Name + Email minimum
- Consider email-only for max conversion
- Add phone only if sales will call

### Example
```
The Complete Guide to B2B Sales Emails

Inside this free guide:
• 12 proven email templates
• Subject lines that get 40%+ open rates  
• Follow-up sequence that closes deals

[Your email] [Send me the guide]
```

---

## Event/Webinar Page

### Structure
```
Hero (event name + date + register CTA)
↓
What You'll Learn (3-5 bullets)
↓
Speakers (headshots + credentials)
↓
Agenda/Outline (what happens when)
↓
Social Proof (past attendees, ratings)
↓
CTA (register + scarcity)
```

### Hero Formula
```
[Event name]
[Date] | [Time + timezone] | [Live/Recorded]
Learn how to [main outcome]
[Register now - X spots left]
```

### Urgency Elements
- "Limited to 100 attendees"
- Countdown timer to event
- "X people registered"
- "Recording available to registrants only"

---

## eCommerce Product Page

### Structure
```
Hero (product image + price + buy CTA)
↓
Key Benefits (why this product)
↓
Features/Specs (details)
↓
Social Proof (reviews + ratings)
↓
FAQ (shipping, returns, sizing)
↓
Related Products (cross-sell)
```

### Hero Elements
- High-quality product images (multiple angles)
- Price prominently displayed
- "Add to cart" above fold
- Stock status / scarcity
- Trust badges (secure checkout, guarantees)

### Review Display
- Star rating + count visible in hero
- Highlight 2-3 specific reviews
- Show mix of ratings (all 5-star looks fake)

---

## Coming Soon / Waitlist Page

### Structure
```
Hero (what's coming + email capture)
↓
Teaser (what it does, without full reveal)
↓
Timeline (when to expect it)
↓
Social (follow for updates)
```

### Hero Formula
```
[Product name] is coming
[One-sentence teaser of the main benefit]
Get early access when we launch
[Your email] [Join waitlist]
[X people already signed up]
```

### Engagement After Signup
- Immediate confirmation email
- Share for earlier access (referral program)
- Progress updates

---

## Agency/Services Page

### Structure
```
Hero (what you do + who for + CTA)
↓
Services (what you offer)
↓
Process (how you work)
↓
Case Studies (results you've delivered)
↓
About/Team (who they'll work with)
↓
CTA (book call / get quote)
```

### Hero Formula
```
[Service] for [audience]
We help [type of company] [achieve outcome]
[Book a call] [See our work]
```

### Trust Builders
- Client logos (recognizable names)
- Case studies with specific results
- Team photos and bios
- Industry certifications

---

## Comparison Page (vs Competitor)

### Structure
```
Hero (why you're better)
↓
Comparison Table (feature by feature)
↓
Where You Win (2-3 key differentiators)
↓
Migration/Switching (how easy it is)
↓
Social Proof (switchers testimonials)
↓
CTA (try us + migration help)
```

### Comparison Table Rules
- Be honest (admit where competitor wins)
- Lead with features where you win
- Use checkmarks and X marks
- Link to sources for competitor claims

### Tone
- Professional, not aggressive
- Acknowledge competitor strengths
- Focus on fit, not "we're better"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "landing-page",
  "displayName": "Landing Page",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770904103439,
    "commit": "https://github.com/openclaw/skills/commit/2352fd709811e877ee091a38b62772a475b4ab7e"
  },
  "history": []
}
```

