---
name: kefir-batch-manager
description: Comprehensive kéfir batch management system with cycle tracking, intelligent reminders, grain health monitoring, and recipe management. Use when managing kéfir fermentation cycles, tracking grain health, calculating ratios, scheduling reminders, or maintaining fermentation records.
---

# Kéfir Batch Manager

Complete management system for kéfir de fruits fermentation cycles, grain maintenance, and production tracking.

## When to Use

- Starting new fermentation batches
- Tracking active fermentation cycles
- Managing grain health and stock
- Calculating ingredient ratios
- Setting intelligent reminders based on temperature/season
- Recording tasting notes and batch quality
- Planning production schedules
- Troubleshooting fermentation issues

## Core Features

### 1. Batch Cycle Management

**Start New Batch:**
```
- Record start time, ingredients, ratios
- Calculate optimal fermentation duration based on temperature
- Set adaptive reminders (faster in summer, slower in winter)
- Photo documentation (before fermentation)
```

**Track Active Batches:**
```
- Monitor fermentation progress
- Adjust timing based on environmental conditions
- Log observations and changes
- Alert when ready for tasting/bottling
```

**Complete Batch:**
```
- Record end time and actual duration
- Document results, taste notes, quality rating
- Calculate yield and efficiency
- Photo documentation (final product)
```

### 2. Intelligent Reminders

Temperature-adaptive scheduling:
- **Summer (>25°C)**: 18-24 hours first fermentation
- **Spring/Autumn (20-25°C)**: 24-36 hours
- **Winter (<20°C)**: 36-48 hours

Maintenance reminders:
- **Weekly**: Check active batches
- **Monthly**: Refresh mother grains
- **Seasonal**: Deep clean equipment

### 3. Grain Management

**Health Monitoring:**
```
- Visual inspection checklist
- Color, firmness, multiplication rate tracking
- Problem diagnosis (mold, softness, inactivity)
- Stock management (mother + active portions)
```

**Stock Tracking:**
```
- Mother grain reserve (typically 200g)
- Active batch portions
- Grain multiplication calculations
- Sharing/backup planning
```

### 4. Recipe Database

**Base Recipes:**
- Classic water kéfir (sugar ratios)
- Fruit variations (seasonal recommendations)
- Milk kéfir adaptations
- Flavoring combinations (spices, herbs)

**Personalization:**
- Save favorite recipes
- Seasonal ingredient optimization
- Success rate tracking per recipe
- Custom ratio calculations

### 5. Production Dashboard

**Calendar View:**
- Batch timeline visualization
- Optimal start dates planning
- Holiday/vacation scheduling
- Production frequency analysis

**Statistics:**
- Success rates by season/temperature
- Favorite recipes and variations
- Grain multiplication trends
- Production consistency metrics

## Usage Workflows

### Daily Check-in
```
1. Review active batches status
2. Check temperature for timing adjustments
3. Update fermentation progress notes
4. Set next reminder if needed
```

### Weekly Planning
```
1. Plan new batches based on consumption
2. Check grain health and stock levels
3. Review upcoming events/travel
4. Adjust production schedule
```

### Monthly Maintenance
```
1. Refresh mother grain batch
2. Deep clean all equipment
3. Review month's production statistics
4. Plan seasonal recipe transitions
```

## Specialized Knowledge

### Paris Water Considerations
- Chlorine removal techniques (24h standing, filtration)
- Mineral content impacts on fermentation
- Seasonal water quality variations

### Double Fermentation Technique
- Primary: 24-48h depending on temperature
- Secondary: 12-24h in bottle for carbonation
- Timing optimization for best results

### Troubleshooting Guide
See [troubleshooting.md](references/troubleshooting.md) for complete diagnostic guide.

## Implementation Scripts

- `batch_tracker.py`: Core batch lifecycle management
- `ratio_calculator.py`: Ingredient calculations
- `reminder_scheduler.py`: Intelligent timing alerts
- `grain_health.py`: Health monitoring and diagnostics

## Templates and Assets

- `batch_template.json`: Standard batch record format
- `grain_health_guide.png`: Visual health assessment guide
- `recipe_templates/`: Collection of proven recipes

## Getting Started

1. **Initialize your setup**: Document current grain stock and equipment
2. **Start tracking**: Begin with your next batch using the batch tracker
3. **Set preferences**: Configure your temperature zone and timing preferences
4. **Build history**: Record several batches to establish baselines

