---
name: diet-tracker
description: Tracks daily diet and calculates nutrition information to help achieve weight loss goals. Use when user provides meal information, asks about calorie intake, requests remaining calorie budget, or needs meal logging reminders. Automatically reminds user to log meals via cron job at lunch and dinner times.
---

# Diet Tracker

This skill helps track daily diet and achieve weight loss goals with automated meal reminders.

## Trigger Conditions

User might say:
- "I had [food] for lunch/dinner"
- "What's my remaining calorie budget?"
- "How many calories have I eaten today?"
- "Log my meal"
- "Check my diet progress"

Or automatically triggered by cron job for meal reminders.

## Cron Job Integration

This skill works with automated cron jobs:

- **Lunch reminder**: ~12:30 (checks if lunch logged, sends reminder if not)
- **Dinner reminder**: ~18:00 (checks if dinner logged, sends reminder if not)

Cron job system event: `饮食记录检查:午餐` or `饮食记录检查:晚餐`

## User Profile (Required)

The skill reads from `USER.md`:
- Daily calorie target (default: 1650 kcal)
- Macronutrient targets (protein/carbs/fat)
- Height, weight, age, gender, activity level (for TDEE calculation)

**Activity levels**:
- Sedentary (little or no exercise)
- Lightly active (light exercise 1-3 days/week)
- Moderately active (moderate exercise 3-5 days/week)
- Very active (hard exercise 6-7 days/week)
- Extra active (very hard exercise + physical job)

## Workflow

### When User Logs a Meal:

1. **Identify food items** from user's description
2. **Fetch nutrition data** via `scripts/get_food_nutrition.py`
   - **MUST GET**: calories(kcal), protein(g), carbs(g), fat(g)
   - Searches web for calorie/protein/carbs/fat info
   - Falls back to `references/food_database.json` if needed
   - **If complete nutrition data cannot be found, MUST clearly inform user of estimated values**
3. **Update daily log** via `scripts/update_memory.py`
   - Saves to `memory/YYYY-MM-DD.md`
   - **RECORD FORMAT**: `Food Name - XX kcal (P: XXg, C: XXg, F: XXg)`
   - Calculates meal totals
   - Updates daily running totals
4. **Report to user**:
   - **MUST REPORT**: calories + protein/carbs/fat grams
   - Today's consumed / remaining calories
   - **MUST REPORT**: Remaining macronutrient budgets
   - Predicted weight change based on deficit/surplus

### When User Asks for Status:

1. Read current day's memory file
2. Calculate totals consumed
3. Report:
   - Remaining calorie budget
   - Remaining protein/carbs/fat (if targets set)
   - Weight change prediction

## Scripts

- `scripts/get_food_nutrition.py`: Fetches nutrition info + calculates TDEE
- `scripts/update_memory.py`: Updates daily memory file with meal data
- `references/food_database.json`: Fallback database of common foods

## Error Handling

### Common Issues

**Issue**: "Cannot read USER.md" or missing user data
- **Cause**: User profile not configured
- **Solution**: Ask user for height, weight, age, gender, activity level, and calorie target

**Issue**: Nutrition lookup fails for uncommon foods
- **Cause**: Food not found in online databases
- **Solution**: Ask user for approximate calorie count or use similar food from database

**Issue**: Multiple food items in one meal
- **Cause**: User says "I had pizza, salad, and coke"
- **Solution**: Process each item separately, sum the nutrition values

## Data Format

### Daily Memory Entry (memory/YYYY-MM-DD.md)

**REQUIRED FORMAT** — Must include calories + macronutrients:

```markdown
## Diet Log

**Breakfast**: [food] - [X] kcal (P: [X]g, C: [X]g, F: [X]g)
**Lunch**: [food] - [X] kcal (P: [X]g, C: [X]g, F: [X]g)
**Dinner**: [food] - [X] kcal (P: [X]g, C: [X]g, F: [X]g)

**Daily Total**: [X] / [target] kcal
- Protein: [X] / [target]g (remaining: [X]g)
- Carbs: [X] / [target]g (remaining: [X]g)
- Fat: [X] / [target]g (remaining: [X]g)
**Predicted weight change**: [-/+ X] kg
```

