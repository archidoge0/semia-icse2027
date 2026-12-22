---
name: calorie-visualizer
description: Local calorie logging and visual reporting (auto-refreshes and returns report image after each log)
metadata:
  openclaw:
    emoji: "📊"
    os:
      - darwin
      - linux
    requires:
      bins:
        - python3
---

# Calorie Visualizer

A local skill for meal logging and visual nutrition analysis.

## Core Flow

1. User sends meal text/photo (upstream extracts calorie/protein values or calls food-db lookup).
2. `add` (or `add-food`) writes to `calorie_data.db`.
3. After write, `visual_renderer.py` generates a fresh report image.
4. CLI prints `REPORT_IMAGE:<path>` so the chat layer can send the image.

## Daily Goal Priority

1. `config.daily_goal` (manual override)
2. TDEE derived from `USER.md`
3. If user explicitly refuses profile data: logging only, no repeated prompting
4. Fallback default in renderer: `2000 kcal`

## CLI Commands

```bash
# Add a meal with explicit nutrition values
python3 scripts/calorie_visualizer.py add "food name" 500 25 [--photo /path/to/image.jpg]

# Add from local food database (local-first, online fallback optional)
python3 scripts/calorie_visualizer.py add-food "Subway chicken sandwich" --multiplier 1.0
python3 scripts/calorie_visualizer.py add-food "rice" --offline

# Daily summary
python3 scripts/calorie_visualizer.py summary

# Regenerate report image
python3 scripts/calorie_visualizer.py report

# Config
python3 scripts/calorie_visualizer.py config daily_goal 2000
python3 scripts/calorie_visualizer.py config user_refused_profile True
```

## Dependencies

```bash
cd skills/calorie-visualizer
python3 -m pip install -r requirements.txt
```

- Python libs: `html2image`, `Pillow`
- Online fallback: optional USDA API (`USDA_API_KEY`)
- Database: SQLite (built into Python)
- Rendering: requires system Chromium/Chrome (called by html2image)

## Storage

- `calorie_data.db` (local SQLite)
- No automatic external sync

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-02-17
### Added
- Initial release of Calorie Visualizer.
- Multi-modal input support (Photo/Text).
- TDEE calculation via `USER.md` integration.
- Mermaid-based trend reporting.
- Local SQLite database for data persistence.
- "Polite Inquiry" logic for missing user profile data.

### QUICK_START.md

# Quick Start - Calorie Visualizer

## 1) Add a meal

```bash
python3 scripts/calorie_visualizer.py add "sandwich" 450 20
```

You can also use the local food database (local-first, online fallback optional):

```bash
python3 scripts/calorie_visualizer.py add-food "Subway chicken sandwich" --multiplier 1.0

# local only
python3 scripts/calorie_visualizer.py add-food "rice" --offline
```

After a successful log, the skill will:
- write data to SQLite
- regenerate the latest report image
- print `REPORT_IMAGE:<image_path>`

## 2) View daily summary

```bash
python3 scripts/calorie_visualizer.py summary
```

## 3) Regenerate report manually

```bash
python3 scripts/calorie_visualizer.py report
```

## 4) Set a calorie target (optional)

```bash
python3 scripts/calorie_visualizer.py config daily_goal 2000
```

### README.md

# Calorie Visualizer 📊

Local calorie logging + visual nutrition reporting for OpenClaw.

## What you get

- Meal logging from structured text/photo extraction
- Local `food_database` lookup first (`add-food`), optional USDA online fallback with cache writeback
- Auto-updated daily report image (weekly bars + monthly line + budget line)
- `REPORT_IMAGE:` output after each successful log

## Quick usage

```bash
# Add a meal with explicit values
python3 scripts/calorie_visualizer.py add "chicken salad" 420 35

# Add from food database (local-first + online fallback)
python3 scripts/calorie_visualizer.py add-food "rice" --multiplier 1.0

# Local database only (disable online fallback)
python3 scripts/calorie_visualizer.py add-food "rice" --offline

# Daily summary
python3 scripts/calorie_visualizer.py summary

# Regenerate report image
python3 scripts/calorie_visualizer.py report
```

## Configuration

```bash
python3 scripts/calorie_visualizer.py config daily_goal 2000
python3 scripts/calorie_visualizer.py config user_refused_profile True
```

## Dependencies

```bash
cd skills/calorie-visualizer
python3 -m pip install -r requirements.txt
```

> `visual_renderer.py` requires a local Chromium/Chrome runtime (used by `html2image`).

Optional USDA online fallback:

```bash
export USDA_API_KEY=your_key
```

## Data & privacy