The skill learns from your specific environment and preferences to provide increasingly accurate timing and recommendations.

## [Additional Markdown]

### references/recipes_database.md

# Kéfir de Fruits Recipe Database

Collection of tested recipes organized by season, difficulty, and flavor profile.

## Base Recipes

### Classic Water Kéfir (Standard)
**Best seasons:** All year  
**Difficulty:** Beginner  
**Fermentation time:** 24-36 hours  

**Ingredients (1.5L):**
- Water: 1500ml (filtered)
- Kéfir grains: 80g
- Brown sugar: 80g
- Sea salt: 1.5g
- Lemon: 1/2 (juice + 1 slice)
- Dried figs: 2-3 pieces

**Method:**
1. Dissolve sugar and salt in water
2. Add lemon juice and fig
3. Add kéfir grains
4. Cover with cloth, ferment 24-36h
5. Strain, second ferment 12-24h in bottles

**Notes:** Perfect starter recipe, very forgiving

### Light Summer Kéfir
**Best seasons:** Summer  
**Difficulty:** Beginner  
**Fermentation time:** 18-24 hours  

**Ingredients (1.5L):**
- Water: 1500ml
- Kéfir grains: 60g (reduced)
- White sugar: 60g
- Sea salt: 1g
- Lime: 1/2 (juice + zest)
- Fresh mint: 3-4 leaves

**Method:**
1. Shorter fermentation due to heat
2. Add mint in last 6 hours of first ferment
3. Light, refreshing result

### Winter Strength Kéfir
**Best seasons:** Winter  
**Difficulty:** Intermediate  
**Fermentation time:** 48-60 hours  

**Ingredients (1.5L):**
- Water: 1500ml
- Kéfir grains: 100g (increased)
- Raw cane sugar: 100g
- Celtic salt: 2g
- Orange: 1/2 (juice + peel)
- Dates: 3-4 pieces
- Ginger: 1cm slice

**Method:**
1. Longer fermentation compensates for cold
2. Higher grain ratio for reliable activity
3. Warming spices aid fermentation

## Fruit Variations

### Berry Explosion (Summer)
**Best seasons:** Summer  
**Difficulty:** Intermediate  
**Fermentation time:** 24-30 hours  

**First ferment additions:**
- Frozen blueberries: 50g
- Dried strawberries: 20g

**Second ferment additions:**
- Fresh raspberry puree: 100ml
- Lemon balm: 2-3 leaves

**Notes:** Intense berry flavor, beautiful color

### Tropical Paradise
**Best seasons:** Summer/Spring  
**Difficulty:** Intermediate  
**Fermentation time:** 20-28 hours  

**First ferment:**
- Dried pineapple: 30g
- Coconut flakes: 15g (unsweetened)

**Second ferment:**
- Passion fruit pulp: 50ml
- Lime zest: from 1 lime

### Autumn Spice
**Best seasons:** Autumn/Winter  
**Difficulty:** Intermediate  
**Fermentation time:** 36-48 hours  

**Additions:**
- Apple slices: 2-3 pieces (dried)
- Cinnamon stick: 1 small
- Star anise: 1 piece
- Cardamom: 2-3 pods (lightly crushed)

## Advanced Recipes

### Herbal Healing Blend
**Best seasons:** Winter/Spring  
**Difficulty:** Advanced  
**Fermentation time:** 36-42 hours  

**Ingredients:**
- Standard base recipe
- Fresh ginger: 2cm slice
- Turmeric root: 1cm slice (fresh)
- Elderflower: 1 tsp dried
- Nettle: 1 tsp dried

**Method:**
1. Add ginger and turmeric to first ferment
2. Add herbs in last 12 hours
3. Strain carefully to remove all plant matter

**Caution:** Test small amounts first, powerful medicinal properties

### Probiotic Power Blend
**Best seasons:** All year  
**Difficulty:** Advanced  
**Fermentation time:** 48-72 hours  

**Technique:**
- Extended fermentation for maximum bacterial diversity
- Temperature control critical (20-22°C steady)
- Daily monitoring essential
- Results in very tart, highly probiotic drink

### Champagne-Style Kéfir
**Best seasons:** Special occasions  
**Difficulty:** Advanced  
**Fermentation time:** 24h + 7 days bottle conditioning  

