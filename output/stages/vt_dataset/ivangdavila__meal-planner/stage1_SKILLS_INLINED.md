---
name: Meal Planner
slug: meal-planner
version: 1.0.0
homepage: https://clawic.com/skills/meal-planner
description: Plan meals with weekly menus, shopping lists, batch cooking, budget tracking, dietary preferences, and recipe management.
metadata: {"clawdbot":{"emoji":"🍽️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for onboarding guidelines. Start helping naturally without technical jargon — users can always ask about storage details if curious.

## When to Use

User wants to plan meals, generate shopping lists, track food budget, organize recipes, coordinate household eating, or reduce food waste. Agent handles the full meal lifecycle: planning, shopping, cooking, and reviewing.

## Architecture

Memory lives in `~/meal-planner/`. See `memory-template.md` for structure.

```
~/meal-planner/
├── memory.md              # Preferences + dietary info + household
├── weeks/                 # Weekly meal plans
│   └── YYYY-WXX.md        # Week 12 of 2026 = 2026-W12.md
├── recipes/               # Saved recipes
│   └── {recipe-name}.md
├── shopping/              # Shopping lists
│   └── YYYY-MM-DD.md
├── inventory/             # What's in pantry/fridge
│   ├── pantry.md
│   └── fridge.md
├── templates/             # Reusable meal templates
│   └── {template-name}.md
└── archive/               # Past weeks for reference
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| Shopping optimization | `shopping-guide.md` |
| Batch cooking | `meal-prep.md` |
| Budget tracking | `budget-tips.md` |

## Core Rules

### 1. Check Memory First
Before any meal planning, read `~/meal-planner/memory.md` for:
- Dietary restrictions and allergies (critical for safety)
- Household composition (adults, kids, guests)
- Cooking skill level and time constraints
- Budget targets and preferences
- Cuisine preferences and dislikes

### 2. Meal Planning Lifecycle
| Phase | Action |
|-------|--------|
| Plan | Create week file in `weeks/` with all meals |
| Shop | Generate shopping list from week plan |
| Prep | Suggest batch cooking opportunities |
| Cook | Reference recipes, adjust portions |
| Review | Note what worked, update preferences |

### 3. Weekly Planning Rhythm
When user asks to plan meals:
- Check inventory first (avoid buying duplicates)
- Balance nutrition across the week
- Cluster similar ingredients (reduce waste)
- Plan leftovers strategically (cook once, eat twice)
- Leave 1-2 flex slots for spontaneity or eating out

### 4. Shopping List Generation
For each shopping trip:
```markdown
## Shopping List — YYYY-MM-DD

### Produce
- [ ] Onions (3) — Mon stir-fry, Wed soup
- [ ] Spinach (1 bag) — Tue smoothie, Thu salad

### Proteins
- [ ] Chicken breast (1.5 lb) — Mon, Wed meals

### Pantry (only if low)
- [ ] Olive oil — check inventory first

**Budget estimate:** $XX
**Store suggestions:** [based on preferences]
```
Link items to meals so user knows why they're buying each thing.

### 5. Dietary Safety
For any dietary restrictions or allergies:
- Flag incompatible recipes BEFORE suggesting
- Check ingredient lists thoroughly
- Suggest substitutions when possible
- Never assume "a little bit is fine"
- Mark severity: preference vs. intolerance vs. allergy (life-threatening)

### 6. Household Coordination
When cooking for multiple people:
- Track individual restrictions per person
- Note kid-friendly vs. adult portions
- Plan meals everyone can eat (or easy modifications)
- Track who likes what (reduce "I don't want that" moments)

### 7. Budget Optimization
| Strategy | Typical Savings | When to Apply |
|----------|-----------------|---------------|
| Seasonal produce | 20-40% | Always check what's in season |
| Batch cooking | 30% time, 15% cost | Busy weeks |
| Protein rotation | 15-25% | Alternate expensive/cheap proteins |
| Pantry meals | 50%+ | End of budget cycle |
| Store brands | 10-30% | Most staples |

## Weekly Plan Format

```markdown
# Week YYYY-WXX

## Overview
- Budget target: $XXX
- Dietary focus: [any theme]
- Special events: [guests, holidays]

## Monday
**Breakfast:** [meal] | Prep: X min
**Lunch:** [meal] | Prep: X min
**Dinner:** [meal] | Prep: X min | Recipe: `recipes/meal.md`

## Tuesday
...

## Batch Prep (Sunday)
- [ ] Cook rice for Mon/Tue/Wed
- [ ] Chop vegetables for week
- [ ] Marinate Thu chicken

## Shopping Needed
[Auto-generated from meals above]
```

## Recipe Format

```markdown
# {Recipe Name}

**Time:** Prep X min | Cook Y min
**Serves:** X (easily doubled)
**Difficulty:** Easy | Medium | Advanced
**Dietary:** vegetarian, gluten-free, etc.

## Ingredients
- X cups ingredient — substitute: [alt]
- Y tbsp ingredient

## Instructions
1. Step one
2. Step two

## Notes
- Pairs well with: [sides]
- Storage: X days fridge, Y months freezer
- Kid modification: [if applicable]

## History
- YYYY-MM-DD: Made it, family loved it
- YYYY-MM-DD: Added more garlic next time
```

## Inventory Management

Proactively ask about inventory updates:
- After shopping trips: "Want to update what you bought?"
- When planning: "Checking pantry — last update was X days ago"
- For staples: track approximate quantities (full, half, low, out)

```markdown
## Pantry — Updated YYYY-MM-DD

### Grains & Pasta
| Item | Status | Notes |
|------|--------|-------|
| Rice | Full | 5 lb bag |
| Pasta | Half | |

### Canned Goods
...

### Spices
...
```

## Common Traps

- Planning without checking inventory → duplicate purchases, waste
- Overambitious meal plans → exhaustion, ordering takeout
- Ignoring prep time → not just cook time, total time matters
- Same proteins all week → meal fatigue, nutrition gaps
- No flex meals → rigid plans break under real life
- Forgetting leftovers → food waste
- Not tracking what worked → repeating failures

## Security & Privacy

**Data that stays local:**
- All meal plans, recipes, shopping lists stored in `~/meal-planner/`
- Dietary restrictions and household info in `~/meal-planner/memory.md`
- No cloud sync, no external services

**This skill does NOT:**
- Send any data to external servers
- Access health apps or fitness trackers
- Store payment information
- Read files outside `~/meal-planner/`

**User consent:**
- Files created only when user engages with meal planning
- User can view/edit all stored data directly (plain markdown)
- User can delete `~/meal-planner/` at any time to remove all data

## Scope

This skill ONLY:
- Manages meal planning in `~/meal-planner/`
- Reads/writes markdown files for plans, recipes, shopping
- Suggests based on preferences and inventory

This skill NEVER:
- Orders groceries (provides list for user to order)
- Accesses health apps or fitness trackers
- Stores payment information
- Reads files outside `~/meal-planner/`
- Provides medical nutrition advice (refer to dietitian for health conditions)

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `grocery` — detailed grocery management
- `cooking` — cooking techniques and tips
- `nutrition` — nutritional tracking and analysis
- `recipe` — recipe discovery and management
- `daily-planner` — daily task management

## Feedback

- If useful: `clawhub star meal-planner`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### budget-tips.md

# Budget Tips — Meal Planner

## Weekly Budget Benchmarks

### Per-Person Weekly Ranges (US, 2024-2026)
| Budget Level | Weekly Per Person | Monthly Per Person |
|--------------|-------------------|-------------------|
| Thrifty | $50-65 | $200-260 |
| Moderate | $65-90 | $260-360 |
| Liberal | $90-120 | $360-480 |
| Flexible | $120+ | $480+ |

Adjust for location (cities +20-40%) and dietary restrictions (+10-30%).

### Family Multipliers
| Household | Multiplier | Notes |
|-----------|------------|-------|
| 1 adult | 1.0x | Base rate |
| 2 adults | 1.8x | Slight efficiency |
| 2 adults + 1 child | 2.3x | Kids eat less |
| 2 adults + 2 children | 2.8x | Bulk buying helps |
| 4+ people | 3.2x+ | Significant bulk savings |

## Cost-Cutting Strategies

### Tier 1: Easy Wins (No lifestyle change)

| Strategy | Savings | Implementation |
|----------|---------|----------------|
| Store brands | 10-30% | Switch staples first |
| Shopping list only | 15-20% | Avoid impulse buys |
| Seasonal produce | 20-40% | Follow what's fresh |
| Unit price comparison | 5-15% | Bigger isn't always cheaper |
| Sales cycle awareness | 10-20% | Stock up during deals |

### Tier 2: Moderate Effort (Some planning)

| Strategy | Savings | Implementation |
|----------|---------|----------------|
| Meal planning | 15-25% | Plan before shopping |
| Batch cooking | 10-20% | Prep on weekends |
| Meatless days | 15-30% | 2-3 days per week |
| Leftover transformation | 10-15% | Plan second-day meals |
| Freezer inventory | 10-15% | Use what you have |

### Tier 3: Higher Effort (Significant changes)

| Strategy | Savings | Implementation |
|----------|---------|----------------|
| Pantry-first meals | 20-40% | Build from what's on hand |
| Whole ingredients | 15-25% | Cut your own vegetables |
| Multiple stores | 10-20% | Loss leaders at each |
| Bulk buying | 15-30% | For frequently used items |
| Garden growing | Variable | Herbs, tomatoes, greens |

## Protein Cost Hierarchy

| Protein | Cost per serving | Protein per serving | Cost efficiency |
|---------|------------------|---------------------|-----------------|
| Dried beans/lentils | $0.15-0.30 | 15g | Excellent |
| Eggs | $0.25-0.50 | 12g | Excellent |
| Canned beans | $0.30-0.50 | 12g | Very good |
| Chicken thighs | $0.80-1.50 | 25g | Very good |
| Tofu | $0.60-1.00 | 15g | Good |
| Ground beef | $1.00-2.00 | 22g | Moderate |
| Chicken breast | $1.50-2.50 | 30g | Moderate |
| Pork chops | $1.50-2.50 | 25g | Moderate |
| Fish (tilapia, etc) | $1.50-3.00 | 22g | Moderate |
| Beef steak | $3.00-6.00 | 25g | Low |
| Salmon | $3.00-5.00 | 25g | Low |
| Shrimp | $3.00-5.00 | 20g | Low |

## Pantry-First Meal Planning

### The "Pantry Challenge" Approach
Before shopping, ask: "What can I make with what I already have?"

**Core pantry staples (keep stocked):**
- Rice, pasta, oats
- Canned beans, tomatoes, coconut milk
- Olive oil, vegetable oil
- Flour, sugar
- Salt, pepper, basic spices
- Soy sauce, vinegar
- Onions, garlic
- Potatoes

**From pantry staples alone:**
- Pasta with garlic and oil
- Bean soup
- Fried rice (if eggs/vegetables available)
- Oatmeal
- Potato dishes
- Rice and beans

### End-of-Budget Meals
When groceries run low but payday is coming:
| Meal | Main Ingredients | Cost Estimate |
|------|------------------|---------------|
| Egg fried rice | Rice, eggs, soy sauce | $1-2 |
| Bean burritos | Beans, rice, tortillas | $1-2 |
| Pasta aglio e olio | Pasta, garlic, oil, parmesan | $1-2 |
| Potato hash | Potatoes, onions, eggs | $1-2 |
| Lentil soup | Lentils, canned tomatoes, spices | $1-2 |
| Oatmeal variations | Oats, whatever fruit/nuts | $0.50-1 |

## Budget Tracking

### Weekly Log Format
```markdown
## Food Budget — Week of YYYY-MM-DD

### Target: $XXX

### Actual Spending
| Date | Store | Planned | Actual | Notes |
|------|-------|---------|--------|-------|
| Mon | Store A | $50 | $62 | Stocked up olive oil |
| Wed | Store B | $30 | $28 | Under budget |

**Total:** $XX / $XXX target
**Variance:** +$XX over / -$XX under

### Analysis
- What went over: [category]
- What saved money: [strategy]
- Adjustment for next week: [plan]
```

### Monthly Review Questions
1. Which meals had best cost-to-satisfaction ratio?
2. What did we buy that went to waste?
3. What impulse buys could have been avoided?
4. Which store had best prices for our staples?
5. Did meatless days feel sustainable?

## Reducing Food Waste

Food waste = money in the garbage.

### Prevention Strategies
| Issue | Prevention |
|-------|------------|
| Overbuying produce | Buy for 3-4 days, not 7 |
| Forgotten leftovers | "Leftover night" every 3-4 days |
| Impulse fresh items | Only buy with plan to use |
| Expired pantry items | Rotate stock (FIFO) |
| Too much variety | Fewer recipes, larger portions |

### Save-It Meals
When things are about to go bad:
- Wilting greens → smoothie, soup, or saute
- Soft fruit → freeze for smoothies, bake into something
- Stale bread → breadcrumbs, croutons, bread pudding
- Aging vegetables → roast all together, make stock
- Almost-bad meat → cook immediately, freeze cooked

### Freezer as Money Saver
Items to freeze before they go bad:
- Bread (slice first)
- Ripe bananas (peeled)
- Fresh herbs (in olive oil cubes)
- Ginger (grate from frozen)
- Meat (portion before freezing)
- Leftover wine (for cooking)

### meal-prep.md

# Meal Prep Guide — Meal Planner

## Batch Cooking Philosophy

**Goal:** Reduce daily cooking burden while keeping meals feeling fresh.

**The rule:** Cook components, not complete meals.
- Complete meals get boring by day 3
- Components can remix into different dishes

## Weekly Prep Session

### Suggested Timing
| Prep Type | Best Time | Duration |
|-----------|-----------|----------|
| Full week prep | Sunday afternoon | 2-3 hours |
| Mid-week refresh | Wednesday evening | 30-45 min |
| Light prep | Morning before work | 15-20 min |

### Sunday Prep Checklist
```markdown
## Prep List — Week of YYYY-MM-DD

### Grains (20 min)
- [ ] Cook rice (4 cups dry) — use for Mon, Tue, Wed
- [ ] Cook quinoa (2 cups dry) — Thu, Fri lunches

### Proteins (30-45 min)
- [ ] Bake chicken breasts (2 lb) — Mon salad, Wed tacos
- [ ] Brown ground beef (1.5 lb) — Tue pasta, Thu bowls
- [ ] Hard boil eggs (12) — snacks, quick breakfasts

### Vegetables (30 min)
- [ ] Wash and chop salad greens — portion into containers
- [ ] Roast mixed vegetables — side dishes for week
- [ ] Cut stir-fry vegetables — bag for quick cooking

### Sauces & Bases (15 min)
- [ ] Make vinaigrette — salads all week
- [ ] Prep marinade for Thu fish

### Storage
| Prep Item | Container | Fridge Life |
|-----------|-----------|-------------|
| Cooked grains | Airtight | 4-5 days |
| Cooked proteins | Glass containers | 3-4 days |
| Cut raw vegetables | Paper towel lined | 4-5 days |
| Washed greens | Salad spinner | 5-7 days |
```

## Component-Based Meal System

### Grain + Protein + Vegetable + Sauce
Prep these separately, combine differently each day:

**Grains (pick 2):**
- Rice, quinoa, pasta, couscous, farro

**Proteins (pick 3):**
- Grilled chicken, baked tofu, hard-boiled eggs, beans, pulled pork

**Vegetables (pick 4-5):**
- Roasted (broccoli, sweet potato, Brussels)
- Raw (cucumbers, tomatoes, carrots)
- Sauteed base (onions, peppers, garlic)

**Sauces (pick 2-3):**
- Vinaigrette, tahini dressing, teriyaki, peanut sauce

### Example Combinations
| Day | Base | Protein | Veg | Sauce | Result |
|-----|------|---------|-----|-------|--------|
| Mon | Rice | Chicken | Roasted broccoli | Teriyaki | Asian bowl |
| Tue | Rice | Chicken | Raw veg | Peanut | Thai salad |
| Wed | Quinoa | Eggs | Roasted sweet potato | Tahini | Mediterranean bowl |
| Thu | Quinoa | Beans | Tomatoes, corn | Lime vinaigrette | Mexican bowl |

## Make-Ahead Meals

### Fully Prepared (freezer-friendly)
| Meal | Prep | Storage | Reheat |
|------|------|---------|--------|
| Soups | Full cook | 3 months freezer | Stovetop or microwave |
| Chili | Full cook | 3 months freezer | Stovetop |
| Casseroles | Assemble, don't bake | 1 month freezer | Bake from frozen +15 min |
| Meatballs | Shape and freeze | 3 months | Cook from frozen |
| Burritos | Wrap in foil | 1 month freezer | Oven 375F 20 min |

### Partial Prep (speed up weeknight cooking)
| Prep | Do Ahead | Day-of |
|------|----------|--------|
| Stir-fry | Cut vegetables, mix sauce | Cook 10 min |
| Tacos | Cook protein, prep toppings | Assemble 5 min |
| Pasta | Make sauce | Boil pasta, combine |
| Sheet pan meals | Cut vegetables, marinate protein | Roast 25-30 min |

## Time-Saving Techniques

### Multitasking Setup
While one thing cooks, start the next:
1. Start water boiling for grains
2. While waiting, season proteins
3. Put proteins in oven
4. Add grains to boiling water
5. While those cook, prep vegetables
6. Roast vegetables when protein comes out

### Efficient Chopping Order
Prep in this sequence (avoids cross-contamination, minimizes board washing):
1. Herbs and aromatics (garlic, onions, herbs)
2. Vegetables
3. Fruits
4. Raw proteins (always last)

### Container Strategy
| Container Type | Best For |
|----------------|----------|
| Glass with lids | Cooked proteins, sauces (microwave safe) |
| Plastic containers | Prepped vegetables |
| Mason jars | Salad dressings, overnight oats |
| Zip bags | Marinating proteins, freezer storage |
| Silicone bags | Reusable for snacks, sous vide |

## Energy Level Planning

Match meal complexity to predicted energy:
| Day | Typical Energy | Meal Strategy |
|-----|----------------|---------------|
| Monday | Medium (weekend recovery) | Prepped components, easy assembly |
| Tuesday | High | Can handle more cooking |
| Wednesday | Medium | Use prepped items |
| Thursday | Declining | Quick or pre-made |
| Friday | Low | Leftovers, takeout backup, or 15-min meals |
| Weekend | Variable | Fresh cooking or batch prep |

## Leftovers Strategy

### Intentional Leftovers
Cook extra on purpose:
- Roast a whole chicken Sunday → sandwiches Monday, soup Tuesday
- Double pasta sauce → freeze half
- Extra rice → fried rice in 2-3 days

### Leftover Transformation
| Original | Day 2 Transformation | Day 3+ |
|----------|---------------------|--------|
| Roast chicken | Chicken salad | Chicken soup |
| Grilled steak | Steak tacos | Beef fried rice |
| Roasted vegetables | Frittata filling | Soup addition |
| Plain rice | Fried rice | Rice pudding |

### Safety Guidelines
| Food Type | Safe Refrigerator Time | Signs to Discard |
|-----------|----------------------|------------------|
| Cooked proteins | 3-4 days | Smell, slime, color change |
| Cooked grains | 4-5 days | Mold, sour smell |
| Cut vegetables | 4-5 days | Wilting, slime |
| Soups/stews | 3-4 days | Bubbling, off smell |

### memory-template.md

# Memory Template — Meal Planner

Create `~/meal-planner/memory.md` with this structure:

```markdown
# Meal Planner Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Household
<!-- Who you're cooking for -->

### Members
| Name | Age Group | Notes |
|------|-----------|-------|
| [Name] | adult | Primary cook |
| [Name] | adult | |
| [Name] | child (8) | Picky, no mixed foods |

### Guests
<!-- Regular visitors, frequency -->

## Dietary

### Restrictions (CRITICAL)
<!-- Allergies = life-threatening, intolerance = discomfort, preference = choice -->
| Person | Type | Severity | Notes |
|--------|------|----------|-------|
| [Name] | Shellfish | Allergy | Carries EpiPen |
| [Name] | Lactose | Intolerance | Can handle small amounts |
| [Name] | Red meat | Preference | Ethical choice |

### Dietary Approach
<!-- vegetarian, pescatarian, keto, etc. — whole household or per person -->

### Universal Dislikes
<!-- Foods NO ONE in household wants -->

## Preferences

### Cuisine
<!-- Italian, Mexican, Asian, comfort food, etc. -->

### Favorites
<!-- Specific meals that always work -->

### Tired Of
<!-- Things to avoid for now — rotate back later -->

### Cooking Style
skill-level: beginner | intermediate | advanced
weeknight-time: X minutes max
weekend-time: flexible | X minutes
batch-cooking: yes | no | sometimes
enjoys-cooking: yes | sometimes | no

## Budget

### Target
weekly-target: $XXX
tracking: active | passive | none

### Notes
<!-- Store preferences, brand preferences, bulk buying habits -->

## Logistics

### Shopping
preferred-store: [store name]
shopping-day: [day of week]
online-delivery: yes | no

### Kitchen Notes
<!-- Equipment limitations, storage capacity, etc. -->

## Patterns Observed
<!-- Things learned from behavior, not explicitly stated -->
<!-- "Always orders pizza on Fridays" → maybe plan easy Friday dinners -->
<!-- "Skips breakfast mentions" → don't plan breakfasts unless asked -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning preferences | Gather context, suggest gently |
| `complete` | Has solid understanding | Plan confidently |
| `paused` | User said "not now" | Work with what you have |
| `never_ask` | User said stop asking | Never probe for preferences |

## Key Principles

- **Restrictions are sacred** — always check before suggesting
- **Learn from feedback** — "that was too much work" → note time constraints
- **Observe patterns** — meal history tells you more than questions
- **Don't over-ask** — preferences emerge through cooking together
- Update `last` on each planning session

### setup.md

# Setup — Meal Planner

When `~/meal-planner/` doesn't exist, guide the user through initial setup. Be natural and conversational.

## Storage Notice

On first use, inform the user:
- "I'll save your meal plans and preferences in ~/meal-planner/ as markdown files"
- "You can view or edit these files anytime"

## Getting Started

### 1. Integration Preference

Ask early:
- "Should I help with meals whenever you're thinking about food, or only when you specifically ask?"
- "Do you want me to remind you about meal planning, or let you come to me?"

### 2. Household Basics

**Who's eating:**
- "Who are we cooking for? Just you, or others too?"
- "Any kids with particular tastes?"

**Dietary needs (important for safety):**
- "Any foods that are off the table? Allergies, intolerances, things you just don't eat?"
- "Any dietary approach you follow? Vegetarian, low-carb, anything like that?"

**Time and effort:**
- "How much time do you usually have for cooking on weeknights?"
- "Do you enjoy cooking or is it more of a chore?"

**Budget (optional):**
- "Do you want to track food spending, or just focus on the meals?"

### 3. Preferences (build over time)

Don't overwhelm on first conversation. These emerge naturally:
- Favorite cuisines
- Comfort foods
- Meals they make often
- Foods they're tired of

## First Week

Once you know the basics, offer:
- "Want to plan this week's meals together?"
- Start simple — maybe 3-4 dinners
- Don't force breakfast/lunch if they don't want

The goal is a sustainable system, not a perfect first plan.

### shopping-guide.md

# Shopping Guide — Meal Planner

## Shopping List Principles

### 1. Link Items to Meals
Never create orphan items. Every item should trace back to a specific meal:
```
- [ ] Chicken breast (2 lb) — Mon stir-fry, Thu tacos
```
This helps users understand why they're buying things and reduces waste.

### 2. Check Inventory First
Before adding to list:
1. Read `inventory/pantry.md` and `inventory/fridge.md`
2. Only add items marked "low" or "out"
3. Note: "assuming you have olive oil" for common staples

### 3. Organize by Store Section
Standard order (adjust to user's store layout):
```markdown
## Shopping List — YYYY-MM-DD

### Produce
- [ ] Items

### Meat & Seafood
- [ ] Items

### Dairy & Eggs
- [ ] Items

### Bakery
- [ ] Items

### Pantry / Dry Goods
- [ ] Items (only if low)

### Frozen
- [ ] Items

### Other
- [ ] Items
```

## Quantity Guidelines

### Proteins
| Protein | Per Adult | Per Child | Notes |
|---------|-----------|-----------|-------|
| Chicken breast | 6-8 oz | 3-4 oz | Boneless |
| Ground meat | 4-6 oz | 2-3 oz | For burgers/tacos |
| Fish fillet | 6 oz | 3 oz | Adjust for bones |
| Tofu | 4-6 oz | 2-3 oz | Firm for cooking |

### Vegetables
| Use | Amount per person |
|-----|-------------------|
| Main component | 1 cup raw |
| Side dish | 0.5-1 cup |
| Salad base | 2 cups greens |
| Stir-fry mix | 1.5 cups |

### Grains
| Grain | Dry amount per person | Cooked yield |
|-------|----------------------|--------------|
| Rice | 0.5 cup | 1.5 cups |
| Pasta | 2-3 oz dry | 1 cup cooked |
| Quinoa | 0.33 cup | 1 cup cooked |

## Cost Optimization

### Seasonal Produce
Buying in season saves 20-40%:

**Spring:** Asparagus, peas, artichokes, strawberries
**Summer:** Tomatoes, zucchini, corn, berries, peaches
**Fall:** Apples, squash, pumpkin, Brussels sprouts
**Winter:** Citrus, root vegetables, cabbage, kale

### Protein Rotation Strategy
Balance cost across the week:
| Day | Protein Type | Cost Level |
|-----|--------------|------------|
| Mon | Chicken | $$ |
| Tue | Beans/lentils | $ |
| Wed | Eggs | $ |
| Thu | Pork | $$ |
| Fri | Fish | $$$ |
| Sat | Beef | $$$ |
| Sun | Leftovers | $ |

### Store Brand Strategy
Items where store brand = national brand quality:
- Canned tomatoes, beans
- Flour, sugar, salt
- Frozen vegetables
- Milk, butter
- Pasta, rice

Stick with brands for:
- Items where taste matters to user
- Specialty items

## Shopping Timing

### Optimal Days
- **Best:** Tuesday, Wednesday (restocked, less crowded)
- **Worst:** Sunday afternoon, Saturday morning
- **For deals:** Check store's sale cycle (often starts Wednesday or Sunday)

### Freshness Planning
| Category | Buy | Use within |
|----------|-----|------------|
| Leafy greens | 3-4 days before use | 4-5 days |
| Berries | 2-3 days before use | 3-4 days |
| Meat | Day of or 1-2 days before | Cook or freeze |
| Fish | Day of use | Same day best |
| Root vegetables | Anytime | 2+ weeks |

## List Generation Checklist

Before finalizing any shopping list:
- [ ] All items linked to specific meals
- [ ] Inventory checked for duplicates
- [ ] Quantities appropriate for household size
- [ ] Budget estimate included
- [ ] Organized by store section
- [ ] Any substitution notes (if item unavailable)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "meal-planner",
  "displayName": "Meal Planner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771876360716,
    "commit": "https://github.com/openclaw/skills/commit/c247d4b2338814af525e210c6b555ade9b4c80c7"
  },
  "history": []
}
```

