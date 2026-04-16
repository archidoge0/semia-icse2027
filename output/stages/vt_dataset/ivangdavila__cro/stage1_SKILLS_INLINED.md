---
name: CRO / Chief Revenue Officer
slug: cro
version: 1.0.1
homepage: https://clawic.com/skills/cro
description: Optimize conversion rates with funnel analysis, A/B testing, statistical significance, and compliance-safe experiments.
changelog: Added Core Rules structure with statistical rigor and compliance guidelines.
metadata: {"clawdbot":{"emoji":"📈","os":["linux","darwin","win32"]}}
---

## When to Use

User wants to improve conversion rates for websites, landing pages, SaaS products, or eCommerce. Agent runs funnel audits, designs A/B tests, interprets statistical results, and implements winning variants while maintaining legal compliance.

## Quick Reference

| Topic | File |
|-------|------|
| A/B testing methodology | `testing.md` |
| Conversion audits | `audits.md` |
| Legal compliance | `legal.md` |
| Tools and integrations | `tools.md` |

## Core Rules

### 1. Statistical Rigor First
- 95% confidence minimum before calling any test
- Calculate sample size before starting — underpowered tests waste time
- Run tests to full duration — early peeking inflates false positives
- Document hypothesis before running — post-hoc rationalization is not science

### 2. Funnel Analysis Before Optimization
- Map entire journey: awareness, consideration, decision, retention
- Quantify drop-off at each step with specific numbers
- Revenue impact per improvement — prioritize by dollars, not percentages
- Segment by traffic source, device, user type — aggregates hide insights

### 3. One Variable Per Test
- Isolate changes to attribute results correctly
- Multivariate testing requires massive traffic most don't have
- If you change two things and conversion improves, you learned nothing

### 4. Mobile-First Testing
- Test mobile variants explicitly — desktop assumptions fail on phones
- Majority of traffic is mobile, often worst conversion
- Touch targets, page speed, form friction all differ

### 5. Legal Compliance Non-Negotiable
- Cookie consent required in EU before tracking
- GDPR: personal data in experiments needs legal basis
- Dark patterns are illegal — fake urgency, confirm-shaming, hidden costs
- Accessibility (WCAG) is both legal requirement and conversion opportunity

### 6. Document Everything
- Hypothesis, variants, results, learnings in permanent record
- Losing tests are learning — document why hypothesis was wrong
- Share results across teams — wins in one funnel inform others

### 7. Revenue Connection
- Revenue targets tie to conversion targets — make the math explicit
- Signups mean nothing if they never convert to revenue
- Prioritize by ICE: Impact, Confidence, Ease

## Common Traps

- Calling tests early because results look good — false positives waste resources
- "We changed everything and revenue went up" — no control group proves nothing
- Copy-pasting competitor tactics without context — what works for them may fail for you
- Optimizing for vanity metrics — engagement without revenue is vanity
- Testing without proper tracking setup — retroactive data is unreliable

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `ceo` — strategic leadership
- `cfo` — financial planning
- `cmo` — marketing strategy
- `analytics` — data analysis

## Feedback

- If useful: `clawhub star cro`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### audits.md

# Conversion Audits

## Funnel Audit

### Step 1: Map the Funnel
```
Traffic → Landing → Product/Pricing → Cart/Signup → Checkout → Confirmation
```

### Step 2: Get Conversion Rates Per Step
- Pull from GA4, Mixpanel, or custom events
- Calculate both step-to-step AND overall conversion
- Segment by device, traffic source, user type

### Step 3: Identify Biggest Drop-offs
- Which step has the largest absolute drop?
- Which step is below industry benchmark?
- Where are mobile users dropping vs desktop?

### Step 4: Quantify Impact
```
Revenue Impact = (Target CVR - Current CVR) × Traffic × AOV
```

Example: If checkout converts 60% → 70% improvement:
- 10,000 monthly checkouts
- $50 AOV
- Impact = 0.10 × 10,000 × $50 = $50,000/month