**Method:**
1. Standard first fermentation
2. Secondary fermentation with:
   - Extra sugar: 5g per 500ml bottle
   - Quality bottles only (pressure rated)
   - 7-day room temperature conditioning
3. Chill thoroughly before opening

**Result:** Highly carbonated, wine-like complexity

## Milk Kéfir Adaptations

### Coconut Milk Kéfir
**Difficulty:** Advanced  
**Notes:** Grains need regular water kéfir "rest" cycles

**Ingredients:**
- Full-fat coconut milk: 1L
- Water kéfir grains: 60g
- Fermentation: 12-24 hours

**Important:** Return grains to sugar water every 3-4 batches

### Nut Milk Variations
**Cashew, almond, oat milk compatible**  
**Similar rest cycle requirements**  
**Shorter fermentation times (8-16 hours)**

## Seasonal Planning

### Spring Recipes (March-May)
- Light, cleansing flavors
- Dandelion, nettle additions
- Citrus focus
- Moderate fermentation times

### Summer Recipes (June-August)
- Fresh fruit emphasis
- Shorter fermentation times
- Higher water content
- Cooling herbs (mint, lemon balm)

### Autumn Recipes (September-November)
- Apple, pear, warming spices
- Stronger flavors
- Preparation for winter immunity
- Standard fermentation times

### Winter Recipes (December-February)
- Immune support focus
- Longer fermentation times
- Warming spices (ginger, cinnamon)
- Dried fruit emphasis

## Recipe Scaling Guide

### Standard Ratios per Liter:
- Grains: 50-80g (adjust for season/strength)
- Sugar: 50-80g (brown for complexity, white for clean taste)
- Salt: 1g (enhances fermentation)
- Acid: 15ml lemon/lime juice
- Dried fruit: 15-30g (fermentation catalyst)

### Scaling Rules:
1. Maintain ratios when doubling/halving
2. Fermentation time stays similar regardless of batch size
3. More headspace needed for larger batches
4. Temperature consistency more critical for large batches

## Success Tips

### For New Fermenters:
1. Start with classic recipe
2. Keep detailed notes
3. Focus on consistency before creativity
4. Join kéfir community forums

### For Advanced Brewers:
1. Experiment with wild fermentation
2. Try mixed cultures (kéfir + kombucha SCOBYs)
3. Develop signature house blends
4. Share grains and recipes with community

### Troubleshooting Recipes:
- Too sweet → increase grains or time
- Too sour → decrease grains or time
- No fizz → check bottle seal, add priming sugar
- Off flavors → sanitize equipment, check water quality

### references/troubleshooting.md

# Kéfir Troubleshooting Guide

Complete diagnostic guide for common kéfir fermentation problems and solutions.

## Grain Health Issues

### Soft or Mushy Grains

**Symptoms:**
- Grains feel soft, mushy, or break apart easily
- Loss of characteristic firm, bouncy texture
- Reduced fermentation activity

**Causes:**
- Over-fermentation (left too long in sugar solution)
- Contamination with harmful bacteria
- Poor water quality (too much chlorine)
- Nutrient depletion

**Solutions:**
1. **Rest period**: Place grains in fresh sugar water in fridge for 1-2 days
2. **Gentle refresh**: Use filtered/dechlorinated water only
3. **Reduce fermentation time**: Check batches more frequently
4. **Mineral boost**: Add pinch of unrefined sea salt
5. **Fresh start**: If severe, obtain new grains from healthy culture

### Grains Not Multiplying

**Symptoms:**
- No increase in grain volume over weeks/months
- Slow fermentation times
- Weak fizz in final product

**Causes:**
- Insufficient nutrients in environment
- Temperature too low consistently
- Infrequent use (grains need regular feeding)
- Chlorinated water damage

**Solutions:**
1. **Increase feeding frequency**: Use grains 2-3 times per week minimum
2. **Optimize temperature**: Maintain 20-25°C during fermentation
3. **Nutrient boost**: Add organic molasses (1 tsp per liter) occasionally
4. **Water improvement**: Use filtered or spring water exclusively
5. **Patience**: Healthy multiplication can take 4-6 weeks to establish

### White Film or Mold

**Symptoms:**
- White fuzzy growth on surface
- Musty or off odors
- Grains look different color/texture

**Critical Assessment:**
- **Kéfir film** (harmless): Thin, smooth, slightly bubbly white layer
- **Mold** (dangerous): Fuzzy, thick, colored patches (green/black/blue)