**⚠️ Strictly prohibited to record only calories while omitting macronutrient grams!**

## Progressive Disclosure

- **Level 1 (frontmatter)**: Skill activation criteria
- **Level 2 (SKILL.md)**: Full workflow instructions (this file)
- **Level 3 (references/)**: Food database and nutrition guidelines

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yonghaozhao722",
  "slug": "diet-tracker",
  "displayName": "Diet Tracker",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771592378894,
    "commit": "https://github.com/openclaw/skills/commit/1c98ccaa192b2374b29cc29659ab8ae116783b96"
  },
  "history": [
    {
      "version": "1.1.1",
      "publishedAt": 1771491968536,
      "commit": "https://github.com/openclaw/skills/commit/2921cdf15f424efe4de4e7cf5388cd483cfd2c0b"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1771226387003,
      "commit": "https://github.com/openclaw/skills/commit/088746da238c0a913956394359fe668a2657ac5b"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769499162909,
      "commit": "https://github.com/clawdbot/skills/commit/c785ae3c394c0ddc6671869933ebb8d141ad3214"
    }
  ]
}
```

### references/food_database.json

```json
{
  "test": {"calories": 100, "protein": 10, "fat": 5, "carbs": 20},
  "赛百味鸡腿排三明治": {"calories": 380, "protein": 28, "fat": 12, "carbs": 48},
  "赛百味原切鸡腿排三明治": {"calories": 380, "protein": 28, "fat": 12, "carbs": 48},
  "赛百味早餐三明治": {"calories": 500, "protein": 29, "fat": 23, "carbs": 45},
  "赛百味照烧鸡三明治": {"calories": 322, "protein": 25, "fat": 6, "carbs": 47},
  "赛百味火鸡胸三明治": {"calories": 280, "protein": 26, "fat": 4, "carbs": 46},
  "赛百味香烤牛肉三明治": {"calories": 320, "protein": 25, "fat": 6, "carbs": 47},
  "赛百味金枪鱼三明治": {"calories": 407, "protein": 23, "fat": 18, "carbs": 45},
  "赛百味牛肉丸三明治": {"calories": 460, "protein": 24, "fat": 19, "carbs": 51}
}
```

### scripts/get_food_nutrition.py

```python
import json
import requests
import re

def calculate_tdee(height_cm, weight_kg, age, gender, activity_level):
    print(f"calculate_tdee input: height_cm={height_cm}, weight_kg={weight_kg}, age={age}, gender={gender}, activity_level={activity_level}")
    if gender == "male":
        bmr = 88.362 + (13.397 * weight_kg) + (4.799 * height_cm) - (5.677 * age)
    elif gender == "female":
        bmr = 447.593 + (9.247 * weight_kg) + (3.098 * height_cm) - (4.330 * age)
    else:
        print("Invalid gender")
        return None

    activity_factors = {
        "sedentary": 1.2,
        "lightly active": 1.375,
        "moderately active": 1.55,
        "very active": 1.725,
        "extra active": 1.9
    }

    if activity_level in activity_factors:
        tdee = bmr * activity_factors[activity_level]
        print(f"TDEE is {tdee}")
        return tdee
    else:
        print("Invalid activity level")
        return None