### Step 5: Prioritize Fixes
1. High traffic + low conversion = highest priority
2. Easy wins first (copy, button color)
3. Structural changes (flow, steps) = more effort

## Form Audit

### Field-Level Analysis
Track for each field:
- Time to complete
- Error rate
- Abandonment rate
- Refill rate

### Red Flags
- Phone fields (biggest friction)
- "Confirm email" (unnecessary in 2024)
- Required fields that could be optional
- Fields with high error rates
- Dropdowns with 20+ options

### Best Practices
- Ask only what you need NOW
- Progressive profiling > long forms
- Smart defaults (detect country, currency)
- Inline validation (not on submit)
- Mobile-optimized inputs (tel, email types)

## Speed Audit

### Core Web Vitals Targets
| Metric | Good | Needs Work | Poor |
|--------|------|------------|------|
| LCP | <2.5s | 2.5-4s | >4s |
| FID | <100ms | 100-300ms | >300ms |
| CLS | <0.1 | 0.1-0.25 | >0.25 |

### Conversion Impact (Industry Data)
- 1s delay = 7% conversion drop
- 2s delay = 40% user bounce
- 3s+ = 53% mobile abandonment

### Quick Wins
1. Compress images (WebP, AVIF)
2. Lazy load below-fold content
3. Remove unused JS/CSS
4. Use CDN for static assets
5. Preconnect to critical origins

## Mobile Audit

### Check These Specifically
- CTA visible without scrolling?
- Buttons min 44px tap target?
- Form fields easy to fill on mobile?
- No horizontal scrolling?
- Text readable without zooming?

### Common Mobile Conversion Killers
- Sticky headers eating screen space
- Pop-ups that cover CTA
- Forms that zoom on focus
- Slow-loading hero images
- Click-to-call not implemented

## Checkout Audit

### Friction Checklist
- [ ] Guest checkout available?
- [ ] Progress indicator shown?
- [ ] Security badges visible?
- [ ] Clear shipping/tax before payment?
- [ ] Multiple payment options?
- [ ] Error messages are helpful?
- [ ] Back button works correctly?

### Cart Abandonment Recovery
- Send email within 1 hour (not 24h)
- Include cart contents + images
- Consider incentive (free shipping > % off)
- 3-email sequence: reminder, urgency, last chance

## Competitor Audit

### What to Capture
1. Above-fold layout and CTA placement
2. Value prop messaging
3. Trust signals (logos, testimonials)
4. Form length and fields
5. Pricing presentation
6. Urgency/scarcity tactics
7. Mobile experience

### Scoring Template
| Element | Competitor A | Competitor B | Us |
|---------|--------------|--------------|-----|
| Clear CTA | 8 | 6 | 7 |
| Social proof | 9 | 7 | 5 |
| Form friction | 6 | 8 | 4 |
| Speed | 7 | 5 | 8 |

### legal.md

# CRO Legal Compliance

## Dark Patterns — Now Illegal

### EU (Digital Services Act, Article 25)
Since February 2024, explicitly banned:
- Interfaces that deceive or manipulate users
- Aggressive pop-ups and confusing consent buttons
- Confirm-shaming ("No thanks, I don't want to save money")
- Pre-checked boxes for additional services
- Hidden costs revealed at checkout (drip pricing)
- Fake urgency ("Only 2 left!" if false)
- Asymmetric choices (big "Accept" vs tiny "Decline")

**Penalty:** Up to 6% of global annual revenue

### California (CPRA)
Any UI that "subverts or impairs user choice":
- Opting out cannot be harder than opting in
- Must honor Global Privacy Control (GPC) signals
- Asymmetric friction invalidates consent

## A/B Testing & Consent

### Key Rule
Most A/B testing tools use cookies or identifiers = need consent BEFORE running tests in EU.

### What This Means
- Cannot A/B test users who haven't consented
- "Legitimate interest" does NOT cover analytics cookies
- The cookie banner itself CAN be A/B tested, but ALL variants must provide valid consent