**If Mold:**
1. **Discard everything**: Grains, liquid, container
2. **Deep clean**: Sanitize all equipment with vinegar solution
3. **Start fresh**: Obtain new grains from reliable source

**If Kéfir Film:**
1. **Normal occurrence**: Can be stirred in or skimmed off
2. **Check conditions**: Usually indicates longer fermentation needed
3. **Adjust timing**: Reduce fermentation time slightly

## Fermentation Problems

### Too Sweet (Under-fermented)

**Symptoms:**
- Final product tastes too sweet
- Little to no fizz
- Clear appearance

**Causes:**
- Not enough grains for volume
- Temperature too low
- Fermentation time too short
- Weak/inactive grains

**Solutions:**
1. **Increase grain ratio**: Use 60-80g grains per liter
2. **Extend time**: Add 12-24 hours to fermentation
3. **Warm environment**: Move to warmer location (22-25°C)
4. **Grain activation**: Feed grains more frequently

### Too Sour (Over-fermented)

**Symptoms:**
- Very tart, acidic taste
- Possible alcohol smell
- Grains may be stressed

**Causes:**
- Too many grains for volume
- Temperature too high
- Fermentation time too long

**Solutions:**
1. **Reduce grain ratio**: Use 40-50g grains per liter
2. **Shorter fermentation**: Check after 18-24 hours
3. **Cool environment**: Move to cooler location (18-22°C)
4. **Dilute result**: Add fresh water to current batch

### No Carbonation

**Symptoms:**
- Final product is flat
- No fizz when opened
- Tastes correct otherwise

**Causes:**
- Insufficient second fermentation
- Bottles not airtight
- Low sugar content for carbonation
- Temperature too low for bottle conditioning

**Solutions:**
1. **Proper bottles**: Use flip-top or pressure-rated bottles
2. **Second fermentation**: 12-24 hours at room temperature in sealed bottles
3. **Add priming sugar**: 1-2g sugar per 500ml bottle before sealing
4. **Warm location**: Keep bottles at 20-25°C for carbonation
5. **Test seal**: Ensure bottles are completely airtight

## Water Quality Issues

### Chlorinated Water Problems

**Symptoms:**
- Slow fermentation
- Weak grain multiplication
- Off flavors

**Solutions:**
1. **Dechlorination**: Let tap water stand 24 hours before use
2. **Filtration**: Use carbon filter or buy filtered water
3. **Vitamin C method**: Add tiny pinch ascorbic acid to neutralize chlorine

### Hard Water Issues

**Symptoms:**
- Slow fermentation
- Mineral taste in final product
- Grain stress over time

**Solutions:**
1. **Use spring water**: Best option for consistent results
2. **Water softening**: Use distilled water occasionally (not exclusively)
3. **Mineral balance**: Add pinch of sea salt if using distilled water

## Seasonal Adjustments

### Winter Fermentation

**Common issues:**
- Slow fermentation due to cold
- Grains become less active

**Solutions:**
- Increase fermentation time to 36-48 hours
- Find warmest spot in house (near heater, on top of fridge)
- Use slightly more grains (10-15% increase)
- Consider heating pad set to low temperature

### Summer Fermentation

**Common issues:**
- Over-fermentation happens quickly
- Risk of contamination higher

**Solutions:**
- Check batches every 12-18 hours
- Move to coolest location
- Reduce grain amount slightly
- Extra attention to cleanliness

## Emergency Protocols

### Suspected Contamination

1. **Stop immediately**: Don't consume questionable product
2. **Isolate grains**: Separate grains from liquid
3. **Assess grains**: Look for mold, smell test, texture check
4. **Clean everything**: Sanitize all equipment
5. **Rest grains**: If grains seem okay, rest in fridge in sugar water
6. **Start conservatively**: Small test batch first

### Total Failure Recovery

1. **Document what happened**: Note conditions, timing, observations
2. **Clean slate**: Sanitize all equipment thoroughly
3. **Source new grains**: Get from reliable supplier or friend
4. **Start simple**: Basic recipe, optimal conditions
5. **Monitor closely**: Daily checks for first week

## Prevention Best Practices

### Daily Habits
- Use clean utensils always
- Check active batches twice daily
- Maintain consistent temperature
- Use quality water

### Weekly Maintenance
- Deep clean all equipment
- Check grain health and stock
- Plan batch schedule
- Review fermentation timing

