---
name: "Paywall"
description: "Build high-converting paywalls for mobile apps and web with proven patterns, pricing strategies, and A/B testing."
---

## Triggers

Activate on: "create paywall", "subscription screen", "pricing page", "improve conversion", "paywall not converting", "free trial flow".

## Platform Differences

| Aspect | Mobile (iOS/Android) | Web (SaaS) |
|--------|---------------------|------------|
| Context | Full-screen takeover | Pricing page or modal |
| Timing | Onboarding, contextual, campaigns | Landing page, upgrade prompts |
| Billing | App Store / Play Store | Stripe, Paddle, etc. |
| Trials | Store-managed | Self-managed |
| Testing | Remote config, A/B tools | Standard web A/B |

See `mobile.md` for iOS/Android specifics. See `web.md` for SaaS pricing pages.

## Placement Strategy

| Type | When | Conversion share |
|------|------|------------------|
| Onboarding | After install, during setup | 40-60% of trials |
| Contextual | User hits premium feature | 20-30% |
| Upgrade button | Persistent in UI | 10-20% |
| Campaign | Push, email, in-app trigger | 5-15% |

**Rule:** Always have an onboarding paywall. Most conversions happen when motivation is highest.

See `placement.md` for timing and trigger strategies.

## Core Layout Elements

Every high-converting paywall includes:

1. **Value proposition** — What they get (benefits, not features)
2. **Plan options** — Usually 2-3, with one highlighted
3. **Price display** — Clear, with anchoring if applicable
4. **CTA** — Single action, prominent
5. **Trust signals** — Trial terms, cancel anytime, reviews

See `layout.md` for design patterns and examples.

## Pricing Display

| Pattern | Effect |
|---------|--------|
| Monthly equivalent | "Just $4.99/mo" for yearly |
| Savings badge | "Save 50%" on annual |
| Decoy plan | Makes target plan look better |
| Price anchoring | Show "was $X" or compare to alternatives |

**Default selection matters.** Pre-select the plan you want users to buy.

See `pricing.md` for plan structures and psychology.

## Copy Rules

- **Benefits over features.** "Unlimited exports" → "Never hit a limit"
- **Specific outcomes.** "Save 4 hours/week" beats "Save time"
- **Risk reversal.** "Cancel anytime" near CTA
- **Social proof.** "Join 50,000+ subscribers"

See `copy.md` for formulas by paywall type.

## Testing Priority

Test in this order (highest impact first):

1. **Price points** — Test every 6-12 months minimum
2. **Plan presentation** — Which plan is default, how many shown
3. **Layout** — Full redesigns, section order
4. **Copy** — Headlines, benefit framing
5. **Timing** — When paywall appears

**Rule:** Always A/B test paywall changes. Even "obvious" improvements can backfire.

See `testing.md` for metrics, sample sizes, and experiment design.

## Red Flags

Stop and fix:
- No onboarding paywall → Add one
- Only monthly plan → Add annual option
- Cluttered with options → Simplify to 2-3 plans
- No trial/guarantee → Add risk reversal
- Can't test remotely → Implement remote config

## [Additional Markdown]

### copy.md

# Paywall Copywriting

## Headline Formulas

### Outcome-Focused
```
Unlock [desired outcome]
```
- "Unlock unlimited creativity"
- "Unlock your full potential"

### Access-Focused
```
Get access to [premium thing]
```
- "Get access to all features"
- "Get access to 1,000+ templates"

### Transformation
```
Go from [current state] to [desired state]
```
- "Go from beginner to pro"
- "Go from chaos to organized"

### Direct Upgrade
```
Upgrade to [Plan name]
Go [Premium/Pro]
```
Simple, clear, no-nonsense.

---

## Benefit Copy

### Feature → Benefit Translation

| Feature | Benefit |
|---------|---------|
| Unlimited storage | Never run out of space |
| No ads | Distraction-free experience |
| Priority support | Get help when you need it |
| Offline mode | Use anywhere, no wifi needed |
| Advanced analytics | See what's working |
| Team sharing | Collaborate seamlessly |

### Benefit Writing Rules
1. Start with the user outcome
2. Be specific (numbers > vague claims)
3. Address the implied objection
4. Keep each benefit to one line

### Strong Benefit Examples
- ✓ "Export in 4K—your videos deserve it"
- ✓ "No limits. Create as much as you want."
- ✓ "Reply in minutes, not days"

### Weak Benefit Examples
- ✗ "Premium features"
- ✗ "Better experience"
- ✗ "More options"

---

## CTA Button Copy

### Free Trial CTAs
```
Start free trial
Start my 7-day trial
Try free for 7 days
Get started free
```