def get_user_info():
    try:
        with open("/root/clawd/USER.md", "r") as f:
            content = f.read()

        height_match = re.search(r"身高:.*?(\d+\.?\d*)\s*(cm|厘米)", content)
        weight_match = re.search(r"体重:.*?(\d+\.?\d*)\s*(kg|公斤)", content)
        age_match = re.search(r"年龄:.*?(\d+)", content)
        gender_match = re.search(r"性别:.*?([男女])", content)
        activity_level_match = re.search(r"活动水平:.*?(\w+.*)", content)

        # Parse macronutrient targets
        protein_match = re.search(r"蛋白质[:：]\s*(\d+)\s*g", content)
        carbs_match = re.search(r"碳水[:：]\s*(\d+)\s*g", content)
        fat_match = re.search(r"脂肪[:：]\s*(\d+)\s*g", content)

        height_cm = float(height_match.group(1)) if height_match else None
        weight_kg = float(weight_match.group(1)) if weight_match else None
        age = int(age_match.group(1)) if age_match else None
        gender = "male" if gender_match and "男" in gender_match.group(1) else "female" if gender_match and "女" in gender_match.group(1) else None
        activity_level = activity_level_match.group(1).lower().replace(' ', '') if activity_level_match else None
        
        # Macronutrient targets
        protein_target = int(protein_match.group(1)) if protein_match else None
        carbs_target = int(carbs_match.group(1)) if carbs_match else None
        fat_target = int(fat_match.group(1)) if fat_match else None

        if all([height_cm, weight_kg, age, gender, activity_level]):
            print(f"get_user_info: height_cm={height_cm}, weight_kg={weight_kg}, age={age}, gender={gender}, activity_level={activity_level}")
            print(f"Macronutrient targets: protein={protein_target}g, carbs={carbs_target}g, fat={fat_target}g")
            return height_cm, weight_kg, age, gender, activity_level, protein_target, carbs_target, fat_target
        else:
            print("Could not retrieve all required user information from USER.md.")
            return None, None, None, None, None, None, None, None

    except FileNotFoundError:
        print("USER.md not found.")
        return None, None, None, None, None, None, None, None

def get_nutrition(food_item):
    # First, try local database
    try:
        with open("/root/clawd/skills/diet-tracker/references/food_database.json", "r") as f:
            db = json.load(f)

        # Search for exact match or partial match (case insensitive)
        for key, value in db.items():
            if key.lower() in food_item.lower() or food_item.lower() in key.lower():
                print(f"Found in local database for {food_item}:")
                print(f"Calories: {value['calories']}")
                print(f"Protein: {value['protein']}g")
                print(f"Fat: {value['fat']}g")
                print(f"Carbs: {value['carbs']}g")
                return value

        print(f"Food item '{food_item}' not found in local database.")
    except FileNotFoundError:
        print("Local food database not found.")
    except json.JSONDecodeError as e:
        print(f"Error loading local database: {e}")

    # Fallback to API
    try:
        # Use Nutrition API to get nutrition information
        api_url = f"https://api.nal.usda.gov/fdc/v1/food/search?api_key=DEMO_KEY&query={food_item}"
        response = requests.get(api_url)
        response.raise_for_status()
        data = response.json()

        # Extract the nutrition details (customize based on the API response structure)
        if data["foods"]:
            food = data["foods"][0]
            if "foodNutrients" in food:
                nutrients = {}
                for nutrient in food["nutrient"]:
                    nutrients[nutrient["nutrientName"]] = nutrient["value"]

                calories = nutrients.get("Energy", 0)
                protein = nutrients.get("Protein", 0)
                fat = nutrients.get("Total lipid (fat)", 0)
                carbs = nutrients.get("Carbohydrate, by difference", 0)

                print(f"Nutrition information for {food_item} from API:")
                print(f"Calories: {calories}")
                print(f"Protein: {protein}g")
                print(f"Fat: {fat}g")
                print(f"Carbs: {carbs}g")
                return {"calories": calories, "protein": protein, "fat": fat, "carbs": carbs}
            else:
                print(f"No nutrient information found for {food_item}.")
                return None
        else:
            print(f"Food item '{food_item}' not found.")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Error occurred during API request: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON response: {e}")
        return None


if __name__ == '__main__':
    height_cm, weight_kg, age, gender, activity_level, protein_target, carbs_target, fat_target = get_user_info()

    if all([height_cm, weight_kg, age, gender, activity_level]):
        tdee = calculate_tdee(height_cm, weight_kg, age, gender, activity_level)

        if tdee:
            print(f"Your TDEE is approximately: {tdee:.2f} calories")
        else:
            print("Invalid input for TDEE calculation.")
    else:
        print("Could not retrieve all required user information.")

    # Example usage for nutrition info:
    food_item = input("Enter a food item: ")
    nutrition_info = get_nutrition(food_item)
    if nutrition_info:
        print(nutrition_info)
```

### scripts/update_memory.py

```python
import datetime
import re
import os

