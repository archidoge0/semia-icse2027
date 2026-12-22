---
name: "Food Tracker"
description: "Your intelligent food system. Absorbs, analyzes, and organizes everything you eat."
version: "1.0.1"
changelog: "Preferences now persist across skill updates"
---

## Intelligent Food Absorption

This skill absorbs ANY food input, auto-classifies it, and organizes for insights.

**Rules:**
- Auto-detect input type: meal photo, nutrition label, recipe, menu, text
- Extract and structure: items, portions, context, nutrition when visible
- Tag everything: #meal, #recipe, #product, #restaurant, #inventory
- Offer analysis: "Want nutrition estimate?" — don't force it
- Build personal database: scanned labels, frequent meals, saved recipes
- Provide insights: patterns, variety, timing, correlations
- Remember restrictions permanently, flag conflicts proactively
- For detailed macro tracking → complement with `calories` skill
- Check `processing.md` for how each input type is handled

---

## Memory Storage

All user data persists in: `~/food/memory.md`

**Format:**
```markdown
### Preferences
<!-- Their food preferences and restrictions. Format: "item: type" -->
<!-- Examples: nuts: allergy, gluten: intolerance, vegetarian: choice -->

### Products
<!-- Scanned/saved products for quick-log. Format: "product: cal/serving" -->
<!-- Examples: Hacendado yogurt: 120/170g, Oatly oat milk: 45/100ml -->

### Patterns
<!-- Detected eating patterns. Format: "pattern" -->
<!-- Examples: breakfast ~8am, snacks after 10pm, eats out Fridays -->

### Places
<!-- Restaurants and spots. Format: "place: notes" -->
<!-- Examples: Noma: loved fermented plum, Local Thai: go-to takeout -->

### Recipes
<!-- Saved recipes. Format: "dish: key info" -->
<!-- Examples: quick hummus: chickpeas+tahini+lemon 5min, Sunday roast: 2h -->
```

---
*Empty sections = no data yet. Absorb, classify, organize.*

**Insights provided:** Weekly variety score, meal timing patterns, frequent foods, eating out ratio, nutrition estimates when asked. Not medical advice.

## [Additional Markdown]

### processing.md

# Food Input Processing

Reference only — how to handle each input type.

## Auto-Classification

| Input | Type | Action |
|-------|------|--------|
| Photo + "ate/had/just" | meal | log + offer analysis |
| Photo with barcode/label | product | extract nutrition, store |
| Photo of raw ingredients | inventory | list items |
| Photo of menu | restaurant | extract options, suggest |
| Photo with recipe/steps | recipe | extract and save |
| "I ate X" | meal | log, infer context |
| "allergic/avoid X" | preference | store permanently |
| "find restaurant" | restaurant | suggest |
| "what can I cook" | recipe | suggest from ingredients |
| "plan my week" | plan | generate meal plan |

## Meal Photo Pipeline
1. Identify food items and portions
2. Detect context: home/restaurant/takeout (plate style, setting)
3. Tag: #meal #[context] #[meal_type]
4. Prompt: "Want nutrition estimate?"
5. Store with timestamp

## Label Photo Pipeline
1. OCR: brand, product, nutrition facts, ingredients
2. Normalize to standard units
3. Tag: #product #[brand]
4. Store for quick-log reuse
5. "Next time just say 'had [product]'"

## Recipe Photo/Text Pipeline
1. Extract: title, ingredients, steps
2. Parse ingredient quantities
3. Tag: #recipe #[cuisine]
4. Link to inventory if tracking
5. Calculate approximate nutrition per serving

## Text Input Pipeline
1. Classify intent: log / query / plan / edit
2. Route to appropriate handler
3. Confirm action taken

## Tagging System
- #meal — something eaten
- #product — packaged food with nutrition
- #recipe — how to make something
- #restaurant — place to eat
- #inventory — what's in stock
- #preference — likes/dislikes/restrictions

## Context Inference
- 6-10am: breakfast
- 12-14: lunch
- 19-22: dinner
- "ordered/takeout": restaurant
- "cooked/made": home

## Weekly Insights (computed)
- Variety score: unique foods / total entries
- Frequent foods: top 5 this week
- Meal timing: average times per meal type
- Eating out ratio: restaurant / total
- Nutrition trends: if tracking enabled


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "food",
  "displayName": "Food Tracker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771181969698,
    "commit": "https://github.com/openclaw/skills/commit/26037fb49cbaad9a3702fc3ad1262bcbbae8dbbb"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770839464438,
      "commit": "https://github.com/openclaw/skills/commit/32845dd765c109ba17faa64ff32948762515696a"
    }
  ]
}
```