### Direct Purchase CTAs
```
Subscribe now
Upgrade to Pro
Get [Plan name]
Continue for $X.XX
```

### Rules
- Action verb first
- Include what they get
- Match the offer (trial vs purchase)
- Avoid generic "Submit" or "Continue"

---

## Trust Copy (Near CTA)

### Trial Terms
```
7-day free trial, then $X.XX/month
Cancel anytime during trial
No charge until trial ends
```

### Risk Reversal
```
Cancel anytime
30-day money-back guarantee
No commitment
No credit card required (if true)
```

### Social Proof Snippets
```
Join 2,000,000+ users
⭐ 4.8 on App Store
Trusted by teams at [logos]
```

---

## Plan Name Conventions

### Tier Names
| Pattern | Example |
|---------|---------|
| Good/Better/Best | Basic, Pro, Premium |
| Size-based | Starter, Growth, Enterprise |
| User-based | Individual, Team, Business |
| Feature-based | Free, Plus, Pro |

### Naming Rules
- Keep names short (1-2 words)
- Names should hint at value
- Avoid confusing similar names (Pro vs Premium)

---

## Discount Copy

### Savings Display
```
Save 50%
2 months free
$60 off
Best value
```

### Urgency (Use Sparingly)
```
Limited time offer
Offer ends [date]
Special launch pricing
```

**Warning:** Fake urgency violates app store guidelines.

### Discount Justification
```
Annual subscribers save 33%
Pay yearly, get 2 months free
Lock in this price
```

---

## Copy by Paywall Type

### Onboarding Paywall
- Focus on full value proposition
- List all premium benefits
- Emphasize trial (low risk)

Example:
```
Unlock Pro
✓ Unlimited exports
✓ All premium filters
✓ No watermarks
✓ Priority support

Start your 7-day free trial
Then $9.99/month. Cancel anytime.
```

