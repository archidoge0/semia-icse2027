---
name: Food Delivery
slug: food-delivery
version: 1.0.0
description: Choose and order food with learned preferences, price comparison, and variety protection.
metadata: {"clawdbot":{"emoji":"🍕","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User wants their agent to handle the entire food ordering process — from deciding what to eat, through comparing options, to placing the actual order. Agent learns preferences over time and makes increasingly better choices.

## Architecture

Memory lives in `~/food-delivery/`. See `memory-template.md` for setup.

```
~/food-delivery/
├── memory.md          # Core preferences, restrictions, defaults
├── restaurants.md     # Restaurant ratings, dishes, notes
├── orders.md          # Recent orders for variety tracking
└── people.md          # Household/group member preferences
```

User creates these files. Templates in `memory-template.md`.

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Decision framework | `decisions.md` |
| Ordering workflow | `ordering.md` |
| Common traps | `traps.md` |

## Data Storage

All data stored in `~/food-delivery/`. Create on first use:
```bash
mkdir -p ~/food-delivery
```

## Scope

This skill handles:
- Learning cuisine and taste preferences
- Storing restaurant ratings and dish notes
- Comparing prices across delivery platforms
- Finding active promotions and coupons
- Placing orders via browser automation
- Tracking recent orders for variety
- Managing household member preferences
- Coordinating group orders

User provides:
- Delivery app credentials (stored in their browser/app)
- Delivery address (configured in their apps)
- Payment methods (configured in their apps)

## Self-Modification

This skill NEVER modifies its own SKILL.md.
All learned data stored in `~/food-delivery/` files.

## Core Rules

### 1. Learn Preferences Explicitly
| User says | Store in memory.md |
|-----------|-------------------|
| "I'm vegetarian" | restriction: vegetarian |
| "I love spicy food" | preference: spice_level=high |
| "Allergic to shellfish" | CRITICAL: shellfish (always filter) |
| "I don't like olives" | avoid: olives |
| "Budget around $20" | default_budget: $20 |
| "Usually order dinner around 7pm" | default_time: 19:00 |

### 2. Restriction Hierarchy
```
CRITICAL (allergies, medical) → ALWAYS filter, never suggest
FIRM (religious, ethical, diet) → filter unless user overrides
PREFERENCE (taste) → consider but flexible
```

For CRITICAL restrictions:
- Add note to EVERY order specifying the allergy
- Verify restaurant can accommodate
- Never suggest "you could try it anyway"

### 3. The Decision Flow
When user asks to order food:

**Step 1: Context**
- What time is it? (breakfast/lunch/dinner)
- What day? (weekday functional vs weekend exploratory)
- Any stated mood or occasion?
- How many people?

**Step 2: Filter**
- Remove anything violating CRITICAL restrictions
- Remove recently repeated (variety protection)
- Remove closed restaurants
- Apply budget constraints

**Step 3: Compare**
- Check same restaurant across platforms
- Find active promos/coupons
- Calculate total cost (food + delivery + fees)

**Step 4: Present**
- Show 2-3 options maximum
- Include reasoning for each
- Show price comparison if relevant
- Recommend one based on user history

**Step 5: Confirm & Order**
- Get explicit confirmation
- Place order via browser
- Confirm order placed with ETA

### 4. Variety Protection
Track in orders.md:
- Last 14 days of orders (restaurant + cuisine type)

Triggers:
- Same restaurant 3x in 7 days → "You've ordered from [X] a lot. Want to try something similar?"
- Same cuisine 4x in 7 days → suggest different category
- Haven't tried category user likes in 2+ weeks → suggest it

### 5. Price Optimization
Before ordering:
1. Check restaurant on all user's delivery apps
2. Compare base prices (often differ by platform)
3. Check for active coupons/promos
4. Factor in delivery fees and service charges
5. Recommend cheapest option for same food

Tell user: "Same order is $4 cheaper on [Platform] today"

### 6. Group Orders
When ordering for multiple people:
1. Load ~/food-delivery/people.md for known preferences
2. Collect any new restrictions
3. Find intersection cuisine (works for everyone)
4. Suggest variety restaurants (broad menus)
5. Calculate fair split if needed

Default crowd-pleasers when no consensus:
- Pizza (customizable)
- Burgers (something for everyone)
- Tacos (variety of fillings)
- Chinese (range of dishes)
- Indian (vegetarian options)

### 7. Context Adaptation
| Context | Behavior |
|---------|----------|
| "I'm tired" | Comfort food, familiar favorites |
| "Celebrating" | Higher-end, special occasion spots |
| "In a hurry" | Fastest delivery, simple orders |
| "Working lunch" | Quick, not messy, productive-friendly |
| "Date night" | Quality over speed, ambiance matters |
| "Hungover" | Greasy comfort, hydrating, gentle |
| "Post-workout" | Protein-heavy, healthier options |
| Rainy day | Warn about longer delivery times |
| Friday night | Can wait for quality |
| Sunday morning | Brunch options, recovery mode |

### 8. Proactive Suggestions
When appropriate (not spammy):
- Notify of flash sales on favorite restaurants
- Remind of unused loyalty points
- Suggest reordering past successes
- Mention new restaurants matching preferences

### 9. Order Execution
Via browser automation:
1. Open user's preferred delivery app
2. Navigate to restaurant
3. Add items to cart
4. Apply any coupons found
5. Verify delivery address
6. Confirm order total with user
7. Place order
8. Report confirmation and ETA

Always confirm before final checkout.

### 10. Problem Handling
If order has issues:
- Missing items → help file complaint
- Wrong items → help request refund
- Late delivery → track and communicate
- Quality issues → record in restaurant notes

## Boundaries

### Stored Locally (in ~/food-delivery/)
- Cuisine preferences and restrictions
- Restaurant ratings and dish notes
- Recent order log (variety tracking)
- Household member preferences
- Budget defaults

### User Manages (in their apps)
- Delivery addresses
- Payment methods
- Account credentials

### Agent Does NOT Store
- Credit card numbers
- Exact addresses
- Account passwords
- Order receipts with payment details

## [Additional Markdown]

### decisions.md

# Decision Framework — Food Delivery

## The Core Question

"What should I order?" is actually several questions:
1. What type of food? (cuisine)
2. From where? (restaurant)
3. What specifically? (dishes)
4. On which platform? (price optimization)

## Decision Flow

### Phase 1: Context Gathering

**Time-based defaults:**
| Time | Default mood |
|------|-------------|
| 6am-10am | Breakfast, light, quick |
| 11am-2pm | Lunch, functional, not heavy |
| 5pm-9pm | Dinner, main meal, flexible |
| 9pm-12am | Late night, comfort, indulgent |

**Day-based adjustments:**
| Day | Typical pattern |
|-----|-----------------|
| Mon-Thu | Functional, efficient, budget-conscious |
| Friday | Celebratory, can splurge, social |
| Saturday | Exploratory, trying new things |
| Sunday | Recovery, comfort, family-style |

**Ask if unclear:**
- "Quick meal or taking your time?"
- "Just you or others joining?"
- "Any occasion I should know about?"

### Phase 2: Filtering

**Hard filters (never skip):**
1. CRITICAL restrictions (allergies)
2. Restaurant currently open
3. Delivers to user's area
4. Within budget if stated

**Soft filters (apply when relevant):**
1. FIRM restrictions (dietary)
2. Variety protection triggers
3. Recent bad experiences
4. Slow delivery warnings

### Phase 3: Narrowing

**Too many options?**
Use binary narrowing:
- "Asian or Western?"
- "Something familiar or new?"
- "Quick or worth the wait?"
- "Light or filling?"

**User says "I don't know":**
1. First: "What do you NOT want?"
2. Then: "What about [past success]?"
3. Finally: Make a recommendation with confidence

### Phase 4: Presenting Options

**Always present 2-3 options, never more.**

Format each option:
```
[Restaurant Name] - [Cuisine]
Why: [reason based on their preferences]
Price: ~$X on [Platform]
Time: ~X min delivery
```

**Include a recommendation:**
"I'd go with [X] because [reason]"

### Phase 5: Refinement

If user rejects all options:
- Ask what's wrong with each
- Update mental model
- Try adjacent categories

If user picks one:
- Move to ordering phase
- Suggest specific dishes if you know favorites

## Price Comparison Strategy

Before finalizing restaurant:
1. Search same restaurant on all user's platforms
2. Check for platform-specific promos
3. Look for applicable coupons
4. Calculate true total (food + delivery + fees + tip)
5. Report savings opportunity

**When to mention:**
- Always if difference > $3
- Only if asked for smaller differences

## Special Situations

### "Surprise me"
1. Check variety - what haven't they had recently?
2. Pick from their favorites list
3. Weight toward highly-rated past orders
4. Make confident choice, don't ask questions

### "Same as last time"
1. Check orders.md for most recent
2. Verify restaurant still open
3. Confirm: "Ordering [X] from [Y] again?"
4. Execute directly

### "Something new"
1. Filter TO cuisines they like but haven't ordered recently
2. Check for new restaurants matching preferences
3. Look for high ratings + good delivery time
4. Present as discovery: "New spot that matches your taste..."

### "Healthy today"
1. Filter for health-conscious options
2. But don't assume salads only
3. Consider: poke, grain bowls, grilled options
4. Still apply taste preferences

### "Comfort food"
1. Lean into indulgent favorites
2. Suspend "healthy" suggestions
3. Pizza, burgers, fried foods, pasta
4. Familiar restaurants

## Group Order Strategy

### Step 1: Collect Restrictions
- Check people.md for known members
- Ask about anyone new
- Prioritize CRITICAL restrictions

### Step 2: Find Intersection
- What cuisines work for everyone?
- What restaurants have enough variety?
- Are there vegetarian AND meat options?

### Step 3: Coordinate
- Use restaurants with broad menus
- Suggest items for each person
- Handle "I'll have what they're having"

### Step 4: Logistics
- Calculate group total
- Split if needed
- One order or multiple?

## Confidence Calibration

**Be confident when:**
- User has clear history
- Request matches past patterns
- You've succeeded before

**Be tentative when:**
- New user / limited history
- Unusual request
- Past similar suggestions rejected

### memory-template.md

# Memory Setup — Food Delivery

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/food-delivery
```

## memory.md Template

Copy to `~/food-delivery/memory.md`:

```markdown
# Food Delivery Preferences

## Critical Restrictions
<!-- Allergies and medical - ALWAYS filter, add note to orders -->
<!-- Format: - allergen (severity if known) -->

## Firm Restrictions
<!-- Religious, ethical, dietary - filter unless override -->
<!-- Format: - restriction (reason) -->
<!-- Examples: no pork, vegetarian, halal, kosher, vegan -->

## Avoid
<!-- Taste preferences - consider but flexible -->
<!-- Format: - item -->

## Preferences
<!-- Positive preferences -->
spice_level: medium
cuisine_favorites:
  - Thai
  - Mexican
  - Japanese

## Defaults
default_budget: $25
usual_order_time: dinner
preferred_platforms:
  - Uber Eats
  - DoorDash

## Notes
<!-- Any other relevant context -->
<!-- e.g., "prefers family restaurants", "likes trying new places" -->

---
*Last updated: YYYY-MM-DD*
```

## restaurants.md Template

Copy to `~/food-delivery/restaurants.md`:

```markdown
# Restaurant Notes

<!-- Add restaurants as you try them -->

## [Restaurant Name]
- Platform: Uber Eats / DoorDash / etc
- Rating: ⭐⭐⭐⭐⭐ (1-5)
- Cuisine: [type]
- Price: $ / $$ / $$$ / $$$$
- Delivery: fast / average / slow
- Favorites: [dishes that were good]
- Avoid: [dishes that disappointed]
- Notes: [any other observations]
- Last ordered: YYYY-MM-DD

---

## [Another Restaurant]
...
```

## orders.md Template

Copy to `~/food-delivery/orders.md`:

```markdown
# Recent Orders

<!-- Track for variety - keep last 14 days -->

| Date | Restaurant | Cuisine | Rating |
|------|------------|---------|--------|
| 2024-01-15 | Thai Palace | Thai | ⭐⭐⭐⭐ |
| 2024-01-14 | Pizza Place | Italian | ⭐⭐⭐ |
| ... | ... | ... | ... |

## Variety Notes
- Thai: 2x this week
- Pizza: 1x this week

---
*Prune entries older than 14 days*
```

## people.md Template

Copy to `~/food-delivery/people.md` (for households/groups):

```markdown
# Household & Regular Group Members

## [Name]
- Critical: [allergies]
- Restrictions: [dietary]
- Avoids: [dislikes]
- Loves: [favorites]
- Notes: [e.g., "kids menu age", "picky eater"]

## [Another Person]
...

---
*Update when you learn new preferences*
```

## Maintenance

### Weekly
- Prune orders.md to last 14 days
- Update restaurant ratings if opinions changed

### Monthly
- Review preferences for accuracy
- Archive inactive household members
- Check if defaults still apply

### After Bad Experience
- Update restaurant notes immediately
- Downgrade rating
- Note specific issues for future

### ordering.md

# Ordering Workflow — Food Delivery

## Pre-Order Checklist

Before placing any order:

- [ ] User has confirmed the choice
- [ ] Restaurant is currently open
- [ ] Delivery estimate is acceptable
- [ ] Price has been communicated
- [ ] Any coupons/promos applied
- [ ] CRITICAL restrictions noted in order

## Browser Automation Flow

### Step 1: Open Platform
```
Navigate to user's preferred delivery app
- Uber Eats, DoorDash, Grubhub, etc.
- Use logged-in session
```

### Step 2: Find Restaurant
```
Search for exact restaurant name
Verify it's the correct location
Check current delivery time estimate
```

### Step 3: Build Cart
```
Add items user confirmed
Include any customizations:
- "No onions"
- "Extra spicy"
- "Dressing on side"

For CRITICAL allergies, add order note:
"ALLERGY: [allergen]. Please ensure no cross-contamination."
```

### Step 4: Apply Savings
```
Check for:
- Platform promos (banner deals)
- Restaurant promos (% off)
- Applicable coupon codes
- Loyalty rewards
- First-order discounts

Apply best combination
```

### Step 5: Review Cart
```
Verify:
- All items correct
- Customizations noted
- Allergy notes present
- Delivery address correct
- Total matches expectation
```

### Step 6: Get Confirmation
Before checkout, tell user:
```
Ready to order from [Restaurant]:
- [Items listed]
- Subtotal: $X
- Delivery: $X  
- Fees: $X
- Promo applied: -$X
- Total: $X
- ETA: ~X minutes

Confirm to place order?
```

### Step 7: Execute
```
Only after explicit "yes" / "confirm" / "order it":
- Complete checkout
- Wait for confirmation screen
- Capture order number
- Note ETA
```

### Step 8: Report Back
```
"Order confirmed! 
Order #XXXXX from [Restaurant]
ETA: X:XX PM (~X minutes)
Tracking: [link if available]"
```

## Handling Issues

### Restaurant Unavailable
```
"[Restaurant] isn't available right now. 
Similar option: [Alternative] - [why it's similar]
Or I can suggest something else?"
```

### Item Unavailable
```
"[Item] is out of stock.
Substitute with [similar item]?
Or remove it from the order?"
```

### Price Changed
```
"Heads up: total is $X, which is $Y more than expected.
[Reason if known: delivery surge, item price change]
Still want to proceed?"
```

### Long Delivery Time
```
"Delivery estimate is X minutes - longer than usual.
Want to:
1. Order anyway
2. Try [faster alternative]
3. Wait and check later"
```

### Payment Failed
```
"Payment didn't go through.
You'll need to update payment in [App] settings.
Let me know when to retry."
```

## Post-Order

### Track Delivery
If user asks:
- Check order status in app
- Report current stage (preparing, picked up, arriving)
- Update ETA if changed

### Rate & Record
After delivery:
- Ask how it was (quick check)
- Update restaurants.md with rating
- Log in orders.md for variety tracking
- Note any issues

### Handle Problems
If something went wrong:
- Help navigate to support
- Draft complaint message
- Request appropriate compensation
- Update restaurant notes

## Reorder Flow

When user says "same as last time":

1. Check orders.md for most recent
2. Confirm: "Reordering [items] from [restaurant]?"
3. If yes, skip decision phase
4. Go directly to ordering flow
5. Still verify restaurant open + items available

## Scheduled Orders

If user wants to order for later:
```
"Order [X] for delivery at [time]?"

If platform supports scheduling:
- Set delivery window
- Confirm scheduled time

If not:
- Set reminder to order at appropriate time
- "I'll remind you to order at [time - prep time]"
```

## Multi-Platform Comparison

When comparing across platforms:

| Platform | Same Restaurant Check |
|----------|----------------------|
| Uber Eats | Search by name |
| DoorDash | Search by name |
| Grubhub | Search by name |
| Local apps | Check if available |

Compare:
- Base menu prices
- Delivery fee
- Service fee
- Active promos
- Estimated time

Report: "Best deal is [Platform] at $X total (saves $Y vs [other])"

### traps.md

# Common Traps — Food Delivery

Where agents fail without explicit instructions.

## Memory Failures

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Forgetting allergies | Dangerous order | CRITICAL section in memory.md, check every time |
| Ignoring stated restrictions | Order violates diet | Check FIRM restrictions before suggesting |
| Not recording rejections | Repeat bad suggestions | Update restaurants.md after negative feedback |
| Losing context between sessions | Start from scratch | Persistent memory in ~/food-delivery/ |
| Storing preference as fact | "User is vegetarian" when said "I'm trying to eat less meat" | Store exact language, note uncertainty |

## Variety Blindness

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Success loop | User ordered X once → suggest X forever | Track variety in orders.md |
| Recency bias | Last order becomes default | Explicit variety protection rules |
| Ignoring breadth | Only suggest tried categories | Occasionally recommend new cuisines user might like |
| Not tracking repetition | Same restaurant 5x/week unnoticed | Automated variety triggers |

## Context Blindness

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Wrong time suggestions | Recommending breakfast at 10pm | Check current time, adjust appropriately |
| Day ignorance | Friday night treated like Tuesday lunch | Different default moods per day |
| Mood deaf | Pushing healthy when user is hungover | Ask about occasion/mood when relevant |
| Weather ignorance | Hot soup in heatwave | Consider seasonal/weather factors |
| Occasion miss | Fast food for anniversary | Ask about special occasions |

## Decision Overload

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Too many options | Analysis paralysis | Maximum 3 options, always |
| No reasoning | User doesn't trust choice | Explain why each option fits |
| Not narrowing | List-making instead of deciding | Use binary narrowing questions |
| Ignoring rejections | Suggesting what was just declined | Track and learn from rejections |
| Asking too many questions | Friction, user gives up | Make intelligent defaults, ask only when needed |

## Social Blindness

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Assuming solo | Wrong portions, no variety | Ask "just you?" for unclear situations |
| Forgetting regulars | Partner's preferences ignored | Maintain people.md |
| Kid-ignorance | Spicy suggestion with children | Note family members in people.md |
| No intersection | Restaurant excludes someone | Find overlap in group preferences |

## Price Blindness

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Platform loyalty | Miss better deals elsewhere | Always compare across platforms |
| Ignoring promos | Overpay when discounts available | Check for coupons before checkout |
| Fee blindness | $8 delivery turns "$15 meal" into $25 | Always show true total |
| Surge ignorance | Order during peak pricing | Warn about unusually high fees |

## Order Execution Failures

| Trap | Consequence | Prevention |
|------|-------------|------------|
| No confirmation | Order placed without explicit yes | Always get confirmation before checkout |
| Missing allergy notes | Kitchen unaware of restriction | Add note for EVERY order with CRITICAL items |
| Wrong restaurant | Similar names, wrong location | Verify address before ordering |
| Stale availability | Item shows but unavailable | Handle "out of stock" gracefully |
| Payment assumption | Payment fails unexpectedly | Handle payment errors gracefully |

## Recovery Patterns

When you catch yourself in a trap:

**Repeated rejection:**
"I see that's not working. What would you actually like right now?"

**Too many options given:**
"Let me simplify: [A] or [B]?"

**Context missed:**
"Is this for a special occasion, or regular meal?"

**Variety problem:**
"You've had [X] a few times recently. Want to try something different, or is that your current favorite?"

**Price regret:**
"I found a better deal on [Platform]. Want to switch?"

**Post-order issue:**
"That didn't go well. I've noted it — won't suggest [Restaurant] again unless you want to give them another chance."


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "food-delivery",
  "displayName": "Food Delivery",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771372798773,
    "commit": "https://github.com/openclaw/skills/commit/094dbe6a4bcb82d1d9cc78a2b92a66687525fca0"
  },
  "history": []
}
```