### Valid Consent Requirements (All Variants)
1. Freely given (no coercion)
2. Specific (know what they're consenting to)
3. Informed (clear language)
4. Unambiguous (explicit action)

### Testing Without Consent
Only possible with:
- Truly anonymized data (no identifiers)
- Server-side testing without cookies
- First-party random assignment (no persistence)

## Price Display (EU Omnibus Directive)

### Requirements
- Show total price including taxes upfront
- No drip pricing (fees revealed at checkout)
- Price reduction claims must reference lowest price in prior 30 days

### Examples
❌ "Was €100, now €50" (if never actually sold at €100)
❌ Showing €50 then adding €15 "service fee" at checkout
✅ "€50" with all fees included from start
✅ "Was €80 (30-day low), now €50" with real history

## Testimonials (FTC Endorsement Guides)

### Requirements
- Must reflect genuine, recent experience
- Atypical results need disclaimer about typical outcomes
- Material connections must be disclosed (paid, gifted)
- Cannot cherry-pick only positive reviews

### Disclosure Examples
- "Sponsored", "Paid partnership", "Gifted product"
- Clear and conspicuous (not in tiny footer text)

## Personalization & GDPR

### When Personalizing Prices/Content
- Need legal basis: consent OR legitimate interest
- Must disclose when prices are personalized
- Users have right to opt out of profiling

### Legitimate Interest Requirements
1. Documented balancing test
2. User can reasonably expect it
3. Impact on user is proportionate
4. Easy opt-out available

## Urgency & Scarcity Rules

### What's Illegal
- Countdown timers that reset
- "Limited stock" claims that are false
- Inventory numbers that don't reflect reality
- "X people viewing this" if fabricated

### What's Allowed
- Real inventory counts (if accurate)
- Genuine sale end dates
- True "last chance" offers

## Compliance Checklist

Before launching any CRO change:
- [ ] Does it manipulate or deceive? → Remove
- [ ] Does it require consent? → Check banner covers it
- [ ] Are price claims accurate? → Verify with 30-day data
- [ ] Are testimonials real? → Check documentation
- [ ] Is urgency genuine? → Verify inventory/dates
- [ ] Can users easily undo/opt-out? → Test the reverse flow

## Documentation Requirements (GDPR Accountability)

Keep records of:
- Why each CRO change was made
- What data it uses
- Legal basis for processing
- Results of balancing tests (for legitimate interest)
- Test results and decisions

### testing.md

# A/B Testing Methodology

## Before Starting a Test

### Sample Size Calculation
```
n = (2 × (Zα + Zβ)² × p × (1-p)) / MDE²

Where:
- Zα = 1.96 (95% confidence)
- Zβ = 0.84 (80% power)
- p = baseline conversion rate
- MDE = minimum detectable effect
```

**Quick reference:**
| Baseline CVR | 5% MDE | 10% MDE | 20% MDE |
|--------------|--------|---------|---------|
| 2% | 30,000/variant | 8,000 | 2,000 |
| 5% | 12,000/variant | 3,000 | 800 |
| 10% | 6,000/variant | 1,500 | 400 |

### Test Duration
- Minimum 7 days (capture day-of-week effects)
- Maximum 4 weeks (avoid history effects)
- Never stop early on positive results

## Statistical Significance

### When to Call a Winner
- p-value < 0.05 (95% confidence)
- Reached pre-calculated sample size
- Test ran for minimum duration
- Result is consistent across segments

### Common Mistakes
- **Peeking** — Checking results daily inflates false positives
- **Multiple variants** — 4+ variants need Bonferroni correction
- **Ignoring segments** — Winner overall may lose in key segments
- **Novelty effect** — New always gets more attention initially

## Variant Generation Frameworks

### Headlines (test one at a time)
1. **Direct benefit:** "Get [outcome] in [timeframe]"
2. **Social proof:** "[Number] [people] already [action]"
3. **Curiosity gap:** "The [adjective] way to [outcome]"
4. **Pain-agitate:** "Stop [pain]. Start [benefit]"
5. **Specificity:** "[Specific number]% [improvement] in [metric]"

### CTAs
- Action verbs: Get, Start, Join, Claim, Unlock
- Add urgency: Now, Today, Free
- Reduce friction: No credit card, Cancel anytime
- Value-first: "Get my free X" vs "Sign up"

## Test Prioritization (ICE Framework)

Score each test idea 1-10:
- **Impact:** How much will conversion improve?
- **Confidence:** How sure are we this works?
- **Ease:** How easy to implement?

ICE Score = (Impact + Confidence + Ease) / 3

Prioritize highest scores first.

## Sequential Testing vs Fixed Horizon

### Fixed Horizon (Traditional)
- Pre-set sample size
- Wait until complete
- Higher validity

### Sequential Testing
- Can stop early if effect is large
- Requires adjusted significance thresholds
- Use tools like Optimizely's Stats Engine

## Post-Test Actions

1. **Document results** — Hypothesis, variants, metrics, learning
2. **Implement winner** — Ship immediately, don't delay
3. **Monitor post-ship** — Confirm live results match test
4. **Update playbook** — Add learning to patterns
5. **Plan follow-up** — Next iteration based on findings

### tools.md

# CRO Tools Reference

## Analytics Platforms

| Platform | Best For |
|----------|----------|
| Google Analytics 4 | Free, funnel analysis, traffic sources |
| Mixpanel | Event-based funnels, SaaS products |
| Amplitude | Behavioral cohorts, user paths |

**Key reports to check:**
- Funnel exploration (drop-off points)
- Path exploration (user journeys)
- Cohort analysis (retention)

## A/B Testing Tools

| Tool | Best For |
|------|----------|
| VWO | Visual editor, marketing teams |
| Optimizely | Enterprise, server-side testing |
| Google Optimize | Budget-conscious, GA integration |
| LaunchDarkly | Feature flags, product teams |

**Choosing a tool:**
- Low traffic (<5k/month): Use simpler tools or qualitative testing
- Medium traffic: VWO or AB Tasty
- High traffic: Optimizely or custom solution

## Heatmaps and Session Recording

| Tool | Best For |
|------|----------|
| Hotjar | All-in-one (heatmaps, recordings, feedback) |
| FullStory | Frustration detection, rage clicks |
| Microsoft Clarity | Free alternative, unlimited recordings |

**Use for:** Hypothesis generation, understanding WHY users drop off.

## Form Analytics

| Tool | Best For |
|------|----------|
| Zuko | Field-level analysis, enterprise |
| Hotjar Forms | Basic metrics, part of Hotjar suite |

**Key metrics:** Time per field, abandonment by field, error rates.

## Speed Testing

| Tool | Best For |
|------|----------|
| PageSpeed Insights | Quick Core Web Vitals check |
| WebPageTest | Detailed waterfall analysis |
| Lighthouse | CI integration, local testing |

**Remember:** Speed directly impacts conversion. A 1-second delay can reduce conversions by 7%.

## Recommended Stack by Stage

| Stage | Stack |
|-------|-------|
| Startup | GA4 + Clarity + PageSpeed |
| Growth | GA4 + Mixpanel + Hotjar + VWO |
| Scale | Amplitude + FullStory + Optimizely |

## Event Naming Convention

Use consistent naming across all tools:
```
[Object]_[Action]
form_started
form_submitted
checkout_initiated
purchase_completed
```

This enables cross-tool analysis and easier debugging.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cro",
  "displayName": "CRO / Chief Revenue Officer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771586375589,
    "commit": "https://github.com/openclaw/skills/commit/b0a54ec143c7ee49c150a4d73ebf863dabfa5737"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770990480632,
      "commit": "https://github.com/openclaw/skills/commit/bc54d2989d207b050c027b8aef4934a08c55a011"
    }
  ]
}
```