### Monthly Deep Care
- Refresh mother grain batch
- Clean and inspect storage containers
- Review and adjust seasonal practices
- Backup grain culture (share with friends)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "p-salmon",
  "slug": "kefir-batch-manager",
  "displayName": "Kefir Batch Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771778953604,
    "commit": "https://github.com/openclaw/skills/commit/3a312058b551d69d716de42647feae94051793a5"
  },
  "history": []
}
```

### assets/batch_template.json

```json
{
  "batch_id": "batch_YYYYMMDD_HHMM",
  "start_time": null,
  "end_time": null,
  "status": "planned",
  "ingredients": {
    "water_ml": 1500,
    "grains_g": 80,
    "sugar_g": 80,
    "salt_g": 1.5,
    "lemon_ml": 22.5,
    "fruits": [],
    "spices": [],
    "additional_ingredients": {}
  },
  "conditions": {
    "temperature_c": 22,
    "season": "spring",
    "location": "",
    "humidity": null
  },
  "ratios": {
    "grains_per_liter": 53.3,
    "sugar_per_liter": 53.3,
    "salt_per_liter": 1.0,
    "lemon_per_liter": 15.0
  },
  "timing": {
    "estimated_fermentation_hours": 36,
    "actual_fermentation_hours": null,
    "first_fermentation_start": null,
    "first_fermentation_end": null,
    "second_fermentation_start": null,
    "second_fermentation_end": null
  },
  "observations": {
    "notes": [],
    "photos": [],
    "daily_checks": [
      {
        "timestamp": "",
        "appearance": "",
        "smell": "",
        "taste": "",
        "carbonation": "",
        "grain_condition": "",
        "notes": ""
      }
    ]
  },
  "results": {
    "quality_rating": null,
    "taste_notes": "",
    "carbonation_level": null,
    "color": "",
    "clarity": "",
    "yield_ml": null,
    "success_factors": [],
    "improvement_notes": []
  },
  "grain_management": {
    "grains_used_g": null,
    "grains_recovered_g": null,
    "grain_condition_before": "",
    "grain_condition_after": "",
    "grain_multiplication": false,
    "new_grain_weight_g": null
  },
  "recipe": {
    "name": "Standard Kéfir de Fruits",
    "variation": "",
    "source": "",
    "difficulty": "beginner",
    "season_optimal": ["spring", "autumn"],
    "tags": []
  },
  "metadata": {
    "created_by": "kefir-batch-manager",
    "created_at": null,
    "updated_at": null,
    "version": "1.0",
    "notes": "Template for kéfir batch tracking"
  }
}
```

### kefir_batches.json

```json
[
  {
    "batch_id": "batch_20260222_1343",
    "start_time": "2026-02-22T13:43:10.255676",
    "end_time": null,
    "ingredients": {
      "grains_g": 80.0,
      "water_ml": 1500.0,
      "sugar_g": 80.0
    },
    "ratios": {
      "grains_per_liter": 53.333333333333336,
      "sugar_per_liter": 53.333333333333336
    },
    "temperature": 23.0,
    "notes": [],
    "photos": [],
    "quality_rating": null,
    "taste_notes": "",
    "status": "active"
  }
]
```

### scripts/batch_tracker.py

```python
#!/usr/bin/env python3
"""
Kéfir Batch Tracker
Manages complete lifecycle of kéfir fermentation batches
"""

import json
import datetime
from typing import Dict, List, Optional
import os

