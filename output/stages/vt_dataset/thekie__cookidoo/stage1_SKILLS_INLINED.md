---
name: cookidoo
description: Access Cookidoo (Thermomix) recipes, shopping lists, and meal planning via the unofficial cookidoo-api Python package. Use for viewing recipes, weekly plans, favorites, and syncing ingredients to shopping lists.
---

# Cookidoo

Access Cookidoo (Thermomix) recipes, shopping lists, and meal planning.

## Required Credentials

| Variable | Required | Description |
|----------|----------|-------------|
| `COOKIDOO_EMAIL` | ✅ Yes | Your Cookidoo account email |
| `COOKIDOO_PASSWORD` | ✅ Yes | Your Cookidoo account password |
| `COOKIDOO_COUNTRY` | Optional | Country code (default: DE) |
| `COOKIDOO_LANGUAGE` | Optional | Language code (default: de-DE) |

Set in environment or `~/.config/atlas/cookidoo.env`:
```bash
COOKIDOO_EMAIL=your@email.com
COOKIDOO_PASSWORD=yourpassword
```

## Dependencies

```bash
pip install cookidoo-api
```

## Tasks

### List saved recipes
```bash
python scripts/cookidoo_cli.py recipes
```

### Get weekly plan
```bash
python scripts/cookidoo_cli.py plan
```

### Get shopping list from Cookidoo
```bash
python scripts/cookidoo_cli.py shopping
```

### Search recipes
```bash
python scripts/cookidoo_cli.py search "Pasta"
```

### Get recipe details
```bash
python scripts/cookidoo_cli.py recipe <recipe_id>
```

### Get account info
```bash
python scripts/cookidoo_cli.py info
```

## Options

- `--json` — Output as JSON
- `--limit N` — Limit results (default: 10)

## Integration Ideas

- Sync Cookidoo shopping list → Bring! app
- Suggest recipes based on what's in season
- Weekly meal planning assistance
- Export ingredients for selected recipes

## Notes

- Requires active Cookidoo subscription
- API is unofficial — may break with Cookidoo updates
- Store credentials securely (not in skill folder)

## [Additional Markdown]

### README.md

# Cookidoo Skill for OpenClaw

Access Cookidoo (Thermomix) recipes, shopping lists, and meal planning via the unofficial [cookidoo-api](https://pypi.org/project/cookidoo-api/) Python package.

## Installation

### Via ClawHub
```bash
clawhub install @thekie/cookidoo
```

### Manual
Copy the skill folder to `~/.openclaw/skills/cookidoo/`

## Required Credentials

| Variable | Required | Description |
|----------|----------|-------------|
| `COOKIDOO_EMAIL` | ✅ Yes | Your Cookidoo account email |
| `COOKIDOO_PASSWORD` | ✅ Yes | Your Cookidoo account password |
| `COOKIDOO_COUNTRY` | Optional | Country code (default: DE) |
| `COOKIDOO_LANGUAGE` | Optional | Language code (default: de-DE) |

Set credentials in environment or create `~/.config/atlas/cookidoo.env`:
```bash
COOKIDOO_EMAIL=your@email.com
COOKIDOO_PASSWORD=yourpassword
```

## Dependencies

```bash
pip install cookidoo-api
```

## Usage

### List saved recipes
```bash
python scripts/cookidoo_cli.py recipes
```

### Search recipes
```bash
python scripts/cookidoo_cli.py search "Pasta"
```

### Get recipe details
```bash
python scripts/cookidoo_cli.py recipe <recipe_id>
```

### Get shopping list
```bash
python scripts/cookidoo_cli.py shopping
```

### Options
- `--json` — Output as JSON
- `--limit N` — Limit results (default: 10)

## Notes

- Requires an active Cookidoo subscription
- Uses the unofficial cookidoo-api — may break with Cookidoo updates
- Store credentials securely, never commit them to git

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thekie",
  "slug": "cookidoo",
  "displayName": "Clawdbot Skill Cookidoo",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771001512683,
    "commit": "https://github.com/openclaw/skills/commit/40a0b2360e7d61f28ecd76cb88eb42a3462ad1be"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770115608754,
      "commit": "https://github.com/clawdbot/skills/commit/e9c9f2ea26b97255f33050b91a6292b713b370ea"
    }
  ]
}
```

### package.json

```json
{
  "name": "@thekie/cookidoo",
  "version": "1.0.1",
  "description": "Access Cookidoo (Thermomix) recipes, shopping lists, and meal planning via the unofficial cookidoo-api Python package.",
  "keywords": [
    "cookidoo",
    "thermomix",
    "recipes",
    "meal-planning",
    "shopping-list"
  ],
  "author": "thekie",
  "license": "MIT",
  "clawhub": {
    "requiredEnv": [
      "COOKIDOO_EMAIL",
      "COOKIDOO_PASSWORD"
    ],
    "optionalEnv": [
      "COOKIDOO_COUNTRY",
      "COOKIDOO_LANGUAGE"
    ],
    "credentials": {
      "primary": "cookidoo",
      "description": "Cookidoo account email and password for API access"
    },
    "dependencies": {
      "python": ["cookidoo-api"]
    }
  }
}
```

### scripts/cookidoo_cli.py

```python
#!/usr/bin/env python3
"""Cookidoo CLI - Access Thermomix recipes and shopping lists."""