- Local storage only: `calorie_data.db`
- No automatic sync to third-party platforms


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vintlin",
  "slug": "calorie-visualizer",
  "displayName": "Calorie Visualizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771331024007,
    "commit": "https://github.com/openclaw/skills/commit/05230503067b8039bbab3e51f35e7ac5542e86a1"
  },
  "history": []
}
```

### data/food_database.json

```json
{
  "schema_version": "1.2",
  "foods": [
    {
      "name": "米饭",
      "aliases": [
        "白米饭",
        "熟米饭"
      ],
      "unit": "100g",
      "calories": 116,
      "protein": 2.6,
      "fat": 0.3,
      "carbs": 25.9,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "糙米饭",
      "aliases": [
        "糙米"
      ],
      "unit": "100g",
      "calories": 111,
      "protein": 2.6,
      "fat": 0.9,
      "carbs": 23.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "小米粥",
      "aliases": [
        "小米"
      ],
      "unit": "100g",
      "calories": 46,
      "protein": 1.4,
      "fat": 0.7,
      "carbs": 8.7,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "燕麦片(熟)",
      "aliases": [
        "燕麦粥"
      ],
      "unit": "100g",
      "calories": 68,
      "protein": 2.4,
      "fat": 1.4,
      "carbs": 12.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "面条(熟)",
      "aliases": [
        "白面条"
      ],
      "unit": "100g",
      "calories": 138,
      "protein": 4.5,
      "fat": 1.8,
      "carbs": 25.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "全麦面包",
      "aliases": [
        "全麦吐司"
      ],
      "unit": "100g",
      "calories": 247,
      "protein": 13.0,
      "fat": 4.2,
      "carbs": 41.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "馒头",
      "aliases": [
        "白馒头"
      ],
      "unit": "100g",
      "calories": 223,
      "protein": 7.0,
      "fat": 1.1,
      "carbs": 47.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "花卷",
      "aliases": [],
      "unit": "100g",
      "calories": 248,
      "protein": 7.4,
      "fat": 3.0,
      "carbs": 47.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "包子(猪肉)",
      "aliases": [
        "肉包"
      ],
      "unit": "100g",
      "calories": 227,
      "protein": 9.0,
      "fat": 7.0,
      "carbs": 31.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "饺子(熟)",
      "aliases": [
        "水饺"
      ],
      "unit": "100g",
      "calories": 220,
      "protein": 8.5,
      "fat": 7.5,
      "carbs": 30.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "炒饭",
      "aliases": [],
      "unit": "100g",
      "calories": 188,
      "protein": 4.5,
      "fat": 5.6,
      "carbs": 29.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "炒面",
      "aliases": [],
      "unit": "100g",
      "calories": 194,
      "protein": 6.0,
      "fat": 6.0,
      "carbs": 29.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "红薯(蒸)",
      "aliases": [
        "地瓜"
      ],
      "unit": "100g",
      "calories": 86,
      "protein": 1.6,
      "fat": 0.1,
      "carbs": 20.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "土豆(煮)",
      "aliases": [
        "马铃薯"
      ],
      "unit": "100g",
      "calories": 87,
      "protein": 1.9,
      "fat": 0.1,
      "carbs": 20.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "玉米(熟)",
      "aliases": [],
      "unit": "100g",
      "calories": 112,
      "protein": 3.4,
      "fat": 1.5,
      "carbs": 23.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "南瓜(蒸)",
      "aliases": [],
      "unit": "100g",
      "calories": 35,
      "protein": 1.0,
      "fat": 0.1,
      "carbs": 7.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "鸡胸肉",
      "aliases": [
        "鸡胸"
      ],
      "unit": "100g",
      "calories": 165,
      "protein": 31.0,
      "fat": 3.6,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "鸡腿肉(去皮)",
      "aliases": [],
      "unit": "100g",
      "calories": 177,
      "protein": 24.0,
      "fat": 8.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "鸡翅",
      "aliases": [],
      "unit": "100g",
      "calories": 203,
      "protein": 17.0,
      "fat": 15.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "鸡蛋",
      "aliases": [
        "全蛋",
        "水煮蛋"
      ],
      "unit": "100g",
      "calories": 143,
      "protein": 12.6,
      "fat": 9.5,
      "carbs": 1.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "蛋清",
      "aliases": [],
      "unit": "100g",
      "calories": 52,
      "protein": 11.0,
      "fat": 0.2,
      "carbs": 0.7,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "牛肉(瘦)",
      "aliases": [],
      "unit": "100g",
      "calories": 170,
      "protein": 26.0,
      "fat": 7.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "牛腩",
      "aliases": [],
      "unit": "100g",
      "calories": 250,
      "protein": 17.0,
      "fat": 20.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "猪里脊",
      "aliases": [],
      "unit": "100g",
      "calories": 143,
      "protein": 21.0,
      "fat": 6.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "五花肉",
      "aliases": [],
      "unit": "100g",
      "calories": 518,
      "protein": 9.3,
      "fat": 53.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "羊肉(瘦)",
      "aliases": [],
      "unit": "100g",
      "calories": 203,
      "protein": 20.0,
      "fat": 13.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "火腿",
      "aliases": [],
      "unit": "100g",
      "calories": 145,
      "protein": 16.0,
      "fat": 7.0,
      "carbs": 2.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "香肠",
      "aliases": [],
      "unit": "100g",
      "calories": 301,
      "protein": 13.0,
      "fat": 26.0,
      "carbs": 3.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "培根",
      "aliases": [],
      "unit": "100g",
      "calories": 541,
      "protein": 37.0,
      "fat": 42.0,
      "carbs": 1.4,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "三文鱼",
      "aliases": [],
      "unit": "100g",
      "calories": 208,
      "protein": 20.0,
      "fat": 13.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "鳕鱼",
      "aliases": [],
      "unit": "100g",
      "calories": 82,
      "protein": 18.0,
      "fat": 0.7,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "金枪鱼",
      "aliases": [],
      "unit": "100g",
      "calories": 132,
      "protein": 28.0,
      "fat": 1.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "虾仁",
      "aliases": [],
      "unit": "100g",
      "calories": 99,
      "protein": 24.0,
      "fat": 0.3,
      "carbs": 0.2,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "螃蟹",
      "aliases": [],
      "unit": "100g",
      "calories": 97,
      "protein": 19.0,
      "fat": 1.5,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "带鱼",
      "aliases": [],
      "unit": "100g",
      "calories": 194,
      "protein": 17.7,
      "fat": 14.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "鲫鱼",
      "aliases": [],
      "unit": "100g",
      "calories": 108,
      "protein": 17.1,
      "fat": 4.2,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "鲈鱼",
      "aliases": [],
      "unit": "100g",
      "calories": 97,
      "protein": 18.6,
      "fat": 2.4,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "蛤蜊",
      "aliases": [],
      "unit": "100g",
      "calories": 74,
      "protein": 12.8,
      "fat": 1.0,
      "carbs": 2.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "豆腐(北豆腐)",
      "aliases": [
        "老豆腐"
      ],
      "unit": "100g",
      "calories": 81,
      "protein": 8.1,
      "fat": 4.8,
      "carbs": 1.9,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "豆腐(南豆腐)",
      "aliases": [
        "嫩豆腐"
      ],
      "unit": "100g",
      "calories": 57,
      "protein": 5.4,
      "fat": 3.0,
      "carbs": 2.7,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "豆干",
      "aliases": [],
      "unit": "100g",
      "calories": 140,
      "protein": 16.0,
      "fat": 7.0,
      "carbs": 3.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "豆浆(无糖)",
      "aliases": [],
      "unit": "100g",
      "calories": 33,
      "protein": 3.0,
      "fat": 1.8,
      "carbs": 1.5,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "毛豆",
      "aliases": [],
      "unit": "100g",
      "calories": 131,
      "protein": 13.0,
      "fat": 5.0,
      "carbs": 11.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "黄豆(熟)",
      "aliases": [],
      "unit": "100g",
      "calories": 172,
      "protein": 16.6,
      "fat": 9.0,
      "carbs": 9.9,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "牛奶",
      "aliases": [
        "纯牛奶"
      ],
      "unit": "100g",
      "calories": 61,
      "protein": 3.2,
      "fat": 3.3,
      "carbs": 4.8,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "低脂牛奶",
      "aliases": [],
      "unit": "100g",
      "calories": 42,
      "protein": 3.4,
      "fat": 1.0,
      "carbs": 5.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "酸奶(原味)",
      "aliases": [],
      "unit": "100g",
      "calories": 72,
      "protein": 3.0,
      "fat": 3.0,
      "carbs": 9.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "希腊酸奶(原味)",
      "aliases": [],
      "unit": "100g",
      "calories": 97,
      "protein": 9.0,
      "fat": 5.0,
      "carbs": 3.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "奶酪",
      "aliases": [],
      "unit": "100g",
      "calories": 402,
      "protein": 25.0,
      "fat": 33.0,
      "carbs": 1.3,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "西兰花",
      "aliases": [],
      "unit": "100g",
      "calories": 34,
      "protein": 2.8,
      "fat": 0.4,
      "carbs": 6.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "菠菜",
      "aliases": [],
      "unit": "100g",
      "calories": 23,
      "protein": 2.9,
      "fat": 0.4,
      "carbs": 3.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "生菜",
      "aliases": [],
      "unit": "100g",
      "calories": 15,
      "protein": 1.4,
      "fat": 0.2,
      "carbs": 2.9,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "油麦菜",
      "aliases": [],
      "unit": "100g",
      "calories": 17,
      "protein": 1.5,
      "fat": 0.4,
      "carbs": 2.5,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "白菜",
      "aliases": [],
      "unit": "100g",
      "calories": 13,
      "protein": 1.5,
      "fat": 0.2,
      "carbs": 2.2,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "卷心菜",
      "aliases": [],
      "unit": "100g",
      "calories": 25,
      "protein": 1.3,
      "fat": 0.1,
      "carbs": 5.8,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "青椒",
      "aliases": [],
      "unit": "100g",
      "calories": 22,
      "protein": 1.0,
      "fat": 0.2,
      "carbs": 5.2,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "番茄",
      "aliases": [
        "西红柿"
      ],
      "unit": "100g",
      "calories": 18,
      "protein": 0.9,
      "fat": 0.2,
      "carbs": 3.9,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "黄瓜",
      "aliases": [],
      "unit": "100g",
      "calories": 15,
      "protein": 0.7,
      "fat": 0.1,
      "carbs": 3.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "胡萝卜",
      "aliases": [],
      "unit": "100g",
      "calories": 41,
      "protein": 0.9,
      "fat": 0.2,
      "carbs": 9.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "茄子",
      "aliases": [],
      "unit": "100g",
      "calories": 25,
      "protein": 1.0,
      "fat": 0.2,
      "carbs": 6.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "洋葱",
      "aliases": [],
      "unit": "100g",
      "calories": 40,
      "protein": 1.1,
      "fat": 0.1,
      "carbs": 9.3,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "蘑菇",
      "aliases": [],
      "unit": "100g",
      "calories": 22,
      "protein": 3.1,
      "fat": 0.3,
      "carbs": 3.3,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "金针菇",
      "aliases": [],
      "unit": "100g",
      "calories": 29,
      "protein": 2.4,
      "fat": 0.3,
      "carbs": 6.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "西葫芦",
      "aliases": [],
      "unit": "100g",
      "calories": 17,
      "protein": 1.2,
      "fat": 0.3,
      "carbs": 3.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "芹菜",
      "aliases": [],
      "unit": "100g",
      "calories": 16,
      "protein": 0.7,
      "fat": 0.2,
      "carbs": 3.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "苦瓜",
      "aliases": [],
      "unit": "100g",
      "calories": 17,
      "protein": 1.0,
      "fat": 0.2,
      "carbs": 3.7,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "四季豆",
      "aliases": [],
      "unit": "100g",
      "calories": 31,
      "protein": 1.8,
      "fat": 0.1,
      "carbs": 7.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "豌豆(熟)",
      "aliases": [],
      "unit": "100g",
      "calories": 84,
      "protein": 5.4,
      "fat": 0.4,
      "carbs": 15.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "莲藕",
      "aliases": [],
      "unit": "100g",
      "calories": 74,
      "protein": 2.6,
      "fat": 0.1,
      "carbs": 17.2,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "苹果",
      "aliases": [],
      "unit": "100g",
      "calories": 52,
      "protein": 0.3,
      "fat": 0.2,
      "carbs": 13.8,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "香蕉",
      "aliases": [],
      "unit": "100g",
      "calories": 89,
      "protein": 1.1,
      "fat": 0.3,
      "carbs": 22.8,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "橙子",
      "aliases": [],
      "unit": "100g",
      "calories": 47,
      "protein": 0.9,
      "fat": 0.1,
      "carbs": 11.8,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "葡萄",
      "aliases": [],
      "unit": "100g",
      "calories": 69,
      "protein": 0.7,
      "fat": 0.2,
      "carbs": 18.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "草莓",
      "aliases": [],
      "unit": "100g",
      "calories": 32,
      "protein": 0.7,
      "fat": 0.3,
      "carbs": 7.7,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "蓝莓",
      "aliases": [],
      "unit": "100g",
      "calories": 57,
      "protein": 0.7,
      "fat": 0.3,
      "carbs": 14.5,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "梨",
      "aliases": [],
      "unit": "100g",
      "calories": 57,
      "protein": 0.4,
      "fat": 0.1,
      "carbs": 15.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "桃子",
      "aliases": [],
      "unit": "100g",
      "calories": 39,
      "protein": 0.9,
      "fat": 0.3,
      "carbs": 9.5,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "猕猴桃",
      "aliases": [],
      "unit": "100g",
      "calories": 61,
      "protein": 1.1,
      "fat": 0.5,
      "carbs": 14.7,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "西瓜",
      "aliases": [],
      "unit": "100g",
      "calories": 30,
      "protein": 0.6,
      "fat": 0.2,
      "carbs": 7.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "哈密瓜",
      "aliases": [],
      "unit": "100g",
      "calories": 34,
      "protein": 0.8,
      "fat": 0.2,
      "carbs": 8.2,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "菠萝",
      "aliases": [],
      "unit": "100g",
      "calories": 50,
      "protein": 0.5,
      "fat": 0.1,
      "carbs": 13.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "芒果",
      "aliases": [],
      "unit": "100g",
      "calories": 60,
      "protein": 0.8,
      "fat": 0.4,
      "carbs": 15.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "牛油果",
      "aliases": [],
      "unit": "100g",
      "calories": 160,
      "protein": 2.0,
      "fat": 14.7,
      "carbs": 8.5,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "椰子肉",
      "aliases": [],
      "unit": "100g",
      "calories": 354,
      "protein": 3.3,
      "fat": 33.5,
      "carbs": 15.2,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "花生",
      "aliases": [],
      "unit": "100g",
      "calories": 567,
      "protein": 25.8,
      "fat": 49.2,
      "carbs": 16.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "核桃",
      "aliases": [],
      "unit": "100g",
      "calories": 654,
      "protein": 15.2,
      "fat": 65.2,
      "carbs": 13.7,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "杏仁",
      "aliases": [],
      "unit": "100g",
      "calories": 579,
      "protein": 21.2,
      "fat": 49.9,
      "carbs": 21.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "腰果",
      "aliases": [],
      "unit": "100g",
      "calories": 553,
      "protein": 18.2,
      "fat": 43.8,
      "carbs": 30.2,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "开心果",
      "aliases": [],
      "unit": "100g",
      "calories": 562,
      "protein": 20.2,
      "fat": 45.3,
      "carbs": 27.2,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "南瓜子",
      "aliases": [],
      "unit": "100g",
      "calories": 559,
      "protein": 30.2,
      "fat": 49.0,
      "carbs": 10.7,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "葵花籽",
      "aliases": [],
      "unit": "100g",
      "calories": 584,
      "protein": 20.8,
      "fat": 51.5,
      "carbs": 20.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "芝麻",
      "aliases": [],
      "unit": "100g",
      "calories": 573,
      "protein": 17.7,
      "fat": 49.7,
      "carbs": 23.5,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "橄榄油",
      "aliases": [],
      "unit": "100ml",
      "calories": 884,
      "protein": 0.0,
      "fat": 100.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "菜籽油",
      "aliases": [],
      "unit": "100ml",
      "calories": 884,
      "protein": 0.0,
      "fat": 100.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "黄油",
      "aliases": [],
      "unit": "100g",
      "calories": 717,
      "protein": 0.9,
      "fat": 81.1,
      "carbs": 0.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "沙拉酱",
      "aliases": [],
      "unit": "100g",
      "calories": 680,
      "protein": 1.0,
      "fat": 75.0,
      "carbs": 3.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "番茄酱",
      "aliases": [],
      "unit": "100g",
      "calories": 112,
      "protein": 1.3,
      "fat": 0.2,
      "carbs": 25.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "花生酱",
      "aliases": [],
      "unit": "100g",
      "calories": 588,
      "protein": 25.0,
      "fat": 50.0,
      "carbs": 20.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "蜂蜜",
      "aliases": [],
      "unit": "100g",
      "calories": 304,
      "protein": 0.3,
      "fat": 0.0,
      "carbs": 82.4,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "白糖",
      "aliases": [],
      "unit": "100g",
      "calories": 387,
      "protein": 0.0,
      "fat": 0.0,
      "carbs": 100.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "可乐",
      "aliases": [],
      "unit": "100ml",
      "calories": 42,
      "protein": 0.0,
      "fat": 0.0,
      "carbs": 10.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "无糖可乐",
      "aliases": [],
      "unit": "100ml",
      "calories": 1,
      "protein": 0.0,
      "fat": 0.0,
      "carbs": 0.1,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "橙汁",
      "aliases": [],
      "unit": "100ml",
      "calories": 45,
      "protein": 0.7,
      "fat": 0.2,
      "carbs": 10.4,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "苹果汁",
      "aliases": [],
      "unit": "100ml",
      "calories": 46,
      "protein": 0.1,
      "fat": 0.1,
      "carbs": 11.3,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "奶茶(全糖)",
      "aliases": [],
      "unit": "100ml",
      "calories": 88,
      "protein": 1.1,
      "fat": 2.2,
      "carbs": 16.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "美式咖啡",
      "aliases": [],
      "unit": "100ml",
      "calories": 2,
      "protein": 0.3,
      "fat": 0.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "拿铁",
      "aliases": [],
      "unit": "100ml",
      "calories": 42,
      "protein": 2.5,
      "fat": 2.0,
      "carbs": 3.9,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "啤酒",
      "aliases": [],
      "unit": "100ml",
      "calories": 43,
      "protein": 0.5,
      "fat": 0.0,
      "carbs": 3.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "红酒",
      "aliases": [],
      "unit": "100ml",
      "calories": 85,
      "protein": 0.1,
      "fat": 0.0,
      "carbs": 2.6,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "汉堡",
      "aliases": [],
      "unit": "100g",
      "calories": 295,
      "protein": 17.0,
      "fat": 14.0,
      "carbs": 30.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "炸鸡",
      "aliases": [],
      "unit": "100g",
      "calories": 260,
      "protein": 20.0,
      "fat": 15.0,
      "carbs": 10.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "薯条",
      "aliases": [],
      "unit": "100g",
      "calories": 312,
      "protein": 3.4,
      "fat": 15.0,
      "carbs": 41.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "披萨",
      "aliases": [],
      "unit": "100g",
      "calories": 266,
      "protein": 11.0,
      "fat": 10.0,
      "carbs": 33.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "意面(熟)",
      "aliases": [
        "通心粉"
      ],
      "unit": "100g",
      "calories": 157,
      "protein": 5.8,
      "fat": 0.9,
      "carbs": 30.9,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "牛肉面",
      "aliases": [],
      "unit": "100g",
      "calories": 120,
      "protein": 6.0,
      "fat": 4.0,
      "carbs": 15.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "兰州拉面",
      "aliases": [],
      "unit": "100g",
      "calories": 109,
      "protein": 5.0,
      "fat": 2.0,
      "carbs": 18.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "麻辣烫(平均)",
      "aliases": [],
      "unit": "100g",
      "calories": 95,
      "protein": 6.0,
      "fat": 4.0,
      "carbs": 8.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "火锅(平均)",
      "aliases": [],
      "unit": "100g",
      "calories": 140,
      "protein": 8.0,
      "fat": 9.0,
      "carbs": 6.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "蛋炒饭",
      "aliases": [],
      "unit": "100g",
      "calories": 188,
      "protein": 6.0,
      "fat": 6.0,
      "carbs": 27.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "扬州炒饭",
      "aliases": [],
      "unit": "100g",
      "calories": 190,
      "protein": 6.5,
      "fat": 6.5,
      "carbs": 26.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "宫保鸡丁",
      "aliases": [],
      "unit": "100g",
      "calories": 178,
      "protein": 14.0,
      "fat": 10.0,
      "carbs": 8.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "鱼香肉丝",
      "aliases": [],
      "unit": "100g",
      "calories": 164,
      "protein": 10.0,
      "fat": 10.0,
      "carbs": 8.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "红烧肉",
      "aliases": [],
      "unit": "100g",
      "calories": 395,
      "protein": 13.0,
      "fat": 37.0,
      "carbs": 2.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "清蒸鱼",
      "aliases": [],
      "unit": "100g",
      "calories": 125,
      "protein": 18.0,
      "fat": 5.0,
      "carbs": 2.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "番茄炒蛋",
      "aliases": [],
      "unit": "100g",
      "calories": 120,
      "protein": 7.0,
      "fat": 8.0,
      "carbs": 5.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "酸辣土豆丝",
      "aliases": [],
      "unit": "100g",
      "calories": 98,
      "protein": 2.0,
      "fat": 4.0,
      "carbs": 14.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "麻婆豆腐",
      "aliases": [],
      "unit": "100g",
      "calories": 135,
      "protein": 8.0,
      "fat": 9.0,
      "carbs": 6.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "地三鲜",
      "aliases": [],
      "unit": "100g",
      "calories": 150,
      "protein": 3.0,
      "fat": 10.0,
      "carbs": 13.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "水煮牛肉",
      "aliases": [],
      "unit": "100g",
      "calories": 210,
      "protein": 15.0,
      "fat": 15.0,
      "carbs": 4.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "回锅肉",
      "aliases": [],
      "unit": "100g",
      "calories": 280,
      "protein": 14.0,
      "fat": 23.0,
      "carbs": 4.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "白切鸡",
      "aliases": [],
      "unit": "100g",
      "calories": 190,
      "protein": 25.0,
      "fat": 9.0,
      "carbs": 0.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "叉烧",
      "aliases": [],
      "unit": "100g",
      "calories": 250,
      "protein": 18.0,
      "fat": 17.0,
      "carbs": 6.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "烧鸭",
      "aliases": [],
      "unit": "100g",
      "calories": 337,
      "protein": 16.0,
      "fat": 28.0,
      "carbs": 4.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "烧鹅",
      "aliases": [],
      "unit": "100g",
      "calories": 321,
      "protein": 17.0,
      "fat": 27.0,
      "carbs": 2.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "云吞面",
      "aliases": [],
      "unit": "100g",
      "calories": 135,
      "protein": 6.0,
      "fat": 4.0,
      "carbs": 18.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "肠粉",
      "aliases": [],
      "unit": "100g",
      "calories": 140,
      "protein": 4.0,
      "fat": 3.0,
      "carbs": 24.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "煎饼果子",
      "aliases": [],
      "unit": "100g",
      "calories": 215,
      "protein": 7.0,
      "fat": 10.0,
      "carbs": 24.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "肉夹馍",
      "aliases": [],
      "unit": "100g",
      "calories": 295,
      "protein": 12.0,
      "fat": 14.0,
      "carbs": 31.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "凉皮",
      "aliases": [],
      "unit": "100g",
      "calories": 117,
      "protein": 2.3,
      "fat": 1.2,
      "carbs": 24.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "米线",
      "aliases": [],
      "unit": "100g",
      "calories": 109,
      "protein": 2.0,
      "fat": 0.4,
      "carbs": 24.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "螺蛳粉",
      "aliases": [],
      "unit": "100g",
      "calories": 124,
      "protein": 4.0,
      "fat": 3.0,
      "carbs": 20.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "手抓饼",
      "aliases": [],
      "unit": "100g",
      "calories": 306,
      "protein": 6.0,
      "fat": 17.0,
      "carbs": 31.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "锅贴",
      "aliases": [],
      "unit": "100g",
      "calories": 250,
      "protein": 9.0,
      "fat": 11.0,
      "carbs": 29.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "春卷",
      "aliases": [],
      "unit": "100g",
      "calories": 280,
      "protein": 6.0,
      "fat": 14.0,
      "carbs": 32.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "炸酱面",
      "aliases": [],
      "unit": "100g",
      "calories": 160,
      "protein": 6.0,
      "fat": 6.0,
      "carbs": 20.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "炒河粉",
      "aliases": [],
      "unit": "100g",
      "calories": 170,
      "protein": 5.0,
      "fat": 7.0,
      "carbs": 21.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "寿司(综合)",
      "aliases": [],
      "unit": "100g",
      "calories": 146,
      "protein": 5.9,
      "fat": 2.7,
      "carbs": 24.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "关东煮(平均)",
      "aliases": [],
      "unit": "100g",
      "calories": 85,
      "protein": 6.0,
      "fat": 4.0,
      "carbs": 6.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "沙拉(鸡胸)",
      "aliases": [],
      "unit": "100g",
      "calories": 110,
      "protein": 9.0,
      "fat": 5.0,
      "carbs": 7.0,
      "source": "cn.seed.v1",
      "country": "CN"
    },
    {
      "name": "赛百味鸡腿排三明治",
      "aliases": [
        "Subway chicken sandwich"
      ],
      "unit": "serving",
      "calories": 380,
      "protein": 28,
      "fat": 12,
      "carbs": 48,
      "source": "seed.local",
      "country": "CN"
    },
    {
      "name": "赛百味原切鸡腿排三明治",
      "aliases": [],
      "unit": "serving",
      "calories": 380,
      "protein": 28,
      "fat": 12,
      "carbs": 48,
      "source": "seed.local",
      "country": "CN"
    },
    {
      "name": "赛百味早餐三明治",
      "aliases": [],
      "unit": "serving",
      "calories": 500,
      "protein": 29,
      "fat": 23,
      "carbs": 45,
      "source": "seed.local",
      "country": "CN"
    },
    {
      "name": "赛百味照烧鸡三明治",
      "aliases": [],
      "unit": "serving",
      "calories": 322,
      "protein": 25,
      "fat": 6,
      "carbs": 47,
      "source": "seed.local",
      "country": "CN"
    },
    {
      "name": "赛百味火鸡胸三明治",
      "aliases": [],
      "unit": "serving",
      "calories": 280,
      "protein": 26,
      "fat": 4,
      "carbs": 46,
      "source": "seed.local",
      "country": "CN"
    },
    {
      "name": "赛百味香烤牛肉三明治",
      "aliases": [],
      "unit": "serving",
      "calories": 320,
      "protein": 25,
      "fat": 6,
      "carbs": 47,
      "source": "seed.local",
      "country": "CN"
    },
    {
      "name": "赛百味金枪鱼三明治",
      "aliases": [],
      "unit": "serving",
      "calories": 407,
      "protein": 23,
      "fat": 18,
      "carbs": 45,
      "source": "seed.local",
      "country": "CN"
    },
    {
      "name": "赛百味牛肉丸三明治",
      "aliases": [],
      "unit": "serving",
      "calories": 460,
      "protein": 24,
      "fat": 19,
      "carbs": 51,
      "source": "seed.local",
      "country": "CN"
    }
  ]
}
```

### package.json

```json
{
  "name": "calorie-visualizer",
  "version": "1.0.0",
  "description": "Local calorie logging and image-based visual reporting for OpenClaw (auto-refresh report image after each successful log).",
  "main": "scripts/calorie_visualizer.py",
  "scripts": {
    "add": "python3 scripts/calorie_visualizer.py add",
    "summary": "python3 scripts/calorie_visualizer.py summary",
    "report": "python3 scripts/calorie_visualizer.py report"
  },
  "keywords": [
    "calorie",
    "nutrition",
    "fitness",
    "diet",
    "tracking",
    "visualization",
    "openclaw"
  ],
  "author": "VintLin",
  "license": "MIT",
  "homepage": "https://github.com/VintLin/calorie-visualizer",
  "repository": {
    "type": "git",
    "url": "https://github.com/VintLin/calorie-visualizer"
  },
  "openclaw": {
    "emoji": "📊",
    "os": ["darwin", "linux"],
    "requires": {
      "bins": ["python3"]
    }
  },
  "dependencies": {}
}
```

### requirements.txt

```text
html2image>=2.0.4
Pillow>=10.0.0
```

### scripts/calorie_visualizer.py

```python
#!/usr/bin/env python3
"""
Calorie Visualizer CLI v1.1
Enhanced with User Profile logic and advanced reporting.
"""