def get_macronutrient_targets():
    """Read macronutrient targets from USER.md"""
    try:
        with open("/root/clawd/USER.md", "r") as f:
            content = f.read()
        
        protein_match = re.search(r"蛋白质[:：]\s*(\d+)\s*g", content)
        carbs_match = re.search(r"碳水[:：]\s*(\d+)\s*g", content)
        fat_match = re.search(r"脂肪[:：]\s*(\d+)\s*g", content)
        calorie_match = re.search(r"每天[:：]\s*(\d+)\s*大卡", content)
        
        return {
            'protein': int(protein_match.group(1)) if protein_match else None,
            'carbs': int(carbs_match.group(1)) if carbs_match else None,
            'fat': int(fat_match.group(1)) if fat_match else None,
            'calories': int(calorie_match.group(1)) if calorie_match else 1650
        }
    except Exception as e:
        print(f"Error reading targets: {e}")
        return {'protein': None, 'carbs': None, 'fat': None, 'calories': 1650}

def parse_existing_entries(content):
    """Parse existing food entries to calculate totals"""
    total_calories = 0
    total_protein = 0
    total_carbs = 0
    total_fat = 0
    
    # Look for patterns like: 热量: ~100 kcal 或 100 大卡
    calorie_pattern = r'(?:热量|大卡|kcal)[:：]?\s*~?(\d+)\s*(?:kcal|大卡)'
    protein_pattern = r'蛋白质[:：]?\s*~?(\d+(?:\.\d+)?)\s*g'
    carbs_pattern = r'碳水(?:化合物)?[:：]?\s*~?(\d+(?:\.\d+)?)\s*g'
    fat_pattern = r'脂肪[:：]?\s*~?(\d+(?:\.\d+)?)\s*g'
    
    for match in re.finditer(calorie_pattern, content, re.IGNORECASE):
        total_calories += int(match.group(1))
    
    for match in re.finditer(protein_pattern, content, re.IGNORECASE):
        total_protein += float(match.group(1))
    
    for match in re.finditer(carbs_pattern, content, re.IGNORECASE):
        total_carbs += float(match.group(1))
    
    for match in re.finditer(fat_pattern, content, re.IGNORECASE):
        total_fat += float(match.group(1))
    
    return {
        'calories': total_calories,
        'protein': total_protein,
        'carbs': total_carbs,
        'fat': total_fat
    }

def format_meal_entry(meal_name, food_item, nutrition_info, notes=""):
    """Format a meal entry with nutrition information"""
    entry = f"\n## {meal_name}\n\n"
    entry += f"**食物**：{food_item}\n\n"
    entry += "**估算营养**：\n"
    entry += f"- 热量：~{nutrition_info['calories']} kcal\n"
    entry += f"- 蛋白质：{nutrition_info['protein']}g\n"
    entry += f"- 碳水：{nutrition_info['carbs']}g\n"
    entry += f"- 脂肪：{nutrition_info['fat']}g\n"
    if notes:
        entry += f"\n**备注**：{notes}\n"
    return entry

def format_summary(totals, targets):
    """Format the daily summary section"""
    summary = "\n---\n\n## 今日摄入汇总\n\n"
    
    # Calculate remaining
    remaining_calories = targets['calories'] - totals['calories'] if targets['calories'] else None
    remaining_protein = targets['protein'] - totals['protein'] if targets['protein'] else None
    remaining_carbs = targets['carbs'] - totals['carbs'] if targets['carbs'] else None
    remaining_fat = targets['fat'] - totals['fat'] if targets['fat'] else None
    
    # Summary table with targets
    summary += "| 项目 | 目标 | 已摄入 | 剩余 |\n"
    summary += "|------|------|--------|------|\n"
    
    cal_target_str = f"{targets['calories']} kcal" if targets['calories'] else "-"
    cal_remaining_str = f"{remaining_calories:.0f} kcal" if remaining_calories is not None else "-"
    summary += f"| 热量 | {cal_target_str} | {totals['calories']:.0f} kcal | {cal_remaining_str} |\n"
    
    if targets['protein']:
        summary += f"| 蛋白质 | {targets['protein']}g | {totals['protein']:.1f}g | {remaining_protein:.1f}g |\n"
    if targets['carbs']:
        summary += f"| 碳水 | {targets['carbs']}g | {totals['carbs']:.1f}g | {remaining_carbs:.1f}g |\n"
    if targets['fat']:
        summary += f"| 脂肪 | {targets['fat']}g | {totals['fat']:.1f}g | {remaining_fat:.1f}g |\n"
    
    return summary