class KefirBatch:
    def __init__(self, batch_id: str = None):
        self.batch_id = batch_id or self._generate_batch_id()
        self.start_time = None
        self.end_time = None
        self.ingredients = {}
        self.ratios = {}
        self.temperature = None
        self.notes = []
        self.photos = []
        self.quality_rating = None
        self.taste_notes = ""
        self.status = "planned"  # planned, active, complete

    def _generate_batch_id(self) -> str:
        """Generate unique batch ID based on timestamp"""
        return f"batch_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}"

    def start_batch(self, ingredients: Dict[str, float], temperature: float = 22.0):
        """Start a new fermentation batch"""
        self.start_time = datetime.datetime.now()
        self.ingredients = ingredients
        self.temperature = temperature
        self.status = "active"
        
        # Calculate ratios
        water_volume = ingredients.get('water_ml', 1500)
        self.ratios = {
            'grains_per_liter': (ingredients.get('grains_g', 80) / water_volume) * 1000,
            'sugar_per_liter': (ingredients.get('sugar_g', 80) / water_volume) * 1000
        }
        
        # Estimate completion time based on temperature
        base_hours = 36
        if temperature > 25:
            estimated_hours = max(18, base_hours - (temperature - 22) * 2)
        elif temperature < 20:
            estimated_hours = base_hours + (22 - temperature) * 2
        else:
            estimated_hours = base_hours
            
        self.estimated_completion = self.start_time + datetime.timedelta(hours=estimated_hours)
        
        return {
            'batch_id': self.batch_id,
            'started': self.start_time.isoformat(),
            'estimated_ready': self.estimated_completion.isoformat(),
            'ratios': self.ratios
        }

    def add_note(self, note: str, photo_path: str = None):
        """Add observation note and optional photo"""
        entry = {
            'timestamp': datetime.datetime.now().isoformat(),
            'note': note
        }
        if photo_path:
            entry['photo'] = photo_path
            self.photos.append(photo_path)
        self.notes.append(entry)

    def complete_batch(self, quality_rating: int, taste_notes: str = ""):
        """Complete the batch with final assessment"""
        self.end_time = datetime.datetime.now()
        self.status = "complete"
        self.quality_rating = quality_rating
        self.taste_notes = taste_notes
        
        duration_hours = (self.end_time - self.start_time).total_seconds() / 3600
        
        return {
            'batch_id': self.batch_id,
            'duration_hours': round(duration_hours, 1),
            'quality_rating': quality_rating,
            'completed': self.end_time.isoformat()
        }

    def to_dict(self) -> Dict:
        """Export batch data as dictionary"""
        return {
            'batch_id': self.batch_id,
            'start_time': self.start_time.isoformat() if self.start_time else None,
            'end_time': self.end_time.isoformat() if self.end_time else None,
            'ingredients': self.ingredients,
            'ratios': self.ratios,
            'temperature': self.temperature,
            'notes': self.notes,
            'photos': self.photos,
            'quality_rating': self.quality_rating,
            'taste_notes': self.taste_notes,
            'status': self.status
        }

def load_batch_history(data_file: str = "kefir_batches.json") -> List[Dict]:
    """Load batch history from JSON file"""
    if not os.path.exists(data_file):
        return []
    
    with open(data_file, 'r') as f:
        return json.load(f)

def save_batch(batch: KefirBatch, data_file: str = "kefir_batches.json"):
    """Save batch to history file"""
    history = load_batch_history(data_file)
    
    # Update existing batch or add new one
    batch_dict = batch.to_dict()
    for i, existing in enumerate(history):
        if existing['batch_id'] == batch.batch_id:
            history[i] = batch_dict
            break
    else:
        history.append(batch_dict)
    
    with open(data_file, 'w') as f:
        json.dump(history, f, indent=2)

def get_active_batches(data_file: str = "kefir_batches.json") -> List[Dict]:
    """Get all currently active batches"""
    history = load_batch_history(data_file)
    return [batch for batch in history if batch['status'] == 'active']

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python batch_tracker.py <command> [args]")
        print("Commands: start, note, complete, active, history")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "start":
        # Example: python batch_tracker.py start 80 1500 80 22
        if len(sys.argv) < 6:
            print("Usage: python batch_tracker.py start <grains_g> <water_ml> <sugar_g> <temp_c>")
            sys.exit(1)
        
        batch = KefirBatch()
        ingredients = {
            'grains_g': float(sys.argv[2]),
            'water_ml': float(sys.argv[3]),
            'sugar_g': float(sys.argv[4])
        }
        temperature = float(sys.argv[5])
        
        result = batch.start_batch(ingredients, temperature)
        save_batch(batch)
        print(f"Started batch {result['batch_id']}")
        print(f"Estimated ready: {result['estimated_ready']}")
        print(f"Ratios: {result['ratios']}")
    
    elif command == "active":
        active = get_active_batches()
        if not active:
            print("No active batches")
        else:
            for batch in active:
                print(f"Batch {batch['batch_id']}: {batch['status']}")
                if batch['start_time']:
                    start = datetime.datetime.fromisoformat(batch['start_time'])
                    elapsed = datetime.datetime.now() - start
                    print(f"  Running for: {elapsed}")
    
    elif command == "history":
        history = load_batch_history()
        print(f"Total batches: {len(history)}")
        for batch in history[-5:]:  # Show last 5
            status = batch['status']
            quality = batch.get('quality_rating', 'N/A')
            print(f"  {batch['batch_id']}: {status} (Quality: {quality})")