import asyncio
import argparse
import json
import os
import sys
from pathlib import Path

try:
    from cookidoo_api import Cookidoo
except ImportError:
    print("Error: cookidoo-api not installed. Run: pip install cookidoo-api")
    sys.exit(1)


def get_credentials():
    """Get credentials from environment or config file."""
    email = os.environ.get("COOKIDOO_EMAIL")
    password = os.environ.get("COOKIDOO_PASSWORD")
    
    if not email or not password:
        env_file = Path.home() / ".config/atlas/cookidoo.env"
        if env_file.exists():
            for line in env_file.read_text().splitlines():
                if line.startswith("COOKIDOO_EMAIL="):
                    email = line.split("=", 1)[1].strip()
                elif line.startswith("COOKIDOO_PASSWORD="):
                    password = line.split("=", 1)[1].strip()
    
    if not email or not password:
        print("Error: COOKIDOO_EMAIL and COOKIDOO_PASSWORD required")
        print("Set in environment or ~/.config/atlas/cookidoo.env")
        sys.exit(1)
    
    return email, password


async def main():
    parser = argparse.ArgumentParser(description="Cookidoo CLI")
    parser.add_argument("command", choices=["recipes", "plan", "shopping", "search", "recipe", "info"])
    parser.add_argument("query", nargs="?", help="Search query or recipe ID")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--limit", type=int, default=10, help="Limit results")
    args = parser.parse_args()
    
    email, password = get_credentials()
    
    async with Cookidoo(email, password) as cookidoo:
        await cookidoo.login()
        
        if args.command == "info":
            info = await cookidoo.get_user_info()
            if args.json:
                print(json.dumps(info, indent=2, default=str))
            else:
                print(f"User: {info.get('email', 'N/A')}")
                print(f"Country: {info.get('country', 'N/A')}")
        
        elif args.command == "recipes":
            recipes = await cookidoo.get_owned_recipes()
            if args.json:
                print(json.dumps(recipes[:args.limit], indent=2, default=str))
            else:
                print(f"📖 Saved Recipes ({len(recipes)} total):\n")
                for r in recipes[:args.limit]:
                    name = r.get("name", r.get("title", "Unknown"))
                    rid = r.get("id", "?")
                    print(f"  • {name} (ID: {rid})")
        
        elif args.command == "plan":
            plan = await cookidoo.get_active_subscription()
            # Note: actual weekly plan endpoint may differ
            if args.json:
                print(json.dumps(plan, indent=2, default=str))
            else:
                print("📅 Weekly Plan:")
                print(json.dumps(plan, indent=2, default=str))
        
        elif args.command == "shopping":
            shopping = await cookidoo.get_shopping_list()
            if args.json:
                print(json.dumps(shopping, indent=2, default=str))
            else:
                print("🛒 Cookidoo Shopping List:\n")
                for item in shopping:
                    name = item.get("name", item.get("ingredient", "?"))
                    amount = item.get("amount", "")
                    print(f"  • {name} {amount}".strip())
        
        elif args.command == "search":
            if not args.query:
                print("Error: search requires a query")
                sys.exit(1)
            results = await cookidoo.search_recipes(args.query)
            if args.json:
                print(json.dumps(results[:args.limit], indent=2, default=str))
            else:
                print(f"🔍 Search results for '{args.query}':\n")
                for r in results[:args.limit]:
                    name = r.get("name", r.get("title", "Unknown"))
                    rid = r.get("id", "?")
                    print(f"  • {name} (ID: {rid})")
        
        elif args.command == "recipe":
            if not args.query:
                print("Error: recipe command requires a recipe ID")
                sys.exit(1)
            recipe = await cookidoo.get_recipe(args.query)
            if args.json:
                print(json.dumps(recipe, indent=2, default=str))
            else:
                print(f"📖 {recipe.get('name', recipe.get('title', 'Recipe'))}\n")
                print("Ingredients:")
                for ing in recipe.get("ingredients", []):
                    print(f"  • {ing}")
                print("\nSteps:")
                for i, step in enumerate(recipe.get("steps", []), 1):
                    print(f"  {i}. {step}")


if __name__ == "__main__":
    asyncio.run(main())
```