import argparse
import sqlite3
import os
import sys
import re
import subprocess
import json
from urllib import parse, request
from datetime import datetime

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'calorie_data.db')
WORKSPACE_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', '..'))
USER_MD_PATH = os.getenv('CALORIE_VIS_USER_MD', os.path.join(WORKSPACE_DIR, 'USER.md'))
VISUAL_RENDERER_PATH = os.path.join(BASE_DIR, 'scripts', 'visual_renderer.py')
DAILY_REPORT_PATH = os.path.join(BASE_DIR, 'daily_report.png')
FOOD_DB_PATH = os.path.join(BASE_DIR, 'data', 'food_database.json')
USDA_API_KEY = os.getenv('USDA_API_KEY', '').strip()

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    # Entries
    c.execute('''CREATE TABLE IF NOT EXISTS entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        food_name TEXT,
        calories INTEGER,
        protein INTEGER,
        photo_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    # User Profile & Config
    c.execute('''CREATE TABLE IF NOT EXISTS config (
        key TEXT PRIMARY KEY,
        value TEXT
    )''')
    # Weight log
    c.execute('''CREATE TABLE IF NOT EXISTS weight_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        weight_kg REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    conn.commit()
    conn.close()

def get_config(key, default=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT value FROM config WHERE key = ?", (key,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else default

def set_config(key, value):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO config (key, value) VALUES (?, ?)", (key, str(value)))
    conn.commit()
    conn.close()

def parse_user_md():
    """Extract physical info from USER.md"""
    if not os.path.exists(USER_MD_PATH):
        return None
    
    try:
        with open(USER_MD_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
        
        info = {}
        # Simple regex extractors
        height = re.search(r"(?:身高|Height)[:：]\s*(\d+)", content)
        weight = re.search(r"(?:体重|Weight)[:：]\s*(\d+(?:\.\d+)?)", content)
        age = re.search(r"(?:年龄|Age)[:：]\s*(\d+)", content)
        gender = re.search(r"(?:性别|Gender)[:：]\s*(男|女|Male|Female)", content)
        
        if height: info['height'] = float(height.group(1))
        if weight: info['weight'] = float(weight.group(1))
        if age: info['age'] = int(age.group(1))
        if gender: info['gender'] = 'male' if gender.group(1) in ['男', 'Male'] else 'female'
        
        return info if len(info) >= 4 else None
    except Exception:
        return None

def calculate_tdee(profile):
    """Mifflin-St Jeor Formula"""
    if not profile or not all(k in profile for k in ['height', 'weight', 'age', 'gender']):
        return None
    
    if profile['gender'] == 'male':
        bmr = 10 * profile['weight'] + 6.25 * profile['height'] - 5 * profile['age'] + 5
    else:
        bmr = 10 * profile['weight'] + 6.25 * profile['height'] - 5 * profile['age'] - 161
    
    # Default to Sedentary (1.2) if activity level not found
    return bmr * 1.2

def get_daily_target():
    # 1. Check if manually set
    manual_goal = get_config('daily_goal')
    if manual_goal: return int(manual_goal)
    
    # 2. Try USER.md
    profile = parse_user_md()
    if profile:
        return calculate_tdee(profile)
    
    # 3. Check if user refused
    if get_config('user_refused_profile') == 'True':
        return None
    
    return "ASK_USER"

def normalize_food_db(raw):
    """Support both legacy dict format and new structured format."""
    if isinstance(raw, dict) and isinstance(raw.get('foods'), list):
        return raw

    # legacy: {name: {calories, protein, fat, carbs}}
    foods = []
    if isinstance(raw, dict):
        for name, v in raw.items():
            if not isinstance(v, dict):
                continue
            foods.append({
                'name': name,
                'aliases': [],
                'unit': 'serving',
                'calories': v.get('calories', 0),
                'protein': v.get('protein', 0),
                'fat': v.get('fat', 0),
                'carbs': v.get('carbs', 0),
                'source': v.get('source', 'legacy.local'),
                'country': v.get('country', 'unknown')
            })
    return {'schema_version': '1.0', 'foods': foods}


def load_food_database():
    if not os.path.exists(FOOD_DB_PATH):
        return {'schema_version': '1.0', 'foods': []}
    try:
        with open(FOOD_DB_PATH, 'r', encoding='utf-8') as f:
            return normalize_food_db(json.load(f))
    except Exception:
        return {'schema_version': '1.0', 'foods': []}


def save_food_database(db):
    os.makedirs(os.path.dirname(FOOD_DB_PATH), exist_ok=True)
    with open(FOOD_DB_PATH, 'w', encoding='utf-8') as f:
        json.dump(db, f, ensure_ascii=False, indent=2)


def _norm(s):
    return re.sub(r'\s+', '', (s or '').strip().lower())


def find_food_nutrition(food_name):
    db = load_food_database()
    foods = db.get('foods', [])
    if not foods:
        return None, None

    q = _norm(food_name)
    # exact over name/aliases
    for item in foods:
        names = [item.get('name', '')] + item.get('aliases', [])
        for n in names:
            if _norm(n) == q:
                return item.get('name', food_name), item

    # fuzzy contains
    for item in foods:
        names = [item.get('name', '')] + item.get('aliases', [])
        for n in names:
            nn = _norm(n)
            if nn and (nn in q or q in nn):
                return item.get('name', food_name), item

    return None, None


def fetch_food_online(food_name):
    """Online fallback via USDA search API. Requires USDA_API_KEY."""
    if not USDA_API_KEY:
        return None

    try:
        q = parse.quote(food_name)
        url = f"https://api.nal.usda.gov/fdc/v1/foods/search?query={q}&pageSize=1&api_key={USDA_API_KEY}"
        with request.urlopen(url, timeout=12) as resp:
            data = json.loads(resp.read().decode('utf-8', errors='ignore'))

        foods = data.get('foods') or []
        if not foods:
            return None

        top = foods[0]
        nutrient_map = {}
        for n in top.get('foodNutrients', []):
            name = n.get('nutrientName', '')
            val = n.get('value', 0)
            nutrient_map[name] = val

        item = {
            'name': top.get('description', food_name),
            'aliases': [food_name],
            'unit': '100g',
            'calories': float(nutrient_map.get('Energy', 0) or 0),
            'protein': float(nutrient_map.get('Protein', 0) or 0),
            'fat': float(nutrient_map.get('Total lipid (fat)', 0) or 0),
            'carbs': float(nutrient_map.get('Carbohydrate, by difference', 0) or 0),
            'source': 'usda.api',
            'country': 'US'
        }
        return item
    except Exception:
        return None


def upsert_food_database_item(item):
    db = load_food_database()
    foods = db.setdefault('foods', [])
    target = _norm(item.get('name', ''))
    replaced = False
    for i, old in enumerate(foods):
        if _norm(old.get('name', '')) == target:
            foods[i] = item
            replaced = True
            break
    if not replaced:
        foods.append(item)
    db['schema_version'] = '1.1'
    save_food_database(db)


def add_entry(food_name, calories, protein, photo_path=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    date = datetime.now().strftime('%Y-%m-%d')
    c.execute("INSERT INTO entries (date, food_name, calories, protein, photo_path) VALUES (?, ?, ?, ?, ?)",
              (date, food_name, calories, protein, photo_path))
    conn.commit()
    conn.close()
    
    # Show feedback
    target = get_daily_target()
    print(f"✓ Logged: {food_name} ({calories} kcal, {protein}g protein)")
    
    if target == "ASK_USER":
        print("\n[!] Missing profile data (height/weight/age/gender). Unable to compute a daily calorie target.")
        print("Please add details to USER.md, or share them directly. If you prefer not to provide profile data, set user_refused_profile=True.")
    elif isinstance(target, (int, float)):
        summary_today(target)

    # Auto-generate updated report image after logging
    render_report_image()

def add_from_food_database(food_name, multiplier=1.0, photo_path=None, allow_online=True):
    matched_name, item = find_food_nutrition(food_name)

    # online fallback
    if not item and allow_online:
        online_item = fetch_food_online(food_name)
        if online_item:
            upsert_food_database_item(online_item)
            item = online_item
            matched_name = online_item.get('name', food_name)
            print(f"[i] Local DB miss. Fetched online and cached: {matched_name}")

    if not item:
        print(f"[!] Food not found in local database: {food_name}")
        if not USDA_API_KEY:
            print("[i] Tip: set USDA_API_KEY to enable online fallback")
        return

    cal = int(round(float(item.get('calories', 0)) * multiplier))
    pro = int(round(float(item.get('protein', 0)) * multiplier))
    add_entry(matched_name, cal, pro, photo_path)
    src = item.get('source', 'food_database')
    print(f"[i] Source: {src} | Base item: {matched_name} | Multiplier: {multiplier}")


def summary_today(target=None):
    if target is None:
        target = get_daily_target()
        if target == "ASK_USER": target = None
    
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    date = datetime.now().strftime('%Y-%m-%d')
    c.execute("SELECT SUM(calories), SUM(protein) FROM entries WHERE date = ?", (date,))
    row = c.fetchone()
    conn.close()
    
    total_cal = row[0] if row[0] else 0
    total_pro = row[1] if row[1] else 0
    
    print(f"\n--- Daily Summary ({date}) ---")
    if target and isinstance(target, (int, float)):
        remaining = target - total_cal
        percent = (total_cal / target) * 100
        print(f"Calories: {total_cal:.0f} / {target:.0f} kcal ({percent:.1f}%)")
        print(f"Remaining: {remaining:.0f} kcal")
    else:
        print(f"Total intake today: {total_cal} kcal")
    
    print(f"Total protein today: {total_pro}g")

def render_report_image():
    if not os.path.exists(VISUAL_RENDERER_PATH):
        print("[!] visual_renderer.py not found, skipping report image generation")
        return None

    try:
        result = subprocess.run(
            [sys.executable, VISUAL_RENDERER_PATH],
            capture_output=True,
            text=True,
            check=False,
        )

        output = (result.stdout or "") + "\n" + (result.stderr or "")
        image_path = None

        for line in output.splitlines():
            if line.startswith("IMAGE_PATH:"):
                image_path = line.split("IMAGE_PATH:", 1)[1].strip()
                break

        if not image_path and os.path.exists(DAILY_REPORT_PATH):
            image_path = DAILY_REPORT_PATH

        if image_path and os.path.exists(image_path):
            print(f"REPORT_IMAGE:{image_path}")
            return image_path

        print("[!] Report image generation failed (output file not found)")
        return None
    except Exception as e:
        print(f"[!] Report image generation error: {e}")
        return None


def generate_report():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT COUNT(1) FROM entries")
    total_count = c.fetchone()[0]
    conn.close()

    if total_count <= 0:
        print("No data available to generate a report.")
        return

    image_path = render_report_image()
    if image_path:
        print("✓ Visual report generated")


def main():
    init_db()
    parser = argparse.ArgumentParser(description='Calorie Visualizer CLI')
    subparsers = parser.add_subparsers(dest='command')

    # Add
    add_p = subparsers.add_parser('add')
    add_p.add_argument('food')
    add_p.add_argument('cal', type=int)
    add_p.add_argument('pro', type=int)
    add_p.add_argument('--photo', help='Photo path')

    # Add from local food database
    add_food_p = subparsers.add_parser('add-food')
    add_food_p.add_argument('food')
    add_food_p.add_argument('--multiplier', type=float, default=1.0)
    add_food_p.add_argument('--photo', help='Photo path')
    add_food_p.add_argument('--offline', action='store_true', help='Use local database only (disable online fallback)')

    # Summary
    subparsers.add_parser('summary')
    
    # Report
    subparsers.add_parser('report')

    # Config
    conf_p = subparsers.add_parser('config')
    conf_p.add_argument('key')
    conf_p.add_argument('value')

    args = parser.parse_args()

    if args.command == 'add':
        add_entry(args.food, args.cal, args.pro, args.photo)
    elif args.command == 'add-food':
        add_from_food_database(args.food, args.multiplier, args.photo, allow_online=not args.offline)
    elif args.command == 'summary':
        summary_today()
    elif args.command == 'report':
        generate_report()
    elif args.command == 'config':
        set_config(args.key, args.value)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
```

### scripts/visual_renderer.py

```python
import os
import re
import sqlite3
from datetime import datetime, timedelta

try:
    from html2image import Html2Image
    from PIL import Image
except Exception:
    print("[!] Missing dependencies: install requirements.txt first (pip install -r requirements.txt)")
    raise

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "calorie_data.db")
WORKSPACE_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', '..'))
USER_MD_PATH = os.getenv('CALORIE_VIS_USER_MD', os.path.join(WORKSPACE_DIR, 'USER.md'))


def parse_user_md():
    if not os.path.exists(USER_MD_PATH):
        return None
    with open(USER_MD_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    info = {}
    h = re.search(r"身高[:：]\s*(\d+)", content)
    w = re.search(r"体重[:：]\s*(\d+(?:\.\d+)?)", content)
    a = re.search(r"年龄[:：]\s*(\d+)", content)
    g = re.search(r"性别[:：]\s*(男|女)", content)
    if h:
        info["height"] = float(h.group(1))
    if w:
        info["weight"] = float(w.group(1))
    if a:
        info["age"] = int(a.group(1))
    if g:
        info["gender"] = "male" if "男" in g.group(1) else "female"
    return info if len(info) >= 4 else None


def _calc_goal(c):
    c.execute("SELECT value FROM config WHERE key = 'daily_goal'")
    row = c.fetchone()
    if row and row[0]:
        return int(row[0])

    profile = parse_user_md()
    if profile:
        if profile["gender"] == "male":
            bmr = 10 * profile["weight"] + 6.25 * profile["height"] - 5 * profile["age"] + 5
        else:
            bmr = 10 * profile["weight"] + 6.25 * profile["height"] - 5 * profile["age"] - 161
        return int(bmr * 1.2)

    return 2000


def ensure_tables(c):
    c.execute('''CREATE TABLE IF NOT EXISTS entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        food_name TEXT,
        calories INTEGER,
        protein INTEGER,
        photo_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS config (
        key TEXT PRIMARY KEY,
        value TEXT
    )''')


def get_data_extended():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    ensure_tables(c)

    now = datetime.now()
    today = now.strftime("%Y-%m-%d")

    c.execute("SELECT SUM(calories), SUM(protein) FROM entries WHERE date = ?", (today,))
    row = c.fetchone()
    consumed = row[0] or 0
    protein = row[1] or 0

    c.execute("SELECT food_name, calories FROM entries WHERE date = ? ORDER BY created_at DESC", (today,))
    items = c.fetchall()

    goal = _calc_goal(c)

    c.execute("SELECT date, SUM(calories) FROM entries GROUP BY date ORDER BY date DESC LIMIT 35")
    rows = c.fetchall()
    conn.close()

    day_map = {d: (v or 0) for d, v in rows}

    # Week: current week starts from Sunday
    sunday_offset = (now.weekday() + 1) % 7
    week_start = now - timedelta(days=sunday_offset)
    week_dates = [(week_start + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)]
    week_labels = [datetime.strptime(d, "%Y-%m-%d").strftime("%m/%d") for d in week_dates]
    week_values = [day_map.get(d, 0) for d in week_dates]

    # Month: from day 1 to today
    month_start = now.replace(day=1)
    month_days = (now - month_start).days + 1
    month_dates = [(month_start + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(month_days)]
    month_values = [day_map.get(d, 0) for d in month_dates]

    return consumed, protein, goal, items, week_dates, week_labels, week_values, month_values, today


def generate_image():
    consumed, protein, goal, items, week_dates, week_labels, week_values, month_values, today = get_data_extended()

    progress_percent = min(100, (consumed / goal) * 100) if goal > 0 else 0
    max_week = max(max(week_values), goal, 1)
    max_month = max(max(month_values) if month_values else 0, goal, 1)

    target_carb = (goal * 0.4) / 4
    target_pro = (goal * 0.3) / 4
    target_fat = (goal * 0.3) / 9
    cur_carb = consumed * 0.45 / 4
    cur_fat = consumed * 0.25 / 9

    # Week bars
    week_bar_html = ""
    for d, lbl, v in zip(week_dates, week_labels, week_values):
        is_future = d > today
        color = "#cbd5e1" if is_future else "#48bb78"
        h_pct = 0 if is_future else (v / max_week * 100)
        text = "-" if is_future else str(int(v))
        week_bar_html += (
            f'<div class="bar-item">'
            f'<div style="font-size:10px;color:#64748b;font-weight:700">{text}</div>'
            f'<div class="bar-track"><div class="bar-fill" style="height:{h_pct:.1f}%;background:{color};"></div></div>'
            f'<div class="bar-label">{lbl}</div>'
            f"</div>"
        )

    # Month line (with padding to avoid point clipping)
    svg_w, svg_h = 620, 140
    marker_r = 3.5
    pad = marker_r + 1.5

    def map_y(v):
        usable = max(svg_h - 2 * pad, 1)
        return pad + (1 - (v / max_month)) * usable

    points = []
    n = len(month_values)
    if n <= 1:
        points = [(0, map_y(month_values[0] if n == 1 else 0))]
    else:
        for i, v in enumerate(month_values):
            x = (i / (n - 1)) * svg_w
            points.append((x, map_y(v)))

    month_line_points = " ".join([f"{x:.1f},{y:.1f}" for x, y in points])
    month_area_points = f"0,{svg_h-pad:.1f} {month_line_points} {svg_w:.1f},{svg_h-pad:.1f}" if month_line_points else ""
    month_markers = "".join([f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{marker_r}" fill="#16a34a" />' for x, y in points])

    week_goal_y = 14 + max(0, min(120, 120 - (goal / max_week * 120)))
    month_goal_y = max(0, min(140, 140 - (goal / max_month * 140)))

    month_svg = f'''<svg width="100%" height="140" viewBox="0 0 {svg_w} {svg_h}" preserveAspectRatio="none" style="position:absolute;left:0;right:0;bottom:0;z-index:6;overflow:visible;">
      <polygon points="{month_area_points}" fill="#22c55e" fill-opacity="0.20" />
      <polyline points="{month_line_points}" fill="none" stroke="#16a34a" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" />
      {month_markers}
    </svg>'''

    html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
html, body {{ margin:0; width:100%; height:100%; }}
body {{ background:#f0f2f5; box-sizing:border-box; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; }}
.frame {{ width:1200px; height:675px; position:relative; box-sizing:border-box; }}
.container {{ position:absolute; left:18px; top:27px; width:1164px; height:620px; display:flex; background:white; border-radius:64px; box-shadow:0 8px 18px rgba(0,0,0,.06); overflow:hidden; }}
.container::after {{ content:""; position:absolute; inset:0; border:4px solid #c9d8ed; border-radius:64px; pointer-events:none; z-index:50; }}
.left-panel {{ width:380px; padding:30px; border-right:1px solid #edf2f7; display:flex; flex-direction:column; box-sizing:border-box; }}
.main-circle-container {{ position:relative; width:170px; height:170px; margin:0 auto 20px; }}
.progress-ring {{ transform:rotate(-90deg); transform-origin:50% 50%; }}
.circle-inner-content {{ position:absolute; inset:0; display:flex; flex-direction:column; justify-content:center; align-items:center; }}
.inner-label {{ font-size:14px; color:#718096; }}
.inner-value {{ font-size:42px; font-weight:800; color:#1a202c; }}
.inner-sub {{ font-size:12px; color:#a0aec0; margin-top:2px; }}
.macro-grid {{ display:grid; grid-template-columns:repeat(3,1fr); gap:12px; margin-bottom:25px; }}
.macro-item {{ text-align:center; }}
.macro-label {{ font-size:12px; color:#718096; margin-bottom:5px; font-weight:600; }}
.macro-bar-bg {{ height:6px; background:#edf2f7; border-radius:3px; overflow:hidden; margin-bottom:6px; }}
.macro-bar-fill {{ height:100%; border-radius:3px; }}
.food-list {{ flex:1; overflow:hidden; }}
.food-item {{ display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #f7fafc; }}
.food-name {{ font-weight:600; font-size:14px; color:#4a5568; }}
.food-cal {{ color:#718096; font-size:13px; font-weight:700; }}
.right-panel {{ flex:1; padding:40px; display:flex; flex-direction:column; gap:30px; box-sizing:border-box; min-height:0; }}
.chart-box {{ flex:1; display:flex; flex-direction:column; min-height:0; }}
.chart-title {{ font-size:18px; font-weight:700; color:#2d3748; margin-bottom:15px; }}
.chart-content {{ flex:1; position:relative; border-left:2px solid #edf2f7; border-bottom:2px solid #edf2f7; min-height:0; }}
.goal-line {{ position:absolute; left:0; right:0; border-top:2px dashed #fc8181; z-index:10; display:flex; justify-content:flex-end; }}
.goal-label {{ color:#fc8181; font-size:10px; font-weight:700; padding-right:5px; margin-top:-15px; background:rgba(255,255,255,.6); }}
.week-plot {{ position:absolute; left:15px; right:15px; bottom:8px; height:148px; }}
.bar-container {{ display:flex; align-items:stretch; height:100%; gap:12px; }}
.bar-item {{ flex:1; display:grid; grid-template-rows:14px 120px 14px; align-items:center; justify-items:center; }}
.bar-track {{ width:72%; height:120px; background:#e9eef5; border-radius:6px; position:relative; overflow:hidden; }}
.bar-fill {{ position:absolute; left:0; right:0; bottom:0; border-radius:6px 6px 0 0; }}
.bar-label {{ font-size:10px; color:#a0aec0; }}
.month-plot {{ position:absolute; left:0; right:0; bottom:2px; height:140px; z-index:6; }}
.month-line-wrap {{ position:absolute; inset:0; z-index:6; }}
</style>
</head>
<body>
<div class="frame"><div class="container">
  <div class="left-panel">
    <div class="main-circle-container">
      <svg width="170" height="170" class="progress-ring">
        <circle stroke="#edf2f7" stroke-width="12" fill="transparent" r="75" cx="85" cy="85" />
        <circle stroke="#48bb78" stroke-width="12" stroke-linecap="round" fill="transparent" r="75" cx="85" cy="85" stroke-dasharray="471.2" stroke-dashoffset="{471.2 * (1 - progress_percent / 100)}" />
      </svg>
      <div class="circle-inner-content">
        <div class="inner-label">Diet Intake</div><div class="inner-value">{int(consumed)}</div><div class="inner-sub">Goal {goal} kcal</div>
      </div>
    </div>
    <div class="macro-grid">
      <div class="macro-item"><div class="macro-label">Carbs</div><div class="macro-bar-bg"><div class="macro-bar-fill" style="width:{min(100,(cur_carb/target_carb)*100)}%;background:#63b3ed;"></div></div><div style="font-size:10px;">{int(cur_carb)}g/{int(target_carb)}g</div></div>
      <div class="macro-item"><div class="macro-label">Protein</div><div class="macro-bar-bg"><div class="macro-bar-fill" style="width:{min(100,(protein/target_pro)*100)}%;background:#f6ad55;"></div></div><div style="font-size:10px;">{int(protein)}g/{int(target_pro)}g</div></div>
      <div class="macro-item"><div class="macro-label">Fat</div><div class="macro-bar-bg"><div class="macro-bar-fill" style="width:{min(100,(cur_fat/target_fat)*100)}%;background:#fc8181;"></div></div><div style="font-size:10px;">{int(cur_fat)}g/{int(target_fat)}g</div></div>
    </div>
    <div class="food-list">{"".join([f'<div class="food-item"><div class="food-name">{n}</div><div class="food-cal">{k} kcal</div></div>' for n,k in items[:5]])}</div>
  </div>
  <div class="right-panel">
    <div class="chart-box"><div class="chart-title">Weekly Calorie Intake (kcal)</div><div class="chart-content"><div class="week-plot"><div class="goal-line" style="top:{week_goal_y:.1f}px;"><div class="goal-label">BUDGET {goal}</div></div><div class="bar-container">{week_bar_html}</div></div></div></div>
    <div class="chart-box"><div class="chart-title">Monthly Calorie Trend (kcal)</div><div class="chart-content"><div class="month-plot"><div class="goal-line" style="top:{month_goal_y:.1f}px;"></div><div class="month-line-wrap">{month_svg}</div></div></div></div>
  </div>
</div></div>
</body>
</html>
"""

    out = os.path.join(BASE_DIR, "daily_report.png")
    raw = os.path.join(BASE_DIR, "daily_report_raw.png")

    hti = Html2Image(output_path=BASE_DIR)
    hti.screenshot(html_str=html, save_as="daily_report_raw.png", size=(1200, 900))

    img = Image.open(raw)
    w, h = img.size
    px = img.load()
    bg = px[0, 0]

    threshold = 5
    top, bottom, left, right = h, 0, w, 0
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if any(abs(p[i] - bg[i]) > threshold for i in range(3)):
                top, bottom = min(top, y), max(bottom, y)
                left, right = min(left, x), max(right, x)

    left, right = max(0, left - 10), min(w, right + 10)
    top, bottom = max(0, top - 16), min(h, bottom + 16)
    img.crop((left, top, right, bottom)).save(out)

    try:
        os.remove(raw)
    except Exception:
        pass

    print(f"IMAGE_PATH:{out}")


if __name__ == "__main__":
    generate_image()
```