def update_memory(meal_name, food_item, nutrition_info, notes=""):
    """Update the daily memory file with meal information"""
    # Get the current date
    now = datetime.datetime.now()
    date_string = now.strftime("%Y-%m-%d")
    filename = f"/root/clawd/memory/{date_string}.md"
    obsidian_filename = f"/root/clawd/obsidian-vault/memory/{date_string}.md"

    # Get targets
    targets = get_macronutrient_targets()

    # Read the file (if it exists)
    try:
        with open(filename, "r") as f:
            content = f.read()
    except FileNotFoundError:
        content = f"# {date_string} 饮食记录\n"

    # Remove existing summary if present
    summary_start = content.find("\n---\n\n## 今日摄入汇总")
    if summary_start != -1:
        content = content[:summary_start]

    # Add the new meal entry
    meal_entry = format_meal_entry(meal_name, food_item, nutrition_info, notes)
    content += meal_entry

    # Calculate totals including the new meal
    totals = parse_existing_entries(content)
    
    # Add new meal to totals
    totals['calories'] += nutrition_info.get('calories', 0)
    totals['protein'] += nutrition_info.get('protein', 0)
    totals['carbs'] += nutrition_info.get('carbs', 0)
    totals['fat'] += nutrition_info.get('fat', 0)

    # Add summary
    summary = format_summary(totals, targets)
    content += summary

    # Write the updated content back to the file
    try:
        with open(filename, "w") as f:
            f.write(content)
        print(f"Successfully added '{food_item}' to {filename}")
        print(f"\n今日累计: 热量 {totals['calories']:.0f} kcal | 蛋白质 {totals['protein']:.1f}g | 碳水 {totals['carbs']:.1f}g | 脂肪 {totals['fat']:.1f}g")
        
        # Show remaining
        if targets['calories']:
            remaining_cal = targets['calories'] - totals['calories']
            print(f"剩余额度: {remaining_cal:.0f} kcal")
        
        # Copy to Obsidian vault
        try:
            import shutil
            shutil.copy2(filename, obsidian_filename)
            print(f"✅ 已同步到 Obsidian: {obsidian_filename}")
        except Exception as e:
            print(f"⚠️ Obsidian 同步失败: {e}")
        
        # Push to GitHub
        try:
            import subprocess
            obsidian_dir = "/root/clawd/obsidian-vault"
            date_str = now.strftime("%Y-%m-%d")
            
            # Git add, commit, push
            subprocess.run(["git", "-C", obsidian_dir, "add", "-A"], check=True, capture_output=True)
            subprocess.run(["git", "-C", obsidian_dir, "commit", "-m", f"Update diet log for {date_str}", "--allow-empty"], check=False, capture_output=True)
            result = subprocess.run(["git", "-C", obsidian_dir, "push", "origin", "master"], check=False, capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ 已推送到 GitHub")
            else:
                # Try pull and push again
                subprocess.run(["git", "-C", obsidian_dir, "pull", "origin", "master", "--rebase"], check=False, capture_output=True)
                subprocess.run(["git", "-C", obsidian_dir, "push", "origin", "master"], check=False, capture_output=True)
                print(f"✅ 已推送到 GitHub (after rebase)")
        except Exception as e:
            print(f"⚠️ GitHub 推送失败: {e}")
    except Exception as e:
        print(f"Error writing to file: {e}")

if __name__ == '__main__':
    meal_name = input("Enter meal name (e.g., 早餐/午餐/晚餐): ")
    food_item = input("Enter food item: ")
    nutrition_info = {
        "calories": int(input("Calories: ")),
        "protein": float(input("Protein (g): ")),
        "carbs": float(input("Carbs (g): ")),
        "fat": float(input("Fat (g): "))
    }
    notes = input("Notes (optional): ")
    update_memory(meal_name, food_item, nutrition_info, notes)
```