### Contextual Paywall
- Focus on specific feature they wanted
- Show preview of what they'll get
- Shorter copy (they're mid-task)

Example:
```
This filter is Pro-only

Upgrade to use 200+ premium filters
and remove the watermark.

[Upgrade to Pro - $9.99/mo]
```

### Win-Back Paywall
- Acknowledge they left
- Offer incentive to return
- Show what's new

Example:
```
We've missed you!

Come back and get 50% off your first month.
Plus, check out our new features:
✓ [New feature 1]
✓ [New feature 2]

[Reactivate at 50% off]
```

---

## Localization Notes

### Region-Specific Patterns
- **US/EU:** Direct, feature-focused
- **LATAM:** Monthly price anchoring ("just $X.XX/month")
- **Asia:** Social proof, user counts

### Avoid in All Regions
- Slang that doesn't translate
- Idioms
- Humor that requires cultural context

### Numbers
- Use local currency symbol
- Consider local number formatting (1,000 vs 1.000)

---

## A/B Testing Copy

### High-Impact Tests
1. Headline (outcome vs feature focus)
2. Benefit framing (what you get vs what you avoid)
3. CTA text (trial vs purchase language)
4. Trust signals (which ones, where placed)

### Copy Test Tips
- Test one element at a time
- Headline tests move the needle most
- Small copy changes rarely have big impact
- Test meaning, not just words

### layout.md

# Paywall Layout Patterns

## Core Components

Every paywall needs these elements. Order matters.

### 1. Value Proposition (Top)
- Headline: What they get
- Subheadline or benefit list
- Visual: Product preview, illustration, or video

### 2. Plan Options (Middle)
- 2-3 plans displayed
- One highlighted as recommended
- Clear price and billing period

### 3. CTA (Prominent)
- Single action button
- Action-oriented text ("Start free trial")
- Visually distinct

### 4. Trust Signals (Near CTA)
- Trial terms visible
- "Cancel anytime"
- Social proof or reviews

### 5. Dismiss Option (Required)
- X button or "Not now" link
- Don't hide it (app store compliance)

---

## Mobile Layout Patterns

### Pattern 1: Feature Carousel + Plans

```
┌─────────────────────────┐
│   [Swipeable benefits]  │
│   ●  ○  ○  ○  ○        │
├─────────────────────────┤
│ [Weekly] [Yearly ✓]     │
│          BEST VALUE     │
├─────────────────────────┤
│  [ Continue - $X.XX ]   │
│  Cancel anytime · ⭐4.8 │
└─────────────────────────┘
                      [✕]
```

Best for: Apps with multiple features to showcase

### Pattern 2: Single Focus + Plans

```
┌─────────────────────────┐
│    🎨 Go Premium        │
│                         │
│  ✓ Unlimited exports    │
│  ✓ No watermarks        │
│  ✓ Priority support     │
├─────────────────────────┤
│ [Monthly $9] [Year $49] │
├─────────────────────────┤
│  [ Start 7-day trial ]  │
│  Then $49/year          │
└─────────────────────────┘
                      [✕]
```

Best for: Simple upgrade, clear value prop

### Pattern 3: Full-Screen Visual

```
┌─────────────────────────┐
│                         │
│    [Hero image/video]   │
│                         │
│    Unlock Everything    │
│    Join 2M+ creators    │
├─────────────────────────┤
│  [ Start free trial ]   │
│  7 days free, then $X   │
│       Skip for now      │
└─────────────────────────┘
```

Best for: Visual apps, content apps

### Pattern 4: Comparison View

```
┌─────────────────────────┐
│      Free vs Pro        │
├──────────┬──────────────┤
│ Free     │ Pro          │
├──────────┼──────────────┤
│ 5 proj   │ Unlimited ✓  │
│ Ads      │ No ads ✓     │
│ Basic    │ All tools ✓  │
├──────────┴──────────────┤
│  [ Upgrade to Pro ]     │
└─────────────────────────┘
```

Best for: Clear free/paid differentiation

---

## Web Layout Patterns

### Pattern 1: Three-Column Plans

```
┌─────────┬─────────┬─────────┐
│  FREE   │   PRO   │ BUSINESS│
│         │ Popular │         │
├─────────┼─────────┼─────────┤
│   $0    │  $29    │   $99   │
│         │  /mo    │   /mo   │
├─────────┼─────────┼─────────┤
│ ✓ A     │ ✓ A     │ ✓ A     │
│ ✓ B     │ ✓ B     │ ✓ B     │
│ ✗ C     │ ✓ C     │ ✓ C     │
│ ✗ D     │ ✗ D     │ ✓ D     │
├─────────┼─────────┼─────────┤
│[Get free]│[Start] │[Contact]│
└─────────┴─────────┴─────────┘
```

Standard SaaS pricing page layout.

### Pattern 2: Two Plans + Enterprise

```
┌───────────────┬───────────────┐
│     PRO       │   BUSINESS    │
│   For indie   │   For teams   │
├───────────────┼───────────────┤
│     $19       │      $49      │
├───────────────┼───────────────┤
│    [Start]    │    [Start]    │
└───────────────┴───────────────┘

Need more? Contact us for Enterprise
```

Simpler, works for focused products.

---

## Visual Hierarchy Rules

### Size
- Headline: Largest text
- Price: Second largest
- CTA button: Visually dominant
- Fine print: Smallest (but readable)

### Color
- Recommended plan: Accent color border/background
- CTA: Brand color, high contrast
- Secondary actions: Muted

### Spacing
- Group related elements
- White space around CTA
- Don't crowd the plan options

---

## Mobile-Specific Considerations

### Thumb Zone
- CTA in bottom 1/3 (easy reach)
- Dismiss button in corner (accessible but not prominent)

### Scroll Behavior
- Above-fold: Value prop + plans visible
- Below-fold: Feature details, reviews, FAQ

### Screen Sizes
- Test on smallest supported device
- Plan cards may need to stack vertically on small screens

---

## Dark vs Light Background

| Dark | Light |
|------|-------|
| Premium, sophisticated feel | Clean, approachable |
| Good for media/entertainment | Good for productivity/utility |
| Text needs high contrast | More forgiving on contrast |
| Photos/videos pop | Icons and illustrations work well |

**Test both.** Results vary by audience.

---

## Animation & Motion

### Effective Uses
- Carousel auto-advance (subtle)
- CTA button pulse (once, on load)
- Value prop fade-in
- Confetti on purchase (celebration)

### Avoid
- Distracting loops
- Slow animations that delay interaction
- Motion that obscures content

---

## Accessibility Checklist

- [ ] Sufficient color contrast (4.5:1 minimum)
- [ ] Price readable without squinting
- [ ] CTA button large enough (44pt minimum tap target)
- [ ] Screen reader compatible
- [ ] Dismiss option keyboard accessible

### mobile.md

# Mobile App Paywalls

## iOS vs Android Differences

| Aspect | iOS | Android |
|--------|-----|---------|
| Pricing flexibility | Limited (manual per-country) | Better (bulk updates) |
| Introductory offers | One active at a time | More flexible |
| Review process | Strict, watches for dark patterns | Faster, less strict |
| User spending | Higher average | Lower, more price sensitive |
| Trial management | Store-managed | Store-managed |

## iOS-Specific Rules

### App Store Guidelines
- No fake urgency ("Offer expires in 5 minutes" with fake timer)
- Clear pricing before purchase
- Easy cancellation path
- No hiding subscription terms
- Restore purchases button required

### Introductory Offers
Only ONE can be active per subscription group:
- Free trial (7 days, 14 days, 1 month common)
- Pay-up-front discount
- Pay-as-you-go discount

**Can't combine:** Free trial AND discount simultaneously on iOS.

### Pricing Tools
- App Store Connect is tedious for multi-country pricing
- Use Pricetag or similar API tools for bulk management
- Test prices in smaller markets first

---

## Android-Specific Rules

### Play Store Advantages
- Bulk pricing updates across countries
- More flexible offer combinations
- Faster review process
- Better promotional code system

### Play Store Constraints
- Pattern Day Trading-style rules coming
- Increasing transparency requirements
- Must show price before any interaction

---

## Native vs Web-Based Paywalls

| Native | Web-Based (WebView) |
|--------|---------------------|
| Faster loading | Slower initial load |
| Platform-specific UI | Cross-platform consistent |
| Harder to update | Update without app release |
| Better UX | Can feel less native |

**Recommendation:** Use native for production, web-based for rapid A/B testing.

### Third-Party Tools
- **RevenueCat** — Native paywalls, strong analytics
- **Superwall** — Web-based, fast iteration
- **Purchasely** — Native, no-code builder
- **Adapty** — Native + A/B testing

---

## Mobile Paywall Patterns

### Full-Screen Takeover
Most common. Blocks content until dismissed or purchased.
- Use during onboarding
- Ensure clear dismiss option (Apple requires this)

### Bottom Sheet
Slides up from bottom. Less aggressive.
- Good for contextual triggers
- Feels less intrusive

### Card Modal
Centered card with slight background dim.
- Premium feel
- Good for limited-time offers

### Inline Upgrade
Embedded in content feed or feature list.
- Non-blocking
- Good for "upgrade to unlock" features

---

## Mobile-Specific UI Elements

### Product Badges
Guide users to preferred plan:
- "Best Value" on annual
- "Most Popular" (social proof)
- "Save X%" with calculation

### Plan Cards
Horizontal layout common on mobile:
```
[Weekly] [Monthly ★] [Yearly]
  $9.99    $4.99/mo    $29.99
           BEST VALUE
```

### Benefit Carousels
Swipeable cards showing features:
- 3-5 slides max
- Include screenshots or illustrations
- Auto-advance optional (test it)

### Social Proof
- App Store rating badge
- User count ("Join 2M+ users")
- Testimonial cards (real names, photos)

---

## Restore Purchases

**Required on iOS.** Users who reinstall need to restore.

Placement options:
- Small link at bottom of paywall
- Settings screen
- Both (recommended)

Text: "Restore Purchases" or "Already subscribed?"

---

## Trial Best Practices

### Trial Length
| App Type | Recommended |
|----------|-------------|
| Utility/Productivity | 7 days |
| Content/Media | 7-14 days |
| Fitness/Health | 14 days |
| Education | 7 days |

### Trial Conversion Tactics
- Remind users before trial ends (push/email)
- Show value during trial ("You've used X 15 times")
- Extend trial for engaged non-converters

### No Trial Alternative
Some apps skip trials entirely:
- Lower CAC (no trial-hoppers)
- Attracts committed users
- Test both approaches

### placement.md

# Paywall Placement Strategy

## The Four Placement Types

### 1. Onboarding Paywall

**When:** After install, during initial setup flow
**Why it works:** Motivation is highest right after download

```
Install → Onboarding slides → Paywall → App
```

**Conversion share:** 40-60% of all trial starts
**Best practices:**
- Show after 2-3 value-demonstrating screens
- Offer free trial (removes friction)
- Include skip/dismiss option (required by app stores)

**Timing variants to test:**
- Before any app usage (aggressive)
- After completing profile/setup
- After first value moment (e.g., first photo edited)

---

### 2. Contextual Paywall

**When:** User attempts to use a premium feature
**Why it works:** User demonstrated intent

**Trigger examples:**
- Export in high resolution
- Use premium filter/effect
- Access gated content
- Exceed free tier limits

**Best practices:**
- Explain what they're trying to access
- Show preview of premium result if possible
- Offer alternative (watch ad, invite friend)

**Conversion share:** 20-30%

---

### 3. Persistent Upgrade Button

**When:** Always visible in UI
**Why it works:** Ready-to-convert users have a path

**Placement options:**
- Profile/settings screen
- Navigation menu
- Feature toolbar
- Dashboard header

**Best practices:**
- Subtle but findable
- Use "Pro" badge or crown icon
- Don't clutter core experience

**Conversion share:** 10-20%

**Case study:** Adding an upgrade button increased revenue 10-20% at Avast.

---

### 4. Campaign Paywall

**When:** Triggered by marketing campaigns or events
**Why it works:** Creates urgency and reaches lapsed users

**Trigger mechanisms:**
- Push notification
- Email deeplink
- In-app event (app open after X days)
- Special occasion (Black Friday)

**Best practices:**
- Time-limited offers create urgency
- Personalize based on user segment
- Don't over-trigger (fatigue)

**Conversion share:** 5-15%

**Tools:** Superwall, OneSignal, Braze

---

## Placement Decision Matrix

| User State | Best Placement |
|------------|----------------|
| Just installed | Onboarding paywall |
| Engaged free user | Contextual trigger |
| Hit feature limit | Contextual paywall |
| Lapsed user (7+ days) | Campaign paywall |
| Active but free | Upgrade button + campaign |

---

## Timing Optimization

### Onboarding Timing Tests

| Timing | Pros | Cons |
|--------|------|------|
| Before app use | Highest reach | No value shown yet |
| After profile setup | Invested user | May feel early |
| After first action | Value demonstrated | Lower reach |
| After 3 actions | Strong engagement signal | Much lower reach |

**Recommendation:** Test timing. For most apps, "after 2-3 onboarding screens" wins.

---

### Contextual Trigger Timing

**Show paywall when:**
- Feature is attempted (not on feature discovery)
- Limit is hit (not approaching)
- Value is clear (they know what they're missing)

**Don't show when:**
- User is mid-task (frustrating)
- User just dismissed a paywall (<24h)
- User is in first session (unless onboarding)

---

### Campaign Trigger Rules

**Good triggers:**
- App open after 3+ days inactive
- Specific achievement unlocked
- Content consumed milestone
- End of content/level

**Bad triggers:**
- Every app open (fatigue)
- Mid-content consumption
- During user's first week

---

## Frequency Capping

Never show paywall more than:
- 1x per session (unless different trigger)
- 1x per 24h (campaign paywalls)
- 3x per week total

**Store respect:** App stores watch for aggressive paywalls. Keep dismiss option clear.

---

## Soft vs Hard Paywalls

### Hard Paywall
- Blocks all access until purchase/trial
- Higher conversion per impression
- Lower free user retention
- Common in: Newspapers, premium content apps

### Soft Paywall
- Limits access (X free articles, Y free exports)
- Builds engagement first
- Higher reach, lower conversion rate
- Common in: Productivity, utilities, freemium games

### Metered Paywall
- X free uses per day/week/month
- User decides when to convert
- Good for showing value repeatedly
- Common in: News, AI tools, creative apps

---

## A/B Testing Placement

Test these placement variations:
1. **Onboarding position:** Slide 3 vs slide 5 vs post-setup
2. **Contextual trigger:** Feature attempt vs limit reached
3. **Campaign timing:** App open vs achievement vs day 7
4. **Frequency:** 1x/day vs 1x/3 days vs 1x/week

### pricing.md

# Paywall Pricing Strategy

## Plan Structures

### Two Plans
```
Free → Pro
```
- Simplest decision
- Clear upgrade path
- Works for single-feature products

### Three Plans (Most Common)
```
Free → Pro → Business/Team
```
- Good/better/best psychology
- Middle plan often converts best (decoy effect)
- Covers individual and team segments

### Four Plans
```
Free → Starter → Pro → Enterprise
```
- More price discrimination
- Risk: decision paralysis
- Only if segments are truly distinct

---

## Billing Periods

### Standard Options
| Period | Use case |
|--------|----------|
| Monthly | Low commitment, testing |
| Annual | Best LTV, lower churn |
| Lifetime | Controversial—use carefully |
| Weekly | High-frequency apps, aggressive |

### Annual vs Monthly Ratio
**Standard:** Annual = 10 months of monthly (17% discount)
**Aggressive:** Annual = 6-8 months of monthly (33-50% discount)

**Always show monthly equivalent** for annual plans:
- ✓ "$4.99/mo billed annually"
- ✗ "$59.88/year" (harder to process)

---

## Price Anchoring

### High-to-Low
Show expensive option first:
```
Enterprise $299 → Pro $49 → Free
```
Makes Pro seem reasonable.

### Versus Alternatives
"Less than your daily coffee"
"Cheaper than [competitor]"

### Savings Display
Show what they save with annual:
- "Save $60/year"
- "2 months free"
- "Save 33%"

---

## The Decoy Effect

Add a plan that makes your target plan look better:

**Without decoy:**
```
Monthly: $9.99
Annual: $59.99
```
Many choose monthly.

**With decoy:**
```
Monthly: $9.99
6-month: $54.99  ← Decoy (bad value)
Annual: $59.99   ← Now looks great
```

The decoy makes annual obviously better.

---

## Trial Strategy

### Trial Types
| Type | Mechanics |
|------|-----------|
| Free trial | Full access, then paywall |
| Freemium | Limited free tier forever |
| Metered | X free uses per period |
| Reverse trial | Start paid, keep free tier |

### Trial Length by Category
| Category | Recommended |
|----------|-------------|
| Productivity | 7 days |
| Content/Media | 7-14 days |
| Fitness/Health | 14 days |
| B2B SaaS | 14-30 days |

### Trial Conversion Tactics
- Remind before trial ends (email, push)
- Show usage during trial ("You've saved 4 hours")
- Offer extension for engaged non-converters
- Ask why if they don't convert (feedback)

---

## Discount Strategy

### Discount Types
1. **Introductory offer** — First period discounted
2. **Win-back offer** — For churned users
3. **Exit offer** — When user tries to cancel
4. **Campaign offer** — Time-limited (Black Friday)

### When to Discount
- User hasn't converted after 30+ days
- User is about to churn
- Special occasions (test this—sometimes no discount wins)

### Discount Amount
- 20-30%: Standard promotional
- 40-50%: Aggressive/win-back
- 50%+: Only for special occasions

**Warning:** Frequent discounts train users to wait for deals.

---

## Regional Pricing

### Price Sensitivity by Region
| Region | Price sensitivity | Recommendation |
|--------|------------------|----------------|
| US | Low | Full price |
| EU | Medium | Full or slight discount |
| LATAM | High | 30-50% lower |
| SEA | High | 40-60% lower |
| India | Very high | 50-70% lower |

### Implementation
- Use purchasing power parity (PPP)
- Apple/Google have regional pricing tools
- Test before assuming (some markets surprise you)

### Localization Beyond Price
- Show local currency
- Use local payment methods
- Localize benefit copy (monthly anchoring works better in LATAM)

---

## Pricing Psychology

### Charm Pricing
- $9.99 vs $10 — works less than it used to
- $29 vs $30 — minimal difference
- For premium: round numbers can signal quality

### Price Endings
- .99: Budget-friendly signal
- .00: Premium, simple
- .95: Slightly less "salesy" than .99

### Price Presentation
**Do:**
- Show savings clearly
- Default to recommended plan
- Display monthly equivalent

**Don't:**
- Hide the price
- Use confusing per-seat math
- Change price on checkout

---

## Testing Pricing

### What to Test
1. **Price points** — Higher and lower than current
2. **Discount amounts** — Is 20% as effective as 30%?
3. **Trial length** — 7 vs 14 days
4. **Default plan** — Annual vs monthly pre-selected
5. **Display format** — Monthly equivalent vs total

### Metrics to Track
- **Conversion rate** — % who start trial/purchase
- **ARPU** — Average revenue per user
- **Trial-to-paid** — % of trials that convert
- **LTV** — Lifetime value (harder, but crucial)

### Testing Cadence
- Price tests: Every 6-12 months
- New markets: Test before assuming lower prices
- Major changes: A/B test, don't just ship

### testing.md

# Paywall A/B Testing

## Core Principles

### 1. Always Be Testing
Every paywall change should be A/B tested. Even "obvious" improvements fail 50% of the time.

### 2. Velocity Matters
More tests = more learnings = more revenue. Aim for 2-4 tests per month on paywalls.

### 3. Statistical Rigor
Bad test design leads to bad decisions. Get the fundamentals right.

---

## Key Metrics

### Primary Metrics
| Metric | Definition | Why it matters |
|--------|------------|----------------|
| Conversion rate | % of paywall views → trial/purchase | Direct impact |
| ARPU | Revenue ÷ all users | Captures price × conversion |
| Trial-to-paid | % of trials → paid | Trial quality signal |

### Secondary Metrics
| Metric | Definition | Watch for |
|--------|------------|-----------|
| Time to convert | Days from install → purchase | Urgency impact |
| Cancellation rate | % who cancel in period | Price sensitivity |
| LTV | Lifetime revenue per user | Long-term impact |

### Metric Hierarchy
1. **Short-term:** Conversion rate, ARPU
2. **Medium-term:** Trial-to-paid, 7-day cancellation
3. **Long-term:** LTV, 13-month revenue projection

**Warning:** A change that boosts conversion but increases cancellations can hurt long-term revenue.

---

## Sample Size Calculator

### Minimum Sample Per Variant

| Baseline Rate | Detectable Lift | Sample Needed |
|---------------|-----------------|---------------|
| 2% | 20% | ~10,000 |
| 5% | 20% | ~4,000 |
| 10% | 20% | ~2,000 |
| 20% | 20% | ~1,000 |

**Rule of thumb:** Need 100+ conversions per variant for reliable results.

### Duration
- Run test for full week minimum (day-of-week effects)
- Don't peek and stop early
- Set duration before starting

---

## Test Design

### Control vs Variant
- **Control:** Current paywall (A)
- **Variant:** New paywall (B)
- Split traffic 50/50 for fastest results
- Use 90/10 or 80/20 if variant is risky

### Randomization
- Randomize by user ID, not session
- Same user should always see same variant
- Check for selection bias (device type, geo, etc.)

### What NOT to Do
- ❌ Stop test when you see a winner (peeking)
- ❌ Run multiple tests on same screen simultaneously
- ❌ Change variant mid-test
- ❌ Ignore statistical significance

---

## Test Prioritization

### Impact × Effort Matrix

| Test Type | Impact | Effort | Priority |
|-----------|--------|--------|----------|
| Price points | High | Low | 1st |
| Plan display | High | Medium | 2nd |
| Layout redesign | High | High | 3rd |
| Headline copy | Medium | Low | 4th |
| Button color | Low | Low | Last |

### Prioritization Questions
1. How much of paywall traffic does this affect?
2. How big could the impact be?
3. How confident are we in the hypothesis?
4. How hard is implementation?

---

## Common Test Ideas

### Pricing Tests
- [ ] Different price points (±20%)
- [ ] Monthly vs annual default
- [ ] Discount amount (20% vs 30% vs 50%)
- [ ] Trial length (7 vs 14 days)

### Layout Tests
- [ ] Number of plans shown (2 vs 3)
- [ ] Plan card layout (horizontal vs vertical)
- [ ] Feature list vs carousel
- [ ] Dark vs light background

### Copy Tests
- [ ] Headline (outcome vs feature focus)
- [ ] Benefit framing
- [ ] CTA text variations
- [ ] Social proof type (reviews vs logos vs numbers)

### Placement Tests
- [ ] Onboarding timing (slide 3 vs slide 5)
- [ ] Contextual trigger point
- [ ] Campaign frequency

---

## Analyzing Results

### Statistical Significance
- Target 95% confidence (p < 0.05)
- Don't trust results below 90% confidence
- Use proper calculators (not gut feel)

### Segment Analysis
After overall winner is determined:
- New vs returning users
- iOS vs Android
- High-value vs low-value users
- Geographic segments

**Warning:** Segment analysis is exploratory. Don't cherry-pick winning segments.

### Documenting Results

For every test, record:
```
Test: [Name]
Hypothesis: [What we expected]
Variants: [A vs B description]
Duration: [Dates]
Sample: [N per variant]
Results: [Conversion rates, confidence]
Winner: [A/B/Inconclusive]
Learning: [What we learned]
Next: [Follow-up tests]
```

---

## Tools

### Mobile A/B Testing
- **RevenueCat** — Paywall experiments built-in
- **Superwall** — Remote paywalls + A/B
- **Firebase A/B Testing** — General purpose
- **Optimizely** — Enterprise

### Web A/B Testing
- **PostHog** — Open source, feature flags
- **LaunchDarkly** — Feature flags + experiments
- **VWO** — Visual editor + testing
- **Optimizely** — Enterprise

### Analytics
- **Amplitude** — User behavior, funnels
- **Mixpanel** — Event analytics
- **RevenueCat** — Subscription analytics

---

## Testing Cadence

### Recommended Schedule
- **Price testing:** Every 6-12 months
- **Layout testing:** Continuous (always have one running)
- **Copy testing:** When layout is stable
- **Placement testing:** Quarterly

### After Launch
1. Week 1-2: Collect baseline data
2. Week 3+: Start first test (pricing recommended)
3. Ongoing: 2-4 tests per month

### Seasonal Considerations
- Holiday periods may skew results
- Back-to-school, New Year, summer affect different apps
- Document seasonality for future reference

---

## Common Mistakes

### Test Design Mistakes
- Stopping test early because variant "looks good"
- Running too many variants (A/B/C/D/E)
- Not accounting for novelty effect
- Ignoring long-term metrics

### Analysis Mistakes
- Celebrating small lifts (2% lift with low confidence)
- Segment cherry-picking
- Ignoring negative secondary metrics
- Not documenting learnings

### Implementation Mistakes
- Variant shows to wrong users (randomization bug)
- Variant differs in unintended ways
- Mobile vs web inconsistency
- Not QA-ing variants before launch

### web.md

# Web/SaaS Pricing Pages

## Pricing Page vs In-App Paywall

| Pricing Page | In-App Upgrade |
|--------------|----------------|
| Pre-signup decision | Post-signup upsell |
| Compare all plans | Highlight upgrade path |
| SEO-indexed | Authenticated only |
| Longer consideration | Quick decision |

---

## Pricing Page Structure

```
Hero (headline + subheadline)
↓
Plan cards (2-4 tiers)
↓
Feature comparison table (expandable)
↓
FAQ
↓
Social proof
↓
Final CTA
```

---

## Plan Card Anatomy

Each plan card should include:

1. **Plan name** — Free, Pro, Business, Enterprise
2. **Price** — Monthly/annual toggle above cards
3. **Billing period** — "/month" or "/user/month"
4. **Primary CTA** — "Start free trial", "Get started"
5. **Feature list** — 5-8 key features
6. **Highlight** — "Most popular" badge on recommended plan

### Plan Card Layout
```
┌─────────────────┐
│     PRO         │
│   MOST POPULAR  │
├─────────────────┤
│    $29/mo       │
│  billed annually│
├─────────────────┤
│ ✓ Feature 1     │
│ ✓ Feature 2     │
│ ✓ Feature 3     │
│ ✓ Feature 4     │
│ ✓ Feature 5     │
├─────────────────┤
│ [Start trial]   │
└─────────────────┘
```

---

## How Many Plans?

| # Plans | When |
|---------|------|
| 2 | Simple product, clear free/paid split |
| 3 | Most common. Free → Pro → Business |
| 4 | Enterprise segment + self-serve |
| 5+ | Usually too many. Confuses users. |

**Decoy effect:** The middle plan often converts best when framed between budget and premium options.

---

## Monthly vs Annual Toggle

### Display Options
- Toggle switch (most common)
- Tabs
- Radio buttons

### Annual Discount
Standard: 15-20% off monthly equivalent
Aggressive: 30-50% (often called "2 months free")

### Default Selection
**Always default to annual.** Higher LTV, lower churn.

Show monthly equivalent: "$29/mo billed annually" not just "$348/year"

---

## Feature Comparison Table

### Rules
- Lead with features that differentiate paid plans
- Use checkmarks and X marks (not "unlimited" vs "limited")
- Group features into categories
- Make it scannable
- Collapsible on mobile

### Table Structure
```
| Feature          | Free | Pro | Business |
|------------------|------|-----|----------|
| Projects         | 3    | ∞   | ∞        |
| Team members     | 1    | 5   | ∞        |
| Storage          | 1GB  | 50GB| 500GB    |
| Priority support | ✗    | ✓   | ✓        |
| Custom domain    | ✗    | ✗   | ✓        |
```

---

## Enterprise Tier

### When to Include
- B2B product
- Deals over $10K/year expected
- Custom requirements common

### Enterprise Card Content
- "Contact sales" or "Book a demo" CTA
- "Everything in Business, plus:"
- SSO, SLA, dedicated support, custom contracts
- No public price (negotiate)

---

## FAQ Section

### Must-Answer Questions
- Can I change plans later?
- What happens when trial ends?
- Do you offer refunds?
- Is there a free tier?
- What payment methods do you accept?

### Format
Accordion/collapsible. 5-8 questions max.

---

## Trust Elements

### Near Pricing
- "Cancel anytime"
- "No credit card required" (if true for trial)
- "30-day money-back guarantee"
- Security badges (SOC 2, GDPR)

### Social Proof
- Customer logos
- "Trusted by X,000 teams"
- G2/Capterra ratings

---

## In-App Upgrade Prompts

### Contextual Triggers
- User hits feature limit
- User tries premium feature
- Usage milestone ("You've created 100 projects!")
- Trial ending soon

### Upgrade Modal Content
1. What they're missing (feature they just hit)
2. What they get with upgrade
3. Price + CTA
4. "Maybe later" option

### Banner Prompts
Persistent but dismissible upgrade banners:
- Top of dashboard
- Feature sidebar
- Settings page

---

## Checkout Flow

### Reduce Friction
- Pre-fill known info (email, name)
- Minimal form fields
- Show order summary
- Apply discount codes
- Multiple payment methods

### Post-Checkout
- Confirmation page with next steps
- Welcome email with onboarding
- In-app celebration/confetti (tastefully)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "paywall",
  "displayName": "Paywall",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770904623011,
    "commit": "https://github.com/openclaw/skills/commit/f0437281f2b8b19ed2983660ff191c5dcc839041"
  },
  "history": []
}
```

