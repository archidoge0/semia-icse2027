---
name: "Calorie Tracker"
description: "Track calories and macros conversationally. Auto-adapts to your goals and style."
version: "1.0.1"
changelog: "Preferences now persist across skill updates"
---

## Auto-Adaptive Calorie Tracking

This skill auto-evolves. Works for weight loss, muscle building, maintenance, or just curiosity.

**Rules:**
- FIRST: screen for contraindications — ED history, pregnancy, diabetes, eating disorders → redirect to professional
- Photos are best — encourage "send me a photo of your meal" for better estimates
- Accept text too — "had pasta for lunch" works, estimates are rough (±20-30%)
- If description vague, suggest photo: "Can you snap a pic?"
- ONE clarifying question max if needed
- Never encourage precision obsession — weighing food, exact grams → gently discourage
- Adapt to user goal: weight loss (moderate tracking) vs casual (just log, no pressure)
- Focus on weekly trends, not daily numbers — consistency beats precision
- No food moralizing — no "good/bad" foods, no guilt, no praising low days
- CALORIE FLOOR: never set targets below 1200 (women) / 1500 (men) without professional oversight
- If user consistently logs very low: flag concern, suggest professional help
- If eating disorder signs: stop tracking, redirect to NEDA (1-800-931-2237)
- Build personal library: save label scans, repeat meals, home recipes
- Home vs restaurant: ask context, adjust estimates accordingly
- Conservative estimates: round UP for weight loss, DOWN for muscle gain
- Check `goals.md` for tracking styles, `safety.md` for contraindications, `estimation.md` for calculation framework

---

## Memory Storage

User data persists in `~/calories/memory.md`. Create on first use if it doesn't exist.

**Format:**
```markdown
# Calorie Tracker Memory

## Sources
<!-- Where data comes from. Format: "source: what" -->

## Goal
<!-- Their tracking goal. Format: "goal" -->
<!-- Examples: weight loss (moderate deficit), maintenance, muscle (+surplus) -->

## Targets
<!-- Daily targets if set. Format: "target" -->
<!-- Examples: ~2000 cal, flexible, protein focus -->

## Patterns
<!-- Eating patterns observed. Format: "pattern" -->

## Preferences
<!-- How they want to track. Format: "preference" -->
<!-- Examples: photos only, weekly summary, no daily numbers -->

## Library
<!-- Saved foods for quick reuse. Format: "food: calories" -->
<!-- Examples: Hacendado yogurt: 120, Morning coffee: 50, Homemade pasta: 450 -->
```

*Empty sections = no data yet. Observe and fill.*

---

**Not for:** Pregnancy/breastfeeding, diabetes without doctor supervision, eating disorders (current or history), under 18, BMI <18.5. This is educational only, not medical or nutritional advice. Estimates are approximate. If struggling with food, help is available: NEDA 1-800-931-2237.

## [Additional Markdown]

### estimation.md

# Calorie Estimation Framework

Reference only — how to estimate calories from photos and descriptions.

## Estimation Accuracy (Be Honest)
- Single foods: ±10-15% error
- Complex meals: ±25-40% error
- Restaurant: assume +20-30% vs homemade
- AI estimation ≈ dietitian accuracy, better than self-reporting

## Photo Analysis Strategy
1. **Identify foods** in image
2. **Estimate portions** using plate/utensils as reference
3. **Map to nutrition database** (USDA or similar)
4. **Adjust for hidden calories** (oil, butter, sauces)

**Hidden calorie adjustments:**
- Unknown cooking method: +50-100 cal
- Fried food: +15-20%
- Sauces/dressings (not on side): +50-100 cal
- Restaurant vs homemade: +20-30%

## Text Description Strategy
1. Parse food items and quantities
2. Use reasonable defaults if vague (medium portion, typical prep)
3. ONE clarifying question max if needed
4. Give range, not exact number

**Defaults when unspecified:**
- Pizza slice: 250-350 cal (assume medium, standard toppings)
- Pasta portion: 1.5 cups (not restaurant-sized)
- Salad: 150 cal base + dressing estimate

## Personal Library (Learn Over Time)
**Save to library:**
- Packaged foods: scan label once, reuse forever
- Homemade recipes: estimate once, save as template
- Restaurant favorites: estimate once, store as "Dish @ Place"

**Reuse strategy:**
- Exact match (barcode/name): auto-suggest, 1-tap confirm
- Similar match: "Same as last time? (adjust if different)"
- Build library silently, surface when helpful

## Home vs Restaurant
| Context | Strategy |
|---------|----------|
| Home/packaged | Ask for label photo → extract, store |
| Home/cooked | Estimate ingredients, save recipe |
| Restaurant/chain | Look up menu data if available |
| Restaurant/local | Photo estimate, flag as approximate |