```

### scripts/ratio_calculator.py

```python
#!/usr/bin/env python3
"""
Kéfir Ratio Calculator
Calculates optimal ingredient ratios for different batch sizes and conditions
"""

import math
from typing import Dict, Tuple, Optional

class KefirRatioCalculator:
    """Calculate optimal ratios for kéfir fermentation"""
    
    # Standard ratios per liter
    STANDARD_RATIOS = {
        'grains_g_per_l': 50,      # 50g grains per liter
        'sugar_g_per_l': 50,       # 50g sugar per liter
        'salt_g_per_l': 1,         # 1g salt per liter (optional)
        'lemon_ml_per_l': 15       # 15ml lemon juice per liter
    }
    
    # Seasonal adjustments
    SEASONAL_FACTORS = {
        'winter': {'grains': 1.1, 'fermentation_hours': 48},
        'spring': {'grains': 1.0, 'fermentation_hours': 36},
        'summer': {'grains': 0.9, 'fermentation_hours': 24},
        'autumn': {'grains': 1.0, 'fermentation_hours': 36}
    }

    def __init__(self):
        self.temperature_factors = self._calculate_temperature_factors()

    def _calculate_temperature_factors(self) -> Dict[int, float]:
        """Calculate fermentation speed factors for different temperatures"""
        factors = {}
        for temp in range(15, 35):
            # Optimal temperature is 22°C, factor decreases as we move away
            if temp <= 22:
                factors[temp] = 1.0 + (22 - temp) * 0.15  # Slower at lower temps
            else:
                factors[temp] = max(0.5, 1.0 - (temp - 22) * 0.1)  # Faster at higher temps
        return factors

    def calculate_ingredients(self, 
                            volume_ml: float, 
                            temperature: float = 22,
                            season: str = 'spring',
                            strength: str = 'normal') -> Dict[str, float]:
        """
        Calculate ingredient amounts for given volume and conditions
        
        Args:
            volume_ml: Total water volume in milliliters
            temperature: Fermentation temperature in Celsius
            season: Current season (winter/spring/summer/autumn)
            strength: Desired strength (light/normal/strong)
        """
        volume_l = volume_ml / 1000
        
        # Base ratios
        base_grains = self.STANDARD_RATIOS['grains_g_per_l'] * volume_l
        base_sugar = self.STANDARD_RATIOS['sugar_g_per_l'] * volume_l
        
        # Seasonal adjustment
        seasonal_factor = self.SEASONAL_FACTORS.get(season, self.SEASONAL_FACTORS['spring'])
        grains_adjustment = seasonal_factor['grains']
        
        # Strength adjustment
        strength_factors = {
            'light': 0.8,
            'normal': 1.0,
            'strong': 1.3
        }
        strength_factor = strength_factors.get(strength, 1.0)
        
        # Temperature adjustment for fermentation time
        temp_factor = self.temperature_factors.get(int(temperature), 1.0)
        
        # Final calculations
        grains_g = base_grains * grains_adjustment * strength_factor
        sugar_g = base_sugar * strength_factor
        salt_g = self.STANDARD_RATIOS['salt_g_per_l'] * volume_l
        lemon_ml = self.STANDARD_RATIOS['lemon_ml_per_l'] * volume_l
        
        # Estimated fermentation time
        base_hours = seasonal_factor['fermentation_hours']
        estimated_hours = base_hours / temp_factor
        
        return {
            'water_ml': volume_ml,
            'grains_g': round(grains_g, 1),
            'sugar_g': round(sugar_g, 1),
            'salt_g': round(salt_g, 1),
            'lemon_ml': round(lemon_ml, 1),
            'estimated_fermentation_hours': round(estimated_hours, 1),
            'ratios_per_liter': {
                'grains': round(grains_g / volume_l, 1),
                'sugar': round(sugar_g / volume_l, 1)
            }
        }

    def scale_recipe(self, original_recipe: Dict, new_volume_ml: float) -> Dict:
        """Scale existing recipe to new volume"""
        original_volume = original_recipe.get('water_ml', 1500)
        scale_factor = new_volume_ml / original_volume
        
        scaled = {}
        for ingredient, amount in original_recipe.items():
            if ingredient == 'water_ml':
                scaled[ingredient] = new_volume_ml
            elif isinstance(amount, (int, float)):
                scaled[ingredient] = round(amount * scale_factor, 1)
            else:
                scaled[ingredient] = amount
        
        return scaled

    def calculate_grain_multiplication(self, 
                                    initial_weight: float,
                                    days_active: int,
                                    batches_per_week: int = 2) -> Dict:
        """
        Estimate grain multiplication over time
        
        Args:
            initial_weight: Starting grain weight in grams
            days_active: Number of days grains have been active
            batches_per_week: How many batches per week
        """
        weeks = days_active / 7
        
        # Grains typically multiply 10-20% per week when actively used
        base_multiplication_rate = 0.15  # 15% per week
        
        # More frequent use = faster multiplication
        frequency_factor = min(1.5, batches_per_week / 2)
        
        final_weight = initial_weight * (1 + base_multiplication_rate * frequency_factor) ** weeks
        total_growth = final_weight - initial_weight
        
        return {
            'initial_weight_g': initial_weight,
            'estimated_current_weight_g': round(final_weight, 1),
            'total_growth_g': round(total_growth, 1),
            'growth_percentage': round((total_growth / initial_weight) * 100, 1),
            'weeks_active': round(weeks, 1)
        }

    def optimize_for_conditions(self, 
                               target_volume_ml: float,
                               available_grains_g: float,
                               temperature: float,
                               desired_strength: str = 'normal') -> Dict:
        """Optimize recipe based on available grains and conditions"""
        
        # Calculate what volume we can make with available grains
        volume_l = target_volume_ml / 1000
        optimal_grains_needed = self.STANDARD_RATIOS['grains_g_per_l'] * volume_l
        
        if available_grains_g < optimal_grains_needed * 0.6:
            # Not enough grains, suggest smaller batch
            max_volume_l = available_grains_g / (self.STANDARD_RATIOS['grains_g_per_l'] * 0.6)
            suggested_volume_ml = max_volume_l * 1000
            
            return {
                'warning': 'Insufficient grains for target volume',
                'suggested_volume_ml': round(suggested_volume_ml, 0),
                'grains_needed_g': round(optimal_grains_needed, 1),
                'grains_available_g': available_grains_g
            }
        
        # Calculate optimal recipe
        recipe = self.calculate_ingredients(
            target_volume_ml, 
            temperature, 
            strength=desired_strength
        )
        
        # Adjust for available grains
        if available_grains_g != recipe['grains_g']:
            recipe['grains_g'] = available_grains_g
            recipe['note'] = f"Using available grains ({available_grains_g}g) instead of optimal ({recipe['grains_g']}g)"
        
        return recipe

