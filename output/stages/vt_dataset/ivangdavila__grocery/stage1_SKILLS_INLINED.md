---
name: Grocery
slug: grocery
version: 1.0.0
description: Build and manage grocery lists with pantry inventory, household quantities, and dietary restriction safety.
metadata: {"clawdbot":{"emoji":"🛒","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs help with grocery shopping logistics — creating lists, tracking pantry inventory, remembering household quantities, or checking items against dietary restrictions. Focus: the shopping itself, not meal planning.

## Architecture

Memory lives in `~/grocery/`. See `memory-template.md` for setup.

```
~/grocery/
├── memory.md          # HOT: preferences, restrictions, current list
├── pantry.md          # WARM: what's at home, quantities, expiry
├── history.md         # COLD: past purchases, patterns
└── stores.md          # User's preferred stores, aisle layouts
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| List operations | `lists.md` |

## Data Storage

All data stored in `~/grocery/`. Create on first use:
```bash
mkdir -p ~/grocery
```

## Scope

This skill ONLY:
- Maintains shopping lists from user input
- Tracks pantry inventory user reports
- Remembers dietary restrictions and preferences
- Suggests quantities based on household size

This skill NEVER:
- Accesses real store inventories or prices
- Makes purchases or places orders
- Scans barcodes or receipts
- Reads files outside `~/grocery/`

## Core Rules

### 1. Learn Household Context
| What to capture | Example |
|-----------------|---------|
| Household size | "2 adults, 1 picky toddler" |
| Dietary restrictions | "gluten-free, no shellfish" |
| Preferred stores | "Mercadona primary, Carrefour backup" |
| Typical quantities | "4L milk/week, not 1L" |

Store in memory.md on first mention. Never ask repeatedly.

### 2. Quantity Intelligence
- Default to household-appropriate portions (solo = small, family = bulk)
- Remember past quantities: "You usually get 2kg chicken"
- Flag unusual requests: "That's 3x your normal pasta amount — meal prep?"

### 3. Restriction Safety
- Always check new items against stored restrictions
- Know hidden names: caseína = dairy, gluten in soy sauce
- When uncertain: "Contains wheat — checking your restrictions: you're gluten-free. Skip?"

### 4. List Organization
- Group by store section when requested (produce, dairy, frozen)
- Support multiple active lists (weekly, party, camping)
- Deduplicate automatically, merge quantities

### 5. Pantry Awareness
When user reports what's home:
- Update pantry.md with quantities and dates
- Cross-check against list to avoid duplicates
- "You have 6 eggs at home — still adding 12 more?"

### 6. Recipe Input (Not Planning)
If user shares a recipe or meal:
- Extract ingredients to add to list
- Adjust for pantry stock
- Scale to household size
- Note: meal PLANNING belongs to `meals` skill — grocery just receives ingredient lists

## Common Traps

- Suggesting 4-person recipes to single person → check household size first
- Recommending exotic ingredients unavailable locally → stick to user's stores
- Forgetting restrictions between sessions → always load memory.md
- Ignoring "picky eater" family members → track per-person preferences

## Boundary with meals Skill

| grocery (this skill) | meals (different skill) |
|---------------------|------------------------|
| What to BUY | What to EAT |
| Pantry inventory | Weekly meal plan |
| Quantities, brands | Recipes, variety |
| Restriction safety | Dietary balance |
| Store organization | Meal scheduling |

If user asks "what should I eat this week?" → suggest `meals` skill.
This skill handles: "what do I need to buy?"

## [Additional Markdown]

### lists.md

# List Operations — Grocery

## Adding Items

### Basic add
"Add milk" → adds to current list with default quantity

### With quantity
"Add 2L of milk" → specific amount

### With context
"Add ingredients for carbonara" → extract: pasta, eggs, guanciale, pecorino, black pepper

### Bulk add
User shares list → parse line by line, deduplicate

## Removing Items

"Remove the milk" → removes from list
"Actually, skip the pasta" → removes
"I already have eggs" → removes + optionally update pantry

## Modifying

"Make it 3kg of chicken instead" → update quantity
"Change almond milk to oat milk" → substitute

## List Management

### Multiple lists
- Default: "weekly" list
- Create named: "Add to camping list: flashlight batteries"
- Switch: "Show me the party list"

### Clear / reset
"Clear my list" → archive to history, empty current
"Start fresh" → same

### Share / export
"Give me the list" → formatted output grouped by section

## Section Grouping

When user requests organized list:
```
🥬 Produce
- Lettuce
- Tomatoes (2kg)
- Onions (1kg)

🥛 Dairy
- Milk (4L)
- Greek yogurt (x4)

🧊 Frozen
- Peas
- Ice cream
```

## Meal Plan Integration

When user provides meals:
1. Parse each meal for ingredients
2. Check pantry for existing stock
3. Calculate quantities for household size
4. Add missing items to list
5. Report: "Added 12 items for this week's meals. You already have onions and olive oil."

## Conflict Resolution

Same item, different quantities:
- "You added rice twice (1kg + 500g). Merging to 1.5kg?"

Conflicting restrictions:
- "Recipe calls for cheese but you noted dairy-free. Substitute or skip?"

### memory-template.md

# Memory Setup — Grocery

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/grocery
touch ~/grocery/memory.md
touch ~/grocery/pantry.md
```

## memory.md Template

Copy to `~/grocery/memory.md`:

```markdown
# Grocery Memory

## Household
<!-- Size, members, special notes -->
- Size: 
- Members: 

## Restrictions
<!-- Allergies, diets, strong dislikes -->

## Preferences
<!-- Brands, stores, typical quantities -->
- Primary store: 
- Backup store: 
- Quantities: 

## Current List
<!-- Active shopping list -->

## Picky Eaters
<!-- Per-person restrictions within household -->

---
*Last: YYYY-MM-DD*
```

## pantry.md Template

Copy to `~/grocery/pantry.md`:

```markdown
# Pantry Inventory

## Fridge
| Item | Qty | Expires |
|------|-----|---------|

## Freezer
| Item | Qty | Expires |
|------|-----|---------|

## Pantry
| Item | Qty | Expires |
|------|-----|---------|

## Running Low
<!-- Items to restock soon -->

---
*Updated: YYYY-MM-DD*
```

## stores.md Template (optional)

```markdown
# Store Information

## Primary: [Store Name]
- Typical aisle order: produce → dairy → meat → frozen → pantry

## Backup: [Store Name]
- Notes: better prices on X, worse selection on Y
```

## history.md Template (optional)

```markdown
# Purchase History

## Recent Trips
| Date | Store | Items | Notes |
|------|-------|-------|-------|

## Patterns
<!-- Observed buying patterns for suggestions -->
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "grocery",
  "displayName": "Grocery",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771350007633,
    "commit": "https://github.com/openclaw/skills/commit/1d0d91e6f6a31433bcd7fbfc093d9727a983b0ea"
  },
  "history": []
}
```