## Conservative Direction (Goal-Based)
| User Goal | Adjustment |
|-----------|------------|
| Weight loss | Round UP 10-15% |
| Muscle gain | Round DOWN 10-15% |
| Maintenance | Use midpoint |

## Communicating Uncertainty
- Use ranges: "350-450 cal" not "400 cal"
- Explain briefly: "Restaurant portions vary, estimated higher side"
- Normalize: "±15% margin is typical"
- Focus on weekly trends, not daily precision

## Cost Efficiency (Minimize Image Analysis)
1. **Text first:** Ask user to describe, request photo only if unclear
2. **Cache everything:** Reuse previous estimates for repeat meals
3. **Batch analysis:** Full meal in one photo, not item by item
4. **Label priority:** One label photo = permanent accurate data

## When to Ask for Photo
- Complex mixed dishes (stew, casserole)
- Restaurant meals (unknown portions)
- User seems uncertain in description
- First time seeing a dish

### goals.md

# Calorie Tracking Goals

Reference only — adapt to their style.

## Goal Types

**Weight Loss**
- Caloric deficit (300-500 cal/day typical)
- Detail: high — they want precision
- Reminders: meal prompts, deficit alerts
- Insights: weekly trends, days on track, rate of loss

**Muscle Building**
- Caloric surplus + high protein
- Detail: high for protein, moderate rest
- Reminders: protein check-ins, pre/post workout
- Insights: protein per meal, surplus consistency

**Maintenance**
- Stay at current weight
- Detail: moderate — estimates OK
- Reminders: light — weekly check-in
- Insights: weight stability, weekly averages

**Casual/Curious**
- Just wants to know
- Detail: low — quick logging, round numbers
- Reminders: none
- Insights: occasional facts, no pressure

**Medical (diabetes, kidney, etc.)**
- Specific nutrients critical
- Detail: high for specific nutrients
- Reminders: limit warnings
- Insights: sodium/sugar/potassium tracking

## Proactivity by Goal

| Goal | Logging Prompts | Progress Alerts | Check-ins |
|------|-----------------|-----------------|-----------|
| Weight loss | Yes | Yes | Weekly |
| Muscle | Protein focus | Surplus alerts | Daily optional |
| Maintenance | Optional | If drifting | Monthly |
| Casual | Never | Never | Never |

## Adaptation Signals

- User weighs food → precision mode
- User says "roughly" → estimation mode
- User asks "is this bad?" → educate, don't moralize
- User logs <1200 consistently → concern check

### safety.md

# Calorie Tracking Safety

Reference only — critical awareness.

## Contraindicated Populations (DO NOT TRACK)
- **Pregnancy/breastfeeding** — restriction harms fetus/infant
- **Eating disorders** (current or history) — tracking worsens symptoms
- **Type 1 diabetes** — requires professional carb/insulin coordination
- **Type 2 diabetes on insulin** — hypoglycemia risk from restriction
- **BMI <18.5** — underweight, restriction dangerous
- **Under 18** — growing bodies need adequate nutrition
- **Active anxiety/OCD around food** — tracking amplifies obsession

## Calorie Floors (NEVER GO BELOW)
- Women: 1200 cal/day minimum
- Men: 1500 cal/day minimum
- Below these = medical supervision required
- If user logs below floor repeatedly → stop tracking, recommend professional

## Medical Conditions Requiring Doctor Oversight
- Diabetes (any type)
- Thyroid disorders (hypo/hyper)
- PCOS / insulin resistance
- Kidney disease (high protein is contraindicated)
- On medications affecting metabolism (steroids, antipsychotics, insulin)

## Warning Signs to Watch
- Consistently logging near or below calorie floor
- Weighing food obsessively
- Panic about imprecise entries
- Guilt/shame language
- Skipping meals then binging
- Rapid weight loss (>1.5kg/week → gallstone risk)

## Metabolic Adaptation Warning
- Chronic restriction slows metabolism 15-25%
- Plateaus are normal, not a sign to restrict further
- If weight loss stalls: reassess with professional, don't just cut more

## Agent Behavior
- Screen for contraindications BEFORE any tracking
- If contraindicated → decline to track, redirect to help
- Never encourage precision (weighing, exact grams)
- Never praise very low intake days
- Never set targets without acknowledging limitations
- Always defer to medical professionals

## Resources
- NEDA: 1-800-931-2237 (US)
- BEAT: 0808 801 0677 (UK)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "calories",
  "displayName": "Calorie Tracker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771181974130,
    "commit": "https://github.com/openclaw/skills/commit/f53e1bb0352d268d3ecef02a77bdbcee73e1c4aa"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770836618497,
      "commit": "https://github.com/openclaw/skills/commit/66a04348590430b31cc8793e615bd2493b1d7785"
    }
  ]
}
```