def main():
    """Command line interface for ratio calculator"""
    import sys
    
    if len(sys.argv) < 2:
        print("Kéfir Ratio Calculator")
        print("Usage:")
        print("  python ratio_calculator.py calculate <volume_ml> [temperature] [season] [strength]")
        print("  python ratio_calculator.py multiply <initial_weight_g> <days_active> [batches_per_week]")
        print("  python ratio_calculator.py optimize <volume_ml> <available_grains_g> <temperature>")
        sys.exit(1)
    
    calc = KefirRatioCalculator()
    command = sys.argv[1]
    
    if command == "calculate":
        volume_ml = float(sys.argv[2])
        temperature = float(sys.argv[3]) if len(sys.argv) > 3 else 22
        season = sys.argv[4] if len(sys.argv) > 4 else 'spring'
        strength = sys.argv[5] if len(sys.argv) > 5 else 'normal'
        
        result = calc.calculate_ingredients(volume_ml, temperature, season, strength)
        print(f"Recipe for {volume_ml}ml at {temperature}°C:")
        for ingredient, amount in result.items():
            if isinstance(amount, dict):
                continue
            unit = 'ml' if 'ml' in ingredient else ('g' if 'g' in ingredient else ('hours' if 'hours' in ingredient else ''))
            print(f"  {ingredient}: {amount} {unit}")
    
    elif command == "multiply":
        initial_weight = float(sys.argv[2])
        days_active = int(sys.argv[3])
        batches_per_week = int(sys.argv[4]) if len(sys.argv) > 4 else 2
        
        result = calc.calculate_grain_multiplication(initial_weight, days_active, batches_per_week)
        print("Grain multiplication estimate:")
        for key, value in result.items():
            print(f"  {key}: {value}")

if __name__ == "__main__":
    main()
```

